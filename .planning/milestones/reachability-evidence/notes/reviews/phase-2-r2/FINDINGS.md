# Phase 2 second review

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Exact rename can disguise an unchanged replacement | yes | blocking | fixed | phase 2 record | The focused Git+GND test accepted the unrelated renamed function before repair. Invert the shared exact-rename map when comparing the two definitions. |
| H1 | A change anchor cannot prove semantic equivalence | yes | hardening | deferred | — | Observable base/head scenarios and dispositions support human review. Document as a boundary, not a proof of equivalent behavior for all inputs. |
| H2 | Ambiguous retirement plus replacement | yes | hardening | fixed | phase 2 record | Reject conflicting transition fields including phase_base. |
| H3 | Console-entry extras and whitespace | yes | hardening | fixed | phase 2 record | Compare normalized module and callable references separately from extras. |
| H4 | Local and qualified imports can name the wrong dependency | yes | hardening | fixed | phase 2 record | Collect imports within the subject's lexical scope and use the longest known source module for attribute paths. Conflicting import bindings remain unresolved. |
| H5 | A missing earlier transition yields its rows first | yes | hardening | deferred | — | Earlier phase-base evidence is a prerequisite. The CLI reports the next required rows after those receipts are supplied. |
| H6 | A successful historical transition lacked end-to-end coverage | yes | completeness | fixed | phase 2 record | Exercise both evidence rounds and require both transition and growth rows in the successful result. |
| H7 | Transition schema and certificate boundary missing from adoption docs | yes | completeness | fixed | phase 2 record | Added the transition forms, ordering and certificate reconstruction explanation. |

The second round requested changes to its exact bytes. Its single blocker was then reproduced end to end and repaired. Local regressions and the later close review cover subsequent changes.
