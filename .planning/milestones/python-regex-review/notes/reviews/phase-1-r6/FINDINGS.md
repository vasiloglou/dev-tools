# Phase 1 review findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A parenthesized name without a value hid an enclosing import | yes | blocking | fixed | de989ea3 | test_regex_review_parenthesized_annotation covers global and enclosing imports. CPython 3.11.18 executed the assignments in both subscript examples, so those claims were rejected. test_regex_review_expression_bindings preserves those controls. |
| F2 | Postponed annotations containing assignment expressions hid calls | no | blocking | rejected | | CPython 3.11.18 raised SyntaxError on compilation with postponed annotations. Parsing an AST alone does not establish that the program can run. |
