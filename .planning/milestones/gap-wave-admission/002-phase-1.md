---
milestone: gap-wave-admission
station: phase-1
skill: dvtm:process-phase
scope: phase-1
date: 2026-12-11
gates:
  - command: "pytest on original gap-wave regression, before repair"
    exit: 1
  - command: "pytest on omitted-bound-receipt regression, before F1 repair"
    exit: 1
  - command: "pytest tests/test_tools.py -k \"wave or approved_phase or gap_plan or empty_gap_inventory or pinned_excerpt_and_required_search_receipt or plugin_audit_and_synced_audit or normal_adoption or function_rows_and_generated_plugin\" -q --tb=short"
    exit: 0
  - command: "pytest tests/test_plugins.py -k \"scripts_are_copied_byte_for_byte_with_their_mode or phase_tool_in_a_plugin_reads_the_projects_settings\" -q --tb=short"
    exit: 0
  - command: "python devtools/release_plugins.py bump"
    exit: 0
  - command: "python devtools/release_plugins.py status"
    exit: 1
  - command: "python devtools/build_plugins.py --check"
    exit: 0
  - command: "python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "reach_gate.py phase --target origin/main --state notes/reach-start.json --summary --output notes/reach-report.json"
    exit: 0
  - command: "python skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "usage_capture.py check --completed <private run> (each of two implementation turns)"
    exit: 0
  - command: "review_tool.py run phase-1-r1 --reviewer claude --wait"
    exit: 1
  - command: "review_tool.py run phase-1-r2 --reviewer gemini --wait"
    exit: 1
  - command: "review_tool.py run phase-1-r3 --reviewer gemini --wait"
    exit: 0
  - command: "review_tool.py run phase-1-r4 --reviewer gemini --wait"
    exit: 0
  - command: "review_tool.py status notes/reviews/phase-1-r4"
    exit: 0
evidence:
  - path: .planning/milestones/gap-wave-admission/notes/phase-1-spec.md
    sha256: f747f4501c56755c8055a2706d75cca4ae74b35393b82157c191433ff15636a6
  - path: .planning/milestones/gap-wave-admission/notes/phase-1-verification.md
    sha256: 6af2067d606b2cbba781e4ed702eb4cdbc390e86337b395d701c32d5d89bd44e
  - path: .planning/milestones/gap-wave-admission/notes/reach-report.json
    sha256: bcde2cca8a4e053dc1608d5e3c5920757d06e77ac21c8a71f273a775016a2f62
  - path: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r3/review.md
    sha256: ca8107524b70179b6c3099b756751ca3864c5d164a7680e9e8dbd9b5e9258955
  - path: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r3/FINDINGS.md
    sha256: 4eba3798cf21d99d1aad2c2465300f427ba54700bf07c2cea4410d38459efda0
  - path: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r4/review.md
    sha256: 8387bb689ca3b789958a0b135d7515613bb1b92a05bc307900668c5faa0b9e42
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: 721b8aafcd897d6cf9ed41deaa1de8652665d4b831f4065d502b2127962c2511
  - path: tests/test_tools.py
    sha256: 9b3fec47749540caee73245d98ba1de8c126cbc467108b3d4ca65689eb1a7bd1
---

# Claim

The gap-wave regression starts and accepts an approved successor after Verify and replays the boundary. The final focused selection exited 0 across 58 tests. Two plugin delivery tests also exited 0.

## Gate output (verbatim)

    enforced cumulative: 5 obligations, 0 missing
    enforced local: 5 obligations, 0 missing

    VERDICT: APPROVE

The first diff review hit the Claude quota. A concurrent verification-note update invalidated the second round. Round 3 found the omitted receipt. Round 4 approved the repaired Git snapshot. The phase verification note records the before-and-after CLI outcomes and the exact test selections. Release status exited 1 to indicate the prepared version is due for release. Both private capture completion checks exited 0.

## Boundary

The observations cover fixture projects, synced and plugin delivery, and focused gates. The milestone-close CI matrix and publication remain owner-controlled.

## Refuted premises

A receipt absent from the diff can still be missing at the committed boundary. Round 3 F1 and the omitted-bound-receipt regression establish this. The repaired check validates every bound receipt.

## Refactoring review

Settings discovery now serves both the working tree and historical revisions. The boundary reuses the existing plan manifests and accepted search records. Receipt binding is confined to wave_gap_receipts, keeping the ordinary wave path and existing interfaces intact.

## Open questions

None about the reproduced behavior.
