# Findings ledger: phase-4-r1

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
| F1 | A version 1 phase that is still open can complete without outcome evidence when an earlier release attested it | yes | hardening | open | — | The candidate refuses to start or attest a version 1 phase. Only a phase started and attested by 0.3.21 to 0.3.26, or by hand, reaches the branch. The upgrade guide tells users to finish such work on its original release. |
| F2 | The replay case runs only on history the candidate wrote for itself | yes | completeness | open | — | Use the real 0.3.26 writer. |
| F3 | Nothing reads the mark that says no report was judged | yes | hardening | open | — | Show the unjudged outcomes in the completion and close output. |
| F4 | Three weaker diagnostics in the parallel tests | yes | completeness | open | — | The cases still fail and are named. |
