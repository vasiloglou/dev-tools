---
milestone: reachability-evidence
station: plan
skill: start-milestone
scope: plan
date: 2026-12-05
gate:
  command: "ruling: owner approved .planning/milestones/reachability-evidence/notes/reachability-evidence-plan.md sha256 0c756abb4a368ef1f999eaafb21f3d75402abe0153c18a80c0ab835f34d2dabf"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/reachability-evidence/notes/reachability-evidence-plan.md
    sha256: 0c756abb4a368ef1f999eaafb21f3d75402abe0153c18a80c0ab835f34d2dabf
  - path: .planning/milestones/reachability-evidence/notes/phase-1-spec.md
    sha256: 7d9f74527c6b5e8f60c114fb2ed94bfe57ebae7fe66cb0fb359cf2c34f51c4a1
  - path: .planning/milestones/reachability-evidence/notes/reviews/plan-r4/review.md
    sha256: b4cf14072fcdd32740c0364ffdeb5ef84f2982fea886f8f29662cdbd8af2dc95
  - path: .planning/milestones/reachability-evidence/notes/reviews/plan-r4/FINDINGS.md
    sha256: 6102a83081c4b68b60577e7973ae7880710f26d8ec2d34ed60ad17ff0072ffa9
  - path: .planning/milestones/reachability-evidence/notes/reviews/plan-r4/brief.json
    sha256: bba35b3fc0d243ec04da5dc95387fc3f2f834f12651409b5a63421efdde78593
  - path: .planning/milestones/reachability-evidence/notes/reviews/plan-r4/inputs/reachability-evidence-plan.md
    sha256: 2b8052a948b342d5fc36556bcd0bee00a6b2595192563324e06a76b5ff7bcccb
  - path: .planning/milestones/reachability-evidence/notes/reviews/plan-r4/inputs/phase-1-spec.md
    sha256: 9ad633fb8c9c4b9d9f903e936866db137919ff27c1cfb134f30531090a8e5144
---

# Claim

The owner approved the milestone plan with the two amendments recommended after round four.

## Gate output (verbatim)

Owner in the milestone chat on 2026-12-05, answering the fourth-round plan decision:

    approved

## Plan review

Claude Opus reviewed the two inputs archived in notes/reviews/plan-r4/inputs and returned CHANGES_REQUESTED. The approved plan incorporates F1 (head growth anchors and behavioral replay) and F2 (phase 2 acceptance cases). F3, F4 and F6 carry to phase 2, F5 to phase 1, and F7 was rejected as wording only. The fourth review covers its archived inputs. The owner ruling covers the amended plan.

## Boundary

Phase 1 requires its own spec ruling before implementation. This working-tree record awaits a record commit.

## Open questions

Phase 1 must settle local deletion attribution across merges and rebases. Phase 2 must settle independent root resolution, reporting newly introduced limitations and the frequency of behavioral replay.
