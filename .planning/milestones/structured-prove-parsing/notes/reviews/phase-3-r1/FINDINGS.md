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
| F1 | Unicode phase digits silently normalize | yes | hardening | fixed | c7c44a82 | Require ASCII at Prove entry, retain general planning normalization. Both command examples accepted before repair. |
| F2 | Nested scopes miss delegated patterns | yes | hardening | fixed | c7c44a82 | Follow child globals and module defaults. Added generator and nested default mutations. |
| F3 | Import paths and annotated or unpacked pattern bindings | yes | hardening | fixed | c7c44a82 | Test submodule imports in both sources and both assignment shapes. |
| F4 | Unicode separators manufacture a register row | yes | blocking | fixed | c7c44a82 | Five separators excluded and CRLF retained. |
| F5 | Absent events cause a KeyError | yes | hardening | fixed | c7c44a82 | Missing events now fail the same guard as malformed lists. |
