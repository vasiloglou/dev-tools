# Findings ledger: phase-1-r1

Gemini via agy requested changes. The coordinator reproduced the issues and checked the corrections locally. The second round read the first repairs. The final changes have no further external opinion.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Asymmetric overhead manufactured a gain | yes | blocking | fixed | 2ee200f5 | test_matrix_common_cost_model_is_invariant_to_group_permutations compares the same compute with swapped groups. |
| 2 | Same run served as both observations | yes | blocking | fixed | 2ee200f5 | test_matrix_identity_failures_and_cli exercises repeated run identity. |
| 3 | Ambient pytest settings changed selection | yes | blocking | fixed | 2ee200f5 | test_matrix_capture_refuses_controls_only_when_enabled exercises environment and reorder flags. |
| 4 | A descendant held the timeout pipe open | yes | blocking | fixed | 2ee200f5 | Real subprocess and simulated cleanup checks exercise bounded return. |
| 5 | Missing CLI and worker coverage | yes | completeness | fixed | 2ee200f5 | Captured all groups, tested command refusals, canonical errors and overlapping jobs. |
| 6 | Invalid execution status accepted | yes | hardening | fixed | 2ee200f5 | Boolean and failed sessions cannot train the scheduler. Diagnostic comparisons retain failure evidence. |
