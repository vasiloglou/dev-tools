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
| F1 | A first-parent check refused a valid merged constraint. | yes | blocking | fixed | 0e14b6dc | The regression also exposed same-commit-only acceptance on the roadmap. Verify prior bytes at any approval parent and retained bytes afterward. A root cannot have a prior ruling. |
| F2 | Milestone declaration errors lost their scope. | yes | hardening | fixed | 0e14b6dc | Duplicate keys and malformed syntax returned BAD_PROGRESS. There was no crash. Return BAD_PREREQUISITE and preserve ordinary prose. |
| F3 | The proposal check refused a current gap amendment. | yes | blocking | fixed | 0e14b6dc | Reproduce CHECK_FAILED on the current gap. Check the new proposal and retain separate restrictions on execution, removal and other phases. |
| F4 | The original edit test stopped before the historical deletion guard. | yes | completeness | fixed | 0e14b6dc | The uncommitted change was refused as UNCOMMITTED. Require specific reasons and test a committed ruling. The guard already refused removal. |
| F5 | Project ancestor aliases cause a public refusal. | no | hardening | rejected | — | find_root resolves the alias before constructing Planning. Public CLI checks through a symlinked parent also succeeded. |
| F6 | A failed rule without offending facts disappears. | no | hardening | rejected | — | Both failures were returned. The shared findings reader supplies a null binding when a failed rule lacks offending facts. |

[Reproduction and regression evidence](../../phase-1/reproduction.md) covers all six findings. The [expanded selection](../../phase-1/repaired.ids) exited 0 on 71 cases. This was one independent review of the product diff. The owner authorized no further review of the repaired bytes.
