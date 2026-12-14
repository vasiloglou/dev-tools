---
milestone: unattended-phase-progress
station: "phase-3"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-3
date: 2026-12-14
gates:
  - command: "$P/bin/dvt-python $P/skills/components/scripts/ontology_admission.py --root . start --kind phase --target unattended-phase-progress/phase-03"
    exit: 0
    output: "{\"action\": \"start\", \"grace\": {\"owner\": \"vasiloglou\", \"reason\": \"Owner disabled component ownership approvals for dev-tools. See issue #126.\", \"valid_until\": \"9999-12-31\"}, \"id\": \"81cf2bc8e6477ef9ba3e5ee8ee91cc3c4222abaf3285389a9fa9da516f038c56\", \"kind\": \"phase\", \"policy_sha256\": \"5b69cd882a75a86f606107052b3d7d3f14d4230d45e31fcf73cc0f796c12383e\", \"receipt_sha256\": \"354a490b0d0e003302ddf77badc85ec3d56f58602923c916c20f773f42ad36ec\", \"status\": \"admitted\", \"target\": \"unattended-phase-progress/phase-03\"}"
  - command: "$P/bin/dvt-python $P/skills/workflow-routing/scripts/setup.py resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "$P/bin/dvt-python $P/skills/components/scripts/ontology_admission.py --root . start --kind phase --target unattended-phase-progress/phase-03"
    exit: 0
    output: "{\"action\": \"start\", \"current_grace\": {\"owner\": \"vasiloglou\", \"reason\": \"Owner disabled component ownership approvals for dev-tools. See issue #126.\", \"valid_until\": \"9999-12-31\"}, \"current_receipt_sha256\": \"354a490b0d0e003302ddf77badc85ec3d56f58602923c916c20f773f42ad36ec\", \"grace\": {\"owner\": \"vasiloglou\", \"reason\": \"Owner disabled component ownership approvals for dev-tools. See issue #126.\", \"valid_until\": \"9999-12-31\"}, \"id\": \"81cf2bc8e6477ef9ba3e5ee8ee91cc3c4222abaf3285389a9fa9da516f038c56\", \"kind\": \"phase\", \"policy_sha256\": \"5b69cd882a75a86f606107052b3d7d3f14d4230d45e31fcf73cc0f796c12383e\", \"receipt_sha256\": \"354a490b0d0e003302ddf77badc85ec3d56f58602923c916c20f773f42ad36ec\", \"reuse\": true, \"status\": \"admitted\", \"target\": \"unattended-phase-progress/phase-03\"}"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/install.py --phase-readiness --root . --target origin/main"
    exit: 0
    output: "{\"hook\": {\"state\": \"managed\", \"detail\": \"active\", \"fix\": \"\"}, \"checks\": {\"index\": {\"configured\": true, \"installed\": true}, \"project_rules\": {\"configured\": false, \"installed\": true}}, \"reachability\": {\"state\": \"enabled\", \"source\": \"f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\", \"detail\": \"reachability: enabled in f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\"}}"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py begin --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-3-REACH-START.json"
    exit: 0
    output: "{\"base\": \"f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\", \"start\": \"11038456b374ed1d78d9d52e32abd13b5829d94b\", \"target\": \"origin/main\", \"target_sha\": \"f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\", \"version\": 1}"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_progress.py tests/test_plugin_parity.py -k 'test_progress_' -q --tb=line"
    exit: 1
    output: "69 failed, 115 deselected in 58.07s"
  - command: "HTMLParser local references on the four changed pages"
    exit: 0
    output: "unresolved 0"
  - command: "cd <private>/mutation3/no-wake && uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_progress.py -k two_phases_and_close_once -q --tb=line"
    exit: 1
    output: "1 failed, 72 deselected in 9.28s"
  - command: "cd <private>/mutation3/prompt && uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_progress.py -k two_phases_and_close_once -q --tb=line"
    exit: 1
    output: "1 failed, 72 deselected in 13.77s"
  - command: "cd <private>/mutation3/unchecked && uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_progress.py -k private_recheck_after_driver_returns -q --tb=line"
    exit: 1
    output: "11 failed, 62 deselected in 65.09s (0:01:05)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -q"
    exit: 0
    output: "145 passed in 501.30s (0:08:21)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k verified_native -q"
    exit: 0
    output: "26 passed, 599 deselected in 1164.79s (0:19:24)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q"
    exit: 1
    output: "1 failed, 124 passed in 1778.84s (0:29:38)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 177 paths, 43 executable pairs, 0 skipped, sha256=e72853ab9c3fa6fc825b99f9f537b4a8130f2e8a5656e96ace05aef8d739f53b"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py tests/test_release_plugins.py -k parity_behavior -q"
    exit: 0
    output: "24 passed, 47 deselected in 949.73s (0:15:49)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py -q"
    exit: 1
    output: "1 failed, 127 passed in 362.85s (0:06:02)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_progress.py -q"
    exit: 0
    output: "73 passed in 332.33s (0:05:32)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q"
    exit: 0
    output: "125 passed in 708.19s (0:11:48)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py -q -k test_deadline_with_full_input_pipe"
    exit: 0
    output: "1 passed, 127 deselected in 2.95s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py -q -k test_deadline_with_full_input_pipe"
    exit: 0
    output: "1 passed, 127 deselected in 3.08s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py -q -k test_deadline_with_full_input_pipe"
    exit: 0
    output: "1 passed, 127 deselected in 1.84s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py -q"
    exit: 0
    output: "128 passed in 260.14s (0:04:20)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py -k 'paired_catalog or the_plugins_are_what_a_build_writes or scripts_are_copied_byte_for_byte_with_their_mode or parity_frozen_inventory or parity_baseline or parity_paired_addition' -q"
    exit: 0
    output: "11 passed, 176 deselected in 16.64s"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-3-REACH-START.json --summary --output <private>/reach3.json"
    exit: 1
    output: "enforced local: 0 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-3-REACH-START.json --summary --output <private>/reach3.json"
    exit: 0
    output: "enforced local: 0 obligations, 0 missing"
  - command: "$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 11038456b374ed1d78d9d52e32abd13b5829d94b --strict"
    exit: 0
    output: "changed against 11038456b374ed1d78d9d52e32abd13b5829d94b (1103845): 68 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -s <private>/test_f4.py -q --tb=line"
    exit: 1
    output: "Progress pending at complete. Reconcile the checkpoint and current authority."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_progress.py tests/test_plugin_parity.py -k test_review3_ -q --tb=line"
    exit: 1
    output: "34 failed, 198 deselected in 13.13s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -s <private>/test_f4.py -q --tb=line"
    exit: 0
    output: "Progress pending at close-reconciliation. Reconcile the checkpoint and current authority."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -q"
    exit: 0
    output: "145 passed in 140.20s (0:02:20)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k verified_native -q"
    exit: 0
    output: "26 passed, 599 deselected in 347.42s (0:05:47)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q"
    exit: 0
    output: "129 passed in 458.18s (0:07:38)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 177 paths, 43 executable pairs, 0 skipped, sha256=287b733586da52253c466b2d1a587b0bbc64023ff26ca7f8c20572327db8f248"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py tests/test_release_plugins.py -k parity_behavior -q"
    exit: 0
    output: "24 passed, 47 deselected in 210.35s (0:03:30)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py -q"
    exit: 0
    output: "128 passed in 125.72s (0:02:05)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_progress.py -q"
    exit: 0
    output: "103 passed in 134.77s (0:02:14)"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-3-REACH-START.json --summary --output <private>/reach3.json"
    exit: 1
    output: "enforced local: 0 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-3-REACH-START.json --summary --output <private>/reach3.json"
    exit: 0
    output: "enforced local: 0 obligations, 0 missing"
  - command: "$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 11038456b374ed1d78d9d52e32abd13b5829d94b --strict"
    exit: 0
    output: "changed against 11038456b374ed1d78d9d52e32abd13b5829d94b (1103845): 75 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-3"
    exit: 0
    output: "arm exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-3 --harness codex --session <driver>"
    exit: 0
    output: "entry exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-3 --harness codex --session <driver> --completed <entry>"
    exit: 0
    output: "completion exited 0 observations 60 tokens {'fresh_input': {'known': 75816, 'unknown_rows': 0}, 'cache_read': {'known': 4850176, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 18709, 'unknown_rows': 0}, 'reasoning_output': {'known': 6472, 'unknown_rows': 0}} issues {}"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-3"
    exit: 0
    output: "arm exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-3 --harness codex --session <driver>"
    exit: 0
    output: "entry exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-3 --harness codex --session <driver> --completed <entry>"
    exit: 0
    output: "completion exited 0 observations 52 tokens {'fresh_input': {'known': 110720, 'unknown_rows': 0}, 'cache_read': {'known': 5656704, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 28869, 'unknown_rows': 0}, 'reasoning_output': {'known': 9180, 'unknown_rows': 0}} issues {}"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-3"
    exit: 0
    output: "arm exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-3 --harness codex --session <driver>"
    exit: 0
    output: "entry exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-3 --harness codex --session <driver> --completed <entry>"
    exit: 0
    output: "completion exited 0 observations 61 tokens {'fresh_input': {'known': 112432, 'unknown_rows': 0}, 'cache_read': {'known': 6031232, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 25460, 'unknown_rows': 0}, 'reasoning_output': {'known': 10789, 'unknown_rows': 0}} issues {}"
  - command: "$P/bin/dvt-python $P/skills/process-phase/scripts/review_tool.py run .planning/milestones/unattended-phase-progress/notes/reviews/phase-3-r1 --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/coders_tool.py check --base 11038456b374ed1d78d9d52e32abd13b5829d94b --pending <message>"
    exit: 0
    output: "check: 3 commit(s) checked after 11038456b374ed1d78d9d52e32abd13b5829d94b, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered close record reaches main"
  reason: "Focused gates cover changed behavior during each phase."
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: bfcc02ef06f1a8fd56c3e502575f576c3ffd8c98ea4f129936004387e6373aa0
  - path: .devtools/components/decisions/54ef3bfd10cf46af92acfec981b8a39b.json
    sha256: 413ab70abb88f4b71cfbcb9870a158b88b2f6083a41f7a80a5bd3f2be3f02232
  - path: .devtools/components/decisions/7099c4748565480cbe1a1877f2d3fbfb.json
    sha256: b43649c50e4aff30d38a793faccd437d6bd14440c52472e318690ea26f4fddbf
  - path: .devtools/components/decisions/90d45b96caf44d1798195c791c8827bc.json
    sha256: 4efd12589df455a560dfa958eb2d540d5ee0b9457b21d24b96281826ff305b70
  - path: .devtools/components/decisions/b1c044b46fe646ed80815055fa40082c.json
    sha256: f70d310c7f569e8133d2c7976f7496eb6a027cf2838ce5e072ab128d98309af1
  - path: .devtools/components/graph.md
    sha256: 506739dd6b4787442a0d1e2014bda1118af68f024206a184423280d005f39b32
  - path: .devtools/components/modules/_root.md
    sha256: a73fa4bffc537a3d646bef11924bf6eb4cec02aec14097e957cc6e83edd9cc8f
  - path: .devtools/components/modules/skills.md
    sha256: c7c01d0e05a54d5672865cae4359e079e0fe38f9d2e01199275c6de45618dbdd
  - path: .devtools/components/receipts/28f2f6440b744acb8e4c27968fd750a7.json
    sha256: e81762216865dca0d8ab41172e7d28a7b761d60e95b7ddc1cf214065d11eac05
  - path: .devtools/components/receipts/3123aac4c13f48cea2c60d79e4a7ae88.json
    sha256: 5a4650bb1b2e65bc903b0a77c171e63f6c792ac80b221fc5670707d83af16680
  - path: .devtools/components/receipts/48b57fa72f574c199e6dda03ffd51d9e.json
    sha256: abc7e4aa6f6ac76b7fe0d6bb7a94c48547c4ab01bfde87e1b3c662d1e7754b96
  - path: .devtools/components/receipts/54e4da3a143c4a0aabc6033f1ad3a806.json
    sha256: a38b23500887964f3a002c844f7b9946f4f5e55f5f6399fecddf3cabd31beab5
  - path: .devtools/components/receipts/617779e509944fd4b10bd51f1313c4b9.json
    sha256: 755f81185ff7bad28e159f4880e0599ae6cc2e302228eb98b453391bcd5ce30c
  - path: .devtools/components/receipts/aa899332ecc447d3ba2f9ff274183758.json
    sha256: 5baf93cba029596752a988f21a97e77de37a3429dd0bf72bb6f39e1f677682cf
  - path: .devtools/components/receipts/c026f5901f5e476cb4024a73b8b3fb21.json
    sha256: 8b50377ce9a6ca282b225467d0d5abb7baee440480828428e3ac2a830aae857d
  - path: .devtools/components/receipts/d3f271efdc7e46b292e66cc540552d6f.json
    sha256: c484c29daaec1ba6c3b74333a5e69bd716e907efa5ed66d965a7d2a627d61f02
  - path: .devtools/reach-evidence.json
    sha256: b7ee544df948e9df974aaa60de0c0e7d537981a9d79fe9802eb93aab244baa52
  - path: .planning/milestones/unattended-phase-progress/001-plan.md
    sha256: a251633a53ea360c4c08bd88794344f3feb4bacabc6917453714b10bdd0a0d43
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-3/admission.json
    sha256: 4cf86d0bb0d0f97cdebd47c8268c85c1101a68e909a78cb581897de2405d6d2e
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-3/gates.md
    sha256: fd0742d0be3537b5ffc086b16305b1843950a82da1f19e1a65d33a5c58f0ce42
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-3/reach-initial.json
    sha256: 942f94dbeb3186615a7de8b24e0108a8687213bc9c7159f647b6bc46b448c06e
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-3/reach-repair-initial.json
    sha256: 93220d0891e4de8fc30bd5a0c1e955e1d7b299e9e32dc98a2b3e61959bf891ed
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-3/reach-reviewed.json
    sha256: dcc309b0fd7eb5ea8b0d9c3565496c9a37d5937c9eeb3a6b37f84f75f3f47654
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-3/reach.json
    sha256: bd2e8a1a6ffdb414c68633801f1c9492ac62fdb416c5e7f1cca7562f40b0ceff
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-3/readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-3/reuse.json
    sha256: 88deb7f3d6ea700ef9015116a20dd34ccded7af7c2fcb00c1a06b157f2190e9f
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-3/turns.md
    sha256: 6a27b555ee60bff5317540c35b8cf5d77418a44dfb19ae6dac80b2296f1688a2
  - path: .planning/milestones/unattended-phase-progress/notes/auto-intake.md
    sha256: f6cdb32cb804717c7a438524a54ace6e291528a1d9eefa56ad6844ddf65e88de
  - path: .planning/milestones/unattended-phase-progress/notes/phase-3-REACH-START.json
    sha256: 53d51826cd7d4c992496de7be3a028154a4042c7bbccba5b62254305163cea56
  - path: .planning/milestones/unattended-phase-progress/notes/phase-3-corpus/README.md
    sha256: 6672075d54afbbdbecf17c5fba2470eb3d0333900e2e15e23320bc734269e928
  - path: .planning/milestones/unattended-phase-progress/notes/phase-3-ruling.md
    sha256: 3114054edcf5a29f4c06cafebce20ac83e9ddac9a29911c8bb6562dc0f57109a
  - path: .planning/milestones/unattended-phase-progress/notes/phase-3-spec.md
    sha256: 812097a7cdcaf5409b8a8dff9ea8769b8508fb87ae0c601c2d69fe41fd9c7713
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 9c7216c62f216712c4923e177c2a1da8a320399f661b059e1a11a36a95a41589
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 99a10512fe616ac40b217fd24af783140d38e6bee2a6b9fafb9aaa6151ffb2db
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-3-r1/brief.json
    sha256: bdfadbd7be46f75e6eb7f568f94dcf3c0b6d69a1adeb96a4a26fbc9d58e82093
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-3-r1/diff.patch
    sha256: 69c28e7fd42ca17901ab105a000da9a9390e5ea0356a469ec26aa8cb0ed9aab8
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-3-r1/review.md
    sha256: c93b7fe6102dfde5613ed48c4ed8d6c5e773e4645eebc353872efcb8626f4426
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-3-r1/run.json
    sha256: 1238671d3cc4170d96bd1e7203ff7ebc84f23640cbe5139aaa056a2c271b2928
  - path: .planning/milestones/unattended-phase-progress/notes/unattended-phase-progress-plan.md
    sha256: bc83a15fa300bef494bc3bb1456b34fcc16ce750ab68b84e171b02b9fa21c234
  - path: README.md
    sha256: 3b8bdd94947a312c5b9e8077361e50fca8f5afff26e6ce4147d8c8804bebc969
  - path: devtools/PLUGIN_VERSION
    sha256: f2b441d0c9b7b81e8d9385e7e89ede33d7521583579dcb7b42fa366fd49758ab
  - path: devtools/ci_local.sh
    sha256: 278dd4cb438f0dde392d7ffdfaa990bc5e8fa05d074c81a866053925d5610d79
  - path: devtools/plugin_parity.py
    sha256: 522c09d233c1795608bc3c37d5c114ca5492fe514e7a87b58f7dffd23e897489
  - path: devtools/release_plugins.py
    sha256: bf65f7a4e7e584513aa901d0356241ab49c24d66ca324ebca09783e6527fdf0b
  - path: docs/coders.html
    sha256: e0d464589b5d7d51c0669cd583db840607de7a25d76df247f312eb1eee47d121
  - path: docs/milestone.html
    sha256: 7a1119b46e1b8a86ca6a1a962bc510c7dbd33d75d17f49b490f1ad1725cdea94
  - path: docs/phase.html
    sha256: 03c0368cab0cce039c967e093fc4644ceb16b11cc35511b432067e7fe362891a
  - path: docs/token-accounting.html
    sha256: cc7aff91665904026a2dec0979f2a9774f9cf5af861703d93cd10948a7eebbe4
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 5205c619fe0543995ccdaa089e51609021d17d186eb583b96f68ae93b1dda5f7
  - path: plugins/dvtm/skills/coders/SKILL.md
    sha256: 6e29b814847e0f05e405e6e6ae5ee543868d34a9b8e28c98cd43746c239035c1
  - path: plugins/dvtm/skills/coders/scripts/usage_controller.py
    sha256: 8694ae7c511e20104eacc7e1ce86a9dce39f300dcbc727f8599422b3eb5013d3
  - path: plugins/dvtm/skills/dev-handoff/references/handoff.md
    sha256: be43601e4a1b8c29bb01e6489fcb402aa8e04a981687af6f7db706addeb4ae26
  - path: plugins/dvtm/skills/process-milestone/SKILL.md
    sha256: 1dd2d89dbe361a0901ba2c1d8dde3d2f2e331c882621e62756c58999c313da84
  - path: plugins/dvtm/skills/process-milestone-phase/SKILL.md
    sha256: f328722a4707eeefeee9b5ac9a49927cf3881228f2f5fff53106018804278c88
  - path: plugins/dvtm/skills/process-milestone-phase/references/verification-selection.md
    sha256: 140a298778c977a90262e86e97833356994a32d3855357dfe700a4bc7e5e6ca6
  - path: plugins/dvtm/skills/process-phase/references/verification-selection.md
    sha256: 140a298778c977a90262e86e97833356994a32d3855357dfe700a4bc7e5e6ca6
  - path: plugins/dvtm/skills/process-phase/references/verify.md
    sha256: 88f7106a04d91cfa212854417a228151081c02b4e7b5da537005664d7484359b
  - path: plugins/dvtm/skills/process-roadmap-phase/SKILL.md
    sha256: a2db67ca9964103343ff583d34d5d352105d61815077294192ff39f46e06f3af
  - path: plugins/dvtm/skills/process-roadmap-phase/references/verify.md
    sha256: 88f7106a04d91cfa212854417a228151081c02b4e7b5da537005664d7484359b
  - path: plugins/dvtm/skills/start-milestone/SKILL.md
    sha256: d557feffcf4d2b977434790a69885949a1aa41be0de6f7c7df57fb8aaeafeacd
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: 2e8c3d5efa428a0dbf3221ef05e96036b5f037f753f795a56ef60853479fd63d
  - path: plugins/dvtp/skills/coders/SKILL.md
    sha256: 549d463d4bdceb2f1b340856444f79f8e678052a285e668b4f0e17600f05a2d8
  - path: plugins/dvtp/skills/coders/scripts/usage_controller.py
    sha256: 8694ae7c511e20104eacc7e1ce86a9dce39f300dcbc727f8599422b3eb5013d3
  - path: plugins/dvtp/skills/dev-handoff/references/handoff.md
    sha256: be43601e4a1b8c29bb01e6489fcb402aa8e04a981687af6f7db706addeb4ae26
  - path: plugins/dvtp/skills/process-milestone/SKILL.md
    sha256: be64d1213b55f671326e5c5e07c0a51996bcde3526e784d24693640671c81e28
  - path: plugins/dvtp/skills/process-milestone-phase/SKILL.md
    sha256: 1823334c26b587eaa81d204f1adfe84ef6589252eaae90566c72d745cde8f092
  - path: plugins/dvtp/skills/process-milestone-phase/references/verification-selection.md
    sha256: 140a298778c977a90262e86e97833356994a32d3855357dfe700a4bc7e5e6ca6
  - path: plugins/dvtp/skills/process-phase/references/verification-selection.md
    sha256: 140a298778c977a90262e86e97833356994a32d3855357dfe700a4bc7e5e6ca6
  - path: plugins/dvtp/skills/process-phase/references/verify.md
    sha256: 3aba2e039daa8039ca75ac01635f7c0583b05a428e87bb2ae410fdcb24c53b39
  - path: plugins/dvtp/skills/process-roadmap-phase/SKILL.md
    sha256: 64026963c9b3628f8fbce335cdf055da9bd9c8aaf994932a5705ead72cb2ddd9
  - path: plugins/dvtp/skills/process-roadmap-phase/references/verify.md
    sha256: 3aba2e039daa8039ca75ac01635f7c0583b05a428e87bb2ae410fdcb24c53b39
  - path: plugins/dvtp/skills/start-milestone/SKILL.md
    sha256: dc5b2f9673deb323b6864449ed7faa8edf0807b31ae44a14215d504d8d8a7f90
  - path: skills/coders/SKILL.md
    sha256: ea81e35e6dfcb29ccbc55561c07e59503109162b143fabc004f6470b092d6f26
  - path: skills/coders/scripts/usage_controller.py
    sha256: 8694ae7c511e20104eacc7e1ce86a9dce39f300dcbc727f8599422b3eb5013d3
  - path: skills/dev-handoff/references/handoff.md
    sha256: d55f6ffbd988dd9342a29138a089778091340cd2ec896235665a981dd49b2125
  - path: skills/milestone/process-milestone/SKILL.md
    sha256: 0271648e73d3bf8e8517b6cee818436e2069143a41abd737a763b472b2794d16
  - path: skills/milestone/process-phase/SKILL.md
    sha256: 49052bc2f8a9ab0e712c423d516b3e7521ed93e7e23d3097a5b54e42b3b23488
  - path: skills/milestone/process-phase/references/verification-selection.md
    sha256: 129dcd082101ea223b2378411c22681d89ef380a90764068bb43f08e297f3439
  - path: skills/milestone/start-milestone/SKILL.md
    sha256: 729d15fde370f4b53e93fdcc48194f4932e942fbf60ef69d60903ffac5ce659e
  - path: skills/phase/process-phase/SKILL.md
    sha256: 0ace1f1d27c33a605d1902899339270e05fa49364d96e12be61283d0b1d63f23
  - path: skills/phase/process-phase/references/verify.md
    sha256: 12a0400c08e5b09feeae8bd41a3f1d7f41be499eeeb48fc5ede07414c3f28bd1
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 982de10c89c65c8cb14680d260944da29f973b490848ebfa130820768e777eb5
  - path: tests/test_plugin_parity.py
    sha256: d262d9b0e3c7be25d2329965f5c2a205d8c4b89f1b4d7536e856a57cc12db4ad
  - path: tests/test_usage_progress.py
    sha256: 4abea8d72a5a81d93f5860b309408c9b732b750ecde19f65db6180bc6b2c6f1a
---

# Claim

The installed `advance(route, selection, supervisor)` orders each authorized effect after the measured driver stops. Focused tests established two dependent phases and a distinct close, one direct phase, and single-phase roadmaps with and without capture. Each final selected gate exited 0. The two installed live journeys remain necessary.

## What shipped

- **3A.** The trusted application supplies the confirmed route, ordered plan and seven workflow callbacks. The installed loop selects eligible work, calls drive and independently checks the new reservation, exact completed run, unit and coverage. It verifies the private result again at attestation and record boundaries. Application decisions are read at each effect. Phase commits and verified receipts precede successor dispatch. Exit gates, separate close review, sweep, ruling and close remain distinct. Both the native verification path and ordinary milestone records have focused coverage.
- **3B.** An explicit full roadmap identifier fixes one unit. The capture binding uses the full identifier after roadmap. and its padded major after phase-. The installed controls exercise both harnesses with no capture, a final regression, local close and revocation. Unselected capture incurs no launch. A direct milestone phase ends at its own receipt. No implicit next roadmap approval.
- **3C.** Manual operation, a new approval requirement, an unconfirmed provider, missing reviewer, revoked scope, changed checkpoint, failed gate or unverified completion cannot be inferred away from delegated approval. The host must verify each. Repaired the positive-return path for outstanding findings. The scoped repair branch requires measured work on measured routes, affected gates and a fresh result. The owner’s current route uses Gemini 4 Neon, with no change to client settings.
- **T01–10.** The 69 new cases exited 1 against the earlier implementation. A second set of 14 cases exercised host mutation, missing receipts, remaining capacity and ordinary records. In independent copies of the first implementation, removing wake-up or inserting a prompt broke the exact two-phase sequence. Replacing the private recheck with an unconditional return failed all eleven corrupted-result cases. The phase 1 F3 guidance now explicitly distinguishes manual freshness from an unattended refusal. A native hook cannot start a successor.
- **Paired delivery.** The source skills, hand-off and verification references, installed paths, README and four site pages agree. All 90 local references resolved. Both caller pins moved with the new independent expectations. Each standalone installation exercises a success and refusal on both clients, including an opposite-provider refusal in the repair. No added export, implicit invocation or transitional mapping. Offline parity reported 8 solo, 12 dual, 177 paths, 43 executable pairs and zero skipped. Reviewed 0.2.19, repaired 0.2.20. No release action.
- **Index and checks.** Retained separate receipts for the controller, phase progression, route and review, and parity probes. The index and changed check exited 0 with no outstanding rereads. Reject the suggested ignored-file helper for check_behavior. Inventorying ignored files cannot validate a release probe's success. GND required four cumulative replays on each revision and no new local comparison. The verification-only rows were committed after review. They were outside the independent packet. The staged product probes exercised the observations directly.

## Review and measurement

The [independent review](notes/reviews/phase-3-r1/review.md) ran under agy with the reported model gemini-4-neon-high, high effort and sandbox. It returned CHANGES_REQUESTED. The supervisor verified all 69 listed file hashes. The reviewer reported truncation inside the dvtp portion of the diff. It could inspect the controller changes but could not inspect all remaining files, recompute the pins or run commands. Treat the opinion as partial. No claim of complete independent coverage. The single authorized round is spent.

All four findings were reproduced against 772baf59. The permissive host continued from review through close with unresolved work. A wrong installed provider and unknown input keys also reached local close. A refused reconciliation after two successful phases named the last completion. The [ledger](notes/reviews/phase-3-r1/FINDINGS.md) records classification and the repair. All 34 additional cases exited 1 on 772baf59, and the repaired controls enforce the pending decision. No second opinion on repaired bytes.

The development supervisor matched three separate turns with 60, 52 and 61 observations, all with zero reported coverage issues. After the third phase the reconciled driver counter is 16 of 30 and the independent reviewer counter is 4 of 14. The remaining limits exactly cover the two phase 4 development turns, two six-turn installations and ten required reviews. No optional repeats.

## Refuted premises

A host acknowledgement of an independent review does not establish that all findings requiring repair are closed. This contradicted the first implementation. See [F1](notes/reviews/phase-3-r1/FINDINGS.md). The plan already requires current authority and completion evidence. No change to the approved objective.

Two timing assumptions failed on the first staged revision. The offline subprocess exceeded 120 seconds in parallel while the separate paired gate exited 0 in 144 seconds. The controller's one-second full-pipe test returned a generic refusal in place of its deadline message. The unchanged full files then exited 0, including 125 parity tests and 128 controller tests. Three individual deadline repetitions also exited 0. No timeout was lengthened. The specific cause of the generic message remains unconfirmed.

## Refactoring review

Executed. Separate route, provider, selection and proof functions isolate checks from ordering. The workflow coordinator reuses the existing launch ledger and capture implementation. A repeated state check around receipts catches a changed host checkpoint. Keep protocol and execution separate. The controller now has 1,054 lines. The integration file has 658. The final generated diff across both installations adds 762 lines and removes 48. A new shared module would require another installed executable contract. Reconsider that split if another driver implementation is selected. No required refactoring deferred.

## Boundary

The trusted application supplies live decisions, project operations, reconciled state, durable receipts and serialization. The controller cannot infer these from a recorded permission. The tested measured adapter drives Codex CLI 0.177.4. Both clients retain ordinary unmeasured roadmap operation. The independent review was limited by packet truncation. No live multi-phase claim, broad local suite, publication or merge.

## Open questions

- Can each isolated installation actually close a two-phase milestone and a measured roadmap with the observed edit, recovery and review counts and no owner prompts? Phase 4 owns the live results.

## Gate output (verbatim)

[Commands, exits and retained output](evidence/phase-3/gates.md) include red attempts and the focused selection. The [measured turns](evidence/phase-3/turns.md) identify the redactions. The [independent review](notes/reviews/phase-3-r1/review.md) and [ledger](notes/reviews/phase-3-r1/FINDINGS.md) retain the opinion and dispositions. P denotes the installed dvtm 0.2.14 root.

    $P/bin/dvt-python $P/skills/process-phase/scripts/review_tool.py run .planning/milestones/unattended-phase-progress/notes/reviews/phase-3-r1 --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $P/bin/dvt-python $P/skills/coders/scripts/coders_tool.py check --base 11038456b374ed1d78d9d52e32abd13b5829d94b --pending <message>
    check: 3 commit(s) checked after 11038456b374ed1d78d9d52e32abd13b5829d94b, 0 refused
    exit 0
