---
milestone: objective-coverage
station: plan
skill: start-milestone
scope: plan
date: 2026-12-30
gate:
  command: "ruling: delegated (auto=true) amended .planning/milestones/objective-coverage/notes/objective-coverage-plan.md sha256 591f2170a86b97533ab8c70b2c72c0945bc0913cecbd181ab40136129596dfe9"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/objective-coverage/005-plan.md
    sha256: bc58a539e81df9a6d6efc854ac0e4e58172c7cb25c9549f1813c741f13e22475
  - path: .planning/milestones/objective-coverage/006-phase-3.md
    sha256: 922f02c78090f333d0b4221daf50cf939ebc59af2317c9e602d4ae0595dce71e
  - path: .planning/milestones/objective-coverage/notes/auto-intake.md
    sha256: 02466babff1d1710d71fb9794262c5388de57e92cc1225d7688e070a44613a6d
  - path: .planning/milestones/objective-coverage/notes/objective-coverage-plan.md
    sha256: 591f2170a86b97533ab8c70b2c72c0945bc0913cecbd181ab40136129596dfe9
  - path: .planning/milestones/objective-coverage/notes/phase-3-observations.json
    sha256: 2fa73f4dee9048ad2e6d1b5f353102728f6037800dadcd5cebe6d2b329c3520b
  - path: .planning/milestones/objective-coverage/notes/reviews/close-attempt-1/BRIEF.md
    sha256: 8987ac7a7093a78f99eb36b57b0eba2767331ed5065c9e392f1e96e289450bd1
  - path: .planning/milestones/objective-coverage/notes/reviews/close-attempt-1/FINDINGS.md
    sha256: bdffeb5daee455a7fb14acb3f1e6bd9bad1ee3f80d809875e3c2a77e6bb4ee65
  - path: .planning/milestones/objective-coverage/notes/reviews/close-attempt-1/brief.json
    sha256: 980a6b9d42914d716f270f9bc88e2e71b6089b8bc66f3363aabd22c8d336a959
  - path: .planning/milestones/objective-coverage/notes/reviews/close-attempt-1/review.md
    sha256: 2907b55b4a9a2d7f9087f4e3e4979f349666e68fd6ef83691aafe7795f3b0a2c
  - path: .planning/milestones/objective-coverage/notes/reviews/close-attempt-1/run.json
    sha256: f3f65d239de95ce746cf74a75b9fe8cbc2d067eebf30772ded79f1885eace1e8
  - path: .planning/milestones/objective-coverage/notes/reviews/plan-r2/BRIEF.md
    sha256: 8548f9932c26b143d53f8fbfe41e86e9d6727a220cef1905403685131dfbdd8b
  - path: .planning/milestones/objective-coverage/notes/reviews/plan-r2/FINDINGS.md
    sha256: b5ce01b9b2c470ed45a0c508774e59ab40909ee3f8836a11671ac99f99e14035
  - path: .planning/milestones/objective-coverage/notes/reviews/plan-r2/brief.json
    sha256: 9f2f7a51b9345d11419ee993167fddc583d48d683eb00c33af405069bcbb8f4c
  - path: .planning/milestones/objective-coverage/notes/reviews/plan-r2/review.md
    sha256: 0cba988601a817e26b162dd6454e591c0391933fd1efc8e3e933aa006afb3357
  - path: .planning/milestones/objective-coverage/notes/reviews/plan-r2/run.json
    sha256: ddd36788dc68b6cf663779ba9ab6a6787c71c87f6d4d20df50f7d04fbced8b8b
---

# Claim

Add phase 4 to repair the replay of completed phases and to run the independent gate cases in parallel. Keep all six outcomes, their phases and the three close commands.

## Gate output (verbatim)

    Delegated approval (auto=true). I approve the amended plan at SHA-256 591f2170a86b97533ab8c70b2c72c0945bc0913cecbd181ab40136129596dfe9 for objective-coverage. The declared outcomes are unchanged.

dvt-plan-delta {"reviewed":"da5d176dd3a243d9e5bc484abae41b5cdae40f8ab9a6881ccc18bc33427bb361","ruled":"591f2170a86b97533ab8c70b2c72c0945bc0913cecbd181ab40136129596dfe9","reason":"Repair the nine plan findings within the declared outcomes. Add phase 4 for the replay defect and slow gates found at the first close review. Leave the reviewed declaration unchanged."}

## Independent review

The two authorized plan rounds are spent and no further round is authorized. The reviewed outcome declaration is byte for byte the same. The added prose has no independent opinion. The first close review, kept as close-attempt-1, raised the repair.

## Decision and readiness

The first close review requested changes. F1 and F2 block the close. Released 0.3.26 reports phase 3 complete and the candidate refuses it. The owner chose Fix both.

## Refuted premises

Section 2 of the plan and the plan guide say completed version 1 history replays on its original protocol. The candidate did not do that when the original protocol had no objective report.

## Boundary

This ruling covers the plan only. Publication, merge, tag and GitHub writes stay outside the grant.

## Open questions

None.
