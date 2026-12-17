# Phase 1 review findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Comprehension assignment targets hid enclosing imports | yes | blocking | fixed | 0606fa31 | test_regex_review_comprehension_walrus, test_regex_review_walrus_enclosing_bindings and test_regex_review_walrus_shadowing cover enclosing writes and local loop targets. Four regressions failed before the repair. |
