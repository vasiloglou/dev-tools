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
| F1 | Candidate 0.1.77 conflicts with origin/main 0.1.81 | yes | blocking | fixed | 6b649f1 | The conflict was confirmed with a dry merge. Authored hunks apply cleanly on 2e40466. The same driver rebuilt the candidate from that base at 0.1.82. |
| F2 | Coordinator ambiguous about initial controller launch consent | yes | blocking | fixed | 6b649f1 | Unqualified launch sentence confirmed in the source and generated workflow. |
| F3 | Shared coders skill relies on capture instructions absent from dvtp | yes | blocking | fixed | 6b649f1 | The generated dvtp process-phase skill has no capture section. Give the owner-consent rule in coders directly. |
| F4 | Completed run with no observed usage has no recovery path | yes | hardening | fixed | 6b649f1 | Synthetic reproduction: entry 0, completed missing transcript 1, repeated stop 1, fresh entry 0, fresh completed 0. Cite the fresh measured recovery in the shared instructions. |
| F5 | Navigation and source selection lag implementation | yes | completeness | deferred | | Preserve the approved spec bytes. The Phase 1 record and close navigation identify the App Server driver and native residuals. |
