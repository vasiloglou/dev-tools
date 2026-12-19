---
milestone: ci-scope-approval
station: plan
skill: dvtm:start-milestone
scope: plan
date: 2026-12-19
gate:
  command: "ruling: owner approved .planning/milestones/ci-scope-approval/notes/ci-scope-approval-plan.md sha256 63a2eb33f8ed30825359f728fd737488e2fa6da6e25fae0c5ca18198eff41748"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/ci-scope-approval/notes/ci-scope-approval-plan.md
    sha256: 63a2eb33f8ed30825359f728fd737488e2fa6da6e25fae0c5ca18198eff41748
  - path: .planning/milestones/ci-scope-approval/notes/reviews/plan-r1/BRIEF.md
    sha256: 022920d9fa95b218839ebc716ca5a731f29e39770a13169a74c128f36498d6ad
  - path: .planning/milestones/ci-scope-approval/notes/reviews/plan-r1/FINDINGS.md
    sha256: f24932bbe5d789ab0db75224c6fc4533f2f88b56e0b9b004ca3c305b22f385a9
  - path: .planning/milestones/ci-scope-approval/notes/reviews/plan-r1/brief.json
    sha256: d54b02599c41b492ddde2999e73f094ac58fb2427fa93e6d822effb4869ab0ce
  - path: .planning/milestones/ci-scope-approval/notes/reviews/plan-r1/review.md
    sha256: ccab0b9a1ac6c6e9f61201ae2c83585f76d43b992c377bdc743d505de41b361c
  - path: .planning/milestones/ci-scope-approval/notes/reviews/plan-r1/run.json
    sha256: ba6a09007b4e86930eeba5cd1c1b08f2d62536581bc45de378787bfc82941821
---

# Claim

The owner approved the [one-phase plan](notes/ci-scope-approval-plan.md) at commit 295ed4c0, SHA-256 `63a2eb33…`. These are not the reviewed bytes. The ruling covers O1–O4: an approval from the clone's configuration or an owner-set repository variable, several approved digests, the index as the staged candidate, the delivered CI template and the written format description.

dvt-plan-delta {"reviewed":"8ca3132229112c7d75b29321a196c6bc66e605bc30fa0a7518bc92fe144d6472","ruled":"63a2eb33f8ed30825359f728fd737488e2fa6da6e25fae0c5ca18198eff41748","reason":"Owner ruled Q1 (several approved digests) and Q2 (DEVTOOLS_COMPONENT_SCOPE_APPROVAL); repairs plan-r1 F1-F6; adds issue 235's delivered CI template and format description. The owner approved without a second review round."}

## Plan review

One round, [plan-r1](notes/reviews/plan-r1/): agy (gemini-4-neon-high) read the first draft (commit bfe07363, SHA-256 `8ca31322…`) and returned CHANGES_REQUESTED with six findings. All reproduced against the plan text, and F2 and F3 against `gates.yml` and `components_index.py`.

| Finding | Class | Disposition |
|---|---|---|
| F1 No viable Q1 option | blocking | fixed at e5b505d0: several approved digests, each commit judged at itself |
| F2 Close dispatch runs main's workflow | blocking | fixed at e5b505d0: fresh-clone simulation at close; first hosted run after merge is a residual |
| F3 Staged signal unspecified | hardening | fixed at e5b505d0: explicit `--staged` reader argument, with refusal tests |
| F4 Environment edge cases | completeness | fixed at e5b505d0 |
| F5 One digest breaks other pull requests | blocking | fixed at e5b505d0: add, then prune, a digest per release |
| F6 First proof too narrow; Q2 unruled | completeness | fixed at e5b505d0 |

Amendment 2 (295ed4c0) added issue 235's points after a coordinating session reported them; each was checked against `main` before it was written in. Neither amendment was reviewed.

## Gate output (verbatim)

Owner in this milestone's conversation on 2026-12-19, answering "Approve the amended plan, or run a second review round first?":

> Approve the plan

Earlier rulings in the same conversation: Q1, answered "ok go with your rec" to the recommendation of several approved digests (which also covered Q2's proposed name); lane, "Evidence lane milestone".

## Effect of the owner decision

The plan gate is discharged for these bytes. `auto=false`: phase 1's spec is written next and held at its own owner gate before any code. Commits, pushes and the pull request remain on the owner's request.
