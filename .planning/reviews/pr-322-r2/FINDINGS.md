# Findings ledger: pr-322-r2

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
| D1 | **Blocking. A linked worktree can inherit another project’s automatic reporting** (usage_capture.py lines 1014–1037) | yes | blocking | fixed | 36bf3113b1f9cf64cd6f4f7abf7ad10796bad9ce | test_automatic_reused_worktree verifies refusal on path reuse, re-arming and isolation of the old pending turn in both plugins and both harnesses. |
| F1 | Module names suppress ordinary branch credit (usage_capture.py lines 226–230) | yes | hardening | fixed | 36bf3113b1f9cf64cd6f4f7abf7ad10796bad9ce | test_automatic_branch_snapshot exercises both module examples, marked commands, ordinary nouns and model reversals. |
| F2 | Sixteen cases require a feature branch object (test_usage_capture.py lines 2963, 3012, 3095) | yes | hardening | fixed | 36bf3113b1f9cf64cd6f4f7abf7ad10796bad9ce | write_null_binding preserves the original entry shape. The 16 affected tests and four recovery cases exited 0 in a clean squash clone without 3702285b. |
| F3 | Existing optional reviews lose measurement with manual implementation journals | yes | completeness | fixed | 36bf3113b1f9cf64cd6f4f7abf7ad10796bad9ce | test_delegated_launch_review_routes verifies visible setup advice and unchanged answers. test_automatic_attribution_guidance covers the upgrade instructions for manual journals. Explicitly armed review journals remain measurable. |
| F4 | Abandoned implementation runs block restoration indefinitely | yes | hardening | fixed | 36bf3113b1f9cf64cd6f4f7abf7ad10796bad9ce | test_automatic_lost_stop exercises refused live restoration, explicit interruption, refused stale or wrong IDs, separate restoration and replay with candidate and 0.3.10 readers. |
| F5 | Untracked planning evidence can select a phase | yes | hardening | fixed | 36bf3113b1f9cf64cd6f4f7abf7ad10796bad9ce | test_automatic_branch_snapshot requires committed evidence, rejects staged-only or changed approvals and retains committed pauses and terminal records after local deletion. |
| F6 | Scope of the GND model and generation wording | yes | completeness | fixed | 36bf3113b1f9cf64cd6f4f7abf7ad10796bad9ce | test_automatic_attribution_build exercises regeneration and stale checks for both models. Installed reversals cover the policy, marker order, nouns, project, recovery and branch evidence. |
