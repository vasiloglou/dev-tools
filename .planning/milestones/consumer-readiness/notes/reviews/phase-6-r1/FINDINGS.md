# Phase 6 · First review

Gemini 4 Neon high confirmed visibility through tests/test_trial_comparison.py. This static review covers the approved spec and authored changes between 6abb8daa and 97719e2f. It excludes generated copies, reach data, component pages and unchanged dependencies. Commit 1991726e contains the new controls. The combined selection exited 1 with 11 failures and 55 successful cases. The separate empty import option test also failed as expected. F1 and F2 follow the two findings. F3 through F7 follow the five uncertainties in order.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Zero-line outcomes | yes | blocking | fixed | 482f65ce | test_zero_line_comparison distinguishes an observed empty patch, empty-file and mode cases from absent evidence. Native wave-audit already refuses a wholly empty child with SCOPE. A mode-only child produced a measured failure. |
| F2 | Unrelated implicit contract | yes | blocking | fixed | 482f65ce | test_ordinary_trial_ignores_unrelated_contract reproduced false selection from another task, keys or values. test_explicit_empty_contract_cannot_select_default and test_import_cannot_select_contract exposed empty-option launch and ledger mutation. |
| F3 | Helper resolution | no | blocking | rejected | — | test_trial_of_approved_wave resolved the execution helper in source and both packages. |
| F4 | Primary tool authority | yes | blocking | fixed | 482f65ce | test_trial_primary_tool_authority showed the pool excludes extra attribution tools but a disabled built-in primary could still consume capacity. Enforce both authorities. |
| F5 | Locked path aliases | no | blocking | rejected | — | Four test_locked_wave_scope_at_admission cases refused noncanonical and protected inputs, including the supporting fixture outside the test tree. |
| F6 | Private candidate attribution | no | hardening | rejected | — | The native wave control verified assignment by dvt-track. The separate counted-history check refused a commit without Coded-By. |
| F7 | Unseen contracts and pins | no | hardening | rejected | — | Alias, reservation, consent and concurrency controls succeeded. The installed parity and build checks replayed the caller pins. No additional defect was identified. |

Three accepted blocking rows. No preceding Phase 6 repair generated these findings. Two-call gate and sixteen-call overall ceilings. Stop for a majority caused by repairs, majority completeness or two flat or rising counts with declining severity. Runtime controls settled disputed inputs. The repaired bytes have no independent opinion.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Gemini | 7 | 0/7 | 3/7 | blocking | CHANGES_REQUESTED |
