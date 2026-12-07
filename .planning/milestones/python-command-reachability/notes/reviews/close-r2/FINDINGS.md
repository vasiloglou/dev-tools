# Findings ledger: close-r2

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
| F1 | Decoded invalid scenario and argv inputs, and unresolved revisions, retained infrastructure codes | yes | hardening | fixed | a18671ff9e4b575d6b91807e213dbb74c7f81b15 | Three controls reproduced the misclassification. The final query validation returns invalid_input and the existing missing-engine test still returns infrastructure. |
| F2 | The sweep's verification link was missing and the first packet was untracked | yes | completeness | fixed | d0ef7175c29e683d7f0adf2bc147c8512de207ae | The tracked close-verification-r2.md links directly to recorded per-command exits. The first packet and ledger are retained by the same commit. |
| F3 | The wrapper witness test permitted additional spans from another wrapper | yes | hardening | fixed | a18671ff9e4b575d6b91807e213dbb74c7f81b15 | The same corpus test now requires equality of the wrapper-local span set for each positive case and zero handler rows for guarded-off. |
