# Phase 1 first review

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Git colors hide growth | yes | blocking | fixed | phase-1-r2 input | Both color settings failed before disabling color. |
| F2 | Python 3.12+ drops literal lines of f-strings | yes | blocking | fixed | phase-1-r2 input | Named token families retain literal lines. |
| F3 | Comment-only declaration and wrong owner | yes | hardening | fixed | phase-1-r2 input | Require overlap with removed code and report the enclosing owner of the overlap. |
| F4 | Untouched duplicate arms emit obligations | yes | hardening | fixed | phase-1-r2 input | Skip unchanged AST definitions before arm pairing. |
| F5 | Repeated qualified definitions refuse the comparison | yes | hardening | deferred | — | Delegated ruling under the approved phase 1 diagnostic option. Surface the ambiguous name. Pin refusing behavior for a property setter. Distinguish classifier ambiguity from snapshot limitations during phase 2. |
| F6 | Directory exclusions select descendants | yes | hardening | fixed | phase-1-r2 input | Compare path components against exclusion globs. |
| F7 | Conflicted phase-base merge loses diagnostic | yes | hardening | fixed | phase-1-r2 input | Preserve merge-tree diagnostics on stdout. Conflict fixture checks path. |
| F8 | Local installation omits classifier | yes | blocking | fixed | phase-1-r2 input | Include runtime companion and verify installed bytes. |
| F9 | Missing phase 1 test cases | yes | completeness | fixed | phase-1-r2 input | Exercise CLI exits, class deletion, ambiguous move, nested ownership, Git config, scope, and immutable comparisons. |

Round budget is two reads unless a verified blocker needs a further repair. One independent Claude reviewer. Full suite reserved for close.
