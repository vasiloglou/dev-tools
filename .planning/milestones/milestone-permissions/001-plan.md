---
milestone: milestone-permissions
station: plan
skill: start-milestone
scope: plan
date: 2026-12-13
gate:
  command: "ruling: owner approved .planning/milestones/milestone-permissions/notes/milestone-permissions-plan.md sha256 e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/milestone-permissions/notes/milestone-permissions-plan.md
    sha256: e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513
  - path: .planning/milestones/milestone-permissions/notes/reviews/plan-r1/BRIEF.md
    sha256: e2fb0bc1126e832da5daff6fbeb3271f0df09038c6d9534e2ff35f3b8230a115
  - path: .planning/milestones/milestone-permissions/notes/reviews/plan-r1/brief.json
    sha256: 78d8847e4cf9bd299b63c8bca8657ce15067627b418cced984ee905c2cd58b68
  - path: .planning/milestones/milestone-permissions/notes/reviews/plan-r1/run.json
    sha256: 66f8f5b31154517c4736655e5fed5b767306f387372805ade5c87836f0906591
  - path: .planning/milestones/milestone-permissions/notes/reviews/plan-r1/review.md
    sha256: 7d5b8ccd7f307bacc5c3be38c92267f50a2ec33faa34f389d592eb0904952659
  - path: .planning/milestones/milestone-permissions/notes/reviews/plan-r1/plan-to-reviewed.patch
    sha256: 0481fa1aef2d89cc0df1ab6dadc2d3234eeeff6e6a93622e619eef6591ba79d5
  - path: .planning/milestones/milestone-permissions/notes/reviews/plan-r1/FINDINGS.md
    sha256: ac2bf815b01b7f57c800f1ed688828c6eca7805afd6cc7f0c76fca201a287869
---

# Claim

The owner approved the revised five-phase [milestone plan](notes/milestone-permissions-plan.md) for [issue #144](https://github.com/vasiloglou/dev-tools/issues/144) on December 13, 2026. This record supersedes the pending status in the approved plan without changing its bytes.

## Gate output (verbatim)

    approved

The owner replied in this conversation on December 13, 2026 to the question “Do you approve the revised milestone plan?” The ruling is personal and limited to the plan. Manual owner gates remain in effect.

## Independent plan review

The released dvtm 0.2.14 review helper ran one independent Claude Code review with claude-fable-5-2 at high effort. The [review](notes/reviews/plan-r1/review.md) requested changes on SHA-256 `d2350ce85bb4f5337afe60f06dadcdadd42be35690bcbcd37184391fdcbb3a26`. The [reverse patch](notes/reviews/plan-r1/plan-to-reviewed.patch) reconstructs that draft from the approved plan. The owner approved the revision without a second review. One reviewer is one reviewer.

The [findings ledger](notes/reviews/plan-r1/FINDINGS.md) retains all nine findings as open pending commit evidence. The owner accepted the design responses below. Verification remains with the named phases.

| Finding | Class | Response in the approved plan |
|---|---|---|
| F1 | Hardening | Test already enrolled worktrees and refs separately from additions in phases 2 and 5. |
| F2 | Blocking | Phase 2 verifies signed terms against an independent trust source. |
| F3 | Blocking | Phases 2 and 4 separate signed ceilings from mutable usage and detect single-store rollback. Joint restoration lies outside the guarantee. |
| F4 | Blocking | Phase 4 must qualify a route that enforces both limits. Keep automatic reviewer reuse blocked without that evidence. |
| F5 | Blocking | Phase 5 distinguishes offline workflow evidence from live client behavior. Real implementation turns still require measurement. |
| F6 | Hardening | Phases 2 and 5 preserve restrictive choices privately and exercise loss of local evidence. |
| F7 | Hardening | Phases 1 and 5 compare complete alternatives and group dependent differences. |
| F8 | Completeness | Phase 5 adds six dual-installation configurations to the isolated cases. |
| F9 | Completeness | The plan maps acceptance case 2 explicitly and links the separate phase 1 draft. |

## Boundary

This plan ruling grants no approval of the phase 1 spec, standing permissions, implementation, paid calls, capture changes, commits or publication. The revised bytes have no independent review opinion. No spending control or native client behavior was demonstrated by this ruling. The record and evidence are local and uncommitted. The digests can be checked in this worktree pending an authorized commit.

## Open questions

- Phase 1 must settle the approval instrument, comparison decisions and optional spec review at its owner gate.
- Phase 4 must demonstrate a bounded launch route before reviewer reuse can satisfy A1.
