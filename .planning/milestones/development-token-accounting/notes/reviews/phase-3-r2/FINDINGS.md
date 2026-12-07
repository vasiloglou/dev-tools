# Findings ledger: phase-3-r2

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
| F1 | Failed summary duplicates native usage | yes | blocking | fixed | phase 3 record | Verified session summary overlaps inside the run's interval independent of process exit. The failed review regression checks totals. |
| F2 | Parent's native response can be relabeled as child | yes | hardening | fixed | phase 3 record | Reject equal parent and child identities before ingestion. |
| F3 | Late child and unmatched lifecycle events are silent | yes | hardening | fixed | phase 3 record | Retain safe run-level or worktree-level reasons without inventing usage. |
