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
| F1 | Fence grammar was underspecified | yes | hardening | fixed | Phase 2 record | Prompt explicitly requires a lowercase json opening fence. |
| F2 | Same-name definition with simultaneous edits can misidentify the added line | yes | hardening | fixed | Phase 2 record | When old and new occurrences cannot be matched uniquely, include every unmatched occurrence for inspection. |
| F3 | Star or indented Markdown bullets are not recognized | yes | completeness | fixed | Phase 2 record | Accept both common bullet styles and leading indentation. |
| F4 | Packet itself is in the planning directory | yes | completeness | fixed | Phase 2 record | Restricted brief explicitly permits the named packet while excluding other planning records. |
