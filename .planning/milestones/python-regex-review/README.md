# Independent review of Python regex changes

[Issue #173](https://github.com/vasiloglou/dev-tools/issues/173) · [Milestone plan](notes/python-regex-review-plan.md) · Evidence lane

The first result is a linked worktree where the inventory test accepts its own expansion and the staged checker names the new call and refuses the change. The second phase verifies the actual hook installation and documents a negative control.

## Plan review history

The [Claude Code attempt](notes/failed-attempts/claude-plan-20261216T041402Z/review.md) returned a quota refusal. The owner selected agy instead and later authorized one additional agy review after repair.

1. Gemini 4 Neon High [requested changes](notes/review-history/plan-r1/review.md) on 4d48e3f5. The [ledger](notes/review-history/plan-r1/FINDINGS.md) preserves all five numeric IDs. The driver rejected item 1 and classified items 2–5 before repair in 5e82c8d1. The original answer and draft are immutable. Their formatting prevents native validation under dvtm 0.2.45.
2. Commit a8aedd0a repairs the four accepted findings and the obligation table. The [second agy answer](notes/reviews/plan-r1/review.md) requested changes on those exact bytes at 0fd7b8aa. The [native ledger](notes/reviews/plan-r1/FINDINGS.md) records the classification at 19053ead. The released reader recognizes all five IDs and all six plan obligations. The owner later authorized one final round.
3. Commit 1f0e6706 resolves F1, F2, F3 and the missing controls in F5. F4 was refuted by the existing CLI. The [final agy answer](notes/reviews/plan-r2/review.md) requested changes on the same plan at 3907c351. The [ledger](notes/reviews/plan-r2/FINDINGS.md) records three hardening findings, classified in a2bd7f7b and fixed in 79db1d19.
4. The owner requested no further reviews. **The owner approved the plan and final repairs on 2026-12-15.** The [plan ruling](001-plan.md) authorizes phase 1 spec preparation. The phase 1 owner gate is separate.

Milestone admission exited 0 under the existing project grace policy. Start ID `9a70a88623a287d7a24b0666545e35cbcadb6ef0ec1573578104506fb4e73e82`. The admission supplies no verified ownership snapshot.

## Draft measurements

The released dvtm 0.2.45 planning reader reported these worktree measurements before the first commit. No initial or previous Git revision existed. No early producers, transfers or outside-scope declarations were reported. Phase specs were absent.

| Draft | Words | Gates | Obligations | SHA-256 |
|---|---:|---:|---:|---|
| First working draft | 2555 | 7 | 6 | `b0e0a41bee989012a2ce2b94787360bdc0bfcf546190fecb14dbed9b176014da` |
| Ready for review | 2611 | 7 | 6 | `f2f0795b40dc85618a6256ca4075c54688ffb25e654617c5e5351f90eef4c318` |
| Phase 1 section | 84 | 0 | 3 | `c1477b92ccb4885851fa321cdc79dd8eabd3a37616dec689a0df6aa171466fbb` |
| Phase 2 section | 91 | 0 | 3 | `10a38064e16ee74251b19f9d904ab503c0fe3cd7dc2ecfe57f55f1a915a2b474` |

The revision clarifies local enrollment, distinguishes observation from selection and limits an approval by total count so it cannot authorize another copy after integration. The six obligations kept the same owners and first consumers.

## Repair measurements

The initial and previous committed plan are both 4d48e3f5, the ready-for-review row above. The working revision had 3,152 words and 11 gates at SHA-256 `cb7d01083a6399e07cc102204fa0549ffa624c5f63681c8b26a1c31987caf5ae`. Commit a8aedd0a adds explicit target and manual-dispatch comparisons. It has 3,217 words and 11 gates at SHA-256 `ff8f0761964363cf3b17bebaf6ffd4246dd0bc3afdca0b6809bc35294b41a1b4`.

The phase 1 section now has 89 words, three obligations and zero gate rows at SHA-256 `5485ccb7dc7cc85eecc3a29e4c06f0174a772076f38e1af3005dcd406352c46e`. Phase 2 is unchanged. All six obligations retain their producers and consumers. No growth or transfer warnings. No spec exists.

The draft at 1f0e6706 measured 3,523 words and 12 gates. Its SHA-256 was `ee54375fdb09d7fe99afb093cea065cd3c8242badf36a346ecd07aeca020c87b`. Both phase sections matched the previous draft.

## Approved changes at the plan gate

The final independent review covered the 1f0e6706 plan at 3907c351. Commit 79db1d19 revised that plan. The owner accepted the following differences in [001-plan.md](001-plan.md).

- Compare the configured binding with the trusted ref even on unselected targets. Test matching, mismatch and recovery.
- Keep the unique tip comparison. Resolve multiple bases at an earlier merge from shared changes to each inventory path and disclose conflicting evidence.
- Check the same twelve exit combinations with and without a scoped override, retaining both diagnostics.

| Plan | SHA-256 |
|---|---|
| Reviewed | `ee54375fdb09d7fe99afb093cea065cd3c8242badf36a346ecd07aeca020c87b` |
| Approved | `dd60fba2d8e5b424ed2225534138624d6eba8397091037b303bf04c6ec35b7c4` |

The revised plan has 3,800 words and 21 gate rows. The planning reader warned of growth against the initial 2,611 words at 4d48e3f5 (+45.5%). Growth since the last reviewed draft is 7.9%. The added rows specify the checkout states, history cases and override behavior for the three findings. Both phase sections retain their previous digests. All six obligations keep their phase assignments. No spec exists. The repairs have no independent opinion.
