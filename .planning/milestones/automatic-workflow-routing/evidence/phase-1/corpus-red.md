# Phase 1 offline corpus baseline

Phase 1 is bound to [the approved spec](../../notes/phase-1-spec-owner-input.md),
SHA-256 `139adb47f15661e3c146a3b0a839f27036c8c082ed5f350e6f80e85f24a8d25f`. Source baseline:
`841a71eaa2a54500efa28a6b731703ee463710c3`. The repair commit is in the
baseline and the product tree is unchanged.

```sh
uv run --no-project --python 3.12 --with pytest python -m pytest tests/test_workflow_routing_setup.py -q --tb=short
```

The command exited 1 with **64 failed, 1 passed**. The failures identify
the absent setup CLI, generated workflow-routing package, roadmap invocation
metadata and trace grader. The manifest count and answer-key control passed.
The unchanged generated-plugin consistency command
`/opt/homebrew/bin/python3.12 devtools/build_plugins.py --check` exited 0.
[Raw pytest output](corpus-red.log).

This establishes an offline red baseline. The live A0 and A-live manifests
freeze scenarios and outcomes. No live traces were collected. Interrupted apply
is modeled with an injected opt-in write failure. The corpus is local and
uncommitted.

## Capture boundary

The host submitted the prompt under the original checkout. The phase-worktree
capture check for the current turn exited 1 and the journal listed no scoped run.
The owner then requested “just do everything here.” The corpus was authored
in the phase worktree during the current chat. This turn has no verified native
token measurement and the baseline does not satisfy the phase's measured-turn
completion condition.

| Artifact | SHA-256 |
|---|---|
| `tests/test_workflow_routing_setup.py` | `bfcf561b1ae9ed1bfff007bfd7cfb9b525ea89cdad96aa5e329ebc9206edc229` |
| `tests/fixtures/workflow_routing_setup/README.md` | `ed3ac127b549416e1034894f2f39770f92ed2849868b13b74b1b465b039281f9` |
| `tests/fixtures/workflow_routing_setup/cases.md` | `fe95edf33c808df09f551ee6d14f565451d49af04af653af1badcf0452f67967` |
| `tests/fixtures/workflow_routing_setup/expected.json` | `e9caaa82f9bdb2d0d09842a0db3070b286de65082cf9e850a328aacc665f61c3` |
| `tests/fixtures/workflow_routing_setup/live-phase-1.json` | `089a9197ff3c9d6a7ea65ca71519a4e0bf0840bc10085416ea335af4c5fb4215` |
| `tests/fixtures/workflow_routing_setup/trace-feasibility.json` | `616c3819500f4c69bd61fafd77bb60ad4ba1db6573985ad22058595ade049634` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/corpus-red.log` | `8ea606ab40c9ed107d330b1f56ccb487cf4e654ddde8b5e9d3459632bec39aa8` |
