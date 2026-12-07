---
milestone: reliable-phase-checks
station: "phase-1"
skill: process-phase
scope: phase-1
date: 2026-12-06
gates:
  - command: "uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_toolchain.py tests/test_handoff.py tests/test_commit_install.py tests/test_reach_upgrade.py tests/test_ci_local.py tests/test_release_plugins.py tests/test_plugins.py tests/test_commit_checks.py -q --tb=short"
    exit: 0
  - command: "uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_sync.py tests/test_reach_gate.py -q --tb=short"
    exit: 0
  - command: "python3.12 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reliable-phase-checks/notes/phase-1-reach-start.json --summary"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --range origin/main..58f5c0a"
    exit: 0
evidence:
  - path: .planning/milestones/reliable-phase-checks/001-plan.md
    sha256: 00d12218c437b1eb7fdb3502cab9e9d9782694c64741cce9a24c67a4a60056d9
  - path: .planning/milestones/reliable-phase-checks/notes/phase-1-spec.md
    sha256: a9134831fee4ab3bc79c3665fbc53813dc60fc82f6ddb0e39b97bdba74c008f9
  - path: .planning/milestones/reliable-phase-checks/notes/phase-1-reach-report.json
    sha256: 566f9839689435633083b8d6b841deef942aa377e1a03786161e90cd567fc2e0
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 3c30b1169eb43255ab162105c7286c83367e5d0b6717b3d6699db1e60c48fd7d
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-1-r1/brief.json
    sha256: 9bd908cd4f904715915d3bf8dab6cbb02f291a1d57bd58bb9004ba9f9d2f4e0a
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-1-r1/diff.patch
    sha256: 987be7cf533974e2ea9ce4f5b6216cbdd90977defe57f47e096455e2547d3bbe
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-1-r1/review.md
    sha256: cb72c4613f5e0e20fbd3462e83d355b91d613deebda444e0843447b9ac9b9f75
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: d0cb52a0168be1d872c2fb9b26507dfef5363515b15a256b4c19f79a5ae247ad
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-1-r1/run.json
    sha256: b8b380220944a5f77ccb21bcf6f28f3934f0792c9280963bfb812a7ad03d32db
  - path: .devtools/reach-evidence.json
    sha256: 27afd0ebccc88ac3f0dd5a42e71e541e7722586d8ee8497d66a850338514329f
---

# Claim

The selected Phase 1 gates exited 0 on implementation commit `58f5c0a12429dfa42da59cfa3feba746e4758bf2`. P1.1 and P1.2 are satisfied for the exercised adopters and host.

## Approved input and implementation

The owner approved the phase 1 spec and corpus in [001-plan](001-plan.md). The corpus was committed first at `6708719` after the first Python 3.11 run exited 1 with four baseline failures. The repairs at `58f5c0a` implement the configurable Python launcher, direct 3.11 startup floor, minimum-version PR smoke, round-trip GND provenance and copied-CI guidance. Both plugin deliveries were rebuilt at 0.1.55. The builder's regular release files and shipped mirrors preserve upstream sync and the trusted replay snapshot. The reuse decision for the builder is `9d210ff97fe540b98b3adc7065fe300b`. The attribution check over both product and test-first commits exited 0.

## Gate output

    239 passed in 147.90s (0:02:27)
    148 passed in 80.90s (0:01:20)
    enforced cumulative: 9 obligations, 0 missing
    cumulative reachability exited 0
    component index exited 0
    search rules: no new findings
    component search exited 0

The generated-plugin and strict index checks were silent at exit 0. The component comparison printed advisory subsystem rereads for release, rule checking and phase status. The direct entry inventory independently observed exit 2 with a minimum-version diagnostic for all 53 entries on both Python 3.9.6 and 3.10.21. With the real pinned GND package, active uvx doctor reported a match and passive doctor reported unknown without invoking the custom command. In disposable adopter copies, the local pin matched, ordinary sync updated a managed CI copy and exited 3 for the edited copy. The pin-only change kept the customized workflow's other bytes.

## Independent review

One reviewer is one reviewer. The authorized Claude Opus round requested changes on the initial implementation bytes. [Review and dispositions](notes/reviews/phase-1-r1/FINDINGS.md). The driver's fixes use reproduced regressions and the final gates above. The review opinion applies to its input hashes. The repaired bytes have local verification evidence. The verbatim report received machine-path normalization through the released helper. The original digest is retained in `run.json`.

## Boundary

The approved GND mismatch is diagnostic, and opaque installations can have unknown provenance. The copied-CI procedure covers the adopter's actual workflow without claiming that local doctor can infer its hosted revision. Hosted CI and plugin publication remain repository operations outside the local evidence. The full suite remains a milestone-close gate.

## Open questions

- The closure sweep retains the Phase 3 owner decision on already hand-advanced waves. No new prerequisite blocks Phase 2.

## Refuted premises

- The original forwarding symlink was unusable in a behind checkout because sync deliberately refuses symlinks in its upstream archive. Use regular shipped files instead. The exact-base and ahead-of-source discovery paths both exercise the fixed form.
- A reduced trusted replay snapshot excludes repository-only docs and CI files. Its build can use the regular shipped mirror, while the full checkout materializes all maintained copies.

## Refactoring review

Reused the existing release builder output and staleness check for the executable and pin. Kept hand-off's custom-path inspection observational and preserved the existing base verifier. No further restructuring was needed for the phase.
