# Combined offline gate on the reviewed recovery snapshot

Ran in the isolated recovery review worktree on the 59 implementation and corpus paths pinned by the round 2 implementation snapshot. All 59 paths matched the phase worktree. Python 3.12 was selected by uv, `DVT_PYTHON` named the host Python 3.12 interpreter, and the pinned GND 0.7.1 executable used for ontology admission was on PATH.

```sh
uv run --no-project --python 3.12 --with pytest python -m pytest tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py tests/test_phase_branches.py -q --tb=short
```

The command exited 0, with 287 tests passing in 86.59 seconds. The earlier 282-test log remains part of the original batch record. [Exact log](exact-reviewed-combined.log).
