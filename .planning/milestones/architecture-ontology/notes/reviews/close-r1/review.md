**Verdict: CHANGES_REQUESTED**

This is a static review of the pasted packet only. I ran nothing, did not recompute the SHA-256 digests, and could not see the referenced files that were not supplied (`001-plan.md`, the notes and findings ledgers, the custodian attestation). The original close predicates are therefore known only through A1's summary.

The proposed local close wording is not yet allowed. A1–A4 authorise local closure of Phases 4–6 with named residuals; they do not authorise the merge or a milestone close, and they do not waive the mutation key. I read "A1–A4" as the four amendments, not the Gate A criteria A1–A5 in `003-phase-1.md`.

## Blockers

1. **Merge hold and milestone close are not released by any supplied ruling.**
   - `plan-amendments.md` A4: "kept merging on hold" and "Live publication, deployment identity, served-content comparison and milestone close remain pending."
   - `close-scope.md` reports the merge of PR #110, says "The maintainer approved use of the configured admin bypass solely for PR #110", and proposes closure "under the existing rulings".
   - The packet has no dated owner quote or amendment lifting the hold, and A4's local closure covers Phases 5 and 6 only.
   - The bypass is "solely for PR #110", so it does not cover the close-record PR.

2. **Independent review does not cover the shipped bytes of Phases 2 and 3.** A1 keeps "independent review" as a close predicate, and no ruling relaxes it for these phases.
   - `004-phase-2.md`: "External review covers the pre-fix packet; the repaired bytes were validated locally."
   - `005-phase-3.md`: "The initial reviewer inspected the ranking implementation before its repairs and the fallback ruling." The delivered exact lookup has no independent review at all.
   - `close-scope.md`: PR #110 merged after GitHub "rejected its author/code-owner self-review path", so the merge adds no review either.
   - `close-scope.md` does not list any of this as a gap.

3. **The mutation-key waiver sits outside A1–A4 and its effect is understated.**
   - A1: "Freeze the independent mutation key before implementation."
   - `004-phase-2.md`: the owner said "bypass all that crap", and "Mutation expectations were implementation-authored."
   - The direction is undated and appears only in the phase record, so `close-scope.md`'s "under the existing rulings" does not hold for it.
   - The Phase 2 claim on add, rename, move, delete and unchanged replay is self-graded, yet A1 has Phase 3 consume "the verified Gate B snapshot".

4. **Several Gate B obligations in A1 have no evidence and no ruling.** `004-phase-2.md` reports none of these, and `close-scope.md` lists none as gaps:
   - "Loss of the fact exporter, required evidence or independent reviewer must leave refresh incomplete."
   - "Record author and reviewer effort."
   - "reviewer identity" bound to each accepted mapping.
   - The census obtained "independently of the fact export".
   - "Reject dangling endpoints and retain unknowns."
   - The guide and rehearsals covering the route "including unavailability"; the gate output in `008-phase-6.md` shows only signature, resume and cancel.

5. **Full CI has never run, and its trigger is circular.**
   - `close-scope.md`: the 35 tests and the PR gate "are focused coverage", and the full matrix "runs when a numbered close record reaches main".
   - `005-phase-3.md`: "27 focused tests passed and 307 were deselected." No full-suite run on any platform appears in the packet.
   - The code is already on main, and the close record would land before the CI meant to validate it.

6. **The publication evidence does not support "byte for byte".**
   - `live-pages.json` holds served digests only: no repo-side digests, comparison result, Pages run or deployment ID, timestamp or verifier.
   - `008-phase-6.md` requires the close to "retain the deployed commit and Pages identity"; the IDs appear only as narrative in `close-scope.md`.
   - `ontology.html` carries `"incoming_link_verified": false`. That fits "all four incoming guide links" only if it means not applicable, and it should be encoded that way.

## Corrections

- **Disjoint families:** A1 says to preserve "disjoint families", but `003-phase-1.md` states "The original and reserve share one scored family and endpoint" (one of four). No ruling covers this.
- **Unanswered open question:** `003-phase-1.md` asks the Gate C report to "account for repeated ownership prompts"; `005-phase-3.md` does not.
- **Residual lists do not match the rulings:**
  - `close-scope.md` lists "reserve replay", which A3 does not name.
  - It says "admission hardening" where A4 says "open review hardening".
  - It omits A2's four open residuals and the Phase 1 custody limits.
  - `007-phase-5.md` lists "planning-publication interruption", which appears in neither A4 nor `close-scope.md`.
- **"Independently" in Phase 4:** `006-phase-4.md` says the checks "independently refused" the changes, while A3 keeps "independently issued fixture rulings" as a residual. State who authored the expected outcomes.
- **Guide review independence:** `008-phase-6.md` says "Fable 5.2 supplied the first draft and reviewed the unpublished documentation." A4 accepts "local review dispositions", but the close must not call this independent review.
- **Stale records on main:** `008-phase-6.md` still says the guide URL "returned HTTP 404" and publication is "pending"; `007-phase-5.md` says post-deployment verification "remains open". `003-phase-1.md` cites `002-amendment.md`, which is not the supplied file name.
- **Timing and readiness:** the "Five warm checks" in `007-phase-5.md` are not valid elapsed evidence, and the same record says "rollout readiness remain unproven".

## Classification

| Class | Items |
|---|---|
| Owner-accepted residuals | **A1:** GND route replaced. **A2:** ranking miss, related retrieval, unsupported abstention, paired decision usefulness. **A3:** six workflow rehearsals, independent fixture rulings, manual effort. **A4:** cold census, elapsed and human effort, delivery and workflow matrix, incremental repair, open review hardening. **`003-phase-1.md`:** recovery "on this Mac and account" ("accepted", 2026-12-08), and the second-round review findings closed by "owner acceptance". |
| Owner-directed but not recorded as an amendment | Mutation-key omission (`004-phase-2.md`); merge and admin bypass (`close-scope.md`). |
| Untested or unverified claims | Successor and other-device recovery. Case-level labels ("Checkability of individual cases is limited to the custodian"). Mutation expectations. Repaired bytes in Phases 2, 4 and 5. The Phase 3 fallback. "No sealed data or case-level results reached the implementation." Exporter unavailability. The byte-for-byte comparison. |
| Still pending | Owner ruling lifting the hold and authorising milestone close. Close-record PR with its own review path. Full Linux 3.11, Linux 3.14 and macOS 3.14 CI. Retained deployment identity. Phase 2 effort record. |

## To reach READY

1. Add an amendment (A5) with dated owner quotes for the merge, the bypass, the mutation-key omission and milestone-level local close.
2. Get a re-review or an explicit owner ruling for the Phase 2 repairs and the Phase 3 fallback.
3. Supply evidence or a ruling for each Gate B item in blocker 4.
4. Extend `live-pages.json` with repo digests, comparison result, run and deployment IDs, timestamp and verifier.
5. Word the close record as a pre-merge candidate that is not closed until the full matrix is green, or run the matrix on the close PR branch first.
6. Align the residual list with A2–A4 and the phase records.