# Third phase 1 live batch

32 expected observations, 0 unmet checks. Grader exit 0.

Ran tests/workflow_routing/run_live.py once in a frozen source checkout using a private Codex home. The manifest and expected fields were identical to round 2. The harness versions, source digests, focused offline results, grader output and observations are alongside this record. The native implementation capture check for this chat exited 1.

The third collector granted Claude Code the selected roadmap intake Skill and exact read-only inspection commands for the fixture directory or "." and phases 1, 01 and next. The explicit case also had an exact phase status rule. The collector credited a failed standalone multi-file cat only when the first operand was the selected skill and its full contents started the command output. This credit did not fire in the third batch. The reviewer reproduced the observations from the 32 native streams. These changes affect the test instrument. The owner authorized the additional batch and review, and did not separately rule on either instrument change by name.

Commands executed from the frozen checkout, using Python 3.12 and GND 0.7.1, were:

```sh
uv run --no-project --python 3.12 --with pytest python -m pytest tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py tests/test_phase_branches.py -q --tb=short
uv run --no-project --python 3.12 --with pytest python -m pytest tests/test_workflow_routing_setup.py -k 'intake_permissions or failed_cat' -q
python3.12 tests/workflow_routing/run_live.py --output "$RUN/scored" --codex-home "$RUN/codex-home"
python3.12 tests/workflow_routing/grade_traces.py --manifest tests/fixtures/workflow_routing_setup/live-phase-1.json --traces "$RUN/scored/traces"
```

The focused suite exited 0 with 294 tests. The two selected collector controls exited 0. After freezing, the combined suite was repeated against the identical implementation and collector in the phase worktree (exact-offline.log). The reviewer separately verified all 98 native file hashes. The subsequent code and documentation repairs fall outside the frozen inventory.
