# Findings ledger: phase-3-r1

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
| F1 | A later administrative prompt made restore permanently stale | yes | blocking | fixed | fd11009a4f71ca0b69fc6b93e8d79e9c275e0b9a | Both packages refused for an open and a completed administrative prompt after governed enter. Keep the open refusal. A completed administrative prompt cannot replace the last admission. Verified through test_automatic_reporting_restoration. Legacy finalization must use a terminal outside hooked prompts. |
| F2 | Activation renewal used marker presence rather than a rule | yes | hardening | fixed | fd11009a4f71ca0b69fc6b93e8d79e9c275e0b9a | The role-switch controls reproduce different recovery with opt-in. Keep manual continuity. Use renew_activation on a valid saved marker and a role change, including installed reversal. Use a separate review journal. |
| F3 | Missing governed entry was accepted as legacy | yes | blocking | fixed | fd11009a4f71ca0b69fc6b93e8d79e9c275e0b9a | In the governed fixture without enter both packages returned 0 and removed the override. Use the committed policy to select final mode. test_automatic_reporting_restoration requires refusal without entry. |
| F4 | Some model requirements are already guaranteed by earlier checks | yes | completeness | deferred | n/a | Removing completion, activation, assignment and intent from disposable installed projections left all 44 prior restoration and review cases green. No incorrect outcome shown. At close document which rule reversals discriminate, and leave independent evidence for overlapping guards to the owner of future GND enforcement. |
