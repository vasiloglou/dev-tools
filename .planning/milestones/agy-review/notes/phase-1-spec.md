# Phase 1 · Verify Antigravity review packets

Approved by delegated ruling (auto=true) on 2026-12-11 after 001-plan. D1, D2 and D3 confirmed.

## 2. Provenance

2026-12-11, [agy-review plan](agy-review-plan.md) §§0–10. Draft baseline fa7dc530. Execute on 80038b8b after the local fast lane on 365052c6. The released helper refused Neon. The installed agy 1.5.29 lists gemini-4-neon-high and warns that disabling slash commands disables the plan flag. Treat file, command and URL restrictions separately from mode selection.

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
- **The plugins are rebuilt, and released under a new version** — process-phase and review-panel change, no agents change. Bump from 0.1.93 with release_plugins.py, verify the generated copies.
- **A wording change says what prompted it** — the old route rejected the requested model and agy uses different arguments and events.
- **Shared skills stay general** — explicit selection, isolation and fresh qualification protect any repository. Keep this project’s choice in .devtools.
- **Both agents read the same file** — retain the shared runner and both generated variants. Check process-phase and review-panel in dvtm and dvtp from both harnesses by inspecting shared references, invocation names and ${CLAUDE_PLUGIN_ROOT}/bin/dvt-python resolution in the generated trees.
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

### Compatibility and tests

In skills/milestone/process-phase/scripts/review_tool.py change MODELS, REVIEWERS, load_settings, main and command. Test with tests/test_review_tool.py::test_agy_selection. Replace only gemini_model in .devtools/review_tool.settings.json with agy_model set to gemini-4-neon-high. Keep the other providers and auto unchanged. An empty model stays unconfigured. Only the exact slug enables dispatch. max_review_effort accepts empty or high, both request high. Reject any other ceiling. Refuse the old selector or old setting on active commands with exit 2 and a migration hint. Read-only status must read old records even with legacy settings. Exercise that separately in test_agy_history.

Replace gemini_profile with agy_profile, add agy_result and adapt packet_cli_review. Test with test_agy_profile and test_agy_stream. Preserve packet_review digest checks and verdict checks. Exercise full watch with a fake in test_agy_packet.

### Launch boundary

Use command to construct argv without credentials or packet. Both panel_cli_recipe profiles light and full use the same suffix and effort. Use this argv, replacing DENY with compact JSON containing permissions.deny equal to read_file(*), write_file(*), command(*), read_url(*), execute_url(*), download_url(*) and mcp(*) as seven strings.

    agy --agent dvt-review --model gemini-4-neon-high --effort high --sandbox --disable-slash-commands --settings DENY --input-format stream-json --output-format stream-json --print-timeout 8m

No plan flag. Retain the existing subprocess timeout. Use a private scratch cwd and TMPDIR. Allow only PATH, HOME and TMPDIR. Use the existing CLI OAuth login. Empty HOME lost the login in a local status probe. Before launching, reject ambient hooks, nonempty MCP configuration, custom agents, plugins and injected instructions under the active agy config roots. Test refusal before invocation with marker files. For agy 1.5.29 inspect ~/.gemini/config (hooks.json, mcp_config.json, agents, plugins, rules, skills and config.json), ~/.gemini/antigravity-cli/settings.json and global ~/.gemini/GEMINI.md. Refuse symlinked or malformed policy sources, custom roots, hooks or populated MCP. Permit empty MCP and only stock plugins.swarm.enabled, userSettings.remoteControlHostname and trustedWorkspaces in the respective JSON documents if present. Keep scratch free of inherited workspace instructions. Exercise marker refusals for each. This policy targets the active CLI, not historical migration files. Write .agents/agents/dvt-review.md under scratch, with mainAgent true, subagent false, commandExecutionPolicy off, no plugins, skills or MCP servers and only finish in tools. Share the profile writer between packet and panel paths. panel_cli_recipe must materialize the same UTF-8 agent file under the supplied private scratch before returning the argv and policy. Use YAML frontmatter with name dvt-review, description "Independent review of one frozen packet" and the fields above (empty lists for mcpServers, skills and plugins). Include a packet-only instruction in the body. Test file presence and content for both profiles. Never grant unattended approvals. The CLI reports its full tool catalog even for a restricted agent in a no-input probe. Treat the documented allowlist and explicit denials as controls, not proof of OS containment. Reject any observed action. See [agent configuration](https://antigravity.google/docs/custom-subagents/) and [permissions](https://antigravity.google/docs/cli-permissions/).

### Stream contract from plan-r1

Send one UTF-8 JSON line with event user and message.content containing PACKET_RULES and the frozen packet. Only stdout is protocol. Keep stderr private. Require exit 0, exact order and one conversation ID X. Redacted shapes below omit metadata.

```json
{"event":"init","conversation_id":"X","init":{"model":"gemini-4-neon-high","permission_mode":"request-review"}}
{"event":"step_update","step_update":{"conversation_id":"X","step_index":0,"state":"DONE","step_type":"user_input"}}
{"event":"step_update","step_update":{"conversation_id":"X","step_index":1,"state":"ACTIVE","step_type":"agent_response","text_delta":"..."}}
{"event":"step_update","step_update":{"conversation_id":"X","step_index":1,"state":"DONE","step_type":"agent_response"}}
{"event":"result","result":{"conversation_id":"X","status":"SUCCESS","num_turns":1,"response":"VERDICT: APPROVE"}}
```

Allow zero or more ACTIVE rows. Permit cwd and tools in init, text_delta in responses and duration_seconds and usage on responses and result. Reject extra actions, duplicate fields, malformed output, blank IDs, mismatched model, non-integer indices or turn count, missing verdict, timeout or extra events. Keep result.response verbatim. Credit identity to init and effort to argv only.

### Panels

Change PANEL_SEATS, PANEL_CLI_DRIVERS, PANEL_ENDPOINTS, RoutePin.validate and panel_cli_recipe. Cover with test_agy_panel. Replace the old seat and driver with agy, use https://antigravity.google as route identity and require the pinned Neon High model. Enforce existing transport, backend and digest constraints, also for explicit replacement drivers. Reject old seats, drivers and endpoints. Other seats retain identity. No qualification transfers.

## 7. Decisions

| ID | Proposal | Cost |
|---|---|---|
| D1 | Require Neon High as reported by agy. No fallback. | A different account may lack this route. |
| D2 | Refuse retired settings with migration instructions. | A project must change its explicit configuration. |
| D3 | Keep panel use subject to new qualification. | Historical tests alone cannot qualify a changed executable. |

## 8. Verification selection

Run from the root with Python 3.11 and pinned GND. Each command below expects exit 0. Repeat each on any change to its inputs. Set S=$HOME/.codex/plugins/cache/dvt/dvtm/0.1.91/skills and P=$S/../bin/dvt-python with DVT_PYTHON from uv python find 3.11. Before implementation run `$P $S/commit-checks/scripts/reach_gate.py begin --target origin/main --state .planning/milestones/agy-review/notes/phase-1/reach-start.json`.

| Obligation | Selection | Inputs and reason |
|---|---|---|
| CLI selection, packet, verdict and panel regressions | run `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py tests/test_coders.py -q` | Review runner, packet and settings, both CLI recipes, status, provider fakes, attribution, Python and pytest defaults. Include a clean case and one refusal per §6 branch. Capture pre-fix failures. |
| Distribution | run `uv run --no-project --python 3.11 python devtools/build_plugins.py --check` | Rebuild with `uv run --no-project --python 3.11 python devtools/release_plugins.py bump` after changing shared files. Both generated copies and version must agree. |
| Catalog and search | run `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` and `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged` | Refresh the catalog and generated index. Recheck each staged candidate and parent. |
| Reachability | run `$P $S/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/agy-review/notes/phase-1/reach-start.json` | Retain begin state, ref, comparison and required evidence on any changed function or removal. No Python safety settings on baseline. |
| Stream | run `uv run --no-project --python 3.11 python -c 'import runpy,sys,pathlib,hashlib; f=runpy.run_path("skills/milestone/process-phase/scripts/review_tool.py"); r=dict(model="gemini-4-neon-high"); assert hashlib.sha256(f["agy_result"](r,pathlib.Path(sys.argv[1]).read_text()).encode()).hexdigest()==sys.argv[2] and r["observed_model"]==r["model"]' "$STREAM" "$REVIEW_SHA"` | Run on each of the private plan-r1 and plan-r2 CLI streams and review_sha256 from each run.json. The second used the exact custom agent and argv. No new live call. |
| Branch | run `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main`, `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD` and inspect `uv run --no-project --python 3.11 python devtools/release_plugins.py status` | Include fast lane, generated copies and local version. Distinguish a pending release from publication. |
| Full suite | cadence, `uv run --no-project --python 3.11 --with pytest python -m pytest tests -q` in close CI on main | No broad or live qualification run in this phase. |

## 9. Out of scope

Coder-pool work, rewriting history, changing other reviewer choices, paid qualification campaigns, activating a panel or publishing a release.

## 10. Size

Estimate 90–150 lines of changed source and 100–180 lines of tests. Measure before recording.

## 11. Approval instrument

Use the prose and named event controls. The input is a third-party CLI protocol with the repository's existing verdict contract. Test its actual stream separately from fakes. Record the approved digest and specific rulings before measured implementation. Require private arm, live and completed driver checks, independent diff review, refactoring review and a numbered record before close.
