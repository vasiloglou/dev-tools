# Phase 4 pre-change checks

A disposable clone at e2188fc5 with the three proposed test files and no remote ran the command below before accepting implementation. Both native roadmap journeys completed. The new milestone commands, coordinator guidance and expected helper paths were missing.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_plugins.py tests/test_toolchain.py -k 'test_progress_ or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short
```

Exit 1. The temporary test bytes identify this intermediate observation.

```text
19 failed, 5 passed, 548 deselected in 15.92s
be80a9df097c850d38149932c1e10d4f659adbac99dc9a624685177c2e758382  tests/test_tools.py
bb70b4cd4e62992c19f1f3f861927a33555487a7dac0818b3f41759c030d52d5  tests/test_plugins.py
b6d7dcf8b4dd8b4be8cc1dad6250b12af9e151de6c9df45038d40e6b8e71accf  tests/test_toolchain.py
```

A further ten refusal cases failed before hardening. The final focused selection expanded to 36 cases and exited 0. The separate compatibility selection of 32 cases exited 0. After reading the new installed route loader, the graph contract failed at its pinned phase.state edge. The exact forward, reverse and runtime call-site lists now include that edge and all ten tests exited 0.

The full test_tools.py module exited 0. The local filesystem rejected deliberately malformed filename bytes. A diagnostic selection with -rs -k 'not_utf8 or a_name_with_a_line_break' identified three skips at lines 2822, 2872 and 2893 and one successful case. No new phase progression case skipped.
