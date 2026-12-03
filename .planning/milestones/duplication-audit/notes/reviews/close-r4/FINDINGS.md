# Findings ledger: close-r4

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
| F1 | Earlier close briefs name preliminary matrix targets | yes | completeness | fixed | 512cd96 | matrix-target.md supersedes the earlier targets and pins the exact reviewed test and product tree. The definitive close record supplies the observed results. |
| F2 | Two-test transcript omitted the command and revision | yes | completeness | fixed | 512cd96 | The repeat at the reviewed SHA records the exact selection, original output and exit in evidence/final-focused.txt. |
