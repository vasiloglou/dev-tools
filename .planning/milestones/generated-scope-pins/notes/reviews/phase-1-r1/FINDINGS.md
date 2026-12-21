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
| F1 | replace_all restores non-atomically, stops at the first restore failure, and scope_refresh still reports every file restored | yes | hardening | fixed | 50753153 | Failed on db938cbe: stderr said "every file restored" while rulings/gen.json kept new bytes. Regression: test_scope_refresh_reports_a_file_it_could_not_restore |
| F2 | mkstemp before read_bytes leaves an orphan temporary file when the read fails | yes | hardening | fixed | 50753153 | Failed on db938cbe: catalog/.scope-refresh-* remained. Regression: test_scope_refresh_read_failure_leaves_no_temporary_file |
| F3 | staged files are 0o600, so a refresh tightens scope.json and rulings | yes | hardening | fixed | 50753153 | Failed on db938cbe: catalog/scope.json lost 0o664. Regression: test_scope_refresh_keeps_file_modes |
| F4 | a repeated --exclusion prints a second refreshed line new -> new | yes | hardening | fixed | 50753153 | Failed on db938cbe: two refreshed lines. Regression: test_scope_refresh_repeated_exclusion_is_one |
