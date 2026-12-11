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
| F1 | Inconsistent links to absent evidence | yes | blocking | fixed | ccb91de7 | Shared v1 with conflicting digests gave incomplete. test_rejects_conflicting_revisions_for_same_missing_target and test_rejects_conflicting_receipts_for_same_missing_send exited 1 before repair. |
| F2 | Use before observed initial | yes | blocking | fixed | ccb91de7 | Reordered u1 gave incomplete. test_rejects_use_or_edit_before_present_initial exited 1 before repair. |
| F3 | Missing row with forged actor | yes | blocking | fixed | ccb91de7 | The independent stranger publisher gave incomplete. test_rejects_unassigned_actor_in_absent_manifest_row exited 1 before repair. |
