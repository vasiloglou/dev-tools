# Findings ledger · close-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Truncated independent packet omitted two dvtp turn details and admission evidence | yes | completeness | deferred | n/a | The reviewer reported 3,540 bytes cut. All ten local packet files matched. The supervisor verified the tail against the retained installations and reran both authority probes and public replay at dbd0c971. No second opinion or independent verification of the omitted tail is claimed. The dev-tools owner carries delivery verification to the next review-tool milestone under sweep item 11. |
| F2 | The packet did not itemize four turns or the supervisor retry | yes | blocking | fixed | dbd0c971 | Reconciled all 36 positions in driver-attempts.json. Positions 22 and 27–29 were missing from the subtotal. The initial missing terminal followed a charged refusal. The later Python error preceded advance and any launch. Its failed invocation is excluded. The retry needed an operator correction before the walk began. |
| F3 | The dvtp result used supervisor timing and resumed a prior plan and spec | yes | hardening | fixed | dbd0c971 | reconciliation.md documents the trace callback, exact pauses, unchanged installed bytes and verified checkpoint ancestry. Accept only the observed resumed walk and separate roadmap under that host. No clean first-attempt, default timing or repeatability claim. The cause remains with the dev-tools owner at the next Codex adapter qualification under sweep item 12. |

One independent close opinion, CHANGES_REQUESTED. The supplementary checks and explanation are the supervisor's work after review. The owner delegated the separate ruling. No independent approval of amended evidence is implied.
