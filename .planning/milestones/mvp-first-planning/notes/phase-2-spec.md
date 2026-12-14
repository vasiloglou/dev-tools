# Phase 2 · Require a working roadmap prototype before expansion

## 1. Status

Owner-decided (2026-12-14), delegated under auto=true. See [the ruling](phase-2-gate.md). Implementation requires observed driver entry.

## 2. Provenance

[Plan](mvp-first-planning-plan.md) §§0–10, #146 proposal 4, [001](../001-plan.md), [002](../002-phase-1.md) at 1b5b7569. Plan §1 measured check --plans exiting 1 while advance exited 0. At this revision check_plans still says advisory and gate_problems checks reuse alone for coverage. Plan-r1 F4 placed the roadmap here. Its review covered the earlier plan digest in 001. No opinion covers this spec.

## 3. Obligations

| Source | Discharge |
|---|---|
| §§1–4 O1 C3 and §9 phase 2 · unclaimed test, failed first proof, filter, retry, adoption and gap cases in both plugins | §§5–8 A–C |
| §§0, 3, 5–6 O5 R1–R5 · preserve phase 1, legacy, guards, permissions, all retained criteria and independent leaves | §§4, 6, 8 A–D |
| §5 · roadmap protocol, phase-tests, templates, references, phase_tool.py, site, inventory, cells, probe and two runner pins | §§4, 6, 8 D |
| §§7–8, 10 D1–D2 and plan-r1 F4 · authority, sequence, verification and scope | §§7–11 |
| 002 Q1 · compare fixture cost with phase 1 | §§6, 10 and record |

## 4. Standing rules

| Rule | Application |
|---|---|
| Prove the core first | On the first focused run after changing admission compare broken and complete listing. Hold further additions on a miss. |
| Keep each obligation with its consumer | The plan supplies coverage at approval. The prototype produces evidence before the filter. Later phases own their measurements. |
| Preserve the approved contract | Test both invocations, guards, retained tests and refusal on absent evidence. Scope cuts need an owner ruling. |
| Reuse existing evidence | Use TESTS, test lock, plan set, wave integration or adoption and the existing pytest observation model. |
| Every feature ships in both plugins | Inspect inventory, both installations, success, refusal and one-sided drift. Keep transitional maps empty. |
| A script change comes with a test | §6 maps readers to §8. Collect and reproduce before editing product code. |
| The plugins are rebuilt, and released under a new version | Bump once with release_plugins.py, regenerate and check. No tag. |
| A wording change says what prompted it | Document the observed gap in §2 and #146 in the commit. |
| Shared skills stay general | These constraints apply to any observable deliverable. The example belongs in tests. |
| Both agents read the same file | Check affected skills in both clients, roots, permissions, aliases and sync independence. |
| Captures on the site are real output | Preserve unaffected captures. Use an installed run for any changed output. |
| The page that describes it is updated too | Update docs/phase.html with the roadmap guidance. |

## 5. Goal

Use the phase 1 sample unaltered. In dvtp and dvtm, approval with an unclaimed contract test must exit 1. With coverage, use python scan.py sample. Output of a.txt alone must make the locked case fail despite process exit 0 and keep the next product wave out. Output of a.txt and b.csv on separate lines admits it. Then python scan.py sample --suffix .txt prints just a.txt and the original still exits 0 with both lines.

## 6. Design

| Capability and recorded searches | Reuse |
|---|---|
| Coverage · roadmap test lock wave acceptance / prototype plan set traceability | Adapt phase.state, decision e68c08a3be794167b889661bd3f0be35. Use check_plans and wave_layout. |
| Candidate · execute pytest candidate / phase selection acceptance tests | Adapt the phase selection and pytest observation pattern in phase.state, a59a7550aef540ccb1ae6fed4b1a88a0. |
| Drift · plugin parity roadmap / installed paired wave admission | Adapt devtools/plugin_parity.py Probes.phase_tool(self, path), 0ca5364f7c684247ac4bbc71bee52710. git grep found the installed probe. |

Normative order in skills/phase/process-phase/references/plan.md with execution in implement.md. Align Discuss, Specify, Verify, affected templates, process-phase, phase-tests and aliases. Carry input, public action, expected result, check, first checkpoint and recovery in existing artifacts. Keep optional reviews optional and manual checks available in synced use.

1. **A, D.** In skills/phase/process-phase/scripts/phase_tool.py, cmd_init(pl, args) binds new CONTEXT to `mvp_version: 1`, including the template fallback. Retain independent evidence of initialization. Refuse a removed or changed version through retries. Disclose unmarked historical initialization and leave older approvals replayable. Reinitialize idempotently.
2. **A.** At gate_problems(pl, nn, target, accepted=None, waivable=None) for plan_approved including gap re-entry, consume check_plans(pl, nn) before writes. No override of missing coverage. Require nonempty readable Traceability and coverage of every retained contract test. Guard cases need no task. Bind the first prototype 01-01 (general NN-01) to one exact locked contract case using PLAN frontmatter `mvp_case: tests/acceptance/p01_scan/test_scan.py::test_lists_files`. Require its task claim and first wave. Preserve existing independent leaf work. No later product in that wave.
3. **B, C.** cmd_wave(pl, args) on wave-accept of the prototype observes the named test on the committed candidate, only with explicit execution authority (use `--run-pytest`). Reuse the existing milestone_tests.py execution pattern if shared safely. Select the phase and exact node. Require exit 0 and an actual successful call. A skipped, missing or merely collected node cannot count. Reject before branch movement on failure. Include proof in existing accepted evidence, binding candidate, first plan content, frozen test lock and node. Recheck on retry, wave_previous(pl, nn, plans, waves, home, until, head), direct dispatch, gap and implemented entry. For wave_adoption(pl, nn, ref, tip, reviewed, decision=None) require valid evidence or explicit fresh observation on the reviewed candidate. A decision alone cannot substitute. Keep authorization for review, execution and changes separate.
4. **D.** Exercise real paired outcomes in the phase_tool probe and cells, update runner digests in devtools/ci_local.sh and devtools/release_plugins.py, inspect devtools/plugin_inventory.json and review old invocation tests against the changed protocol. Share the sample directory and reuse ProgressProject, existing plan, lock and wave helpers from tests/test_tools.py. Preserve historical tests as pre-upgrade inputs.

## 7. Decisions

D1 (o) · Use the initialized roadmap format and existing wave evidence. D2 (o) · Apply the same proof requirement to delegated and manual paths. Keep guard cases out of the prototype choice. D3 · Use one authorized pytest case for executable observation. Workflow prose covers general deliverables. No automatic test execution from free text.

## 8. Tests and verification selection

| Case | Named selection and observation |
|---|---|
| A · R2, R4 | mvp_roadmap coverage · compare single plan, whole plan set and actual approval. Refuse missing, unclaimed and unlocked cases. Accept a covered set with guards and legal leaves. |
| B · R1 | mvp_roadmap listing · missing file blocks acceptance, repair and filter succeed. Preserve the original result. |
| C · R3 | mvp_roadmap replay · stale or missing proof blocks retries, adoption and gaps. Independently vary each bound input. |
| D · R5 | mvp_roadmap compatibility and tests/test_plugin_parity.py · detect version downgrade, preserve legacy and observe one installation admitting uncovered work. |

Use `uv run --no-project --python 3.11 --with pytest python -m pytest -q` with the following selections. Require exit 1 on the new regression before implementation, then 0 on all selections. Check the diagnostic and unchanged state for each refusal. A parser error alone cannot reproduce the defect.

- Plan §9 · `tests/test_tools.py -k mvp_roadmap`
- Impact · `tests/test_tools.py -k 'solo_wave_refuses_early_dispatch_and_fast_forwards_exact_candidate or wave_adopt_recovers_phase_13_5_without_wave_audits or approved_phase_gap_wave_after_verification or direct_plan_gate_publishes_receipt_and_refuses_missing_contract or every_listed_test_is_turned_green_by_some_plan or progress_roadmap_restart_and_complete or progress_cross_project_and_plan_gate or a_plans_frontmatter_lists_the_tests_its_tasks_turn_green or approved_phase_can_register_added_plan_and_finish or unadmitted_plan_can_be_amended_and_reapproved or mvp_first_increment or mvp_first_milestone and not (declaration or path or selection)'`
- Installation · `tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'`

Run `uv run --no-project --python 3.11 python devtools/build_plugins.py --check`, merge-base exports, `bash devtools/ci_local.sh parity`, strict and changed index, staged, reachability and coder gates. Reuse results on unchanged inputs. Full CI runs when the numbered close reaches main.

## 9. Outside phase 2

Review budgets, premises and costs belong to phases 3–5. Preserve plan §7. No migration, extra paid trials, live client, permission changes or export work.

## 10. Size

Estimate added lines of 170–310 for phase_tool.py, 0–45 for shared observation, 20–55 for probes and pins, 180–330 for tests, 10–45 for fixtures and 50–95 for guidance. Separate regenerated output. Compare with phase 1's 535 test lines and report any new overrun.

## 11. Approval instrument

Use [the corpus](phase-2-corpus/README.md) before the executable harness. Keep [the answers](phase-2-answers.json) separate for blind inspection. Include the component search and decision evidence, tests, shared and generated sources, checks and records in this phase.
