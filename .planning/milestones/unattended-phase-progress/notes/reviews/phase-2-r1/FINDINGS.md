# Findings ledger · phase-2-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | No supported reconciliation of a reservation after a failed dispatch | yes | blocking | fixed | e423bb3b | test_review_settled_recovery covers five faults. Audit the stopped driver, effects and charge before settlement and fresh authorization. |
| F2 | A cached owner permitted edits in a newly nested Git checkout | yes | blocking | fixed | e423bb3b | test_review_parent_now_owned_by_nested_repo, branch, private directory, checkout and leaf changes. Repeat current ownership and descriptor checks at replacement. |
| F3 | Noncanonical checkout and foreign model identifiers could consume an attempt | yes | hardening | fixed | e423bb3b | test_review_reject_route_before_charge. Require canonical spelling and an unprefixed OpenAI identifier. o3 remains subject to the approved model and server check. |
| F4 | Inspection succeeded from a subdirectory that could not launch | yes | hardening | fixed | e423bb3b | test_review_inspect_subdirectory requires the same exact checkout root as drive. |
| F5 | A changed executable or configuration could prevent gap recovery | yes | blocking | fixed | e423bb3b | test_review_gap_route_change and test_review_legacy_gap_original_route. Preserve the original unit, requalify a changed route and require proof of a legacy binding. |
| F6 | The isolated direct command failed to import its siblings | yes | completeness | fixed | e423bb3b | test_review_inspect_invocation. Direct inspection uses python3 -E -s -B. Keep -I -B for the isolated importing supervisor. This affected the same readiness check as F4. |

All 25 review regressions exited 1 together on 0265a5d1. The repaired selection of 128 controller tests exited 0. No independent opinion covers the repaired bytes.
