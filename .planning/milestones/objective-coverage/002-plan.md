---
milestone: objective-coverage
station: plan
skill: start-milestone
scope: plan
date: 2026-12-29
gate:
  command: "ruling: delegated (auto=true) approved .planning/milestones/objective-coverage/notes/objective-coverage-plan.md sha256 d8094a8693a799a182228a695edb780f949a41dabc96f29ddf01c370f4c0403a"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/objective-coverage/001-plan.md
    sha256: 2a0a97b1760c53f455b0a9f651e8c8c7503699ddd470d29051d542212b67a7a4
  - path: .planning/milestones/objective-coverage/notes/objective-coverage-plan.md
    sha256: d8094a8693a799a182228a695edb780f949a41dabc96f29ddf01c370f4c0403a
  - path: .planning/milestones/objective-coverage/notes/auto-intake.md
    sha256: 862dc63fb2157a24c231b70a381acd4d48d47966cfb26cb17a8fa0517e21ac13
  - path: .planning/milestones/objective-coverage/notes/reviews/plan-r1/BRIEF.md
    sha256: cadd98ba9a36a09dbdd7178fe498ed290b3e0b1fa15e7acbba89a794a548d64b
  - path: .planning/milestones/objective-coverage/notes/reviews/plan-r1/brief.json
    sha256: 95014018aa320e8728002beb882856671cb1d8ba99c98e82a6c051bfe0b41490
  - path: .planning/milestones/objective-coverage/notes/reviews/plan-r1/review.md
    sha256: 58b60b64b6128ed0938e0988fb52259a96da94130fc440b910bae8ec5914d250
  - path: .planning/milestones/objective-coverage/notes/reviews/plan-r1/run.json
    sha256: 5080e3830f99c6752435ae212cf35270ac193849ac216ccfadd851f4a82af406
  - path: .planning/milestones/objective-coverage/notes/reviews/plan-r1/FINDINGS.md
    sha256: 19a4ae4846af8daf166f0bf86187c926a61a5db3f877229ab988be3043a11b41
---

# Claim

The owner delegated objective-coverage with auto=true. The three phases remain required.

## Gate output (verbatim)

    Delegated approval (auto=true). I approve the plan at SHA-256 d8094a8693a799a182228a695edb780f949a41dabc96f29ddf01c370f4c0403a for objective-coverage. Retain the two-stage refusal, implementation evidence and explicit owner control of scope.

dvt-plan-delta {"reviewed":"377621f2d06cf7cf0c01e9a0e4e2bb2a4803829e1e6d4ca0721e6aae54fd37f9","ruled":"d8094a8693a799a182228a695edb780f949a41dabc96f29ddf01c370f4c0403a","reason":"Under the owner's auto=true delegation, accept F1 through F7 within coverage, evidence and continuity. Preserve original intent, bind the required observations, define migration, enforce roadmap and milestone controls, use shipped GND and require installed behavior."}

## Independent review

Codex used dvtm 0.3.19 review_tool.py. Claude Code claude-fable-5-2 at high effort requested changes on ff949c37. The [ledger](notes/reviews/plan-r1/FINDINGS.md) classifies six blocking findings and one hardening finding. All were reproduced from source, classified at fd5e4ba4 and repaired in the plan at b609c99a. Only the original received an independent opinion. No second round was selected.

## Decision and readiness

Prefer structured proof requirements to a checklist because retaining both IDs can hide a simulated stage. Extend the existing shipped GND family in Incremental mode at the three consumers in §0. Use the pinned historical corpus for legacy controls. Approve local execution subject to phase spec gates and measured capture. No publication.

## Planning measurements

On beast-3 the amended prerequisite check and planning status for each phase exited 0. The draft and amendment contain three obligations. Growth warnings against both baselines cover the 2,031-word plan and phases 1 and 3 (187 and 142 words). Phase 2 has 110 words. The extra text supplies the missing source, refusal cases, legacy boundary and authority checks. No additional phase or outside scope is required.

## Refuted premises

IDs and command lines alone cannot establish whether the intended behavior is asserted.

## Boundary

This corrects 001-plan.md, which failed setup with BAD_RECORD for the missing Boundary section. The ruling and plan bytes are unchanged. This record covers planning only. No phase spec, implementation evidence or publication is approved by it.

## Open questions

The three close questions in §9 remain assigned to the close sweep.
