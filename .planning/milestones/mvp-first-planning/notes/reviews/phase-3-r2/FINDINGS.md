# Phase 3 repair review findings

Gemini 4 Neon requested changes on 64d0334d. One reviewer is one reviewer. Reproduced on the installed helper in a temporary project before product edits.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A committed informal amendment fails replay of the earlier Full review | yes | hardening | open | — | After committing new plan bytes the old notes/plan.md inventory failed stale_subject. The proposed live-check bypass for notes/draft.md was not reproduced. That name already failed closed. Follows phase-3-r1/F5. |
| F2 | A leading summary or a parenthesized reference counts as another finding | yes | blocking | open | — | Both examples returned F1 twice from declarations. Follows phase-3-r1/F1. |
| F3 | Partial requirement IDs authorize additions | yes | blocking | open | — | The two malformed block items produced REQ-CORE-001 and REQ-CORE-002. The old matcher also extracted substrings before phase-3-r1/F2. |

| Round | Seat | Findings | Self-inflicted / total | Blocking / total | Severity ceiling | Verdict |
|---|---|---|---|---|---|---|
| 1 | Gemini 4 Neon | 5 | No prior repair | 4/5 | Contract loss | CHANGES_REQUESTED |
| 2 | Gemini 4 Neon | 3 | 2/3 in the prior repairs | 2/3 | Contract loss | CHANGES_REQUESTED |

Stop here. Two findings trace to the previous repair and the owner's two-round limit is reached. No third opinion. The packet ended at the regression patch and omitted unchanged context, including panel_subject. Inspect the actual reader locally. Keep the verdict distinct from the results of the final executable controls.
