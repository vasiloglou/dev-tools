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
| F1 | Legacy scope omits shared generated index and capabilities paths | yes | hardening | fixed | Phase 3 record | Include the same shared paths as Plan. The mixed legacy fixture regenerates a module index page. |
| F2 | Committing registration-only STATE between waves falsely blocks progress | yes | hardening | fixed | Phase 3 record | Compare the state frontmatter and body while ignoring only the registration field. Parallel test commits its registrations before final advance. |
| F3 | Registration stripping duplicates frontmatter handling | yes | completeness | fixed | Phase 3 record | Reuse split_frontmatter, preserving the body and all unrelated lines. Other structural refactoring remains a maintenance residual. |
