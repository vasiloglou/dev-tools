---
milestone: unattended-phase-progress
station: "phase-1"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-13
gates:
  - command: "$P/bin/dvt-python $P/skills/components/scripts/ontology_admission.py --root . start --kind phase --target unattended-phase-progress/phase-01"
    exit: 0
    output: "{\"action\": \"start\", \"grace\": {\"owner\": \"vasiloglou\", \"reason\": \"Owner disabled component ownership approvals for dev-tools. See issue #126.\", \"valid_until\": \"9999-12-31\"}, \"id\": \"e9fa4c750b0d2698a6c745b7b699d53ae3642671217a1764ce0501f6374037b9\", \"kind\": \"phase\", \"policy_sha256\": \"5b69cd882a75a86f606107052b3d7d3f14d4230d45e31fcf73cc0f796c12383e\", \"receipt_sha256\": \"caf172b5e835e99e20e0b298559ad672f5224e635b0515f2f116c8dd22affc24\", \"status\": \"admitted\", \"target\": \"unattended-phase-progress/phase-01\"}"
  - command: "$P/bin/dvt-python $P/skills/workflow-routing/scripts/setup.py resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "$P/bin/dvt-python $P/skills/components/scripts/ontology_admission.py --root . start --kind phase --target unattended-phase-progress/phase-01"
    exit: 0
    output: "{\"action\": \"start\", \"current_grace\": {\"owner\": \"vasiloglou\", \"reason\": \"Owner disabled component ownership approvals for dev-tools. See issue #126.\", \"valid_until\": \"9999-12-31\"}, \"current_receipt_sha256\": \"caf172b5e835e99e20e0b298559ad672f5224e635b0515f2f116c8dd22affc24\", \"grace\": {\"owner\": \"vasiloglou\", \"reason\": \"Owner disabled component ownership approvals for dev-tools. See issue #126.\", \"valid_until\": \"9999-12-31\"}, \"id\": \"e9fa4c750b0d2698a6c745b7b699d53ae3642671217a1764ce0501f6374037b9\", \"kind\": \"phase\", \"policy_sha256\": \"5b69cd882a75a86f606107052b3d7d3f14d4230d45e31fcf73cc0f796c12383e\", \"receipt_sha256\": \"caf172b5e835e99e20e0b298559ad672f5224e635b0515f2f116c8dd22affc24\", \"reuse\": true, \"status\": \"admitted\", \"target\": \"unattended-phase-progress/phase-01\"}"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/install.py --phase-readiness --root . --target origin/main"
    exit: 0
    output: "{\"hook\": {\"state\": \"managed\", \"detail\": \"active\", \"fix\": \"\"}, \"checks\": {\"index\": {\"configured\": true, \"installed\": true}, \"project_rules\": {\"configured\": false, \"installed\": true}}, \"reachability\": {\"state\": \"enabled\", \"source\": \"f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\", \"detail\": \"reachability: enabled in f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\"}}"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py begin --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-1-REACH-START.json"
    exit: 0
    output: "{\"base\": \"f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\", \"start\": \"4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33\", \"target\": \"origin/main\", \"target_sha\": \"f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\", \"version\": 1}"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py tests/test_plugin_parity.py -k 'entry_ or non_object_foreign_row or foreign_run_stays_private or completion_stays_local or additional_lookup_unavailable or capture_checkout or offline_parity' -q --tb=line"
    exit: 1
    output: "105 failed, 39 passed, 99 deselected in 348.62s (0:05:48)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -q"
    exit: 0
    output: "135 passed in 286.92s (0:04:46)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k verified_native -q"
    exit: 0
    output: "26 passed, 599 deselected in 939.50s (0:15:39)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q"
    exit: 0
    output: "108 passed in 1199.49s (0:19:59)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=737a6fa092a9e7c5ff80b400ec862fd491d105b5a4a196715930a1862fbb926a"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py tests/test_release_plugins.py -k parity_behavior -q"
    exit: 0
    output: "24 passed, 47 deselected in 515.97s (0:08:35)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-1-REACH-START.json --summary --output <private>/reach1.json"
    exit: 1
    output: "bbd2a2db3c8fa937fc2354e6d4d9043df06c8ce01f927239563474d0a3ac2b53 skills/coders/scripts/usage_capture.py supply a disposition and replay scenario"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-1-REACH-START.json --summary --output <private>/reach1.json"
    exit: 0
    output: "enforced local: 1 obligations, 0 missing"
  - command: "$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33 --strict"
    exit: 0
    output: "changed against 4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33 (4ee8bf9): 44 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -k 'malformed_sibling or unencodable_root' -q --tb=line"
    exit: 1
    output: "10 failed, 135 deselected in 7.30s"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-1-REACH-START.json --summary --output <private>/reach1.json"
    exit: 1
    output: "e80fe3a7e69ebc972dad442501de7aa2e06c6d0a10f5985857f371c02b9fc596 skills/coders/scripts/usage_capture.py supply a disposition and replay scenario"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -q"
    exit: 0
    output: "145 passed in 326.36s (0:05:26)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k verified_native -q"
    exit: 0
    output: "26 passed, 599 deselected in 1034.26s (0:17:14)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q"
    exit: 0
    output: "108 passed in 1100.19s (0:18:20)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=875e1c14c2a05083cfeba98c4ff853d350ff59117912164b6a568e3ee6536684"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py tests/test_release_plugins.py -k parity_behavior -q"
    exit: 0
    output: "24 passed, 47 deselected in 486.60s (0:08:06)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-1-REACH-START.json --summary --output <private>/reach1.json"
    exit: 0
    output: "enforced local: 1 obligations, 0 missing"
  - command: "$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33 --strict"
    exit: 0
    output: "changed against 4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33 (4ee8bf9): 48 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1"
    exit: 0
    output: "arm exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver>"
    exit: 0
    output: "entry exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver> --completed <entry>"
    exit: 0
    output: "completion exited 0 observations 39 tokens {'fresh_input': {'known': 56693, 'unknown_rows': 0}, 'cache_read': {'known': 2521600, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 14683, 'unknown_rows': 0}, 'reasoning_output': {'known': 4393, 'unknown_rows': 0}} issues {}"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1"
    exit: 0
    output: "arm exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver>"
    exit: 0
    output: "entry exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver> --completed <entry>"
    exit: 0
    output: "completion exited 0 observations 41 tokens {'fresh_input': {'known': 63217, 'unknown_rows': 0}, 'cache_read': {'known': 2698240, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 7348, 'unknown_rows': 0}, 'reasoning_output': {'known': 876, 'unknown_rows': 0}} issues {}"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1"
    exit: 0
    output: "arm exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver>"
    exit: 0
    output: "entry exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver> --completed <entry>"
    exit: 0
    output: "completion exited 0 observations 16 tokens {'fresh_input': {'known': 29117, 'unknown_rows': 0}, 'cache_read': {'known': 590080, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 2141, 'unknown_rows': 0}, 'reasoning_output': {'known': 0, 'unknown_rows': 0}} issues {}"
  - command: "$P/bin/dvt-python $P/skills/process-phase/scripts/review_tool.py run .planning/milestones/unattended-phase-progress/notes/reviews/phase-1-r1 --reviewer claude --wait"
    exit: 0
    output: "VERDICT: APPROVE"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/coders_tool.py check --base 4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33 --pending <message>"
    exit: 0
    output: "check: 3 commit(s) checked after 4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered close record reaches main"
  reason: "Focused gates cover changed behavior during each phase."
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 7cde80fed4829cb0dfc108a10beabdff721bdf342903e05b9f9fff725e86ab4b
  - path: .devtools/components/decisions/baea9786ba8943069813b05f65920669.json
    sha256: 51cedc3140dad32bf23532d80c52871091b46153ffa1c77abfa9aaa94ea30791
  - path: .devtools/components/decisions/da832855013545369f3cd63b6e89a74c.json
    sha256: 55ad8fe29c3e1dd01b6f485d008e2832ebe1b8ff3bfcc3a3ff2d5cf89a0d22d3
  - path: .devtools/components/decisions/ddc257da32c349569ae05fe384a5f15a.json
    sha256: aaf3eca6ae364daa8a718b2d1148da80269af8c3f69635e04a938444e2aa39b8
  - path: .devtools/components/modules/_root.md
    sha256: a15000537b77d475548c82342d9e14d06418173d6d94bf18bd6a6eb26b0a6286
  - path: .devtools/components/modules/skills.md
    sha256: db2e4626ac6fa94d462c0399328afdec3b5a497b64ac29c8daae6a587b569cdb
  - path: .devtools/components/receipts/0d87388e30d54e0cb86e13a9aa5b8260.json
    sha256: 38c77d133246553c825052ffeb2cc91f1c0a8656db3fc20e7b5aae0bfad5db18
  - path: .devtools/components/receipts/5e8085202d884086a27621da836f1b73.json
    sha256: 144c724d9f98804127108b3ddb4cca89198cae2180ef594086d3b658c30407dd
  - path: .devtools/components/receipts/8111ba82e18040f7876f0a5e963366ea.json
    sha256: 8bc8a5783fd1c1c8268ddd7417835c683347d993ae9961ff221a3fd967e27c67
  - path: .devtools/components/receipts/953b9bb8ea7d42b1bc4d134552fcb807.json
    sha256: fe832d3129b25ff7ad1adc0bab4b308f8b34d586d5669df214a810ed81e67d5a
  - path: .devtools/components/receipts/a226f6a5204a461f954c25a3ab75983a.json
    sha256: e9b99ac84fe63311a6d09a5750bf4a7709266736abd7f03f5ad43710875ec818
  - path: .devtools/components/receipts/b51b1e9313ec483596e4e2e74f934bfc.json
    sha256: ae9c6c24448dd559d76ea19ee0458410c68273c7b7e02086092c64d10b61e7d6
  - path: .devtools/reach-evidence.json
    sha256: e1d10ae8462829df1b11b83654d9473c98c78817095fb3ed862f61fe6019255a
  - path: .planning/milestones/unattended-phase-progress/001-plan.md
    sha256: a251633a53ea360c4c08bd88794344f3feb4bacabc6917453714b10bdd0a0d43
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-1/admission.json
    sha256: 132b5fc70994c88d42205a5e5ab39d87738e75f16026b56192fd024904ff1fee
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-1/gates.md
    sha256: 5a9af1e97da1cfdd82975a308084a260085538f48dc4498d98eac8971daca690
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-1/reach-initial.json
    sha256: 4d562aa51d25e02bafbbe8f66a550de091034d1eb97ea2cdeca4f98a59d7a9b1
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-1/reach-repair-initial.json
    sha256: d0416a5853565128d3ac24202453b971af7210e1058d0b6fe52ebd373a083cf8
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-1/reach-reviewed.json
    sha256: 762c57a83a2b4ace3a31dcb8adccb6e0324a703b28c5ff104f53a6a1beecfdcf
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-1/reach.json
    sha256: 93a4a32982f0e9ca653983bd4b1d6f2a62c43b6fa24f2c3623f606235ae193bd
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-1/readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-1/reuse.json
    sha256: 8ab0a68331d0b3bd4702df22d3c58ab4eab0c864b496aa293d05aeafebed4b64
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-1/turns.md
    sha256: a0f202b70f3b958d003370335acef0a90b1e99b1ad79ad8d372df824d12c22bc
  - path: .planning/milestones/unattended-phase-progress/notes/auto-intake.md
    sha256: 796d1582fdad92a4a9b59b81e97a3f488d664ce57a7c9c7804ab23f56840fdba
  - path: .planning/milestones/unattended-phase-progress/notes/phase-1-REACH-START.json
    sha256: 24dca5ad66854ebb223e9124eef443254cc8804a93aa3b5830cb38f6568c90ed
  - path: .planning/milestones/unattended-phase-progress/notes/phase-1-ruling.md
    sha256: b3bd389180818bb82b4aff1b2ac839c325a629b5cfed1997dd8692953cd038db
  - path: .planning/milestones/unattended-phase-progress/notes/phase-1-spec.md
    sha256: 78e216abae840c278a3f82496de859b1317ebcc7bbeeb2bf08da46aca0107b54
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 6159887231457a5bf7f39344a61983df9fb0a53dfd80222980083ee736835169
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: b202ac4aedfc886030883b62b06e293e3599ef3e27e793b4713d0c01bfeb6329
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-1-r1/brief.json
    sha256: c77f5fbf41cba4fc0fa3ddbb13cc96f9ef352d224a4e0400fced8ad8d6aa2eec
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-1-r1/diff.patch
    sha256: 54d3d30f69df21e23a052749d81b8293490d3e5fda9ef014412d857ac15f01c1
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-1-r1/review.md
    sha256: 186e3d154bd9e9f13fc76892506c2bf326a10f2494f6fca5883f7086dffeaf28
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-1-r1/run.json
    sha256: 3fdc9e9d701f57061cd659c367cbc3856c99ca4c1d1aec9cb74f6a8c2f713fba
  - path: .planning/milestones/unattended-phase-progress/notes/unattended-phase-progress-plan.md
    sha256: bc83a15fa300bef494bc3bb1456b34fcc16ce750ab68b84e171b02b9fa21c234
  - path: devtools/PLUGIN_VERSION
    sha256: 40c43ab8e7ce30cc40918279add8264f655245245092136cf31362f990100836
  - path: devtools/ci_local.sh
    sha256: 0149c99b9d161ec48e399c6d4f7889609443fd078281640c41fe1d1602cf4558
  - path: devtools/plugin_parity.py
    sha256: d10bf1e3655c503f8d61083811ec662da48556549cebea60d54b672d8fa2f794
  - path: devtools/release_plugins.py
    sha256: e86bbd91872378c9fd55148d3852f9224af5409b1e23663d8cac6c1b793b063e
  - path: docs/coders.html
    sha256: 974e88edfe8a7d7d630f5ceababfabe5e054ece8f22003d9328c0bc012859930
  - path: docs/token-accounting.html
    sha256: edaa2489884692bfeb58b530a6f75d098c08f5fc9b6fe719829aad484560a19b
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 19e59db9954b5111cbb02818a971412446a97e6b5434a3d9c38ee66eed846a79
  - path: plugins/dvtm/skills/coders/SKILL.md
    sha256: 99ec8de7609d94b01ae37cbbc497e7a9b0da20d91bd4be21cd50821de15d4dfa
  - path: plugins/dvtm/skills/coders/scripts/usage_capture.py
    sha256: 40869146320e07a69b1cf245b36351f913820330f13c584dd972d8781b0a03fe
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: 9ce17f085a30cdfc8580a4d963b424d751907cf7c2a83703956a22e396452f94
  - path: plugins/dvtp/skills/coders/SKILL.md
    sha256: 1f6898cfda9ac4b9617697f65272fc6a5bc682423c3b5797be2efe5e9f7ce9f7
  - path: plugins/dvtp/skills/coders/scripts/usage_capture.py
    sha256: 40869146320e07a69b1cf245b36351f913820330f13c584dd972d8781b0a03fe
  - path: skills/coders/SKILL.md
    sha256: 2633b5617d6b208f342bba7c083e34b8f762c43ecd84eae7c3aa971b423d3eb4
  - path: skills/coders/scripts/usage_capture.py
    sha256: 40869146320e07a69b1cf245b36351f913820330f13c584dd972d8781b0a03fe
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 85d8c8545958c436d9dd8e304203becc5748b9cfd4f109d554ba0a8efe1039c3
  - path: tests/test_plugin_parity.py
    sha256: 96fded7734b6196ac2e1efd55d04952c3e519b13f8991fc3b38ecd6e9fe51ca9
  - path: tests/test_usage_capture.py
    sha256: 5a30ff4d5edd0e3f3aa3ecbf4843942d296cd392016d00dae650454049efba8c
---

# Claim

Both packages diagnose a uniquely supported sibling submit while retaining exit 1 for a missing local entry. The repaired V1 through V9 exited 0. The live implementation measurements cover three driver turns, each with entry and observed completion.

## What shipped

- 1A. In `usage_capture.py`, check_phase gives priority to the requested binding and a unique local open run. A read-only predicate compares the hashed session, harness, role, project, activation, own binding and live Git registration. Exactly one matching sibling gets the requested-checkout correction. Missing evidence and ambiguous evidence give neutral advice. Multiple local entries direct the driver to the private listing.
- 1B. No change to positive entry, listing, activation, completion, session refusal, private journal storage or event production. C01–C13 cover the two clients, opposite directions, subdirectories, other units, unrelated clones, stale and ambiguous evidence, permissions, canaries and unavailable lookups. The repaired selection ran 145 capture tests and 26 native verification cases. Each command exited 0.
- 1C. The installed probe reads synthetic fixtures. Four mutations times three package selections times two harnesses gives 24 independent challenges plus the disconnected observation. The reviewed runner, independent answers, both caller pins, coders skill and both site pages moved together. Checked the rendered skill text in both copies and resolved the capture-usage-by-phase anchor in coders.html. The installed gate exercised 8 solo and 12 dual cases, 176 paths and 42 executable pairs with zero skipped. All 108 parity cases and 24 caller controls ran. The repaired build is 0.2.16 in both copies.
- Component changes cover coders.capture, plugins.parity, plugins.release and their flow. The suggested match with handoff.notes is rejected. A preflight digest check has no use for an ignored-file inventory. The index reported no outstanding rereads. The initial reach command found one removed arm because the earlier refusal became three cases. The protected build root replayed both endpoints. The second change required a new row for the new blob. Both final comparisons found zero missing. The build root never establishes CLI reach by itself.
- The initial change added 42 lines in the capture module and 26 in parity. The review repair added nine in capture. The approved branches and negative controls took 429 test lines, above the estimate. Generated packages account for 108 added lines across both changes, separately from the tests. The component catalog, generated index and fresh searches added 579 lines.

## Review and measurements

One reviewer is one reviewer. The released helper ran Claude Code at high effort on 89d30387. The outcome was APPROVE. All 39 digests and the diff matched. The reviewer checked precedence, privacy, independent answer comparison, both installed scripts, caller pins and wording. The reviewer did not run pytest, open a live client, check the rendered pages visually or audit the complete gate log. The supervisor checked the gate results and source links separately.

The archived baseline harness produced 105 failures with 39 controls succeeding. The reviewed selection exited 0. The in-memory reproduction confirmed F1's four type errors and F2's missing match with a simulated surrogate path. Before repair, the ten successor tests exited 1 against the reviewed product. V1 through V9 then ran again, including all ten tests. No second independent opinion applies to those bytes. F3 reproduced N for an earlier activation alone and M when A also had a qualifying open row. The approved local-first precedence stays unchanged. Freshness belongs to the next phase.

All three implementation turns used the linked target and the sole authorized App Server source. Red, implementation and repair respectively reported 39, 41 and 16 observations with no reported coverage issues. Entry and matching completion each exited 0 on every turn. No owner message was needed. One separate initial qualification is excluded. Actual budget use through this unit is four driver turns and two reviews.

## Refactoring review

None needed. The predicate isolates the sibling lookup from local success and completion. The parity helper isolates the synthetic scenario from coverage recovery. The two readers use the same identity functions. Merging fixture construction with the real predicate would remove the independent comparison.

## Boundary

A journal can reveal a conflicting open run. It cannot prove that the current client can submit or stop a turn in the target worktree.

The invalid name was simulated. Arbitrary journal repair, a client launcher, automatic next-phase dispatch and installed end-to-end acceptance remain outside this evidence. No broad suite, hosted CI, publication or native project checkpoint was claimed. The raw driver identifiers and transcripts stay private.

## Open questions

- Can the supervisor in phase 2 bind an edit to the newly started turn, including F3's same-activation and stale-entry cases? Phase 3 owns the matching guidance.
- The plan's live demonstration question remains with phase 4.

## Gate output (verbatim)

[Commands, exits and retained output](evidence/phase-1/gates.md) include red attempts and the focused selection. The [measured turns](evidence/phase-1/turns.md) identify the redactions. The [independent review](notes/reviews/phase-1-r1/review.md) and [ledger](notes/reviews/phase-1-r1/FINDINGS.md) retain the opinion and dispositions. P denotes the installed dvtm 0.2.14 root.

    $P/bin/dvt-python $P/skills/process-phase/scripts/review_tool.py run .planning/milestones/unattended-phase-progress/notes/reviews/phase-1-r1 --reviewer claude --wait
    VERDICT: APPROVE
    exit 0

    $P/bin/dvt-python $P/skills/coders/scripts/coders_tool.py check --base 4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33 --pending <message>
    check: 3 commit(s) checked after 4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33, 0 refused
    exit 0
