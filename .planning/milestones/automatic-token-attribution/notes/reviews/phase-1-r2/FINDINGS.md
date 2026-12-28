# Findings ledger: phase-1-r2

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
| F1 | Decorated requests still inherit the branch | yes | blocking | fixed | e4b153ddc6283877436a3ecc9b4eeac0188198a2 | Planning controls for arbitrary leading format characters, checklists and bullets. Both providers selected reader on the reviewed version. |
| F2 | A file mention, variable or compound word can suppress prose | yes | completeness | fixed | e4b153ddc6283877436a3ecc9b4eeac0188198a2 | Planning controls require reader for an at-sign file path, shell variable, process-wide and start_run. |
| F3 | Terminal filtering bypasses the GND decision | yes | blocking | fixed | e4b153ddc6283877436a3ecc9b4eeac0188198a2 | Branch terminal facts now change admission through branch_eligible. The installed mutation controls reverse phase and close conditions with otherwise valid evidence. |
