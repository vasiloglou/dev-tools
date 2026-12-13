# Plugin feature parity

**December 13, 2026 · Closed locally · All nine phases complete**

The [close record](011-close.md), [independent review](notes/reviews/close-r1/review.md), [residual owners](notes/close-dispositions.md) and [delegated ruling](notes/close-ruling.md) cover local 0.2.14. The release dry run exited 0. No publication or merge occurred.

The owner requires every feature in both dvt plugins going forward. The nine phases preserve both plugin names and both planning structures. Each installation should support either workflow without a second plugin.

| Read | Purpose |
|---|---|
| [Comparison](notes/comparison.md) | Release 0.1.96, main at 34a21502, reproduced routing refusals and behavior gaps |
| [File inventory](notes/file-inventory.csv) | Each relative path with both modes, SHA-256 values and the observed difference |
| [Milestone plan](notes/plugin-feature-parity-plan.md) | Scope, sequence, proof obligations and owner decisions |
| [Phase 1 spec](notes/phase-1-spec.md) | Prevent new drift while the two distributions converge |
| [Review brief](notes/reviews/plan-r1/BRIEF.md) | Exact plan and comparison submitted to the independent reviewer |
| [Plan ruling](001-plan.md) | Owner approval for the revised nine-phase plan |
| [Phase 1 cases](notes/phase-1-corpus/README.md) | Twenty scenarios, with a [separate answer key](notes/phase-1-answers.json) |
| [Observed behavior](notes/phase-1/observations.json) | Nine baseline scenarios on isolated copies |

## Historical planning and readiness

One read-only Claude Code plan review was authorized. The 2.1.150 client refused the configured model before review. The same brief was submitted with the existing 2.1.335 client at high effort. No client settings changed.

The [independent review](notes/reviews/plan-r1/review.md) requested changes on plan SHA-256 `968a60881b4b65a2e3016c63b445b0362b7a6d17ea73a6c72e9ba7686bd5b201` and comparison SHA-256 `8f52b016e2eb5ab6f975f48b13c5afb21a629343afcf3e41f15a269fb2ef9a7e`. The reviewer reported using and removing a temporary stderr file outside the repository. Review output is retained verbatim.

The revised proposal has SHA-256 `186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a`. Its [eight findings](notes/reviews/plan-r1/FINDINGS.md) have planning dispositions in commit 10decd40. The later records below supply the implementation evidence. No second review was authorized or run. The [reverse diff](notes/reviews/plan-r1/plan-to-reviewed.patch) reconstructs the exact reviewed plan from the revised proposal. Local checks verified the comparison, links, phase coverage, generated copies and routing baseline. They do not establish product parity.

**Phase 1 has delegated approval.** The [owner plan ruling](001-plan.md) remains unchanged. The [phase ruling](notes/phase-1-ruling.md) selects D2, D4, D6 and the 20-case corpus. The [automatic execution log](notes/auto-intake.md) records preflight results, the subsequent permission grants and measured implementation prerequisite. Phase 1 starts from the planning commit 10decd40 on the 0.2.0 release base.

## Execution readiness · December 12, 2026

Resumed under released dvtm 0.1.96 on `codex/plugin-feature-parity` at `34a21502`. The admission command exited 0 and reused the existing milestone ID. Both installed packages matched the release. The Codex skill rescan found 13 dvtm and 12 dvtp skills. The repository has no historical usage backfill opt-in. This does not establish phase token capture.

| Phase | Requires | Spec and owner gate | Completed criteria | Phase review and record | Next action |
|---|---|---|---|---|---|
| 1 | Plan approved | [Delegated approval](notes/phase-1-ruling.md) | 1A–1C | [Review](notes/reviews/phase-1-r1/FINDINGS.md) · [Record](002-phase-1.md) | Closed by phase 9 |
| 2 | 1 | [Delegated approval](notes/phase-2-ruling.md) | 2A–2C | [Review](notes/reviews/phase-2-r1/FINDINGS.md) · [Record](003-phase-2.md) | Recorded |
| 3 | 2 | [Delegated approval](notes/phase-3-ruling.md) | 3A–3D | [Review](notes/reviews/phase-3-r1/FINDINGS.md) · [Record](004-phase-3.md) | Recorded |
| 4 | 3 | [Delegated approval](notes/phase-4-ruling.md) | 4A–4C | [Review](notes/reviews/phase-4-r1/FINDINGS.md) · [Record](005-phase-4.md) | Recorded |
| 5 | 4 | [Delegated approval](notes/phase-5-ruling.md) | 5A–5C | [Review](notes/reviews/phase-5-r1/FINDINGS.md) · [Record](006-phase-5.md) | Recorded |
| 6 | 5 | [Delegated approval](notes/phase-6-ruling.md) | 6A–6C | [Review](notes/reviews/phase-6-r1/FINDINGS.md) · [Record](007-phase-6.md) | Recorded |
| 7 | 6 | [Delegated approval](notes/phase-7-ruling.md) | 7A–7C | [Review](notes/reviews/phase-7-r1/FINDINGS.md) · [Record](008-phase-7.md) | Recorded |
| 8 | 7 | [Delegated approval](notes/phase-8-ruling.md) | 8A–8C | [Review](notes/reviews/phase-8-r1/FINDINGS.md) · [Record](009-phase-8.md) | Recorded |
| 9 | 8 | [Delegated approval](notes/phase-9-ruling.md) | 9A–9C | [Review](notes/reviews/phase-9-r1/FINDINGS.md) · [Record](010-phase-9.md) | Recorded |

## Execution

- [Phase 1](002-phase-1.md) established the inventory and trusted comparison. Its 178 focused cases exited 0. The one independent review requested changes. The [ledger](notes/reviews/phase-1-r1/FINDINGS.md) records the repairs and the phase 9 execution obligation. No second phase 1 review was run.
- [Phase 2](notes/phase-2-spec.md) began with [delegated approval](notes/phase-2-ruling.md). Establish mode selection before generating the shared catalog. Preserve the verified intermediate tree.
- [Phase 2 record](003-phase-2.md) binds the original catalog migration and the paired entry guards. The subsequent routing phase runs under the [delegated phase 3 ruling](notes/phase-3-ruling.md).
- [Phase 3 record](004-phase-3.md) covers both providers and all eight setup cells. The [phase 4 ruling](notes/phase-4-ruling.md) selects native progress with exact committed approvals and independent unit identities.
- [Phase 4 record](005-phase-4.md) binds native unit progress. The [phase 5 ruling](notes/phase-5-ruling.md) covers optional milestone acceptance locks and separate human decisions for replacements.
- [Phase 5 record](006-phase-5.md) covers isolated acceptance checks. The [phase 6 ruling](notes/phase-6-ruling.md) selects the supervised execution and recovery fixtures.
- [Phase 6 record](007-phase-6.md) covers controlled execution and replay. The [phase 7 ruling](notes/phase-7-ruling.md) selects verification, private usage checks and independent review evidence.
- [Phase 7 record](008-phase-7.md) covers verification, private live checks and historical replay. The [phase 8 ruling](notes/phase-8-ruling.md) selects existing projects, upgrades, provider changes and recovery.
- [Phase 8 record](009-phase-8.md) covers the two upgrade baselines and both mixed directions. The [phase 9 ruling](notes/phase-9-ruling.md) selects the permanent behavior gates.
- [Phase 9 record](010-phase-9.md) covers the paired behavior gate, mutations and release preflight. See the [close sweep](notes/close-sweep.md) for all inherited questions and the candidate checks.
