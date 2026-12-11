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
| F1 | Ceiling regression | no | hardening | rejected | — | Released load_settings already refuses medium and xhigh, confirmed with both settings on 0.1.91. Preserve that contract. |
| F2 | Ambient roots | yes | blocking | fixed | ea15f295 | Compared 1.5.29 active files and settings with §6. Specify marker tests at those paths and bound stock keys. |
| F3 | Missing panel profile delivery and real launch | yes | blocking | fixed | ea15f295 | Unknown agent probe exited 1. Bind the exact plan-r2 profile, require the writer in both paths and replay both captures. |
| F4 | Python launcher | yes | completeness | fixed | ea15f295 | command -v python exited 1 here. Select uv and Python 3.11 for every gate. |
