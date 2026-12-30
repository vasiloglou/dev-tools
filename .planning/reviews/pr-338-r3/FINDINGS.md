# Findings ledger: pr-338-r3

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
| F1 | An outer arm that ran is refused when its only executed lines are one-line compound statements | yes | hardening | fixed | 912c6ccb | The outer arm in the try input of F2 and the two-inner-ifs input show it. The reviewer's own input stops earlier with "policy obligation enumeration mismatch", which also happens before PR 338 |
| F2 | One-line `try:`, bare `except:` and `case _:` bodies that ran are refused | yes | hardening | fixed | 912c6ccb | All three inputs were accepted before PR 338 and are refused now. An unexercised reason gets past it |

Reviewer's unchecked question: a one-line `def` that is defined or lazily imported but never called is not counted as exercised when it is proved reachable. Checked by running it.

Found while reproducing, not by the reviewer: two arms with the same line span give one obligation twice, and the verifier stops with "policy obligation enumeration mismatch". This predates PR 338. Fixed in 912c6ccb.

Tests: test_shared_line_is_judged_for_its_own_arm and test_arms_on_the_same_lines_are_one_obligation. The repairs are unreviewed.
