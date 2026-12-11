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
| F1 | Full-suite GND import | yes | blocking | fixed | 0ceaad09 | Reproduced pytest collection exit 2 and subprocess rehearsal exit 0. The amendment requires both focused and CI dependency layouts. |
| F2 | Evidence surface for false observations | yes | completeness | fixed | 0ceaad09 | GND reports for two false providers were identical. Assert application observations and call counts for 15 and 17. |
| F3 | Initially empty constrained facts | yes | hardening | fixed | 0ceaad09 | A real empty selected relation with native uniqueness yielded inadequate, exit 2. Both phase gates account for that case. |
| F4 | A pytest skip still exits 0 | yes | hardening | fixed | 0ceaad09 | The skip-only rehearsal exited 0. Require the additional XML case gate and case inventory. |
| F5 | Coverage vocabulary | yes | completeness | fixed | 0ceaad09 | The population format defines covers as fact-type identifiers. Assert against the identifier and pre-snapshot coverage field. |
