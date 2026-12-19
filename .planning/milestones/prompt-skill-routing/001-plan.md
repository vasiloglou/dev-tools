---
milestone: prompt-skill-routing
station: plan
skill: dvtm:start-milestone
scope: plan
date: 2026-12-19
gate:
  command: "ruling: owner approved .planning/milestones/prompt-skill-routing/notes/prompt-skill-routing-plan.md sha256 8287e4e3487e7a25cdd7861eca188441b30e377cda5ebda3e5741dcfc5d8aa6e"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/prompt-skill-routing/notes/prompt-skill-routing-plan.md
    sha256: 8287e4e3487e7a25cdd7861eca188441b30e377cda5ebda3e5741dcfc5d8aa6e
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/plan-r1/BRIEF.md
    sha256: 46e411c12b725781a329a7d869f3fb761efb2a2410d96111e359fc4f5012405b
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/plan-r1/brief.json
    sha256: 0825f6457cb007cbead0848ea11d48d01c30768364ee6d99dc55e035912cb364
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/plan-r1/run.json
    sha256: 5137f9d1fed1bd2d08f4bf38eab63e8bfbfc0a2215ca7167d4e51a1060cfbedd
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/plan-r1/review.md
    sha256: 3ecd2fad2db67b671f3eb156575cf1d9952d8d6379d4c76394ee3209240f6e21
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/plan-r1/FINDINGS.md
    sha256: 80cc9c11257d7eb7cd57ed4af006b46ff1070e36d9cd2e2ede6b5e9e6f17c210
---

# Claim

The owner approves the [three-phase plan](notes/prompt-skill-routing-plan.md)
for [#233](https://github.com/vasiloglou/dev-tools/issues/233), with the
proposed answers to its three decisions, after the nine plan findings were
repaired at `fdbd5b78`.

## Gate output (verbatim)

> 2026-12-19 · Owner ruling in conversation: “Approve as proposed”.
> Approve the amended plan at SHA-256 `8287e4e3487e7a25cdd7861eca188441b30e377cda5ebda3e5741dcfc5d8aa6e`,
> with §10 decided as proposed: the route is declared by `route.py declare`
> bound to the turn token; the journal keeps the last 1,000 turns per
> worktree; phase 3 plans 72 live turns, whose spend still needs the owner's
> ruling at the phase 3 spec gate.

## Independent review

The released dvtm 0.2.95 helper ran Gemini 4 Neon High through Antigravity
CLI (`--reviewer agy`) on the plan at `90c9e9ba`. A first attempt that named
context files beyond the plan was refused by the helper before launch and
sent nothing. The round on the plan alone returned
[CHANGES_REQUESTED](notes/reviews/plan-r1/review.md). Only the original
digest below received that review.

[Classification](notes/reviews/plan-r1/FINDINGS.md) at `4864862f` reproduced
all nine against the plan text: five blocking (F1 verdicts from the
declaration alone, F2 first result without a declaration, F3 per-turn
`no-delivery` when no hook fires, F4 declarations not bound to a session's
turn, F7 no observation of work before the declaration), three hardening
(F5, F6, F9) and one completeness (F8, the live turn count). F7 was partly
rejected: the write guard already covers Claude `Write` and `Edit` at the
base. The repair at `fdbd5b78` and the dispositions at `16d003fe` close all
nine against the amendment. No review or finding is attributed to the
amended bytes; the owner kept the one-round limit.

dvt-plan-delta {"reviewed":"f1822f30df3b2ee5af2fca09f5b49f63c46651fc43241409fc1eb59475e978fc","ruled":"8287e4e3487e7a25cdd7861eca188441b30e377cda5ebda3e5741dcfc5d8aa6e","reason":"F1 and F7 add tool-order observation and a verdict table with precedence; F2 and F9 make the first result declare its route with a declaration-only control; F3 narrows no-delivery to what a hook sees; F4 binds declarations to a turn token; F5 adds the explicit-request token; F6 limits the journal vocabulary; F8 recounts phase 3 turns."}

## Design choice and verification

A command bound to the turn token was chosen over a fixed reply line: it is
checkable when it runs, refuses a wrong turn, and keeps reply text out of
the journal. The simpler alternative, inferring the route from the skill
used, was rejected because it cannot tell a wrong selection from a right
one, which #233 asks for.

The released phase tool's prerequisite check exited 0 on the draft and the
amendment with digest
`36c434dc343a4021513e49fad5941a1b2644f8bb32e7c975376c88919ca637fa`.
The plan grew from 2,142 to 2,667 words to state the verdict table, token
binding and delivery limits. The phase sections hold 171, 159 and 183
words. The planning reader reported no growth warnings. No spec exists.
Ontology admission for the milestone exited 0 (`admitted`) after the owner
renewed the component-scope approval for the base `scope.json`.

## Boundary

This ruling establishes planning readiness. No implementation, phase
launch, spec approval, live provider run, publication or release follows
from it. Phase 1 starts only on a separate request and its own spec gate.

## Open questions

Can Codex observe skill use on the supported version, or is it unobservable?
Did any live turn act before declaring a route, or repeat completed work?
