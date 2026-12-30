# Findings ledger: pr-338-r2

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
| F1 | A one-line arm counts as exercised when only its header ran | yes | blocking | fixed | b87f26fa | test_header_line_does_not_exercise_its_arm, five inputs, failed before the repair |
| F2 | The model certifies an obligation the gate refuses when a supplied scenario fails | yes | hardening | fixed | b87f26fa | test_unreached_removal_is_reported_without_a_replay now checks missing and policy_proofs |
| F3 | A missing disposition is reported as code that never ran | yes | completeness | fixed | b87f26fa | test_missing_disposition_is_named |

The reviewer's style note on zero-width spaces in a reason was not acted on. It names no failing input, and a reviewer reads the reason in the diff.

The repairs are unreviewed. The owner allows one review round per pull request and asked for the findings to be fixed and the pull request merged.
