---
milestone: mvp-first-planning
station: "phase-5"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-5
date: 2026-12-14
gates:
  - command: "\"$P/bin/dvt-python\" \"$P/skills/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/ontology_admission.py\" --root . start --kind phase --target mvp-first-planning/phase-05"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-5/reach-start.json\""
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'status_asks_nothing or every_plan_needs_its_own_summary or nested_phase_status_branch_and_testlocks or progress_native_journey or progress_r1_delegated_history or verified_native_floor or progress_cross_project_and_plan_gate or mvp_first_amendment or mvp_first_increment or mvp_roadmap_listing or mvp_roadmap_replay_gap or plan_triage_roadmap or gate_premise'"
    exit: 0
    output: "67 passed in 102.71s (0:01:42)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k planning_growth"
    exit: 1
    output: "10 failed in 14.71s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual"
    exit: 1
    output: "10 failed in 13.26s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'planning_growth or estimate_actual'"
    exit: 1
    output: "1 failed in 14.27s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k planning_growth"
    exit: 0
    output: "11 passed in 13.47s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual"
    exit: 0
    output: "11 passed in 17.42s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k planning_growth"
    exit: 0
    output: "11 passed in 20.79s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual"
    exit: 0
    output: "12 passed in 40.20s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'status_asks_nothing or every_plan_needs_its_own_summary or nested_phase_status_branch_and_testlocks or progress_native_journey or progress_r1_delegated_history or verified_native_floor or progress_cross_project_and_plan_gate or mvp_first_amendment or mvp_first_increment or mvp_roadmap_listing or mvp_roadmap_replay_gap or plan_triage_roadmap or gate_premise'"
    exit: 0
    output: "67 passed in 161.23s (0:02:41)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "305 passed in 261.84s (0:04:21)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k '(planning_growth or estimate_actual) and r1_regression'"
    exit: 1
    output: "20 failed, 2 passed in 4.62s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k '(planning_growth or estimate_actual) and r1_regression'"
    exit: 1
    output: "22 failed, 2 passed in 58.87s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k planning_growth"
    exit: 0
    output: "21 passed in 57.27s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual"
    exit: 0
    output: "26 passed in 61.18s (0:01:01)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'status_asks_nothing or every_plan_needs_its_own_summary or nested_phase_status_branch_and_testlocks or progress_native_journey or progress_r1_delegated_history or verified_native_floor or progress_cross_project_and_plan_gate or mvp_first_amendment or mvp_first_increment or mvp_roadmap_listing or mvp_roadmap_replay_gap or plan_triage_roadmap or gate_premise'"
    exit: 0
    output: "67 passed in 163.04s (0:02:43)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "305 passed in 264.23s (0:04:24)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'reuse_fields_follow_commonmark_fence_rules or plan_approved_before_fenced_reuse_parsing_still_replays'"
    exit: 0
    output: "5 passed in 15.60s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k '(planning_growth or estimate_actual) and r2_regression'"
    exit: 1
    output: "4 failed in 60.34s (0:01:00)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k planning_growth"
    exit: 0
    output: "23 passed in 58.33s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual"
    exit: 0
    output: "28 passed in 63.26s (0:01:03)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'status_asks_nothing or every_plan_needs_its_own_summary or nested_phase_status_branch_and_testlocks or progress_native_journey or progress_r1_delegated_history or verified_native_floor or progress_cross_project_and_plan_gate or mvp_first_amendment or mvp_first_increment or mvp_roadmap_listing or mvp_roadmap_replay_gap or plan_triage_roadmap or gate_premise'"
    exit: 0
    output: "67 passed in 233.96s (0:03:53)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "305 passed in 341.73s (0:05:41)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 5e0fbe76 --strict"
    exit: 0
    output: "changed against 5e0fbe76 (5e0fbe7): 114 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=2dc8827e4a61ab8fa53929f253ea12719f096227f4f30bfce0c78f1e34556c40"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-5/reach-start.json\" --output \"$K/p5-end-obligations.json\" --summary"
    exit: 1
    output: "7f40dc33f92079cbb36d8acc615be6ea96884ff3b94e28d6e16ccc1b067cbc0c skills/phase/process-phase/scripts/phase_tool.py supply a disposition and replay scenario"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-5/reach-start.json\" --output \"$K/p5-end-reach.json\" --summary"
    exit: 0
    output: "enforced local: 15 obligations, 0 missing"
  - command: "plugins/dvtm/bin/dvt-python plugins/dvtm/skills/process-phase/scripts/phase_tool.py --format json status --planning --milestone mvp-first-planning --phase phase-5 --base \"$(git rev-parse 2db9c8d2)\" --candidate \"$(git rev-parse HEAD)\""
    exit: 0
  - command: "plugins/dvtp/bin/dvt-python plugins/dvtp/skills/process-phase/scripts/phase_tool.py --format json status --planning --milestone mvp-first-planning --phase phase-5 --base \"$(git rev-parse 2db9c8d2)\" --candidate \"$(git rev-parse HEAD)\""
    exit: 0
  - command: "plugins/dvtm/bin/dvt-python plugins/dvtm/skills/process-phase/scripts/phase_tool.py --format json status --planning --milestone mvp-first-planning --phase phase-5"
    exit: 0
  - command: "plugins/dvtp/bin/dvt-python plugins/dvtp/skills/process-phase/scripts/phase_tool.py --format json status --planning --milestone mvp-first-planning --phase phase-5"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-5-r1\" --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-5-r2\" --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-5-r1\" \"$N/reviews/phase-5-r2\""
    exit: 1
    output: "unreviewed: tests/test_tools.py (changed since .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2 read 14cbf475ab7c)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 5e0fbe76 --pending \"$K/phase-5.message\""
    exit: 0
    output: "check: 5 commit(s) checked after 5e0fbe76, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Numbered close record reaches main"
  reason: "The project runs the broad matrix at close. Local checks target the affected contracts."
evidence:
  - path: .planning/milestones/mvp-first-planning/001-plan.md
    sha256: 78a83f688cbd421c22d5f8ef4fec00049ccb2e074d6aa791128657a840bae046
  - path: .planning/milestones/mvp-first-planning/notes/mvp-first-planning-plan.md
    sha256: 26c77a290de79842bfb445c02e73c7d7f09f9251b2ed12d9b636c02429d30b89
  - path: .planning/milestones/mvp-first-planning/005-phase-4.md
    sha256: df8d6a81319c9e577830263eebb1624e26f7367d08b10ad2a50780b9d8ae0b5a
  - path: .planning/milestones/mvp-first-planning/notes/phase-5-spec.md
    sha256: fabed437d3409c7893150e88a79fcbe67a91cea4953b9a849f9f2d3508021239
  - path: .planning/milestones/mvp-first-planning/notes/phase-5-gate.md
    sha256: ff043e4b16ffeaf2d6bd85fca6ec5e81b7c6a4c845b0d3ba63f3c995fdf7fedc
  - path: .planning/milestones/mvp-first-planning/notes/phase-5-answers.json
    sha256: cb274a155440940b3d3ecde54c1b35293f5085d595c54caad6645c215a27d41e
  - path: .planning/milestones/mvp-first-planning/notes/phase-5-corpus/README.md
    sha256: afcf4c1677ee5342e0fdb16aecd3e111b53a0185b90575d75b3855a91edb2488
  - path: .planning/milestones/mvp-first-planning/notes/phase-5/readiness-initial.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/mvp-first-planning/notes/phase-5/reach-start.json
    sha256: 5081e3b4f3d019b619ba5eba352d52b9fbb6beb9d7188e34828400d1a004cfef
  - path: .planning/milestones/mvp-first-planning/notes/phase-5/reach-final.json
    sha256: 05a54ab82381ed2e624117ccc9cccd739fefe24091b7c48ddeac0f4cd4572da7
  - path: .planning/milestones/mvp-first-planning/notes/phase-5/usage.md
    sha256: 01b6854ddde58f3b949c7a49d0a7e08ad950a522ddbde87a7ddf6edc62c82231
  - path: .planning/milestones/mvp-first-planning/notes/phase-5/findings.md
    sha256: 5171cb0cbdd6688121183e44b2978c7eceb5588fc89d325afa23dd7f5fe7a03d
  - path: .planning/milestones/mvp-first-planning/notes/phase-5/verification.md
    sha256: 10fa0b2b02c0edaaa1a6dcf2a52b697465ada20a1f5300465ee83209ac0de71e
  - path: .planning/milestones/mvp-first-planning/notes/phase-5/review-status.txt
    sha256: a8f7414224f94001b5034cab99f0064738249fa9dc8946c4242f9aa29ffa8840
  - path: .planning/milestones/mvp-first-planning/notes/phase-5/repair-red.patch
    sha256: 85d8e2f75080788a1840bf377ef68f68b366981a043bf699b41e0dc5c47510d4
  - path: .planning/milestones/mvp-first-planning/notes/phase-5/final-red.patch
    sha256: 3c27809b8c86a21b9534f3626dec5a5f4aa9348e699a576721fd438fb92ccde5
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: 0b172abfe22a20fb23465124b1b942ddf49266fb1135e8be05873a736a4ae5c4
  - path: skills/phase/process-phase/scripts/milestone_state.py
    sha256: 21bd5a85f3979c0721edf0137f18e42be2c177eaf6aee66facd45a30fe572971
  - path: skills/phase/process-phase/references/plan.md
    sha256: 0c1272ae7f0e78fb15adc9cb4445f7c28dd4200836339cb3037baf61835a7e36
  - path: skills/phase/process-phase/references/implement.md
    sha256: 0d702620bb397bbfd6d478203f843373ff4eda0ea303ba36722c6b8bbe31cf66
  - path: skills/phase/process-phase/templates/PLAN.md
    sha256: fdb6ee347f3b69bd42d8059a865c1e84a16281b633d7d664391944567b371fd7
  - path: skills/phase/process-phase/templates/SUMMARY.md
    sha256: 3009b2309f5b7429afae5ed646f2ccc08efa1db626ec23752cb996a0eef84f8e
  - path: skills/milestone/process-phase/references/spec-note-contract.md
    sha256: f8f1746dd3d7d493231209659b93cd28bd280484df0c73bfeaa16b961ab26206
  - path: skills/milestone/process-phase/references/review-convergence.md
    sha256: bee2e76ba2b79b276e526588d92c237b5db07cdb0b1c33f42c84df221cf11dcb
  - path: skills/milestone/process-phase/references/review-and-record.md
    sha256: 4cb142d1d13f2bf7861cc5ee61324a5e07cb3a2f970396c88a909abc95e9ecbe
  - path: docs/phase.html
    sha256: 7656749a2abb46d766b8bc441cf6a41ae2c1338f3cb0a521a0aa5c139edb3164
  - path: docs/milestone.html
    sha256: 5ac3bc862e356b9b2d1daa6cc111dd3f324ed2c13a0914286255d8da562dc6e2
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r1/review.md
    sha256: aff9b7e12713bcd6d80e8a635ae0b6aa5b4330898a27d27c7a8ff4cc26f178e7
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r1/BRIEF.md
    sha256: 354da5dc277a8aa70b600a6e704622b23c4e9b015a9d643dd483557cc17fa4c0
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r1/brief.json
    sha256: 83217c2fc01dfa9f69d17fd7174fdc676666c9ea7abc301f601ca294a9d9ff07
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r1/run.json
    sha256: d083b989c8715877b0a49546c011ab3a6e3d1669d82d9d69b96b80c166d6f694
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r1/diff.patch
    sha256: 2414f633d3a7ac29c5f5b1a27e568b11d48ec4659a6e7cefccbaa56fad1cc461
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r1/FINDINGS.md
    sha256: d7daf0b569b9dc202d252ff75b59dab21dea9c06bbf56989cb635332b5d9dd82
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2/review.md
    sha256: 3ef6758e20308c30324a1ba6fe5b25fd647d12f0a1ff8528b95345ff68dcfc19
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2/BRIEF.md
    sha256: 2784d4ee92b9b2b97471a92b890e65501963573d28192a2f36ae9af6b8052e22
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2/brief.json
    sha256: dbc19a357f52819641dd07ec0adc6768e1c6be01e16d325190154b3f817371d1
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2/run.json
    sha256: 80ddbc2fb0d1d2fa10d241a77efe33bb2c15d549bc3da188e502d0633ee79482
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2/diff.patch
    sha256: 208a5acb95654644df85679ad0adfadfc8d31084fe2fb8af1973d6be02637cc6
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2/FINDINGS.md
    sha256: 2921f5ce9e7652a5cab882b12bcfbb65553330d9e9e4d8da81116c87e122ba2e
  - path: devtools/PLUGIN_VERSION
    sha256: d8f3e6b0f7817c4ad634608dc673833c04c255c7ad2ef87ece9a443579553d25
  - path: devtools/plugin_parity.py
    sha256: f85f946d38c520be40a34ea1db2d611508b6f4a6b8e5fb0696b0c31af914ad85
  - path: devtools/ci_local.sh
    sha256: b24d808d5d10c41aeb243500afde752dd39b7ac9a93123dbce281cfc11050e06
  - path: devtools/release_plugins.py
    sha256: a05133ad2ef4153e99cff58a1f28a6e92631424a9bb30f2a796ed830270aa126
  - path: devtools/plugin_inventory.json
    sha256: 20a1ba206b01df496c7a1cf157b9b8e524f7b7e46e6d585d90c02e90e8955bbd
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 38455dbd4619813b1374da322da582aa3b0ad1e6aed82125b6f4675cde565158
  - path: tests/test_plugin_parity.py
    sha256: 95067ca7b85439be841612b25e898fb00a3c7c5349751c566534508a806979af
  - path: tests/test_plugins.py
    sha256: a329ed8b715067edba4e788f886a9825d6356ed4bcd4adb19e6ee510d0e5edb8
  - path: tests/test_tools.py
    sha256: 8287673c53f009461e8a5f00513a84eae35b39fe6e97427010fc80cdae29018e
  - path: .devtools/reach-evidence.json
    sha256: 282e7c6cec0f620f7b98e3cec822c37c3d36007a8c52e937bd49bdf83f76c33f
  - path: .devtools/components/COMPONENTS.md
    sha256: 20922b4d45c571c973b2cc0242747ab80ca299c857c744fc92f40ae153f52e0c
---

# Claim

C7 and C8. Both plugins report planning growth and added lines for milestone and roadmap inputs. Numeric signals remain advisory. The original approval evidence and explicit scope declarations control what the report can say. Both products are at 0.2.19 locally.

## What shipped

The [spec](notes/phase-5-spec.md) and [delegated ruling](notes/phase-5-gate.md) at 2db9c8d2 preceded the red controls at 9b33f29b. The [first result](notes/phase-5/findings.md) demonstrated the strict growth boundary. The status reader, approval replay, templates, guidance, pages and installed paired checks followed in 9eff7a97. See [the observations](notes/phase-5/verification.md).

Gemini 4 Neon requested changes in both independent rounds. The [first ledger](notes/reviews/phase-5-r1/FINDINGS.md) rejected two unreproduced premises and records three repairs in 414cc110. Both [second-round findings](notes/reviews/phase-5-r2/FINDINGS.md) arose from the earlier heading repair. Stop at that ratio and at the authorized two rounds. Both were reproduced and fixed in e80dbef8. The final controls cover titles, section markers, closing hash marks and the retained byte counts.

## Gate output (verbatim)

The entries give the commands and verbatim output excerpts. P is the released dvtm 0.2.14 root. N is this milestone’s notes directory. K denotes private scratch storage. The checks retain the default project exclusions. Test workers run in disposable checkouts on beast-3 with Python 3.11 and the pinned GND tool. Client names in tests are harness arguments.

    $ "$P/bin/dvt-python" "$P/skills/workflow-routing/scripts/setup.py" resolve --project . --harness codex --requested milestone
    milestone
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/components/scripts/ontology_admission.py" --root . start --kind phase --target mvp-first-planning/phase-05
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/install.py" --phase-readiness --root . --target origin/main
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" begin --target origin/main --state "$N/phase-5/reach-start.json"
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'status_asks_nothing or every_plan_needs_its_own_summary or nested_phase_status_branch_and_testlocks or progress_native_journey or progress_r1_delegated_history or verified_native_floor or progress_cross_project_and_plan_gate or mvp_first_amendment or mvp_first_increment or mvp_roadmap_listing or mvp_roadmap_replay_gap or plan_triage_roadmap or gate_premise'
    bringing up nodes...
    bringing up nodes...

    ...................................................................      [100%]
    67 passed in 102.71s (0:01:42)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k planning_growth
    10 failed in 14.71s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual
    10 failed in 13.26s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'planning_growth or estimate_actual'
    1 failed in 14.27s
    exit 1
    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k planning_growth
    bringing up nodes...
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 13.47s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual
    bringing up nodes...
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 17.42s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k planning_growth
    bringing up nodes...
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 20.79s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual
    bringing up nodes...
    bringing up nodes...

    ............                                                             [100%]
    12 passed in 40.20s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'status_asks_nothing or every_plan_needs_its_own_summary or nested_phase_status_branch_and_testlocks or progress_native_journey or progress_r1_delegated_history or verified_native_floor or progress_cross_project_and_plan_gate or mvp_first_amendment or mvp_first_increment or mvp_roadmap_listing or mvp_roadmap_replay_gap or plan_triage_roadmap or gate_premise'
    bringing up nodes...
    bringing up nodes...

    ...................................................................      [100%]
    67 passed in 161.23s (0:02:41)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 70%]
    ........................................................................ [ 94%]
    .................                                                        [100%]
    305 passed in 261.84s (0:04:21)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k '(planning_growth or estimate_actual) and r1_regression'
    20 failed, 2 passed in 4.62s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k '(planning_growth or estimate_actual) and r1_regression'
    22 failed, 2 passed in 58.87s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k planning_growth
    bringing up nodes...
    bringing up nodes...

    .....................                                                    [100%]
    21 passed in 57.27s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual
    bringing up nodes...
    bringing up nodes...

    ..........................                                               [100%]
    26 passed in 61.18s (0:01:01)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'status_asks_nothing or every_plan_needs_its_own_summary or nested_phase_status_branch_and_testlocks or progress_native_journey or progress_r1_delegated_history or verified_native_floor or progress_cross_project_and_plan_gate or mvp_first_amendment or mvp_first_increment or mvp_roadmap_listing or mvp_roadmap_replay_gap or plan_triage_roadmap or gate_premise'
    bringing up nodes...
    bringing up nodes...

    ...................................................................      [100%]
    67 passed in 163.04s (0:02:43)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 70%]
    ........................................................................ [ 94%]
    .................                                                        [100%]
    305 passed in 264.23s (0:04:24)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'reuse_fields_follow_commonmark_fence_rules or plan_approved_before_fenced_reuse_parsing_still_replays'
    bringing up nodes...
    bringing up nodes...

    .....                                                                    [100%]
    5 passed in 15.60s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k '(planning_growth or estimate_actual) and r2_regression'
    4 failed in 60.34s (0:01:00)
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k planning_growth
    bringing up nodes...
    bringing up nodes...

    .......................                                                  [100%]
    23 passed in 58.33s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual
    bringing up nodes...
    bringing up nodes...

    ............................                                             [100%]
    28 passed in 63.26s (0:01:03)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'status_asks_nothing or every_plan_needs_its_own_summary or nested_phase_status_branch_and_testlocks or progress_native_journey or progress_r1_delegated_history or verified_native_floor or progress_cross_project_and_plan_gate or mvp_first_amendment or mvp_first_increment or mvp_roadmap_listing or mvp_roadmap_replay_gap or plan_triage_roadmap or gate_premise'
    bringing up nodes...
    bringing up nodes...

    ...................................................................      [100%]
    67 passed in 233.96s (0:03:53)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 70%]
    ........................................................................ [ 94%]
    .................                                                        [100%]
    305 passed in 341.73s (0:05:41)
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

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 5e0fbe76 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: devtools/plugin_parity.py:Probes.planning_probe matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_scope (advisory, planning, scope). Record reuse/adapt/reject.
    capability: devtools/plugin_parity.py:Probes.roadmap_approval matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_plans (approval, claim, task, test). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.inventory matches components.index / skills/components/scripts/components_index.py:resolve_base (base, merge, order). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:retained_blobs matches plugins.build / devtools/build_plugins.py:git_packages (blob, checkout, git, read, without). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:retained_drafts matches phase.state / skills/phase/process-phase/scripts/milestone_state.py:Milestone.legacy (first, including, replay). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:unfenced_lines matches components.index / skills/components/scripts/components_index.py:base_snapshot (entry, line, none). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:phase_sections matches migrate.from_gsd / devtools/from_gsd.py:parked (heading, phase, section). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:growth_item matches routing.setup / skills/workflow-routing/scripts/setup.py:remember_inputs (byte, first, keep). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:plan_reuse_fields matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_plan_reuse (133, check, component, declaration, evidence, fenced, legacy, line, plan, pr, reuse, searched). Record reuse/adapt/reject.
    changed against 5e0fbe76 (5e0fbe7): 114 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=2dc8827e4a61ab8fa53929f253ea12719f096227f4f30bfce0c78f1e34556c40
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-5/reach-start.json" --output "$K/p5-end-obligations.json" --summary
    7f40dc33f92079cbb36d8acc615be6ea96884ff3b94e28d6e16ccc1b067cbc0c skills/phase/process-phase/scripts/phase_tool.py supply a disposition and replay scenario
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-5/reach-start.json" --output "$K/p5-end-reach.json" --summary
    enforced cumulative: 65 obligations, 0 missing
    enforced local: 15 obligations, 0 missing
    exit 0

    $ plugins/dvtm/bin/dvt-python plugins/dvtm/skills/process-phase/scripts/phase_tool.py --format json status --planning --milestone mvp-first-planning --phase phase-5 --base "$(git rev-parse 2db9c8d2)" --candidate "$(git rev-parse HEAD)"
    exit 0

    $ plugins/dvtp/bin/dvt-python plugins/dvtp/skills/process-phase/scripts/phase_tool.py --format json status --planning --milestone mvp-first-planning --phase phase-5 --base "$(git rev-parse 2db9c8d2)" --candidate "$(git rev-parse HEAD)"
    exit 0

    $ plugins/dvtm/bin/dvt-python plugins/dvtm/skills/process-phase/scripts/phase_tool.py --format json status --planning --milestone mvp-first-planning --phase phase-5
    exit 0

    $ plugins/dvtp/bin/dvt-python plugins/dvtp/skills/process-phase/scripts/phase_tool.py --format json status --planning --milestone mvp-first-planning --phase phase-5
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    component search exited 0
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/phase-5-r1" --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/phase-5-r2" --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" status "$N/reviews/phase-5-r1" "$N/reviews/phase-5-r2"
    unreviewed: tests/test_tools.py (changed since .planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2 read 14cbf475ab7c)
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/coders/scripts/coders_tool.py" check --base 5e0fbe76 --pending "$K/phase-5.message"
    check: 5 commit(s) checked after 5e0fbe76, 0 refused
    exit 0

## Usage, size and reachability

[Five supervised turns](notes/phase-5/usage.md) covered 228 usage observations. All entry and completion checks exited 0 without missing counts or trace issues. The helper sessions were archived after completion.

From 5e0fbe76 to e80dbef8 Git counted 534 added reader lines against 540, 47 parity and pin lines against 80, 551 tests against 400, 43 fixtures against 65 and 336 guidance against 175. The repeated workflow examples and literal parsing rules brought guidance close to twice the upper estimate. Keep the close assessment in the existing record and reuse the measured cases. Generated copies added 3,152 lines, with no separate numerical estimate. Exclude project evidence and the component pages. [The comparison](notes/phase-5/verification.md) explains the different public source total.

The final reach gate used the original phase anchor and origin/main at f1b498de. On tree aef8b48548b41b59c68f576c7b7abba7fe122041 all 65 cumulative and 15 local build-root obligations had dispositions and executable replays. The [report](notes/phase-5/reach-final.json) covers the build root. The installed tests exercise the changed workflow decisions.
## Boundary

The measurement uses first-parent history and the documented Markdown and declaration formats. Only retained inputs can establish a baseline. Authority does not follow from an empty ID list or an absent warning. Use the declared Git endpoints and check the listed paths before deciding whether a category measures the intended work. Earlier prose estimates were never converted into structured inputs. The reviewer saw static packets with omissions. The [status](notes/phase-5/review-status.txt) includes later changes outside the reviewed bytes. No third opinion, broad CI or publication.

## Open questions

005 Q3 remains with the independent close checks. D4 requires assessing false positives and comparing the new categories with this milestone's original estimates. No phase 5 category exceeded twice its approved positive upper bound.

## Refuted premises

The first version treated a verification heading as the end of its phase. Quoted examples could change measurements. A deferred item could become active without appearing in the comparison. An overly broad dated decision accepted a rejected estimate. Conversely a numbered title could hide a genuine §10. The proposed lost merge delta did not reproduce on the installed Git and Refusal is a ValueError.

## Refactoring review

Refactors EXECUTED. Extract approval_history from Milestone.state while retaining the checkpoint check for current state. Share unfenced_lines between the planning reader and reuse logic. Preserve the original historical reuse path. Both the earlier approval cases and the CommonMark fence controls exited 0. The installed status, approval and parity checks cover the separation of history from live operations.
