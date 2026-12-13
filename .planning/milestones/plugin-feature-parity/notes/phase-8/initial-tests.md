# Phase 8 pre-change controls

A disposable Git clone at 6294f73b without a remote received only the proposed test files. The following selection exited 1 before accepting the implementation.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k 'test_parity_upgrade' --tb=short
```

Of the 16 primary upgrade cases, 12 worked on the old code. All four cross-provider transitions from the original saved route failed with an unrecognized --replace-provider argument. The rest of the selection covers mixed clients, denial and interruption. Before the interface exists these failures demonstrate the missing entry only. The hashes identify the intermediate tests in this local observation.

```text
35 failed, 14 passed, 308 deselected in 30.79s
e67a655df6756f1d2fb61dae5514b840d91414db28ba17a10ca3688196e9c66b  tests/test_workflow_routing_setup.py
```

The measured driver also saw two pre-change reach and hand-off selection failures among eight cases and two failures for delivery changes during validation. A sync test caught a concurrent edit of the guidance during development. The final focused run on settled inputs reported 63 upgrade cases, 68 routing and 30 consumer cases, all successful. Use the selected module runs in the record for the committed tree.

## Supported releases

The larger commit and reach selection exited 1 with five failures among 89 cases. Unmodified dvt-milestone 0.1.53 and dvtm 0.1.54, 0.1.58, 0.1.60 and 0.1.66 bundles had an earlier verification-selection.md. The measured digest amendment reproduced five refusals among ten supported releases and added the exact published hashes for the document and historical catalogs. The 53-case reach module then exited 0, including a one-byte modification refusal.

A concurrent Git index lock interrupted the initial staged reach check. No lock was removed. The staged checks were repeated on the settled delivery.

## Review controls

A fresh clone at 3ace0a69 with just the two proposed test files reproduced the legacy name failure, missing automatic same-provider upgrades and missing guidance for edited inputs. The four cases covering restoration already succeeded with the documented forward-only protocol. Preserve that restriction.

```sh
uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_reach_upgrade.py tests/test_workflow_routing_setup.py -k 'test_parity_upgrade_reach or test_parity_upgrade_restore_interrupted_delivery' --tb=short
```

```text
12 failed, 8 passed in 12.57s
ead9975309c3c2eb961f18a4c84f4c2a6dda6ef405b171ac14fefb549da2f3fa  tests/test_reach_upgrade.py
cbe2012975105d3baa443b476abf4cfdfb3ffb09a7b14df10bd9cd63d995c4bd  tests/test_workflow_routing_setup.py
```
