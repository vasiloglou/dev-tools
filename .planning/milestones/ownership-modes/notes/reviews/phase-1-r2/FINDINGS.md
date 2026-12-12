# Findings ledger for the follow-up

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Missing parent before exporter link | yes | blocking | fixed | 9e716a44 | test_exporter_repository_symlinks admitted absent/../file before repair. Require strict resolution. All four link cases now refuse. |
| F2 | Working tree hid committed settings | yes | blocking | fixed | 9e716a44 | test_hidden_committed_settings reproduced all three cases under skip-worktree. Check the selected revision for settings. Reject a symlink and malformed JSON with exit 3. Include the committed managed settings digest on verification. |

The pre-repair source is bound by the round 2 brief and diff. F1 attacks the resolution code added for round 1. F2 attacks the earlier settings presence check from d1f50cac. The parent-path and receipt tests remain in the selection. No third phase review was authorized. The fixes enter the separate close review.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Gemini 4 Neon high | 4 | 0/4 | 2/4 | blocking | CHANGES_REQUESTED |
| 2 | Gemini 4 Neon high | 2 | 1/2 | 2/2 | blocking | CHANGES_REQUESTED |
