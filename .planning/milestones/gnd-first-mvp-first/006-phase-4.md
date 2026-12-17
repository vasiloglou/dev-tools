---
milestone: gnd-first-mvp-first
station: "phase-4"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-4
date: 2026-12-15
gates:
  - command: "\"$P/bin/dvt-python\" \"$P/skills/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/ontology_admission.py\" --root . start --kind phase --target gnd-first-mvp-first/phase-04"
    exit: 0
    output: "admitted"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
    output: "phase ready"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-4/reach-start.json\""
    exit: 0
    output: "start 2fa966b0"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "merge-base exports retained"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "current"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "strict index current"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 2fa966b0 --strict"
    exit: 0
    output: "0 to reread"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "0 to reread"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
    output: "examples judged"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
    output: "examples judged"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --trials --require"
    exit: 0
    output: "examples judged"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --branches --require"
    exit: 0
    output: "examples judged"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.49 ready after merge"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-4/reach-start.json"
    exit: 1
    output: "31 cumulative and 4 local dispositions needed"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-4/reach-start.json"
    exit: 0
    output: "31 cumulative and 4 local obligations"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-4/reach-start.json"
    exit: 1
    output: "38 cumulative and 4 local obligations before extracting the reporting helper"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-4/reach-start.json"
    exit: 1
    output: "31 cumulative and 4 local obligations before refreshing dispositions"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-4/reach-start.json"
    exit: 0
    output: "31 cumulative and 4 local obligations"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "component search exited 0"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-4-r1\" --reviewer agy --wait"
    exit: 0
    output: "CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-4-r1\""
    exit: 0
    output: "3 finding(s) in the ledger"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" status --planning --milestone gnd-first-mvp-first --phase phase-4 --base af8893db4de54d67a10663fdbadff9af63d7ad58 --candidate c62a5edd5961c803658fad277ac2b53fbdc0495f --format json"
    exit: 0
    output: "2255 source, 410 tests, 33 fixtures, 1108 generated"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 2fa966b0 --pending \"$MESSAGE\""
    exit: 0
    output: "check: 2 commit(s) checked after 2fa966b0, 0 refused"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k 'test_a_diff_brief_tells or test_a_brief_with_no_diff or test_the_ledger_needs or test_f3_a_changed_file_stops or test_r2_f5_a_ledger or test_r3_f5_a_saved_review or test_packet_reviewer_refuses_when_json_question_differs'"
    exit: 0
    output: "10 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k gnd_first_repair --tb=short"
    exit: 1
    output: "9 failed 1 passed before implementation"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k gnd_first_repair --tb=short"
    exit: 1
    output: "3 failed 7 passed before fixture correction"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k gnd_first_repair --tb=short"
    exit: 0
    output: "10 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k gnd_first_repair_delivered_and_seeded_ledger --basetemp ../seed-observations-4"
    exit: 0
    output: "2 passed"
  - command: "for side in dvtp dvtm; do python -I -B plugins/$side/skills/components/scripts/rules_check.py --root .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed check --repair-evidence repair.json --format json || exit 1; done"
    exit: 0
    output: "5 bindings per installation"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k gnd_first_repair --tb=short"
    exit: 1
    output: "5 failed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_plugin_parity.py -k gnd_first_repair"
    exit: 1
    output: "2 failed 13 passed before dirty correction"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_plugin_parity.py -k gnd_first_repair"
    exit: 0
    output: "15 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k 'test_plan_triage_dispatch and (default or delegated or budget or stop or watch) or test_watcher_never_reenters_completed_round or test_a_repair_is_unreviewed_until_a_later_round_reads_its_bytes or test_f4_an_unfinished_round_fails_status'"
    exit: 0
    output: "9 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k 'gnd_first_repair_review or test_gnd_first_repair_strict_json_and_missing_judgment' --tb=short"
    exit: 1
    output: "2 failed 1 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_plugin_parity.py -k gnd_first_repair"
    exit: 0
    output: "17 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_tools.py tests/test_plugin_parity.py -k 'test_rules_check_in_a_plugin or test_phase_directory_alone_ships_the_review_helper or test_parity_prerequisite_refusal_in_one_installation or test_gnd_first_reader_installed or test_paired_invocation or test_gnd_first_core and T1_edges'"
    exit: 0
    output: "7 passed"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "197 paths, 56 executable pairs, 0 skipped"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Once at milestone close on beast-3"
  reason: "Keep the first result and each addition focused"
evidence:
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4-spec.md
    sha256: c6d4fbf024fdf459caca6abe35186dc39122bc860dae585701db5a2ab9ff616f
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4-gate.md
    sha256: 9ec85b4aed756955f7ec3a76df26b697c49ac9e1973d489be67b73f4d448e7b4
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/admission.json
    sha256: 8716399383a1dd01518afa6b315e3d460df803f3451ded9b77f55b3c300ba917
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/authored.patch
    sha256: 73278a02d0d83b38ee2194414775f121073ebc860dd6ee760d50e9eb93bc7f39
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/baseline.txt
    sha256: ab27b4831d171b32375293880ac1451c6b38ad883eb815fc4df33c90ecd1e3d0
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/cases.ids
    sha256: 42567b18f4e113730a59bf6c719a25a64595dcc2ab5e6aa9e87bfd67eaf603c3
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/corpus.md
    sha256: 3f799bc64275bc3a934e8c2f3aef78695476261e4f4b6f3a860d4f90b37abc36
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/entry.md
    sha256: 48be7ee1159e5c3dcf653458151f8790dc7238f06a99c82b70e3d0f400487b3d
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/generated.sha256
    sha256: 3a19ce56e8567cea3cdb8e5c0190bf00641d4619eeda487dd38149e7ae64db0e
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/hook.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/project-evidence.patch
    sha256: 82bf573dc09e626ace53438e1dda822d558b6e39291dd3091f4b1f32003a6c93
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/reach-repaired.json
    sha256: fbf21f67f2f0fe7eff749bb596e3fb5e816c84a61de896cbf966962238af8283
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/reach-result.json
    sha256: 8a7a3764d5e49259d61cc7dbe44c24206bcec86b79e832dad2f429c39ed9df6c
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/reach-start.json
    sha256: 741f880297e98b12934a35f2a6fe8e927d3708a1c69279b71401cf2061388e7b
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/repaired.ids
    sha256: 1e7e019ff020b0f314b5eb3478a393cf4972e7067effa3d2f8eec6dc5a1d49e2
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/results.md
    sha256: ce454e8694fd396aee90189376303d1a5c70785a7a9948498686616582503d25
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/README.md
    sha256: bc72330cd479fefe5fdd01a82ce683f5da9252acf1c1b8aa62608b49cc880a8c
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/duplicate-observation.json
    sha256: 2f3123b3fc2bf31ce80d3d3aa19e111870f95a78afea4402afbee7bb47ed8f18
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/edge-changed_input.json
    sha256: 8f0ad654e1f6bce104681a243d46a4c2978473d10f679f1d57858bb2c4091fc1
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/edge-changed_model.json
    sha256: 7c29b543182f4e05b2b08ffd2c0cbb1db6c2fe42ab06dbafc054b618f942a50a
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/edge-original.json
    sha256: 57c56db3748c6b653df646f9449abfbc844dc071c04cbb5e2643106b24d60c71
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/ledger-0.md
    sha256: a8114276ad155be736a741ddc4c632409aa6c7aba63d66a6cd014ffa31929d68
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/ledger-1.md
    sha256: 03fc4af24a4f13b41beee497fcc83ca0f88049f0b678cc89f82610d25f793232
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/literal-observation.json
    sha256: 8fdba0c4b93d7a53a6acdbecb8b7078d32b1714b0b64d10ed6b1655dcb749d86
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/observations.json
    sha256: dbfc970c00e2d021bb7d146d22181382ab6e634708bf12b1a8ae075e1175b220
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/pack-0.json
    sha256: 82d6cd13dd682717426ac06ec7d7af3628bd98bf0eec750d8fae32411aa236a8
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/pack-1.json
    sha256: 55a9068c5eda2544ab1aacd339dae9fb6ca843216a66321b318b1031ceea2275
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/population-0.json
    sha256: ef82f086a60dc224411e9ba603320974b13a0631127296fff27607dcc952a564
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/population-1.json
    sha256: 48926518f0ce75eb10f6c727ada0b5cae5f3d20163ea506b2a69a0febd2c57b7
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/seed/repair.json
    sha256: 8108623e0473a9b1186c4670c0160e90f138fef171dad86785f81587d1ff3811
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-4/stops.ids
    sha256: 0ae2e479d9d85df6060fd80743b8181f95e556c2a1871e6e87cbd4bd00573fd0
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-4-r1/BRIEF.md
    sha256: 3d5855a72965f3809b5f6759c221ef545ad3a22d52c09eeed33309aaf194886d
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 5a486c823d20ed2c22e931c32e5de02a70332854cec93697c28b730abe4beddc
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-4-r1/brief.json
    sha256: c89417a9e1b79797de274794692c8ac1d5a4b826c8a1820c4cdbd98a4d9add6b
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-4-r1/review.md
    sha256: 806f1c427d866e08314e4bd0e492249956b4beb0f56dc161db7f630844aad4d2
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-4-r1/run.json
    sha256: 31ae75ab5dbf30645601f01a23748becc344c203a924dc6dc077c1258b5d6f52
---

# Claim

C4, O4 and phase 4 of O6 hold at c62a5edd. The [seeded trials](notes/phase-4/seed/README.md) exposed a literal-only repair under changed input and a duplicate host decision under a changed model. Both defects allowed an edge that the model refused. The repaired consumer followed the verdict under both changes.

## What shipped

The [entry](notes/phase-4/entry.md) at 589421de and the delegated [spec ruling](notes/phase-4-gate.md) at af8893db bound the [corpus](notes/phase-4/corpus.md). Candidate 3ec452f4 carried the six rules through the phase workflow, review briefs and evidence checks in both deliveries. Both seeded findings held the fixture ledger until repaired. A later edit remained unreviewed. The local plugin version is 0.2.49.

## Gate output (verbatim)

```text
17 passed, 516 deselected in 31.66s
7 passed, 1650 deselected in 7.36s
plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=b0eba5e0fe769ae556876e20bae47faf65025ffec232eca21db67a82ec37b723
```

See [candidate results](notes/phase-4/results.md), [stop controls](notes/phase-4/stops.ids), [final cases](notes/phase-4/repaired.ids) and [replay](notes/phase-4/reach-repaired.json). The staged tree c38acca95a4d384c08eb3a0e33d1d65407180487 matched on both machines. The branch check exited 0 on beast-3. The configured build root cannot attest execution of the removed arms. Retain 31 cumulative and 4 local dispositions. Optional project rules and phase branch checker were unconfigured. Release status exited 1 with the release ready after merge. No required skips.

## Review and dispositions

Gemini at high effort confirmed GND4-15-197-56 in the [independent review](notes/reviews/phase-4-r1/review.md) of 3ec452f4. It requested changes. The [ledger](notes/reviews/phase-4-r1/FINDINGS.md) records two hardening findings and one completeness finding. F1 attributed a missing ID to the previous edge. F2 lost the response shape on invalid settings. Both held with exit 1. F3 omitted positive and specific negative controls. The positive replay already worked. The added controls exposed both attribution failures on the reviewed code. All three were fixed at c62a5edd and verified on beast-3. No further independent round was selected.

## Refactoring review

Keep the existing ledger, stop controls and public model verdict. Separate invalid settings reporting from main to preserve its narrow dispatch role. The linked skills share review guidance. Reread components.rules, review.rounds, plugins.parity, plugins.release, subsystem.rule_check and subsystem.release. The live cleanup scan does not render briefs. Reading committed sync history cannot validate working evidence. The index checks changed metadata rather than public verdicts.

## Boundary -- what this result did NOT establish

Owners still judge scope, independence and legitimate external constraints. The evidence check does not run arbitrary supplied commands. The seed ledgers describe disposable repositories. Full CI is due at close. P denotes released dvtm 0.2.45, N these notes and MESSAGE the pending commit message.

Five measured controller turns verified entry and completion with 38, 32, 5, 7 and 4 observations. Retain the private usage evidence outside Git under the [ordinary protocol](notes/auto-intake.md). Against af8893db actual additions were 2,255 source, 410 tests, 33 fixtures and 1,108 generated. These reached 44%, 63%, 17% and 40% of approved upper bounds.

## Refuted premises

Read-only review fixtures can consult the simulated GitHub client. A refusal exit alone hid incorrect attribution. The simulated judge already produced an accepted outcome.

## Open questions

None for this phase. Carry the three plan questions to close.
