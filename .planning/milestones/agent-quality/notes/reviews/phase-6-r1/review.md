<!-- Edited by review_tool.py sanitize: 1 absolute path(s) replaced with <repo> or <home>. The reviewer's words are otherwise unchanged; run.json holds the SHA-256 of the original. -->
Phase 6 mostly fulfils C7 and P6.1–P6.6, but I found four gaps and the verdict is CHANGES_REQUESTED. Local consent, the concurrent cap, isolation, honest exits and the import all hold up. I didn't run the test suite or the F1/F2 repros because this session was read-only; F3 and F4 I ran in memory. All 23 files match the SHA-256 values in the brief. Line numbers are in `skills/coders/scripts/coders_tool.py`; the two plugin copies are identical to it.

## 1. Findings

**F1 (hardening, but it undermines the P6.5 measurements). Lines 994–1010.** In round 1 the supervisor's test runs after `git add -A`, inside the trial tree. In a follow-up, round 2's scope gate (`codex_gate.py`, via `ls-files --others`) sees any untracked file that test created, and round 2's `add -A` puts those files in the patch.
- **Consequence:** a follow-up can be recorded as `scope-refused` (outside the allowlist, or over the line budget) because of the supervisor's own test. The patch also picks up test output such as `__pycache__` (without `-B`) or `.coverage`.
- **Why the tests miss it:** the fixtures run `python -B verify.py`, which writes nothing.
- **Repro (not run):** use the `retry` fixture mode with `--test '["sh","-c","echo x > artifact; python3 -B verify.py"]'`. Round 2 should come out `scope_exit=1`, `scope-refused`.

**F2 (hardening). Lines 929–949 and 969.** `trial_process` stops the coder only on a timeout. The coder runs in its own session, so Ctrl-C reaches only the supervisor.
- **Consequence:** the private tree is deleted while the provider CLI keeps running as an orphan, still spending. A SIGTERM skips cleanup entirely.
- **Repro (not run):** make the fake `qwen` run `sleep 60`, send SIGINT to the supervisor, and `pgrep -f sleep` still finds it.
- **Fix:** kill the process group on any exception, not just a timeout.

**F3 (completeness). Lines 1126 and 1135.** Old, unmeasured trial rows count in the success denominator. One old accepted row plus one new accepted row reports `1/2 (50.0%)`, which counts an unknown test result as a failure. They should either stay out of the denominator, or the rate should be over measured runs only.

**F4 (hardening). Line 991 and `measured_outcome`.** Any nonzero exit from the scope gate is recorded as `scope-refused`, including exit 2 when the gate itself errors. `measured_outcome(0, 2, "not run")` returns `scope-refused`, so a broken gate is blamed on the coder. A related style point: a missing coder executable is recorded as exit 127, but a missing test is recorded as `"not run"`.

## 2. What I checked and found true
- **Local consent:** only an untracked local file can enable trials; the team file's `[trials]` table is dropped. With no local table there is no selection, reservation or evidence.
- **Defaults:** primaries default to `codex`, `every` to 0 (on request only), the cap to 3. Selection uses the task id's SHA-256 modulo `every`, and `--request` bypasses only that sampling.
- **Concurrent cap:** reservations live in a SQLite file in the shared Git directory and are taken before launch. Imported history, including old rows, counts against the cap, and a retry after an interruption is refused.
- **Isolation:** each trial gets a fresh repository with hooks disabled. Commits and branches the coder makes stay out of the primary checkout.
- **Import:** it checks the result's location, digests and round order, then writes all rounds at once and is safe to repeat. The primary-round report reads only primary rows, so a trial can't change primary metrics. That supports the second half of C1.
- **C1's record:** it says openly that the live run used different script bytes (`8ac961f…`) from the committed ones (`468d6c…`).
- **Standing check:** I tried the numstat parsing, the `-m`/`--model` scan, the hex and model patterns and the evidence-folder naming against inputs the fixtures lack. None broke.

## 3. What I could not check
- The full test suite and the F1/F2 repros.
- The live Qwen run's before/after state, which comes only from the record. Its captured report shows only the trial table, not the primary rounds table before and after the import.
- The Windows-only branches.

The review is also saved at `<home>/.claude/plans/read-users-nikolaosvasiloglou-github-rep-lovely-balloon.md`.

VERDICT: CHANGES_REQUESTED
