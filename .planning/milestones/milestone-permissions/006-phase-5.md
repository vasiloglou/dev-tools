---
milestone: milestone-permissions
station: "phase-5"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-5
date: 2026-12-14
gates:
  - command: "\"$X\" \"$S/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$X\" \"$S/components/scripts/ontology_admission.py\" --root . start --kind phase --target milestone-permissions/phase-05"
    exit: 0
    output: ""
  - command: "\"$X\" \"$S/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
    output: ""
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-5-reach-start.json\""
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py bump"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py bump"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py bump"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py bump"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write"
    exit: 0
    output: ""
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base HEAD~1"
    exit: 0
    output: "check: 1 commit(s) checked after HEAD~1, 0 refused"
  - command: "\"$X\" \"$T\" status \"$N/reviews/phase-5-r1\""
    exit: 0
    output: ".planning/milestones/milestone-permissions/notes/reviews/phase-5-r1: phase review by agy (gemini-4-neon-high), done, 3 finding(s) in the ledger"
  - command: "\"$X\" \"$T\" status \"$N/reviews/phase-5-r2\""
    exit: 1
    output: ".planning/milestones/milestone-permissions/notes/reviews/phase-5-r2: phase review by agy (gemini-4-neon-high), done, 3 finding(s) in the ledger"
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base 06d1ace34c27c9bb4e7d9bdbcdede63f90838e74 --pending \"$J/p5-record.msg\""
    exit: 0
    output: "check: 6 commit(s) checked after 06d1ace34c27c9bb4e7d9bdbcdede63f90838e74, 0 refused"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_permissions_journey.py -q"
    exit: 1
    output: "26 failed, 2 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_permissions_journey.py -q -k 'test_r1_' --tb=short"
    exit: 1
    output: "36 failed, 1 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_permissions_journey.py -q -k 'test_r1_' --tb=short"
    exit: 0
    output: "37 passed"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-5 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-5 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 156 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-5 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-5 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 66 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-5 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-5 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 42 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-5 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-5 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 15 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 184 paths, 50 executable pairs, 0 skipped, sha256=9e090378b4164cc4ebe618b4abafdb8196db62b40c1c2c3f4ed63bd0034dcc8d"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.24 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base 06d1ace34c27c9bb4e7d9bdbcdede63f90838e74 --strict"
    exit: 0
    output: "changed against 06d1ace34c27c9bb4e7d9bdbcdede63f90838e74 (06d1ace): 63 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-5-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "f86b9c1559ca6cb3e655f3a0692875cf7e8c821179a65843d5b0ed07a0b02c11 skills/milestone/process-phase/scripts/milestone_grants.py supply a disposition and replay scenario"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py -k claude_validates -q"
    exit: 0
    output: "3 passed, 184 deselected in 1.40s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_handoff.py -q"
    exit: 0
    output: "137 passed in 178.21s (0:02:58)"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-5-reach-start.json --summary --output \"$g/finalReach.json\""
    exit: 0
    output: "enforced local: 20 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_plugins.py -q"
    exit: 0
    output: "358 passed in 268.05s (0:04:28)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py tests/test_workflow_routing_guard.py -q"
    exit: 0
    output: "158 passed in 167.34s (0:02:47)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_permissions_journey.py -q"
    exit: 0
    output: "33 passed in 341.26s (0:05:41)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_handoff.py tests/test_sync.py tests/test_plugins.py -q"
    exit: 1
    output: "479 passed, 16 errors in 518.95s (0:08:38)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k 'progress_native_journey or progress_native_delivery or progress_identity_and_routing or progress_r1_delegated_history or progress_r1_plan_delegation or progress_receipt_contract or progress_checkpoint_and_amendment or progress_cross_project_and_plan_gate or phase_directory_alone_ships' -q"
    exit: 0
    output: "17 passed, 608 deselected in 177.72s (0:02:57)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py tests/test_milestone_permissions.py -q"
    exit: 0
    output: "65 passed in 31.82s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_actions.py tests/test_milestone_grants.py -q"
    exit: 0
    output: "138 passed in 390.89s (0:06:30)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py tests/test_workflow_routing_guard.py -q"
    exit: 1
    output: "1 failed, 157 passed in 457.27s (0:07:37)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'capture or milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration or grant or dispatch' -q"
    exit: 0
    output: "93 passed, 94 deselected in 610.51s (0:10:10)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 184 paths, 50 executable pairs, 0 skipped, sha256=0f9f90d7564e41b6784be63a5ac24095a2cd19f0765afee958c595f3d29f2199"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.25 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base 06d1ace34c27c9bb4e7d9bdbcdede63f90838e74 --strict"
    exit: 0
    output: "changed against 06d1ace34c27c9bb4e7d9bdbcdede63f90838e74 (06d1ace): 73 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-5-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "ab29fc73ec5558badb05a1a1234cab97475155ecf6db33c92ffcdc4e7b015910 skills/milestone/process-phase/scripts/milestone_grants.py supply a disposition and replay scenario"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-5-reach-start.json --summary --output \"$g/finalReach.json\""
    exit: 0
    output: "enforced local: 20 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_permissions_journey.py -q"
    exit: 0
    output: "70 passed in 215.50s (0:03:35)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_plugins.py -q"
    exit: 0
    output: "358 passed in 200.34s (0:03:20)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k 'progress_native_journey or progress_native_delivery or progress_identity_and_routing or progress_r1_delegated_history or progress_r1_plan_delegation or progress_receipt_contract or progress_checkpoint_and_amendment or progress_cross_project_and_plan_gate or phase_directory_alone_ships' -q"
    exit: 0
    output: "17 passed, 608 deselected in 97.84s (0:01:37)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py tests/test_milestone_permissions.py -q"
    exit: 0
    output: "65 passed in 18.40s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_actions.py tests/test_milestone_grants.py -q"
    exit: 0
    output: "138 passed in 185.48s (0:03:05)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py -q"
    exit: 0
    output: "66 passed in 154.67s (0:02:34)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'capture or milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration or grant or dispatch' -q"
    exit: 0
    output: "93 passed, 94 deselected in 403.63s (0:06:43)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_handoff.py -q"
    exit: 0
    output: "137 passed in 116.62s (0:01:56)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 184 paths, 50 executable pairs, 0 skipped, sha256=72b34960b23ce4b929c94f7cac6cfd8f435ad27e30f001fbb43cf7eec74d87c0"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.26 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base 06d1ace34c27c9bb4e7d9bdbcdede63f90838e74 --strict"
    exit: 0
    output: "changed against 06d1ace34c27c9bb4e7d9bdbcdede63f90838e74 (06d1ace): 76 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-5-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "02b6b9c886ee4bd7eddd9566825eeb36edd06a0bc9e9f8cbfdb50f67a096cd10 skills/milestone/process-phase/scripts/milestone_grants.py supply a disposition and replay scenario"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'capture or milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration or grant or dispatch' -q --tb=short -x"
    exit: 1
    output: "1 failed, 28 passed, 94 deselected in 99.46s (0:01:39)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py::test_parity_milestone_permissions_rejects_permissive_non_commit -q --tb=short"
    exit: 1
    output: "1 failed in 5.26s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'capture or milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration or grant or dispatch' -q"
    exit: 0
    output: "93 passed, 94 deselected in 318.94s (0:05:18)"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-5-reach-start.json --summary --output \"$g/finalReach.json\""
    exit: 0
    output: "enforced local: 20 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-5-reach-start.json --summary --output \"$g/verifiedReach.json\""
    exit: 0
    output: "enforced local: 20 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_permissions_journey.py -q"
    exit: 0
    output: "78 passed in 601.50s (0:10:01)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_plugins.py -q"
    exit: 0
    output: "358 passed in 438.33s (0:07:18)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k 'progress_native_journey or progress_native_delivery or progress_identity_and_routing or progress_r1_delegated_history or progress_r1_plan_delegation or progress_receipt_contract or progress_checkpoint_and_amendment or progress_cross_project_and_plan_gate or phase_directory_alone_ships' -q"
    exit: 0
    output: "17 passed, 608 deselected in 112.26s (0:01:52)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py tests/test_milestone_permissions.py -q"
    exit: 0
    output: "65 passed in 22.10s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_actions.py tests/test_milestone_grants.py -q"
    exit: 0
    output: "138 passed in 387.48s (0:06:27)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py -q"
    exit: 0
    output: "66 passed in 278.60s (0:04:38)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_handoff.py -q"
    exit: 0
    output: "137 passed in 132.57s (0:02:12)"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered close record reaches main"
  reason: "Focused tests and installed parity cover each phase"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 55c99297641315357c611b1351cd20454908670b143513f80b90559074fc1995
  - path: .devtools/components/decisions/0d30d4f05e9f45339cbfd4d8aa634d05.json
    sha256: 36a23cc5dfdfd93a68f83eb7c6cb1bbae38d5b91182e7d0ebb8a45446a7fa41b
  - path: .devtools/components/decisions/117122870254472288ebe553b6312a20.json
    sha256: 716dfa297b186bcad164cd2ed67af12c9af444d05f90f0e6de4068c5ab91174e
  - path: .devtools/components/decisions/5d97f58f1e01483c93aed92626fd03c9.json
    sha256: 5ee7bc7af7f53b257286bde8eac07b5a5d7654e5a7f94b49f6b8b338164f3898
  - path: .devtools/components/decisions/6543256c491a4c98822b40b8f167f8ed.json
    sha256: 00f807d79a1685e778a9be40219526ce0b3879a82d98cd989e88d2df4d4589e7
  - path: .devtools/components/decisions/ee5a788c015b47f4b7b39db5af770d64.json
    sha256: 68fc740aadadc752823e41a40799bc55e3c628d544a1e8d72c9efab1f5ccba3d
  - path: .devtools/components/graph.md
    sha256: a0ad7ed960a1838983732b61cc1eae47613fdad9997654fe404e82048c950e14
  - path: .devtools/components/receipts/165cc12ad7d44481a76c521c6285c7b0.json
    sha256: 2905c24fa803cb118950fc8fab31a51078420e9f0efb32ae372688d398e7588b
  - path: .devtools/components/receipts/730f44ab2e8340f999fca76123c39f8f.json
    sha256: f04badc798460db326b5d2a59c12e914f2f0e95ba4c134d6db4e8a6406900ca5
  - path: .devtools/reach-evidence.json
    sha256: 37331c5d6b423b76e8563abb01a9b74a1b3fc941489adc225a20d9b58d976728
  - path: .planning/milestones/milestone-permissions/001-plan.md
    sha256: f6ec5408b486914f6d5cbd5de32fb6bdd84b0eb6aac705c95a64f81c99afaf83
  - path: .planning/milestones/milestone-permissions/002-phase-1.md
    sha256: bf11e11aec00a868793dcdde022abd5d7d00a13b4d05a0271ca0d8f0a8b87bb8
  - path: .planning/milestones/milestone-permissions/003-phase-2.md
    sha256: 519522495fa8566944c51c903f7dda29abae106bcf3ec46a523754c49b636558
  - path: .planning/milestones/milestone-permissions/004-phase-3.md
    sha256: 8f53bc6e76f7424fe290c71cba50cfd6023f09fa3c93e02f5acf10d62f63929e
  - path: .planning/milestones/milestone-permissions/005-phase-4.md
    sha256: 63be19f98a7ed7ba6c2599e4fb00171c80ceb4c00429893190ebd9de68ec7d56
  - path: .planning/milestones/milestone-permissions/evidence/phase-5-reach-final.json
    sha256: 73f02a9622826c13db040c805d62f1151b065208ebd2146702e515a978147f58
  - path: .planning/milestones/milestone-permissions/evidence/phase-5-reach-initial.json
    sha256: 76f1317c63f077dd9ef4561e534d87a3b3fd9a526b68727ba2f1c6161216970a
  - path: .planning/milestones/milestone-permissions/evidence/phase-5-reach-repair-final.json
    sha256: c6e2718301649694603324568eea41efe3fc9dce4fdd6de2f410dd1fb38f9ead
  - path: .planning/milestones/milestone-permissions/evidence/phase-5-reach-repair-initial.json
    sha256: e87eeab524a2c9c7483249c775e372edc0c0395015885a272f89ee0b0927444a
  - path: .planning/milestones/milestone-permissions/evidence/phase-5-reach-scope-final.json
    sha256: c74ecb4dd3d08487cfea4c10b1840ee268267b90e1e38387e6417e08473d56bc
  - path: .planning/milestones/milestone-permissions/evidence/phase-5-reach-scope-initial.json
    sha256: 18eaf833a4d21672e2825b00c60dc36d609e2cd181897d7656be8af2bf97f746
  - path: .planning/milestones/milestone-permissions/evidence/phase-5-reach-tests-final.json
    sha256: 790eb5dcda181073f719fb198a747a7947378eb7c15b37e8697ffce82dba0546
  - path: .planning/milestones/milestone-permissions/notes/auto-intake.md
    sha256: cf6dd5198673c23df452a6d972be29d1216f7b3111f4c146040166d1d5bc8671
  - path: .planning/milestones/milestone-permissions/notes/milestone-permissions-plan.md
    sha256: e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513
  - path: .planning/milestones/milestone-permissions/notes/phase-5-admission.json
    sha256: 47831b3bd77a4c26477c4e4c1688770a886a8f8c0a666b6cb06cead4284f5ab0
  - path: .planning/milestones/milestone-permissions/notes/phase-5-reach-start.json
    sha256: 29f4d30dd4e2c1bb81f0de8c1d3aa663f28eb9f614d9b6c05298fdbfe29db715
  - path: .planning/milestones/milestone-permissions/notes/phase-5-readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/milestone-permissions/notes/phase-5-review-ruling.md
    sha256: af68b8d51b3ad4f3317678f9ff4e72c689a203f64eb97d55e5358fa37bbcc0db
  - path: .planning/milestones/milestone-permissions/notes/phase-5-ruling.md
    sha256: 4a92c8aa43f39a963e57dc657510bcf807e25b28625e8ab51ae88e306003e2ad
  - path: .planning/milestones/milestone-permissions/notes/phase-5-spec.md
    sha256: 00f73e78c883e64581bc9d92f036f570f95e10a1d5ee24ea7f579d1677c61f2b
  - path: .planning/milestones/milestone-permissions/notes/reviewer-change.md
    sha256: c8232185e3cf4cd203803b1999a8997ca8e1b1e3c296681d717de4b8ef925c0f
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-5-r1/BRIEF.md
    sha256: 811078615f8cbdd25300d75cbcd34626a3f136bbc08273867cd01cc23821d8a4
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-5-r1/FINDINGS.md
    sha256: 6931c6008616c7b5d47ece0dee3cd1899d1f3be0fae3508c91e71df9e9ec97cc
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-5-r1/brief.json
    sha256: e5192ace6804b70c83626119a19e3ffb6f58ac17f0f7af7475557634e552472d
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-5-r1/diff.patch
    sha256: 195d95ca4a5f9affa63113a3b19b7d147acd94ed39e1d06acd2d32ce88cceb29
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-5-r1/review.md
    sha256: 152a3dd5ddc7b299fd464a44b3714c9d7c9165ad330837398af9e2d3923f43f9
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-5-r1/run.json
    sha256: 5f5e1495300afa008fdf2f8607ed2e41dd32a302d59ce389458ed887a674aab3
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-5-r2/BRIEF.md
    sha256: 799fb0eb0f7bd15a4c0cf7fc9eae8a140a240bee892fb1b074f206e8b9392acb
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-5-r2/FINDINGS.md
    sha256: 2e06623ee82325d7111caebae48bbc579b38a570b2ead0f29b27dc275566a015
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-5-r2/brief.json
    sha256: 43142be67085ab3d7eb2a7d5d88f6ffd5ff43a8785e909ae37601c56c6d19a72
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-5-r2/diff.patch
    sha256: 75884765c21a29874b7a94f27c896b350256c79ca89150415b18e4b011c2bd2c
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-5-r2/review.md
    sha256: 409c721a12f5399b549978b9730a00f5507d832ac88c8b6f2ab121ea702bc917
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-5-r2/run.json
    sha256: f88e4b7a53eff34efc3ba51a61b88621e4838bedfd26fa5ac25d9149e583aa64
  - path: devtools/PLUGIN_VERSION
    sha256: 11a14e9a0376a16d1c8c9a8f53dcdc43f441589ec789807e1a112df4949c3630
  - path: devtools/ci_local.sh
    sha256: 4cb1dd367c44739f1c31579d5c0069561a86481d855797bc3a75ab3f20f72e7c
  - path: devtools/plugin_inventory.json
    sha256: fdf2a7fc8eec5cef6b89945d3c834e3287a9bcbcb84fe5884be306f8ee05d487
  - path: devtools/plugin_parity.py
    sha256: 6ff78d4390524349a34d9383ba73cb9a28ade70298987c957a1ccf37d1767ec2
  - path: devtools/release_plugins.py
    sha256: 96955410e2122f112af983af92666ad538d5a886a3dd914d5764a6e3c8679ae7
  - path: docs/adopt.html
    sha256: dc70185aaee71e4d07effc4d3e215f145af7105b78cdbd5c33715742aac71d96
  - path: docs/handoff.html
    sha256: 554c8979cb51f8006e261be1d0e6e7f472831810b4eb148adc053cfb921a5bbc
  - path: docs/milestone.html
    sha256: 770dc15246203d402c231ef3f815cd1372b02c1c8a914dc3cb5f9146a6af3440
  - path: skills/dev-handoff/SKILL.md
    sha256: 1c7226b508487560fab8aa658c3e716bf375e14d55547f5b9aed0894bcf72582
  - path: skills/dev-takeover/SKILL.md
    sha256: a988ca6489bd2cb9e43473efe978210fadde0309267184846ed3eb3c81b8b71c
  - path: skills/milestone/process-milestone/SKILL.md
    sha256: 668db52104465d43fd565f7c768e5c959652ffa07644a9577651d167de67f2d6
  - path: skills/milestone/process-phase/SKILL.md
    sha256: a41035d76ce575b80aec5c68748ac4d4711866843fde5941cc62bb34f4f4551d
  - path: skills/milestone/process-phase/scripts/milestone_grants.py
    sha256: 2941af9409d48299d406db51c612c410dea7d604134d8e24e69fa44ba85bc42e
  - path: skills/milestone/process-phase/scripts/milestone_intake.py
    sha256: e29d0210b262bfe1bb5413e2fe763f1c553b4c582f473c5225bbcfc0392f073c
  - path: skills/milestone/start-milestone/SKILL.md
    sha256: edf4df6b3fc6b102969af1d751e2b37f67d84ae54b1da50c2d7e024cde10c533
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: a8971b54cc3ac1c542a32091c738ffd6fdc081fc1a1163a481e7b6adfa6d9279
  - path: tests/test_milestone_permissions_journey.py
    sha256: 43628ab3cf7e88e1e96ff7dc5d4fe6e3e359b711391b23ef58bf00aa54d6c339
  - path: tests/test_own_index.py
    sha256: 1ed336ecc80a3f703c52302984a2a3efb017294a8bfbee4699301d252bdbbdc6
  - path: tests/test_plugin_parity.py
    sha256: 0a2d46718ad10c58ccce6ef8d818c58716023f3afed59ea2a034a195dda89641
  - path: tests/test_plugins.py
    sha256: 85367005073f80095ce36f330c0858594eb18460ed01697b87dac1fa1908296c
  - path: tests/test_release_plugins.py
    sha256: bb5555fdfaafa7cd0c52d349241ed6f8d555d0adc0d6c8a68d8b5f1ad302b7e4
  - path: tests/test_toolchain.py
    sha256: bb2ba5835af24dcafa85bfb08a1bf2438552a5597a06ef7b73a3fe0a8537985e
---

# Claim

The installed intake distinguishes a separately delegated second milestone from resume. It emits no repeat question for the covered pair. A fresh refusal cannot create standing permission. The [spec](notes/phase-5-spec.md) and [delegated ruling](notes/phase-5-ruling.md) bind 5A–C under the approved plan's offline evidence boundary.

## What shipped

- 54e26711 introduced milestone_intake.py under both plugin names and both phase paths, private host instructions, paired controls and generated version 0.2.24. A read returns a decision. A write checks the active request, persists the marker and opens a new read. A public receipt cannot launch anything. 39d15db2 narrowed stored coverage, separated one-time checks and rebuilt 0.2.25.
- A1 ran the two named milestones in two linked trees and in one checkout switching to its other enrolled ref. Each journey emitted one initial bundled question and no repeated questions. The separate entries, completed observations and delegated decision digests were distinct. The fixture started with 3 calls here and 10 overall. After the first review the balances were 2 and 9. The second began with 3 and 9 and ended at 2 and 8. Each ordinary topic commit ran the hook. Neither commit spent a review call.
- A2 removed the referenced installation, identified the affected source and approval requirement, edited disposable hook bytes, exercised the actual event handlers and tested missing usage. A3 compared reviewer, data, budget and branch separately, reviewer plus budget, a new checkout plus ref and a new checkout with a known ref. The exhaustion case preserved prior spend through a signed amendment. The signed contract requires one common budget for all alternatives. The differently budgeted alternatives in phase-1-r1/F2 cannot coexist in that contract.
- A4 checked missing and changed evidence, local-only, one-time, never, revoked, manual, direct and missing reviewer cases. Private refusals survive deletion of an intake note and a checkout switch. A fresh scope needs independent active authority. This discharges phase-2-r1/F4. Existing standing restrictions survive grant expansion. An independently verified once choice never authorizes the standing dispatcher.
- Both clients exercised dvtm and dvtp. Six additional dual configurations checked two distinct installed versions, unbound refusal, transfer, trust and return. The tests counted decision fields separately from setup diagnostics. The guidance in start, coordinator, phase, hand-off and takeover preserves one-time use and requires renewed decision bindings.

## Gate output (verbatim)

The commands, exits and verbatim summary lines are in the front matter. X is dvtm 0.2.14's bin/dvt-python, S its skills directory, T its review helper, N this milestone's notes and g a private output directory. The release diagnostic has its own exit convention.

The owner authorized a single supervised Codex driver at a time. A fresh arm, submit, entry, matching stop and completion were required for each turn. The completion checks observed 156, 66, 42, 15 usage rows respectively. Private traces, identifiers, journal, counters and complete raw logs are outside Git. The checks establish these turns only.

After fixture corrections, the original journey exited 1 with 26 missing-helper or probe cases and two successful unbound controls. The first full implementation ran 33 cases. The expanded repair selection then reproduced 36 failures with one existing success. All 37 repair cases subsequently exited 0. The eight compatibility and journey selections at 39d15db2 ran 944 tests. The first repaired product tree was d7675d205392becc2d6b1956997f28e8fa1c93de. The independent build and merge-base checks, offline parity with 184 paths and 50 executable pairs, strict component checks and [reach replay](evidence/phase-5-reach-scope-final.json) cover both providers. Release status exit 1 indicates a release is due.

The initial beast-3 fixture omitted the historical plugins-v0.1.9 tag. The hand-off cases required it. The separate archive lacked Git history and a temporary home lacked the bundled Claude validator. The hand-off selection exited 0 with the historical tag and all three local plugin validations exited 0 with the installed CLI. One routing assertion failed in a parallel run and all 158 routing and capture cases exited 0 on the isolated rerun. No cause was established for that transient result. The final remote selections used separate home and temporary directories and the existing historical tag. Only completed commands count. The local measured turns and remote test copies shared no private authority.

The M2 mutation still caused the full gate to refuse the intentionally permissive installation. The new intake probe reports changed data first. The older test expected the reviewer diagnostic and exited 1. c8336359 changed only tests/test_plugin_parity.py. It checks the exact intake failure, runs the reviewer probe directly and confirms unchanged output after each refusal. No product change or version bump. The seven unaffected remote selections and the corrected local 93-case selection exited 0 with 952 tests in total. The superseded remote parity run had already shown the same failure before the correction. The subsequent reach check used the [test-only revision](evidence/phase-5-reach-tests-final.json).

## Independent review

[Round 1](notes/reviews/phase-5-r1/FINDINGS.md) requested changes to fresh coverage and one-time choices. [The ruling](notes/phase-5-review-ruling.md) covers all three repairs and the convergence limit. [Round 2](notes/reviews/phase-5-r2/FINDINGS.md) approved its recorded packet with three minor comments. The final hardening at 56805eeb shares the exclusion predicate across preview and record. It verifies the subsequent decline and retains the existing identical-budget requirement. The focused control moved from six failures and four successful cases to ten successful cases. Both installed copies in both plugins were rebuilt at 0.2.26. The complete journey exited 0 with 78 cases. No independent phase opinion covers the last change. The final test snapshot dddb13ee699b7f21c4e491675c6e3f06022d2a95 differs from the commit only in the reach evidence ledger.

## Refactoring review

Keep the intake layer separate from grant storage. The common locked restriction writer avoids a second decision between verification and persistence. GrantStore.check is the live comparison, while the paired probe deliberately exercises that interface from an installed caller. The suggested matches for ignore-file inventory, phase test selection and wave state do not implement release checks, worktree identity or append-only intake history. No further refactoring carried.

## Boundary

A provisioned trusted host, private proof and verified installation remain prerequisites. Tests used disposable accounts, real linked Git checkouts, synthetic events and a controlled local reviewer transport. Separate real MLX evidence is in phase 4. These tests do not establish actual native hook firing, installation discovery, cloud price or model quality. No real standing grant, client setting or publication changed.

## Open questions

Close must reconcile A1–A4 and the inherited live-client, storage and cloud limitations. No request to publish follows.

## Refuted premises

An empty difference set alone cannot establish approval. One-time permission is independent of standing spend. An older expired standing grant did not break a pre-existing verified once resume in the control. The original plan already distinguishes those choices. No plan amendment required.
