---
milestone: reliable-phase-checks
station: "phase-3"
skill: process-phase
scope: phase-3
date: 2026-12-06
gates:
  - command: "uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_tools.py -k 'wave or audit or dedup' -q --tb=short"
    exit: 0
  - command: "uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_phase_branches.py tests/test_plugins.py -q --tb=short"
    exit: 0
  - command: "python3.12 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py changed --base f1cda1e --strict"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reliable-phase-checks/notes/phase-3-reach-start.json --summary"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --range origin/main..109a1b1"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --range 109a1b1..4a32a498c978793bcece50599df66877fe5167be"
    exit: 0
  - command: "python3.12 coders_tool.py check --base f1cda1e"
    exit: 0
evidence:
  - path: .planning/milestones/reliable-phase-checks/notes/phase-3-spec.md
    sha256: e4f0312bb715dbdacd9bfb50fa31f8ca180fee322f5661b5dbf08ef41dc454fe
  - path: .planning/milestones/reliable-phase-checks/notes/phase-3-owner-ruling.md
    sha256: 2f15b3005dce5ae7a3f07f82733b0a029ae54480d2dc2828d32e3ebe6439db48
  - path: .planning/milestones/reliable-phase-checks/notes/phase-3-readiness.json
    sha256: e9a223abb4b44333c4b4a38610b17da02babf2037117daaf7dbf370d12b2db9a
  - path: .planning/milestones/reliable-phase-checks/notes/phase-3-reach-start.json
    sha256: ab2f3998499728b3ab75b90cb394cae5d4eaac67a2de5332dd22c86e8aa8ddf8
  - path: .planning/milestones/reliable-phase-checks/notes/phase-3-amendment.md
    sha256: b92f9f3f4082ab2c8c9d5aada6f46399e741a42d93df50a1d8068226425a7656
  - path: .planning/milestones/reliable-phase-checks/notes/phase-3-reach-report.json
    sha256: 4ca9d181a7d537165e6c9952732e5011503e5380a988a57ab3cf77619ee762bb
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-3-r1/BRIEF.md
    sha256: aad88b68b7268cdeb41fbc7281fcb4f276a60d58c8e159962de29fed8ccad9dd
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-3-r1/brief.json
    sha256: a8d15e72663b62539385995c0abdb043e3ba15df9a929f2c963efb8af5054627
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-3-r1/diff.patch
    sha256: 88ea0fa4a245f75c0b01edd88b3c20278463acb255fc9c60d3c538a031a2b86d
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-3-r1/review.md
    sha256: bb8d1d43179bc2a34bdc4799f19058f973f0fb48bf3785f8448bfa6188f05ce3
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 0b29036dc801fb604342c98ab427fc46823cda82acab897b347d6259854e70ed
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-3-r1/run.json
    sha256: 3ef6e914d8b61b699e58012c009a30bd421650bddf43b39cf40205e2f5337a90
  - path: .devtools/reach-evidence.json
    sha256: 6aa412c7b9fe1615ff34990278d770310874d9dfb0d8adc58adcc2db1bc82155
---

# Claim

Phase 3’s P3.1 gates exited 0 on implementation commit `109a1b1` and fixture commit `4a32a498c978793bcece50599df66877fe5167be`. The waived finding, ruling, full candidate and independent audit evidence replay together. Successor waves retain their own audit requirements.

## Approved input and implementation

The [spec](notes/phase-3-spec.md) and [ruling](notes/phase-3-owner-ruling.md) govern the phase. The red corpus commit `6227ec0` reproduced default refusal and lacked the owner override, yielding three expected failures. The [amendment](notes/phase-3-amendment.md) records the exact-scope proof required after independent review. The released syntax adds a read-only proposal built from the checked findings and a marker tied to the admitted tree and candidate changes. The owner records that marker in the DEC. Acceptance retains both ends of an eligible rename, the unresolved audit result, the ruling and the selected candidate. Old ordinary receipts replay using the conditions under which they were written. The plugins were rebuilt at 0.1.57.

## Gate output

    15 passed, 261 deselected
    45 passed
    enforced cumulative: 20 obligations, 0 missing
    enforced local: 5 obligations, 0 missing
    component index exited 0
    search rules: no new findings
    component search exited 0
    check: 3 commit(s) checked, 0 refused

The phase entry used the managed hook selected with command-scoped Git configuration and recorded it in the [readiness report](notes/phase-3-readiness.json). The tests included first and successor wave admission, both individual and parallel audit evidence, an interrupted acceptance, stale rulings, reserved planning and older receipt compatibility.

## Independent review

One reviewer is one reviewer. Claude Opus requested changes on its pinned input. The driver reproduced the findings and repaired them. [Findings ledger](notes/reviews/phase-3-r1/FINDINGS.md). The repaired bytes carry the selected gate evidence. The original review digest remains in the run record.

## Boundary

Manual recovery for an already advanced branch with no acceptance receipt remains a separate plugin-maintainer follow-up. The scoped path keeps every audit prerequisite and uses the existing Git compare-and-swap.

## Open questions

- Carry F4 and issue #90’s historical recovery to the close sweep. The plugin maintainer owns that follow-up.

## Refuted premises

- A DEC ID in the register does not itself bind an approval to a specific refusal. The marker binds the evidence.
- Older accepted receipts could contain an otherwise protected source path for a Git rename. Their read condition differs from the new entry condition.

## Refactoring review

Reused NUL-delimited Git path decoding, the verified audit packet, the existing supervisor-path checks and the acceptance compare-and-swap. The legacy path classifier applies when replaying recorded ordinary decisions. The source and packaged driver use the same implementation.
