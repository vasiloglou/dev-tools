# Dependency exposure

[Milestone plan](notes/dependency-exposure-plan.md) · [First draft spec](notes/phase-1-spec.md) · [What the replay established](notes/replay.md)

**Owner approved with anonymization · auto=true · 2026-12-13.** [Plan gate](001-plan.md) · [Execution permissions](notes/auto-intake.md). No live trial, push or publication.

| Phase | Demonstration | Readiness |
|---|---|---|
| 1 | A book import reaches its spending limit. Predict which plans share a helper, then see a reader reject a new field. | [Completed](002-phase-1.md) · [review](notes/reviews/phase-1-r1/FINDINGS.md) · [browser](notes/phase-1/layout.md). |
| 2 | Use the optional dependency-exposure skill before a roadmap wave. | [Completed](003-phase-2.md) · [spec](notes/phase-2-spec.md) · [review](notes/reviews/phase-2-r1/FINDINGS.md) · [browser](notes/phase-2/layout.md). |
| 3 | Compare the first integrated code with the repaired candidate. | [Completed](004-phase-3.md) · [spec](notes/phase-3-spec.md) · [review](notes/reviews/phase-3-r1/FINDINGS.md) · [browser](notes/phase-3/layout.md). |
| 4 | Score hidden work partition forecasts against deterministic checks. | [Completed](005-phase-4.md) · [spec](notes/phase-4-spec.md) · [review](notes/reviews/phase-4-r1/FINDINGS.md) · [browser](notes/phase-4/layout.md). |

## Local close · 2026-12-14

[006 · Close record](006-close.md) · [Delegated ruling](notes/close-ruling.md) · [Question sweep](notes/close/sweep.md) · [Offline decision](notes/phase-4/decision.md)

The owner [selected Gemini 4 Neon](notes/phase-4/reviewer-selection.md). [Round 1](notes/reviews/close-r1/FINDINGS.md) requested complete evidence. [Round 2](notes/reviews/close-r2/review.md) approved the local close. [Both documentation gaps](notes/reviews/close-r2/FINDINGS.md) were addressed. No live model benefit has been established. No release or publication.

[Bookshop exercise](../../../examples/dependency-exposure/README.md) · [Skill](../../../skills/dependency-exposure/SKILL.md) · [Pages walkthrough](../../../docs/dependency-exposure.html)

## Independent plan review

The owner approved the revised scope with anonymous publication. The two independent Claude Code reviews through review_tool.py used Fable 5.2 at high effort. The initial review surfaced workflow and evaluation issues. The second verified the repairs and approved the pre-anonymization version. The original briefs, files, responses, patch and ledgers remain outside Git because those materials identify the source. [Review dispositions](notes/plan-review.md) summarize the outcomes.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Claude Code | 7 | 0/7 | 2/7 | blocking | CHANGES_REQUESTED |
| 2 | Claude Code | 5 | 3/5 | 0/5 | hardening | APPROVE |

The first review had two completeness findings out of seven. There is no earlier repair or same-seat trend. Round 2 findings F1, F3 and F5 arose from the changed matching rule, corpus extensions and verification row. F2 and F4 apply to existing text. The repair share exceeds half and the two-round budget is exhausted. The remaining details belong at the named gates.
