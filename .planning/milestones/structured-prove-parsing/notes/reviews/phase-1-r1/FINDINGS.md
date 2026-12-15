# Findings ledger: phase-1-r1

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
| 1 | Missing colon after quoted name bypasses required checks or loses pin attribution | yes | blocking | fixed | 7e325d0d | test_prove_damaged_selector and test_prove_damaged_pin |
| 2 | Doubled opening delimiter loses controlled names | yes | blocking | fixed | 7e325d0d | Both malformed-key regressions include doubled quotes |
| 3 | Invalid settings remain visible or evade duplicate diagnosis | yes | hardening | fixed | 7e325d0d | test_prove_invalid_field_view |
| 4 | Invalid inheritance pin mislabels a later good fault pin | yes | hardening | fixed | 7e325d0d | test_prove_distinct_pin_errors checks both orders |
| 5 | Direct challenge check raises a trial path error for invalid settings | yes | hardening | fixed | 7e325d0d | test_prove_challenge_direct |
