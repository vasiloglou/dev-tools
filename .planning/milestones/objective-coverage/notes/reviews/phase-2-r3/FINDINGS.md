# Findings ledger: phase-2-r3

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
| F1 | Reapproval without intermediate gap commit leaves the first pointer active | yes | blocking | fixed | de020fc671d604ac1bb8b77756dc58ca2a10f7ba | test_legacy_gap_completion covers the single approval commit and stale pointer refusal. |
| F2 | Legacy notes restricted from approval instead of wave boundaries | yes | hardening | fixed | de020fc671d604ac1bb8b77756dc58ca2a10f7ba | test_legacy_gap_completion preserves legacy edits while bound context remains protected. |
| F3 | Missing negative controls for retained approvals | yes | completeness | fixed | de020fc671d604ac1bb8b77756dc58ca2a10f7ba | The targeted binding cases reject altered plans, context replacement and unsupported milestone observations. |
