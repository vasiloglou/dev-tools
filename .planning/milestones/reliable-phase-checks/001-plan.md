---
milestone: reliable-phase-checks
station: "plan gate and phase 1 owner gate"
skill: start-milestone
scope: plan
date: 2026-12-06
gates:
  - command: "ruling: owner approved .planning/milestones/reliable-phase-checks/notes/reliable-phase-checks-plan.md sha256 ef19d83baefbe1ff72572a322f6b3037d6e2c7cddf31f087a14f03b603c6cf23"
    exit: "n/a -- ruling"
  - command: "ruling: owner approved .planning/milestones/reliable-phase-checks/notes/phase-1-spec.md sha256 a9134831fee4ab3bc79c3665fbc53813dc60fc82f6ddb0e39b97bdba74c008f9"
    exit: "n/a -- ruling"
  - command: "ruling: owner approved .planning/milestones/reliable-phase-checks/notes/phase-1-corpus/README.md sha256 52555a5f53fe1402df499bb38fe15e501879d0f3c4dacf4464bce416c82bfab3"
    exit: "n/a -- ruling"
  - command: "ruling: owner approved .planning/milestones/reliable-phase-checks/notes/phase-1-corpus/expected.md sha256 682eb6524cec93a1e2d35f53feba76ec06eefc4ad918b9f9644f6cd6b643a7c7"
    exit: "n/a -- ruling"
---

# Claim

On December 6, 2026 (ET), the owner approved the amended milestone plan and separately approved the phase 1 spec and corpus. This local record supersedes the pending status on the retained approval inputs.

## Gate output (verbatim)

From the owner’s message in this chat on December 6, 2026 (ET).

> I approve the amended Reliable phase checks plan and, separately, the phase 1 spec and acceptance scenarios.

## Plan gate

The ruling binds the amended [milestone plan](notes/reliable-phase-checks-plan.md). Claude Opus ran one independent plan review through the released process-phase review helper. The helper exited 0 and Claude returned `CHANGES_REQUESTED` on the [original plan](notes/reviews/plan-r1/reviewed-plan.md), SHA-256 `e3b0da992d2d046d26393d94821f1df60dc1f7bf3f2ab1327e3b3fddbe45e3eb`. The [findings ledger](notes/reviews/plan-r1/FINDINGS.md) retains the findings and proposed dispositions. The ruling accepts the amendments, whose bytes have no independent review verdict.

| Finding | Disposition in the approved plan |
|---|---|
| F1 | Phase 2 owns the dvtm readiness command and acceptance cases. |
| F2 | Phase 2 owns the missing-hook transition ruling and upgrade fixture. |
| F3 | Final version bumps and regeneration follow integration order. |
| F4 | The plugin maintainer owns the wave-recovery follow-up. Phase 3 carries it to the close sweep. |
| F5 | Phase 1 owns the copied-CI procedure and the T8 verification. |

## Phase 1 owner gate

The separate ruling approves the [phase 1 spec](notes/phase-1-spec.md), [scenarios](notes/phase-1-corpus/README.md) and [expected outcomes](notes/phase-1-corpus/expected.md). The approval instrument is corpus-first. The owner approved D1–D4 as written on December 6, 2026 (ET), including diagnostic treatment of GND revision drift and the documented comparison and refresh for existing CI copies.

## Boundary

The approval inputs and this record are local working-tree files, with the exact approved bytes identified in the rulings above. The rulings establish the approved design and expected outcomes. Implementation and its verification are pending.

## Open questions

- Phase 2 owns the upgrade transition and durable decline decision in plan §10.
- The plugin maintainer owns the existing no-receipt recovery follow-up. The #90 disposition belongs in the milestone close sweep.
