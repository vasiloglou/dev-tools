---
milestone: auto-workflow-gates
station: close
scope: close
skill: process-milestone
date: 2026-12-06
gates:
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "uv run --offline --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_coders.py -q"
    exit: 0
  - command: "python3 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/auto-workflow-gates/notes/phase-1-start.json --summary"
    exit: 0
  - command: "python3 skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "python3 skills/commit-checks/scripts/check.py --range 2ea1e2f..HEAD"
    exit: 0
  - command: "python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base 2ea1e2f"
    exit: 0
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --trials --require"
    exit: 0
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --branches --require"
    exit: 0
  - command: "uv run --offline --no-project --with pytest python -m pytest tests -q -rs"
    exit: 0
  - command: "python3 plugins/dvt-milestone/skills/process-phase/scripts/review_tool.py status .planning/milestones/auto-workflow-gates/notes/reviews"
    exit: 0
evidence:
  - path: .planning/milestones/auto-workflow-gates/001-plan.md
    sha256: 61b0dd71e53d93772094e7a00824dff9aafd270f2782115056533fd992196940
  - path: .planning/milestones/auto-workflow-gates/002-phase-1.md
    sha256: 75d715c42a2f44c4b0833bcbabc88cd33f5e53e6568c10ea6470dbd0d86ec407
  - path: .planning/milestones/auto-workflow-gates/notes/auto-workflow-gates-plan.md
    sha256: f7c2bcab85a383ef006ce351c0b831a4eeaa8cfd9df3a7e76e6fe8c487767c18
  - path: .planning/milestones/auto-workflow-gates/notes/phase-1-spec.md
    sha256: ec1ff79917461bd625a3229917f36f37401f22d229026a82a5326ad5e8c516a0
  - path: .planning/milestones/auto-workflow-gates/notes/auto-intake.md
    sha256: d7282c4d6d7036c044b7b684f5ac26500f11446a056b70fe22d9ba5997eabe68
  - path: .planning/milestones/auto-workflow-gates/notes/attribution.md
    sha256: 804cf90ef2249144366a5f5d0921d57849f70102eede0ea11dbb97e293077fb6
  - path: .planning/milestones/auto-workflow-gates/notes/close-sweep.md
    sha256: da645afef14270a482bd426f71cb4398e8794843920fc53d423d18c566d72916
  - path: .planning/milestones/auto-workflow-gates/notes/close-gates.md
    sha256: 9bd88c4b4ebd9ad51bfe9c42f05a6c996df1ce93d27d3f9a243643f49c6d4d0a
  - path: .planning/milestones/auto-workflow-gates/notes/reviews/close-r2/review.md
    sha256: 2230c633d2ccef4c7ae5535003537a6d774e64a7bd7c17277d4433a3bc05cee2
  - path: .planning/milestones/auto-workflow-gates/notes/reviews/close-r2/FINDINGS.md
    sha256: d58b9d9d0f016a4087c837a61f7d621cafc2c779e2bfe11690fdd897c42f6759
---

# Delegated local close

December 6, 2026. Delegated approval (auto=true) under the owner's instruction “Use Claude and run through local milestone close.” One phase completed. The local dvt-milestone 0.1.52 instructions implement scoped intake and delegated workflow gates for both coordinator and direct phase. The manual path retains owner review. No remote release action belongs to this milestone.

## Gate output

    129 passed in 56.77s
    1232 passed, 3 skipped in 810.96s (0:13:30)
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing
    check: 3 commit(s) checked after 2ea1e2f, 0 refused

Claude independently reproduced 1,232 passing tests and three skips in a fresh clone, approved local close, and the review helper exited 0 across the retained rounds. The first close review caught malformed findings tables and missing coder trailers. The attribution map preserves the reviewed trees; record 002's earlier ledger digest refers to its historical version. The final close-gates table supplements the phase record.

## Boundaries and residuals

One reviewer is one reviewer. The scenario checks are readings of delivered instructions; they do not measure live assistant adherence or waive external permissions. An unavailable mandatory review blocks the affected gate. A new chat without verifiable external permission continues local-only. When switching from manual to auto, providing the desired external choices explicitly avoids the safe local-only fallback.

The phase took one extra hardening round. Earlier review SHAs are preserved by a local snapshot ref with corresponding reachable tree IDs in the attribution map; publication would need to preserve that provenance. The independent review found no blocking residual.
