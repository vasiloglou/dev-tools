# PR #78 round four findings at 5d200bc

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Class-body locals become function globals at an initializer call | yes | blocking | open | — | Runtime calls helper. The current CLI reports other, zero gaps and helper outside modeled paths. The parent head reports helper. |
| F2 | Irrelevant top-level assignments multiply contexts | yes | hardening | deferred | — | A 31-function call chain invoked 40 times completed on the parent. HEAD returns incomplete at lib:f24. Revisit on a concrete maintainer use case. |
| F3 | A callback during a circular import reads the completed module namespace | yes | blocking | open | — | Runtime calls helper. Both reviewed heads report other with zero gaps. |

Round three F3's original fixture is repaired at 5d200bc. Round three F1 and F2 and round one F2–F5 remain deferred by the owner.
