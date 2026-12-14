# Phase 1 first result · December 14, 2026

The first focused run after the admission change distinguished a missing proof from a completed listing. Two plugin cases exited 0 in 44.982 seconds of test time. A separate replay on beast-3 exercised both harness arguments for each plugin.

| Request | Observed result | Decision |
|---|---|---|
| `python scan.py sample` with the incomplete scanner | Exit 0. Only `a.txt` appeared. The locked LIST test exited 1 because `b.csv` was missing. | The filter approval with no completed listing was refused. |
| Same command after repairing the scanner | Exit 0. The two lines were `a.txt` then `b.csv`. The original LIST test exited 0. | The verified record identified in the filter approval allowed phase 2 to start. |

To replay, start from `f6abad81` in a disposable checkout, apply [the first change](first-result.patch), and rebuild. The patch SHA-256 is `2117484402cf23fafa3576528f23ff61b48ab6dd8cb484c5f6671a477b5cb00a`. The resulting shared milestone_state.py SHA-256 is `28624263741d8aa41dc27e5608a4442c00b7786006828406ee28875bb4e34c3f`.

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py
    exit 0
    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_mvp_first_milestone
    4 passed in 11.85s
    exit 0

The replay used four pytest workers. This test starts from a seeded historical checkpoint for the listing. It runs the scanner, the locked test, the record check and a real filter start in disposable projects. The worker timings measure executions of this check. The checkpoint leaves the current-format journey, invalid declarations, changed inputs, historical upgrades, transitive dependencies, guidance and paired installation checks to the rest of phase 1. It grants no permission to start roadmap work.
