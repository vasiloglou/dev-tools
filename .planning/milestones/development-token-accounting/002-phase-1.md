---
milestone: development-token-accounting
station: phase-1
skill: process-phase
scope: phase-1
date: 2026-12-06
gates:
  - command: 'python3.12 .planning/milestones/development-token-accounting/notes/phase-1-corpus/verify.py'
    exit: 0
  - command: 'python3.12 .planning/milestones/development-token-accounting/notes/phase-1-corpus/verify.py --mutate usage'
    exit: 1
  - command: 'python3.12 .planning/milestones/development-token-accounting/notes/phase-1-corpus/verify.py --mutate scope'
    exit: 1
  - command: 'python3.12 .planning/milestones/development-token-accounting/notes/phase-1-corpus/verify.py --mutate codex'
    exit: 1
  - command: 'python3.12 .planning/milestones/development-token-accounting/notes/phase-1-corpus/verify.py --mutate pricing'
    exit: 1
  - command: 'python3.12 .planning/milestones/development-token-accounting/notes/phase-1-corpus/verify.py --mutate issue'
    exit: 1
  - command: 'python3.12 .planning/milestones/development-token-accounting/notes/phase-1-corpus/review_controls.py'
    exit: 0
  - command: 'python3.12 .planning/milestones/development-token-accounting/notes/phase-1-corpus/followup_controls.py'
    exit: 0
  - command: 'python3.12 .planning/milestones/development-token-accounting/notes/phase-1-pilot.py check --snapshot "$private/phase-1-holdout-v3.json"'
    exit: 0
  - command: 'python3.12 plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict'
    exit: 0
  - command: 'python3.12 skills/commit-checks/scripts/check.py --staged'
    exit: 0
  - command: 'installed reach_gate.py phase --target origin/main --state .planning/milestones/development-token-accounting/notes/phase-1-reach-start.json'
    exit: 0
evidence:
  - path: .planning/milestones/development-token-accounting/notes/phase-1-gate.md
    sha256: ef171fd304b28de45d2ec8f19186f326ba055949c75769322e8462f6a79c0f05
  - path: .planning/milestones/development-token-accounting/notes/phase-1-spec.md
    sha256: 5f083aea231da1d4474667982dc26a029cecc93bad82fe5b420f30d35de1f11c
  - path: .planning/milestones/development-token-accounting/notes/source-contract.md
    sha256: 6c4c7a558cf3c32194625412d2e79bfc9a106e0d11538feb7e3d77c204b920b2
  - path: .planning/milestones/development-token-accounting/notes/phase-1-pilot.json
    sha256: 9f9d677c689766f3caeb95218c7fe993e0ee90a9a2e95bcc2ccfc4a8717acd7e
  - path: .planning/milestones/development-token-accounting/notes/phase-1-pilot.py
    sha256: 9da9e52e0fb6fae91dcf69f8d26f9a9042a2454b5212a241dd54b4f8dde79592
  - path: .planning/milestones/development-token-accounting/notes/phase-1-corpus/verify.py
    sha256: 00961eaa860c5e9da73a68e12f40e8f5d4c28836960be11f1dddb543ca234b95
  - path: .planning/milestones/development-token-accounting/notes/phase-1-corpus/expected.json
    sha256: 1386e633d560ad242241a8ea5ff51fd58aa2dab34027524e1b1c145ce259f4ee
  - path: .planning/milestones/development-token-accounting/notes/phase-1-corpus/review_controls.py
    sha256: d4cd1a9580a9217930126037736ff95961154f58f60f58488d3e92944bba24f0
  - path: .planning/milestones/development-token-accounting/notes/phase-1-corpus/followup_controls.py
    sha256: acaeda2c2bf352fde50dac366c02b29ebf0a17bf9c761bbdfead0859708ec2d0
  - path: .planning/milestones/development-token-accounting/notes/reviews/phase-1-r1/review.md
    sha256: be73049bee6a91fa263f978aae8aedd2c59e77da3e807ca9fcfdc34e9e1e4ee7
  - path: .planning/milestones/development-token-accounting/notes/reviews/phase-1-r2/review.md
    sha256: 6eaeca662dc51387a6b051038f02bf3e6b82fb37e60287f157c49f63a78dcbc7
---

# Claim

C1 established executable synthetic token-evidence contracts and a measured two-harness holdout under the delegated Phase 1 ruling.

## Gate output (verbatim)

    8 fixture cases match the independently keyed results
    claude-buckets: mismatch (a)
    claude-buckets: mismatch (a)
    codex-buckets: mismatch (missing row or issue)
    claude-priced: mismatch (a)
    claude-interrupted: mismatch (missing row or issue)
    phase conflict in both orders: verified
    quarantine and fork coverage: verified
    partial terminal evidence: verified
    empty terminal evidence: verified
    declared model unpriced: verified
    Scope alias: old match rejected, repaired match accepted
    Pilot report meets the allowlist and rejects injected content

The synthetic executable was absent at the original corpus commit and exited 2. Each review control suite also exited 1 on its pre-repair packet. The corrected fixtures, both control suites and byte-identical pilot replay exited 0. The staged and component-index gates exited 0 with no new findings, and the enabled reachability gate exited 0 with no obligations. The pilot replay key and private snapshot bytes live outside Git under the owner's selected private root. The tracked aggregate carries their digest.

## Independent review

One reviewer is one reviewer. Claude Code Opus returned CHANGES_REQUESTED on both rounds. The first [review](notes/reviews/phase-1-r1/review.md) and [ledger](notes/reviews/phase-1-r1/FINDINGS.md) cover the first packet. The second [review](notes/reviews/phase-1-r2/review.md) verified all 25 packet digests and ran the synthetic checks. Its [ledger](notes/reviews/phase-1-r2/FINDINGS.md) lists the five further defects and their dispositions. The final repairs were reproduced with independent controls against the exact round 2 runner. Those changed bytes carry no independent review opinion. The authorized two-round budget is exhausted. Both packets compare byte-identically with their selected staged milestone diff at export, excluding the earlier verbatim patch from the follow-up packet.

| Round | Seat | Findings | Self-inflicted findings | Blocking | Verdict |
|---|---|---:|---:|---:|---|
| 1 | Claude Code Opus | 10 | n/a | 6 | CHANGES_REQUESTED |
| 2 | Claude Code Opus | 5 | 2 of 5 | 2 | CHANGES_REQUESTED |

## Boundary

The fixture runner checks synthetic evidence. The holdout covers one UTC day and one machine and measured writer schema availability for 15 Codex and 16 Claude Code sessions. It does not establish project lifetime totals, final request-output accuracy, a review-to-usage join or automatic phase attribution. The first-party usage writer and fixed pilot supply scope for Phase 2. The live interactive and automated paths still need Phase 3 evidence. The configured full matrix remains on the close cadence.

## Open questions

- Phase 2 owns native response and snapshot reconciliation, Claude output terminality, historical folder mapping beyond the pinned default roots, and the review-to-trace inventory.
- Phase 3 owns the retained or authorized live evidence for interactive phase crossing and reviewer launches, including interruption and resume.

## Refactoring review

None needed in the product. Phase 1 added disposable evidence scripts under the milestone. The product changes belong to Phase 2 onward. The review controls are called from standalone entry points and no shipped caller was changed.
