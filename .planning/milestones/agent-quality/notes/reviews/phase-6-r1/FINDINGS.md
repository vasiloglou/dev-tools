# Findings ledger: phase-6-r1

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
| F1 | A supervisor test could create an artifact whose path and lines were charged to a corrective round | yes | blocking | fixed | a7c8895 | test_trial_retry_excludes_test_side_effects failed on the received implementation. Scoring in a separate copy preserved the coder tree, and the final patch excluded the test output. |
| F2 | An interrupt could leave a provider running after the supervisor exited | yes | blocking | fixed | a7c8895 | test_trial_interrupt_stops_child reproduced live fixture PIDs after SIGINT and SIGTERM. The repaired supervisor reaped the active POSIX child group and removed the private tree for both signals. SIGKILL cannot be handled. |
| F3 | Unmeasured legacy runs diluted the measured success rate | yes | completeness | fixed | a7c8895 | test_trial_success_denominator_excludes_unmeasured covers an undefined 0/0 and then a measured 1/1 within two historical runs. |
| F4 | A broken scope gate was reported as a coder refusal | yes | hardening | fixed | a7c8895 | test_trial_scope_gate_error_is_not_a_refusal supplies exits 1 and 2 with no valid scope measurement. Both produce scope-error and a test exit of not run. A missing coder executable now also records not run. |

All six focused regression cases failed before the repairs and passed afterward. The trial corpus including these controls returned 16 passing cases. The independent opinion covers 8eb4b6e. A separate offline replay through the repaired runner used the original base, patch and brief digest. The review helper sanitized one reviewer-local absolute path. Windows process-group behavior was not exercised.
