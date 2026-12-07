# Findings ledger: plan-r6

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
| F1 | Hosted observation has no named owner or record | yes | hardening | deferred | — | Phase 6 spec and close name the release maintainer as owner and retain the pending hosted check as a post-merge follow-up. |
| F2 | Earlier findings need the delegated plan record | yes | hardening | fixed | Pending record commit | 004-plan.md binds reviewed bytes and gives the historical revision and archive for older digests. |
| F3 | Seeded walkthrough needs a retained recipe | yes | hardening | deferred | — | Phase 4 must retain its seeded scenario as a replayable test or fixture. Phase 5 verifies the example can be regenerated on the adopter. |
