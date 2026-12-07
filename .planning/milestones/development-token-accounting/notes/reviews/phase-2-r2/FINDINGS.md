# Findings ledger: phase-2-r2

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
| F1 | Deleted subdirectory silently hides scope gaps and later valid rows | yes | blocking | fixed | phase 2 record | Preserve valid per-row scope and surface unresolved file and row counts. The deleted-directory fixture failed against the reviewed bytes and exits 0 after the correction. |
| F2 | Routed public model labels are fitted to initial examples | yes | hardening | fixed | phase 2 record | Extend documented public model families and add an independent route-prefix fixture. Opaque aliases stay pseudonymous. |
