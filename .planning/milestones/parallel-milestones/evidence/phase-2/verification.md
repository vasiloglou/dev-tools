# Phase 2 implementation checks · 2026-12-16

The [owner ruling](../../notes/phase-2-gate.md) at cbd59f5e authorized the test harness at 5620f57b, dispatch and paired builds at 31fa6878 and the sync example repair at 04debcce. The extension is recorded in 31fa6878. Independent diff review, refactoring review and the numbered record remain outstanding.

## Order and measurement

The released dvtm 0.2.45 controller used private Codex 0.177.4 and gpt-6.2-astra in the linked worktree. The ten reservations, in order, produced qualification, fixtures, refusal, qualification, coordinator, worker, refusal, refusal, delivery and example repair. Three effective configuration mismatches stopped before edits. Each remains charged. Completed usage checks exited 0 with 1, 47, 1, 42, 24, 42 and 5 observations respectively. The five additional reservations were unused. The supervisor applied the measured edits, generated plugin copies and index pages, updated digest pins and reach evidence and conducted verification. Private journals and traces remain outside Git. No live roadmap trial or paid review ran.

## Observations on beast-3

Use Python 3.11, the prepared GND environment and the [§8 selections](../../notes/phase-2-spec.md#8-tests). PT stands for uv run --no-project --python 3.11 --with pytest python -m pytest. PX adds --with pytest-xdist before python. These are focused results. The full matrix remains at milestone close.

| Selection | Exit | Summary |
|---|---:|---|
| PT tests/test_process_roadmap.py::test_early_duckdb_preview -q | 0 | 2 passed in 13.75s |
| PX tests/test_process_roadmap.py tests/test_dispatch_delivery.py -k dispatch -n 5 --tb=short -q before implementation | 1 | 107 failed in 64.50s (0:01:04) |
| Coordinator selection before worker integration | 1 | 1 failed, 24 passed in 26.33s |
| PX tests/test_process_roadmap.py -k dispatch -n 4 --maxschedchunk=2 -q --tb=short | 0 | 101 passed in 270.08s (0:04:30) |
| PT tests/test_process_roadmap.py::test_dispatch_early_duckdb -q | 0 | 7 passed in 331.31s (0:05:31) |
| PT tests/test_process_roadmap.py -q | 0 | 208 passed in 2491.63s (0:41:31) |
| PT tests/test_usage_progress.py tests/test_usage_controller.py tests/test_milestone_actions.py -q | 0 | 291 passed in 290.16s (0:04:50) |
| PT tests/test_tools.py -k wave -q | 0 | 66 passed, 861 deselected in 1345.82s (0:22:25) |
| PT tests/test_milestone_grants.py tests/test_milestone_permissions_journey.py -k "revoke or fresh_delegation or matched_actions" -q | 0 | 28 passed, 129 deselected in 126.16s (0:02:06) |
| PX tests/test_dispatch_delivery.py tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py -k "dispatch or roadmap_probe or roadmap_preview or paired_catalog or independent_cases_cover_the_verified_union" -n 2 --tb=short -q | 0 | 18 passed in 54.42s |
| PX tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -n 2 --maxschedchunk=2 --tb=short -q | 1 | 1 failed, 807 passed in 3894.38s (1:04:54) |
| PT tests/test_sync.py -q --tb=short after example repair | 0 | 182 passed in 57.02s |
| PT tests/test_plugins.py::test_every_skill_a_project_syncs_is_in_its_workflows_plugin tests/test_reach_upgrade.py::test_synced_mapped_index_trial tests/test_review_tool.py::test_the_brief_lists_each_file_with_its_digest_and_forbids_credentials -q | 0 | 4 passed in 40.55s |

## Findings and limits

The harness first exposed missing run and host entries, scripts and installed guidance. The intermediate producer case needed the worker module. With both modules present, real process barriers showed peaks of one, two and three. A verified DuckDB close plus confirmed stop freed capacity for 31 while Pyrel and Soufflé stayed active. Both support proofs were required before its third phase. The fixture exercised ordinary signed test decisions and controlled provider peers. Execution requires a trusted supervisor with a measured Codex route. A standalone run exits 2. Changed inputs and interrupted work remain held for later phases.

Synced workers need the matching native wave scripts alongside the milestone skill. The installed sync test therefore includes the scripts-only mapping in the dispatch reference. The one packaging failure was test_each_example_applies_with_no_unit_report for milestone-project.devtools.toml. A new reference caused an optional unit notice. The single-milestone example now declares that omission explicitly. Only this example changed in the repair. The complete sync file and four downstream checks were rerun. No second full packaging run is claimed.

Both build checks and offline parity exited 0 for the paired 0.2.53 builds. Release status exited 1 for an unpublished version ready after merge.

~~~text
plugin parity: 8 solo, 12 dual, 204 paths, 59 executable pairs, 0 skipped, sha256=bd2179408ea5e24e840093267a4d1d034ff5e752d93c22615391f38d2c5342fc
~~~

Strict index checks exited 0. Rereading subsystem.release, subsystem.rule_check and subsystem.phase_status confirmed their existing flows. The new writer checks live within phase.state. The original reach check required 13 cumulative and three local dispositions. Both comparisons exited 0 after replay. See [cost evidence](estimate-actual.json) for additions through the repair. The fixture category falls below estimate because the tests construct histories directly.

On 04debcce the [phase reach replay](reach.json) and the branch check from origin/main at e218f4fb both exited 0 on beast-3. The replay binds tree ca5134a4445c22a403c0156fa4464a6c8651e375.

~~~text
enforced cumulative: 13 obligations, 0 missing
enforced local: 3 obligations, 0 missing
~~~
