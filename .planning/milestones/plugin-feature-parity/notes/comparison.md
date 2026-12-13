# What each dvt plugin delivers

Measured 2026-12-12. The most consequential difference is what an installation can run. Both current packages list 14 skills. Four of the eight supported-client setup previews reject the selected workflow before opening a phase. Adding the missing files alone would leave this refusal intact.

## Inventory

The release is `plugins-v0.1.96` (9d289256ecb8a70d2b7c803e5620b8b85a0b9c5e). The implementation baseline is `origin/main` at 34a215028cf9b008d1c143000f123f1d19031f8d, 62 commits later. Its 0.1.111 is a tree version. The installed 0.1.91 used to start planning is neither comparison endpoint.

| Git tree | Skills P / M | Common names | Files P / M | P only | M only | Same path and Git mode/blob | Banner only | Other differing pairs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.1.96 | 12 / 13 | 11 | 104 / 63 | 46 | 5 | 46 | 10 | 2 |
| 0.1.111 | 14 / 14 | 12 | 111 / 68 | 49 | 6 | 49 | 11 | 2 |

P means `dvtp`, M means `dvtm`. To reproduce, enumerate `git ls-tree -r REF:plugins/dvtp` and its dvtm equivalent. Compare relative paths, modes and blobs, then compare remaining common files after replacing only the generated “Installed from” plugin identifier. The other two pairs in each snapshot are the manifest and `skills/process-phase/SKILL.md`. Use `git diff REF:plugins/dvtp REF:plugins/dvtm` for line evidence. The counts exclude the repository-level marketplace. Generated consistency on the main snapshot was checked with `python3.13 devtools/build_plugins.py --check`, which exited 0.

### Entire main-only path difference between packages

Paths below are relative to each plugin. The release has the same split except the items marked “added on main”.

| Side | Count | Paths |
|---|---:|---|
| P | 5 | `agents/phase-{researcher,test-writer,implementer,verifier,code-reviewer}.md` |
| P | 3 | `skills/phase-tests/SKILL.md` and references `checklist.md`, `examples.md` |
| P | 3 | `skills/route-roadmap-phase/{SKILL.md,agents/openai.yaml}` and `skills/process-phase/agents/openai.yaml` (added on main) |
| P | 5 | Under `skills/process-phase/`, `pytest/phase_selection.py` and `scripts/{phase_tool.py,coder_pool.py,codex_gate.py,gates.json}` |
| P | 10 | Phase references for artifact formats, orient, discuss, specify, plan, implement, verify, close, gates and trials |
| P | 23 | Phase templates for brief, context, deferred work, discussion log, plan, proof, research, summary, tests, UAT, verification and continuation, plus 11 planning files under `templates/planning/` |
| M | 2 | `skills/{start-milestone,process-milestone}/SKILL.md` |
| M | 4 | Phase references for architect overrides, spec note contract, verification selection and routing planning root (last added on main) |

### Identical delivery still needs an integration test

The original ten shared skills and their required checks are below. Main adds `workflow-routing` to both. `process-phase` is a separate collision. Under that path both already ship the same review helper and six references for delegation, records, review, convergence, tool usage and standing rules. The two launchers, phase-tool digest files and common scripts match. A digest cannot execute the missing tool.

| Shared skill | What to preserve in both | Risk and verification owner |
|---|---|---|
| coders | Attribution, maintenance, usage, isolated comparisons | Trials refer to a roadmap phase and capture to a milestone. Exercise both from either mode in phases 6–7. |
| commit-checks | Install, checks, Python contracts, reachability, upgrades | `scripts/reach_adopt.py` selects by source layout and `reach_upgrade.py` examines enabled plugin names. Check the actual selected workflow in phases 3 and 8. |
| components | Index, search receipts, rules, ontology and reach | Phase checks call `phase_tool.py`. Check their availability and local settings in phases 4–5. |
| dev-handoff | Branch state and ignored-file inventory | Preserve the selected workflow and paused unit in phase 8. |
| dev-takeover | Verified continuation | Resume with the other plugin alone and refuse stale evidence in phase 8. |
| disk-cleanup | Scan and controlled removal | Exercise scan and refusal on disposable targets in phase 9. No removal on owner data. |
| gnd-application | Guidance for applying GND | Resolve installed instructions and referenced resources without sibling or checkout in phase 9. |
| handle-issue | Reproduction and routing of fixes or planning changes | The policy selects a roadmap amendment or a milestone carryover. Exercise both without posting in phase 7. |
| review-pr | Shared independent review engine | Generate local briefs in both and resolve settings in phase 7. No PR publication. |
| review-panel | Panel preparation and policy | Check required versus advisory behavior offline in phase 7. A fixture is never a real panel ruling. |
| workflow-routing | Preview, apply, doctor, inspect and native hooks | Same code binds names to workflows today. Exercise both names, both workflows and both harnesses in phase 3. |

## Reproduced routing failure

On a clean main checkout without existing workflow routing, run this read-only command once per cell, substituting P with the plugin name, W with the workflow and H with the harness. The launcher used here was Python 3.13.

```sh
python3.13 "plugins/$P/skills/workflow-routing/scripts/setup.py" preview --project . \
  --workflow "$W" "--$H" plugin "--$H-plugin-root" "$PWD/plugins/$P"
```

| Plugin | Requested workflow | Codex exit | Claude Code exit |
|---|---|---:|---:|
| dvtp | phase | 0 | 0 |
| dvtp | milestone | 1 | 1 |
| dvtm | phase | 1 | 1 |
| dvtm | milestone | 0 | 0 |

The four refusals reported “incompatible or obsolete plugin”. See `skills/workflow-routing/scripts/setup.py` at `NAMESPACES`, `plugin_install`, `route_files`, `render_guidance` and `inspect_route`. Inspection also prints a fixed dvtp continuation. The preview tests exercise configuration generation only. They measure neither native prompt activation nor live model adherence. The release predates this shared setup skill.

## Behavior behind the names

The following source readings apply to main. The two phase protocols are in `skills/{phase,milestone}/process-phase/`. Unless marked as measured above, these observations concern code and instructions. The milestone must demonstrate runtime equivalence.

| Capability | Roadmap today | Milestone today | Required convergence |
|---|---|---|---|
| Planning and start | `phase_tool.py setup`, ROADMAP, STATE, requirements, migration, discussion and templates | `start-milestone` sections 0–10, obligations, dependencies, draft spec, plan review and ruling | Both entry paths, local templates, scoped decisions and unambiguous resume (2–4) |
| Invocation | Explicit execution, read-only roadmap intake, Codex implicit invocation disabled | Natural request intake, existing spec gate and coordinated phase execution | Preserve both invocation policies without letting intake write (2–3) |
| Progress | Script owns transitions, branch registration, checks, pause and resume | Coordinator reads plan, numbered evidence, approvals and pending phase | Checked start, advance, completion and recovery against the native source of truth (4) |
| Acceptance | Red acceptance tests, traced locks, controlled re-lock and pytest selection | Criteria, expected exits and verification ledger in approved spec | Offer locking, selection and stale-proof refusal against either identity (5) |
| Parallel work | Five helpers, pools, scoped rounds, waves, gap plans, adoption, deduplication, rehearsals | Delegated readers and cross-tool review, no bundled pool or wave engine | Same roles, limits, recovery and approval checks for both (6) |
| Verification | Project gates, goldens, requirement, migration and evidence checks. Default PG1 final regression | Impact selection, inheritance and cadence, known failures, owner-selected extra gates | Both strategies with named precedence, scope controls and explicit evidence (5, 7) |
| Safety and cost | Reach checks integrated in phase transitions. Shared capture and Python scripts available | Reach begin/end, explicit Python safety and required private token entry/completion | Test actual invocation and refusal, including missing measurements, in both (4, 7) |
| Review and close | Optional code review by default, summaries and roadmap state | Required diff and refactoring reviews, findings ledger, numbered records, close review and question sweep | Both can require the complete review and record sequence. Existing mandatory gates remain mandatory (7). |
| Upgrades | Existing shortcuts, agents and paths expect dvtp | Milestone settings and upgrade tools can infer dvtm | Switch package without changing mode, identity, permissions or planning history (8) |

Primary anchors are `devtools/build_plugins.py` (PLUGINS, shipped, build_plugin), `skills/phase/phase-tests/SKILL.md`, the phase scripts and references inventoried above, `skills/milestone/process-milestone/SKILL.md`, `skills/coders/SKILL.md` and `tests/test_plugins.py`. Tests currently cover generated freshness, selected installed paths and each workflow's own sync example. They do not establish the full cross-product. Both existing names remain useful as defaults. Each should carry the union and be usable alone.
