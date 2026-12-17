# Phase 1 review repairs · 2026-12-16

Commit `136dd6f6` addresses [phase-1-r4 F1–F3](../../notes/reviews/phase-1-r4/FINDINGS.md). The verdict on `e0d49acf` is unchanged. The repair has no independent review opinion. The earlier F4 disposition stands.

## Red and green on beast-3

The baseline on `654b173f` had the same preview and tests as the reviewed head. Three existing cases for backward movement, a new topic and a canonical conflict exited 0 in 17.22 seconds. The supervisor applied only the measured test edits first. The test file had SHA-256 `e167c63f4de9e221131218211cd2273097f1cb0b072f03988f840853e9b19ce6` for both runs below. No approved answer changed.

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py -k 'forward_ref or first_phase_at or new_topic or new_output_base or malformed_current or moving or observations and path' --tb=short -q
~~~

Before the reader edits this command exited 1 in 58.97 seconds. All 17 new cases failed and both controls succeeded. With the repaired reader the same command exited 0 in 82.82 seconds with 19 cases. The repair tree on beast-3 was `5ba3a424a73734f841dc3d6dea862d030805239a`, identical to the committed tree.

| Finding | Failure on the original reader | Behavior checked after repair |
|---|---|---|
| F1 | A forward ref update returned current capacity and eligible on retry. | The repeated read rechecks Git evidence and discards the stale host sample. A new observation with zero slots reports a capacity wait. |
| F2 | Numeric order caused incorrect plan-order, invalid-base and cycle decisions. Two starting-base symlink cases also escaped validation. | The first phase is the first one in the effective plan per the preview reference. New topics read their declared ref or proven output revision. The graph uses that order even under selection. An unverified producer cannot supply a starting plan. |
| F3 | Six malformed live paths were accepted as current. | All six yield unavailable capacity. The canonical conflicting path still reports a path wait. |

## Verification scope

The approved focused selections ran under Python 3.11 and pytest on beast-3. The project environment used the pinned GND dependency. The [checkpoint](runs/r4-checkpoint.txt) exited 0 with both approved examples in 16.07 seconds. The preview selection exited 0 with 107 cases in 444.54 seconds. The downstream selection exited 0 with 423 cases in 533.44 seconds.

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py::test_early_duckdb_preview --tb=short -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py --tb=short -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_actions.py tests/test_workflow_routing_setup.py --tb=short -q
uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -q -n 4 --maxschedchunk=2 --tb=short
~~~

The four-worker packaging command exited 1 in 2,917.60 seconds with 794 successes and 11 failures. All 11 failures came from test_feature_mutations. Every failure reported an installed worker timing out after 240 seconds. The pytest failure cache contained exactly those 11 nodes for that selection. On the identical tree the following two-worker rerun exited 0 in 417.66 seconds with all 11 cases successful. The timeout and assertions were unchanged. All 805 cases have a successful result across the two runs.

~~~sh
uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests/test_plugin_parity.py::test_feature_mutations --lf --lfnf=none -n 2 -q --tb=short
~~~

Rebuilt the paired plugins at 0.2.52 because origin/main at `e218f4fb` already carried 0.2.51. The branch retains its original merge base `31a88c74`. No release was published. Both build checks, offline parity, the strict component index, staged checks and [phase reachability](runs/r4-reach.json) exited 0. The initial staged search check used the prepared GND environment. The reachability check first required fresh bindings for both sets of 13 obligations. The affected build, parity and release functions and source spans were unchanged. Replaying both sides on the new candidate left zero missing. Release status exited 1 as expected for an unpublished version ready after merge.

~~~sh
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/parallel-milestones/evidence/phase-1/reach-start.json --summary --output ../reach.json
uv run --no-project --python 3.11 python devtools/release_plugins.py status
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
~~~

Parity reported 8 solo, 12 dual, 201 paths, 57 executable pairs, 0 skipped and SHA-256 `c642ed84e13bf4f780085b63e9b8811ae88a6eca916ec7697512c89573e721cd`.

## Capture

The previous ledger refused its last reservation before entry when the effective configuration changed. All 11 earlier reservations remain charged. The [owner extension](../../notes/phase-1-gate.md) used one qualification and one implementation turn under pinned Codex 0.177.4 and gpt-6.2-astra. The released completed-usage checks exited 0 with one and 19 observations respectively and no trace issues. The supervisor applied the measured edits in test-first order, generated the plugin and index outputs, bound the reachability evidence and ran verification. Two reservations were left unused. No reviewer was launched.
