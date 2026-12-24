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
| F1 | A rejected, replaced or unrequested probe's stop still adds a journal row | yes | blocking | fixed | ccf3275734829c0d8aae2b0ff57838e289533d7e | `test_rejected_probe_stop_leaves_the_journal`, 18 cases. It contradicted the documented unchanged journal |
| F2 | Joined session and turn text can match another turn | no | hardening | rejected | — | Both parts are already fixed-length digests from `identifier`. The reviewer's input closes its ordinary run. `test_probe_turn_identity_keeps_its_parts_apart` stays as a control |
| F3 | A probe file with a Boolean version or null fields passes validation | yes | hardening | fixed | ccf3275734829c0d8aae2b0ff57838e289533d7e | `test_probe_malformed_fields`, 13 cases |
