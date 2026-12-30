# Findings ledger: phase-3-r1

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
| F1 | Restore prior approved declaration after refused ruling | yes | blocking | fixed | 0bfb2e1b00170035feb46af4125a6b8cdf7d908e | The restore case still requires a DEC for a never-effective change. Regression in scope_transition_case restore. |
| F2 | Supersede an initially invalid historical ruling | yes | blocking | fixed | 0bfb2e1b00170035feb46af4125a6b8cdf7d908e | The no-delta case still reports PLAN_REVIEW after a corrected approval. Regression in corrected_ruling no-delta. |
| F3 | Exercise review launches under the initial grant | yes | blocking | fixed | 0bfb2e1b00170035feb46af4125a6b8cdf7d908e | The original journey exited 0 while asserting the offline action log did not exist. Regression in test_auto_close with four observed grant launches. |
| F4 | Exercise missing scope and branch bindings | yes | blocking | fixed | 0bfb2e1b00170035feb46af4125a6b8cdf7d908e | The approved test reached auto close despite the four installed failures reproduced separately. Regression in test_scope_at_close successor cases. |
| F5 | Distinguish delegated ranges and unrelated decisions | yes | blocking | fixed | 0bfb2e1b00170035feb46af4125a6b8cdf7d908e | The ranges case accepts open-ended delegation without independent comparison. Regression in delegated_ranges. |
| F6 | Preserve escaped pipes in the approved description | yes | hardening | fixed | 0bfb2e1b00170035feb46af4125a6b8cdf7d908e | The pipe case rejects the exact escaped owner row. Regression in scope_transition_case pipe. |
| F7 | Detect stale release dependency hashes in the PR check | yes | hardening | fixed | 0bfb2e1b00170035feb46af4125a6b8cdf7d908e | The committed input mutation is rejected by release but the PR runner reads no dependency pins. Regression in test_runner_refuses_unreviewed_input. |

## Review convergence

The first round identified five blockers and two hardening changes. The delegated-range example permits an approval without the required comparison, so its demonstrated effect makes it blocking. Use the existing authorized review limit. End discretionary rounds if a majority concern the prior repair, if counts stop falling over two rounds while severity falls, or if a majority concern completeness. Preserve the independent review of the final commit.

Round 1. Claude Code was the sole seat. Seven findings, zero introduced by prior review repairs, five blocking, highest severity blocking, changes requested.
