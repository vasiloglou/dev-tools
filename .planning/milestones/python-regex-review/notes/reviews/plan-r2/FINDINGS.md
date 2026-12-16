# Final repair review

The owner authorized one additional agy review of the final repairs after the earlier stop. This is the third agy answer overall and the second native round. Gemini 4 Neon High requested changes on [the plan](../../python-regex-review-plan.md) at `3907c351ebc07fa99dffddf6be785f24a6dcba5d`, SHA-256 `ee54375fdb09d7fe99afb093cea065cd3c8242badf36a346ecd07aeca020c87b`. The [answer](review.md) covers the plan text. The driver checked the following premises separately. No proposed checker has been implemented.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | Resolved but incorrect binding on an unselected target | yes | hardening | open | — | Lines 140–142 require exact matching under protection but leave the unselected, mismatched case implicit. Two different refs in the Git fixture resolved to one commit. Line 45 already requires an independent identity check in the hook, so a successful self-approval is not established. Require explicit preflight exit 1 on mismatch or missing required enrollment target, plus recovery with the correct ref. | agy | add | O3 | — | Distinguish a resolvable ref from the intended integration ref. | plan-r1/agy/F3 |
| F2 | A clean tip can retain an earlier merge with multiple bases | yes | hardening | open | — | The Git fixture below confirms the two historical bases despite a unique tip base and identical inventory. Lines 58, 62 and 132 need a test and a recovery decision for this case. Further merges alone need not restore a unique historical base. | agy | add | O2 | — | Make the exit and recovery reproducible for stacked branches. | plan-r1/agy/F1 |
| F3 | Override interaction absent from the combined-exit cases | yes | hardening | open | — | Line 138 excludes overrides. The existing scoped override test covers a standalone command. For regex results 0, 1 and 2 a valid override of command exit 1 must yield 0, 1 and 2. Command exits 2, 5 and 127 must each give 2 throughout. Preserve both diagnostics. | agy | add | O2 | — | Test that the override applies only to its own command. | plan-r1/agy/F5 |

## Driver checks

In a disposable repository, B held the policy and original inventory. T1 changed only inventory. O1 branched from B and F1 from O1, each adding an unrelated source file. Merge T1 into F1 to form G, merge O1 into T1 to form T2, then merge T2 into G to form G2. The range T2..G2 contained G2, G and F1. Git returned only T2 for `git merge-base --all G2 T2` and both T1 and O1 for `git merge-base --all G T2`. The inventory and policy diff between T2 and G2 exited 0. This reproduces the history shape. Exit 2 follows from the proposed rule, not an observed checker run.

The existing `skills/commit-checks/scripts/check.py` lines 578–589 normalize other command exits to 2. Lines 694–702 apply a scoped override only to its own exit 1. The existing test in `tests/test_commit_checks.py` lines 93–113 does not exercise the proposed combined results.

## Stop and scope

Three reports, all hardening and all attributable to the immediately preceding repairs. The owner’s one-round extension is spent. Stop here. The [prior measurements](../../../README.md#change-awaiting-the-plan-gate) still describe the unchanged plan. The planning reader reported no transfers or changed phase ownership. No plan amendment, phase work or owner ruling is implied.
