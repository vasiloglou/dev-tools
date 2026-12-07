# Close review repairs

Product candidate `7da0a40e00e6e01141f0a5ce2a6fdae4ee98a66f`. The first close packet remains at its original paths and hashes. This packet addresses the findings returned over `5d7c68e`.

- The corpus key names exact required spans for applying, invoking and forwarding a decorated function. The guarded case requires the guard span from the wrapper's body.
- The adopter fixture runs both outcomes of the conditional wrapper. Its key also records the selected handlers, import-only target, and observed but unresolved handler. Tests use these entries through the pinned public interfaces.
- The portable replay script reconstructs the Git fixture, the two budget controls and the temporary inputs for the join. The report records the working directories and individual exits.
- Five query-invocation controls reproduced the misclassified `infrastructure` code. They now expect `invalid_input`. The missing executable case still expects `infrastructure`.
- The [Phase 4 supplement](phase-4-review-supplement.md) records the omitted counts and style disposition without changing either earlier ledger.

The focused selector exited 0.

    18 passed, 209 deselected in 6.23s

The exact repair tree's reachability gate exited 0.

    enforced cumulative: 52 obligations, 0 missing
    enforced local: 0 obligations, 0 missing

## Measured replay

The script is [replay-command-close.py](replay-command-close.py). The complete [replay receipt](close-command-replay-r2.json) binds fixture `d9fb739e9f604f3fa24ecc5085ac678ed795a81e` and records the expected and measured exit bands. Working directories are relative to the generated scratch directory. `$REPO` is this repository and the Python variables refer to the driver and engine interpreters used by the script.

| Working directory | Command | Expected exit | Measured exit |
|---|---|---:|---:|
| `project` | `$PYTHON $REPO/plugins/dvtm/skills/commit-checks/scripts/reach_evidence.py --observe-console --trusted-base d9fb739e9f604f3fa24ecc5085ac678ed795a81e --revision d9fb739e9f604f3fa24ecc5085ac678ed795a81e --scenario $REPO/.planning/milestones/python-command-reachability/notes/command-corpus/scenarios/mixed.json` | 0 | 0 |
| `project` | `$PYTHON $REPO/plugins/dvtm/skills/components/scripts/components_index.py reach forward --revision d9fb739e9f604f3fa24ecc5085ac678ed795a81e --scenario $REPO/.planning/milestones/python-command-reachability/notes/command-corpus/scenarios/mixed.json --gnd-python $GND_PYTHON` | 0 | 0 |
| `project` | `$PYTHON $REPO/plugins/dvtm/skills/commit-checks/scripts/reach_evidence.py --join-console --observed ../observed.json --analyzed ../analyzed.json` | 0 | 0 |
| `limit` | `$PYTHON $REPO/plugins/dvtm/skills/components/scripts/components_index.py reach forward --entry app:root --explain-limits --gnd-python $GND_PYTHON` | 2 | 2 |
| `fanout` | `$PYTHON $REPO/plugins/dvtm/skills/components/scripts/components_index.py reach forward --console fan --explain-limits --gnd-python $GND_PYTHON` | 2 | 2 |
| `fanout` | `$PYTHON $REPO/plugins/dvtm/skills/components/scripts/components_index.py reach forward --console fan --explain-limits --gnd-python $GND_PYTHON --argv-json ["light"]` | 0 | 0 |
