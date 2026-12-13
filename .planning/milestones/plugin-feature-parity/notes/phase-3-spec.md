# Phase 3 · Route either workflow

## 1. Status

Delegated approval (auto=true), 2026-12-12. The separate [ruling](phase-3-ruling.md) binds the scope and exact bytes.

## 2. Provenance

[Approved plan](plugin-feature-parity-plan.md) at SHA-256 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a. [Prior phase](../003-phase-2.md) at 209d63e1fc8212ed5c46eeb519116008d34f183a101fc7b1c0e639efe48a9216. Base 1d41164fab757847ca7c92dff63a76c67745bc83. The first plan review predates the approved revisions. No independent opinion on this spec is implied. Admission for phase-03 exited 0 with ID 2b6dd9f1e5919266b5059a608d91dad3959ef731d69d68243ebda062484071d4. Readiness and reach begin exited 0. Preserve both starting artifacts under phase-3/. Use the released workflow for coordination.

## 3. Obligations

| Source | Discharge |
|---|---|
| Plan §4 | Update setup, guidance, inspection, callbacks and write guards to use the selected package and mode independently. |
| Criteria | 3A All eight previews, apply and doctor succeed in healthy fixtures. 3B Wrong roots, obsolete, mixed-up or incomplete deliveries and ambiguous writes refuse. 3C Intake remains read-only and names the installed continuation. 3D Two enabled plugins use one verified provider or stop before writes. |
| §9 quoted below | Each clause is selected in §8 on the proposed tree. |
| §§0–3 and prior record | The exact paired migration and phase 2 guards now exist. comparison.md recorded four refusals in eight previews. Phase 2 established that availability alone cannot select workflow or provider. Keep the trusted migration in history. The remaining behavior floor is phase 9. |
| §§5–6 | Re-evaluate NAMESPACES, setup.py plugin_install, route_files, active_routes, chosen_config, render_guidance, configure and inspect_route, hook_setup.py receipt and callback ownership, prompt.py context and write_guard, workflow-routing and route-roadmap-phase instructions, generated examples, README, docs/adopt.html and client guidance. |
| §§7–8 and 10 | Maintain authority and local scope. Apply the decisions in §7 below. |

> | 3 | T test_workflow_routing_setup.py test_workflow_routing_hooks.py test_workflow_routing_guard.py. Compare all eight cells to the preview baseline. Reject invalid roots without mutations. For each client and workflow also test both providers enabled with each binding and with no binding (12 controls, r1 F7). | Setup and native hook handlers |

## 4. Standing design rules

- **Every feature ships twice from one source.** Use the common authored inputs identified below and verify each installation alone. Compare both refusal and success paths.
- **Preserve both contracts.** Respect saved workflow, project settings, explicit invocation and existing roots. A namespace alone never converts an existing project.
- **Verify an installation in isolation.** Exercise Codex and Claude Code delivery metadata in disposable projects with no sibling plugin. Keep setup and run evidence separate.
- **Preserve authority.** No automatic grant, capture opt-in, trial, payment or publication from a newly delivered file. Preserve owner and delegated rulings.
- **A script change comes with a test.** Exercise the named functions through the public checks in §8. Require a pre-fix failure for repairs.
- **The plugins are rebuilt, and released under a new version.** Use release_plugins.py bump for a delivered change. Commit the version, generated output and updated component index. No tag or publication.
- **A wording change says what prompted it.** Tie amended guidance to the observed installation or workflow gap in comparison.md.
- **Shared skills stay general.** Leave repository-only contribution and review requirements in the project files.
- **Both agents read the same file.** Preserve shared skill bodies, launchers and settings for both clients. Test any named invocation-policy difference.
- **Captures on the site are real output.** Retain observed transcripts or regenerate from actual commands. No synthetic captures.
- **The page that describes it is updated too.** Update affected pages with their behavior. The initial search of authored code, agents, examples, tests and docs found 119 files with namespace, workflow, launcher or template references. Repeat the search on the final tree and check the relevant sites in §3.

## 5. Goal

All eight isolated client, workflow and namespace combinations preview, apply and diagnose successfully with correct installed continuations. A disabled, unbound ambiguous, stale, misidentified or incomplete provider cannot write project configuration or activate another provider's callback.

## 6. Design

| Source | Receipts | Decision |
|---|---|---|
| skills/workflow-routing/scripts/setup.py | 68d498d243b5493cbdf57726ddc19ef7 and 33c6278a0a1f487888037860ea2c24a9 | Adapt. Build on the paired resolver and the existing preview, apply, doctor and inspect lifecycle. 6cc7528d550946adaa10ddda03e3952e |
| skills/workflow-routing/scripts/hook_setup.py and skills/workflow-routing/scripts/prompt.py | 5fbed31f2943478a8a6843300aab41ad and 33696fd3f1f148fbb267558f7860431b | Adapt. Extend the existing receipt and native hook routing without creating a second writer. 171582ad32934de4b1060d4fdcd00339 |
| skills/workflow-routing/scripts/prompt.py and skills/route-roadmap-phase/SKILL.md | 70843c6088774846b8d6073bf47e1594 and 32f4b5a185914091ab0531530163e090 | Reuse. Use the existing guard and roadmap intake to exercise selected providers and qualified continuations. d6cfdaf403864f9c837ca3da5d9cc2d2 |

Keep the existing setup.py action grammar. Extend chosen_config(root, args) and active_routes(root, config, args) to capture the selected provider per enabled plugin client. An explicit root identifies the requested provider for binding when safe. Expose an explicit provider choice for dual-enabled projects where an unbound implicit choice would be unsafe. Retain version 1 workflow-routing.json with optional providers, for example {"version":1,"workflow":"phase","delivery":{"codex":"plugin","claude":"disabled"},"providers":{"codex":"dvtm"}}. Both installed names now expose both modes. Validate the manifest against the requested provider, the invoking root where applicable, mode-specific files, launcher and expected installation layout before writes. Preserve native sync destinations and identifiers. Maintain old single-provider config and receipt compatibility. Never silently replace an active project workflow. Preserve the previous receipt for interrupted configuration and restore the existing behavior for intentional opt-out. An enabled provider is a configured one, never merely a cache directory.

Use the phase 2 resolver, shared hook_setup.plan(root, config, routes, original, *, doctor), receipt reader and prompt.opt_in(root, harness, script, guard=False). Preserve read-only inspection, root containment, planning directory, exact settings, ownership, managed-section edit detection, opt-in write guard and the native callback digest checks. Use the actual selected namespace in guidance and continuations. For plugin phase execution name process-roadmap-phase or process-milestone-phase directly. For synced installations retain native process-phase and explicit roadmap intake. Inspect only the source of state and produce the correct explicit continuation. No consent or delegation inferred from setup. Keep both callbacks inert without verified binding. Validate setup compatibility before changing owned files and compare the entire pre/post tree on refusal. No new modules.

## 7. Decisions

Retain D1, D7 and D8. Bind provider independently per active plugin client. Require explicit choice where both providers are enabled. Preserve the existing CLI conflict exit 1 and invalid input exit 2. Healthy cases exit 0. Keep write guard opt-in. Use only offline simulated client events, with no extra paid or live run.

## 8. Tests and selection

- 3A. test_workflow_routing_setup.py test_paired_setup. In a new disposable Git project per cell and paths with spaces, exercise preview, apply, doctor and repeat apply for dvtp and dvtm × phase and milestone × codex and claude. Compare the former exit rows 0/0, 1/1, 1/1, 0/0 in comparison.md to eight zeros. Check exact selected namespace, canonical continuation, per-client settings, hook and receipt identity.
- 3B. test_paired_refusal. Exercise missing or obsolete manifest, wrong root, wrong provider, missing canonical or runtime files, malformed or conflicting configuration and mismatched project roots. Preserve owned bytes on failure, including sync and mixed delivery. Test disabled and missing authorization paths.
- 3C. test_paired_intake and the callback and guard modules. Inspect the right project, name the explicit provider-qualified continuation and prove read-only behavior. Verify callback origin, receipt, edit denials and the absence of duplicate activation. Preserve the base guard's limits and permitted actions.
- 3D. test_paired_providers. For each client and workflow enable both names. Bind each in turn and leave one unbound control, for 12 obligations. Verify the unselected copy stays inactive and ambiguous selection performs zero writes. Re-exercise legacy one-provider and sync cases.
- Rerun the affected plugin consumer module and ordinary generated and historical checks. Keep legacy rehearsal fixtures fixed and outside the new matrix.

Run the selected direct and downstream tests below, in groups if needed. Every command must exit 0. Refusal cases inside the tests must observe the specific diagnostic, no unrelated refusal and unchanged owned files. Use Python 3.11 with pinned GND on PATH and the installed plugin P with the milestone notes N.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py tests/test_plugins.py
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-3/reach-start.json" --summary
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 1d41164fab757847ca7c92dff63a76c67745bc83 --strict
```

R1 and R6 require an independent inventory and a real absence control. R2 and R7 require client policy and qualified entry checks. R3 requires isolated paths and no fallback. R4 and R5 require comparison of owned bytes and denial without side effects. Invalidate results on a change to the selected code, generated files, settings, fixture, client metadata or relevant history. Recheck staged and cumulative evidence on a new target. No inherited green result. Full platform and historical lanes retain the project cadence.

## 9. Out of scope

The original 80-cell rehearsal, real user configuration, live enrollment and implicit workflow conversion are excluded. State adapters and cross-workflow progression belong to phases 4–7, historical upgrade proofs to phase 8. No conversion, publishing, remote changes, live client claims, trials or paid launches other than the one authorized phase diff review.

## 10. Size

Estimate 180–400 source lines, 200–430 test lines and 30–90 guidance lines. Count generated copies separately.

## 11. Approval instrument

Spec and named cases, without an optional spec review. The implementation sweep located the inputs, stable entry points, explicit refusals and executable checks above. Each cell has a verified catalog and the two canonical entries. Current routes bind the namespace to workflow in setup and ignore canonical links. The existing receipt protocol already separates client records and supports mode-specific state. Test real generated scripts and callbacks in temporary projects. The mandatory review uses one read-only Claude Code round at high effort. Record measured driver entry and completion, review, regression evidence, refactoring decision, limits and open questions before advancing.

## Implementation findings

Before any source change, the coordinator copied each 0.2.2 package to an isolated directory with spaces in its name and created a fresh Git project per preview. A first control without .devtools/project.md returned four missing-policy refusals and four wrong-namespace refusals. Supplying the project policy reproduced the approved comparison exactly. Both clients exited 0 on dvtp phase and dvtm milestone, and both exited 1 on dvtp milestone and dvtm phase. No preview changed Git status. Phase 2 delivered the code but did not establish setup compatibility.

The check used Python 3.13 in isolated mode, a cleared CLAUDE_PLUGIN_ROOT, the installed setup.py and the explicit root arguments from comparison.md. The selection of the provider, the workflow and the client differed independently between rows.

### Snapshot preview for active_routes

The phase reach diagnostic found 32 added lines in active_routes against the approved comparison. The trusted probe snapshots sources and packages without project history. The CLI correctly refuses a plain directory before routing. Bring forward the reusable setup preview fixture from phase 9 in devtools/plugin_parity.py. Search receipts f9f503aefb1741d0a5ad3e3d77a43851 and 9c5256caf2514ceb8e58911ced4390c5, decision d47c2dcc8da84263940426694b2b0d6a. Adapt the authored setup command for in-process observation using a disposable Git project, an explicit installation and a check for qualified guidance with no writes. Verify both a healthy cross-workflow preview and a refused case in tests/test_workflow_routing_setup.py. The previous installed-entry tests remain mandatory. No change to the trusted verifier or deployment.

### Index consumer

The strict component index now reads the direct edge from plugins.parity to routing.setup. tests/test_own_index.py:157 exited 1 with the fourth caller present. Require this exact fourth entry, check its outgoing edge, and preserve all prior constraints. Rerun the module.

### Phase 3 review repairs

Review 3-r1 requested changes. Reproduce F1–F5 before repair. Preserve explicit owner control over binding, guard changes, opt-out and upgrades. Require selected installations for all affected clients when removing or replacing an existing route. Refuse unrelated provider writes, including mixed and synced opt-outs. Retain a documented way for the authorized owner to manage mixed deliveries. Project enablement settings can be partial. An explicit disable remains authoritative. A missing key for an already verified binding does not grant the other provider that binding and cannot silence the saved guard. No implicit new callback opt-in. Resolve old unbound single-provider receipts consistently using their original workflow owner. Test separate owner, foreign, legacy, partially configured and explicitly disabled paths. Reject unexpected grants for all accepted or ambiguous header spellings. Match the documented command, narrow read-only grant and examples without broadening permissions. Tighten refusal diagnostics and ensure the internal preview still validates under optimized Python. Keep independent expected names in the fixture. No live permission matcher claim.

Use the earlier decisions for the same routing components. Recheck the selected modules and plugin build, strict index, pinned comparison and both reach scopes. Preserve prior failures in the ledger.
