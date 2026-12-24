---
milestone: wave-index-proof
station: plan
skill: dvtm:start-milestone
scope: plan
date: 2026-12-23
gate:
  command: "ruling: owner approved .planning/milestones/wave-index-proof/notes/wave-index-proof-plan.md and .planning/milestones/wave-index-proof/notes/phase-1-spec.md on 2026-12-23"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/wave-index-proof/notes/wave-index-proof-plan.md
    sha256: 8f229bf8d26b430709b59c85a3ea7972475f96b47ca78480d7416a9af33b43e6
  - path: .planning/milestones/wave-index-proof/notes/phase-1-spec.md
    sha256: f4751f8c209a6f629f2b2f4c2fc5170035c54412c93e8faa894623d7bcea5140
---

# Claim

The owner approved the [plan](notes/wave-index-proof-plan.md) and the [phase 1 spec](notes/phase-1-spec.md) together,
with D1 to D3 as recommended, before any code was written.

## Gate output (verbatim)

> Approve

## Later rulings

D3 first kept generated index pages out of the combined commit. Review round phase-1-r1 showed that its premise was
wrong: pages record line numbers, so most edits change one. The owner ruled again on 2026-12-23:

> Admit the pages

The digests above are of the current files, which carry the marked amendments (a1), (o2) and (r2). The files as first
approved were not committed.

## Boundary

One phase. No independent review of the plan ran before the ruling. The milestone's close needs its own ruling.
