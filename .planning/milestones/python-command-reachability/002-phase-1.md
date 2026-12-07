---
milestone: python-command-reachability
station: phase-1
skill: process-phase
scope: phase-1
date: 2026-12-07
gates:
  - command: "uv run --offline --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 8 --dist load -p no:cacheprovider tests/test_reach_evidence.py tests/test_reach_gate.py tests/test_reachability.py tests/test_plugins.py -q -rs --tb=short"
    exit: 0
  - command: "python3.11 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3.11 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3.11 skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "python3.11 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/python-command-reachability/notes/phase-1-reach-start.json --summary --output .planning/milestones/python-command-reachability/notes/phase-1-reach-report.json"
    exit: 0
  - command: "python3.11 skills/coders/scripts/coders_tool.py check --base 3c9b11c"
    exit: 0
  - command: "review_tool.py status notes/reviews/phase-1-r1 notes/reviews/phase-1-r2"
    exit: 1
evidence:
  - path: .planning/milestones/python-command-reachability/notes/phase-1-spec.md
    sha256: 26b8bd8022e853d0258701cf4e40930a14ece889ed2dc81c7843bf279b256367
  - path: .planning/milestones/python-command-reachability/notes/phase-1-owner-ruling.md
    sha256: 38579e19b48d97570d85ec975e69faad52e587913352cbfd5cfa89dc720230a1
  - path: .planning/milestones/python-command-reachability/notes/phase-1-reach-start.json
    sha256: d16b603f736ac70b1235e80b7226ecfc0bd5e87a176cc0e1ae7645c4521ea4bb
  - path: .planning/milestones/python-command-reachability/notes/phase-1-reach-report.json
    sha256: 357b265d1be68e6325f127c635a1e747445683b80cb861075d2272e08f71f906
  - path: .planning/milestones/python-command-reachability/notes/command-corpus/README.md
    sha256: 41b688ff68bea484b4909c10679bd174d3cd9746721af7733d8b669bf35caba4
  - path: .planning/milestones/python-command-reachability/notes/command-corpus/answers.json
    sha256: 1db86d1461d99fec8fcc6930e3139d08feac281decd5c53c6eba69524a2dad1e
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 5d1ceebfd5a7e4fa1130a5db05e39fa61400a515541372ad8debe6623b5be79b
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/brief.json
    sha256: 125cf7d5c60fef47eddea0191c69fe0f4868f3ae7f35b7752e26749bd283befe
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/diff.patch
    sha256: 58b9c9e6758dbb82608c2e978db061754052ec65fb2666f60beed47b69c5faa5
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 163ce94a41efc8a984ccbced81688f0615d7567da1dac14dbf8b086b85482a4b
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/review.md
    sha256: e39cf7bc4259c17d774591318325027395392ce638a43a6b3d45589fc2e9ad4e
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/run.json
    sha256: b16d4d2bf81140c7ed59e204803d1f989c7c48ef910466de35a4ef9176b3bb3b
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 7bcf1a9b9402c17fa7864a2af613c0a994bf04b802d7cf679eef7365ff2aafa5
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r2/brief.json
    sha256: 1ee3ea01798404e0b356e41563626942bb11a07f24439c95a6abf761d46e70ca
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r2/diff.patch
    sha256: 50350e1c4dfecfd61060a2427a56adb89ba95fdd7edfb65b002f0af0880fcc6e
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 524fc894193a30570851cb8f1bc53f524c9c8393029d8f078e27985ae5885f28
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r2/review.md
    sha256: 661ab239fa894d88d2a2a6edd79d5603035a5e457296e16d7b1cfb4de2cccfac
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r2/run.json
    sha256: be1baa18ae59d319cc8f761b1650716265320557a84ee5807d22cf377a6779ee
---

# Claim

Phase 1’s focused selection exited 0 with 187 passed on `ad29280d810148bcfeaf9c8ac29ad24b03c2cf49`. A single explicit console observation identifies the entered and unseen body targets, binds the revision and runtime inputs, and retains the measured application outcome. The suite exercises both shipped plugins, sync delivery and the legacy verifier.

## Gate output

    187 passed in 65.34s (0:01:05)
    enforced cumulative: 1 obligations, 0 missing
    enforced local: 1 obligations, 0 missing

The first corpus run exited 1 at the missing public mode. The first review regressions reproduced six negative cases before repair. The ensuing repair-round control exited 1 at the absent trace-window field and then exited 0. The staged gate reran the policy root on both snapshots after the repaired verifier required a new evidence ID.

## Independent review

One reviewer is one reviewer. Claude Opus completed two rounds. The first round’s five findings and the second round’s one finding are fixed in their ledgers. The latter was introduced by the preceding repair, so the repair-round ratio is 1/1. The two-round budget is exhausted. The review helper found 39 reviewed and 12 unreviewed current inputs. The last scope clarification and its changed neighbors carry the focused verification result.

[Initial review](notes/reviews/phase-1-r1/FINDINGS.md) · [Repair review](notes/reviews/phase-1-r2/FINDINGS.md)

## Boundary

The exact trace window covers project import, the selected command, and the shutdown callbacks that the project registered. Process stdout can include interpreter teardown. Source-only queries retain the legacy behavior. A reusable fixture and shared digest bind Phase 2’s controls.

## Open questions

- Phase 2 verifies the same source digest and invocation identity on its static lane.

## Refactoring review

The console resolver now serves both queries and probes. Existing snapshot, worker loading and legacy replay remain shared. The distinct probe protocol is warranted because process stdout and exit are application evidence.
