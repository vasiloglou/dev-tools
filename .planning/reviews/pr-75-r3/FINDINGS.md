# Findings ledger: pr-75-r3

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
| F1 | Product fixtures outside configured source roots escaped audit on re-lock | yes | blocking | fixed | 05c647d | The audit and supervisor movement use audit_product. The same external fixture is refused on the phase branch and requires a reviewed candidate before its re-lock and next wave succeed. |
| F2 | Literal POSIX backslashes and line breaks were rejected | yes | hardening | fixed | 05c647d | Actual Git paths containing a backslash, newline and carriage return survive inventory. |
| F3 | A Python source the current parser cannot read prevented inventory | yes | hardening | fixed | 05c647d | A Python template that raises SyntaxError produces a file-level review obligation and a reviewer command. |
| Style | Diff matching shadowed Git entry names | yes | completeness | fixed | 05c647d | Matching-block offsets now have separate names. |
