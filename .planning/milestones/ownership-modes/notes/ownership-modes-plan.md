# Ownership checks at workflow start

Proposed December 11, 2026. Gemini 4 Neon requested changes on plan SHA-256 7af9b7ad685f2814519a50a55f10cec1cdc4cf26a0821ec8ffbbe9ede1bd6850. This revision addresses [round 1](reviews/plan-r1-agy/review.md) and carries no prior review opinion. See [review status](review-status.md) for current coverage. The plan gate and phase 1 owner gate are pending.

Let an owner choose how missing component ownership affects milestone and phase starts. Finish when the single implementation phase meets A–D, the independent reviews and question sweep are recorded, and the close ruling identifies any residuals.

## 0. Binding design rules

Preserve the meaning of verified ownership. Separate the decision to start from the decision to publish a reviewed snapshot. Keep existing policies effective across upgrades. Apply the seven [standing design rules](../../../../CONTRIBUTING.md#what-makes-a-change-easy-to-accept) and [project gates](../../../../.devtools/project.md).

## 1. Scope, sources and authority

Base `365052c6821a9b6ed086c086a924d5e9f07fdc00` on main, plugin source 0.1.92. Released dvtm 0.1.91 admitted this milestone with receipt `d6a0aee39247def186ef5178689adec771f68ad5e6ebdcf2a24e3a92444d1828`. The owner selected the three-mode direction for [#126](https://github.com/vasiloglou/dev-tools/issues/126). The precise migration and failure boundaries below are proposed.

| Source and obligation | Observed evidence | Phase 1 owner and gate |
| --- | --- | --- |
| #126, what approval catches and the six-file incident | At 414091d8 the index exited 0 and admission exited 3 on routing-planning-root.md. At c9fe2620 changing only the grace policy let the same request resume. | A and D, distinguish catalog coverage from independent rulings and classify changes in the guide. |
| #126, persistent choice, default and reversing it | components.ontology currently checks a tracked census, evidence and independent authority, or accepts dated grace. | A, versioned policy and diagnostic outcomes. |
| #126, pending starts, setup, upgrade and both workflows | phase.state opts in through policy presence. Milestone skills call admission before writing. | B, stable request and artifact handling. C, delivery tests. |
| [Architecture ontology plan §2 and amendment A4](../../architecture-ontology/notes/architecture-ontology-plan.md) and [close question sweep](../../architecture-ontology/012-close.md) | The original verified-start requirement applies to enforced repositories. Cold-start timing, full historical entry matrix and recovery across devices remain unproven. | A and B retain required behavior. C measures only the named consumer cases. No reopening of those residuals. |
| [PR #135](https://github.com/vasiloglou/dev-tools/pull/135), dev-tools grace through 9999 | The PR is separate from main. Existing main checks admission in CI. | D, rehearse the advisory switch in isolation and defer live activation until after reader upgrade (r1). |
| [Project rules](../../../../.devtools/project.md), project roadmap and distribution | plugins.build and sync.copies deliver the shared scripts. The roadmap assigns no dependency here. | C and D, rebuild, verify, document and preserve ordinary gates. |

Component review found six descriptions older than their code, including plugins.release. Check the actual release command. Neither components.ontology nor phase.state was flagged.

## 2. Contract proposal and product behavior

Use the committed repository policy as the sole switch. New policy examples default to advisory. With valid ownership, required and advisory can publish a verified snapshot. With missing coverage, required remains pending and advisory identifies the problem and proceeds unverified. Disabled records the choice and skips verification indefinitely. In all cases keep other checks and owner gates. The [phase spec](phase-1-spec.md) §6 defines exact precedence.

## 3. Dependencies and artifact homes

Phase 1 is self-contained. Use the existing admission script, phase tool, component exporter, tests and public guides. Keep receipts in the existing Git-local request store. Keep review rounds under notes/reviews and phase evidence under notes/phase-1. The ontology milestone, #122 repairs and grace support are already on main. Updating the released reader precedes adopting the new project format in any checkout that must start another phase.

## 4. Phase 1 and completion criteria

- **A. Policy.** Demonstrate three outcomes for the same unclassified path, plus verified, malformed, legacy, expired and dirty-view controls.
- **B. Workflow.** Resume the original pending request once, preserve cancellation and past artifacts, surface warnings and prove re-enforcement on the next target. Exercise a separate gate refusal.
- **C. Delivery.** Exercise plugin and synced callers, version compatibility and the strict index. Regenerate both plugins under a fresh version and test the distributed bytes.
- **D. Adoption.** Document the decision and rollback, test a proposed advisory policy for dev-tools in a disposable fixture, and check the existing CI entry command under the unchanged live policy on the actual committed candidate when available (r1). Record any outstanding integration check explicitly.

## 5. Documentation, skills and compatibility

Phase 1 owns the ontology and adoption guides, README, contributor guidance, milestone and standalone entry instructions, and a migration example for the repository policy. Leave governed projects on their prior semantics until an explicit migration. Describe the difference between fresh configuration and an absent policy. No automatic rewrite on install or sync.

**Release ordering (r1).** Keep the live policy format unchanged throughout this milestone. Refresh governed file evidence and required rulings under the existing policy before integration. If #135 is integrated, preserve its existing policy and remove the grace expiry only in the proposed fixture. After publication, upgrade every active reader, verify a new-format start on a fixture and then take the live switch to the owner separately. Preserve scope and mappings. Roll back by restoring the prior policy before downgrading readers. The live switch is a post-release carryover and is outside the close criteria.

## 6. Risks and controls

A typo, uncommitted change or broken checker must never silently select disabled. A warning can disappear when a wrapper captures stdout. Verify the public caller. Old requests and snapshots can mislead consumers after a switch. Separate original evidence from the current result. If #135 lands first, reconcile the current mapping files and release number against the new base before integration. A released reader that predates the new format can refuse it. Keep the old format recoverable and make the reader upgrade order explicit.

## 7. Out of scope

Automatic classification, broader ontology quality experiments, new approval authority, replacing ordinary owner gates, and changing how explicit reviewed lookups work. Publishing, merging, tagging and closing the issue each need separate owner direction.

## 8. Execution, approval and review

Use the released workflow. Obtain independent plan review through the configured review helper before the plan gate. Run phase harvest and admission, bind the spec ruling, capture private phase usage and the reachability anchor before implementation. Write failing tests first. Check completed usage and staged reachability before accepting the record. Review the diff independently, review refactoring, record findings and follow project commit authority. Close separately with independent review and a question sweep. No opt-in experiments.

Budget one independent review per required subject at the configured effort ceiling, with at most one follow-up for material repairs. Track findings by seat and the fraction introduced by repairs. Stop if that fraction exceeds half or two successive flat or rising counts accompany falling severity. Reproduce findings and resolve blockers before acceptance. Record exact reviewed digests and leave changed bytes explicitly unreviewed until reviewed again.

## 9. Verification

Use Python 3.11 and the pinned GND on PATH. Phase 1 owns all rows. Run commands from the project root.

| Gate | Evidence and consumer |
| --- | --- |
| A and B | `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ontology_admission.py tests/test_ontology_snapshot.py -q` exits 0. Assert the individual exits and side effects in spec §8. |
| B and C | Repeat the focused command with `tests/test_plugins.py tests/test_sync.py tests/test_phase_branches.py tests/test_own_index.py tests/test_ci_local.py`. Expect exit 0 for delivery, unrelated gate behavior and CI wiring. |
| C and D | Run release bump, index write, plugin check, strict index, release status and applicable staged checks from project rules. Generation and checks must exit 0. Report the actual release status. Run the CI milestone admission command against the resulting committed revision before integration. |
| Close | Under project policy use the full suite once at close and retain its exit and skip counts. Hosted matrix follows merge. Record any work awaiting owner authorization separately. |

## 10. Owner decisions and open questions

The owner selected required, advisory and disabled. The plan gate decides whether the spec's default for fresh policies, post-release migration of dev-tools and refusal boundaries implement that direction. Keep the lane separate from #135. The proposed scope has one phase because both consumers need the same policy contract and warning path in the same release.
