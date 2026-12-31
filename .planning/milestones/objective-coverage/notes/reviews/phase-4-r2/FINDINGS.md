# Findings ledger: phase-4-r2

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
| F1 | The roadmap evidence check replays a version 1 phase without a report and does not name the unjudged outcomes | yes | hardening | fixed | 99dcb790 | test_completed_version_one_replay checks unjudged_outcomes in the roadmap evidence check. It failed before the repair with a missing key. |
| F2 | No test shows close output that names an unjudged outcome | yes | completeness | fixed | 99dcb790 | test_completed_version_one_replay closes the milestone with the candidate and checks both close outputs. |
| F3 | No skill text names unjudged_outcomes | yes | completeness | deferred | — | Target: a follow-up to dev-tools#323. The guides are outside the approved paths. |
