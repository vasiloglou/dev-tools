# Findings ledger: close-r1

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
| F1 | A dry run took the cache tool the report named, not the one a fresh scan gives the folder | yes | blocking | fixed | bf60fc4 | Reproduced: brew named a folder, then uv named the same one; the dry run on the old report said "would remove by unlinking". `test_close_f1_the_cache_tool_is_the_one_the_scan_would_give_now`, red on 57fc216. The second look runs every tool in the scan's order |
| F2 | A worktree whose walk stopped early was unblocked, and safe when git was clean | yes | blocking | fixed | bf60fc4 | Reproduced with the file limit at 3: a worktree with 5 files in an ignored build folder was review with nothing blocked; with 5 committed files it was safe. `test_close_f2_a_worktree_whose_walk_was_cut_is_blocked` (2 cases), red on 57fc216. Blocked on a cut walk or an ignored folder walked in part; review when the walk was partial |
| F3 | A test stub split a path with a space into two rm operands | yes | blocking | fixed | bf60fc4 | Reproduced: the old stub's body ran rm -rf on two words and left the cache. `test_close_f3_a_stub_takes_a_path_with_a_space_as_one_word`; the old stub shown by hand, since the fix is in the test file. Every path a stub interpolates goes through shlex.quote |
| F4 | A gathered row's id does not name its members, and A2 said the fresh row supplies them | yes | hardening | rejected |  | Reproduced by reading id_key (folder and tier) and judge_scratch (the report's members, each looked at again). The removal reaches only the members the report lists, each judged again and refused whole when one changed (T66); a report replaced at the approved file name is a new report, whose dry run shows the paths it reaches before --yes. A2's text was wrong and is corrected at bf60fc4 |
| F5 | The amendments A1 and A3 disagree with the code on blocks and tiers | yes | hardening | fixed | bf60fc4 | Reproduced by reading worktree_row: a failed git remote gives review without a block; the split-index return precedes W2; a live dirty worktree is keep and blocked; at c2aa3cc the nested path was skipped before the hand-off kind was asked. The plan's A1 and A3 now say what the code does. The code is unchanged for these: W6 already shows every commit on some ref before W7 is read |
| F6 | A repository with a checkout in another repository's .claude/worktrees was not scanned | yes | completeness | fixed | bf60fc4 | Reproduced: repository b with one worktree under a's .claude/worktrees and one elsewhere; scanning from a gave neither. `test_close_f6_a_repository_with_a_checkout_in_anothers_worktree_folder_is_scanned`, red on 57fc216. A one-loop change, fixed rather than deferred |
| F7 | T50 and T41 let host configuration reach the fixture's tools | yes | hardening | fixed | bf60fc4 | Reproduced by reading: T50 passed the host environment but HOME and some cache variables; T41's git and sync ran with the real HOME. T50 now passes only PATH, HOME, TMPDIR and LANG; T41 sets HOME, XDG_CONFIG_HOME and git's config variables for its setup. Both exited 0 after |
| F8 | A cache row could unlink a main checkout a tool named as its cache | yes | blocking | fixed | bf60fc4 | Reproduced: brew named a checkout; the row was review with nothing blocked. `test_close_f8_a_cache_folder_that_is_a_checkout_is_blocked`, red on 57fc216 |
| F9 | The plan's synopsis offers --min-age-days and --min-mb, which the script lacks | yes | completeness | fixed | bf60fc4 | Reproduced: scan with both flags exited 2, "unrecognized arguments". The plan's A5 records it; the settings give both values. The flags are not added |
| F10 | Two record claims exceed their evidence | yes | hardening | deferred |  | Target: the close record, 004-close.md, which states both corrections. Reproduced by reading: 002-phase-1.md's claim covers G3, whose five files ran at c2aa3cc; 003-phase-2.md says device, inode and owner of every removed path, where descendants have their owner checked and only the member its device and inode. Records are not edited after their commit |
