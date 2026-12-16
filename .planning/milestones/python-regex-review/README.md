# Independent review of Python regex changes

[Issue #173](https://github.com/vasiloglou/dev-tools/issues/173) · [Milestone plan](notes/python-regex-review-plan.md) · Evidence lane

The first result is a linked worktree where the inventory test accepts its own expansion and the staged checker names the new call and refuses the change. The second phase verifies the actual hook installation and documents a negative control.

## Plan review history

The [Claude Code attempt](notes/failed-attempts/claude-plan-20261216T041402Z/review.md) returned a quota refusal. The owner selected agy instead and later authorized one additional agy review after repair.

1. Gemini 4 Neon High [requested changes](notes/review-history/plan-r1/review.md) on 4d48e3f5. The [ledger](notes/review-history/plan-r1/FINDINGS.md) preserves all five numeric IDs. The driver rejected item 1 and classified items 2–5 before repair in 5e82c8d1. The original answer and draft are immutable. Their formatting prevents native validation under dvtm 0.2.45.
2. Commit a8aedd0a repairs the four accepted findings and the obligation table. The [second agy answer](notes/reviews/plan-r1/review.md) requested changes on those exact bytes at 0fd7b8aa. The [native ledger](notes/reviews/plan-r1/FINDINGS.md) records the classification at 19053ead. The released reader recognizes all five IDs and all six plan obligations. No additional review is authorized.
3. Commit 1f0e6706 resolves F1, F2, F3 and the missing controls in F5. F4 was refuted by the existing CLI. **The owner’s plan gate remains pending.** No spec has started.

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

## Change awaiting the plan gate

The second review covered SHA-256 `ff8f0761964363cf3b17bebaf6ffd4246dd0bc3afdca0b6809bc35294b41a1b4`. The owner must account for the delta to `ee54375fdb09d7fe99afb093cea065cd3c8242badf36a346ecd07aeca020c87b` in any approval. The reviewer has no opinion on the new bytes.

- Separate inherited target inventory from candidate edits during merges.
- Check the approved integration ref identity even when a candidate ref points to the same commit.
- Surface local setup errors even when the supplied target has no policy.
- Preserve existing command exit normalization and test its interaction with every regex result.

The final plan measures 3,523 words and 12 gates. The reader warned of growth from 2,611 words at 4d48e3f5 (+34.9%). Growth since a8aedd0a is 9.5%. The new decision table, history rules and executable expectations account for the increase. Both phase sections match the previous draft. No obligations moved or changed scope. The plan review checked feasibility. Product tests remain for the two phases.
