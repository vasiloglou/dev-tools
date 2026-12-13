# Phase 5 pre-change controls

A disposable Git clone at b8490744 without a remote received only the proposed test files. The following selection exited 1 before accepting the implementation.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_selection.py tests/test_tools.py tests/test_plugins.py tests/test_toolchain.py -k 'installed_milestone_selection or test_acceptance_ or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short
```

The baseline selector ran unfinished milestone tests in an ordinary invocation. The new approval contract and helper paths were absent. This selection excludes the two additional roadmap cases in the separate driver observation. The hashes identify the intermediate tests in this local observation.

```text
21 failed, 3 passed, 637 deselected in 11.99s
175beb1885a8de00dc213f22ca92dd8d39a4f18db0de9dd910155966fd557a88  tests/test_phase_selection.py
9ceb36a07115498a92dcedc0962a33d8d561573accb5aae1f00d7e82c7e5fc44  tests/test_tools.py
f718bb1850af8f199aeddd9e2233df1975b5a34d3086a99af26b866c431183c0  tests/test_plugins.py
a349e189d981f25a210005cc2308a69c5907a11e2dc27bffaf058826613b1f1b  tests/test_toolchain.py
```

The measured driver also selected test_progress_roadmap_restart_and_complete in both installations. Its first selection exited 1 with 21 failures and five successful tests. Its final selection exited 0 with 32 successes and 635 deselections. The matching compatibility selection exited 0 with 33 successes. The early index check overlapped changes to line numbers and refused stale modules/skills.md. Regeneration from the final implementation restored all ten index checks.

One concurrent plugin and toolchain selection reported 192 successes and one temporary clone checkout failure in test_parity_migration_history. Git checkout exited 128 before the deletion case reached its assertion. The cause was not recoverable from the captured exception. Three separate local shared clones without tags or a remote checked out 16672573 and exited 0. The entire selection then exited 0 in isolation with 193 cases and unchanged bytes. The pinned comparator exited 0 on both runs. The full state module reported the same three unsupported filename skips as phase 4.

The measured repair driver observed 38 failures in the initial review controls and two more historical failures when a shared project setting changed. Additional cases covered import origin, marker grammar, unittest fixtures and missing test imports in otherwise rehashed observations. The final focused run reported 105 successes and no skips. Both affected and independent units were exercised in temporary projects. No project acceptance lock was actually replaced.

The package rerun during the first repair selection had a separate Git checkout exit 128 in the fake migration fixture. All 193 cases exited 0 in isolation on the same files. The concurrent tools selection exited 1 with 42 failures. Under uv run --with pytest, the isolated child did not receive the interpreter’s additional pytest package directory. An import using only the primary library raised ModuleNotFoundError. The driver reproduced two original failures and two new regression failures, then observed four successes in the ordinary uv environment, 14 in the parallel selection and two in the pinned GND environment. Exclude user paths and do not run startup files in the child. Keep the explicit execution flag.
