---
milestone: prove-experiments
station: phase-5
skill: process-milestone-phase
scope: phase-5
date: 2026-12-14
gates:
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-5 --harness codex --session <private>"
    exit: 0
    output: |
      Private run ID withheld.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_plugin_parity.py -k promotion -q"
    exit: 1
    output: |
      23 failed, 1 passed, 393 deselected in 34.19s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge or promotion' -q"
    exit: 1
    output: |
      6 failed, 16 passed, 145 deselected in 119.14s (0:01:59)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k promotion -q"
    exit: 1
    output: |
      6 failed, 22 passed, 230 deselected in 15.04s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k promotion -q"
    exit: 0
    output: |
      28 passed, 230 deselected in 19.01s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k 'promotion_legacy or promotion_other_keys' -q"
    exit: 1
    output: |
      6 failed, 10 passed, 249 deselected in 4.31s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k 'promotion_legacy or promotion_other_keys' -q"
    exit: 0
    output: |
      16 passed, 249 deselected in 5.34s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      ........................................................................ [ 26%]
      ........................................................................ [ 53%]
      ........................................................................ [ 79%]
      .......................................................                  [100%]
      271 passed in 124.51s (0:02:04)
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
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=847e71f91d89197c5f32551cef26532c6d62adfa2d5550729eb1ac8395297470
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k 'testlock or relock or malformed_active_lock' -q"
    exit: 0
    output: |
      .....................                                                    [100%]
      21 passed, 604 deselected in 250.91s (0:04:10)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge or promotion' -q"
    exit: 0
    output: |
      ......................                                                   [100%]
      22 passed, 145 deselected in 110.22s (0:01:50)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 378d6ef2"
    exit: 0
    output: |
      No output.
  - command: "python ../reach_gate.py phase --target codex/prove-base-378d6ef2 --state .planning/milestones/prove-experiments/notes/phase-5-REACH-START.json --output ../p5reach.json --summary"
    exit: 0
    output: |
      enforced cumulative: 0 obligations, 0 missing
      enforced local: 1 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      version in the tree: 0.2.27
      released: none yet
      a release is due: run `release_plugins.py tag` on main
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base f263dcee --strict"
    exit: 0
    output: |
      changed against f263dcee (f263dce): 53 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range 569d9427..HEAD"
    exit: 0
    output: |
      component search exited 0
  - command: "python ../released214/coders/scripts/coders_tool.py check --base f263dcee --pending ../phase5-record"
    exit: 0
    output: |
      check: 4 commit(s) checked after f263dcee, 0 refused
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-5 --harness codex --session <private> --completed <private>"
    exit: 0
    output: |
      102 observations, 0 unknown rows, 0 trace issues. Private identifiers withheld.
  - command: "phase_tool.py milestone status --name prove-experiments --phase phase-5 --harness codex --format json"
    exit: 1
    output: |
      "code": "MISSING_APPROVAL",
      "message": "missing committed .planning/milestones/prove-experiments/notes/phase-5-approval.json",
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
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/phase-5-REACH-START.json
    sha256: 314138c2d93d396f6f02c1e7be3e63cbe51691cc140f16fa7e10356678d77b73
  - path: .planning/milestones/prove-experiments/notes/phase-5-readiness.json
    sha256: ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c
  - path: .planning/milestones/prove-experiments/notes/phase-5-ruling.md
    sha256: 746cc5ba13a05f19f836e6741963328de11c00597f7c3fa6918095ed9c9a54e9
  - path: .planning/milestones/prove-experiments/notes/phase-5-spec.md
    sha256: ff68638647af0dcb6f8754a8d5f297ed1c574375894c073a8261945bf5997289
  - path: .planning/milestones/prove-experiments/notes/phase-5-corpus/README.md
    sha256: 5754ec805853d7dcc52e49538f60d02453bb0062af8961dc081a1b1c73a74e32
  - path: .planning/milestones/prove-experiments/notes/phase-5-corpus/answers.json
    sha256: 12d31746d038200563222f75d871c5503d9aa5057c648255f1bdbb1412ab8f2b
  - path: .planning/milestones/prove-experiments/notes/phase-5-corpus/controls.json
    sha256: 914e9851449615bd510921f409e3969797b02ceae9a599284c8282520e035bdc
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r1/BRIEF.md
    sha256: e0a2c384087bb8c13677c8db3320e7aafaf67548bfbf0ed84dfe377c5324cffa
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r1/FINDINGS.md
    sha256: 964e5b4477e6463b741d214d6054d22e5ae251f8147b812195e93b6f19516974
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r1/brief.json
    sha256: 0bddb4697db3b288e53bd6449cddd48aa681c613e13bd1c17d874fc2a9575118
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r1/diff.patch
    sha256: 03547d624d923980e0a7562e1440d91889895a6a9b92cf649fa31b09ed0470a2
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r1/review.md
    sha256: ee66eb974297c9485071274a2122762dc411f6522dd107737e59e1a59df6b62f
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r1/run.json
    sha256: ec0ccc59ba34b6f4cc09fc0c0588b6ece8b07d318691f100e1f9bb5a5c72431b
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r2/BRIEF.md
    sha256: e0e668254f9a75f09a96085e061f2cf02d5c47b385ad904f0afdca99be1230c0
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r2/FINDINGS.md
    sha256: d8f47a2779330d4ec873aa8f3ca2a7ce5a5a9a319888ba668d8ba20b68cfbf74
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r2/brief.json
    sha256: 27ab012c7955cf7ec76ce3f20a151c500fcf827e404646f685399502fb3b541d
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r2/diff.patch
    sha256: 1de3f0361a0f57d3502bfbf884a702ed3d4699a5b9a0f1d0cbd05b66c28a5476
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r2/review.md
    sha256: aad2cb00dcd554e95aad07aa317f8038ff910ef1db8e2dce538540e7550ef626
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r2/run.json
    sha256: a3bb9c6d4330afb71ad52daf469c2731195f072a7d59667c7c97431d1a8fc1da
  - path: .planning/milestones/prove-experiments/evidence/phase-5/reach.json
    sha256: 854b7106c633c3d3f9fec33c7dba284da8f178d288ab7462b3b1b0957669e499
  - path: .planning/milestones/prove-experiments/evidence/phase-5/replay.json
    sha256: bd6ccbd3a0615c5444d5372a4eb458f3adfc0eaae374a6dfeff4662e26ff22f7
  - path: .planning/milestones/prove-experiments/evidence/phase-5/verification.json
    sha256: c027b95f5986d4b1333f4b8f85d9969e0788892798f417cb0e43a359a01f017a
---

# Claim

Phase 5 meets C5 on the two approved lending trials. An explicitly requested proposal preserves the original discrepancy and its provenance. The same reviewed regression reproduced the error and succeeded on the reference with unchanged test, helper and fixture bytes.

## Gate output (verbatim)

    AssertionError: expected deny, observed allow
    271 passed in 124.51s (0:02:04)
    21 passed, 604 deselected in 250.91s (0:04:10)
    22 passed, 145 deselected in 110.22s (0:01:50)
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 1 obligations, 0 missing
    VERDICT: CHANGES_REQUESTED

## Decision and evidence

Record 005 at f263dcee, the split corpus and delegated D1–D4 ruling at 569d9427 establish the sequence. All 13 bound input hashes verified. The tests at f93b097d exposed missing proposals and probes. The legacy compatibility control retained exit 0. The implementation at 0b844bd7 used the existing Specify and lock procedures. Initial test development corrected two assumptions. An open advisory trial without GND withholds proposals while preserving exit 0. A missing DEC on relock returns NEEDS_DEC and exit 2. Six mutations exposed premature promotion diagnostics. The installed probe now checks execution first.

On beast-3, seeds 17 and 29 each produced two distinct proposal identities for the same reduced facts. The demonstration selected the eligible case transformed to the other desk. Removing a note and an unrelated event preserved the denial. Each original trial remained unchanged. Under the disposable initial Specify ruling the exact fixture inventory and acceptance lock protected checkout.json, p04_helpers.py and test_checkout.py. On both seeds the selected faulty subject exited 1 and the reference exited 0. The contrast rejected constant denial. The retained replay inventory includes each proposal, all three protected hashes and both results. Tests independently changed decisions, input, manifest and dependency links, helper and test, removed and added fixtures and attempted unauthorized rewrites. T1–T7 and applicable gates ran at the approved focused cadence.

One reviewer is one reviewer. Gemini 4 Neon High identified the setting matcher and the missing Specify reference at 0b844bd7. Six regressions including a related legacy setting case reproduced before 8491136b. Round two through bb72e4d0 confirmed the template repair and found a colon inside a quoted key still caused a false selection. Six cases reproduced. The final change at 87cc55e6 recognizes whole quoted keys. The reviewer count fell from two to one. One of one second-round findings concerned the prior repair. The convergence rule and two-round budget ended review. The final repair received all selected gates and no independent approval. Both opinions were by inspection with limited packet coverage. The retained packets preserve original whitespace. Evidence through 4bc6f4e0 includes the final results.

The reader gained 50 lines and removed six. The parity runner gained 36 and removed four. The example gained 92 and tests gained 286, excluding regeneration. Reach covered the legacy check_prove branch. The strict index and staged checks exited 0 after updating the six affected entries and reach evidence. Pending coder check exited 0.

Private entry and completion exited 0 with 102 observations, 79477 fresh input tokens, 12744863 cache reads, zero cache writes, 26524 output tokens and 1936 reasoning output tokens. No unknown rows or trace issues. Identifiers and raw observations remain private.

## Boundary

The owner override in 002 governs sequencing. Native status exited 1 for missing approval JSON. No substitute receipt. Release status exited 1 for unpublished 0.2.27. There is no pull request. Full CI remains at close. A proposal neither grants approval nor changes an existing lock. Trust in the original trial and independent review of the expected decision remain necessary. The C2 gaps still prevent full support. Inheritance belongs to C6.

## Open questions

How will a later phase reuse verified obligations without extending them to a new branch policy? Carry the missing native replay question in 002 to close.

## Refuted premises

Distinct sources can reduce to identical facts. A self-consistent digest cannot prove an edited label agrees with a trusted original. A word boundary cannot identify an exact flat setting. Even a colon can be part of a quoted key.

## Refactoring review

Executed. Project validated rows into proposals separately from verdict calculation. Share setting recognition across legacy and registered methods. Reuse the existing lock, without a second approval mechanism. The component search matches for milestone_tests.check_reports and handoff.ignored_inventory address different schemas and cannot verify these records or the release inventory.
