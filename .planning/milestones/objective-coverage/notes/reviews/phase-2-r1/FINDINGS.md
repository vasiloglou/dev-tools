# Findings ledger: phase-2-r1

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
| F1 | CRLF expansion rejected by evidence reader | yes | blocking | open | — | test_progress_r1_crlf exited 1 with EVIDENCE at cc2fb952. |
| F2 | Legacy gap approvals with a changed plan set cannot finish | yes | blocking | open | — | The first and latest pointer equality test rejects a second historical approval after gaps. |
| F3 | Global ignores disagree with the verification cleanliness check | yes | hardening | open | — | The isolated Git environment resets global settings before status. |
| F4 | Roadmap guide requests objective checks without an active binding | yes | hardening | open | — | Step 6 gives an unconditional instruction. Legacy work can have no active declaration. |
| F5 | Roadmap filenames use two different selectors | yes | hardening | open | — | The prefix and suffix overlap on 01-PLAN.md while the approved glob excludes it. |
| F6 | Dependency evidence represented as positive overlap | yes | completeness | open | — | The serial chain control enters the same recorded positive-overlap fact as simultaneous work. |
