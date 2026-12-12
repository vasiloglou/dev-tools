# Select working context for agent hand-offs

Draft · 2026-12-11 · 3 phases · auto=false. Claude Code reached its weekly limit in plan-r1. See notes/reviews for subsequent independent verdicts and reviewed digests. Plan gate and [phase 1 spec](phase-1-spec.md) ruling pending.

Reduce total hand-off cost while a fresh worker can still recover every decision and act on the correct revision. Completion requires every criterion in §4, the measured adoption decision in §9, compatibility evidence and a reviewed close record. A negative result can close the experiment.

## 0. Binding design rules

A. Authority stays with the owner and driver. Reviewers receive only the authorized frozen packet.
B. Verify exact artifact bytes and retain the history needed to reconstruct use.
C. Change one variable per comparison. Preserve failed observations and private token evidence.
Apply all seven project rules in [project policy](../../../../.devtools/project.md) to each spec.

## 1. Scope, sources and authority

Planning baseline `fa7dc5308443bc88264c4c340465f0d3b8dc01c7`. Admission `5710484963bb6002711d998f357d86308ec3f16f4018b3e594d1dd06cfcf9b47`. The owner requested plans for [#112](https://github.com/vasiloglou/dev-tools/issues/112). The December 10 research note “Route development updates by dependency” motivates a trial. Published benchmark results supply hypotheses. All budgets below are proposals.

| Source and obligation | Phase and gate |
|---|---|
| #112, AgentPrune · vary retained context separately from delivery | C1 omission oracle and C3 paired runs |
| skills/dev-handoff/scripts/handoff.py, check_note and takeover · preserve recoverability | C2 compatibility and C3 restart |
| #112, MetaGPT and ChatDev · supply a checked artifact and readiness condition | C1 expected items and C2 view |
| skills/milestone/process-phase/references/agent-delegation.md, adversarial review · preserve independent judgment | Every phase, packet inspection |
| .devtools/project.md §§ Gates and Review instrument · evidence and distribution | Every phase, §§5 and 8 through close |

## 2. Contract proposal and product behavior

Offer a read-only view alongside the canonical hand-off. Verify the source and inventory first. Preserve the goal, authoritative rulings, obligations, active jobs, failures, unresolved findings, latest contract revisions, input-bound gate results and next actions. Keep references to original evidence. Collapse only superseded informational status with identical scope. If meaning is uncertain retain the entry. If the mandatory set exceeds the budget return the complete verified input. A failed integrity check stops takeover. Rebuild on branch or revision change.

## 3. Dependencies and artifact homes

C1 can use synthetic data after its gates. C2 follows C1. C3 requires C2 and the [routing trial](../../dependency-update-routing/notes/dependency-update-routing-plan.md) decision, including a native baseline if routing is declined.
Keep fixtures under `tests/fixtures/agent_context/`, trial definitions and redacted run tables in milestone-local `notes/trial/`, reviews in `notes/reviews/` and numbered records at milestone root. Private traces stay in the capture journal. Pin the integrated revision before each phase.

## 4. Phases and criteria

### Phase 1 · C1 · Define a loss detector for hand-offs

Build paired full and shortened histories with an independently scored expectation for every open obligation, failure, ruling and current revision. Detect every single omission, stale replacement and missing reference. Repeated informational status can disappear safely.

### Phase 2 · C2 · Implement an opt-in context view

Construct a bounded view from verified hand-off data and cited evidence. Coalesce status, retain unresolved work and provide lookup of authorized history. Recompute at takeover. The view is deterministic. Legacy notes, invalid references and excess mandatory content recover through the full checked hand-off or stop on invalid source.

### Phase 3 · C3 · Compare recovery and total cost

Run the matched comparison below with routing fixed. Count retrievals and repeated work. Publish the supported opt-in mode or remove the experimental path and document the negative result. Account for all 12 runs. Verify resumption in both directions between Codex and Claude Code and apply §9.

## 5. Documentation and compatibility

Phase 2 owns pilot instructions and compatibility fixtures. Phase 3 owns the release decision, examples and docs/handoff.html and the hand-off and takeover references. Keep optional behavior disabled by default. Each changed skill ships its corresponding page, version bump, generated plugins and refreshed component index in the same change. Use real captures if illustrating output.

## 6. Risks and controls

A shorter input can increase output, retries or lookup costs. Count them all. Treat ambiguous status as mandatory. Retain contradictory evidence until the driver resolves it. Recheck access and digest before retrieval. Keep peer discussion outside independent review. Record unknown costs as missing.

## 7. Out of scope

Learned topology search, model training, hidden-state transfer, changes to owner authority and new transport, changed assignments and deletion of canonical history.

## 8. Execution, approval and review

Use released dvtm. Use review_tool.py with --subject plan and an independent reviewer in a different tool, with a high effort ceiling. Allow three completed rounds. Stop earlier if over half the findings arise from the preceding repair or counts stay flat or rise twice as severity falls. Record the reviewed digest, findings and owner plan ruling. Each phase needs admission, harvest, spec, owner gate, private usage_capture.py arm before the driver prompt, live check before edits, focused verification, independent diff and refactoring reviews, completed-run checks for every turn and a numbered record. Missing observations block advancement. Apply project search receipts, reachability, safety and reviewed ontology updates when applicable. Close with question sweep, residuals, independent close review, owner ruling and numbered close record. Full CI runs once at close per project policy.

## 9. Verification and decision

- **C1** Run the focused pytest command in the spec. Detect every single omission, stale replacement and missing reference. Repeated informational status can disappear safely.
- **C2** Extend the phase 1 tests through the normal pilot entry point, covering the §6 failure paths. The view is deterministic. Legacy notes, invalid references and excess mandatory content recover through the full checked hand-off or stop on invalid source.
- **C3** Use the pinned trial or compatibility cases in §4. Fix the exact invocation in the phase spec before execution. Account for all 12 runs. Verify resumption in both directions between Codex and Claude Code and apply §9.

Two histories (repeated status and a superseded interface with an unresolved failure) × two views (full and selected) × three repeats. Fix the route, assignment and restart point. Compare total observed input plus output tokens including retrieval and retries, recovery time, unresolved items recalled, actual revision used and integrated tests. Advance only if every required item is recovered, every result uses the right revision, all correctness checks hold, median paired token savings reach 15% overall and median recovery time grows at most 10% per fixture. Otherwise retain full context.

Alternate order within pairs. Pin clients, model settings, workload, isolation, tools, prompts except treatment, and test inputs. Use positive baseline denominators. Missing runs or usage make the decision inconclusive. Record failures against the original denominator. Require exit 0 for focused tests, generated plugin and strict index checks when applicable. Re-run affected checks after any relevant input changes. Live run authorization and cost cap must precede launch.

## 10. Owner decisions and open questions

Rule on §9 thresholds, run budget and the optional product surface. Resolve phase 1 decisions in its spec. No delegation recorded. Exact live runner commands depend on the approved trial environment.
