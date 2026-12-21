---
milestone: approved-archive-exclusions
station: close
skill: dvtm:process-milestone
scope: close
date: 2026-12-21
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k approved_planning_archive"
    exit: 0
    output: "24 passed, 1219 deselected in 80.86s (0:01:20)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k \"workflow_directory_alias or workflow_index_verification\""
    exit: 0
    output: "51 passed, 1192 deselected in 113.40s (0:01:53)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k \"scope_pin or scope_refresh or scope_approval\""
    exit: 0
    output: "51 passed, 261 deselected in 154.42s (0:02:34)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=7ba7907bd1fb2d6eed61ccfa353c52744d50177d790538803a3bec6752dbc681"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "component search exited 0"
  - command: "../.venv/bin/python ../released/skills/process-phase/scripts/review_tool.py status .planning/milestones/approved-archive-exclusions/notes/reviews"
    exit: 0
    output: "All four review rounds complete."
  - command: "ruling: delegated (auto=true) approved procedural close of approved-archive-exclusions, plan 97956ce81c43baf44f3efab89dac3bf3b30f2a695ce4eeee9817133e15cf7fe0, evidence ac8682dc530bda34339b171dd637f8e7213b0191410ffd203827532faf5ee0b3"
    exit: "n/a -- ruling"
    output: "One phase completed locally."
evidence:
  - path: .planning/milestones/approved-archive-exclusions/notes/approved-archive-exclusions-plan.md
    sha256: 97956ce81c43baf44f3efab89dac3bf3b30f2a695ce4eeee9817133e15cf7fe0
  - path: .planning/milestones/approved-archive-exclusions/001-plan.md
    sha256: 07829a88e088b9ba4ba2adba87203566e2f513a6c5720e9402e3f98b43f4a963
  - path: .planning/milestones/approved-archive-exclusions/002-phase-1.md
    sha256: 08c1d8bab76496dcd50f0a6bdda8c9cabf9c9ec436b5882c575f719d704a5f35
  - path: .planning/milestones/approved-archive-exclusions/notes/auto-intake.md
    sha256: 67e09c3c192eab353e434597c57f22b071ddc8925a6dcce6a9bd8c592d9ee2c3
  - path: .planning/milestones/approved-archive-exclusions/notes/close-sweep.md
    sha256: d65c57411509543d78efa5bc1386ac168018a7b03cc186d0d963d189e5921b33
  - path: .planning/milestones/approved-archive-exclusions/evidence/close/verification.json
    sha256: ac8682dc530bda34339b171dd637f8e7213b0191410ffd203827532faf5ee0b3
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/close-r1/BRIEF.md
    sha256: b3e241d90ecb4a9f65b893568c48c70f17221c2a19a68ea41c73a2032481f46a
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/close-r1/brief.json
    sha256: e6424c998ced3033f111d0e7a6c31b9e3d5fbe5163629460f61838716475c9e5
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/close-r1/review.md
    sha256: 88b7c18eeaec36aff9c6997d0be299615dc82cf6e75b9c2fc7faf66d93456884
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/close-r1/run.json
    sha256: cb8f9f9d7f7c8c44ae480f3625551c357db0216599725759e1c525e063e9173e
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/close-r1/FINDINGS.md
    sha256: 7af4af2ce63c43fa5db49cebfa8db700422309a61e204ef8d76accae14ec0daf
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/verification-r1/BRIEF.md
    sha256: 11591016d323d0720b1d894da7e363c78c60333f3ddaf181718f04d92212ced2
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/verification-r1/brief.json
    sha256: 87e6ac3ba8e168650492b24f5fe204558543e7319f629c43a7240d04f1b8e14c
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/verification-r1/review.md
    sha256: f8bc2cd2afbca060ea573725e16df52f98db8e915d1cc9b0b5c614e6b895976f
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/verification-r1/run.json
    sha256: 3b7987e6bbab388248484ef8eb547931a078ced1ab7e3ab0d5f1daa2d90a848a
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/verification-r1/FINDINGS.md
    sha256: 0c2a05c8916884cb30e4906c0d9458348a6dab95f306e98b89d0b89ae96e3476
---

# Local procedural close for issue 238

One planned phase completed. The [phase record](002-phase-1.md) and
[observations](evidence/phase-1/observations.md) discharge O1–O4 on
base `34e4d29a`. In both plugin readers a tracked root .planning link
admits a reviewed archive at its real location under milestones/NAME.
The issue fixture returned only the application module in both layouts.

## Gate output (verbatim)

    False ['src/demo/__init__.py']
    True ['src/demo/__init__.py']

    24 passed, 1219 deselected in 80.86s (0:01:20)
    51 passed, 1192 deselected in 113.40s (0:01:53)
    51 passed, 261 deselected in 154.42s (0:02:34)

The [verification results](evidence/close/verification.json) and
[phase record](002-phase-1.md) retain the exact revisions. The fixture
that hit a Git temporary-file error exited 0 alone, then all 51 scope
cases exited 0 in a fresh temporary directory on the same product bytes.
The same reader, tests and site remain at the close. No wider suite ran.

## Independent review and ruling

Claude Code, claude-fable-5-2 at high effort, returned APPROVE in
[close-r1](notes/reviews/close-r1/review.md) on the four inputs at
32202309. The [ledger](notes/reviews/close-r1/FINDINGS.md) records five
completeness findings. The [sweep](notes/close-sweep.md) at 3a98dd5c
binds the owner history, separates the earlier check ranges, assigns
the integration work, limits the completion claim and identifies the
two phase follow-ups. The close reviewer did not judge the later sweep
or this record.

[Verification-r1](notes/reviews/verification-r1/review.md) returned
APPROVE with no findings for the final tests, site and search proof
at 3a98dd5c. The released helper then reported all four rounds finished
and exited 0 across the reviews folder. All four authorized calls were
used. Independent reviews used read-only inspection. The driver collected
the test and gate results on beast-3.

> Delegated approval (auto=true), 2026-12-21. Close approved-archive-exclusions
> on the verified local topic under the [owner's instruction](notes/auto-intake.md).
> Accept the literal link boundary and retain the guide and integration
> follow-ups below. Driver usage is unavailable under the owner's explicit
> exception. This ruling grants no publication authority.

## Open-questions sweep

| Source | Disposition |
|---|---|
| 001, eligible paths | Resolved by 002 O1–O2. Only content-pinned real directories strictly below a named milestone qualify. Source roots in either direction, overlapping links and stale authority still refuse. |
| 001, retargeting | Resolved by 002 O3. An unstaged mismatch is unsafe. A staged change to the raw link digest invalidates the proof until reverification. |
| 002, cost-source | Resolved. Of 78 source lines, 51 were component, scope and reachability evidence and 27 other additions. Estimate that evidence separately in future work. |
| 002, renamed planning folder | Accepted residual. The literal root .planning name governs even with a different planning_dir. The dev-tools owner retains any broader rule under #238 phase-1-r1 F1 before extending alias support. |
| 002, guide | Deferred to the dev-tools owner for #238 phase-1-r1 F4 during integration with #251, before a PR. Add the root and ancestor wording to build.md and renew the parity pins. The site already carries both limits. |
| close-r1 F3, changed main | Deferred to the dev-tools owner before a #238 PR. Keep #251's path pins, reconcile the CI content pin, version and generated files, approve the resulting scope, refresh the proof and rerun checks and review on those bytes. |

## Refuted premises

The generated build guide differs from its source. Its corrected hash
and the revised phase-layout guard are recorded in 002. No plan repair
or unanswered question remains.

## Refactoring review

None needed. The existing scope reader serves workflow entry and
scope-refresh. No phase deferred a refactor.

## Boundary

This is a procedural close. Native setup reported BAD_APPROVAL, and no
native phase receipt, token coverage, attest-close or native close is
claimed. The plan approval digest in 001 refers to the intake at that
revision. This record binds the appended intake at 2718df4a. The staged
check in the verification file covered tree 59bb86b6. The additional
range replay through 32202309 covered nine commits. The final commit's
checks are reported separately after the record exists.

O4 applies to the tested base only. The owner-approved scope digest does
not transfer to an integration with [#251](https://github.com/vasiloglou/dev-tools/pull/251).
No push, PR, merge, release tag or GitHub issue update was made.

## Open questions

None.
