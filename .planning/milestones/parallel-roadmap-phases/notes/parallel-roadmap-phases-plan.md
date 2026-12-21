# Run selected roadmap phases in parallel

**Revised draft for [#248](https://github.com/vasiloglou/dev-tools/issues/248) · auto=false.** The released review helper ran one [Claude Code review](reviews/plan-r1/review.md) on draft `a2378ad1` (SHA-256 `79f36075e421405e40b981549e183cf1c30ab3bdd8553ba2a94680b088ab62a5`). Claude requested changes. This revision addresses [F1–F9](reviews/plan-r1/FINDINGS.md) and has no second opinion. Plan gate pending. No phase has started.

**Goal.** Use the existing dispatcher to start four independent phases, admit 17.3 as soon as 17.2 is usable and protect the five-input join at 17.6. Keep the project's own phase workflow and history.

**Done when** both installed plugins show the same read-only preview and the same verified execution order constraints, survive a failed worker and an interrupted coordinator without duplicate work, and preserve milestone and single-phase calls. The example must finish with exactly one authorized integrated regression. Evidence comes from controlled workers and real local Git histories.

## 0. Binding design rules

Extend `process-roadmap` once. Reuse its scheduling loop, reservation book, capacity limits and host operations. Adapt the phase route's proof and recovery checks for multiple commits per worker. Use the phase reader and one ordinary roadmap controller selection per worker. Keep milestone records and phase files in their respective workflows. Never change the saved workflow to satisfy a request.

Each spec addresses the seven [standing design rules](../../../../.devtools/project.md#standing-design-rules) by name and [paired plugin delivery](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins). Scope, authority and successful verification are distinct checks.

## 1. Scope, sources and authority

The owner selected an evidence-lane milestone through the reviewed plan gate, with local planning commits only. The [project roadmap](../../../ROADMAP.md) assigns no predecessor. No earlier plan, ruling or separate question register exists for this milestone.

**Observed on main** at `016de5403ee3e253566dd875c29954d06d77e665`, release 0.2.103. In a committed phase project on beast-3, the issue's Codex selector with `--requested milestone` exited 1 with `requested milestone conflicts with the existing phase workflow`. With `--requested phase` it exited 0 with `phase` and warned about the fixture's missing catalog. The conflict is correct. The caller in `roadmap.py:delivery` always asks for milestone. The installed single-phase skill takes one ID.

| Obligation | Source and required result | Producer and first proof |
|---|---|---|
| O1 | #248 request and checkbox 1, phase template ROADMAP.md and `phase_tool.py:parse_roadmap`. Exact graph, prerequisites, scope conflicts and capacity, no writes. | 1 · G1 |
| O2 | #248 checkbox 2, [#171 close](../../parallel-milestones/006-close.md) and dispatch contract §Admission. Refill on verified events and require all five inputs for 17.6. | 2 · G2 |
| O3 | #248 checkbox 3, phase tool activate and complete, controller selection and governed completion. Preserve gates, isolate workers and reconcile shared files. | 2 · G2 |
| O4 | #248 checkbox 4, phase Verify and `phase_verification.py:roadmap_selection`. Apply only the approved cadence to the approved revisions. | 2 · G2 |
| O5 | #248 checkbox 5, dispatch contract §Recover and [prior question sweep](../../parallel-milestones/notes/close-question-sweep.md). Reconcile stops, failures and superseded proofs. | 2 · G3 |
| O6 | #248 checkbox 6, contribution rules and plugin inventory. Paired installations, compatibility, tests and supervisor instructions. | 1 · G1, retained through 2 · G3 |

## 2. Contract proposal and product behavior

Use the issue's proposed syntax in either namespace. Require explicit invocation. Map `phases=` to a distinct `--phases` argument at the installed entry. Keep existing NAME and select-by-slug forms on the milestone route. Reject mixed forms before effects.

~~~text
/dvtp:process-roadmap phases=17.1,17.2,17.3,17.4,17.5,17.6 preview
/dvtp:process-roadmap phases=17.1,17.2,17.3,17.4,17.5,17.6 run workers=4 auto=true
/dvtp:process-roadmap phases=17.1,17.2,17.3,17.4,17.5,17.6 status run-id=RUN
/dvtp:process-roadmap phases=17.1,17.2,17.3,17.4,17.5,17.6 resume run-id=RUN
~~~

**Run identity (F6).** The host issues a unique opaque run ID on authorized start and prints it with the selection. Map `run-id=` to `--run-id`. Key phase operations by project, workflow and ID, separately from milestone NAME. Require it for resume and for run-specific status. Without it, status only observes the graph. Validate argument syntax before private lookup. Match the canonical selection and entire saved grant to current authority before attaching. Refuse unknown IDs, another repository, changed selections, worker overrides or stale authority with no launch. A run ID grants no permission.

Read the configured planning root at a pinned commit. Use canonical string IDs including nested numbers. Validate headings and dependency tokens before the tolerant reader can discard or coalesce them. Reject empty, malformed, unknown, duplicate or aliased selections, ambiguous definitions, self edges, cycles in the dependency closure and omitted unfinished prerequisites. A completed external prerequisite supplies evidence only. Never add it to the selection. Show an explicit hold for missing or stale completion evidence. Distinguish a recorded status from a verified output.

| Phase | Needs | Expected with four free slots, verified 16.5, disjoint scopes and current grants |
|---|---|---|
| 17.1, 17.2, 17.4, 17.5 | 16.5 | Start all four before any finishes. |
| 17.3 | 17.2 | Start in the released slot while at least one sibling remains active. |
| 17.6 | 17.1 through 17.5 | Start only on a verified integration containing all five current outputs. |

Preview and status report each selected ID, satisfied and waiting edges with revisions, conflicting paths, current state, workers, free slots, pending gates and next action. Report unavailable observations as unknown. Read declared paths from phase plans or authorized host scopes. Missing scope permits preview and blocks a write until resolved. No registration, lock creation, private charge, files or ref changes. Recheck moving refs before returning. Standalone run or resume without a qualified host exits 2 with setup guidance.

**What preview proves (F5, F8).** Report dependency eligibility separately from permission to dispatch. Use the roadmap and completed set for the recorded graph. In the ordinary template fixture 16.5 is recorded, four phases are dependency-eligible, two wait, and no launch is authorized. Missing observations of proof, paths, gates or capacity remain visible in separate columns. In a second fixture the observer supplies approved scopes before Plan, four slots and verified evidence. Compare disjoint scopes with an overlapping pair and report which worker would wait. Reconcile later approved plan paths with the grant before implementing.

A usable input binds the full ID, accepted revision, original completion transition, evidence digests and the required output paths with their Git entries including deletions. Use the verified product delta as the default output set. For a pre-existing ordinary prerequisite such as 16.5 require an explicit trusted verifier decision binding these facts and the completion report to the pinned revision. For opted-in phases replay the native attestation and applicable governed evidence. Never fall back to ordinary approval on failed or missing required evidence. Require measured verification for newly dispatched workers. Before dispatch and acceptance check ancestry and matching output entries on the integration tip. A missing decision, replaced blob or unverifiable history holds the affected work.

**Dispatch.** Bind the project, Git common directory, provider, harness, starting revision, normalized graph, exact selection, positive worker ceiling, integration ref, delegation and verification schedule to fresh host authority. Bind each phase to its own branch, checkout, agent, authorized paths, inputs, gates and limits. Acquire shared reservations under the existing lock and reserve actual capacity before launch. Include concurrent coordinators, milestone workers and native waves. Use roadmap order to break ties and scan past blocked candidates. Recompute readiness after each settlement. Recheck authority before effects, on acceptance and on resume. A changed request needs a new grant. A selected phase that lacks a ruling waits.

**Reservations (F2, F7).** Preserve the version 1 book. Encode a phase owner as `roadmap-phase-` plus the canonical numeric segments joined with hyphens, independent of run ID, with internal unit `phase-1` for its one work item. Keep the actual full dotted ID in the authenticated ticket, selection, evidence and report. Check the binding before interpreting a row. A colliding milestone slug waits and can never supply phase evidence. Reject any attempt to reuse a mismatched owner. Verify active and held rows with the 0.2.103 reader.

Separate exclusive product and phase evidence paths from checkout-local copies of STATE.md, ROADMAP.md, REQUIREMENTS.md, DECISIONS.md and generated component catalog files. Enumerate exact configured files and allowed changes in the ticket. Audit both sets on every commit and in the live tree, including renames. Reject unrelated edits even inside an allowed file. Reserve only the exclusive set globally for each worker. Only the coordinator reserves shared paths globally before publication, including against native waves and earlier writers. Refresh and advance shared writer pins from the accepted integration revision alone. Never publish worker-local metadata pins. Revalidate merged decisions, protected inputs and catalog coverage. Unsupported reconciliations hold.

**Phase history (F1, F3).** Keep the protected base branch and its merge base for all existing native and governed comparisons. A dependent phase's mandatory comparison thus includes inherited changes. Additionally pin the accepted integration start and supply the reviewer with the phase-only delta from that start to the tested revision. Verify that the difference from the protected base to that start is exactly the accepted integration history. Hold unexpected ancestry or policy drift. Preserve both comparisons without narrowing any existing gate.

Bind each allowed commit to the attempt, expected parent, stage and paths. Authenticate intermediate checkpoints through the host, including preparation, tested revision, verification evidence and the separate completion commit. Audit the entire chain, including changes reverted later. On recovery distinguish a valid intermediate prefix from a replayable completion. Resume at the next authorized stage after settlement. Hold unexplained tip movement, gaps, rewrites and extra commits. Preserve the milestone route's single-commit check.

**Integration.** Each worker uses its own checkout's STATE.md and the ordinary phase tool for activation, branch registration, approval, verification and completion. Preserve any required decision for activation. Reserve decision IDs centrally before use. Keep shared metadata changes local until a single coordinator reconciles each verified topic into a separately authorized local integration ref. Serialize publication using the expected prior tip. Preserve topic ancestry and original evidence. Create a merge retaining both parents and exactly the union of their proved completions. Combine validated completion deltas, recompute the next phase and requirement statuses, retain decision entries and regenerate the component index from integrated sources. Hold conflicting decisions, code or plans for resolution. Never accept a worker's entire state file over a sibling's. Recheck the resulting tree, guarded transitions, evidence and affected tests before publishing a usable input. Start 17.3 from the accepted integration containing 17.2. Keep the base branch unchanged.

**Verification.** Retain the existing distinct regression command per phase. Where explicitly approved, select a separate focused regression for each of 17.1–17.5 alongside its focused requirement checks. Use the one full command only at 17.6 after integrating the five inputs and the final phase's changes, before accepting its result. Bind the result to that exact tested code and inputs. If integration changes tested code or pins, withhold completion. A failed or uncertain full run requires reconciliation and fresh authority before any repeat. Preserve ordinary defaults outside the selection. Hold incompatible policy or unavailable authority. Never satisfy a gate with a placeholder result.

**Recovery.** Bind full IDs, base and input revisions, accepted paths and digests, checks and integration tips to durable phase evidence. Keep private tickets, charges and operation state with the host. Verify committed evidence on a fresh read. A failed phase holds its descendants while independent work continues. Reattach authenticated live workers, settle stopped attempts once and retain unknown reservations. Reconcile a commit or integration completed before checkpoint before retrying. A changed predecessor invalidates affected descendants even if their output happens to match. Halt stale acceptance, require authorized refresh and reverification in dependency order, and preserve earlier records. For a stale active phase require fresh checks before acceptance. For a stale completed phase the required result is a durable hold identifying the obsolete proof and the need for an owner-authorized follow-up. No in-place replacement, automatic reopening or new successor format.

## 3. Dependencies and artifact homes

The admitted component search covered 55 of 55 modules. The index review found one older description, unrelated `cleanup.scan`. No indexed external dependency supplies this feature.

| Existing component | Adaptation |
|---|---|
| `milestone.preview` in `skills/milestone/process-roadmap/scripts/` | Adapt delivery and graph observation in roadmap.py. Share dispatch.py's coordinate, admission, settlement and recovery mechanics. Keep milestone manifest, ordered prefix and close semantics on their current route. |
| `phase.state` in `skills/phase/process-phase/scripts/` | Use the roadmap reader, phase_tool transitions, registration lock, milestone_execution reservation book and phase_verification receipts. Check the book schema against full phase identity and cross-workflow collisions. |
| `coders.controller`, `coders.capture` | Use usage_controller.py's existing single-unit `scope="roadmap"` selection through worker.py. Keep distinct private capture, review capacity and local close for each unit. |
| `routing.setup`, `commits.check`, `plugins.parity` | Retain provider checks, write guard and governed replay including merge parents. Extend independent installed cases. |

Incremental from `.devtools/gnd-adoption.json`. Propose a new rule application for the shared phase eligibility decision in an empty destination. Its first consumer is the roadmap preview, reused at admission and acceptance. Model selection validity, input readiness and available capacity from observed facts. Keep parsing, Git and host calls procedural. Bind new or changed decisions before coding, check each against its real consumer and bring any unsupported decision to the owner. The existing planning templates supply the baseline. No separate prerequisite build is required.

dvt-prerequisites {"version":1,"outcome":"O1","input":{"revision":"016de5403ee3e253566dd875c29954d06d77e665","path":"skills/phase/process-phase/templates/planning","sha256":"9f451cd68f3644d3e6455eee1e0588365bc3c0f3ef0e56309a704cc35e26e7c6"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_preview","edges":[],"adoption":{"mode":"incremental","decisions":["phase-selection-valid","phase-inputs-ready","phase-slot-available"],"consumer":"roadmap.phase_eligibility","application":"new"}}

## 4. Phases, deliverables and inherited residuals

### Phase 1

**G1 · Preview the six phases.** Build the issue fixture from the committed planning templates and drive the installed public entry. Show four dependency-eligible phases and two waiting phases. Assert both the ordinary and observer-backed readiness columns. Repeat with one slot, unavailable telemetry, conflicting file scopes and invalid graphs. Preserve the original milestone preview. Deliver the examples and paired refusal cases with this first usable result.

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O6","producer":"phase-1","consumer":"phase-1"}

### Phase 2

**Requires G1. G2 · Run the selection.** Use the same graph with real linked worktrees and controlled workers. Observe four overlapping starts, early 17.3, a verified join and the authorized cadence. **G3 · Recover the run.** Prove the same final accepted work under interruption and failure. Ship recovery with execution because releasing a worker without settlement can duplicate effects. Carry the intermittent failures from the [#171 sweep](../../parallel-milestones/notes/close-question-sweep.md) into the dispatch harness work. Preserve first failures, inspect event traces and report unexplained retries. Prior packet delivery and adapter qualification questions stay with their named owners.

dvt-obligation {"id":"O2","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O3","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O4","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O5","producer":"phase-2","consumer":"phase-2"}

## 5. Documentation, skill and compatibility surfaces

Phase 1 updates the shared process-roadmap skill, preview reference, docs/phase.html and docs/milestone.html. Phase 2 updates dispatch.md, worker examples, phase Verify guidance, docs/coders.html and applicable adoption guidance. Document installed and synced paths, required companions, and how to recover. Both clients can preview. Explain Codex's qualified host requirements and Claude Code's entry and refusal when no qualified execution route exists. No live qualification claim.

Each phase reviews [the plugin inventory](../../../../devtools/plugin_inventory.json), independent cases in [the parity fixtures](../../../../tests/fixtures/plugin-parity/cells.json) and all gate callers, keeps transitional maps empty, bumps and rebuilds both plugins from source, renews scope approvals with the owner and refreshes the component index. Include paired successful and refused cases. Use real captures if output changes.

## 6. Risks and controls

Race two starts for one phase and for the last slot. Include directory aliases, renames, native waves, disjoint topics touching shared metadata, revoked authority, stale branches, divergent predecessor bytes and changes during acceptance. Check actual writes against permitted paths. Refuse uncertain ownership, failed integration and stale proofs without consuming additional authority. Reject a fabricated completion or regression. Verify that unselected branches and private data stay untouched.

## 7. Out of scope

No second scheduler, workflow conversion, distributed locking, automatic scope expansion, implicit external spend, push, pull request, release or merge to the base branch. Production supervisor deployment and speed claims remain outside #248.

## 8. Execution, approval and review protocol

The [classification](reviews/plan-r1/FINDINGS.md) was committed at `f11d33e8` before repair. At the plan gate record the reviewed and ruled digests and the owner's reason for accepting a changed plan in `dvt-plan-delta`. No second round without a separate ruling. Plan approval precedes each phase's harvest, spec, owner gate, focused red and green tests, implementation review, refactoring review and numbered record. Apply project sampling before spec approval where eligible. Require private capture and completed-run checks for every phase. Preserve approval of test locks, GND decisions, usage, reviews and revision-bound evidence. At close require independent review, a question sweep, evidence against all obligations and a separate ruling. This plan authorizes no execution.

dvt-mvp {"version":1,"outcome":"Preview a selected six-phase dependency graph without writes","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_preview","expected":"Both installed entries show 17.1, 17.2, 17.4 and 17.5 dependency-eligible with launch blocked absent proof and scope, 17.3 waiting for 17.2 and 17.6 waiting for all five with no mutations","checkpoint":"First focused run within 90 minutes of authorized implementation"}
dvt-plan-review {"driver":"codex"}
dvt-close {"phases":["phase-1","phase-2"],"questions":["Which accepted revisions released 17.3 and 17.6?","Which shared changes and interrupted effects were reconciled and how many regressions ran?","Which clients have offline or live evidence and did a dispatch failure require a retry?"],"requirements":{"O1":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_preview","dispatch":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k selected_phase","compatibility":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k 'early_duckdb_preview or resume_journey'"},"slow":{"command":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","trigger":"After each plugin rebuild and at close on beast-3","reason":"Verify generated delivery outside the first preview check"}}

## 9. Verification and closure

Run only focused checks via SSH on beast-3. The new pytest selectors above are proposed. Use synthetic commands with independently counted invocations for the example's regression policy. No dev-tools full suite is authorized.

| Gate | Required observations |
|---|---|
| G1 | Both installations, both harness selectors, exact rows, no mutation of repository, host or lock state. Reject malformed, incomplete and cyclic selections. Show distinct path and capacity holds. |
| G2 | Record event order, maximum occupancy at limits 1, 2 and 4, exclusive owners and six distinct worker identities. Verify accepted ancestry, decisions, locks, catalog and phase evidence. Race shared publication and an unrelated writer. Replay both review ranges for 17.3 and 17.6, and run governed merge checks. Exercise old readers and a colliding slug. Zero full commands before the join, exactly one on the final integrated code. |
| G3 | Interrupt before launch, between each phase commit and after acceptance before checkpoint. Reject a mismatched run ID or selection and an unaccounted intermediate commit. Stop 17.2, let siblings finish, then resume. Change 17.2 after 17.3 finishes. Require a persistent stale hold on completed 17.3 and block 17.6 across restart. Separately change the input while 17.3 is active and require revalidation. Compare with uninterrupted execution, zero duplicate launches or charges for accepted work. |
| Compatibility | Run the named legacy cases, single-phase activation and completion controls in tests/test_tools.py and paired installed probes. Check generated exports against origin/main, strict component coverage and staged changes. Pin exact additional selectors in the relevant spec. |

## 10. Owner decisions and open questions

At the plan gate rule on the two phases, the proposed selection syntax, the Incremental decisions and the single-writer integration approach, the additional phase-only review delta and the hold for stale completed phases. The example assumes authorization for local integration and separately approved focused regression commands before the final full command. Neither permission follows from auto delegation. The phase 2 spec must show how a sanctioned integration preserves governed replay and how a host without that authority reports a hold.
