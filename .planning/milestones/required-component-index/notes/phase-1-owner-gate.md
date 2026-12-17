# Phase 1 owner gate for #177

**Awaiting owner review.** The [fixture stories](phase-1-corpus/README.md) are the proposed approval instrument. Read the [answer key](phase-1-corpus/answers/README.md) separately. The [spec](phase-1-spec.md#7-decisions-for-the-owner) records the design and choices. This note records no ruling.

## Decisions

| Ruling requested | Observable consequence |
|---|---|
| D1 · Admission and command results | One check per attempt. Even roadmap entry without policy holds tracked edits. Resolve conflicts with exit 1, refuse unsafe input with 2 and hold actionable work with 3. B, F, J and L. |
| D2 · Catalog proof | Every Update submits a complete probe set. Retain unchanged queries. A failed submission cannot overwrite valid proof. C, E and I. |
| D3 · Exclusion authority | Pin committed scope and rulings independently in owner-controlled Git configuration. Each clone needs provisioning when exclusions are used. A changed excluded inventory needs renewed approval. D, H and K. |
| D4 · Verification and estimate | Approve the corpus and focused selection for O1, O2, O3 and O6. Start with A and retain the ownership and delivery controls in B, G and H. Four live walkthroughs need separate execution authority. The added-line estimate in §10 includes the expanded interfaces and tests. |
| D6 · Project adoption | Verify dev-tools itself with the rebuilt plugin and demonstrate a recorded lookup and replay before phase 2. M. No project exclusion is approved by this design choice. |

D5 records the owner's choice of one independent spec review. Gemini 4 Neon high through Antigravity [requested changes](reviews/phase-1-spec-r1/review.md). The original [ledger](reviews/phase-1-spec-r1/FINDINGS.md) is preserved at `025ba52e20743e749dabb7c8862672cf290e0bcd`. Six findings have design repairs. F5 remains rejected. No further round has been selected. Only the original bytes carry that opinion.

## Evidence boundary

| Spec | Revision | SHA-256 | Words | Counted gates |
|---|---|---|---:|---:|
| Initial and previous | `a534091473697597d2c6c72fe7729e70e180ac02` | `8107c48bcfdd6019837bd0402d83c8f6a113c1f132e3ec5678f6f24cc4c30581` | 4817 | 26 |
| Proposed amendment | `10f882a34348c2ed418b7bc18003e73166efc756` | `dde2f6f9dc113c624e7acdfb263dfac04775c276ceeee43e966f031099db2cc5` | 5860 | 30 |

The corpus Git tree is `719274e037c5c0d2c170c03030eeefcf3fc0c3aa`. The released planning reader exited 0 with no growth or transfer warnings. Both versions retain the same four obligations. The extra rows specify refusal codes and project adoption. The counts measure the documents.

Checks covered all 13 story and answer pairs, local links, the original measured premise, plan ruling references, command selection, JSON shapes and byte digests. Recomputing the exclusion with the wrong path basis or without the final LF changed the digest. The owner pin, ruling digest, assigned-source digest and both verification examples agree. These are synthetic fixture values.

On beast-3, Python 3.11.18 and the existing generated dvtm were used in disposable projects. The first project copy omitted the referenced tests and catalog generation refused it. With the referenced test files included, generation and strict checks exited 0. The project query in §8 returned components.index first among components at 49/49 and recorded a receipt. The A sequence from [the baseline](phase-1-corpus/answers/baseline.md) reproduced all six file hashes and the three tracked changes after committing the starter. Adding the fare fixture gave strict exit 0 at 3/3. The two queries found host.greeting and host.fare respectively. The negative control returned no component. Only the disposable fixture received a local test approval.

The new commands, refusal behavior and live walkthroughs still require implementation and testing. The [plan ruling](../002-plan.md) stands. Native setup under dvtm 0.2.45 remains subject to [#178](https://github.com/vasiloglou/dev-tools/issues/178) on the older plan review. Require successful native setup before recording spec approval. Implementation also requires the phase capture checks.
