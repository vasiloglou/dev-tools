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
| F1 | Candidate worktree runner can mark a broken phase complete | yes | blocking | fixed | Pending repair commit | Protected phase tool exports the coordinator and its regular-file dependencies from the authority revision before execution. A modified staged wrapper no longer bypasses the gate. |
| F2 | Missing checkpoint reads as enforced in plain takeover | yes | hardening | fixed | Pending repair commit | Preserve an unverified observation and render the missing-report reason. |
| F3 | Abbreviated trusted flag can recurse | yes | hardening | fixed | Pending repair commit | Reject abbreviations and pass the normalized child arguments explicitly. |
| F4 | Phase tool must pass the project test interpreter | yes | hardening | fixed | Pending repair commit | Add --safety-python on advance and complete, with an installed test covering the entry point. |
| F5 | First adoption cannot complete without a nonexistent phase anchor | yes | hardening | fixed | Pending repair commit | Permit a cumulative trial where the target and base had no enabled policy. Protected phases still require their original anchor. |
