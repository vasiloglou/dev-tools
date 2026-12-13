# Phase 9 · Prove and enforce parity

## 1. Status

Delegated approval (auto=true), 2026-12-13. The separate [ruling](phase-9-ruling.md) binds the scope and exact bytes.

## 2. Provenance

[Approved plan](plugin-feature-parity-plan.md) at SHA-256 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a. [Prior phase](../009-phase-8.md) at 4afc029826b291252ffbb17547feee4451a86554a2c4fbbe742b1e8a0b5295b5. Base 300ca41190150dd7e93bbd7903eafbfce7951522. The first plan review predates the approved revisions. No independent opinion on this spec is implied. Admission for phase-09 exited 0 with ID d122f27414901f3953f90b0cd104750f02d75bef123ec64657698ddd836db107. Readiness and reach begin exited 0. Preserve both starting artifacts under phase-9/. Use the released workflow for coordination.

## 3. Obligations

| Source | Discharge |
|---|---|
| Plan §4 | Exercise the full catalog using each plugin alone. Integrate paired behavioral checks into PR and release gates. Complete user and maintainer guidance. |
| Criteria | 9A No migration exceptions. 9B Every capability has a positive and an applicable refusal or absence control in both. 9C Tampering, missing coverage or a one-sided implementation blocks shipment. |
| §9 quoted below | Each clause is selected in §8 on the proposed tree. |
| §§0–3 and prior record | Plan §5 and 002-phase-1 finding F5 require behavioral checks even when both packages are equally incomplete. Retain the observed original union, verified migration intermediate and trusted comparator. Carry forward both canonical entries, configuration and provider controls, execution, tests, review, close and upgrade evidence from records 003–009. Preserve the original owner gates and no-live boundary. |
| §§5–6 | Review every authored namespace, prior plugin name, phase reference, agent, template token, invocation, capture and example. Check contributor and site guidance, public diagrams, release preflight, workflow and local script. Leave legitimate historical examples clearly identified. |
| §§7–8 and 10 | Maintain authority and local scope. Apply the decisions in §7 below. |

> | 9 | B and T test_plugins.py test_release_plugins.py test_plugin_parity.py. Use a new matrix with two plugins × two workflows × two clients, plus the 12 phase 3 provider controls. Keep the historical 80 cells untouched. Exercise the focused parity command through PR, local and tag preflight in disposable repositories. Require zero missing, skipped required or divergent cases. Break one route while preserving equal inventories. PR and local checks must fail and release must exit 2 without publication (r1 F3, F6). | Maintainers and downstream adopters |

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
- **The page that describes it is updated too.** Update affected pages with their behavior. The initial search of authored code, agents, examples, tests and docs found 128 files with namespace, workflow, launcher or template references. Repeat the search on the final tree and check the relevant sites in §3.

## 5. Goal

Enforce the complete paired catalog and observable behavior on every PR and before a local or published release. New features need one authored implementation and verifiable coverage of each provider, even when public paths already exist.

## 6. Design

| Source | Receipts | Decision |
|---|---|---|
| devtools/plugin_parity.py | 1968440d3d0849faa47393a8b9df326f and e3caa73b54724040a6ba81b582dfc10e | Adapt. Extend the offline preview driver to run independent paired cases against the real generated installations. 2e9184e85776466dbb883f86cb4f902d |
| devtools/release_plugins.py | 39689691a0a94d2faab5bbef8f07b8f2 and cfcaac44aaf0427b803a4e77731fe74b | Adapt. Preserve the trusted export comparator and gate dry runs and publication on paired behavior. c22bb76b7a3a4a5a90136aa8533267c6 |
| tests/test_plugin_parity.py | 176567f34c454363adb7e7e7ae8f0caa and bfd376e0f0ca41d6913d55931bb9cac6 | Adapt. Drive the installed contract from an independent fixture. Keep mutations of the release caller outside the invoked behavior selection. 14c9346b4aff465f979703c167b04bd3 |
| devtools/ci_local.sh and .github/workflows/gates.yml | d1298dd07d94424eb4eaa8b0187184b0 and d7e1c665a49f4c8499552f512bf07314 | Adapt. Use the same focused command for PR and local checks, separate from the historical rehearsal. c72d0a0a9b984bc99a111ba8eb41abf7 |

Keep devtools/build_plugins.py, its reviewed Git blob, exact migration history, merge-base and previous release floors. Add a separate offline behavior gate using devtools/plugin_parity.py and an independently authored required list in tests/fixtures/plugin-parity/cells.json. Each feature identifies owners, selected mode, controls and expected effects. Cover every export with no temporary exceptions. Preserve earlier public paths in the minimum even if both candidate packages and proposed inventory drop them. Check changed behavior and guidance in review, including newly introduced functionality within a path.

Run the installed artifacts in isolated project roots containing spaces without checkout, home or sibling fallback. Exercise each supported workflow and client under each provider and compare normalized outcomes. Use concrete, nontrivial commands and refusal or missing-input cases, covering all skills, tools, agents and references. Reuse selected phase fixtures where useful. Check executable result content and side effects. An empty shared coders_tool.py must fail even if the expected files and exit status remain. Metadata and markdown contracts require structural checks and human review. Do not synthesize an observation from the fixture, count collected tests as execution or launch real agents. Ensure selection cannot silently shrink, be skipped, substitute a single provider or rely on a missing runner. Explicitly detect a one-cell route break even when both copies are identical.

Wire the same focused command into the PR phase job, the local equivalent and cmd_tag before dry-run success or any tag action. Fail closed on missing, empty or incomplete results. Exercise the real paths in disposable Git projects, preserving the published comparison floor and tagless fixtures. Keep release and mutation tests outside the invoked behavior selection, with no recursive call or circular dependency. Use committed input for release checks, preserve no-publication behavior on refusal and avoid any remote action. No modifications to the historical 80-cell lane.

Update README, CONTRIBUTING, .devtools/project.md, relevant docs and contributor examples with the actual command, evidence rules, supported workflows, retained differences, version and review limitations and the correct upgrade guidance where needed. Resolve obsolete current claims without changing historical records. Capture real output only.

## 7. Decisions

Retain D1–D8. Make behavioral coverage a permanent requirement alongside the trusted inventory. The coordinator may run disposable local Git tests of release success and refusal, with no tag in the real repository. Name the command and exact selected cells in the implementation evidence. Use manual review to assess semantic changes to shared prose and to the guard and fixtures themselves.

## 8. Tests and selection

- 9A. Run tests/test_plugins.py, test_release_plugins.py, test_plugin_parity.py and test_ci_local.py. Compare shared paths, exact identity differences, the trusted minimum and coverage of new exports. Verify no temporary allowlist. Keep the pinned comparator executable.
- 9B. Exercise the offline command (proposed python3 devtools/plugin_parity.py) and paired cases in test_plugin_parity.py. Both installations × two workflows × two clients and all 12 dual binding cases, plus positive and negative control for each capability. Report counts and observed outcomes. Fail incomplete or skipped cases.
- 9C. Test tampering in temporary candidates including a one-sided change, a broken single cell with equal inventory, clearing coders_tool.py in the shared source and both builds, missing behavior coverage, absent runner, skip and divergent controls. Run real PR and local command paths and release preflight, observe refusal before a tag or publication. Validate healthy dry-run and tag fixtures offline. Preserve existing migration, identity, package and toolchain tests.
- Keep the slow matrix on its original cadence. Run targeted suites in groups as appropriate.

Run the selected direct and downstream tests below, in groups if needed. Every command must exit 0. Refusal cases inside the tests must observe the specific diagnostic, no unrelated refusal and unchanged owned files. Use Python 3.11 with pinned GND on PATH and the installed plugin P with the milestone notes N.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_plugin_parity.py tests/test_ci_local.py tests/test_toolchain.py tests/test_own_index.py
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-9/reach-start.json" --summary
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 300ca41190150dd7e93bbd7903eafbfce7951522 --strict
```

R1 and R6 require an independent inventory and a real absence control. R2 and R7 require client policy and qualified entry checks. R3 requires isolated paths and no fallback. R4 and R5 require comparison of owned bytes and denial without side effects. Invalidate results on a change to the selected code, generated files, settings, fixture, client metadata or relevant history. Recheck staged and cumulative evidence on a new target. No inherited green result. Full platform and historical lanes retain the project cadence.

## 9. Out of scope

No semantic equivalence claim for future natural language changes. No live client rehearsal, additional billing, changes to the historical matrix, public release or edits to the trusted historical comparison. No conversion, publishing, remote changes, live client claims, trials or paid launches other than the one authorized phase diff review.

## 10. Size

Estimate 350–900 authored implementation lines, 350–800 tests plus independent case data, and 80–180 guidance lines. Count generated copies separately.

## 11. Approval instrument

Spec and named cases, without an optional spec review. The implementation sweep located the inputs, stable entry points, explicit refusals and executable checks above. The trusted comparator protects inventory but phase 1 demonstrated it cannot reject a shared empty body. The phase 3 preview already supplies a disposable setup. Current cmd_tag validates files but has no paired behavior check. Keep the three callers aligned and compare negative artifacts and exit outcomes. The mandatory review uses one read-only Claude Code round at high effort. Record measured driver entry and completion, review, regression evidence, refactoring decision, limits and open questions before advancing.

### Review repairs · phase-9-r1

Reproduce F1–F7 in disposable candidates before accepting fixes. Cover actual installed command entry points with a concrete expected output or side effect and a real refusal. Exercise saved provider replacement and dual-enabled inspect. Include the reviewer’s no-op CLI mutations and route controls. Keep live launches and private setup out of tests.

Bind the complete case definition, mode and result semantics to independent reviewed expectations. Check structured text, templates, executable file references including the launcher, required authority language and complete document bodies in both installations. Use explicit reviewed content locks or a comparably strong independent baseline for instruction-only assets. Explain how a legitimate change updates expectations. Preserve intentional differences and allow incidental mentions without mistaking them for an extra guard. Check actual observed signals against an independent expectation before accepting a summary. Make candidate runner or fixture changes reviewable and ensure an unchanged caller rejects a hollow result, incomplete runner or missing observations. Test workflow wiring for disabled and tolerated failures. Keep the three callers aligned.

Retain the human review boundary for coupled policy edits and natural-language meaning. Do not require an additional paid review. Repeat the full selected groups and affected downstream checks.
