# Findings ledger: phase-2-corpus-r1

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
| F1 | Dynamic deletion control is vacuous | yes | blocking | fixed | Pending corpus commit | Use an unknown publisher that receives the temporary name. |
| F2 | Cleanup control fails after successful replacement | yes | blocking | fixed | Pending corpus commit | Model guarded cleanup and clear the sentinel after success. |
| F3 | History cases lacked pins and a narrow receipt claim | yes | blocking | fixed | Pending corpus commit | Name both revisions, rules, exact public boundaries and receipt versus journal scope. |
| F4 | Static exception family was ambiguous | yes | blocking | fixed | Pending corpus commit | Restrict the bounded JSON rule to JSONDecodeError; keep UTF-8 runtime results in Phase 1. |
| F5 | Discarded held-back early return was outside publication scope | yes | blocking | fixed | Pending independent replacement corpus | Replace the entire exposed held-back draft with cases authored by the independent reviewer. |
| F6 | Held-back set visible to implementer | yes | blocking | fixed | Pending independent replacement corpus | Separate tuning inputs from answers and keep newly authored holdback out until the checker is pinned. |
| F7 | Clear temp controls can pass without modeling ownership | yes | hardening | fixed | Pending corpus commit | Both tuning controls now use real replacement and exception cleanup, one through an alias. |
