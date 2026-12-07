# Findings ledger: phase-2-corpus-r2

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
| F1 | Caught publication failure missing from tuning | yes | completeness | deferred | — | The historic reach_gate:main positive explicitly tests this path before the holdback. No tuning labels changed. |
| F2 | Separate conversion and ownership transfer controls lacked direct assertions | yes | completeness | deferred | — | The historical repaired receipt exercises exception conversion. The release rule treats returned ownership as scoped; a separate targeted case can exercise it without changing tuning counts. |
| F3 | Historical negatives need exact path assertions | yes | hardening | fixed | Pending corpus commit | Assert the known journal path and exclusion of the receipt path, and qualify the report-file claim by acquisition site. |
