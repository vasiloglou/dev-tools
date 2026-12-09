---
milestone: architecture-ontology
station: merged-code-review
skill: dvtm:process-milestone
scope: merged-code-review
date: 2026-12-09
gates:
  - command: 'Claude Code Fable 5.2 static review of merged public Phase 2 and 3 at 11abff4'
    exit: 0
  - command: 'pytest -p no:cacheprovider tests/test_tools.py::test_ontology_search_receipt_and_stale_evidence tests/test_ontology_admission.py tests/test_ontology_snapshot.py tests/test_own_index.py tests/test_python_safety_workflow.py tests/test_reach_gate.py -q'
    exit: 0
  - command: 'python devtools/build_plugins.py --check'
    exit: 0
  - command: 'python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict'
    exit: 0
  - command: 'reach_gate.py pr --target origin/main --head 8aa746e --summary'
    exit: 0
evidence:
  - path: .planning/milestones/architecture-ontology/notes/close-evidence-reconciliation.md
    sha256: aeea20c2e5a3352601099620b95d7074835ff8b3263feb181910eff1ef576145
  - path: .planning/milestones/architecture-ontology/notes/reviews/merged-phase-2-3-r1/BRIEF.md
    sha256: 10ec7e644da6c68352bdf3856f0f0143d25363fd3bd34b00cabbed760f3dbceb
  - path: .planning/milestones/architecture-ontology/notes/reviews/merged-phase-2-3-r1/FINDINGS.md
    sha256: a6f744b8dc44acfd9f4280a91e158a50e6bfc8a015954fb4dacd82ebea875e28
  - path: .planning/milestones/architecture-ontology/notes/reviews/merged-phase-2-3-r1/brief.json
    sha256: 125f6806ec074574e7e5acb92f4078b5db85fe483cd594e61edba7a522d85dae
  - path: .planning/milestones/architecture-ontology/notes/reviews/merged-phase-2-3-r1/receipt-replay.json
    sha256: a8a2496d6b60359d95375bbf1719f9c104e5b4ac26c8f76650d2371d07bde79b
  - path: .planning/milestones/architecture-ontology/notes/reviews/merged-phase-2-3-r1/review.md
    sha256: 2e12c458419b02cfa7a08785e9888caf6b80f1eb2f4663820b87c04fd9f6d561
  - path: .planning/milestones/architecture-ontology/notes/reviews/merged-phase-2-3-r1/run.json
    sha256: b0e0193f1e365ed675c8d5cc9ab8276ae7ec7b38e4ecc3eb33da98bdcebd65b1
  - path: .planning/milestones/architecture-ontology/notes/reviews/merged-phase-2-3-r1/withdrawal-replay.json
    sha256: 05d34809bc1868fa8036314269ec9da3c039e0623f51d8b12c42560256e911b8
  - path: skills/components/scripts/components_index.py
    sha256: 2a7f6fddfa952c4602b747e6fd37e226e1cb2d108c3a47e37726d6c358b75a8b
  - path: skills/components/scripts/ontology_snapshot.py
    sha256: 52319ff1370dfeb48fc61ed3f3619aa91aefc564b1710e550d130dee99fad176
  - path: tests/test_ontology_snapshot.py
    sha256: 90626925604d9b8b54160e94d05a1e64f91150d10c64b1154a0311e6995edd86
  - path: tests/test_tools.py
    sha256: b8ee5227809ce2c765c8adde26b91ea61f7d040b36308f0879944a8b66439f50
  - path: devtools/PLUGIN_VERSION
    sha256: bbb48cd8bafe9ee2ab6041421c00d658c5a727a655f62962e2e763e631adef16
  - path: .devtools/reach-evidence.json
    sha256: 528c46d0a31064d6b7649356f099de33688932d769cfe090e9022e4d1f2f376e
---

# Claim

The requested independent review of the merged public Phase 2 repairs and Phase 3 fallback returned CHANGES_REQUESTED. The local fixes address both blocking findings.

## Gate output

    36 passed in 73.77s (0:01:13)
    enforced cumulative: 9 obligations, 0 missing

The scope is public code and tests at 11abff4. Fable identified that enhanced receipts refused unrelated Python edits yet could retain changed cited Rust evidence. It also found that the producer could publish a snapshot whose optional structural evidence prevented lookup. A separate reproduction confirmed that a missing withdrawn input became stale. The repair is in 44c9f9b and its cumulative replay evidence is in 8aa746e.

Receipts verify their cited mappings, their source digests, the snapshot bytes and the catalogue in the selected view. Exact lookup accepts builder output that omits optional edges. The builder refuses to publish retired owners as current. Withdrawn rows remain withdrawn when the next input omits them. The regression suite exercises both blocking findings as well as the withdrawal.

## Boundary

The responder had no tools and conducted a static review. Local regression results apply to the repaired code. The independent verdict applies to the earlier merged code. The new commits remain local and the published site still reflects PR #110.

## Open questions

- The repair and its evidence need a release decision before they can reach main. The numbered milestone close and full CI remain pending.
- The findings ledger retains historical review provenance and the remaining optional or incomplete checks.
