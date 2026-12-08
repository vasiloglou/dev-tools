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

F1/F2 fixed in the ruling by requiring harness and session on entry and the returned exact run ID on completion. F3/F4 fixed by reporting measurement issues and directing unsupported writers to a supported version. F5 accepted boundary: a turn keeps its start binding. F6 fixed: completed only. F7 rejected as redundant for valid normalized evidence. Two review rounds complete; the implementation and counterexamples are the next instrument.
