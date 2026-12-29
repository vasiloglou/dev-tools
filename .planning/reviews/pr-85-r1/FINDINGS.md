# Findings ledger: pr-85-r1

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
| F1 | Project pins a pending release tag | yes | completeness | deferred | — | Remote tag lookup returned no ref. The 0.1.54 release after merge activates the pin, as the PR description records. The old pin cannot serve the new IDs. |
| F2 | No test upgrades either 0.1.53 bundle | yes | hardening | fixed | 3144990 | test_upgrade_from_last_release_before_rename delivers each tagged bundle and runs the new enable command without a previous-release argument. Both cases exited 0. |
| F3 | Old plugin path in the November component review | yes | completeness | rejected | — | The scope explicitly names the November 21–22 revisions. The path is correct for those commits and is historical evidence. |
