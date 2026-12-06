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
| F1 | A worktree holding another registered worktree is `safe`; `git worktree remove` deletes the nested one | yes | blocking | fixed | ebe8623 | Reproduced: in a throwaway repository `git worktree remove` exited 0 and deleted a nested worktree with a modified and an untracked file; `test_r1_f1_…` red at c2aa3cc. Test: `test_r1_f1_a_worktree_that_holds_another_is_never_safe`. Changes T9's third case from `safe` to `review`, ruled by the owner 2026-12-04 ("review + blocked") |
| F2 | A cache path the tool prints with a trailing space or two lines names another folder | yes | hardening | fixed | ebe8623 | Reproduced: `test_r1_f2_…` red at c2aa3cc (the sibling without the space was the row). Test: `test_r1_f2_a_cache_path_is_taken_whole_or_not_at_all` |
| F3 | An lsof name written escaped, or a record without a name, leaves a hole in a liveness set called known | yes | hardening | fixed | ebe8623 | Reproduced: `test_r1_f3_…` red at c2aa3cc; this machine's real `lsof` printed 526 records, each named, none escaped. Test: `test_r1_f3_an_lsof_answer_that_cannot_be_read_exactly_is_unknown` |
| F4 | A bare repository in an agent's scratch folder is `safe` | yes | blocking | fixed | ebe8623 | Reproduced: `test_r1_f4_…` red at c2aa3cc. Test: `test_r1_f4_a_bare_repository_in_scratch_is_review_and_blocked` |
| F5 | With liveness unknown a checkout in scratch has no blocker and is gathered with other entries | yes | hardening | fixed | ebe8623 | Reproduced: `test_r1_f5_…` red at c2aa3cc (no row of its own). Test: `test_r1_f5_a_checkout_keeps_its_refusal_when_liveness_is_unknown` |
| F6 | An ignored folder with a nested worktree and an unreadable folder is left out of W9 | yes | hardening | fixed | ebe8623 | Reproduced: `test_r1_f6_…` red at c2aa3cc. Test: `test_r1_f6_an_ignored_folder_with_a_nested_worktree_and_an_unreadable_folder_counts` |
| F7 | A session whose companion walk was cut short is counted old | yes | hardening | fixed | ebe8623 | Reproduced: `test_r1_f7_…` red at c2aa3cc. Test: `test_r1_f7_a_session_whose_walk_was_cut_short_is_not_counted_old` |
| F8 | `--repos` through a link is read; a link under a worktree place is listed | yes | hardening | fixed | ebe8623 | Reproduced: `test_r1_f8_…` red at c2aa3cc (exit 0, not 2). Test: `test_r1_f8_a_linked_repos_folder_exits_2_and_a_linked_worktree_place_is_not_read` |
| F9 | Reading a split index sets the shared index's time | yes | hardening | fixed | ebe8623 | Reproduced: in a throwaway repository `git --no-optional-locks status` moved `sharedindex.*` from 2020 to now; `test_r1_f9_…` red at c2aa3cc. Test: `test_r1_f9_a_split_index_is_not_read_and_its_worktree_is_review`: such a worktree is `review` and blocked, unread; X3 skips the checkout |
| F10 | Build output holding a checkout is an unlink member | yes | hardening | fixed | ebe8623 | Reproduced: `test_r1_f10_…` red at c2aa3cc. Test: `test_r1_f10_build_output_that_holds_a_checkout_is_not_a_member` |
| F11 | A package cache at a checkout root and its build output share a path; the scan raises | yes | hardening | fixed | ebe8623 | Reproduced: `test_r1_f11_…` raised `ValueError` at c2aa3cc. Test: `test_r1_f11_a_package_cache_at_a_checkout_gives_one_row_and_a_report` |
| F12 | A bare repository's linked worktrees give no row; a relative registration cannot be named | yes | hardening | fixed | ebe8623 | Reproduced: `repositories` returned [] for a linked worktree of a bare clone; `registration_name` returned None for a `--relative-paths` worktree (git 2.53); `test_r1_f12_…` red at c2aa3cc. Test: `test_r1_f12_a_bare_repository_and_a_relative_registration_are_read`. Its first assertion fails first at c2aa3cc, so the second is not shown red on its own |
| F13 | A rename in the worktree column leaves its source read as a path | yes | hardening | fixed | ebe8623 | Reproduced: `test_r1_f13_…` red at c2aa3cc. Test: `test_r1_f13_a_rename_in_the_worktree_column_consumes_its_source` |
| F14 | SKILL.md says git refuses if the worktree changed since the scan; it deletes ignored files | yes | blocking | fixed | ebe8623 | Reproduced: read against the plan's observation and the F1 run, where `git worktree remove` exited 0 over ignored content. Test: `test_r1_f14_the_skill_says_git_deletes_ignored_files_without_asking` |
