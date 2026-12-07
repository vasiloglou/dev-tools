# Phase 4 review supplement

The [Phase 4 record](../005-phase-4.md) and its ledgers retain their original bytes. This supplement records the convergence calculation and the review observation those ledgers omitted.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdict |
|---|---:|---:|---:|---:|---|---|
| Phase 4 r1 | 1 | 3 | n/a | 1 / 3 | blocking | Changes requested |
| Phase 4 r2 | 1 | 2 | 0 / 2 | 1 / 2 | blocking | Changes requested |

The same-seat count fell from 3 to 2. Round two's missing-identity diagnostic already occurred in the original join, and the missing-engine launcher fallback predated Phase 4. Neither finding was introduced by the first repair. The two-round budget ended after round two. Final repairs were tested before Phase 4 closed, and their diagnostic classification was checked again at milestone close.

| Original observation | Reproduced | Class | Disposition | Evidence |
|---|---|---|---|---|
| Phase 4 r1 and r2, S1. An unrelated root's gap could qualify a target as unresolved. | Yes, in a synthetic report. | Hardening | Deferred to the analyzer maintainer if a future change allows multiple contributing roots in a scenario report. | Both reviews explain the single-root public scenario boundary. The current report binds the invocation and its unfiltered forward query. |
