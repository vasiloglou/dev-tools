# Findings ledger for the second agy review

The released helper refused dispatch before launch because the first answer used numeric headings. It required unique finding IDs and flagged agy/1 through agy/6 as unexpected. The owner requested one additional agy review. The [advisory answer](advisory-review.md) and [run evidence](advisory-run.json) document that independent packet review. It supplies no native approval. At the time of round 2 the budget was exhausted. The owner subsequently authorized one final round.

The reviewed plan at ff588b526970c3988c00335d26757d411f0fd38b has SHA-256 1139f59d166537d764076a3e2f9b704910ebb37e8ccc8d3c50f0976fefc9416c. Its 2,682 words reflect the six repairs against the initial and previous 2,066-word draft recorded in [round 1](../plan-r1/FINDINGS.md). Phase 1 remains 193 words with four obligations. No spec exists.

Both counterexamples were checked against the plan text. These are contract findings before implementation. F1 relates to repairs 1 and 2, F2 to repairs 3 and 4. The original numeric IDs have no valid native prior-repair encoding.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | Changes in the close commit | yes | blocking | fixed | 2eefac20d0768d533e5e3ecec068696171af3b63 | Lines 56–57 allow an uncited same-milestone draft alongside a close and only inspect subsequent edits for continuity. Require a closed set of additions and reject edits or deletions on that edge. §2 limits additions by contract and §6 tests mutations on that edge. | agy | add | O2 | | | none |
| F2 | Missing native close evidence | yes | blocking | fixed | 2eefac20d0768d533e5e3ecec068696171af3b63 | Lines 64–66 leave a native plan with phase verification but no close artifacts eligible for legacy treatment. Check native markers independently of citations. Generic evidence directories alone also occur in older milestones. §2 now withholds fallback on those paths and §6 tests each signal independently. | agy | add | O2 | | | none |
