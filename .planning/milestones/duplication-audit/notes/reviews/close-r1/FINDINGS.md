# Findings ledger: close-r1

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
| F1 | Phase approvals did not cover the final product bytes | yes | blocking | fixed | 1905e27 | Record final source deltas and request an independent opinion on those exact files in close round 2. Until then the later changes have no external review opinion. |
| F2 | Deferred findings absent from sweep | yes | completeness | fixed | 1905e27 | Added explicit dispositions for phase-1-r2 F4, phase-2-r1 F9 and phase-3-r1 F8. |
| F3 | Review count not explicit | yes | completeness | fixed | 1905e27 | Count the plan, phase, live downstream and close rounds separately. |
| F4 | Delegated spec hashes and superseded protocol not recorded together | yes | completeness | fixed | 1905e27 | Added an explicit, retrospective binding of the committed spec bytes to the owner's later instruction. |
| F5 | Fixed rows did not point to commits | yes | hardening | fixed | 1905e27 | Replaced descriptive repair locations with resolvable commit IDs in the findings ledgers. |
| F6 | Two historical selections described without exact pytest syntax | yes | completeness | fixed | 1905e27 | The close notes provide both exact -k selections. Original numbered records are preserved. |
