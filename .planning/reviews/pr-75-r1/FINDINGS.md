# Findings ledger: pr-75-r1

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
| F1 | A supervisor decision and re-lock blocked the next admission | yes | blocking | fixed | f7cc0b4 | The re-lock fixture exercises an outstanding admission, a subsequent wave and a test edit without a re-lock. |
| F2 | Empty Python definition inventory can include body edits and assignments | yes | completeness | fixed | f7cc0b4 | Clarified the site and PR description. Owner ruling 4 specifies Python definition coverage. The existing zero-additions fixture exercises a body-only change. No broader semantic coverage is claimed. |
| F3 | A non-empty audit depends on the other supported CLI | yes | hardening | rejected | — | The approved mechanism is the independent review helper. The existing same-reviewer negative control verifies this boundary. The site and PR description make the prerequisite explicit. |
| F4 | Upgrading a phase directory with an existing manifest did not install the helper | yes | blocking | fixed | f7cc0b4 | A directory-only sync regression verifies the actual delivered bytes match the canonical reviewer. |
| F5 | Colon in a Git path stopped audit preparation | yes | hardening | fixed | f7cc0b4 | The audit now inventories docs/a:b.md. |
| Style-1 | Alternate JSON fence spellings are rejected | yes | completeness | rejected | — | The response contract requires a single lowercase json fence. No conforming input was rejected. |
| Style-2 | Alternate bullet spellings are rejected | yes | completeness | rejected | — | The approved plan schema specifies the literal capability row. No valid row was shown to fail. |
