---
milestone: plugin-feature-parity
station: "phase-2"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-12
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_toolchain.py tests/test_commit_checks.py tests/test_coders.py tests/test_reach_upgrade.py"
    exit: 0
    output: "187 passed in 200.19s (0:03:20)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_toolchain.py tests/test_commit_checks.py tests/test_coders.py tests/test_reach_upgrade.py"
    exit: 1
    output: "2 failed, 197 passed in 304.63s (0:05:04)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_reach_upgrade.py::test_review_prior_install_and_unrelated_ci 'tests/test_reach_upgrade.py::test_upgrade_from_supported_releases[plugins-v0.1.60-dvtp-dvtp]' --tb=short"
    exit: 1
    output: "1 failed, 1 passed in 14.71s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py --tb=short"
    exit: 1
    output: "1 failed, 9 passed in 12.06s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_commit_checks.py -k 'paired_custom_override or paired_gsd_archive or paired_legacy_spelling or paired_roadmap_grammar or paired_hint_from_header_only or paired_workflow_guard or paired_milestone_links' --tb=short"
    exit: 1
    output: "22 failed, 4 passed, 195 deselected in 6.34s"
  - command: "python3.13 \"$RT\" run \"$N/reviews/phase-2-r1\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "python3.13 \"$RT\" status \"$N/reviews/phase-2-r1\""
    exit: 1
    output: ".planning/milestones/plugin-feature-parity/notes/reviews/phase-2-r1: phase review by claude (claude-fable-5-2), done, 7 finding(s) in the ledger"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-2 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-2 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 143 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-2 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-2 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 39 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py"
    exit: 0
    output: "195 passed in 254.90s (0:04:14)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py"
    exit: 0
    output: "197 passed in 288.26s (0:04:48)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_toolchain.py tests/test_commit_checks.py tests/test_coders.py"
    exit: 0
    output: "153 passed in 158.93s (0:02:38)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py tests/test_workflow_routing_setup.py"
    exit: 0
    output: "221 passed in 224.41s (0:03:44)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_reach_upgrade.py"
    exit: 0
    output: "47 passed in 179.13s (0:02:59)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "git diff --cached --check -- . \":(exclude)plugins\""
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "export GIT_INDEX_FILE=\"$D/phase2-verification.index\" && \"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-2/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 42 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 12.39s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_commit_checks.py -k 'paired_custom_override or paired_gsd_archive or paired_legacy_spelling or paired_roadmap_grammar or paired_hint_from_header_only or paired_workflow_guard or paired_milestone_links' --tb=short"
    exit: 0
    output: "26 passed, 197 deselected in 3.91s"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py"
    exit: 0
    output: "223 passed in 192.71s (0:03:12)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_toolchain.py tests/test_commit_checks.py tests/test_coders.py tests/test_reach_upgrade.py"
    exit: 0
    output: "202 passed in 230.86s (0:03:50)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py"
    exit: 0
    output: "211 passed in 129.64s (0:02:09)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-2/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 42 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base bdece9da --strict"
    exit: 0
    output: "changed against bdece9da (bdece9d): 238 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3.13 \"$CT\" check --base bdece9da --pending \"$D/p2.msg\""
    exit: 0
    output: "check: 2 commit(s) checked after bdece9da, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI on main after a numbered close or a change to gates.yml"
  reason: "Phase verification covers the selected consumers. The cross-platform suite runs on its project cadence."
evidence:
  - path: .planning/milestones/plugin-feature-parity/002-phase-1.md
    sha256: d78d44b53b7e1f91e902691155edbb0cfd9538325d97209e5f333454ad47dda8
  - path: .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md
    sha256: 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a
  - path: .planning/milestones/plugin-feature-parity/notes/file-inventory.csv
    sha256: 12705b51a211cd76b55bdcf7100b49dc799f70419f94a9ee6cd7b308c479c8de
  - path: .planning/milestones/plugin-feature-parity/notes/auto-intake.md
    sha256: 83731ec1ee62980830875cf5f6b784870d7f38c33e259ea595f6be728b2f3f5a
  - path: .claude-plugin/marketplace.json
    sha256: c702f3807e4cbd0c88d0850a8ab2bafce3f96981a6cff44e610712d804c64840
  - path: .devtools/components/COMPONENTS.md
    sha256: da2c2646c995ec209016a9300ef84b928cf150b21c5a5f5ccb52c43e6d26d6ed
  - path: .devtools/components/decisions/114c01f165d14a3a9f9e46d61c48c682.json
    sha256: 8163122ee3dcfbd58ee31eec16c6e43542177b47e14e6138640faa2796f9294f
  - path: .devtools/components/decisions/2c67f35907e445b096474058a6a324ea.json
    sha256: 7ca405e84fd29913fdea3a3c941466227a112ebeaa21744daeb4ea25eb987d68
  - path: .devtools/components/decisions/91f3df2f70a648fe8cfa85fcedbd7923.json
    sha256: 468fc6eb35222a98db93d2095206fe15d68edf934d9ae0fc195ba3b9eb3722fd
  - path: .devtools/components/decisions/a570dc1e5b75435ca2de7e069ed46aeb.json
    sha256: a63beeac4f6ab54030628c1347acee376bc03355d9e8f97dbbd5159107d5f995
  - path: .devtools/components/decisions/c675948775f346dd8ed8572de2a24b2d.json
    sha256: 1695217c2581546d963aa15578ac2e0be2ffa5a0595e61984fe1ec325677a64f
  - path: .devtools/components/graph.md
    sha256: edecd953c49c21670e77563a90438ff689ae32fcb3fb118b414fc56d88f86990
  - path: .devtools/components/modules/_root.md
    sha256: 7954754c7d3129c0c6e21064ec0b515ea13844ebbc23c2f0c36c96f2d9e48c0e
  - path: .devtools/components/modules/skills.md
    sha256: 7d89b46c403356c9437f6a2f5bd5babaab2e059c31efe4071dfb4568dbb38a50
  - path: .devtools/components/receipts/0ba010d208364b20ae17efbc31426e52.json
    sha256: 439a32eb81680aac8cc0ec3aaff002ad1a7ae6b414b201aed90650195e6cb312
  - path: .devtools/components/receipts/1a8c72d34f3f4856a47fd67602038bb0.json
    sha256: 159c57c1101e0ec1b6f07050ef965b1cc977f2d1aa13c2a66f7f591df32bb553
  - path: .devtools/components/receipts/214e080b3ecc4662b09f536a9c27fd7c.json
    sha256: 5bedc9631679cb68d5f65452ed83845f99911453c27d919c3ce65578b071b0cc
  - path: .devtools/components/receipts/3442f2b318ef4032a04aef2f44a695a0.json
    sha256: b2ee4b569123bd6c5ed2dbda05c80b8dcd8a1bc5013c66244291ab127d0d5095
  - path: .devtools/components/receipts/68551b6bdc4a49188da7ff4ea6957594.json
    sha256: 0c2fd49529a7ea827b23a982cb949dc2a032327f810def672b5ba0ca2dfc4fb4
  - path: .devtools/components/receipts/6d0c8e5c2808429b85f08f1dde6ded91.json
    sha256: e17c419a88e5f1acba87c4119b89f17dff16b5e79b21c3e2288d6bb859b1f514
  - path: .devtools/components/receipts/999c2e138381480f9fc0140c8d2c0267.json
    sha256: df3ca1bc8c1ed50693866c5e056f7d2884cd886fc580b3b7230538587fe072ce
  - path: .devtools/components/receipts/a915f9f8fd124bb7a332fa63560f4d0a.json
    sha256: f96ac2fb124b72135a4d7877b9e81e6f78bff6ca06146277d1e88e9279392507
  - path: .devtools/components/receipts/b10046b0afd44fc6a24073fee3f7a538.json
    sha256: 5f831b3ece4cb1ed75e28f18eea429535f4b58207815691b551870a41d1f04b0
  - path: .devtools/components/receipts/e09d887236c54773b41c5eb90f033878.json
    sha256: e8c33fcb1e12c38efbc9a90948202e92486b27cf2f5d645f12c8656356ffe82c
  - path: .devtools/reach-evidence.json
    sha256: 07ef95e59b66794068ac08491cf293fb9c320288b5a026db440f3a4ddc6dd55d
  - path: .planning/milestones/plugin-feature-parity/README.md
    sha256: f02dfed4c34a337d5ff09df4d20768d2d7ca8cafbc7c31331235d60fd7cb3a6c
  - path: .planning/milestones/plugin-feature-parity/notes/phase-2-ruling.md
    sha256: ffbe8e97174b1d685007487aa34af911c8b9e9a2506e83f2dca6120b5e13cd60
  - path: .planning/milestones/plugin-feature-parity/notes/phase-2-spec.md
    sha256: 2ea8be4443541abaee2d3116461fcd75dd3790e545024e8a5f7b56e4bbb2abe8
  - path: .planning/milestones/plugin-feature-parity/notes/phase-2/component-review.md
    sha256: 6acc77232562fa79f21c449fc4cfb091f9b10f42d3d6fc3e845a79e5b79bf858
  - path: .planning/milestones/plugin-feature-parity/notes/phase-2/reach-start.json
    sha256: abe07e1636357b9e2f318c5abbebf31241511a31b6c3248fd2cbb059f27d5c9d
  - path: .planning/milestones/plugin-feature-parity/notes/phase-2/readiness-initial.json
    sha256: dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b
  - path: .planning/milestones/plugin-feature-parity/notes/phase-2/review-red.md
    sha256: 9251fc4e57297502f9981685a6bc9b4cfb6093e0c2cca3432240ed018ae495d4
  - path: .planning/milestones/plugin-feature-parity/notes/phase-2/verification.md
    sha256: 6a51b2911ce1e96dcff821cca6398290c71673bee01f0a7d4145a991aa7766f7
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 2e57b319b281ada9c0994f548f8e9e3a2364c1a3a57c9cc7c9eecf93bd06587e
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 90acbe14e68cae070ba3c222648543036453285f7749897d58b580d06bfff31d
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-2-r1/brief.json
    sha256: 0602fc50fc12ae1d3d91ed7fdf570a35d819d7d6b0f1b90417bffdfab1ebd9c1
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-2-r1/diff.patch
    sha256: 6fdb640b6b76fcfe7009f82ed67fa04b988e4a6f33732c55dfc3a89a71fda4f9
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-2-r1/review.md
    sha256: ee22fa21b56313efcc6f994b24793329034264c4a73719abd61526bf2ba670cf
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-2-r1/run.json
    sha256: 76c81e2401cda060a480c121287bfe485792a7c29162daf458b55f50100b5bc9
  - path: CONTRIBUTING.md
    sha256: b1b34eaf2c42325c6ca4524aaa79ee91e798b1c0f17c05b3668f5e2b8a947690
  - path: README.md
    sha256: b3bb7c02a8266e8fbd75a6ad3547b2f1ac432a1fb6686e833daf77bf8ae76ceb
  - path: devtools/PLUGIN_VERSION
    sha256: 998f6b887ed7a6ef44e84210d0237b715bed42ea7254f48dc418afec0a484103
  - path: devtools/build_plugins.py
    sha256: 9e71fa10e25dc3689f81c0fe0fbddc3ebff1a2bcaf8d3977b8fb82cfcf0db5ca
  - path: devtools/plugin_inventory.json
    sha256: 4030477c628f625651d0d5a200ab883786de4cdaaac827c01b71cad25cd26767
  - path: docs/adopt.html
    sha256: 82a9462b882e3f174f17829e48399941ee31662a8bc4e63c4902f6969d94fdb4
  - path: docs/index.html
    sha256: 5727b340084b0074b7e9e42d371be294ac7d9f2eeb025d66c4b65fd860d2b107
  - path: skills/coders/SKILL.md
    sha256: b8ba44488009de90a60e3275202173680ec3422f4d2a8ae24506ac3bdf48b63b
  - path: skills/coders/scripts/coders_tool.py
    sha256: ddf55ef303aa951374c386c301e7dd6648964fc09877a7b1fb22e2382e89cd60
  - path: skills/commit-checks/scripts/check.py
    sha256: 712be0d2ed0f694803aca0eb96cada866ea7af303cee61a33f1017d78e90f2a0
  - path: skills/commit-checks/scripts/install.py
    sha256: 9c622ada5df95a7e49a10c62a9c528b42d891e02b55466a11e32de6665bea932
  - path: skills/commit-checks/scripts/reach_adopt.py
    sha256: 2acff30f3f9b8e9e67e07bf2be242c838125044faa4c691b46294fe3cbabfa61
  - path: skills/commit-checks/scripts/reach_upgrade.py
    sha256: b3b3985343dc9542275b8cd01ab47d12f0936f0ede8e9a4e97615dd04bebd409
  - path: skills/components/scripts/rules_check.py
    sha256: 9f89d4d632ffb8464e8d72afd345e33051164965a70c66cf2fef1ab79d724047
  - path: skills/process-phase.md
    sha256: 645fc65b1185caf6bd6e225d2535b08de0a872b2b2ca573f57a5e8ac71c8bbf5
  - path: skills/workflow-routing/scripts/setup.py
    sha256: 061951944b5b0f200adb9fed927129710a3e35c3064ae67bd159bb1b3d66304e
  - path: tests/test_coders.py
    sha256: 5fd1bebaf080fd0ba06d396a7f3b503d9e83e59d0be41baf0a6118ffd15139d1
  - path: tests/test_commit_checks.py
    sha256: e95406828196bf17dfccf190955ecdb67eb56fab0965921f8a776814b65c120b
  - path: tests/test_own_index.py
    sha256: 5e7a32a75ae8767190f5965fbe82c355255264082b627623653b77c26a39de88
  - path: tests/test_plugins.py
    sha256: 4efca257a12074171c196ae5dfe80462b23b72d557261c9a17dc1af899556a2c
  - path: tests/test_reach_upgrade.py
    sha256: d0b43a6e559b81a23e5ccc453d8e587466201cb7d2548fe996a15c986e6e0ee3
  - path: tests/test_release_plugins.py
    sha256: 9e85e685d17d057a5a14b3b8cc9d9ac42c760e35b6652fbf264971b6394b4470
  - path: tests/test_toolchain.py
    sha256: 68237da8e93c612ac0f3e4edd266df05e5bc528e6d6144397d7dc547b713b48a
  - path: tests/test_workflow_routing_setup.py
    sha256: fcd13098268b66a56311f2d448c7b9d292a8e217515de0636909b582fe205481
---

# Claim

The repaired catalog at 0b7cdd89 exited 0 on the generated check, the historical comparison and all 646 selected tests. The phase gate was delegated under auto=true. The owner plan ruling remains in force. The [phase ruling](notes/phase-2-ruling.md) distinguishes the prior spec, the selected downstream amendments, the observational appendix and the post-review repairs.

## What shipped

- 2A. The shared catalog in devtools/build_plugins.py now exports 18 named skills, five agents and 168 paths under either namespace. All 117 original paths survive in both. The 23 templates remain under the legacy location and are also available beside the canonical roadmap protocol. Neither installation needs the other one.
- 2B. The independent inventory has empty transitional maps. The initial 0.2.1 migration b868fec5 retained both protocol bodies and executable modes. Preserve that intermediate tree. The subsequent local 0.2.2 build adds common invocation checks. The routing setup reader resolves project, provider and workflow. Commit checks, reach adoption, rules and coder discovery select by that evidence. The project retains its custom planning folder for override checks.
- 2C. The installed aliases preserve arguments, expose no tool grants and return the other mode's fully qualified continuation without acting. Canonical roadmap execution stays explicit. The milestone entry remains discoverable. Both canonical entries and milestone coordinators now require a read-only check before any protocol activity and the installed milestone links select the canonical protocol. The docs distinguish catalog availability from cross-workflow qualification.

## Verification sequence

The initial 20 selection cases exposed the old presence checks on simulated layouts. Those cases exited 0 before catalog generation. The first 618-case verification was on the migration. After review the final groups ran 223 plugin, release and CI cases, 202 toolchain and consumer tests, 211 setup tests and 10 component-index tests. The 26 targeted regressions overlap these groups. [Verification sequence](notes/phase-2/verification.md) and [review controls](notes/phase-2/review-red.md) explain invalidated runs and log custody. The summaries of earlier red and superseded runs below are verbatim final lines. Full logs outside Git cannot be independently verified from history. The pinned Git comparator ran on both local versions. The program's private supervisor verified 143 and 39 observed rows. These are measured implementation turns only. RT and CT name the installed review and coder scripts and D is the private working directory. The review status entry quotes the first output line.

## Gate output (verbatim)

Gate text replaces personal paths and temporary checkouts with HOME and TEMP. Capture lines quote the supervisor. Commands use placeholders for private inputs. Execution used the installed dvtm 0.1.96 plugin as P and this milestone’s notes folder as N. The private journal and full traces remain outside Git.

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_toolchain.py tests/test_commit_checks.py tests/test_coders.py tests/test_reach_upgrade.py
    187 passed in 200.19s (0:03:20)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_toolchain.py tests/test_commit_checks.py tests/test_coders.py tests/test_reach_upgrade.py
    2 failed, 197 passed in 304.63s (0:05:04)
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_reach_upgrade.py::test_review_prior_install_and_unrelated_ci 'tests/test_reach_upgrade.py::test_upgrade_from_supported_releases[plugins-v0.1.60-dvtp-dvtp]' --tb=short
    1 failed, 1 passed in 14.71s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py --tb=short
    1 failed, 9 passed in 12.06s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_commit_checks.py -k 'paired_custom_override or paired_gsd_archive or paired_legacy_spelling or paired_roadmap_grammar or paired_hint_from_header_only or paired_workflow_guard or paired_milestone_links' --tb=short
    22 failed, 4 passed, 195 deselected in 6.34s
    exit 1

    $ python3.13 "$RT" run "$N/reviews/phase-2-r1" --reviewer claude --wait
    exit 0

    $ python3.13 "$RT" status "$N/reviews/phase-2-r1"
    .planning/milestones/plugin-feature-parity/notes/reviews/phase-2-r1: phase review by claude (claude-fable-5-2), done, 7 finding(s) in the ledger
    exit 1

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-2 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-2 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 143 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-2 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-2 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 39 observed usage row(s).
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 36%]
    ........................................................................ [ 73%]
    ...................................................                      [100%]
    195 passed in 254.90s (0:04:14)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 36%]
    ........................................................................ [ 73%]
    .....................................................                    [100%]
    197 passed in 288.26s (0:04:48)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_toolchain.py tests/test_commit_checks.py tests/test_coders.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 47%]
    ........................................................................ [ 94%]
    .........                                                                [100%]
    153 passed in 158.93s (0:02:38)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py tests/test_workflow_routing_setup.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 32%]
    ........................................................................ [ 65%]
    ........................................................................ [ 97%]
    .....                                                                    [100%]
    221 passed in 224.41s (0:03:44)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_reach_upgrade.py
    WARN `--no-project` was provided, but no project was found
    ...............................................                          [100%]
    47 passed in 179.13s (0:02:59)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ git diff --cached --check -- . ":(exclude)plugins"
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    WARN `--no-project` was provided, but no project was found
    checking staged tree
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base 18581a8565f772b1154cc747fabd569ed42590e4 --strict --index-only
    capability: devtools/build_plugins.py:source_errors matches sync.copies / devtools/sync.py:resolve_source (error, file, source). Record reuse/adapt/reject.
    capability: skills/commit-checks/scripts/check.py:locations matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:plan_index_settings (location, plugin, setting). Record reuse/adapt/reject.
    capability: skills/commit-checks/scripts/reach_adopt.py:prepare matches components.index / skills/components/scripts/components_index.py:resolve_loads (checkout, file, index). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:provider_settings matches components.index / skills/components/scripts/components_index.py:run_loads (nothing, read, say, setting). Record reuse/adapt/reject.
    changed against 18581a8565f772b1154cc747fabd569ed42590e4 (18581a8): 222 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    lead: skills/commit-checks/scripts/check.py adds project_route; see routing.setup
    lead: skills/workflow-routing/scripts/setup.py adds project_route; see commits.check
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ export GIT_INDEX_FILE="$D/phase2-verification.index" && "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-2/reach-start.json" --summary
    enforced cumulative: 47 obligations, 0 missing
    enforced local: 42 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 12.39s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_commit_checks.py -k 'paired_custom_override or paired_gsd_archive or paired_legacy_spelling or paired_roadmap_grammar or paired_hint_from_header_only or paired_workflow_guard or paired_milestone_links' --tb=short
    WARN `--no-project` was provided, but no project was found
    ..........................                                               [100%]
    26 passed, 197 deselected in 3.91s
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 32%]
    ........................................................................ [ 64%]
    ........................................................................ [ 96%]
    .......                                                                  [100%]
    223 passed in 192.71s (0:03:12)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_toolchain.py tests/test_commit_checks.py tests/test_coders.py tests/test_reach_upgrade.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 35%]
    ........................................................................ [ 71%]
    ..........................................................               [100%]
    202 passed in 230.86s (0:03:50)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 34%]
    ........................................................................ [ 68%]
    ...................................................................      [100%]
    211 passed in 129.64s (0:02:09)
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    WARN `--no-project` was provided, but no project was found
    checking staged tree
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base f546b6b4d5ac63e938820d5cd2836d0a257b3a82 --strict --index-only
    capability: skills/commit-checks/scripts/check.py:locations matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:plan_index_settings (location, plugin, setting). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:provider_settings matches components.index / skills/components/scripts/components_index.py:run_loads (nothing, read, say, setting). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:project_route matches commits.check / skills/commit-checks/scripts/check.py:project_route (project, route, selected). Record reuse/adapt/reject.
    changed against f546b6b4d5ac63e938820d5cd2836d0a257b3a82 (f546b6b): 29 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-2/reach-start.json" --summary
    enforced cumulative: 71 obligations, 0 missing
    enforced local: 42 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base bdece9da --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: devtools/build_plugins.py:source_errors matches sync.copies / devtools/sync.py:resolve_source (error, file, source). Record reuse/adapt/reject.
    capability: skills/commit-checks/scripts/check.py:locations matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:plan_index_settings (location, plugin, setting). Record reuse/adapt/reject.
    capability: skills/commit-checks/scripts/reach_adopt.py:prepare matches components.index / skills/components/scripts/components_index.py:resolve_loads (checkout, file, index). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:provider_settings matches components.index / skills/components/scripts/components_index.py:run_loads (nothing, read, say, setting). Record reuse/adapt/reject.
    changed against bdece9da (bdece9d): 238 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ python3.13 "$CT" check --base bdece9da --pending "$D/p2.msg"
    check: 2 commit(s) checked after bdece9da, 0 refused
    exit 0

## Review and criteria

One reviewer is one reviewer. The authorized Claude Code round confirmed all 229 file digests, 196 links and 662 root references, catalog, modes, permissions and the original migration. It requested changes. It used read-only overlays and did not run pytest, the staged gates, live clients or the 0.2.0 upgrade. F1 through F7 in the [ledger](notes/reviews/phase-2-r1/FINDINGS.md) have dispositions at 0b7cdd89 and 31e50804. Review status exited 1 because the reviewed files changed. No independent opinion covers the new bytes. Under the delegated ruling the coordinator accepts the repair evidence within the authorized one-round budget.

- The isolated cases enumerate original and new exports, modes and reference targets. A missing resource is refused.
- The mode cases include disabled and competing providers, both layouts, custom planning directories and migrated GSD archives. Ambiguous histories still stop. An unrelated archive or altered manifest does not gain trust.
- Invocation cases check permissions, forwarded argument requirements, alias continuation and all eight installed workflow checks. Client interpretation remains unmeasured.

## Boundary

This local change does not establish complete routing, native state or lock integration, live client discovery, provider performance, branch protection or publication. Neither a tag nor a remote change was made. The staged checker reported project rules disabled and no phase branch checker installed. Git whitespace inspection of generated copies reported pre-existing template placeholders. The source-only check exited 0. The templates are preserved exactly. The original policy omits the new inventory from its runtime inputs. Replay exercises that refusal and focused tests exercise the successful full installation.

## Open questions

Phase 3 must prove setup, doctor, callbacks, provider binding and guards in all client and workflow combinations. Preserve the phase 8 upgrade checks including explicit prior-release input when the trust list lacks the relevant bytes. Phase 9 still owns the inventory-preserving behavioral negative control.

## Refuted premises

The former synthetic upgrade manifest no longer equals the tagged input after editing a plugin description. The [verification sequence](notes/phase-2/verification.md) and [spec](notes/phase-2-spec.md) cited above identify the two distinct digests. The new fixture reads the actual object.

## Refactoring review

Executed. One catalog supersedes two feature maps. The routing.setup reader supplies the workflow and selected provider to the consumers instead of inferring a mode from a bundled script. The common invocation preamble replaces separate unguarded installed entry paths. No additional refactor was deferred.
