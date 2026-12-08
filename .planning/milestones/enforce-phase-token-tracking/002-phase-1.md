---
milestone: enforce-phase-token-tracking
station: phase-1
skill: process-phase
scope: phase-1
date: 2026-12-07
---

# Required driver usage at phase entry and completion

The dvtm milestone skills now require an armed, open implementation run before edits and a measured completion check for each implementation turn. The journal remains private. Missing measurements block completion, while interrupted attempts require a recorded gap and measured re-verification. Scope recovery lists only runs for the selected driver session, worktree and activation.

## Verification

- The new exact-turn regression initially exited 1 against the old arm command. The independent review's recovery regression initially exited 1 on the missing --runs option.
- `pytest -q tests/test_usage_capture.py tests/test_usage_accounting.py tests/test_usage_reporting.py tests/test_plugins.py` exited 0, 66 tests.
- `python devtools/build_plugins.py --check` and `python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` exited 0.
- The changed component check against the phase base exited 0. The final stage-based reach gate exited 0 with three obligations and zero missing. See notes/reach-report.json.
- A bundled Codex CLI 0.174.0-alpha.17 real native turn in the owner's original checkout reported 12,358 fresh input, 14,848 cached input and 8 output tokens. The private journal and terminal agreed. The final rebuilt plugin in the phase worktree accepted entry and completed checks on the same real App Server turn, with 13,545 fresh input, 14,720 cached input and 9 output tokens.
- Claude Code reviewed the diff. One reviewer is one reviewer. The findings and repairs are in notes/reviews/phase-1-r1. Product version 0.1.75 is built locally.

## Refactoring review

Refactors executed: driver_coverage provides the same observed counters and trace issue reporting to the completion check and recovery listing. Existing journal locking, event normalization, token summarization and historical replay remain the owners of those operations.

## Refuted premises

A completed native CLI response can leave zero journal rows when the configured hooks are untrusted. Successful arm alone cannot certify tracking. Session ownership and a completed turn also require different points in the lifecycle.

## Boundary and open questions

The workflow enforces measured evidence at its gates. Unknown counters, unsupported writer versions and interrupted turns can leave partial coverage. This phase ran the focused suites. The owner retains commit, milestone close and publication authority.
