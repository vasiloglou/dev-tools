# Findings ledger: phase-2-r1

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
| F1 | Opaque effects left stale argv | yes | blocking | fixed | 263e6e498e5a0ee954f98a720138ca58777a9e33 | test_console_opaque_effects_invalidate_argv |
| F2 | Writing a global sys alias left stale argv | yes | hardening | fixed | 263e6e498e5a0ee954f98a720138ca58777a9e33 | test_console_opaque_effects_invalidate_argv |
| F3 | Writes through sys.__dict__ left stale argv | yes | hardening | fixed | 263e6e498e5a0ee954f98a720138ca58777a9e33 | test_console_opaque_effects_invalidate_argv |
| F4 | setattr could shadow the loader without invalidating it | yes | blocking | fixed | 263e6e498e5a0ee954f98a720138ca58777a9e33 | test_literal_import_does_not_use_stale_module_or_loader |
| F5 | Helper writes and explicit import-cache mutation left literal modules stale | yes | completeness | fixed | 263e6e498e5a0ee954f98a720138ca58777a9e33 | test_literal_import_does_not_use_stale_module_or_loader |
| F6 | A regular file named src changed pinned defaults | yes | completeness | fixed | 263e6e498e5a0ee954f98a720138ca58777a9e33 | test_pinned_console_default_ignores_a_regular_file_named_src |
