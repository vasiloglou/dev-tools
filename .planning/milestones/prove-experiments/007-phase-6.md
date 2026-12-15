---
milestone: prove-experiments
station: phase-6
skill: process-milestone-phase
scope: phase-6
date: 2026-12-14
gates:
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-6 --harness codex --session <private>"
    exit: 0
    output: |
      Private run ID withheld.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_plugins.py tests/test_plugin_parity.py -k 'inheritance or prove_lending' -q"
    exit: 1
    output: |
      70 failed, 3 passed, 657 deselected in 25.80s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k inheritance_priority -q"
    exit: 1
    output: |
      4 failed, 328 deselected in 2.58s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k 'inheritance_dimensions or inheritance_absent' -q"
    exit: 1
    output: |
      2 failed, 8 passed, 332 deselected in 3.36s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k 'inheritance_dimensions or inheritance_absent' -q"
    exit: 0
    output: |
      10 passed, 332 deselected in 3.02s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py -k 'test_paired_catalog or test_paired_invocation' -q"
    exit: 1
    output: |
      4 failed, 3 passed, 218 deselected in 1.35s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge or inheritance' -q"
    exit: 1
    output: |
      2 failed, 24 passed, 145 deselected in 147.78s (0:02:27)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      ........................................................................ [ 20%]
      ........................................................................ [ 41%]
      ........................................................................ [ 62%]
      ........................................................................ [ 82%]
      ............................................................             [100%]
      348 passed in 166.65s (0:02:46)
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
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=905aa730fd0fb955b17c100c71b1fdf48eac3e6a83e8e0d0e006add522c41bf7
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py -k 'paired or prove_lending' -q"
    exit: 0
    output: |
      ........................................................................ [ 81%]
      ................                                                         [100%]
      88 passed, 139 deselected in 18.90s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_release_plugins.py tests/test_ci_local.py -k parity -q"
    exit: 0
    output: |
      ............................................................             [100%]
      60 passed, 11 deselected in 304.39s (0:05:04)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge or inheritance' -q"
    exit: 0
    output: |
      ..........................                                               [100%]
      26 passed, 145 deselected in 142.89s (0:02:22)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 378d6ef2"
    exit: 0
    output: |
      No output.
  - command: "python ../reach_gate.py phase --target codex/prove-base-378d6ef2 --state .planning/milestones/prove-experiments/notes/phase-6-REACH-START.json --output ../p6reach.json --summary"
    exit: 0
    output: |
      enforced cumulative: 0 obligations, 0 missing
      enforced local: 6 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      version in the tree: 0.2.28
      released: none yet
      a release is due: run `release_plugins.py tag` on main
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 522f4c4d --strict"
    exit: 0
    output: |
      changed against 522f4c4d (522f4c4): 48 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range 72297ddc..HEAD"
    exit: 0
    output: |
      component search exited 0
  - command: "python ../released214/coders/scripts/coders_tool.py check --base 522f4c4d"
    exit: 0
    output: |
      check: 2 commit(s) checked after 522f4c4d, 0 refused
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-6 --harness codex --session <private> --completed <private>"
    exit: 0
    output: |
      82 observations, 0 unknown rows, 0 trace issues. Private identifiers withheld.
  - command: "phase_tool.py milestone status --name prove-experiments --phase phase-6 --harness codex --format json"
    exit: 1
    output: |
      "code": "MISSING_APPROVAL",
      "message": "missing committed .planning/milestones/prove-experiments/notes/phase-6-approval.json",
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close
  reason: full platform matrix once at close
evidence:
  - path: .planning/milestones/prove-experiments/001-plan.md
    sha256: 480f08f90cac9868831968cf5d870eb3e2b740d2c709b12237d08caa113fdc97
  - path: .planning/milestones/prove-experiments/002-phase-1-override.md
    sha256: f0412a77a11d237563a19c13f0d0e5ae224dee0ffe7b264d65706f6c617f5c7e
  - path: .planning/milestones/prove-experiments/003-phase-2.md
    sha256: 08599a616e1ad4702dfa3022212b070386b0b0e61bfc3a528dede9b261821ead
  - path: .planning/milestones/prove-experiments/004-phase-3.md
    sha256: dd4327fe6a3dae26d977c7cd32ef7f70b7b72d18f22070f221d201e8931fff0c
  - path: .planning/milestones/prove-experiments/005-phase-4.md
    sha256: 4675b4e887000890e6dd7562b73749799b306bb3b722058bdf1e052e855b7070
  - path: .planning/milestones/prove-experiments/006-phase-5.md
    sha256: 7cd5499c9c3f2fedb1d7b76895a08187022ff875166383f3737e7c015a00eac5
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/phase-6-REACH-START.json
    sha256: 98a0bf8b63dee6b7f8ff232c22ad7d14f6767c45ecde39bf0df6d9e9ef02a543
  - path: .planning/milestones/prove-experiments/notes/phase-6-readiness.json
    sha256: ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c
  - path: .planning/milestones/prove-experiments/notes/phase-6-ruling.md
    sha256: b61f8bc9dabc51fab0af41341a755cfa5f4bebf5b82801b29d896a785dd83830
  - path: .planning/milestones/prove-experiments/notes/phase-6-spec.md
    sha256: 9bcd6f74b0e4a22b36178c1082014e03e96df9f5f9de7264b8939171e0d91a21
  - path: .planning/milestones/prove-experiments/notes/phase-6-corpus/README.md
    sha256: ec2bb4ae1b9b99ef6d07d3aed38e08e97922a96cfa0c53f12b14bc5786c67782
  - path: .planning/milestones/prove-experiments/notes/phase-6-corpus/answers.json
    sha256: d00548c8f6ff4b5690e1ee8a71133b9969d6d7f15133d7b2771829a6222fc233
  - path: .planning/milestones/prove-experiments/notes/phase-6-corpus/controls.json
    sha256: 571487e53de5525fc3707a11df4b588820afa5d4b448e28eb26f39f0bdb52d20
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-r1/BRIEF.md
    sha256: be0d9c86ecef9d4eeeb49c6f56862cd4ec83cc49192ac5cc542d0fbd2719ab2f
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-r1/FINDINGS.md
    sha256: 521dc2410f2ccf0d959f09c5fc2e6796311757da7108900b585c6be3564e11ea
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-r1/brief.json
    sha256: 93df2565f85fc189117162ec2726fe39caab41084e6296f857317ef37624b8a7
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-r1/diff.patch
    sha256: 2421e6c58c318c393dca0b8e0f4bd44373d0eebc65c3dc3a0de43f720bd71d81
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-r1/review.md
    sha256: 819a79d71f6fcfab74eececc66c4c964a94faa80249e9249ed53f1a787e244b1
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-r1/run.json
    sha256: af40859f6d56e66d4a423c29b52af57ba83c53423f6c438ec17f323aebd17003
  - path: .planning/milestones/prove-experiments/evidence/phase-6/reach.json
    sha256: 2bb2047c41fd79707386fcd296ae34282ea4ae6be6df6c19623d7386e73b694b
  - path: .planning/milestones/prove-experiments/evidence/phase-6/replay.json
    sha256: 16093c358d0b333b5dc6c32be72754f3d9134348b76406a401075dadf807a1c8
  - path: .planning/milestones/prove-experiments/evidence/phase-6/verification.json
    sha256: 93bc1a74517e557bc6e4b5b2ecc1dfdb3e77b7f727482e636bccabf3b7f0f669
---

# Claim

Phase 6 meets C6. The checker revalidates pinned prior evidence, compares each requested obligation and lists what remains. A changed policy requires focused measurement. Replaying the bounded example preserves its coverage gaps.

## Gate output (verbatim)

    348 passed in 166.65s (0:02:46)
    88 passed, 139 deselected in 18.90s
    26 passed, 145 deselected in 142.89s (0:02:22)
    60 passed, 11 deselected in 304.39s (0:05:04)
    enforced local: 6 obligations, 0 missing
    VERDICT: APPROVE

## Decision and evidence

Record 006 at 522f4c4d precedes the delegated spec at 72297ddc. All 14 bound hashes verified. The tests at 00d4ffcf exposed all twelve corpus controls. Stronger priority assertions checked the reused and remaining IDs. Two unrelated keys exposed overbroad selection. The reader now reserves inheritance_EXP-. Four plugin failures reproduced at the clean phase base. Correct the shared inventory count to 180 and verify current protocol bodies against 378d6ef2 while preserving the original migration test. Two mutations triggered earlier inheritance diagnostics. Check that refusal explicitly. Implementation d05e2731 and evidence 7548b005 cover T1–T7 on beast-3.

Both offline installations ran seeds 17 and 29 without truncation. Each achieved 7/7 designated detections and 6/7 after withholding branch controls. Each locked replay check exited 0. Required inherited checkout exited 1 with reused=0/1 because empty and unsupported variants remained uncovered. The independent corpus includes exact reuse, expanded scope and local completion.

Gemini 4 Neon High approved the shared changes with no findings. The packet was partially truncated. The reviewer did not execute gates. The ledger records a separate four-case probe for local replay proposals. Retain original packet whitespace.

Private Codex entry and completion exited 0 with 82 observations, 113248 fresh input tokens, 11073791 cache reads, zero cache writes, 30521 output tokens and 1386 reasoning output tokens. No unknown rows or trace issues.

## Boundary

Record 002 governs the evidence lane. Native status exited 1 for missing approval JSON. No substitute receipt. Release status exited 1 for unpublished 0.2.28. Full CI belongs to close. The reader cannot authenticate an asserted source revision or the original review.

## Open questions

How will close distinguish demonstrated coverage from the two lending gaps and the native replay limitation in 002?

## Refuted premises

Historical migration bytes had diverged from the later approved protocol. A shared validation mutation can first be detected by the inheritance probe. Neither requires a plan change.

## Refactoring review

Executed. Share obligation parsing and measurement priority. Separate scope comparison from source validation. Reuse one walkthrough for both installations. The component suggestions for milestone_tests.check_reports and handoff.ignored_inventory serve different data and checks.
