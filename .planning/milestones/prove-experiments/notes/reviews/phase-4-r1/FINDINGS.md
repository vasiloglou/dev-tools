# Phase 4 review round 1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A null execution digest bypassed a child binding | yes | blocking | fixed | c98e0cc0327b8fcf664460f096a14dce75d1ecbd | test_fault_status[null] accepted null before repair. An omitted argument identifies a report root and no JSON value can stand in for it. |
| F2 | The withheld view always reported inadequate measurement | yes | blocking | fixed | c98e0cc0327b8fcf664460f096a14dce75d1ecbd | test_fault_status[retained] removed a third, unrelated case. Compute the retained score, missing observations and reference and candidate errors separately. The retained error case checks the priority. |
| F3 | One invalid plan binding discarded valid bindings for unrelated trials | yes | blocking | fixed | c98e0cc0327b8fcf664460f096a14dce75d1ecbd | The duplicate, foreign and malformed cases in test_fault_multiple_trials reproduced. Isolate conflicting keys and preserve each unaffected result alongside the phase refusal. |
| F4 | Missing contrasts let overly broad faults through, and the example froze invalid decisions | yes | hardening | fixed | c98e0cc0327b8fcf664460f096a14dce75d1ecbd | A disposable clone replaced three faults with broader answers. The two original tests exited 0. Three new contrast cases exited 1 on that clone. Bogus and reference designations also reproduced on the original source. Validate the exact example name set and decision vocabulary before freezing. |
| F5 | Quoted keys, values and inline comments broke digest bindings | yes | hardening | fixed | c98e0cc0327b8fcf664460f096a14dce75d1ecbd | Five test_fault_frontmatter cases reproduced. Support matching scalar quotes and whitespace-separated comments in the documented flat format. |

Gemini 4 Neon High reviewed 2c0695dc. One reviewer is one reviewer. The reviewer checked the control and role comparisons, fixture outcomes and inherited coverage by reading. The reviewer could not execute tests or verify all generated deliveries and the full packet. Twelve regressions exited 1 on the reviewed code. The repaired fault selection exited 0 with 62 cases. The independent installation and mutation checks cover both providers.

Budget for this diff is two rounds. Stop after round two, or earlier if more than half of findings attack the preceding repair or the same reviewer count stays flat or rises twice with falling severity. Round one had five findings and no preceding repair.
