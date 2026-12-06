---
milestone: reachability-evidence
station: phase-1
scope: phase-1
skill: process-phase
date: 2026-12-05
gates:
  - command: uv run --offline --no-project --with pytest python -m pytest tests/test_reach_changes.py tests/test_commit_checks.py -q
    exit: 0
  - command: python3 devtools/build_plugins.py --check
    exit: 0
  - command: python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict
    exit: 0
  - command: python3 skills/commit-checks/scripts/check.py --staged
    exit: 0
evidence:
  - path: .planning/milestones/reachability-evidence/notes/phase-1-spec.md
    sha256: 31d1e0288b8e4293aba8c333937979777ab03aebce21bd39cb2b389890335af6
  - path: skills/commit-checks/scripts/reach_changes.py
    sha256: ddf4280e5106e709e051b3119ee51c35600d78d630c41f66b0d6bd22d075aec9
  - path: tests/test_reach_changes.py
    sha256: 1b2d210a2d3ddf7d8433e6aca8187fd34acb76fa6ad36c6a17ade5c2129c711e
  - path: .planning/milestones/reachability-evidence/notes/reviews/phase-1-r1/review.md
    sha256: a984988285a6550b562b0ae47f837cdcfc207e78f6d48c1b025aaf0bfb46800c
  - path: .planning/milestones/reachability-evidence/notes/reviews/phase-1-r2/review.md
    sha256: 749229c346c07a72da5cc9380225b4ebcdc91584940e6a46efdc10744142596d
---

# Claim

Immutable comparisons identify Python growth and deletion subjects, retaining head anchors and base spans. Git merge and rebase controls distinguish upstream deletions from phase-local deletions.

## Gate output (verbatim)

    56 passed in 50.89s
    component index exited 0
    search rules: no new findings
    component search exited 0
    skip: phase branch checker not installed

The focused run used Python 3.13 with the pinned GND executable on PATH. Plugin consistency and strict index emitted no output and exited 0. Delegated approval (auto=true) is recorded in the phase spec and its SHA-256 file. Review rounds phase-1-r1 and phase-1-r2 used one independent Claude reviewer. Round two approved its inputs. Local regression tests verified the later scope and line-ending hardening.

## Refactoring review

Extracted paired_paths so root observations and change classification share exact rename and ambiguity rules. Both staged and fresh-clone installations exercise the same script. Source size exceeded the 220-line estimate to cover root mapping, immutable merge attribution and CLI errors.

## Boundary

This phase emits obligations. Evidence collection and gate enforcement belong to phases 2 and 3. Repeated qualified definitions fail visibly and ambiguous repeated guards can add conservative obligations. Bare CR source refuses with the affected path.

## Open questions

Carry verifier behaviour for typed snapshot limitations to phase 2. Carry actual phase completion integration and PR parity to phase 3. The close sweep owns these residuals.
