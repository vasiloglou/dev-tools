# Findings ledger: close-r1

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
| F1 | Guard recurrence lacked diagnostic and full-file recovery | yes | blocking | fixed | 0062cb94 | Retained the failing ID, traceback and exit. The 13-case group and later identical full 92-case run exited 0. The ordinary plan mismatch takes a different path. The precise caught exception is unknown. Retain contention risk. |
| F2 | Source addition delta lacked a path inventory | yes | completeness | fixed | 0062cb94 | Reconciled 527 replay, 260 receipt and decision, and three catalog additions against the same base. Listed all 34 paths with hashes. |
| F3 | Recovery commands and verbatim results incomplete | yes | completeness | fixed | 0062cb94 | Added the original hand-off selection, command outputs and revisions. Repeated all 16 hand-off and 71 core cases at 9dcd1faf with exit 0. |
| F4 | Release 0.2.45 companion digest missing from evidence | yes | hardening | fixed | 0062cb94 | Verified both 31a88c74 blobs against the exact catalog digest. No catalog expansion required. |

The [recovery record](../../close/recovery.md) supplements the original reviewed verification. See also the [inventory](../../close/repair-inventory.tsv) and [project evidence](../../close/project-evidence.patch). Reproduction refers to the evidence gaps in the supplied packet. The reviewer requested changes. The supervisor verified the corrections without a further independent round.
