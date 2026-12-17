# Findings ledger: pr-190-r5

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
| F1 | One mismatched reservation stops reconciliation for all selected operations | yes | blocking | open | | On beast-3 saved_owners matched one consistent slot but raised Held with reservation identity for an unpublished slot and for an advanced generation with the old ticket. The call precedes the per-owner exception handler. A stale private ticket alone is outside the host contract, but exchange during observation can produce the same mismatch. No release of ambiguous ownership is warranted. |
| F2 | Later-phase input changes miss steering | yes | blocking | open | | With a changed PyRel revision, steer_changed sent zero messages for the retained launch ticket and one for the exchanged phase-3 ticket. Child updates do not update the parent copy. Acceptance still checks pins. |
| F3 | Multiple repairs and diff reviews in one attempt could avoid charges | no | blocking | rejected | | The supported controller cannot request that sequence. Exercised usage_controller.py phase with repair requested. It called implementation, gates, diff, repair and affected-gates once each before recording. Lines 966–1013 have no second review or repair loop. Repeated standalone debit calls are not evidence of an extra controller turn. |
| F4 | Accepted writer pin prevents progress after a changed successor blob | yes | blocking | open | | With ancestry true and the path changed from blob1 to blob2, refresh raised Wait for pkg/impl.py. Shared scopes are allowed. available checks the old entry before admission. Only acceptance or recovery updates pins. This reproduces the admission barrier. Indefinite blocking across every possible owner intervention and the separate native wave path were not exercised. |
| F5 | Completion report can omit verified inputs | yes | hardening | open | | With attachment and completion stubbed at the coordinator boundary, coordinate returned code 0 and m completed verified=- next=none. Attached workers skip the pending loop that populates proofs. The probe checks reporting only. |
