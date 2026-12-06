# Close review findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | The phase witness lacked its exact replay fixture | yes | blocking | fixed | d1eb89c | The original capture used a separate fixture without the PR witness's seed catalog. Replaying that input at 4a75cf1 produced a1bb2659cae02d38aaf2eb649d1d5360ae56c04d again. The close witness includes its deterministic recipe. Two fresh runs produced byte-identical JSON. |
| F2 | Missing first-time selection was indistinguishable from malformed configuration | yes | blocking | fixed | d1eb89c | The CLI now exits 3 with structured choices. Explicit malformed configuration exits 2 and identifies its input. Inspect and JSON advice return next_actions. |
| F3 | The environment and consent boundary were implicit | yes | completeness | fixed | d1eb89c | Plan ruling 3 selected enable as the single consent action. Invoke it with project Python. The committed PR shell runs the receipt with its virtualenv Python on PATH; the independent receipt-backed enable controls are recorded in the close sweep. |

Local closure also corrected the project's strict inventory of dynamic calls in be4614b. Its exact expectation includes the configured index writer. The independent rereview budget is two total close rounds and stops after the second. Future hardening needs a concrete adopter and an owner.
