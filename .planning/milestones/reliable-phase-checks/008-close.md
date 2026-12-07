---
milestone: reliable-phase-checks
station: close
scope: close
skill: process-milestone
date: 2026-12-06
gates:
  - command: "uv run --offline --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 12 --dist load -p no:cacheprovider tests -q -rs --tb=short"
    exit: 0
  - command: "python3.12 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py changed --base 6849821501549c992e404a3fc274e65e6176fcce --strict"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --range 6849821501549c992e404a3fc274e65e6176fcce..d3f4fe6277d3e65912f9f3dabaadabf69c17d249"
    exit: 0
  - command: "python3.12 skills/coders/scripts/coders_tool.py check --base 7a3b194a9386903ecfbd4d3e97ba9d4b29da4c15"
    exit: 0
evidence:
  - path: .planning/milestones/reliable-phase-checks/001-plan.md
    sha256: 00d12218c437b1eb7fdb3502cab9e9d9782694c64741cce9a24c67a4a60056d9
  - path: .planning/milestones/reliable-phase-checks/002-phase-1.md
    sha256: a856341f1201b189e2ea0c52b31c706591abd9028ae31244dfc6c615e675a7c4
  - path: .planning/milestones/reliable-phase-checks/003-phase-2.md
    sha256: f7e764a02935600fb459273a0d42f326c3f0e32884e4889b023848e57843e73a
  - path: .planning/milestones/reliable-phase-checks/004-phase-3.md
    sha256: 593b4b03faae4dd3b554c37c0674f1b33a8b490a601f4dc7b1e55eef8d50d17e
  - path: .planning/milestones/reliable-phase-checks/005-phase-4.md
    sha256: e5a9a0429cb2ae897b00aef1492188854d72f018cd39cb7800c0e34245644e71
  - path: .planning/milestones/reliable-phase-checks/006-phase-5.md
    sha256: 78916113b0a90eb353b2efbf87e0789d2e16ab64970b40813c503eb9db4e537d
  - path: .planning/milestones/reliable-phase-checks/007-close-repair.md
    sha256: 510e2d4f9ad12c21d1361a88658530c1228bb06957b9bebfbd98311183dfa390
  - path: .planning/milestones/reliable-phase-checks/notes/reliable-phase-checks-plan.md
    sha256: ef19d83baefbe1ff72572a322f6b3037d6e2c7cddf31f087a14f03b603c6cf23
  - path: .planning/milestones/reliable-phase-checks/notes/auto-intake.md
    sha256: b4c856a8da3be9beb5ed3f4857ad7ef54290d6880f26e693b150ea4e7df5b968
  - path: .planning/milestones/reliable-phase-checks/notes/close-sweep.md
    sha256: 7eda2815367e7f2372dc7f8b4173c08b5efe15623f04a9e999cbbf0cd03763fc
  - path: .planning/milestones/reliable-phase-checks/notes/close-verification.json
    sha256: 71ef0ebca0a610bc31eaa8f1daacbbc925fd0d8e274be13b20236a830a94400d
  - path: .planning/milestones/reliable-phase-checks/notes/close-tests.txt
    sha256: 0a062db21d8cb97f45ba1b57a3e0fb4b40ccac543ba9200275be9b483b57ebf3
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/plan-r1/FINDINGS.md
    sha256: 83a1ad58d87a438afd2190bd5384037b957ba0329f10375ade9467778c08881f
  - path: .planning/milestones/reliable-phase-checks/notes/close-review-addendum.md
    sha256: 8ca832161d38c264c00de697b9c5f6163c7875d8026092f3770e6cc44bbf79fb
  - path: .planning/milestones/reliable-phase-checks/notes/initial-close-suite.txt
    sha256: c71c1af19cb4b582eab59e6e92b9b9a71c79d3c68aac5dadf814aad74bbf1921
  - path: .planning/milestones/reliable-phase-checks/notes/wave-recovery-follow-up.md
    sha256: 67de60f77481a90977b39bc6f8bbfed8e7fd637a0215c50c5c9ffc1b230c2259
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/close-r1/BRIEF.md
    sha256: 612a0b8dc73bc282449000f98b5cdf5e7c8897b6e67f6a16bef672ccf14dfbe4
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/close-r1/brief.json
    sha256: 3899c02d94656fdd8302936c4bf1dd474e291ca1a462b45acde7899581a90034
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/close-r1/FINDINGS.md
    sha256: be65bd53392370929602fd171ceddef3ce4c94522c896d056e4e17e3b471eafb
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/close-r1/review.md
    sha256: b6a9d080e4a91334299f6ac4bb3e5114c18def6e0243b1b6986b90591d08477b
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/close-r1/run.json
    sha256: c9efa348b6a4df3444017f5adef32f15a4ec535c5f42c4e4aa185652ccc1f77e
---

# Delegated close ruling

The delegated close ruling (auto=true) accepts five completed phases under the owner’s milestone invocation and the named historical recovery residual. The exact plan accepted by the owner has SHA-256 `ef19d83baefbe1ff72572a322f6b3037d6e2c7cddf31f087a14f03b603c6cf23`. The tested checkout was `d3f4fe6277d3e65912f9f3dabaadabf69c17d249`. The owner authorization and one-per-phase and one-at-close review limit are recorded in the [intake](notes/auto-intake.md).

## Exit evidence

    1281 passed, 3 skipped in 176.95s (0:02:56)
    enforced cumulative: 25 obligations, 0 missing
    cumulative reachability exited 0

The successful full-suite output is in [close-tests.txt](notes/close-tests.txt). The [close repair](007-close-repair.md) records the first run and the compatibility fixes. The generated build, strict index, component comparison, coder attribution and immutable range exited 0. The suite used Python 3.11, 12 pytest workers and tested GND revision `391db8dea8f0fd488d1e07fce7fae34d3579bb52`.

The range target was `6849821501549c992e404a3fc274e65e6176fcce`. Its common base with the local milestone branch was `7a3b194a9386903ecfbd4d3e97ba9d4b29da4c15`. Plugin version 0.1.60 was built locally.

## Independent close review

Claude Opus independently reproduced the full suite exit and the build, index, coder and range results. It requested corrections to the evidence and follow-up tracking. The driver verified the attribution commands at the frozen candidate tips, retained the initial test output, documented the delegated full-suite runner, and recorded the separate local recovery follow-up. The [close review addendum](notes/close-review-addendum.md) records all five dispositions and the current-byte review boundary.

[Close review](notes/reviews/close-r1/review.md) · [Findings ledger](notes/reviews/close-r1/FINDINGS.md)

The helper observed all seven review rounds. File coverage at close was 136 current inputs under a review opinion and 63 changed inputs without a fresh review opinion. The phase and close gates establish the cited local evidence for repaired bytes.

## Questions and residuals

The [question sweep](notes/close-sweep.md) resolves or defers the plan’s recorded questions. The plugin maintainer owns the separate [historical wave recovery follow-up](notes/wave-recovery-follow-up.md) from issue #90. The scoped override covers candidates with the admission and review evidence described in Phase 3.

## Boundary

The milestone is closed on the local topic branch. GitHub publication, hosted CI and issue-state updates remain pending repository operations. The approved plan remains preserved.
