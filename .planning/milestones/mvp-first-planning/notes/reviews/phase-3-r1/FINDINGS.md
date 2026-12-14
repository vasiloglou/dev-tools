# Phase 3 review findings

Gemini 4 Neon requested changes at 6d2c53ea. One reviewer is one reviewer. The coordinator reproduced these outcomes using a disposable project before product changes.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A spaced dash hides an ID and summary mentions can count twice | yes | blocking | open | — | declarations returned an empty list for a heading with F1 followed by a spaced dash and returned F1 twice for a numbered finding and summary row. Keep duplicate declarations distinct. |
| F2 | A block list split by a blank line loses an authorized requirement | yes | blocking | open | — | Of REQ-CORE-001 and REQ-CORE-002 only the first survived. Scope the repair to the supported roadmap grammar. REQ_ROW and the plan reader exclude REQ-1 and REQ-V2-01. Arbitrary YAML and a different ID language are outside C4. |
| F3 | Approval accepted a delta only present in the working tree | yes | blocking | open | — | On the installed scanner, edit the suffix note in the second reviewed plan, commit it and leave the exact ruling untracked. The public transition reported plan_approved. |
| F4 | A synced reader substitutes the live panel policy for the committed one | yes | blocking | open | — | Copy the helper outside a plugin and commit required policy. Replace the working settings with an empty object. draft at HEAD changed from required to legacy. |
| F5 | A retained informal plan triggers stale_subject on the Full path | yes | hardening | open | — | panel_subject on an unchanged notes/plan.md, its exact Git revision and digest raised PanelRefusal. The informal name is already recognized by the plan reader. Preserve checks on other file types. |

| Round | Seat | Findings | Self-inflicted / total | Blocking / total | Severity ceiling | Verdict |
|---|---|---|---|---|---|---|
| 1 | Gemini 4 Neon | 5 | No earlier repair | 4/5 | Contract loss | CHANGES_REQUESTED |

No majority completeness or severity trend. One focused repair review remains. The packet omitted generated files and some unchanged function bodies. Installation, behavior and history checks remain separate.

Two earlier transport attempts returned no retained opinion. The first reached the CLI timeout. The helper rejected the next when the coordinator restored implementation notes during execution. The completed submission used the same diff, kept the worktree steady and verified the model, effort and answer digest. Both failures have separate run records.
