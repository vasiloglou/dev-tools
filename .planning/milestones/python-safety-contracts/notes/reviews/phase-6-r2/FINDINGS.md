# Findings ledger: phase-6-r2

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
| F1 | Trusted recovery in the shorter rename fixture requires a protected runner | yes | blocking | fixed | 4bdb131 | The guide provides preparation on the disposable base before begin and distinguishes the repository’s shorter fixture. Verified a live repair with the trusted runner installed and staged watched bytes. |
| F2 | Target must match the recorded ref string and the fetch operand needs expansion | yes | hardening | fixed | 4bdb131 | Use TARGET and ORIGINATING_CHECKOUT variables with exact guidance. |
| F3 | Milestone and phase workflows were described together | yes | completeness | fixed | 4bdb131 | Label dvtp automatic phase state and dvtm explicit commands. |
| F4 | Overview overstates the advisory marker | yes | completeness | fixed | 4bdb131 | Overview refers to completed queries. Detailed troubleshooting explains the incomplete form. |
