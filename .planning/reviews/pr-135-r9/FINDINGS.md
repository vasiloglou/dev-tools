# Reproduction at 228f8904

The four numbered findings and both additional cases reproduced before the repair. The review covered the Git diff outside .planning plus the four phase specs. The two additional cases concern commented, quoted branch registrations and unsuccessful Claude events.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Adjacent phase tool overrode project index | yes | blocking | fixed | 18ca3fcb | test_pr135_standalone_index checks project and fallback selection with and without phase delivery. |
| 2 | Escaped openers and indented span continuations suppressed imports | yes | blocking | fixed | 18ca3fcb | test_pr135_code_spans exercises a single escaped backtick in a run and a continued paragraph. |
| 3 | Nested list code fence reported as unclosed | yes | blocking | fixed | 18ca3fcb | test_pr135_code_spans includes a nested bullet below an ordered list. |
| 4 | Full-tree sync lost a directory reference | yes | blocking | fixed | 18ca3fcb | test_pr135_sync_roots checks the milestone review manual and phase tool target. |
| A | Quoted registrations with comments lost branch authority | yes | hardening | fixed | 18ca3fcb | test_pr135_roadmap_lifecycle checks denial on a registered branch with a stale plan. |
| B | Failed Claude events could be treated as evidence | yes | hardening | fixed | 18ca3fcb | test_pr135_denial_signal exercises failure outcome, nonzero exit and wrong subtype. |
