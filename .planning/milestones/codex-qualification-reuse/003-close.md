---
milestone: codex-qualification-reuse
station: close
skill: dvtm:process-milestone
scope: close
date: 2026-12-22
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_reuse"
    exit: 0
    output: "4 passed in 24.58s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_concurrency"
    exit: 0
    output: "2 passed in 7.71s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_identity"
    exit: 0
    output: "12 passed in 9.73s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_authority"
    exit: 0
    output: "2 passed in 1.94s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_status"
    exit: 0
    output: "4 passed in 17.68s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py"
    exit: 0
    output: "284 passed in 246.08s (0:04:06)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py tests/test_process_roadmap_dispatch.py tests/test_usage_journey.py"
    exit: 0
    output: "392 passed in 624.92s (0:10:24)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)"
    exit: 0
    output: "No output"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "No output"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "enforced cumulative: 8 obligations, 0 missing / 14 commits checked"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=722f38c617528796dc26b74926f3add60666a45cc2794b29afb339c60017ae97"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q \"$D/close_controls.py\" --tb=short"
    exit: 1
    output: "4 failed in 14.66s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q \"$D/close_cases.py\" --tb=short"
    exit: 1
    output: "2 failed, 4 passed in 22.90s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q \"$D/close_origin.py\" --tb=short"
    exit: 1
    output: "2 failed, 2 passed in 10.48s"
  - command: "\"$P/bin/dvt-python\" \"$H\" run \"$R\" --reviewer claude --no-reuse-session --wait"
    exit: 143
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q \"$D/close_cases.py\" \"$D/close_origin.py\" --tb=short"
    exit: 0
    output: "10 passed in 43.15s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py -k \"qualification_late_refusal or qualification_replacement or refused_invalidation or qualification_binding or qualification_reuse\" --tb=short"
    exit: 0
    output: "22 passed, 264 deselected in 117.66s (0:01:57)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py -k \"qualification_terminal_gap or settle_qualification or qualification_crash or bound_recovery or work_recovery\" --tb=short"
    exit: 0
    output: "20 passed, 266 deselected in 72.88s (0:01:12)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py -k \"qualification_variants or clear_after_drift or qualification_clear_during_prepare or qualification_private_record or qualification_retry_limit\" --tb=short"
    exit: 0
    output: "10 passed, 276 deselected in 64.77s (0:01:04)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_review_settled_recovery --tb=short"
    exit: 0
    output: "6 passed in 23.49s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k 'selected_phase_recovery' --tb=short"
    exit: 0
    output: "7 passed, 435 deselected in 53.44s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_regression_worker tests/test_process_roadmap.py::test_dispatch_qualification_reuse --tb=short"
    exit: 0
    output: "5 passed in 77.21s (0:01:17)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 23e4cf4a89dc54000ca45cf346f9c7ed1d36d0d4"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" pr --target origin/main --head HEAD --summary"
    exit: 1
    output: "enforced cumulative: 8 obligations, 8 missing"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" pr --target origin/main --head HEAD --summary"
    exit: 0
    output: "enforced cumulative: 8 obligations, 0 missing"
  - command: "\"$HOOK/bin/dvt-python\" -I \"$HOOK/skills/commit-checks/scripts/check.py\" --root \"$PWD\" --staged"
    exit: 0
    output: "component search exited 0"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 23e4cf4a89dc54000ca45cf346f9c7ed1d36d0d4 --pending \"$D/close-message\""
    exit: 1
    output: "fail: 2614b5b89b4e test(phase-1): expose missing supervised qualification in both plugins — no Coded-By trailer ('tests/test_usage_controller.py')\ncheck: 8 commit(s) checked after 23e4cf4a89dc54000ca45cf346f9c7ed1d36d0d4, 1 refused"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 695a859bb381a9292417a691cfdf0a0a981d69f9 --pending \"$D/close-message\""
    exit: 0
    output: "check: 1 commit(s) checked after 695a859bb381a9292417a691cfdf0a0a981d69f9, 0 refused"
  - command: "ruling: owner approved .planning/milestones/codex-qualification-reuse/notes/codex-qualification-reuse-plan.md sha256 23a02e6e4b9c5a41ee5300a5cd4544be302205dc6bec2d69afa9ae7ff269c4f2"
    exit: "n/a -- ruling"
slow_cadence:
  command: "bash devtools/ci_local.sh parity"
  trigger: "Explicit owner request or separately scoped paired installation check"
  reason: "The owner limited final verification to affected tests. The earlier paired run covered af843b68 only."
evidence:
  - path: .planning/milestones/codex-qualification-reuse/README.md
    sha256: af48b0ef1b93d58fa9510e2723d9474a33bcdf1c1a29535f6cf3bbfedd9267c8
  - path: .planning/milestones/codex-qualification-reuse/notes/close-question-sweep.md
    sha256: 717f5f97e078fc772f76b156e581506a307c9fe6fe3f9c221f00f0b17668aef2
  - path: .planning/milestones/codex-qualification-reuse/evidence/close/observations.json
    sha256: 8ff90e5286c7a8d5394dc977376e1fa14d870f27bccd1ef30532b219a10e9c56
  - path: .planning/milestones/codex-qualification-reuse/evidence/close/verification.json
    sha256: 9ec05b8621ebd6ae984b8f05f0c3f2bb1de9b83fb38dd4cf4509dfe2d4808354
  - path: .planning/milestones/codex-qualification-reuse/notes/reviews/close-r1/BRIEF.md
    sha256: 4b77bb3bbe0eaf69704fd0e34d5363f7a9e19209a64bad5b9bacb55e9b770ca6
  - path: .planning/milestones/codex-qualification-reuse/notes/reviews/close-r1/FINDINGS.md
    sha256: 6edb830efc91aa58b138d8291a7c873e1a03c6dc1a914db9629b3d72e794c6c9
  - path: .planning/milestones/codex-qualification-reuse/notes/reviews/close-r1/brief.json
    sha256: fc2619b42af0328b90b3086dfa65207aa35c22506186ac33e974d70df13538e3
  - path: .planning/milestones/codex-qualification-reuse/notes/reviews/close-r1/review.md
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/codex-qualification-reuse/notes/reviews/close-r1/run.json
    sha256: 942ff2bec88dcafdafc7ee68000d51a67dd48ee2b0fbd19c679e66fca0cf8c13
  - path: .planning/milestones/codex-qualification-reuse/001-plan.md
    sha256: 3ab39c68ddb8369d11fb037681c609c5ab4b38b793b9d1c0b2d75e1c85077956
  - path: .planning/milestones/codex-qualification-reuse/002-phase-1.md
    sha256: 26de35cc3251014e11f7fc2db1bb621a22f78528cf49ab2fb3306a3fd545ccac
  - path: .planning/milestones/codex-qualification-reuse/notes/codex-qualification-reuse-plan.md
    sha256: 23a02e6e4b9c5a41ee5300a5cd4544be302205dc6bec2d69afa9ae7ff269c4f2
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-spec.md
    sha256: e54de44a7e866bf21e9be53f9412e8cef6588cf70fcc5c7dc454c4e3f8d6a4a5
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-capture.md
    sha256: 1d488769d46e71b21d61e580d4d7de0173986faeb2c76d71f160ab5dc3a6d492
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-attribution.md
    sha256: 4c936f6323438e6d67248e6a91b305378b85af1ac878528a02d7eac34adbf584
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-qualification-repair.md
    sha256: 27a7480d583aeee8d23b1578b1342e99671dfaa9b46279ba1fc452147b1cba7a
  - path: .planning/milestones/codex-qualification-reuse/evidence/close/controls.md
    sha256: bd1c1760a29e5f91c283c85797cedb4bf032f429e2d38504a6f393a8f20b94d3
  - path: .planning/milestones/codex-qualification-reuse/evidence/phase-1/cost.json
    sha256: e3298f001b3161ae10a824210ed7e9b1ec61510711a07779755ff0825a3eecec
  - path: .planning/milestones/codex-qualification-reuse/evidence/phase-1/comparisons.json
    sha256: 4d21b074f2face8fd65c9808b1c9ae217aed9170f63400c9b33392d9f4615eec
  - path: skills/coders/scripts/usage_controller.py
    sha256: 13472eaa764903f3779e75f1b450d75f261096bfabcaef7c65295c37ee4eeaa8
  - path: tests/test_usage_progress.py
    sha256: 03228a5c3ec89f22a59076664f3b0dda4a8fa53146df57f218902a35441510bb
  - path: skills/coders/SKILL.md
    sha256: a9a5bef82da753c071902fb4e933ef2539d770a009f47a466bbd2cdc57577285
  - path: skills/milestone/process-roadmap/references/dispatch.md
    sha256: 75756560aba4d5cc61d4717cdca777aeecff51a8dfb2df23b047f63c9f789a12
  - path: skills/milestone/process-roadmap/scripts/dispatch.py
    sha256: a7ff9039e92171138e4ef3f984c086bc68eddf26c8759b87bb8569980f9bce45
  - path: skills/milestone/process-roadmap/scripts/worker.py
    sha256: cba2926df72ca55c04eee73e6319a0ec46be72781b6e6b783bc4eaf402fd952b
  - path: tests/test_process_roadmap.py
    sha256: 881ea6ba5bcbc07aabb3556f708babeb77c2a5e123d88dee467974aba22dbfc6
  - path: .devtools/components/COMPONENTS.md
    sha256: 4a4f1b9f49345b01c9c2f8959578cf777b7fcfb7fb013035654ac40d73e64350
  - path: .devtools/reach-evidence.json
    sha256: d6358f796d4a4e4ce03f9cb5e64df4c0937725ff5b3ddd19b811a9e458be3710
  - path: devtools/PLUGIN_VERSION
    sha256: 6fcd62fddf1e5b73ab4c2e6cae4e82e13be4350264a2b9de71b7fe91114ca5e0
  - path: plugins/dvtm/skills/coders/scripts/usage_controller.py
    sha256: 13472eaa764903f3779e75f1b450d75f261096bfabcaef7c65295c37ee4eeaa8
  - path: plugins/dvtm/skills/process-roadmap/scripts/worker.py
    sha256: cba2926df72ca55c04eee73e6319a0ec46be72781b6e6b783bc4eaf402fd952b
  - path: plugins/dvtm/skills/process-roadmap/scripts/dispatch.py
    sha256: a7ff9039e92171138e4ef3f984c086bc68eddf26c8759b87bb8569980f9bce45
  - path: plugins/dvtp/skills/coders/scripts/usage_controller.py
    sha256: 13472eaa764903f3779e75f1b450d75f261096bfabcaef7c65295c37ee4eeaa8
  - path: plugins/dvtp/skills/process-roadmap/scripts/worker.py
    sha256: cba2926df72ca55c04eee73e6319a0ec46be72781b6e6b783bc4eaf402fd952b
  - path: plugins/dvtp/skills/process-roadmap/scripts/dispatch.py
    sha256: a7ff9039e92171138e4ef3f984c086bc68eddf26c8759b87bb8569980f9bce45
  - path: .planning/milestones/codex-qualification-reuse/evidence/close/final.json
    sha256: 0de3d03a56dabb27d30bd88da4c0f80accbb2b70c250de182ec098d2dfe0197a
  - path: .planning/milestones/codex-qualification-reuse/notes/close-ruling.md
    sha256: 812805da9320663742ac45a0f6df4b14312fbf676c3008867a1db35ce1a50705
---

# Claim

The owner directed local close of #264 after one completed phase. The
first authorized supervised run can qualify a Codex version, account,
workspace and exact model. Later sessions and branches under the same
OS user can reuse matching proof. Each checkout retains its own authority,
charges and recovery journal.

## Outcome

[Phase 1](002-phase-1.md) covers reuse across checkouts (O1), concurrent
access and recovery (O2), identity and invalidation (O3), local authority
and accounting (O4), and both installed packages and guides (O5).
The [repairs](notes/phase-1-qualification-repair.md) at b69a4ba2 address
the two failures found during close. Merge 695a859b integrated #267 at
23e4cf4a and rebuilt both packages at 0.2.116. Commit aa4377f8 updated
the comparison base for eight unchanged controller cases.

## Independent review

The phase review is recorded in 002. The owner stopped close-r1 on
af843b68. The [run](notes/reviews/close-r1/run.json) exited 143 without
a verdict. The owner waived further reviews. None followed.

## Open-questions sweep

The [sweep](notes/close-question-sweep.md) covers the plan and both records.
The installed example charged one qualification and two work turns.
A changed identity, version or model needs matching evidence. Unknown
outcomes block reuse. Future estimates should count component listings
and reach evidence separately. The owner retains the live identity
question before any pilot and the #256 design carryover under D7.

## Refuted premises

A late refusal could displace another checkout's valid proof. A crash
after the terminal event could also leave a charge that could not be
settled. Replacement now preserves the prior binding until verified.
The original supervisor can settle the interrupted charge after an
audit. Missing proof still needs a fresh authorized measurement.

## Refactoring review

Phase 1 shared thread preparation. The repairs centralized the choice
of prior evidence and audit target. No further structural change was
required for the two failures.

## Owner ruling

The [owner ruling](notes/close-ruling.md) of 2026-12-22 UTC limits
this close to local commits and affected verification on beast-3.

## Gate output (verbatim)

> go ahead and integrate #267, run only the affected focused tests on beast-3, commit locally and finish the milestone close for #264. No more reviews.

The original verification and observations cover af843b68 only. The
[controls](evidence/close/controls.md) distinguish the initial experiment
from two corrected reproductions. Both reproduced before repair. The
[final evidence](evidence/close/final.json) separates the 68 repair cases
from the 12 integration cases. Both integration selections, the plugin
build comparison and strict component index exited 0.

```text
7 passed, 435 deselected in 53.44s
5 passed in 77.21s (0:01:17)
enforced cumulative: 8 obligations, 8 missing
enforced cumulative: 8 obligations, 0 missing
fail: 2614b5b89b4e test(phase-1): expose missing supervised qualification in both plugins — no Coded-By trailer ('tests/test_usage_controller.py')
check: 8 commit(s) checked after 23e4cf4a89dc54000ca45cf346f9c7ed1d36d0d4, 1 refused
check: 1 commit(s) checked after 695a859bb381a9292417a691cfdf0a0a981d69f9, 0 refused
```

The cumulative evidence check exited 1 at 695a859b and 0 at aa4377f8.
The attribution check against #267 exited 1 for the existing exception
at 2614b5b8. The pending comparison from the merge exited 0.

## Boundary

This is a procedural local close without native attestation. The phase 1
development capture exception and [attribution ruling](notes/phase-1-attribution.md)
for 2614b5b8 and imported f6c77d0d remain in effect. Product capture
requirements remain unchanged. The evidence uses offline fixtures.
Starting Desktop alone does not perform qualification. No live pilot,
settings change, push, publication or GitHub issue closure is included.

## Open questions

None beyond the assigned carryovers in the sweep.
