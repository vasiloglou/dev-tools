# Findings ledger: phase-3-r3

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
| F1 | Broad delegated gate wording may omit independent comparison | yes | blocking | fixed | 398d16855026 | Both phrases reached plan_approved in both plugins on 2026-12-30. The explicit plan approval control was refused. Third wording gap, so replace the matcher rather than extend it. Closed rule. Regression: delegated_ranges in test_scope_at_close. |
| F2 | Coverage of recovery after intervening progress | yes | completeness | fixed | 398d16855026 | The new control was refused in both plugins, so the guard holds. The missing case is the defect. Regression: the checkpoint case of scope_transition_case in test_scope_at_close. |
| F3 | An intervening phase approval may prevent recovery | yes | hardening | fixed | 398d16855026 | Setup accepted 003-plan.md while check stayed pending in both plugins. The control without the early approval was ready. Regression: the void-receipt and void-checkpoint cases of scope_transition_case in test_scope_at_close. |

## Supervisor observation

The review accepted the evidence contract. A separate run at 7bfe9fb9 then showed that simulated comparisons labeled live were accepted in both plugins and both workflows. The reviewer did not report it. The owner directed the repair. It is specified in phase-3-spec.md under Observed execution.
