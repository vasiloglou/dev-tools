# Close review findings

Gemini requested changes. Retain the first close attempt at 43b9b108 and the original exit 1. The owner accepts incomplete detection. That acceptance does not waive failed tests.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | The feature mutation also matched readiness output | yes | blocking | open | | Two print calls matched. The tested correction below narrows both replacement strings to the JSON branch and retains the uniqueness assertion. The correction is outside the reviewed revision. |
| F2 | Full suite exit 1 and insufficient rerun and skip evidence | yes | blocking | open | | The commands and skips below supplement the cadence field. There is no clean full rerun. |
| F3 | Missing observation and no authority for delegated decisions | no | blocking | rejected | | The interrupted turn was superseded by a fresh measured implementation with 93 observations. Both phase attestations report observed usage. The owner explicitly requested auto=true, approved the redesign and accepted misses. The phase 1 round 7 and phase 2 round 1 ledgers retain the reproductions. No product bytes changed between 1448a533 and 43b9b108. The helper recognized P2-R1. The old and new passive doctor produced identical output on beast-3. |
| F4 | The sweep omits precision changes and concrete readiness fields | yes | completeness | open | | Include the details below in the next close sweep. |

## Run evidence

On beast-3, 43b9b1082b00bf4b0efe547b6215a64310ece4ce, policy base 31a88c748421527cfab973edaedd1bf3bc7d737a, Python 3.11.18 and GND 0.7.4 from the CONTRIBUTING pin a3d23770ee9cff395b18614345e26040d0ffb7bf.

```text
PYTEST_ADDOPTS='-n 6 --dist worksteal --reruns 1 --only-rerun="timed out after" -rRs --tb=short'
uv run --no-project --python 3.11 --with pytest python -m pytest tests -q
5 failed, 6694 passed, 4 skipped in 3202.40s (0:53:22)
```

Exit 1. Three skips in test_tools.py at 2846, 2896 and 2917 were invalid UTF-8 names refused by the macOS filesystem. test_review_tool.py at 2217 requires explicit selection of a live synthetic reviewer. None is a required regex fixture. No live model test was added.

Focused reruns without inherited parallel options each exited 0. The shell probes used ripgrep 15.2.0 on PATH. Only the last selection needed a changed file, tests/test_plugin_parity.py with SHA-256 04b415c15327dcdf52b60e8fbb8fd2ccba8d8a61a2373d55d6fdadcb3e9b7df6.

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_phase_numbers_above_99_work_like_any_other tests/test_tools.py::test_plain_pytest_leaves_out_phases_that_are_not_complete -q
2 passed in 132.57s (0:02:12)
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_rehearsal.py -k fresh_native_file_provenance -q
15 passed, 71 deselected in 119.17s (0:01:59)
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'test_feature_mutations and feature and rows' -q
2 passed, 300 deselected in 87.45s (0:01:27)
```

## Sweep additions

Record 002 reports 17 existing sites and 14 new rows marked uncertain, another site losing a definite flag value and 12 extra post-jump sites. Python 3.14 rejected eight annotation fixtures. Both checks exited 2 for unsupported syntax. See docs/rules.html for the user-facing limits.

Record 003 covers source and release identity, resolved hook path, bundled checker and reader hashes, local target binding, protected policy, selected rule and explicit unknowns. A working dispatch can be present with source or release. Removing dispatch leaves an installed release insufficient. Inspection cannot establish a past execution.
