---
milestone: verified-directory-aliases
station: phase-1
skill: dvtm:process-milestone-phase
scope: phase-1
date: 2026-12-17
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias"
    exit: 1
    output: "2 failed in 2.81s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias_views"
    exit: 1
    output: "1 failed in 2.19s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias_views"
    exit: 1
    output: "1 failed in 2.33s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias_views"
    exit: 0
    output: "1 passed in 4.87s"
  - command: "python skills/commit-checks/scripts/check.py --staged"
    exit: 1
    output: "component index exited 1"
  - command: "python skills/commit-checks/scripts/check.py --range 1762dff9e7bc2dc0a018dd855e52decc7e66ac02..7b70369fa930fa8a9c48b023681f20f7df92fae4"
    exit: 1
    output: "enforced cumulative: 3 obligations, 3 missing"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py bump"
    exit: 0
    output: "plugins: 0.2.81 -> 0.2.82; commit devtools/PLUGIN_VERSION and plugins/ with the change"
  - command: "python skills/commit-checks/scripts/check.py --range 079922cf..300233b6"
    exit: 0
    output: "checking 300233b6597fb96a6cd8310d49ae1ef8ccc5409e"
  - command: "python skills/commit-checks/scripts/check.py --range 300233b6..1762dff9e7bc2dc0a018dd855e52decc7e66ac02"
    exit: 0
    output: "checking 1762dff9e7bc2dc0a018dd855e52decc7e66ac02"
  - command: "python skills/commit-checks/scripts/check.py --range 1762dff9e7bc2dc0a018dd855e52decc7e66ac02..HEAD"
    exit: 0
    output: "enforced cumulative: 3 obligations, 0 missing"
  - command: "\"$P/bin/dvt-python\" \"$S/components/scripts/components_index.py\" changed --base 1762dff9e7bc2dc0a018dd855e52decc7e66ac02 --strict"
    exit: 0
    output: "changed against 1762dff9e7bc2dc0a018dd855e52decc7e66ac02 (1762dff): 24 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias_guard -k 'nested or gitlink or git-dir'"
    exit: 1
    output: "2 failed, 4 passed, 28 deselected in 4.20s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias_guard"
    exit: 0
    output: "30 passed in 13.82s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias_guard -k 'nested or gitlink or git-dir'"
    exit: 1
    output: "4 failed, 2 passed, 28 deselected in 4.54s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias_stops_at_boundary"
    exit: 1
    output: "2 failed in 2.31s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias_stops_at_boundary"
    exit: 0
    output: "2 passed in 1.96s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias_guard -k 'nested or gitlink or git-dir'"
    exit: 0
    output: "6 passed, 28 deselected in 3.12s"
  - command: "python skills/commit-checks/scripts/reach_gate.py pr --target origin/main --head 599732ff9b0b5f6eddf869c9b6ed8657e58aa480 --output ../repair-main.json --summary"
    exit: 1
    output: "enforced cumulative: 3 obligations, 3 missing"
  - command: "python skills/commit-checks/scripts/check.py --range bda58539bc853f20d53be020ed98cad8fea7a1ab..7235e55581010d1579fac99808c4ef7d92423923"
    exit: 1
    output: "reread: components.index (entry not edited): skills/components/scripts/components_index.py"
  - command: "\"$P/bin/dvt-python\" \"$S/process-phase/scripts/review_tool.py\" status .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport"
    exit: 1
    output: "unreviewed: skills/components/scripts/components_index.py (changed since .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport read 0276831281c9)"
  - command: "python skills/commit-checks/scripts/check.py --range bda58539bc853f20d53be020ed98cad8fea7a1ab..HEAD"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias_suffix"
    exit: 1
    output: "3 failed in 2.62s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias_suffix"
    exit: 0
    output: "3 passed in 1.80s"
  - command: "python skills/commit-checks/scripts/reach_gate.py pr --target origin/main --head dea0259cdf8ddded200021f02d39d5f81e34877a --output ../suffix-main.json --summary"
    exit: 1
    output: "enforced cumulative: 3 obligations, 3 missing"
  - command: "\"$P/bin/dvt-python\" \"$S/process-phase/scripts/review_tool.py\" status .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/transport"
    exit: 0
    output: ".planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/transport: spec review by agy (gemini-4-neon-high), done, 1 finding(s) in the ledger"
  - command: "\"$P/bin/dvt-python\" \"$S/coders/scripts/coders_tool.py\" check --base 1762dff9e7bc2dc0a018dd855e52decc7e66ac02"
    exit: 0
    output: "check: 3 commit(s) checked after 1762dff9e7bc2dc0a018dd855e52decc7e66ac02, 0 refused"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias"
    exit: 0
    output: "2 passed in 7.78s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'workflow_directory_alias or workflow_index_verification'"
    exit: 0
    output: "51 passed, 1165 deselected in 41.19s"
  - command: "env DVT_GND_ALIAS_TREE=../gnd-193 uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_pinned_gnd_alias_replay"
    exit: 0
    output: "1 passed in 9.75s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k 'required_index_delivery or directory_alias'"
    exit: 0
    output: "8 passed, 376 deselected in 37.63s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_sync.py -k required_index_relocated"
    exit: 0
    output: "4 passed, 189 deselected in 22.82s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py::test_judged_settings_symlink_cannot_read_the_working_tree tests/test_commit_checks.py::test_portable_plugin_index_in_staged_and_fresh_clone_range tests/test_plugin_parity.py::test_independent_cases_cover_the_verified_union tests/test_own_index.py::test_the_index_is_current 'tests/test_release_plugins.py::test_parity_behavior_before_tag[skipped]' 'tests/test_release_plugins.py::test_parity_behavior_before_tag[incomplete]'"
    exit: 0
    output: "8 passed in 21.87s"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py workflow-check --workflow milestone --target verified-directory-aliases/phase-01"
    exit: 0
    output: "{\"action\":\"Ready\",\"catalog\":\".devtools/components/COMPONENTS.md\",\"cause\":\"verified\",\"recovery\":\"\",\"target\":\"verified-directory-aliases/phase-01\",\"version\":1,\"workflow\":\"milestone\"}"
  - command: "python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "changed against f6dc290e462ccdedb75d22c48c797b658b30ca1c (f6dc290): 0 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python skills/commit-checks/scripts/reach_gate.py pr --target origin/main --head HEAD --summary"
    exit: 0
    output: "enforced cumulative: 3 obligations, 0 missing"
  - command: "\"$P/bin/dvt-python\" \"$S/components/scripts/components_index.py\" changed --base 1762dff9e7bc2dc0a018dd855e52decc7e66ac02 --strict"
    exit: 0
    output: "changed against 1762dff9e7bc2dc0a018dd855e52decc7e66ac02 (1762dff): 44 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python skills/commit-checks/scripts/check.py --range 085d7965b248f047a357ac38563281831db5b6b9..HEAD"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing"
  - command: "\"$P/bin/dvt-python\" \"$S/process-phase/scripts/review_tool.py\" status .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/transport"
    exit: 0
    output: ".planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/transport: spec review by agy (gemini-4-neon-high), done, 0 finding(s) in the ledger"
  - command: "\"$P/bin/dvt-python\" \"$S/coders/scripts/coders_tool.py\" check --base 1762dff9e7bc2dc0a018dd855e52decc7e66ac02 --pending ../phase-1.txt"
    exit: 0
    output: "check: 3 commit(s) checked after 1762dff9e7bc2dc0a018dd855e52decc7e66ac02, 0 refused"
slow_gate:
  command: "bash devtools/ci_local.sh parity"
  exit: 0
  output: "plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=246e2ca693941cb360afbc0a4d729244cf0f037f7890a80a06f792d939a2e543"
evidence:
  - path: .planning/milestones/verified-directory-aliases/notes/verified-directory-aliases-plan.md
    sha256: ec78749f48d5e8401b91dd842b887988a24c2b2548857baba2c20f754625fb1c
  - path: .planning/milestones/verified-directory-aliases/notes/auto-intake.md
    sha256: 6dc12c6ea1beff476b954a734621aa4574e431cfef30176d562a425540cf05ed
  - path: .planning/milestones/verified-directory-aliases/notes/phase-1-spec.md
    sha256: a58015c6e9a10f94e2710f72aecd6cca6c99f49abf6f80a3171405878d197ccd
  - path: .planning/milestones/verified-directory-aliases/notes/phase-1-gate.md
    sha256: 9fb9b8e8d6a95bde084fb4c7e141f6e09e8f848b9d1a6ed6fd6a320f595fc005
  - path: .planning/milestones/verified-directory-aliases/evidence/phase-1/observations.md
    sha256: db3aa2a70079f3c9a086a75646971054cb4560359fe609b8d087306e55612269
  - path: .planning/milestones/verified-directory-aliases/evidence/phase-1/verification.json
    sha256: 19a48ed3f3d842686aff184d5abdda5ddd54e0459675a8ae5336cd4949d5c3af
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 7db5ad575df28787656782d97d020a48a26d48d468ddf5670f77e91937d1a166
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/brief.json
    sha256: f127d69e96c8d4fa54f5337f031de1645c7544c982e117355e647c3b25571da2
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/diff.patch
    sha256: bd2bc63ee3790af342f3f4aa97186be729cde78eb84bf63ae0b70246d7a9ab7e
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 9afaaf3646a010b5d3c59d82b46f8a8f7faa3cc31abb293b89da579d95dcc97f
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/BRIEF.md
    sha256: 61c4251e44eed76d486c354d18c4a792c5b3f0a734abec97ec79284b1528519b
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/brief.json
    sha256: 0b82732e85b170c32c4a4f1cb1106c9eae8ca8148892f14e7977536f897e8cad
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/FINDINGS.md
    sha256: 32e51caf2fff86098c62c6186f139b8f13c7a6f3e5e8c760762a59ea806a323e
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/run.json
    sha256: fae6b71f1d71b513d47836f63988dd717999f50fe137913a6c036f456530444c
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/review.md
    sha256: 7a9cb995767dd3ee458dded03c22549a592952a5de0a4575cb1fd90deb6aaa3d
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/BRIEF.md
    sha256: cf487eb25f5df86714160ba732bf24c7b6d53036822296a003c4cabbc6f7c6a7
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/brief.json
    sha256: 1c24463214be34f21d862b22388dc67e8da54a2fa2de0ed6b8f6788e55f0b10d
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/diff.patch
    sha256: 35f9e8b70030c71175dac649f49288eab7c2bea5a70553b2959e0d5b6d6fbe0b
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/FINDINGS.md
    sha256: b35c9c88630c8fc1559949b09f304920e419571e1672e1114400e47fd53abae4
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/reader-extract.txt
    sha256: 99568e7cd42cab428e1332aa2e292bc204628e5ff6bade08284c9a8f8774b291
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/product.diff.patch
    sha256: 9a0a528bcef306f9f641a03edbeb0062052887e4073aec7cb8136b3895a65c9a
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/transport/BRIEF.md
    sha256: 887ced8345e716205984df9da764f2ffd883dbf2a28a7a270d912ca2f1d2e403
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/transport/brief.json
    sha256: 690188ae9d9f331987ef2655fb0d0a500b7a3f4dfaffac50bcc30ab64b139ba2
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/transport/review.md
    sha256: 0416d5bff681cc639966ba56557799af5145890b87c49bb8d4b77185ccbea6b0
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/transport/run.json
    sha256: 6d2b99139113086a65368cf87b3b62f34c2d87e69828df7369550d6bc46da048
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/transport/FINDINGS.md
    sha256: cbda01078636d9fdbe07ea02bcdd7d2aa2c6d46e9b4b36d9bfa90e4b5293a47c
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 25d014459ec52c38e47b8d07ba491c21bcf1c069e06ecd5681d4da735d05ff23
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/brief.json
    sha256: a77d0913ca7f5a5532b9a3c3a359ee3a1df13028fdc5f8c5fffc2b75b008635c
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/diff.patch
    sha256: da4f03497545b45bb73508062dcf0e32df53fed16825cd798361dc8136a9908f
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 5af1e26a1cb2adfdd9446fd8fde2dd51f24c84ed50aea3af0df515376aaa75d2
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/reader-extract.txt
    sha256: 4e68749efdbcb24be83dfa365386a0f215ae4245633cbe4652dea21e9fc85632
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/product.diff.patch
    sha256: 0d8223d2960074e67fa70a1812fbbaa539acd7f5f93b27d9b792815243e29e5c
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/transport/BRIEF.md
    sha256: 4fbb7244125cd9906f75395e537b2cb1fd0e0dd043d72024afff4039c3f21390
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/transport/brief.json
    sha256: dd97da3d25a9b5f2811d49ae0bf3abc1d8c40df6f314dc8b2ccce1909fc6eae6
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/transport/review.md
    sha256: ea43542a022837fb712ccd56e4a35b47ee765c9215426103280c0c11051408f5
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/transport/run.json
    sha256: 97cc68435011bd8bc0b8b82f036b80eedf72a5cb0dea31e886cccc3ef651c2fa
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/transport/FINDINGS.md
    sha256: fab4ac15ebc1235ce1f58c460b7a0e37bef388a0901c28ed80613569b66dea08
  - path: .devtools/components/COMPONENTS.md
    sha256: 095d19216794d2113994d270aa25445b68e921226aa38fa23dadce717087e4a0
  - path: .devtools/components/modules/skills.md
    sha256: 2e1af211050fe20c0bd11c1768bb9c80f57ef9eb7f0e797aa23628683ad4053b
  - path: .devtools/components/scope-rulings/ci-local.json
    sha256: b07930accff7bdd4c2fefd7f92c390538e971fa9d94ac1b46cdb646c485b02cf
  - path: .devtools/components/scope-rulings/generated-dvtm.json
    sha256: 7627abb0cc95d7dd4133ea22724e56146e1755089743d887a4e39269d743f601
  - path: .devtools/components/scope-rulings/generated-dvtp.json
    sha256: bcd8cc342b1cae540a01d12db73c4e2bd142f292e920a0d5475a71a30b2e80e8
  - path: .devtools/components/scope.json
    sha256: 39554c0f9ab7f88fae6c74403ab2acef5939231c6bff70cc9cff0e31a78da09e
  - path: .devtools/components/verification.json
    sha256: bdecef9da0f41d39fb09aa975958c8992816a2b24be3bc6f73853ef76008815f
  - path: .devtools/reach-evidence.json
    sha256: 38952e6395a6174dcddab6863f2a6eb7f45f313938856aea94694178c828d71a
  - path: devtools/PLUGIN_VERSION
    sha256: 08e6b1d334b3188ab785ebe913993ea4c459ad6bfae28cdb2ac844ce9f81176b
  - path: devtools/ci_local.sh
    sha256: bd7dae535b43f2cca448c2bd38949777491d816fb9d3fa90544dc0051b230198
  - path: devtools/plugin_parity.py
    sha256: 7a6b308d11886bad6e54ae89566d60b62bf88c5ef509748ab8bc889f44e462b3
  - path: devtools/release_plugins.py
    sha256: 2140923718d17a04461e5c762ddbfae0d57a647fd5b690e7ebfe962b205a5640
  - path: docs/components.html
    sha256: 94a6be547be306d61b587b022f5fa2bf343c499ec63d2cf761bef97737421420
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 3e0ca6d8e7d47fb51ef7370b27636eb74cf2c7aafa72ba4f8e252faadbfce603
  - path: plugins/dvtm/skills/components/references/build.md
    sha256: acb2a7c587660005cfbbb63f2eb1788be2016ab1f25b71b5fa3bc489ac4d03c5
  - path: plugins/dvtm/skills/components/scripts/components_index.py
    sha256: dcf2481a0bbba7530714d246e955d87f64316f8edb352ca25167c3605e98cffd
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: 4bf25159f12ca59d2e00558b5b5142f5b14f2a0adb26592654cfff5917e0402d
  - path: plugins/dvtp/skills/components/references/build.md
    sha256: acb2a7c587660005cfbbb63f2eb1788be2016ab1f25b71b5fa3bc489ac4d03c5
  - path: plugins/dvtp/skills/components/scripts/components_index.py
    sha256: dcf2481a0bbba7530714d246e955d87f64316f8edb352ca25167c3605e98cffd
  - path: skills/components/references/build.md
    sha256: 43f3c0e20a42e2c76b286afad9fa3cab7d771268423d1d9434ceacf7fad935ce
  - path: skills/components/scripts/components_index.py
    sha256: dcf2481a0bbba7530714d246e955d87f64316f8edb352ca25167c3605e98cffd
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 11e84d9ec545aa78f4270e9149d7bd633b15d234f1948fb56cf8b9dfefbcb986
  - path: tests/test_tools.py
    sha256: 2a5eb2c2f4a184c926d9c03ee5dae4a61fb09efb47a3e766c248979051effd4c
  - path: tests/test_workflow_routing_setup.py
    sha256: 8029fd469cac2191d98acf18b5d9e00b7c35615e8811fd82415192bad0c273ef
---

# Claim

The paired greeting test exited 0 with the tracked link, and the pinned
GND replay exited 0 by observing all 73 expected bindings followed by
the three expected companion refusals.

## Gate output (verbatim)

    2 failed in 2.81s
    2 passed in 4.42s
    51 passed, 1165 deselected in 41.19s
    1 passed in 9.75s
    8 passed, 376 deselected in 37.63s
    4 passed, 189 deselected in 22.82s
    8 passed in 21.87s
    enforced cumulative: 3 obligations, 0 missing
    plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=246e2ca693941cb360afbc0a4d729244cf0f037f7890a80a06f792d939a2e543

The gate list includes earlier refusals and deliberate negative controls.
[Observations](evidence/phase-1/observations.md) distinguish the attempts
from the [final selection](evidence/phase-1/verification.json). The build
and strict index checks were silent on exit 0.

## What shipped

The shared components reader binds directory aliases to stage-zero Git
blobs and actual target directories. The canonical census still owns
source coverage. Inventory digests include link names and raw target
bytes. The selected view is rechecked before publishing or returning
proof. The Build reference and site explain the supported layout and
how to investigate a refusal. Both generated packages are 0.2.82.

| Obligation | Evidence |
|---|---|
| O1 | First paired run at 19:35 UTC. Both plugins returned the greeting once, with two modules and zero negative hits. See the [checkpoint](evidence/phase-1/observations.md). |
| O2 | Guard cases exercise unsafe paths, untracked content, repository boundaries, exclusions, source roots, catalog and output protection. Two separate cases hold unaccounted Python. |
| O3 | The snapshot fixture verifies three staged trees and three committed trees despite wrong live paths. Link and parent changes prevent publication. Unborn branches and proof refresh are covered. |
| O4 | Eight plugin cases and four relocated sync cases cover both workflows and both clients. The pinned replay observes 73 bindings and the three independent delivery holds. |
| O5 | Both packages preserve the exports. The strict index, parity, local references and inventory-specific replay are recorded below and in the observations. |

### Owner gate and measured scope

The delegated [gate](notes/phase-1-gate.md) predates implementation.
The owner approved a procedural exception for the Gemini review route
and unavailable driver usage. No comparison ran. Driver token use and
cost are unavailable. No native completion is asserted.

The planning reader compared 1762dff9e7bc2dc0a018dd855e52decc7e66ac02 with
f6dc290e462ccdedb75d22c48c797b658b30ca1c. Original and applicable estimates
share spec SHA-256 a58015c6e9a10f94e2710f72aecd6cca6c99f49abf6f80a3171405878d197ccd.
No amendment or growth question. The 51 added reachability lines count
as source. Budget that evidence separately in future estimates.

| Category | Original and applicable | Added | Fraction of upper bound |
|---|---:|---:|---:|
| Source | 65–175 | 189 | 1.080 |
| Tests | 185–390 | 348 | 0.892 |
| Fixtures | 0–25 | 1 | 0.040 |
| Generated | 155–620 | 198 | 0.319 |

The component reread covers components.index, plugins.parity,
plugins.release, the local runner and subsystem.rule_check. The facts
interface is unchanged. Adapt the path principle from commits.check.
The suggested hand-off inventory match concerns a different operation.
The [observations](evidence/phase-1/observations.md) explain the decision.

## Independent diff review

Gemini 4 Neon High ran through the released review helper in read-only
mode. Each phase brief freezes the full change. Its nested transport uses
the helper's spec input mode to carry the patch and the approved spec.
Sending every historical row of the five-megabyte reachability file would
repeat unrelated history. Each transport includes the full product delta.
Only the nested transports were run. These are procedural reviews.

- [Round 1](notes/reviews/phase-1-r1/transport/review.md) requested changes.
  F1 and F2 concerned refusal order and coverage of repository boundaries.
  Both reproduced. See the [ledger](notes/reviews/phase-1-r1/FINDINGS.md)
  and repair 0c8823d8. The reviewer reported truncated unchanged context.
  Its status exits 1 for the changed reader.
- [Round 2](notes/reviews/phase-1-r2/transport/review.md) confirmed those
  repairs and found a directory with a source suffix reached the file
  scan. The [ledger](notes/reviews/phase-1-r2/FINDINGS.md) binds F1 to
  e3c940ea. All three names reproduced the issue. Only the earlier patch
  carries that opinion.
- [Round 3](notes/reviews/phase-1-r3/transport/review.md) evaluated the
  [complete product patch](notes/reviews/phase-1-r3/product.diff.patch)
  from 1762dff9 to f6dc290e against the spec. The transport also included
  the two ledgers and the reader extract. The patch and extract matched
  the selected Git revisions on beast-3. Gemini returned APPROVE with no findings.
  Ignored untracked links outside source roots remain outside the census.
  Names outside UTF-8 rely on downstream serialization checks. Neither
  case is a supported discovery route.

## Boundary

This phase verifies the shared GND base and the selected dev-tools
deliveries. It does not resume the three topic branches. The synced
companion still differs at the pinned revision. The project permits
focused checks only. There was no full-suite run, delivery to GND, PR,
manual GitHub action, tag, release or merge to main.

## Refactoring review

None needed. The link decision now uses a single helper. Discovery reuses its existing index listing, proof recheck and isolated commit snapshots. Moving link checks into the hook would add a dependency for standalone sync, and a second proof format would duplicate the inventory.

## Open questions

Who owns the synced companion mismatch on the pinned GND checkout?
