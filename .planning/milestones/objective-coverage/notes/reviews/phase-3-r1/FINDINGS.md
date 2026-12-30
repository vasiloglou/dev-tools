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
| F1 | Restore prior approved declaration after refused ruling | yes | blocking | open | — | The restore case still requires a DEC for a never-effective change. |
| F2 | Supersede an initially invalid historical ruling | yes | blocking | open | — | The no-delta case still reports PLAN_REVIEW after a corrected approval. |
| F3 | Exercise review launches under the initial grant | yes | blocking | open | — | The original journey exited 0 while asserting the offline action log did not exist. |
| F4 | Exercise missing scope and branch bindings | yes | blocking | open | — | The approved test reached auto close despite the four installed failures reproduced separately. |
| F5 | Distinguish delegated ranges and unrelated decisions | yes | blocking | open | — | The ranges case accepts open-ended delegation without independent comparison. |
| F6 | Preserve escaped pipes in the approved description | yes | hardening | open | — | The pipe case rejects the exact escaped owner row. |
| F7 | Detect stale release dependency hashes in the PR check | yes | hardening | open | — | The committed input mutation is rejected by release but the PR runner reads no dependency pins. |

## Review convergence

The first round identified five blockers and two hardening changes. The delegated-range example permits an approval without the required comparison, so its demonstrated effect makes it blocking. Use the existing authorized review limit. End discretionary rounds if a majority concern the prior repair, if counts stop falling over two rounds while severity falls, or if a majority concern completeness. Preserve the independent review of the final commit.

Round 1. Claude Code was the sole seat. Seven findings, zero introduced by prior review repairs, five blocking, highest severity blocking, changes requested.
