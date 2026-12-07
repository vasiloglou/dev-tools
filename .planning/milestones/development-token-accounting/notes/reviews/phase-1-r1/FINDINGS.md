# Findings ledger: phase-1-r1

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
| F1 | Incomplete rate basis is priced | yes | blocking | fixed | round 2 input | Add complete rate-basis checks. The null-tier control reproduces. |
| F2 | Impossible or noninteger counters produce rows | yes | blocking | fixed | round 2 input | Reject float usage and overlapping cache counters. |
| F3 | Conflicting copies are silently discarded | yes | blocking | fixed | round 2 input | Both harness controls reproduce; conflicted copies now raise issues. |
| F4 | A copied prefix in another session contributes again | yes | blocking | fixed | round 2 input | Add explicit copied-prefix fixture and test. Keep native lineage verification in Phase 2. |
| F5 | Project corroboration is implicit | yes | blocking | fixed | round 2 input | Add supplied scope and an unknown project case. |
| F6 | Controls and issue identity lack coverage | yes | hardening | fixed | round 2 input | Add Codex, pricing and issue mutations. Key issues by source identity. |
| F7 | Unmeasured coverage shows observed zero | yes | blocking | fixed | round 2 input | Pilot declares unsupported binding and unattempted review joins. |
| F8 | Exclusion and review coverage incomplete | yes | hardening | fixed | round 2 input | Separate files and rows, count absent identities, unsupported versions and unknown reviewers. |
| F9 | Amendment lacks digest and README gives pricing answer | yes | hardening | fixed | round 2 input | Preserve original and amended pins and remove the pricing answer. |
| F10 | Unusual Claude project-folder mappings may be missed | no | hardening | deferred | Phase 2 source discovery | Bound to default paths in this pilot. Test alternate layouts in the product resolver. |
