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
| F1 | Plan repair pointers would fail on another checkout | yes | blocking | fixed | b84a1f9 | Ledger now points to 4227dac. Equal plan and plan-record bytes verified. |
| F2 | Pointer from shared coders to the milestone-only decision can be misread in dvtp | yes | hardening | deferred | | The paragraph states consent and Skip setup directly for both variants and labels the pointer as milestone-workflow guidance. Owner may clarify the cross-plugin link in future documentation work. |
| F3 | V7 named the pre-rebase base | yes | hardening | fixed | b84a1f9 | Companion ruling records the actual V7 comparison against 2e40466. Original phase start and spec digest are retained. |
