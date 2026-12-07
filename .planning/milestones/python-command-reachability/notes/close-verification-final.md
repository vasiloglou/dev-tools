# Milestone verification after close repairs

Product candidate `a18671ff9e4b575d6b91807e213dbb74c7f81b15` against `2259ecb99216901a1c59ac84271693e300780ce7`. The immutable range check includes the verification packet at `d0ef7175c29e683d7f0adf2bc147c8512de207ae`. Plan SHA-256 `b997a1025d8d84d2ae56b15c4d8baff9e0a64b31c75592c49dabf9acd678005e`.

The full local suite used Python 3.11.15 with GND pinned at `391db8dea8f0fd488d1e07fce7fae34d3579bb52`. Both generated plugins are version `0.1.73`.

| Gate | Exit |
|---|---:|
| `uv run --offline --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 10 --dist load -p no:cacheprovider --basetemp ../pytest-tmp tests -q -rs --tb=short` | 0 |
| `uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_tools.py::test_pre_trial_sync_upgrades_and_runs_a_plain_trial_without_gnd -q --tb=short` | 0 |
| `python3.11 devtools/build_plugins.py --check` | 0 |
| `python3.11 plugins/dvtm/skills/components/scripts/components_index.py --check --strict` | 0 |
| `python3.11 plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict` | 0 |
| `python3.11 skills/commit-checks/scripts/check.py --range 2259ecb99216901a1c59ac84271693e300780ce7..d0ef7175c29e683d7f0adf2bc147c8512de207ae` | 0 |
| `python3.11 skills/coders/scripts/coders_tool.py check --base origin/main` | 0 |
| `python3.11 .planning/milestones/python-command-reachability/notes/replay-command-close.py` | 0 |
| `python3.11 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/python-command-reachability/notes/close-repair-reach-start.json --summary --output .planning/milestones/python-command-reachability/notes/close-repair-reach-accepted.json` | 0 |

Full-suite output, saved at [close-tests-clean.txt](close-tests-clean.txt) with SHA-256 `a31d87fae166719f6895b0528e1120ad68589283cbf70a032cf837c988326b9a`.

    1702 passed, 3 skipped in 386.10s (0:06:26)

Commit range output.

    enforced cumulative: 52 obligations, 0 missing
    cumulative reachability exited 0

## Evidence and acceptance

- [001-plan.md](../001-plan.md) at `3c9b11c`, SHA-256 `c0a619e8aa02c7108d58b490b0357c65bd75a74b2c5ad7f115ef8ba61dc9543c`.
- [002-phase-1.md](../002-phase-1.md) at `d7b1aeb`, SHA-256 `c1629cf77f6314707bcc78daefcb44fd9c052cba9733d813a38099df63c5d19c`.
- [003-phase-2.md](../003-phase-2.md) at `a6d85a0`, SHA-256 `606fdf3c7535add0d38dbfb6166f8b62caf365bc15eaf990956df9fa75c215c1`.
- [004-phase-3.md](../004-phase-3.md) at `b477376`, SHA-256 `5d19dafbb815e048466605ae75a542d3b426f3ae2e6362e7dae5ac66e56b5256`.
- [005-phase-4.md](../005-phase-4.md) at `5d7c68e`, SHA-256 `8dcb94926713010425011413e1322e152f3640353f0c676395249ebba86cecb0`.

Each numbered record's evidence digests were checked at its original addition commit. The plan's draft Phase 1 spec, Phase 1's corpus answer key and the corpus README have later revisions in Git. The plan gate citations and the original phase citations match their historical bytes.

The [replay script](replay-command-close.py) reconstructs all three working directories and writes the JSON receipt. The [shipped-command replay](close-command-replay-final.json) has SHA-256 `d508f2a2c3d04474c1d4563c66a905909fa1b397aade918cff92efd2f45ba7ba`. It pins adopter fixture `d9fb739e9f604f3fa24ecc5085ac678ed795a81e` and scenario SHA-256 `818413ed2fdca2c5c06bb8a0bb3e5a8abc04df74467448f5d27ab24d9ac4bfec`. To reconstruct that fixture commit, copy the corpus project into a fresh Git repository and commit all files as `Console fixture <fixture@example.invalid>` with both Git dates set to `2026-12-07T00:00:00Z` and message `Pin adopter console fixture`.

| Working directory | Command | Expected exit | Actual exit |
|---|---|---:|---:|
| `project` | `$PYTHON $REPO/plugins/dvtm/skills/commit-checks/scripts/reach_evidence.py --observe-console --trusted-base d9fb739e9f604f3fa24ecc5085ac678ed795a81e --revision d9fb739e9f604f3fa24ecc5085ac678ed795a81e --scenario $REPO/.planning/milestones/python-command-reachability/notes/command-corpus/scenarios/mixed.json` | 0 | 0 |
| `project` | `$PYTHON $REPO/plugins/dvtm/skills/components/scripts/components_index.py reach forward --revision d9fb739e9f604f3fa24ecc5085ac678ed795a81e --scenario $REPO/.planning/milestones/python-command-reachability/notes/command-corpus/scenarios/mixed.json --gnd-python $GND_PYTHON` | 0 | 0 |
| `project` | `$PYTHON $REPO/plugins/dvtm/skills/commit-checks/scripts/reach_evidence.py --join-console --observed ../observed.json --analyzed ../analyzed.json` | 0 | 0 |
| `limit` | `$PYTHON $REPO/plugins/dvtm/skills/components/scripts/components_index.py reach forward --entry app:root --explain-limits --gnd-python $GND_PYTHON` | 2 | 2 |
| `fanout` | `$PYTHON $REPO/plugins/dvtm/skills/components/scripts/components_index.py reach forward --console fan --explain-limits --gnd-python $GND_PYTHON` | 2 | 2 |
| `fanout` | `$PYTHON $REPO/plugins/dvtm/skills/components/scripts/components_index.py reach forward --console fan --explain-limits --gnd-python $GND_PYTHON --argv-json ["light"]` | 0 | 0 |

The focused repair controls exited 0 with `271 passed in 90.20s (0:01:30)`. The two close reviews exposed five launcher-side and three additional invocation inputs that previously returned the infrastructure code. The repaired worker rejects malformed decoded inputs with the typed invalid-input code. The checked-in answer key now requires the exact wrapper-local spans, including the conditional guard, and no handler witness for the non-forwarding case.

- Runtime and static exited 0 for the mixed scenario. The join exited 0 and retained `paper.render:run entered / unresolved` and `paper.scan:run unseen / possible`.
- The unrestricted fan-out returned `context_limit`, with 1,000 admitted contexts, and exited 2. Supplying the selected `["light"]` route exited 0 within the same limit. This control uses 1,020 distinct leaf functions on the alternate route and a common selected function after the guard.
- A root with 10,001 unresolved calls returned `output_limit` on `reachable_gap` and exited 2. Output and context limits use different diagnostics.
- The Phase 4 record binds the mismatched-identity, incomplete-engine, exit code and legacy declaration dispatch controls. Its final staged reachability report covers 52 cumulative and seven phase-local obligations.

The first staged checks for the repair candidates identified changed snapshot obligations. The [accepted reachability report](close-repair-reach-accepted.json) binds the final exact product tree. It records 52 cumulative and one repair-local obligation with none missing. The first staged component check exited 1 for an unanswered reread and exited 0 after the entry was updated.

The [earlier full run](close-tests-r2.txt) exited 1 in an unchanged coder-version timeout test. The [isolated test](close-timeout-recheck.txt) exited 0. An [intermediate run](close-tests-interrupted.txt) was interrupted when the second review required another product repair. The [attached-worktree run](close-tests-final.txt) exited 1 after Git denied a hard link while preparing an older-plugin clone. The [isolated historical-plugin scenarios](close-local-clone-recheck.txt) reran that setup. The full run above used a temporary local clone that copied Git objects and checked out the exact product commit. The three filename skips reflect the local file system's UTF-8 requirement.

The [Phase 4 review supplement](phase-4-review-supplement.md) records the convergence counts and the disposition of S1. The [close repair reachability report](close-repair-reach-accepted.json) binds the staged repair tree.

The [question sweep](close-question-sweep-r2.md) records the regular-file revision requirement, the residual for ordinary-name wildcard rebinding, and closure of the named adopter fixture. The hosted matrix belongs to the main-branch close-record trigger.
