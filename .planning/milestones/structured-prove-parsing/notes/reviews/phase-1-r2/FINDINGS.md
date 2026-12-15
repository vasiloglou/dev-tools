# Findings ledger: phase-1-r2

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
| F1 | Unclosed key and missing colon evade selector and pin checks | yes | blocking | fixed | 7d9bbe98 | test_prove_damaged_selector and test_prove_damaged_pin reproduce the unclosed forms. The reader now tracks closure separately. |
| F2 | Recovery truncates complete plain keys containing spaces | yes | blocking | fixed | 7d9bbe98 | test_prove_space_in_metadata and test_prove_space_in_reserved_key distinguish ordinary names from unattributable reserved ones. |
