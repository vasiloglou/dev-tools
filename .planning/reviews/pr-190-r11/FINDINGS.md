# Findings ledger: pr-190-r11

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
| F1 | List-nested headings change the plan finding count | yes | blocking | fixed | 46030bfc | On beast-3 both installed helpers returned only 1 for input A and 1, 2 for input B with either list marker. No declarations restored the missing ID. The ledger can therefore omit a real finding or require an invented one. Regression coverage in `test_pr190_round11_headings`. |
| F2 | Punctuation after a bold section label hides the numbered findings | yes | blocking | fixed | 46030bfc | Both plugins returned no numbers or declarations for the colon example on beast-3. Removing only the colon returned 1. The documented form fails to supply a valid finding to plan_rows for a changes-requested verdict. Regression coverage in `test_pr190_round11_headings`. |
| F3 | Roadmap argument hint omits status and resume | yes | completeness | open | | Both installed hints on line 4 list preview and run only, although line 58 documents both additional modes. Same as round 8 F4. No interactive menu was tested. |
