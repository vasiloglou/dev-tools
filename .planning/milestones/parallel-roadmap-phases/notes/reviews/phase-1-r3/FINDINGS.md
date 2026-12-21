# Findings ledger for phase-1-r3

Claude Code approved 64e25a08 and confirmed all three r2 repairs. Two isolated examples on beast-3 reproduced the conservative refusals below on that commit. The checks for the reported behavior exited 0 (2 passed in 2.14s). Neither permits an unverified slot.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A heading with no space before the ID is treated as a malformed declaration | yes | hardening | deferred | — | Phase 2 P37 should pin the alias boundary for `## Phase16.5: scratch`. Preview refuses it and still holds the proof after removal. Preserve the hold on ambiguous completion history. |
| F2 | A nonbreaking space in an unrelated state key causes refusal | yes | hardening | deferred | — | Phase 2 P37 should compare the shared reader on `team\u00a0lead: x` and allow unrelated metadata where unambiguous. No lasting proof hold. |
