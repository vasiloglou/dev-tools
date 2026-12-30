# Findings ledger: phase-1-r2

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Additional unstarted legacy fixtures | yes | blocking | open | — | On beast-3 at 8493b773 the selection in the review exited 1. 13 failed, 6 passed, 844 deselected in 22.32s. Both plugin families are affected. Prior repair r1 F2. |
| F2 | Missing comparison masks roadmap controls | yes | hardening | open | — | Source inspection confirms the negative and reversal cases precede confirmation. The required test exited 0 in 363.56s but cannot isolate these refusals. |
| F3 | Structured delegation checks lack coverage and a documented writer | yes | hardening | open | — | Inspected plan guidance and searched the tests for both refusal messages. Prose-only negatives exercise the missing final decision. |
| F4 | Roadmap brief omits outcomes | yes | hardening | open | — | The renderer emits clause excerpts. The roadmap context containing outcomes is outside the plan inventory. |
| F5 | Template uses unsupported Verify suffix | yes | hardening | open | — | PLAN.md line 67 uses plus directly affected acceptance ids. The command reader stops without yielding that command. |
| F6 | Superseding manual confirmation refused | yes | hardening | open | — | The phase filter counts both DEC rows before comparing the requested digest. Preserve the earlier row in any correction. |
| F7 | Estimate overrun requires a record | yes | completeness | open | — | Native planning comparison at 8493b773 counts 2629 source additions including index and reach evidence, 1011 tests, 31 fixtures and 2932 generated. Carry the variance to the phase record when unblocked. |

The owner allowed one review of the corrected commit and required a stop on a remaining blocker. F1 was reproduced by execution. F2 through F6 were checked by source inspection. F7 uses the planning comparison. No phase completion or further round is authorized by this ledger.
