---
milestone: python-safety-contracts
station: phase-2
scope: phase-2
skill: process-phase
date: 2026-12-06
gate:
  command: "ruling: delegated (auto=true) approved .planning/milestones/python-safety-contracts/notes/phase-2-spec.md sha256 ae9acda55cc6c23dcdd9983a6c6c244d1e8b9ae4a5d888cc2246d514cd3caf10"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/python-safety-contracts/notes/phase-2-spec.md
    sha256: ae9acda55cc6c23dcdd9983a6c6c244d1e8b9ae4a5d888cc2246d514cd3caf10
  - path: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/tuning.json
    sha256: b728d7daabe6bd21cf813942615c9ce55b860afdd8a0bd5757070c768c5f733c
  - path: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/tuning-answers.json
    sha256: 5a50b90e2aa04a59ffffd6a5b4fb8c1c36530e05f75e530d0be11f94828da7a1
  - path: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/README.md
    sha256: 36576609f498985a040bafa7a2a738014f567b625bf9cede6e91840de5831579
  - path: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/ruff-tuning.json
    sha256: 6f3d780e5b649ac935477262bea9389441df7918462c6de5397b0072c8dec2a8
  - path: tests/test_reachability.py
    sha256: dc89e4d5fe2e34f653e6cd9a071b39b8f9f8f6e8b10d4e90ffee15be2158287d
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-corpus-r2/BRIEF.md
    sha256: 0c8301bca32e4c2380f3c99f48e26ad62e7d5b59292f5e3ff9e06fa03f584093
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-corpus-r2/FINDINGS.md
    sha256: 3cfeb7dce227f8e243efed29db01d22a52c967089af5411af4e510c931bc98d9

---

# Phase 2 corpus and spec ruling

## Gate output (verbatim)

Delegated approval (auto=true), 2026-12-06, under the milestone invocation and intake. Approve the advisory interface, the bounded JSON syntax and temporary publication operations, and the locked tuning and historical assertions. Source baseline `ccfb31defb19b6ab5235ca8f0015d1d237e599e0`. Keep dynamic cases advisory and run the independent diff review with Claude Code.

## Holdback and review

Claude Code independently signed the substance of the ten tuning labels and authored a fresh four-case holdback. The full review is temporarily outside Git at `/private/tmp/python-safety-phase2-sealed-review.md`, SHA-256 `0763227e2cb23f8c5eda07cb289f99ac47cf6e161625ef378a4c8564d1944ca7`, to keep holdback source and labels out of implementation. The driver examined a view with the entire holdback block suppressed. Restore the original review only after pinning the checker. The remaining review findings are accounted for by the historical controls and the separate ledger.

## Red control

The new public test collected and exited 1 before implementation because the existing components CLI refused the unknown `safety` mode. Ruff’s four selected diagnostics returned no findings on the ten tuning cases. The existing reachability analysis supplies reliable calls and source spans but no exceptional ownership verdict.
