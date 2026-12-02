# Findings ledger: pr-73-r3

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
| F1 | An up-to-date receiver got upgrade guidance on a damaged v2 sidecar. | yes | hardening | fixed | cf13c92 | A negative assertion on the existing corrupted projection fixture failed on GND 0.7.1. The repair reads the verifier's machine-readable issue and limits guidance to schema-version rejection. The two cases then exited 0 on 0.6.0, 0.6.7 and 0.7.1. |
| F2 | A hypothetical v3 sidecar would not receive the v2 upgrade hint. | no | completeness | rejected | — | The hint gives the known minimum for v2. No released v3 format or minimum verifier was identified. |
