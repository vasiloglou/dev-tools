# Findings ledger: plan-r2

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
| F1 | Future candidate does not exist at Plan | yes | blocking | deferred | — | D5 proposes deferred producer references with dependency and wave-start verification. Owner rulings recorded in plan §10; round 3 found no milestone-plan blocker.  Track remaining acceptance details at the phase spec gates and in the plan-r3 ledger. |
| F2 | Gap reapproval is ambiguous on upgrade | yes | blocking | deferred | — | D6 proposes baseline and plan-set adoption; owner ruling needed. Owner rulings recorded in plan §10; round 3 found no milestone-plan blocker.  Track remaining acceptance details at the phase spec gates and in the plan-r3 ledger. |
| F3 | Early starts bypass the admitted wave | yes | blocking | deferred | — | Propose dropping early starts for adopted phases; owner ruling needed. Owner rulings recorded in plan §10; round 3 found no milestone-plan blocker.  Track remaining acceptance details at the phase spec gates and in the plan-r3 ledger. |
| F4 | A DEC may waive a missing artifact | yes | hardening | deferred | — | D7 proposes separate hard issues; owner ruling needed. Owner rulings recorded in plan §10; round 3 found no milestone-plan blocker.  Track remaining acceptance details at the phase spec gates and in the plan-r3 ledger. |
| F5 | Pinned source may become unreachable | yes | hardening | deferred | — | D6 proposes persisted accepted evidence; squash/GC fixture still needed. Owner rulings recorded in plan §10; round 3 found no milestone-plan blocker.  Track remaining acceptance details at the phase spec gates and in the plan-r3 ledger. |
| F6 | Legacy spelling conflicts with JSON null | yes | completeness | deferred | — | Draft now consistently uses JSON null for the candidate value. Owner rulings recorded in plan §10; round 3 found no milestone-plan blocker.  Track remaining acceptance details at the phase spec gates and in the plan-r3 ledger. |
| F7 | Upgrade init and retry undefined | yes | completeness | deferred | — | Named dedup-init, atomic publication, refusal on conflicting retry, and the wave-start commit check. Owner rulings recorded in plan §10; round 3 found no milestone-plan blocker.  Track remaining acceptance details at the phase spec gates and in the plan-r3 ledger. |
| F8 | Automatic coverage overclaims other languages | yes | hardening | deferred | — | Narrowed D1 and case C to Python; reviewer fallback for other languages awaits ruling. Owner rulings recorded in plan §10; round 3 found no milestone-plan blocker.  Track remaining acceptance details at the phase spec gates and in the plan-r3 ledger. |
| F9 | Solo task commits can precede audit | yes | hardening | deferred | — | Recommend temporary integration for solo waves as well; owner ruling needed. Owner rulings recorded in plan §10; round 3 found no milestone-plan blocker.  Track remaining acceptance details at the phase spec gates and in the plan-r3 ledger. |
| F10 | Legacy acceptance should retain prior exit | yes | completeness | deferred | — | Case G now checks both accepted and refused legacy plans. Owner rulings recorded in plan §10; round 3 found no milestone-plan blocker.  Track remaining acceptance details at the phase spec gates and in the plan-r3 ledger. |
