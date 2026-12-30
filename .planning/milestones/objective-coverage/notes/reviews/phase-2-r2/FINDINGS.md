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
| F1 | Approved wave notes and separately committed manifests block legacy completion | yes | blocking | open | — | test_legacy_gap_completion reproduced both refusals in both plugins. |
| F2 | Approval-time CRLF plans disagree with committed blobs | yes | blocking | open | — | test_r2_binding_crlf_at_approval reached the public check and reported changed approved plan set in both plugins. |
| F3 | Legacy instructions omit required approval history | yes | hardening | open | — | test_r2_binding_no_committed_approval received a dirty STATE.md error instead of a recovery instruction. |
| F4 | Approval and execution disagree about extra observations | yes | hardening | open | — | test_r2_binding_unsupported_observation reached plan_approved with latency and with proof-only permission. |
