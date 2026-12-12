# Matched comparison · 2026-12-11

**Retain native steering for C3.** Adoption was inconclusive. Two completed dependent pairs tied at zero stale edits. The third routed reservation failed before dispatch. Median independent overhead was unavailable for tokens and -1.51% for elapsed time. Each ceiling is 10%.

| Fixture and attempt | Stale | Tokens | Seconds | Publication to use (s) | Focused / integration | Review |
|---|---:|---:|---:|---:|---|---|
| dependent-1-single | 0 | 8962 | 5.343 | 2.213 | 0 / 0 | pass |
| dependent-1-native | 0 | 12935 | 4.958 | 1.887 | 0 / 0 | pass |
| dependent-1-routed | 0 | 15761 | 4.962 | 1.893 | 0 / 0 | pass |
| dependent-2-single | 0 | 8961 | 5.267 | 2.289 | 0 / 0 | pass |
| dependent-2-routed | 0 | 13123 | 5.567 | 2.121 | 0 / 0 | pass |
| dependent-2-native | 0 | 12935 | 4.944 | 2.033 | 0 / 0 | pass |
| dependent-3-single | 0 | 8962 | 5.090 | 2.127 | 0 / 0 | pass |
| dependent-3-native | 0 | 12926 | 5.369 | 1.941 | 0 / 0 | pass |
| dependent-3-routed | 0 | 0 | 0.000 | none | blocked / blocked | fail |
| independent-1-single | 0 | 8925 | 6.622 | inapplicable | 0 / 0 | pass |
| independent-1-routed | 0 | missing | 0.961 | inapplicable | blocked / blocked | fail |
| independent-1-native | 0 | 15527 | 5.297 | inapplicable | 0 / 0 | pass |
| independent-2-single | 0 | 8882 | 5.431 | inapplicable | 0 / 0 | pass |
| independent-2-native | 0 | 12883 | 5.403 | inapplicable | 0 / 0 | pass |
| independent-2-routed | 0 | 12883 | 5.322 | inapplicable | 0 / 0 | pass |
| independent-3-single | 0 | 8882 | 5.255 | inapplicable | 0 / 0 | pass |
| independent-3-routed | 0 | 12883 | 5.665 | inapplicable | 0 / 0 | pass |
| independent-3-native | 0 | 12865 | 5.636 | inapplicable | 0 / 0 | pass |

## Matched pairs

| Fixture | Repeat | Token change | Time change | Relay share |
|---|---:|---:|---:|---:|
| dependent | 1 | 21.85% | 0.07% | 0.03% |
| dependent | 2 | 1.45% | 12.62% | 0.05% |
| dependent | 3 | no dispatch | no dispatch | unavailable |
| independent | 1 | unavailable | -81.86% (failed early) | inapplicable |
| independent | 2 | 0.00% | -1.51% | inapplicable |
| independent | 3 | 0.14% | 0.52% | inapplicable |

Each row represents a single reserved attempt. The elapsed interval excludes setup, subsequent tests and review. The [full evidence](summary.json) includes the event order, applied bytes, error outcomes and causes of any redo. The [independent review](../reviews/trial-r1/review.md) covered [masked inputs](packets.json) in one batch. The repeated duration in [verdicts](verdicts.json) describes that shared batch.

These observations apply to one field change, one pinned model and controller-mediated steering. The single implementer is descriptive. The sample does not estimate long-running project performance.

The independent wall median includes early termination as required by the plan. It cannot establish a speedup. The two failures together block adoption. No worker was retried. The 110-second masked batch returned 16 positive verdicts and two negative verdicts. See the [R3 ruling](../phase-3/baseline.md) for both interruptions and the cutoff for proposing a direct-delivery trial.
