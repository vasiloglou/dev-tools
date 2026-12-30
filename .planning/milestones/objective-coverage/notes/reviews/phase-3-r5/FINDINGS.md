# Findings ledger: phase-3-r5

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
| F1 | The observed command can write its own witness calls | no | hardening | deferred | — | Confirmed by reading only. Deliberate forgery of the kind already stated. Target: a follow-up to vasiloglou/dev-tools#323 that names this route beside the forged code identity limit. |
| F2 | No focused check runs the monitoring path end to end | yes | completeness | deferred | — | The pinned gate uses Python 3.11. All 16 recorder cases exited 0 on beast-3 under Python 3.12 and 3.13 with these bytes before the commit. Target: a follow-up to vasiloglou/dev-tools#323 that adds a newer Python to the focused check. |
