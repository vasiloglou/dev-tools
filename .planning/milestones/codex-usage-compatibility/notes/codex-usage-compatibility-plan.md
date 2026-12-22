# Qualify Codex usage capture by capability

Draft for [#256](https://github.com/vasiloglou/dev-tools/issues/256), 2026-12-21. Claude Code requested changes on SHA-256 e04655a5d140fb58eca4920eaa8aadf433db34d46459d7ece4d4c85735f527f8. This amendment addresses [F1–F8](reviews/plan-r1/FINDINGS.md) and has no separate review. The plan gate is pending.

**Goal.** An owner can inspect a selected Codex executable, learn which protocol requirement fails, and qualify a compatible release through an observed no-edit turn. Completion requires O1–O5 in both installations, independent diff and close reviews, a question sweep and an owner ruling.

dvt-mvp {"version":1,"outcome":"Inspect a selected Codex CLI and distinguish a supported turn event from an incompatible one before dispatch","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol","expected":"Both installed inspectors leave a compatible 0.179.0 fixture pending with exit 0 and refuse the same version missing the turn completion identity with exit 1. Neither starts a turn.","checkpoint":"First focused comparison within 60 minutes of approved implementation entry"}
dvt-plan-review {"driver":"codex"}
dvt-prerequisites {"version":1,"outcome":"O1","input":{"revision":"e8515f668dec976eb99db8c77d0252e9d51f130a","path":".planning/milestones/unattended-phase-progress/notes/phase-2-corpus","sha256":"0592a542b0848f39727ea33380f5a08f1bd797400f37dc6853bc8bc52beaf508"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol","edges":[],"adoption":{"mode":"incremental","decisions":["codex_protocol","codex_route_identity","codex_usage_evidence"],"consumer":"usage_controller.main","application":"first"}}
dvt-close {"phases":["phase-1"],"questions":["Which protocol checks ran on real executables and which versions have measured turn evidence?","What evidence distinguishes configuration drift from a protocol mismatch?"],"requirements":{"O1":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol","controller":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py","consumers":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py tests/test_process_roadmap_dispatch.py tests/test_usage_journey.py","build":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)","index":"uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict","range":"uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD","O2":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_route_identity","O3":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_usage_evidence","O4":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_codex_compatibility_diagnostics","exports":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_protocol_exports"},"slow":{"command":"bash devtools/ci_local.sh parity","trigger":"Focused paired installation check on beast-3 at phase verification and close","reason":"Both plugins ship the controller and supervisor guidance"}}

## 0. Binding design rules

Apply all seven standing rules by name in the spec and the paired plugin rule in CONTRIBUTING.md. Preserve passive inspection, current authorization, read-only isolation, capacity accounting, private journals, fresh entry before edits and observed completion. Keep these decisions in the shared controller. A version identifies the approved binary's release. Compatibility requires evidence about what it can do.

## 1. Scope, sources and authority

The owner chose the evidence lane for #256. No auto delegation, implementation or publishing authority follows. The roadmap assigns no predecessor. At main e8515f66 on beast-3, the installed dvtp script in a disposable Git root reproduced the report.

```text
$ codex --version
codex-cli 0.179.0
$ python -E -s -B plugins/dvtp/skills/coders/scripts/usage_controller.py inspect --repo "$PWD" --client codex
Codex checkout available. Qualification pending.
```

For the same bounded input, _route_fields accepted 0.177.4 and blocked 0.179.0 with “Select a supported bounded controller route.” The executable comparison in drive and session_meta comparison in trace_ready repeat the pin. No measured turn ran. The experimental JSON schema exported by 0.179.0 on this host declares the controller's RPCs, dynamic tool request and both turn notifications. It contains no token_usage_record schema. This is partial evidence.

On beast-3, resolved absolute executables ran `--version` then `app-server generate-json-schema --experimental --out schema` from separate empty temporary homes with only HOME and a trusted PATH including Node. Both exited 0 despite temporary-home alias warnings. The cached Darwin arm64 0.177.4 took 1.887 seconds for both calls and wrote 495 files (5,252,097 bytes). The installed 0.179.0 launcher took 0.116 seconds and wrote 499 files (5,449,150 bytes). Without Node the latter exited 127. Neither requested a turn.

| ID | Source and obligation | Phase and proof |
|---|---|---|
| O1 | #256 inspection and unsupported format. [Prior spec, Trusted boundary](../../unattended-phase-progress/notes/phase-2-spec.md) forbids starting the client in passive inspect. | 1, diagnostic pair and passive controls |
| O2 | #256 executable and session agreement. [Controller casebook](../../unattended-phase-progress/notes/phase-2-corpus/README.md) T02–T06, T09. | 1, version mismatches and invalidation |
| O3 | #256 compatible release. Casebook T07–T08 and [prior pilot boundary](../../unattended-phase-progress/003-phase-2.md). | 1, supervised fixture journey and missing evidence |
| O4 | [Prior sweep, item 12](../../unattended-phase-progress/notes/close-question-sweep.md) and coders skill on requalification. | 1, configuration controls and documented limits |
| O5 | .devtools/project.md, Gates and Standing design rules. Casebook T10. | 1 and close, installed parity, documentation and delivery gates |

## 2. Contract proposal and product behavior

Keep plain inspect passive and its exit codes stable. Say explicitly that it checked the checkout only and how to request the protocol check. Propose an opt-in form for an owner-selected trusted absolute path.

```sh
python3 -E -s -B "$controller" inspect --repo "$PWD" --client codex --executable "$absolute_codex"
```

After checkout and client checks, resolve that executable once. Probe its version and experimental App Server JSON schema with a bounded deadline, isolated temporary home and working directory, trusted runtime search path, no credentials and no shell. Limit probes to ten seconds total or the shorter remaining deadline, 16 MiB of schema across 1,024 regular files and 64 KiB of diagnostics. Reject links and external references. Distinguish a missing runtime from a protocol refusal. Clean up on every outcome. Never infer a path from project settings. Do not start a server, consult accounts, open journals, change trust or dispatch a turn during inspection.

Require the methods and shapes actually used for initialization, account read, feature and MCP pagination, thread creation, turn start, lifecycle notifications and dynamic tool calls. Follow referenced definitions and check required fields, types, identity and status values. Accept extra descriptive fields and unused client methods. Close TurnStatus to completed, interrupted, failed and inProgress. Reject added server request methods outside the ten shared by both observed exports. Freeze their names in the spec. Only item/tool/call can invoke the existing mediated tool at runtime. Refuse missing, ambiguous or unsupported required shapes, malformed versions, failed probes and timeouts with exit 1 and a fixed actionable category. Never echo raw tool output. Probe exit 0 reports the version and static checks only. Explicitly list effective features, account, native header and usage as unverified until measured qualification.

Drive must enforce the same protocol checks independently under current authority and deadline before starting a server, even when inspection was skipped. Compare the approved route version exactly with the resolved executable and the matching native session header. Recheck identity across the probe and launch, preserve route fingerprints and refuse stale qualification after a change. Keep the existing account, feature lifecycle, disabled server, sandbox, worktree and model checks. A compatible schema cannot authorize a write.

Require actual matching turn events and observed native usage through the existing capture and accounting readers. Reject malformed required events, wrong identities, unsupported usage shapes and snapshot-only or missing counters. Preserve gap and uncertain states, charges and recovery rules. A delayed header must match before the first write or successful completion. Only a fresh measured no-edit qualification can enable implementation.

## 3. Dependencies and artifact homes

Verified index coverage was 55/55. Only cleanup.scan had a stale description. Reuse coders.controller in skills/coders/scripts/usage_controller.py, coders.capture for entry and stop, coders.usage for native observations, and plugins.parity for installed cases. Use the pinned controller casebook as the input baseline and the existing synthetic stdio server in tests/test_usage_controller.py as the fixture. No prerequisite phase is needed. Inspection and enforcement consume the same protocol decision. Keep reviews under notes/reviews and shareable results under evidence in this milestone.

## 4. Phases and criteria

### Phase 1

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

Start with O1. Use a synthetic 0.179.0 executable modeled on the observed export. Remove the required threadId from turn/completed while leaving the version unchanged. Verify distinct diagnostics, exact exits and absence of side effects in each installed copy. Record elapsed time and the first failure before changing the product. If the checkpoint slips, record the blocker before expanding coverage.

O2 and O3 must show why the same version can fail and another version can succeed. Exercise compatible 0.177.4 and 0.179.0 fixtures through qualification and one mediated edit. Require both real schema exports under §9. The 0.177.4 pilot remains historical evidence. O4 and O5 finish the same phase because the user needs consistent refusal reasons and instructions from either plugin.

## 5. Documentation and compatibility

Update skills/coders/SKILL.md, docs/coders.html, docs/token-accounting.html, docs/phase.html and docs/milestone.html with the inspection modes, approved version source, observed qualification and recovery boundary. Check tests/test_usage_journey.py for shared wording. Replace affected captures from actual runs only. Update devtools/plugin_parity.py and tests/fixtures/plugin-parity/cells.json with independent success and refusal expectations. Review release pins, exports in devtools/plugin_inventory.json and all gate callers. Bump and regenerate both plugins, refresh the component index and keep existing route keys and ledger formats.

## 6. Risks and controls

A valid schema can accompany incompatible native records. Test those independently. An arbitrary executable can run code, so require explicit trusted selection and never search the checkout. Test redirected, malformed and oversized schema output with privacy canaries. Confirm that a changed binary or account cannot inherit approval. The two prior dvtp refusals show an effective configuration mismatch without identifying its cause. Replay separate flag, registration and capability changes and reordered inventories. Keep the current feature and lifecycle tables global. Vary inventory independently of CLI version. Refuse unknown effective features and changed stages before dispatch. Preserve bounded requalification and repeated-drift stops. Recommend no timing workaround without evidence.

## 7. Out of scope

No changes to billing, historical imports, permission policy, supported clients, account configuration or unrelated review packet carryovers. No claim of live compatibility for a newer CLI from synthetic runs. A live pilot needs separate launch and data authorization. No full suite, GitHub action, merge or tag.

## 8. Execution, approval and review

Codex plans with released dvtm 0.2.104. Incremental comes from .devtools/gnd-adoption.json. Apply first to the existing controller. The first public consumer is main for codex_protocol, then drive for codex_route_identity and measured_turn for codex_usage_evidence. The declaration names the first public outcome. These are structured decisions with distinct consumers. Use `adoption --milestone codex-usage-compatibility --permit first --route-only` and the returned application skill for richer models. Single-Boolean bindings require one exact consumer and cannot express this protocol. Model the affected decisions with their actual inputs and prove allowed, refused and reversed outcomes through the consumer. Resolve any unsupported model at the spec gate. Reconcile the final diff to the declaration.

Require one Claude Code plan review, findings classification, dispositions and the owner plan gate before a detailed spec. Then require phase admission, hook and reachability readiness, the project sampling decision, spec approval and a working private capture source independent of the proposed change. Verify fresh driver entry and matching observed stop. Missing capture blocks implementation or completion. Follow test-first implementation, independent diff review, refactoring review and a numbered record. Keep close review, question sweep and owner close ruling separate.

## 9. Verification story

Run only focused gates on beast-3 using Python 3.11 and pinned GND. Record commands, exits, revisions and redacted evidence. Repeat the declared close checks. Require each named node to execute with no skips. For exports, freeze the consumed definitions and method lists from both genuine exports with source digests and replay them offline. Separately, before phase completion and close, run the §2 command for both trusted binaries in both installations on beast-3. Require four exit-0 static results with the right versions, qualification pending and no server. Retain redacted evidence. An unavailable binary holds this gate. Monitor required checks if a PR is authorized.

| Phase | Criterion | Expected evidence |
|---|---|---|
| 1 | O1 | The selected CLI comparison above exits as specified. Passive and wrong-root cases run no client. An unsupported method, invalid status or probe failure identifies the cause and leaves no state. |
| 1 | O2 | A declared version mismatch prevents launch. An immediate or late header mismatch prevents all edits and successful completion. Changing the executable invalidates prior qualification. |
| 1 | O3 | The real controller and capture reader observe matching synthetic turns. An incompatible schema cannot reach turn/start. A malformed runtime completion or unusable native record cannot qualify even with a valid schema. |
| 1 | O4 | Inventory reordering preserves qualification. Effective changes refuse before dispatch and retain charges. Repeated drift stops. Through advance, distinguish changed route, incompatible protocol and configuration drift with fixed safe messages. Keep unrelated failures generic and test privacy canaries. Retain the unknown cause of the original refusals. |
| 1 | O5 | Both isolated plugins exercise positive and negative cases. Confirm guidance, focused downstream tests, parity, build, strict and changed index, staged and range checks, reachability evidence and applicable release checks. |

## 10. Owner decisions and open questions

At the plan gate decide whether to amend T01 only for an explicit executable probe. Plain inspect still exits 0 for a valid checkout even with an incompatible CLI and launches nothing. The option permits version and schema subprocesses only. It grants no model authority. Decide separately whether to authorize a no-turn App Server inventory observation. Without that permission keep runtime inventory unverified. Also decide the three Incremental decisions with the casebook baseline, and the evidence boundary of a real schema probe plus synthetic measured turns. The two close questions above belong to phase 1 and the close sweep. The owner retains any live pilot decision. No implementation budget or delegated rulings have been granted.
