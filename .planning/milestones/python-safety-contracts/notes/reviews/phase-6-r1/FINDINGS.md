# Findings ledger: phase-6-r1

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
| F1 | The guide lacked an explicit correction and separate runnable repair test | yes | blocking | fixed | 44f9226 | Added the staged correction using a byte change from the base and the exact integration test node. |
| F2 | Recovery commands launched code from the receiving checkout | yes | blocking | fixed | 44f9226 | Use the outside release with --trusted for recovery and replay. Describe takeover’s inside-project dependency when it falls back. |
| F3 | Inspection reads HEAD and must use the same interpreter | yes | hardening | fixed | 44f9226 | State HEAD versus staged selection and pass the selected interpreter to both modes. |
| F4 | Selection and mode tables lacked authority rules | yes | completeness | fixed | 44f9226 | Document new contract timing and protected target movement before trial. |
| F5 | Incomplete advisory report lacks the advisory marker | yes | completeness | fixed | 44f9226 | Explain success metadata and exit 2 query errors. |
| F6 | Intro counted three examples and listed four | yes | completeness | fixed | 44f9226 | Correct the total. |
