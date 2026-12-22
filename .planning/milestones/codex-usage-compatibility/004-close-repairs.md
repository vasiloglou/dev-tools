---
milestone: codex-usage-compatibility
station: close-repairs
skill: dvtm:process-milestone
scope: close-repairs
date: 2026-12-21
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k 'inspect_codex_protocol_close or runtime_guide' --tb=short"
    exit: 1
    output: "17 failed, 18 passed, 245 deselected in 8.68s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k 'inspect_codex_protocol_close or probe_runtime_prefix or runtime_guide' --tb=short"
    exit: 0
    output: "38 passed, 242 deselected in 7.03s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol"
    exit: 0
    output: "85 passed, 193 deselected in 53.44s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py"
    exit: 0
    output: "278 passed in 238.41s (0:03:58)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py tests/test_process_roadmap_dispatch.py tests/test_usage_journey.py"
    exit: 0
    output: "266 passed in 253.72s (0:04:13)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)"
    exit: 0
    output: "No output"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "No output"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "enforced cumulative: 1 obligations, 0 missing / 22 commits checked"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_route_identity"
    exit: 0
    output: "9 passed in 7.28s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_usage_evidence"
    exit: 0
    output: "29 passed in 40.56s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_codex_compatibility_diagnostics"
    exit: 0
    output: "7 passed in 15.18s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_protocol_exports"
    exit: 0
    output: "2 passed in 3.15s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'controller or progress or opposite_provider'"
    exit: 0
    output: "21 passed, 348 deselected in 97.68s (0:01:37)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py::test_parity_behavior_before_tag"
    exit: 0
    output: "12 passed in 153.80s (0:02:33)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" reader-audit --source skills/coders/scripts/usage_controller.py --reader read_protocol --consumer probe_codex --format json --body-parameter directory"
    exit: 0
    output: "ok=True"
  - command: "cd ../recovery && \"$DVT_PYTHON\" challenge_close.py ../final"
    exit: 0
    output: "codex_usage_evidence verified"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "changed against origin/main (b5a9093): 104 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/codex-usage-compatibility/notes/reach-start.json"
    exit: 0
    output: "evidence_ok=True"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.112 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k 'issue_246 and (observer or journal_is_read_only or plugin_cache_read)'"
    exit: 0
    output: "11 passed, 83 deselected in 9.42s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k 'inspect_codex_protocol_close or probe_runtime_prefix' --tb=short"
    exit: 0
    output: "36 passed, 242 deselected in 14.03s"
  - command: "PYTHONPATH=\"$PWD/tests\" uv run --no-project --python 3.11 --with pytest python -m pytest -q ../r3extra/test_dispatch.py --tb=short"
    exit: 0
    output: "3 passed in 1.13s"
  - command: "PYTHONPATH=\"$PWD/tests\" uv run --no-project --python 3.11 --with pytest python -m pytest -q ../r3extra/test_categories.py --tb=short"
    exit: 0
    output: "2 passed in 0.56s"
  - command: "python3 -E -s -B plugins/dvtp/skills/coders/scripts/usage_controller.py inspect --repo \"$PWD\" --client codex --executable \"$codex_01774\""
    exit: 0
    output: "Codex CLI 0.177.4 protocol checked. Account, effective features, native header and usage unverified. Qualification pending."
  - command: "python3 -E -s -B plugins/dvtp/skills/coders/scripts/usage_controller.py inspect --repo \"$PWD\" --client codex --executable \"$codex_01790\""
    exit: 0
    output: "Codex CLI 0.179.0 protocol checked. Account, effective features, native header and usage unverified. Qualification pending."
  - command: "python3 -E -s -B plugins/dvtm/skills/coders/scripts/usage_controller.py inspect --repo \"$PWD\" --client codex --executable \"$codex_01774\""
    exit: 0
    output: "Codex CLI 0.177.4 protocol checked. Account, effective features, native header and usage unverified. Qualification pending."
  - command: "python3 -E -s -B plugins/dvtm/skills/coders/scripts/usage_controller.py inspect --repo \"$PWD\" --client codex --executable \"$codex_01790\""
    exit: 0
    output: "Codex CLI 0.179.0 protocol checked. Account, effective features, native header and usage unverified. Qualification pending."
slow_gate:
  command: "bash devtools/ci_local.sh parity"
  exit: 0
  output: "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=bc7c31a220cde795b15b483fbaccea8033dff91df17d52ebcc78eeb2e8780d6b"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 3da3c5a25ed660077258e38d97dde4c736ee2338fcae05a256840e1595006195
  - path: .devtools/components/modules/skills.md
    sha256: e6aac393c5b30c0c534331a5625d6c670b0bb6461cc3f8372d96e60988335dc3
  - path: .devtools/components/verification.json
    sha256: d7ff72dfec74474f88d81cdb8c032cf1868519cd56b564e07755a33d3023ada5
  - path: .devtools/reach-evidence.json
    sha256: cc3820d23d6e061e05050e39b54515c1fd09ff873452083caf56f937c54e0bb1
  - path: .planning/milestones/codex-usage-compatibility/002-phase-1.md
    sha256: 696346f095ba4573896f015b4694c58cd9c5a0e251b87f5d8eeaed66f35b92e8
  - path: .planning/milestones/codex-usage-compatibility/003-repairs.md
    sha256: 371a4d9532ffb76f0725446b0ddeccca0801e3ff529f80e833b784dabc860f5a
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/after-r2/README.md
    sha256: 7a850dcecb1fc1d5e3881f9db24091c6a4053c8342fa2ff95c8874446bfef429
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/after-r2/challenges.json
    sha256: 7dd9a8fe23b2518a166561bdf6b33885436d61486d8ebbb8318d256c16a1c117
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/after-r2/observations.json
    sha256: 5fb6c203e879f20edda9fb034c804d9126d3ad3f0f3f52c930e6709ee6122988
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/after-r2/verification.json
    sha256: 63f7be5b5f034ebbcb3c10cf11e5ded388af1890b4ea23f4e7a5d300e26ba2cc
  - path: .planning/milestones/codex-usage-compatibility/notes/codex-usage-compatibility-plan.md
    sha256: 4636ecc0581e15ce9346e29a3140b4dea94631845a5de93b4295a21a0c6766e7
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-capture.md
    sha256: 10bd2b93f8590e295ab9271869f2c58c84d53709d98f530988c1d996c67ab223
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-spec.md
    sha256: d25b9747179169edd75112ef390325d97832d94291b678645b21e7f184a57308
  - path: .planning/milestones/codex-usage-compatibility/notes/reach-start.json
    sha256: d740ec654c18a1b7898367bc63c506be3080881e1dde480f3989b4ab335ec1bb
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r2/BRIEF.md
    sha256: 8dd470ce70d51be47f7597d5adc8ea31255706bcf6e1ec0ae982400f1933b293
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r2/FINDINGS.md
    sha256: 00430aefd693dc181e61fd96de40226598a77608caee6cf4ae66fdc6c7fb9fa0
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r2/brief.json
    sha256: b71980c5c6f22d89452f225b68ce76e47216de8a4a5a3a09baf46a5f94d9ee51
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r2/review.md
    sha256: f97813369c012465aabb713b99e4b24f92ee30f2f9cc403a32401be736dd2b49
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r2/run.json
    sha256: ffd00899fa4490435fcd7e1a3f7e5fcf67fab82736403ca2835a677b8c855b6b
  - path: plugins/dvtm/skills/coders/scripts/usage_controller.py
    sha256: ee75deb7ef07615f5221317ac68f10e1c7a31e415986b53c13359ba96e527015
  - path: plugins/dvtp/skills/coders/scripts/usage_controller.py
    sha256: ee75deb7ef07615f5221317ac68f10e1c7a31e415986b53c13359ba96e527015
  - path: skills/coders/scripts/usage_controller.py
    sha256: ee75deb7ef07615f5221317ac68f10e1c7a31e415986b53c13359ba96e527015
  - path: tests/test_usage_controller.py
    sha256: 29f30d684940d90b1cf0253efa38d1bd3b896a441e5a74386ed3f93abacd9887
  - path: tests/test_workflow_routing_turns.py
    sha256: a83c46d7e9fb23f9a1696b83480a71a7e2b2d4bd1f3c00e8fc8bac01d4211ef5
---

# Claim

Claude Code requested changes in [close-r2](notes/reviews/close-r2/review.md)
on bebde997. It confirmed the six earlier repairs by reading the code.
The [ledger](notes/reviews/close-r2/FINDINGS.md) records the new findings.
Commit da68ac78 repairs F1 and F3. This is a repair record. The milestone
remains open.

## Gate output (verbatim)

    17 failed, 18 passed, 245 deselected in 8.68s
    38 passed, 242 deselected in 7.03s
    278 passed in 238.41s (0:03:58)
    266 passed in 253.72s (0:04:13)
    11 passed, 83 deselected in 9.42s
    21 passed, 348 deselected in 97.68s (0:01:37)
    12 passed in 153.80s (0:02:33)
    plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=bc7c31a220cde795b15b483fbaccea8033dff91df17d52ebcc78eeb2e8780d6b
    0.2.112 is ready: after the merge, run `release_plugins.py tag` on main

## Reproduction

The reviewer ran no tests. On beast-3 the implementer reproduced both
reported alternatives, extended the example to tool definitions and tool
output, and checked the unsupported optional tag case. A separate Draft 7
validator refused both overlapping UserInput examples. See the [controls
and model challenge](evidence/close/after-r2/README.md).

The initial comparison applied the new test file, including the proposed
runtime guide assertions, to bebde997. The 38-case check used the proposed
guide and both generated copies. The committed controller has 15 new
protocol cases. The [verification](evidence/close/after-r2/verification.json)
and [observations](evidence/close/after-r2/observations.json) cover da68ac78
against b5a90938, including the 36 committed regression and runtime cases.
The release status diagnostic exits 1 for the untagged 0.2.112 candidate.
No release was attempted.

F2 remains open. The proposed wording for the runtime search rule changes
both guide hashes. The scope approved for #259 remains in force at
da68ac78. The replacement digest 1cf3b4e2d42d1ab9a1ef8f4ec464c91fdc575feef5694e0181d406ddf34c8a31
awaits an owner ruling for the local and disposable clones. No GitHub
setting was changed.
The released review helper recognized all three rows. Its status exited
1 with F2 open and eight paths changed since review. The reviewer output
is preserved byte for byte, including the space-only line between the
two examples and the expected exit.

## Refuted premises

Selecting the one branch that advertises a matching tag does not prove
exclusivity. An untagged alternative or a free string can match too.
The controller now requires finite disjoint string tags on every branch
before it checks the selected payload. A compatible schema with optional
tags can be refused under this supported subset. This is deliberate.

The earlier challenge repeated a refusal for its baseline. The new
[observations](evidence/close/after-r2/challenges.json) show P1 admission
and P10 refusal before the change and after restoration. P10 detects
both the reversed model decision and the skipped decision check.

## Refactoring review

Refactors EXECUTED. Component search for schema constraints returned
coders.controller. The existing project function now indexes alternatives
once by tag and reuses resolve_shape, properties and options. The
subsystem.measured_turn description still applies. Incompatible input
is refused before reservation. The usage and capture contracts are
unchanged. The handoff and local configuration search matches use
different formats, as recorded in phase 1.

## Boundary

The owner authorized one additional Claude Code close review. The prior
repairs contributed to two of its three findings. The convergence rule
also stops the review sequence here. The repaired bytes have no later
independent verdict. Both installed probes ran on Codex 0.177.4 and
0.179.0 with version and schema export only. The phase 1 development
[capture exception](notes/phase-1-capture.md) still applies. No live
turn, full suite, publication or owner close ruling is claimed.

## Open questions

None.
