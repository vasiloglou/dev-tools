# Findings ledger: close-r2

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
| F1 | A cache cleaned by its tool was unblocked when its walk stopped before the end | yes | blocking | fixed | 3c5b2aa | Reproduced: a uv cache holding a file and a checkout, the file limit at 1, gave review with nothing blocked. `test_close_r2_f1_a_tool_cleaned_cache_whose_walk_was_cut_is_blocked`, red on bf60fc4. A walk that did not reach the end blocks every cache row |
| F2 | A cache another tool names now was still removed as the report's tool | yes | hardening | fixed | 3c5b2aa | Reproduced: brew named ~/.npm/_cacache, then npm appeared; the old brew row still said "would remove". Same unlink of the same folder, so no extra path was reached. `test_close_r2_f2_a_cache_another_tool_names_now_is_refused`, red on bf60fc4. The comparison holds a package row to its tool |
| F3 | Build output was removed from a checkout a package tool now names as its cache | yes | hardening | fixed | 3c5b2aa | Reproduced: a build-output row, then brew naming the checkout; the dry run said "would remove". `test_close_r2_f3_build_output_of_a_folder_a_tool_now_names_is_refused`, red on bf60fc4. package_named is asked first |
| F4 | A stub misprinted a path with a quote or a backslash | yes | hardening | fixed | 3c5b2aa | Reproduced by hand: the unquoted stub exited 2 on O'Brien; echo of the quoted one\ctwo printed a cut path; printf printed both whole. `test_close_r2_f4_a_stub_prints_its_path_as_it_is` (2 cases). Every stub prints with printf and q() |
| F5 | A checkout inside a checkout of a worktree folder was not discovered | yes | completeness | fixed | 3c5b2aa | Reproduced: c's worktree inside b's worktree under a's folder; scanning from a missed c. `test_close_r2_f5_a_checkout_inside_a_checkout_of_a_worktree_folder_is_found`, red on bf60fc4 |
| F6 | T41 kept inherited GIT_CONFIG_* variables; T50's pip could read its own installation's config | yes | hardening | fixed | 3c5b2aa | Reproduced by reading the environments the tests build. T41 drops GIT_CONFIG_COUNT, GIT_CONFIG_PARAMETERS and every GIT_CONFIG_KEY_ and GIT_CONFIG_VALUE_; T50 sets PIP_CONFIG_FILE to the null device and UV_NO_CONFIG. Both exited 0 after |
| F7 | A complete ignored entry gained a partial field, so a report written before it no longer compared | yes | hardening | fixed | 3c5b2aa | Reproduced: bf60fc4 writes partial false on every ignored entry. The field is written only when true. `test_close_r2_f7_a_complete_ignored_entry_is_written_as_before`, red on bf60fc4 |
| F8 | A2 named only gathered scratch for the report's members; A3 left the cut-walk tier ambiguous for a live or locked worktree | yes | hardening | fixed | 3c5b2aa | Reproduced: a history row's listed sessions bound its removal; a live worktree with a cut walk was keep and blocked. A2 and A3 now say both |
