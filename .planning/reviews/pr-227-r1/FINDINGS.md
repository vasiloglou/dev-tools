# Findings ledger: pr-227-r1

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
| F1 | status falls back to disk bytes that fail the brief's digest | yes | hardening | fixed | fecb39d9 | test_plan_triage_status_reads_the_reviewed_obligations (brief head unavailable: "cannot verify obligations") |
| F2 | an incomplete or duplicate-field declaration authorizes an addition | yes | blocking | fixed | fecb39d9 | test_plan_triage_declared_obligations (declarations obligation_map refuses authorize no declared ID) |
| F3 | a fenced O-numbered row authorizes an addition | yes | hardening | fixed | fecb39d9 | test_plan_triage_declared_obligations (fenced O73 and O74 excluded) |
