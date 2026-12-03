---
milestone: duplication-audit
station: close review repair
skill: process-milestone
scope: verification
date: 2026-12-03
gates:
  - command: "pytest -q tests/test_tools.py -k 'wave_refuses_moved or solo_wave_refuses' (before repair)"
    exit: 1
  - command: "pytest -q tests/test_tools.py tests/test_sync.py -k 'wave_refuses_moved or solo_wave_refuses or each_example_applies or midimplementation_legacy or parallel_wave_needs or gap_wave_then_legacy'"
    exit: 0
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
evidence:
  - path: .planning/milestones/duplication-audit/evidence/close-restart-before.txt
    sha256: eaeaa9d9e569bf9bdc2b36d3af2b538d23190d6349030504b1b77ef529c21d7b
  - path: .planning/milestones/duplication-audit/evidence/close-repair-tests.txt
    sha256: fd0f13c827ad04d74820cdb9facc9cde8c8564e041a6088ca278afe005863c4c
  - path: .planning/milestones/duplication-audit/notes/close-repair.patch
    sha256: 401d86bb4cb3476c4fda3e0bcea4d56489212da37d50b3d1bb1b0b634a366c43
  - path: .planning/milestones/duplication-audit/notes/reviews/close-r2/review.md
    sha256: fc65e30815b0c33a5ecaf3feeb28f5f32651d43c2c2bc631c6a27232b9f7b623
---

# Claim

Restart preserves an installed integration and refuses to absorb unrelated changes on the phase branch. The phase sync example explicitly declines the milestone skills it does not install.

## Gate output (verbatim)

    .......                                                                  [100%]
    7 passed, 391 deselected in 32.26s

## Boundary

The focused selection covers the close repairs. The local matrix and subsequent independent review have separate results.

## Open questions

The question sweep records the future renderer compatibility obligation.

## Refuted premises

The first adopted wave previously allowed a direct product commit or an installed candidate to become a new admission base. The two reproduced failures are in close-restart-before.txt.
