---
milestone: unattended-phase-progress
station: "phase-2"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-14
gates:
  - command: "$P/bin/dvt-python $P/skills/components/scripts/ontology_admission.py --root . start --kind phase --target unattended-phase-progress/phase-02"
    exit: 0
    output: "{\"action\": \"start\", \"grace\": {\"owner\": \"vasiloglou\", \"reason\": \"Owner disabled component ownership approvals for dev-tools. See issue #126.\", \"valid_until\": \"9999-12-31\"}, \"id\": \"952182f3413a80e18213de008e44f54c40cb7b51f8b9983d9f9d89a4530a4e30\", \"kind\": \"phase\", \"policy_sha256\": \"5b69cd882a75a86f606107052b3d7d3f14d4230d45e31fcf73cc0f796c12383e\", \"receipt_sha256\": \"6e111e1a2f44b254c8c8fc6e014dc867aad0e522468a79a8b2d35c41d37ea0f5\", \"status\": \"admitted\", \"target\": \"unattended-phase-progress/phase-02\"}"
  - command: "$P/bin/dvt-python $P/skills/workflow-routing/scripts/setup.py resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "$P/bin/dvt-python $P/skills/components/scripts/ontology_admission.py --root . start --kind phase --target unattended-phase-progress/phase-02"
    exit: 0
    output: "{\"action\": \"start\", \"current_grace\": {\"owner\": \"vasiloglou\", \"reason\": \"Owner disabled component ownership approvals for dev-tools. See issue #126.\", \"valid_until\": \"9999-12-31\"}, \"current_receipt_sha256\": \"6e111e1a2f44b254c8c8fc6e014dc867aad0e522468a79a8b2d35c41d37ea0f5\", \"grace\": {\"owner\": \"vasiloglou\", \"reason\": \"Owner disabled component ownership approvals for dev-tools. See issue #126.\", \"valid_until\": \"9999-12-31\"}, \"id\": \"952182f3413a80e18213de008e44f54c40cb7b51f8b9983d9f9d89a4530a4e30\", \"kind\": \"phase\", \"policy_sha256\": \"5b69cd882a75a86f606107052b3d7d3f14d4230d45e31fcf73cc0f796c12383e\", \"receipt_sha256\": \"6e111e1a2f44b254c8c8fc6e014dc867aad0e522468a79a8b2d35c41d37ea0f5\", \"reuse\": true, \"status\": \"admitted\", \"target\": \"unattended-phase-progress/phase-02\"}"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/install.py --phase-readiness --root . --target origin/main"
    exit: 0
    output: "{\"hook\": {\"state\": \"managed\", \"detail\": \"active\", \"fix\": \"\"}, \"checks\": {\"index\": {\"configured\": true, \"installed\": true}, \"project_rules\": {\"configured\": false, \"installed\": true}}, \"reachability\": {\"state\": \"enabled\", \"source\": \"f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\", \"detail\": \"reachability: enabled in f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\"}}"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py begin --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-2-REACH-START.json"
    exit: 0
    output: "{\"base\": \"f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\", \"start\": \"fd8a6fca2d442a065f90543ef384337f6e5dad07\", \"target\": \"origin/main\", \"target_sha\": \"f1b498de7c8d80d83f45ecbb13eaf9a70c10c516\", \"version\": 1}"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_plugin_parity.py -k 'test_usage_controller or t10_controller' -q --tb=line"
    exit: 1
    output: "80 failed, 108 deselected in 14.54s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py -k 'paired_catalog or the_plugins_are_what_a_build_writes or scripts_are_copied_byte_for_byte_with_their_mode or parity_frozen_inventory or parity_baseline or parity_paired_addition' -q"
    exit: 0
    output: "11 passed, 176 deselected in 15.42s"
  - command: "python -E -s -B <candidate>/usage_controller.py inspect --repo B --client codex (from A)"
    exit: 1
    output: "Checkout mismatch. Reopen the target checkout."
  - command: "python -E -s -B <candidate>/usage_controller.py inspect --repo . --client codex (from B)"
    exit: 0
    output: "Codex checkout available. Qualification pending."
  - command: "python -I -B <private>/pilot-run.py 1 <initial-adapter-sha256>"
    exit: 1
    output: "qualification pending Blocked"
  - command: "python -I -B <private>/inspect-pilot.py"
    exit: 0
    output: "turns dispatched 0"
  - command: "python -I -B <private>/inspect-config.py"
    exit: 1
    output: "usage_controller.Blocked: App Server refused the requested operation."
  - command: "python -I -B <private>/inspect-isolation.py"
    exit: 0
    output: "turns dispatched 0"
  - command: "python -I -B <private>/pilot-run.py 2 b215f1cb8d8d3ade3770079139dba97fe400f0e03c00ffc6f1148e01b7c2c3c0"
    exit: 0
    output: "verified target, unchanged original and check exit 0"
  - command: "python3 -B check.py"
    exit: 0
    output: "marker verified"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -q"
    exit: 0
    output: "145 passed in 286.41s (0:04:46)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k verified_native -q"
    exit: 0
    output: "26 passed, 599 deselected in 953.26s (0:15:53)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q"
    exit: 0
    output: "115 passed in 1170.78s (0:19:30)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 177 paths, 43 executable pairs, 0 skipped, sha256=6736206c9db942a1748ec1a01de49b10b714b3ce18a5a52c1ef6f0d3007d81ce"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py tests/test_release_plugins.py -k parity_behavior -q"
    exit: 0
    output: "24 passed, 47 deselected in 496.86s (0:08:16)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py -q"
    exit: 0
    output: "103 passed in 145.41s (0:02:25)"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-2-REACH-START.json --summary --output <private>/reach2.json"
    exit: 1
    output: "adf30a90fbc08e7ebe0149489658bd74222e8fa54a0487409982fe5800596f52 devtools/release_plugins.py supply a disposition and replay scenario"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-2-REACH-START.json --summary --output <private>/reach2.json"
    exit: 0
    output: "enforced local: 3 obligations, 0 missing"
  - command: "$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base fd8a6fca2d442a065f90543ef384337f6e5dad07 --strict"
    exit: 0
    output: "changed against fd8a6fca2d442a065f90543ef384337f6e5dad07 (fd8a6fc): 44 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py -k 'test_review_' -q --tb=line"
    exit: 1
    output: "25 failed, 103 deselected in 44.31s"
  - command: "python -E -s -B <candidate>/usage_controller.py inspect --repo B --client codex (from A)"
    exit: 1
    output: "Checkout mismatch. Change directory to the target checkout root."
  - command: "python -E -s -B <candidate>/usage_controller.py inspect --repo . --client codex (from B)"
    exit: 0
    output: "Codex checkout available. Qualification pending."
  - command: "python -I -B <private>/pilot-repeat.py 3 e486dc4db98973aa4c04b5035b9bc03a42e4a4175a39ebba28bb71cf177629b0"
    exit: 0
    output: "verified target, unchanged original and check exit 0"
  - command: "python3 -B check.py"
    exit: 0
    output: "marker verified"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-2-REACH-START.json --summary --output <private>/reach2.json"
    exit: 1
    output: "a762dc363f24b7bc3846f4d1e8e7a055afe3d348fba71e2c829f699b5b964287 devtools/release_plugins.py supply a disposition and replay scenario"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -q"
    exit: 0
    output: "145 passed in 282.49s (0:04:42)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k verified_native -q"
    exit: 0
    output: "26 passed, 599 deselected in 973.83s (0:16:13)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q"
    exit: 0
    output: "115 passed in 1789.80s (0:29:49)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 177 paths, 43 executable pairs, 0 skipped, sha256=56977b514f317fd8e41493af078bbd72b45afcbede44559fd367c1db3febae86"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py tests/test_release_plugins.py -k parity_behavior -q"
    exit: 0
    output: "24 passed, 47 deselected in 714.74s (0:11:54)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py -q"
    exit: 0
    output: "128 passed in 299.72s (0:04:59)"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-2-REACH-START.json --summary --output <private>/reach2.json"
    exit: 0
    output: "enforced local: 3 obligations, 0 missing"
  - command: "$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base fd8a6fca2d442a065f90543ef384337f6e5dad07 --strict"
    exit: 0
    output: "changed against fd8a6fca2d442a065f90543ef384337f6e5dad07 (fd8a6fc): 57 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-2"
    exit: 0
    output: "arm exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-2 --harness codex --session <driver>"
    exit: 0
    output: "entry exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-2 --harness codex --session <driver> --completed <entry>"
    exit: 0
    output: "completion exited 0 observations 29 tokens {'fresh_input': {'known': 42079, 'unknown_rows': 0}, 'cache_read': {'known': 1712640, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 18011, 'unknown_rows': 0}, 'reasoning_output': {'known': 6066, 'unknown_rows': 0}} issues {}"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-2"
    exit: 0
    output: "arm exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-2 --harness codex --session <driver>"
    exit: 0
    output: "entry exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-2 --harness codex --session <driver> --completed <entry>"
    exit: 0
    output: "completion exited 0 observations 73 tokens {'fresh_input': {'known': 102525, 'unknown_rows': 0}, 'cache_read': {'known': 8236544, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 47244, 'unknown_rows': 0}, 'reasoning_output': {'known': 25920, 'unknown_rows': 0}} issues {}"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-2"
    exit: 0
    output: "arm exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-2 --harness codex --session <driver>"
    exit: 0
    output: "entry exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-2 --harness codex --session <driver> --completed <entry>"
    exit: 0
    output: "completion exited 0 observations 32 tokens {'fresh_input': {'known': 56789, 'unknown_rows': 0}, 'cache_read': {'known': 1904000, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 12483, 'unknown_rows': 0}, 'reasoning_output': {'known': 3782, 'unknown_rows': 0}} issues {}"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-2"
    exit: 0
    output: "arm exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-2 --harness codex --session <driver>"
    exit: 0
    output: "entry exited 0"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-2 --harness codex --session <driver> --completed <entry>"
    exit: 0
    output: "completion exited 0 observations 85 tokens {'fresh_input': {'known': 92922, 'unknown_rows': 0}, 'cache_read': {'known': 8994176, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 47504, 'unknown_rows': 0}, 'reasoning_output': {'known': 26358, 'unknown_rows': 0}} issues {}"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py -k 'paired_catalog or the_plugins_are_what_a_build_writes or scripts_are_copied_byte_for_byte_with_their_mode or parity_frozen_inventory or parity_baseline or parity_paired_addition' -q"
    exit: 0
    output: "11 passed, 176 deselected in 86.49s (0:01:26)"
  - command: "$P/bin/dvt-python $P/skills/process-phase/scripts/review_tool.py run .planning/milestones/unattended-phase-progress/notes/reviews/phase-2-r1 --reviewer claude --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/coders_tool.py check --base fd8a6fca2d442a065f90543ef384337f6e5dad07 --pending <message>"
    exit: 0
    output: "check: 3 commit(s) checked after fd8a6fca2d442a065f90543ef384337f6e5dad07, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered close record reaches main"
  reason: "Focused gates cover changed behavior during each phase."
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: ee7adafa7ccc91045b1020dd03b904ca9dd6e53696fde58de8a311bb26185ecf
  - path: .devtools/components/decisions/6f23ee24377a4ac888fde8211d143e37.json
    sha256: efaf0ea57051e559072545108b6d53cb51aae17319b73fae691a3f9989f8a11c
  - path: .devtools/components/decisions/ad88d2ad45b748969a64331fab9bc386.json
    sha256: fe90eca955d30becff7e3054768e0f0c8931e91cd1cdaf8a5cdd7372eab51003
  - path: .devtools/components/decisions/bae140ca40184bfaa2b77b9069710d46.json
    sha256: 1baf790ed06252841963fea393d8f8c4abeddd9f052bd08c85828af98ab3a26a
  - path: .devtools/components/decisions/cd2ef8e1e2d4427b857b596f6f378365.json
    sha256: 05a7e6610c95142b9931244f669c0fb2dee10da058b17f03f696ce2940e8e385
  - path: .devtools/components/graph.md
    sha256: f4e92643c2a8a04aabbe4692cfaae6fc761facb10a2611f8a0a1af3e122d2876
  - path: .devtools/components/modules/_root.md
    sha256: a622295eb87fdff36e1247cdbeeee9b1efa3b91d3d81db50bcb435a753929b21
  - path: .devtools/components/modules/skills.md
    sha256: a714c50e85beb196a6a92e8bf0be72c31091068d083beee71038ea441b1a0818
  - path: .devtools/components/receipts/477295cf2f5a48beb3429d95de7524b3.json
    sha256: 0a7dc5f9efda08ced5feb6477cbb24464b1d22807da1fa37aee24d250078c069
  - path: .devtools/components/receipts/4b93fa50664b4959a002896b31e85c1e.json
    sha256: 68d62c6c54cf56418a33c1e7974ac9c7b95cb0a0b0910b089337e190eacc2f6d
  - path: .devtools/components/receipts/6269c03cb4104229b0c07fa7a9f352dc.json
    sha256: 7ac125a2f64e70bba4c4138bf4969365b0d6875b42002b7f78fda25db8221cd3
  - path: .devtools/components/receipts/80adaa24553f449086e3657d730bd386.json
    sha256: 66454824f81b78883e46f0cd32fffbde1992508a32926ed097ffd5d8c3630500
  - path: .devtools/components/receipts/b3420c56c784465492c1cd279d273f99.json
    sha256: 49d233805e5cbc3c792ad1cc80b231b806ef33e4890e7f909d327feaa19d98b1
  - path: .devtools/components/receipts/d5060a67fa4b46298cf94f03a2391a54.json
    sha256: ec2a1e91c4238afde123aff8b73605870640f20e0f5d14c5c51fc1449cf38a73
  - path: .devtools/components/receipts/ea2b0576feef43c094651ff460c8bd0a.json
    sha256: 3a0d005ae8f7d42bb6cf92f6f00610ba8b94b44074af3829638d43a1bec5eb2d
  - path: .devtools/components/receipts/f2057af75e0044f2b9b044535abe6201.json
    sha256: 1a4e646c9604adfd4527445e2b0f96276e48181a65a52c58249dd8187e2749ef
  - path: .devtools/reach-evidence.json
    sha256: b63c50f372062e5d97ef099d5c619c21ccc18677f80e1134db5666a64ce2ee2b
  - path: .planning/milestones/unattended-phase-progress/001-plan.md
    sha256: a251633a53ea360c4c08bd88794344f3feb4bacabc6917453714b10bdd0a0d43
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-2/admission.json
    sha256: dedb31b8ee85c87ee064c42ab5df172b88342e4fde03889b11db2bddfccf5b26
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-2/gates.md
    sha256: a0c444ff2187ee7a70d6ce05fce613b3cc3ae145af6e38e88915fabafcbfd7de
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-2/pilot-repair.md
    sha256: 10482f4ca8fe580afa9f5c28daaefb5c246d24ad217a5cde334f87f832af6d1f
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-2/pilot.md
    sha256: 052f7e1bc4edbf11a7f1ffe43b66c015be713adce5039c25a9cb7f5c30e2d861
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-2/reach-initial.json
    sha256: 2a09135a3ffc523ddb2fe3a1b8948421f4acf8a6de27014d9cf563cc980b5d94
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-2/reach-repair-initial.json
    sha256: 0fb144c4dca92c8bcdd5e7b83fb4f457e42a88452c9b06e8d4fbb1419aa2aa23
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-2/reach-reviewed.json
    sha256: e69511c1a1fc9560a988bcd46e3a1e54ddcf74342b577611685082e8f802b5ce
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-2/reach.json
    sha256: 22a33b054a11e13f6a0797dbaa7b93d6e7b0725eebc2b5e84204f7831858d215
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-2/readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-2/reuse.json
    sha256: 7f1049d8c4fcc40950594bb29a4a2f3ac02fc3dcc2ac9cdce68efdcdc2cfdb57
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-2/turns.md
    sha256: 0d3e735f8564f3e5471c89fceaf714f7f66e5853fd0121695a097bb3d67431dc
  - path: .planning/milestones/unattended-phase-progress/notes/auto-intake.md
    sha256: 01d77bb1dd14b3fd98266bb928a3b208655fbf9cb75dfa661e8440161b523a39
  - path: .planning/milestones/unattended-phase-progress/notes/phase-2-REACH-START.json
    sha256: 135bcc6436cb2596bc592d51d2125260e90746accede071d768aa84fd0a46510
  - path: .planning/milestones/unattended-phase-progress/notes/phase-2-corpus/README.md
    sha256: ac0f476da27bfacdca17850e7089db38b45f69956a2a59c16b9a561811e485f2
  - path: .planning/milestones/unattended-phase-progress/notes/phase-2-ruling.md
    sha256: 7a318807f3a9d7af453be9d99b236ddaa79e98201f0ef1ebee46565fb114e53b
  - path: .planning/milestones/unattended-phase-progress/notes/phase-2-spec.md
    sha256: 8b3b9695f972bed193dc6f5ee9050ba23a479221996fc36f287b76546918a9ca
  - path: .planning/milestones/unattended-phase-progress/notes/reviewer-selection.md
    sha256: cd84c5c77e4c5d45b4463bfb71cf12ad3a6836e7a38799721a5fbcb6c1f19450
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-2-r1/BRIEF.md
    sha256: ccd1f824f1bf6367bd3dd54d8c9c5bd4b200460089b8128a50a0e6ccc9907bb8
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 37f2a0db8c2a5eca2691bf645a4de4b0a91bd5ec771de8fa4058d826a98f8f0f
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-2-r1/brief.json
    sha256: 99fabe64becf1e9198eab8c79579727c82a3e9faed186c0b5feffefee31d4c63
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-2-r1/diff.patch
    sha256: 3e8a1740be6a757f53939b5090215837ed00286143179d2d389d2be7892fdf5a
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-2-r1/review.md
    sha256: d23c92caa03096c4a1b99bb080120a0832db3082b8e7f836dfe103f51832b902
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/phase-2-r1/run.json
    sha256: 80ee5411b7d305d5fe9580e4038ed7412a031194fd2b952e4178412ea2c3788f
  - path: .planning/milestones/unattended-phase-progress/notes/unattended-phase-progress-plan.md
    sha256: bc83a15fa300bef494bc3bb1456b34fcc16ce750ab68b84e171b02b9fa21c234
  - path: devtools/PLUGIN_VERSION
    sha256: 3fa69719d0146f620eac46461ac7f66c9113fcab8daf858dc7ac4a6dcc5f599d
  - path: devtools/ci_local.sh
    sha256: b169accd7bd9521a820087ffad029e041b8bbd9570996e100eda87db8ea5f57b
  - path: devtools/plugin_inventory.json
    sha256: 2ea18861bd11623639bc8eb1b49770af421b5c4f4407b4733760b82e00227d6c
  - path: devtools/plugin_parity.py
    sha256: 0e69ecd7f03f077f474657f1b97ad87761cf0a0f65712820b0a193805b01ce47
  - path: devtools/release_plugins.py
    sha256: 99cfd768725f666e55786f25ab6c05c5eededc20c4206c19def16e41854045d9
  - path: docs/coders.html
    sha256: 0aafeef8c8524083dbe2a2d4491ae1e07461ad7f5cd00ddbcc7c65ff1235c739
  - path: docs/token-accounting.html
    sha256: 3cba6137838ee78f9f0905f43cde05fcc4b881a1c22890eb76b3cd21f13442ca
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 4cf9d13308b2bb76e6c50e25d475f146275376ff01e3a250ab1638eb137594ee
  - path: plugins/dvtm/skills/coders/SKILL.md
    sha256: e1ee86f4ecf662f2fac0a1f1b2d87dbeff6ef87e7af044af5d12efb7f527a57c
  - path: plugins/dvtm/skills/coders/scripts/usage_controller.py
    sha256: e486dc4db98973aa4c04b5035b9bc03a42e4a4175a39ebba28bb71cf177629b0
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: 8d0e9d218bc6b7e4ee2d07838c27e66fbdde6151fb0f6ee81963125c26f5eb64
  - path: plugins/dvtp/skills/coders/SKILL.md
    sha256: c635271cde259ee7906d6733b436cd1cea8ec73e3ded5fa6d60784d37f9e4b8b
  - path: plugins/dvtp/skills/coders/scripts/usage_controller.py
    sha256: e486dc4db98973aa4c04b5035b9bc03a42e4a4175a39ebba28bb71cf177629b0
  - path: skills/coders/SKILL.md
    sha256: 0a85e20ccc5c2efa9edadebb0e2d6fd3da514d1aa594bb501990e5e7486b5c9b
  - path: skills/coders/scripts/usage_controller.py
    sha256: e486dc4db98973aa4c04b5035b9bc03a42e4a4175a39ebba28bb71cf177629b0
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: d3516e24bc5a5503fc23a1f4a11b7cd566830ed566a8d99270c34a6a0b7917f4
  - path: tests/test_plugin_parity.py
    sha256: fce00b20198b5f4979e30a8e2a437ab3db20be595423b9c53e63e44b83e40e72
  - path: tests/test_plugins.py
    sha256: 23f6d06cd68e9ca6cc62d9b073951bbed01329e594ab79f37e9925be795012ad
  - path: tests/test_release_plugins.py
    sha256: 9a16f6d3bf2add40b5bb67ecbfdb3954ec9edce40a8fa2af37a121d40658bd90
  - path: tests/test_usage_controller.py
    sha256: 54e35c62fa74191a3f95b2d6a5ab7ca2f6a7ec7e0814391c9c489af011b98d97
---

# Claim

The installed controller qualified and then completed a real, supervised edit in linked B with a matching observed stop and no intervening owner message. V1–V10 exited 0 on the repaired source. Ordinary milestone and roadmap dispatch still belong to phase 3.

## What shipped

- 2A. The shared usage_controller.py separates passive inspection from drive. The supervisor binds the exact root and branch, version, approved model, existing login, sandbox, single event source and limited effect before dispatch. It verifies the effective flags and tools on the actual thread. Inspection in A for B exited 1. In B it exited 0 with qualification still pending.
- 2B. The private ledger serializes runs, charges starts, preserves gaps and blocks uncertain effects. The supervisor supplies real current authorization separately. Explicit settlement after audit never refunds capacity or approves another turn. T02, T03, T06 and the successor cases covered denials, concurrency, requalification, settlement, changed ownership and recovery.
- 2C. Each run derives a fresh identity from the actual thread and turn. The read-only sandbox exposes an approved edit through a mediated function after entry and validation of a complete native header. Terminal verification checks the session, turn, trace and observation. The 25 review cases exited 1 on 0265a5d1 before repair. The repaired controller selection ran 128 tests. T11 exercised one real write in a disposable checkout twice, once before and once after the review repair.
- Delivery. The controller appears in both installations. The protected 168-path floor remains unchanged. The inventory and catalog add one approved path and one executable pair. The complete offline check reported 8 solo, 12 dual, 177 paths, 43 executable pairs and zero skipped. The new signal tests installed inspect success and refusal independently. Checked both generated skills, paths and pins, including both consumers. The coders and accounting pages document setup and recovery. The controller has 750 lines with 1,049 lines of direct tests. The generated copies added 1,730 lines over two commits. Reviewed version 0.2.17, repaired version 0.2.18. No tag.
- Search and index. Added the controller entry, updated coders and packaging relationships, reviewed release and parity descriptions. No outstanding strict reread. Reject the suggested handoff.notes reuse for check_behavior. Ignored-file inspection cannot verify a release command's evidence. GND required four cumulative and three local comparisons at each revision. The protected build replay covered the changed scope. CLI cases separately exercised the diagnostic, parity, count and refusal paths.

## Review and measurement

One reviewer is one reviewer. The Claude Code read-only review began before the owner switched future reviews to [Gemini 4 Neon](notes/reviewer-selection.md). It returned CHANGES_REQUESTED after checking the 47 hashes, the entry and terminal protocol, authority order, packaging and private data boundary. The reviewer ran the 103 then-current controller tests, focused parity tests, index, build and offline parity. It could not observe live App Server behavior or verify the private pilot. The review did not run all selected gates or cover the repaired bytes. No second round was authorized.

The supervisor reproduced all six findings. In particular, a second write in a newly nested repository succeeded before clearing the cache. The same input was then refused and the file preserved. The prior controller blocked recovery after a disconnect and after retargeting the executable. The replacement separates audited settlement from requalification and re-verification. Direct inspection now agrees with the checkout required by drive. The [ledger](notes/reviews/phase-2-r1/FINDINGS.md) lists the exact repair and controls.

The released driver controller verified four development turns, with 29, 73, 32 and 85 observations respectively and zero reported coverage issues. T11 used separate disposable journals and was never counted as development usage. The [first pilot](evidence/phase-2/pilot.md) and [repaired pilot](evidence/phase-2/pilot-repair.md) distinguish a refused qualification, no-turn diagnostics and successful measurements. There were three independent review launches through this phase. The active limit remains 14. There were 12 actual driver turns plus one refused qualification reservation. Three additional diagnostic sessions requested no turn. Their checks remain in the private log. Only confirmed zero-turn probes were classified separately.

## Refuted premises

A transcript path in a thread/start result is insufficient evidence that a file already exists. An empty MCP mapping does not necessarily disable inherited registrations. The initial pilot and its no-turn observations refuted both premises. See evidence/phase-2/pilot.md, SHA-256 052f7e1bc4edbf11a7f1ffe43b66c015be713adce5039c25a9cb7f5c30e2d861. Both claims were tested again before acceptance. The plan still requires an enforced boundary before the first write.

## Refactoring review

Executed. The turn controller isolates effective feature and server discovery, ownership checks, transcript readiness and ledger settlement. The parity helper reuses one installed probe harness for both the original capture test and the passive controller. The same regression and paired gates exercised the extracted code. The supervisor's scope check stays separate from the private ledger because a recorded reservation cannot grant user authority.

## Boundary

A journal can reveal a conflicting open run. It cannot prove that the current client can submit or stop a turn in the target worktree.

Only the tested Codex CLI and runtime configuration have live evidence. The calling supervisor must supply trusted current scope and accounting and explicitly verify an uncertain dispatch before settlement. No protection against a malicious local administrator or arbitrary rollback is claimed. The two-phase journey, selected roadmap and real interruption trial are outstanding. Archived summaries cannot authenticate the private traces. No broad local suite, hosted CI, release, merge or publication.

## Open questions

- Can the supervisor advance an eligible milestone after a worker ends while still enforcing a direct phase and roadmap boundary? Phase 3 owns that proof and the phase-1-r1 F3 guidance.
- Can each installed provider complete the two-phase journey, one measured roadmap phase and a real gap recovery? Phase 4 owns the remaining live proof.

## Gate output (verbatim)

[Commands, exits and retained output](evidence/phase-2/gates.md) include red attempts and the focused selection. The [measured turns](evidence/phase-2/turns.md) identify the redactions. The [independent review](notes/reviews/phase-2-r1/review.md) and [ledger](notes/reviews/phase-2-r1/FINDINGS.md) retain the opinion and dispositions. P denotes the installed dvtm 0.2.14 root.

    $P/bin/dvt-python $P/skills/process-phase/scripts/review_tool.py run .planning/milestones/unattended-phase-progress/notes/reviews/phase-2-r1 --reviewer claude --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $P/bin/dvt-python $P/skills/coders/scripts/coders_tool.py check --base fd8a6fca2d442a065f90543ef384337f6e5dad07 --pending <message>
    check: 3 commit(s) checked after fd8a6fca2d442a065f90543ef384337f6e5dad07, 0 refused
    exit 0
