---
milestone: reliable-phase-checks
station: close compatibility repair
scope: close-repair
skill: process-milestone
date: 2026-12-06
gates:
  - command: "uv run --offline --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 12 --dist load -p no:cacheprovider tests -q -rs --tb=short"
    exit: 1
  - command: "uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_own_index.py tests/test_tools.py -k 'index_shows_which_script or pre_trial_sync_upgrades or off_mode_matches_pre_milestone or project_with_no_load' -q --tb=short"
    exit: 0
  - command: "uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_commit_checks.py -k 'capability_lead or ledger_ownership' -q --tb=short"
    exit: 0
  - command: "python3.12 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reliable-phase-checks/notes/close-repair-reach-start.json --summary"
    exit: 0
evidence:
  - path: .planning/milestones/reliable-phase-checks/006-phase-5.md
    sha256: 78916113b0a90eb353b2efbf87e0789d2e16ab64970b40813c503eb9db4e537d
  - path: .planning/milestones/reliable-phase-checks/notes/close-repair-reach-start.json
    sha256: 8fd31905b26ccf022acc6da3e79f980bff2297d0ba486009d0573d5f2728bf04
  - path: .planning/milestones/reliable-phase-checks/notes/close-repair-reach-report.json
    sha256: fadbcc5d2563d3ed45e466da74bba128200103b1e4fac71b697aec699ba10b72
  - path: .planning/milestones/reliable-phase-checks/notes/close-repair-tests.txt
    sha256: 3c2f7e3a33c097d769831bbe14fcabb4e783ca7da1880eb07475510c6c47d2d4
  - path: .devtools/reach-evidence.json
    sha256: 3c516c5c9c15b1be9afcc1e5ca0a1567357a625b5ecdb6afbb1335a8dae3c4f8
---

# Compatibility repair before close

The first full run at `fa97d45` exited 1 with four failures. The runtime repair at `f0a7784e0b2e681ef5b6d6b4b083104ea8c7096e` keeps the plain fact document's established vocabulary and adds the attribute value type only with the new module-facts option. The corrected fixtures verify the additional index execution edge, the scoped exception at a fresh phase entry after a legacy sync, and the additive readiness report during existing-phase commands.

The focused reruns exited 0. The index and cumulative reachability gates exited 0. Cumulative reachability had 25 obligations and zero missing. The rebuilt plugins are 0.1.60.

The full suite and independent milestone close review remain required on the repaired candidate. The initial failure remains recorded in [close-repair-tests.txt](notes/close-repair-tests.txt).
