# Findings ledger: phase-2-r1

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
| F1 | The new table and guide let a driver reuse an approval after a reproduced regression | yes | blocking | fixed | d084a2e39113ea8ad5e316861cb9ae5f54d824fe | `test_pr_review_session_choice` requires the no-blocker and no-regression conditions in every copy |
| F2 | The options looked limited to unchanged revisions and the guide omitted the plain run warning | yes | hardening | fixed | d084a2e39113ea8ad5e316861cb9ae5f54d824fe | The same test requires both sentences and the posting limit |
| F3 | Swapping the two options in the text passed the test | yes | completeness | fixed | d084a2e39113ea8ad5e316861cb9ae5f54d824fe | Swapped wording exited 0 before and 1 after, in the skill and in the guide |
| F4 | The reference linked from the packaged skill was not tested | yes | completeness | fixed | d084a2e39113ea8ad5e316861cb9ae5f54d824fe | Reverted wording exited 0 before and 1 after |
| F5 | Plain run and refused continuity were not tested on a pull request series | yes | completeness | fixed | d084a2e39113ea8ad5e316861cb9ae5f54d824fe | Rounds 2 and 5 of the same test. The Claude reviewer route already has `test_claude_follow_up` |
