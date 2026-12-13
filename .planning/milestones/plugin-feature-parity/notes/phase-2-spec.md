# Phase 2 · Deliver the complete catalog

## 1. Status

Delegated approval (auto=true), 2026-12-12. The separate [ruling](phase-2-ruling.md) binds the scope and exact bytes.

## 2. Provenance

[Approved plan](plugin-feature-parity-plan.md) at SHA-256 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a. [Prior phase](../002-phase-1.md) at d78d44b53b7e1f91e902691155edbb0cfd9538325d97209e5f333454ad47dda8. Base bdece9dad0137482db38c46e052cfa098656db61. The first plan review predates the approved revisions. No independent opinion on this spec is implied. Admission for phase-02 exited 0 with ID c8eef3f1e7dd5b385663c3beddd46f04df32a6a748e1111920c0a2ecc6b9e1cd. Readiness and reach begin exited 0. Preserve both starting artifacts under phase-2/. Use the released workflow for coordination.

## 3. Obligations

| Source | Discharge |
|---|---|
| Plan §4 | One catalog and two names. Resolve the phase skill collision with explicit entries and a compatible selector. Bundle all five agents, 23 templates, pytest support, references, scripts and invocation metadata. |
| Criteria | 2A All 16 existing main skill names plus both explicit phase entries resolve in either installation. 2B No transitional path difference remains after the mode prerequisite. Retain only the declared identity and legacy alias policy differences. 2C Original-mode calls preserve arguments, settings and approval boundaries under D7. Cross-mode aliases perform no mutation. |
| §9 quoted below | Each clause is selected in §8 on the proposed tree. |
| §§0–3 and prior record | Phase 1 protected the original 117 paths. Preserve its historical checker and its approved split cases. Commit the exact paired migration before changing either formerly one-sided body. Carry F5 behavior detection through phase 9. |
| §§5–6 | Check devtools/build_plugins.py, metadata, canonical entries and alias, shared consumers in §6, all cross-references, README.md, CONTRIBUTING.md, docs/index.html and docs/adopt.html. Keep routing claims limited until phase 3. |
| §§7–8 and 10 | Maintain authority and local scope. Apply the decisions in §7 below. |

> | 2 | B and T test_plugins.py test_toolchain.py test_commit_checks.py test_coders.py test_reach_upgrade.py. Exercise mode-sensitive consumers before and after union. Verify canonical and legacy invocation policy, both isolated installations, and each reference, executable and agent (r1 F1–F2). | Both clients and marketplace |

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
- **The page that describes it is updated too.** Update affected pages with their behavior. The initial search of authored code, agents, examples, tests and docs found 117 files with namespace, workflow, launcher or template references. Repeat the search on the final tree and check the relevant sites in §3.

## 5. Goal

Either package alone exports the same 18 named skills, five agents, 23 templates, references, pytest support and launchers. No one-sided file, source fork, tool grant or silently changed project mode.

## 6. Design

| Source | Receipts | Decision |
|---|---|---|
| skills/workflow-routing/scripts/setup.py | 214e080b3ecc4662b09f536a9c27fd7c and e09d887236c54773b41c5eb90f033878 | Adapt. Separate saved workflow and client provider selection in routing.setup. Reuse the strict config reader. a570dc1e5b75435ca2de7e069ed46aeb |
| devtools/build_plugins.py | 6d0c8e5c2808429b85f08f1dde6ded91 and b10046b0afd44fc6a24073fee3f7a538 | Adapt. Use one skill catalog and renderer for both names with a single checked protocol migration. c675948775f346dd8ed8572de2a24b2d |
| skills/commit-checks/scripts/check.py and skills/components/scripts/rules_check.py | a915f9f8fd124bb7a332fa63560f4d0a and 999c2e138381480f9fc0140c8d2c0267 | Adapt. Guard plan and branch selection with the resolved workflow before loading plugin helpers. 2c67f35907e445b096474058a6a324ea |
| skills/coders/scripts/coders_tool.py | 68551b6bdc4a49188da7ff4ea6957594 and 1a8c72d34f3f4856a47fd67602038bb0 | Adapt. Resolve the pool explicitly and retain old defaults without auto-enabling trials. 91f3df2f70a648fe8cfa85fcedbd7923 |
| skills/commit-checks/scripts/reach_upgrade.py and skills/commit-checks/scripts/reach_adopt.py | 3442f2b318ef4032a04aef2f44a695a0 and 0ba010d208364b20ae17efbc31426e52 | Adapt. Use delivery and workflow evidence before resolving the phase tool or checksum. 114c01f165d14a3a9f9e46d61c48c682 |

First adapt routing.setup with a pure resolver equivalent to `resolve_workflow(root: Path, *, plugin: Path | None, harness: str | None = None, requested: str | None = None) -> str`. Return phase or milestone or refuse ambiguous input. Share it with plugin consumers via their delivered roots. Preserve the existing version 1 config and optional per-client provider names. A sample binding is `{"version":1,"workflow":"milestone","delivery":{"codex":"plugin","claude":"disabled"},"providers":{"codex":"dvtp"}}`. Reject duplicate, unknown or inconsistent values. Absent provider bindings on older projects retain the single verified provider. Preserve synced and project-local settings. Consult existing receipts and unambiguous legacy planning histories before package defaults. Report conflicts before writes. Two enabled providers for one client require an explicit binding. Do not infer enablement from a cache directory. A bound client uses its own provider only.

Exercise rules_check.load_settings, commit check source selection, branch and override policy, reach adoption and upgrade, and coder pool discovery on the old tree and simulated complete tree before generating the union. Only explicit selection may enable a previously inactive execution control. Use native commit-checks sources for synchronized projects. Keep the resolver independent of the presence of phase_tool.py or coder_pool.py. No new module is needed. A new module would need a recorded decision before creation.

Then adapt build_plugin and the shared registry. Preserve both original process-phase subtrees at the legacy script and reference paths. Render both original headers and bodies with the exact permitted canonical name and banner rewrites. Preserve the roadmap Codex policy, the milestone discovery behavior and direct script paths. Keep the root-level alias templates out of skill discovery in the authored tree. The alias named process-phase has no tool grant, names both canonical continuations in the installed namespace and preserves arguments verbatim for the applicable mode. In the opposite mode emit the qualified explicit continuation and stop before any mutation. Validate the selected mode before acting. Use shared render inputs for every shared export, including phase agents and resources. No remaining transitional entries. Preserve the pinned phase 1 checker. Exercise the current builder independently of its previous generation. Retain the frozen split test harness on its own historical inputs. The prior Git blob is a required input to release and PR fixtures.

Canonical skill folders need reachable references. Resolve relative references using the original process-phase location, with compatible generated paths or shared assets. Compare actual files and invocation policies, including permissions. Do not alter the two original protocol bodies beyond the exact allowed migration rewrites before committing the migration. Later paired edits require the verified intermediate tree. Test the actual historic comparator on the proposed migration.

## 7. Decisions

D7 retains explicit-only roadmap execution and discoverable milestone execution via canonical entries. Both aliases lose implicit tool grants. D8 requires one selected provider per enabled client, with conflicts stopped before writes. Keep dvtp default phase and dvtm default milestone only when unbound. Approve the exact migration and local version bump. Retain the independent split comparison and no new release tag.

## 8. Tests and selection

- 2A. test_plugins.py test_paired_catalog and test_toolchain.py entry inventory. Enumerate names, modes, direct resources, five agents, 23 templates, launchers and both canonical entries on separate installations. Require 18 named skills and no extra missing path. A missing resource or one-sided registration must fail the build or comparator.
- 2B. test_plugins.py test_paired_mode plus targeted tests in test_commit_checks.py, test_coders.py and test_reach_upgrade.py. Toggle installed layout with identical settings, exercise old defaults, both bindings, explicit pool, mixed legacy settings and ambiguity. Prove the phase-specific policies before and after migration. Require empty transitional maps and identical path sets.
- 2C. test_plugins.py test_paired_invocation. Inspect both aliases, Codex flags, helper prefixes and references. Verify original argument handling, denial of conflicting workflow and no added permissions. Exercise consumer and trusted history tests in test_release_plugins.py and test_ci_local.py as downstream checks. Preserve the old split cases using isolated historical data.

Run the selected direct and downstream tests below, in groups if needed. Every command must exit 0. Refusal cases inside the tests must observe the specific diagnostic, no unrelated refusal and unchanged owned files. Use Python 3.11 with pinned GND on PATH and the installed plugin P with the milestone notes N.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py tests/test_commit_checks.py tests/test_coders.py tests/test_reach_upgrade.py tests/test_release_plugins.py tests/test_ci_local.py
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-2/reach-start.json" --summary
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base bdece9dad0137482db38c46e052cfa098656db61 --strict
```

R1 and R6 require an independent inventory and a real absence control. R2 and R7 require client policy and qualified entry checks. R3 requires isolated paths and no fallback. R4 and R5 require comparison of owned bytes and denial without side effects. Invalidate results on a change to the selected code, generated files, settings, fixture, client metadata or relevant history. Recheck staged and cumulative evidence on a new target. No inherited green result. Full platform and historical lanes retain the project cadence.

## 9. Out of scope

Phase 3 owns setup writers, guidance and hooks. Phases 4–9 own native execution, conversion compatibility and behavior proof. Do not claim cross-mode qualification. No conversion, publishing, remote changes, live client claims, trials or paid launches other than the one authorized phase diff review.

## 10. Size

Estimate 350–700 source lines, 300–650 tests, one inventory and 60–120 documentation lines. Count generated copies separately.

## 11. Approval instrument

Spec and named cases, without an optional spec review. The implementation sweep located the inputs, stable entry points, explicit refusals and executable checks above. The phase 1 transition fixture accepted the canonical names and both protocol bodies. The trusted comparator admits that exact intermediate and rejects a fake one. Keep the approved old targets available until the mode tests succeed. The mandatory review uses one read-only Claude Code round at high effort. Record measured driver entry and completion, review, regression evidence, refactoring decision, limits and open questions before advancing.
