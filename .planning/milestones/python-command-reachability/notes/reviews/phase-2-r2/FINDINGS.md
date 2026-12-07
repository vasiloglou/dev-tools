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
| F1 | Indirect writes could leave a stale module witness | yes | blocking | fixed | 4a5a25f9ac544947eb90bf6d052e9af96e9f04e4 | test_literal_import_refuses_indirect_import_state_changes |
| F2 | Indirect writes could leave a stale loader | yes | blocking | fixed | 4a5a25f9ac544947eb90bf6d052e9af96e9f04e4 | test_literal_import_invalidates_loader_after_cross_module_patch |
| F3 | A source-directory symlink has different defaults in the working tree and the pinned view | yes | completeness | rejected | — | The pinned Git view deliberately reads regular files. The reference now names the boundary and the explicit source-directory option. |
