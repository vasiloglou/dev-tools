# Findings ledger: phase-6-r3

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
| F1 | Example advertised direct path overrides but then overwrote them | yes | blocking | fixed | f3f9139 | One variable names the trusted root. The gate executes the complete setup block with that input. |
| F2 | Start file was omitted from the manual commit instructions | yes | blocking | fixed | f3f9139 | Name both staged files before the defect commit. The live walkthrough stages only those paths and recovers from a new clone. |

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---:|---:|---:|---:|---|---|
| 1 | 1 | 6 | 0 / 6 | 2 / 6 | Blocking | Changes requested |
| 2 | 1 | 4 | 2 / 4 | 1 / 4 | Blocking | Changes requested |
| 3 | 1 | 2 | 2 / 2 | 2 / 2 | Blocking | Changes requested |

The reviewed document supplied the declared three-round budget. The last two findings came from the preceding repair. Stop the review loop under the convergence rule. Verify the exact final setup and correction commands in a disposable checkout. The repair is locally verified after the final independent review. The reviewer did not read these last two text edits.
