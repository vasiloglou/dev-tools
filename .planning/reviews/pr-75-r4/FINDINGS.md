# Findings ledger: pr-75-r4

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
| F1 | A deep but parseable Python expression exceeded the inventory walker's recursion depth | yes | hardening | fixed | 92d702f | The failing 1,200-term source now yields both qualified definitions and its module row. The six-case focused regression exited 0. The independent approval covers 05c647d, before this repair. |
| Style | Future NUL-output flag spellings could miss binary-mode Git handling | no | completeness | rejected | — | All current NUL-output callers use the two recognized spellings. No present failing input was identified. |
