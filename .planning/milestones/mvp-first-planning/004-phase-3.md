---
milestone: mvp-first-planning
station: "phase-3"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-3
date: 2026-12-14
gates:
  - command: "\"$P/bin/dvt-python\" \"$P/skills/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/ontology_admission.py\" --root . start --kind phase --target mvp-first-planning/phase-03"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-3/reach-start.json\""
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility'"
    exit: 0
    output: "106 passed in 73.27s (0:01:13)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k 'run_starts_codex or under_codex or run_refuses_bytes or ledger_needs or a_repair_is_unreviewed or f3_the_watcher or panel_preflight or panel_freezes or review_panel_synthesis or changed_fails_status or a_diff_brief'"
    exit: 0
    output: "15 passed in 6.92s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k plan_triage"
    exit: 1
    output: "47 failed, 4 passed in 17.95s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k plan_triage"
    exit: 1
    output: "1 failed in 4.75s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k 'plan_triage and r1_regression'"
    exit: 1
    output: "9 failed in 27.33s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k plan_triage"
    exit: 0
    output: "69 passed in 198.05s (0:03:18)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility'"
    exit: 0
    output: "106 passed in 435.28s (0:07:15)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k 'run_starts_codex or under_codex or run_refuses_bytes or ledger_needs or a_repair_is_unreviewed or f3_the_watcher or panel_preflight or panel_freezes or review_panel_synthesis or changed_fails_status or a_diff_brief'"
    exit: 0
    output: "15 passed in 51.26s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k 'verified_native_review or verified_native_close or verified_native_repair_history or review_panel_published_helper_reads_authoritative_state or review_panel_declines_dispatch or verified_native_binding_survives_downgrade or verified_native_declarations or progress_r1_stale_at_approval or a_rounds_own_diff or a_ledger_row_after_a_blank_line or an_unfinished_round_fails_status'"
    exit: 0
    output: "20 passed in 450.29s (0:07:30)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k 'verified_native_required_panel or verified_native_panel_retry or progress_r1_amended_plan or progress_r1_merge or progress_r1_squash_integrity or progress_r1_crlf or mvp_first_resume_amended_command'"
    exit: 0
    output: "18 passed in 289.41s (0:04:49)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "303 passed in 451.60s (0:07:31)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k 'plan_triage and r2_regression'"
    exit: 1
    output: "7 failed, 2 passed in 18.10s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k plan_triage"
    exit: 0
    output: "78 passed in 167.79s (0:02:47)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k 'run_starts_codex or under_codex or run_refuses_bytes or ledger_needs or a_repair_is_unreviewed or f3_the_watcher or panel_preflight or panel_freezes or review_panel_synthesis or changed_fails_status or a_diff_brief'"
    exit: 0
    output: "15 passed in 33.76s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility'"
    exit: 0
    output: "106 passed in 368.81s (0:06:08)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "303 passed in 442.55s (0:07:22)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 43dcc37d --strict"
    exit: 0
    output: "changed against 43dcc37d (43dcc37): 115 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=e24114a929e2b349cac7ab59d76361a6076f34129426fa5e154caaff67fe4f0d"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-3/reach-start.json\" --output \"$K/p3-end-obligations.json\" --summary"
    exit: 1
    output: "e34d8c457d86aa6878285677f12f8feac2466e364bc1e18026c248686958e340 skills/phase/process-phase/scripts/phase_verification.py supply a disposition and replay scenario"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-3/reach-start.json\" --output \"$K/p3-end-reach.json\" --summary"
    exit: 0
    output: "enforced local: 29 obligations, 0 missing"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-3-r1\" --reviewer agy --wait"
    exit: 1
    output: "agy did not return a usable single-review stream"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-3-r1\" --reviewer agy --wait"
    exit: 1
    output: "the review subject changed during the run"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-3-r1\" --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-3-r2\" --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-3-r1\" \"$N/reviews/phase-3-r2\""
    exit: 1
    output: "reviewed: tests/test_tools.py (.planning/milestones/mvp-first-planning/notes/reviews/phase-3-r2)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 43dcc37d --pending \"$K/phase-3.message\""
    exit: 0
    output: "check: 6 commit(s) checked after 43dcc37d, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Numbered close record reaches main"
  reason: "The project runs the broad matrix at close. Local checks target the affected contracts."
evidence:
  - path: .planning/milestones/mvp-first-planning/001-plan.md
    sha256: 78a83f688cbd421c22d5f8ef4fec00049ccb2e074d6aa791128657a840bae046
  - path: .planning/milestones/mvp-first-planning/notes/mvp-first-planning-plan.md
    sha256: 26c77a290de79842bfb445c02e73c7d7f09f9251b2ed12d9b636c02429d30b89
  - path: .planning/milestones/mvp-first-planning/003-phase-2.md
    sha256: 0fd5b872c12f617e95059806753f31d326925f53587414f740f1e63a056e656d
  - path: .planning/milestones/mvp-first-planning/notes/phase-3-spec.md
    sha256: 25ab4f69a9cf321b60eb4fe694b2315073cfe800c9209807fbd70653da2abdff
  - path: .planning/milestones/mvp-first-planning/notes/phase-3-gate.md
    sha256: 191523920ff9d64ff7eda92d51080be832af6baf4f0f0fea459cda478138eba2
  - path: .planning/milestones/mvp-first-planning/notes/phase-3-answers.json
    sha256: 7e87fff51d5e5bccf66edecf90a9df41d69f5b7142fc85b54d4ec29a6f5890d5
  - path: .planning/milestones/mvp-first-planning/notes/phase-3-corpus/README.md
    sha256: 601697cf75412a1f858718030fbd8a211915f680d9532d41dfc947274fb59a75
  - path: .planning/milestones/mvp-first-planning/notes/phase-3/readiness-initial.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/mvp-first-planning/notes/phase-3/reach-start.json
    sha256: db83e38eb74d5af5e2f711d87dc41ac003186ff776a44640d03db74eac237e26
  - path: .planning/milestones/mvp-first-planning/notes/phase-3/reach-final.json
    sha256: b63ab640bfc1524b1a5f5730cda85be804f5ed489854ed74a9158d57a6739904
  - path: .planning/milestones/mvp-first-planning/notes/phase-3/usage.md
    sha256: 90782f0618dca8793b0c445046d192d0d893010527816af9d60ad3cfd5c82be5
  - path: .planning/milestones/mvp-first-planning/notes/phase-3/findings.md
    sha256: a550c143136b278dd7b5878112f1c7c6f4a58e01e4fd606a6f01aa800ea36c64
  - path: .planning/milestones/mvp-first-planning/notes/phase-3/verification.md
    sha256: 4266ac6c2cffebd0cee2d000b84fa656ea88dd69d5f951ad707b0d97840595aa
  - path: .planning/milestones/mvp-first-planning/notes/phase-3/review-status.txt
    sha256: 1d0003eea9f05205dc1484975e22730851cb945c26cdb878e5f143bda918dc89
  - path: .planning/milestones/mvp-first-planning/notes/phase-3/transport-failure.json
    sha256: 1043dad8fba179eac771f6067a72fa4ba07fa18a13f560f3f5eb9025d6b98f5d
  - path: .planning/milestones/mvp-first-planning/notes/phase-3/subject-failure.json
    sha256: ff75f81cc22896743bb5398fc7a6eb8c79762602dcede483f9d0ddd2a85c68dd
  - path: .planning/milestones/mvp-first-planning/notes/phase-3/repair-red.patch
    sha256: 13761ca46f57bd28627592a0dd1690d141bcccebd9260982f4fe212f65042b4f
  - path: skills/milestone/process-phase/scripts/review_tool.py
    sha256: e698d0f86cf0c4723425456b45ba6ae20468664d8952db2282bafc9e77c7bb07
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: 29876915ef4de17440e1d0bf230788a69f258cd8f32d1218fa8dec97b8f015ac
  - path: skills/phase/process-phase/scripts/milestone_state.py
    sha256: ed1b52d981e8cda351ad7f8a5c10fb3b6e5031b688d7daaf654f27ff165da839
  - path: skills/phase/process-phase/scripts/phase_verification.py
    sha256: 67f7da9afce46c954829bcb82d07ba144e81ef2f00dbc3ae204574e49c231459
  - path: skills/milestone/process-phase/references/review-convergence.md
    sha256: 685823feb0efec76fcb7ff432ceb0e861f5c4a320dae6049c1a764b4d58d9840
  - path: skills/phase/process-phase/references/plan.md
    sha256: 7e2ea52a5ccd3664f10fdb89b9215dbc19539c9777a8004c4fc19fc2d6f2388e
  - path: tests/test_review_tool.py
    sha256: af0358e2574ed2655d087c90ee3dbbea53cc5f64211863943f937f20daffe33b
  - path: docs/phase.html
    sha256: 2493008378a2bfe5e22f85b350781b57e0d78b68913389ed8c71c9d1071c5ad5
  - path: docs/milestone.html
    sha256: 4e758c18a30145c217c889e9dec266e02c967b44b1153132f0ca9a065811dc3c
  - path: .planning/milestones/mvp-first-planning/notes/phase-3/final-red.patch
    sha256: fd0f4b94f414cafbc7898b9a2202d3220b2ddc853fc0977421704d9ad62fcf71
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r1/review.md
    sha256: d95b79833e3b6e27a558eab28e42d0a2db8d0aac634fe4e5e6142ff84d5e93c7
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 1e485d639fe1c7086a45d8b366570b02da353bc1adfd55179918365df577dfc5
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r1/brief.json
    sha256: 19532d0a08830d16527a8de598646e7e50a41f4911c88c763755cbcc773832b6
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r1/run.json
    sha256: bb4bdfa0585ca789e999f7e19fe29480cb1e8b9fd54c1ca4797eecf7f224966c
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r1/diff.patch
    sha256: b8e07adb957878c3833543bb610c7cb648e98f3344a03deb438ce78675ba82ba
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 68fc787fddee74a082835877c37a902ba0c786d33d841269532e3addeb7d8b76
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r2/review.md
    sha256: 4498e503c4ce31b50c96ca77bb5f4855e3625eb6a22c623bdc2014f20a119043
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r2/BRIEF.md
    sha256: 635b3d6ee9324dd162d0d6761c589fc3f9558c39ce0d5ca00e31bfe190985959
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r2/brief.json
    sha256: 4b37131fe5f528be77562c63edf890d8b2e2294bf1a00ddd4ddeda37db0f86b4
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r2/run.json
    sha256: 3b5bdb82152596138bb84f7be7196f2b843cc1d65685547d750cc0219ddd5173
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r2/diff.patch
    sha256: 608657b1c0491776ec45f77e24f7a1d2e24bb00a67cf95369b6756fc950bd5af
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: f9e91e2b9e289bd99bc5faed4e192b6e759b564064ebdbcbf2b9d07cf35004fb
  - path: devtools/PLUGIN_VERSION
    sha256: bb3db68c7005dee2ba048079b9eb034320aaeef59a16196d7b5b3b22f559d2c6
  - path: devtools/plugin_parity.py
    sha256: f7ecb3735292e2e8c903097240a592f61d03d46c3331e6802edda407e24d11b6
  - path: devtools/ci_local.sh
    sha256: bd4c37bb7943910c40af0364deb260e313a6d8312d233234e51d4571c376bb69
  - path: devtools/release_plugins.py
    sha256: a5ffc217151778b6a1b88f12080e310ed54021d86286e3bf1b2ad93c025886f8
  - path: devtools/plugin_inventory.json
    sha256: 20a1ba206b01df496c7a1cf157b9b8e524f7b7e46e6d585d90c02e90e8955bbd
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: e1e3679e3afc9a4a4312423b537a7c5809367e9642dee69da2adfa0f3b7388e4
  - path: tests/test_plugin_parity.py
    sha256: 13f0b9b310a2fe1d201c966048d2e2ea3e10fc0fb648567be3809f991bcd43d9
  - path: tests/test_plugins.py
    sha256: 2a7ae8f57f027f506d09da40ee75a1e26f3cd565f8abd1a13a04e101de44fa9e
  - path: tests/test_tools.py
    sha256: 79b7472232a6439449e461f04e86148ae7a66def23b53d585c72a2ecec233740
  - path: .devtools/reach-evidence.json
    sha256: 72bf12bda7f5c1825b391c9587cd1b63d9e0cdbb767a46396943f9fcd489fdd8
  - path: .devtools/components/COMPONENTS.md
    sha256: d23b44efe975d33b8ffb0669d9fcda311d2ccfdd2755ac0297c00ffa057c581e
---

# Claim

C4–C5 and O5. Both plugins check a retained plan review and classified findings before accepting an approval. Managed milestone plans need a review. A roadmap without a selection still needs none. Review dispatch checks the history, explicit grant and measured stops before launching.

## What shipped

[Delegated approval](notes/phase-3-gate.md) at 17575146 preceded the red cases at e6593428. A complete ledger and one missing F2 had both been accepted. The first changed reader admitted the complete ledger and refused the omission. Full panel replay and plan removal still needed work. The [verification map](notes/phase-3/verification.md) covers both entries, both installations and the repaired controls. The plan review uses the pin and actual Git history. The owner may account for a repair, with no implied review of changed bytes. Preserve existing action and review permissions. The shared and generated changes ship locally as 0.2.17.

Gemini 4 Neon requested changes twice. One reviewer is one reviewer. The [initial ledger](notes/reviews/phase-3-r1/FINDINGS.md) classifies five findings at 6d2c53ea, repaired at 64d0334d. The [repair ledger](notes/reviews/phase-3-r2/FINDINGS.md) records three at 64d0334d, repaired at d069b067. Two traced to earlier repairs. Stop here under both convergence and the round limit. The helper reported completed reviews and no ledger error. Status exited 1 because the final edits have regression evidence and no independent opinion.

## Gate output (verbatim)

The entries give the commands and verbatim output excerpts. P is the released dvtm 0.2.14 root. N is this milestone’s notes directory. K denotes private scratch storage. The checks retain the default project exclusions. Test workers run in disposable checkouts on beast-3 with Python 3.11 and the pinned GND tool. Client names in tests are harness arguments.

    $ "$P/bin/dvt-python" "$P/skills/workflow-routing/scripts/setup.py" resolve --project . --harness codex --requested milestone
    milestone
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/components/scripts/ontology_admission.py" --root . start --kind phase --target mvp-first-planning/phase-03
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/install.py" --phase-readiness --root . --target origin/main
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" begin --target origin/main --state "$N/phase-3/reach-start.json"
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 67%]
    ..................................                                       [100%]
    106 passed in 73.27s (0:01:13)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k 'run_starts_codex or under_codex or run_refuses_bytes or ledger_needs or a_repair_is_unreviewed or f3_the_watcher or panel_preflight or panel_freezes or review_panel_synthesis or changed_fails_status or a_diff_brief'
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 6.92s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k plan_triage
    47 failed, 4 passed in 17.95s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k plan_triage
    1 failed in 4.75s
    exit 1
    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k 'plan_triage and r1_regression'
    9 failed in 27.33s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k plan_triage
    bringing up nodes...
    bringing up nodes...

    .....................................................................    [100%]
    69 passed in 198.05s (0:03:18)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 67%]
    ..................................                                       [100%]
    106 passed in 435.28s (0:07:15)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k 'run_starts_codex or under_codex or run_refuses_bytes or ledger_needs or a_repair_is_unreviewed or f3_the_watcher or panel_preflight or panel_freezes or review_panel_synthesis or changed_fails_status or a_diff_brief'
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 51.26s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k 'verified_native_review or verified_native_close or verified_native_repair_history or review_panel_published_helper_reads_authoritative_state or review_panel_declines_dispatch or verified_native_binding_survives_downgrade or verified_native_declarations or progress_r1_stale_at_approval or a_rounds_own_diff or a_ledger_row_after_a_blank_line or an_unfinished_round_fails_status'
    bringing up nodes...
    bringing up nodes...

    ....................                                                     [100%]
    20 passed in 450.29s (0:07:30)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k 'verified_native_required_panel or verified_native_panel_retry or progress_r1_amended_plan or progress_r1_merge or progress_r1_squash_integrity or progress_r1_crlf or mvp_first_resume_amended_command'
    bringing up nodes...
    bringing up nodes...

    ..................                                                       [100%]
    18 passed in 289.41s (0:04:49)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 95%]
    ...............                                                          [100%]
    303 passed in 451.60s (0:07:31)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k 'plan_triage and r2_regression'
    7 failed, 2 passed in 18.10s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k plan_triage
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 92%]
    ......                                                                   [100%]
    78 passed in 167.79s (0:02:47)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k 'run_starts_codex or under_codex or run_refuses_bytes or ledger_needs or a_repair_is_unreviewed or f3_the_watcher or panel_preflight or panel_freezes or review_panel_synthesis or changed_fails_status or a_diff_brief'
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 33.76s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 67%]
    ..................................                                       [100%]
    106 passed in 368.81s (0:06:08)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 95%]
    ...............                                                          [100%]
    303 passed in 442.55s (0:07:22)
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 43dcc37d --strict
    changed against 43dcc37d (43dcc37): 115 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=e24114a929e2b349cac7ab59d76361a6076f34129426fa5e154caaff67fe4f0d
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-3/reach-start.json" --output "$K/p3-end-obligations.json" --summary
    e34d8c457d86aa6878285677f12f8feac2466e364bc1e18026c248686958e340 skills/phase/process-phase/scripts/phase_verification.py supply a disposition and replay scenario
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-3/reach-start.json" --output "$K/p3-end-reach.json" --summary
    enforced cumulative: 44 obligations, 0 missing
    enforced local: 29 obligations, 0 missing
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/phase-3-r1" --reviewer agy --wait
    agy did not return a usable single-review stream
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/phase-3-r1" --reviewer agy --wait
    the review subject changed during the run
    exit 1

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    component search exited 0
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/phase-3-r1" --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/phase-3-r2" --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" status "$N/reviews/phase-3-r1" "$N/reviews/phase-3-r2"
    reviewed: tests/test_tools.py (.planning/milestones/mvp-first-planning/notes/reviews/phase-3-r2)
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/coders/scripts/coders_tool.py" check --base 43dcc37d --pending "$K/phase-3.message"
    check: 6 commit(s) checked after 43dcc37d, 0 refused
    exit 0

## Usage, size and reachability

The [usage checks](notes/phase-3/usage.md) cover six supervised turns with 273 observations, no missing rows and no trace issues. Each entry and completion exited 0. Session identifiers and traces remain private.

Git added 653 lines in the review helper against 500, 47 in callers against 155 and 49 in the parity, version and pin files against 75. The phase added 723 lines of tests against 430, 42 fixture lines against 70 and 179 guidance lines against 145. The larger costs reflect replay and both rounds of regression cases. Use the existing proof and scanner fixtures in phase 4. Count 3,354 generated lines separately. Exclude project evidence and generated component pages.

From f1b498de and the phase base 43dcc37d the build roots at d069b067 required 73 dispositions. The [final report](notes/phase-3/reach-final.json) binds tree c7a3b607e161206899e16ff52b5c4187fbed9f41 with replay evidence, 44 cumulative and 29 local obligations, none missing. Build replay does not exercise transition branches. Those have separate executable controls.

## Boundary

One timeout and one subject-change failure yielded no retained answer before round one. The coordinator restored notes during the second attempt. The helper refused it. Both records are separate. Only the two verified responses supplied findings. Omitted generated files and unchanged code limit both packet reviews. Offline controls exercise installed clients and synthetic reviewer replies. They cannot establish production availability or owner intent. The historical 15 + 13 + 14 counts establish 42 reports alone. Project rules and a phase branch checker are absent from the staged hook configuration. The full CI matrix remains due on main. No change to providers, capture transport or publication.

## Open questions

003 Q2 is reproduced. Removing only the first admission while retaining accepted and integration files allowed a changed prototype at gap approval on 6d2c53ea. Wave 2 refused but a fresh wave 1 started. Carry that case to phase 4 under C3 and C6. Verify the outcome at close.

## Refuted premises

An available run did not prove that every ID survived, that a roadmap change was authorized or that a ruling was durable. The suggested bypass with a differently named informal plan actually failed closed. A changed named plan did escape a standalone Full check. Replaying a verified historical draft needs different evidence from reading the current draft.

## Refactoring review

Refactors EXECUTED. Move finding recognition to one shared reader for plan and phase evidence. Share settings overlay logic between current and committed project inputs. Separate build_offline_plan_review from milestone_setup, preserving real brief generation and both successful and missing-answer probes. The measured examples, caller selections, strict index and paired installation checks cover these changes.
