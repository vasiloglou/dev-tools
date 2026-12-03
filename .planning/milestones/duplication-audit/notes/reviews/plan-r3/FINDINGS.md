# Findings ledger: plan-r3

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
| F1 | Solo wave and early dispatch missing from acceptance rehearsal | yes | hardening | deferred | — | Exact wording submitted in notes/plan-gate-amendment.md for plan gate. |
| F2 | Supplemental gap baseline conflicts with immutable original contract | yes | completeness | deferred | — | Phase 1 spec gate; specify plan-scoped supplemental data and idempotent retries. |
| F3 | Upgrade mid-implementation lacks a dispatch rehearsal | yes | hardening | deferred | — | Phase 3 spec gate; exercise next dispatch and final transition with a prior approved wave. |
| F4 | Unqualified empty-inventory refusal would affect legacy overrides | yes | completeness | deferred | — | Phase 1 spec gate; scope hard refusal to adopted work and test the legacy DEC route. |
| F5 | Historical approved revision has no specified CLI input | yes | completeness | deferred | — | Phase 1 spec gate; define approved revision argument and failure when unavailable. |
| F6 | Plan and audit use different move verdicts | yes | completeness | rejected | — | Issue 74 explicitly uses moves for a planned disposition and move for the independent audit. No shared enum is promised. |
