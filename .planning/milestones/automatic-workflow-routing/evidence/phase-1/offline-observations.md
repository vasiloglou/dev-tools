# Phase 1 offline verification

- Before any product change, the corpus at 841a71e reported 64 failed and 1 passed.
- Under Python 3.12 with pinned GND 0.7.1 on PATH, the combined focused gate exited 0 and reported 272 passed in 259.16 seconds. It ran tests/test_workflow_routing_setup.py, tests/test_sync.py, tests/test_plugins.py and tests/test_phase_branches.py. The first combined run lacked GND on PATH and had two sync-hook failures.
- Plugin build check, strict component index check, changed component check against 841a71ea, and git diff --check exited 0.
