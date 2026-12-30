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
| F1 | Missing-GND remedy diverges across installations and from the pinned catalog | yes | blocking | open | — | At 6f377f86 the review selection exited 1 on beast-3. 3 failed, 86 deselected in 12.12s. The installed rules checker includes the temporary path supplied by the probe. The runtime_unavailable catalog retains the old message. Preserve the installation command while making the result deterministic and updating the reviewed expectation. |
| F2 | Other rejected rulings can still prevent correction | yes | hardening | open | — | Source inspection confirms that historical close selection can raise before the recovery branch and phase eligibility and review are checked after the digest comparison. Exercise correction after an ineligible phase assignment, missing close declaration and invalid review evidence. |
| F3 | First manual approval lacks a plan digest | yes | hardening | open | — | The first confirmation binds the objectives only. Reapproval checks the plan set. A command can change before the initial gate without changing the confirmation. |
| F4 | The replacement ruling can remove a previously unmapped clause | yes | hardening | open | — | The skipped declaration does not contribute clauses to the next comparison. A new review is required but the dropped request may be absent from its brief. |

F1 was reproduced by execution. F2 through F4 are from source inspection. Claude Code confirmed the five previous repairs and requested changes on this revision. The owner authorized one additional review and automatic continuation if unblocked. Phase 1 remains open.
