# Findings ledger: phase-2-r1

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
| F1 | A finding repaired in two commits counted twice | yes | blocking | fixed | 686c7e4 | test_report_distinct_findings_across_commits failed on the reviewed bytes. The total and each actor count distinct finding ids. |
| F2 | Malformed references on symlink-only or planning-only commits escaped the historical reader | yes | blocking | fixed | 686c7e4 | Both cases of test_report_refuses_malformed_history_reference failed. All in-range references must be parseable before calculating metrics. |
| F3 | The subject grammar accepted a tab or nonbreaking space after the colon | yes | hardening | fixed | 686c7e4 | test_report_fix_subject_separator reproduced 3 repairs where 1 was expected. The spec uses lowercase fix and an ASCII space. |

One reviewer is one reviewer. The inspection-only round returned CHANGES_REQUESTED. Four independent regression invocations failed against the reviewed implementation and passed after repair. The repaired bytes carry the regression evidence. The date-shaped ref can be spelled refs/heads/NAME, refs/tags/NAME or as its object id. The comparison of unnamed coders is grouped under unknown; the close sweep owns the interpretation.
