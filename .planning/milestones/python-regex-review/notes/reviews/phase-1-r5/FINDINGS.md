# Phase 1 review findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Comprehension target expressions skipped | yes | blocking | fixed | 29da2c25 | test_regex_review_generator_targets exercises the first and later targets before filtering. |
| F2 | Chained comparison treated as unconditional | yes | blocking | fixed | 29da2c25 | test_regex_review_expression_order and test_regex_review_expression_bindings cover skipped operands and writes on continuing paths. |
| F3 | Augmented assignment evaluated the value first | yes | blocking | fixed | 29da2c25 | test_regex_review_expression_order covers target evaluation before the value and name stores after it. |
| F4 | Dictionary keys evaluated before earlier values | yes | blocking | fixed | 29da2c25 | test_regex_review_expression_order checks interleaving and unpacking. test_regex_review_flag_evaluation checks related argument order. |
