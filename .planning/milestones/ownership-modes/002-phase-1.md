---
milestone: ownership-modes
station: phase-1
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-11
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ontology_admission.py -q -k test_mode_migration_and_recovery -x"
    exit: 1
    output: "1 failed, 70 deselected in 1.21s"
  - command: "usage_capture.py check --repo . --milestone ownership-modes --phase phase-1 --harness codex --session <private-1>"
    exit: 0
  - command: "usage_capture.py check --repo . --milestone ownership-modes --phase phase-1 --harness codex --session <private-1> --completed <private-run-1>"
    exit: 0
  - command: "usage_capture.py check --repo . --milestone ownership-modes --phase phase-1 --harness codex --session <private-2>"
    exit: 0
  - command: "usage_capture.py check --repo . --milestone ownership-modes --phase phase-1 --harness codex --session <private-2> --completed <private-run-2>"
    exit: 0
  - command: "usage_capture.py check --repo . --milestone ownership-modes --phase phase-1 --harness codex --session <private-3>"
    exit: 0
  - command: "usage_capture.py check --repo . --milestone ownership-modes --phase phase-1 --harness codex --session <private-3> --completed <private-run-3>"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ontology_admission.py -q -k 'sync_receipt or exporter_parent_segments or exporter_repository_symlinks'"
    exit: 1
    output: "6 failed, 3 passed, 86 deselected in 9.67s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ontology_admission.py -q -k 'sync_receipt or exporter_parent_segments or exporter_repository_symlinks or mode_control_errors'"
    exit: 0
    output: "23 passed, 72 deselected in 30.79s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ontology_admission.py -q -k 'sync_receipt or exporter_parent_segments or exporter_repository_symlinks or mode_sync_preserves_policy'"
    exit: 0
    output: "11 passed, 84 deselected in 35.11s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ontology_admission.py -q --tb=short -k 'hidden_committed_settings or (exporter_repository_symlinks and absent)'"
    exit: 1
    output: "4 failed, 95 deselected"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ontology_admission.py -q --tb=short -k 'hidden_committed_settings or exporter or settings or sync_receipt or mode_control_errors or disabled_mode_skips'"
    exit: 0
    output: "28 passed, 71 deselected"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ontology_admission.py tests/test_ontology_snapshot.py -q"
    exit: 0
    output: "101 passed in 79.58s (0:01:19)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_phase_branches.py tests/test_own_index.py tests/test_ci_local.py -q"
    exit: 0
    output: "224 passed in 77.70s (0:01:17)"
  - command: "python devtools/release_plugins.py bump"
    exit: 0
  - command: "python plugins/dvtm/skills/components/scripts/components_index.py write"
    exit: 0
  - command: "python devtools/build_plugins.py --check"
    exit: 0
  - command: "python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python devtools/release_plugins.py status"
    exit: 1
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --trials --require"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --branches --require"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "python reach_gate.py phase --target origin/main --state .planning/milestones/ownership-modes/notes/phase-1/reach-start.json --summary --output .planning/milestones/ownership-modes/notes/phase-1/reach-report.json"
    exit: 0
  - command: "python components_index.py changed --base 3f56ca3d --strict"
    exit: 0
  - command: "python plugins/dvtm/skills/components/scripts/ontology_admission.py start --kind milestone --target ci-ownership-check"
    exit: 0
  - command: "python ontology_admission.py start --kind milestone --target rehearsal"
    exit: 3
  - command: "python plugins/dvtm/skills/components/scripts/ontology_admission.py resume --kind milestone --target rehearsal"
    exit: 0
  - command: "python coders_tool.py check --base HEAD --pending <phase-message>"
    exit: 0
  - command: "git diff --exit-code 365052c6 -- .devtools/ontology-policy.json"
    exit: 0
  - command: "python devtools/build_plugins.py"
    exit: 0
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "ownership-modes milestone close"
  reason: "The project runs the broad suite once at close."
evidence:
  - path: .planning/milestones/ownership-modes/notes/ownership-modes-plan.md
    sha256: 91cd6c6591726b3aaf2d2d1c058568e4e224605f3683ff6c1cf41341514f6829
  - path: .planning/milestones/ownership-modes/notes/phase-1-spec.md
    sha256: 1cea35a24f8e9fe892baab657b437b21e1659420691783d407281d28c2a878b6
  - path: .planning/milestones/ownership-modes/notes/phase-1-gate.md
    sha256: 4509ef6c6233d676660a65c7ca7b3a68b6a32ad0a9917e0d163e22351588f64c
  - path: .planning/milestones/ownership-modes/notes/auto-intake.md
    sha256: 35b75fdb129b292ec99d0a0c664aa327c92979ef52a83526e35ad15b98764f08
  - path: .planning/milestones/ownership-modes/notes/phase-1/admission.json
    sha256: a4f90efc15f6673e11051bfff863339c1482a9fa253a88a45eec0714084f4f14
  - path: .planning/milestones/ownership-modes/notes/phase-1/readiness.json
    sha256: 99602a5823e97b7e968d151445ba3ec5fa5c33f28129868a8465076786d6ac63
  - path: .planning/milestones/ownership-modes/notes/phase-1/reach-start.json
    sha256: 4a83099843e33550347400bf1e59f0751b80f0f3c40e6696625c1b20de82adca
  - path: .planning/milestones/ownership-modes/notes/phase-1/reach-report.json
    sha256: 2fe31ec9fdc4a09b63ceaf166d87d48235486e4a5bfc8cfad49daf5a0c05173b
  - path: .planning/milestones/ownership-modes/notes/reviews/phase-1-r1/BRIEF.md
    sha256: d1723d895695db69ebaa3a8b1a128104cea9c064a0c00919a25f534e5ebf9fbc
  - path: .planning/milestones/ownership-modes/notes/reviews/phase-1-r1/brief.json
    sha256: e0bd4dfdb800c94bacca2ed2696f912ef6c22e0340e2799f50ac46f9929fa3c3
  - path: .planning/milestones/ownership-modes/notes/reviews/phase-1-r1/diff.patch
    sha256: 281de40a5e0c3dda58dcba908c25201ebcb5e94b534693f1a2a46431c41cf18a
  - path: .planning/milestones/ownership-modes/notes/reviews/phase-1-r1/review.md
    sha256: 306870789795a7de40998d83963c5772d6f6b6f8ff18c89094068542b48a3b88
  - path: .planning/milestones/ownership-modes/notes/reviews/phase-1-r1/run.json
    sha256: 82447f9ff2f3c7de7d7398f5097acb9d4eb766d7ed8e98ab64e192ea58519602
  - path: .planning/milestones/ownership-modes/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 57abf1c9ce40678a8e29785f0ca71713bab4c9d76ff7ced126a0d5306fba5047
  - path: .planning/milestones/ownership-modes/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 4aae266ebd838dd81604605a6060f64f63a8fdd22d3c7b19b52a9d82aaa3f8a8
  - path: .planning/milestones/ownership-modes/notes/reviews/phase-1-r2/brief.json
    sha256: 13edef064ecbbbb2ac7ed94ea7c13091feb368704c6729f9d314661521188379
  - path: .planning/milestones/ownership-modes/notes/reviews/phase-1-r2/diff.patch
    sha256: fc38b809faf95ab1fdd4984dec66ee4a7a0c81e471d32e6052356d25df09ed9c
  - path: .planning/milestones/ownership-modes/notes/reviews/phase-1-r2/review.md
    sha256: 3cbeeb90aad2b0311c622637ed885e6fb2750b9849c4e272919f9e6bf1a38008
  - path: .planning/milestones/ownership-modes/notes/reviews/phase-1-r2/run.json
    sha256: 70f131f16c469a6cf312b38fdb1377b6990746e102e4764925b93863faff7a34
  - path: .planning/milestones/ownership-modes/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 5b4682f34eda0d18b916edec538f4130d7afdb486197cb65a09cf8006ce34608
  - path: .devtools/components/COMPONENTS.md
    sha256: 6a35fcc4fabf1aea1f709ff924b358c704833ced1a2a902dcad3574e2a1da2b0
  - path: .devtools/components/modules/skills.md
    sha256: 32153d4e87c336bf0f0c52814003e4eaed8d6ee76ba2765d51d4fe42db9771be
  - path: .devtools/ontology/mappings.json
    sha256: 537c6658aa1fe7c392930f0d63e47141e66c357c0560ce952e842345af63d0e5
  - path: .devtools/ontology/reviews/components.ontology.json
    sha256: 9656411df5748de4a7f402829e646588348d754ce4fb3ee3e0162149509c9f6f
  - path: .devtools/ontology/reviews/phase.state.json
    sha256: 493b99a87ea21105e58c35554a5466ebab55fad94e1e71a8201948de8b4deb61
  - path: .devtools/reach-evidence.json
    sha256: 074b8ec904ab11fbba972bee63104f8d2978bb5687654c1ede1a6b333aea49f7
  - path: CONTRIBUTING.md
    sha256: 53fb534b8f42ed9c017a914f809fbd8c14cf331a52081517a1d0373d9baa5ac6
  - path: README.md
    sha256: 22ce66719224dcf50d338183ec632d6404483f14f35f3f6024de7992d9044755
  - path: devtools/PLUGIN_VERSION
    sha256: bda37a294cf6b5691fa6f5eab6bb196c90f153b0952ecad56ed7030fcf4da661
  - path: docs/adopt.html
    sha256: fb229acdd212b93bf5eacba0e84cdcb4048b7be2405f146773c63ad8abb9162e
  - path: docs/ontology.html
    sha256: 41a4745db6b081e9bbaf43c151e935ff48dfaa66474ea8975df9cf847039319b
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 0ff0fabe6eb788b02224ad9303b0c2cc87bde74d11fad779612cf82e70b3458a
  - path: plugins/dvtm/skills/commit-checks/references/phase_tool.sha256
    sha256: 4328140460e9d82c8e95f8454386d2bae32225837cac3f934eaea3230683db20
  - path: plugins/dvtm/skills/components/SKILL.md
    sha256: 466350a86d91ac1a2d2759973b76cf84f5f851ef4b9769fe0783bb0d3fa90e4b
  - path: plugins/dvtm/skills/components/scripts/ontology_admission.py
    sha256: fa1139ecff9f9e1cbc6ef11bff5631e8eaf667006e9f7787e6b6a6a0c2fcec15
  - path: plugins/dvtm/skills/process-milestone/SKILL.md
    sha256: 2d16382a09a230622def25917d04b1f01e31a3e9b020c6cd1693de648c82d243
  - path: plugins/dvtm/skills/process-phase/SKILL.md
    sha256: 4d3b8de83d84db5b278b315d58c5b43c05805d5100a0df73248a35fd761ba497
  - path: plugins/dvtm/skills/start-milestone/SKILL.md
    sha256: b862bf8c40c8dd86ddfb2ccf8e947074ee4b3404955fb9169aaf688e9c297aa6
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: ff07b902ea8ae3c699b22f4e9d069cd326799e6371f8f2c8f81289c4e0810c4c
  - path: plugins/dvtp/skills/commit-checks/references/phase_tool.sha256
    sha256: 4328140460e9d82c8e95f8454386d2bae32225837cac3f934eaea3230683db20
  - path: plugins/dvtp/skills/components/SKILL.md
    sha256: 156039f0e1b2c6b07f05d12a2b3dfbf6cc5b385c600b9d7aa8d3694f2d62b4a8
  - path: plugins/dvtp/skills/components/scripts/ontology_admission.py
    sha256: fa1139ecff9f9e1cbc6ef11bff5631e8eaf667006e9f7787e6b6a6a0c2fcec15
  - path: plugins/dvtp/skills/process-phase/SKILL.md
    sha256: 6d4022c74279ab9e7c093eed9c853486651259dc38d3abe716d0d2b0da18a4b1
  - path: plugins/dvtp/skills/process-phase/scripts/phase_tool.py
    sha256: ae76710de234ac81a631ca4efe8113cf6ed1f8032dc36ddc57938c52ebba6e2a
  - path: skills/components/SKILL.md
    sha256: 55e670618766313a0122fff59afde80bfc3ac6916da6216d9a14d5b90534b20a
  - path: skills/components/scripts/ontology_admission.py
    sha256: fa1139ecff9f9e1cbc6ef11bff5631e8eaf667006e9f7787e6b6a6a0c2fcec15
  - path: skills/milestone/process-milestone/SKILL.md
    sha256: a7dc8c8f74b9b910a149b112038db7bec84c1f61863c770dd2ef3df3228634d4
  - path: skills/milestone/process-phase/SKILL.md
    sha256: f5ad56629caf462eb5b1a2bf0d027b393d35b20a69a7f4674e3836496362df32
  - path: skills/milestone/start-milestone/SKILL.md
    sha256: faef25e66e6e6b7d9b2ffac6b804fc19dae467f587c7598246f767dc8598e398
  - path: skills/phase/process-phase/SKILL.md
    sha256: 5776962558618e536e593144cf8932006119ca330f8bbd65954fef0d755665c9
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: ae76710de234ac81a631ca4efe8113cf6ed1f8032dc36ddc57938c52ebba6e2a
  - path: tests/test_ontology_admission.py
    sha256: ad271e7e51421bd0ccde10223b9b31fa464c88ed6d36f8d73a4d7f5d95ad32b3
  - path: .devtools/ontology-policy.json
    sha256: cd9bf8a0a6106f7866820b50b7cf2d03e1e5c54c13d6654176e889b618915a99
---

# Claim

Phase 1 of [ownership-modes](notes/ownership-modes-plan.md) meets A–D on the local branch. [Issue #126](https://github.com/vasiloglou/dev-tools/issues/126) has a versioned switch and a tested migration path. The project policy is unchanged from 365052c6.

## What shipped

- **A.** In components.ontology, validate policy/2 before selecting the mode. Required refuses incomplete ownership with exit 3. Advisory admits it with a warning and an unverified result. Disabled skips ownership. Only verification publishes evidence. Policy, Git, installation and publication errors still block. Existing admission and dated grace remain readable.
- **B.** Keep one request ID, distinguish historical and current outcomes and bind confirmation to the authorized policy and revision. In phase.state, surface only the current warning on entry. The md and json fixtures cover setup, init and activate. Completion, cancellation, branch restrictions and the ordinary owner gate retain their roles.
- **C.** Both plugin families and synced copies use the shared admission script. Updated component and workflow skills tell Codex and Claude Code when to display a warning, resume or stop. The migration fixtures exercise legacy admission and grace, re-enforcement, cache integrity and lookup. The plugin and sync tests check delivery. The candidate moved from 0.1.92 through local 0.1.93 to 0.1.94 with the repair.
- **D.** README, CONTRIBUTING and the adoption and ontology pages cover the six-file incident, configuration, migration and rollback. Public examples use advisory. The owner explicitly approved both unchanged assignments in [auto-intake](notes/auto-intake.md). Their file hashes and exact review bindings were refreshed, including the final repair to components.ontology. No project approval authority changed.

## Gate output (verbatim)

    1 failed, 70 deselected in 1.21s
    6 failed, 3 passed, 86 deselected in 9.67s
    23 passed, 72 deselected in 30.79s
    11 passed, 84 deselected in 35.11s
    4 failed, 95 deselected
    28 passed, 71 deselected
    101 passed in 79.58s (0:01:19)
    224 passed in 77.70s (0:01:17)
    enforced cumulative: 30 obligations, 0 missing
    enforced local: 30 obligations, 0 missing
    component index exited 0
    search rules: no new findings
    component search exited 0
    changed against 3f56ca3d (3f56ca3): 52 file(s) differ; 0 to fix, 0 warning(s), 2 to reread, 2 of them subsystem(s)
    version in the tree: 0.1.94
    released: 0.1.92 (plugins-v0.1.92)
    11 plugin file(s) changed since plugins-v0.1.92
    0.1.94 is ready: after the merge, run `release_plugins.py tag` on main
    {"action": "start", "id": "d1c58b0ecca577a506ef077bed25938bce6c597c04c7b8c87b413fe5b99cdc04", "kind": "milestone", "receipt_sha256": "0be2041cf7a4a68fadcf1e5bb4ab6cb50605a7a870fd992f2e4ba964b1ca6ee5", "status": "admitted", "target": "ci-ownership-check"}
    {"action": "start", "id": "6fa69b9cdc3e629a39445c2512c8c89a044f8035b3eee8a49b0df9a792e6a262", "kind": "milestone", "next": "repair the owner policy, source or review inputs and resume this target", "reason": "missing or incompatible owner policy", "status": "pending", "target": "rehearsal"}
    {"action": "start", "id": "6fa69b9cdc3e629a39445c2512c8c89a044f8035b3eee8a49b0df9a792e6a262", "kind": "milestone", "mode": "advisory", "ownership": "verified", "policy_sha256": "0a7cf614d0fdf2f662223d595e59bbe352f2c61b30585e4a77037ce9b7763714", "receipt_sha256": "4a28f08f318b293a30d4e9db19065fc20de82f868ca695f13482fd8143016934", "revision": "b3c4d9e0af59baf3171d268a2f01f8a8b70f13da", "status": "admitted", "target": "rehearsal"}
    check: 0 commit(s) checked after HEAD, 0 refused

## Verification notes

The delegated [owner gate](notes/phase-1-gate.md) bound spec d5caa4bb68ad8f7ee3851ce445ea5e1671875bb4fb87bc012deb3f3f02b36832 before implementation. Section 12 of the current spec adds observations. The phase started at 3f56ca3d. The first product diff follows the entry record at 8ee16eb9.

The initial controller attempt could not start its default model and wrote no product code. Three measured implementation turns requested gpt-6.2-astra. Entry and completed checks exited 0 for each, with 77, 31 and 18 observations. This is coverage of those turns only. It excludes coordinator work, failed starts and independent review. Private identifiers remain local.

The initial red used an admission-dvtm example. Earlier exploratory runs exposed fixture mistakes in locator length and the order of policy and revision diagnostics. The original 88 and 224 test summaries were superseded because the final digest check exited 1 during edits. At 1703f52a on beast-3 the parallel selection exited 0 with 321 cases. After the second round, fresh copies of 178b66dd ran both focused commands separately with the final product and test blobs, 101 and 224 cases. These disposable commits are test fixtures only, with local reachability evidence checked separately. The first staged check on the repair exited 1 until the component entry explained receipt and path handling. Release status uses exit 1 to indicate an unpublished candidate.

An initial strict check could not read a tracked decision file. Git confirmed it on the phase base and both the released and rebuilt checks then exited 0.

The reachability probe initially lacked dispositions for the regenerated tree. Rebuilding the dispositions against the actual staged blobs gave the two counts above. The builder replays check packaging before and after removed arms of selected_scope, verify and operate. They do not execute those admission branches. Direct fixtures exercise the behavior. The report binds tree f4f62c08a0349f546a90d7acab34232d4e4c397f at 9e716a44.

## Independent review

Gemini 4 Neon high on Antigravity reviewed the authored diff in [round 1](notes/reviews/phase-1-r1/review.md). Two of four findings reproduced at d1f50cac. The [ledger](notes/reviews/phase-1-r1/FINDINGS.md) gives the pre-repair exits, path probes and regression names. F1 and F2 were fixed in 9e716a44. The other two premises failed the canonical path and stale locator probes. The first packet was truncated after the diff. The expiry test was edited after its capture. [Round 2](notes/reviews/phase-1-r2/review.md) targeted the repair from d1f50cac, including the updated test file. Its two findings reproduced before the final repair. Both are fixed in 9e716a44. The [second ledger](notes/reviews/phase-1-r2/FINDINGS.md) records 0/4 and 1/2 repair-related findings. Both verdicts were CHANGES_REQUESTED. The two-round budget is exhausted. The updated spec, component entry, source, tests and evidence bindings go to close without a phase review opinion on the replacement bytes.

## Refactoring review

Refactors EXECUTED. Extracted validation, committed evidence reads, runtime inputs and ownership verification behind verify. Shared the existing snapshot reconciler across both verifying modes. Kept the typed ownership failure boundary narrow and left the warning selection beside the caller that handles reuse. No deferred refactor.

The updated components.ontology and phase.state entries describe the contract. The rule_check and phase_status subsystems still consume the same facts and state. Their flow did not change. wave_gap_receipts verifies a different kind of evidence. ontology_governed decides whether the policy applies and cannot replace the call that reports current warnings.

## Boundary

One reviewer is one reviewer. The independent review was static. Execution, generated copies, index and replay evidence were checked separately. The findings and any review packet limits are retained word for word. No historical snapshot migration, new installer command, authority delegation, review policy change or retroactive admission. The phase does not measure cold start, cross-device recovery or the full historical entry matrix.

## Open questions

- Does the full suite agree with the focused results? The ownership-modes close owns this gate.
- When can dev-tools adopt advisory? The owner owns the separate post-release decision after upgrading active readers. Check the base, release number and any changes from #135 at integration.

## Refuted premises

The presence of a local sync receipt does not establish an obligation to install settings. Lexical containment also does not establish exporter location. See the first round ledger and regression tests bound by digest above. Both findings refine §6 of the spec. No milestone plan repair is required.
