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
| F1 | The roadmap evidence check replays a version 1 phase without a report and does not name the unjudged outcomes | yes | completeness | deferred | — | Target: a follow-up to dev-tools#323. The output list was added after round 1 and is not in the approved specification. The claim is limited to the milestone workflow. Round 1 F1 and F3 say more than that and are corrected here. The roadmap result itself is unchanged and correct. |
| F2 | No test shows close output that names an unjudged outcome | yes | completeness | deferred | — | Target: a follow-up to dev-tools#323. The candidate is run on the close of this milestone, which holds six such outcomes. |
| F3 | No skill text names unjudged_outcomes | yes | completeness | deferred | — | Target: a follow-up to dev-tools#323. The guides are outside the approved paths. |
