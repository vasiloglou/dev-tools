# Review: PR #106 at `4b05f43` (round 2)

Both brief files match their SHA-256 and `HEAD` is `4b05f434b97213618a8c25b3aeda100d5eae297c`. I edited nothing, and wrote no plan file because the brief is a read-only review. Reproductions ran in memory with the journal read and write patched out, so no journal was opened. Real traces were read for keys, versions and counts only.

The repair admits the two clients round one named, and real traces from both now pass. It does not make C1 true: Claude Desktop's bundled Claude Code is still refused. The boundary rule is now stated, but process-phase still tells an auto-mode driver the opposite in four places.

## 1. Findings

**F1 (C1 is false). Claude Desktop's bundled Claude Code 2.1.335 is installed, is writing traces now, and is still refused.**
- Where: `skills/coders/scripts/usage_accounting.py:23` and `:180`; the list is repeated in `skills/coders/SKILL.md:58`.
- What is wrong: the repair added two literals, `2.1.337` and `0.174.0`. The desktop app runs `~/Library/Application Support/Claude/claude-code/2.1.335`.
- Evidence on this machine:
  - 2.1.335 wrote 10,715 assistant rows across 31 transcripts, entrypoint `claude-desktop`, the last at 2026-12-08T03:33Z, during this review.
  - Every one of those rows has `requestId`, `message.id` and `message.usage`, the same fields as 2.1.334 and 2.1.337.
  - All 1,477 assistant rows at 2.1.337 have entrypoint `sdk-cli`, so the admitted version covers only headless `claude -p` runs here.
- Consequence: a phase driven from Claude Desktop cannot be recorded. The next update of either client blocks again until the pin is edited and released, which is the second half of round one's F1.
- Reproduce: arm, submit hook, `check`, Stop hook with a real trace, then `check --completed ID`:

  | Real trace | Result |
  |---|---|
  | Claude 2.1.334 | exit 0, 11 observations |
  | Claude 2.1.335 (`claude-desktop`) | exit 1, `driver run completed, usage unavailable: unsupported_source` |
  | Claude 2.1.337 (`sdk-cli`) | exit 0, 13 observations, output unknown |
  | Codex 0.173.0 | exit 0, 1 observation |
  | Codex 0.174.0-alpha.17 | exit 0, 35 observations |

- Caveat: the 2.1.335 traces so far are in another project, not dev-tools. The VS Code extension (2.1.322) is also installed and also outside the list; I did not check whether it is in use.

**F2 (C2 partly met, read only). process-phase still tells an auto-mode driver to go straight through.**
- The new rule is at `skills/milestone/process-phase/SKILL.md:36` and `skills/milestone/process-milestone/SKILL.md:133-138`. The process-milestone sentence round one cited is gone.
- Still contradicting it in process-phase:
  - `:262-263`: "In auto mode, begin implementation as soon as the verified spec has its recorded delegated ruling."
  - `:132-133`: "Then continue without a confirmation pause."
  - `:62-67`: the step table gives no stop from step 3 to step 6.
  - `:398`: "This step has no STOP".
- Consequence: a driver following `:262` edits in the turn that armed, where the entry check exits 1 (reproduced: `start a fresh driver prompt after arming`). Which instruction wins is left to the driver.
- The "stream controller" that lets auto mode continue is not shipped. The only one is `.planning/milestones/development-token-accounting/notes/phase-3-stream-witness.py`, linked from `docs/coders.html:89`. A project taking dvtm with a native driver gets two owner messages per phase.

**F3 (hardening, extends round one's F6). A Stop event sent from inside the turn completes the gate in one prompt, and the rest of the turn is dropped without a trace.**
- Where: `skills/coders/scripts/usage_capture.py:230-231`; `process-phase/SKILL.md:36` allows "a controller" without saying the driver cannot be its own.
- Reproduce on a real 2.1.337 trace: submit, `check`, a Stop event a quarter of the way through, then `check --completed ID` exits 0 with 5 observations. The client's real Stop then returns silently. The run stays at 5 of 19 responses, with no issue and no orphan event.
- Consequence: the "measured turn boundary" is whatever sends the event, and a late real Stop leaves no gap to record.

**F4 (completeness). The Codex 0.174.0 evidence is one `codex exec` trace, and the regression test does not do what its name says.**
- The only 0.174.0 rollout here has 18 rows and one usage record, in a folder that is not a Git worktree. The adapter returns an observation for that record. No interactive 0.174.0 trace exists; every interactive Codex trace is Codex Desktop at 0.174.0-alpha.17.
- `tests/test_usage_accounting.py:97-112` changes the version string in the synthetic fixtures and runs `import` only. It never runs `report`, and it does not exercise the hook and `check` path that round one's F1 was about.

**F5 (style). `coverage.sources.<harness>.writer` still prints `2.1.334` or `0.174.0-alpha.17` when every observation came from a newer version.**
- Where: `usage_accounting.py:472`. `docs/coders.html:85` documents it as the adapter reference version, so it is a label, not a defect.

## 2. Checked and found true

- **C1 for the clients round one named:** `claude --version` is 2.1.337 and `codex --version` is 0.174.0. Real traces from both yield observations, and `source_version` now carries the row's own version.
- **Mixed-version transcripts:** 32 real Claude files hold more than one version. Each row is judged alone, so the `row["version"]` index at `:301` is safe.
- **C2 mechanics:** arming inside a prompt still refuses entry, and `--completed` on an open run refuses. A sequence of one measured turn, then a check-and-record turn that arms the next phase, is satisfiable.
- **Gates:** `unittest` on `tests.test_usage_capture`, `tests.test_usage_accounting` and `tests.test_usage_reporting` ran 40 tests, OK. `build_plugins.py --check` exited 0. The three copies of both scripts are byte-identical.
- **Matchers tried (standing check):**
  - `CLAUDE_WRITERS` with real 2.1.335 rows: refused (F1).
  - `CODEX_WRITERS` with the real 0.174.0 record: observation.
  - `VERSION` pattern against `2.1.337` and `0.174.0`: matches, by reading.
  - Activation match in `check_phase` with a Stop sent mid-turn: accepted (F3).

## 3. Not checked

- A live hook on any client, including whether Claude Desktop or Codex Desktop fires submit and stop hooks.
- An interactive Codex 0.174.0 session: none exists here.
- `report` replay of a snapshot holding the new versions.
- `tests/test_plugins.py`, the full suite and the reach gate.
- The rendered docs pages.

VERDICT: CHANGES_REQUESTED
