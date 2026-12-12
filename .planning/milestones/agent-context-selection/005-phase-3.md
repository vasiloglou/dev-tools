---
milestone: agent-context-selection
station: phase-3
skill: "n/a -- repository development under dvtm:process-phase"
scope: phase-3
date: 2026-12-11
gates:
  - command: "ontology_admission.py --root . start --kind phase --target agent-context-selection/phase-03"
    exit: 3
  - command: "ontology_admission.py --root . start --kind phase --target agent-context-selection/phase-03"
    exit: 0
  - command: "install.py --phase-readiness --root . --target origin/main"
    exit: 0
  - command: "reach_gate.py begin --target origin/main --state .planning/milestones/agent-context-selection/notes/phase-3/reach-start.json"
    exit: 0
  - command: "usage_capture.py arm --repo . --journal <private> --milestone agent-context-selection --phase phase-3"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-3 --harness codex --session <private>"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-3 --harness codex --session <private> --completed <private>"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_agent_context_trial.py tests/test_agent_context.py -q"
    exit: 0
    output: "207 passed in 210.34s (0:03:30)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/agent-context-selection/notes/phase-3/reach-start.json --output .planning/milestones/agent-context-selection/notes/phase-3/reach-report.json --summary"
    exit: 0
  - command: "review_tool.py status .planning/milestones/agent-context-selection/notes/reviews/phase-3-r2"
    exit: 0
  - command: "coders_tool.py check --base bbf6f43a9a87eb276e14041c41d9bc595b44e915 --pending <message>"
    exit: 0
  - command: "usage_capture.py arm --repo . --journal <private> --milestone agent-context-selection --phase phase-3"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-3 --harness codex --session <private>"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-3 --harness codex --session <private> --completed <private>"
    exit: 0
  - command: "usage_capture.py arm --repo . --journal <private> --milestone agent-context-selection --phase phase-3"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-3 --harness codex --session <private>"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-3 --harness codex --session <private> --completed <private>"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python tests/agent_context_trial.py prepare <private>"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python tests/agent_context_trial.py report <private>"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python tests/agent_context_trial.py run <private> --limit 2"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python tests/agent_context_trial.py run <private>"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python tests/agent_context_trial.py report <private>"
    exit: 0
  - command: "review_tool.py status .planning/milestones/agent-context-selection/notes/reviews/phase-3-r1 (at 740fdde5)"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_agent_context.py tests/test_handoff.py tests/test_sync.py::test_both_examples_deliver_the_handoff_skills_with_the_script_they_share tests/test_plugins.py::test_the_plugins_are_what_a_build_writes tests/test_plugins.py::test_no_text_points_into_a_synced_copy -q"
    exit: 0
  - command: "components_index.py changed --base bbf6f43a9a87eb276e14041c41d9bc595b44e915 --strict"
    exit: 0
  - command: "git diff --exit-code --cached 88f97e9f -- skills docs tests .devtools/ontology"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/dev-handoff/scripts/handoff.py takeover --context-bytes 128"
    exit: 2
  - command: "cmp skills/dev-handoff/scripts/handoff.py plugins/dvtm/skills/dev-handoff/scripts/handoff.py"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/dev-handoff/scripts/handoff.py takeover --context-bytes 128"
    exit: 2
  - command: "cmp skills/dev-handoff/scripts/handoff.py plugins/dvtp/skills/dev-handoff/scripts/handoff.py"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/dev-handoff/scripts/handoff.py takeover --context-bytes 128"
    exit: 2
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/agent-context-selection/notes/phase-3/reach-start.json --output <private>/required3.json --summary"
    exit: 2
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/agent-context-selection/notes/phase-3/reach-start.json --output <private>/required3.json --summary"
    exit: 1
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Main CI at milestone close or explicit owner request"
  reason: "Direct and impacted controls selected for this phase. No historical replay."
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 76f2b8908a20c4be0610980c72c1c744ceec1b46e0f9b90a5d1d52fe6168c988
  - path: .devtools/components/decisions/826d2e74d73e47e2b5a9684530764b8e.json
    sha256: fed2e624d9e9e4c3cc53c957a1d5b98c651001b2629120eab56cc8bfbeaf3a87
  - path: .devtools/components/modules/skills.md
    sha256: e88501eb5e0a2e1b12508f2e9f254e47b670faeba91a6d262e3ab0a8a13d50ba
  - path: .devtools/components/receipts/0d5454bfcea1483b96f21c7d74c8a6ba.json
    sha256: 4dfcc0813139eabea67671a46f3d6c90d8a954cf5091ecdcf46b26fc809c35e0
  - path: .devtools/components/receipts/2580c0386b03445299cf734ab4f320cb.json
    sha256: 120649c2b718e87e81410e3b512ac4683fa24cd33875476578fe3d177784db0a
  - path: .devtools/components/receipts/44be065fb9b44def9798d03accc64f88.json
    sha256: 7168190d6ebd342b552f0a9fb1da3ec6c162c692db277f3287a292b386b83620
  - path: .devtools/components/receipts/e019144f49de4f05a937473dd740a5f5.json
    sha256: 732b8a099142d029d30668451fe0b1bb9f7a5eb0b0bec2589d46bb3f695c23ee
  - path: .devtools/components/receipts/f898707e3fb6490bafc4ea179e4ac9a6.json
    sha256: 33c88340252e790b211b07540aadec8f73e1c28b4f3f218f04e3d936546526eb
  - path: .devtools/ontology/mappings.json
    sha256: 001997f79cab1b4ee84fbfa00263374dba4cad82b65da3f0de9863cdaa2aaea0
  - path: .devtools/ontology/reviews/handoff.notes.json
    sha256: c51e331515cb2561ea9221e98408a2ab3bd511f47b2fa4e090dc99f3f7d25f7a
  - path: .devtools/reach-evidence.json
    sha256: bd211843820b14bed290e00c03926311f11d8035da477c7d549eadaf0c06e7dd
  - path: .planning/milestones/agent-context-selection/004-plan.md
    sha256: 280893388a2603157a23c67a2e2f20a8c2291983cd60fb6919417024b0a00c15
  - path: .planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md
    sha256: 7377e1ab3a6ee347915c73d85979549f1b378edc5914571532226e40acb8ce4b
  - path: .planning/milestones/agent-context-selection/notes/auto-intake.md
    sha256: c1cd03db161d8e80b24c50fe2f9fd33e4e87e006b11da3106d13f98e9975210e
  - path: .planning/milestones/agent-context-selection/notes/history/plan-before-neon.md
    sha256: 89ca6f03bda9be0832c5ddc3970eb8441ed53292c702794e45dd34a6c1839e3d
  - path: .planning/milestones/agent-context-selection/notes/phase-3-gate.md
    sha256: 3522e386c3a9386ef82d69f7f0716c0c5dcfa25155716ec84caf0edf8c72b9b8
  - path: .planning/milestones/agent-context-selection/notes/phase-3-spec.md
    sha256: 37a92e606d5cf8ba953d2aba8000f94fee4046ab27995022fe014f1156b74d0a
  - path: .planning/milestones/agent-context-selection/notes/phase-3/admission.json
    sha256: bd8b973673d07f74df08c6e12a6ae2d4f2f03366a814852bf7858043176b37ee
  - path: .planning/milestones/agent-context-selection/notes/phase-3/amendment.md
    sha256: 304fecda63febbc3018d067c900818e04215a10d80f9f23e5dfbb94935bb52c5
  - path: .planning/milestones/agent-context-selection/notes/phase-3/capture.md
    sha256: 48483b6d81b1d9d1ff85d0595c3eaf893a9b0f5f84168d5bf9e915cde67d999c
  - path: .planning/milestones/agent-context-selection/notes/phase-3/pending.json
    sha256: f3a89f08bf5568dedddc0c2cee0df7f5aaa79e91dfb646d164776dfa3147d6f0
  - path: .planning/milestones/agent-context-selection/notes/phase-3/preflight.md
    sha256: 64246201447341f650da51052b6dad341dc77b039c4f1087794bc6ab9b8f6cc1
  - path: .planning/milestones/agent-context-selection/notes/phase-3/reach-report.json
    sha256: 5594e486ef355027882e113bcc81f1a683a3a3f9b6fd0570792259a1d3a9df03
  - path: .planning/milestones/agent-context-selection/notes/phase-3/reach-start.json
    sha256: 5fc1f26a8869e544035321cb34e9d314a11d705344d284c2a6e0d64432c5417a
  - path: .planning/milestones/agent-context-selection/notes/phase-3/readiness.json
    sha256: 69b2bbcb1a14c62d629a96fff4120c839d9a434d56f784bedfd47a9f3eecc7e2
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-3-r1/BRIEF.md
    sha256: d7e14887c4d1be0b2ad5e00591f147121b8cb258499673e781ca4a21b141128a
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: ba1f3b856d444a336b75ba4f698627b70b56fc9e47dc1e42b40135cb1ab2932f
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-3-r1/brief.json
    sha256: 54c6b85468478934596d32ad1e4e809e3bec90367949157ce3cb1aca204b46e6
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-3-r1/diff.patch
    sha256: 4c2fe4f60798827f04a42e223661989cb906f64f5d3dc72a7cf8dcbb66d856ea
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-3-r1/review.md
    sha256: 88a0d391a3aed8586f95c6070f7aafd6b4618ecd7a8d90ab084d9d9a5fbcecba
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-3-r1/run.json
    sha256: 97ea378086a4b2431f57236de0adaf7d5372105bfdbe0266a08b4b1c3e26ba93
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-3-r2/BRIEF.md
    sha256: 733a49d0f4c72678772c70d9605c6785074abdf6bf7c900855a8ce1efe632f3d
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: facf5598ff56b1dfb41e6906e5d02aba54448a14bdf54cc661acbd8da850d879
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-3-r2/brief.json
    sha256: 52c944e7e2eb9775ea535e465a48ce7ea7741baab7080881661936ee204e88b7
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-3-r2/diff.patch
    sha256: 9d48a2f8331d1087e4882be22b7c1bd59f098f018ad6218bb9b924af58d7b7db
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-3-r2/review.md
    sha256: b2c3ca288028f14857f4469dacc21aa5118cbf6c3d2b0a080ea5613df1495d4e
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-3-r2/run.json
    sha256: b8051941bb8f0cfdc465c03a69bdf564199270e0621cee0607ea644fa31ec43d
  - path: .planning/milestones/agent-context-selection/notes/trial/bindings.json
    sha256: fe6119c2e4e21b47c76c28ebc2ac966061e6ed3a4fdc050fec66abd67da2d710
  - path: .planning/milestones/agent-context-selection/notes/trial/decision.md
    sha256: d365b060eb75c8b93df735bb220c4ea414f77eac5d42fb118a5bdc470177bb6e
  - path: .planning/milestones/agent-context-selection/notes/trial/freeze.md
    sha256: d125a6b8afb7e485cc49c27a0e82921f24023b4d012497e3fb63d5ede06a819c
  - path: .planning/milestones/agent-context-selection/notes/trial/results.json
    sha256: 4bbf9bb44d0624b8b990a785f75b6643dc092f4bbbc70ad9bbaf02e92a6769ba
  - path: devtools/PLUGIN_VERSION
    sha256: 152248a59faff71c8ca6c2e1dd771c803c821dcfafb176d3f6f93b1f5a100193
  - path: docs/handoff.html
    sha256: 22582da0fc4fb95c3196b63deb27461def945c94539abdd0195bcd6cf6219b4c
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: d92dffbecaa3b776e7d459e2e3c1d2b6a21a809e053c412b6e64f46cd7719fde
  - path: plugins/dvtm/skills/dev-handoff/SKILL.md
    sha256: c1f49cf45ba3484c867fd8b970c3a29856094e804d33a47b2e37f92f5733c250
  - path: plugins/dvtm/skills/dev-handoff/references/handoff.md
    sha256: e597956e05f1e64f22586427d66445251919ed29ed7eec02bf9a8cc92f37a381
  - path: plugins/dvtm/skills/dev-handoff/scripts/handoff.py
    sha256: df6c6be018060fdbfd64bd537ab3600b21468c692ac8426ee87d6f2577cda27f
  - path: plugins/dvtm/skills/dev-takeover/SKILL.md
    sha256: f5b9c7bfd7e80a16ceaacea116bd23a281b887d9109e8c03a523f43c7e0c5452
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: 92fdcf723c4f85549922743a7779173a57a72fa0a5d65cf833c848442a49cf0d
  - path: plugins/dvtp/skills/dev-handoff/SKILL.md
    sha256: 238334c3014d1a0161e4ed800e585b9a2810c42d19268e116e8739c94d85b941
  - path: plugins/dvtp/skills/dev-handoff/references/handoff.md
    sha256: e597956e05f1e64f22586427d66445251919ed29ed7eec02bf9a8cc92f37a381
  - path: plugins/dvtp/skills/dev-handoff/scripts/handoff.py
    sha256: df6c6be018060fdbfd64bd537ab3600b21468c692ac8426ee87d6f2577cda27f
  - path: plugins/dvtp/skills/dev-takeover/SKILL.md
    sha256: b89781382f75856666b5855cab2a4a005d35cd928dac0ec2973c6a6350c09c1b
  - path: skills/dev-handoff/SKILL.md
    sha256: f3bc6153a9bfb8ebae5fd0dd784b6ef5f48f48550416497b0ae44af8a723686e
  - path: skills/dev-handoff/references/handoff.md
    sha256: d2d61dc87428c1db9e0db24235a58985ec2373283ff6d15856d4ac5643899048
  - path: skills/dev-handoff/scripts/handoff.py
    sha256: df6c6be018060fdbfd64bd537ab3600b21468c692ac8426ee87d6f2577cda27f
  - path: skills/dev-takeover/SKILL.md
    sha256: 77b0e091f067d4d3a572c2c8d006e634256e8ef72605a8ef5aea2f2607f3ed04
  - path: tests/test_agent_context.py
    sha256: beb0ad7797e9c4d0080ed05e7abf1a1b3705c29ea59b29b5000fcebf5d4bf765
  - path: tests/test_handoff.py
    sha256: 7da452031163889ffbbad670088bc8adfe5120d276283724e415ce4403038818
---

# C3 · Keep full history after twelve recoveries

## What shipped

Keep the canonical hand-off. Remove the selection pilot, its instructions and pilot-only controls after the adoption threshold miss. The active skills, docs, hand-off tests and ownership mapping match 88f97e9f exactly. The C1 fixtures and independent scorer remain. No example depended on the opt-in flags. Both generated copies match the source. Version 0.1.95 is a local rebuild under the project rule. No release, tag, push or merge. The comparison runner, offline controls and pilot remain replayable at 0c699968. The runner grew to 1,037 lines and the controls to 455 lines, above the spec estimates, chiefly to isolate clients, preserve interrupted reservations and validate the two event protocols. Neither is a production dependency.

## Criteria and outcome

The amended plan at f19603e1 binds the 12 authorized slots to ordinary native steering, Codex 0.177.3 gpt-6.2-sol low and Antigravity 1.5.29 gemini-4-neon-low. R3 at 15abc33c selected native steering and d365dca5 recorded the outcome. All 37 C2 inputs matched. The freeze verified six pairs and the same prompt schema within each pair. Twelve of twelve receivers submitted a correct manifest. Both prior revision and current bindings, the open failures, the replay counts and the typed next actions were checked. No fallback, replacement slot, reported evidence request or repeated work. Six submissions in each direction provide the bidirectional compatibility evidence for these prepared snapshots. All twelve have input and output counts. The worker cache and reasoning components are included once.

Median paired savings were 1.342047% against the required 15%. Per-history median savings were 1.598613% for progress and 1.085482% for interface, both above zero. Time changed by −2.691292% and −7.783285% respectively, both within the 10% ceiling. Applying §9 rejects adoption. See notes/trial/decision.md for each pair and order, and results.json for exact ratios. The coordinator checked each ratio from the twelve raw counts and elapsed times using rational arithmetic. All three measured development turns completed without unknown observations. See notes/phase-3/capture.md. These development counts stay separate from the trial.

## Refuted premises

The isolated diagnostic rejected legacy Gemini credentials. Native agy usage with a minimal environment qualified. Codex required experimentalApi to request the empty environment. Neither no-turn diagnostic was a trial. The earlier ownership check also showed that an unchanged source span alone does not preserve a full-file locator. The owner approved the refreshed digest at 117627ad, implemented in bbf6f43a. Retirement restored the original source and its original reviewed mapping together.

## Refactoring review

Refactors EXECUTED. Restore the single original takeover and safety paths and remove the now-unused pilot helpers, byte injection and selection CLI. Compare with 88f97e9f and run legacy hand-off and delivery controls. The extra extraction, CLI and character-encoding questions from C2 apply only to the retired path. No deferred production refactor.

## Boundary

One reviewer is one reviewer. Recovery here means a correct structured continuation on two synthetic histories. Producers are fixed hand-off artifacts. No inference about live producer collaboration, Claude compatibility, status classification by humans, interactive retrieval or general wall time. The one-turn requirement rules out iterative debugging. The clients' reported aggregates bound cost visibility. No attribution of unobserved internal work or inference from the small order subgroups. Local results do not establish compatibility of a future merged tree.

## Open questions

The C1 successor and path questions were resolved in C2. The external R3 decision, subscription authorization and cost comparison are resolved here. Keep #112 release readiness and integration with other branches with the owner. No trial repetition is delegated.

## Independent review and verification

Gemini 4 Neon high reviewed the frozen code and results at 740fdde5 in phase-3-r1 and the disposition diff in phase-3-r2. Both returned APPROVE. Each packet bound the full manifest and selected text, with generated or unrelated material represented by hashes. The reviewer did no execution. The coordinator checked all twelve prompt, snapshot, key, answer and terminal usage bindings, re-scored the answers and exercised the narrow fence parser, binary choice and negative-history rejection. The four r1 observations were rejected for the reasons in its ledger. The three r2 observations were rejected after checking the retained imports and the local counter against origin/main and both manifests. No blocking findings.

The frozen controls ran 207 tests. The restored hand-off, delivery and retained controls ran 213. All three copies rejected the retired flag with exit 2. The initial reach discovery stopped at git write-tree. A direct git write-tree exited 0 without changes. Discovery then reported 44 local obligations without evidence. Build replay checks packaging on both revisions. The focused tests and CLI checks cover behavior separately. The final report shows zero missing locally and cumulatively. The gates below group commands by purpose. The first admission needed owner intervention, and reach discovery precedes the successful phase gate. Review patches preserve their original context whitespace.

## Gate output (verbatim)

    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 34%]
    ........................................................................ [ 69%]
    ...............................................................          [100%]
    207 passed in 210.34s (0:03:30)

    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 33%]
    ........................................................................ [ 67%]
    .....................................................................    [100%]
    213 passed in 152.95s (0:02:32)

    enforced cumulative: 0 obligations, 0 missing
    enforced local: 44 obligations, 0 missing

    12 prompt, snapshot, key, answer and terminal usage bindings verified
    uppercase and indented fences refused
    zero and multiple native candidates refused
    19.5 percent pooled savings with a negative history median rejected

    {"freeze_sha256":"bd026a72372e4536bdbda230296c1b155da3b729cabcbe737fef2cb99e0a43b8","slots":12}

    {"attempted":2,"halted":false}

    {"attempted":12,"halted":false}

    check: 2 commit(s) checked after bbf6f43a9a87eb276e14041c41d9bc595b44e915, 0 refused

    {"hook": {"state": "managed", "detail": "active", "fix": ""}, "checks": {"index": {"configured": true, "installed": true}, "project_rules": {"configured": false, "installed": true}}, "reachability": {"state": "enabled", "source": "fa7dc5308443bc88264c4c340465f0d3b8dc01c7", "detail": "reachability: enabled in fa7dc5308443bc88264c4c340465f0d3b8dc01c7"}}

    {"action": "start", "id": "ea62041767eedd1230706643fce972ad19f0f60aa499ea7ceee495e9620d8c85", "kind": "phase", "receipt_sha256": "ea8131570b7dd51ad9b4580b0b11ecc3e2c5c0e3d8b223be7b8996d684c65884", "status": "admitted", "target": "agent-context-selection/phase-03"}

The released dvtm 0.1.91 scripts use bin/dvt-python. See the cited reach report for local and cumulative results. Private identifiers are redacted. The two pytest outputs are in execution order.
