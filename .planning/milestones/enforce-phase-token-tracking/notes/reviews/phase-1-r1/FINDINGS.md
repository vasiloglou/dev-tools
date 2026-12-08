# Findings ledger: phase-1-r1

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

| Finding | Class | Disposition and evidence |
|---|---|---|
| F1 | blocking | Fixed. The recovery regression initially exited 1 on missing --runs. The scoped listing now exposes the measured successor and the superseded start. |
| F2 | blocking | Fixed. Interrupted, failed and superseded runs remain visible as gaps and require a fresh measured turn to re-verify their work. The original run still refuses completion. |
| F3 | hardening | Fixed for symlinked HOME by resolving the home prefix. Nested journal symlinks still refuse. The instructions give the canonical-path remedy and the default-path test uses a linked HOME. |
| F4 | blocking | Fixed. An accepted run reports its driver observation count, token subtotals, unknown rows and trace-level issues. The recovery regression verifies the report. |
| F5 | hardening | Fixed for role changes inside the same phase. Phase and milestone transitions retain their own activation boundaries; verify before switching. |
| F6 | blocking | Fixed. A shared journal report for one project excludes another project's run counts. The two-repository import regression verifies identical coverage and totals. |
| F7 | completeness | Fixed. The phase instructions identify each driver's session variable and the controller alternative. |

One reviewer is one reviewer. The opinion addresses the reviewed bytes. The fixes after this round were verified with focused regressions and a new real driver turn.
