# Phase 4 · First review

Gemini 4 Neon high identified tests/test_usage_capture.py as the last changed test. This static review covers shared changes from b4525c70 through 916c1ae8. It omits generated copies, component pages, reach data and unchanged dependencies. Commit 5c9dc0d2 adds 49 cases. The selection with four replay controls exited 1 with 27 failures and 26 successes. Test names below omit test_r1_. F1–F10 follow the main list. F11–F16 follow the six potential gaps.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Subsequent administrative turn | yes | blocking | fixed | e040e293 | measured_turn_and_later_prompt also exposed stale acceptance across sessions. Distinguish admission from observation. |
| F2 | Merge authority and credit | yes | blocking | fixed | e040e293 | merge_parents covers inherited proof, advancing targets and novel merge changes. |
| F3 | Native milestone base drift | no | blocking | rejected | — | native_checkpoint_order rejects absent and delayed progress with UNCOMMITTED and BAD_PROGRESS. retain_ruling_and_phase_base preserves the activation parent. |
| F4 | Loss of exception authority | yes | blocking | fixed | e040e293 | retain_ruling_and_phase_base and retain_exception_row cover alteration, removal and unrelated appends. |
| F5 | Roadmap status parsing | yes | blocking | fixed | e040e293 | roadmap_completion_claims and decimal_roadmap_completion cover ambiguous non-native claims and valid decimal phases. Block syntax with complete status already refused. |
| F6 | Divergent native replay | yes | blocking | fixed | e040e293 | native_replay_policy and milestone_replay_policy exposed missing inherited policy. Native landing already refuses simultaneous adoption and completion. |
| F7 | Roadmap verification selection | yes | hardening | fixed | e040e293 | roadmap_command_contract showed governance accepted inputs native selection refused. Shared distinct commands and native_review_and_capture already succeeded. |
| F8 | Dirty component judgment | yes | blocking | fixed | e040e293 | compare_reviewed_tree hid an unindexed committed module through local deletion or catalog changes. |
| F9 | Missing base branch | yes | hardening | fixed | e040e293 | legacy_missing_base exposed an internal error for malformed state. Retain controlled refusal. |
| F10 | Choice types and path scope | yes | hardening | fixed | e040e293 | public_choice_types, unrelated_completion_examples and parentless_side_history cover boolean inventory, unrelated fixtures and a parentless history diagnostic. Null dates are invalid by contract. |
| F11 | Manual hook runtime | yes | blocking | fixed | e040e293 | active_checker reproduced false readiness after manual runtime removal. |
| F12 | Journal placement or recursive lock | no | hardening | rejected | — | private_journal_boundary rejected worktree locations and completed bounded locking on macOS. Linux remains untested here. |
| F13 | Optional native fields | no | hardening | rejected | — | native_review_and_capture replayed review, measured usage and Python safety together. |
| F14 | Workflow safety selection | no | hardening | rejected | — | governed_pr_with_python_safety ran both protected checks and refused malformed policy. |
| F15 | Roadmap private inputs | no | hardening | rejected | — | roadmap_entry_and_wave and milestone_resume_entry exercised fresh and stale stdin on each selected transition. |
| F16 | Pre-adoption takeover | yes | blocking | fixed | e040e293 | takeover_inherits_target reproduced false readiness when the protected target had adopted governance. |

Eight accepted blocking rows and three hardening rows. No Phase 4 repair preceded this review. Two calls per gate, sixteen aggregate. Stop on a majority of findings introduced by repairs, a completeness majority or two flat or rising rounds with declining severity. The executable controls settle the disputed claims. The repaired bytes have no independent opinion.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Gemini | 16 | 0/16 | 8/16 | blocking | CHANGES_REQUESTED |
