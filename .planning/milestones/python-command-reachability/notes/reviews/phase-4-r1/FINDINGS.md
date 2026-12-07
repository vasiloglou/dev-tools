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
| F1 | A missing or untyped runtime outcome appeared as a match | yes | blocking | fixed | f38f8c0308c57875dadd88b64b36fecfc882178b | test_join_requires_a_measured_runtime_outcome |
| F2 | The joined static lane dropped typed failure scope and version | yes | hardening | fixed | f38f8c0308c57875dadd88b64b36fecfc882178b | test_join_retains_typed_failure_scope_and_version |
| F3 | The displayed joined rows lacked their projection command | yes | completeness | fixed | f38f8c0308c57875dadd88b64b36fecfc882178b | The guide shows the formatter that prints the captured joined rows. |
