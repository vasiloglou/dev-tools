---
milestone: python-safety-contracts
station: phase-3
scope: phase-3
skill: process-phase
date: 2026-12-07
gates:
  - command: "uv run --offline --no-project --python 3.13 --with pytest --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -m pytest tests/test_python_contracts.py tests/test_commit_install.py tests/test_plugins.py -q"
    exit: 0
  - command: "/Users/nikolaosvasiloglou/.local/bin/python3.13 -B devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B /private/tmp/python-safety-refresh-reach.py 3"
    exit: 0
evidence:
  - path: .planning/milestones/python-safety-contracts/008-phase-3-spec.md
    sha256: 33d204ebfc9b16b014276938111a9de20b523c03082d52fd6499e5ca259689e4
  - path: .planning/milestones/python-safety-contracts/notes/phase-3-repair.md
    sha256: f6af0fd384a8238f5ba544f433e2a7321131abb79427321d62a3316f717681c3
  - path: .planning/milestones/python-safety-contracts/notes/phase-3-reach-report.json
    sha256: 664980a14db61c448d301aaa190217c56f8ab0bb6e598cb9083fefdf63baf8e0
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-3-r2/review.md
    sha256: ba0b902049d655552c36913b2abd1c86649726113b86029aa65bf8f160315651
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: ef0c781248ecfcdb9590bdf35446c78b2d0e57017d4186cab1be73ea2fc8dd16
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-3-r2/run.json
    sha256: be980ad7fc53a0d4629651f7fd85d34f31aa08f3b054ba8981559a005fe6ff92

---

# Phase 3 · Register and replay protected Python cases

## Gate output

The focused selection reported `53 passed in 25.32s`. The direct suite contains 19 cases. Separate installed dvtm and dvtp controls invoked the disabled public comparison successfully. The staged check reported no blocking component or search issues. The cumulative reachability replay ended with two obligations and zero missing.

## Review and refactoring

Claude Code Opus reproduced outdated target authority, report identity and home and input boundary defects. The repairs refuse outdated target policy or accepted fixtures, match the expected pytest result, isolate the child home and validate regular-file fixtures. Round two returned APPROVE. One reviewer is one reviewer.

The new command reuses existing Git identity, protected blob reads and snapshot materialization. The pytest runner remains a separate consumer from reachability’s call-probe checker.

## Boundary and open questions

A protected-base policy and approved test constrain accidental weakening of registered behaviour. Product code deliberately forging the expected node’s result remains outside the test process’s authority boundary and must be addressed by the adopter’s execution isolation. Whole pytest configuration files deliberately invalidate earlier evidence after a target change. Phase 4 owns phase-local and PR integration, checkpoint trust and takeover.
