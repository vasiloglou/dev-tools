---
milestone: python-safety-contracts
station: phase-2
scope: phase-2
skill: process-phase
date: 2026-12-07
gates:
  - command: "uv run --offline --no-project --python 3.13 --with pytest --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -m pytest tests/test_reachability.py tests/test_python_safety_review.py tests/test_plugins.py -q"
    exit: 0
  - command: "/Users/nikolaosvasiloglou/.local/bin/python3.13 -B devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state \".planning/milestones/python-safety-contracts/notes/phase-2-reach-start.json\" --summary --output \".planning/milestones/python-safety-contracts/notes/phase-2-reach-report.json\""
    exit: 0
evidence:
  - path: .planning/milestones/python-safety-contracts/006-phase-2-spec.md
    sha256: a9bb5c5547e037fd41d527bf67109683c9f110ea2f929194fecadcb7de841420
  - path: .planning/milestones/python-safety-contracts/notes/phase-2-reach-report.json
    sha256: 34cfba15a224ef2b34a5c5840f3d99b827bfbcbf262edc162d7bfcd00bc9f150
  - path: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/evaluation.json
    sha256: 92c8615c0eeeaec4f78820923c2b8496f33c0dfa0ae27f2bcbc5631beb51d53e
  - path: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/fresh-evaluation.json
    sha256: afdf3b2e15d71c52ae5dd35585516c6f26bd2ad436ff88fceb731ec544965aa7
  - path: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/final-evaluation.json
    sha256: 66f16e60fdd0958c8fbf8df7de69c9d7e0e23cf37593dccd1d070222d0ba6f3f
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-r4/review.md
    sha256: 1931a366651058ca6d0941077b04dae0d66ce2d678887f1e7c1a11d2eeb0eba6
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-r4/FINDINGS.md
    sha256: 6e4f8230661424f19f5c8bd9ba2779468ad91f2b5a61afd9c3c5b1e22802a821
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-r4/run.json
    sha256: 0221ed603b9704c691a1648ca0a2c695b381ff72b537de829e6f9701c886be2f

---

# Phase 2 · Explain bounded Python safety paths

## Gate output

The focused Python reachability, repair and packaging selection reported `132 passed in 62.51s`. Build, index and staged checks exited 0. The configured reachability gate reported two cumulative obligations, zero missing and zero additional phase-local obligations.

## Corpus and review

The evaluation grades ten tuning cases at 10/10 and the independently authored fresh holdback at 4/4. The first holdback’s 3/4 remains recorded against its original checker tree. The replacement holdback was authored against a pinned checker before grading. Ruff returned zero diagnostics from its selected rules for the tuning partition. The two historical regressions reproduce on the original file paths. The repaired sync receipt path is handled, while the separate journal path remains visible.

Claude Code Opus reviewed the Phase 2 diff and verified the focused repair in round four. One reviewer is one reviewer. The product diff and per-round ledgers preserve the false-clear cases and reproducing tests. Round four approved the exact worker and review regressions in the retained brief.

## Refactoring review

The bounded query reuses existing source, call and gap evidence. It introduces a separate report family within the existing worker while preserving forward, reverse and candidate results. Focused packaging and existing reachability tests cover that boundary.

## Boundary and open questions

The query reports possible syntax-decoding and publication paths and conservatively exposes unsupported control flow. A clear result applies to the supported observation and named rule. No advisory row is enforced by Phase 2. Modeling unknown logging calls more precisely and broader ownership escapes require a separately justified expansion. Phase 3 owns trusted replay and selection, independent of these candidates.
