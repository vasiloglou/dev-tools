---
milestone: reliable-phase-checks
station: "phase-2"
skill: process-phase
scope: phase-2
date: 2026-12-06
gates:
  - command: "uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_commit_install.py tests/test_commit_checks.py tests/test_phase_branches.py tests/test_reach_gate.py -q --tb=short"
    exit: 0
  - command: "uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_tools.py -k 'advance or wave or custom_commit_checks_destination' -q --tb=short"
    exit: 0
  - command: "python3.12 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py changed --base 749a971 --strict"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reliable-phase-checks/notes/phase-2-reach-start.json --summary"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --range origin/main..b70954d6b3cc13fae18400755bc07763153a2e23"
    exit: 0
  - command: "python3.12 coders_tool.py check --base 749a971"
    exit: 0
evidence:
  - path: .planning/milestones/reliable-phase-checks/notes/phase-2-spec.md
    sha256: e814ea6793d9b07e199d94a7e96e85c47d7b3cca0f398d2ef0f85a9e4f8cd421
  - path: .planning/milestones/reliable-phase-checks/notes/phase-2-owner-ruling.md
    sha256: b238cd5aee12f7dee9ad6195cafe78d510e1f6b7cd384d37d75188ab1b45584e
  - path: .planning/milestones/reliable-phase-checks/notes/phase-2-reach-start.json
    sha256: 7a4fe04f9c48ee3bb99c4e20aaf6d07b7d0b382eac9649a7b24fd1dedb60a836
  - path: .planning/milestones/reliable-phase-checks/notes/phase-2-reach-report.json
    sha256: c7146b9c81008486a720709347014c331bf129a15e53ec999daaeb8b08d65628
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 793e65b5c017fa16c7eb37d131a20c473a7c417423e600b45f68b8f12710f386
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-2-r1/brief.json
    sha256: d1eaf188f5ae19cc9813a14225134fff9d312c9b6dc0971935ebc639080a5e40
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-2-r1/diff.patch
    sha256: c13168c7d84900ba100bae6361803f823cf9b57d103ff2c4adc5f0d09ca2dee4
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-2-r1/review.md
    sha256: eb9e495a70e6f0a463bbdcfdde234591a84fee16ad1f86659b784eff290a3791
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: e12aa784065c8b59f2ef8f9648e61c7eb36990ccc7f6283fbbb0081bda5f3443
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-2-r1/run.json
    sha256: c341763afd5ea84da07cae6599e6749502c9675a3478f7388fdab138268a599f
  - path: .devtools/reach-evidence.json
    sha256: 3d8170c12ead2c88ef496ef57951c2ea69ded82df84d83a076f1702476307143
---

# Claim

Phase 2’s P2.1 and P2.2 selected gates exited 0 at implementation commit `b70954d6b3cc13fae18400755bc07763153a2e23`. Readiness reports the effective hook and optional check configuration. A fresh phase requires an effective hook or a phase-scoped owner decision. Enabled-base reachability remains authoritative.

## Approved input and implementation

The delegated ruling binds the [phase 2 spec](notes/phase-2-spec.md) and its expected exits. The first corpus exited 1 on the old behavior and was committed at `a17e799`. The installer now reports managed, manual, outdated and missing hooks. The phase-state workflow consumes the same result at status, first advance, wave admission and completion. A phase in flight keeps its ordinary wave audit requirements. The range and staged checks report skipped reachability or project rules. Both plugin distributions were rebuilt at 0.1.56.

## Gate output

    63 passed in 87.55s (0:01:27)
    10 passed, 262 deselected
    enforced cumulative: 15 obligations, 0 missing
    enforced local: 6 obligations, 0 missing
    component index exited 0
    search rules: no new findings
    component search exited 0
    check: 2 commit(s) checked after 749a971, 0 refused

Each released plugin's installer was exercised in a disposable adopter checkout. Missing, invalid target, installation and subsequent readiness returned 1, 2, 0 and 0 respectively. The focused phase tests used the real pinned GND judge.

## Independent review

One reviewer is one reviewer. Claude Opus requested changes during the authorized round. The driver reproduced its three findings and repaired them. [Findings ledger](notes/reviews/phase-2-r1/FINDINGS.md). The reviewer lacked GND locally. The driver's tests used the pinned GND. The repaired bytes have the recorded local gate results. The review opinion applies to the input hashes in the brief. Machine paths in the verbatim review were normalized by the released helper. The original digest is retained in its run record.

## Boundary

The hook probe is observational. Phase records retain the weak or missing state and the phase-scoped exception if one is used. The full suite remains a milestone-close gate.

## Open questions

- The earlier-wave recovery follow-up belongs to the plugin maintainer. Phase 3 inherits the remaining override obligations.

## Refuted premises

- A checkout with a working managed hook can use a custom commit-checks destination containing spaces. Discover it from the sync receipt or config.
- A previously delivered interpreter hook can still work after the plugin updates. Its recognized bytes and effective Python selection determine readiness.
- Six related phase fixtures failed independently at the Phase 1 base because their sync setup no longer disabled the revised installation command. They now explicitly preserve that fixture behavior.

## Refactoring review

The readiness CLI reuses installation and policy discovery. A dedicated reporter keeps output separate from installation. The phase tool uses the delivered inspector and restores no state while reporting an error.
