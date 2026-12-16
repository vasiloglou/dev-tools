---
milestone: ci-performance
station: plan
scope: plan
skill: process-milestone
date: 2026-12-15
gate:
  command: "ruling: owner approved .planning/milestones/ci-performance/notes/ci-performance-plan.md sha256 6e7c60a255f2f24b241564691223a2fd803dc5d55d60c925674b4896f2c84581"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/ci-performance/notes/ci-performance-plan.md
    sha256: 6e7c60a255f2f24b241564691223a2fd803dc5d55d60c925674b4896f2c84581
  - path: .planning/milestones/ci-performance/notes/auto-intake.md
    sha256: b2b75f30d0bddcda3cc2c53999289914be632a5a14611fbafc00be1e84717792
  - path: .planning/milestones/ci-performance/notes/reviews/advisory-r1/ci-performance-plan.md
    sha256: e52f2f06f5d0f3691aaece94a81ebc89feb58d56182f5501b15f2868c5cabd58
  - path: .planning/milestones/ci-performance/notes/reviews/advisory-r1/gemini.md
    sha256: a5be0a17d1ea49a4a6070444e2926da899064dbe9b543bdefa7f1fd15c1d6376
---

# CI performance · plan ruling

## Claim

The owner approved [r2](notes/ci-performance-plan.md) and [one phase in auto](notes/auto-intake.md). This ruling supersedes the draft status. The agreed 10% target requires measurements on the specified workload.

## Gate output (verbatim)

> Address the valid findings in both ci-performance plans without overspecializing. Keep one phase each and preserve all test coverage.

> I approve both ci-performance r2 plans. Process both milestones in auto, keeping all dev-tools local CI on beast-3.

> Approve once for both milestones

> Use those limits with the approval above

> Use gpt-6-astra for both

## Review and disposition

Gemini 4 Neon High via agy requested changes. Eight recommendations informed the revision. Item 8 did not reproduce in the focused run on beast-3, which passed both matrix tests with the existing dependency selection. The [review](notes/reviews/advisory-r1/gemini.md) covers [draft 1](notes/reviews/advisory-r1/ci-performance-plan.md) only. The owner approved retaining that round under the ordinary protocol. No reviewer evaluated r2.

dvt-plan-delta {"reviewed": "e52f2f06f5d0f3691aaece94a81ebc89feb58d56182f5501b15f2868c5cabd58", "ruled": "6e7c60a255f2f24b241564691223a2fd803dc5d55d60c925674b4896f2c84581", "reason": "Separated matrix and parity measurements, bound coverage and negative controls, and kept the four-worker limit."}

| Reviewer and item | Obligation | Section | Decision |
|---|---|---|---|
| dev-tools Gemini · 1 | D1 | §9 | Separate timing targets. beast-3 runs macOS. Compare equal code and capacity. |
| dev-tools Gemini · 2 | D1 | §6 | Require each platform’s full partition and execution outcomes. |
| dev-tools Gemini · 3 | D2 | §2 | Retain existing isolation, ordering, timeouts and deterministic cleanup. |
| dev-tools Gemini · 4 | D2 | §6 | Retain both single-provider and matching-fault refusals. Check result reuse. |
| dev-tools Gemini · 5 | D3 | §9 | Separate local proof, workflow checks and hosted confirmation. |
| dev-tools Gemini · 6 | D1/D2 | §4 | Demonstrate real imbalance and isolated overlap. |
| dev-tools Gemini · 7 | D2 | §9 | Control order, cache state and contention. |
| dev-tools Gemini · 8 | D1 | §9 | No change. Existing dependency selection passed on beast-3, 2 passed and 30 deselected. |
| dev-tools Gemini · 9 | D3 | §8 | Respect owner-selected reviewers. |

## Boundary

The sole phase has no predecessor. It owns §§0–10 including verification. No implementation or publication approval follows from the advisory opinions.

## Open questions

The qualifying traces and hosted outcomes remain due under §§9–10. The close record must distinguish measured outcomes from pending comparisons.

## Refuted premises

Partial timings and equal totals cannot prove an improvement at equal coverage.

## Refactoring review

Planning only. Review the implementation independently after testing.
