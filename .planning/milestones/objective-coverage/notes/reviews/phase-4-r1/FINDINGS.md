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
| F1 | A version 1 phase that is still open can complete without outcome evidence when an earlier release attested it | yes | hardening | deferred | — | Target: a follow-up to dev-tools#323. An earlier version of this row said rejected, which is reserved for findings that do not reproduce. The candidate refuses to start or attest a version 1 phase. Reaching the branch needs a phase started and attested by 0.3.21 to 0.3.26, or a receipt written by hand. No committed fact separates the two dates. The limit is accepted for this phase and the output names the unjudged outcomes. |
| F2 | The replay case runs only on history the candidate wrote for itself | yes | completeness | fixed | 6b998b17 | test_completed_version_one_replay now uses the real 0.3.26 writer in the milestone and roadmap workflows of both plugins. The candidate also reports phase 3 of this milestone as complete. |
| F3 | Nothing reads the mark that says no report was judged | yes | hardening | fixed | 6b998b17 | test_completed_version_one_replay checks unjudged_outcomes. It failed at 9e2077ed with a missing key and exits 0 now. |
| F4 | Three weaker diagnostics in the parallel tests | yes | completeness | deferred | — | Target: a follow-up to dev-tools#323. Every failed case still fails the test and is named. Better messages can follow. |
