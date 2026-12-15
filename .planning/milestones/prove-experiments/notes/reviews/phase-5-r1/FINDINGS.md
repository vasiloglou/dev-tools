# Phase 5 review round 1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | The setting matcher treated unrelated punctuation-delimited keys as selections | yes | blocking | fixed | 8491136b29824700aea0bf14fcb9890aa2a67064 | Four test_promotion_other_keys cases failed on 0b844bd7. A separate legacy case accepted a quoted invalid setting. Require the exact flat key and share its recognition between legacy and registered paths. Validate matching quotes and the value separately. |
| F2 | The proof template omitted the Specify reference | yes | hardening | fixed | 8491136b29824700aea0bf14fcb9890aa2a67064 | test_promotion_guidance failed on the original shared template. Link the lock order in the proposal comment. Verify both references in the shared source and all four generated templates. |

Gemini 4 Neon High reviewed 0b844bd7. One reviewer is one reviewer. The reviewer inspected lineage, eligibility, red and green assertions, the existing lock, installed probes and documentation. The reviewer reported a truncated packet and could not execute gates or recompute every pin. The retained diff.patch is 171729 bytes. The reported size of truncation is unverified.

Both findings concern obligations in the approved spec. The test digest helper also uses UTF-8 without ASCII escaping to match the documented canonical form. That style note changed no expected lending answer. The six failing cases exited 1 before repair. The promotion selection exited 0 with 28 tests afterward.

Budget for this diff is two rounds. Stop after round two, or earlier if more than half of the findings attack the preceding repair or the same reviewer count stays flat or rises twice with falling severity. Round one had two findings and no preceding repair.
