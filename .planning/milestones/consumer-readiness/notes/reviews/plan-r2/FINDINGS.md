# Findings ledger · second plan review

Compared the text at 412b7b04 with the cited files. The reviewer confirmed all nine initial blockers were repaired. Changes at 75950e11 amend only the plan. The first spec gate must settle narrower cases before implementation.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Real audit dependency | yes | hardening | fixed | 75950e11 | P2 now explicitly blocks phase 3 without an approved roster. Test withheld imports separately. |
| F2 | Unspecified comparison at close | yes | completeness | fixed | 75950e11 | G7 requires totals and a sweep question. A missing pair refuses close. Needed now to bind the question before the gate. |
| F3 | Unknown inherited handler | yes | hardening | fixed | 75950e11 | C26 lacked a recovery path. G5 adds scoped client evidence and timing controls. Phase 1 must key the recovered case. |
| F4 | Disabled delivery | yes | completeness | deferred | — | setup.py selects disabled but the envelope omits it. Phase 1 gate must specify inapplicability and key it. |
| F5 | Partial C2 key | yes | completeness | deferred | — | Withholding delivery and local permission affects several rows. Phase 1 gate must add provider, attribution and comparison expectations. |
| F6 | Repeated prompt on refusal | yes | hardening | fixed | 75950e11 | G5 now measures a scoped refusal with zero output and checks mandatory entry separately. |
| F7 | Stale index and corpus links | yes | completeness | deferred | — | The old index hashes match b155b400. Refresh at the plan and phase 1 gates with the current corpus status. |
| F8 | Missing legacy and observer cases | yes | completeness | deferred | — | Phase 1 gate must cover explicit false, a declined sync unit and an old observer outside the delivery. |
| F9 | Python below 3.11 | yes | hardening | deferred | — | install.py refuses before parsing. Use dvt-python for phase 1 corpus and spec commands. |

## Convergence

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Claude | 16 | 0/16 | 9/16 | blocking | CHANGES_REQUESTED |
| 2 | Claude | 9 | 4/9 | 0/9 | hardening | CHANGES_REQUESTED |

F3, F5, F6 and F7 concerned the first repair. Counts fell. Five of nine were completeness findings. Stop on that majority and the two-call cap. Carry the remaining questions to the phase 1 gate and executable tests.
