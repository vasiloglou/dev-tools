# Run independent milestones in parallel

**Draft · December 15, 2026 · Four required phases · auto=false.** The owner requested planning for [dev-tools #171](https://github.com/vasiloglou/dev-tools/issues/171). At draft time the independent Gemini review awaits this commit. The plan gate is outstanding. No phase has started.

**Goal.** Let the owner select milestones, see exactly what can proceed and authorize a bounded run. When DuckDB qualifies, use its free worker slot to begin the constraints milestone while PyRel and Soufflé continue. Stop before the first phase that needs their decisions.

**Completion predicates.** In each isolated plugin, demonstrate the following with the same offline fixture and independently specified answers.

| #171 criterion | Observable result |
|---|---|
| A1 · Preview | Account for six milestones and all 16 phases, distinguish missing evidence from pending owner gates and refuse invalid graphs with zero launches or writes. |
| A2 · Dispatch | Observe three simultaneous backend workers with separate branches, worktrees and capture. Respect each tested limit and prevent simultaneous ownership of a shared path. |
| A3 · Authority | A missing, exhausted or revoked permission prevents that effect. Every accepted phase and close has its own verified evidence. |
| A4 · Revision | Show which workers consumed each revision. Affected results wait for fresh proof while unrelated work continues. |
| A5 · Recovery | Report blockers, reconcile interrupted work and demonstrate zero duplicate launches for active or completed work. |
| A6 · Owner journey | Reproduce early entry to 31 and the later stop, including failure and recovery. Ship a runnable example and preserve existing invocations. |

## 0. Binding design rules

1. Schedule across milestones. Within one milestone, preserve its ordered phases, reviews, records, question sweep and close under `process-milestone`. A dependent can use a verified output before its producer closes only when the declared prerequisite permits it.
2. Treat the manifest as data. Accept only verified project evidence and current owner authority. Neither a message nor the scheduler's local state can establish completion.
3. Keep one active worker per milestone. Reserve capacity and paths before launch. Hold uncertain work until reconciled. Protect unrelated work from a local failure.
4. Keep private journals, grants, tokens and transcripts outside the repository. Report only the identifiers, revisions, evidence references and corrections needed to act.

Each spec discharges the seven [standing design rules](../../../../.devtools/project.md#standing-design-rules) by name and applies [Every feature ships in both plugins](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins). GND names and dev-tools CI policy stay out of shared behavior.

## 1. Scope, sources and authority

**Observed baseline.** `origin/main` at `31a88c748421527cfab973edaedd1bf3bc7d737a`, released `dvtm` 0.2.45. Workflow selection returned `milestone`. Admission exited 0 under the project's grace policy. The [project roadmap](../../../ROADMAP.md) assigns no predecessor. No earlier plan, ruling or separate question register exists for this milestone. The component index covered 48 of 48 modules. Its one older description, `cleanup.scan`, is outside the proposed reuse.

The table maps the issue and inspected sources to proposed work. Paths under `skills/` are shared source. Prior records describe bounded results and grant no authority here.

| ID | Source and obligation | Phase and proof |
|---|---|---|
| O1 | #171, first use case and A1. [GND roadmap](https://github.com/vasiloglou/gnd-public/blob/b6e27ecb196ba81c736c9bd147e566d544991f79/.gnd-planning/PROJECT.md#derivation-backends) and [31 §3](https://github.com/vasiloglou/gnd-public/blob/b6e27ecb196ba81c736c9bd147e566d544991f79/.gnd-planning/milestones/rule-backends/notes/rule-backends-plan.md#3-dependencies-and-artifact-homes) distinguish two entry points. Encode and preview the phase graph. | 1 · G1 |
| O2 | `phase.state`, `milestone_state.py` binding, completion and observe. `routing.setup`, workflow selector. Verify plan, spec, phase and artifact facts under the selected protocol. Explain unresolved gates. | 1 · G1 |
| O3 | A2. `phase.state`, `milestone_execution.py` overlaps, occupied and publish. Coordinate capacity and exclusive writes across linked worktrees and existing phase waves. | 2 · G2 |
| O4 | A2–A3. `coders.controller`, `usage_controller.py` at_checkout, advance and _Progress.run. `coders.capture`, usage_capture.py. Bind each worker to its own measured checkout and check every successor. | 2 · G2 |
| O5 | A3. `milestone.intake`, `milestone.grants`, `milestone.permissions` and [permissions close](../../milestone-permissions/007-close.md). Revalidate each tree, branch, grant and budget. Preserve independent reviews and rulings. | 2 · G2 |
| O6 | A4. [Routing close](../../dependency-update-routing/006-close.md) retired the inconclusive pilot. Use ordinary steering and independently verified artifacts. [GND series guide](https://github.com/vasiloglou/gnd-public/blob/b6e27ecb196ba81c736c9bd147e566d544991f79/.gnd-planning/milestones/prepared-derivations/README.md) requires refreshed comparisons after shared edits. | 3 · G3 |
| O7 | A5. `handoff.notes`, `coders.controller` settle and reconcile, [#145 phase 3](../../unattended-phase-progress/004-phase-3.md) and [close](../../unattended-phase-progress/006-close.md). Preserve interrupted observations, charges and receipts on takeover. | 4 · G4 |
| O8 | A6. `plugins.build`, `plugins.parity`, `sync.copies` and the contribution rule. Deliver each increment in both plugins. Prove the complete example, recovery and backwards compatibility. | 1–4 · G5 throughout, 4 · G4 for the journey |

## 2. Contract proposal and product behavior

Proposed skill invocations for a project with the sample manifest installed follow. A bare selection defaults to preview. The equivalent `dvtp` entry selects the same milestone workflow. A conflicting saved workflow gets a diagnostic with no changes.

~~~text
/dvtm:process-roadmap derivation-backends preview
/dvtm:process-roadmap derivation-backends run workers=3
/dvtm:process-roadmap derivation-backends status
/dvtm:process-roadmap derivation-backends resume
~~~

**Selection.** One versioned JSON manifest under the configured planning root at `roadmaps/<name>.json` names the selected milestone slugs, producer outputs, consuming phases, ordered tie breakers and allowed write paths per phase. Allow a subset by explicit slug. A known, unselected producer can supply verified evidence but cannot be launched. Bind the run to the selected set, manifest digest, project, provider, plan identities and positive integer limit. Show changes and obtain authority for a changed selection. Never infer edges from prose, milestone numbers or directory order.

**Dependencies.** Each output names a producer phase or close, its required evidence path and the proof to check in the committed record. Read the producer's verified revision and content digest. Use the phase order in its effective plan. Reject unknown or duplicate identities, ambiguous outputs, unsafe paths, self-dependencies and cycles including implicit phase order before any launch. Report missing plans, unruled drafts, absent records or incompatible proof as blockers with a next action. Preserve ordinary and native evidence rules. If an ordinary record cannot be verified automatically, require the existing workflow's verified decision.

| Fixture slug and phase count | Earliest eligibility, subject to that milestone's gates |
|---|---|
| 26 · `prepared-derivations` · 4 | No external prerequisite. Supply the prepared query and reference cases. |
| 27 · `derivation-backends` · 2 | Both outputs from 26. Produce one verified contract and comparison corpus. |
| 28 · `duckdb-derivations` · 3, 29 · `pyrel-derivations` · 2, 30 · `souffle-derivations` · 2 | Branch independently from the same verified 27 revision. Each produces its own support decision. |
| 31 · `rule-backends` · 3 | Phase 1 requires 27 and qualified 28. Phase 2 follows phase 1. Phase 3 also requires both final support decisions from 29 and 30. A verified refusal can be a decision. Failure or silence cannot. |

**Preview and status.** Show selected and evidence-only milestones, current phase, verified inputs, last committed result, pending owner gates, active worker, capacity or path waits, missing evidence and next action. Distinguish dependency readiness from permission to implement. Display stale or unavailable live observations explicitly. Neither command creates a lock, branch, journal, admission, grant or worker.

**Run.** On explicit authorization recheck the preview against current evidence. Recompute the eligible set on each verified event, including a released slot, without waiting for sibling milestones. Break ties by manifest order. Dispatch the first eligible work that fits. Keep a blocked writer from delaying independent candidates. Restrict effects to the approved scope and stop when nothing can advance. Report the remaining blockers without polling for empty owner prompts.

## 3. Dependencies and artifact homes

| Home | Responsibility |
|---|---|
| `skills/milestone/process-roadmap/` (proposed) | Skill instructions and a small deterministic reader and scheduler. Expose preview independently from the authorized host operations. |
| `skills/milestone/process-milestone/SKILL.md` and `skills/coders/scripts/usage_controller.py` | Existing milestone protocol and trusted supervisor callbacks. Reuse the full approved selection and check the current phase before each admission. |
| `skills/phase/process-phase/scripts/milestone_state.py` and `milestone_execution.py` | Reuse proof verification, path comparison and reservation controls. Preserve installed resource paths and prior receipt formats. |
| Project planning root and linked Git worktrees | One committed manifest. Each milestone keeps its own canonical plan, records and evidence. Bind each consumed output to the actual worker base or verified materialized input. Hold incompatible bases for authorized integration. |
| Git common directory and trusted host | Shared local reservations and atomic checkpoints across worktrees. Keep live worker identity, private usage and authorization in the host. Reconstruct public progress from verified evidence. |
| `tests/fixtures/process-roadmap/` and `tests/test_process_roadmap.py` (proposed) | Small synthetic Git histories, independent expected states and controllable worker events. Include the alternate `.gnd-planning` root. No network, database engine or paid model required. |

The existing controller's `scope="roadmap"` selects one numbered roadmap phase. Keep that meaning. For this feature each worker runs `process-milestone` with its own milestone selection. On the measured route the trusted supervisor checks external prerequisites inside `authorize` at phase admission and before effects. Record the precise wait reason before the controller returns its generic pending result. Resume with the same selection and verified prefix. This preserves milestone close even when a worker yields between phases.

## 4. Phases, deliverables and named criteria

### Phase 1 · Preview the six milestones

**Core.** Within the first 90 minutes of authorized implementation, exercise the public preview on a small committed fixture. First show the six unreviewed plans, with 26 waiting at plan review and zero implementation-ready phases. Then supply synthetic verified 26, 27 and 28 outputs, active 29 and 30, and satisfied gates for 31 phase 1. Assert exactly that phase is newly eligible. Show the predecessor wait for phase 2 and both missing decisions for phase 3. Print the result and preserve the invocation, elapsed time and observations.

G1 also exercises all invalid graph classes, missing and changed evidence, a selected subset and a nondefault planning root. Compare files, Git refs, worktrees and host calls before and after preview. A missed checkpoint holds additions pending the shortest repair or an owner ruling. No worker implementation is needed for this proof.

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O8","producer":"phase-1","consumer":"phase-1"}

### Phase 2 · Dispatch only authorized work

**Requires phase 1.** Under a shared lock, recheck the current evidence and reserve the milestone, paths and available worker and account capacity durably before launch. Coordinate both directions with existing wave reservations. Use a distinct process per active checkout because the controller verifies its current working directory. Verify branch, base, driver, single capture producer, live entry and matching completed run. If the route or authority is missing, show the specific prerequisite.

Use controlled worker barriers to observe peak concurrency of 1, 2 and 3 for three ready backends at the corresponding limits. At limit 3, release 28 first. Admit 31 phases 1 and 2 in sequence while 29 and 30 remain active. Demonstrate no phase 3 admission with zero or one support decision and exactly one with both. Enforce exclusive ownership for overlapping files and directories, including case and Unicode aliases. Test two coordinators competing for one slot. Check actual changes against declared paths before acceptance.

Require current per-milestone permissions for every effect, including independent reviews, repairs, spending and local commits. Preserve `auto=false` unless explicitly delegated for that milestone. Denied, exhausted and revoked cases produce zero unauthorized effects. Persist reservations before dispatch and hold ambiguous attempts. Until phase 3, stop consumption on changed inputs. Until phase 4, leave interrupted runs pending.

dvt-obligation {"id":"O3","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O4","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O5","producer":"phase-2","consumer":"phase-2"}

### Phase 3 · Recheck changed inputs

**Requires phase 2.** Record producer, output, commit, digest and consumer phase at dispatch. Compare again before further effects and acceptance, including the interval between verification and recording. When an input changes, trace its actual direct and transitive consumers. Send an ordinary coordinator message naming the changed artifact, old and new revision, required comparisons and next action. Keep the wait visible if the message is missed.

Exercise two consumers on revision A, publish B mid-run and keep an unrelated worker progressing. Reject old results and message-only acknowledgements. Require the updated bytes in the consumer checkout and fresh affected checks under that milestone's review and amendment rules. Re-evaluate downstream evidence without editing historical records or silently reopening a closed run. Duplicate and reordered notices must converge on the verified revision.

dvt-obligation {"id":"O6","producer":"phase-3","consumer":"phase-3"}

### Phase 4 · Resume and prove the complete journey

**Requires phase 3.** Reconcile the saved selection, active host operations, private usage, reservations, worktrees, branch tips and committed records before taking over. Test interruption before launch, after launch before acknowledgement, after record commit before checkpoint and after close. Reattach to confirmed live work, skip verified completions and hold ambiguous identities. A missing branch or expired heartbeat alone never frees a slot. Require verified stop, settled charges and fresh authority before a retry. On another machine, require verified hand-off and exclusion of the original writer.

Fail PyRel while Soufflé continues. Show the failure, permit 31 phases 1 and 2, hold phase 3 and resume only the failed work after reconciliation. Complete the full example in both installations. Confirm existing single-milestone and single-roadmap-phase behavior, publish the usage walkthrough in the source documentation and retain a redacted event trace.

dvt-obligation {"id":"O7","producer":"phase-4","consumer":"phase-4"}

## 5. Documentation, skill and compatibility surfaces

Phase 1 owns initial registration in `devtools/build_plugins.py` under both `SKILLS` and milestone `WORKFLOWS`, invocation policy, the sample manifest, discovery and preview instructions. Keep both transitional maps empty. Verify Claude Code and Codex paths and synced delivery without requiring this repository. Preserve `process-roadmap-phase`, `route-roadmap-phase`, `process-phase` and single-milestone behavior without a manifest.

Update [the milestone guide](../../../../docs/milestone.html) with each behavior. Phase 2 covers supervisor and capture requirements in [the coder guide](../../../../docs/coders.html). Phase 3 covers stale inputs and shared integration. Phase 4 owns takeover, the complete example and final [README](../../../../README.md) links. Use real command output for any site captures. Check the adoption and contribution pages for affected instructions.

Each increment owns corresponding inventory, component documentation and paired success and refusal cases. Review `devtools/plugin_inventory.json`, `tests/fixtures/plugin-parity/cells.json`, the runner, independent counts, hashes and gate callers together. Add a failing mutation before repair. Rebuild and version both plugins with the source change. Never edit generated exports by hand.

## 6. Risks and required controls

| Risk | Control and observable failure |
|---|---|
| A milestone runs past a blocked phase | Check every successor, including after takeover. Assert zero preparation or implementation effects beyond that boundary. |
| Common files serialize the entire roadmap | Reserve only approved writes for the current phase. Keep engine work disjoint. Serialize registry, metadata, layer map, disclosure and documentation edits, refresh bases and rerun affected comparisons before accepting integration. |
| Conflicting or uncertain writers | Reserve by project and milestone across roadmap selections. Never count an unacknowledged launch as free. Detect out-of-scope changes and withhold acceptance. |
| A worker reports a stale result after a revision race | Recheck evidence under the acceptance lock and hold a changed generation. A historical close remains historical. |
| A live route is assumed from an offline test | [#145's sweep](../../unattended-phase-progress/notes/close-question-sweep.md) leaves review packet coverage and Codex configuration drift with their named owners. Requalify changed routes. A manual chat, passive hook or simulator cannot establish unattended support. |

## 7. Out of scope

Implementing or running GND backends, inferring dependencies from natural language, parallel phases within a milestone, a distributed lock service, a new communication protocol, automatic integration or publication and claims of speedup. The first release coordinates a single Git common directory. Unverifiable cross-machine takeover stays blocked. Keep the retired #112 pilot retired.

## 8. Execution, approval and review protocol

The owner authorized a local draft commit and one independent Gemini plan review. Use the released review helper with `--subject plan`, only the canonical plan and the configured `agy` route (`gemini-4-neon-high`, high effort). Retain the brief, answer and findings ledger in `notes/reviews/plan-r1/`. Reproduce and classify findings before repair. Preserve reviewed and amended digests and the owner's ruling in the numbered plan record. No second round without explicit selection, budget and stop criterion.

After the plan gate, each separately authorized phase follows harvest, spec, owner gate, tests first, implementation, focused verification, independent diff review, refactoring review and numbered record. Bind driver, focused commands, size estimate and slow cadence at the spec gate. Check ontology admission and record component search and reuse decisions before new modules. Require private capture, arm and live driver entry before edits and verified completed usage before accepting a phase. Review actual costs and unanswered questions before the next addition.

The proposed first-result budget covers the core demonstration only. Further reviewer launches, implementation, parallel workers, additional commits, push, publication, release and merge require separate authority. A future unattended run needs a qualified external supervisor, ordered selection, separate reviewer capacity and checkpoint authority. Keep the ordinary workflow available. Preserve the following selection for installed native progression.

dvt-mvp {"version":1,"outcome":"Preview early entry to the constraints milestone while two backends are active","core":["phase-1"],"requirement":"G1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py::test_early_duckdb_preview -q","expected":"Only rule-backends phase-1 becomes eligible, phase-2 waits for phase-1 and phase-3 reports both missing support decisions, with no writes or launches","checkpoint":"First focused run within 90 minutes of authorized implementation"}
dvt-plan-review {"driver":"codex"}
dvt-close {"phases":["phase-1","phase-2","phase-3","phase-4"],"questions":["Which event released milestone 31 and what held phase 3?","Which revisions, workers and effects were reconciled after interruption?","Which provider and client combinations have live evidence and which have offline evidence only?"],"requirements":{"journey":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py tests/test_usage_progress.py -q","build":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","parity":"bash devtools/ci_local.sh parity","index":"uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"CI when the numbered milestone close record reaches main","reason":"Focused tests and parity cover each increment."}}

## 9. Verification and closure

Run local CI on beast-3 via SSH with the project environment and pinned GND. Keep the full suite off the owner's Mac. Use the [project gates](../../../../.devtools/project.md#gates) and check required GitHub results when a PR exists. The commands below are proposed. The new tests do not exist yet. Record actual commands, exits, observations and retained evidence. Require exit 0 for each positive gate and assert the precise refusal and absence of effects for negative cases.

| Gate | Phase and focused evidence | Expected result |
|---|---|---|
| G1 | 1 · Exact MVP command above, then all of `tests/test_process_roadmap.py` | Compare every fixture phase against a hand-authored table. Reject a cycle through an internal predecessor and an unknown prerequisite before effects. |
| G2 | 2 · Extend that file. Run `tests/test_usage_progress.py`, `tests/test_usage_controller.py`, `tests/test_milestone_actions.py` and affected wave cases in `tests/test_tools.py`. | Real disposable Git worktrees with controlled worker barriers. Verify event order, peak counts, distinct usage bindings, contention, owner stops and no cross-credit. |
| G3 | 3 · Extend the roadmap tests with contract changes before launch, during work and immediately before acceptance. | No stale acceptance. Fresh proof releases just the affected consumers. An independent control completes. |
| G4 | 4 · Full roadmap fixture plus `tests/test_handoff.py`, `tests/test_usage_progress.py`, `tests/test_plugins.py` and `tests/test_sync.py`. | Compare uninterrupted and resumed outcomes, retained attempts and effects. No duplicate active or completed launches. Verify the documented usage in isolated installations. |
| G5 | Every phase · Focused plugin parity regression, build check, merge-base parity, `bash devtools/ci_local.sh parity`, strict index and applicable reachability, release and commit checks. | Paired effects and refusals, no skipped cases, generated exports current and no lost legacy invocation. |

Close after all four records. Verify A1–A6 per installation against the redacted trace, gate exits and named artifacts. Sweep all inherited and new questions, obtain the independent close review and separate owner ruling, then record the close. Run the slow matrix once at the project trigger. No automatic PR, tag or merge.

## 10. Owner decisions and open questions

Proposals for the plan gate remain open.

- **D1 · Selection.** Adopt the versioned manifest under the configured planning root and require explicit producer evidence for every cross-milestone edge. Allow evidence-only prerequisites outside the selected set.
- **D2 · Dispatch.** Start with one Git common directory, a required positive worker limit and ordinary coordinator messages. Keep the full milestone supervisor selection, with a check at each phase boundary.
- **D3 · Qualification.** Require deterministic installed tests for both plugins. Report supported routes separately. A live multi-worker trial needs a separate owner decision on provider, worktrees, calls, spend and stop conditions.

The close questions in §8 remain unanswered until implementation produces evidence.
