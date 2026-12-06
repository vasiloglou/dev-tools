---
milestone: reachability-evidence
station: phase-3
scope: phase-3
skill: process-phase
date: 2026-12-05
gates:
  - command: uv run --offline --no-project --with pytest python -m pytest tests/test_reach_gate.py -q
    exit: 0
  - command: python3 devtools/build_plugins.py --check
    exit: 0
  - command: python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict
    exit: 0
  - command: python3 skills/commit-checks/scripts/check.py --staged
    exit: 0
evidence:
  - path: .planning/milestones/reachability-evidence/notes/phase-3-spec.md
    sha256: 77942b5831cd9c2b8698af05cc01dcef451a472fced898c29d9ef955d0f36d57
  - path: .planning/milestones/reachability-evidence/notes/phase-3-adoption.json
    sha256: e3296151db318aaad5de4765070df893753ee59bf4a0f5081e53781ad4bd7f2f
  - path: skills/commit-checks/scripts/reach_gate.py
    sha256: f597549789234be867a970ec66a516a7a0ef6e519ceddd9fc4c379b1a5fb71b6
  - path: tests/test_reach_gate.py
    sha256: a9c117bd2a2a0bf57214853a55a9fb1dc18e091913f8648f509830053a303b22
  - path: .planning/milestones/reachability-evidence/notes/reviews/phase-3-r1/review.md
    sha256: 42190a7767ec65040b2e4f0ad85df7147da606a7eb6bc034b1e98741d9f52bad
  - path: .planning/milestones/reachability-evidence/notes/reviews/phase-3-r2/review.md
    sha256: 3d51f9dbc85941b4825f1421d4dcd2a34fe9eaee6384240cfc570e44fd2e9c0f
---

# Claim

Phase completion and cumulative PR checks invoke one verifier. An independent adopting repository refused absent evidence and accepted the completed receipts at both normal entry points. A phase-only deletion refused independently of its cumulative PR result. Phase and PR checks use the cumulative base policy after first enablement.

## Gate output (verbatim)

    8 passed in 38.27s
    1 passed in 3.74s
    search rules: no new findings

The second test execution strengthens the branch-rename regression by committing the altered anchor for the first time after the code change. The self-adoption trial found three missing removal rows in 2.225 seconds. Verified receipts satisfied all three in 3.348 seconds with one GND proof batch. Each build replay returned 0 with empty stdout. All three old spans had controlled non-hits from that root. On historical PRs #78 and #77, classification alone reported zero obligations in 0.164 and 0.051 seconds respectively. All five pilot witnesses reproduced on their original digests.

## Review and refactoring

Two independent Claude review rounds examined the phase. Their findings and dispositions are in notes/reviews/phase-3-r1 and phase-3-r2. Round two requested changes on its archived bytes. The renamed-branch anchor now refuses without the original begin ref, the installed coordinator normalizes a custom destination, and the retained report identifies its tree and keeps the tip reachable. Tests exercise these repairs. The coordinator reuses the classifier, shared verifier and pre-existing per-commit gates. Version in the tree is 0.1.45. The spec records the delegated owner gate.

## Refuted premise and boundary

The first commit containing a phase-start file cannot establish its original contents after a branch rename or hand-off. A hand-off transfers the original Git ref from the originating checkout. Unsupported runtime links refuse. The three adoption observations are specific to the configured build root. Dead-code labels remain advisory.

## Open questions

The close review owns the integrated implementation, the question sweep and the project suite. The main-branch matrix requires a merged numbered close record.
