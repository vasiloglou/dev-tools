---
milestone: codex-usage-compatibility
station: phase-1
skill: dvtm:process-milestone-phase
scope: phase-1
date: 2026-12-21
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol"
    exit: 1
    output: "4 failed, 137 deselected in 2.76s"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py bump"
    exit: 0
    output: "plugins: 0.2.110 -> 0.2.111; commit devtools/PLUGIN_VERSION and plugins/ with the change"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k codex_outbound_constraints --tb=short"
    exit: 1
    output: "4 failed, 227 deselected in 2.93s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k 'codex_outbound_constraints or codex_protocol_exports' --tb=short"
    exit: 0
    output: "6 passed, 225 deselected in 2.58s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol"
    exit: 0
    output: "52 passed, 191 deselected in 34.86s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py"
    exit: 0
    output: "243 passed in 203.80s (0:03:23)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py tests/test_process_roadmap_dispatch.py tests/test_usage_journey.py"
    exit: 0
    output: "266 passed in 229.52s (0:03:49)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_route_identity"
    exit: 0
    output: "9 passed in 5.00s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_usage_evidence"
    exit: 0
    output: "29 passed in 30.25s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_codex_compatibility_diagnostics"
    exit: 0
    output: "7 passed in 11.39s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_protocol_exports"
    exit: 0
    output: "2 passed in 2.71s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'controller or progress or opposite_provider'"
    exit: 0
    output: "21 passed, 348 deselected in 71.17s (0:01:11)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py::test_parity_behavior_before_tag"
    exit: 0
    output: "12 passed in 118.01s (0:01:58)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" reader-audit --source skills/coders/scripts/usage_controller.py --reader read_protocol --consumer probe_codex --format json --body-parameter directory"
    exit: 0
    output: "\"ok\": true"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" reader-audit --source skills/coders/scripts/usage_controller.py --reader read_protocol --consumer probe_codex --format json"
    exit: 1
    output: "skills/coders/scripts/usage_controller.py:232 (read_protocol): select the body parameter with --body-parameter"
  - command: "cd ../recovery && \"$DVT_PYTHON\" challenge.py ../final"
    exit: 0
    output: "codex_usage_evidence verified"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.111 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" status --planning --milestone codex-usage-compatibility --phase phase-1 --base \"$(git rev-parse 82e30640)\" --candidate \"$(git rev-parse HEAD)\" --format json"
    exit: 0
    output: "estimate_actual"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "changed against origin/main (80cd27c): 71 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/components_index.py\" changed --base b3e43b2e --strict"
    exit: 0
    output: "changed against b3e43b2e (b3e43b2): 216 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/codex-usage-compatibility/notes/reach-start.json"
    exit: 0
    output: "evidence_ok"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py tests/test_usage_progress.py -k 'probe_runtime_prefix or probe_cleanup_preserves or protocol_equivalents or route_refusal_preserves' --tb=short"
    exit: 1
    output: "12 failed, 379 deselected in 9.93s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py tests/test_usage_progress.py -k 'probe_runtime_prefix or probe_cleanup_preserves or protocol_equivalents or route_refusal_preserves' --tb=short"
    exit: 1
    output: "12 failed, 377 deselected in 6.60s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py tests/test_usage_progress.py -k 'probe_runtime_prefix or probe_cleanup_preserves or protocol_equivalents or route_refusal_preserves' --tb=short"
    exit: 0
    output: "12 passed, 377 deselected in 9.30s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_protocol_exports --tb=short"
    exit: 1
    output: "2 failed in 2.03s"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status .planning/milestones/codex-usage-compatibility/notes/reviews/phase-1-r1"
    exit: 1
    output: ".planning/milestones/codex-usage-compatibility/notes/reviews/phase-1-r1: phase review by claude (claude-fable-5-2), done, 6 finding(s) in the ledger"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range 630216e7..HEAD"
    exit: 1
    output: "enforced cumulative: 15 obligations, 15 missing"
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
  output: "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=392c337889a831c3690e3c7bf672e43cf924dab9b45c778d17ecac44b8f72545"
evidence:
  - path: .planning/milestones/codex-usage-compatibility/evidence/phase-1/README.md
    sha256: bb08c74ebc330a50501091de8a68cb6d481d6145fd4b747927f0385a1b3d4bd0
  - path: .planning/milestones/codex-usage-compatibility/evidence/phase-1/challenges.json
    sha256: d15ea30c560e07955d375a9e43783eecafca3e91311b69860a58a4d61508d996
  - path: .planning/milestones/codex-usage-compatibility/evidence/phase-1/cli-boundaries.json
    sha256: efa39e98566756f9493a169fd66a3fe1544dfa757ad62dc9976f069b164d7f46
  - path: .planning/milestones/codex-usage-compatibility/evidence/phase-1/cost.json
    sha256: 40e562a57846bfe324837be4df0e2a312e92ef51979f569e480efa215945364a
  - path: .planning/milestones/codex-usage-compatibility/evidence/phase-1/probe-calls.json
    sha256: 6c88e154e3328a136d0ed4c029c696200ed8742edd182d347694d17eeea768c1
  - path: .planning/milestones/codex-usage-compatibility/evidence/phase-1/projections.json
    sha256: 4f85f00fe37aa125890900e8eb085180e96198282c231efb28daccec2f76a903
  - path: .planning/milestones/codex-usage-compatibility/evidence/phase-1/reach.json
    sha256: 7d9394d9a322c3f393d2d9d2fbb75cdf3f1f6badefaf0ccd1ad8b8959546bc1c
  - path: .planning/milestones/codex-usage-compatibility/evidence/phase-1/reader-audit.json
    sha256: f34cd8975688934520cf297ba7a0c605063e001cd14e7e68670cbc21c6f4e01e
  - path: .planning/milestones/codex-usage-compatibility/evidence/phase-1/real-inspection.json
    sha256: da6e2681e69da49f72941368a8c922e24d5e4b9a9051719c86d839f5442dc5af
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-capture.md
    sha256: 10bd2b93f8590e295ab9271869f2c58c84d53709d98f530988c1d996c67ab223
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-checkpoint.md
    sha256: 094781b61283ebe1cc3e22695e02c559c943f609d72d993f4c0930771520e4f9
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-corpus/expected.json
    sha256: 419079f6391346e965b2e02a48639e27c1f16056d69b21981bdbad5bb0de210b
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-corpus/export-metadata.json
    sha256: 6a83999236c8d7aa9bf84256767260e04444b233d849be838bd4e24b0ad14d2f
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-gate.md
    sha256: 9e21e4938a8dd3344596a5f5931287719ebe2a671e906cf6940ff66a60331735
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-implementation.md
    sha256: 2afb48d55f6d816c2509deb7aeb0ac313c7089f33724a50f0b456ead3b76b08e
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/README.md
    sha256: 29a4fc936384934c433bc6b21582d43a6ff4020b321deab04e7cc57a8de1ceec
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/bindings.txt
    sha256: aae56e9bd993bb2c8fe2f04459243d285d984f7b79cda0c45256ee41b41530fa
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/challenges.json
    sha256: b479f01a504ec0575bad37d2b32b1cce4ac1d6eaf54b858d36d10e3b1408bf38
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/codex-protocol/bindings.txt
    sha256: f4cae31b7e9529389f123b5c059fc3616ce5105f1872289114429901d2203c90
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/codex-protocol/conformance.json
    sha256: 16549acf1a10979766df8dffc83ef99315d1a115db4952f73e11b6410db60cf5
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/codex-protocol/model.orm.yaml
    sha256: 46d1f09ca821cf3df7c017fc1f47e039748d93b027c392dc4eb4bfc0525beba5
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/codex-protocol/model.verbalization.txt
    sha256: 57306a16db89b937311e32aef2d26d994bf79f8c16010589424a569ea53757ec
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/evolution.json
    sha256: ba7d5b90906d6a437fe1602e2871e23d3ed9090358594716b71a1c17569d5b18
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/inventory.json
    sha256: a8b69faafb37ffe3e9f7b917fe3ce4a88dc4aa4edb63dfcf41f7284148fbc297
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/model.orm.yaml
    sha256: 2722fccb1a5ba9b8bba64a3489d098a06ce4b057362878271a841f00e7784490
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/model.recovery.json
    sha256: 18e6baa4aa083aeaf0ab24ef83ca440db332187690391e871b622d07064eda22
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/model.verbalization.txt
    sha256: faa61350f84337cd2d2c83316b06febb2cee0a0d14359fe65d305b0fc2a6bd2b
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/old.json
    sha256: c0d9053ccf0768c3be8342db7b64324f4abd51b799ce62fe517bf1c6b62334a8
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/reader-audit.json
    sha256: 1a4466b9b7e84f21c234813dd993793a6e3ce08f787788409210f628e2a1985d
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/reader-selection.json
    sha256: 8cc99f19a38d20d42a2fb55bbe7b92d5338de7d24f630d76a8099cc4306d04b4
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/real-inspection.json
    sha256: 2ff269f32105a96cb6bd3f6fb6f547eb33b88dd7029e0e256ce1668ded1549c6
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/reversals.diff
    sha256: c56da9d0125349ebd4f4881560ac5eb37cfb4f4266deda1ab0cd8782cba7b669
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/spans.json
    sha256: 00efd4e2ae6765f859890b454be36cf2c6aca4822ff441a105293cb3d2e7e563
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-model/verified.json
    sha256: e32f680c82821d08702bfdd1f738346571db6cd76fdca41c4703c3f1a106ae61
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-spec.md
    sha256: d25b9747179169edd75112ef390325d97832d94291b678645b21e7f184a57308
  - path: .planning/milestones/codex-usage-compatibility/notes/reach-start.json
    sha256: d740ec654c18a1b7898367bc63c506be3080881e1dde480f3989b4ab335ec1bb
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 968749a770975355d564c156883b09246003bd16ca66a43b9468bd5cee77e44d
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 1b698e7847e5ac00bfa7b7c3d1c37e463ddf3050e56dfaa8405b1978fed0407f
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/phase-1-r1/brief.json
    sha256: e0e64bf51ccccaba43f9aebc8888b396467390ae9e4d630bf773cc838bcb1cce
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/phase-1-r1/diff.patch
    sha256: 61820c20a29cccf54c272c63beba08ee93dba76ea14d9c1794e3e331ec061504
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/phase-1-r1/review.md
    sha256: 3193ac4bb03422efdcd2f163cd8b49d402299b8c3b55fac176d2c30b6f1b0b05
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/phase-1-r1/run.json
    sha256: 32ebb9b8396904af9fc6561b4007c4ea44487a4d81a5d6f982b79245ade37e86
  - path: devtools/ci_local.sh
    sha256: 728fd098b9e501a60d9f1398dc27662d487d7126c5dfc2a303de8c201fb6aa0c
  - path: devtools/plugin_parity.py
    sha256: 64e244546740594cce0f02208f1155142079ee1293896b31edd3808b742d04cb
  - path: devtools/release_plugins.py
    sha256: 372268987b62eca6ea030d96c863211a1da2f6428994cb6fe42d8dcf766accf8
  - path: plugins/dvtm/skills/coders/scripts/usage_controller.py
    sha256: a7a380cb3305f9435cecaabc923ee84a11e3f1b1a41ca2a0f213de16707b368d
  - path: plugins/dvtp/skills/coders/scripts/usage_controller.py
    sha256: a7a380cb3305f9435cecaabc923ee84a11e3f1b1a41ca2a0f213de16707b368d
  - path: skills/coders/SKILL.md
    sha256: 4e7116275d01258b843904a24d8e4a5b021c66e2ff6e07342fa817305ec8ce16
  - path: skills/coders/scripts/usage_controller.py
    sha256: a7a380cb3305f9435cecaabc923ee84a11e3f1b1a41ca2a0f213de16707b368d
  - path: tests/fixtures/codex-protocol/0.177.4.json
    sha256: 7d47ca597a4d145b35dc42114c7ebf0d69efe8a699949796301ba346c5dfeefc
  - path: tests/fixtures/codex-protocol/0.179.0.json
    sha256: 46316fd838fd66bafdc5c43b54834f7614743549c4c0a8a4d07551aa70828547
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 8ce175d7611a1f8be512b051fdca9fe21aa52730cc34fb12c1d22688e2120ae4
  - path: tests/test_usage_controller.py
    sha256: 729692d501475327c0b82436daefd7efe6d2eb305998df2e32597cfff4efa035
  - path: tests/test_usage_progress.py
    sha256: 785d738a80611e6b1e5581cb6fce72e538a904c0cf7aa393054f8867f34e3a3c
---

# Claim

With dvtp and dvtm 0.2.111 the checkout-only command remains passive.
An explicit executable is checked for the consumed Codex protocol before
qualification. The controller rechecks it for each launch. Both real CLI
versions exited 0 in both installations. Only the synthetic peers exercised
this implementation's measured turn and edit paths.

## Obligations

| ID | Evidence |
|---|---|
| O1 | Both installed parsers initially rejected the option with exit 2. The [first comparison](notes/phase-1-checkpoint.md) met the hour limit. The casebook covers valid and incompatible exports with the same version, distinct diagnostics, invocation counts, stream limits and cleanup. [Additional entry controls](evidence/phase-1/cli-boundaries.json) ran no client. |
| O2 | Changed version and protocol stop before reservation. A replacement after reservation records a refusal. Immediate and delayed header mismatches prevent edits. Original route fingerprints and recovery journals remain readable. |
| O3 | [Real inspections](evidence/phase-1/real-inspection.json) and [instrumented replays](evidence/phase-1/probe-calls.json) matched both approved manifests. Matching synthetic turns produced observations in each journal, with entry before replacement. A foreign terminal stayed uncertain. Unusable evidence after a known terminal retained a gap. |
| O4 | The progress cases distinguish executable changes, protocol refusals and private host errors. Catalog order is immaterial. Only confirmed configuration drift admits a bounded requalification. The cause of the earlier two refusals is still unknown. |
| O5 | Shared instructions, four pages, independent installed controls, both builds, protected case and executable pins, component verification and release checks cover the delivery. No new plugin path was needed. |

## Decision and independent review

The owner approved the [spec](notes/phase-1-spec.md), D1–D6 and estimates at
ddbeaab2 and skipped the optional spec review. The [driver exception](notes/phase-1-capture.md)
records the entry check's exit 1. No measured implementation driver or observed
completion is claimed for this phase. The synthetic turns do not fill the gap.

Incremental adoption used the [recovered model and independent challenges](notes/phase-1-model/README.md).
The original and evolved candidates validated and ran all four conformance
assertions. Isolated reversals changed the controlling outcomes for completion
identity, version equality and observation count. Each bypass defeated its
negative control. Restoring each copy restored its observed result. No
comparison trial was selected.

Claude Code read the [phase diff](notes/reviews/phase-1-r1/review.md)
from the frozen 80cd27ce base to 630216e7 and requested changes. It confirmed
the passive path, per-launch probe, identity and usage checks, refusal order
and paired delivery by reading. It ran no tests. The [findings ledger](notes/reviews/phase-1-r1/FINDINGS.md)
covers six findings. The four additional constraint failures were found
independently during review and corrected at 7d36e95f. The twelve new cases
for F1–F4 reproduced on 630216e7 and 7d36e95f. They exited 0 on the repaired
implementation committed at f74aa1af. F5 now covers installed timeouts,
linked mutations and [both export projections](evidence/phase-1/projections.json).
F6 has a shared binary decision and a deferred design question. Review status
reported all six rows and nine changed files outside the review. No ledger
problem was reported.

## What shipped

The controller probes only the selected path in a private directory. It checks
the approved version, reads each schema once, and verifies the matching thread,
native header and usable turn evidence at runtime. A pre-connect refusal of
a requalification costs a startup while preserving the pending drift retry.
The shared coders guide and four site pages describe the limits. The parity
runner exercises installed success and refusal. The release helper checks
its inputs. The build generated both plugin copies from that shared source.

## Component review

The reviewed components are coders.controller, plugins.parity and
plugins.release, with the measured turn and release subsystem descriptions.
The [implementation findings](notes/phase-1-implementation.md) cover the
search leads, integration bases and body selector. The build replay resolves
both reachability comparisons for the original drive arm at lines 815–817.
The earlier arm remains after a separate pre-connect identity check.
The original reach anchor is unchanged.

## Gate output (verbatim)

    243 passed in 203.80s (0:03:23)
    266 passed in 229.52s (0:03:49)
    21 passed, 348 deselected in 71.17s (0:01:11)
    12 passed in 118.01s (0:01:58)
    plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=392c337889a831c3690e3c7bf672e43cf924dab9b45c778d17ecac44b8f72545
    0.2.111 is ready: after the merge, run `release_plugins.py tag` on main

## Gate corrections

All execution gates ran on beast-3. P denotes the released dvtm 0.2.104
installation. The new packages are test subjects. The initial parity invocation
selected system Python 3.9 and failed to import contextlib.chdir. Selecting
the project Python 3.11 on PATH restored the gate. The released audit needs
the body selector to distinguish the directory from the deadline. The
release status diagnostic intentionally exits 1 for a ready, untagged build.
The initial staged component check held the two standalone Python evidence
scripts under planning. The exact reproduction listings are now in the model
notes. Removing those stale scratch files restored the clean committed checks.

## Refuted premises

The two real exports agree on the consumed shapes but can include annotations
absent from compact fixtures. Descriptor text alone cannot disqualify an
otherwise open field. Conversely, a known field name alone does not prove a
payload is accepted. Four initial variations constrained configuration, the
request envelope, the ID union or the tool response selector. Each incorrectly
admitted a synthetic launch. The new controls require refusal before launch.

The independent review also refuted the assumption that every Git-managed
PATH prefix belongs to the selected checkout. See F1 and the synthetic runtime
test. Both the full [real inspection run](evidence/phase-1/real-inspection.json)
and [instrumented replay](evidence/phase-1/probe-calls.json) were repeated on
the repaired controller. The final [reader audit](evidence/phase-1/reader-audit.json)
binds read_protocol and probe_codex to source SHA-256
a7a380cb3305f9435cecaabc923ee84a11e3f1b1a41ca2a0f213de16707b368d.
The quoted delimiter control in the [reproduction notes](evidence/phase-1/README.md)
exited 0. No second consumer of the raw export was introduced.

The additional range starting at 630216e7 exited 1. It compared two
intermediate implementations and requested fifteen dispositions against
that different baseline. The declared range starts at the frozen origin/main.
The final phase and cumulative comparisons retain the original anchors.
The linked Turn mutation initially expected a capability refusal. Both
versions correctly reported the higher priority event refusal because
the mutation also removed the event identity. The corrected test keeps
the standalone and linked expectations separate.

The inspection commands use codex_01774 and codex_01790 for the two
absolute trusted executable paths recorded by digest. Each invocation
returned the expected version and pending qualification with empty stderr.
The replay listings and the reader control are in the reproduction notes.

## Refactoring review

Refactors EXECUTED. The per-attempt file comparison and the persisted
route comparison now pass the same stability observation to require_stable.
The two checks observe different identities at different times. Both retain
the same public refusal under the approved model. The installed changed-route
cases and the model challenges cover the result. check_envelope shares the
object constraint checks for requests and notifications. No new runtime
module or additional owner of a qualification decision was needed. The
remaining F6 proposal would change the granularity of the approved model.

## Measured cost

The [planning reader](evidence/phase-1/cost.json) compared 82e306403f3fd0801221eebefa427fa69f096eff
with f74aa1af28741db8c25836f1c0140c4c2fc32119. The approval at d9fbcacd
has no revisions. The original and applied spec SHA-256 are both
d25b9747179169edd75112ef390325d97832d94291b678645b21e7f184a57308.
The file lists, planning exclusions, unknown paths and reason are in that report.

| Category | Original and applied range | Added | Ratio to upper bound |
|---|---:|---:|---:|
| source | 335–635 | 4918 | 7.74 |
| tests | 315–610 | 2232 | 3.66 |
| fixtures | 240–1400 | 78 | 0.06 |
| generated | 800–3500 | 5104 | 1.46 |

This comparison includes all three upstream integrations. The review isolates #256 against 80cd27ce.
Against that base the controller adds 603 lines and all changed Python
tests add 543 lines. The larger original comparison includes unrelated
roadmap work, generated component pages and reachability evidence. No
paths were unclassified. At the next estimate, separate integration and
generated inventory from product code and count tests on the frozen base.

## Boundary

One reviewer is one reviewer. The final repairs have no second independent
review. Static protocol evidence establishes no account validity, effective
feature inventory, native rollout timing, billing status or live usage on
0.179.0. The earlier supervised 0.177.4 pilot remains the only live evidence
cited. The selected executable and runtime path must be trusted. The probe
limits are acceptance and cleanup controls. No installation, push, tag,
issue update, repository setting change on GitHub or milestone close is
included. Scope approval covers only local use and the disposable beast-3
checkout. The frozen base does not track later changes on main.

## Open questions

- cost-source, next planning decision or close. Why did source add 4918 lines against 635, and how can we narrow the next addition?
- cost-tests, next planning decision or close. Why did tests add 2232 lines against 610, and how can we narrow the next addition?
- F6, owner at the next controller milestone. Should the contract tables become finer model observations and the temporary directory policy be generalized? The three approved operations and the private probe boundary limit this phase.
- Close sweep. Which protocol checks ran on real executables and which versions have measured turn evidence?
- Close sweep. What evidence distinguishes configuration drift from a protocol mismatch?
