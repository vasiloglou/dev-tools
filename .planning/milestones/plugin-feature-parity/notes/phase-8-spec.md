# Phase 8 · Preserve existing projects

## 1. Status

Delegated approval (auto=true), 2026-12-13. The separate [ruling](phase-8-ruling.md) binds the scope and exact bytes.

## 2. Provenance

[Approved plan](plugin-feature-parity-plan.md) at SHA-256 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a. [Prior phase](../008-phase-7.md) at a29d4840be7af047859c4d2d230f26050850a700ea16037e005e6c74aadcab6b. Base 1997b87f3df82d54eeb50a1a739017b1b1fc124d. The first plan review predates the approved revisions. No independent opinion on this spec is implied. Admission for phase-08 exited 0 with ID 521d5d5c34eb61e20a5532f14d0c23e65cd9aa5bf278efa8183edc7979bb3139. Readiness and reach begin exited 0. Preserve both starting artifacts under phase-8/. Use the released workflow for coordination.

## 3. Obligations

| Source | Discharge |
|---|---|
| Plan §4 | Adapt setup, reach adoption, upgrade, sync interoperability and hand-off. Document supported transitions and recovery. |
| Criteria | 8A Upgrade existing projects and swap package while retaining mode. 8B Preserve local settings, locks, paths, receipts, history and pending decisions. 8C Mixed delivery works and conflicts leave owned files unchanged. |
| §9 quoted below | Each clause is selected in §8 on the proposed tree. |
| §§0–3 and prior record | The routing close and 007-phase-6 assign upgrade coverage and preservation of pending work. 008-phase-7 assigns retention of native approvals and verification history. Project roots, receipt authority, hook wiring and live obligations must survive a plugin change. The original deferred live routing and paid trials remain outside this phase. |
| §§5–6 | Inspect both examples, install and migration guidance, reach adoption and upgrade, workflow routing, mixed sync and plugin consumers and hand-off and takeover. Check docs/adopt.html, docs/handoff.html, workflow and setup guidance and relevant existing examples. |
| §§7–8 and 10 | Maintain authority and local scope. Apply the decisions in §7 below. |

> | 8 | T test_reach_upgrade.py test_handoff.py test_sync.py test_workflow_routing_setup.py. Build clean baseline fixtures from the pinned 0.1.96 and 34a21502 Git trees. Compare pre/post trees on upgrades from both in all eight target cells. Exercise both mixed delivery directions. | Existing projects |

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

Let projects keep their chosen workflow across a package upgrade or a deliberate per-client switch between dvtp and dvtm. Preserve existing settings, locally owned files and native evidence, with explicit conflict recovery.

## 6. Design

| Source | Receipts | Decision |
|---|---|---|
| skills/workflow-routing/scripts/setup.py | 3b78d2ecd5304edbbfc5dce9ee761229 and 657ea3a773a04e6e8b6b4ad1fe988c33 | Adapt. Build explicit provider replacement and legacy upgrade on the existing route planner, preview and ownership checks. 8bb16ac25c8f465bb55ec2df33d92024 |
| skills/commit-checks/scripts/reach_upgrade.py and skills/commit-checks/scripts/reach_adopt.py | 6a4be5aa44a74b69a51c3dcb0fafca03 and 67749a0081664021bf03cbbf673845d7 | Adapt. Check existing adoption and enforcement against the selected workflow and intended delivery. 91af5c5d7d5a40ed9cc7192337803408 |
| skills/dev-handoff/scripts/handoff.py | 5b96280094584fafb09b5d5234a45239 and 7b9866f9cd6e45b9baf8a9e395773d37 | Adapt. Preserve hand-off and note interpretation across plugin and sync consumers. d78cbde37c18419ea7e5fa6136b55bbd |
| devtools/sync.py | 31e3b0520ee54aa2a4441d3fc9076b00 and 157df1b9459a4da7b86d744e8014d691 | Adapt. Exercise mixed delivery with the existing copy and receipt behavior. Keep unrelated sync paths unchanged. 60c3b2d73af3481bac2c45ffb65e69cb |

Use the existing setup planner, ownership receipt, preview, apply and doctor to carry a project forward. A package replacement needs an explicit request identifying the affected client and expected old and intended new provider. Retain existing conflict detection on ordinary invocation, validate identity and provenance, preserve all other active bindings, check enabled providers and recheck all affected settings and owned paths before a write. A conflicting root, receipt, workspace, stale choice or drift must refuse safely. Do not add silent inference from shared payloads. Make the successful route idempotent on ordinary preview. Include practical recovery guidance.

Build clean offline fixtures from Git commit 9d289256ecb8a70d2b7c803e5620b8b85a0b9c5e (plugins-v0.1.96, before workflow-routing) and 34a215028cf9b008d1c143000f123f1d19031f8d (original routing). Use actual legacy products, settings and receipts where available. Do not invent routing evidence for the earlier tree. Run actual client-specific setup and inspect before and after. Withhold the sibling at the target. Retain native planning identity, hook policy, arbitrary local settings and approvals, pending work and immutable records. Cover mixed delivery in each direction. Verify the existing reach upgrade and adoption, sync and hand-off interfaces against each applicable mode. Change their common source only where the tests expose a gap. Document active work that cannot safely migrate, including private journal, clone-local branches, pending reservations and accepted candidate ancestry. Preserve existing permission requirements. Update both examples and corresponding user guidance.

## 7. Decisions

Apply D1–D8 within scope. Provider changes are explicit and client-scoped. Changing provider cannot change workflow, change mixed peers, replace a modified asset or authorize fresh capture, spending, restart, detached work or a publication. Keep both native defaults.

## 8. Tests and selection

- 8A. Add test_parity_upgrade cases in test_workflow_routing_setup.py for both pinned snapshots × two workflows × two client configurations × two target plugins. Compare the selected workflow, provider, routes, existing settings, history, operator-owned bytes, approved locks, pending decisions, preview, apply, doctor and subsequent preview.
- 8B. In test_reach_upgrade.py and test_handoff.py exercise the upgraded selections through native reach inspection and hand-off or takeover with both providers. Test positive behavior and explicit refusal for divergence. Keep original records and permissions.
- 8C. Use both examples in test_sync.py and test_workflow_routing_setup.py with either client using sync and the peer using a plugin. Exercise explicit replacement after a legacy setup, a stale or implicit change, wrong root, edited owned bytes and irreconcilable settings. Compare pre/post trees on refusal and demonstrate recovery.
- Keep the routing hook and write guard controls and affected package, toolchain, commit and index checks. Run the selected modules in groups, with pytest-xdist where practical. Do not run the historical matrix.

Run the selected direct and downstream tests below, in groups if needed. Every command must exit 0. Refusal cases inside the tests must observe the specific diagnostic, no unrelated refusal and unchanged owned files. Use Python 3.11 with pinned GND on PATH and the installed plugin P with the milestone notes N.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_reach_upgrade.py tests/test_handoff.py tests/test_sync.py tests/test_workflow_routing_setup.py tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py tests/test_plugins.py tests/test_toolchain.py tests/test_commit_checks.py tests/test_own_index.py
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-8/reach-start.json" --summary
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 1997b87f3df82d54eeb50a1a739017b1b1fc124d --strict
```

R1 and R6 require an independent inventory and a real absence control. R2 and R7 require client policy and qualified entry checks. R3 requires isolated paths and no fallback. R4 and R5 require comparison of owned bytes and denial without side effects. Invalidate results on a change to the selected code, generated files, settings, fixture, client metadata or relevant history. Recheck staged and cumulative evidence on a new target. No inherited green result. Full platform and historical lanes retain the project cadence.

## 9. Out of scope

No unrelated sync or hand-off redesign. No real project, client or remote migration. No conversion, publishing, remote changes, live client claims, trials or paid launches other than the one authorized phase diff review.

## 10. Size

Estimate 120–380 authored implementation lines, 300–650 test lines and 70–150 guidance lines. Count generated copies separately.

## 11. Approval instrument

Spec and named cases, without an optional spec review. The implementation sweep located the inputs, stable entry points, explicit refusals and executable checks above. The saved provider conflict in chosen_config currently prevents a direct explicit replacement. The earlier snapshot lacks workflow routing. The later one predates explicit provider selection. Exercise both paths under real isolated setup. Use ordinary mode checks for reach, mixed sync receipts and hand-off inspection. The mandatory review uses one read-only Claude Code round at high effort. Record measured driver entry and completion, review, regression evidence, refactoring decision, limits and open questions before advancing.

### Preserve automatic upgrades from supported releases

Five supported-release cases refused verification-selection.md from unmodified historical installations. Extend skills/commit-checks/references/upgrade-prior.json with missing exact released digests established from pinned Git objects. Verify the complete supported release selection and prior catalog integrity, including self-reference for earlier manifests. Preserve refusal for an altered old file. Avoid introducing permissive fallback or changes to historical objects. Regenerate both copies in this still-uncommitted delivery.

### Review repairs · phase-8-r1

Exercise full offline enable on switched installations including both legacy names from plugins-v0.1.53 with a supplied previous release. Resolve the old provider exactly as the existing checker does. For same-provider upgrades from plugins-v0.1.96 and plugins-v0.2.0, include the missing exact released hashes and exercise success without an external previous directory, plus refusal for a local edit. Use actionable recovery guidance for an unknown prior release. Keep the explicit previous-release requirement when crossing provider ownership.

Exercise an interrupted apply followed by a changed delivery. Preserve the fail-closed forward-only recovery rule. Show how to retain and restore the exact original target outside the project, refuse wrong options or changed bytes without writing, and finish safely after restoration. Do not introduce a receipt bypass, deletion, implicit fallback or automatic rollback over user changes.
