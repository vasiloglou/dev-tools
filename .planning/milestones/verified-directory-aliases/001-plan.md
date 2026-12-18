---
milestone: verified-directory-aliases
station: plan
skill: dvtm:start-milestone
scope: plan
date: 2026-12-17
gate:
  command: "ruling: delegated (auto=true) approved .planning/milestones/verified-directory-aliases/notes/verified-directory-aliases-plan.md sha256 ec78749f48d5e8401b91dd842b887988a24c2b2548857baba2c20f754625fb1c"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/verified-directory-aliases/notes/verified-directory-aliases-plan.md
    sha256: ec78749f48d5e8401b91dd842b887988a24c2b2548857baba2c20f754625fb1c
  - path: .planning/milestones/verified-directory-aliases/notes/auto-intake.md
    sha256: 824c7b981bee9e06a26df7b6cdacf328ca060dbb5d417edfd8215cb2941d92e0
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/plan-r1/BRIEF.md
    sha256: 0132023e4f9a758a42195d741476a47acdd865695980c7b903abbce2d1deb3e5
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/plan-r1/brief.json
    sha256: 18f700d49d5fcc410cc3d4212058b39a64df1510714d54ca2e7a097b176bd746
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/plan-r1/run.json
    sha256: 23dfc9474b5594eb9f78db24027b19e5be2f42e895e4e3c468e28cfb5ef8b576
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/plan-r1/review.md
    sha256: 09ae2c0556e5a7538f972b867db23c32191a12c405149b8b46a2081bac0db234
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/plan-r1/FINDINGS.md
    sha256: cc1c61a7461301c4105c08c413815f30d9a06959458e30086d393fda78600812
  - path: .planning/milestones/verified-directory-aliases/notes/review-attempts/claude-usage-limit/BRIEF.md
    sha256: 4f8d9b98f8289aa1a6da62ad497f1cd29d2d5a5fd86a95d2220025e1ecfcc5a0
  - path: .planning/milestones/verified-directory-aliases/notes/review-attempts/claude-usage-limit/brief.json
    sha256: 029d2c8ab7da0af9aaed2422208423106b3e69c13debb8aa268de3e74a7eee88
  - path: .planning/milestones/verified-directory-aliases/notes/review-attempts/claude-usage-limit/run.json
    sha256: 70a9344a12cd8e51e29fa253e6c60da7e8ac57f54d988c90ba0766d9d965ca4d
  - path: .planning/milestones/verified-directory-aliases/notes/review-attempts/claude-usage-limit/review.md
    sha256: 6b713761854558fa690a9edaf646517c7a4008fb2ff77729ea1db4e4ff9994f7
  - path: .planning/milestones/verified-directory-aliases/notes/review-attempts/claude-usage-limit/FINDINGS.md
    sha256: 88eb1d84e2092efa0787e8130209d7e970c8e42d32f6d4b169d8261280a53773
---

# Claim

The delegated plan gate approves [one phase](notes/verified-directory-aliases-plan.md) for
[#193](https://github.com/vasiloglou/dev-tools/issues/193) after the four
plan findings were resolved at `f2d84319`.

## Gate output (verbatim)

> 2026-12-17 · Delegated approval under the owner's instruction “start an evidence-lane milestone for 193 auto=true”.
> Approve the amended plan at SHA-256 `ec78749f48d5e8401b91dd842b887988a24c2b2548857baba2c20f754625fb1c` for one phase. Use the index to verify a live directory alias and keep the real source census intact. Demonstrate the greeting search within the first implementation hour. Retain the three-hour estimate for the remaining obligations, focused checks on beast-3 and the separate authority required for execution.

## Independent review

The [Claude attempt](notes/review-attempts/claude-usage-limit/run.json)
exited 1 with no opinion. The owner authorized one replacement. The released
dvtm 0.2.81 helper ran Gemini 4 Neon High through Antigravity CLI on the plan
at `3dc412b9`. It exited 0 with [CHANGES_REQUESTED](notes/reviews/plan-r1/review.md).
Only the original digest below received that review.

[Classification](notes/reviews/plan-r1/FINDINGS.md) at `3609b1f1` reproduced
three blocking findings and one hardening finding. F1 distinguished a
planning directory entry from authority to follow it and required a separate
pinned replay. F2 identified a real metadata-only target in GND. F3 exposed
a circular requirement for prior commitment before proof. F4 identified
missing controls. The dispositions at `aa7578c3` close all four against
the amendment. No review or finding is attributed to the amended bytes.

dvt-plan-delta {"reviewed":"5b4557e8f6315c665a3cefcf23472d7bf86a5899d18c1caf1c5927e6084da7ca","ruled":"ec78749f48d5e8401b91dd842b887988a24c2b2548857baba2c20f754625fb1c","reason":"F1 separates planning access from alias classification and adds a pinned replay. F2 defines eligible tracked content. F3 selects the index for live agreement and isolates staged and historical views. F4 binds the omitted controls to O1 through O3."}

## Design choice and verification

Use the link object in the selected Git view. An explicit allowlist would
duplicate the paths in Git, still need target validation and introduce a
setting. Requiring the same link in HEAD would prevent staging the first
proof. Preserve the existing exclusions and keep actual source under its
ordinary checks. The [intake](notes/auto-intake.md) identifies the owner
authority, component approval and incremental GND selection.

On beast-3, the released phase tool's prerequisite check exited 0 on both
drafts with digest `66578c288eb5b8a5c377036811bc4f915620d68056534bd62c384fec5c40c5e3`.
The initial and previous plan were `02048276` at the reviewed digest,
1,647 words. The amendment grew to 1,945 words to specify eligibility,
isolated views and observable outcomes. The phase section retained 197
words and O1–O5, SHA-256
`f94f2fc6af3cccacb1e1d1f8c699b65bcad77b61395cf93b927948f936f4cdb7`.
The planning reader reported no growth or transfer warnings. No spec exists.

## Boundary

This ruling establishes planning readiness. No implementation, phase
launch, new scope approval, additional review, publication or change to
GND follows from it. The pinned tree inspection supplies Git facts only.
Execution must recheck the integration baseline and the separately
approved scope, then exercise the proposed behavior on disposable copies.

## Open questions

Which aliases were admitted and which paths still blocked GND?
Did all delivery and Git views preserve source coverage and proof freshness?
