# Findings ledger: phase-3-r2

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
| F1 | Phase-specific delegation without an approval verb | yes | blocking | fixed | 44ed264402e7d831cd81552575eaf7100c94e38d | An explicit phase gate allowed manual confirmation. Replace the verb filter with structural phase scope. Retain manual confirmation for unrelated decisions. Regression in delegated_ranges. |
| F2 | Restore scope after a superseded rejected transition | yes | blocking | fixed | 44ed264402e7d831cd81552575eaf7100c94e38d | The reformat and altered-row cases remained pending after restoration. Separate eligibility at introduction from subsequent proof retention. Keep the decision rule and restore contextual errors on empty register replay. Regression in scope_transition_case reformat and altered-row. |
| F3 | Premature ruling before ledger classification | yes | hardening | fixed | 44ed264402e7d831cd81552575eaf7100c94e38d | A later correction still reported missing classification. Distinguish immutable introduction errors from subsequently lost evidence. Regression in early_ruling and retained_ruling. |
| F4 | Pipes within code spans in scope rows | yes | hardening | fixed | 44ed264402e7d831cd81552575eaf7100c94e38d | Scope and authority readers disagreed on a code span. Use the same table grammar for both. Regression in scope_transition_case code-pipe. |

## Review convergence

Round 1. One Claude Code seat, seven findings, zero from previous repairs, five blocking, highest severity blocking, changes requested.
Round 2. One Claude Code seat, four findings, one caused by the last repair, two blocking, highest severity blocking, changes requested. The first round candidate already refused the reformat, premature ruling and literal code span. The new verb condition caused the delegated gate regression. Stop discretionary rounds. Retain the required independent final review.
