# Phase 3 repair review findings

Gemini 4 Neon requested changes on 64d0334d. One reviewer is one reviewer. Reproduced on the installed helper in a temporary project before product edits.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A committed informal amendment fails replay of the earlier Full review | yes | hardening | fixed | d069b067 | test_plan_triage_full_panel separates historical replay from live reads. A changed reader-plan.md also escaped a standalone read. Check the exact inventory and revision. |
| F2 | A leading summary or a parenthesized reference counts as another finding | yes | blocking | fixed | d069b067 | test_plan_triage_r2_regression_mentions distinguishes table-only IDs, leading and trailing class summaries, and prose. |
| F3 | Partial requirement IDs authorize additions | yes | blocking | fixed | d069b067 | test_plan_triage_r2_regression_obligations requires complete quoted or unquoted identifiers for both block and inline lists. |

| Round | Seat | Findings | Self-inflicted / total | Blocking / total | Severity ceiling | Verdict |
|---|---|---|---|---|---|---|
| 1 | Gemini 4 Neon | 5 | No prior repair | 4/5 | Contract loss | CHANGES_REQUESTED |
| 2 | Gemini 4 Neon | 3 | 2/3 in the prior repairs | 2/3 | Contract loss | CHANGES_REQUESTED |

Stop here. Two findings trace to the previous repair and the owner's two-round limit is reached. No third opinion. The packet ended at the regression patch and omitted unchanged context, including panel_subject. Inspect the actual reader locally. Keep the verdict distinct from the results of the final executable controls.
