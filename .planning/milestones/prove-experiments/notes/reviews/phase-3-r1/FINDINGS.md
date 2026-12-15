# Phase 3 review round 1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A transformation could omit its base and evade comparison | yes | blocking | fixed | 98faee7ee150fdb1792c23c41f78cfb5007d2f4b | test_variation_report[unbased] accepted the recomputed no-op. Require the same source's base and mark absent base coverage. |
| F2 | Stale case IDs made two negative tests stop too early | yes | completeness | fixed | 98faee7ee150fdb1792c23c41f78cfb5007d2f4b | With the no-op comparison removed, the old test exited 0 and the re-keyed test exited 1. Recompute all dependent digests and observation keys for wrong source and no-op. |
| F3 | A lone adapter or subject looked like a frozen C2 trial | yes | blocking | fixed | 98faee7ee150fdb1792c23c41f78cfb5007d2f4b | Both source-only cases in test_variation_report reproduced. Include both names in partial execution detection. |
| F4 | A budget stop lost the best replay | yes | blocking | fixed | 98faee7ee150fdb1792c23c41f78cfb5007d2f4b | LIMIT 20 recorded fourteen observations but dropped the mismatch replay. Retain the best input with an incomplete marker, exclude it from completed counts and sample final elapsed time once. |
| F5 | A candidate crash stopped the search | yes | blocking | fixed | 98faee7ee150fdb1792c23c41f78cfb5007d2f4b | test_variation_crashing_candidate raised on the empty history. Skip unusable candidates while still requiring original reproduction. |
| F6 | The installed probe missed comparison mutations | yes | completeness | fixed | 98faee7ee150fdb1792c23c41f78cfb5007d2f4b | Both providers missed three mutations each. They already detected a hidden variation. Exercise a mismatch, inconsistent expectation and changed reduced input separately. |
| F7 | Fitted identifiers, missing evidence and inconsistent parsing changed decisions | yes | blocking | fixed | 98faee7ee150fdb1792c23c41f78cfb5007d2f4b | Five test_variation_generalization cases reproduced. Select a distinct desk relative to the source, renumber consistently, retain a known blocker and independently interpret canonical identifiers and grants. |

Gemini 4 Neon High reviewed 39d72779. One reviewer is one reviewer. The first review confirmed the ordinary controls, original failure checks and frozen evidence links by reading. The packet ended before some supporting definitions and generated files. No reviewer ran tests. Ten focused and six installed mutation cases reproduced the failures before repair. The no-op guard experiment used a disposable clone.

The review budget is two rounds. Stop after the second round or earlier if more than half the findings attack the preceding repair, or if the same reviewer count stays flat or rises twice while severity falls. The first round had seven findings and no prior repair.
