# Phase 2 · Review round 2

The [review](review.md) requested changes against 7aeff0e5. The [ruling](../../phase-2-followup-ruling.md) records the reproductions and convergence decision. All five new findings concern first-round repairs. Stop here under the declared budget and stagnation rule. No review opinion covers the repairs below.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Installed Python creates caches and invalidates enrollment | yes | blocking | fixed | 38555090e8f7dbc870dda4d91e3db329ec1a7cb6 | test_followup_installed_launcher_keeps_grant_usable exercises each installed launcher. Reject caches even at provisioning. The launcher suppresses writes by default. An isolated child ignoring the environment requires its own -B or a read-only installation as documented. |
| F2 | Deleting a single hold revives revoked authority | yes | blocking | fixed | 38555090e8f7dbc870dda4d91e3db329ec1a7cb6 | test_followup_emergency_denial_survives_lost_hold and the positive witness and cleanup fault controls require matching readiness. Emergency revocation also invalidates readiness if publishing a hold fails. |
| F3 | A second publication fault strands signed recovery | yes | hardening | fixed | 38555090e8f7dbc870dda4d91e3db329ec1a7cb6 | test_followup_second_fault_before_recovery_intent_allows_safe_retry verifies retry while held, with spending closed. |
| F4 | A repository restoration can reopen unknown scopes | yes | hardening | fixed | 38555090e8f7dbc870dda4d91e3db329ec1a7cb6 | test_followup_repository_restore_cannot_reopen_unknown_scopes requires a signed decision for that scope after uncertain recovery. Retain the first round caller-binding obligation. |
| F5 | Verifying document integrity alone satisfies the paired probe | yes | hardening | fixed | 38555090e8f7dbc870dda4d91e3db329ec1a7cb6 | test_parity_milestone_grants_rejects_verification_mutants requires refusal of a valid signature by a foreign signer and refusal of a different namespace, including at inspection. |

The reviewer used in-memory cases and reading. The supervised regression controls exercised disposable disk state and keys. Real client cache formats, native hook behavior and eligibility to dispatch remain outside this result.
