# Verification of 266b36a64f948547b44d70929cca7b98b7fbd00a

Run on beast-3 with GND at 391db8dea8f0fd488d1e07fce7fae34d3579bb52 and Python 3.11. The independent application gate executed 189 cases with no skips.

    DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
    ........................................................................ [ 38%]
    ........................................................................ [ 76%]
    .............................................                            [100%]
    189 passed in 301.82s (0:05:01)
    exit 0

    DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtp uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py::test_installed_adoption -q
    .                                                                        [100%]
    1 passed in 49.27s
    exit 0

    DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtm uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py::test_installed_adoption -q
    .                                                                        [100%]
    1 passed in 47.48s
    exit 0

    DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtp uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py::test_installed_extension -q
    .                                                                        [100%]
    1 passed in 65.31s (0:01:05)
    exit 0

    DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtm uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py::test_installed_extension -q
    .                                                                        [100%]
    1 passed in 65.11s (0:01:05)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=e99857a4de62d4f7667b3aa20745fc516808a8e62e62ffa7dabac8c4172ecb23
    exit 0

    reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-adoption/notes/phase-2/reach-start.json --output .planning/milestones/gnd-application-adoption/notes/phase-2/reach-result.json --summary
    enforced cumulative: 7 obligations, 0 missing
    enforced local: 0 obligations, 0 missing
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 3a422eb3 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against 3a422eb3 (3a422eb): 29 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0
