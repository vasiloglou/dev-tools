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
| F1 | The plan can choose the command, and a history row can skip `--reviewed` | yes | blocking | fixed | ac7495b | Reproduced: a gathered scratch, a history and a build-output row with the action edited to a stub ran it; a history row edited to `safe` was removed without `--reviewed`. `test_p2r1_f1_the_plan_does_not_choose_the_command` (3 cases), `test_p2r1_f1_a_history_row_marked_safe_in_the_plan_still_needs_reviewed`. `act` dispatches on the fresh row; history and gathered rows are rebuilt by the scan's code |
| F2 | An id can select another row than the one approved | yes | blocking | fixed | ac7495b | Reproduced: with two scratch ids swapped in the plan, naming the first removed the second. `test_p2r1_f2_an_id_names_only_the_row_the_scan_gave_it`. `id_fits` recomputes the id from the row's path |
| F3 | The recursive unlink checks the owner of the member only | yes | blocking | fixed | ac7495b | Reproduced: with `stat` answering another uid for a file below the member, it was unlinked. `test_p2r1_f3_a_file_another_user_owns_inside_a_member_is_not_unlinked`. A file that arrives between the last look and the unlink is still removed with its folder: in the record's boundary |
| F4 | Two races in the last path checks | yes | hardening | fixed | ac7495b | Reproduced: the first interval: with `real_dir` passed and a link above the folder, the unlink followed it. The second (stat, then unlink by name) is a property of POSIX, which has no unlink by descriptor. `test_p2r1_f4_a_link_above_the_folder_is_not_followed`. The folder is opened from the root down |
| F5 | A walk cut short can let an unmeasured subtree be unlinked | yes | blocking | fixed | ac7495b | Reproduced: with the file limit at 3, a scratch entry of 5 files was review and unblocked, and a cut `node_modules` was a build-output member. `test_p2r1_f5_a_walk_cut_by_the_file_limit_blocks_the_row_and_is_no_member`. A folder the walk could not read stops the unlink itself (T87) |
| F6 | A repository in an ignored folder does not block the worktree | yes | blocking | fixed | ac7495b | Reproduced: a `git init` under the worktree's ignored `build/` left it review with nothing blocked. `test_p2r1_f6_a_repository_in_an_ignored_folder_blocks_the_worktree` |
| F7 | A reflog git could not read leaves the worktree removable | yes | blocking | fixed | ac7495b | Reproduced: with `reflog` answering None, the row was review with nothing blocked. `test_p2r1_f7_a_reflog_git_could_not_read_blocks_the_worktree` |
| F8 | A malformed plan does not always exit 2 before work | yes | hardening | fixed | ac7495b | Reproduced: `version: true` removed a row; integer members raised TypeError; a history row without members removed a row, then raised KeyError. `test_p2r1_f8_a_malformed_plan_exits_2_before_anything` (3 cases) |
| F9 | Legal git folder names defeat two phase-1 repairs; a bare child of a repos folder is not scanned | yes | hardening | fixed | ac7495b | Reproduced: a common git folder with a line break was not seen to hold a shared index; a git folder ending in a space gave no registration; a bare repository under `--repos` gave no worktree rows. `test_p2r1_f9_git_folder_names_are_read_whole`, `test_p2r1_f9_a_bare_repository_in_a_repos_folder_is_scanned` |
| F10 | The removal line overstates a history row's size | yes | hardening | fixed | ac7495b | Reproduced: one old 4 KB and one recent 1 MB session printed 1.0 MB; a row with no old session printed "by unlinking 0 paths". `test_p2r1_f10_a_history_row_reports_the_size_it_removes` |
| F11 | The skill and the page say build output is always review; the page runs three groups in one command | yes | hardening | fixed | ac7495b | Reproduced: `build_row` gave keep with a process in the checkout; the page's dry run named a worktree, a cache and a review row together. `test_p2r1_f11_build_output_in_use_is_keep_and_the_texts_say_so` |
| F12 | The page tests depend on how the HTML and the command are spelled | yes | hardening | fixed | ac7495b | Reproduced: the old pattern found no capture in `<pre class="sample" data-capture='scan'>`, and `str.split` cut a quoted file name in two. `test_p2r1_f12_the_page_is_read_by_its_markup_not_its_spelling`. "Code fitted to its examples" |
