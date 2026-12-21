---
milestone: codex-usage-compatibility
station: repairs
skill: dvtm:process-milestone
scope: repairs
date: 2026-12-21
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k 'inspect_codex_protocol_close or probe_runtime_prefix' --tb=short"
    exit: 1
    output: "20 failed, 1 passed, 242 deselected in 7.31s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k 'inspect_codex_protocol_close or probe_runtime_prefix' --tb=short"
    exit: 0
    output: "21 passed, 242 deselected in 4.80s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol"
    exit: 0
    output: "70 passed, 193 deselected in 42.00s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py"
    exit: 0
    output: "263 passed in 246.06s (0:04:06)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py tests/test_process_roadmap_dispatch.py tests/test_usage_journey.py"
    exit: 0
    output: "266 passed in 257.60s (0:04:17)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)"
    exit: 0
    output: "No output"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "No output"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "enforced cumulative: 1 obligations, 0 missing / 20 commits checked"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_route_identity"
    exit: 0
    output: "9 passed in 6.16s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_usage_evidence"
    exit: 0
    output: "29 passed in 37.42s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_codex_compatibility_diagnostics"
    exit: 0
    output: "7 passed in 14.21s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_protocol_exports"
    exit: 0
    output: "2 passed in 2.65s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'controller or progress or opposite_provider'"
    exit: 0
    output: "21 passed, 348 deselected in 87.74s (0:01:27)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py::test_parity_behavior_before_tag"
    exit: 0
    output: "12 passed in 144.92s (0:02:24)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" reader-audit --source skills/coders/scripts/usage_controller.py --reader read_protocol --consumer probe_codex --format json --body-parameter directory"
    exit: 0
    output: "ok=True"
  - command: "cd ../recovery && \"$DVT_PYTHON\" challenge.py ../final"
    exit: 0
    output: "codex_usage_evidence verified"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "changed against origin/main (b5a9093): 99 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/codex-usage-compatibility/notes/reach-start.json"
    exit: 0
    output: "evidence_ok=True"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.112 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k 'issue_246 and (observer or journal_is_read_only or plugin_cache_read)'"
    exit: 0
    output: "11 passed, 83 deselected in 8.97s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k 'inspect_codex_protocol_close or probe_runtime_prefix' --tb=short"
    exit: 0
    output: "21 passed, 242 deselected in 7.75s"
  - command: "PYTHONPATH=\"$PWD/tests\" uv run --no-project --python 3.11 --with pytest python -m pytest -q ../r2extra/test_dispatch.py --tb=short"
    exit: 0
    output: "3 passed in 1.05s"
  - command: "PYTHONPATH=\"$PWD/tests\" uv run --no-project --python 3.11 --with pytest python -m pytest -q ../r2extra/test_categories.py --tb=short"
    exit: 0
    output: "2 passed in 0.51s"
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
  output: "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=f29b97e085c1e6efb6a9f9510dfc983cdb31f0e34586d1450b9c463e6fef974e"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: ba58b40e232d38d0c4ccb4d6779605a42a3bfe47821ed8266dce54ea5ffa1371
  - path: .devtools/components/modules/skills.md
    sha256: dae43ff353ddbb158676c0fc064e223fc2e44d1f5d03159204b364114de71e58
  - path: .devtools/components/scope-rulings/ci-local.json
    sha256: 30e7d05c51c1bcf489d8e63ce4fd619887d4bea0cefc43ad4677da0cc8ad4004
  - path: .devtools/components/scope.json
    sha256: fad2bb63e07153b4d5edb2ccf3fe639ebe9c4bce75c54b226ab4a60c4cbb27f0
  - path: .devtools/components/verification.json
    sha256: 04981a88e7674614b84c31734082e20a66aa78e4fc3a5d34713a5fad57014ba1
  - path: .devtools/reach-evidence.json
    sha256: d870f2b0b8fcdf8835e563a523163e1fc16d15c117f38b50d48a4f2cebccae62
  - path: .planning/milestones/codex-usage-compatibility/002-phase-1.md
    sha256: 696346f095ba4573896f015b4694c58cd9c5a0e251b87f5d8eeaed66f35b92e8
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/README.md
    sha256: 003012e569e0b781740b5c2f9ee17e3b3226f58086451d4c5b8fcef5b7788b98
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/controls.json
    sha256: e56b01b3a9e88e03cc2807ceacc18ff1d8f0092a32aa52b0bf08b0f0bda6cca3
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/controls.md
    sha256: 52927c9025a46e50e49d7a679138c4d82e403bf38bfe77ecf17ddcfb49c1832d
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/dispatch.md
    sha256: 8a6cfa9f68ee6fc96c9a735041a2ac29011c48ca7df982d89c48c34c1e51b2a4
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/follow-up.md
    sha256: b9e2434da59e47ad857a084fbee14c37f7e26c2e17af85beaa1ce147d6c3f023
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/observations.json
    sha256: 11158058185b335bc47dc96c6e2f5fadfd8f328f4025632ed6d628fd3e870065
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/r2/observations.json
    sha256: 859afbbb3df75410762cb99779075c5bf509a2149ae53122b5255066b85d54fe
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/r2/verification.json
    sha256: 208b1ea2b21cb5599f60fe90fb3428c529ddb3d7baae8e333f5facd607455d5e
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/verification.json
    sha256: 52e096c50987b820a63dd05c61ababa87e797fe41646bce7b940a0fcd3e56e62
  - path: .planning/milestones/codex-usage-compatibility/notes/codex-usage-compatibility-plan.md
    sha256: 4636ecc0581e15ce9346e29a3140b4dea94631845a5de93b4295a21a0c6766e7
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-capture.md
    sha256: 10bd2b93f8590e295ab9271869f2c58c84d53709d98f530988c1d996c67ab223
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-spec.md
    sha256: d25b9747179169edd75112ef390325d97832d94291b678645b21e7f184a57308
  - path: .planning/milestones/codex-usage-compatibility/notes/reach-start.json
    sha256: d740ec654c18a1b7898367bc63c506be3080881e1dde480f3989b4ab335ec1bb
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r1/FINDINGS.md
    sha256: acb4e7e74f5904509bcb72327220cc292d5122beefa0964496ba5ca711d7d535
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r1/review.md
    sha256: 70596e009bb1b2613a467800b38bccc04075508ba25878d5b01c4d78a5a474e1
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r1/run.json
    sha256: 5ec66081f8f93cf46ee045f03f426239e254a56298f6bfe2201a5271b77a0f21
  - path: devtools/PLUGIN_VERSION
    sha256: 47ca808260033c904afecf92f4f5e48668c9624c2b2e8d3e9b98aead0c3e7d8a
  - path: devtools/ci_local.sh
    sha256: 2ffc4669cc5dbc0e6890760de7e13fc1eefbafe8e0b1d56d57ee1e31d2954303
  - path: devtools/plugin_parity.py
    sha256: ea48e08821e09733105d3d8ae1c984d4a965aaeb0e8373c431da565c62ef66b8
  - path: devtools/release_plugins.py
    sha256: 4127f96759e7a333f8c80e8ab3109dd52c70de7152f7a44e1dd699a8c7263cda
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 292925c055978c2937d770c8a934ac34919ffbbb885feefc2a7adb291ccd6782
  - path: plugins/dvtm/skills/coders/scripts/usage_controller.py
    sha256: e2c8de1a84906e39b8b30adba872090bc05039bbd93dfc65d6b87cbef47ee4f9
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: b1209911e130128685a5ee4a4a0ca15ec8fc893b0425baa55fd77741833946a2
  - path: plugins/dvtp/skills/coders/scripts/usage_controller.py
    sha256: e2c8de1a84906e39b8b30adba872090bc05039bbd93dfc65d6b87cbef47ee4f9
  - path: skills/coders/scripts/usage_controller.py
    sha256: e2c8de1a84906e39b8b30adba872090bc05039bbd93dfc65d6b87cbef47ee4f9
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 8d7a6936beaba2aaa479c991c26575a4500471935bd5744d7a5e3003cebcc8ed
  - path: tests/test_usage_controller.py
    sha256: f06d1e7d04034b21ddbe9f279cfb0acb1de9fed848e7ee63ab022451db26c4d9
  - path: tests/test_workflow_routing_turns.py
    sha256: a83c46d7e9fb23f9a1696b83480a71a7e2b2d4bd1f3c00e8fc8bac01d4211ef5
---

# Claim

The six findings in [close-r1](notes/reviews/close-r1/FINDINGS.md)
have local repairs and focused evidence on the branch integrating #259.

## Gate output (verbatim)

    20 failed, 1 passed, 242 deselected in 7.31s
    21 passed, 242 deselected in 4.80s
    263 passed in 246.06s (0:04:06)
    266 passed in 257.60s (0:04:17)
    11 passed, 83 deselected in 8.97s
    21 passed, 348 deselected in 87.74s (0:01:27)
    12 passed in 144.92s (0:02:24)
    plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=f29b97e085c1e6efb6a9f9510dfc983cdb31f0e34586d1450b9c463e6fef974e
    0.2.112 is ready: after the merge, run `release_plugins.py tag` on main

## Scope and decisions

The owner asked in the #256 conversation to fix the findings, integrate #259,
commit locally and run another Claude Code close review. The phase 1
[capture exception](notes/phase-1-capture.md) remains a gap. No approval
to close or publish follows from this repair.

- 94acf018 preserves [the first review](notes/reviews/close-r1/review.md)
  and the original supplementary observations on 2419a866.
- acd57873 merges b5a90938, reconciles parity pins and builds both plugins
  at 0.2.112. The owner approved scope
  fad2bb63e07153b4d5edb2ccf3fe639ebe9c4bce75c54b226ab4a60c4cbb27f0
  locally and on beast-3 for the updated devtools/ci_local.sh pin.
- 4e982f8d repairs the protocol reader and runtime lookup within the
  [approved spec](notes/phase-1-spec.md). The reviewed model, three
  decisions, capture reader and usage accounting are unchanged. The
  model challenges and reader audit bind to the new controller hash.

## Refuted premises

A union member that permits a payload does not establish that the entire
schema permits it. The [original probe](evidence/close/controls.json)
accepted two incompatible schemas on each plugin. A separate Draft 7
validator rejected both actual payloads. The [original drive experiment](evidence/close/dispatch.md)
also reached synthetic qualification. The repaired controller checks the dispatch
root and refuses restrictive siblings of nested unions. The error for
missing event properties now identifies the event contract. The runtime
filter excludes registered project worktrees and Node links into them.

## Reproduction and verification

On beast-3 the new tests were run against acd57873 with the repaired test
file, then against the repaired controller. The initial test setup attempted
to copy macOS file flags with a system binary. The final fixture writes its
own executable marker. Only the rerun with the same fixture on both revisions
is counted below. The unmodified [first comparison](evidence/close/controls.md),
[dispatch check](evidence/close/dispatch.md) and [diagnostic checks](evidence/close/follow-up.md)
were also replayed in a new scratch directory. Earlier failures remain in
those files. The [current verification](evidence/close/r2/verification.json)
records the comparison, all eight installed streams and exits, direct-drive
and follow-up summaries, the ten declared gates, paired parity and sweep.

[Current observations](evidence/close/r2/observations.json) include direct
real inspections and separate argument and manifest observations. Both CLI
versions returned qualification pending with both plugins. The version
diagnostic exits 1 for a ready untagged build. Prior review status was
collected before updating the first ledger, so it describes the old
dispositions. The new round has its own status.

The executable placeholders codex_01774 and codex_01790 identify the
trusted paths by their recorded executable hashes. The released tools under
P are dvtm 0.2.110. Only remote tests ran. The receipt uses origin/main at b5a90938 on beast-3. The reach comparison
preserves the original phase anchor. The intermediate merged tree before
its second parent was committed included unrelated prompt changes in the
comparison. After integration the sole cumulative obligation concerns the
original drive arm at lines 815–817. The retained build replay was rebound
to the current controller. The staged checks ran over the same tree hashes
on beast-3 before each local commit.

## Refactoring review

Refactors EXECUTED. The component searches for route qualification, schema
constraints, Git worktrees and executable paths led back to coders.controller
and the existing usage_accounting.worktree_roots. Reuse the latter for the
runtime filter. Keep the schema projection in the controller. The properties
helper centralizes required object structure and check_envelope shares
dispatch checks. The earlier handoff.notes and phase.coder_pool leads
serve different formats as recorded in [phase 1](notes/phase-1-implementation.md).

## Boundary

One reviewer is one reviewer. No second opinion is claimed until the fresh
round completes. The checks use synthetic turns, static real CLI probes
and focused test selections. They establish no new live qualification,
billing or inventory result. This procedural record grants no native
attestation. The owner retains the close ruling. No GitHub setting, tag,
push or PR is included.

## Open questions

None.
