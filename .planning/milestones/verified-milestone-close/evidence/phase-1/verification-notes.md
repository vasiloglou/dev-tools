# Phase 1 verification observations

## Checkpoint and test-first observations

The [T1 checkpoint](T1-reader.md) is commit acca7e0d. On beast-3 a fresh clone of that checkpoint used the existing Python 3.11.18 environment, Git 2.54.0 (Apple Git-157), the pinned GND installation and the original phase start ref. Range replay from origin/main through acca7e0d exited 0. The initial reachability check exited 0 with zero missing obligations. These checks predate the rest of the phase.

With the original native tests, the spec’s native selection with a fresh temporary directory exited 0 with 2 cases and 1109 deselected in 107.89s. After adding the T3 comparison, the same selection with a fresh temporary directory, -x and --tb=short exited 1 at the first approved owner close. The engine accepted the original close. The callback omitted completion, including the expected count of one residual.

For the first routing run use the spec’s three routing files and the following selection.

```sh
-k 'close_evidence or close_history or close_limits or close_latency or historical_close_preserves' --tb=short
```

Exit 1 with 7 failures, 94 successes and 643 deselected in 416.69s. The missing completion was always on the intact control, before mutations for empty-body, subject, reverted-external, staged, unstaged, untracked and graft. The separate timing sample met both bounds. On this host a sample of 15 Git HEAD reads took a median of 35.9 ms through the system launcher and 12.5 ms directly through the installed developer tools. With the directory from xcrun --find git first on PATH, the unchanged hook tests selected by the following expression exited 0 with 22 cases and 256 deselected in 51.13s.

```sh
-k 'close_evidence_corrections or close_history_workspace or close_history_ancestry' --tb=short
```

This comparison does not isolate a single cause. Keep the deadlines and assertions unchanged.

## Implementation notes

The supervised T3 writer requested the correct file using an absolute path. The controller rejected the write before replacement. The original attempt remains charged and recorded as interrupted. The supervisor checked that only the preceding routing test changes were present and retained the audit privately. A measured recovery completed using the repository-relative path.

## Native comparison and timing

The repaired reader returned the original owner close at 451922c60849a4dc8ed5a33e56d518968c093fdc on the retained T3 fixture. It counted one residual and linked the verification file. The full native selection exited 0 on both plugins with 2 cases and 1109 deselected in 566.71s. The reader used the rebuilt checkpoint exports. The subsequent 0.2.58 packaging changed the manifest and instructions and retained identical reader bytes.

The routing selection with the additional T1 cases and --tb=short exited 1 with 2 failures, 103 successes and 639 deselected in 507.26s. The stale guard case missed its intact close before changing the approval. During the overlapping runs Codex p95 was 1.180s against a 1s ceiling. Keep the original bounds. [Initial sample](timing-first.json), [overlapping run](timing-routing-second.json) and [full routing sample](timing-routing-full.json) include all readings, maxima, fixture digests, commands and versions.

## Installed behavior and packaging

On the original parity runner, the plugin and sync selection plus tests/test_workflow_routing_setup.py with -k verified_close --tb=short exited 1 in 148.24s. All four combinations of provider and client accepted the deliberate suppression of completion. The four sync and upgrade cases succeeded. The new parity exercise uses the installed command on an isolated project, then compares a second introduction from the same parent with matching ruling and citation but an incorrect plan digest. It leaves both provider-transfer controls intact.

The first release bump for T1 selected 0.2.57 above the existing origin/main version. The subsequent bump to 0.2.58 rebuilt both plugin exports. The inventory remains at 197 paths and 56 executable pairs. Neither transitional map changed. Reviewed the new routing guidance, provider-specific hashes, catalog and both callers. The local origin/main adds separate accounting and phase status probes and unrelated instruction changes. Keep this branch’s runner and pins together. Reconcile those parallel changes and recompute both pins on integration.

On beast-3, bash devtools/ci_local.sh parity exited 0 with 8 solo, 12 dual, 197 paths, 56 executable pairs and 0 skipped. Report SHA-256 1dd5c1187a0342f0c8368365bfca65ad7f60df2162588ac988c1fde337f1a89a. The paired plugin selection exited 0 with 100 cases and 153 deselected in 36.17s.

## Component and reachability evidence

Run each Python command on beast-3 with uv run --no-project --python 3.11 python. Build, export comparison, component checks, staged checks and range replay exited 0.

```sh
devtools/build_plugins.py --check
devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
plugins/dvtm/skills/components/scripts/components_index.py --check --strict
plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main
plugins/dvtm/skills/components/scripts/components_index.py changed --base d0d8f97a498db5a8c9d3bd604309949ae0acb6d5 --strict
skills/commit-checks/scripts/check.py --staged
skills/commit-checks/scripts/check.py --range origin/main..HEAD
skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/verified-milestone-close/notes/phase-1/reach-start.json --output ../gates/reach.json --summary
```

The first phase reachability check on the new parity code exited 1 with two missing dispositions. Original exercise_route lines 462 and 517–540 still select and transfer dual providers. The new check runs only on the single-provider milestone path. Added both build-root replay scenarios and retained the behavioral check separately. [Final phase report](reach-report.json) exited 0 with two obligations at each base and zero missing. The report ref preserves the staged code tree locally. The initial index reminder about subsystem.release is resolved. Updated routing.prompt, plugins.parity, plugins.release and subsystem.release. Rejected reuse of handoff.notes ignored_inventory for check_behavior because the release verifier reads committed blobs, independent of ignored worktree files.

The separate status query devtools/release_plugins.py status exited 1. It reported 0.2.58 ready and 82 plugin files changed since plugins-v0.2.45. That command returns 1 for an outstanding release even when the build is current. No release was made.

## Focused verification on 0.2.58

The routing command exercised both installed clients, the guard and setup in one run. It exited 0 with 746 cases in 1229.56s. [A separate timing and guard rerun](timing-focused.json) exited 0 with 5 cases and 368 deselected in 38.45s. The 19th of 20 fresh calls took 0.348s for Codex and 0.461s for Claude Code. Maxima were 0.361s and 0.497s respectively. These observations cover the disposable fixture after 100 maintenance commits on beast-3. They give no general latency guarantee.

The same eight-case installed behavior selection that exposed the missing mutation check exited 0 with 8 cases and 867 deselected in 82.68s. Both providers detected suppression for both clients and accepted restoration. The release and CI caller selection exited 0 with 72 cases and 73 deselected in 1069.90s.

Run on beast-3 in the prepared Python 3.11 environment with the directory of the Apple Git binary ahead of the system launcher. The timing runs supplied DVT_T5_REPORT for JSON capture.

```sh
export PATH="$VIRTUAL_ENV/bin:$(dirname "$(xcrun --find git)"):$PATH"
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py tests/test_workflow_routing_setup.py
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py -k 'close_latency or historical_close_preserves_guard'
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k verified_native_close
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_sync.py tests/test_workflow_routing_setup.py -k verified_close --tb=short
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py -k paired
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py tests/test_ci_local.py -k parity
```

## Scope and growth

Compared with ae317832, the implementation adds 1210 source and documentation lines, 1048 test lines, 2 catalog lines and 2336 generated lines including generated component pages. The approved ranges were 480–835, 490–890, 10–100 and 900–2500 respectively. The main source increase is the standalone validation of native phase approvals, prior records, review artifacts and attested verification. It cannot import the project phase engine or execute project code. The independent history controls, mutation pairs, timing samples and original-tree comparisons account for most test growth. Most fixtures are created by tests and counted there.

The hook handles a conservative subset of native proof. It can suppress a real close when the original root cannot be reached within the shared limits, when protected checks or panel policy require additional replay, or when prior reviews involve repaired findings or multiple plan rounds. No result grants authority. Preserve the procedural #176 plan history and do not infer native eligibility for this milestone from demonstration results.

The phase 1 spec digest is a559745802a387cb587aa30cd637c46fba91e8403e620ba4c213835ca958f44c. The released status check reported MISSING_APPROVAL. The read-only setup comparison reported PLAN_REVIEW against the historical numeric findings. Neither was converted into a native receipt. D3 remains applicable at formal attestation.

The final 0.2.58 native comparison exited 0 with 2 cases and 1109 deselected in 251.47s. The full plugin and sync selection below exited 0 with 502 cases in 4337.47s. Compared SHA-256 for all 25 changed files outside the planning tree against the final beast-3 parity checkout. All matched.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_sync.py
```

The released controller verified entry and completion at each successful implementation turn. Rechecked all nine completed implementation and recovery runs through the pin refresh with usage_capture.py check --completed using private bindings. Each exited 0. The rejected absolute-path request remains a charged gap with the recovery described above. An initial standalone check using isolated Python failed to import its sibling usage_accounting module. Using the shipped script directory on the import path resolved the invocation.
