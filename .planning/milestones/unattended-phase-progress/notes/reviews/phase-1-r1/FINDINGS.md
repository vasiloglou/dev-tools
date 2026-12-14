# Findings ledger · phase-1-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Null or non-object binding, non-string key | yes | hardening | fixed | 6b8f57e3 | Four in-memory type errors. test_malformed_sibling covers both clients, eight cases red on 89d30387. |
| F2 | Unrelated unencodable Git root hides the one matching row | yes | hardening | fixed | 6b8f57e3 | Simulated a surrogate in the registered set. test_unencodable_root red on 89d30387 for each client. |
| F3 | Same-prompt re-arming can leave only stale local evidence | yes | completeness | deferred | n/a | The quoted messages meet D2. Phase 2 verifies freshness separately and phase 3 keeps manual guidance. |

The repaired cases ran in V1. No independent opinion covers the repaired bytes.
