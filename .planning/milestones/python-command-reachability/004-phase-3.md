---
milestone: python-command-reachability
station: phase-3
skill: process-phase
scope: phase-3
date: 2026-12-07
gates:
  - command: "uv run --offline --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 12 --dist load -p no:cacheprovider tests/test_reach_evidence.py tests/test_reach_gate.py tests/test_reachability.py tests/test_plugins.py -q -rs --tb=short"
    exit: 0
  - command: "python3.11 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3.11 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3.11 skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "python3.11 plugins/dvtm/skills/components/scripts/components_index.py changed --base a6d85a0 --strict"
    exit: 0
  - command: "python3.11 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/python-command-reachability/notes/phase-3-reach-start.json --summary --output .planning/milestones/python-command-reachability/notes/phase-3-reach-report.json"
    exit: 0
  - command: "python3.11 skills/coders/scripts/coders_tool.py check --base a6d85a0"
    exit: 0
  - command: "review_tool.py status phase-3 rounds"
    exit: 0
evidence:
  - path: .planning/milestones/python-command-reachability/notes/phase-3-spec.md
    sha256: 44cf865f90b27c37c7eeacc9f5d37dfeae9a81212eed1d64eb49c93c552bf5e3
  - path: .planning/milestones/python-command-reachability/notes/phase-3-owner-ruling.md
    sha256: 80c519a0851a81c5a991aed9051c18498d09b491718d9cce3e3826b192c48942
  - path: .planning/milestones/python-command-reachability/notes/phase-3-reach-start.json
    sha256: f59103a9f9fdfa3be670c8a8c94883dda554cd0955b7d6882b904389489decbf
  - path: .planning/milestones/python-command-reachability/notes/phase-3-reach-report.json
    sha256: dad373d10b78de3025713ff53638ff0f462b437907bb8661f79da8f1093afb88
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/BRIEF.md
    sha256: b787a28f2f4657edbba90c2ed9dffa8100f89afa1fce4741cee1bf239263f1b9
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/brief.json
    sha256: a40289c0bcaaa4249282215206a8b4b781ecd473b8f3bfbd397c024d2ad53c20
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/diff.patch
    sha256: c0d4dd65136889ef84371804e12826e5dbc9bbf41b89f1d1dbd83dea5a25821e
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: f0bdd4761c8fe4bf8d3e50525e91b1c7129c2496960f6fee99d9bc71269ba444
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/review.md
    sha256: 5e69f970de2d5e3500dcd91a7191b7009714ffc24fe588d637a546d209273100
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/run.json
    sha256: 3b73c1dc7d50529526b65e0a0204c6ddad31497ea93b924257872aa5cfceb6eb
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r2/BRIEF.md
    sha256: 71b664c7892b9cc80794f7203291877ef94615b20762160b9f6cc79171140805
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r2/brief.json
    sha256: bc40a92d9cc578d254f1215b7d438a70ca2a2cf1b8efb4c88770551bb684d06f
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r2/diff.patch
    sha256: 38eab3d33881557b36093ce9e753821cfce568129aa1a4cf27eab93e56fe3f98
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: cbda01078636d9fdbe07ea02bcdd7d2aa2c6d46e9b4b36d9bfa90e4b5293a47c
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r2/review.md
    sha256: caa48d0bf4859f0fdf2351700e62ba270124cc5128cf136eed289b8fa227d27e
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r2/run.json
    sha256: 62d63c9e75fb1660649d468621dc9894faebd891c9abe5856d48c6b66d3e9715
---

# Claim

Phase 3 traces supported synchronous forwarding wrappers and cites definition-time application, the caller, guard and forwarding statement. The selected gate exited 0 at `e6199c9b3357ec67cff83d859272f2aa2fc500e9`.

## Gate output

    243 passed in 58.53s
    enforced cumulative: 49 obligations, 0 missing
    enforced local: 10 obligations, 0 missing

The predecessor corpus exited 1 on six cases. The three first-round findings reproduced four failing assertions and exited 0 after repair. The committed immutable range exited 0 too.

## Independent review

One reviewer is one reviewer. Claude Opus found three reproducible issues in round one and approved their fixes in round two. Round two found no new issue in the declared wrapper grammar. The review helper counted 32 reviewed and 0 unreviewed current inputs. Final refinements have the test and gate results cited here.

[Round 1 ledger](notes/reviews/phase-3-r1/FINDINGS.md) · [Round 2 ledger](notes/reviews/phase-3-r2/FINDINGS.md)

## Boundary

The source model recognizes the pinned variadic wrapper grammar. Unsupported decoration retains its gap. A console root with unmodeled decoration retains the legacy body query.

## Refactoring review

Reused the existing call binder, root initializer schedule, and witness relations. The small wrapper recognizer has separate guard, shape and path evaluation.

## Open questions

- General ordinary-name wildcard rebinding is an inherited limitation outside the approved wrapper grammar. Carry to the analyzer maintainer if separate follow-up is warranted.
- Phase 4 joins the observed and static verdicts using the existing scenario and source identity.
