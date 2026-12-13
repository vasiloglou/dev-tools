# Phase 9 pre-change controls

A disposable Git clone at af43a3f5 without a remote received only the proposed test files. The following selection exited 1 before accepting the implementation.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py -k 'test_plugin_parity or test_parity_behavior' --tb=short
```

The proposed test files include the independent cells.json fixture. The former entry exited 0 with empty output. The PR, local and tag callers had no behavior gate. An earlier parallel run also exited 1 with a Git fixture error at a different case. The serial run below hit git add exit 128 in missing-cases so that case was repeated separately. The hashes identify the intermediate tests in this local observation.

```text
30 failed, 1 passed, 38 deselected, 1 error in 40.84s
035dfb6ef1c175618db6370ea4bb4c1ce63371be7591b88c35e75610f1d71ca2  tests/test_plugin_parity.py
af9b53df9b29c35b6cf8cdd37537d8ddfc1e2cdc3472ba477b18b2e63d2c3d84  tests/test_release_plugins.py
90280dda1d0b3891edf2ab444243e609f96bd6bde7564ff9943608578b9ac790  tests/test_ci_local.py
7ab4c80f9b4a854efaf88fbae8791fc1fb5cd6536ba194839d9d99e73aa56327  tests/fixtures/plugin-parity/cells.json
```

The affected test alone reached the dry-run check and exited 1. The old release command printed “would tag” despite the missing committed cases. No real repository tag was created.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py -k 'test_parity_behavior_before_tag and missing-cases' --tb=short
```

```text
1 failed, 28 deselected in 2.67s
```

## Review controls

A separate disposable clone at 5b8fff10 received only the three proposed test modules. This selection exited 1 before repair. It covers no-op command entry points, unavailable replacement and dual inspection, truncated guidance, missing targets, incidental guard prose, meaningless controls, hollow results and disabled PR wiring. The successful controls also distinguish mutations the original gate already refused.

```sh
TMPDIR="$D/temp" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py -k 'parity_dead_cli or parity_dual_routes or parity_truncated_guidance or parity_unreviewed_controls or parity_missing_target or parity_workflow_guard or parity_hollow_observations or parity_wiring or (parity_behavior and (hollow or forged or skipped or fixture))' --tb=short
```

```text
46 failed, 9 passed, 78 deselected in 282.73s (0:04:42)
3729d94f265c5caeb61753cda21a7b3006d34f234de87fdf6bffd9516e3e520d  tests/test_plugin_parity.py
bef894cad394ec629f96a538f1be441cb5fa69d6f86115edb26d27ed32a24659  tests/test_ci_local.py
71a50e41dbb429cca76cbf1e7d160703a138613ccf768682ba735136e875b707  tests/test_release_plugins.py
```
