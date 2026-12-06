# Local close evidence

Run from the repository root with Python 3.12 and the GND 0.7.1 environment used for the release. One reviewer is one reviewer. Claude's scenario walkthrough assesses the installed text. It does not measure live assistant compliance on every host.

| Gate | Observed result |
|---|---|
| `python3 devtools/build_plugins.py --check` | exited 0 |
| `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict` | exited 0 |
| `uv run --offline --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_coders.py -q` | exited 0, 129 passed |
| `python3 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/auto-workflow-gates/notes/phase-1-start.json --summary` | exited 0, zero obligations in both comparisons |
| `python3 skills/commit-checks/scripts/check.py --staged` | exited 0 |
| `python3 skills/commit-checks/scripts/check.py --range 2ea1e2f..HEAD` | exited 0 on the product branch |
| `python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base 2ea1e2f` | exited 0, three counted commits, zero refused |
| `python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require` | exited 0 |
| `python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --search --require` | exited 0 |
| `python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --trials --require` | exited 0 |
| `python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --branches --require` | exited 0 |
| `uv run --offline --no-project --with pytest python -m pytest tests -q -rs` | exited 0 in a clean macOS clone of product tree 6c8b1eb98ba1cbe001fbdb4f6bcd082aa41608d1; 1232 passed, 3 filesystem-specific skips in 810.96s |
