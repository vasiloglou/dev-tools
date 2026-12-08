# Review: PR #106 at `5b2f8b4`

Both files in the brief match their SHA-256, and `HEAD` is `5b2f8b48adba284d50a7845600f0de31e17ec8d5`. I edited nothing in the repository. Reproductions ran from a heredoc inside throwaway temp directories with `HOME` pointed into them, so the real `~/.local/state/dev-tools-usage` was never touched.

The gate behaves as claimed on a supported client. The blocker is that the `claude` and `codex` on this machine's `PATH` are not supported clients, and the workflow now has no way past that.

## 1. Findings

**F1 (blocking). The completion gate refuses every turn from a client whose version is not one of three pinned strings, and both clients installed here are outside the list.**
- Where: `skills/coders/scripts/usage_accounting.py:21-22` (pins), `:154` and `:179` (exact-match tests), consumed by `skills/coders/scripts/usage_capture.py:123-134`.
- The workflow makes it mandatory with no exception path at `skills/milestone/process-phase/SKILL.md:354` and `skills/milestone/process-milestone/SKILL.md:33`.
- What is wrong: supported writers are Claude `2.1.334` and Codex `0.173.0` or `0.174.0-alpha.17`. `claude --version` here prints `2.1.337` and `codex --version` prints `codex-cli 0.174.0`.
- Consequence: a phase driven by either installed client cannot be recorded. Every ordinary client update re-blocks all dvtm projects until the pin is edited and released.
- Reproduce: arm, submit hook, `check`, then a Stop hook with a trace carrying the version, then `check --completed ID`:

  | Trace version | Exit | Output |
  |---|---|---|
  | Codex `0.174.0-alpha.17` | 0 | coverage JSON |
  | Codex `0.174.0` | 1 | `driver run completed, usage unavailable: unsupported_source` |
  | Codex `0.175.0` | 1 | same |
  | Claude `2.1.334` | 0 | coverage JSON, output unknown |
  | Claude `2.1.337` | 1 | same refusal |

- Caveat: the traces were synthetic. I did not open real transcripts to confirm they carry the CLI's version string.

**F2 (blocking for unattended runs; documented). A native driver can no longer run a phase, or `auto=true` across phases, in one prompt.**
- Where: `usage_capture.py:116-120`; `process-phase/SKILL.md:36`; contrast `process-milestone/SKILL.md:133` ("proceed to the next phase without another permission request").
- What is wrong: the run opened by the current prompt carries the binding that existed at submit. Arming inside the turn can never satisfy the entry check for that turn.
- Consequence: at least two human prompts per phase (after arming, and after the implementation turn ends). The process-milestone text still promises unattended progression.
- Reproduce: open a run, arm, then `check` gives exit 1, `start a fresh driver prompt after arming`. After a new submit hook it exits 0.

**F3 (hardening). The hook keys a run on the event's `cwd`; the check keys on `--repo`.**
- Where: `usage_capture.py:204` against `:94-101`; `process-phase/SKILL.md:34` says to arm "the implementation worktree".
- Consequence: a driver whose session started in the main checkout while the phase lives in a linked worktree can never pass entry. The message points at hooks and journal path, not the cause.
- Reproduce: `git worktree add linked`, arm `linked`, submit hook with `cwd` = main checkout, `check --repo linked` exits 1.
- Not checked: which `cwd` each live client reports after it changes directory.

**F4 (hardening). For Claude, a second submit before Stop voids the entry ID and loses the usage before it.**
- Where: `usage_capture.py:217-223` (supersedes without reading the trace), surfaced by `:126-128`.
- Reproduce: submit, `check` returns the ID, 3 responses written, second submit, 1 response, Stop. `check --completed ID` exits 1 with `driver run superseded`. `--runs` shows the superseded run with 0 observations and its successor with 1 (100 of 400 fresh input tokens).
- Consequence: the turn must be redone under the new rule, and the gap cannot be quantified.
- Not checked: whether Claude Code fires `UserPromptSubmit` for a message typed mid-turn. The supersede logic predates this PR; the PR makes it gating.

**F5 (hardening). The default journal is now one per-user file, read and rewritten whole on every hook, with no pruning.**
- Where: `usage_capture.py:369`, `:54-63`, `:210`.
- Reproduce: with 200,000 foreign observation rows (187 MB), one submit hook for a small unrelated project took 2.9 s and one entry check 0.5 s. At 19 MB they took 0.3 s and 0.1 s.

**F6 (completeness). Enforcement is skill prose only, and one measured turn of any size satisfies it.**
- Where: no script calls `check`; the only references are the SKILL.md files and docs.
- Consequence: a 40-token turn passes, and nothing ties the checked run to the phase's diff or to its other turns.

**F7 (style, read only). `Path.home()` runs for every subcommand at `usage_capture.py:369`, before the `try` at `:390`.**
- With `HOME` unset and no passwd entry it raises an uncaught `RuntimeError`, even when `--journal` is given. Not reproduced.
- `XDG_STATE_HOME` is ignored (reproduced), though the docs name the literal path.
- The directory-mode test at `:98` repeats the one at `:47`.

## 2. Checked and found true

- **C1, on a supported client:** entry refuses when unarmed, armed with no open run, another session, another harness, another milestone, or a legacy binding with no activation. Completion refuses open, interrupted, superseded, unsupported-writer, child-only and unknown-ID runs. An ID from before a phase switch and switch back is refused.
- **C2:** under umask 022 the default directory is 0700 and the journal and lock are 0600. `check` refuses a 0755 directory, a 0644 journal, a journal inside the worktree and a symlinked `~/.local` (the documented `--journal` remedy works). `check` leaves the journal bytes unchanged.
- **C2 scoping:** with two projects in one journal and the same session ID, project b gets `[]` from `--runs` and a refusal for project a's run ID. `merge_capture` filters runs and orphan events by project.
- **C3:** `--runs` lists superseded and completed runs for the binding and session; a role switch within a phase keeps the activation. This holds subject to F4.
- **Gates:** `unittest` on `tests.test_usage_capture` (16), `tests.test_usage_accounting` (16) and `tests.test_usage_reporting` (7) all ran OK. `build_plugins.py --check` exited 0. The three copies of both scripts are byte-identical.
- **Matchers tried (standing check), none with a breaking input:**
  - `PHASE` pattern against every phase name under `.planning/milestones/`: all match.
  - `--phase phase-01` against an armed `phase-1`: refused.
  - Run ID upper-cased: refused.
  - `--repo` from a nested subdirectory: resolves.
  - Removed `excluded_capture_runs` counter: the name stays in `SNAPSHOT_ISSUES`, so old snapshots still replay.

## 3. Not checked

- A live native hook or stream-controller turn on either client; all events and traces were synthetic.
- `tests/test_plugins.py`, the full suite, and the reach gate.
- The rendered docs pages. The link target `coders.html#count-development-tokens` does exist.
- Behaviour on Linux or under a real `HOME`-less account.

VERDICT: CHANGES_REQUESTED
