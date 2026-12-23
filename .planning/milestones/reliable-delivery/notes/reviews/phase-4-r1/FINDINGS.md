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
| F1 | A qualification round records a refusal for an API that answered | yes | hardening | fixed | 9afb44510cfc8b9a186497ac10090306257b48d8 | `panel_route` takes the purpose. The matrix case checks qualification and verification in both profiles and failed before the repair |
| F2 | Part of a model name is enough to count as served | yes | hardening | fixed | 9afb44510cfc8b9a186497ac10090306257b48d8 | The whole name must match. Eleven malformed names in `test_panel_harness_controls` |
| F3 | Text that contains a version counts as a recorded version | yes | hardening | fixed | 9afb44510cfc8b9a186497ac10090306257b48d8 | Only a plain version number is accepted. Both reported inputs were admitted by the old code |
| F4 | A missing pin field raises TypeError in the recipe | yes | hardening | fixed | 9afb44510cfc8b9a186497ac10090306257b48d8 | A non-text field is now refused. The old code raised TypeError |
| F5 | Light rounds, an agy model, an unlisted driver and the effort bypass were not tested | yes | completeness | fixed | 9afb44510cfc8b9a186497ac10090306257b48d8 | Added to both tests. The guide now names the credential mode |
