# Phase 3 red controls

On December 13, 2026, a disposable clone of f3dc89f3 without a remote received only the new setup, hook and guard tests. Running against that unchanged product gave exit 1.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py -k paired --tb=short
```

`52 failed, 6 passed, 344 deselected in 16.31s`

Broken assertions included all eight setup cells and all twelve dual-provider controls. The four original-mode cells had working previews but the wrong continuation. The opposite modes refused the installation. Four callback cases, one legacy receipt, two guards, four intake cases, 15 refusal controls, two foreign-worktree cases and four mixed-delivery cases account for the other 32 failures. The exact intermediate input and output hashes are checkable only with the local files outside history.

```text
ad29ac91a3077a32537545dd960f2fc0ab6a4bfdd96145a2dfed5289bf3c4640  p3red.txt
bbc49c61899050304672a5a2a29af077be467ae59506ea9d3ba95be8ced48c3e  tests/test_workflow_routing_setup.py
172fb93397369dbda10823b583c89ab1f030352bdb4a387fb2c81e63e030a9ab  tests/test_workflow_routing_hooks.py
3073132c665c1e3fae430d4310b019ce2fbb70de39ac54d8847afb7f0acd45a5  tests/test_workflow_routing_guard.py
```

## Revised tree

The measured implementation added six cases to the original selection. The driver observed six failures out of eight additional boundary checks. They exercised provider opt-out, removed opt-in, legacy diagnosis, stale delivery, a tool grant and a missing helper. The resulting 64 paired cases exited 0. No live event was submitted.

An early module run overlapped the change from raw route tuples to named routes and the companion protocol change. It reported one setup failure and five hook and guard failures, including tuple.directory, differing companion bytes and legacy receipt drift. Discard those runs as evidence of the final result. With constant product hashes, all 268 setup, 140 hook and guard, and 195 plugin and component cases exited 0.

The amendment permitting devtools/plugin_parity.py supersedes the no-new-modules sentence for this internal preview fixture only. Four snapshot tests exited 1 before the helper existed and exited 0 with the helper present. The setup module then contained 272 tests. The direct graph edge invalidated test_the_index_shows_which_script_runs_which. It reported one extra caller named plugins.parity. The graph contract now requires that call in both directions. The ten index tests exited 0.

The repeat preview used copied packages in paths with spaces. All eight cases exited 0 with the Git status of each project unchanged. The behavioral tests use file snapshots to detect content changes as well.
