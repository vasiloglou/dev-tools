# Findings ledger: phase-1-r2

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
| F1 | Decomposed phase folder fails legacy adoption on macOS | yes | hardening | fixed | Phase 1 record | Compare the directory identity and use Git's indexed path. Test both normalization forms. |
| F2 | Python encoding declaration ignored | yes | hardening | fixed | Phase 1 record | Detect the Python source encoding and test a Latin-1 file. Other text languages currently require UTF-8. |
| F3 | Capability and deferred-source diagnostics lack field context | yes | completeness | fixed | Phase 1 record | Identify the row and the expected keys. |
| F4 | Three untested rejection variants | yes | completeness | deferred | — | Added the no-search rejection. Unrelated history and committed receipt tampering were verified independently in this round. Retain as optional regression tests at close. |
