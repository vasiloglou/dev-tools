---
milestone: milestone-permissions
station: "phase-4"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-4
date: 2026-12-14
gates:
  - command: "\"$X\" \"$S/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$X\" \"$S/components/scripts/ontology_admission.py\" --root . start --kind phase --target milestone-permissions/phase-04"
    exit: 0
    output: ""
  - command: "\"$X\" \"$S/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
    output: ""
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-4-reach-start.json\""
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
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_actions.py -q --tb=line"
    exit: 1
    output: "44 failed in 157.88s"
  - command: "uv run --no-project --python 3.11 --with pytest python -B \"$QUAL/clean.py\""
    exit: 0
    output: "correct in-memory verdict, replay refused, one call zero micro-USD"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 1
    output: "component index exited 1"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_actions.py tests/test_milestone_grants.py tests/test_capture_upgrade.py tests/test_usage_capture.py -q"
    exit: 1
    output: "1 failed, 212 passed in 684.49s (0:11:24)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'capture or milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration or grant or dispatch' -q"
    exit: 0
    output: "93 passed, 94 deselected in 690.21s (0:11:30)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py tests/test_plugins.py tests/test_sync.py -q"
    exit: 1
    output: "6 failed, 372 passed in 470.52s (0:07:50)"
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base HEAD~1"
    exit: 0
    output: "check: 1 commit(s) checked after HEAD~1, 0 refused"
  - command: "\"$X\" \"$T\" status \"$N/reviews/phase-4-r1\""
    exit: 0
    output: ".planning/milestones/milestone-permissions/notes/reviews/phase-4-r1: phase review by agy (gemini-4-neon-high), done, 6 finding(s) in the ledger"
  - command: "\"$X\" \"$T\" status \"$N/reviews/phase-4-r2\""
    exit: 0
    output: ".planning/milestones/milestone-permissions/notes/reviews/phase-4-r2: phase review by agy (gemini-4-neon-high), done, 0 finding(s) in the ledger"
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base b12c23bb0813a594fa8de27aeecc9596b0919219 --pending \"$J/p4-record.msg\""
    exit: 0
    output: "check: 3 commit(s) checked after b12c23bb0813a594fa8de27aeecc9596b0919219, 0 refused"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-4 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-4 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 153 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-4 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-4 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 75 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 182 paths, 48 executable pairs, 0 skipped, sha256=f3a11b27d1af96be2ec99ede7c5c80dd5dea6b6552679c5409dd6d88b7434aad"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.22 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base b12c23bb0813a594fa8de27aeecc9596b0919219 --strict"
    exit: 0
    output: "changed against b12c23bb0813a594fa8de27aeecc9596b0919219 (b12c23b): 65 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 182 paths, 48 executable pairs, 0 skipped, sha256=b6a9e69200a49a6f924c5a068f29cbb6095a2c30bbb76f338606a95a6598162e"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-4-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "eb453ba3773cca0e234267ce4811adf5691b0da649a42637c2ee0425b3ae8504 skills/milestone/process-phase/scripts/review_tool.py supply a disposition and replay scenario"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.22 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base b12c23bb0813a594fa8de27aeecc9596b0919219 --strict"
    exit: 0
    output: "changed against b12c23bb0813a594fa8de27aeecc9596b0919219 (b12c23b): 65 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-4-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "eb453ba3773cca0e234267ce4811adf5691b0da649a42637c2ee0425b3ae8504 skills/milestone/process-phase/scripts/review_tool.py supply a disposition and replay scenario"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-4-reach-start.json --summary --output \"$g/reachfinal.json\""
    exit: 0
    output: "enforced local: 11 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 182 paths, 48 executable pairs, 0 skipped, sha256=9ef725393da68812ff961da683924de88ef5db18e075b01f431a2c4733dab536"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.23 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base b12c23bb0813a594fa8de27aeecc9596b0919219 --strict"
    exit: 0
    output: "changed against b12c23bb0813a594fa8de27aeecc9596b0919219 (b12c23b): 81 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-4-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "6fb7b35183cf9817406fdc8ea379894539f11cf4cdcdd3c42f043dc74515c2c5 skills/milestone/process-phase/scripts/review_tool.py supply a disposition and replay scenario"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-4-reach-start.json --summary --output \"$g/finalReach.json\""
    exit: 0
    output: "enforced local: 11 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py tests/test_phase_branches.py -q"
    exit: 0
    output: "198 passed, 1 skipped in 528.09s (0:08:48)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py -q"
    exit: 0
    output: "38 passed in 75.56s (0:01:15)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_actions.py tests/test_milestone_grants.py -q"
    exit: 0
    output: "138 passed in 199.10s (0:03:19)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py tests/test_usage_capture.py -q"
    exit: 0
    output: "83 passed in 241.00s (0:04:00)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'capture or milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration or grant or dispatch' -q"
    exit: 0
    output: "93 passed, 94 deselected in 411.42s (0:06:51)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py tests/test_plugins.py tests/test_sync.py -q"
    exit: 0
    output: "378 passed in 236.70s (0:03:56)"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered close record reaches main"
  reason: "Focused tests and installed parity cover each phase"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: c6f6725762c96ad50d85dec815321aae76a0ce1d3de13d949ccf7022b99ed948
  - path: .devtools/components/decisions/1d93265908024f63a146b10d3c34227a.json
    sha256: 4c68776a608cf7dc51de26a3c0a2b4c646affde633f9a07ca9b6c13a43874f49
  - path: .devtools/components/decisions/36aa7292ed32417aa8daed5c49d3f950.json
    sha256: e898f78b839d4e2787b3d8da7b00c405edec8d60609d85bfb7a22bd95d195f7e
  - path: .devtools/components/decisions/84d2164f30524bff8023ae53626ec4d2.json
    sha256: c531f30814673e9028f35016f221f8bef12429d78f8024e22689378c93980f77
  - path: .devtools/components/decisions/90ca050c209e40499475409faabb9f7a.json
    sha256: 12da9d5c52c847c8357e7278d4920615b57bffd3eaf19dbae58920249b6385a8
  - path: .devtools/components/decisions/a09bb8e3351546718a340164be3593c6.json
    sha256: 7c11eecad8842f6c11b9b6baf82fd22d0820dbb1df91f22bcf02d8fd19058eb3
  - path: .devtools/components/graph.md
    sha256: d22fabe6005a715eab33ea9f939adc24168acf21454c1b572867ff1fda8572b1
  - path: .devtools/components/receipts/279b7db6e52d495dafce91ef5920935c.json
    sha256: 384fe9229b5f1654767c470afe8cb04b2812b0c095596a93f66d25ecdb7ee197
  - path: .devtools/components/receipts/36e4bb1bfd874e778d90932c55964e5f.json
    sha256: 6f283fdeaba1c275f4333fa2c3496c5ea003816bea3e4e4d51b31c59d088ca1c
  - path: .devtools/components/receipts/61eac79cf164427ea56f75f2d0c49e37.json
    sha256: 86f9bf1108980313ecb57a881fe85592e99d6d8f3d9b3978a4fceee9557d7d0d
  - path: .devtools/components/receipts/825edcce221a49c2847a8ca23ac968a3.json
    sha256: 35dae50b5e70a42e3a1a3de4e065f839174e9ce1d51501a75418603c3964a6ed
  - path: .devtools/components/receipts/90817fb5e763496ab27ba0de7279221f.json
    sha256: 392e25de3662ab680929bc7e3f74f45f9fa44d584dc17632e2b411c7bde76694
  - path: .devtools/components/receipts/a4c7e1c46a984425b016f3893bd79fd2.json
    sha256: b0d8d20f0aa26633fb301e472b34b026ca4a2d2973fc65db5404c02f4816a836
  - path: .devtools/components/receipts/c879e970c449463f88b6364b4e03b8c3.json
    sha256: 483e326d28d5aa85c08edaafd6824761e4e1886fab28cdd9175120d842802cca
  - path: .devtools/components/receipts/feaa0daaf0ee422fbb8070062ca6001e.json
    sha256: 0d58c024d3a7696e387d36f184bc22ba875927e053d23129aaaa134cd2c3d4ef
  - path: .devtools/reach-evidence.json
    sha256: 770c22525f6c970d041e8e7d286957c7be3aceada124fa8c2ddae57b37c64026
  - path: .planning/milestones/milestone-permissions/001-plan.md
    sha256: f6ec5408b486914f6d5cbd5de32fb6bdd84b0eb6aac705c95a64f81c99afaf83
  - path: .planning/milestones/milestone-permissions/002-phase-1.md
    sha256: bf11e11aec00a868793dcdde022abd5d7d00a13b4d05a0271ca0d8f0a8b87bb8
  - path: .planning/milestones/milestone-permissions/003-phase-2.md
    sha256: 519522495fa8566944c51c903f7dda29abae106bcf3ec46a523754c49b636558
  - path: .planning/milestones/milestone-permissions/004-phase-3.md
    sha256: 8f53bc6e76f7424fe290c71cba50cfd6023f09fa3c93e02f5acf10d62f63929e
  - path: .planning/milestones/milestone-permissions/evidence/phase-4-reach-final.json
    sha256: 1c1f17627fb2c1f7649c03ac51f7cd5017506d0f721bfa8d9e9996ef8e7ce2f3
  - path: .planning/milestones/milestone-permissions/evidence/phase-4-reach-initial.json
    sha256: e2cf0a46f3aa9dfc8612b41ad810c47a2d3abb3405923681ae7b448b463c5ed0
  - path: .planning/milestones/milestone-permissions/evidence/phase-4-reach-repair-initial.json
    sha256: b54af6261898d501ee48ecf244a4ed58117c3d6ff2c3ff5431da542fa3e44e04
  - path: .planning/milestones/milestone-permissions/evidence/phase-4-reach-replay.json
    sha256: 91f86ee3fe334e8dd69cbee4f5404ba017e5ef8c9ade266da4ee7a221bfa0eeb
  - path: .planning/milestones/milestone-permissions/notes/auto-intake.md
    sha256: cf6dd5198673c23df452a6d972be29d1216f7b3111f4c146040166d1d5bc8671
  - path: .planning/milestones/milestone-permissions/notes/milestone-permissions-plan.md
    sha256: e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513
  - path: .planning/milestones/milestone-permissions/notes/phase-4-admission.json
    sha256: 5c0d48013719abff78b73adc24541de6fba90f29d9a40710145cdb968862f3f2
  - path: .planning/milestones/milestone-permissions/notes/phase-4-launch-ceiling.md
    sha256: 571277a753d9d906f5828f2c28c7d569a59061bfa4a1ee2c1c4fe0ff6d4f1406
  - path: .planning/milestones/milestone-permissions/notes/phase-4-local-result.md
    sha256: e2e6ea15be581283758c186861efa62f70d99441c9037cc5c4f1375141b69b56
  - path: .planning/milestones/milestone-permissions/notes/phase-4-reach-start.json
    sha256: 1322b5dc959e9df580fb0e3789bdc9b395c0c9a92afaf6197684ca6e4a626af9
  - path: .planning/milestones/milestone-permissions/notes/phase-4-readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/milestone-permissions/notes/phase-4-review-ruling.md
    sha256: d0c38a0c24a31af7b27e80dbde1ceb65f5baad7968ccb4234767c16509b452f3
  - path: .planning/milestones/milestone-permissions/notes/phase-4-ruling.md
    sha256: c31601fc93f8957a5b893a2dc7083d8b5cfe7d1640ccc1ec11559ce51272a7bf
  - path: .planning/milestones/milestone-permissions/notes/phase-4-spec.md
    sha256: c4e8ac48cb4b765b1c50d5c7a30d467dc9627aecc3acaa503924c5f0a8edddd0
  - path: .planning/milestones/milestone-permissions/notes/reviewer-change.md
    sha256: c8232185e3cf4cd203803b1999a8997ca8e1b1e3c296681d717de4b8ef925c0f
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-4-r1/BRIEF.md
    sha256: c9381a676b747783e93af761f948fe3d0be6d6be933c32f191a9d47eab30600d
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 36895d4cbd9fdafed8e126585194a06459ab649218082632033608f4fd1d4a46
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-4-r1/brief.json
    sha256: 783becaef4672549e1dc532459bd608aa6fced3f69eb4b23c27f70eabcab1067
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-4-r1/diff.patch
    sha256: 96eb6fbb43e0c025ff5ac93924759d90e54f2c8cfb96af0c1745943ba9991e66
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-4-r1/review.md
    sha256: 0dba1af1c6a72b735c030a520d95ca0f029b504094573cca030f17caddade069
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-4-r1/run.json
    sha256: 3b48f021b4ab619a304c3c995821485518ebf7ff9d5b4617bdedc8c9897a3656
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-4-r2/BRIEF.md
    sha256: baa10b01f70fe7ca09f6a7bfb6693f9d1da7b29001b2cd79d1c0dbe44ceac670
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-4-r2/FINDINGS.md
    sha256: a3e66d8cf5093d8f62dc56e7e169a8861466ec65ff4a843aeb96f4b419afbb32
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-4-r2/brief.json
    sha256: a42ba92f42a8fdd79aee3f238e20f8c07a916450ff1d2c47077572260a8b7a3b
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-4-r2/diff.patch
    sha256: 037fdeec90ef31a19ba05c5448af165ed82a8b616658a3efecbe94a95ba8e5f8
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-4-r2/review.md
    sha256: f2f024384d49cfc11f3fdff28ed50c4cc1c94bb29a7463a0137645ce51f92763
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-4-r2/run.json
    sha256: d55e67241ac54d3982c2eae8f2275349aaca05bc188bfa14a19501f97cf0e351
  - path: devtools/PLUGIN_VERSION
    sha256: 13b377964e3a32083a6f53e6c4a9c0e4d81594f31035faed41aba7c4cb340e0f
  - path: devtools/ci_local.sh
    sha256: 84d15fb9e99df7afb347abaa6a9c3de41131a54b804e670bba3c2623550d16c9
  - path: devtools/plugin_inventory.json
    sha256: d9ee4f7e873764760d88d130c1baf19dc8fcf3692ee51eff20896c7b3f852421
  - path: devtools/plugin_parity.py
    sha256: 1297e805608b82a68f9b341913dff4e9aba91ba6e81cf2d82bf6fa7bbd1ca692
  - path: devtools/release_plugins.py
    sha256: fd56e88fd91d1315331b12ceda305b0c8a0400ebcd8dc843fa592cfd9d8aa696
  - path: docs/coders.html
    sha256: 14232f41f60e3a6014f1cf4a7c718f7377fcfaf1f290b8d78b785f78502d33fc
  - path: docs/milestone.html
    sha256: 969e7111e44b03ffdf93a41cb4f685ffe8e7d08e4593f052f565c6c02be67925
  - path: skills/milestone/process-phase/SKILL.md
    sha256: 6dc62a0786fa0a7ac228b0b6f2e3f68a847825eacd5a8dda9835c06813a9556f
  - path: skills/milestone/process-phase/references/review-and-record.md
    sha256: fc18312b322b81d8c3d82b5162c15bbf9c8a015e738c99144635ace2bee789a2
  - path: skills/milestone/process-phase/references/review-tool.md
    sha256: 9936367190123f2face3f85ecca304e8bc1fd0d2a4ebd18526f66730154a8b93
  - path: skills/milestone/process-phase/scripts/local_review.py
    sha256: cfecaa83d9f3177c968976c95edfd52000a0557dd309c5eeaf4d2db569ba87bb
  - path: skills/milestone/process-phase/scripts/milestone_grants.py
    sha256: b205904b4c1fb38553634469020d29d582d8f290c94c5c2b42720b9e9c7cd8cb
  - path: skills/milestone/process-phase/scripts/review_tool.py
    sha256: 7ce3a79012d2ed432a6c9d2647400ff9ba382dfb341a71f524eac377236cb947
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 7e44b34df6672d1bd26035712582148d323575cc01f9bcee4fc68542e5bbd106
  - path: tests/test_milestone_actions.py
    sha256: 0483a8d5a600be0cabe239437df678eaf507e863ce593fd5567337512fcd5979
  - path: tests/test_own_index.py
    sha256: 7c215acfb5c3e8455d30bbe1abc2d233a7dc91ea5bc059ea46bcb4e315cd34c3
  - path: tests/test_plugin_parity.py
    sha256: f0af3c4e2d9ed06d4cc0f3b4abfbd00d58b31dee9ee6063d2204a3dc5d278374
  - path: tests/test_plugins.py
    sha256: ab1360114affed686700920f2b0381341a286f3c2daa8a8a711beb446d0fa0cd
  - path: tests/test_release_plugins.py
    sha256: 210677f4d416331384a2e844ef30d7b8134160de513070e67a71f3e93f77b8d0
  - path: tests/test_review_tool.py
    sha256: b2dd390562399a451e474a3a62214a0d844973379d2d45eed62e9404364d5ff1
  - path: tests/test_toolchain.py
    sha256: 783f97b394d0cc33fb1d6da6a6baf87f2b9db01240976eef18c149b750fe4775
  - path: tests/test_usage_capture.py
    sha256: 0715b82a810e8f47a14c9a0ced323f45944328cf4171261044b992563bf476b1
---

# Claim

The [amended spec](notes/phase-4-spec.md) and [delegated ruling](notes/phase-4-ruling.md) cover 4A–C. The verified local route can spend one remaining call with a zero dollar balance. No automatic cloud or controller route qualifies. The independent reviewer for this milestone remains Gemini.

## What shipped

- 265d5d91 binds the exact private action to the signed scope and checks the installed helper, invocation and measurement. The review returns in memory. A reservation survives ambiguity. Locked rechecks keep cumulative and milestone limits across retries and replacements. Commit uses the approved topic ref, parent, staged paths, tree, message, hook bytes and coder attribution.
- The [installed observation](notes/phase-4-local-result.md) follows the [runtime qualification](notes/phase-4-launch-ceiling.md). A real local Qwen generation on the synthetic packet returned the expected verdict. Replay refused at the same single call and zero microdollars. The final observed scripts match 029ebe9c.
- 029ebe9c shares the capacity calculation, requires a genuine pending review before any watcher mutation, documents the supported Git subset and verifies the local hook directory. Preserve old invocation pins and check current guidance separately. Both plugins were generated at 0.2.22 then 0.2.23. The client remains on the released 0.2.14 workflow.

## Gate output (verbatim)

The commands, exits and verbatim summary lines are in the front matter. X is dvtm 0.2.14's bin/dvt-python, S its skills directory, T its review helper, N this milestone's notes and g a private output directory. The release diagnostic has its own exit convention.

The owner authorized a single supervised Codex driver at a time. A fresh arm, submit, entry, matching stop and completion were required for each turn. The completion checks observed 153, 75 usage rows respectively. Private traces, identifiers, journal, counters and complete raw logs are outside Git. The checks establish these turns only.

The first action run failed 44 cases before implementation. The initial compatibility runs found six inventory and guidance failures and one older-Python caller failure. Repair controls reproduced nine action, three watcher, two log and two parity failures in overlapping selections. The final focused repair selections ran 46 cases and exited 0. An initial sync fixture tried to fetch. HTTPS was blocked before transfer in the repair turn. Subsequent runs used local sources. No remote changes were made.

The final six pytest selections exited 0 with 928 tests successful and one skip. They ran on beast-3 from tree 217d3017664c7f07477ecd43143c8ed57846d7a9. The first commit attempt required component reread notes. Only that metadata and reach dispositions differ from the committed tree. The two suggested reuse matches concern ignored inventory and static table reads. Neither implements a committed release preflight or launch budget. Keep those responsibilities separate. Release status exit 1 indicates a release is due. No publication.

The initial reach reports and replays retain both iterations. The [final replay](evidence/phase-4-reach-final.json) and range used the committed tree with the original anchor. Five cumulative and eleven local obligations had zero missing. The paired gate exercised eight solo and twelve dual configurations, 182 paths and 48 executable pairs with zero skips. One opt-in panel test remains outside this selection.

## Independent review

[Round 1](notes/reviews/phase-4-r1/FINDINGS.md) requested changes. The [review ruling](notes/phase-4-review-ruling.md) records the reproductions and convergence. [Round 2](notes/reviews/phase-4-r2/FINDINGS.md) approved the repair packet. No opinion extends beyond the recorded files. The coordinator checked generation and digest consumers separately.

## Refactoring review

The common launch_capacity now checks remaining calls and the exact balance at both levels for reserve and resume. Keep invocation, grant and capture checks separate because each proves a different prerequisite. Keep ordinary pending starts separate from synchronous local dispatch. No further extraction needed.

## Boundary

The operator must provide protected state, an independent launcher, runtime, weights and private proof. Synthetic controls do not establish native event delivery. Local compute uses hardware and power. No provider billing or paid qualification was tested. Hooks and Git remain under ordinary owner control outside the supported action.

## Open questions

Phase 5 must connect coordinator, resume and hand-off to live decisions and count actual permission questions. Carry native client verification and cloud billing limitations to close.

## Refuted premises

A short local answer did not establish that the full packet fit the same output cap. A zero balance differs from an overrun. Git on this host resolves core.hooksPath. The plan already requires real qualification, so no plan repair follows.
