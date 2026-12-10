---
milestone: wave-adoption
station: "plan"
skill: dvtm:start-milestone
scope: plan
date: 2026-12-10
gates:
  - command: "ruling: owner approved .planning/milestones/wave-adoption/notes/wave-adoption-plan.md sha256 dfd6d62bc196dd88510ea139d94f93002f575ee022020601dc7f8e7d5e1ced03"
    exit: "n/a -- ruling"
  - command: "ruling: owner approved .planning/milestones/wave-adoption/notes/phase-1-spec.md sha256 621fd7fec8666f9f9511c931f43e23adc51b476f35cce50a215a30f2fa849968"
    exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/wave-adoption/notes/wave-adoption-plan.md
    sha256: dfd6d62bc196dd88510ea139d94f93002f575ee022020601dc7f8e7d5e1ced03
  - path: .planning/milestones/wave-adoption/notes/phase-1-spec.md
    sha256: 621fd7fec8666f9f9511c931f43e23adc51b476f35cce50a215a30f2fa849968
  - path: .planning/milestones/wave-adoption/notes/reviews/plan-r1/review.md
    sha256: f0ab9f0b97ea237d457115db6c19b09be5d98bab43be098808f2bafc33b37806
  - path: .planning/milestones/wave-adoption/notes/reviews/phase-1-r2/review.md
    sha256: e126a3161a9c84f04a7446c29be30201381c5511060d4468c7ef6a8ca99917e7
---

# Owner ruling

The owner approved the revised plan and phase spec on 2026-12-10.
The authorization in the project conversation was:

> I approve the revised plan and spec. Defer automatic wave auditing after a later gap replan, then merge PR #121 and release 0.1.86.

The first independent plan review requested changes. The repaired contract
adds measurable cases, records the trust boundary, and requires the adoption
receipt through verification and completion. The follow-up review of the
repair returned APPROVE with no blocking findings.

## Boundary

The repair candidate preceded this artifact ruling while ontology admission
was blocked. This record sets the accepted scope for publication and does
not backdate the gate or claim review of bytes the reviewer did not see.

## Open questions

- Defer automatic wave auditing after a later gap replan, per the owner ruling.
