# Findings ledger: phase-4-r1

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
| F1 | A missing decision ID reused the preceding ID in the hold | yes | hardening | fixed | c62a5edd | The two-decision control now reports null while keeping the earlier counts. |
| F2 | Invalid settings lost the repair response shape | yes | hardening | fixed | c62a5edd | The malformed settings control now reports null decision and empty bindings. |
| F3 | The installed probe lacked a positive control and precise refusal assertions | yes | completeness | fixed | c62a5edd | Added a valid packet and checked the reason for each refusal. The existing judge already returned accepted. |

Both malformed inputs exited 1 before and after repair. The three regression cases against the reviewed code yielded two failures and one success. All 17 cases exited 0 after repair. The one authorized review covers 3ec452f4. The repairs have focused verification and remain independently unreviewed.
