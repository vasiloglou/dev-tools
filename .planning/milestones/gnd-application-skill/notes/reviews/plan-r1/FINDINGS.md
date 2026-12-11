# Findings ledger: plan-r1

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
| F1 | Partial fact coverage | yes | blocking | fixed | 754f4c71 | Pinned transition accepted positive uncovered rows for 17 and refused 15. Test that the observation is separate and the partial relation is omitted from covers. |
| F2 | Primality does not demonstrate necessity | yes | blocking | fixed | 754f4c71 | Pinned reference supports modulo and negation over finite supplied domains. Phase 1 is an exercise. Phase 2 changes an independent roster file to exercise actual external input. |
| F3 | Exit collisions leak verification failures | yes | blocking | fixed | 754f4c71 | Probe raised an uncaught TypeError for integer 1. The spec covers provider errors, import errors and all other GND outcomes at the command boundary. |
| F4 | Gate could skip all predicate tests | yes | completeness | fixed | 754f4c71 | Plain pytest does not supply the GND package. The exact gate installs the pin and requires every case with zero skips. |
| F5 | Hypothetical effect on rejection | yes | hardening | fixed | 754f4c71 | Rejected 15 had selected(15) in the hypothetical post. Test no successful output from that case. |
| F6 | Rename test needs a model input | yes | hardening | fixed | 754f4c71 | Original signature lacked a path. Use an injected temporary copy. |
