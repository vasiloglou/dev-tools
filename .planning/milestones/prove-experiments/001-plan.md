---
milestone: prove-experiments
station: plan
skill: process-milestone
scope: plan
date: 2026-12-14
gate:
  command: "ruling: delegated (auto=true) amended .planning/milestones/prove-experiments/notes/prove-experiments-plan.md sha256 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 74d90aab7354f987db8c25ef561a61272c52344a85fc9dcb97762cb0c342d1de
  - path: .planning/milestones/prove-experiments/notes/reviews/plan-r1/brief.json
    sha256: 2672f868f31430bd6313b2ee98f8aa7d74536f5a44ce65923d97be7eaef8cbc7
  - path: .planning/milestones/prove-experiments/notes/reviews/plan-r1/review.md
    sha256: abdc438d2a33d090b95f65c0bc1b92023fb201237ff936f82f0fa3d427c478de
  - path: .planning/milestones/prove-experiments/notes/reviews/plan-r1/FINDINGS.md
    sha256: f9caca5297415314cda6d1f6b6f28975fe791abbfffcc778f9f4d0747bbbdcd2
---

# Claim

Delegated approval covers the amended plan and six ordered phases.

## Gate output (verbatim)

    @dvtm:process-milestone prove-experiments auto=true
    Keep the milestone in dev-tools and consume existing GND capabilities only

    2026-12-14 delegated approval (auto=true) for .planning/milestones/prove-experiments/notes/prove-experiments-plan.md sha256 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7. Approve the amended plan, explicit enforcement, advisory reporting by default, reuse only for matching evidence, and the offline lending example with 100 cases and 60 seconds total. No additional spend. No publication.

The owner delegated this ruling. Gemini 4 Neon High through review_tool.py exited 0 with CHANGES_REQUESTED on bb91ab08fef0f24ffbfe172172b23598519d9ba5c0c9f72954ea4c19b65ee269. The [ledger](notes/reviews/plan-r1/FINDINGS.md) records all six dispositions. The amendments define the GND boundary, separate answers, require ineffective controls to be detected, reconcile formats, move the reference earlier and assign enforcement. No reviewer opinion attaches to the amendments.

## Boundary

The review and plan check do not establish runtime behavior. Each phase requires its own gate. Only phase 1 can proceed to its spec gate. Phases 2 through 6 each await the previous phase.

## Open questions

None outstanding at plan level. Verify enforcement and reuse in the close sweep.

## Refuted premises

Detecting every named fault alone could leave the inadequate-measurement verdict untested.
