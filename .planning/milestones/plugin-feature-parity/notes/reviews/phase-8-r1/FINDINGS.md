# Findings ledger for phase-8-r1

Reviewed 3ace0a69. This ledger records the coordinator’s dispositions. The reviewer has given no separate opinion on subsequent changes.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Legacy provider names could not switch | yes | completeness | fixed | 66765593 | Both 0.1.53 transfers failed with the correct external previous release. The reach enable cases now finish through both providers with the same legacy name mapping as commit checks. |
| F2 | Interruption requires identical delivery | yes | hardening | fixed | 66765593 | Reproduced the refusal. Retain forward-only recovery. The documentation and four interrupted-delivery controls cover preserving, restoring and retrying the exact target and peer without changing a receipt. |
| F3 | Pinned bundles missing from automatic upgrades | yes | completeness | fixed | 66765593 | Both 0.1.96 and 0.2.0 same-provider upgrades previously refused. Pinned release catalog checks, successful enable cases and single-byte edit refusals cover both products. |

F2 is a documentation and recovery-test repair. The gate still requires the original approved bytes. No automatic rollback, receipt edit or new authority was added.
