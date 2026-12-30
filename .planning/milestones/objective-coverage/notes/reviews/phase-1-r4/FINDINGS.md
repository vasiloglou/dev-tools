# Findings ledger: phase-1-r4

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
| F1 | Missing-GND remedy diverges across installations and from the pinned catalog | yes | blocking | fixed | 07e4289d6b4a40ce437978aa75fd70a161769e44 | Both installations give the pinned install command without the random command path. Updated the catalog and configured the offline judge for the solo milestone setup. The four parity cases exited 0 on beast-3. |
| F2 | Other rejected rulings can still prevent correction | yes | hardening | fixed | 07e4289d6b4a40ce437978aa75fd70a161769e44 | Replay each earlier ruling against its own close, review, eligibility and GND decision. Both plugins recover after a rejected assignment, malformed close or missing review. The migration selection exited 0 with 20 cases. |
| F3 | First manual approval lacks a plan digest | yes | hardening | fixed | 07e4289d6b4a40ce437978aa75fd70a161769e44 | Bind manual approval to every plan from the first decision. Both plugins reject missing or stale plan digests and edits to a second plan. Delegation still requires independent comparison. |
| F4 | The replacement ruling can remove a previously unmapped clause | yes | hardening | fixed | 07e4289d6b4a40ce437978aa75fd70a161769e44 | Retain usable source fields while seeking the first eligible anchor. Both plugins reject dropping a clause, rewriting it or changing the source revision during correction. |

F1 was reproduced by execution. F2 through F4 are from source inspection. Claude Code confirmed the five previous repairs and requested changes on this revision. The owner authorized one additional review and automatic continuation if unblocked. Phase 1 remains open.

The owner subsequently requested all repairs and required phases through close under auto=true. Retain the independent review requirement and keep the work local.
