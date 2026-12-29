# Findings ledger for PR #78, round 2

Verified at 9a2195a against the previous public head 3879200.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Stale global callback after module-level literal loop | yes | blocking | open | — | Reproduced for assignment in the loop body and for the loop target. Runtime called other. The CLI returned helper with no gaps and labeled other outside modeled paths. Local callback regressions now pass. |
| F2 | Dead call after an exit makes the root incomplete | yes | hardening | open | — | Five controls involving if, try and literal for exited 2. All five exited 0 on 3879200. |
| F3 | Literal-loop transfer or unpacking makes a query incomplete | yes | hardening | open | — | Continue, break inside a nested while, and a starred item each exited 2, previously 0. |

The initial round's F2 through F5 remain deferred by the owner.
