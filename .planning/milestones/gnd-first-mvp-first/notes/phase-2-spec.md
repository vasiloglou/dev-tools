# Phase 2 — Select adoption during ordinary planning

## 1. Status

Delegated approval under auto=true. The [gate](phase-2-gate.md) binds this spec and the [corpus](phase-2/corpus.md). Implementation requires new measured entry.

## 2. Provenance

[Plan](gnd-first-mvp-first-plan.md) §§0–10 at a9648259, [ruling](../002-plan.md), [prior proof](../003-phase-1.md), plan review F4 and F5, and [entry](phase-2/entry.md) at 1002613c. The owner chose one independent Gemini diff review. No separate spec opinion.

## 3. Obligations

- O2 and C2 require ordinary planning, scope, selection, prospective rollback, paused and amended work, routing, unavailable runtime and an unchanged legacy upgrade. T1–T4.
- O6 and §§5–6 require the same controls in both packages and workflows, both harness routes, synced delivery, current guidance, docs and release pins. T4–T5.
- §9 requires setup, sync and plugin tests. Compare inventories before and after upgrade and declined preview. No unauthorized writes. F4 requires interrupted work, a valid amendment and preserved obligations. F5 requires a nonempty named selection at close.
- Phase 1 cost-source is answered in entry.md. Preserve the original estimates and reflect index and evidence costs here.

## 4. Standing rules

GND-first reuses the edge and inventory judgments. MVP-first retains the listing proof and T3 filtering gate. Structured inputs use strict JSON and the physical-line declaration reader. General repairs vary modes, identifiers and plan history. Reuse first follows §6. Executable evidence includes refusal, changed input, absent judge and an unselected comparison. A script change comes with a test under T1–T5. The plugins are rebuilt, and released under a new version by bumping once and checking both renders locally. A wording change says what prompted it, here an upgrade that could otherwise change a project's approval contract. Shared skills stay general. Both agents read the same file and retain their invocation limits. Captures on the site are real output only. The page that describes it is updated too, including adopt.html. Every feature ships in both plugins. Leave both transitional maps empty.

## 5. Goal

An existing scanner project can inspect an Incremental adoption, explicitly choose a limited scope, complete approval and pause. A change to the future default must leave its frozen evidence effective on resume. Listing must still precede filtering.

## 6. Design

Component searches and decisions committed at 1002613c cover phase.state, routing.setup, sync.copies and plugins.parity. Reuse the phase 1 declaration, snapshot identity, typed GND facts, setup and sync advice and installed comparison. The index covers 48 of 48 modules. Adapt the existing modules. No separate copy of the decision logic.

- skills/workflow-routing/scripts/setup.py · 4e0d541eb27445d1aa82bfe024092500, db8e81862cb5488e8d089e069a889c76 · Point ordinary setup at a separate proposal without changing route settings.
- devtools/sync.py · dd8e13716860489da0a49082de060663, 82cfc3317a714433a79ab92258c1e5b8 · Keep sync advice read only and preserve the saved project default.
- skills/phase/process-phase/scripts/phase_tool.py · 05d9675bf353427f9e3f462819dd779d, 39dfe86f71d74b84a2448dce3e433e92, 24c8882f462c45e99068235f3c987057 · Reuse prerequisite selection and approval snapshots for project defaults and retained policy.
- skills/phase/process-phase/scripts/milestone_state.py · 05d9675bf353427f9e3f462819dd779d, 39dfe86f71d74b84a2448dce3e433e92, 24c8882f462c45e99068235f3c987057 · Reuse prerequisite selection and approval snapshots for project defaults and retained policy.
- devtools/plugin_parity.py · 87a481334f2d4435b154b9cbf365de03, 23743a20c88447baae9f2128bb750205 · Exercise both installed mode readers through the existing catalog.

dvt-premises {"claims":{"existing":{"kind":"measured","statement":"The 43 delivery and upgrade cases exit 0 on the phase entry revision.","observation":"baseline","input":{"revision":"50d00b10ba00e07acbbceddf6091d18a80b0c94f"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py -k 'test_a1_fresh_preview_apply_and_repeat or test_a2_preserves_existing_instructions_hooks_and_planning or test_a6_doctor_is_read_only or test_upgrade_preserves_custom_copied_gnd_pin_workflow or test_both_examples_deliver or test_paired_invocation'","expected":"...........................................                              [100%]\n43 passed, 751 deselected in 33.21s\n"}},"depends":["existing"]}
dvt-observations {"baseline":{"claim":"existing","statement":"The 43 delivery and upgrade cases exit 0 on the phase entry revision.","input":{"revision":"50d00b10ba00e07acbbceddf6091d18a80b0c94f"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py -k 'test_a1_fresh_preview_apply_and_repeat or test_a2_preserves_existing_instructions_hooks_and_planning or test_a6_doctor_is_read_only or test_upgrade_preserves_custom_copied_gnd_pin_workflow or test_both_examples_deliver or test_paired_invocation'","actual":"...........................................                              [100%]\n43 passed, 751 deselected in 33.21s\n","authorized":true,"artifact":{"path":".planning/milestones/gnd-first-mvp-first/notes/phase-2/baseline.txt","sha256":"3950591c3f7d6cd4fd082b3ae64114d2886b72ae450a6eada9f5247e02dcaba3"}}}

### Selection and authority

1. Extend phase_tool.py with a read-only `adoption` command. Present Legacy, Incremental and Native, effective source and mode, scope, a prospective reversible preview and the exact file change. Support `--preview MODE`. Use lower-case machine values. A missing .devtools/gnd-adoption.json means legacy. A regular strict object `{"version":1,"mode":"incremental"}` selects the future default. An owner saves and commits an explicitly accepted selection. No automatic write, no inference from a plugin, delivery, PATH, hook or upgrade. Show how to restore the prior file or its absence. Reject malformed or conflicting settings.
2. On a selected new milestone or roadmap approval, require the existing dvt-prerequisites object to include an adoption object. It carries the mode, scoped decision IDs, first consumer and requested application action, for example `{"mode":"incremental","decisions":["renew"],"consumer":"library.renew","application":"first"}`. Use the existing input revision and tree for the baseline. Permit first, extend, new and none. Require unique nonblank decisions and a nonblank consumer. Incremental is confined to new and materially changed decisions. Native covers all applicable decisions of the new work. Scope is declared and reviewed by the owner. Never infer unrelated debt. Selected approval requires the phase 1 evidence and a real GND verdict. No weakening when a setting is missing. Legacy projects retain their existing opt-in phase 1 command and outcomes.
3. Put policy comparison in one phase reader. Use the approved declaration and the historical first ruling or roadmap plan-set binding through approval, resume, amendments and addition entry. Reuse existing digests and preserve old unselected plan-set identities. Compare a fresh proposal with its project selection. Validate approved unit data against its original obligation after project defaults change. Forbid erasing or silently downgrading a selected contract. Preserve scope on reapproval. A current valid amendment may change evidence through the existing ruling protocol. Distinguish a new unit from a resumed unit. Use the milestone adapter for the original approval. Preserve setup and status for an unselected older project.
4. For a requested application, require explicit permission matching the selected action. Return the corresponding existing skill and scope only upon that request. Permission to show the route grants no permission to write, launch a client, approve a plan or run an application. Keep existing application safeguards. Leave estimates, review stops, warning behavior, invocation permissions and client aliases in place.
5. Make the preview discoverable in workflow setup, sync guidance and ordinary planning in both workflows. Update the GND skills, adoption and affected reference pages. Use the installed parity reader for a positive and negative observation. Pin the reviewed catalog, both script callers and any changed invocation suffix after inspection. Keep generated files under the existing build commands. Expect 140–300 lines in the shared phase tool, 15–60 in the milestone adapter and small setup and sync guidance changes.

## 7. Decisions

- D1 · delegated 2026-12-15. Keep a separate, versioned project setting and read-only preview. Preserve existing projects on upgrade. Recommend Incremental for existing work and Native for new work.
- D2 · delegated 2026-12-15. Bind the effective selection in the original unit, independent of prospective settings. Declining, reverting or changing delivery cannot waive active obligations.
- D3 · delegated 2026-12-15. The owner judges scope completeness and approves the application separately. No automatic invocation. Only selected material changes enter the adoption assessment.
- D4 · delegated 2026-12-15. Retain one scoped review at high effort as authorized. Defer the broad suite to close. Hold on missing core evidence or an incomplete review.

## 8. Tests and verification selection

T1 preview and rollback, T2 actual approval and missing runtime, T3 interrupted and amended units, T4 explicit routes and preserved inventories, T5 independent paired cases. Cover the frozen corpus. Use gnd_first_selection for new cases. Run proposed tests against unchanged product bytes first. Record exact IDs and exits. Every final selection below must exit 0 with no skipped required cases on beast-3.

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py tests/test_plugin_parity.py -k gnd_first_selection

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py -k 'test_a1_fresh_preview_apply_and_repeat or test_a2_preserves_existing_instructions_hooks_and_planning or test_a6_doctor_is_read_only or test_upgrade_preserves_custom_copied_gnd_pin_workflow or test_both_examples_deliver or test_paired_invocation'

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gnd_first_core and (T1_edges or T1-edges or T4 or gap_amendment) or test_estimate_actual_roadmap or test_planning_growth_advisory_dispatch'

bash devtools/ci_local.sh parity

Apply the project build, status, strict and changed index, reachability, staged and branch checks. Record independent review and refactoring. Preserve the Git evidence and controller checks. Retain focused consumer controls for changed callers, including existing protocol guards.

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Once at milestone close on beast-3","reason":"Keep phase work focused on affected consumers"}}

## 9. Out of scope

No application implementation, live rollout, client setup, broad project scanning, record parser rewrite or release publication. O3–O5 remain separate.

## 10. Size

dvt-estimate {"source":[500,2800],"tests":[160,550],"fixtures":[5,160],"generated":[300,2600]}

## 11. Approval instrument

Use this spec and the committed corpus. The 43 baseline cases establish current behavior only. Changed expectations or a material scope change require an explicit amendment.
