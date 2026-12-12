# Plan round 3

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Direction always predicts first arm | yes | blocking | fixed | 9b4205dedcbea6e6f8b03aea85ab3776176c8020 | See plan-sweep.md enumeration of the old and new schedules. |
| 2 | Pooled median hides regression and histories lack bounds | yes | blocking | fixed | 9b4205dedcbea6e6f8b03aea85ab3776176c8020 | The six values yield 15% but history 2 yields −20%. Require nonnegative fixture medians and freeze workload sizes and digests. |
| 3 | No terminal rule for an unsuccessful baseline | yes | blocking | fixed | 9b4205dedcbea6e6f8b03aea85ab3776176c8020 | No first success exists after timeout. Set a terminal boundary, retain cost and exclude failed ratios from adoption. |
| 4 | Earlier revisions could be removed under the status-only rule | no | completeness | rejected | — | A revision is not a status, so the proposed omission was never permitted. Clarified full retention now because the C1 answer key must pin this reading. |
| 5 | C2 could leave the product page for C3 | yes | hardening | fixed | 9b4205dedcbea6e6f8b03aea85ab3776176c8020 | Compare §5 with the standing same-change rule. Specify both pilot and subsequent disposition updates. |

## Convergence

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Claude | unavailable | n/a | n/a | none | no verdict |
| 2 | GLM | 1 | 0/1 | 1/1 | blocking | changes requested |
| 3 | Gemini | 5 | 2/5 | 3/5 | blocking | changes requested |

Findings 1 and 3 concern the new allocation and termination language. The pooled threshold, latest-only concern and documentation overlap all occur in the earlier draft. One completeness finding out of five. No same-seat trend yet. One completed round remains under §8.
