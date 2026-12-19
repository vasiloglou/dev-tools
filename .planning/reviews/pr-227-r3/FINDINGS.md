# Findings ledger: pr-227-r3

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
| F1 | an array or object dvt-obligation ID raises TypeError out of status | yes | blocking | fixed | 187ead95 | test_plan_triage_declared_obligations ({"id":[]} and {"id":{}} authorize no declared ID) |
| F2 | a moved marker-selected draft makes status skip the plan ledger checks | yes | hardening | deferred | | Predates PR 227 (plan_subject needs the file on disk on origin/main too); target: a follow-up issue, filed on the owner's approval |
| F3 | status calls a retained citation unauthorized when the reviewed bytes are unavailable | yes | hardening | fixed | 187ead95 | test_plan_triage_status_reads_the_reviewed_obligations (only "cannot verify obligations" is reported) |
