---
milestone: dependency-update-routing
station: "phase-4"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-4
date: 2026-12-11
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_routing.py tests/test_dependency_trial.py -q"
    exit: 0
    output: "111 passed in 0.80s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "changed against origin/main (fa7dc53): 138 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "$PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/components/scripts/components_index.py changed --base db1902ea0a817c3062b311f3ec2cb41020bc3e56 --strict"
    exit: 0
    output: "changed against db1902ea0a817c3062b311f3ec2cb41020bc3e56 (db1902e): 15 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "$PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/dependency-update-routing/notes/phase-4/reach-start.json --output $GATES/reach.json --summary"
    exit: 0
    output: "enforced local: 0 obligations, 0 missing"
  - command: "git diff --cached --check -- . :(exclude)**/diff.patch"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py -q"
    exit: 0
    output: "118 passed, 1 skipped in 476.23s (0:07:56)"
  - command: "coders_tool.py check --base db1902ea0a817c3062b311f3ec2cb41020bc3e56 --pending <private-message>"
    exit: 0
    output: "check: 1 commit(s) checked after db1902ea0a817c3062b311f3ec2cb41020bc3e56, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "milestone close record merged into main"
  reason: "Project policy selects focused controls here and the full suite in close CI."
evidence:
  - path: .planning/milestones/dependency-update-routing/notes/dependency-update-routing-plan.md
    sha256: 2d418cfed768d1f9607e1a0a1f91d71467529cc48e999fc178a1b0c252604a51
  - path: .planning/milestones/dependency-update-routing/notes/phase-4/admission.json
    sha256: 340c1ec30bf47735b4c9a192a1a6b1135ed55529b887dc08e7fd4b4d0c85a94f
  - path: .planning/milestones/dependency-update-routing/notes/phase-4/claude.json
    sha256: 9b341dd32c2840aadb8ac8fac44ccbb7c5bc810dd372d8fd24c92968a6ef5f90
  - path: .planning/milestones/dependency-update-routing/notes/phase-4/codex.json
    sha256: 1c53e7de11c5f6a5fa4802b4ccb53443ea3708ca9d0b10e9d74c50075db5ca20
  - path: .planning/milestones/dependency-update-routing/notes/phase-4/compatibility.py
    sha256: 28b085b991cde14e8735331bb8fd7b62a8fd199377e70163df369454f843a92d
  - path: .planning/milestones/dependency-update-routing/notes/phase-4/gate.md
    sha256: 5625537342e4b4b15ba703016a2b8bebc3cfcb364372ead8546583ffe12ee19c
  - path: .planning/milestones/dependency-update-routing/notes/phase-4/launch.md
    sha256: ef300f429536e3cf8fed67018359655923e0fb57fc396e879e78b38c8ba55373
  - path: .planning/milestones/dependency-update-routing/notes/phase-4/reach-report.json
    sha256: b0a4c8baee94db2f21446474ca502147749cd919d116f24c0b7c74d5b08bb6b1
  - path: .planning/milestones/dependency-update-routing/notes/phase-4/reach-start.json
    sha256: 98bdb62f6c723fd7c21416b12a1c9e1c02e663bd114d719077b9409745221a0d
  - path: .planning/milestones/dependency-update-routing/notes/phase-4/readiness.json
    sha256: 69b2bbcb1a14c62d629a96fff4120c839d9a434d56f784bedfd47a9f3eecc7e2
  - path: .planning/milestones/dependency-update-routing/notes/phase-4-spec.md
    sha256: ddde301d589d4d984126b0e750b542425db81d1f14eb84c337f746f374da9741
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-4-r1/BRIEF.md
    sha256: c2691c459220ec0452520b9c2ece41f0c65d4c5c6e289b49808d526c1c5ce209
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 1c21a5f24bc02f09b000d91072767d8d923bebbc5b42fcf931c1ae26edd0e60a
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-4-r1/brief.json
    sha256: a268267a4ec97e73c74fe7bbbda3099a89cb4636db29873b006a9a5f85f0b39f
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-4-r1/diff.patch
    sha256: 366bf365aed1f72e0737cd4d6a94358d6f645dbca43ccbc6e9e0d185e13c2926
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-4-r1/review.md
    sha256: cec46b3efae09a9956503595d496cdc089e4c2f94c05c165e16a02af57d79938
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-4-r1/run.json
    sha256: 39b171dc53fad188fd45aa70e20b46a4908a050f44bcfb9b01e7e9427933e1d1
  - path: .planning/milestones/dependency-update-routing/notes/trial/README.md
    sha256: 1308932702d60ea5015dc1aaa499e75a4cb99c967a98e89ef9f3a947fb8cbfdf
  - path: tests/test_dependency_routing.py
    sha256: 4b3677cfacb13e17a6aeeb27ba6d6520a785cb90d1352c0f49f6ecd3178fc0a7
  - path: tests/test_dependency_trial.py
    sha256: c6ed935498a0feda9989e3e5697f000faaba18a10e7e53945872c26400239670
---

# Claim

Retire coordinator routing. Native steering and frozen packet handling worked in two isolated CLI projects on a local response fixture.

## Gate output (verbatim)

Selected summary lines follow. Private directory names use variables.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_routing.py tests/test_dependency_trial.py -q
    111 passed in 0.80s
    exited 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main
    changed against origin/main (fa7dc53): 138 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exited 0

    $PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/components/scripts/components_index.py changed --base db1902ea0a817c3062b311f3ec2cb41020bc3e56 --strict
    changed against db1902ea0a817c3062b311f3ec2cb41020bc3e56 (db1902e): 15 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exited 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    skip: phase branch checker not installed
    exited 0

    $PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/dependency-update-routing/notes/phase-4/reach-start.json --output $GATES/reach.json --summary
    enforced local: 0 obligations, 0 missing
    exited 0

    git diff --cached --check -- . :(exclude)**/diff.patch
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py -q
    118 passed, 1 skipped in 476.23s (0:07:56)
    exited 0

    coders_tool.py check --base db1902ea0a817c3062b311f3ec2cb41020bc3e56 --pending <private-message>
    check: 1 commit(s) checked after db1902ea0a817c3062b311f3ec2cb41020bc3e56, 0 refused
    exited 0

## Driver capture

Released dvtm 0.1.91. Private journal and traces remain outside Git. The driver check used the controller's Codex session. Only the holder can recheck those observations.

    usage_capture.py arm --repo . --journal <private> --milestone dependency-update-routing --phase phase-4
    exited 0
    usage_capture.py check --repo . --journal <private> --milestone dependency-update-routing --phase phase-4 --harness codex --session <private>
    exited 0
    usage_capture.py check --repo . --journal <private> --milestone dependency-update-routing --phase phase-4 --harness codex --session <private> --completed <private>
    exited 0

## What changed

The 18 immutable observations and the R1 replay cases remain. The R2 pilot, R3 launcher and pilot instructions have been removed. This also removes phase-3-r2's hyphenated quota matcher from every active path. The [trial index](notes/trial/README.md) points to historical revisions. The new passive checks read the observations, review bytes, keyed verdicts, timings and artifact hashes. They recompute the six comparisons and confirm the inconclusive outcome. Before review, the retirement diff removed 2,024 lines and added 608 including the test transport, fixture controls and compatibility notes. The generated plugins and product sources remain byte-identical to fa7dc530.

The retirement assertions initially failed on the live entry points. The test transport also exposed a sandbox incompatibility in the preflight. Both implementation turns completed their own arm, live and completed commands above with 22 and 12 observations respectively. No trace issue was reported. The legacy review suite ran separately under load as recorded in the gate amendment. No selected file was dropped. The live panel campaign remained skipped outside the owner's authorization.

## Fresh project compatibility

[Launch appendix](notes/phase-4/launch.md) binds the executable digests, local sandbox and commands. Each command ran once. Both isolated projects ran a native CLI assignment followed by an ordinary steering message in the same conversation. The local HTTP fixture checked that the second request contained the first assignment and reply before the updated bytes. Both clients returned the new mapping. Each copied helper preserved its packet and refused the changed spec.

    "$PYTHON" "$F/compatibility.py" codex --cli "$CODEX_TEST_CLI"
    {"harness": "codex", "legacy_brief": true, "mapping_extracts_x": true, "model_requests": 2, "packet_unchanged": true, "resumed_history": true, "status": "ok", "tamper_refused": true}
    exited 0

    "$PYTHON" "$F/compatibility.py" claude --cli "$CLAUDE_TEST_CLI"
    {"harness": "claude", "legacy_brief": true, "mapping_extracts_x": true, "model_requests": 2, "packet_unchanged": true, "resumed_history": true, "status": "ok", "tamper_refused": true}
    exited 0

The local responses were scripted. This shows transport and packet compatibility only. The cases used no hosted inference and grant no panel qualification.

## Independent review

One frozen diff review through agy Neon High returned APPROVE with no findings. The packet omitted the end of the unchanged R1 scorer and did not supply all historical artifacts. The reviewer could not run tests. A local git diff --exit-code fb06f861 -- tests/fixtures/dependency_routing tests/test_dependency_routing.py exited 0. The passive regression read all saved trial artifacts. The local product comparison exited 0.

## Refactoring review

Keep the short regression independent of the retired implementation. The two CLI cases share one isolated project constructor, one history validator and one localhost transport. The distinct response shapes are isolated in their respective encoders. None of these test provisions belong in shared skills.

## Refuted premises

The review panel's file sandbox did not support both native help probes. Keep the CLI transport check and the shipped panel separate. This project does not use a required panel.

## Open questions

- The close owns the final historical digest replay, question sweep and release hold. C3 uses native steering under its separate intake. No live launch or publication follows here.
