---
milestone: python-command-reachability
station: phase-2
skill: process-phase
scope: phase-2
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
  - command: "python3.11 plugins/dvtm/skills/components/scripts/components_index.py changed --base d7b1aeb --strict"
    exit: 0
  - command: "python3.11 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/python-command-reachability/notes/phase-2-reach-start.json --summary --output .planning/milestones/python-command-reachability/notes/phase-2-reach-report.json"
    exit: 0
  - command: "python3.11 skills/coders/scripts/coders_tool.py check --base d7b1aeb"
    exit: 0
  - command: "review_tool.py status phase-2 rounds"
    exit: 1
evidence:
  - path: .planning/milestones/python-command-reachability/notes/phase-2-spec.md
    sha256: c4f2b0113bd53b3c4cfc8955ae805af5f536d1713a35c8026f3abc5a34dd908c
  - path: .planning/milestones/python-command-reachability/notes/phase-2-owner-ruling.md
    sha256: d7a38ab84278bc2b0efcb9abc46b33bd64b6fa25e10fe9c976fb3dc858dd7e2d
  - path: .planning/milestones/python-command-reachability/notes/phase-2-reach-start.json
    sha256: 16c4f46936ba16dd6f677174b897ce8444ecc15f1ed9a8ebee1669dc48059c6c
  - path: .planning/milestones/python-command-reachability/notes/phase-2-reach-report.json
    sha256: 2f5e49a6de11cd97222d728703cc58e81046ff08be406357d9b982cc4167f605
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 1effcdc01aa66dea540f539b3fa777030f9c472b5cdb3c3da3358413cc8a3a21
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-2-r1/brief.json
    sha256: 98ab0b06dcde1a6981179d4f91866249f4d0634ab3f99ba18ce631087c48be86
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-2-r1/diff.patch
    sha256: 98650a8470fdb320e34bf180b0f19c01b627e1c2e71407c102a2c3d58bb774bb
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: c1a504f5a726e64ac003d04703ce7a6ae7808eb9a2baaf9c11a3cfd31be1b7be
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-2-r1/review.md
    sha256: f2ba5118bc716252afb35ce7dcfa0ae81d0802283e21010734639fe2875aab43
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-2-r1/run.json
    sha256: 162e2d1afffb49a92a3b419885ac9561350534ec287b7dad76e83ec74fff4d75
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-2-r2/BRIEF.md
    sha256: 37416eb4b2b9c979cb3912ac04799e359ed85f8c2d74e1f61008bf3b1a6fad6f
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-2-r2/brief.json
    sha256: acd541a1335186b71e2fb35291a4a9ee95bded23d020d1b494d28e4bbe7ea4be
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-2-r2/diff.patch
    sha256: c3e66819a766a9ceb63a5057633b0d923d01cac31d938e17b8b155c70270960c
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: 48a718e1d51107fab2b4688ddf9d5d0889e1c8b31b0aeb4150dab034c19eb606
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-2-r2/review.md
    sha256: 9438aa6788c814159e008057a8a03db9057a5e4d9c6cd3705d59d0f004a0b208
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-2-r2/run.json
    sha256: f81d77236b4cb410dca40bdeea6f81335cd6d5d5a4af9f7e1bb39cb5a84bbb9b
---

# Claim

Phase 2 matches the runtime report’s pinned source identity and resolves the selected literal console route with guard, import and invocation spans. The selected gate exited 0 at `4a5a25f9ac544947eb90bf6d052e9af96e9f04e4`.

## Gate output

    224 passed in 88.96s (0:01:28)
    enforced cumulative: 48 obligations, 0 missing
    enforced local: 49 obligations, 0 missing

The predecessor corpus exited 1 with eight missing-feature assertions. Twelve initial-review failures and seven repair-review failures reproduced before their fixes. A compatibility run overlapped the worker edit and had one snapshot assertion fail. The immutable final run and the targeted snapshot test both exited 0.

## Independent review

One reviewer is one reviewer. Claude Opus completed both rounds. The first six findings and two repair-round blockers were fixed. The pinned symlink default remains an explicit regular-file boundary. Two of three repair-round findings challenged changes prompted by the initial review, so the measured ratio is 2/3 and the round budget is exhausted. The review helper counted 26 reviewed and 11 unreviewed current inputs. Final refinements have the test and gate results cited here.

[Round 1 ledger](notes/reviews/phase-2-r1/FINDINGS.md) · [Round 2 ledger](notes/reviews/phase-2-r2/FINDINGS.md)

## Boundary

Unknown, mutated or escaping bindings preserve uncertainty. Revision selection reads regular committed files. The argv grammar covers direct bound indices and literal slices. Computed imports and framework-specific adapters remain outside this phase.

## Refactoring review

Extracted call-expression evaluation from the general expression walker while preserving source order. Reused existing initializer scheduling, revision blob readers and console scenario identity.

## Open questions

- Phase 3 extends the pinned witness with source-visible forwarding.
- Close records the supported revision and source-directory boundary.
