---
milestone: architecture-ontology
station: phase-3
skill: dvtm:process-phase
scope: phase-3
date: 2026-12-08
gates:
  - command: 'python -m pytest -p no:cacheprovider tests/test_tools.py tests/test_index_cache.py tests/test_own_index.py -k "index or receipt or search or ontology" -q'
    exit: 0
  - command: 'python devtools/build_plugins.py --check'
    exit: 0
  - command: 'python plugins/dvtm/skills/components/scripts/components_index.py changed --base aa22b23 --strict'
    exit: 0
  - command: 'coders check --base aa22b23 --pending MESSAGE_FILE'
    exit: 0
slow_cadence:
  command: 'python -m pytest tests -q'
  trigger: 'milestone close'
  reason: 'Focused search, index, receipt and delivery checks cover the touched surfaces'
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 60d501dc345c10eb8f4a78f010a35d4dacde9c726d18020818f248a9ce303db6
  - path: .devtools/components/modules/skills.md
    sha256: 9a2c16d9b9955beb0dc71ae2971faea3568684edc736cffe66369cea1e327813
  - path: .planning/milestones/architecture-ontology/notes/architecture-ontology-plan.md
    sha256: d867babee69ac05ce638fc187548d1c28db65986d69bb9dc4a3f53cfdb27eab7
  - path: .planning/milestones/architecture-ontology/notes/gate-c-disposition-proposal.md
    sha256: f85c073c86c0b2e418637ef0d58f31275accfd27b6ab58561a71b726439122b6
  - path: .planning/milestones/architecture-ontology/notes/phase-3-spec.md
    sha256: b64fa08b02caf7772a9bb95fece91dc280d295d937718cc4b4455802525e20de
  - path: .planning/milestones/architecture-ontology/notes/pilot/gate-c-first-run-20261208.md
    sha256: ed25f28e0b9af88eee5dd9164efd5997400db6f2fdbf1c25181b809d8788ac5f
  - path: .planning/milestones/architecture-ontology/notes/pilot/phase-3-candidate.sha256
    sha256: b16c77d5d406348234de2971735cd72d8aabc4c4a328935d8511df15ca247072
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 390d0d14f7e10d265bc7fe3877c78e95aae514adc4d0d7cde0b10932f4b30c13
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 9c1234950f9f83187c9141d7867301976b1dc3302f809009dedecd79519e4bbd
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-3-r1/review.md
    sha256: 8228b2ced370322b2f1ecb28f79f5d1b975dfd40592d21336bd709359e4fff2d
  - path: .planning/milestones/architecture-ontology/notes/reviews/phase-3-r1/run.json
    sha256: 174b5b5a6f521da180bf4451e78de4a6d00ab03ae8b7b30a5e811cd400a31492
  - path: devtools/PLUGIN_VERSION
    sha256: 27a2ac2c08092ea7ea4c7f0e08e62f5ae7bb330654b3611dada9ae570bfef0b3
  - path: docs/components.html
    sha256: 42476f6da29059a7f24507f760631297a9b5495882e7423a8fc0317175d078dd
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: f520b890d1c0d4c1bb6b1c38f9f64eed249f5d754560f44eac805aca8986da06
  - path: plugins/dvtm/skills/components/scripts/components_index.py
    sha256: 0a5d69ecf9e3c8754288bc5097096bfc756bd503f92e6577a6026b2d1c7e39fd
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: 3ed074304375e961d800f28bc179e3b67532fe93fe3c75659d8152105156f1c7
  - path: plugins/dvtp/skills/components/scripts/components_index.py
    sha256: 0a5d69ecf9e3c8754288bc5097096bfc756bd503f92e6577a6026b2d1c7e39fd
  - path: skills/components/scripts/components_index.py
    sha256: 0a5d69ecf9e3c8754288bc5097096bfc756bd503f92e6577a6026b2d1c7e39fd
  - path: tests/test_tools.py
    sha256: 21695d89d5853457782f05669afca00039ce97a58644f741910ff814681b1ec6
---

# Claim

Amendment A2 is implemented. Exact responsibility, assertion and component IDs consult current reviewed assertions. Free-text discovery uses the original component search. Enhanced receipts bind the consulted snapshot and become ineligible when the referenced snapshot or counted source view changes.

## Gate output

27 focused tests passed and 307 were deselected. Both generated plugin copies matched the source. Public lookup for detect.planning_markers and R2 produced the ruled direction and exact source locators. An unrecognized ID abstained. The strict component gate exited 0 with an advisory coordination reread. The initial reviewer inspected the ranking implementation before its repairs and the fallback ruling. Its findings and the locally verified dispositions are retained. One reviewer is one reviewer.

## Gate C miss

The first frozen candidate ran all 20 cases once. Top one was 8/12 versus 6/12. Top three was 8/12 versus 9/12, gaining one and losing two. Expected supported relation was 0/4. Unsupported abstention was 2/4. The paired decision comparison did not run after retrieval failed. The owner approved the specific fallback and retention of this result on 2026-12-08. No sealed data or case-level results reached the implementation. The temporary frozen candidate and encrypted run evidence are held outside this commit.

## Boundary

The candidate ranking result remains a miss. Exact lookup is the supported replacement. This phase verifies source locator integrity and receipt freshness. Authenticated reviewer admission is a later obligation.

## Refactoring review

The fallback removes the unproven relevance scorer from the optional command and reuses component receipt issuance and eligibility. Existing free-text ranking remains on its established path.

## Open questions

The ranking, related-pair, unsupported abstention and paired decision evidence remain milestone residuals under A2. Phase 4 verifies maintenance.
