# Plan round 2

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Undefined comparison units in §9 | yes | blocking | fixed | d17b6522 | Both fixtures yield six native/routed comparisons. The draft never says which three count. §9 now separates the three dependent pairs and the three independent pairs. See the arithmetic controls in readiness.md. |
| F2 | Integration-only D1 contradicts R1 | yes | blocking | fixed | d17b6522 | Verify v1, publish v2, edit with v1, repair on v2. Integration alone counts zero where §8 requires one. D1 now requires the edit-time assertion, to be run in R1. Bind D1 to the edit event. |
