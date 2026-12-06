---
milestone: reachability-evidence
station: phase-2
scope: phase-2
skill: process-phase
date: 2026-12-05
gates:
  - command: uv run --offline --no-project --with pytest python -m pytest tests/test_reach_evidence.py -q
    exit: 0
  - command: python3 devtools/build_plugins.py --check
    exit: 0
  - command: python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict
    exit: 0
  - command: python3 skills/commit-checks/scripts/check.py --staged
    exit: 0
evidence:
  - path: .planning/milestones/reachability-evidence/notes/phase-2-spec.md
    sha256: e8af07d20bc875b0e22af7250dd0240106f1f4197b0ef4bffccd905e76d84a02
  - path: skills/commit-checks/scripts/reach_evidence.py
    sha256: e5dcf8a1cc6c65f3b3a5767651dcec605121ee81a25b37cb7abb508f2a199be6
  - path: skills/commit-checks/scripts/reach_probe.py
    sha256: e31d3505563e06d13c7652390aec6da4a493abfef4dd92c28f2a348453160fe5
  - path: skills/commit-checks/scripts/reach_evidence.orm.json
    sha256: 864ff776cbd6bf5fa2bc392300213652ac9dccf0e7f73ac637be87214c2f41a3
  - path: skills/components/scripts/python_reach.py
    sha256: 6ac35e862e48ac213cb8d4db58ff986301a99ac5b76c0c10d36e764d41050bfa
  - path: tests/test_reach_evidence.py
    sha256: 4b606a546ae3229f3f3cfe1a83c2b0f77ea6fefd5cedc8835c12047c12980121
  - path: .planning/milestones/reachability-evidence/notes/reviews/phase-2-r1/review.md
    sha256: 831cbed5115df8d2fea87efb6c405f714f8ec566798f55842dc1ae9ff8fd18ea
  - path: .planning/milestones/reachability-evidence/notes/reviews/phase-2-r2/review.md
    sha256: 9fe147982f8850ef953e569c4f1a3b1b319378f0c5ea7dc093693137bcbc6a9b
---

# Claim

A common verifier enumerates revision-bound obligations and regenerates static, behavioral and GND policy evidence. A focused test exercised a real branch miss. Two negative kernel controls distinguished changed facts from a forged premise.

## Gate output (verbatim)

    106 passed in 246.45s (0:04:06)
    17 passed in 35.88s
    3 passed, 17 deselected in 0.07s
    search rules: no new findings

The 106-test gate included reachability and commit-check installation before round-two hardening. The final verifier suite and three additional lexical-import fixtures exited 0. Generated and strict index checks exited 0. All seven public pilot commands ran on their original source digests. The four positive queries yielded 1, 1, 2 and 1 identical witness rows. Both candidate commands remained advisory. The shipped reverse query remained empty.

## Refactoring review

Shared one certificate replay routine between program reachability and policy acceptance. The existing exact-rename map now validates both logical roots and previous replacement paths. Snapshot objects provide a common source view to queries and behavior probes; probe runs use disposable copies.

## Boundary

One independent Claude reviewer read each of two rounds. Round two requested changes. A real Git/GND regression reproduced the remaining blocker, and refused the renamed unrelated replacement after repair. The close review will inspect the integrated bytes. A source anchor plus examples supports an owner's migration decision. Tests cover observed inputs. Receipt discovery for a historical root transition can take two invocations.

## Open questions

Phase 3 must run this same verifier at normal phase completion and cumulative PR entry points, under the cumulative base policy. Preserve phase-only history, test a separate adopting project, and record the first-enablement trial.
