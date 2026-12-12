# Phase 3 round one

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Explicit refusal counted as missing stale-edit telemetry | yes | blocking | fixed | f3feac27 | Invalid answer on independent-1-routed returned worker_output and no stale count. Total was 40 in the paired fake. Exercise observed failures and missing telemetry separately. |
| F2 | Nested provider code hid a quota message | yes | blocking | fixed | f3feac27 | responseStreamFailed with HTTP 400 and insufficient_quota produced turn_failed with halt false. Require conservative provider rejection. |

Reproduced offline after the trial. Neither path occurred in the 18 reservations. Replaying the saved summary after repair yielded identical bytes. Initial review covers aa6afc2c only. The continuation amendment changed qualification before the independent fixture.
