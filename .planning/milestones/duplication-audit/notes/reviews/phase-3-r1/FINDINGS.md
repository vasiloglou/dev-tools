# Findings ledger: phase-3-r1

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
| F1 | Unregistered retained tracks block the final gate | yes | blocking | fixed | Round 2 brief | Register local tracks in the documented flow. Preserve the existing branch checker and accept only registration-only STATE edits during integration. The two-track test keeps both branches. |
| F2 | An approved legacy wave after an adopted wave can deadlock the final gate | yes | blocking | fixed | Round 2 brief | Record legacy admission after an adopted wave and allow only its original approved files and ordinary phase evidence. A gap-upgrade fixture exercises the final transition. |
| F3 | Other required phase evidence invalidates the accepted chain | yes | hardening | fixed | Round 2 brief | Permit phase evidence and summaries between accepted waves. Product changes remain restricted. |
| F4 | Preflight rejection can poison retries | yes | hardening | fixed | Round 2 brief | Complete checkout preflight first and key the prepared integration by candidate. Starting an admitted wave at another base refuses before creating a branch. |
| F5 | A reachable revision alone cannot prove human approval | yes | hardening | rejected | — | The approved spec deliberately requires an owner-identified prior approval commit. STATE at that revision is insufficient evidence of human approval and would reject valid historical plan-only commits. |
| F6 | Several recovery and producer cases lack a downstream test | yes | completeness | fixed | Round 2 brief | Added deferred producer refusal, moved refs, recovery after CAS, and successful adopted gap followed by a legacy wave. |
| F7 | Rehearsal summary and count missing | yes | completeness | fixed | Round 2 brief | Stored the actual one-line disposition and execution count alongside the original run. |
| F8 | Additional diagnostics and refactoring | yes | completeness | deferred | — | Added a clear missing-branch diagnostic. The remaining wording and refactoring have no demonstrated gate impact. |
