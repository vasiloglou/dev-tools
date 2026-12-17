# Findings ledger: pr-190-r8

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
| F1 | Punctuation after emphasis hides a numbered heading | yes | blocking | fixed | 81cde852 | On beast-3 both installed helpers returned only 1 for each supplied punctuation example. check_ledger accepted F1 alone and rejected the correct F1 and F2 ledger. Regression coverage in `test_pr190_fresh_numbered_boundaries`. |
| F2 | List text before a thematic break changes the finding count | yes | blocking | fixed | 81cde852 | Both providers accepted only F1 when a file bullet and separator preceded F2. Both demanded a spurious F2 after a numbered reproduction instruction followed by the separator. Regression coverage in `test_pr190_fresh_numbered_boundaries`. |
| F3 | A fenced example inside a list changes the finding count | yes | blocking | fixed | 81cde852 | In both providers the four-space fence let an example generate F2. Checks inside the second fence hid the real F2 and the incomplete ledger succeeded. Regression coverage in `test_pr190_fresh_numbered_boundaries`. |
| F4 | The command hint omits status and resume | yes | completeness | open | | Both installed SKILL.md headers and the source show only preview and run. The body documents both commands. Same issue as round 4 F5. No client UI was exercised. |
