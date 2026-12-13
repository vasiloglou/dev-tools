# Phase 4 · Check progress in either structure

## 1. Status

Delegated approval (auto=true), 2026-12-13. The separate [ruling](phase-4-ruling.md) binds the scope and exact bytes.

## 2. Provenance

[Approved plan](plugin-feature-parity-plan.md) at SHA-256 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a. [Prior phase](../004-phase-3.md) at f2e18edee88ddade8e13afcff094ddb68340b927b969cf3f6acadc0d83c70b96. Base 9eae0ed71815666cc7a78eba6b784d25421b4e1d. The first plan review predates the approved revisions. No independent opinion on this spec is implied. Admission for phase-04 exited 0 with ID 4dbda0ce3c3cc09f554c97644869dff69e54593463e113772331887b345ea306. Readiness and reach begin exited 0. Preserve both starting artifacts under phase-4/. Use the released workflow for coordination.

## 3. Obligations

| Source | Discharge |
|---|---|
| Plan §4 | Adapt the existing state checks to native roadmap and milestone inputs. Cover setup, obligations, plan and spec gates, requirements, migration, branching, pause, resume and completion. |
| Criteria | 4A Exercise both planning journeys including start-milestone and process-milestone via dvtp. 4B Same-number phases in separate milestones remain independent. 4C Missing, stale or cross-unit evidence cannot advance or overwrite history. |
| §9 quoted below | Each clause is selected in §8 on the proposed tree. |
| §§0–3 and prior record | Phase 3 recorded isolated routing and callback ownership. No state execution follows from setup. Plan §1 assigns the phase_tool checks, coordinator readiness and held-by-checks O55.3 here. Keep local branch observation and the existing commit and override controls. The earlier catalog migration must survive. |
| §§5–6 | Inspect phase_tool Planning, find_root, status, branch, setup, init, advance and complete, ontology admission, workflow routing and guard recognition, both process-phase protocols, start-milestone and process-milestone, build and inventory, tests, docs/phase.html and docs/milestone.html. Preserve customization of planning_dir. |
| §§7–8 and 10 | Maintain authority and local scope. Apply the decisions in §7 below. |

> | 4 | T test_tools.py test_phase_branches.py test_ontology_admission.py. Start, pause, resume and finish both structures. Wrong-unit control leaves all approved bytes unchanged. | State, coordinator and branch checks |

## 4. Standing design rules

- **Every feature ships twice from one source.** Use the common authored inputs identified below and verify each installation alone. Compare both refusal and success paths.
- **Preserve both contracts.** Respect saved workflow, project settings, explicit invocation and existing roots. A namespace alone never converts an existing project.
- **Verify an installation in isolation.** Exercise Codex and Claude Code delivery metadata in disposable projects with no sibling plugin. Keep setup and run evidence separate.
- **Preserve authority.** No automatic grant, capture opt-in, trial, payment or publication from a newly delivered file. Preserve owner and delegated rulings.
- **A script change comes with a test.** Exercise the named functions through the public checks in §8. Require a pre-fix failure for repairs.
- **The plugins are rebuilt, and released under a new version.** Use release_plugins.py bump for a delivered change. Commit the version, generated output and updated component index. No tag or publication.
- **A wording change says what prompted it.** Tie amended guidance to the observed installation or workflow gap in comparison.md.
- **Shared skills stay general.** Leave repository-only contribution and review requirements in the project files.
- **Both agents read the same file.** Preserve shared skill bodies, launchers and settings for both clients. Test any named invocation-policy difference.
- **Captures on the site are real output.** Retain observed transcripts or regenerate from actual commands. No synthetic captures.
- **The page that describes it is updated too.** Update affected pages with their behavior. The initial search of authored code, agents, examples, tests and docs found 124 files with namespace, workflow, launcher or template references. Repeat the search on the final tree and check the relevant sites in §3.

## 5. Goal

Exercise the native roadmap and milestone journeys from either isolated package. Provide a common phase_tool entry for checking a named milestone unit without synthesizing a roadmap or relying on the plugin name. A plan, phase, branch and approval identify one unit. Its evidence cannot authorize another.

## 6. Design

| Source | Receipts | Decision |
|---|---|---|
| skills/phase/process-phase/scripts/phase_tool.py and skills/phase/process-phase/scripts/milestone_state.py | 45f76376cea04850acd390ecd8d027c8 and 11d6d875f66941b79020bc0742636d9e | Adapt. Keep roadmap processing unchanged. Provide a native milestone adapter beside phase_tool and use its existing planning settings and envelope. dd20f6608fa8456f8b1296f12b5b8246 |
| skills/phase/process-phase/scripts/milestone_state.py | 9ae077ab80ba4345a728430cdab68cd0 and 65d07a6ceb464889919afbcac1ff3288 | Adapt. Reuse approved plan and spec digests, local branch checks and the existing ontology admission procedure for milestone units. a3540ce63175436485d2f5de014a41a2 |
| skills/milestone/start-milestone/SKILL.md and skills/milestone/process-milestone/SKILL.md and skills/milestone/process-phase/SKILL.md | 8f61e1a2365f46ce8f0013be1b4bb6fd and b86f8d6aeeda468da0bb3b10f10d4323 | Reuse. Preserve the milestone coordinator, explicit approval gates and numbered records as the source of progress. Document how the new check consumes these sources. e3c844d27bf24e628910320b1fe6c2b1 |

Preserve the existing roadmap CLI and JSON envelope. Extend phase_tool.py with an explicit milestone subcommand and a sibling milestone_state.py adapter if useful, exported in both packages and registered in the independent inventory. Keep the legacy path usable. Document the actual invocation from both clients. Keep synchronized roadmap-only projects working without the new helper. Reject a conflicting saved workflow, unsafe paths, invalid phase identities, unknown settings and missing supporting files. Use existing root and gate readers where safe.

Support setup or registration, status, validation of obligations and requirements, branch check, start, pause, resume and completion for a milestone phase. Resolve the native plan at milestones/<name>/notes/<name>-plan.md and phase-N-spec.md under the selected planning root. Require committed digest-bound owner or delegated approvals. Establish a documented unambiguous machine-readable binding alongside native notes when prose alone cannot verify a decision. Preserve obligations and the continuity of amendments, require explicit migration of older evidence without rewriting prior history. Name each target by project, milestone and canonical phase. Bind branch and Git history, current plan and spec bytes and evidence. Use local branch observation, refuse detached or foreign branches before writing and retain existing ontology admission for all starts. Keep stale and rejected invocations read-only. No arbitrary command execution from plans.

Use a narrow durable checkpoint under that unit’s notes where needed. Guard transitions and retries against stale writes, mismatched digests, replay and interruptions. Never synthesize an owner ruling, plan approval, locks, gate result, capture or numbered record. Completion observes verified existing committed phase evidence, without mutating the history. Keep the existing close protocol independently mandatory. Preserve both the roadmap and the milestone defaults. Explain how the coordinators use the checks in existing and newly opted-in projects, how to adopt native prior artifacts explicitly, and how the identity can be reused by phases 5–7.

## 7. Decisions

Retain D1, D3, D7 and D8. Use explicit milestone identity and checked native approvals. Permit a strict structured receipt alongside the plan or spec when necessary. Keep existing roadmap branch, migration and completion policy. Local offline fixtures only.

## 8. Tests and selection

- 4A. In test_tools.py exercise ordinary roadmap starts and completion plus the milestone journey in a clean temporary Git project for each generated package alone. Use a spaced path, cleared fallback, project-local planning root and the installed launcher. Check the actual start-milestone and process-milestone guidance in dvtp and dvtm for the explicit command and policy. Exercise setup, obligations, requirements, pause, restart and completion, including adoption or explicit refusal of incomplete older artifacts. Require JSON data and success exits for healthy cases. Never substitute simulated review for the real independent review.
- 4B. Create two named milestones with the same phase number. Check each approved state and trace separately. Switch projects or units and prove the other state, registrations, records and approvals are unchanged. Run the local branch and ontology tests with the exact unit target.
- 4C. Refuse missing or stale approval, wrong branch, duplicate or mismatched unit, changed committed or working bytes, traversal, unsafe links, replay and missing evidence. Expect a specific diagnostic and nonzero exit from the action with unchanged owned paths. Test both installed copies. Preserve roadmap argument and approval tests and the local phase-branch gate.
- Run the generated-catalog checks and direct affected consumer modules. Preserve historical fixtures.

Run the selected direct and downstream tests below, in groups if needed. Every command must exit 0. Refusal cases inside the tests must observe the specific diagnostic, no unrelated refusal and unchanged owned files. Use Python 3.11 with pinned GND on PATH and the installed plugin P with the milestone notes N.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_branches.py tests/test_ontology_admission.py tests/test_plugins.py
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-4/reach-start.json" --summary
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 9eae0ed71815666cc7a78eba6b784d25421b4e1d --strict
```

R1 and R6 require an independent inventory and a real absence control. R2 and R7 require client policy and qualified entry checks. R3 requires isolated paths and no fallback. R4 and R5 require comparison of owned bytes and denial without side effects. Invalidate results on a change to the selected code, generated files, settings, fixture, client metadata or relevant history. Recheck staged and cumulative evidence on a new target. No inherited green result. Full platform and historical lanes retain the project cadence.

## 9. Out of scope

Acceptance lock adaptation is phase 5. Trials, execution, deduplication and waves are phase 6. Review, verification and capture enforcement across both structures are phase 7. This phase validates the progression evidence and unit identity without replacing those independent requirements. Client upgrades and transfers remain in phase 8. No conversion, publishing, remote changes, live client claims, trials or paid launches other than the one authorized phase diff review.

## 10. Size

Estimate 350–750 lines of implementation, 250–500 test lines and 50–120 guidance lines. Count generated copies separately.

## 11. Approval instrument

Spec and named cases, without an optional spec review. The implementation sweep located the inputs, stable entry points, explicit refusals and executable checks above. The phase tool currently reads STATE.md and ROADMAP.md unconditionally for roadmap status. The milestone coordinator works from plans, specs and numbered records. The phase-3 review showed why the selected plugin alone cannot prove ownership. Reuse the isolated installation and history controls with a native milestone fixture and preserve all roadmap defaults. The mandatory review uses one read-only Claude Code round at high effort. Record measured driver entry and completion, review, regression evidence, refactoring decision, limits and open questions before advancing.

### Consumer inventory

The isolated package checks require the adjacent native milestone adapter in the phase-tool inventory. Extend the selected modules with tests/test_toolchain.py and tests/test_own_index.py. The initial graph test exited 1 at line 148. The verified new loader runs the installed routing resolver, creating a new phase.state to routing.setup edge with one dynamic run_path. Retain all earlier checks and require the new exact counts, file and direction. Include the real setup checkpoint and control behavior for both client installations.

### Native history and record repairs

Review 4-r1 requested changes. Independently reproduce F1–F9 before repair. Require the same validated completion for a dependency as for the original phase. Validate the approval chain, checkpoint and selected gates at the original record revision, including transitive prerequisites. Detect cycles and changed evidence. Subsequent authorized plan amendments and PROJECT.md edits cannot rewrite a completed unit. Support intact history across merges. For squash adoption require verifiable original evidence or an explicit independently checked migration. If history was discarded refuse with concrete recovery guidance. Never manufacture history.

Honor the existing phase record format, including gate or gates, note, output, slow gate or cadence, project fields and documented quoting. Earlier red observations are valid when the latest selected gate has exited 0. Reject absent, failing, duplicated ambiguous or unselected substitutes. Use exact positive approval and delegation fields bound to the unit, scope and hashes. Reject prose-only or negative rulings. Check exact command boundaries. Distinguish clean CRLF checkout transformations from edited bytes without executing untrusted filters. Provide actionable recovery for interrupted temporary links, preserve hard-link refusal and prevent unsafe cleanup. Keep diagnostic and migration guidance alongside the adapter. Check the style observations against supported inputs. Document unsupported cases.

Recheck both package deliveries on focused refusal and healthy selections and rerun all affected module gates. No new authority or paid review.
