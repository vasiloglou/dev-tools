# Plan review by agy

The authorized retry reviewed `613b3eb26f99b96172878710ffd534dfe41bcd8d` with Gemini 4 Neon High. [The reviewer](review.md) requested changes. This was the second and last launch. The [earlier malformed response](../rejected-agy-attempt-1/review.md) and its [ledger](../rejected-agy-attempt-1/FINDINGS.md) remain available separately.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | Review capture lacks a route to the delegated journal | yes | blocking | fixed | fa2e1e88 | Line 80 assigns the watcher only to agy. The current capture_review opens the supplied journal and requires an armed checkout at usage_capture.py lines 401–408. Test each reviewer without a driver and with both paths configured. | agy | add | O5 | — | Review capture needs an authorized writer. | none |
| F2 | No baseline reader test in close selection | yes | blocking | fixed | fa2e1e88 | Lines 11 and 120–123 lack a baseline execution. Version checks in usage_accounting.py lines 386 and 643 need actual new files as input. Require old check, import and report refusals. | agy | add | O6 | — | Current reader tests cannot prove old reader behavior. | none |
| F3 | Crash status ambiguous | yes | blocking | fixed | fa2e1e88 | A registration with no terminal event is pending on line 43 and a missing result on line 82. Exercise a restart before and after a matching terminal event. | agy | simplify | O4 | — | A crash must yield a reproducible status. | none |
| F4 | Missing journal isolation and counter assertions | yes | blocking | fixed | fa2e1e88 | Line 121 compares only controller state. Lines 98–102 omit the alias, full overlap, cross-phase, measured-zero, reasoning and complete-inventory controls. Test each boundary. | agy | add | O3 | — | The current acceptance cases could miss driver mutations or inflated totals. | none |

## Review measurements

The reviewed draft has 2,851 words and seven obligations. SHA-256 `0cbd97c206c95ee4236643454c22db4b69a88780bdc2e731888dd4dc7a92ef5d`. The [first ledger](../rejected-agy-attempt-1/FINDINGS.md) records the initial and previous plan revisions and hashes. Both phase sections match the 274 and 228 words and hashes at `7d5719db`. For each phase section, the previous distinct bytes are the initial version at `dca1eb0a`. No spec exists. No transfers or growth warnings. The rejected attempt supplies no valid prior round IDs.

## Repairs awaiting the owner

At `fa2e1e88baa9ef9c403c668491020caa212a63b9`, §4 gives every reviewer a single delegated writer (F1) and keeps a crashed registration pending until matched terminal evidence arrives (F3). The close selection and §9 require a baseline reader test and export comparison (F2). Sections 6 and 9 require byte comparisons, alias and origin refusals, and concrete counter and completeness cases (F4). These are changes to the acceptance criteria. Their product tests belong to the two phases.

The plan now has 2,919 words and SHA-256 `73a7325a9e62c57d826d5cb31c20f82c8a076afd7bbdd2a6be0926740e544d50`. The initial plan is at `dca1eb0a` and the previous plan is the reviewed draft above. Phase 1 remains at 274 words with the same digest as the first repair. Phase 2 has 245 words (`4a313c21509d1d7d43c6329d645c8093eccd5c8a03d7f316f51cb937eaaa190e`), up from 228 in the reviewed draft and 217 initially. The seven obligations, producers and first consumers are unchanged. Neither phase has a spec. The planning reader reported no growth or transfer warning.

The review covers the earlier bytes. The owner can accept these four repairs with a plan ruling accounting for the reviewed and amended digests, or request an amendment. No ruling is recorded here.
