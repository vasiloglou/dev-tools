---
milestone: architecture-ontology
station: phase-6
skill: dvtm:process-phase
scope: phase-6
date: 2026-12-09
gates:
  - command: "local HTMLParser check of local paths and anchors for five site pages"
    exit: 0
  - command: "independent adopter signed zero-source start and terminal cancellation replay"
    exit: 0
evidence:
  - path: .planning/milestones/architecture-ontology/notes/phase-6-draft/BRIEF.md
    sha256: 1e91cf8a53a9984e14da47144877909dcc2770c28aff6051af2ab88ffa31bfd7
  - path: .planning/milestones/architecture-ontology/notes/phase-6-draft/editorial.md
    sha256: 7df1ea6e136fd05b3f212dc80765f5ec9e5f3b796a4bbe2cf382767dee5cb75b
  - path: .planning/milestones/architecture-ontology/notes/phase-6-draft/fable-draft.md
    sha256: 663f87114d7e74b35ca939f5c889f3f6e7ba50f093668c81a9b7c5fa5be8132f
  - path: .planning/milestones/architecture-ontology/notes/phase-6-draft/independent-adopter.md
    sha256: c91c5898e47013eee70709eb579b1fc335c43ab2aa0d0b52db0a18eebbf0465f
  - path: .planning/milestones/architecture-ontology/notes/phase-6-draft/local-checks.md
    sha256: 21f44f5b3adadc669f1fba98d853acacdcfb84b9b4b165e9a0a6c300509dd3c9
  - path: .planning/milestones/architecture-ontology/notes/phase-6-draft/run.json
    sha256: e3a96bbb32e4082cce87b7dc1805bbc33b4a784b19b69a6c5462f75e83d5f73d
  - path: .planning/milestones/architecture-ontology/notes/phase-6-spec.md
    sha256: e811a02dd7a9c7b85290ecc73613c6e5bb04dd1bdeed37915fc375a93c7b5b84
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-6-r1/BRIEF.md
    sha256: 23ff7ad91672b480e90361bf901ffb8d706fd6ad8c0a137d39fa05c6ad6dbca8
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-6-r1/FINDINGS.md
    sha256: 085bb4beb25d73c4ef711bc1951d03aebdf7075420adbbe1c9d7023cf6fb316f
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-6-r1/review.md
    sha256: 1b16040abed96deee5e705955e1468ca330b229df29649381d4d6328c6ddead2
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-6-r1/run.json
    sha256: ec89439b5d367bd9bed4133f89052ac03e23315e506db6cafa9b265b4a9f1f2d
  - path: docs/adopt.html
    sha256: 3759f5c03fea4de5bdf5331a9ccba42053c6ec4139b2b6be433a223dcb294d40
  - path: docs/components.html
    sha256: 437d006a9f63afafe32dafaeb6306c5a7ca4c220c8c8c7f6356e1617652f9fa8
  - path: docs/milestone.html
    sha256: a806f3703fb0406613bde25d24bff67837b81bd6798d64820c18f54726b33eca
  - path: docs/ontology.html
    sha256: 85276faa616cf7dc012fda0a0fd41f83513ada736e014a6a0a5c61d43e71508d
  - path: docs/phase.html
    sha256: 8f99fcfce008de71e3f1ac826cc7650d50fc809e6a52b1c2887962c780c6eeaf
---

# Claim

The edited ontology guide satisfied Gate F's local pre-merge documentation and adopter checks.


## Gate output

    Local relative paths and fragments resolved on all five pages.
    Signed zero-source start with invalid signature: exit 3.
    Signed zero-source resume with complete tracked paths: exit 0.
    Cancel pending request: exit 0. Subsequent start and resume: exit 3.

Fable 5.2 supplied the first draft and reviewed the unpublished documentation. The [findings ledger](notes/reviews/phase-6-r1/FINDINGS.md) records the guide revisions. The independent adopter replayed refusal, recovery, successful start and ordinary staged and cumulative maintenance in disposable fresh-plugin and upgraded synced repositories. The local walkthrough was rendered in Chrome. The final guide and its five local link sets were checked.

## Owner ruling

On 2026-12-09 the owner approved local closure and publication while keeping the merge on hold. Phase 5 closed locally under amendment A4.

## Boundary

The pre-merge results cover the locally rendered guide and synthetic adopter repositories. The existing GitHub Pages site serves from main. The live site root returned HTTP 200 and the unpublished guide URL returned HTTP 404 when checked. Publication, deployed byte comparison, incoming live links and milestone close remain pending.

## Open questions

- Verify the live guide after an owner-authorized merge and retain the deployed commit and Pages identity.

## Refactoring review

Used the existing site structure and stylesheet. The new guide owns the walkthrough and the four existing pages link to it.
