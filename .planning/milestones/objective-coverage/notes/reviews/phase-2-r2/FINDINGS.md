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
| F1 | Approved wave notes and separately committed manifests block legacy completion | yes | blocking | fixed | ef4b812b813bef9b1bec1d8b367eae9fb274edbf | test_legacy_gap_completion covers late manifests, context appends and stale plan pointers. test_r2_binding_context_append covers a bound approval before evidence. |
| F2 | Approval-time CRLF plans disagree with committed blobs | yes | blocking | fixed | ef4b812b813bef9b1bec1d8b367eae9fb274edbf | test_r2_binding_crlf_at_approval verifies a public plan gate with exact CRLF expansion. |
| F3 | Legacy instructions omit required approval history | yes | hardening | fixed | ef4b812b813bef9b1bec1d8b367eae9fb274edbf | test_r2_binding_no_committed_approval verifies the recovery message. The roadmap guide explains the committed status requirement. |
| F4 | Approval and execution disagree about extra observations | yes | hardening | fixed | ef4b812b813bef9b1bec1d8b367eae9fb274edbf | test_r2_binding_unsupported_observation rejects mirrored unsupported and proof-only observations at approval. |
