---
milestone: structured-prove-parsing
station: phase-3
skill: process-milestone-phase
scope: phase-3
date: 2026-12-15
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      407 passed in 127.98s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k prove_parser_contract -q"
    exit: 0
    output: |
      6 passed, 395 deselected in 3.17s
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No generated differences.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No index differences.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=8fbc9abd7f13930f974ced1777eaf2deca4836540bfb425a71533150fba0a7dc
  - command: "python -I skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/structured-prove-parsing/notes/phase-3-REACH-START.json --summary"
    exit: 0
    output: |
      enforced cumulative: 25 obligations, 0 missing
      enforced local: 9 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base c979bb6e450f98de79e10397119b49c4aa6adf5c --strict"
    exit: 0
    output: |
      27 file(s) differ, 0 to fix, 0 warnings, 3 to reread
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_wave_accept_alternate_review_receipt_override_and_replay -q"
    exit: 0
    output: |
      1 passed in 49.90s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py::test_parity_upgrade_sync tests/test_tools.py::test_pre_trial_sync_upgrades_and_runs_a_plain_trial_without_gnd -q"
    exit: 0
    output: |
      14 passed in 136.58s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py -q"
    exit: 0
    output: |
      323 passed in 1350.99s on db759d2b
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_phase_trials.py -q -k \"prove_numeric_and_advisory or prove_parser_contract\""
    exit: 0
    output: |
      10 passed in 45.57s
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: |
      Merge-base exports retained.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 0
    output: |
      299 file(s) differ, 0 to fix, 0 warnings, 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: |
      83 commits through c7c44a82. Cumulative reachability exited 0.
evidence:
  - path: .planning/milestones/structured-prove-parsing/notes/phase-3-REACH-START.json
    sha256: a502eb5c041dcdeefc6b2b57e9506294ee483fc4c0671cb29cbb20ebb34933d0
  - path: .planning/milestones/structured-prove-parsing/notes/phase-3-readiness.json
    sha256: e40bc8d8d5bf8dafb44a70faa9cb69a1873ff2749b8f6401969a88ee7f6e26ab
  - path: .planning/milestones/structured-prove-parsing/notes/phase-3-ruling.md
    sha256: 9e93173d991b4152241e673d89e0e0ad624f82bb272977c8d4b753da4b8524b1
  - path: .planning/milestones/structured-prove-parsing/notes/phase-3-spec.md
    sha256: b9f32754eda8b616c162335723de44d2271fc66bbd493c1d77cef45a9442f4cf
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 9b31b93269a1c4b6a4f11a45531d480b17a0a5cecfad4a795a58adda8cc08b9f
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 0d2f4de4483179429864644ddfd411e5d1d9d699a9d841d86861f15c95a2e4cb
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r1/brief.json
    sha256: 4bbce13b869f9e03e775c7b394bbc0ed466f6e6e3d369266c5f8137b2d8ca95f
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r1/diff.patch
    sha256: 5fdce3bf59f795bd4d01e6857d7d03a1987191de6699a2f79b674ad0ce924a82
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r1/review.md
    sha256: 315b4bc47c0c3cc2e95218f3e2075201b49466a773450eb7bc0802421f290040
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r1/run.json
    sha256: 414464565bd1252be841b37c6930d9c20b58da96993205ad88c0505efbe41314
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r2/BRIEF.md
    sha256: 503160e4defa5448544be94c4e08b8346612f2bdbfd1b5c88788b384f85fa2d0
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: 423424a9d7bcaa5830dc58a11cfa06321e2b0e7272f06516253d20aff7eddb3f
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r2/brief.json
    sha256: e8427227598da3777b7b8f3f88bb1aa996a113c9dda23f0aa06f9180413668fe
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r2/diff.patch
    sha256: 84cdca87ffbc8df3795a8ed905fb9afaf452d77886df6b48b75caaa967955b5e
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r2/review.md
    sha256: c2bdcdab6000bb80ac5bedba5598eb3b055a0746a78ce8f6ef891d01883a7a00
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r2/run.json
    sha256: 479024060cbfce3d2d5cd034258dfa7a47a12f22f9c142fed397198c52272b9c
---

# Phase 3 — Prove validators and distribution

## Outcome

The approved scalar cases now use explicit readers for Prove phase arguments and prior phases, trial branches, register rows, pins, revisions, event deletion and the fictional lending adapter. Both installed providers rejected independent mutations of the displayed numerator and of advisory inheritance after accepting both mutations on the prior revision. Inheritance checks cover unchanged, expanded and damaged requests. The supported and product-defect cases require one detection. The inadequate case requires zero. The canonical phase script added 73 lines. The adapter and probe added 16 more. Two test files added 136 lines. Proposed plugin version 0.2.43.

## Verification

Candidate c7c44a828e64bd67becdd941992088e215414d91 against 29d98faf. The 323 mutation and release cases ran against the first candidate db759d2b with the new probe logic. The repair changed the phase reader, tests, guidance, generated files and pins. Both provider mutations and six parser contract cases ran again on the repaired tree, all ten exited 0. All four generated layouts exercised 40 visible-method cases each. Both offline lending walkthroughs reproduced inadequate measurement, 6/7 when withheld and the expected defective subject refusal. Empty and unsupported variants remain uncovered. No release, new GND dependency, approval of the demo fixture or changes to inheritance policy.

The full proposed range uses origin/main. An exploratory comparison against the intermediate db759d2b instead exited 1 because six reach IDs were relative to that different base. Phase-local and cumulative checks use their original registered bases. No baseline was changed to satisfy that diagnostic.

## Review and measurement

Gemini 4 Neon High reviewed db759d2b and c7c44a82 via agy. Five round-one findings led to scoped fixes. Round two saw the end of the focused material and reported no findings. The original packets include generated mirrors beyond the visible window. Builds, parity and direct entry-point tests verify those copies. The owner waived usage gates. No phase-specific accounting or native attestation is claimed.

## Refactoring review

Refactors EXECUTED. Reuse the pin digest reader and phase normalization. The cleanup ID matcher does not parse ordered phases. Preserve the distinction between trial register IDs and the broader planning exception grammar. Facts return registered methods, while evidence checks make judgments. The release check verifies committed files and has a different contract from hand-off inventory. The parser audit follows function globals, nested functions, comprehension dependencies and defaults. It excludes general planning, Git, path rendering, external rule judgments and JSON internals. The current readers use no dynamic parser loading. This regression check does not prove arbitrary future dynamic dispatch safe. Class scopes and decorator dependencies would need explicit review if introduced.

## Boundary

The owner retains merge and release. No content was sent to a public reviewer thread. The milestone close owns the complete suite and final GitHub status.

## Open questions

None.

## Refuted premises

Checking just the verdict does not establish the displayed detection count. Required inheritance cannot establish advisory output. Unicode line separators can manufacture an apparent register row when splitlines is used.
