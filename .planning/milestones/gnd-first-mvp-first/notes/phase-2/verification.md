# Phase 2 verification

Use [the candidate results](results.md) and the [collected IDs](cases.ids) together. The latter lists the five selections in this order. Tests and local CI ran on beast-3 with isolated Python 3.11.18 and pinned GND. The first 28 failures preceded the selection implementation. The second 16 failures used the updated approval reader and the previous delivery guidance and probes.

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py tests/test_plugin_parity.py -k gnd_first_selection
44 passed, 2077 deselected in 258.21s (0:04:18)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py -k 'test_a1_fresh_preview_apply_and_repeat or test_a2_preserves_existing_instructions_hooks_and_planning or test_a6_doctor_is_read_only or test_upgrade_preserves_custom_copied_gnd_pin_workflow or test_both_examples_deliver or test_paired_invocation'
43 passed, 765 deselected in 25.18s
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gnd_first_core and (T1_edges or T1-edges or T4 or gap_amendment) or test_estimate_actual_roadmap or test_planning_growth_advisory_dispatch'
22 passed, 1004 deselected in 389.43s (0:06:29)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'test_mvp_roadmap_replay_adoption or test_mvp_roadmap_compatibility or test_mvp_roadmap_replay_gap or test_gate_premise_mvp_roadmap_gap_survivors or test_mvp_roadmap_snapshot_links_and_legacy_layout or test_mvp_roadmap_listing or test_mvp_roadmap_coverage_unclaimed' --tb=short
16 passed, 1010 deselected in 254.07s (0:04:14)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_sync.py tests/test_workflow_routing_setup.py tests/test_plugins.py tests/test_plugin_parity.py -k 'test_parity_upgrade_sync or test_sync_noop_reports_both_omitted or test_a9 or test_paired_workflow_guard or test_startup_paired_controls' --tb=short
21 passed, 1074 deselected in 20.78s
```

## Review of changed components

Read plugins.parity, plugins.release, sync.copies, routing.setup, phase.state, subsystem.release, subsystem.rule_check and subsystem.phase_status against the changed paths. Updated the descriptions. Both comparisons exited 0 after the first strict change check requested eight rereads.

- Adapt existing sync unit reporting for optional advice. Keep it independent from the code that computes drift.
- Reuse the plan approval reader, ruling inventory and plan ordering in phase.state. The phase order reader cannot identify the first commit of an approved plan set. Use its historical manifest instead. Use the existing plan-set digest to bind the declaration.
- Keep the phase 1 decisions on shared rule bindings, release inventory and evidence hashing. The ignored files of a hand-off and the source set of an index search cannot bind plan evidence.

The [reachability result](reach-result.json) records 22 cumulative and 21 local replay obligations. The build root checked rendering at each end. No direct execution claim follows for removed branches or nested definitions. Branch checks against origin/main exited 0 at 742566d4. No remote publication took place.

## Measurement and mechanism

The private controller confirmed entry and completion on each of the three turns behind 742566d4. The checks returned 45, 35 and 13 observations and no trace issues. The last turn changed one expected refusal. No settings, counters or session identifiers are required to reproduce the public behavior. An extra read across all earlier phases stopped at a phase 1 worktree binding. Phase 1 completion is preserved in its record. The read scoped to the current phase exited 0.

The estimate reader returned actual additions at 742566d4 of 1,469 source, 330 tests, 29 fixtures and 974 generated. All are inside the approved ranges. Its native approval list was empty for this ordinary milestone record protocol. Compare against the original spec and the delegated ruling directly.
