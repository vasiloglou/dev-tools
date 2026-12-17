# Findings ledger: pr-190-r15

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
| F1 | A numbered heading overrides its explicit finding ID | yes | blocking | fixed | 0521970c | Both installed check_ledger helpers on beast-3 accepted only F1 for the heading “1. F2: Missing validation” and accepted F1, F2 for the F1, F1a example. Mixed IDs must leave the answer unresolved under docs/milestone.html lines 918–920. Regression coverage in `test_pr190_round15_mixed`. |
| F2 | Mixed space and tab indentation drops a finding | yes | blocking | fixed | 0521970c | Both installed helpers accepted only the incomplete F1 ledger for one, two or three spaces followed by a tab before x = 1 and a dash separator. With just a tab both required F1 and F2. Regression coverage in `test_pr190_round15_indent`. |
| F3 | Argument hint omits status and resume | yes | completeness | open | | Both installed SKILL.md files list preview and run at line 4 and document status and resume at line 58. Same as round 11 F3. No menu was tested. |
