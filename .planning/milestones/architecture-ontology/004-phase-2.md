---
milestone: architecture-ontology
station: phase-2
skill: dvtm:process-phase
scope: phase-2
date: 2026-12-08
gates:
  - command: 'python -m pytest -p no:cacheprovider tests/test_ontology_snapshot.py tests/test_own_index.py -q'
    exit: 0
  - command: 'python plugins/dvtm/skills/components/scripts/components_index.py changed --base ad2c40e --strict'
    exit: 0
  - command: 'coders check --base ad2c40e --pending MESSAGE_FILE'
    exit: 0
slow_cadence:
  command: 'python -m pytest tests -q'
  trigger: 'milestone close'
  reason: 'Phase 2 adds the scoped snapshot adapter and leaves existing entry points unchanged'
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 7fdbd1846c674501bbeb35f941fb46fb0982df3155782cbdf35d31e9b47d0162
  - path: .devtools/components/decisions/f9f6694abd9f429eaea54f4c4c1bb568.json
    sha256: 1caf3d3f4b86a1492da354de89903ed08560bf8aceaa568d5566e328bd20668b
  - path: .devtools/components/graph.md
    sha256: efea80dbf9c05975cbfe2a5848afa7c935ae342519adbd0c4b506e9406ce0790
  - path: .devtools/components/modules/_root.md
    sha256: 34421c0998794987dbd6552f2a0edb4731c73a09faaa364299efcd4831e7daa4
  - path: .devtools/components/receipts/18e7f94d536a4da6878318d4218b4e3a.json
    sha256: a7a9d8b7af97a3c3ee58b8e49ad154fab40bafb9de58aae93fede48b39977d2a
  - path: .planning/milestones/architecture-ontology/notes/auto-intake.md
    sha256: fb4f78dbf6e9e376b367a1322f668d886655e371e7434664fe52b70b2ff2add8
  - path: .planning/milestones/architecture-ontology/notes/phase-2-reconciliation.md
    sha256: 7a4516ef72ca7d253657107d78591a3a3b12f53a110d10dfc41cdae55ba337c4
  - path: .planning/milestones/architecture-ontology/notes/pilot/reviewed-mappings.json
    sha256: 73ed5a5936ba37e1c7e2efcfde283409b1e740e68c54714a419cfaa6c5668165
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-2-r1/BRIEF.md
    sha256: c56ad013eac0c58ee1a54e382aa39f1a63f30b9af99a1383311f926570b0e905
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: a234fc849daa57aa050aa24f2388f4d33383ecca52bc43d725706515b9e59c55
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-2-r1/review.md
    sha256: a9d0dc5770ea528bde617c75ce690a2902813dc40b3313b9cd5a5762462916ad
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-2-r1/run.json
    sha256: e1faef90aa38e208f7b537cfd27539472b8f306d243e693bba8b7df93b734e95
  - path: devtools/ontology_snapshot.py
    sha256: 13ae381f6bef3a9bb1bfb5f23f905a6cde5a203583f0e153c5aae214bdd22d88
  - path: tests/test_ontology_snapshot.py
    sha256: a64126d3e3552f5d3397a8c552a56573a168a64ab699de2d7162367f62acee81
---

# Claim

The committed-tree adapter reconciled the pinned public census and preserved the reviewed mappings and history over add, rename, move, delete and unchanged replay. The strict component gate exited 0 and 11 focused tests passed.

## Gate output

The public replay and SHA-256s are recorded in notes/phase-2-reconciliation.md. The pending coder gate exited 0. The initial Fable review exited 0 with CHANGES_REQUESTED. Its findings exposed the history bypass and incomplete-currentness checks. The original review is retained verbatim and the locally reproduced repairs have focused tests. One reviewer is one reviewer.

The owner said “bypass all that crap” when told of the independent mutation-key appointment and freeze. Those obligations were bypassed for this phase. Mutation expectations were implementation-authored. The public mapping dispositions were independently reviewed.

## Boundary

The prototype reconciles committed Git trees. Reviewed evidence binds an artifact digest, and currentness is limited to the selected inventory and provided mappings. Staged and ranged maintenance, repository-wide semantic coverage, authenticated reviewer admission, and cross-device recovery have separate later gates. Same-snapshot replay is byte-identical. External review covers the pre-fix packet; the repaired bytes were validated locally.

## Refactoring review

None needed. The adapter already consumes the established fact export and leaves the producer unchanged.

## Open questions

Phase 3 must freeze the candidate and preserve the sealed evaluation boundary. Phase 4 owns staged and cumulative repair checks. Phase 5 owns first-use admission and repository-wide coverage.
