# Duplication audit

Draft for the plan gate. The owner approved the evidence lane on 2026-12-03. Two independent reviews ran. Round 2 requested changes on the digests recorded in reviews/plan-r2/brief.json. The owner approved the four design rulings in §10 on 2026-12-03 for the next review. Review status and digests for this revision are recorded in the adjacent reviews/plan-r3 folder. The plan gate and all phase owner gates are open.

A downstream phase can currently pass the component checks while introducing a second implementation. Completion requires a plan to identify the functions considered for reuse and a fresh reviewer to compare the actual change with existing capabilities before integration. The decisive example is a passing test suite beside a second submit loop that skips the canonical loop’s checks.

## 0. Binding design rules

Each phase follows the seven standing rules in CONTRIBUTING.md. Exercise shipped entry points in synced projects and plugin installs. A script change gets a failing test. Regenerate generated plugins, the component index, and any affected real captures. Keep project-specific choices in project settings. Cite issue 74 for the wording change and update the corresponding site page in the same change.

## 1. Scope, sources and authority

| Obligation or observation | Source | Owner and evidence |
|---|---|---|
| Check a concrete candidate before adding a module or non-trivial function | Issue 74 proposal 1 | Phase 1, explicit plan check fixtures |
| Fresh independent audit of each implementation unit, before its result is accepted | Issue 74 proposal 2 | Phase 2, single-plan and parallel-wave fixtures |
| Resolve duplicates and parallel paths, or record a reason in the SUMMARY | Issue 74 proposals 2–3 | Phase 2, disposition checks. Phase 3, transition and next-wave refusal |
| Explain canonical reuse in coder briefs | Issue 74 proposal 4 | Phase 3, rendered brief and worked downstream example |
| Reuse search receipts, plan checks and existing commit conventions | held-by-checks close record 010, plan.md and implement.md | All phases, compatibility fixtures and release build |
| Limit independent reviewer input to the diff, index and cited source needed to inspect candidates | Issue 74 proposal 2 and review-tool.md | Phase 2, inspect the actual brief and review evidence |

Source issue: https://github.com/vasiloglou/dev-tools/issues/74. The three motivating examples are reporter observations. Recreate their behavior with small public fixtures. No private project is a dependency. Baseline is main at 1e6c39f, plugins 0.1.25. The completed held-by-checks milestone supplies infrastructure. Its other residuals stay with their original owners.

## 2. Contract proposal and product behavior

At Plan, name the task, planned module or function, closest existing definition checked, and disposition. Record a meaningful negative search if there is no candidate. At Implement, inventory added modules and function definitions from the actual change, including functions in existing modules. A reviewer judges semantic duplication. The software checks evidence coverage, source locations, dispositions and the identity of the reviewed bytes.

The reviewer returns one row per addition with verdict ok, move, reuses, duplicate or parallel path. Cite the changed definition and counterpart by file and line. When no counterpart exists record the search and an explicit absent counterpart. A duplicate or parallel path requires either a repaired change independently reviewed again or a one-line rationale keyed to the same finding in the plan SUMMARY. Keep the reviewer's original finding.

## 3. Dependencies and artifact homes

Extend phase.state and components.index, using the existing plan task IDs, wave and depends_on fields, search receipts and NN-MM-SUMMARY.md. Use the plan's existing phase folder for audit artifacts keyed by plan ID and wave membership. Bind evidence to the base tree, changed product bytes, component index and review result; exclude the audit record and disposition text from their own digest. Check the bound inputs again at acceptance.

review.rounds already generates briefs and records the other harness. Verify availability from the phase plugin and from a synced install before making it a dependency. If delivery is missing, explicitly package the shared implementation in phase 2. Plan and phase specs for developing dev-tools live here. Downstream users' audit files belong in their own planning folders.

## 4. Phases and completion criteria

1. **Plan evidence.** P1.1 identify planned additions per task. P1.2 wire the same refusal into gate_problems for plan_approved and require a resolvable candidate and verdict, or an evidence-backed negative search. P1.3 preserve historical plan reading. See the first draft spec.
2. **Independent audit.** P2.1 enumerate the real changed definitions and additions. P2.2 prepare a fresh review with no implementation conversation. P2.3 validate complete rows, reviewed bytes and recorded resolutions via an explicit plan-scoped check. Cover an empty addition set, same-name false positives, differently named duplicate behavior and a parallel route with different receipts.
3. **Enforce handover between waves.** P3.1 add a required phase_tool.py wave-start NN W supervisor entry point that refuses dispatch without prior-wave evidence, including the parallel integration diff, and gate advance to implemented on every expected plan. P3.2 deliver brief wording, docs, plugin build and a downstream rehearsal. For a single-plan wave one matching audit suffices. For parallel tracks collect individual coverage and inspect the combined wave for cross-track duplicates on a temporary integration branch based on the recorded phase head. Cherry-pick the track changes there, review the integrated tree and fast-forward the phase branch only if its expected old head and the reviewed tree still match. If either has changed, rebuild and review. Commits local to worktrees remain provisional until the audited wave is accepted.

Phase 2 depends on phase 1. Phase 3 depends on phase 2. Close has a question sweep and independent review.

## 5. Documentation, delivery and compatibility

Update the phase plan template, plan.md, implement.md, skill entry point and docs/phase.html in their owning phase. Update docs/components.html where it explains the guarantees of search. Verify Claude Code and Codex resolve the same scripts and templates for phase-plugin and sync delivery. Preserve the existing commit checker and its search receipt format. Test an already completed phase and one open across an upgrade.

## 6. Risks and controls

Task declarations can omit additions. Compare them with the real diff after implementation. New routes can use different names. Give the human or model reviewer access to the definitions behind index hits. Treat missing evidence, incomplete coverage, or a changed product/index digest as a failed gate. Distinguish code movement from independent implementations. Require no provider calls from CI. Use deterministic reviewer output in automated tests and one separately authorized fresh review for the downstream rehearsal.

## 7. Out of scope

Repository-wide clone detection, rewriting historical summaries, repairing the reporter's application, and a second general code-quality review on every commit.

## 8. Execution, approval and review protocol

Use the released milestone workflow and the project's configured other-harness review for plan and close. Each phase needs an approved spec, focused tests, review of the diff, refactoring review and numbered record. No delegated approvals. Review convergence is assessed by new blocking findings and severity. Stop widening the review once only restatements remain. The phase close record will identify the tested tree. Full CI runs at milestone close.

## 9. Verification story

| Phase | Rehearsal or gate | Expected result |
|---|---|---|
| 1 | Explicit check of a prospective task adding a module with just the old component-level reuse paragraph; then with a checked candidate | First exits 1, corrected plan exits 0. Explicit check of a grandfathered plan retains its result; direct advance to plan_approved refuses the invalid new plan |
| 2 | Diff adds a second submit loop under a different name. Replay independent audit output through the delivered checker | Missing, stale or incomplete audit exits 1. Unresolved duplicate and parallel path each exit 1. Reviewed repair or matching retained rationale exits 0 |
| 3 | Two parallel plans add overlapping capabilities. Attempt next-wave dispatch and final advance; repeat after resolution | Both entry points refuse the unresolved wave, then proceed on the audited diff. A single-plan wave with additions requires one review |
| Close | Project's generated-plugin, strict index, applicable rule and test gates, then milestone-close CI | Exit 0, with platform results and actual review count recorded |

No measured timing or provider budget yet. Track review count per plan and wave; share one result only when it covers the same bytes and inventory.

## 10. Owner decisions

Phase 2 owns check --dedup NN-MM. Phase 3 owns wave-start NN W and integrates the checker into the transition to implemented. All documented dispatch paths (coder briefs, direct supervisor work, parallel and single-plan) must invoke wave-start first. It records phase, wave, tree and prerequisite audit IDs on success, refuses skipped or unresolved predecessors and is idempotent for the same inputs. Advance to implemented checks the complete sequence. The checker cannot prevent arbitrary edits outside the workflow.

For non-Python product files the audit starts from the changed-file list and requires the reviewer to inventory definitions or justify a no-additions verdict per file. Only Python currently has automatic AST coverage. Include a TypeScript parallel-route fixture to prove an unrecognized language cannot silently become an empty audit.

### Owner rulings of 2026-12-03 (o)

1. Use a temporary integration branch for every wave, including a solo plan executed by the supervisor. Task commits may exist there. Update the phase branch only after the audit succeeds against the candidate tree. Disallow early starts of later-wave tasks on an adopted phase. Parallelism within the admitted wave remains available.
2. Grandfather previously approved work and adopt new gap plans on re-entry through a recorded plan set and baseline. Permit a later-wave planned dependency as a deferred source reference, then resolve its actual definition before consumer dispatch. Retain accepted evidence for completed-phase reads after upstream objects expire.
3. Make unresolved duplication evidence a hard refusal even when a DEC waives a separate missing artifact. A reviewer or owner may retain an identified duplicate with the recorded SUMMARY rationale. If mechanical inventory accounts for all changed product files and proves zero additions, record the result without a model call. A non-Python product change needs reviewer coverage before it can count as empty.
4. Guarantee mechanical definition coverage for Python under configured source roots. For other product languages require reviewer inventory of every changed product file. Coders must declare known additions in either case.

These four design decisions are settled for this review. The owner will rule separately on the milestone plan and each phase spec.
