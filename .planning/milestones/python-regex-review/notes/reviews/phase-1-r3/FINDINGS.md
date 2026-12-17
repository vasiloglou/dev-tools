# Phase 1 review findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Suppressed exceptions lost possible imports and suite transfers reached dead calls | yes | blocking | fixed | 90efca0c | test_regex_review_suppression, test_regex_review_suppression_transfers, test_regex_review_suppression_shadowing and test_regex_review_suite_stops cover synchronous and asynchronous contexts, cleanup and match suites. |
