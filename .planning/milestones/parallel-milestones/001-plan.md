---
milestone: parallel-milestones
station: plan
skill: start-milestone
scope: plan
date: 2026-12-15
gate:
  command: "ruling: owner approved .planning/milestones/parallel-milestones/notes/parallel-milestones-plan.md sha256 90c7db935b365558ba15f147d73f696660a46c49bd14641bbb7234432bbd5973"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/parallel-milestones/notes/parallel-milestones-plan.md
    sha256: 90c7db935b365558ba15f147d73f696660a46c49bd14641bbb7234432bbd5973
  - path: .planning/milestones/parallel-milestones/notes/reviews/plan-r1/BRIEF.md
    sha256: c820908537430d638294e9fe349c37b79a6c52382e9da5a3f320f7ace6e1d26e
  - path: .planning/milestones/parallel-milestones/notes/reviews/plan-r1/brief.json
    sha256: a6c3a08e4fa77eef0b72fa64cf6eb7b91520b11ed5489a71eed861e6fa3edcf9
  - path: .planning/milestones/parallel-milestones/notes/reviews/plan-r1/review.md
    sha256: 129c10d65d7ab848315d81ffa023b921fb4ec6c70315565054cedbf085da7739
  - path: .planning/milestones/parallel-milestones/notes/reviews/plan-r1/run.json
    sha256: 4a35c1b0919799e459d10a7c3e3778a2e283d5efc039b19fd914aa91c75bf668
  - path: .planning/milestones/parallel-milestones/notes/reviews/plan-r1/FINDINGS.md
    sha256: 69bea57f7e2ffef880e80559ddfbb2168385cb3aee7c1a5ea0a7740c0774dccd
---

# Claim

The owner approved the [revised four-phase plan](notes/parallel-milestones-plan.md) at f11d1bf7 for [#171](https://github.com/vasiloglou/dev-tools/issues/171) and requested phase 1.

## Gate output (verbatim)

Owner's message in this Codex conversation on 2026-12-15, America/New_York

    ok I approve the revised plan. commit the ruling and start phase 1

The ruling covers D1–D3, the read-only preview as the first proof, the 90-minute checkpoint after implementation is authorized, and G1–G5. The first phase now proceeds to its spec and owner gate.

## Plan review and repairs

One independent review ran through the released dvtm review helper with agy and Gemini 4 Neon High. The command exited 0. The [review](notes/reviews/plan-r1/review.md) requested changes to the draft at 2d2e8c6e. Gemini received the plan alone. The classification at b223d038 precedes the repair at f11d1bf7 and the [dispositions](notes/reviews/plan-r1/FINDINGS.md) at 09eaf606. The reviewed and approved digests differ.

dvt-plan-delta {"reviewed":"82a7e288f8547897c32bb0d565d96c801403ff09b286796858e62ca09318ff92","ruled":"90c7db935b365558ba15f147d73f696660a46c49bd14641bbb7234432bbd5973","reason":"The owner accepted the F1–F4 repairs defining cross-branch proof, phase and close reservations, durable input history and separate milestone authorization."}

F1–F4 are fixed in the plan. Phase 2 owns F5 on shared-file refresh. Phase 4 owns F7 on unverified hand-off across clones. F6 was rejected after checking the driver field and the first consumer of O8. No open finding remains. The original numeric headings and review digest are intact. The 0.2.45 reader cannot match those headings. Both rebuilt 0.2.46 plugins at 1d04d9de matched all seven findings.

## Boundary

This is the owner's plan ruling in the evidence lane. Gemini gave no opinion on the amended bytes. The ruling grants no automatic delegation, phase spec approval, paid review, worker launch, publication or merge. Implementation waits for its own spec ruling and measured entry.

## Open questions

None.
