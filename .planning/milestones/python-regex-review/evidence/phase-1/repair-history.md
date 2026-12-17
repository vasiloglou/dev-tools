# Phase 1 review and repairs

The [approved spec](../../notes/phase-1-spec.md) and six owner decisions remain in effect. The owner requested auto=true and authorized Gemini via agy with no tools, fallback or added credits. Live review used the locally generated reviewer plugin. The project and its two shipped copies of the checker remain on the working 0.2.46 build.

| Review | Reproduced finding | Repair |
| --- | --- | --- |
| [Round 1](../../notes/reviews/phase-1-r1/FINDINGS.md) | Exception and loop paths, dotted imports, historical roots, unselected legacy comparison and a runner temp alias | 82f8b712 |
| [Round 2](../../notes/reviews/phase-1-r2/FINDINGS.md) | Cleanup on transfers and sequential exception groups | bc6da7f3 |
| [Round 3](../../notes/reviews/phase-1-r3/FINDINGS.md) | Suppression, suite stops and enclosing handlers | 90efca0c |
| [Round 4](../../notes/reviews/phase-1-r4/FINDINGS.md) | Assignment expressions in comprehensions | 0606fa31 |
| [Round 5](../../notes/reviews/phase-1-r5/FINDINGS.md) | Target expressions, skipped comparisons, augmented assignment and dictionary order | 29da2c25 |

Each review followed an action-free two-message exchange. The owner extended the original review and repair recheck by one round and then by at most two more. Each response requested changes. The fifth reviewed d20c4c0b, confirming the preceding repair. The measured repair sessions completed with 55, 49, 36, 38 and 50 observations. The private session details remain outside Git.

The final regression selection on beast-3 first demonstrated 24 failures. The repair also addressed related expression ordering in boolean operands, annotations, defaults, assertion messages and flags. The regex-focused command across the selected consumers exited 0 with 193 cases and no skips. Earlier checks in [focused.md](focused.md) describe their original revision. Superseded or interrupted shipping runs do not count toward the current revision.

The fifth ledger records the repairs. The changed files need an independent review on the new head. The phase 1 review allowance is exhausted. Keep phase 1 active pending that gate. No attestation, numbered completion record, dependent phase start or close is claimed.

## Tested revision

The [17 selected commands](repair-checks.json) exited 0 on beast-3 for the repairs through 3c9a3701, including 477 checker tests, 339 shipping tests and 57 parity pairs with zero skips. The [planning reach investigation](repair-reach.json) used the original planning state in its own checkout. The native state also exited 0. The staged tree preceded the code commit. The range included the fifth ledger. The broader suite is reserved for close.

An earlier concurrent copy truncated a reader during a test. The isolated rerun on the complete preceding tree exited 0 with 159 cases. The final 193-case selection ran with the reader unchanged throughout. These checks do not supply the pending independent verdict.

## Round 6

The owner authorized one additional read-only agy review. [Gemini](../../notes/reviews/phase-1-r6/review.md) confirmed all four round 5 repairs at b428c7c5 and requested changes. The [findings ledger](../../notes/reviews/phase-1-r6/FINDINGS.md) records the CPython 3.11.18 probes on beast-3.

Before de989ea3 the checker missed an imported compile call after a parenthesized annotation without a value. The regression failed before the repair. The first driver session was interrupted before a completed usage observation. The resumed session completed with 22 observations. The 45-case selection, staged check and both reach checks exited 0 on beast-3. The new bytes still need independent review before phase 2.
