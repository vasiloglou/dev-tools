# Findings ledger: phase-4-r2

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
| F1 | Join loses diagnostics before a lane binds its identity | yes | blocking | fixed | f5a45c4eee9f0f9691f4b1590a6937b48e3fca0f | test_join_preserves_diagnostics_for_unbound_lanes covers both lanes. |
| F2 | Missing engine executable lacks a typed failure | yes | hardening | fixed | f5a45c4eee9f0f9691f4b1590a6937b48e3fca0f | test_console_full_report_joins_independent_lanes invokes the missing executable. |
