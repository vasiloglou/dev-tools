# Findings ledger: phase-2-r3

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
| F1 | Reapproval without intermediate gap commit leaves the first pointer active | yes | blocking | open | — | The approved-status loop retains set A after the documented direct reapproval of set B. The released test_approved_phase_can_register_added_plan_and_finish commits the final transition. |
| F2 | Legacy notes restricted from approval instead of wave boundaries | yes | hardening | open | — | roadmap_stage_plans calls check_context_append before the legacy declaration guard, even for pre-wave corrections. |
| F3 | Missing negative controls for retained approvals | yes | completeness | open | — | Only the append and checkout controls exist. The stale pointer check matches any objective evidence failure. |
