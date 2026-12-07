# Findings ledger: phase-1-r2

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
| F1 | Claude conflicting phase or price silently depends on input order | yes | blocking | fixed | phase 1 record | Compare material terminal metadata and check opposite input orders. |
| F2 | Conflicted Codex segments hide dropped events and fork gaps | yes | blocking | fixed | phase 1 record | Emit quarantine issues and refuse lineage from quarantined origins. |
| F3 | Missing terminal values are labeled full observations | yes | hardening | fixed | phase 1 record | Report unavailable and partial evidence separately. |
| F4 | Declared model can be priced | yes | hardening | fixed | phase 1 record | Model declaration stays unpriced. |
| F5 | Resolved worktree and aliased cwd can disagree | yes | hardening | fixed | phase 1 record | Reproduced with a disposable alias and resolved both sides. |
