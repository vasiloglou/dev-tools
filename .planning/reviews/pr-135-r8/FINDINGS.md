# Reproduction at 49f48e61

Fourteen cases failed before the repair. The focused regression run exited 0 after the change. The reviewer used the PR diff outside .planning and the four approved phase specs. Native Claude runs remain deferred.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | CRLF roadmap lost the pending gate | yes | blocking | fixed | 2c4f4aac | test_pr135_pending_variants checks denial and planning allowance with CRLF. |
| 2 | Optional registration values invalidated the primary branch | yes | blocking | fixed | 2c4f4aac | test_pr135_pending_variants covers empty, null, list and commented metadata. |
| 3 | Quoted historical approval could count as new and surrounding spaces could cause a false denial | yes | blocking | fixed | 2c4f4aac | test_pr135_approval_location binds the approval paragraph to new line positions in its own section. |
| 4 | Markdown examples suppressed imports | yes | blocking | fixed | 2c4f4aac | test_pr135_code_spans includes escaped backticks, multiline spans, quotes and lists. |
| 5 | Absolute planning paths through aliases failed | yes | blocking | fixed | 2c4f4aac | test_pr135_absolute_alias and test_pr135_planning_alias exercise both harnesses and retain internal link rejection. |
| 6 | Whole-tree sync pointed to a missing phase script | yes | blocking | fixed | 2c4f4aac | test_pr135_sync_roots now checks the rendered target is delivered. |
| 7 | Failed hook or unrelated feedback counted as a denial | yes | hardening | fixed | 2c4f4aac | test_pr135_codex_denial_signal requires a completed preToolUse notification with blocked status and feedback. |
