# Findings ledger for phase-1-r1

Claude Code read 7fe63b5f. The author reproduced each finding through execution or inspection of the named bytes. The reviewer has not read the repairs or the integration with #266.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Recovery flag checked too early | yes | blocking | fixed | 6633ce3d | test_work_recovery lets the host clear the checkpoint after verified recovery. |
| F2 | Failed qualification stranded the unit | yes | blocking | fixed | 6633ce3d | test_bound_recovery keeps the gap on its own ledger through a new qualification. |
| F3 | Refusal could drop valid proof | yes | blocking | fixed | 0497293d | test_refused_invalidation retains the prior head until a replacement has capacity and authority. |
| F4 | Failure reported as authority | yes | blocking | fixed | 0497293d | test_qualification_diagnostic and test_qualification_crash distinguish pending, compatibility, host and evidence failures. |
| F5 | Drift retry after generation change | yes | blocking | fixed | 0497293d | test_clear_after_drift qualifies the cleared generation with fresh capacity. |
| F6 | Startup cost of preparation | yes | completeness | fixed | 0497293d | The installed coders guide explains both caps. test_qualification_after_hit exercises revocation and deadline expiry. |
| F7 | Ledger reader interrupts a paid save | yes | blocking | fixed | 0497293d | test_settlement_reader_contention holds a reader while the writer retries within its deadline. |
| F8 | Unconditional lookup control failed to parse | yes | completeness | fixed | 0497293d | test_controller_qualification_loss compiles the mutant and forces a hit even for a different workspace. Both installed observers reject it. |
| F9 | Literal policy inputs and ineffective challenges | yes | blocking | fixed | 0497293d | Admission and publication use live and durable observations. The replay checks changed inventory and zero observations at the named decision. Python sequences peer operations and ledger recovery. |
| F10 | Worker reports lose admission stage | yes | hardening | fixed | 0497293d | test_dispatch_qualification_reuse denies qualification and checks the public stage. Only fixed stage names are exposed. |
| F11 | Saved routing schema includes additional values | yes | hardening | fixed | 0497293d | test_routing_schema accepts unknown plan and an HTTPS origin with a path. No live availability is inferred. |
| F12 | Early retry failure can poison a row | yes | blocking | fixed | 0497293d | test_requalification_check_refusal binds the retry marker only with its journal. |
| F13 | Automatic worker, settlement, notifications and clear | yes | completeness | fixed | 0497293d | test_settle_qualification, test_selected_phase_regression_worker, test_extension_refused_before_dispatch, test_qualification_account_update and test_clear_other_model cover the missing paths. |
