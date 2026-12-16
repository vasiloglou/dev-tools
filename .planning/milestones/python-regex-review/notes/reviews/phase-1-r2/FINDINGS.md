# Phase 1 review findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Loop transfers skipped finally bindings | yes | blocking | fixed | bc6da7f3 | test_regex_review_transfer_imports, test_regex_review_transfer_shadowing and test_regex_review_nested_transfers exercise break, continue, overridden destinations and shadowing. test_regex_review_finally_visits verifies one visit per cleanup. |
| F2 | Sequential exception groups lost prior imports | yes | blocking | fixed | bc6da7f3 | test_regex_review_transfer_imports and test_regex_review_nested_transfers retain earlier except* bindings. test_regex_review_transfer_shadowing checks mutually exclusive ordinary handlers. |
