---
milestone: prove-experiments
station: phase-4
skill: process-milestone-phase
scope: phase-4
date: 2026-12-14
gates:
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-4 --harness codex --session <private>"
    exit: 0
    output: |
      Private run ID withheld.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_plugin_parity.py -k 'test_fault or challenge_validation' -q"
    exit: 1
    output: |
      35 failed, 1 passed, 327 deselected in 26.81s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k test_fault -q"
    exit: 1
    output: |
      12 failed, 50 passed, 168 deselected in 20.09s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k test_fault -q"
    exit: 0
    output: |
      62 passed, 168 deselected in 23.35s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      ........................................................................ [ 30%]
      ........................................................................ [ 61%]
      ........................................................................ [ 91%]
      ....................                                                     [100%]
      236 passed in 107.16s (0:01:47)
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
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=355890eaac9a9c9c7f2c9dd4b66bbc757b1d9b5c29e3eb906190eab17574daf2
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge -q"
    exit: 0
    output: |
      ..................                                                       [100%]
      18 passed, 145 deselected in 88.71s (0:01:28)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 378d6ef2"
    exit: 0
    output: |
      No output.
  - command: "python ../reach_gate.py phase --target codex/prove-base-378d6ef2 --state .planning/milestones/prove-experiments/notes/phase-4-REACH-START.json --output ../p4reach.json --summary"
    exit: 0
    output: |
      enforced cumulative: 0 obligations, 0 missing
      enforced local: 2 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      version in the tree: 0.2.26
      released: none yet
      a release is due: run `release_plugins.py tag` on main
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base a60f1dfd --strict"
    exit: 0
    output: |
      changed against a60f1dfd (a60f1df): 47 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range aec4429a..HEAD"
    exit: 0
    output: |
      component search exited 0
  - command: "python ../released214/coders/scripts/coders_tool.py check --base a60f1dfd --pending ../phase4-message"
    exit: 0
    output: |
      check: 2 commit(s) checked after a60f1dfd, 0 refused
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-4 --harness codex --session <private> --completed <private>"
    exit: 0
    output: |
      65 observations, 0 unknown rows, 0 trace issues. Private identifiers withheld.
  - command: "phase_tool.py milestone status --name prove-experiments --phase phase-4 --harness codex --format json"
    exit: 1
    output: |
      "code": "MISSING_APPROVAL",
      "message": "missing committed .planning/milestones/prove-experiments/notes/phase-4-approval.json",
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
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/phase-4-REACH-START.json
    sha256: 6a0c6f441ff7a2322e04a90d563d32fcf1681bd7df6cfb13a1ff094ee38bce27
  - path: .planning/milestones/prove-experiments/notes/phase-4-readiness.json
    sha256: ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c
  - path: .planning/milestones/prove-experiments/notes/phase-4-ruling.md
    sha256: 534460b3dbc6cfb9e5ce36053b8defafbe2c8b2e1f57b58da3c17430c5581a4c
  - path: .planning/milestones/prove-experiments/notes/phase-4-spec.md
    sha256: 169b44d01de30240d3f0f86e767114144833ee624480608ea81ff648814258d7
  - path: .planning/milestones/prove-experiments/notes/phase-4-corpus/README.md
    sha256: 642b5393362e1c3dd91cbab5beea5de008f29275e6d0c2dda6b42c01ddbceff6
  - path: .planning/milestones/prove-experiments/notes/phase-4-corpus/answers.json
    sha256: bc52ff8295107824533f61188fb99fb4dab562bd4d47da4c650715db1caf59f7
  - path: .planning/milestones/prove-experiments/notes/phase-4-corpus/controls.json
    sha256: 0b2b1991a542bbac6580392ed926cae835fe152da86799609bc58150497edbf3
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r1/BRIEF.md
    sha256: 12405009614d1ce7089d0f6fd94ecc517d3e5d11b9faa673cb86c1e83fe20ab3
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: cfcca425c6480b1659c0c37ef963c224cf84fb49d73cd69aebc88d67753ee648
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r1/brief.json
    sha256: 8d7d8ba873ce481f0be53f1c366b362eb1085c6d6a1bea1c3a5ffb9ecc79d9be
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r1/diff.patch
    sha256: 6c2c695c71deb9c86181374e8260f61eaff953feb0fec71d36013f1e46caff11
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r1/review.md
    sha256: f20eac90862bd8b42b57629ba3e34d6f35b815b0f02b4ca90e906630aec42aeb
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r1/run.json
    sha256: fed466b9b62d63e22757fcfa5c5e750432fe7976fd788b874d01503c21ef81b3
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r2/BRIEF.md
    sha256: f6142c87bd8b0856e1a630161edf79d72f18617d8283fffdd91e62707fdb2e60
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r2/FINDINGS.md
    sha256: 6a2de35ef92d1a90b1be884ae461555f30e0e28d7b519b02be94bf76d2f70a7b
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r2/brief.json
    sha256: 87d76f2637739f02fb2f64e45a2ba56f3e2190e77bf454181cdb194acc70dcf5
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r2/diff.patch
    sha256: f8efbf6a446abe57f8f07f72d71b19afffa4ededdd47f31b919438b2dbe0bc4b
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r2/review.md
    sha256: bdc31096b97a9419bf0cf6e8841991d84e13c8e2292828ac22e1ea2eecd19447
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r2/run.json
    sha256: 371c2155e9c994370e17c37c74ef5bb953ed96e38e378a6675abf4e82be47044
  - path: .planning/milestones/prove-experiments/evidence/phase-4/reach.json
    sha256: 252dfe3a40be337563ff21ffb00900583d9684ce063c7155f364912d650a0c14
  - path: .planning/milestones/prove-experiments/evidence/phase-4/replay.json
    sha256: 8261594a750793f98e71f20a46abc953ad432444dacbad67864df038fe448dfa
  - path: .planning/milestones/prove-experiments/evidence/phase-4/verification.json
    sha256: 7e99c75b18c2c2e9e188131e4476052e5f1f6c47a308b140eb20181b8577c370
---

# Claim

Phase 4 meets C4 for the seven declared faults. Record 004 and the delegated ruling establish the evidence-lane sequence. The example still reports inadequate_measurement because the C2 gaps remain.

## Gate output (verbatim)

    236 passed in 107.16s (0:01:47)
    18 passed, 145 deselected in 88.71s (0:01:28)
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 2 obligations, 0 missing
    VERDICT: APPROVE

## Decision and evidence

The delegated ruling approved D1–D4 after admission and readiness at a60f1dfd. The initial red gate preceded 2c0695dc. On beast-3 the T1–T7 focused, mutation, installed parity, build, index, reach and range checks exited 0 on the repaired implementation c98e0cc0. The final evidence tree through 480c43e5 also cleared staged and reach checks. The pending coder check exited 0.

Seeds 17 and 29 each yielded 19 cases and 152 observations in under one second without truncation. Each registered trial reused the reference and ignore-branch and exercised six other faults. Each reference had zero mismatches. All seven distinct designated outcomes appeared. Withholding both cross-branch cases left ignore-branch alive, with no retained mismatch. The score fell to 6/7. An unrelated difference earns no credit. The independent complete fixture demonstrates support and product defect, with adequacy taking priority over a candidate error. The replay inventory binds both measurements and lists the withheld case IDs.

One reviewer is one reviewer. Gemini 4 Neon High reported five findings. Twelve tests reproduced problems on 2c0695dc. Three contrasts exposed overly broad substitutes in disposable copies. The repairs at c98e0cc0 protect digest checks, retained scoring, trial isolation, fault contrasts and flat quoted bindings. Gemini approved the diff through 634abafe with zero new findings. Both opinions were by inspection with limited packet coverage. The original briefs and patches retain their whitespace.

The reader gained 173 lines and removed 19. The example gained 99 and removed four. The two test modules gained 314 lines and the parity runner gained 55 and removed two. Regenerated copies are separate. Components cover phase.state, plugins.parity, plugins.release, subsystem.release, subsystem.rule_check and subsystem.phase_status.

Private usage capture exited 0 at entry and completion with 65 observations, 66997 fresh input tokens, 11683138 cache reads, zero cache writes, 25219 output tokens and 1002 reasoning output tokens. Zero unknown rows and trace issues. Identifiers and raw observations remain private.

## Boundary

Native status exited 1 for missing approval JSON. Record 002 governs sequencing. No substitute receipt or attestation. Release status exited 1 for unpublished 0.2.26. No pull request exists. Full CI remains at close. This bounded demonstration gives no credit for unmeasured scope. Promotion and inheritance remain C5 and C6.

## Open questions

Which exact bytes must the approved lock protect so a later replay cannot silently change its expectation or helper? Carry the missing native replay question to close.

## Refuted premises

Withholding an unrelated case need not invalidate every control. A malformed trial binding need not invalidate other trials. A positive example alone cannot distinguish a named fault from a broader substitute. See F2–F4.

## Refactoring review

Executed. Reuse the frozen execution matrix, separate control plan binding and share verdict priority across both cohorts. Extract the installed validation probe. The component search matches for milestone report checks and ignored hand-off inventory serve different formats and cannot verify challenge reports or the release inventory. Keep their existing consumers separate.
