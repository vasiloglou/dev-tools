All 35 SHA-256 values in the brief match the files on disk. Nothing was edited, created or staged.

## 1. Findings

How I reproduced: F1, F2, F4 and F5 ran the real `arm`, `hook` and `check_phase` from `skills/coders/scripts/usage_capture.py` against this worktree under Python 3.12. The journal I/O (`transaction`, `read_capture_state`) was replaced by an in-memory dict and `measure_trace` was stubbed, so nothing touched the disk. F6 ran the real `merge_capture` the same way; F3 ran the real CLI.

**F1. A second prompt during a turn kills the entry run ID, and no command returns the ID of the run that was measured.**
- Where: `skills/coders/scripts/usage_capture.py:107-123`, with the supersede rule at `:205-211`.
- Reproduce: `arm phase-1` → `UserPromptSubmit` → `check` (exit 0, prints R1) → second `UserPromptSubmit` in the same session → `Stop`.
- Result: the journal holds R1 `superseded / unavailable / ambiguous_start` and R2 `completed / observed`.
  - `check --completed R1` exits 1: "driver run superseded, usage unavailable: ambiguous_start…".
  - Re-running the entry check exits 1, because it lists only open runs.
  - `check --completed R2` exits 0, but nothing prints R2.
- Same result for Codex with distinct turn IDs.
- Consequence: an owner typing a follow-up while the driver works, or a controller sending a second user message, leaves a measured turn the gate cannot accept. The same dead end follows if the driver loses R1 across the prompt boundary, for example through context compaction.

**F2. An interrupted or failed implementation turn has no disposition, and the refusal gives the wrong recovery.**
- Where: `skills/milestone/process-phase/SKILL.md:36` and `:354`; `skills/coders/scripts/usage_capture.py:114-122`.
- Reproduce: `arm` → `UserPromptSubmit` → `check` → any of `Interrupt`, `StopFailure`, `SessionEnd` with usage rows → `check --completed`.
- Result: exit 1, "driver run interrupted, usage observed: no completed driver observation. Verify the stop hook, trace root and supported writer version." The hook, trace root and writer all worked.
- Consequence: the skill requires the completed check "for each implementation turn" and says "Refuse to advance on a nonzero exit". That run can never become `completed`, so one interrupt or API error leaves two readings:
  - the phase is blocked for good, or
  - the driver drops the turn and advances with unmeasured work.
- The text chooses neither. The tests assert the refusal (`tests/test_usage_capture.py`, second new test); nothing covers what the phase does next.

**F3. The default journal is refused when the home directory has a symlinked ancestor.**
- Where: `skills/coders/scripts/usage_capture.py:357`, through `private_path` at `:36`.
- Reproduce: `HOME=/tmp/dvt-review-no-such-home python3.12 usage_capture.py check --milestone … --phase phase-1 --harness claude --session x`, and the same with `arm`. On macOS `/tmp` links to `/private/tmp`.
- Result: both exit 1 with "usage capture: usage journal path must not use a symbolic link". With `HOME=/private/tmp/…` the check proceeds to the arming message.
- Consequence: on such a home (Fedora Atomic's `/home` → `/var/home`, automounted homes, a linked `~/.local`), `arm` and `check` fail by default. `hook` takes the same path, though I did not run it. The message names neither the path nor the fix, which is to pass `--journal` with a resolved path.
- Fitted fixture: the new default-path test never meets this, because `tests/test_usage_capture.py:36` resolves the temp directory before it becomes `HOME` at `:89`.

**F4. An accepted run can hide almost all of its gaps, and no command yields the "observed coverage" Step 6 asks for.**
- Where: `skills/coders/scripts/usage_capture.py:114-116`; `skills/milestone/process-phase/SKILL.md:354`.
- Reproduce: a completed run with one implementation row and issues `{unsupported_source: 57, invalid_usage: 3, malformed_rows: 2}`.
- Result: `check --completed` exits 0 and prints only the run ID.
- Consequence: the record cannot state coverage from the gate's output, and "Keep capture gaps visible" has no source. Read only: `measure_trace` counts issues over the whole trace file in the date window (`:169-172`), so those counts are not per turn either.

**F5. Re-arming with another role or scope in mid-phase silently orphans turns already measured.**
- Where: `skills/coders/scripts/usage_capture.py:81-83` and `:96-99`.
- Reproduce: a turn passes `--completed` → `arm --role review` (or `--role repair`, or `arm` without `--phase`) → `arm` back to implementation → `check --completed` on the same ID.
- Result: exit 1, "no matching driver run for this activation". A worktree armed `--role repair` also fails the entry check, since the role is fixed to `implementation`.
- Consequence: Step 6 places the completed checks "before writing the record", after the review rounds. A driver that uses the roles the CLI offers between implementation and record loses every earlier turn, and `arm` gives no warning. The phase-2-and-back case is tested and intended; the role detour inside one phase is not covered.

**F6. Privacy: the shared default journal puts other projects' run counts into this project's report.**
- Where: `skills/coders/scripts/usage_accounting.py:414-417`, made relevant by the new default at `usage_capture.py:357`.
- Reproduce: a journal with 37 runs of another project in the date window, then `merge_capture` for this repository.
- Result: `issues == {'excluded_capture_runs': 37}`, which `report` prints under `coverage.issues`.
- Consequence: only a count leaks. An explicit per-project journal gave 0 here; one per-user journal for every project makes it routine.

**F7 (completeness). The skill does not say where `SESSION_ID` comes from.**
- Where: `skills/milestone/process-phase/SKILL.md:36`.
- Observed: this reviewer process has both `CLAUDE_CODE_SESSION_ID` and an inherited `CODEX_THREAD_ID` set (presence tested, values not printed).
- Consequence: a driver launched under the other tool can pick the wrong one. That fails closed, with the generic "start a fresh driver prompt" message.

**Style, no breaking input:**
- `check_phase` repeats the directory-mode test that `transaction` already makes (`:91` and `:47`).
- `skills/coders/SKILL.md:59-60` adds a double blank line.
- The `coders.capture` verbs in `COMPONENTS.md` gain no verb for the new check.

## 2. Checked and found true

- **Baseline:** entry refuses before a submit, returns the ID after it, refuses `--completed` while the run is open, and accepts after `Stop` with an implementation row.
- **Exclusions hold:** child-only runs, review-role runs, another session's ID, an unknown ID, and an earlier activation after phase-2-and-back are all refused.
- **Legacy journals:** a binding without `activation` is refused; the first `arm` adds one; an in-flight legacy run does not match; the next prompt does. The version stays 1.
- **Privacy of the check:** it takes no lock and writes nothing. It prints a digest or issue names only. A non-private directory is refused (`--journal /Users/Shared/…` gives "usage journal directory must be private"). The default directory here is `drwx------`.
- **Explicit `--journal`** still works on `arm`, `hook` and `check`.
- **Installed paths:**
  - The three `usage_capture.py` copies are byte-identical.
  - `build_plugins.py --check` exited 0.
  - `plugins/dvtm/bin/dvt-python` exists and refuses Python below 3.11. System `python3` 3.9.6 crashes on import, as that launcher is meant to prevent.
  - No `0.1.74` strings remain outside `.planning`.
  - Line numbers in `.devtools/components/modules/skills.md` match the file.
  - The `coders.html#count-development-tokens` anchor exists.
- **Matchers tried:**
  - `PHASE` accepts `phase-1`, `phase-6a`, `phase-01`, `phase-10b`. It rejects `phase-1A`, `Phase-1`, `phase-1.5`, `phase-12ab`, a trailing newline and an Arabic-Indic digit.
  - `SLUG` accepts this milestone's name, `v2.0_token-tracking` and 96 characters. It rejects 97 characters, a leading `-` or `.`, `naïve`, a space and `a/b`.
  - Both are whole grammars of flat tokens; I found no breaking input for the phase names the skills use.
- **Boundary, not a finding:** any session in the armed worktree gets an `implementation` run and passes the gate if its ID is supplied. The gate proves a measured turn by that session, not that the turn did the work.
- **Live, read-only:** on this checkout the default journal holds a matching phase-1 implementation binding. `check` for both this reviewer's session and the inherited Codex thread exits 1 with "start a fresh driver prompt after arming".

## 3. Could not check

- **The pytest suites** (`tests/test_usage_capture.py` and the two usage regressions). This session is held read-only and they create temporary repositories. The component index `changed` check was not run for the same reason.
- **Real native hook events.** Installed here are Claude Code 2.1.337 and codex-cli 0.174.0, both outside the allowlist at `usage_accounting.py:21-22`. A native turn from either cannot pass `--completed` on this machine; plan-r1 F3 records that as intended.
- **Whether Claude Code fires `UserPromptSubmit` for a queued mid-turn message.** F1's trigger on that client depends on it; the controller path does not.
- **Whether work resumes after `Stop` with no new submit** (background-task re-invocation). In memory, a second `Stop` adds nothing and the gate still accepts the first run.
- **Whether the session environment variables equal the `session_id` in hook events.**
- **Hook trust and startup** in either terminal client.

VERDICT: CHANGES_REQUESTED
