# Findings ledger for phase-1-r2

The reviewer confirmed all four r1 repairs at db601162. On beast-3 a disposable test module using the numbered fixture reproduced six incorrect outcomes for F1–F3 before the repair. It covered three prose headings, an unrelated quoted key, one unrelated malformed heading removed in a later commit, and a symlink beside an approved plan. The first run exited 1 with six failures.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Some unnumbered headings and unrelated quoted keys were rejected | yes | blocking | fixed | 24e4cd3ce40c3cf43d866e339969cdc2b51a7afc | test_selected_phase_review_residual exercises nonnumeric headings and an unrelated key. Keep malformed numbered declarations and aliases as refusals. |
| F2 | A historical draft outside the proof still blocked an unrelated completion | yes | blocking | fixed | 24e4cd3ce40c3cf43d866e339969cdc2b51a7afc | test_selected_phase_review_residual verifies the original completion after removing an unrelated malformed heading. Existing reopen and alias controls retain the hold. |
| F3 | A matching symlink alongside an approved plan could yield a tentative slot | yes | hardening | fixed | 24e4cd3ce40c3cf43d866e339969cdc2b51a7afc | test_selected_phase_review_residual checks the sibling link. Match the phase plan reader’s candidate modes and require one real directory. |
| F4 | Prior verification still present in the reviewed commit | no | completeness | rejected | — | The native verifier requires the previous verification to remain until the new round is committed. The selected gates ran on db601162, including the reader audit for 30d967f6, both package builds, legacy and parity checks. Their replacement verification is committed with the repair and this round, as required by the installed verification-selection contract. |

The original answer is [review.md](review.md). The reviewer saw the old verification file as expected. Its head was never offered as proof of the newer code.
