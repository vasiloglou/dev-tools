---
milestone: development-token-accounting
station: phase-3
skill: process-phase
scope: phase-3
date: 2026-12-06
gates:
  - command: 'python3.12 -m unittest discover -s tests -p test_usage_capture.py -v'
    exit: 0
  - command: 'uv run --offline --no-project --python /opt/homebrew/bin/python3.12 --with pytest python -m pytest tests/test_usage_capture.py tests/test_usage_accounting.py tests/test_review_tool.py tests/test_plugins.py -q'
    exit: 0
  - command: 'python3.12 devtools/build_plugins.py --check'
    exit: 0
  - command: 'python3.12 plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict'
    exit: 0
  - command: 'python3.12 skills/commit-checks/scripts/check.py --staged'
    exit: 0
  - command: 'installed reach_gate.py phase --target origin/main --state .planning/milestones/development-token-accounting/notes/phase-3-reach-start.json'
    exit: 0
  - command: 'installed coders_tool.py check --base 1610c63 --pending /private/tmp/devtools-accounting-phase3-message.fzNWbN'
    exit: 0
evidence:
  - path: skills/coders/scripts/usage_capture.py
    sha256: 3c8a5f331b7d272331ea27a0b68cc02152e2c71a9c51ec0528cc4af043fd1f38
  - path: skills/coders/scripts/usage_accounting.py
    sha256: 689d5f42ed6acc920ae5886f17d538cd4fe76b48dd9981ca8f860b468a46aabc
  - path: skills/milestone/process-phase/scripts/review_tool.py
    sha256: f5ca6998435a9bd27fad83b84827b5846029d6c5243fb0c82fd3745643dadbb1
  - path: tests/test_usage_capture.py
    sha256: 377126a1cabdb9cf2b3b9c2cb80a9beb6542812cc113739a7429778b8734db8c
  - path: .devtools/reach-evidence.json
    sha256: ea614490f0c1783523f1eae25ab387997400f223a73d96ebc095b6ac90695027
  - path: devtools/PLUGIN_VERSION
    sha256: d0bb6d812c4e90e51125d492f802f07ef44caa77d04b54c86f6fb6c1e2ade20e
  - path: .planning/milestones/development-token-accounting/notes/phase-3-spec.md
    sha256: 76ad5d3c1f370692e82d6b0802f09d0b730aed74ece87c212f6ef2f39f383760
  - path: .planning/milestones/development-token-accounting/notes/phase-3-gate.md
    sha256: 1ff10860e3d05e5d7b81326557eddf907d326b21438d15e60fea252cc87db863
  - path: .planning/milestones/development-token-accounting/notes/phase-3-live-evidence.json
    sha256: 31a81bb30b7c7049b603d4c16323b30414d0d3214b2c21255d062db743ec4dcf
  - path: .planning/milestones/development-token-accounting/notes/phase-3-stream-witness.py
    sha256: c7dde26eaaba30b87339853065781956f8500fb2d860656f0fb0f617a8702fa5
  - path: .planning/milestones/development-token-accounting/notes/reviews/phase-3-r1/review.md
    sha256: 8126abe1e33006d4a01cfb21992352474fcb5a7235eeb6232180124f29b3d130
  - path: .planning/milestones/development-token-accounting/notes/reviews/phase-3-r2/review.md
    sha256: 49df433689ff620f5c9ba392d2c211511803d85af7a9aa0293d7518f764daa56
---

# Claim

C3 established opt-in phase capture for two installed interactive streaming routes and both automated reviewer launches.

## Gate output (verbatim)

    codex phase-1 completed observed 1
    codex phase-2 completed observed 1
    codex phase-3 completed observed 1
    claude phase-1 completed observed 1
    claude phase-2 completed observed 1
    claude phase-3 completed observed 1
    codex review done exit 0 digest_verified True
    claude review done exit 0 digest_verified True
    codex journal-only replay matched all three phases
    claude journal-only replay matched all three phases
    Reach evidence enforced True cumulative obligations 1 local obligations 5
    86 passed in 112.93s (0:01:52)

The original three fixture cases went red before the collector existed. The nine final cases plus existing accounting, reviewer and plugin compatibility tests completed at the final focused gate. The initially refused reachability check identified one cumulative and five phase-local removed-arm obligations. The recorded replay binds each to the packaging root, which copies these modules. The behavioral fixtures exercise the runtime paths. Both gates then exited 0. A concurrent source edit made two earlier artifact checks see stale plugin copies. The final stable run verified the regenerated copies.

The installed Codex App Server and Claude bidirectional streams each recorded two turns under two phases and a third turn after resuming the same session. The authorized live review launches used synthetic content and each captured observed usage. Both review text digests match. Journal-only replay through the importer verified all three phases per client without reading their raw transcript files. The hashes and safe outcomes are in the [live evidence](notes/phase-3-live-evidence.json). The underlying private files remain with the authorized local witnesses.

## Independent review

One reviewer is one reviewer. Claude Code Opus returned CHANGES_REQUESTED in [round 1](notes/reviews/phase-3-r1/review.md) and [round 2](notes/reviews/phase-3-r2/review.md). The round ledgers disposition each finding. The final three follow-up repairs were tested against proven counterexamples. The amended source has no third independent opinion under the two-round budget. Review did not access the private witness sources.

| Round | Seat | Findings | Self-inflicted findings | Blocking | Verdict |
|---|---|---:|---:|---:|---|
| 1 | Claude Code Opus | 5 | n/a | 3 | CHANGES_REQUESTED |
| 2 | Claude Code Opus | 3 | 2 of 3 | 1 | CHANGES_REQUESTED |

## Boundary

Terminal startup and trust prevented the TUI routes from supplying a measured turn. The named installed interactive routes use App Server stdio and the Claude bidirectional stream, feeding their lifecycle identifiers to the same public capture command. Synthetic tests establish interrupted, failed and child-run boundaries and concurrent worktree isolation. Historical observations without an explicit binding remain unassigned. The release was rebuilt locally at 0.1.56.

## Open questions

- Phase 4 owns private snapshot replay, public rollups and API-equivalent pricing.
- Close retains TUI startup and hook trust as unverified local paths. The two installed stream routes supplied the interactive acceptance evidence.
- Close retains broader native child payload coverage across untested client versions.

## Refactoring review

The review launch wrapper centralizes opt-in behavior while preserving the default launch and reader. The shared journal reader moved into the accounting module to remove a circular import. The scoped legacy and opt-in tests verified both paths.
