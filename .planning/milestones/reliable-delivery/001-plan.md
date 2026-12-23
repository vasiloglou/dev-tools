---
milestone: reliable-delivery
station: plan
skill: dvtm:start-milestone
scope: plan
date: 2026-12-23
gate:
  command: "ruling: owner approved .planning/milestones/reliable-delivery/notes/reliable-delivery-plan.md sha256 710c892bf22f550965336520837eb0289d60bc562e706227aed44569cc4e4448"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/reliable-delivery/notes/reliable-delivery-plan.md
    sha256: 710c892bf22f550965336520837eb0289d60bc562e706227aed44569cc4e4448
  - path: .planning/milestones/reliable-delivery/notes/reviews/plan-r1/BRIEF.md
    sha256: 5e6a886f806ee92c4e5c056a1b6128d788a9bdbcad5a0597989a795551bae4b1
  - path: .planning/milestones/reliable-delivery/notes/reviews/plan-r1/brief.json
    sha256: ee1906572c0b519ef4d0608c6755d35b0089196a23de6c8f9d07fb79da31dadb
  - path: .planning/milestones/reliable-delivery/notes/reviews/plan-r1/review.md
    sha256: ffc1d5172e61533f322d0da93829fbb59e24b48670a0660537e0907be3ee653e
  - path: .planning/milestones/reliable-delivery/notes/reviews/plan-r1/run.json
    sha256: befa1b523c2e406c433cfcd5d187a55835eef08077216decd2f910be04366fbf
  - path: .planning/milestones/reliable-delivery/notes/reviews/plan-r1/FINDINGS.md
    sha256: 660e8e91ee2f21c246edc1d22dacec5b2609e3455925071539a04e7affc7978a
  - path: .planning/milestones/reliable-delivery/notes/fixtures/claude-delivery/events.json
    sha256: 0db0252cdabaf2a0a5bcf1691058622a6c92d51aff7d903ad5b084cdecb621b9
---

# Claim

The owner approved the [amended Reliable delivery plan](notes/reliable-delivery-plan.md)
at `6fb5f3547c3d40d26a047b9afd9d29704e009e93`. This record supersedes the pending
status in the draft and the findings ledger. The approved plan bytes are unchanged.

## Gate output (verbatim)

The owner gave this ruling in the 23 December 2026 conversation after seeing
the amended plan, five repairs and two deferrals.

> yes, approve the amended plan.

## Review and decision

The released dvtm `review_tool.py` ran one [independent Claude Code review](notes/reviews/plan-r1/review.md)
with `claude-fable-5-2` at high effort. It requested changes on `64847da1`.
The driver classified all seven findings at `a5976e57` before repair.
The amended plan uses the [synthetic fixture](notes/fixtures/claude-delivery/events.json)
from `5c8baf47`. Only the original draft has an independent review.

The [ledger](notes/reviews/plan-r1/FINDINGS.md) at `7052715d` records F1–F4 and
F6 fixed at `6fb5f354`. F5 stays with the phase 4 evidence report. F7 stays
with the phase 4 spec and route matrix. The review status command exited 1
because the amended bytes differ from the reviewed draft. It reported no open findings.

dvt-plan-delta {"reviewed":"83ad4702d242623f38b12084877a0710f96d0c33c8387a0b8ea17420fb038eb6","ruled":"710c892bf22f550965336520837eb0289d60bc562e706227aed44569cc4e4448","reason":"The owner approved the requested repairs to F1–F4 and F6. Pin synthetic events, prove decisions at separate consumers, bound the hook edits, separate synthetic from live evidence and assign privacy and study checks explicitly. Keep F5 and F7 deferred to phase 4."}

## First result and verification

The first example distinguishes a probe delivered to the intended worktree,
delivery elsewhere and no observation. It must leave the journal unchanged
and create no eligible run. The first focused checkpoint is within 60 minutes
of authorized phase 1 implementation.

On beast-3 the prerequisite and four planning checks exited 0. The fixture
controls exercised both installations. Ordinary submit and stop produced
one observation in B. An unarmed main checkout and an absent event both left
the journal unchanged. The proposed diagnostic still needs implementation
and verification. No live client behavior was qualified.

## Boundary

The ruling covers the four planned phases with Incremental adoption and
`auto=false`. Each phase retains its own spec and owner gate. Studies #288,
#209 and #221 remain on hold for separate decisions at close.

## Open questions

None.
