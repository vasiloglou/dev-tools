---
milestone: mvp-first-planning
station: "phase-1"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-14
gates:
  - command: "\"$P/bin/dvt-python\" \"$P/skills/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/ontology_admission.py\" --root . start --kind phase --target mvp-first-planning/phase-01"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-1/reach-start.json\""
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 1
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 3bf218ec --strict --index-only"
    exit: 1
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 3bf218ec --strict --index-only"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_first"
    exit: 1
    output: "84 failed, 16 passed in 57.51s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k mvp_first"
    exit: 1
    output: "1 failed, 83 deselected in 1.06s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_mvp_first_milestone"
    exit: 0
    output: "4 passed in 11.85s"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py bump"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_first"
    exit: 0
    output: "106 passed in 105.87s (0:01:45)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or verified_native or progress_cross_project_and_plan_gate'"
    exit: 0
    output: "30 passed in 195.10s (0:03:15)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 1
    output: "2 failed, 299 passed in 246.03s (0:04:06)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "301 passed in 122.24s (0:02:02)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 44ba0b73 --strict"
    exit: 0
    output: "changed against 44ba0b73 (44ba0b7): 65 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.15 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=1af3a27494125cf3c26efc52de5ab15e6a1c2d91ef0a8f08909f1f0af0f1896a"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py -k 'paired_invocation or paired_first_transition or paired_milestone_links or verified_native_guidance'"
    exit: 0
    output: "8 passed, 179 deselected in 3.76s"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-1/reach-start.json\" --output \"$K/p1-obligations.json\" --summary"
    exit: 1
    output: "521fb2001eabb3ede9d3bff0573b37eee69850f4893cfef495bb900bc288630c skills/phase/process-phase/scripts/milestone_state.py supply a disposition and replay scenario"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-1/reach-start.json\" --output \"$K/p1-validated.json\" --summary"
    exit: 2
    output: "reach gate refused: stage proposed evidence inputs: .devtools/reach-evidence.json"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-1/reach-start.json\" --output \"$K/p1-reach.json\" --summary"
    exit: 0
    output: "enforced local: 10 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_first_pin_separator or mvp_first_pin_prose or mvp_first_marker_text or mvp_first_amendment_keeps_dependencies'"
    exit: 1
    output: "10 failed, 4 passed in 11.88s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_first"
    exit: 0
    output: "120 passed in 184.43s (0:03:04)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or verified_native or progress_cross_project_and_plan_gate'"
    exit: 0
    output: "30 passed in 208.25s (0:03:28)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "301 passed in 204.40s (0:03:24)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k acceptance_marker_syntax"
    exit: 0
    output: "8 passed in 9.48s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 44ba0b73 --strict"
    exit: 0
    output: "changed against 44ba0b73 (44ba0b7): 76 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=3654c6ff522438ac2ceaa9b252a88616c299cb477b518cabe9d5af409b03aa15"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-1/reach-start.json\" --output \"$K/p1-r1-obligations.json\" --summary"
    exit: 1
    output: "f8889960543f7cf2787d71b852f35906589108b27340fa715632edec5de104d7 skills/phase/process-phase/scripts/milestone_state.py supply a disposition and replay scenario"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-1/reach-start.json\" --output \"$K/p1-finalreach.json\" --summary"
    exit: 0
    output: "enforced local: 10 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_first"
    exit: 0
    output: "144 passed in 255.33s (0:04:15)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or verified_native or progress_cross_project_and_plan_gate'"
    exit: 0
    output: "30 passed in 280.40s (0:04:40)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "301 passed in 314.99s (0:05:14)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_first_marker or mvp_first_pin_boundaries or mvp_first_physical_lines or acceptance_marker_syntax'"
    exit: 0
    output: "36 passed in 23.93s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 44ba0b73 --strict"
    exit: 0
    output: "changed against 44ba0b73 (44ba0b7): 88 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=b4bf0882e652e0f970923bd25604b729a4cdf8f226e7c3fe107f3e09f494054e"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-1/reach-start.json\" --output \"$K/p1-end-obligations.json\" --summary"
    exit: 1
    output: "13a7c8aacd4533f528d38f109fc8799147218a559f3b9a0029a4ed4074ed4b4e skills/phase/process-phase/scripts/milestone_state.py supply a disposition and replay scenario"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-1/reach-start.json\" --output \"$K/p1-end-reach.json\" --summary"
    exit: 0
    output: "enforced local: 10 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_first_marker or mvp_first_pin_boundaries or mvp_first_physical_lines'"
    exit: 1
    output: "26 failed, 2 passed in 12.60s"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-1-r1\" --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-1-r2\" --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-1-r1\" \"$N/reviews/phase-1-r2\""
    exit: 1
    output: "unreviewed: tests/test_tools.py (changed since .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r2 read ec81bf03d640)"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "component search exited 0"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 44ba0b73 --pending \"$K/phase-1.message\""
    exit: 0
    output: "check: 5 commit(s) checked after 44ba0b73, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Numbered close record reaches main"
  reason: "The project runs the broad matrix at close. Local checks target the affected contracts."
evidence:
  - path: .planning/milestones/mvp-first-planning/001-plan.md
    sha256: 78a83f688cbd421c22d5f8ef4fec00049ccb2e074d6aa791128657a840bae046
  - path: .planning/milestones/mvp-first-planning/notes/mvp-first-planning-plan.md
    sha256: 26c77a290de79842bfb445c02e73c7d7f09f9251b2ed12d9b636c02429d30b89
  - path: .planning/milestones/mvp-first-planning/notes/phase-1-spec.md
    sha256: 5a3d927be35cd661fb888c22f7d73d5c2d5d9d7540998e505d495b7663c36725
  - path: .planning/milestones/mvp-first-planning/notes/phase-1-gate.md
    sha256: a51a0649964deb70a85940aeae56068222d2bf2a93e367bd84d652dfb731f815
  - path: .planning/milestones/mvp-first-planning/notes/phase-1-corpus/README.md
    sha256: 185678636b37b0e66c99795ae63e161d9ba8761db723d98fe7c120ff981ca9ed
  - path: .planning/milestones/mvp-first-planning/notes/phase-1-corpus/sample/a.txt
    sha256: b6a98d9ce9a2d9149288fa3df42d377c3e42737afdcdaf714e33c0a100b51060
  - path: .planning/milestones/mvp-first-planning/notes/phase-1-corpus/sample/b.csv
    sha256: f2a6a82f19be255479af8e08bf0837531af8a3dae5487c4f845c3a17615ca59f
  - path: .planning/milestones/mvp-first-planning/notes/phase-1-answers.json
    sha256: 7497c5a674b09d91fd2458d5f30262b3ae65c47651bdf403ff99279de68f60a8
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/readiness-initial.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/reach-start.json
    sha256: 4a6e87a18e5eed0939f18a759f1fae64964c0003201e05f1c9b11e65d55cf83e
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/red.md
    sha256: fec377e3967fdadc24991574346a9097bd503d403a8540143875bac3b1d7e17e
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/first-result.md
    sha256: b731fa8115f30b94f010cde922cb3e1e2ad904a57d497d8175a3833a98e6d613
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/first-result.patch
    sha256: 2117484402cf23fafa3576528f23ff61b48ab6dd8cb484c5f6671a477b5cb00a
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/findings.md
    sha256: 75f833015f602fca089a140079b2935514f4d665e082b21da6d3ae36b7338497
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/repair-red.md
    sha256: d7dc9cb68d964af9f7a1459dfab39c167093c00c57af45c4e8843e419e97d5e8
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/repair-red.patch
    sha256: df124d9cf07d742a62a30705b31b5d571aeb06367a499b1c3aa309f79be28bd8
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/r2-context.md
    sha256: 2a2e79fea6b1d05276aa9aa75ff5f8dc77d50cb5052f98d4e2e091b7f06deecb
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/final-red.md
    sha256: 6c02f4f1787f508fac67fcbc5e616c8caa76f4ab22646de453db180ad69fbd81
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/final-red.patch
    sha256: e7a814c6f7e84047dc37774cf827b188ebbeb116e6d0235133d14a2f9c5cafa3
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/verification.md
    sha256: a0884b02f70fb50c3e4fa1e88c2aa05adb77d828a5dc691cde5ad73b79f07615
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/review-status.txt
    sha256: d1cf64d87bd33f21c25e2a976aaef5c422f37fad8333e9ac14dcef3b765d221f
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/usage-initial.md
    sha256: e2cc581cdac98cda3e6af40d9a6e510347f55d8c6704b57ac344830415a04442
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/usage-repair.md
    sha256: 0c1b9ed1f16b37463f7655431bde0029708790c03dd3fa40ee7ed040651239ee
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/usage-final.md
    sha256: cf6a125a63c67695bc11216fdcba8d8a3686c6413ce156f05ac4c8df28585d28
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/reach.json
    sha256: ee13a1cf3d58552c158a769b37d7ac0d6efc6b5d323d5ea72ed6a5419629cd6d
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/reach-repair.json
    sha256: 82d1596d4934f8444e35d6e1e84ab6f9c6b89c1d854f263c015e45047c7a2d3d
  - path: .planning/milestones/mvp-first-planning/notes/phase-1/reach-final.json
    sha256: c20f4f5df48d7840e5c554d1595378b09b8b095bbc1bddbb076e5c25245671f7
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r1/run.json
    sha256: 256a7b4fc023486b036fee8fb59fea9b0bed703eb121eb7f9cf6ec5148e759f9
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r1/brief.json
    sha256: b3d1e12660ab80367676e803057cd57392e0a058b285bb1f253be6f112970962
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 41fd04d494228fef010fe75c889d484c8969468f01fa31f6ea1886ab27b53439
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r1/review.md
    sha256: 47365ef4fec93fdade9d7a4c5256effe1e3a898787508eaf06a8c4fe11f9d237
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r1/diff.patch
    sha256: 782fdfe6cdf2096d09e72ad739de5d8440a601a581a4f1f578c926e5090442db
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 459972551f4da25721f73e57a5ca1d1033b9e17f89dcd7872bd1beccffd83002
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r2/run.json
    sha256: a11969a0f461fb07bb74a23db3b20238434282ca437bf9a17a2304844b11d220
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r2/brief.json
    sha256: c3afe56a6a58ae572f865f2567976ec2ffd53fc3ccc1b307a99c8facd54750ab
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 7a2438fe4ada493e333e6b15fb6cd0c027b3a7fb57431095278de53616e0e96c
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r2/review.md
    sha256: d50367a713f0f20fc9b477dbd02065a769e1d6ed5b9e581a53ee5dead45bdd5a
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r2/diff.patch
    sha256: dcaf6e91d6ce5b21fed689d9ed42c2b8a2b4d15a08c1d218220fcbc346eccb61
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 752c02c0fdf9b00550e9d43fb83b1eaa09d0a7ec501d8c7b543915b46e7b579e
  - path: skills/phase/process-phase/scripts/milestone_state.py
    sha256: 9958deb0f5666ba49558285cc4b552dcad7295ee47f6b3eb1516b5aee4f433b4
  - path: skills/phase/process-phase/scripts/phase_verification.py
    sha256: 39d87312fca34d378af33bf68f74299a9d6827b3ba7b208461a16b5ad818921d
  - path: skills/milestone/start-milestone/SKILL.md
    sha256: b6dd108668ce51ea879a9601c4f1743c58fe2de7f1209179b8694b71330c4afd
  - path: skills/milestone/process-milestone/SKILL.md
    sha256: 4dd7072bb28d6a1da8099cbaa493e57738f551d276df2a09824f4be1dca38194
  - path: skills/milestone/process-phase/SKILL.md
    sha256: ccb0effec17e9030b15c16f12f60fe0cb496b33a964fbb7521eb688135f52386
  - path: skills/milestone/process-phase/references/milestone-record-format.md
    sha256: 1beb24f6b2b8b8a5cbb342b53ad263566f2c1ea27784a897acbd15bbeebbe93f
  - path: docs/milestone.html
    sha256: c316f33a4e1eed537521f74fbee35abf55e7d40359d5aba33ee6ff4d77025aaf
  - path: devtools/PLUGIN_VERSION
    sha256: 83d303e6b26d4650921ff1388729c76bb1397419877ffcf30cb403e2a5501421
  - path: devtools/plugin_parity.py
    sha256: bc25047dda9bb72c643ea4ac385e778ae2f5cbd2a86876d15db46f4824993d48
  - path: devtools/ci_local.sh
    sha256: ad3f7f2f3e115fd257f6eac69e0267fb017a54f3c2bc85e52a07efdccc40480e
  - path: devtools/release_plugins.py
    sha256: 2ebf2012f6c04ef83dcf63af5b5e14aca94d22e68f003330cb07ac3972215966
  - path: devtools/plugin_inventory.json
    sha256: 20a1ba206b01df496c7a1cf157b9b8e524f7b7e46e6d585d90c02e90e8955bbd
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 0829046c2ac825a644ff9d7e7c062523ca407ea64506d6d4d28ca6a8a566ba76
  - path: tests/test_plugin_parity.py
    sha256: e977b1a4ad4788b50c0506f3ef109f7f2fd13549780a1457a7eae73b752171d9
  - path: tests/test_plugins.py
    sha256: d9068f8090566c9132a873492844b64f95c9397c24b6193058175b166bb8126a
  - path: tests/test_tools.py
    sha256: cb746473cdbec81ebb9b3d339f4627a0448d916c5154c558d37ac6d203da02cb
  - path: .devtools/reach-evidence.json
    sha256: 126f8f02cc0c1d1bac971b516e7805911eefa18b96135367147bd24444ba8348
  - path: .devtools/components/COMPONENTS.md
    sha256: 6ab90435594629d519f6d7f9359adc2ad92bfb519f27999d22e50e66310e82e0
---

# Claim

Both installations refused an addition without the listing proof and admitted the filter after the listing worked. The final phase 1 selection exited 0 with 144 checks.

## What shipped

The [verification map](notes/phase-1/verification.md) covers A–E, C1–C2 and O5. The first focused run reached the checkpoint. The public command printed only a.txt with exit 0, so the locked LIST check exited 1. Repair restored a.txt then b.csv and admitted the filter. The original listing still worked alongside the filtered result. CSV remained deferred. Test time for the initial two checks was 44.982 seconds.

Milestone.binding reads the ordered core. Milestone.coverage checks the exact requirement and the verified chain. Milestone.completion keeps the original revisions. The project can retain an unchanged unmarked approval with an owner-selected ancestor and the pin alone. The verification reader reuses the close order. The coordinator, direct phase, planning skill, record reference and public page explain checkpoint recovery and the timing of a detailed spec. The installed probes, catalog and caller pins changed together at 0.2.15.

## Measurements

From e8223ecc to 7d86e24d the two readers added 173 lines against 100–165. Parity added 37 against 15–35, with another five in version and caller files. Tests added 535 against 125–205, including in-file fixture helpers. The catalog added 26 against 25–55. Guidance and its page added 108 against 40–75. Count generated installed files separately at 882 additions. The test total exceeds twice 205 and even twice the combined test and fixture ceiling of 260. Carry that cost into the next design.

The evidence lane used the existing delegated gate. [Initial](notes/phase-1/usage-initial.md), [repair](notes/phase-1/usage-repair.md) and [final](notes/phase-1/usage-final.md) capture checks exited 0 at entry and completion for all five supervised turns. The 292 observations have no missing counters or trace issues. The initial chat's unsuccessful attempts to enter before supervision are documented in the intake. No implementation ran in them.

## Gate output (verbatim)

The entries give the commands and verbatim output excerpts. P is the released dvtm 0.2.14 root. N is this milestone’s notes directory. K denotes private scratch storage. The checks retain the default project exclusions. Test workers run in disposable checkouts on beast-3 with Python 3.11 and the pinned GND tool. Client names in tests are harness arguments.

    $ "$P/bin/dvt-python" "$P/skills/workflow-routing/scripts/setup.py" resolve --project . --harness codex --requested milestone
    milestone
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/components/scripts/ontology_admission.py" --root . start --kind phase --target mvp-first-planning/phase-01
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/install.py" --phase-readiness --root . --target origin/main
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" begin --target origin/main --state "$N/phase-1/reach-start.json"
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    exit 1

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 3bf218ec --strict --index-only
    exit 1

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 3bf218ec --strict --index-only
    exit 0
    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_first
    84 failed, 16 passed in 57.51s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k mvp_first
    1 failed, 83 deselected in 1.06s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_mvp_first_milestone
    4 passed in 11.85s
    exit 0

    $ uv run --no-project --python 3.11 python devtools/release_plugins.py bump
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_first
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 67%]
    ..................................                                       [100%]
    106 passed in 105.87s (0:01:45)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or verified_native or progress_cross_project_and_plan_gate'
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 195.10s (0:03:15)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    2 failed, 299 passed in 246.03s (0:04:06)
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 95%]
    .............                                                            [100%]
    301 passed in 122.24s (0:02:02)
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

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 44ba0b73 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: devtools/plugin_parity.py:route_observations matches routing.setup / skills/workflow-routing/scripts/setup.py:project_route (route, selected, workflow). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:declaration matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:plan_reuse_fields (declaration, ending, inside, line). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    changed against 44ba0b73 (44ba0b7): 65 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ uv run --no-project --python 3.11 python devtools/release_plugins.py status
    WARN `--no-project` was provided, but no project was found
    version in the tree: 0.2.15
    released: 0.2.14 (plugins-v0.2.14)
    18 plugin file(s) changed since plugins-v0.2.14
    0.2.15 is ready: after the merge, run `release_plugins.py tag` on main
    exit 1

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=1af3a27494125cf3c26efc52de5ab15e6a1c2d91ef0a8f08909f1f0af0f1896a
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py -k 'paired_invocation or paired_first_transition or paired_milestone_links or verified_native_guidance'
    WARN `--no-project` was provided, but no project was found
    ........                                                                 [100%]
    8 passed, 179 deselected in 3.76s
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-1/reach-start.json" --output "$K/p1-obligations.json" --summary
    521fb2001eabb3ede9d3bff0573b37eee69850f4893cfef495bb900bc288630c skills/phase/process-phase/scripts/milestone_state.py supply a disposition and replay scenario
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-1/reach-start.json" --output "$K/p1-validated.json" --summary
    reach gate refused: stage proposed evidence inputs: .devtools/reach-evidence.json
    exit 2

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-1/reach-start.json" --output "$K/p1-reach.json" --summary
    enforced cumulative: 10 obligations, 0 missing
    enforced local: 10 obligations, 0 missing
    exit 0
    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_first_pin_separator or mvp_first_pin_prose or mvp_first_marker_text or mvp_first_amendment_keeps_dependencies'
    10 failed, 4 passed in 11.88s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_first
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 60%]
    ................................................                         [100%]
    120 passed in 184.43s (0:03:04)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or verified_native or progress_cross_project_and_plan_gate'
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 208.25s (0:03:28)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 95%]
    .............                                                            [100%]
    301 passed in 204.40s (0:03:24)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k acceptance_marker_syntax
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 9.48s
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

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 44ba0b73 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: devtools/plugin_parity.py:route_observations matches routing.setup / skills/workflow-routing/scripts/setup.py:project_route (route, selected, workflow). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:declaration matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:plan_reuse_fields (declaration, ending, inside, line). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    changed against 44ba0b73 (44ba0b7): 76 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=3654c6ff522438ac2ceaa9b252a88616c299cb477b518cabe9d5af409b03aa15
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-1/reach-start.json" --output "$K/p1-r1-obligations.json" --summary
    f8889960543f7cf2787d71b852f35906589108b27340fa715632edec5de104d7 skills/phase/process-phase/scripts/milestone_state.py supply a disposition and replay scenario
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-1/reach-start.json" --output "$K/p1-finalreach.json" --summary
    enforced cumulative: 10 obligations, 0 missing
    enforced local: 10 obligations, 0 missing
    exit 0
    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_first
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 50%]
    ........................................................................ [100%]
    144 passed in 255.33s (0:04:15)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or verified_native or progress_cross_project_and_plan_gate'
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 280.40s (0:04:40)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 95%]
    .............                                                            [100%]
    301 passed in 314.99s (0:05:14)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_first_marker or mvp_first_pin_boundaries or mvp_first_physical_lines or acceptance_marker_syntax'
    bringing up nodes...
    bringing up nodes...

    ....................................                                     [100%]
    36 passed in 23.93s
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

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 44ba0b73 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: devtools/plugin_parity.py:route_observations matches routing.setup / skills/workflow-routing/scripts/setup.py:project_route (route, selected, workflow). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:declaration matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:plan_reuse_fields (declaration, ending, inside, line). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    changed against 44ba0b73 (44ba0b7): 88 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=b4bf0882e652e0f970923bd25604b729a4cdf8f226e7c3fe107f3e09f494054e
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-1/reach-start.json" --output "$K/p1-end-obligations.json" --summary
    13a7c8aacd4533f528d38f109fc8799147218a559f3b9a0029a4ed4074ed4b4e skills/phase/process-phase/scripts/milestone_state.py supply a disposition and replay scenario
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-1/reach-start.json" --output "$K/p1-end-reach.json" --summary
    enforced cumulative: 10 obligations, 0 missing
    enforced local: 10 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_first_marker or mvp_first_pin_boundaries or mvp_first_physical_lines'
    26 failed, 2 passed in 12.60s
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/phase-1-r1" --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/phase-1-r2" --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" status "$N/reviews/phase-1-r1" "$N/reviews/phase-1-r2"
    unreviewed: tests/test_tools.py (changed since .planning/milestones/mvp-first-planning/notes/reviews/phase-1-r2 read ec81bf03d640)
    exit 1

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    component search exited 0
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    enforced cumulative: 10 obligations, 0 missing
    cumulative reachability exited 0
    component search exited 0
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/coders/scripts/coders_tool.py" check --base 44ba0b73 --pending "$K/phase-1.message"
    check: 5 commit(s) checked after 44ba0b73, 0 refused
    exit 0

The failure controls precede each corresponding implementation in [the findings](notes/phase-1/findings.md) and the Git history. Commands here are grouped by candidate. The two component rereads cleared after the capabilities were updated. The release status exit of 1 means a release is due. The initial reachability attempts without dispositions exited 1. A temporary index alone exited 2 because evidence also had to match on disk. Both final comparisons exited 0. The earlier report and the report before the last repair apply only to their respective snapshots. The local phase gate recorded the original anchor. The final disposable gate had the same blob and verified the exact committed tree. The range ended at 7d86e24d.

## Boundary

One reviewer is one reviewer. Both reviews were read-only and requested changes. The reviewer read only the visible packet. The second round included the omitted spec, original tests and amendment rule. It confirmed the challenged amendment refusal. All three second-round findings concerned the previous repair. The ratio was 3/3, so convergence and the budget stopped phase review. The [review status](notes/phase-1/review-status.txt) exited 1 because eight paths changed after review. The ledgers have no open findings. Checks on 7d86e24d support those final changes. There is no independent approval of them.

The owner judges usefulness. A declared focused command can be an inadequate test. Sync-only and other prose runs rely on the driver. These disposable tests did not qualify live clients, prove arbitrary Markdown parsing, authorize publication or complete the roadmap workflow. The broad matrix retains its close trigger.

## Open questions

Q1. Can phase 2 reduce fixture cost by sharing the two-file input and building on the existing roadmap project, lock and wave helpers? Phase 2 owns this comparison.

## Refuted premises

The initial [red cases](notes/phase-1/red.md) disproved that generic dependency replay sufficed. A pin also changes the bound project digest. The [review reproductions](notes/phase-1/repair-red.md) and [last regressions](notes/phase-1/final-red.md) disproved that prefix matching, simple link exclusions or stripping any matching pin preserved legitimate prose and all original line boundaries.

## Refactoring review

Refactors EXECUTED. Reuse the physical declaration reader and phase order in verification. Share fixture setup and the installed reader across the positive and negative controls. The original acceptance cases and historical controls exited 0. The roadmap wave and gate subsystem entries still describe the same responsibilities.
