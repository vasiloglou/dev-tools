# Findings ledger: pr-227-r4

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
| F1 | a declared ID with surrounding spaces cannot be cited, since ledger cells are stripped | yes | hardening | fixed | 886736fb | test_plan_triage_declared_obligations ("list " is authorized as list; a stripped duplicate refuses) |
| F2 | a declaration nested past the JSON recursion limit raises RecursionError out of status | yes | hardening | fixed | 886736fb | test_plan_triage_declared_obligations (100000-deep array ID authorizes no declared ID) |
