---
milestone: gnd-first-mvp-first
station: "phase-1"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-15
gates:
  - command: "\"$P/bin/dvt-python\" \"$P/skills/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/ontology_admission.py\" --root . start --kind phase --target gnd-first-mvp-first/phase-01"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-1/reach-start.json\""
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base b1bc7e9a --strict"
    exit: 1
    output: "note: --strict fails while a component's reread: line is unanswered: edit the entry's does or verbs, or add or update its reread: line"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base b1bc7e9a --strict"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --trials --require"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --branches --require"
    exit: 0
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.46 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/rules_check.py check --base b1bc7e9a"
    exit: 2
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-1/reach-start.json"
    exit: 1
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-1/reach-start.json"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "component search exited 0"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-1-r1\" --reviewer agy --wait"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-1-r2\" --reviewer agy --wait"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-1-r1\" \"$N/reviews/phase-1-r2\""
    exit: 1
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" status --planning --milestone gnd-first-mvp-first --phase phase-1 --base 0371be43d4479bc889dbe850458e2266a5df5afa --candidate 0e14b6dcb8d81d7f170dfa474dc2b4991560efb0 --format json"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base b1bc7e9a --pending \"$MESSAGE\""
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core"
    exit: 1
    output: "48 failed, 927 deselected in 166.95s (0:02:46)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gnd_first_core and (T1-edges or T4) and dvtm and codex' --tb=short"
    exit: 0
    output: "4 passed, 971 deselected in 53.46s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core"
    exit: 0
    output: "48 passed, 927 deselected in 367.78s (0:06:07)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'test_mvp_first_milestone or test_mvp_roadmap_listing or test_plan_rules_with_real_gnd'"
    exit: 0
    output: "55 passed, 920 deselected in 113.95s (0:01:53)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_branch_rules.py tests/test_phase_trial_rules.py tests/test_search_rules.py"
    exit: 0
    output: "10 passed in 5.52s"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=f0f976b42f50df732a62ed0cae64b64166eb70eac2ae9c65ec627fc76133f77f"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py"
    exit: 0
    output: "285 passed in 3183.73s (0:53:03)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_sync.py -k 'test_no_text_points_into_a_synced_copy or test_a_synced_copy_still_reads_the_settings_beside_it or test_every_skill_a_project_syncs or test_paired_first_transition or test_paired_invocation or test_paired_catalog or test_both_examples_deliver or test_upgrade_preserves_custom_copied_gnd_pin_workflow'"
    exit: 1
    output: "4 failed, 18 passed, 409 deselected in 7.53s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_sync.py -k 'test_no_text_points_into_a_synced_copy or test_a_synced_copy_still_reads_the_settings_beside_it or test_every_skill_a_project_syncs or test_paired_first_transition or test_paired_invocation or test_paired_catalog or test_both_examples_deliver or test_upgrade_preserves_custom_copied_gnd_pin_workflow'"
    exit: 0
    output: "22 passed, 409 deselected in 8.67s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py"
    exit: 0
    output: "32 passed in 299.21s (0:04:59)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py -k 'test_parity_behavior_before_tag or test_the_first_release_tags_the_version_in_the_tree'"
    exit: 0
    output: "13 passed, 26 deselected in 301.32s (0:05:01)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'test_plan_rules_need or test_wave_adopt or test_approved_phase_gap_wave or test_solo_wave or test_parallel_wave or test_gap_wave or test_wave_replays or test_wave_accept_alternate'"
    exit: 0
    output: "50 passed, 925 deselected in 775.34s (0:12:55)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'test_estimate_actual_roadmap or test_estimate_actual_partial_set_and_pointer or test_estimate_actual_missing_roadmap or test_planning_growth_advisory_dispatch'"
    exit: 0
    output: "7 passed, 968 deselected in 43.39s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core"
    exit: 0
    output: "48 passed, 927 deselected in 430.63s (0:07:10)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gnd_first_core_review and ((dvtm and not claude) or two_failures)' --tb=short"
    exit: 1
    output: "6 failed, 2 passed, 990 deselected in 21.83s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gnd_first_core and (T1-edges or T4) and dvtm and codex' --tb=short"
    exit: 0
    output: "4 passed, 994 deselected in 50.77s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gnd_first_core_review and ((dvtm and not claude) or two_failures)' --tb=short"
    exit: 0
    output: "8 passed, 990 deselected in 35.85s"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=0ac8e0de59fdb08afb221a3a49f0b612c8a2b4a60689ead1dcdbeea0c8e01582"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core"
    exit: 0
    output: "71 passed, 927 deselected in 483.29s (0:08:03)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'test_mvp_first_milestone or test_mvp_roadmap_listing or test_plan_rules_with_real_gnd'"
    exit: 0
    output: "55 passed, 943 deselected in 143.48s (0:02:23)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'test_plan_rules_need or test_wave_adopt or test_gap_wave or test_wave_replays or test_estimate_actual_roadmap or test_estimate_actual_partial_set_and_pointer or test_planning_growth_advisory_dispatch'"
    exit: 0
    output: "9 passed, 989 deselected in 81.87s (0:01:21)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'prerequisite or mvp or missing_proof or parity_selection'"
    exit: 0
    output: "18 passed, 267 deselected in 137.90s (0:02:17)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py"
    exit: 0
    output: "32 passed in 277.58s (0:04:37)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py -k 'test_parity_behavior_before_tag or test_the_first_release_tags_the_version_in_the_tree'"
    exit: 0
    output: "13 passed, 26 deselected in 274.36s (0:04:34)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_sync.py -k 'test_no_text_points_into_a_synced_copy or test_a_synced_copy_still_reads_the_settings_beside_it or test_every_skill_a_project_syncs or test_paired_first_transition or test_paired_invocation or test_paired_catalog or test_both_examples_deliver or test_upgrade_preserves_custom_copied_gnd_pin_workflow'"
    exit: 0
    output: "22 passed, 409 deselected in 12.17s"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Once at milestone close on beast-3"
  reason: "Keep the first result and each addition focused"
evidence:
  - path: .planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md
    sha256: df4ea39f9d01c3dfe4cb73ab40a8765dc32853fdb838a1f1b69976388cee09b6
  - path: .planning/milestones/gnd-first-mvp-first/notes/auto-intake.md
    sha256: 07c65f68b1b69d250bda35ef7705f21c6f492000b513425f26cf37fd6f8cee9a
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1-spec.md
    sha256: 3a822586e3dbeef028c360c327ef89be19f8f48f50573751540e07cdb172aabb
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1-gate.md
    sha256: a969d4867e9bbd5af25fcf056520b180757ce8533822193057559830b719a72e
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1-corpus/README.md
    sha256: 81ace6227c5b3f023adb1aca08f55c01ce0abfef9c5abeebb2bc4f63c9cb5a13
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1-corpus/answers.md
    sha256: bf6c32a2e404a9fe3654efb6515687f2f1731316c1d1f3052d79f0b09e69620c
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/admission.json
    sha256: ed68fe3915b8361a03bfd509f6dae02ad37c3d1b0cbfe7e80df5e1e3401179d3
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/readiness.md
    sha256: 7e426c9ba2b7dbf707144b843d67d669845b5efbd18173883a838859d4c9a225
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/controller.md
    sha256: e410c9a3ccb912d353745526c55d70648e00dbc6010bdeba5aaa2c1f79c2dab5
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/baseline.md
    sha256: 8494338b07a10599367ad8de8b4ad7e93d5080628d6188a38e8a391254e1e1d4
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/checkpoint.md
    sha256: 970f09f272f0da5be5326b1ac3bb13d8823c2fbb294110ffd593aee71253dffd
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/red.ids
    sha256: 0e0691518b669d5928f6fd136c8f5d27a085b41a17c6cc3c3f52d529e99de1ba
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/repaired.ids
    sha256: 33be5352ef5d1da3332a27c98d323e224030f4457c455c2954b3ecc5ff963d34
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/verification.md
    sha256: b9580f3be8aaa5d7a5e96abeedc3deb520391a883e3060a1839d9db36fa695f1
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/results.md
    sha256: aeeea9af686560a7e90bb62a991175d4aca69e19194031bedf9cf1dac81c0e41
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/review-authority.md
    sha256: fb0768071ff55a0d15de9f13b2d4e10cc4e1ba3ea07b0d6aeff9c580b1b968cd
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/generated.sha256
    sha256: 8e519fbc2a6fb6a23c1a556800d18155af16f9934416b6d5e2b588c2e06a726d
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/authored.patch
    sha256: 215354ba8085db1a9183ebce99a2a27a448a3ba10047330b95612fb31149587b
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/project-evidence.patch
    sha256: 5b2aab77a4312fddc65b912f3a71f80dee9a3696100d29b39ca9ec3a3de5ee1a
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/reproduction.md
    sha256: 4374eb3cfd950b8dafb30f5e5e37765f480aac7d459b2e2ce727f2da6f6e3983
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/reach-start.json
    sha256: 69b347e5067ce529145ae26af0ac8f18d9d7a23f6bfc2d6b8cd1311cce940b93
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/reach-repair.json
    sha256: f90d9b0f7c9e0dbe6547b83ad951722123163a98d510a9c1d93ddb5d30222231
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-1/estimate-repaired.json
    sha256: 341f9570fbec150a1c8f8c36adfdaa9a6528bdc3ee914ace1cde2a2c620a903f
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 514b999f1e64a4cd0e7a407ab5e4ac77e537549dabe5310c8390f63e6c4d6d8c
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-1-r1/brief.json
    sha256: 64178131d0dc1f0770a065f1003959f08f76b2dd234e4a499ef5f0eb4289123e
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-1-r1/run.json
    sha256: 96c7293cee254876f409026230e83ae5bfc520e251ab45afae08c8dfe9a6697c
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-1-r1/review.md
    sha256: 857b51dacc340f1c1fd8fdbe88a8add177e75cb043124344a6c8a2fe683f8e8f
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: a57b243b9e3a0aeb5e8af4e85446336528a1b99a85c8a3e266c98573516fe844
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-1-r2/BRIEF.md
    sha256: f9a3ec4f1714af23911289dc83e063518ab0caaad108bc6309a03026aa761855
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-1-r2/brief.json
    sha256: 2c643533731991083f03df6ad433a9338351892595810c0ebd4c6da02e5565c1
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-1-r2/run.json
    sha256: bf2c84b8711e1848b1ff7d044f3090e14d33be0b347be3277e3a5240282cd64e
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-1-r2/review.md
    sha256: 6b73c2299cc1f4ec6e3967de8f5371c5fb782380dd959c05e00ab9f3cd4cc2bc
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: eb16bca39f16e77b09656c48ecb6823df52b3f6b71004d6799630b9249aa0467
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: 9e2cf51a34dfeb9c1da2eb79b15ec00848e8a75e131fe34b0d6b391382a69f20
  - path: skills/phase/process-phase/scripts/milestone_state.py
    sha256: d21cb6125babb7844c9bbaa3aed63d0e5e4a302b47a4215a7faddbb07ad85e2d
  - path: skills/components/scripts/rules_check.py
    sha256: 0e89ed6479bdaa29bf72177a85dfec950f976b2a43be32e0d589ebfac1e23bba
  - path: skills/components/references/phase-prerequisite-rules.json
    sha256: 782aaacfb9af09ecd1712c61a4f5059b0397f95f29cb9e38bd31368259cf78c8
  - path: devtools/plugin_inventory.json
    sha256: 370fa5703af742c88049f673d3e4be702b824f8b09d67d2adbc44357c6429d7a
  - path: tests/test_tools.py
    sha256: cb9d307cff3e592ae8a2a2c20e5006ada722cb912c60637dd696391bf97438a1
  - path: devtools/plugin_parity.py
    sha256: 84ea3fa559a1306697411792b422fbaa653550c42bac9a65dd89644505497ffe
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 83f90a2167e9e1099e0a7414669f0c67c6bb1e11ffa721c2b1ba9be69cad971e
  - path: devtools/ci_local.sh
    sha256: ca6d4a0aaba36fce139be90288b87c5ee0f66ca51231a1c84396a42335db542b
  - path: devtools/release_plugins.py
    sha256: 39a6e414a0b9338f1a15597b83308d87f0ca39ead828c9b8820e58edb12c65b4
  - path: tests/test_plugin_parity.py
    sha256: f2ca6979c663eb7e553e78fab7c40821182b393d58fe9b5932ac814523b42a6d
  - path: tests/test_release_plugins.py
    sha256: 4f561332e61085122acea46b8a3871132ce52c1bd45e0d252fc1031e95f0b25d
  - path: skills/components/references/rules.md
    sha256: 1376d60e628b82cade69befb11133a942f5258bf1e448e5cf9484b4c46b8056d
  - path: skills/milestone/start-milestone/SKILL.md
    sha256: b37e5804e85cb94d7370134b5b57cb88721b608191b3381d662a9e8f480d2615
  - path: skills/milestone/process-milestone/SKILL.md
    sha256: f3a735e0b621f930a612ccfc1bd21e18a99f40642c13edabd50cc2bced4303a9
  - path: skills/milestone/process-phase/SKILL.md
    sha256: adc0721bdade262885fb8d00a6bfd7c02fd701454d7f96fd3736c4b5c270148d
  - path: skills/phase/process-phase/SKILL.md
    sha256: afd170f98b2d94c776caa5b41130b5bc83064da227558a8362c203d5655c5758
  - path: skills/phase/process-phase/references/plan.md
    sha256: 7331cd326e4706ce2ebdc165db244755fde0432729487c753035bb4bed07965e
  - path: docs/milestone.html
    sha256: c551bedd903ae585b998b88fe478edd6b8445483d8e60963dbc7b1edf2423618
  - path: docs/phase.html
    sha256: 9bfb5bb381b51441ff1e8cd84684ab458c6f523f4ee885602790fa2ec6c8861e
  - path: docs/components.html
    sha256: 80cd0cfd821c4c296dc2ebe6d3011f429794aeecdc002f964d06488abb4843ce
  - path: tests/test_plugins.py
    sha256: 9d3183b08e4c845bcfe27f660ab7577ae48e5a374cc7324018c0e46d043c543c
  - path: .devtools/reach-evidence.json
    sha256: d27c53a07457c1f5abc37badfc9c42e7c08a09f7b5cd7ebf6a7078280febcf4f
  - path: devtools/PLUGIN_VERSION
    sha256: 4d10f78def1356585ecaae965e823e499cb0fc11ffe03aa5cb54c9ac41c8a0a5
---

# Claim

The C1 scanner gate exited 0 for 71 cases, including all 48 original controls, and installed parity exited 0 for both packages.

## What shipped

O1 is the core. A plan or roadmap CONTEXT can select one first result. The phase tool checks the input tree and observes the locked outputs or a scoped constraint. The components rule pack decides whether those observations support each prerequisite and whether the edge scan was complete. The proposal command neither runs the declared command nor grants permission. The milestone reader binds the result to its plan ruling. The roadmap retains the identity in the approved plan set. Entry still checks the prior core proof and execution authority.

O6 continues through each addition. The 0.2.46 build includes both workflows and the same rule pack in dvtp and dvtm. Both clients' invocation policies and the existing aliases are preserved. The installed probes check examples and an unavailable runtime. The real GND selection also changes the rule, removes a rule and tests empty and incomplete observations. See the [spec](notes/phase-1-spec.md), [delegated gate](notes/phase-1-gate.md) and [implementation evidence](notes/phase-1/verification.md).

## Gate output (verbatim)

P denotes the released dvtm 0.2.45 directory, N this milestone's notes and MESSAGE the pending commit message. The command and output pairs above retain the runner summaries. All tests and local CI used beast-3. The core failed first at the [checkpoint](notes/phase-1/checkpoint.md). No additions started during recovery. The first complete recovery used the exact original 48 cases. Delivery initially exposed four obsolete expectations. The final regression set includes the original case IDs and 23 additional examples. The broad parity file used the first rendered candidate. After repair, we reran the affected parity controls and the installed matrix. The standalone parity command also refused a partially transferred catalog once. The rerun followed verification of both hashes.

    48 failed, 927 deselected in 166.95s (0:02:46)
    48 passed, 927 deselected in 367.78s (0:06:07)
    6 failed, 2 passed, 990 deselected in 21.83s
    8 passed, 990 deselected in 35.85s
    71 passed, 927 deselected in 483.29s (0:08:03)
    plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=0ac8e0de59fdb08afb221a3a49f0b612c8a2b4a60689ead1dcdbeea0c8e01582

The initial [readiness check](notes/phase-1/readiness.md) and [controller approval](notes/phase-1/controller.md) address the worktree and capture failures. The released controller verified entry and matching completion, exit 0 on five implementation calls with 21, 50, 28, 4 and 32 observations. The separate qualification recorded one. Rechecking all completed observations exited 0 with no trace issues. No private run identifiers are published.

## Review and dispositions

The [first reviewer packet](notes/reviews/phase-1-r1/FINDINGS.md) ended before product code. Its one finding was reproduced. The [owner-authorized replacement](notes/phase-1/review-authority.md) used the released explicit-file mode to carry the authored diff from b1bc7e9a to a6a26792, with installed copies represented by hashes and checked parity. Gemini confirmed the final marker. The [review](notes/reviews/phase-1-r2/review.md), [ledger](notes/reviews/phase-1-r2/FINDINGS.md) and [tests](notes/phase-1/reproduction.md) record F1–F4 fixed in 0e14b6dc and F5–F6 rejected. The reviewer confirmed the rule alternatives, read-only observation and independent authority. The replacement was a phase diff review, with no independent opinion on the spec.

## Refactoring review

Executed. Use the same plan-set identity in growth, admission, replay and gap checks. Reuse the existing declaration classifier for ordinary prose and one helper for both current and historical milestone diagnostics. The gate checks a prior ruling at the approval commit, avoiding a repeated first-parent assumption at every snapshot. The changed-code review found no separate policy decision in the evidence reader. The offline judge double is isolated in test infrastructure.

Deferred. The phase script still coordinates several independent readers. A shared record reader is the subject of O3. Moving unrelated phase commands would widen the change without improving the first prerequisite decision.

## Boundary -- what this result did NOT establish

One reviewer is one reviewer. The reviewer could read only the supplied material and could not execute tests. Review status exited 1 because 23 changed files postdate the review. The repaired bytes received regression checks and no further independent review. This is an ordinary milestone record, with no native Claude attestation. The owner authenticates constraint legitimacy and the provenance of observations. Local tests exercise command routing and disposable projects. They establish neither live client behavior nor release publication. The optional project rule pack is absent. The [reachability comparison](notes/phase-1/reach-repair.json) covers 18 obligations against each base and zero missing rows. Build replay cannot prove the removed arms ran. Full CI awaits close. The reviewed patch files preserve Git context spaces exactly.

The [measured cost](notes/phase-1/estimate-repaired.json) compares 0371be43d4479bc889dbe850458e2266a5df5afa with 0e14b6dcb8d81d7f170dfa474dc2b4991560efb0. The only approval was the original. Both estimate and original SHA-256 are 3a822586e3dbeef028c360c327ef89be19f8f48f50573751540e07cdb172aabb. Source added 1,678 against 190–400 (4.195× the upper bound), tests 485 against 160–360 (1.347×), fixtures 42 against 45–150 (0.28×), generated 1,792 against 400–2,600 (0.689×). Source includes 612 reach evidence lines and 413 component index lines. The remaining 653 include both approval adapters and paired delivery. Preserve the measured categories. Scope the next addition to one existing selection reader and separate the allowance for evidence and regenerated index pages.

## Refuted premises

The installed CLI did not inherit the original checkout's trusted hooks. See the controller evidence above. The [checkpoint](notes/phase-1/checkpoint.md) also disproved that existing proof checks refused changed prerequisite evidence. The first review demonstrated that transport success alone does not establish receipt of a full diff.

## Open questions

- cost-source · next planning decision or close · Why did source add 1,678 lines against 400, and how can the next addition be narrowed?
