# Phase 1 · First focused run

The owner selected a measured controller at `d40bc642`. The single no-edit qualification completed in 4.26 seconds with one observation. The first coding turn completed in 488.11 seconds with verified entry, one file edit, measured stop and 26 observations. The installed controller confirmed Codex CLI 0.177.4 and gpt-6.2-astra. The private usage journal and transcripts remain outside Git.

The test harness in `60fea9d9991423a3bf96fc230b039cb41b04600b` has Git blob `185bea7809ce14e5605e78ee9df807193ddd571e`. These observations used that blob on the `d40bc642` checkout on beast-3 with Python 3.11.18, pytest 9.2.0 and GND 0.7.4. No production preview file existed.

## First result

Within the first ten minutes of the initial implementation turn, the checkpoint command exited 1. Both stories constructed their Git histories and reached the assertion that the public entry must exist.

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py::test_early_duckdb_preview -q
~~~

Selected output

~~~text
E       AssertionError: missing production preview entry: skills/milestone/process-roadmap/scripts/roadmap.py
2 failed in 2.50s
~~~

## Remaining cases

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py --tb=short -q
uv run --no-project --python 3.11 --with pytest python -m pytest 'tests/test_process_roadmap.py::test_histories[orphaned-record]' --tb=short -q
~~~

Both commands exited 1. The first reported 79 failures in 114.63 seconds. Of those, 78 reached the missing entry. Git exited 128 creating a temporary file during setup for the orphaned record case. Its isolated retry reached the same missing entry in 6.80 seconds. The smallest repair is to implement the public reader and compare its actual output to both frozen tables. Neither table has been demonstrated yet.

## Driver availability

The global CLI changed to 0.178.0 after qualification. Its version appeared in the automatic trailer, which was corrected to the measured driver's 0.177.4 before any further commits. The tree was unchanged and the attribution check exited 0. The next preflight refused the changed executable before reserving a launch. At that point the private ledger still held only the qualification and first coding turn.
