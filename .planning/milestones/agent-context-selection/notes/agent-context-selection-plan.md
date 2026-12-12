# Select working context for agent hand-offs

Amended plan · 2026-12-11 · 3 phases · auto=true. The [intake](auto-intake.md) supersedes the draft approval mode. The [planning draft](history/agent-context-selection-plan.md) is retained verbatim. The [pre-repair plan](history/plan-r3.md) preserves the 2026-12-11 review input. The [last reviewed wording](history/plan-r4.md) precedes the 2026-12-11 plan-r4 repairs to §§4 and 9. The numbered plan record governs approval. Each phase has a separate spec gate.

Reduce total hand-off cost while a fresh worker can still recover every decision and act on the correct revision. Completion requires every criterion in §4, a conclusive measurement and the adoption decision in §9, compatibility evidence and a reviewed close record. A negative result can close the experiment.

The owner changed the second client before dispatch on 2026-12-11. See the [amendment](phase-3/amendment.md), [previous plan](history/plan-before-neon.md) and [ruling](../004-plan.md). The trial uses deterministic producer snapshots and live receiving sessions. The comparison covers receiver recovery.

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

Offer a read-only view alongside the canonical hand-off. Verify the source and inventory first. Preserve the goal, authoritative rulings, obligations, active jobs, failures, unresolved findings, all contract revisions with the current one explicitly identified, input-bound gate results and next actions. Keep references to original evidence. Collapse only superseded informational status with identical scope. If meaning is uncertain retain the entry. If the mandatory set exceeds the budget return the complete verified input. A failed integrity check stops takeover. Rebuild on branch or revision change.

Use an optional versioned companion bound to the note digest, branch and checkout revision. The hand-off and existing takeover checks remain authoritative. Build from explicitly typed entries. Keep all unclassified prose and inventory information, and never infer supersession from free text. Retain every prior revision in full and mark it historical. Only an explicit later status in the same scope and stream can replace an earlier informational status. Bind every omitted ID to a checked local reference. Invalid optional selection metadata can fall back only to a complete, valid source. A corrupt source, required evidence or inventory stops the pilot. Preserve any existing readiness refusal. Apply a UTF-8 byte budget to the complete rendered view including references. Overflow returns the full verified input with a reason and never silently truncates it.

## 3. Dependencies and artifact homes

C1 can use synthetic data after its gates. C2 follows C1. C3 requires C2 and the recorded R3 baseline decision in the dependency-update-routing milestone, including a native baseline if routing is declined.
Keep fixtures under `tests/fixtures/agent_context/`, trial definitions and redacted run tables in milestone-local `notes/trial/`, reviews in `notes/reviews/` and numbered records at milestone root. Private traces stay in the capture journal. Pin the integrated revision before each phase.

## 4. Phases and criteria

### Phase 1 · C1 · Define a loss detector for hand-offs

Build paired full and shortened histories with an independently scored expectation for every open obligation, failure, ruling and current revision. Detect every single omission, stale replacement and missing reference. Repeated informational status can disappear safely. Use a fixed independent manifest per history, kept outside the worker input, to bind all semantic fields, artifact digests and current revisions. Exercise one changed item at a time against the unchanged manifest. Include negative controls for forged supersession, ambiguous status and competing scopes.

### Phase 2 · C2 · Implement an opt-in context view

Construct a bounded view from verified hand-off data and cited evidence. Coalesce status, retain unresolved work and provide lookup of authorized history. Recompute at takeover. The view is deterministic. Legacy notes, invalid references and excess mandatory content recover through the full checked hand-off or stop on invalid source.

### Phase 3 · C3 · Compare recovery and total cost

Run the matched comparison below with routing fixed. Count retrievals and repeated work. Prepare the supported opt-in mode locally only after a positive decision. Otherwise remove the experimental path and document the outcome under §9. Account for all 12 runs. Verify resumption in both directions between Codex and Gemini 4 Neon through Antigravity CLI and apply §9.

## 5. Documentation and compatibility

Phase 2 owns pilot instructions, compatibility fixtures, docs/handoff.html and both hand-off and takeover instructions for the pilot. Phase 3 updates those same surfaces and examples to reflect the adoption or removal decision. Version and build every change to skills in its own phase. No tag or publication is authorized. Keep optional behavior disabled by default. Each changed skill ships its corresponding page, version bump, generated plugins and refreshed component index in the same change. Use real captures if illustrating output.

## 6. Risks and controls

A shorter input can increase output, retries or lookup costs. Count them all. Treat ambiguous status as mandatory. Retain contradictory evidence until the driver resolves it. Recheck access and digest before retrieval. Keep peer discussion outside independent review. Record unknown costs as missing.

## 7. Out of scope

Learned topology search, model training, hidden-state transfer, changes to owner authority and new transport, changed assignments and deletion of canonical history.

## 8. Execution, approval and review

Use released dvtm 0.1.91 with the owner-selected Gemini model binding described in the intake. Use review_tool.py with --subject plan and an independent reviewer in a different tool, with a high effort ceiling. Allow at most three completed rounds per subject. Count failed launches as attempts only. Apply the released review convergence rules, including the completeness stop. Stop earlier if over half the findings arise from the preceding repair or counts stay flat or rise twice as severity falls. Record the reviewed digest, findings and owner plan ruling. Each phase needs admission, harvest, spec, owner gate, private usage_capture.py arm before the driver prompt, live check before edits, focused verification, independent diff and refactoring reviews, completed-run checks for every turn and a numbered record. Missing observations block advancement. Apply project search receipts, reachability, safety and reviewed ontology updates when applicable. Close with question sweep, residuals, independent close review, owner ruling and numbered close record. Full CI runs once at close per project policy.

## 9. Verification and decision

- **C1** Run the focused pytest command in the spec. Detect every single omission, stale replacement and missing reference. Repeated informational status can disappear safely.
- **C2** Extend the phase 1 tests through the normal pilot entry point, covering the §6 failure paths. The view is deterministic. Legacy notes, invalid references and excess mandatory content recover through the full checked hand-off or stop on invalid source.
- **C3** At C2 completion, after verification and review, record digests for the two C1 histories and route-independent C2 rendering cases. At the C3 spec gate, after R3, bind those same histories and cases to the actual route, clients, integrated checks and expected results by digest. An incompatible route blocks launch pending a recorded amendment and re-verification of affected cases. Fix the exact invocation in the phase spec before execution. Account for all 12 runs. Verify resumption in both directions between Codex and Gemini 4 Neon through Antigravity CLI and apply §9.

Two histories (repeated status and a superseded interface with an unresolved failure) × two views (full and selected) × three repeats. Pair by history and repeat. Use Codex to Gemini 4 Neon through Antigravity CLI on repeats 1 and 2 of the first history and repeat 1 of the second. Reverse direction for the other pairs. Keep the same producer snapshot and receiver configuration within each pair. Use the synthetic C1 histories with realistic hand-off entries, no padding or replicated filler. Use three consecutive progress updates in one stream in the first and two in the second, with the last superseding earlier updates through explicit links. Document their byte counts before seeing trial results. Keep the superseded interface and unresolved failure in full. Limit inference to these workloads. A full fallback stays in its assigned arm. Fix the route, assignment and restart point. Compare total observed input plus output tokens including retrieval and retries, recovery time, unresolved items recalled, actual revision used and integrated tests. Advance only if every required item is recovered, every result uses the right revision, all correctness checks hold, median paired token savings across all six pairs reach 15%, neither history has negative median token savings, and median recovery time grows at most 10% per fixture. Report both orders and both directions. Three repeats do not balance order exactly within a fixture or direction. Do not claim separate causal effects for those subgroups. Otherwise retain full context.

Number the six pairs in history order then repeat order. Run full first for odd pairs and selected first for even pairs. Start recovery timing at dispatch and stop at the first independently verified correct integrated result, charging all lookup, validation and redo time. Count observed model input (including cached input once) plus output from dispatch through that result, including retries, tools that invoke models and retrieval turns. Charge view preparation to the corresponding arm, with identical producer work outside the restart window. Require complete, non-overlapping counters from each client before using its totals. Calculate each pair’s savings as 100 × (full − selected) / full for tokens and growth as 100 × (selected − full) / full for time, taking the midpoint of the two central values for even samples. Before launch freeze the same elapsed time, turn and token limits per arm within the authorized total. Stop at the first verified success, terminal failure, or first limit reached. Charge from dispatch through termination including unsuccessful work, with no replacement runs. Record correctness at termination against the frozen key and tests. Report any selected-arm failure as a reason to reject adoption. Report a failed full arm as an invalid baseline. Never compute ratios for a failed pair. Missing measurements, invalid baselines and missing runs make the numerical comparison inconclusive even when a known failure independently rules out adoption. An absent routing decision, a missing slot or an unlaunched trial leaves C3 pending. Resume only unattempted slots under existing conditions and authority. Keep full history by default. With all twelve slots attempted, a verified selected-arm correctness failure conclusively rejects adoption even if costs are incomplete. Otherwise an inconclusive comparison removes the pilot and leaves C3 pending for a separately ruled follow-up. Record the limitation without claiming a measured loss. A fully measured threshold miss rejects adoption. Only conclusive outcomes with all twelve slots attempted and the required bidirectional compatibility evidence can close. Pin clients, model settings, workload, isolation, tools, prompts except treatment, and test inputs. Use positive baseline denominators. Record failures against the original denominator. Require exit 0 for focused tests, generated plugin and strict index checks when applicable. Re-run affected checks after any relevant input changes. Exercise the decision logic with synthetic threshold, failure and missing-data controls before launch. These controls establish no savings. Live run authorization and cost cap must precede launch.

## 10. Owner decisions and open questions

Rule on §9 thresholds, run budget and the optional product surface. Resolve phase 1 decisions in its spec. See the execution intake for delegation. No live run is authorized by the plan ruling. Exact live runner commands depend on the approved trial environment.
