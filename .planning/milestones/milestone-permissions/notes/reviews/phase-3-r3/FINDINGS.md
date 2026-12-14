# Findings ledger for phase-3-r3

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Inherited repair proposed when main was outside signed worktrees | yes | blocking | fixed | fb166136dfd07df23df9503ff9bea1238ed4549e | test_f1_codex_inherited_edit_requires_main_in_signed_worktrees failed before the change. Preview and apply now refuse that edit. Current pairs remain inspectable. The local denial allegation was rejected separately because Host.live already reads main's restrictions. |

See the [scope ruling](../../phase-3-scope-ruling.md) for review convergence and the boundary of the independent opinion. No round reviewed the repaired bytes.
