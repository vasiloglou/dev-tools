# Objective coverage

Amendment for [#323](https://github.com/vasiloglou/dev-tools/issues/323), 2026-12-30. Ruling 002 approved the earlier plan. The installed dvtm changed to 0.3.21 during phase 2. A new native start now requires a reviewed declaration. Preserve both existing checkpoints and their evidence. This migration assigns only the remaining integration and replay checks to phase 3. It retains the four original criteria and adds two owner requirements. Keep all three close commands.

The requested product behavior is enforcement by the installed tools. The two concurrent stages are a test case. Phase 2 exercises real workers. Phase 3 must read back the resulting gate decisions and retained evidence and assert their effects, including refusal without a successful transition. Exercise both installed packages. The four verbatim clauses below come from §1, retained at b609c99a. The owner added two criteria on 2026-12-30 via the active #323 session. Preserve the intake changes from PR #333 at e14aaa4e. The local package candidate must advance beyond release 0.3.21.

> With auto=true and sufficient permissions and budget, collect all missing permissions once upfront, including every required review through independent milestone close. Then proceed through all phases, #323 coverage checks, in-scope corrections, re-verification, required reviews and verified milestone close with zero additional owner prompts or waits for another owner message. The new gates must retain their ability to reject missing evidence. Do not weaken checks or infer permission for changes of owner intent.
>
> make the uninterrupted auto=true regression a standing check for every dvt change. Include this in your phase 3 amendment. Wire the focused offline end-to-end test into the automatic macOS Phase checks for every dev-tools PR and into the release gate for the exact candidate. Use the same test for both packaged providers, keep the full suite manual and avoid paid services. Fail on a missing, skipped or timed-out scenario, a second owner prompt after complete authorization, or missing verified close. Preserve refusal outside granted scope.

Exercise real installed intake and native milestone transitions on beast-3, using controlled offline reviewer responses. Capture every prompt and supply a single authorization. Assert exactly one initial prompt, zero subsequent prompts, a failed coverage gate, a correction and re-verification. In the offline scenario fail on a stall, an unreviewed implementation revision, a missing phase review or a missing independent close review. Read back and verify the close evidence. A changed request still needs a separate owner ruling. Verify both entry points and a failing control on beast-3. Keep runner and release digests current. Report commands and local results separately from hosted enforcement. No publication, protection edits or merge.

An owner asks for parallel proposals and comparisons. A spec times both but only implements parallel proposals. Before delegated approval, show which stage is missing and what would prove it. At close, every original outcome must have current implementation and acceptance evidence or an explicit owner change of scope. A successful benchmark alone cannot settle the request.

dvt-plan-review {"driver":"codex","decision":"owner selected","rounds":[1,2],"budget":2,"stop":"Stop plan reviews after round 2, repair findings and continue automatically if the gate permits."}
dvt-objectives {"version":1,"revision":"dev-tools#323@2026-12-28T15:59:01Z + owner auto-close amendment@2026-12-30","clauses":{"c1":"Trace each owner outcome to a phase, implementation evidence and acceptance test. Flag missing or weakened coverage before delegated approval.","c2":"Distinguish measurement from implementation and simulated from live evidence. For concurrency, require observed overlap per eligible stage or a documented constraint.","c3":"Keep uncovered outcomes pending unless the owner explicitly changes scope. A review exception alone must not remove obligations.","c4":"Test refusal and successful coverage in both plugins, including an approved scope change. Report the missing outcome and the evidence needed to resolve it.","c5":"With auto=true and sufficient permissions and budget, collect all missing permissions once upfront, including every required review through independent milestone close. Then proceed through all phases, #323 coverage checks, in-scope corrections, re-verification, required reviews and verified milestone close with zero additional owner prompts or waits for another owner message. The new gates must retain their ability to reject missing evidence. Do not weaken checks or infer permission for changes of owner intent.","c6":"make the uninterrupted auto=true regression a standing check for every dvt change. Include this in your phase 3 amendment. Wire the focused offline end-to-end test into the automatic macOS Phase checks for every dev-tools PR and into the release gate for the exact candidate. Use the same test for both packaged providers, keep the full suite manual and avoid paid services. Fail on a missing, skipped or timed-out scenario, a second owner prompt after complete authorization, or missing verified close. Preserve refusal outside granted scope."},"outcomes":[{"id":"coverage-replay","clause":"c1","phase":"phase-3","behavior":"Recheck the approved proof mapping and refuse omitted or weakened outcomes before delegated approval.","kind":"live-effect","observations":["effect","outputs"]},{"id":"evidence-replay","clause":"c2","phase":"phase-3","behavior":"Verify observed effects and distinguish live overlap from simulated timing or a specifically allowed dependency when replaying each remaining outcome.","kind":"live-effect","observations":["effect","outputs"]},{"id":"continuity","clause":"c3","phase":"phase-3","behavior":"Keep every missing outcome pending unless a separate explicit owner decision changes that outcome. A reviewer cannot waive it.","kind":"live-effect","observations":["effect","outputs"]},{"id":"installed-scope","clause":"c4","phase":"phase-3","behavior":"Show both refusals and successful owner amendments with remaining proof in both plugins and workflows. Name the missing outcome and required evidence.","kind":"live-effect","observations":["effect","outputs"]},{"id":"auto-close","clause":"c5","phase":"phase-3","behavior":"Authorize all required actions once at intake and verify automatic recovery, independent reviews and completion across phase boundaries through verified close.","kind":"live-effect","observations":["effect","outputs"]},{"id":"standing-check","clause":"c6","phase":"phase-3","behavior":"Run the same paired offline scenario for every PR and exact release candidate. Reject absent evidence, stalls and scope violations.","kind":"live-effect","observations":["effect","outputs"]}]}
dvt-mvp {"version":1,"outcome":"Refuse a spec that substitutes simulated comparisons for live overlap","core":["phase-1"],"requirement":"coverage","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_spec_coverage","expected":"Both plugins refuse delegated approval naming comparisons and missing live overlap, then accept a spec requiring live overlap for both stages","checkpoint":"First focused run within 60 minutes of authorized phase-1 implementation. Report the gap and reassess if missed."}

## 0. Binding design rules

Apply the seven rules in CONTRIBUTING.md under What makes a change easy to accept by name in each spec. Use Incremental from .devtools/gnd-adoption.json. Extend the phase decision model one decision at a time. Test the real consumer and reverse the rule to prove the consumer consults it. Keep evidence extraction independently tested.

Use the shipped GND family through phase_tool.py judge_phase_facts and the existing application extension route. Prove objective_covered at Milestone.coverage, evidence_sufficient at phase_verification.py phase_check and scope_change_valid at milestone_state.py binding. Use the same decisions at roadmap gates and close. The adoption line names the first integration point. Do not register methods as unary --rule consumers or require adopters to install project-local decision files.

dvt-prerequisites {"version":1,"outcome":"coverage","input":{"revision":"1f642e2388545b50f29119994085cab6fec36908","path":".planning/milestones/verified-milestone-close/notes/phase-1-corpus","sha256":"255b3edd14ae365cb3cce9611ce92a5e4215d429d2581993617a7eeb6c16310b"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_spec_coverage","edges":[],"adoption":{"mode":"incremental","decisions":["objective_covered","evidence_sufficient","scope_change_valid"],"consumer":"skills/phase/process-phase/scripts/milestone_state.py:coverage","application":"extend"}}

## 1. Scope, sources and authority

The four original criteria in #323 and both owner amendments govern both plugins. Use the two-stage request above as the new case and the bound corpus cases C and D as historical controls for authority and delegation. No upstream product change is needed. The earlier probe at 4bf9166d returned owner_required=false for both specs in both packages. It exercised planning signals only. At 1f642e23 phase_tool.py compares obligation declarations and milestone_state.py coverage checks mappings supplied by the receipt. Neither comparison establishes whether the original request survived. Reproduce at the approval boundary before changing it.

Owner acceptance excerpt from #323 at 2026-12-28T15:59:01Z, in source order.

> Trace each owner outcome to a phase, implementation evidence and acceptance test. Flag missing or weakened coverage before delegated approval.
>
> Distinguish measurement from implementation and simulated from live evidence. For concurrency, require observed overlap per eligible stage or a documented constraint.
>
> Keep uncovered outcomes pending unless the owner explicitly changes scope. A review exception alone must not remove obligations.
>
> Test refusal and successful coverage in both plugins, including an approved scope change. Report the missing outcome and the evidence needed to resolve it.

## 2. Contract proposal and product behavior

Preserve a reviewable excerpt of the request and its source revision. At intake enumerate independently observable outcomes, including each eligible stage. Compare the list with the original wording during plan review. Surface ambiguity to the owner. A digest detects edits but cannot detect a misreading. Bind each outcome to a stable obligation, responsible phase, expected behavior, implementation location and acceptance command. At spec review require the intended proof and test, with actual results due at verification. Reject omissions even when both the spec and receipt omit the same ID.

Reuse the existing obligation and requirement mapping with a versioned outcome declaration. A checklist alone cannot prevent a delegated approval. Keep the source stable across amendments and compare each new draft against it. Return the outcome, phase, missing proof and corrective action. Keep ordinary non-concurrency requests free of overlap requirements.

The plan fixes a versioned outcome list. Each entry carries id, source clause, phase, behavior, proof kind and required observations. For each concurrency stage require live implementation with stage identity, two distinct nonempty work items, start and finish per item on a shared clock, positive overlap and verified outputs. The spec must structurally reference the same outcome and proof kind, include every required observation and identify the implementing path and executable assertion. An omitted observation fails even if labeled live. Phase 1 verifies intent. Phase 2 checks actual events and outputs from the exercised implementation against the bound test and revision. A flag or aggregate duration cannot supply an event.

New starts require milestone-phase/3 with objective bindings. Replay existing v1/v2 approvals only for work already started at a committed historical checkpoint. Unstarted phases of old plans require a reviewed plan amendment and v3 before start. Preserve completed histories. Require the new contract at plan approval, including the first approval after migration. Removing the declaration or presenting an old receipt at a new start fails.

Read the original set from the first approved plan commit along first-parent history, or the first explicit migration ruling for old work. Preserve that baseline on replay. For a scope change require a unique DEC-NNN row in the planning root DECISIONS.md using owner_row, marked objective-change with the outcome ID, original and replacement plan digests and a description of old and revised scope. Record only an actual explicit owner decision. This uses the existing label-based trust model and supplies no cryptographic proof. Both personal and delegated approvals require that separate row. Recheck the chain of amendments at each gate.

## 3. Dependencies and artifact homes

Adapt component phase.state. In skills/phase/process-phase/scripts/ use phase_tool.py planning signals for early diagnostics, milestone_state.py approval_at and coverage for enforcement and phase_verification.py close_check for final replay. Check the equivalent roadmap plan approval and completion paths in phase_tool.py. Share one decision across those callers. Keep intent with the plan, planned evidence with the spec, results with the existing verification evidence and scope rulings in the owner's decision history. Keep old approved records readable. No external service is required.

Both workflows are required in dvtm and dvtp. For roadmap work keep the source and original outcomes in NN-CONTEXT.md at the first committed approved plan set. Bind each outcome to a plan and test in NN-PLAN files. Refuse incomplete mapping before advance to plan_approved, require the versioned binding for every new advance, and reconcile evidence at complete before deferral processing. Apply the same DEC-NNN rule using the plan-set digest. Preserve previously completed phases and require migration of any unstarted work. Exercise the two-stage case in all four plugin and workflow combinations.

## 4. Phases and obligations

### Phase 1 — Protect the requested scope

dvt-obligation {"id":"coverage","producer":"phase-1","consumer":"phase-1"}

#323 criteria 1 and 4. Start with two independent live stages. Use the public planning and approval paths in both packages. Preserve the two IDs while weakening only the second test to a simulation. All declared commands may exit 0. Refuse before delegated approval and explain the missing proof. Also refuse a dropped outcome, an unassigned phase and a missing acceptance command. Accept a complete specification without demanding future run output. Apply to newly started work and preserve historical approvals.

Phase 1 also owns intake under coverage. Embed the owner excerpt and immutable source reference in the canonical plan or roadmap context and include them verbatim in plan review material. Compare the enumerated outcomes to the excerpt at review. Refuse missing source, revision, unmapped clause or unresolved ambiguity at the plan gate. Require an owner clarification when wording cannot be resolved. Test an omission during enumeration, a live label missing the interval assertion, deletion of the declaration, new work presenting an old receipt, and historical replay. Phases 1 and 2 began under the previous protocol. Phase 3 adopts the installed milestone-phase/3 contract after review of this amendment.

### Phase 2 — Verify the behavior

dvt-obligation {"id":"evidence","producer":"phase-2","consumer":"phase-2"}

Depends on the verified phase-1 record. #323 criteria 2 and 4. Bind implementation and executed assertions to the approved outcome, revision and stage. Keep timing separate from implementation and live execution separate from simulation. Exercise two real local workers per eligible stage with a synchronization barrier, distinct work IDs, observed overlapping intervals and checked outputs. Serial work, an empty stage, an offline substitute, stale evidence or a trace from the other stage leaves the outcome pending. A documented dependency must demonstrate why overlap is ineligible and retain a functional assertion. A constraint that removes requested behavior needs the owner's scope ruling.

### Phase 3 — Preserve pending outcomes through close

dvt-obligation {"id":"coverage-replay","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"evidence-replay","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"continuity","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"installed-scope","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"auto-close","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"standing-check","producer":"phase-3","consumer":"phase-3"}

Depends on the verified phase-2 record. #323 criteria 1 through 4 and both owner amendments. Reconcile the original set with current evidence on resume, amendment, completion and close. Require an explicit owner ruling naming the affected outcome, old and revised scope and bound plan revision. Keep the original visible in history. Refuse a review exception, delegated waiver, unrelated ruling or edited evidence. Demonstrate successful close both with full proof and with a valid owner amendment and proof for the remaining scope. Replay historical controls and both installed workflows.

In both approval modes exercise a delegated plan amendment, a sweep residual, an obligation deferral and a receipt clarification that each remove comparisons without a scope decision. Each must fail. Include roadmap completion with a deferral, a stale DEC row and a valid decision changing only comparisons.

### Phase 3 acceptance details

The continuity requirement in section 9 is the phase 3 selector for all six obligations. In tests/test_objective_coverage.py, test_scope_at_close must exercise the approval gate, verify actual interval intersections and results for both stages against the retained phase 2 format and demonstrate serial refusal. Require full-proof success as well as successful owner amendment. The same selector must invoke the paired offline auto-close and standing-check exercise. Preserve the first two phase records. Exercise milestone_state.py binding, phase_tool.py roadmap gates and phase_verification.py historical and close checks.

Use the installed milestone intake decision and record interface and real native commands. Drive the offline journey from the actual workflow state in a disposable repository. Count every request for an owner answer, including an unresolved permission or wait at a boundary. Supply exactly one answer covering all required local actions and reviews. A second request fails. Bound subprocesses and repeated transitions. Retain phase and close review evidence for the tested revisions. Fail a real coverage gate for missing proof, assert that the state did not advance, repair within scope and require a fresh successful verification. Check an out-of-grant refusal independently. Verify the final close record, attestation and replay. Exercise both dvtm and dvtp with controlled offline reviewer responses. The deterministic driver measures installed workflow decisions and prompts. It makes no claim about the choices a live model will make. No paid service participates in the exercise.

Use one offline entry point, devtools/auto_close.py, for both providers. Run it through the existing macOS Phase checks job in .github/workflows/gates.yml and through devtools/release_plugins.py check_behavior on the exact candidate. Keep the full suite manual. Provision required tools and bound the job above the measured paired scenario time, with an explicit inner timeout. Update the pinned job steps in tests/test_ci_local.py, candidate materialization, devtools/ci_local.sh, tests/test_release_plugins.py and the reviewed workflow, script and fixture hashes. Use isolated inputs and no release credentials. Fail for missing, skipped or incomplete results from either package. Verify the actual job command and release function on beast-3 with positive and negative controls. The owner requested local verification separately from hosted enforcement and excluded publication and protection changes. Local executable wiring and both successful entry points satisfy this milestone. Report hosted enforcement separately as unverified until a PR runs.

Before integrating, check PR 336 and main. Preserve PR 333 intake behavior from e14aaa4e, including the tests, and subsequent approved changes in the affected paths. Keep review, resume and budget guidance from 336 when available. Resolve component and parity metadata on the combined source, use release_plugins.py bump above the current approved version and regenerate both packages. Update user guidance and CONTRIBUTING.md. Do not publish or merge to main.

The owner selected two plan rounds total. Repairs after round 2 use dvt-plan-delta and carry no new reviewer opinion. The offline implementation and close review assertions apply to the scenario only.

### Phase 4 — Replay completed phases and shorten the gates

dvt-obligation {"id":"history-replay","producer":"phase-4","consumer":"phase-4"}
dvt-obligation {"id":"parallel-gates","producer":"phase-4","consumer":"phase-4"}

Depends on the verified phase-3 record. The first close review found that the candidate reports a phase completed under a version 1 proof as pending, against section 2. Replay such a phase on its original protocol when it has no objective report. Keep refusing a version 1 proof on active work, a missing report for a version 2 proof and an invalid report of either version. Run the independent cases of the three close commands in parallel with every case and assertion retained. No outcome is added, moved or removed.

## 5. Documentation, installation and compatibility

Each phase owns its tests, skill instructions, paired installed cases, component index and corresponding docs/milestone.html and docs/phase.html changes. Follow CONTRIBUTING.md under Every feature ships in both plugins. Check devtools/plugin_inventory.json and tests/fixtures/plugin-parity/cells.json, keep transitional maps empty and exercise Claude Code and Codex invocation paths. Regenerate through devtools/release_plugins.py bump for skill changes. Never edit generated packages by hand. Phase 3 owns final compatibility evidence.

## 6. Risks and required controls

Test a new plan missing its declaration so deleting the field cannot select legacy behavior. Use prior committed approval history to identify legacy work. Reject duplicate IDs and stale bindings. Show a nonscheduling example where a live file write is required and a dry run is insufficient. Keep raw private traces outside Git. Synthetic fixtures prove verifier behavior only.

## 7. Outside scope

No parallelization of the reporting project, scheduling experiment, new review provider, paid workload, retrospective rewrite or general natural-language scoring. No changes to #288 or other held studies.

## 8. Execution, approval and review

Commit the draft only with owner authorization. Use review_tool.py with the two owner-selected independent Claude Code plan rounds, classify findings and record the delegated plan ruling against the final digest. Each phase needs a spec, delegated owner gate, locked failing case, implementation, focused verification, independent diff and refactoring reviews and a record. Require private token capture, live driver confirmation and completed-run evidence. Preserve owner-only scope decisions. Close requires independent review, question sweep and a close record. No publication is authorized.

## 9. Verification and close

Run focused commands only on beast-3. The selectors below are planned tests. Phase 1 must name comparisons in the refusal and admit the corrected spec. Phase 2 must distinguish observed overlap from serial or simulated work. Phase 3 must block unsupported close and accept both valid histories. Assert public results and diagnostics in both packages. Run the plugin build check after regeneration. Pin exact installed case selections at each spec gate.

Each selected pytest node must install and invoke both generated packages through their public entry points in isolated projects in both modes. Assert package origin and the four executed combinations, fail on any skip, and include paired success and refusal cases in the installed parity catalog. The build comparison alone cannot establish behavior. Run the listed focused cases and their targeted wiring and refusal controls on beast-3.

dvt-close {"phases":["phase-1","phase-2","phase-3","phase-4"],"questions":["Which owner outcomes were implemented and which were explicitly changed?","What observations establish overlap or justify a constraint for each eligible stage?","Which approval and close paths were exercised in both plugins?"],"requirements":{"coverage":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_spec_coverage","evidence":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_stage_evidence","continuity":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close"},"slow":{"command":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","trigger":"After regeneration and at close on beast-3","reason":"Verify generated plugin contents against shared source"}}

## 10. Owner decisions and open questions

The owner delegated milestone rulings with auto=true. On 2026-12-30 the owner chose Fix both for the two phase 4 obligations, with one rerun of the close commands and one more close review. No scope reduction is delegated. Verify the version boundary with the phase-1 cases. Specs may refine serialization and diagnostic wording while retaining all required observations. Record missing evidence as pending. No implementation or review budget is inferred from the first-result checkpoint.
