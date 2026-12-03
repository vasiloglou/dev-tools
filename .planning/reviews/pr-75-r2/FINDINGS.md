# Findings ledger: pr-75-r2

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Git links could not be audited | yes | blocking | fixed | 7f0477c | The legal-path test prepares and validates file rows for a dangling symbolic link and a submodule without dereferencing either. |
| F2 | New members of fixture directories blocked re-lock | yes | blocking | fixed | 7f0477c | The re-lock test adds fixtures under tests/fixtures and under a declared oracles directory. Configured product roots and planning inputs remain protected. |
| F3 | POSIX directory named x: rejected | yes | hardening | fixed | 7f0477c | The audit test checks x:/y.py through the actual Git inventory. |
| F4 | Retrying interrupted acceptance after an approved re-lock refused the new phase head | yes | hardening | fixed | 7f0477c | A pending acceptance now verifies the reviewed tip and all subsequent movement before publishing the original receipt. The regression checks both receipt bytes and the preserved phase head. |
| Style-1 | Missing helper hint referenced the old example | yes | completeness | fixed | 7f0477c | The error now names the complete skill and plugin delivery routes. |
| Style-2 | Existing decision rows cannot be rewritten on the phase branch | yes | hardening | rejected | — | Existing rulings stay intact. Add a separate approved decision before the re-lock. No draft approval edit is required by that route. |
