---
milestone: python-safety-contracts
station: phase-1
scope: phase-1
skill: process-phase
date: 2026-12-06
gate:
  command: "ruling: delegated (auto=true) approved .planning/milestones/python-safety-contracts/notes/phase-1-spec.md sha256 cc29d833ad3885fa5ed7339939580a762fc69930515f3e8d9bc4d7a3a09b8540"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/python-safety-contracts/notes/phase-1-spec.md
    sha256: cc29d833ad3885fa5ed7339939580a762fc69930515f3e8d9bc4d7a3a09b8540
  - path: .planning/milestones/python-safety-contracts/notes/phase-1-corpus/README.md
    sha256: 59fc840ea006c1001c7da8b75c19d1b4706712ce774f7c773472de5430b4732b
  - path: .planning/milestones/python-safety-contracts/notes/phase-1-corpus/answers.md
    sha256: 1f8e5a1c02965e8ead84299725a51d25f72e7fa3a3655ed1e812689e2bfa2d69
  - path: .planning/milestones/python-safety-contracts/notes/phase-1-baseline.md
    sha256: 3fe9b0e6cac52a571ee81e18c37fe89806f10fa5f311405325849482a9848602
  - path: .planning/milestones/python-safety-contracts/notes/phase-1-reach-start.json
    sha256: ed7c5e14c44b85b174920c903537cb7afb4be99b791e058d1ee55db4c315bbd1
  - path: tests/test_sync.py
    sha256: 84ab8638f001a075933b46500f43b37caf2443c91911b5367fba740e71c93e2a
  - path: tests/test_reach_gate.py
    sha256: c225dbd417fe64e2d0ee9b9f5386559d3cd116d74c7dfae8fa64f4fb020cc5f4

---

# Phase 1 corpus and spec ruling

## Gate output (verbatim)

Delegated approval (auto=true), 2026-12-06. The owner invoked `@dvtm:process-milestone python-safety-contracts auto=true`. Approve the Phase 1 corpus and spec only, including the input-error exit, temporary-file ownership and the scoped historical reader and delivery controls. The selected owner-gate instrument is the corpus paired with the exact executable tests and answer digests above. Independent diff review uses the project’s Claude Code instrument. Use one focused round with one follow-up if findings require a repair review. See [auto intake](notes/auto-intake.md) for review scope.

## Evidence and boundary

The isolated phase baseline retains five independent red results and three positive controls. The observed failures corroborate the exact test expectations. Phase 1 was already approved in the independently reviewed milestone baseline. The separate review of the Phase 6 amendment does not change the Phase 1 scope. Product changes follow this ruling.
