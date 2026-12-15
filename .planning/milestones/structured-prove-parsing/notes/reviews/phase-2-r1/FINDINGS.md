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
| F1 | Closed comment suffix mistaken for an open block | yes | hardening | fixed | c75568df | comment case now ignores unmatched prose ticks |
| F2 | Escaped tick before a code span splits its pipe | yes | hardening | fixed | c75568df | escape case exercises the shorter opener |
| F3 | Invalid goal delimiter permits a support message | yes | blocking | fixed | c75568df | goals case now stops before judging trials |
| F4 | Invalid context or absent phase bypasses validation | no | hardening | rejected | 1181c08c | context case already refused. trial_home checks settings before any export and returns None for an absent phase. |
| F5 | Draft without a format 2 table cannot list registrations | yes | hardening | fixed | c75568df | draft case returns registration facts only for an unselected draft |
| F6 | Horizontal tab drops suffix or section 4 parent | yes | blocking | fixed | c75568df | tabs case detects the missing G9 method. Both predicates accept horizontal tabs. |
| F7 | Hidden alternative after visible method and absence checks | yes | completeness | fixed | c75568df | after case and challenge exclusion in the matrix. Truncations are sampled, not exhaustive. |
| Minor | Nonbreaking space closes a fence | yes | hardening | fixed | c75568df | fence case requires horizontal space |
