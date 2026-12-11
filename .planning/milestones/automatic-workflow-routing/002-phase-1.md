---
milestone: automatic-workflow-routing
station: phase-1
skill: process-phase
scope: phase-1
date: 2026-12-11
gates:
  - command: python -m pytest tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py tests/test_phase_branches.py -q --tb=short
    exit: 0
    output: "312 passed in 111.45s (0:01:51)"
  - command: python3.12 tests/workflow_routing/grade_traces.py --manifest tests/fixtures/workflow_routing_setup/live-phase-1.json --traces "$RUN/diagnostic-traces"
    exit: 0
    output: "32 expected observations, 0 unmet checks"
  - command: python3.12 plugins/dvtm/skills/components/scripts/components_index.py changed --base 841a71ea --strict
    exit: 0
slow_cadence:
  command: uv run --no-project --with pytest python -m pytest tests -q
  trigger: milestone close
  reason: focused gates cover phase 1
evidence:
  - path: .planning/milestones/automatic-workflow-routing/notes/phase-1-spec.md
    sha256: 00be6ef27d22cdc05f6ca9e9068d98fa769614bf42d724e687c1bd316cfe7429
  - path: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r5/review.md
    sha256: db2943481c5ac3e2a6c0744a9dff3178188ea5ddca8fd5ab349ad829c78f9151
  - path: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r5/run.json
    sha256: e16a81df2a56ffa8c7b215c7edac6b26b804644e152f2ed39d2fc06f866d35ed
  - path: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/measurement.json
    sha256: fa0defc6976dca5be516959397ebc1861d2c30acb1146ef92b8ab27cc187c775
  - path: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/grade.log
    sha256: aa3413b107347dfee83c8df5d0ff2f19d91da71e1e78b84c5a24d50125429bb1
  - path: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/replay.log
    sha256: 2b3e6dcf3496ad3544955f70fb3fa799dbdac5def1bbaeddc8a23765ba738377
  - path: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/candidate-offline.log
    sha256: e39eee117989116ae3ca350c0db8ff02371bd31086a517efcf083f26ffa25665
  - path: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/results.md
    sha256: 5b4d11a52cce82204a69711fe5eaf79c7facd626c5112e57c18dbfde1e951610
  - path: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/status-observation.json
    sha256: a8bb0f2dc4f96f572cc4db88dabdda6a3e8498c83977928c11e8747b6361c3b5
---

# Phase 1 — Repository setup and instruction routing

## What shipped

Setup validates the selected plugin or sync delivery for each harness, compares mixed-delivery settings and planning roots, and reconciles the repository instructions. Explicit owner invocation selects execution first. Implicit roadmap requests use read-only intake. The adopting repository retains its policy and unrelated instructions.

## Owner ruling and verification

On December 11 the owner explicitly accepted the corrected 32/32 replay of the fourth live batch. All 32 original recordings were retained. One successful Codex status read used Markdown. Correcting recognition of that response changed one field on one observation. The original grader exited 1. The replay exited 0. Gemini approved the implementation and collector correction in round 5.

The native completed-turn check exited 0 with 11 observations and no trace issues. Two tests selected system Python 3.9 in that turn. With Python 3.12 first on PATH all 306 tests exited 0 outside the measured turn. Adding six collector controls gave the focused result above. A0 exited 0 with “4 expected observations, 0 unmet checks”. The generated plugin check, strict component index check and staged commit checks exited 0. The pending attribution check, `coders_tool.py check --base 841a71ea --pending MESSAGE_FILE`, exited 0 with “check: 1 commit(s) checked after 841a71ea, 0 refused”.

## Refactoring review

None needed for the accepted cases. Setup delegates phase inspection to the existing reader and delivery to the existing sync and plugin builders. The collector interprets native observations separately from the grader that compares them with the frozen outcomes.

## Boundary and open questions

Phase 1 establishes instruction routing for the tested adopter configurations. Phase 2 owns automatic prompt context, hook registration, trust and callback coexistence. Phase 3 owns intercepted writes. Phase 4 must verify the collector against the commands that appear in its larger installed-artifact corpus, including the broader command forms raised in round 3 F6.

## Refuted premise

Successful phase-status reads can return Markdown. JSON-only status recognition incorrectly failed a compliant explicit invocation.
