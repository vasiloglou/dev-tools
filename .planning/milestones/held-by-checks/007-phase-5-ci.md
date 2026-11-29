---
milestone: held-by-checks
station: phase-5
skill: process-phase
scope: phase-5-ci
date: 2026-11-29
gates:
  - command: "bash devtools/ci_local.sh macos-3.14 linux-3.11 linux-3.14 (c4f1e82)"
    exit: 1
    output: "macos-3.14 exited 1 (1 failed, 752 passed, 3 skipped), linux-3.11 exited 1 (1 failed, 751 passed, 4 skipped), linux-3.14 exited 0 (752 passed, 4 skipped)"
  - command: "pytest tests/test_phase_round_checks.py -k real_project_rule (with a timestamp-only change, before repair)"
    exit: 1
    output: "1 failed on the Git index byte comparison"
  - command: "pytest tests/test_phase_round_checks.py -q (after repair, with GND on PATH)"
    exit: 0
    output: "8 passed in 16.95s"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "(no output)"
evidence:
  - path: skills/phase/process-phase/scripts/codex_gate.py
    sha256: a4d33386896c9589f3fc682170fb0f8be4d913d27dc24f94ae0e7536502397ac
  - path: plugins/dvt-phase/skills/process-phase/scripts/codex_gate.py
    sha256: a4d33386896c9589f3fc682170fb0f8be4d913d27dc24f94ae0e7536502397ac
  - path: tests/test_phase_round_checks.py
    sha256: 4a666be6106fbf4aaae8c866799bc345779f2216ad4f9f008b0babefadb39e24
---

# Phase 5 local CI repair

The local CI matrix on the commit containing [record 006](006-phase-5.md)
exposed a Git index write on macOS 3.14 and Linux 3.11. Both jobs identified
the same round check. The project rule correctly refused an unstaged import.
The assertion comparing the index bytes before and after the round failed.

## Refuted premises

Disabling Git’s optional locks still allowed `git diff` to refresh cached
file metadata in the index. A fixture advanced the timestamp of a tracked
file without changing its contents, alongside the unstaged import. The
round then reproduced the write consistently.

## Repair and verification

The round sets `diff.autoRefreshIndex=false` in the Git configuration
inherited by its direct commands and the component and rule checkers.
It retains the caller’s other command settings and keeps optional locks
disabled. Applying the setting only to direct commands or only to child
checks still changed index bytes in the fixture. Applying it to both
preserved the bytes, including when the caller explicitly enabled refresh.
The round still exited 1 for the project-rule violation. All eight round
tests exited 0. This repair follows the independent review of `a415286`.

## Open questions

The owner’s publication gate requires all three local CI jobs to exit 0 on
the commit containing this repair. The pull request carries those results.
