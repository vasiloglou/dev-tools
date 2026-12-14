# Findings ledger for phase-5-r2

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Preview offered once for a mixed excluded request | yes | hardening | fixed | 56805eeb226578737bfcf7c2c5d583fe31db6822 | test_r2_once_requires_terms_within_standing_selection and both probes require the same exclusion rule as record. |
| F2 | No subsequent decline test for narrowed standing | yes | completeness | fixed | 56805eeb226578737bfcf7c2c5d583fe31db6822 | test_r2_decline_preserves_standing_exclusions now verifies GrantStore.check. The suggested lost union did not reproduce because _restrict already keeps the earlier denied set. |
| F3 | First row budget could differ from other rows | no | completeness | rejected | n/a | validate_terms at lines 214–221 requires every budget equal to the common ceiling before intake uses the first. |

The reviewer numbered the comments 1 through 3. The ledger uses the corresponding F identifiers. The APPROVE opinion predates this hardening. No further phase opinion under the [convergence ruling](../../phase-5-review-ruling.md).
