---
milestone: milestone-permissions
station: "phase-2"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-13
gates:
  - command: "\"$X\" \"$S/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$X\" \"$S/components/scripts/ontology_admission.py\" --root . start --kind phase --target milestone-permissions/phase-02"
    exit: 0
    output: ""
  - command: "\"$X\" \"$S/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
    output: ""
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-2-reach-start.json\""
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py bump"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write"
    exit: 0
    output: ""
  - command: "\"$X\" \"$T\" run \"$N/reviews/phase-2-r1\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "\"$X\" \"$T\" sanitize \"$N/reviews/phase-2-r1\""
    exit: 0
    output: ""
  - command: "\"$X\" \"$T\" run \"$N/reviews/phase-2-r2\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "\"$X\" \"$T\" sanitize \"$N/reviews/phase-2-r2\""
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py tests/test_plugin_parity.py -k milestone_grants --tb=line -q"
    exit: 1
    output: "30 failed, 96 deselected in 4.54s"
  - command: "git fsck --connectivity-only --no-dangling --no-reflogs HEAD origin/main"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py -q -k repair --tb=line"
    exit: 1
    output: "12 failed, 1 passed, 37 deselected"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q -k milestone_grants_rejects_verification_mutants --tb=line"
    exit: 1
    output: "5 failed, 100 deselected"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py -q -k repair_implicit --tb=line"
    exit: 1
    output: "1 failed, 50 deselected"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py -q -k 'repair_independent_hold or repair_interrupted_recovery' --tb=line"
    exit: 1
    output: "2 failed, 51 deselected"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py -q -k repair_lost_restriction --tb=line"
    exit: 1
    output: "1 failed, 53 deselected"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py -q -k 'offline_witness_directory or denial_during_existing' --tb=line"
    exit: 1
    output: "2 failed, 54 deselected"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py -q -k pinned_silent_success --tb=line"
    exit: 1
    output: "1 failed, 56 deselected"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_toolchain.py -k launcher_disables_bytecode -q --tb=short"
    exit: 1
    output: "2 pre-repair failures"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py -k followup -q --tb=short"
    exit: 1
    output: "19 pre-repair failures"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'untrusted-key or alternate-namespace or cache_writing_launcher' -q --tb=short"
    exit: 1
    output: "5 pre-repair failures"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py -k 'before-ready or failed_cleanup' -q --tb=short"
    exit: 1
    output: "2 pre-repair failures"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py bump"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write"
    exit: 0
    output: ""
  - command: "\"$X\" \"$T\" status \"$N/reviews/phase-2-r1\""
    exit: 1
    output: "Repaired files changed after review round 1."
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py bump"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write"
    exit: 0
    output: ""
  - command: "\"$X\" \"$T\" status \"$N/reviews/phase-2-r2\""
    exit: 1
    output: "Repaired files changed after review round 2."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_selection.py::test_installed_milestone_selection tests/test_ci_local.py -k 'installed_milestone_selection or parity_wiring' -q"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k milestone_grants -q"
    exit: 0
    output: ""
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-2 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-2 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 44 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-2 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-2 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 77 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-2 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-2 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 63 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-2 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-2 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 87 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py tests/test_milestone_permissions.py -q"
    exit: 0
    output: "83 passed in 59.14s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_accounting.py tests/test_workflow_routing_setup.py -q"
    exit: 0
    output: "380 passed in 471.11s (0:07:51)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration' -q"
    exit: 0
    output: "76 passed, 95 deselected in 453.66s (0:07:33)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py::test_shipped_entry_inventory_smoke tests/test_plugins.py tests/test_sync.py -q"
    exit: 0
    output: "369 passed in 333.43s (0:05:33)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 180 paths, 46 executable pairs, 0 skipped, sha256=131dd75c9ab74e93c6a1387d62315eb1c458baedc91dc7ef8af4f36dfcdbd14c"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.16 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base e3b53e11660ce959e589f1cf924bba264e32da0a --strict"
    exit: 0
    output: "changed against e3b53e11660ce959e589f1cf924bba264e32da0a (e3b53e1): 40 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-2-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "0de8afd6db7a5050a1b52f73f08b31e3d5d1225c8bf00fd51e51f42c8498c457 devtools/release_plugins.py supply a disposition and replay scenario"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-2-reach-start.json --summary --output \"$g/reachfinal.json\""
    exit: 0
    output: "enforced local: 3 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 2
    output: "skip: phase branch checker not installed"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --range dcdc2617..75981d15"
    exit: 0
    output: "search rules: no new findings"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "enforced cumulative: 3 obligations, 0 missing"
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base e3b53e11660ce959e589f1cf924bba264e32da0a"
    exit: 0
    output: "check: 3 commit(s) checked after e3b53e11660ce959e589f1cf924bba264e32da0a, 0 refused"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py tests/test_milestone_permissions.py -q"
    exit: 0
    output: "102 passed in 213.10s (0:03:33)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_accounting.py tests/test_workflow_routing_setup.py -q"
    exit: 0
    output: "380 passed in 1023.65s (0:17:03)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration' -q"
    exit: 1
    output: "1 failed, 80 passed, 95 deselected in 1122.05s (0:18:42)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py::test_shipped_entry_inventory_smoke tests/test_plugins.py tests/test_sync.py -q"
    exit: 0
    output: "369 passed in 862.04s (0:14:22)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 180 paths, 46 executable pairs, 0 skipped, sha256=70aeb14ae9b94d4f9c50af86c10a915dfd416ac64a846db052ec1ce1a19b26e5"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.17 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base e3b53e11660ce959e589f1cf924bba264e32da0a --strict"
    exit: 0
    output: "changed against e3b53e11660ce959e589f1cf924bba264e32da0a (e3b53e1): 50 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-2-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "93e5ea3c648b081f6e9359002b745ded45dc722426a8a97ef5f22691bd0da41d devtools/release_plugins.py supply a disposition and replay scenario"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-2-reach-start.json --summary --output \"$g/reachfinal.json\""
    exit: 0
    output: "enforced local: 3 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "enforced cumulative: 3 obligations, 0 missing"
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base e3b53e11660ce959e589f1cf924bba264e32da0a"
    exit: 0
    output: "check: 5 commit(s) checked after e3b53e11660ce959e589f1cf924bba264e32da0a, 0 refused"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest 'tests/test_release_plugins.py::test_parity_release_migration[successor-False-True]' -q"
    exit: 0
    output: "1 passed in 41.53s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration' -q"
    exit: 1
    output: "3 failed, 78 passed, 95 deselected in 1097.14s (0:18:17)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 180 paths, 46 executable pairs, 0 skipped, sha256=3217f218eed7d5c494b111fd6950e5060ca96b610189a8cc713eb37a91a9e2b8"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_grants.py tests/test_milestone_permissions.py -q"
    exit: 0
    output: "123 passed in 77.87s (0:01:17)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_accounting.py tests/test_workflow_routing_setup.py -q"
    exit: 0
    output: "380 passed in 225.70s (0:03:45)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration' -q"
    exit: 0
    output: "86 passed, 95 deselected in 271.53s (0:04:31)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py tests/test_plugins.py tests/test_sync.py -q"
    exit: 0
    output: "378 passed in 173.77s (0:02:53)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.18 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base e3b53e11660ce959e589f1cf924bba264e32da0a --strict"
    exit: 0
    output: "changed against e3b53e11660ce959e589f1cf924bba264e32da0a (e3b53e1): 70 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-2-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "022dcdf9c84470e93094507300f56f349252179a57cc8da381caf639e48bc9a5 devtools/release_plugins.py supply a disposition and replay scenario"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-2-reach-start.json --summary --output \"$g/reachfinal.json\""
    exit: 0
    output: "enforced local: 3 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "enforced cumulative: 3 obligations, 0 missing"
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base e3b53e11660ce959e589f1cf924bba264e32da0a"
    exit: 0
    output: "check: 7 commit(s) checked after e3b53e11660ce959e589f1cf924bba264e32da0a, 0 refused"
  - command: "\"$X\" \"$C\" check --base e3b53e11660ce959e589f1cf924bba264e32da0a --pending \"$J/p2-record.msg\""
    exit: 0
    output: "check: 7 commit(s) checked after e3b53e11660ce959e589f1cf924bba264e32da0a, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered close record reaches main"
  reason: "Focused tests and installed parity cover each phase"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: e22dab97405149d3712c38109ff80d5739fa60be0dab3ac312c79344a7712981
  - path: .devtools/components/decisions/6914d91b4f3141c29dfc1e23c2d2a073.json
    sha256: b39f0b61e01e6516186f87e92b75a1ace09f7351b221c18815c186ae0a978f07
  - path: .devtools/components/decisions/a4a0556b259e431fb55c6258aa249270.json
    sha256: 13f2df324ea67caf0c8218c9848880af7f81920864a7dbe736ff2c1277fecbf9
  - path: .devtools/components/decisions/ad7cff41fd1e44d595adf6e3a197b698.json
    sha256: 75864d743e1432ac68396665dbb41067f318748b6f90938a53ddcf506fe34eb2
  - path: .devtools/components/graph.md
    sha256: 46cc4cf9c4c72d89a89a75dc38897c40fde5fe8d1b0d67416fdc4141ad2adddb
  - path: .devtools/components/receipts/2e1c1e2ad1b24f839ae9a8d9c41d7a21.json
    sha256: fe1b423a1447e42c0e8831ab02f48eeb3e1e46a6b8557a62ef9c05fda131b53d
  - path: .devtools/components/receipts/39988931b32f4a3fa6c52699d1570de3.json
    sha256: d433c9d03ce30d8635afd9a68e24c0c9c95a1cf84cbaa5a3ff42ecf9ea1c8dab
  - path: .devtools/components/receipts/47c8d152d1694204af643c0009566f36.json
    sha256: 5e5a5735aebc5723a2a97cdf7a507242dbc545038af514ecc8f01d86d43ecc91
  - path: .devtools/components/receipts/77179c5c26f24e809c386960d5610a88.json
    sha256: 2ae0852dbcf142ea0b90d7b873ac0b80fec3bcb0c62aa8285f00268a8ae402ef
  - path: .devtools/components/receipts/780f7e546ddf4e3bba7548e23e09ffd3.json
    sha256: 6c8c376ffe7b1a3bde9e41f5fbabc4ea57529b0dbdd984fa73ceba86e6aa18d5
  - path: .devtools/components/receipts/86ca91c898084412bceebfda658c7606.json
    sha256: 9290f3c35ab25bcdfb641735fa4dec8d187c489417923a459020fd857e9e561c
  - path: .devtools/components/receipts/8806c488dd684c0397cd71c0695db012.json
    sha256: 2d3f7efabdb4b6cb7b45823ac4bf411a2a5bbe9a6b1a8ef63fc3bd521ed31c2c
  - path: .devtools/components/receipts/8af91a8be6cc4a64860927638480512e.json
    sha256: dc2b49bb0fe7e0474421afc9a8c67c493dfe2b5284e0f0026affbe798f2065a8
  - path: .devtools/components/receipts/e6c74d0c62854dd4941ec679a3f872a2.json
    sha256: 4771e3f6765b27332887920f608801e42413e47ea34721b0329e45a578675464
  - path: .devtools/components/receipts/f9f57f9381574e76b988e6bb13fbc30b.json
    sha256: b51deb6d27e4f0241cef4826eb551ab3a9c4449ea6568a835de04a0d17ec5b6d
  - path: .devtools/reach-evidence.json
    sha256: 88c5c986eb73ef7b833be2d779001ec61e4fa2729a2a2aabb97777772c7feeae
  - path: .planning/milestones/milestone-permissions/001-plan.md
    sha256: f6ec5408b486914f6d5cbd5de32fb6bdd84b0eb6aac705c95a64f81c99afaf83
  - path: .planning/milestones/milestone-permissions/002-phase-1.md
    sha256: bf11e11aec00a868793dcdde022abd5d7d00a13b4d05a0271ca0d8f0a8b87bb8
  - path: .planning/milestones/milestone-permissions/evidence/phase-2-reach-final-initial.json
    sha256: e7da75dd76848e6550e7da3c0a3b0c2eb2a12d0cbe94f8e271fc3dc20abac824
  - path: .planning/milestones/milestone-permissions/evidence/phase-2-reach-final-replay.json
    sha256: 09a9b0b7de39f6c8b9a617644353a9137d2a68b1006a17d4ae3ce9e47e9027a4
  - path: .planning/milestones/milestone-permissions/evidence/phase-2-reach-initial.json
    sha256: ca170568fe9ae00a1dd6595083e2314266c70ff4a8b1d1c5d40d5e1ed52b7813
  - path: .planning/milestones/milestone-permissions/evidence/phase-2-reach-repair-initial.json
    sha256: dcfe2dac53e0c03ae3e835596d4fc34686c1a5c823b9c0ddf55f3cd474ca84e6
  - path: .planning/milestones/milestone-permissions/evidence/phase-2-reach-repair-replay.json
    sha256: 9709619ba61a4f6c2bf9461709659c00071d7dd9dd3f9648e98801023737e992
  - path: .planning/milestones/milestone-permissions/evidence/phase-2-reach-replay.json
    sha256: 1a41513fa9c61f4f02e51dd10bcfca3c73650d3d2a7e0dc7b4d34bf31d754e05
  - path: .planning/milestones/milestone-permissions/notes/auto-intake.md
    sha256: cf6dd5198673c23df452a6d972be29d1216f7b3111f4c146040166d1d5bc8671
  - path: .planning/milestones/milestone-permissions/notes/milestone-permissions-plan.md
    sha256: e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513
  - path: .planning/milestones/milestone-permissions/notes/phase-2-answers.md
    sha256: ebda2c168419e946bc09c6b7897a07bb34a9b0d3e05dd100cbcbccb7fdcc7092
  - path: .planning/milestones/milestone-permissions/notes/phase-2-corpus.md
    sha256: 4a2174850650928865a8b5f1d4a1547e0991063eb0e67175fbf4b0f5763feb87
  - path: .planning/milestones/milestone-permissions/notes/phase-2-followup-ruling.md
    sha256: 472170b7fbf4d55d954881daba5ac4621b3f89fb3c0605978b5d78d1eea93986
  - path: .planning/milestones/milestone-permissions/notes/phase-2-reach-start.json
    sha256: 8b2e67dd4fdd0fd95f0c837bd1da3a3f44fdba6d76cfad0ce30e89a5b99e583d
  - path: .planning/milestones/milestone-permissions/notes/phase-2-readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/milestone-permissions/notes/phase-2-review-ruling.md
    sha256: 8906d36a4274ead5dd0d48f6c961f60b10094f65f4ca2c0d3b8c0c380fc7f485
  - path: .planning/milestones/milestone-permissions/notes/phase-2-ruling.md
    sha256: a8d7154356af11b1950c9b741fa7dfabc68d125c225b6fdb2cf93c55f601c255
  - path: .planning/milestones/milestone-permissions/notes/phase-2-spec.md
    sha256: f2fb74d7af519c569d17ea76c9f48a57c6bd7a6bb335da8d08646f18a52a7ac5
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 44c19ce33ed955e09eab7ffa723b5088258aa1be5a3c70d9886e4b26905626a0
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: e146d269219e928846184cdab7686ba7f40e2d55127f6fef8064aa071aa920fa
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-2-r1/brief.json
    sha256: 1f848f6e2a0e2f9caee74c8613a49e4c32ea95ed2f7516cbaa958808b6e0e993
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-2-r1/diff.patch
    sha256: 16fcb3597beb621a96690134ca53d282e1cc52f6142f453a6114ceead2c8220b
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-2-r1/review.md
    sha256: 9cc8998e8df42ddbc9b41a7c114585aa4db96a8ec7c0e45c66b57f8300e9ca54
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-2-r1/run.json
    sha256: ad5ee86d2f240616dbbb74bdc916c54e16ca8608e08e1958c9056c106b480dde
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-2-r2/BRIEF.md
    sha256: 044416f089978ce81af83b3e0d19e7b04078a431e470ea76e01b45f2de2ee2db
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: 9812400b0dcf5d4237c21129002e87473e415163ca2519e75b36f727e88f641e
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-2-r2/brief.json
    sha256: 742e4f4d079664503e87ecf227e388e9247fc3f67cfa33f7b964dbd7e5fe5b27
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-2-r2/diff.patch
    sha256: de99864d9c10daab3e90f4270f67be46a8db2b57d94291b8516ed64bb219025e
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-2-r2/review.md
    sha256: 1dbe7c5eb66b693a4cbf3061f62a11dfe5c567d44bc519aaa1b1a9dd0b485fb4
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-2-r2/run.json
    sha256: 1711f56b3323135941177831b8a96138c664cc0c205278ce29092605315f9b45
  - path: devtools/PLUGIN_VERSION
    sha256: 3fa69719d0146f620eac46461ac7f66c9113fcab8daf858dc7ac4a6dcc5f599d
  - path: devtools/ci_local.sh
    sha256: a6160491f0bba0342a0e17b0d332489b3eba6ddf4d47d154b0ebf39fc94d4212
  - path: devtools/dvt-python
    sha256: 3aa3a514ed9c2bb4735f42fabfc73767da70ca878d1ab1095ff851c02a2c0441
  - path: devtools/plugin_inventory.json
    sha256: 14a3076e75392405d0004e49594a644a777429f3e594d8fd0750cde37d6a65fc
  - path: devtools/plugin_parity.py
    sha256: d9ce3774df11276ce526ed77efdf34a55f2bf885944ecf4626529846e00785a7
  - path: devtools/release_plugins.py
    sha256: 5015a161a492ef62f094ee6a301bc4ef6d2298520b62005f647acefe80e33f3c
  - path: docs/adopt.html
    sha256: 7b6fc6783dae4e335e108c4d2f02c79536adffbb2d08ecb9076ec7b69b510954
  - path: docs/milestone.html
    sha256: a5f096f647f282427a484132ba51f8e4267260a27ab433b5bca8e62f7ac273b9
  - path: skills/commit-checks/hooks/dvt-python
    sha256: 3aa3a514ed9c2bb4735f42fabfc73767da70ca878d1ab1095ff851c02a2c0441
  - path: skills/milestone/process-phase/scripts/milestone_grants.py
    sha256: db1ebb37c0e780a0d6b4a529538d1dd78181aa934b3bf01002f5c7a75c539af9
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 3cee89829e16bf00f29ab8b40321e43b0cc6e8783e525b012d803b4c1f4e98f4
  - path: tests/test_milestone_grants.py
    sha256: b81b9454b17d162bc7e0d094823b96aa67318236b0b9f3e1a1e0526ac01b46f6
  - path: tests/test_own_index.py
    sha256: 741a6c1946eafd64f440947cce0c63f4b9817f9df80eb9c8e2cc79d548124597
  - path: tests/test_plugin_parity.py
    sha256: 5eef2267d4785853c035cb203cd927414c2d0c1fb2451659b83786d48d380b1e
  - path: tests/test_plugins.py
    sha256: f6e23598c883025e12f405a4ff45d279e8ddbcaeafec67a03867860eacefda31
  - path: tests/test_release_plugins.py
    sha256: 8913082af9cb3c52d534d2a673462d181651161ff79157b5c2f494f4b5f7bbdc
  - path: tests/test_toolchain.py
    sha256: 3cbf34b6a913d84a38fbf8dc3f6af31b677e7d2841375d43ec89e303225cf939
---

# Claim

With an independently provisioned POSIX account and authenticated installation, the focused grant and comparison selection exited 0 for the signed terms and refusal paths described here. No use of a real owner grant was attempted.

## What shipped

Phase 2 began at e3b53e11660ce959e589f1cf924bba264e32da0a under the [delegated ruling](notes/phase-2-ruling.md) at 9afc27d1. The later findings appendix records the concrete choices. The first harness (7e715baa) produced 30 missing-module or missing-probe failures. The first implementation (dcdc2617) generated 0.2.16. The first repairs (bb4b3108) generated 0.2.17. The second repairs (38555090) generated 0.2.18. The cases, answers and prior phase record keep their approved bytes.

- **2A.** milestone_grants.py is shared by both plugins, with canonical and stable entry paths. The independently provisioned account supplies trusted tools, principals, installation, clone and tree identities. The operator privately prepares and signs complete terms. Apply checks the pending challenge and generation under a lock. Two linked checkouts and a future allowed topic ref exercise the same terms. Tests cover both clients as explicit caller inputs.
- **2B.** The helper verifies active provider and checkout relationships, installation, signature, UTC expiry, restrictive choices and action scope. The owner can inspect or revoke from outside the checkout. Verified state and a separate revision witness must agree. Cache metadata, Git identity and adverse publication cases have specific controls. Emergency denial uses an independent hold when the state pair cannot safely record it.
- **2C.** Amendment replaces complete signed terms. The ledger retains consumption. Restrictive milestones survive a change of checkout. Recovery with uncertain liabilities blocks spending. A once-only marker never stores positive authority.
- The owner guide documents the trusted terminal, Ed25519 keys, bootstrap format, private inspection and recovery. Disposable fixtures ran the examples. The runner, catalog and both preflight callers now check 180 paths and 46 executable pairs, preserving the 168 original paths, eight solo controls, twelve dual controls and zero skips.

## Gate output (verbatim)

The commands, exits and verbatim summary lines are in the front matter. X is dvtm 0.2.14's bin/dvt-python, S its skills directory, T its review helper, N this milestone's notes and g a private output directory. The release diagnostic has its own exit convention.

The owner authorized a single supervised Codex driver at a time. A fresh arm, submit, entry, matching stop and completion were required for each turn. The completion checks observed 44, 77, 63, 87 usage rows respectively. Private traces, identifiers, journal, counters and complete raw logs are outside Git. The checks establish these turns only.

The initial focused selections ran 83, 380, 76 and 369 tests. The initial range check exited 2 on an unreadable Git tree and reported a search obligation on ontology_snapshot.py. Both endpoints contained the same blob. Git connectivity, an isolated comparison and the repeated full range exited 0. No override was recorded.

After the first repairs 102 grant and comparison, 380 routing and usage, and 369 graph, smoke, sync and plugin cases exited 0. A migration fixture failed during Git checkout of the historical tree before running the product. That case exited 0 in isolation. The repeat straddled edits to the runner and invalidated its pins. Three checks failed. Discard that result as acceptance evidence. The four final selections ran in a disposable checkout of 38555090e8f7dbc870dda4d91e3db329ec1a7cb6 on the owner's additional Mac with isolated homes and temporary directories. The final selections exited 0 with 123 grant and comparison, 380 routing and usage, 86 installed and release, and 378 graph, launcher, plugin and sync tests. The toolchain selection includes all ten tests. This is 967 results on one commit. The first component gate in each reach comparison identified three base arms per comparison. Each pair of updated investigations replayed with zero missing obligations. The routing loop, skipped-count increment and release rejection were examined separately. A build-root replay cannot establish the signature or routing claims. The ready-candidate release diagnostic uses exit 1.

## Independent review

The first [review](notes/reviews/phase-2-r1/review.md) requested changes. The [findings ledger](notes/reviews/phase-2-r1/FINDINGS.md) and [ruling](notes/phase-2-review-ruling.md) bind seven findings, including three blocking. The first reviewer checked canonical forms, checkout authority limits, installed equivalence and the absence of dispatch. They did not run the real-key tests or an on-disk store. They reported examining client cache metadata and the presence of account directories beyond the worktree. The reproductions used synthetic cache state, disposable keys and linked checkouts. The follow-up brief restricts the reviewer to the worktree.

The old installed refusal held even with verification disabled. The new installed checks require a correct signature and distinguish missing, incorrect and stored invalid proof. Five adverse implementations failed before repair. The recovery controls first failed on interruption between intent and ledger publication and on attempted revocation while the witness was absent. The repaired tests cover both, including conservative closure on uncertain restrictions and actual Git rather than its macOS dispatcher.

The [second review](notes/reviews/phase-2-r2/review.md) confirmed the three earlier blocking cases and requested changes. The [ledger](notes/reviews/phase-2-r2/FINDINGS.md) names five fixes. Two were blocking. All five came from earlier repairs. The [ruling](notes/phase-2-followup-ruling.md) applies the stop rule. No further opinion covers the changes. The reviewer read the worktree and used in-memory cases. The supervised controls first produced two launcher failures, nineteen grant failures, five mutation failures and two more publication failures. The final controls ran against real disposable installations, signers and ledger files.

The verified launcher now suppresses bytecode writes. Provisioning and verification refuse Python caches. A separate child with -I alone ignored the inherited variable and wrote two compiled files on a disposable copy. Require read-only sources for these routes. Real client marker formats remain unverified. Loss of either positive readiness or the separate witness now prevents reuse. A second interruption is recoverable under the hold and an unknown scope stays closed after repository restoration. The installed probe now rejects foreign signers and alternate namespaces on correct messages.

## Refactoring review

The helper separates pure term validation, host verification, locked transactions and the six administration and eligibility operations. Keeping the trusted host and transaction code in one authenticated module avoids a second unverified import. The common lock and publication path serve all operations. The installed probe and tests construct inputs independently. Rejected capability matches are recorded in the spec. close_scopes modifies denial history during recovery and cannot use the pure compare_scope ranking function. The two identical launcher sources keep the existing delivery contract. The same payload scanner now covers provisioning and verification, and the same emergency operation covers failed publication and restrictive operations. No further refactoring is needed or deferred.

## Boundary

One reviewer is one reviewer. Both rounds used the same tool. A review opinion covers only the bytes named in its own brief. The test signer, clients, clock and accounts are fixtures. The provisioned trust model requires one enrolled clone per protected account, trustworthy interpreter and operating system, verified installation, owner key outside the agent account, and a witness and hold excluded from the corresponding backups. Mode checks do not establish absence of ACLs. There is no protection against privileged joint rollback, unrestricted same-account execution, inode reuse with all other identity evidence restored or a privileged clock change. Use is unavailable without sufficient recovery evidence.

No native hook repair, launch, spending, final prompt or commit effect is claimed. A caller-supplied client and milestone name cannot prove delegation. A returned private comparison input grants no effect. Component admission remains under the project grace policy. Historical ownership evidence cannot authenticate the modified launchers or parity callers. The selected CI cadence and published plugin version have not changed.

## Open questions

Carry phase-2-r1/F4 into phases 4 and 5. Recheck the real caller, declared scope and prior private marker before any effect, including resume and hand-off. Phase 3 owns trust changes for equivalent migration. Phase 4 must qualify a real spending control. Phase 5 must preserve lineage across provider changes and address phase-1-r1/F2.

## Refuted premises

A missing-signature refusal alone does not show that a verifier ran. The paired no-op rebuild in the first ledger and the failing verification-mutant tests disprove that assumption. The first recovery design also assumed a published intent implied a published ledger. The pre-ledger failure and witnessed-recovery tests disprove that implication. The first review response and regression cases cover both. The second review disproved two further assumptions. Losing a hold can revive a previously healthy pair, and an ordinary installed launch can change its own pinned payload. The second ledger and its executable controls cover each.
