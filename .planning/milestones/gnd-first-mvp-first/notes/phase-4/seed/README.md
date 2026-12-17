# Seeded observations on beast-3

These are disposable test results, separate from the independent findings in notes/reviews. The [literal](literal-observation.json) and [duplicate](duplicate-observation.json) consumers both allowed a case expected to be refused. The [changed input](edge-changed_input.json) and [changed model](edge-changed_model.json) observations are from the repaired consumer. It trusted the public GND result. The [original](edge-original.json) kept its allowed result.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k gnd_first_repair_delivered_and_seeded_ledger --basetemp ../seed-observations-4
```

The initial run selected both deliveries and exited 0 with two cases. The test creates isolated Git fixtures. Use a fresh disposable base directory for a replay. The [dvtp ledger](ledger-0.md) and [dvtm ledger](ledger-1.md) cite commits in those fixtures. Their initial open states held, then the fixed states were accepted and a further change was reported as unreviewed. Both retained observations have the same hashes in the two ledgers. This folder keeps one complete set of data files from the first installation. Check the recorded results from the repository root with the pinned runtime.

```sh
for side in dvtp dvtm; do python -I -B plugins/$side/skills/components/scripts/rules_check.py --root .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed check --repair-evidence repair.json --format json || exit 1; done
```

Both checks exited 0 with one binding for each of the five guards. The commands check supplied evidence. Reproducing the two faulty consumers requires the pytest selection above.
