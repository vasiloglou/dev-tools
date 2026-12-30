# Findings ledger: phase-3-r4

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
| F1 | Nested calls on one stack count as positive overlap | yes | blocking | fixed | 896191b54f37 | Reproduced on beast-3 in assign and through the recorder. Regression: test_only_outermost_entry_counts. |
| F2 | The dependency search does not end on valid evidence | yes | blocking | fixed | 896191b54f37 | RecursionError reproduced. Regression: test_dependency_with_call_across_handover and test_assignment_against_brute_force. |
| F3 | Reporter windows and forged code identity are unstated limits | yes | hardening | fixed | 896191b54f37 | Confirmed by reading. Both guides, both pages and the plan template state the limits and the reviewer duty. |
| F4 | The gaps_found change has no case | yes | completeness | fixed | 896191b54f37 | Regression: test_gap_draft_without_plan_set. The change repairs test_legacy_unicode_phase_retains_transition_and_explicit_check_behavior, which this milestone broke. The phase record names it. |
