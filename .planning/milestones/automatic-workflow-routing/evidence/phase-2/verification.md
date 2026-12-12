# Phase 2 implementation evidence

The installed capture check exited 0 before worktree edits, using the native Codex session and the pinned Python 3.12 interpreter. The controller owns the completed-turn check and phase lifecycle.

The corpus-first run executed 30 cases against the phase 1 product and exited 1. The saved command and log show the missing native registrations, callback and smoke grader. Three additional controls cover non-JSON values, the last harness being disabled, and a receipt-bound versioned command. The final focused run exercises the entire B corpus and the phase 1 setup, sync and plugin suites.

## Reproduce from the worktree root

```sh
export PATH=/private/tmp/dvt-phase1-fourth.7f4cWv/venv/bin:/private/tmp/gndtool.e18E/bin:/opt/homebrew/bin:/usr/bin:/bin
export DVT_PYTHON=/opt/homebrew/bin/python3.12
python -m pytest tests/test_workflow_routing_hooks.py tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py -q -s --tb=short
python devtools/build_plugins.py --check
python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
python plugins/dvtm/skills/components/scripts/components_index.py changed --base 7ba6026f --strict
```

The focused command exited 0 with 327 tests. Callback p95 was 38 ms and the maximum was 39 ms on the recorded macOS fixture. The focused log retains the fixture SHA-256, callback command, platform, Python version and all 20 wall times. The generated plugin check, both index checks, reachability replay and staged commit checks exited 0. Reachability used the controller's existing phase anchor and bound one cumulative and nine phase-local obligations. Both Git gates ran against an alternate index and object directory. The first staged attempt exited 2 when its nested snapshot could not see the base objects. The rerun used a Git alternates file visible to that snapshot.

## Native smoke

Use this command from the same worktree on a host with the harnesses' current account sessions and model access. It runs one opted-in fixture and one unrelated fixture in each harness. An isolated Codex home delegates authentication to the current local login and persists trust only for the fixture's listed definitions. Claude Code loads its disposable project's settings through the native headless adapter.

```sh
export PATH=/private/tmp/dvt-phase1-fourth.7f4cWv/venv/bin:/private/tmp/gndtool.e18E/bin:/opt/homebrew/bin:/usr/bin:/bin
export DVT_PYTHON=/opt/homebrew/bin/python3.12
python tests/workflow_routing/run_hook_smoke.py --output .planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-host
```

The sandboxed runs in `smoke/` observed both harnesses starting and completing the opted-in routing callback once, with the expected worktree, workflow, phase and gate. The unrelated fixtures emitted zero routing results. The pre-existing handler completed once in every fixture. Each fixture stayed unchanged. The retained JSON projects native start, completion and response event positions and records a digest of the ordered parsed native events. It excludes prompt and assistant text, credentials, and absolute fixture paths. `smoke-initial/` retains the initial collector run.

The Claude model turns stopped at authentication. The Codex app-server reached the hook events with trusted fixture definitions, then the model turns stopped with an environment error. The requirement to order the native callback before a real model response remains open. Each smoke command exited 1. The native hook evidence satisfies transport, coexistence and isolation for the tested fixtures.

Roadmap context reports the persisted, corroborated state of the selected worktree. Milestone context reports `recorded` only for a numbered phase record introduced by the current revision, named by that revision and unchanged in the worktree. This phase keeps the record fact separate from the owning workflow's approval rule. Explicit disable removes the final managed handler as well as either handler in a two-harness configuration. Fresh setup still requires one enabled harness.
