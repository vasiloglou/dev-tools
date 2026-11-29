# Findings ledger: phase-3-r1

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
| F1 | A display model outside the commit trailer grammar aborted the table | yes | hardening | fixed | 3642585 | test_versions_accepts_display_model_alias_and_marks_fallback reproduces the legal bracketed alias. |
| F2 | Missing worktree -z support prevented reading and writing a shared answer | yes | blocking | fixed | 3642585 | test_versions_shared_stamp_when_worktree_z_is_unavailable uses a real linked checkout and a Git wrapper refusing precisely that option. |
| F3 | A failing sibling helper removed otherwise available rows | yes | hardening | fixed | 3642585 | test_versions_retains_driver_on_helper_failure reproduces both helper failures with a still-usable driver. |
| F4 | With a bare primary the stamp is inside the bare repository, unlike the pool's parent fallback | yes | completeness | rejected | | A disposable bare repo with a linked checkout wrote its stamp inside project.git. There is no main working tree. Keeping separate bare repositories in the same folder independent is the intended ownership boundary. |
| F5 | The fallback coder was indistinguishable from a configured coder | yes | hardening | fixed | 3642585 | The alias/fallback fixture additionally pins selection=fallback. The actual refreshed table capture includes the new selection column. |

One reviewer is one reviewer. The original opinion was CHANGES_REQUESTED. No full old Git binary was run. F2's fixture exercises the rejected option. The repaired bytes have regression evidence.
