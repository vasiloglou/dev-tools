# PR #78 round six

Claude approved 3660b2d. Both round-five blockers are fixed and verified.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Large lazy-import workloads multiply helper contexts | yes | hardening | deferred | — | Both 30-by-40 fixtures exit 2 on the documented bound. Parent completes. Revisit with a concrete maintainer use case under D4. |
| F2 | Replaying a wide caller increases analysis time | yes | hardening | deferred | — | The 900-call fixture took 3.18s against 0.38s on the parent. Both stop on the same incomplete GND witness. |

All 76 focused tests and seven published commands exited 0. Five witness rows matched. The earlier hardening findings remain deferred.
