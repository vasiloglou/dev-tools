# Phase 5 implementation evidence

The owner accepted the Phase 4 residuals under A3. Local commit b3764f7 closed Phase 4. The owner authorized separate Fable packets for these phases and kept publication and merging on hold.

## Implementation and independent review

The focused fixtures cover actual signed review verification, pending and repair, cancellation, idempotent and concurrent retry, Python and Rust under plugin and synced delivery, refusal of an omitted tracked source, and a signed empty census. The Phase 5 independent review requested changes. Local repairs and remaining findings are in the [findings ledger](reviews/phase-5-r1/FINDINGS.md). Both the exact approved packet and the verbatim independent review are retained.

## Populated public rehearsal

The original fixture started from pinned public revision `314499028d906e3ef41633959ef3b7af95fc7f5d` with an existing component index and no ontology mappings or receipt. The first request returned pending. Fable accepted all 17 public mappings based on exact excerpts from that revision. The fixture operator used a disposable synthetic signing authority to encode those dispositions. The repaired request then exited 0 with the same ID and one start record. It covered 17 components, 23 tracked regular source files and one explicitly excluded symlink alias. The independent census had 1,311 starting paths and the signed fixture had 1,347 accounted paths.

The original run measured 2.024 seconds for resume and 0.164–0.191 seconds across five warm checks. Its recorded start value was a duration rather than a monotonic timestamp, so the derived full elapsed interval is invalid. The original measurement is retained as emitted. Active human person-minutes were not measured. The pinned source predates the admission and snapshot implementation, and the review's mappings cover the pinned source only.

With the repaired implementation, a replay of the already signed fixture issued a new runtime-bound receipt for the same snapshot digest. Reverification took 7.333 seconds. The five current checks took 0.590, 0.563, 0.516, 0.538 and 0.520 seconds. The replay measures runtime revalidation with signed inputs in place. [Original output](reviews/phase-5-r1/populated-result.json) · [Post-review replay](reviews/phase-5-r1/post-review-result.json)

## Gate E remains open

The qualifying 24-module cold bootstrap still needs valid end-to-end timing and measured human effort. The full plugin and synced entry matrix, upgraded-adopter bootstrap, incremental mixed-source repair, and an actual interruption after planning publication need evidence. Fable's earlier CHANGES_REQUESTED verdict remains on record. The refreshed implementation and review records are local. The Phase 6 guide and its independent adopter evidence are available for review while Phase 5 closure remains pending.

## Final local checks

The focused run across admission, snapshot, component index, Python safety workflow and reachability gate reported 35 tests passed. Generated plugin verification, strict component change verification and `git diff --check` exited 0. A separate fresh repository check verified that status exited 0 and cancel exited 3 on an absent request, with no ontology state directory written.
