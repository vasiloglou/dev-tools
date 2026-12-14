# Phase 3 review findings

Gemini 4 Neon requested changes at 6d2c53ea. One reviewer is one reviewer. The coordinator reproduced these outcomes using a disposable project before product changes.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A spaced dash hides an ID and summary mentions can count twice | yes | blocking | fixed | 64d0334d | test_plan_triage_r1_regression_declarations distinguishes a declaration from later references and still catches duplicates. |
| F2 | A block list split by a blank line loses an authorized requirement | yes | blocking | fixed | 64d0334d | test_plan_triage_r1_regression_requirements compares the supported flat list with the plan reader. Preserve the blank-line continuation. |
| F3 | Approval accepted a delta only present in the working tree | yes | blocking | fixed | 64d0334d | test_plan_triage_r1_regression_roadmap_ruling exercises clean and uncommitted versions in both installations. |
| F4 | A synced reader substitutes the live panel policy for the committed one | yes | blocking | fixed | 64d0334d | test_plan_triage_r1_regression_sync_policy checks draft and live policy before allowing a dispatch. |
| F5 | A retained informal plan triggers stale_subject on the Full path | yes | hardening | fixed | 64d0334d | test_plan_triage_full_panel checks an unchanged informal plan against the live subject. Supersession stays limited to managed plans. |

| Round | Seat | Findings | Self-inflicted / total | Blocking / total | Severity ceiling | Verdict |
|---|---|---|---|---|---|---|
| 1 | Gemini 4 Neon | 5 | No earlier repair | 4/5 | Contract loss | CHANGES_REQUESTED |

No majority completeness or severity trend. One focused repair review remains. The packet omitted generated files and some unchanged function bodies. Installation, behavior and history checks remain separate.

Two earlier transport attempts returned no retained opinion. The first reached the CLI timeout. The helper rejected the next when the coordinator restored implementation notes during execution. The completed submission used the same diff, kept the worktree steady and verified the model, effort and answer digest. Both failures have separate run records.

Round 2 confirmed F3 and F4. Its new cases refine F5, F1 and F2 respectively. See the [second ledger](../phase-3-r2/FINDINGS.md).
