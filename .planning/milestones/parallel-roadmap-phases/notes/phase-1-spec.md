# Phase 1 — Preview selected roadmap phases

## 1. Status

awaiting owner review

## 2. Provenance

[Issue #248](https://github.com/vasiloglou/dev-tools/issues/248) and the [plan](parallel-roadmap-phases-plan.md) at `f58bd1a4`, SHA-256 `bde1c3bd43e3687da647b87128bdf0b5a1491a0879a1561a1746aaa67c617862`. The owner approved these bytes on 2026-12-21 in [001-plan](../001-plan.md), commit `f1aa64ba`. The [Claude Code review](reviews/plan-r1/review.md) applied to draft `79f36075e421405e40b981549e183cf1c30ab3bdd8553ba2a94680b088ab62a5` only. The revised plan and this spec have no independent opinion. No preceding phase or residual applies.

The [inputs](phase-1-cases/README.md) and [entry evidence](../evidence/phase-1/README.md) are committed at `90047512`. The inspector in the isolated beast-3 clone exited 1 before hook installation and 0 afterward. Reachability is enabled. The installed milestone reader returned `plan_approved`. Phase admission used `parallel-roadmap-phases/phase-01`. The native phase ID is `phase-1`.

## 3. Obligations

| ID and source | Obligation | Discharge |
|---|---|---|
| O1 · §§1–4 and 8 | Exercise the proposed public action on the six numbered phases first. Distinguish recorded dependencies, usable outputs and capacity. | §§5–6, P01–P09, first checkpoint in §8 |
| O1 · §9 G1 | “Both installations, both harness selectors, exact rows, no mutation of repository, host or lock state. Reject malformed, incomplete and cyclic selections. Show distinct path and capacity holds.” | §§6–8, P01–P18 |
| O1 · §6 and plan review F5/F8 | Incomplete scopes, overlapping paths, moving inputs, false completion evidence and an unavailable host cannot authorize work. | P03–P09, P15, P17 |
| O6 · §§0, 4, 5 and 9 | Keep named milestone and single-phase routes. Ship the same explicit preview, positive case and refusal in both installations. Document sync. | §4, P13–P16, delivery gates |
| O6 · §8 and 001-plan | Manual spec ruling, evidence, independent diff review, refactoring review and record. No inherited delegation. | §§7–11 |
| §§7 and 10 | Plan decisions stand. The implementation choices below require a phase ruling. Integration and the prior dispatch retry question belong to Phase 2. | §§7 and 9 |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O6","producer":"phase-1","consumer":"phase-1"}

## 4. Standing rules

- **Extend process-roadmap once.** Use the shared entry, Git snapshot and phase reader. Leave coordination, worker reservations, controller and recovery untouched. P14 and P16 detect cross-routing.
- **Keep the saved workflow and its evidence.** Read the configured planning root. Keep recorded status, verified inputs, observed capacity and authority separate. P01, P09 and P17 distinguish them.
- **A script change comes with a test.** The §6 functions map to §8. Start with the current CLI refusal on P01. Keep the failed test and run it on the repaired revision.
- **The plugins are rebuilt, and released under a new version.** Use release_plugins.py bump and rebuild from source. Obtain approval for the new scope digest before renewing the catalog and strict proof. A tag needs separate authority.
- **A wording change says what prompted it.** #248 reproduced the unconditional milestone check. Document how explicit selection changes it, including standalone limits.
- **Shared skills stay general.** No demo numbers, project paths, remote test host or owner policy in the implementation. P13 and P18 vary the project.
- **Both agents read the same file.** Check Claude Code's plugin root and Codex’s resolved release for both packages. Preserve explicit invocation and disabled implicit invocation.
- **Captures on the site are real output.** No replacement capture planned. Obtain any new capture from the installed command. The proposed golden output is test data.
- **The page that describes it is updated too.** Update docs/phase.html and docs/milestone.html with the command, fields, missing observations and refusals.
- **Every feature ships in both plugins.** Review devtools/plugin_inventory.json, devtools/plugin_parity.py and tests/fixtures/plugin-parity/cells.json together. Keep transitional maps empty. Preserve named exports and add any model assets to both packages.

**Decision baseline.** Incremental mode, template directory at `016de5403ee3e253566dd875c29954d06d77e665`, input digest `9f451cd68f3644d3e6455eee1e0588365bc3c0f3ef0e56309a704cc35e26e7c6`. The approved new application route names `roadmap.phase_eligibility` as first consumer. Read-only adoption exited 0. These decisions depend on multiple facts, so use the richer model route. The single-Boolean registration format cannot represent this contract.

| Duty | Application to this change |
|---|---|
| GND-first | Use the pinned GND revision `a3d23770ee9cff395b18614345e26040d0ffb7bf` and a new empty model destination under skills/milestone/process-roadmap/phase-preview/. Keep each predicate in one model. Verify conformance and application results before credit. |
| MVP-first | P01 and its negative control P10 precede availability refinements. |
| Structured inputs | Read the phase documents once, consume typed IDs and edges, audit the reader and vary raw inputs. |
| General repairs | Include distinct nested IDs, Unicode paths and renamed phases. |
| Reuse first | Use §6’s existing components, keeping procedural Git, parsing and rendering separate from model decisions. |
| Executable evidence | Assert exact outcomes, vary one input and one model constraint independently, and ensure bypasses fail. |

## 5. Goal

From the issue fixture, `/dvtp:process-roadmap phases=17.1,17.2,17.3,17.4,17.5,17.6 preview` exits 0. Four rows are dependency-eligible, 17.3 waits for 17.2 and 17.6 waits for all five. No phase starts. Omit 17.2 while retaining unfinished 17.3 and the request exits 2 without a partial report.

## 6. Design

| Capability | Paired component searches | Decision |
|---|---|---|
| Read IDs and dependencies | `parse roadmap phase dependencies`, `normalize completed phase state` | Adapt phase.state’s norm_phase, parse_roadmap and parse_frontmatter. Validate original tokens before tolerant parsing. |
| Preview dependencies and contention | `preview milestone roadmap`, `reserve worker path capacity` | Adapt milestone.preview’s Snapshot, overlap, path_name and ref retry. Milestone graph inserts sequential edges, so use its TopologicalSorter on explicit phase edges only. |
| Resolve the correct entry | `verify workflow provider`, `select planning root` | Reuse routing.setup. Adapt the builder and delivery call together. |
| Check outputs | `verify phase attestation`, `replay committed outputs` | Reuse phase.state and commits.check evidence rules. Consume verified, revision-bound observations only. |
| Preserve paired behavior | `plugin parity probes`, `installed workflow behavior` | Extend plugins.parity in the current installed probe. Retain subsystem.release’s version and inventory controls. |

The phase-specific searches covered 55/55 modules and no indexed external distributions. The verification component also serves commits.check and native progress. Keep existing readers compatible. Before any new counted module, record its search and reuse decision.

### Public surface and pins

The normative contract belongs in `skills/milestone/process-roadmap/references/preview.md` under a separate phase heading. Add examples and argument mapping to SKILL.md. Preserve the milestone v1 heading, manifest example and dispatch links. Keep the current policy in agents/openai.yaml.

- **devtools/build_plugins.py** (20–45 lines). Adapt `workflow_guard(mode: str) -> str` and the process-roadmap lookup during rendering. Branch on the explicit form before calling setup. The selection form requests phase and NAME requests milestone. Reject mixed forms. Keep every other guard unchanged. Test the installed instructions as commands under both saved workflows.
- **skills/milestone/process-roadmap/scripts/roadmap.py** (260–440 lines). Preserve `main(argv=None, *, observer=None, supervisor=None)`, `preview(root, name, *, harness, selected=None, observer=None, operation="preview")` and the existing named dispatch signatures. Extend `delivery(root, harness, *, requested="milestone")` with explicit phase routing. Add `preview_phases(root, phases, *, harness, observer=None, operation="preview") -> str`, `read_phase_inputs(body, *, reader) -> dict`, `phase_eligibility(body, *, reader, observation) -> dict` and `render_phases(report, *, operation) -> str`. Use the matching delivered phase companion under process-roadmap-phase in both plugins, the corresponding phase source or the phase sync mapping. Hold unavailable input rather than importing a project module.
- **phase-preview/** (90–180 authored lines). New typed model and binding for the three approved decisions. Keep generated products under generator ownership. Validate against the pinned model and use the same decision path in both installed copies. No downloads or generation during preview. If an offline installation cannot exercise the model, stop at the first-result checkpoint and report the missing dependency.
- **devtools/plugin_parity.py** (30–70 lines). Extend `Probes.roadmap(self, path)` with an isolated phase fixture, distinct from the existing milestone project. Prove the phase route accepts and refuses. Preserve old probe answers. Update fixture ownership and installed expectations in cells.json, plus ADDITIONS and inventory for any new delivered assets.
- **Skill, reference and pages** (60–110 lines). Give both harness commands, a synced example with matching routing and phase readers, output semantics and explicit no-write guarantees. Preserve the pins in tests/test_plugins.py at test_roadmap_preview_invocations, test_paired_workflow_guard and test_paired_explicit_permissions. Extend the guard test’s current single-command assumption only for process-roadmap.

### Decision order

1. Recognize `--phases LIST [preview|status] --harness codex|claude` with one literal comma list. Default to preview. Run the phase workflow and provider checks before reading phase artifacts. No run-specific status or dispatch arguments in Phase 1. Other calls stay on the existing route. The phase selector itself retains exit 1 for a conflicting saved route. The preview CLI reports exit 2.
2. Resolve the configured root and pin HEAD. Read regular UTF-8 Git blobs for ROADMAP.md and STATE.md, ignoring unstaged and staged document edits. Reject missing, redirected or ambiguous inputs. Use the existing phase block and state frontmatter grammar. Check for duplicate keys, phase headings, status and dependency fields before normalization. Parse one to four ASCII decimal segments, padding the major to at least two digits. Use string IDs. Accept `none` or a comma list with surrounding horizontal whitespace for dependencies. Accept quoted or unquoted scalar completed lists, including empty. Reject malformed tokens, ranges and duplicate canonical IDs. Require agreement on recorded completion.
3. **phase-selection-valid** owns validity from the typed definitions, selection and closure. A known completed external prerequisite supplies evidence only. Reject unknown IDs, missing unfinished dependencies, self edges and cycles in the selected closure. Never auto-expand. Keep exactly the selected rows in roadmap order.
4. **phase-inputs-ready** distinguishes recorded predecessors from verified usable inputs. A completed row uses no slot. Missing recorded predecessors set waiting. A recorded predecessor with absent or stale proof leaves graph eligibility intact and adds a proof hold. Recheck the original completion transition, revision ancestry and required paths including deletions. Use an explicit trusted decision for ordinary completion and replayed evidence for opted-in phases. Never substitute the former for the latter.
5. **phase-slot-available** consumes the remaining free slots, known scopes, gates, active and held owners, conflicts and input result. Use approved plan task files and unit tests from parse_plan or authorized observations. A missing or mismatched scope blocks allocation. Exclude unknowns and occupied workers, compare component paths using NFC and case folding, and tentatively allocate in roadmap order. Skip blocked rows. Show the earlier conflicting owner and path on later rows. A provisional slot is advisory. Never reserve one.
6. Recheck all pins immediately before printing. Retry once on movement, discarding live facts from the earlier observation. Refuse continued movement. Return zero for graph waits and unavailable telemetry. Invalid requests get a single stable diagnostic with no partial rows.

### Observations and output

The reader receives the pinned documents and request as one body. A typed row contains canonical ID, state and ordered predecessor IDs. Enrich only with read-only observations supplied in process. No new persisted project format. Example shape with one observed phase, omitting the other rows for brevity. Replace symbolic revision and digest values with full Git IDs and SHA-256 values.

~~~json
{"head":"H","live":{"status":"current","free":4,"active":[],"held":[],"paths":[]},"scopes":{"17.1":["src/p1/"]},"gates":{"17.1":"clear"},"proofs":{"16.5":{"kind":"ordinary","revision":"H","transition":"H","report_sha256":"D","outputs":{"src/base.py":["100644","B"]}}}}
~~~

The observer is a trusted host boundary. A project file, argument or worker assertion cannot supply a proof. Require a verified host decision bound to the selected project, phase, exact transition and observation tip. The report digest identifies the retained completion report. For the synthetic ordinary fixture use the baseline transition’s committed ROADMAP.md as that report, with a separately supplied verifier decision. Native proof requires successful native replay, including governed replay when selected. Missing verifier means unknown. Check all entries against the pinned tree, using null for a verified deletion. Ignore private fields. The typed model receives observed facts only, with no external predicate or effectful provider. Never infer clearance from an absent relation.

The exact unobserved output is [ordinary.txt](phase-1-cases/ordinary.txt). Header fields use the operation, ordered selection, full HEAD, live state (current, stale or unavailable), free count or `?` and unchecked authority. Use one LF-terminated line per row in that file's field order. Lists are comma-separated. Use `-` for empty and `?` for unknown. Recorded lists include all completed direct predecessors. Verified entries use `ID@REV`. Show unresolved proof IDs through the difference between recorded and verified. Scope lists use repository-relative paths, conflict pairs use `OWNER:PATH` and paths percent-encode whitespace, commas, percent and colons. No secret or private diagnostic is rendered.

| Field | Values in precedence order |
|---|---|
| state | complete, otherwise recorded phase status |
| graph | complete, waiting, eligible |
| slot | positive provisional ordinal, `-` when known and unallocated, `?` when telemetry unavailable |
| worker | active, held, idle or `?` |
| holds | dependency, proof, gate, scope, conflict, worker, capacity. Include all that apply in this order. Omit holds for complete rows. |
| next | done if complete, otherwise first applicable action among wait, verify, request-gate, declare-scope, resolve-conflict, observe-worker, observe-capacity, request-authority |

Without a host, omit unobserved gate and worker holds. Report unknown scope and capacity even for waiting rows. With a valid sample, capacity applies only to an otherwise fitting row with no remaining slots. All observed state and proof information is advisory. No private lookup, registration, reservation, journal, lock, launch, branch, Git write or checkout mutation on success or refusal.

### Existing behavior

The [measured reader](../evidence/phase-1/README.md) preserves full canonical IDs but tolerates range prose. Validate whole input tokens first. No assumption that a project has a verifier, candidate list, available slots or approved plan paths is needed.

dvt-premises {"claims":{"reader":{"kind":"measured","statement":"The shipped reader recovers the six dependency lists and keeps 17.10 distinct from 17.1. Its permissive list reader extracts endpoints from range prose.","input":{"path":".planning/milestones/parallel-roadmap-phases/notes/phase-1-cases/ROADMAP.md","sha256":"6b300a0d6b832330dd713699bb1d8166467839ceddc933ef153727db8724d5bd"},"command":"python -I -B -c 'import runpy,sys,pathlib; api=runpy.run_path(sys.argv[1]); text=pathlib.Path(\".planning/ROADMAP.md\").read_text(); print([(p[\"id\"],p[\"depends_on\"]) for p in api[\"parse_roadmap\"](text)]); print([api[\"norm_phase\"](n) for n in [\"17.1\",\"17.10\",\"3.2.1\",\"017.01\"]]); print(api[\"phase_list\"](\"17.1 through 17.5\"))' \"$P/skills/process-roadmap-phase/scripts/phase_tool.py\"","observation":"phase-reader","expected":"[('16.5', []), ('17.1', ['16.5']), ('17.2', ['16.5']), ('17.3', ['17.2']), ('17.4', ['16.5']), ('17.5', ['16.5']), ('17.6', ['17.1', '17.2', '17.3', '17.4', '17.5'])]\n['17.1', '17.10', '03.2.1', '17.1']\n['17.1', '17.5']\n"}},"depends":["reader"]}
dvt-observations {"phase-reader":{"claim":"reader","statement":"The shipped reader recovers the six dependency lists and keeps 17.10 distinct from 17.1. Its permissive list reader extracts endpoints from range prose.","input":{"path":".planning/milestones/parallel-roadmap-phases/notes/phase-1-cases/ROADMAP.md","sha256":"6b300a0d6b832330dd713699bb1d8166467839ceddc933ef153727db8724d5bd"},"command":"python -I -B -c 'import runpy,sys,pathlib; api=runpy.run_path(sys.argv[1]); text=pathlib.Path(\".planning/ROADMAP.md\").read_text(); print([(p[\"id\"],p[\"depends_on\"]) for p in api[\"parse_roadmap\"](text)]); print([api[\"norm_phase\"](n) for n in [\"17.1\",\"17.10\",\"3.2.1\",\"017.01\"]]); print(api[\"phase_list\"](\"17.1 through 17.5\"))' \"$P/skills/process-roadmap-phase/scripts/phase_tool.py\"","actual":"[('16.5', []), ('17.1', ['16.5']), ('17.2', ['16.5']), ('17.3', ['17.2']), ('17.4', ['16.5']), ('17.5', ['16.5']), ('17.6', ['17.1', '17.2', '17.3', '17.4', '17.5'])]\n['17.1', '17.10', '03.2.1', '17.1']\n['17.1', '17.5']\n","authorized":true,"artifact":{"path":".planning/milestones/parallel-roadmap-phases/evidence/phase-1/observed.txt","sha256":"d994d704c28f566703d7c78fb09394de65ad166d99e1fcda2696ae09720b557f"}}}

## 7. Decisions

| ID | Proposed ruling | Alternative and consequence | Status |
|---|---|---|---|
| D1 | Approve O1 and O6 against P01–P18, including status without a run ID. | Restricting the first result to explicit preview would remove the read-only status alias. Both operations currently expect exit 0. | Open |
| D2 | Reject malformed graph input with exit 2. Return exit 0 with explicit holds for missing proof, unknown scope, absent telemetry or limited slots. | Refusing every incomplete observation prevents preview on the issue's template-only project. | Open |
| D3 | Preserve the plan’s three decisions with one model and provisional allocation in roadmap order. Require P18 to show that changing the model changes the consumer. | A second handwritten decision path could disagree with the model. Reject any such implementation before accepting G1. | Open |
| D4 | Approve §8’s focused checks, the §10 estimates and the §11 corpus. Use Codex as driver. No optional independent spec review or trials. | A spec review would need a separately authorized round before implementation. The required independent diff review remains due either way. | Open |

## 8. Tests and verification selection

The commands below are proposed implementation gates from the repository root on beast-3 only. The new tests do not exist yet. Each pytest command must exit 0 and exercise every selected case. Tests must assert child exits, both streams and effects. A missing case, skipped control or empty selection fails the criterion.

| Obligation | Requirement | Cases and expected observations |
|---|---|---|
| O1 | O1 | test_selected_phase_preview, P01–P02. Both packages and clients produce exact ordinary rows and four tentative offers with A. Start with a failing public test, then show the first result within 90 implementation minutes. |
| O1 | G1-graph | test_selected_phase_graph, P10–P13 and P18. Reject each malformed sibling with the separate key’s exit 2 code. Preserve unrelated nested phases. |
| O1 | G1-readiness | test_selected_phase_readiness, P03–P09 and P17. Vary each graph edge, proof, ownership, gate, alias, scope and capacity input. Assert which row first changes and which rows stay independent. |
| O1 | G1-effects | test_selected_phase_effects, P14–P15 and every prior path. Compare refs, bytes, index, Git common directory, prompts and supervisor calls. Trap and fail attempted writes even when later undone. |
| O1 | G1-model | test_selected_phase_model, P18. Adapt A to verify 02 and supply clear gates, disjoint scopes and one free slot. First observe 03.2.1 offered that slot and 04 waiting. Vary model and input separately. Assert accepted, refused and unavailable predicates through the actual entry. Verify malformed reports never become affirmative. Bind generated conformance and transition evidence to the same model. |
| O1 | G1-reader | Audit the named reader and consumer. Reject an added second parse in a disposable control. Compare reported source digest and names. |
| O6 | G1-route | test_roadmap_preview_invocations, test_paired_workflow_guard, test_paired_explicit_permissions and test_synced_phase_preview. Execute examples, provider conflict and wrong-route cases with no implicit launch. |
| O6 | G1-parity | test_roadmap_probe_rejects_missing_refusal and test_selected_phase_probe. Disable the refusal and independently corrupt a positive row. Each altered plugin must fail the probe. |
| O6 | G1-legacy | P16. Existing early dependency preview, status and resume journey, single-phase activation and completion. No changes to the old expected answers. |
| O6 | G1-build and G1-index | Check exports and generated content, component descriptions, registrations, staged search proof and enabled reachability. Retain the owner’s updated scope approval before relying on a rebuilt index. |

Commands in ledger order, with the first line matching the approved MVP verbatim. The first five pytest commands target tests/test_process_roadmap.py. The exact command for G1-reader follows, then G1-route, G1-parity, G1-legacy, G1-build and G1-index.

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_preview
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_graph
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_readiness
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_effects
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_model
uv run --no-project --python 3.11 python plugins/dvtm/skills/process-phase/scripts/phase_tool.py reader-audit --source skills/milestone/process-roadmap/scripts/roadmap.py --reader read_phase_inputs --consumer phase_eligibility --body-parameter body --format json
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_dispatch_delivery.py -k 'roadmap_preview_invocations or (paired_workflow_guard and process-roadmap) or (paired_explicit_permissions and process-roadmap) or synced_phase_preview'
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'roadmap_probe_rejects_missing_refusal or selected_phase_probe'
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py tests/test_tools.py -k 'early_duckdb_preview or resume_journey or another_phase_can_be_activated_once_the_roadmap_was_finished or progress_roadmap_restart_and_complete'
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base origin/main
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
~~~

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","trigger":"After each plugin rebuild and at close on beast-3","reason":"Verify generated delivery outside the first preview check"}}

**Impact and execution.** Run the staged check per commit and strict changed comparison against origin/main before delivery. Keep the pinned GND executable available. Retain measured driver entry, completed turn and clean revision evidence. Use the native version 2 receipt and required safety and reach anchors. Obtain the separately authorized independent diff review, reconcile its ledger, report refactoring and commit the phase record with its attestation when authorized. The whole suite, broad parity matrix, live providers and opt-in experiments are outside this selection. Prior release results supply context only. G1 does not release Phase 2 until the committed record verifies.

## 9. Out of scope for this phase

No real launch, reservation, shared publication, run-specific status, resume, automatic grant, regression schedule change, phase transition, new workflow or milestone dispatch change. No GitHub action, tagging or base-branch merge. No speed or live deployment claim.

## 10. Size

Added lines estimated across the §6 source paths, public documentation, focused test files, independent fixture expectations, paired packages and catalog. Exclude the approval and planning artifacts. Report actual ranges and explain material growth in the phase record.

dvt-estimate {"source":[500,900],"tests":[360,720],"fixtures":[40,170],"generated":[850,2100]}

## 11. Approval instrument

Use the committed [case descriptions](phase-1-cases/README.md) with their [separate answer key](phase-1-cases/answers.md) and [golden bytes](phase-1-cases/ordinary.txt). The cases define the intended behavior. The first implementation action after the owner gate and measured entry is to reproduce the red public test on those inputs. No spec review has been commissioned.
