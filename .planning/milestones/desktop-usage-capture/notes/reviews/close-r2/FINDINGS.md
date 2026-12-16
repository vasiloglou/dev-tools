# Findings ledger: close-r2

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Two red routing reruns lack per-run provenance | yes | hardening | deferred | — | 55b51813 identifies all three failures from the logs. Git path and commit were not retained in each log. The dev-tools owner will check again on the reconciled branch before merge. |
| F2 | Inventory drift missing and related issue unlabeled | yes | completeness | fixed | 55b51813 | The close supplement names the client qualification and inventory owners and explains the agent accounting issue. Retain both in the close record. |
