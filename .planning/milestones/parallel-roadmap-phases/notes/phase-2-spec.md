# Phase 2 — Run selected phases through the existing dispatcher

## 1. Status

awaiting owner review

## 2. Provenance

[#248](https://github.com/vasiloglou/dev-tools/issues/248) and the [plan](parallel-roadmap-phases-plan.md) at f58bd1a4, approved in [001-plan](../001-plan.md). [Phase 1](../002-phase-1.md) at bbd34bf7 establishes G1. Its review covered preview only. This draft has had no independent review. The installed pool reported no local comparison opt-in.

## 3. Obligations

| Plan §§1–6, 9–10 | Acceptance | Cases |
|---|---|---|
| O2 · G2 | Four initial starts, early refill, verified five-way join | P21–P23 |
| O3 · G2 · plan review F1–F4, F7 | Preserve phase history, exclusive writes, shared decisions and governed merges | P24–P28 |
| O4 · G2 | Check every exact tested revision under the approved cadence | P29–P30 |
| O5 · G3 · F6 | Reconcile interrupted work. Preserve first failures and investigate [#171’s intermittent tests](../../parallel-milestones/notes/close-question-sweep.md). | P31–P35 |
| O6 · retain G1 | Installed and synced compatibility, including refusals | P36–P37 |

dvt-obligation {"id":"O2","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O3","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O4","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O5","producer":"phase-2","consumer":"phase-2"}

## 4. Standing rules

- **Extend process-roadmap once.** Keep one scheduling loop in `dispatch.coordinate`. Preserve the saved workflow and its evidence in each worker checkout.
- **A script change comes with a test.** Start with P21 on the Phase 1 example. Retain its first failure. Test every refusal before changing its implementation.
- **The plugins are rebuilt, and released under a new version.** Bump once, rebuild both packages, verify exports and refresh the approved component inventory. Leave tagging to the owner.
- **A wording change says what prompted it.** #248 adds selection and restart by ID. Document the new forms and setup refusals.
- **Shared skills stay general.** Vary phase IDs, paths and grants. Keep project-specific policy outside the product.
- **Both agents read the same file.** Check both clients, plugin roots and sync mappings. Preserve explicit invocation.
- **Captures on the site are real output.** Label examples and use installed output for any capture.
- **The page that describes it is updated too.** Update the worker example, Verify and adoption guidance, docs/phase.html, docs/milestone.html and docs/coders.html. Cover Codex host setup and the Claude Code refusal when no qualified route exists.
- **Every feature ships in both plugins.** Update inventory, paired probes and digest consumers. Require success and refusal for each package.

Keep the approved Incremental baseline. Use Phase 1’s structured reader and model for graph, proof and slot decisions. Use the current grant and reservation checks. Only new multi-fact decisions about phase acceptance or recovery require a new model operation. Use pinned GND, compare outcomes to the examples, vary facts and constraints independently and reject bypasses. Audit new structured readers. Stop at P21 if reuse would require weakening a gate.

## 5. Goal

With four slots, start 17.1, 17.2, 17.4 and 17.5. Finish and integrate 17.2 first. Start 17.3 before the remaining siblings finish. Admit 17.6 only with five current inputs. A valid run exits 0 and reports completion or named holds. Malformed requests and missing host integration exit 2 before launch.

## 6. Design

| Capability | Component searches | Decision |
|---|---|---|
| Admission and restart | dispatch roadmap reservation, recover worker receipt | Adapt milestone.preview’s coordinate, admit, settle and recover_owner. Use the existing lock and phase.state reservation book. |
| Publication | merge phase completion, governed phase verification | Reuse phase.state transitions and commits.check’s parent checks. Add a coordinator reconciliation operation because checkout state belongs to one worker. |
| Verification and workers | regression command phase, controller roadmap selection | Reuse phase_verification.roadmap_selection and coders.controller.advance with a roadmap unit per ticket. |

Keep [dispatch.md](../../../../skills/milestone/process-roadmap/references/dispatch.md) authoritative. Extend that skill’s scripts in this order.

1. `roadmap.py` (40–90 lines) maps `phases=LIST run workers=4 auto=true` to `--phases LIST run --workers 4 --auto`. Bind the graph, base, ref, limits and schedule to fresh host approval. Require `--run-id ID` on resume. Bare status remains read-only. Reject mixed routes and mismatches before effects.
2. `dispatch.py` (180–340) adapts `coordinate(ctx, *, operations=None)` with one ticket per ID. Keep the existing lock and v1 entry `{"slug":"roadmap-phase-17-2","unit":"phase-1"}`. Bind 17.2 and the run to the ticket. Skip conflicts, including colliding milestones. Refill on settlement.
3. `worker.py` (140–280) reuses `advance_worker(ticket, *, route, selection, supervisor)`. Isolate each checkout, agent and capture. Audit live edits and every commit against its grant. Retain the protected comparison and a phase-only diff from the accepted start.
4. In dispatch, `integrate_phase(ctx, ticket, *, expected_tip, completion)` (250–500) reserves shared files. Merge only proved deltas with both parents. Recompute requirements, next phase and catalog. Recheck decisions, tests and pinned inputs including deletions before publishing.
5. Extend `recover_owner` and `settle` (150–300) to reconcile accepted history first. Reattach live workers, settle confirmed stops once and retain uncertain charges.

## 7. Decisions

| Open | Proposed ruling | If declined |
|---|---|---|
| D1 | Reuse the loop and shared v1 book. | Hold dispatch without shared capacity control. |
| D2 | Require a host-authorized local integration ref and both review ranges. | Keep results on their topics and dependents waiting. |
| D3 | Exercise the issue cadence with fixture commands. | Keep normal regressions or hold. |
| D4 | Recheck active workers and hold stale completions through restart. | Reopening needs an owner decision. |
| D5 | Approve the existing fixture, cases, estimates and checks below. Skip optional spec review. | Review this draft first. |

## 8. Tests

Use the [committed example](phase-1-cases/README.md) with disposable topics on beast-3. Start with P21. During edits run only the failing case and affected controls. Run the selected commands once on the review commit. Expect exit 0 from each.

| Cases | Expected behavior |
|---|---|
| P21–23 dispatch | At limits 1, 2 and 4 respect capacity. At 4 release 17.2 first and start 17.3 while a sibling still runs. Delay each input to 17.6 in turn. |
| P24–28 ownership, history, integration | Race one ID, last slot, overlapping writes and publication. One winner. Old readers see reservations. Six identities. Reject revoked grants, edited history, renames and conflicting decisions. Verify merged ancestry and completion union. |
| P29–30 regression | Five focused commands then one full fixture command on 17.6 with all changes. Hold altered pins, missing receipts and failures. |
| P31–35 recovery | Interrupt at launch, commit, settlement and publication. No duplicate charges or launches. Reject mismatched resumes. A changed predecessor blocks descendants. Retain first failure and timings for #171. |
| P36–37 delivery | Installed and synced routes work in both plugins. No host exits 2 before writes. Preserve legacy calls. Cover [r3](reviews/phase-1-r3/FINDINGS.md) with a no-space heading and a nonbreaking space in an unrelated key. Pin the alias rule and accept unambiguous metadata. |

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k 'selected_phase_dispatch or selected_phase_ownership or selected_phase_history or selected_phase_integration or selected_phase_regression or selected_phase_recovery or selected_phase_stale'
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k 'selected_phase_preview or selected_phase_delivery or early_duckdb_preview or resume_journey'
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'another_phase_can_be_activated_once_the_roadmap_was_finished or progress_roadmap_restart_and_complete'
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k selected_phase_probe
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base origin/main
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
~~~

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","trigger":"After each plugin rebuild and at close on beast-3","reason":"Verify generated delivery independently of controlled workers"}}

Run the staged and reachability checks, strict changed comparison, fresh driver capture and completed-turn checks, independent diff review, refactoring review and native attestation before the Phase 2 record.

## 9. Out of scope

No live production workers, distributed locks, unattended reopening, changes to saved workflow, secret storage in reports, external publication, push, release, base merge, live speed claims or full dev-tools suite.

## 10. Size

Additions include dispatch and worker changes above, the model, public guidance, catalog and evidence. Tests include controlled workers, history and fault injection. Count generated delivery separately.

dvt-estimate {"source":[900,1900],"tests":[850,1850],"fixtures":[40,360],"generated":[1800,4900]}

## 11. Approval instrument

Use the existing example and §8 as the answer key. The decisive observation is 17.3 starting before the last sibling finishes, then 17.6 staying blocked across restart if 17.2 changes. No new public format is needed.
