# Findings ledger: phase-1-r1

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
| F1 | Committed contract deletion permits legacy reinitialization | yes | blocking | fixed | Phase 1 repair tree in phase-1-r2/brief.json | The checker consults Git history for removed evidence. The committed-removal test covers both upgrade and completed reads. |
| F2 | Prior legacy plans acquire a new hard transition prerequisite | yes | blocking | fixed | Phase 1 repair tree in phase-1-r2/brief.json | Gate skips grandfathered bytes while explicit checks preserve existing reuse diagnostics. |
| F3 | Insufficient downstream coverage for A–N | yes | blocking | fixed | Phase 1 repair tree in phase-1-r2/brief.json | New tests exercise archive, gap upgrade, earlier-wave producer, conflict, legacy override, simultaneous registrations, generated plugin and out-of-order lifecycle. |
| F4 | AST line and captured excerpt differ on form feeds | yes | hardening | fixed | Phase 1 repair tree in phase-1-r2/brief.json | Split on physical source newlines. A downstream receipt asserts the exact definition. |
| F5 | Legacy upgrade mishandles Unicode folder names | yes | hardening | fixed | Phase 1 repair tree in phase-1-r2/brief.json | Git lists NUL-delimited paths in the upgrade test. |
| F6 | Malformed declarations lack a useful diagnostic | yes | hardening | fixed | Phase 1 repair tree in phase-1-r2/brief.json | Backtick-wrapped JSON is supported. Malformed adds names the task and field. A missing candidate names the unit. |
| F7 | Repeated validation and refactoring suggestions | yes | completeness | fixed | Phase 1 repair tree in phase-1-r2/brief.json | Advance passes checked receipts into publication. Factored settings discovery and excluded globs from literal module detection. Kept the separate immutable publisher because rehearsal_store replaces its destination. Other suggested rearrangements had no demonstrated impact. |
