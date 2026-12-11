---
milestone: dependency-update-routing
station: "phase-2"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-11
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_routing.py -q"
    exit: 0
    output: "112 passed in 0.51s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "changed against origin/main (fa7dc53): 69 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "$PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/components/scripts/components_index.py changed --base d9418cc8f6f6aff4d9be02675a212fc7efca8912 --strict"
    exit: 0
    output: "changed against d9418cc8f6f6aff4d9be02675a212fc7efca8912 (d9418cc): 3 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "$PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/dependency-update-routing/notes/phase-2/reach-start.json --output $GATES/reach.json --summary"
    exit: 0
    output: "enforced local: 0 obligations, 0 missing"
  - command: "git diff --cached --check"
    exit: 0
    output: ""
  - command: "coders_tool.py check --base d9418cc8f6f6aff4d9be02675a212fc7efca8912 --pending <private-message>"
    exit: 0
    output: "check: 1 commit(s) checked after d9418cc8f6f6aff4d9be02675a212fc7efca8912, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "milestone close record merged into main"
  reason: "Project policy selects focused controls here and the full suite in close CI."
evidence:
  - path: .planning/milestones/dependency-update-routing/notes/dependency-update-routing-plan.md
    sha256: 2d418cfed768d1f9607e1a0a1f91d71467529cc48e999fc178a1b0c252604a51
  - path: .planning/milestones/dependency-update-routing/notes/phase-2/admission.json
    sha256: d613b0ef718fe905b47a5880465647e1620dae683d8f4994dccc680de911d768
  - path: .planning/milestones/dependency-update-routing/notes/phase-2/gate.md
    sha256: 5a7763bb628e04351fd062f4629e33ec82581b509fa2ad6ab8505c34855a71f4
  - path: .planning/milestones/dependency-update-routing/notes/phase-2/reach-report.json
    sha256: 6b6a2308b40e69efce1ade5c17490189e13900b539b65d1c5b07f78f4a768ad0
  - path: .planning/milestones/dependency-update-routing/notes/phase-2/reach-start.json
    sha256: eed52d5f1302fa8985f0e4e3edab093384376f58edeb100f99476245c319a4f7
  - path: .planning/milestones/dependency-update-routing/notes/phase-2/readiness.json
    sha256: 69b2bbcb1a14c62d629a96fff4120c839d9a434d56f784bedfd47a9f3eecc7e2
  - path: .planning/milestones/dependency-update-routing/notes/phase-2-spec.md
    sha256: a1d90b05b7d8d3ad80462df22383fd7b7ce890c5aa71e7f1a465212bfec74048
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-2-r1/BRIEF.md
    sha256: ba3227a0ba25b8b776ac70bd7d2a3221eab1e82bb3bffb160bdc53ba1a5c6991
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 42a4b19ee7e1652b58f2f000197d71cbf339e1dc4b9b42283a02ef62a7211d61
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-2-r1/brief.json
    sha256: 67321df6b64756e6dcaac65d934817d8b23405c59fc90a1a644abde24df3681f
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-2-r1/diff.patch
    sha256: 95ec03c10a50e49d46d7e703d5d676fd193c3dcc6379b1b30bd49a4bf7cf7a01
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-2-r1/review.md
    sha256: fe8c68f0029a6346d4b092bb460c7741e2a0b51a0e7df13544d77bb4fb7e4935
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-2-r1/run.json
    sha256: fe60703900558110f6b4ea4400b8c5d9091ca6259836caf590ddb65f8656915e
  - path: tests/dependency_routing_pilot.py
    sha256: 1f24f42cd26646fe39d90c020f0e9a1922dad8a7fc8507efaf88f60731f8a897
  - path: tests/fixtures/dependency_routing/PILOT.md
    sha256: 63ab3086944df5a46e7b05f12531f923e874bc3795b229958a82bfe98b54ed86
  - path: tests/test_dependency_routing.py
    sha256: e1ee6300b306818bef2df351e12b0a126161184d11a4f4a6972ceda497f5cf60
---

# Claim

The focused opt-in pilot checks exited 0, including a dependent history evaluated with the R1 oracle.

## Gate output (verbatim)

Selected summary lines follow. Private directory names use variables.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_routing.py -q
    112 passed in 0.51s
    exited 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main
    changed against origin/main (fa7dc53): 69 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exited 0

    $PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/components/scripts/components_index.py changed --base d9418cc8f6f6aff4d9be02675a212fc7efca8912 --strict
    changed against d9418cc8f6f6aff4d9be02675a212fc7efca8912 (d9418cc): 3 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exited 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    skip: phase branch checker not installed
    exited 0

    $PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/dependency-update-routing/notes/phase-2/reach-start.json --output $GATES/reach.json --summary
    enforced local: 0 obligations, 0 missing
    exited 0

    git diff --cached --check
    exited 0

    coders_tool.py check --base d9418cc8f6f6aff4d9be02675a212fc7efca8912 --pending <private-message>
    check: 1 commit(s) checked after d9418cc8f6f6aff4d9be02675a212fc7efca8912, 0 refused
    exited 0

## Driver capture

Released dvtm 0.1.91. Private journal and traces remain outside Git. The driver check used the controller's Codex session. Only the holder can recheck those observations.

    usage_capture.py arm --repo . --journal <private> --milestone dependency-update-routing --phase phase-2
    exited 0
    usage_capture.py check --repo . --journal <private> --milestone dependency-update-routing --phase phase-2 --harness codex --session <private>
    exited 0
    usage_capture.py check --repo . --journal <private> --milestone dependency-update-routing --phase phase-2 --harness codex --session <private> --completed <private>
    exited 0

## What shipped

The serial coordinator in tests/dependency_routing_pilot.py pins publications by digest. It sends copied notices only to active assigned consumers and checks current bytes before accepting a reported revision. The PILOT.md example shows how to resume after a missed notice. The driver check produced 17 observations with no trace issues. Seven pilot cases initially failed while all 104 R1 controls succeeded. The final focused gate exercised 112 cases. The pilot is 180 lines, plus 249 added test lines and 72 instruction lines. The extra tests check cross-contract digest reuse and tampering after verification.

The coordinator also loaded the actual component_runs facts. cleanup.scan appeared as a candidate for handoff.notes. Only a declared consumer received each notice. Five publications verified, four stale integrations were refused and reverse acknowledgements left the latest digest unchanged.

## Independent review

One Neon reviewer returned APPROVE on the frozen phase diff after checking authority, recovery, stale integration and the example. A path spelling can alias an earlier file on a case-insensitive volume. Preserve immutable driver-owned paths. Do not rely on string comparison to detect an overwrite. It could not execute tests. Review status and the ledger identify the reviewed files. The delivery channel is supplied by the serial driver.

## Refactoring review

None needed. Authority, identity, current publication and byte checks share the same private methods. The test oracle deliberately remains independent of the pilot and must not use its validation code.

## Boundary

This is a process-local opt-in pilot in tests. The two harness labels exercise the portable restart contract. Actual fresh-project checks belong to R4. No estimate of live costs or default rollout follows. The implementation assumes trusted serial assignment and a driver-owned artifact root.

## Open questions

- R3 measures paired outcomes and relay time. R4 retains or retires the pilot under that decision.
