# Final repair review

The owner authorized one additional agy review of the final repairs after the earlier stop. This is the third agy answer overall and the second native round. Gemini 4 Neon High requested changes on [the plan](../../python-regex-review-plan.md) at `3907c351ebc07fa99dffddf6be785f24a6dcba5d`, SHA-256 `ee54375fdb09d7fe99afb093cea065cd3c8242badf36a346ecd07aeca020c87b`. The [answer](review.md) covers the plan text. The driver checked the following premises separately. No proposed checker has been implemented.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | Resolved but incorrect binding on an unselected target | yes | hardening | fixed | 79db1d19 | §2 and §9 phase 2 cover mismatches on either target, missing enrollment targets and recovery. Test sibling refs at the same commit and a different protected ref against an unselected target. Expect readiness 1 and staged 2 until corrected. | agy | add | O3 | — | Distinguish a resolvable ref from the intended integration ref. | plan-r1/agy/F3 |
| F2 | A clean tip can retain an earlier merge with multiple bases | yes | hardening | fixed | 79db1d19 | §2 keeps a unique tip base and resolves historical ambiguity per inventory path. §9 tests clean G2, a retained older entry, equal entries and incomparable conflicting changes. The Git fixture below confirms the history. | agy | add | O2 | — | Make the exit and recovery reproducible for stacked branches. | plan-r1/agy/F1 |
| F3 | Override interaction absent from the combined-exit cases | yes | hardening | fixed | 79db1d19 | §9 phase 1 exercises the override and control matrices. An applicable override of exit 1 preserves regex results 0, 1 and 2 respectively. Project exits 2, 5 and 127 still give 2 with both diagnostics. | agy | add | O2 | — | Test that the override applies only to its own command. | plan-r1/agy/F5 |

## Driver checks

In a disposable repository, B held the policy and original inventory. T1 changed only inventory. O1 branched from B and F1 from O1, each adding an unrelated source file. Merge T1 into F1 to form G, merge O1 into T1 to form T2, then merge T2 into G to form G2. The range T2..G2 contained G2, G and F1. Git returned only T2 for `git merge-base --all G2 T2` and both T1 and O1 for `git merge-base --all G T2`. The inventory and policy diff between T2 and G2 exited 0. This reproduces the history shape. Exit 2 follows from the proposed rule, not an observed checker run.

The existing `skills/commit-checks/scripts/check.py` lines 578–589 normalize other command exits to 2. Lines 694–702 apply a scoped override only to its own exit 1. The existing test in `tests/test_commit_checks.py` lines 93–113 does not exercise the proposed combined results.

## Dispositions and stop

The owner requested fixes and local commits with no further review. Commit a2bd7f7b records the three original hardening classifications. Commit 79db1d19 addresses them in the plan. All three relate to prior repairs. The owner’s stop and the convergence stop remain in effect.

The driver repeated the disposable Git fixture. Among shared inventory changes B and T1, B precedes T1. G inherits V1 from T1. A variant retaining V0 differed from T1 even after the tip was restored to V1. Two distinct branch refs also resolved to the same commit. All 24 expected totals in the plan agree with the stated aggregation rule, with and without a scoped override. These are checks of the planned cases. Product verification remains for the phases.

The [plan gate](../../../README.md#change-awaiting-the-plan-gate) is pending. The prior independent answer covers the reviewed digest only.
