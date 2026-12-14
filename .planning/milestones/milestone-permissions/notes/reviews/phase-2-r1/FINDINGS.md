# Phase 2 · Review round 1

The [review](review.md) requested changes against a7a76037. The [ruling and convergence ledger](../../phase-2-review-ruling.md) preserve reproduction, the two-round budget, stagnation rule and scope of the follow-up. One reviewer is one reviewer. The opinion stops at the reviewed bytes.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Client cache metadata invalidates the installation | yes | blocking | fixed | bb4b3108c4ec6916e3f6a58a6a39a3ed56f6051f | A disposable .in_use marker disabled inspect and revoke. Exercise marker rotation and reject code and link substitutions in test_repair_cache_metadata_is_transient_even_at_provisioning and the adjacent metadata test. |
| F2 | Intent before ledger replacement strands recovery | yes | blocking | fixed | bb4b3108c4ec6916e3f6a58a6a39a3ed56f6051f | Ledger replacement failure blocked both revoke and recovery. Test interrupted publication before ledger and during recovery. Keep unknown spending exhausted and possible denials closed. |
| F3 | CLI refusal masks a missing signature check | yes | blocking | fixed | bb4b3108c4ec6916e3f6a58a6a39a3ed56f6051f | All four paths gave the expected result with a no-op verifier. Five verification mutants failed before repair. Require both real acceptance and failed proof through the installed code. |
| F4 | A new name selects a separate marker | yes | hardening | deferred | n/a | A refused action under three was eligible under a newly started three-b. Do not issue an effect on a caller assertion. Bind the actual delegated identity to dispatch in phase 4 and to fresh versus resumed intake in phase 5 of milestone-permissions. |
| F5 | No durable revocation with damaged state | yes | hardening | fixed | bb4b3108c4ec6916e3f6a58a6a39a3ed56f6051f | Restoring a missing witness could revive a grant after revoke refused. Test emergency holds, missing directories, interrupted recovery and lost restrictions. |
| F6 | macOS Git identity covers only the launcher | yes | hardening | fixed | bb4b3108c4ec6916e3f6a58a6a39a3ed56f6051f | The shared launcher and resolved Git had different digests. Reject the dispatcher and test the real binary in the macOS fixture. |
| F7 | Case aliases and Git false values | yes | hardening | fixed | bb4b3108c4ec6916e3f6a58a6a39a3ed56f6051f | Both tested protected aliases were accepted and three legal false values refused. Test aliases, false spellings, implicit true, explicit empty and ambiguity. |

The reviewer checked 44 digests, correctly bounded the absence of dispatch and confirmed the router, canonical-input checks, checkout restrictions and test independence. The reviewer did not run the disposable key, real store or pytest paths. Operator metadata observations in the review are distinct from the reproductions on disposable fixtures. No live grant was used.
