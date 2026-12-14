---
milestone: milestone-permissions
station: "phase-3"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-3
date: 2026-12-14
gates:
  - command: "\"$X\" \"$S/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$X\" \"$S/components/scripts/ontology_admission.py\" --root . start --kind phase --target milestone-permissions/phase-03"
    exit: 0
    output: ""
  - command: "\"$X\" \"$S/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
    output: ""
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-3-reach-start.json\""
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
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py tests/test_plugin_parity.py -k 'test_u or parity_capture or milestone_grants_missing_proof' -q --tb=short"
    exit: 1
    output: "43 failed, 2 passed, 108 deselected."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py -k 'test_f1 or test_f2 or test_f3 or test_f4' -q --tb=short"
    exit: 1
    output: "15 failed, 5 passed, 42 deselected."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py -k test_attested_nested_capture_candidates -q --tb=short"
    exit: 1
    output: "3 failed, 62 deselected."
  - command: "\"$X\" \"$T\" status \"$N/reviews/phase-3-r1\""
    exit: 1
    output: ".planning/milestones/milestone-permissions/notes/reviews/phase-3-r1: phase review by claude (claude-fable-5-2), failed, 0 finding(s) in the ledger"
  - command: "\"$X\" \"$T\" status \"$N/reviews/phase-3-r2\""
    exit: 1
    output: ".planning/milestones/milestone-permissions/notes/reviews/phase-3-r2: phase review by agy (gemini-4-neon-high), done, 4 finding(s) in the ledger"
  - command: "\"$X\" \"$T\" status \"$N/reviews/phase-3-r3\""
    exit: 0
    output: ".planning/milestones/milestone-permissions/notes/reviews/phase-3-r3: phase review by agy (gemini-4-neon-high), done, 1 finding(s) in the ledger"
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base HEAD~1"
    exit: 0
    output: "check: 1 commit(s) checked after HEAD~1, 0 refused"
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base afdf96466811893158f38bb79035b715063a5d5a"
    exit: 1
    output: "A local evidence commit lacked attribution."
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 143
    output: "Duplicate local run stopped after the attribution amendment."
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base afdf96466811893158f38bb79035b715063a5d5a --pending \"$J/p3-record.msg\""
    exit: 0
    output: "check: 7 commit(s) checked after afdf96466811893158f38bb79035b715063a5d5a, 0 refused"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-3 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-3 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 49 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-3 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-3 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 122 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-3 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-3 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 60 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-3 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-3 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 49 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 180 paths, 46 executable pairs, 0 skipped, sha256=b0382f2bcec2ca17f9501aaaf9fb187c8b1a754d1cf48ed96e62b970e9d4e379"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py tests/test_usage_capture.py tests/test_milestone_grants.py -q"
    exit: 0
    output: "137 passed in 226.21s (0:03:46)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_hooks.py tests/test_workflow_routing_setup.py -q"
    exit: 0
    output: "422 passed in 255.62s (0:04:15)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'capture or milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration' -q"
    exit: 0
    output: "93 passed, 94 deselected in 308.37s (0:05:08)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py tests/test_plugins.py tests/test_sync.py -q"
    exit: 0
    output: "378 passed in 177.88s (0:02:57)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.19 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base afdf96466811893158f38bb79035b715063a5d5a --strict"
    exit: 0
    output: "changed against afdf96466811893158f38bb79035b715063a5d5a (afdf964): 45 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-3-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "f73ced45e3077dcb19437fadda3d05895785a93b528963f653067c882cf1cd30 skills/milestone/process-phase/scripts/milestone_grants.py supply a disposition and replay scenario"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-3-reach-start.json --summary --output \"$g/reachfinal.json\""
    exit: 0
    output: "enforced local: 13 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "enforced cumulative: 3 obligations, 0 missing"
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base afdf96466811893158f38bb79035b715063a5d5a"
    exit: 0
    output: "check: 3 commit(s) checked after afdf96466811893158f38bb79035b715063a5d5a, 0 refused"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 180 paths, 46 executable pairs, 0 skipped, sha256=5597835d81385aab19d7e30f3c831b6a410562252b9a13c5432112cb44da1d6b"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py tests/test_usage_capture.py tests/test_milestone_grants.py -q"
    exit: 0
    output: "160 passed in 377.43s (0:06:17)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_hooks.py tests/test_workflow_routing_setup.py -q"
    exit: 0
    output: "422 passed in 356.02s (0:05:56)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'capture or milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration' -q"
    exit: 0
    output: "93 passed, 94 deselected in 487.35s (0:08:07)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py tests/test_plugins.py tests/test_sync.py -q"
    exit: 0
    output: "378 passed in 207.90s (0:03:27)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.20 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base afdf96466811893158f38bb79035b715063a5d5a --strict"
    exit: 0
    output: "changed against afdf96466811893158f38bb79035b715063a5d5a (afdf964): 62 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-3-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "e7831bc36b324af7e922c333caf23720b33a9de52be70d3113df2185a680ae7e skills/milestone/process-phase/scripts/milestone_grants.py supply a disposition and replay scenario"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-3-reach-start.json --summary --output \"$g/reachfinal.json\""
    exit: 0
    output: "enforced local: 13 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "enforced cumulative: 3 obligations, 0 missing"
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base afdf96466811893158f38bb79035b715063a5d5a"
    exit: 0
    output: "check: 5 commit(s) checked after afdf96466811893158f38bb79035b715063a5d5a, 0 refused"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py tests/test_usage_capture.py tests/test_milestone_grants.py -q"
    exit: 143
    output: "......."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_hooks.py tests/test_workflow_routing_setup.py -q"
    exit: 143
    output: ".........."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'capture or milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration' -q"
    exit: 143
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py tests/test_plugins.py tests/test_sync.py -q"
    exit: 143
    output: "...."
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 1
    output: "plugin parity failed or returned incomplete evidence"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "PATH=\"$(dirname \"$DVT_PYTHON\"):$PATH\" bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 180 paths, 46 executable pairs, 0 skipped, sha256=738df7395373e8824dd0efa256251c22756d84e4a3ca02bddc1f9c4b1db23f04"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.21 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base afdf96466811893158f38bb79035b715063a5d5a --strict"
    exit: 0
    output: "changed against afdf96466811893158f38bb79035b715063a5d5a (afdf964): 72 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-3-reach-start.json --summary --output \"$g/reach.json\""
    exit: 2
    output: "reach gate refused: stage proposed evidence inputs: devtools/PLUGIN_VERSION, plugins/dvtm/.claude-plugin/plugin.json, plugins/dvtm/skills/process-milestone-phase/scripts/milestone_grants.py, plugins/dvtm/skills/process-phase/scripts/milestone_grants.py, plugins/dvtp/.claude-plugin/plugin.json, plugins/dvtp/skills/process-milestone-phase/scripts/milestone_grants.py, plugins/dvtp/skills/process-phase/scripts/milestone_grants.py, skills/milestone/process-phase/scripts/milestone_grants.py, tests/test_capture_upgrade.py, tests/test_milestone_grants.py"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-3-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "d0f5467df66fe5462d9704441d261a7c3366ec864b93ff9add6a306a33c791bf skills/milestone/process-phase/scripts/milestone_grants.py supply a disposition and replay scenario"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-3-reach-start.json --summary --output \"$g/reachfinal.json\""
    exit: 0
    output: "enforced local: 13 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py tests/test_usage_capture.py tests/test_milestone_grants.py -q"
    exit: 0
    output: "161 passed in 539.05s (0:08:59)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_hooks.py tests/test_workflow_routing_setup.py -q"
    exit: 0
    output: "422 passed in 517.27s (0:08:37)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'capture or milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration' -q"
    exit: 0
    output: "93 passed, 94 deselected in 584.35s (0:09:44)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py tests/test_plugins.py tests/test_sync.py -q"
    exit: 0
    output: "378 passed in 431.67s (0:07:11)"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-3-reach-start.json --summary --output \"$g/finalReach.json\""
    exit: 0
    output: "enforced local: 13 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "skip: phase branch checker not installed"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered close record reaches main"
  reason: "Focused tests and installed parity cover each phase"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 35ec120ade0f0396684a1407e7d04886038dbc8b2d6be706c2984bd49454ef45
  - path: .devtools/components/decisions/7ba8f0689067470ea709e9095108939a.json
    sha256: df50c562217e132d02504c132efca566f738525b786b159c0d8e981628512dbb
  - path: .devtools/components/decisions/85ff269b7d4146b4b8e1faad4b355144.json
    sha256: d07e7c773b7e35f3b11c57e9b2d92ba1197c970f793cc4a52fc32e4dd4d58626
  - path: .devtools/components/decisions/8fdce3b6305141cda2c6b9f48063e9c6.json
    sha256: 48b0d80d9c7e3062bc154313853f1511650123270dcb4937ac240de2c64420cd
  - path: .devtools/components/receipts/54744d180e434ebd84dda31f1de8ebe7.json
    sha256: 8d41c9b0f18b96c91873a00ec4864c4325971f06bf98b1e552eab319f84eb748
  - path: .devtools/components/receipts/6c6d74ffe3204c37b85fd13a68bd4dc6.json
    sha256: 52a387658d072fa881d204c4da53cfee2f83f4f493806d0be27e22f469ae9eae
  - path: .devtools/components/receipts/6dc20c9ef3084d20a53392502f431563.json
    sha256: 2c5877b2302938529d0d37d074235ddc3572e66458627dcb76a4111a1c5262c6
  - path: .devtools/components/receipts/9d597b3e23b2447da04074a6448eea6b.json
    sha256: 90c11b4103447022f476346798e4b45491d369fa5e0292eee6997f4b2e627e1c
  - path: .devtools/components/receipts/b3086e25c3b040c88a8d4047bb69ea17.json
    sha256: e772bd751532997bac4d5e24cd81f47c42e8804d0ff0318d6a2ad9e9c8a422e6
  - path: .devtools/components/receipts/ca358f221f2448d882d6b1649d2f8630.json
    sha256: 3e4769a7c021fe8d38c01a0534b1064ff5f229ce41ff076cc6c31ddaf15747fd
  - path: .devtools/components/receipts/e10db801b21a4cff9bb6e7277fda49f3.json
    sha256: 88b662bc58cf832e29aea4d9e69c32eaf27c3b966430d307f94316aa41b86891
  - path: .devtools/components/receipts/f1f1131d32d24b149a27a848d4bd3988.json
    sha256: 37b7ce76c00965a195b1fed9b1c1b905d21b388f946e65f59ffada7c04b40621
  - path: .devtools/components/receipts/f91f0d0c1f9e49a79dde5820399145de.json
    sha256: 754deb7afe503a92322a5d3abb65ae301b028dd2af5bb9d08fdacac253459457
  - path: .devtools/reach-evidence.json
    sha256: 66d1872802855b761c2ea0ac64fc63024f352b29e0a7436ff9687fc0b8807187
  - path: .planning/milestones/milestone-permissions/001-plan.md
    sha256: f6ec5408b486914f6d5cbd5de32fb6bdd84b0eb6aac705c95a64f81c99afaf83
  - path: .planning/milestones/milestone-permissions/002-phase-1.md
    sha256: bf11e11aec00a868793dcdde022abd5d7d00a13b4d05a0271ca0d8f0a8b87bb8
  - path: .planning/milestones/milestone-permissions/003-phase-2.md
    sha256: 519522495fa8566944c51c903f7dda29abae106bcf3ec46a523754c49b636558
  - path: .planning/milestones/milestone-permissions/evidence/phase-3-reach-initial.json
    sha256: 53fc8ddf4723a574915884f4f767819d0374c4853d10f68059c52aa3aaa8cbec
  - path: .planning/milestones/milestone-permissions/evidence/phase-3-reach-repair-initial.json
    sha256: ef986e6582ba87788ecca82f9c6bfab624bb53983b4db9172d436fb432209bfa
  - path: .planning/milestones/milestone-permissions/evidence/phase-3-reach-repair-replay.json
    sha256: 35871aed4ba514ef820df8c4fbc4babbc875e191d4e925bc604d89b16bb4825d
  - path: .planning/milestones/milestone-permissions/evidence/phase-3-reach-replay.json
    sha256: 103c85de177c1fc461bbcdaf78f97e102297ea80541d653a5c1ea4c53b966351
  - path: .planning/milestones/milestone-permissions/evidence/phase-3-reach-scope-initial.json
    sha256: 853f34d49136dc7ca642886fc5cd9a06a6e785ab16d09a534b19d454145d8d8d
  - path: .planning/milestones/milestone-permissions/evidence/phase-3-reach-scope-replay.json
    sha256: 2c7a0204c9964899601a668812706d53d378f51e669ad02ea7805e934ffa93ea
  - path: .planning/milestones/milestone-permissions/notes/auto-intake.md
    sha256: cf6dd5198673c23df452a6d972be29d1216f7b3111f4c146040166d1d5bc8671
  - path: .planning/milestones/milestone-permissions/notes/milestone-permissions-plan.md
    sha256: e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513
  - path: .planning/milestones/milestone-permissions/notes/phase-3-answers.md
    sha256: 80a61f96dba6c9420ff1f7c27a21716f4fc04f6d968e89ae6f45144ad1ba4e48
  - path: .planning/milestones/milestone-permissions/notes/phase-3-corpus.md
    sha256: 512e524930a9d9cd3972b3ac376a8b95efc31d95226240a2b606c677edf57cfa
  - path: .planning/milestones/milestone-permissions/notes/phase-3-reach-start.json
    sha256: 81cdb223823b28c8dd030946052040a7c59bd57a291e9b065e0f27c8cabc87b4
  - path: .planning/milestones/milestone-permissions/notes/phase-3-readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/milestone-permissions/notes/phase-3-review-ruling.md
    sha256: f45c5f47794802de32335b5b6c59c5646ffddf3123dd0953183c650a79350c63
  - path: .planning/milestones/milestone-permissions/notes/phase-3-ruling.md
    sha256: 06feb5749d1d8fb39c9ce5a24af2378bf30d76a6665bb7beee537e0a7af026ef
  - path: .planning/milestones/milestone-permissions/notes/phase-3-scope-ruling.md
    sha256: f5224bef3a60187d6f39816d774fe7166f79e230754d81e3b104858ca113aace
  - path: .planning/milestones/milestone-permissions/notes/phase-3-spec.md
    sha256: b6553c078017139637e23aa2f1614fb9a109fed56262b458873716ecae3ee550
  - path: .planning/milestones/milestone-permissions/notes/reviewer-change.md
    sha256: c8232185e3cf4cd203803b1999a8997ca8e1b1e3c296681d717de4b8ef925c0f
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r1/BRIEF.md
    sha256: ecddfff101dc6783a3d5f0395c59550b170d57b82716b9e969a5eae9284c0138
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 6939ab4fc597256cb136b49e4b1867672bd7a39aa1eabc0ef802e4432be01ba3
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r1/brief.json
    sha256: 0ad4d66bf822ab7f54d06fe11d419ddd78e71d62d5bcd1b95496b35f9c2cff7a
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r1/diff.patch
    sha256: 6c69b02cf0967023db5bffbc8040e6164445fd9ee46ddc92c337863f583f0885
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r1/review.md
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r1/run.json
    sha256: 67dadcae73866b2e3d66f4f5897dcf355c3fe4edd8c62fc58552e48369f5508a
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r2/BRIEF.md
    sha256: bd2ac4bb7fb44d88f6fdd4b118e4ace0be07c13b27870c36afab117f5c86613c
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: f9b411bf08d2a251da6a8a0cf6e23d029a46bb7344ee742314d4565eb7cdb875
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r2/brief.json
    sha256: 8a6789e1d241ed68871c2e570f67317da1223457479c0ecc5a8cf4ed040aab18
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r2/diff.patch
    sha256: a522662818d35b744aeaa536b2200c360b5a40d36b7047ef4fd31a617ca1bea5
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r2/review.md
    sha256: 3e6169d61abe385f492acca159190967f97af8af44b204b71a3ab85f0dcc9a3e
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r2/run.json
    sha256: 86aaa9ce42cef548bc5e3d530ed22407bed2db01bf05fb2877707a3cf156a495
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r3/BRIEF.md
    sha256: 4ec224d3d858b10ff0073eb8291b437abe45cbb1d4dfe2988c9d8c85b7a87a6f
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r3/FINDINGS.md
    sha256: 6349e216b3aa1ebd349bc3a36d02eb2e479a16c1314439779ad504cfd93e03a9
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r3/brief.json
    sha256: 44689ae3a86c0fddb8b8fc4d8d10dc6d1dfdf5ff5e64a3b90dec13c2e0f03119
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r3/diff.patch
    sha256: ec46a3460d3e166f8230a1272281436dfaa508b27329abc9b3d90e3ef69ed5b9
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r3/review.md
    sha256: dc9d6e10a8bd6932e328b226f25a7cc5c50212e4f3e33c2c40d927050dcd850b
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-3-r3/run.json
    sha256: 5e43a072e81d6cc8adf63cf8c4747b81711789bfed020a83c3820e1f89f49411
  - path: devtools/PLUGIN_VERSION
    sha256: d612e32bad3e982c0bff1240bd4d9f08fced471fe070dc54d15a669eb636909e
  - path: devtools/ci_local.sh
    sha256: 296e0f70d4ab9ea58647a7c8f59d716e0d2e305e54423edc58d3391200525516
  - path: devtools/plugin_parity.py
    sha256: 7d4daa1a5a0bcb596d7e068136ed8d8b544866dfbf6de27639ab51a716d69c39
  - path: devtools/release_plugins.py
    sha256: 4315a0f36d5b3672054d32e3d62d04df6b2f77aa2fc4008769647a21f1446a6e
  - path: docs/coders.html
    sha256: 95882ce55dd1e93a7ca7293b46b20809f1c00f04e36f8d99ab710359e552ceaf
  - path: docs/milestone.html
    sha256: e426328053eabee2dc57dd07d4b3659333ac19576bc9d952549e20c1c8e749bf
  - path: docs/token-accounting.html
    sha256: 672af96181eb08a955ef9de12c3ee5e643a4fa5470c444869100156510275953
  - path: skills/coders/SKILL.md
    sha256: cb74681c21899c2c290ed8744689d0e44bbaa30b966291f09b477910dbbadfec
  - path: skills/milestone/process-phase/SKILL.md
    sha256: b53ee3a15b48c0482490d5f7d37d254dc9e9e0f971390a162fb3a9dee0672f0a
  - path: skills/milestone/process-phase/scripts/milestone_grants.py
    sha256: 56c2e873262a0d0872ccd20dd4453b864ac483fd6e38cdef45d1407b9b001e72
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: ccf3e2cafe68708163cee2e781ae333fe7a0ae4ffa7c14e302819aa2db0d483f
  - path: tests/test_capture_upgrade.py
    sha256: 004c2c7e28dfc8edc2c2ee03daccd93a2bdeab177c6c1b4593d1210b6af4d368
  - path: tests/test_milestone_grants.py
    sha256: a4af1cb70271dd683a91b102a9d3e520d79bcde7932e72b8f748b7ec6f24145a
  - path: tests/test_plugin_parity.py
    sha256: d21ab57056f01e59eb20e8f27b410faa03c54b4ef33accc3aa6ed9678f2b2e08
  - path: tests/test_plugins.py
    sha256: c90d9598a0045842ef333d7e11358bb777142aeca182618d77fe1ba3d4c8cb3e
---

# Claim

A verified installation move can preserve an existing grant while the owner approves an exact repair to the source of the inherited Codex pair or the local Claude Code pair. An inventory alone cannot authorize changing the main checkout. This covers 3A–C in the [approved plan](notes/milestone-permissions-plan.md) within the offline boundary of A2.

## What shipped

- The [spec](notes/phase-3-spec.md), [original ruling](notes/phase-3-ruling.md) and [scope ruling](notes/phase-3-scope-ruling.md) retain U1–U7. At b3fe6872 the missing upgrade path gave 43 failures. e7a771a6 added preview, separate approval, locked replacement and renewed inspection. Keep the external inventory and the quiescent owner interval.
- U1–U3 distinguish a stale pair from missing, current, duplicate and unsupported producers. An omitted inheritor blocks the edit. Sibling local pairs remain independent. U4–U5 check the publication boundary and preservation of grant restrictions, balances and expiry. A separate repair signature binds the observed impact and old settings. No grant authorizes client trust.
- U6 exercises the existing usage lifecycle with disposable inputs. U7 checks both plugin names, both installed phase paths and both clients. Parity exercised 8 solo and 12 dual configurations with 180 paths, 46 executable pairs and zero skips. Generated payload version 0.2.21 is local only.
- Component review reused routing resolution, grant verification and the locked transaction. The seven suggested matches and their limits are addressed in the spec implementation findings. The index now includes signed worktree coverage. The release and build flow is unchanged. Replayed the same build root against changed inputs and preserved initial reports for each refusal.

## Gate output (verbatim)

The commands, exits and verbatim summary lines are in the front matter. X is dvtm 0.2.14's bin/dvt-python, S its skills directory, T its review helper, N this milestone's notes and g a private output directory. The release diagnostic has its own exit convention.

The owner authorized a single supervised Codex driver at a time. A fresh arm, submit, entry, matching stop and completion were required for each turn. The completion checks observed 49, 122, 60, 49 usage rows respectively. Private traces, identifiers, journal, counters and complete raw logs are outside Git. The checks establish these turns only.

Python 3.9 from the system path could not import contextlib.chdir for parity. Selecting Python 3.11 on PATH resolved it. An early reach check refused unstaged inputs. The staged run required 16 dispositions. See the [initial scope report](evidence/phase-3-reach-scope-initial.json) and [replay](evidence/phase-3-reach-scope-replay.json). The local parallel pytest selections were interrupted to move them to beast-3. Only the completed runs count. The isolated checkout there started at 9ddf0915 with the same 15 changed product, test, documentation and index files as fb16613, checked by SHA-256.

The four final test selections ran 161, 422, 93 and 378 tests respectively. All four commands exited 0, covering 1,054 tests. The first attribution check identified the missing coder on 55958de2. I amended only the local message. The tree stayed identical at 82a06881. I stopped a duplicate local range run against the superseded history. The revised range and reach checks ran on beast-3 with the original begin ref. J denotes the private gate directory. The local scope regression failed before fb16613 and exited 0 afterwards. The scope and denial controls ran 12 cases and the installed checks ran eight.

## Independent review

The [first attempt](notes/reviews/phase-3-r1/FINDINGS.md) ended without an opinion. The owner changed the reviewer to Gemini 4 Neon High. [Round 2](notes/reviews/phase-3-r2/FINDINGS.md) gave two blocking and two hardening findings. The first packet was truncated in additional context. 57c8eda7 corrected sibling visibility, literal spelling, unrelated synchronous groups and the private journal diagnostic. [Round 3](notes/reviews/phase-3-r3/FINDINGS.md) identified one blocking omission in signed coverage. fb16613 fixed it after a failing test. The denial claim did not reproduce. The grant verifier already consulted the main checkout. The two opinions both requested changes. No independent opinion covers the final repair. The review budget and convergence decision are in the scope ruling. Status on the third packet covers only its recorded files.

## Refactoring review

None needed. Both preview and apply already derive their proposal in capture_plan. Keeping the membership check there protects both paths while allowing inspection of a current pair. Moving it into project_sources would also reject a linked checkout's local repair. The fixture uses a single setup with an explicit signed membership choice.

## Boundary

The installation, signer, inventory and private state must be provisioned independently. The operator keeps writers stopped until reinspection. Native reload, actual trust and event delivery remain unobserved. Synthetic events qualify the helper behavior only. The measured implementation driver used the separately authorized controller. No live grant or hook was modified by the milestone. No automatic reviewer or controller launch is qualified by this record.

## Open questions

Carry the inherited real-client firing residual to phase 5 and close. Phase 4 owns verification of a hard spending limit before automatic dispatch. Local repair approval does not establish that limit.

## Refuted premises

Equivalent hooks need not have the same literal spelling. Registered sources and effective producers can differ across linked worktrees. Presence in a host inventory is insufficient for an inherited edit. These observations refine implementation within 3B. The plan already requires full coverage.
