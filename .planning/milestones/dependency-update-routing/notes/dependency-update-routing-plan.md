# Route dependency updates to active workers

Draft · 2026-12-11 · 4 phases · auto=false. Claude Code reached its weekly limit in plan-r1. See notes/reviews for subsequent independent verdicts and reviewed digests. Plan gate and [phase 1 spec](phase-1-spec.md) ruling pending.

Find whether timely notice of a contract change prevents a dependent worker from redoing work. Completion requires every criterion in §4, the measured adoption decision in §9, compatibility evidence and a reviewed close record. A negative result can close the experiment.

## 0. Binding design rules

A. Authority stays with the owner and driver. Reviewers receive only the authorized frozen packet.
B. Verify exact artifact bytes and retain the history needed to reconstruct use.
C. Change one variable per comparison. Preserve failed observations and private token evidence.
Apply all seven project rules in [project policy](../../../../.devtools/project.md) to each spec.

## 1. Scope, sources and authority

Planning baseline `fa7dc5308443bc88264c4c340465f0d3b8dc01c7`. Admission `3b9a48499e0bccc774b94c9adb7b3e4c0d79d4bae11b36dea71d992edfc2c07c`. The owner requested plans for [#112](https://github.com/vasiloglou/dev-tools/issues/112). The December 10 research note “Route development updates by dependency” motivates a trial. Published benchmark results supply hypotheses. All budgets below are proposals.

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

Start R1 after the plan and spec gates. R2 follows R1, R3 follows R2 and R4 follows R3. The [context plan](../../agent-context-selection/notes/agent-context-selection-plan.md) consumes the recorded baseline.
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

Two fixtures × three arms × three repeats. Compare single implementer, ordinary native delegation with steering allowed and the same delegation with coordinator notices. Give both parallel arms the same producer event at the same checkpoint. Count stale edits, retries, duplicated changes, missed dependencies, first verified use, message count, focused and integration results, total tokens and elapsed time. Advance only with fewer stale edits in at least two of three dependent pairs, zero new correctness or review failures and at most 10% median token and time overhead on independent work versus native. A tie retains native steering. If relay time exceeds 25% of publication-to-use delay in two dependent runs, propose a separate paired direct-delivery trial under a new budget.

Alternate order within pairs. Pin clients, model settings, workload, isolation, tools, prompts except treatment, and test inputs. Use positive baseline denominators. Missing runs or usage make the decision inconclusive. Record failures against the original denominator. Require exit 0 for focused tests, generated plugin and strict index checks when applicable. Re-run affected checks after any relevant input changes. Live run authorization and cost cap must precede launch.

## 10. Owner decisions and open questions

Rule on §9 thresholds, run budget and the optional product surface. Resolve phase 1 decisions in its spec. No delegation recorded. Exact live runner commands depend on the approved trial environment.
