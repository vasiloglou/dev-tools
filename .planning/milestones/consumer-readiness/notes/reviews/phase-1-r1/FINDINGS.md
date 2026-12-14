# Findings ledger · Phase 1 round 1

The independent reviewer requested changes. Regression commit e122db2a exercises 90820aeb in disposable projects. The V1 subset exited 1 with 34 failures and 12 controls that succeeded. Four mirrored mutations each caused the V3 subset to fail because parity exited 0. No fixture setup failed. F8 identifies the reviewer's unnumbered style observation. The wrong trial result makes it blocking.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Effective Git dispatch | yes | blocking | fixed | 43ccc302 | test_r1_effective_hook proved a synthetic global override defeated an implicit positive. Preserve local isolation. |
| F2 | Missing generated pages | yes | blocking | fixed | 43ccc302 | test_r1_module_pages removed real generated pages in three locations and added unrelated links. |
| F3 | Legacy compatibility | yes | blocking | fixed | 43ccc302 | test_r1_legacy reproduced eight 0 to 2 changes from bb213bef including --d. |
| F4 | Safe links and pool choices | yes | blocking | fixed | 43ccc302 | test_r1_paths and test_r1_pool_choices cover a–c. Reject the proposed relaxation in d. A symlinked external delivery parent is outside the trusted path contract. Retain the exit 2 control. |
| F5 | Capture declarations | yes | blocking | fixed | 43ccc302 | test_r1_capture_commands and test_r1_capture_sources cover seven spellings, split and duplicate producers and withheld consent. |
| F6 | Argument disclosure | yes | blocking | fixed | 43ccc302 | test_r1_private_arguments found synthetic values on stderr in three abbreviations. |
| F7 | Paired mutations | yes | blocking | fixed | 43ccc302 | test_feature_mutations covers missing text rows, Claude source selection, route-only action and false verification. test_r1_route_action_alone supplies a control. |
| F8 | Malformed progress filename | yes | blocking | fixed | 43ccc302 | test_r1_progress_filename demonstrated a false positive alone and a false negative beside a real file. |

The budget is two calls for the phase. Round 1 has eight findings, none against a prior repair in this phase. Stop if more than half the findings concern the preceding repairs or the same reviewer's count stays flat or rises for two successive rounds with declining severity. Use executable evidence to settle runtime facts. No third call.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Claude Code | 8 | 0/8 | 8/8 | blocking | CHANGES_REQUESTED |

