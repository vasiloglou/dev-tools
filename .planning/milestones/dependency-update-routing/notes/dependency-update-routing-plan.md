# Route dependency updates to active workers

Draft amended 2026-12-11 after [plan-r2](reviews/plan-r2/review.md). Four phases. [Execution authority](auto-intake.md) now includes auto=true. The plan gate and [phase 1 spec](phase-1-spec.md) ruling are pending.

Find whether timely notice of a contract change prevents a dependent worker from redoing work. Completion requires every criterion in §4, the measured adoption decision in §9, compatibility evidence and a reviewed close record. A negative result can close the experiment.

## 0. Binding design rules

A. Authority stays with the owner and driver. Reviewers receive only the authorized frozen packet.
B. Verify exact artifact bytes and retain the history needed to reconstruct use.
C. Change one variable per comparison. Preserve failed observations and private token evidence.
Apply all seven project rules in [project policy](../../../../.devtools/project.md) to each spec.

## 1. Scope, sources and authority

Planning baseline `fa7dc5308443bc88264c4c340465f0d3b8dc01c7`. Admission `3b9a48499e0bccc774b94c9adb7b3e4c0d79d4bae11b36dea71d992edfc2c07c`. The owner requested plans for [#112](https://github.com/vasiloglou/dev-tools/issues/112). The December 10 research note “Route development updates by dependency” motivates a trial. Published benchmark results supply hypotheses. The trial budget is recorded in §10.

| Source and obligation | Phase and gate |
|---|---|
| #112, GPTSwarm and G-Designer · vary recipients with role prompts fixed | R1 replay, R2 recipient checks, R3 comparison |
| skills/components/scripts/components_index.py, facts · static hints miss dynamic consumers | R2 declared fallback and ambiguity tests |
| skills/milestone/process-phase/references/verification-selection.md, input boundaries · invalidate stale results | R1 revision oracle and R2 recovery |
| #112, Codex comparison · isolate optional peer transport | R3 relay measurement and R4 decision |
| skills/milestone/process-phase/references/agent-delegation.md, adversarial review · preserve independent judgment | Every phase, packet inspection |
| .devtools/project.md §§ Gates and Review instrument · evidence and distribution | Every phase, §§5 and 8 through close |

## 2. Contract proposal and product behavior

The driver maintains the current contract revision per phase and assignment. A producer can announce intent before edits. Once a revision is available, the driver verifies the producer, predecessor, immutable commit and path or digest, then sends the affected workers an event ID, contract, old and new revision, artifact location and expected action. Each worker verifies the bytes and reports the revision actually used with its result. An acknowledgement alone cannot satisfy verification. Reassignments consult the current revision before starting. Serialize concurrent changes per contract through the driver and escalate forks. A change to approved scope returns to the owner gate.

## 3. Dependencies and artifact homes

Start R1 after the plan and spec gates. R2 follows R1, R3 follows R2 and R4 follows R3. The separate agent-context-selection milestone consumes the recorded baseline at C3.
Keep fixtures under `tests/fixtures/dependency_routing/`, trial definitions and redacted run tables in milestone-local `notes/trial/`, reviews in `notes/reviews/` and numbered records at milestone root. Private traces stay in the capture journal. Pin the integrated revision before each phase.

## 4. Phases and criteria

### Phase 1 · R1 · Build a replay oracle for revision delivery

Replay independent work and a producer changing a shared JSON field while another worker edits its reader. Identify the first edit using superseded bytes. Distinguish sent, received, verified and used. The scorer detects every seeded stale edit and missing observation. An independent edit and a verified current edit yield zero stale edits.

### Phase 2 · R2 · Implement coordinator routing in an opt-in pilot

Bind declared producer and consumer contracts to active assignments. Use reverse component_uses and component_runs to suggest recipients for driver confirmation. Relay a pinned revision through existing steering. Resolve missing acknowledgements from the authoritative artifact before dependent work. Only active affected workers get a notice. Duplicate, reversed, lost, ambiguous and tampered updates cannot authorize stale work. A resumed Claude Code or Codex worker verifies the same bytes.

### Phase 3 · R3 · Compare ordinary steering with routed notices

Run the matched comparison below. Report publication-to-use delay and first cause of each redo. Record the selected baseline for the context milestone, including a decision to keep native steering. Account for all 18 runs, including failures. Apply §9 before proposing rollout.

### Phase 4 · R4 · Integrate the supported outcome

If adopted, expose the opt-in rule in the milestone delegation guidance and document recovery. Otherwise retire experimental entry points and retain the comparison and fixtures. Exercise the selected workflow from a fresh project on both harnesses. Default legacy work and frozen review inputs remain compatible.

## 5. Documentation and compatibility

Phase 2 owns pilot instructions and compatibility fixtures. Phase 4 owns the release decision, examples and docs/milestone.html and the delegation reference. Keep optional behavior disabled by default. Each changed skill ships its corresponding page, version bump, generated plugins and refreshed component index in the same change. Use real captures if illustrating output.

## 6. Risks and controls

Missing static edges require explicit contract declarations and driver reconciliation. Deduplicate retries by event and recipient. Reject conflicting reuse of an ID. Never roll a consumer back on late delivery. An absent update is detected by checking authoritative state at use and integration. Keep peer discussion outside independent review. Record unknown costs as missing.

## 7. Out of scope

Learned topology search, model training, hidden-state transfer, changes to owner authority and context pruning, repartitioning and a new messaging service.

## 8. Execution, approval and review

Use released dvtm. Use review_tool.py with --subject plan and an independent reviewer in a different tool, with a high effort ceiling. Allow three completed rounds. Stop earlier if over half the findings arise from the preceding repair or counts stay flat or rise twice as severity falls. Record the reviewed digest, findings and owner plan ruling. Each phase needs admission, harvest, spec, owner gate, private usage_capture.py arm before the driver prompt, live check before edits, focused verification, independent diff and refactoring reviews, completed-run checks for every turn and a numbered record. Missing observations block advancement. Apply project search receipts, reachability, safety and reviewed ontology updates when applicable. Close with question sweep, residuals, independent close review, owner ruling and numbered close record. Full CI runs once at close per project policy.

## 9. Verification and decision

- **R1** Run the focused pytest command in the spec. The scorer detects every seeded stale edit and missing observation. An independent edit and a verified current edit yield zero stale edits.
- **R2** Extend the phase 1 tests through the normal pilot entry point, covering the §6 failure paths. Only active affected workers get a notice. Duplicate, reversed, lost, ambiguous and tampered updates cannot authorize stale work. A resumed Claude Code or Codex worker verifies the same bytes.
- **R3** Use the pinned trial or compatibility cases in §4. Fix the exact invocation in the phase spec before execution. Account for all 18 runs, including failures. Apply §9 before proposing rollout.
- **R4** Use the pinned trial or compatibility cases in §4. Fix the exact invocation in the phase spec before execution. Exercise the selected workflow from a fresh project on both harnesses. Default legacy work and frozen review inputs remain compatible.

### Matched comparison (plan-r2 F1, 2026-12-11)

Use one dependent fixture (a shared JSON field changes) and one independent fixture (the producer changes a contract outside the reader's assignment). Each has three repeats of three arms, for 18 assigned runs. The single implementer is descriptive. Each pair compares ordinary native Codex delegation, with steering allowed, against identical delegation with coordinator notices on the same fixture and repeat. Deliver the same producer event at the same checkpoint in both parallel arms. Alternate native-first and routed-first across repeats, starting in opposite orders across fixtures.

Record stale edits at edit time, retries, duplicated changes, missed dependencies, messages, first verified use, first cause of each redo, focused and integration exits, independent verdict, total tokens across participants and wall time per run. Use one monotonic driver clock for publication, relay dispatch and verified use. Count all participants once, including coordination. Measure the same interval from assignment to final result in both arms. Include failed slots, never substitute repeats.

Adopt only if all three conditions hold.

1. In at least two of the three dependent pairs the routed run has strictly fewer stale edits. A tie is no win.
2. No pair adds a correctness or review failure. Compare each required focused check, integration check and independent review with the matching native result across both fixtures. Require a successful routed result on each check for adoption.
3. Separately for total tokens and wall time, take the median of the three independent per-repeat ratios (routed minus native) / native. Both medians must be at most 0.10.

For each of the three routed dependent runs, divide publication-to-relay-dispatch time by publication-to-first-verified-use time for that same update. If at least two ratios exceed 0.25, propose a separate paired direct-delivery trial under a new budget. This comparison does not change the adoption rule.

Missing runs, usage or required observations, or a nonpositive required denominator, make the comparison inconclusive. Preserve native steering on an inconclusive or negative result. A missing mandatory run still blocks the R3 completion claim. A fully observed failure counts in its assigned slot.

Pin clients, model settings, workload, isolation, tools, prompts except treatment, and test inputs. Require exit 0 for focused tests, generated plugin and strict index checks when applicable. Re-run affected checks after any relevant input changes. Live run authorization and cost cap must precede launch.

## 10. Owner decisions and open questions

The 2026-12-11 owner intake limits R3 to 18 runs and R4 to two compatibility checks on existing subscriptions, $0 extra spend. No paid fallback. The plan gate rules on §9 and the conditional, opt-in surface in R4. The R1 spec binds edit-time scoring and addresses incomplete observations. Freeze live commands in the relevant specs before execution.
