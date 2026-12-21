---
milestone: generated-scope-pins
station: plan
skill: dvtm:start-milestone
scope: plan
date: 2026-12-21
gate:
  command: "ruling: owner approved .planning/milestones/generated-scope-pins/notes/generated-scope-pins-plan.md sha256 5a271acf80b8c21e2f94f372d02c0f2fb0948848c178b3933075e81261261b6a"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/generated-scope-pins/notes/generated-scope-pins-plan.md
    sha256: 5a271acf80b8c21e2f94f372d02c0f2fb0948848c178b3933075e81261261b6a
  - path: .planning/milestones/generated-scope-pins/notes/reviews/plan-r1/BRIEF.md
    sha256: e9264d4e05a015a874233d483a2d77ab0d748aa1cc6ab35e21fecb5fba828c63
  - path: .planning/milestones/generated-scope-pins/notes/reviews/plan-r1/FINDINGS.md
    sha256: a5f2659ce7804aca31b32a9fd631139d50f57ca9d5ef91168c2fb9518bdd1d29
  - path: .planning/milestones/generated-scope-pins/notes/reviews/plan-r1/brief.json
    sha256: 67bfdcb18abf6024f0e409bddac2f2256daea366fab1133939d6aab45e1589a6
  - path: .planning/milestones/generated-scope-pins/notes/reviews/plan-r1/review.md
    sha256: 30190198559ce8f4147010a36e9620b3bfbfeccdae3bab818cadd554d867a5d0
  - path: .planning/milestones/generated-scope-pins/notes/reviews/plan-r1/run.json
    sha256: 7bc71471f5399eeacea9b8d9e28a3ce0e4915c79a021398be31c7ed03738a99c
---

# Claim

The owner approved the [three-phase plan](notes/generated-scope-pins-plan.md) at commit 4ffa597f, SHA-256 `5a271acf…`. These are not the reviewed bytes. The ruling covers O1–O5 and O7. O6 stays deferred because Q2 was not ruled (b).

dvt-plan-delta {"reviewed":"14d92bbc9efd8c754a100ee39151aaac4d6c7b1e87e3bfe02c03502349cc0d22","ruled":"5a271acf80b8c21e2f94f372d02c0f2fb0948848c178b3933075e81261261b6a","reason":"Amendment 1 (afd94e03) repairs plan-r1 F1-F6 and moves dev-tools' own rows to phase 3; amendment 2 (4ffa597f) shortens the plan at the owner's request without changing the design. The owner approved without a second review round."}

## Plan review

There was one round, [plan-r1](notes/reviews/plan-r1/). agy (gemini-4-neon-high) read the first draft (commit 13144224, SHA-256 `14d92bbc…`) and returned CHANGES_REQUESTED with six findings. All six were reproduced against the plan text. F6 was also checked against `check.py`'s `snapshot` and `gates.yml`. Classification was committed at 2a091bd5 and dispositions at 9f32d6ee.

| Finding | Class | Disposition |
|---|---|---|
| F1 Refresh could re-sign a tampered ruling; details untested | blocking | fixed at afd94e03: full reader validation first, all-or-nothing writes, refusal and rollback tests |
| F2 Recommending a paths pin for `ci_local.sh` contradicted the plan's own control | blocking | fixed at afd94e03: Q2 recommends (a); O6 is an explicit owner exception |
| F3 Ruling-only and null `pin` refusals missing from dvt-mvp | hardening | fixed at afd94e03 |
| F4 No check of a version bump; dvt-close gaps | completeness | fixed at afd94e03: phase-3 digest evidence, parity requirement, proof-stability and six-key fresh-clone cases |
| F5 Obligation lines contradicted the text | completeness | fixed at afd94e03; part (c) rejected (a line names its first consumer) |
| F6 Two-PR fallback unreconciled | blocking | fixed at afd94e03: Q4 settled (CI judges each commit with its own reader); dev-tools' rows move in phase 3, after the release is installed |

Neither amendment was reviewed. Between the reviewed and the ruled bytes, the planning status reports one obligation added (O7), one deferred (O6) and one transferred to phase 3 (O3).

## Gate output (verbatim)

The owner, in this milestone's conversation on 2026-12-21, answering "Approve the shortened plan?":

> Approve the plan

The owner had earlier given the same answer for amendment 1's bytes. That approval was not recorded, because the owner then asked for the plan to be shortened.

## Boundary -- what this result did NOT establish

- The ruled bytes were not reviewed. Only the first draft (`14d92bbc…`) has a reviewer's opinion; amendments 1 and 2 are the driver's repairs, accepted by the owner's ruling.
- No code, test or gate has run for this milestone. The counts in the plan come from a read-only recomputation of git history at 016de540, not from a gate.
- Q4 was settled by reading `check.py` and `gates.yml`, not by a hosted run of the manual checks.

## Open questions

- Q1 (design A), Q3 (names) and Q6 (phases 1 and 2 in one PR) stand as the plan recommends; they were not ruled separately. They are confirmed at the phase-1 spec gate.
- Q5 (approve #246's digest now) is an owner action outside this milestone.

## Refuted premises

- The first draft's §6 said the merge base's checker might read a six-key row with the merge base's reader. Reading `skills/commit-checks/scripts/check.py` (sha256 `337d8effa47d79797844f58f5b03d380772e38e6a06e7afc1605a0e5559fe616`, `snapshot` and the reader resolution at lines 318–378) showed that each judged commit's own reader runs. The hazard is the installed plugin instead.

## Effect of the owner decision

This discharges the plan gate for these bytes. `auto=false`: phase 1's spec is written next and held at its own owner gate before any code. Commits, pushes and pull requests remain on the owner's request.
