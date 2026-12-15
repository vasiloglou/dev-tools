# Plan review round 2

Draft repairs are recorded in 8c735e77. Runtime verification remains pending. Review inputs are preserved in the adjacent plan-r2-input directory.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Competing tables received two exits | yes | blocking | fixed | 8c735e77 | Plan §2 now separates requirement, advisory selection and legacy behavior with distinct facts outcomes. Test each row in C2. |
| 2 | A quoted digest can hide a damaged key | yes | blocking | fixed | 8c735e77 | Spec §6.5 requires a following separator for key completion. T4 crosses all three value forms with both orders. |
| 3 | Missing separator and foreign trial ambiguity | yes | blocking | fixed | 8c735e77 | Spec §6.4–5 and T5 distinguish EXP_001-a from an exact foreign ID and unrelated metadata. |
| 4 | Integration and public outcome checks missing | yes | completeness | fixed | 8c735e77 | Plan §4 adds focused and mutation tests at integration and exact facts and verification outcomes for C2. |
