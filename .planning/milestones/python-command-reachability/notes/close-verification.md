# Milestone verification

Candidate `5d7c68e5169528f18dd4c5f2db1aee260e390e96` against `2259ecb99216901a1c59ac84271693e300780ce7`. Plan SHA-256 `b997a1025d8d84d2ae56b15c4d8baff9e0a64b31c75592c49dabf9acd678005e`.

The full local suite used Python 3.11.15 with GND pinned at `391db8dea8f0fd488d1e07fce7fae34d3579bb52`. Both generated plugins are version `0.1.71`.

| Gate | Exit |
|---|---:|
| `uv run --offline --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 12 --dist load -p no:cacheprovider tests -q -rs --tb=short` | 0 |
| `python3.11 devtools/build_plugins.py --check` | 0 |
| `python3.11 plugins/dvtm/skills/components/scripts/components_index.py --check --strict` | 0 |
| `python3.11 plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict` | 0 |
| `python3.11 skills/commit-checks/scripts/check.py --range 2259ecb99216901a1c59ac84271693e300780ce7..5d7c68e5169528f18dd4c5f2db1aee260e390e96` | 0 |
| `python3.11 skills/coders/scripts/coders_tool.py check --base origin/main` | 0 |
| `Pinned adopter and budget control commands in close-command-replay.json` | 0 |

Full-suite output, saved at [close-tests.txt](close-tests.txt) with SHA-256 `6eb754a264647f98b7f006c1343e8e8eadb623682dc6af172c622a3f0ab6f517`.

    1688 passed, 3 skipped in 332.86s (0:05:32)

Commit range output.

    enforced cumulative: 52 obligations, 0 missing
    cumulative reachability exited 0

## Evidence and acceptance

- [001-plan.md](../001-plan.md) at `3c9b11c`, SHA-256 `c0a619e8aa02c7108d58b490b0357c65bd75a74b2c5ad7f115ef8ba61dc9543c`.
- [002-phase-1.md](../002-phase-1.md) at `d7b1aeb`, SHA-256 `c1629cf77f6314707bcc78daefcb44fd9c052cba9733d813a38099df63c5d19c`.
- [003-phase-2.md](../003-phase-2.md) at `a6d85a0`, SHA-256 `606fdf3c7535add0d38dbfb6166f8b62caf365bc15eaf990956df9fa75c215c1`.
- [004-phase-3.md](../004-phase-3.md) at `b477376`, SHA-256 `5d19dafbb815e048466605ae75a542d3b426f3ae2e6362e7dae5ac66e56b5256`.
- [005-phase-4.md](../005-phase-4.md) at `5d7c68e`, SHA-256 `8dcb94926713010425011413e1322e152f3640353f0c676395249ebba86cecb0`.

Each numbered record's evidence digests were checked at its original addition commit. The plan's draft Phase 1 spec and Phase 1's corpus answer key have later revisions in Git. The plan gate citations and the original phase citations match their historical bytes.

The [shipped-command replay](close-command-replay.json) has SHA-256 `01b0d2c3a8250a83b092ed26114fc1832f9b3a42f8eb1ee35166e195f3cb74b8`. It pins adopter fixture `42fd9f9a160bb695c119f85401d3e7f1d08e1c28` and scenario SHA-256 `818413ed2fdca2c5c06bb8a0bb3e5a8abc04df74467448f5d27ab24d9ac4bfec`. To reconstruct that fixture commit, copy the corpus project into a fresh Git repository and commit all files as `Console fixture <fixture@example.invalid>` with both Git dates set to `2026-12-07T00:00:00Z` and message `Pin adopter console fixture`.

- Runtime and static exited 0 for the mixed scenario. The join exited 0 and retained `paper.render:run entered / unresolved` and `paper.scan:run unseen / possible`.
- The unrestricted fan-out returned `context_limit`, with 1,000 admitted contexts, and exited 2. Supplying the selected `["light"]` route exited 0 within the same limit. This control uses 1,020 distinct leaf functions on the alternate route and a common selected function after the guard.
- A root with 10,001 unresolved calls returned `output_limit` on `reachable_gap` and exited 2. Output and context limits use different diagnostics.
- The Phase 4 record binds the mismatched-identity, incomplete-engine, exit code and legacy declaration dispatch controls. Its final staged reachability report covers 52 cumulative and seven phase-local obligations.

The [question sweep](close-question-sweep.md) records the regular-file revision requirement, the residual for ordinary-name wildcard rebinding, and closure of the named adopter fixture. The hosted matrix belongs to the main-branch close-record trigger.
