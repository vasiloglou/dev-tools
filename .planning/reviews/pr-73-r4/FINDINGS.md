# Findings ledger: pr-73-r4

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
| F1 | A float schema version of 2.0 triggered integer v2 upgrade advice after GND rejected the malformed evidence. | yes | hardening | fixed | 5dc2e88 | Reproduced with a failing regression on pinned GND. Requiring an integer schema version resolves it. Both fresh-clone cases, including the malformed float, passed on 0.6.0, 0.6.7 and 0.7.1. |
