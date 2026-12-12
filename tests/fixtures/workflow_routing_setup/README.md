# Phase 1 workflow routing corpus

These fixtures instantiate the owner-approved phase 1 spec at SHA-256
`139adb47f15661e3c146a3b0a839f27036c8c082ed5f350e6f80e85f24a8d25f`.
Start in [the cases](cases.md). Consult [the expected outcomes](expected.json)
separately when grading.

Run the offline corpus from the repository root:

```sh
uv run --no-project --python 3.12 --with pytest python -m pytest tests/test_workflow_routing_setup.py -q
```

Use [the A0 manifest](trace-feasibility.json) and [the A-live manifest](live-phase-1.json)
for the separately captured harness runs. Their expected outcomes are in the
answer key. Those manifests specify experiments and contain no recorded observations.
