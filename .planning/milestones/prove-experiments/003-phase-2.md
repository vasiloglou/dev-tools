---
milestone: prove-experiments
station: phase-2
skill: process-milestone-phase
scope: phase-2
date: 2026-12-14
gates:
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-2 --harness codex --session <private>"
    exit: 0
    output: |
      Private run ID withheld.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_plugin_parity.py -k challenge -q"
    exit: 1
    output: |
      6 failed, 1 passed, 226 deselected in 45.12s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k challenge_files -q"
    exit: 1
    output: |
      21 failed, 88 deselected in 9.35s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k 'challenge_sidecar or challenge_grouping or challenge_mixed_methods or challenge_conflict' -q"
    exit: 1
    output: |
      15 failed, 114 deselected in 3.81s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge_valid_manifest' -q"
    exit: 1
    output: |
      2 failed, 147 deselected in 16.05s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      ........................................................................ [ 53%]
      ...............................................................          [100%]
      135 passed in 75.55s (0:01:15)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=20fd558add2b0a2d8cf4fcc05201c7a0b72279c3fb1df50b2d9ad6b862da25cb
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge -q"
    exit: 0
    output: |
      ....                                                                     [100%]
      4 passed, 145 deselected in 19.34s
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 378d6ef2"
    exit: 0
    output: |
      No output.
  - command: "python ../reach_gate.py phase --target codex/prove-base-378d6ef2 --state .planning/milestones/prove-experiments/notes/phase-2-REACH-START.json --output ../p2reach.json --summary"
    exit: 0
    output: |
      enforced cumulative: 0 obligations, 0 missing
      enforced local: 1 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      version in the tree: 0.2.24
      released: none yet
      a release is due: run `release_plugins.py tag` on main
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 5e30a9db --strict"
    exit: 0
    output: |
      changed against 5e30a9db (5e30a9d): 64 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range aed3a2ef..HEAD"
    exit: 0
    output: |
      component search exited 0
  - command: "python ../released214/coders/scripts/coders_tool.py check --base 5e30a9db --pending ../phase2-message"
    exit: 0
    output: |
      check: 2 commit(s) checked after 5e30a9db, 0 refused
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-2 --harness codex --session <private> --completed <private>"
    exit: 0
    output: |
      115 observations, 0 unknown rows, 0 trace issues. Private identifiers withheld.
  - command: "phase_tool.py milestone status --name prove-experiments --phase phase-2 --harness codex --format json"
    exit: 1
    output: |
      "code": "MISSING_APPROVAL",
      "message": "missing committed .planning/milestones/prove-experiments/notes/phase-2-approval.json",
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close
  reason: full platform matrix once at close
evidence:
  - path: .planning/milestones/prove-experiments/001-plan.md
    sha256: 480f08f90cac9868831968cf5d870eb3e2b740d2c709b12237d08caa113fdc97
  - path: .planning/milestones/prove-experiments/002-phase-1-override.md
    sha256: f0412a77a11d237563a19c13f0d0e5ae224dee0ffe7b264d65706f6c617f5c7e
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/phase-2-REACH-START.json
    sha256: a1cfd02d21791c97d24e11b5a096f044faccec3f94e3581ff17f0ef5debc5e62
  - path: .planning/milestones/prove-experiments/notes/phase-2-readiness.json
    sha256: ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c
  - path: .planning/milestones/prove-experiments/notes/phase-2-ruling.md
    sha256: f28d71cfe9fc57dcf3168b544b020f1b9cd3bcf2a6844183317e03cd1649a83f
  - path: .planning/milestones/prove-experiments/notes/phase-2-spec.md
    sha256: 44b130b606548ed8e455d19ac999e56078f556ebd9e6400a6c0b2737fbdc5e1c
  - path: .planning/milestones/prove-experiments/notes/phase-2-corpus/README.md
    sha256: bd8b5cc6d43328358f3a7985e383f675ad54a0d68ea518f2d4c089d297513cd6
  - path: .planning/milestones/prove-experiments/notes/phase-2-corpus/answers.json
    sha256: 33d9acd3a56fa78096feb1df2e249bc3951d7986d3c5839ca919ba90a76fff15
  - path: .planning/milestones/prove-experiments/notes/phase-2-corpus/inputs.json
    sha256: 0c699d77f4c2fc29862e44f2fdb35825037b5257880fe3412e999a158de96e80
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 0aeaf2b0cd091a586f3c5517f3e33d132926f84aede5d401406b8e7f68e57fde
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 95a2ca76a6193d44b23eae0dcdab2241a5cefaa07ca7662adc1adbee92ebe95d
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r1/brief.json
    sha256: eb3d67509b744150654c1d2a1e481ea4b361f4ad316b573bf391fd00f77ab5c7
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r1/diff.patch
    sha256: 7b248e67828e715c32cf2246b0890b1f870d481edbf0f5dc29a8cfd65d40e4f4
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r1/review.md
    sha256: e278d4d1998b51451afbeb5814df8051f09b4b9acaee7f5de93605d46afbbd24
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r1/run.json
    sha256: d72db44cddff9a612f674c6af496e43ead80d2c8efc01d97f4c64a894c15157a
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r2/BRIEF.md
    sha256: 7681855a4d165b90cec836d20674e27a9337811581315042656dd2f8e9688c0f
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: f3b4d56ccbd8d3fe99ff4c748873ea50a452162f41076e5536d19a84e81d3524
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r2/brief.json
    sha256: 58a1b3ef5032f713e21afa1400e596bf91e497a168d2d0594507ab8133cccf07
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r2/diff.patch
    sha256: e0fe64c3c17d1227ef85cebf0d946af94cb03115eac6f022179f1ff2cd16018a
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r2/review.md
    sha256: 18101f5526208e56e16d75c31ad5efa0db696ffb32228ddf96ac3ff51ecd55b9
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r2/run.json
    sha256: 590dea5ece03cdc4b8e8fd009f7fc50d9e2eba9b3526d877d8b4e82bbbb3acb3
  - path: .planning/milestones/prove-experiments/evidence/phase-2/reach.json
    sha256: 9071c9a7fd07d7338c63e468cb2445a4c0a6146aae9af8deafda66e1af5246d5
  - path: .planning/milestones/prove-experiments/evidence/phase-2/replay.json
    sha256: 1f251ce4cffad2781f0de6efbb69ad98db1aae37defcc14d33da5bfd030e8a31
  - path: .planning/milestones/prove-experiments/evidence/phase-2/verification.json
    sha256: af46b43f9527fef92b6ef76e2ed294819d7a6e3b0249c59141a64cc5a9586acd
---

# Claim

The phase 2 focused gates exited 0 for C2 at 1e52b20a. The evidence lane records generation and replay under the delegated ruling and the sequencing decision in 002-phase-1-override.md.

## Gate output (verbatim)

    135 passed in 75.55s (0:01:15)
    4 passed, 145 deselected in 19.34s
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 1 obligations, 0 missing
    VERDICT: APPROVE

## Decision and evidence

The owner delegated phase 2 under auto=true. The approved spec and ruling bind D1–D4. T1–T6 exercised the public command, example and synced readers. T7 exercised both installed layouts. Initial missing behavior and all five reproduced findings are recorded separately from the final exits. A swapped-answer fixture first stopped on its missing directory. Creating that directory let the test reach the anchor check. The second parity mutation exposed that the inner probe returned a discrepancy without refusing it. Both layers now check the frozen result.

Two kept trials, EXP-001-trial and EXP-002-trial, used seeds 17 and 29 with GND 0.7.1. Each produced eleven authored cases and two generated cases in under half a second. Every manifest, challenge report, input and answer hash matched its independent replay. The hash inventory is in evidence/phase-2/replay.json. Full trial directories and private usage records stay outside Git. The replay gate can regenerate the cases. Each trial reports 13/15 variants and zero executions. Empty and unsupported variants remain uncovered.

Gemini 4 Neon High found five issues at ecddd4c7. All reproduced before repair. The repair at 1e52b20a corrected the sidecar checks, per-copy grouping, mixed methods, installed probes and overwrite handling. The second review at 9f4f4d2d confirmed all five repairs and returned no findings. One reviewer is one reviewer. The reviewer inspected text and could not run tests or inspect every generated copy due to packet truncation. The remote gates directly checked those deliveries. The retained patch and brief preserve diff context whitespace.

The component changes cover phase.state, plugins.parity, plugins.release, subsystem.release, subsystem.rule_check and subsystem.phase_status. The index originally required six rereads. All six entries now describe the changed behavior. The replays in .devtools/reach-evidence.json discharge the changed digest branch for the build root. The focused tests check its actual behavior. The phase reader gained 153 lines and removed one. The tests gained 320 lines, the generator 168 and the parity runner 47 with four removed. Generated deliveries are separate.

The completed implementation capture exited 0 with 115 observations, 105692 fresh input tokens, 9147144 cache reads, zero cache writes, 33102 output tokens and 1620 reasoning output tokens. No unknown rows or trace issues were reported. The pending coder check exited 0. The record commit is checked separately after commit.

## Boundary

Native status exited 1 because the manual dependency decision supplies no native approval JSON. No native receipt or verifier change is claimed. Release status exited 1 for a local version awaiting publication. No publication was authorized. No pull request exists for this branch. The full suite remains due at milestone close.

Generation cannot establish product support, application execution, independent authorship or protection against coordinated replacement of every file. Application labels and GND constraint labels have separate meanings. The generator expects integer seeds. The CLI and evidence reader enforce that contract. The subject, transformations, reductions and later fault controls are outside this phase.

## Open questions

How should phase 3 preserve a branch-specific discrepancy while shrinking the input? Carry the missing native replay question from record 002 to close.

## Refuted premises

The initial implementation assumed a single copy when checking branch uniqueness. The phase-2-r1 ledger F2 and five grouping regressions disprove that premise. The installed probe initially observed only invalid evidence. F4 showed that it missed a mutation rejecting all valid reports. Both ledger and repair review digests appear above.

## Refactoring review

Executed. Extracted the installed challenge probe, retaining the paired-control fixture and registration setup. Reused trial_facts method keys. The milestone test report reader judges pytest calls and cannot verify a challenge manifest. The release pin edit preserved the existing inventory checks. No additional refactor deferred.
