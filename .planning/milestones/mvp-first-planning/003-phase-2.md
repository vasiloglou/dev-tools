---
milestone: mvp-first-planning
station: "phase-2"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-14
gates:
  - command: "\"$P/bin/dvt-python\" \"$P/skills/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/ontology_admission.py\" --root . start --kind phase --target mvp-first-planning/phase-02"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-2/reach-start.json\""
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_roadmap"
    exit: 1
    output: "20 failed in 15.42s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k mvp_roadmap"
    exit: 1
    output: "1 failed in 1.61s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_roadmap_listing or mvp_roadmap_coverage_unclaimed'"
    exit: 1
    output: "2 failed, 2 passed in 13.83s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_roadmap"
    exit: 0
    output: "20 passed in 36.14s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 1
    output: "1 failed, 301 passed in 425.62s (0:07:05)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_roadmap_freeze_traceability or mvp_roadmap_version_scalar'"
    exit: 1
    output: "6 failed in 13.42s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_roadmap_traceability_cells or mvp_roadmap_freeze_traceability'"
    exit: 1
    output: "6 failed in 93.36s (0:01:33)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_roadmap"
    exit: 0
    output: "30 passed in 155.86s (0:02:35)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'solo_wave_refuses_early_dispatch_and_fast_forwards_exact_candidate or wave_adopt_recovers_phase_13_5_without_wave_audits or approved_phase_gap_wave_after_verification or direct_plan_gate_publishes_receipt_and_refuses_missing_contract or every_listed_test_is_turned_green_by_some_plan or progress_roadmap_restart_and_complete or progress_cross_project_and_plan_gate or a_plans_frontmatter_lists_the_tests_its_tasks_turn_green or approved_phase_can_register_added_plan_and_finish or unadmitted_plan_can_be_amended_and_reapproved or mvp_first_increment or mvp_first_milestone and not (declaration or path or selection)'"
    exit: 0
    output: "30 passed in 253.03s (0:04:13)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "302 passed in 290.56s (0:04:50)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 1b5b7569 --strict"
    exit: 0
    output: "changed against 1b5b7569 (1b5b756): 118 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=3a8fdc8ea33bc95a7a7a4c76aacd0f8ee5cb7c8dcc3a300e7c32c53c5a2a3a3f"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-2/reach-start.json\" --output \"$K/p2-end-obligations.json\" --summary"
    exit: 1
    output: "1ae8894ecbe17c5b1e41b65b8d45739b97d4292d3180c5e7a285b60917f2174e skills/phase/process-phase/scripts/phase_tool.py supply a disposition and replay scenario"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-2/reach-start.json\" --output \"$K/p2-end-reach.json\" --summary"
    exit: 0
    output: "enforced local: 17 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.16 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-2-r1\" --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-2-r2\" --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-2-r1\" \"$N/reviews/phase-2-r2\""
    exit: 1
    output: "unreviewed: tests/test_tools.py (changed since .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r2 read c1347900e561)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 1b5b7569 --pending \"$K/phase-2.message\""
    exit: 0
    output: "check: 5 commit(s) checked after 1b5b7569, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Numbered close record reaches main"
  reason: "The project runs the broad matrix at close. Local checks target the affected contracts."
evidence:
  - path: .planning/milestones/mvp-first-planning/001-plan.md
    sha256: 78a83f688cbd421c22d5f8ef4fec00049ccb2e074d6aa791128657a840bae046
  - path: .planning/milestones/mvp-first-planning/notes/mvp-first-planning-plan.md
    sha256: 26c77a290de79842bfb445c02e73c7d7f09f9251b2ed12d9b636c02429d30b89
  - path: .planning/milestones/mvp-first-planning/002-phase-1.md
    sha256: 0a718b5277c5c8cfb97ad9655f64aa504bd93ea8df511dd048c83e348585170f
  - path: .planning/milestones/mvp-first-planning/notes/phase-2-spec.md
    sha256: 4206fcf1f4b55acf9c22df2575386eb53283784dc87619980be426566346d6c9
  - path: .planning/milestones/mvp-first-planning/notes/phase-2-gate.md
    sha256: 3cfadd33413c3f1a2cedd0b670542c9919fefd5149b66fffe1141fadb209178f
  - path: .planning/milestones/mvp-first-planning/notes/phase-2-answers.json
    sha256: dd9fcf0f8246130733c10c345cf28838a592b3b53bc15fa966af39e20032e4c0
  - path: .planning/milestones/mvp-first-planning/notes/phase-2-corpus/README.md
    sha256: 8a85471683d4c05f305622b80c794df84aa354536fcc0c67cff9b5f52c6c22f1
  - path: .planning/milestones/mvp-first-planning/notes/phase-2/readiness-initial.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/mvp-first-planning/notes/phase-2/reach-start.json
    sha256: c541724c9855ba5bf2d900b0ef8cf328d3e56a9ccf037f61db40c9d4a36fb53d
  - path: .planning/milestones/mvp-first-planning/notes/phase-2/reach-final.json
    sha256: 686c99d4cf26c1983389497b6afaccf6ffcd526207eb42c7649856a8331ad8e3
  - path: .planning/milestones/mvp-first-planning/notes/phase-2/usage.md
    sha256: 2d75776536b850b88ac3004056929798fb624b8dc6633e6e79e5f636b2fb521e
  - path: .planning/milestones/mvp-first-planning/notes/phase-2/findings.md
    sha256: ce97269c5ffd3869315b757ccd32b5c0152dcdb52baeae24054ee515924c3e55
  - path: .planning/milestones/mvp-first-planning/notes/phase-2/verification.md
    sha256: 1ae9c5c439be9e739e5f2f014ac7cd7d2e3489b2c5195cdc95449bd286fc37d0
  - path: .planning/milestones/mvp-first-planning/notes/phase-2/review-status.txt
    sha256: 74ad4db9e1c6dfc84d67fbbcb8295e83b8b47229b0dd2cb7d827762999a59d46
  - path: .planning/milestones/mvp-first-planning/notes/phase-1-corpus/sample/a.txt
    sha256: b6a98d9ce9a2d9149288fa3df42d377c3e42737afdcdaf714e33c0a100b51060
  - path: .planning/milestones/mvp-first-planning/notes/phase-1-corpus/sample/b.csv
    sha256: f2a6a82f19be255479af8e08bf0837531af8a3dae5487c4f845c3a17615ca59f
  - path: .planning/milestones/mvp-first-planning/notes/phase-2/repair-red.patch
    sha256: 5af7b74aa04b137ea18f7edbfb690f271dd820e9b7609b432d531a49105ed0ff
  - path: .planning/milestones/mvp-first-planning/notes/phase-2/r2-context.md
    sha256: 4ece6e029f75125cb3f275d0734cc31b319ff53234ebb252d88499807bc6015b
  - path: .planning/milestones/mvp-first-planning/notes/phase-2/final-red.patch
    sha256: 4a42f8a1fff47e17864f1e4b1e5bca60996828953104dbd12ee951b9c92d1e50
  - path: .planning/milestones/mvp-first-planning/notes/phase-2/reproduction.md
    sha256: a7c3f5c8f5e9f43baf2b4db15da4ba528805548a1848ca7322789679cdf94716
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: 6614c24bc3a8c7c96d5eb2770ad9d660d1110b8a89b7c00656894f4c4e735ff3
  - path: skills/phase/process-phase/scripts/milestone_tests.py
    sha256: 907da042e3dff9e8041823dc0476354cf2184aa19a9c46c04184b4ada73942ee
  - path: skills/phase/process-phase/SKILL.md
    sha256: 79ef89d518fbf057ac97539768b6f24636f92ec8dba28f06257222ec8c4b60b1
  - path: skills/phase/phase-tests/SKILL.md
    sha256: 3bad2aa7628bc2f0204b4836abc55f3df176e77109096b12906e51bb898c0f1c
  - path: skills/process-phase.md
    sha256: 5ec1fa87f2b2e28ec16c28a7276399d38e4937efb27cdf1c0b9252914bf679e7
  - path: skills/phase/process-phase/references/plan.md
    sha256: 6f825835c344ce54b23e86b02c7e8f8f29b5bf0b7a0602b4e2f5100ccdebe24c
  - path: skills/phase/process-phase/references/implement.md
    sha256: 85b893bf3c6f2c0fbf4d0821985e98ab19e1efbacfe02a0588fe9567c5a8a1dd
  - path: skills/phase/process-phase/templates/CONTEXT.md
    sha256: 4b48fe9cf9811dc944707fba13cfd245509a2ef6407a374b2c2ff1bf061e1169
  - path: skills/phase/process-phase/templates/PLAN.md
    sha256: 7cf3105e92bcef20001d58eafe29a79a9a5347d84c96348095450eb87dd0ded5
  - path: skills/phase/process-phase/templates/TESTS.md
    sha256: b1a6e0a7470955117e677fa75b6f05fc7e6589d7b4e85a577b1132ee29e724b2
  - path: tests/test_phase_rehearsal.py
    sha256: 73bb5467db00cd97166da7bf7641839c67b17f6d9727e56e5c64364683e3d8ef
  - path: docs/phase.html
    sha256: 32aefbee20237e862139da2eaf6b64b0ef1786f1f01113fd8c3faf1a69a5c3f2
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r1/review.md
    sha256: 8a8cdeba9e94f6e07aaab23fe036b18b68b0d54cd4bff7244c63b3176ff42e58
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r1/BRIEF.md
    sha256: c73cd2a2fc70a4f3a3d8f1755470425a6721705a46e4554945060c62dbda8cc9
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r1/brief.json
    sha256: bd0d21c95fcfda2241c813bb13acca0c2e554f68f910284dea78c162fdfccca0
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r1/run.json
    sha256: 037ef83819b6ccece530faf258a8811c85b4af936be0c2298aa89fbc0933d7e5
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r1/diff.patch
    sha256: fd1dd95727ae6ca55d3f2436116ec390b0f076ef7051b10157e252c13a33beb8
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: a78619df06b2d62183612848b1ff4addb82360f0c512fba3676e6c658c8a59da
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r2/review.md
    sha256: 35da40fdfe843cfe20fab3d98e4fb2729af70cb81d99a6c36d3290e84da7e06b
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r2/BRIEF.md
    sha256: 172120e6cc42e91640103e0618e5dd5cf1b4c1fd97fa5f5fc4ec5ee8c644692c
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r2/brief.json
    sha256: 0d723da7085a58ce173d03cfc335899000a040d5ca33a0cdba3a654ab192b143
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r2/run.json
    sha256: acdd425cc9433013de136d7e09e847e6c9e89a2456ef053fa8d97943fe1058e5
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r2/diff.patch
    sha256: 82e81955577f99d47d2463803b0cd39011b5387d445e6761198a07ffb3fb8730
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: 149c3d02c1f7f83fd4d708396316a20139302fceb97fcdd32ab146bf5df30a0f
  - path: devtools/PLUGIN_VERSION
    sha256: 40c43ab8e7ce30cc40918279add8264f655245245092136cf31362f990100836
  - path: devtools/plugin_parity.py
    sha256: 06f9fa102036f6aafc8d0293b8bd2579d1b63d4e9cdd550bef677862dc0c44bd
  - path: devtools/ci_local.sh
    sha256: b199abadc75ed9551df43c85f8e3c18467980fd409775b6632f8f56991aeeea0
  - path: devtools/release_plugins.py
    sha256: 8e2d7644c782660a6fe044e4ecf86ed5851554a539bf6ba8135d1037a0a9053d
  - path: devtools/plugin_inventory.json
    sha256: 20a1ba206b01df496c7a1cf157b9b8e524f7b7e46e6d585d90c02e90e8955bbd
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 4e54650bc8afa86b638cbedf1ccf8e605563380307c863eb3bc29c1b30d9e3dd
  - path: tests/test_plugin_parity.py
    sha256: 1c022c8014fad41e23109fcebd864aeb1de977041db85bc11cc369bd451606c2
  - path: tests/test_plugins.py
    sha256: a2d79d34c212aa1a4a4b6da7aa742234d9dbe50b5e6cc26fcbc200f254f2d242
  - path: tests/test_tools.py
    sha256: ec22d21b89ef022f0de903902ee88036998807daffd0abc2d9ae5b636814d7c7
  - path: .devtools/reach-evidence.json
    sha256: 5fb4cd30a136c2f6a3b4a968cfabb52967361061a3e799cd2f76c5fa54b6fd60
  - path: .devtools/components/COMPONENTS.md
    sha256: a6edfabe7a906d66b3093666f7a2a8eaf4978ec77039de86c4699fecbdff5c5b
---

# Claim

C3 and O5. Both installed roadmaps refuse uncovered tests and wait for the locked prototype to succeed on the committed candidate before admitting filtering. The scan of the original two files still works after the filter is added.

## What shipped

Base 1b5b7569. The [spec](notes/phase-2-spec.md) and [delegated gate](notes/phase-2-gate.md) preceded the failing controls at 4330e4bd. The first focused run after the minimal change showed a real distinction in each installation. The partial scanner exited 0, the example exited 1 and the filter stayed blocked. The complete scanner printed a.txt and b.csv, its example exited 0 and filtering printed a.txt alone. The uncovered approval still failed its regression then and was fixed before 816fb60b.

The [verification map](notes/phase-2/verification.md) covers the prototype, lock, claim, history, retry, adoption and gap paths. Refuse a missing actual pytest call even if pytest exits 0. Reuse valid proof without rerunning candidate code. An owner decision alone does not supply execution permission. Existing pre-upgrade roadmaps retain their contract. The shared and regenerated changes ship together locally at 0.2.16.

Gemini 4 Neon requested changes on 816fb60b and ddf04934. One reviewer is one reviewer. The [first ledger](notes/reviews/phase-2-r1/FINDINGS.md) records the dropped contract and scalar problems fixed in ddf04934. The [second ledger](notes/reviews/phase-2-r2/FINDINGS.md) isolates the parameterized case fixed in 41d00c7c. One of one findings followed the previous repair. Stop at two rounds. Status exited 1 for the changed bytes after review. No outstanding ledger errors. The final repair has executable regression evidence and no independent opinion.

## Gate output (verbatim)

The entries give the commands and verbatim output excerpts. P is the released dvtm 0.2.14 root. N is this milestone’s notes directory. K denotes private scratch storage. The checks retain the default project exclusions. Test workers run in disposable checkouts on beast-3 with Python 3.11 and the pinned GND tool. Client names in tests are harness arguments.

    $ "$P/bin/dvt-python" "$P/skills/workflow-routing/scripts/setup.py" resolve --project . --harness codex --requested milestone
    milestone
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/components/scripts/ontology_admission.py" --root . start --kind phase --target mvp-first-planning/phase-02
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/install.py" --phase-readiness --root . --target origin/main
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" begin --target origin/main --state "$N/phase-2/reach-start.json"
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_roadmap
    20 failed in 15.42s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k mvp_roadmap
    1 failed in 1.61s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_roadmap_listing or mvp_roadmap_coverage_unclaimed'
    2 failed, 2 passed in 13.83s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_roadmap
    bringing up nodes...
    bringing up nodes...

    ....................                                                     [100%]
    20 passed in 36.14s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    1 failed, 301 passed in 425.62s (0:07:05)
    exit 1
    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_roadmap_freeze_traceability or mvp_roadmap_version_scalar'
    6 failed in 13.42s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_roadmap_traceability_cells or mvp_roadmap_freeze_traceability'
    6 failed in 93.36s (0:01:33)
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_roadmap
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 155.86s (0:02:35)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'solo_wave_refuses_early_dispatch_and_fast_forwards_exact_candidate or wave_adopt_recovers_phase_13_5_without_wave_audits or approved_phase_gap_wave_after_verification or direct_plan_gate_publishes_receipt_and_refuses_missing_contract or every_listed_test_is_turned_green_by_some_plan or progress_roadmap_restart_and_complete or progress_cross_project_and_plan_gate or a_plans_frontmatter_lists_the_tests_its_tasks_turn_green or approved_phase_can_register_added_plan_and_finish or unadmitted_plan_can_be_amended_and_reapproved or mvp_first_increment or mvp_first_milestone and not (declaration or path or selection)'
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 253.03s (0:04:13)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 95%]
    ..............                                                           [100%]
    302 passed in 290.56s (0:04:50)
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

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 1b5b7569 --strict
    changed against 1b5b7569 (1b5b756): 118 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=3a8fdc8ea33bc95a7a7a4c76aacd0f8ee5cb7c8dcc3a300e7c32c53c5a2a3a3f
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-2/reach-start.json" --output "$K/p2-end-obligations.json" --summary
    1ae8894ecbe17c5b1e41b65b8d45739b97d4292d3180c5e7a285b60917f2174e skills/phase/process-phase/scripts/phase_tool.py supply a disposition and replay scenario
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-2/reach-start.json" --output "$K/p2-end-reach.json" --summary
    enforced cumulative: 27 obligations, 0 missing
    enforced local: 17 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    component search exited 0
    exit 0

    $ uv run --no-project --python 3.11 python devtools/release_plugins.py status
    WARN `--no-project` was provided, but no project was found
    version in the tree: 0.2.16
    released: 0.2.14 (plugins-v0.2.14)
    74 plugin file(s) changed since plugins-v0.2.14
    0.2.16 is ready: after the merge, run `release_plugins.py tag` on main
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/phase-2-r1" --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/phase-2-r2" --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" status "$N/reviews/phase-2-r1" "$N/reviews/phase-2-r2"
    unreviewed: tests/test_tools.py (changed since .planning/milestones/mvp-first-planning/notes/reviews/phase-2-r2 read c1347900e561)
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/coders/scripts/coders_tool.py" check --base 1b5b7569 --pending "$K/phase-2.message"
    check: 5 commit(s) checked after 1b5b7569, 0 refused
    exit 0

## Usage, size and reachability

The [measured turns](notes/phase-2/usage.md) record four entry and completion checks with 318 observations and no missing rows or trace issues. The controller held one supervised driver at a time. All private identifiers stay outside Git.

Git added 290 lines to phase_tool.py, 24 to milestone_tests.py and 54 to the parity, pin and version files. Against the spec upper estimates of 310, 45 and 55 respectively, each stayed inside the total allowance. Git added 517 test lines against 330, 45 fixture lines against 45, 97 guidance lines against 95 and 1,592 generated lines counted separately. The two repairs needed extra refusal controls. The figures exclude milestone records and generated index entries.

The comparison base is f1b498de with a phase start at 1b5b7569. The original product tree at 41d00c7c needed 44 build-root dispositions. The staged tree 20facf3d6f6916b2feed995213fda9d7a98dc61a includes their replay evidence. The [final report](notes/phase-2/reach-final.json) shows 27 cumulative and 17 local obligations, none missing. Running the build exercises the configured root. The workflow tests exercise the individual transition branches.

## Boundary

The focused checks include milestone results, the real roadmap commands in disposable projects and one-sided mutation. No live model qualification, deployment, publication or migration. The broad matrix remains due when close reaches main. The release status exit 1 says a release is due. The project has no configured project-rules file or phase-branch checker. No index fix, warning or reread remains. Capability matches reuse phase.state and plugins.parity. The hand-off inventory and commit index matches share vocabulary only.

The first packet ended within generated files and the second omitted parts of unchanged code. The historical fixture depends on full Git history. All three local markers removed before any durable Git history are outside the demonstrated downgrade guarantee. A sync-only driver retains the manual checks in the protocol. Prototype evidence cannot assess an owner's intent. Plan §7 remains excluded.

## Open questions

002 Q1 answered. Reusing the sample and wave helpers brought added test lines from 535 to 517. The decrease is small. For phase 3 use compact ledger rows for review accounting and reserve installed journeys for transition decisions.

Q2. At the close sweep, does removing a sibling wave’s admission while retaining its acceptance or integration evidence allow the first plan to change in a gap? The first reviewer raised it as optional hardening. Test the immutable evidence and dispatch boundary before deciding whether it is a residual.

## Refuted premises

The advisory whole-plan check did not stop approval. A zero scanner exit did not establish the listing. The unmodified lock alone did not stop deletion of a claim when the original table was unreadable. A quoted version could identify the same format. A single code span could conceal more than one parameterized test. File-prefix examples already failed lock membership.

## Refactoring review

Refactors EXECUTED. Extract observe_pytest from the existing milestone execution path so both selections use the same materialization and report checks. Keep the milestone wrapper and existing selection intact. Reuse one strict ID reader for both validation and extraction and one contract reader at freeze and comparison. The affected milestone and roadmap checks, index and parity all exited 0.
