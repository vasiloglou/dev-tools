# Findings ledger: plan-r3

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
| F1 | Stale path and wrong worktree missing from scenarios | yes | hardening | deferred | | Add cases to the Phase 1 spec before its gate. |
| F2 | Generated path substitution can break proposed hooks | yes | hardening | deferred | | Add resolved-path checks for both candidate distributions to the Phase 1 spec. |
| F3 | Independent replay sees the answer and covers one case | yes | hardening | deferred | | Keep the scenario inputs in Phase 1 separate from the author's expected dispositions. |
| F4 | Direct skill consumers omitted from tests | yes | hardening | deferred | | Select the coders and plugin tests in Phase 1. |
| F5 | Unrun brief and convergence evidence | yes | hardening | deferred | | Unrun brief moved to notes/unrun-briefs and convergence counted in the plan record. The close rechecks the round inventory. |
| F6 | Overlap with token-tracking close wording | yes | hardening | deferred | | Phase 1 verifies consent wording against the other branch before its final site gate. |
| F7 | Decline wording can imply a local completion path | yes | hardening | deferred | | Phase 1 specifies an explicit skip-setup action with completion pending. |
| F8 | Missing verification selection details and spec links | yes | completeness | deferred | | Complete in Phase 1 before the spec ruling. |
