---
milestone: verified-milestone-close
station: phase-1-records
skill: dvtm:process-milestone
scope: phase-1-records
date: 2026-12-17
gate:
  command: "bash devtools/ci_local.sh"
  exit: 0
evidence:
  - path: .planning/milestones/verified-milestone-close/002-phase-1.md
    sha256: 505b0f5050c2faf905093831069d9e1ca92bcec5f9ce5aed81682ceee6fad889
---

# Correct the gate output in record 002

This section supersedes the gate output in [002](002-phase-1.md). Shell substitution while preparing that record accidentally invoked pytest locally contrary to the beast-3-only instruction. Collection failed importing subjects before test execution. The local script also stopped at its Python version check and the local comparator path did not exist. None of those invocations establish a gate result. The output below comes from the independent beast-3 runs completed before writing 002.

## Gate output (verbatim)

On beast-3 the following selections each exited 0 with the prefix
`uv run --no-project --python 3.11 --with pytest python -m pytest -q`.
The focused checkout's plugins and selected test files matched the integrated revision.

```
tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py tests/test_workflow_routing_setup.py tests/test_sync.py -k 'verified_close or close_evidence or close_history or close_workspace or close_latency or historical_close_preserves_guard' --tb=short
40 passed, 839 deselected in 33.84s
tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py -k close
36 passed, 268 deselected in 31.37s
tests/test_plugin_parity.py -k parity_verified_close_solo --tb=short
8 passed, 334 deselected in 3.71s
tests/test_tools.py -k verified_native_close --tb=short
2 passed, 1167 deselected in 110.20s (0:01:50)
```

The routing selections overlap. On a clean checkout of 10cbb64c, `bash devtools/ci_local.sh` and `python3 -I -S -B ../trusted.py --check --parity-base origin/main` exited 0 without output. The comparator came from origin/main at e1ec714d.

## Boundary

Only the reporting error is corrected. The implementation, the approved scope and the results on beast-3 are unchanged.

## Refuted premises

Unquoted shell input did not preserve Markdown code spans.

## Open questions

None.
