# Findings ledger: pr-190-r9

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
| F1 | The live observer omits the reason for the held PyRel slot | yes | hardening | open | | Partial reproduction of round 3 F1. Instrumenting test_resume_journey on beast-3 showed worker=- and next=wait-capacity for PyRel, not eligible. The observer and rendered row do not distinguish its held slot from ordinary capacity pressure. |
| F2 | Missed steering delivery is deduplicated without a documented retry policy | yes | hardening | open | | test_pr190_exchange_sources exited 0 with a callback returning None and one notification for two observations. dispatch.py adds to sent before calling the host. The reference makes delivery advisory and promises no retry. The observable gap concerns missed notifications, not acceptance of stale evidence. |
| F3 | Journey uses a historical manifest copy | yes | hardening | open | | RAW still reads notes/phase-1-corpus at test_process_roadmap.py line 38. cmp on beast-3 exited 0 for the current copy and shipped source. Round 3 F3 reproduced drift in isolation. Separate sync and plugin checks exercise delivery. |
