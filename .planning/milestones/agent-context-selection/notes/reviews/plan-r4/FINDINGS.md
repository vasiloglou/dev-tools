# Plan round 4

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Failure with incomplete data has two decisions | yes | blocking | fixed | 346fc5b8c66d988bdbd5d4015aefc51f88535654 | See the slot, baseline and correctness cases in plan-sweep.md. Separate rejection and numerical coverage. |
| 2 | Threshold impossible on short histories | no | hardening | rejected | — | No measured bound on output or retries supports impossibility. Preserve workload and require positive and negative decision controls before C3. |
| 3 | C2 freeze precedes a required input | yes | blocking | fixed | 346fc5b8c66d988bdbd5d4015aefc51f88535654 | C2 cannot know R3. Bind integration at C3 entry and block incompatible inputs. |

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 4 | Gemini | 3 | 3/3 | 2/3 | blocking | changes requested |

See plan-r3 for the prior rows. The three findings target the repaired failure logic, workload and freeze. Gemini totals went from five to three. Stop by the repair ratio and three completed reviews.
