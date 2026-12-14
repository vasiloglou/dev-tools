# MVP first, then add one outcome at a time

[Issue #146](https://github.com/vasiloglou/dev-tools/issues/146) · [Milestone plan](notes/mvp-first-planning-plan.md) · [Phase 1 spec](notes/phase-1-spec.md)

**[Plan approved](001-plan.md) on December 13, 2026.** Phase 1 has [delegated approval](notes/phase-1-gate.md) under the [recorded delegation](notes/auto-intake.md). One [independent review](notes/reviews/plan-r1/review.md) requested changes. The [ledger](notes/reviews/plan-r1/FINDINGS.md) explains what changed. See the [first result](notes/phase-1/first-result.md) and [phase 1 record](002-phase-1.md) for the listing and filter demonstration.

**The first question is “What could the owner try today?”** Pick the smallest real example that answers it. Work backward to find the few things that must come first. Set a checkpoint for showing the result. Keep everything else in a short list with a reason and a destination.

| What happens | What the workflow does next |
|---|---|
| The example fails or the checkpoint arrives without a result | Show what broke. Fix the blocker, simplify the approach or ask for a narrower scope. Hold back new features. |
| The example works | Show the input, result, evidence and elapsed time. Take the smallest ready addition already authorized. |
| The addition works | Check the original example still works. Repeat for the next required outcome. |
| Only optional work remains | Stop adding. Run the ordinary completion checks and leave optional work for a separate choice. |

For this milestone, **phase 1 is the MVP**. Give each plugin the same project. Listing a directory must work before adding a filter. After filtering works, listing must still work. Export stays deferred.

| Phase | What it adds |
|---|---|
| 1 | Demonstrate that sequence using milestones in both `dvtm` and `dvtp`. |
| 2 | Repeat the demonstration using roadmaps in both plugins. |
| 3 | Prevent review findings from silently expanding the plan. |
| 4 | Check assumptions that could invalidate acceptance. |
| 5 | Report where scope grew and estimates missed. |

The three operational issues are [outside this milestone](notes/mvp-first-planning-plan.md#7-outside-this-milestone).

[Phase 2 spec](notes/phase-2-spec.md) · [Delegated ruling](notes/phase-2-gate.md) · [Verification](notes/phase-2/verification.md) · [Record](003-phase-2.md)

[Phase 3 spec](notes/phase-3-spec.md) · [Delegated ruling](notes/phase-3-gate.md) · [Verification](notes/phase-3/verification.md) · [Record](004-phase-3.md)

[Phase 4 spec](notes/phase-4-spec.md) · [Delegated ruling](notes/phase-4-gate.md) · [Verification](notes/phase-4/verification.md) · [Record](005-phase-4.md)

[Phase 5 spec](notes/phase-5-spec.md) · [Delegated ruling](notes/phase-5-gate.md) · [Verification](notes/phase-5/verification.md) · [Record](006-phase-5.md)

**[Local close](007-close.md) · December 14, 2026.** [Exit checks and question sweep](notes/close/verification.md) · [Additional evidence](notes/close/review-supplement.md) · [Independent close review](notes/reviews/close-r2/review.md) · [Delegated ruling](notes/close-ruling.md)
