# Findings ledger: phase-4-r1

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
| F1 | Supervisor touch-ups were credited on the commit without a measured primary row | yes | blocking | fixed | 0038a4b | test_supervisor_round_retention with first_kept=True reproduces the refusal and verifies the documented next primary round. |
| F2 | A supervisor takeover after discarded work had no documented way to pass the join | yes | blocking | fixed | 0038a4b | The same disposable-history test with first_kept=False verifies the required measured takeover and its sole author trailer. |
| F3 | A blank line in a hand-edited JSON Lines ledger exits 2 | yes | hardening | rejected | | Version 1 requires one JSON object per line. The writer emits a newline after every object. An extra empty record is malformed; the fixture verifies the diagnostic identifies the exact line. |

The reviewer used fixed Git log output and did not run pytest. The supervisor reproduced the three cases in disposable repositories. The opinion covers a1e70e5. Repairs and the following tests are later evidence.
