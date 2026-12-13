# Findings ledger for phase-3-r1

Reviewed 9086d6b5. This ledger records the coordinator’s dispositions. The reviewer has given no separate opinion on subsequent changes.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | One provider could remove or replace another client’s hooks and guard | yes | blocking | fixed | 9e95cd50 | Both split configurations changed four files. Require the retiring installation through interruption. See test_paired_split_ownership, split_recovery, sync_ownership and mixed_guard_change. |
| F2 | Partial project settings could silence a bound guard | yes | blocking | fixed | 9e95cd50 | The saved guard went inactive when only the other provider was listed. Require explicit disable. See paired_partial_callback and paired_partial_guard. |
| F3 | Old single-provider configurations had inconsistent ownership | yes | hardening | fixed | 9e95cd50 | The other provider could claim an existing project. An explicitly disabled original callback could stay active. See paired_legacy_provider, paired_legacy_receipt, paired_mode_per_client and paired_custom_override. |
| F4 | Unexpected spaced or quoted tool grant keys escaped inspection | yes | blocking | fixed | 9e95cd50 | Both controls gave preview exit 0. Parse the supported subset and reject ambiguous forms. See paired_header_policy and paired_header_builder_subset. |
| F5 | Quoted launcher and script differed literally from the read-only grant | yes | completeness | fixed | 9e95cd50 | Align the two command positions and the README example. See test_a9_intake_tool_list. Actual client matcher behavior remains unobserved. |

The two diagnostic assertions now check specific refusals. test_snapshot_preview_optimized enforces the same checks under Python optimization. Keep the independent expected names and the conservative check on generated invocation metadata. Unrecognized formats fail closed. The reviewer supplied no example of a supported generated file being refused. [Independent setup observations](../../phase-3/reproduction.md) cover both provider orders.
