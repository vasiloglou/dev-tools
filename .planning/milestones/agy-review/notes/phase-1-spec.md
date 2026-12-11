# Phase 1 · Verify Antigravity review packets

Awaiting plan review, plan gate and phase ruling. No code for this phase yet.

## 2. Provenance

2026-12-11, [agy-review plan](agy-review-plan.md) §§0–10. Baseline fa7dc530. The released helper refused Neon. The installed agy 1.5.29 lists gemini-4-neon-high and warns that disabling slash commands disables the plan flag. Treat file, command and URL restrictions separately from mode selection.

## 3. Obligations

| Source | Requirement | Discharge |
|---|---|---|
| §§0, 1 and 2 | Preserve packet isolation, user choice, history and independent evidence | §§4, 6 and 8 |
| §§3–5 | One shared route for both plugin variants, CLI recipes, model and project settings, examples and release | §§4, 6 and 8 |
| §§6, 7 and review-panel close | Reject tool use and identity drift, preserve other seats, never inherit qualification | §§6, 8 and 9 |
| §§8 and 9 | Measured driver, independent diff review, refactoring, exit 0 on all selected controls | §§8 and 11 |
| §10 | Rule on compatibility, model and budget | §7 |

## 4. Standing rules

- **A script change comes with a test** — exercise settings, command, packet handling and panel recipes in tests/test_review_tool.py.
- **The plugins are rebuilt, and released under a new version** — bump with release_plugins.py after the fast lane, verify the generated copies.
- **A wording change says what prompted it** — the old route rejected the requested model and agy uses different arguments and events.
- **Shared skills stay general** — expose an explicit tool, keep repository defaults in .devtools.
- **Both agents read the same file** — retain the shared runner and both generated variants. Verify launcher paths from the project root.
- **Captures on the site are real output** — no new simulated output. Keep the real pool capture.
- **The page that describes it is updated too** — docs/phase.html, review-tool.md and review-panel/SKILL.md ship together.

## 5. Goal

The selected tests exit 0 only if a single valid, bound Neon review is usable and malformed or out-of-scope evidence remains unusable.

## 6. Design

| Capability | Search and evidence | Decision |
|---|---|---|
| Select and run a CLI reviewer | review packet (518e5010f39342eba0e6d29292ef894b), cli reviewer (df0de1bd63ea4d78a3351efed8c8f06d) | Adapt review.rounds in skills/milestone/process-phase/scripts/review_tool.py. Preserve the phase symlink, bound_packet, packet_review, watch and status contracts. |
| Pin panel routes | same queries and RoutePin.validate, panel_cli_recipe | Adapt in place. Existing qualification cannot transfer to new pins. |

The index covers 30 of 30 modules, with no external catalog. Six descriptions predate changes. The review runner is current. The fast lane rereads the touched pool and attribution entries.

Use `{"agy_model":"gemini-4-neon-high","max_review_effort":"high"}` and `--reviewer agy`. Reject stale `gemini_model` with a migration hint. Never auto-select agy or inherit an old model. Preserve other providers. Keep earlier round metadata readable. Adapt `command(name: str, settings: dict) -> tuple[list[str], str]` and `packet_cli_review(run: dict, packet: str) -> str`. Replace the old CLI profile with isolated working directory, minimal environment, CLI authentication and invocation-local deny rules for read_file, write_file, command, read_url, execute_url, download_url and mcp. Disable ambient hooks and tool providers. Do not forward provider secrets, use shell interpolation or include packet contents in argv.

Submit exactly one stream-json user message on stdin. Require one init with a nonempty conversation ID and exact model, one user input, only response updates and one terminal successful result for that conversation and turn. Reject unknown actions, malformed output, second sessions, mismatched IDs, missing verdict, substitutions, nonzero exit and timeout. Extract `result.response` without rewriting. Declare init as the source of model evidence. Example shapes (IDs redacted) follow.

```json
{"event":"init","conversation_id":"X","init":{"model":"gemini-4-neon-high"}}
{"event":"result","result":{"conversation_id":"X","status":"SUCCESS","num_turns":1,"response":"VERDICT: APPROVE"}}
```

Adapt `panel_cli_recipe(pin: RoutePin, profile: str, scratch: Path) -> tuple[list[str], dict]` to use agy with pinned effort and deny settings. Update the explicit driver and seat registry, preserving unrelated seat identities. Reject old CLI pins. Do not claim a live panel run.

## 7. Decisions

| ID | Proposal | Cost |
|---|---|---|
| D1 | Require Neon High as reported by agy. No fallback. | A different account may lack this route. |
| D2 | Refuse retired settings with migration instructions. | A project must change its explicit configuration. |
| D3 | Keep panel use subject to new qualification. | Historical tests alone cannot qualify a changed executable. |

## 8. Verification selection

Run from the root with Python 3.11 and pinned GND. Each command below expects exit 0. Repeat each on any change to its inputs. Use the released launcher P and skills folder S for reachability.

| Obligation | Selection | Inputs and reason |
|---|---|---|
| CLI selection, packet, verdict and panel regressions | run `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py tests/test_coders.py -q` | Review runner, packet and settings, both CLI recipes, status, provider fakes, attribution, Python and pytest defaults. Include a clean case and one refusal per §6 branch. Capture pre-fix failures. |
| Distribution | run `uv run --no-project --python 3.11 python devtools/build_plugins.py --check` | Rebuild with `uv run --no-project --python 3.11 python devtools/release_plugins.py bump` after changing shared files. Both generated copies and version must agree. |
| Catalog and search | run `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` and `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged` | Refresh the catalog and generated index. Recheck each staged candidate and parent. |
| Reachability | run `$P $S/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/agy-review/notes/phase-1/reach-start.json` | Retain begin state, ref, comparison and required evidence on any changed function or removal. No Python safety settings on baseline. |
| Full suite | cadence, close CI on main | No broad or live qualification run in this phase. |

## 9. Out of scope

Coder-pool work, rewriting history, changing other reviewer choices, paid qualification campaigns, activating a panel or publishing a release.

## 10. Size

Estimate 90–150 lines of changed source and 100–180 lines of tests. Measure before recording.

## 11. Approval instrument

Use the prose and named event controls. The input is a third-party CLI protocol with the repository's existing verdict contract. Test its actual stream separately from fakes. Record the approved digest and specific rulings before measured implementation. Require private arm, live and completed driver checks, independent diff review, refactoring review and a numbered record before close.
