# Findings ledger: phase-2-r2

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
| F1 | Subclass handler prevents outer cleanup | yes | blocking | fixed | Pending repair commit | Conservatively stop assuming propagation when a subclass handler can swallow the I/O failure. |
| F2 | Keyword source escapes publication detection | yes | blocking | fixed | Pending repair commit | Resolve replace and rename source in positional and keyword forms. |
| F3 | Complex aliases silently lose ownership | yes | blocking | fixed | Pending repair commit | Unsupported resource uses are unresolved rather than clear. Exercise tuple, mapping, attribute and walrus. |
| F4 | Nested closure captures ownership | yes | blocking | fixed | Pending repair commit | Detect a temporary name referenced across an unsupported nested scope. |
| F5 | Dynamic keyword argument obscures deletion mode | yes | hardening | fixed | Pending repair commit | Mark unknown keyword expansion unresolved. |
| F6 | Re-raising an alias is treated as handling | yes | hardening | fixed | Pending repair commit | A named propagated exception remains possible rather than assumed converted. |
| F7 | Unmodeled logging calls can create uncertainty | yes | hardening | deferred | — | Accepted precision boundary of the advisory pilot. Treat unknown effects as unresolved. |
