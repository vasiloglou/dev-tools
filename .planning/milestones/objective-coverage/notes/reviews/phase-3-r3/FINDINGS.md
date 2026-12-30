# Findings ledger: phase-3-r3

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
| F1 | Broad delegated gate wording may omit independent comparison | no | hardening | open | — | Reported by inspection. Reproduce Approve all gates through close first and treat confirmed loss of independent comparison as blocking. |
| F2 | Coverage of recovery after intervening progress | no | completeness | open | — | Inspect the missing negative control before disposition. |
| F3 | An intervening phase approval may prevent recovery | no | hardening | open | — | Compare setup and status after the proposed sequence. No reproduction attempted before hand-off. |
