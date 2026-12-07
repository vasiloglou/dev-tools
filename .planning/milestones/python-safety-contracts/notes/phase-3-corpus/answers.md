# Phase 3 expected results

| Case | Expected exit and result |
|---|---|
| test_unrelated_edit_selects_zero | 0, zero selected |
| test_one_line_helper_regression_is_observed | 1, public violation |
| test_candidate_inputs_cannot_override_accepted_case | 1 for edited test, fixture or candidate-only pytest configuration, while the protected case succeeds |
| test_missing_interpreter_is_unverified | 2, unverified |
| test_stale_report_cannot_satisfy_selected_case | 2 with inspect and stale evidence. 0 when the case is rerun successfully |
| test_disabled_project_stays_disabled | 0, disabled |
| test_policy_removal_cannot_exempt_its_own_diff | 1, a base required case cannot be removed by the proposed branch |
| test_target_config_change_invalidates_prior_evidence | 0 on replay. The protected input change stales the earlier result |
| test_missing_base_case_is_unverified | 2, the protected node cannot be collected |
| test_first_adoption_reports_violation_without_enforcement | 0 in trial mode with a recorded violation |
| test_rename_outside_watched_directory_is_selected | 2, selected by the old watched path and unverified because its import fails |
| test_base_amendment_authorizes_exact_candidate_test | 0 for the exact protected grant. 1 for a further candidate edit |
