# Reproduction at c7a1c5ca

The first three cases were exercised in temporary Git repositories. The import cases were checked against synthetic files loaded by Claude Code 2.1.322 using a local endpoint. Tests preserve native behavior where it differed from the reviewer's prediction. No live model or Gate D run was involved.

Round counts for Gemini were 2, 5 numbered findings plus one punctuation note, then 7. Findings 1, 3, 5 and 6 target code changed in b1becb97, at least 4 of 7. Per review convergence the follow-up instrument is the executable corpus. Limit final verification to one check of the reported repairs and material regressions.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Escaped slash in quoted branch | yes | hardening | fixed | b68002c5 | test_pr135_branch_comments confirms phase/01 is recognized. |
| 2 | Registration comments | yes | blocking | fixed | b68002c5 | All three malformed registrations previously selected the secondary branch. They now yield unknown. |
| 3 | Inline gates | yes | blocking | fixed | b68002c5 | test_b5_milestone_revision_and_scope rejects a missing end bracket after a comment and a blank list, and recognizes brackets in a quoted item. |
| 4 | List termination | yes | blocking | fixed | b68002c5 | The indented AGENTS.md example is preserved and a lazy code span is not split. Native Claude did not load the four-space example after the 100. marker, so the test preserves that result. |
| 5 | Inline destinations | yes | hardening | fixed | b68002c5 | Neither a titled inline link nor a parenthesized path loaded the target in the native fixture. |
| 6 | Escaped reference forms | yes | hardening | fixed | b68002c5 | Skip escaped angle destinations and multiline titles. Native Claude loaded tokens in whitespace-only and backslash-newline label examples. |
| 7 | Short comment terminator | yes | hardening | fixed | b68002c5 | test_pr135_markdown_boundaries preserves the active import after both short forms. |
