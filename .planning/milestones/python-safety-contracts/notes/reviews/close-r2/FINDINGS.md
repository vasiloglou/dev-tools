# Findings ledger: close-r2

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
| F1 | First close round’s outdated reach report needed a historical label | yes | completeness | fixed | c41a27c | Verification index explicitly identifies the report used in round 1 and links the active close report. |
| F2 | The exact prior digest guard needed a modified-file negative control | yes | hardening | fixed | c41a27c | A disposable older install with one byte changed refused with exit 2. The locally edited checker and Git head were preserved and no policy was published. |
