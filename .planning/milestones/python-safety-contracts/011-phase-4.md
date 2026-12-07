---
milestone: python-safety-contracts
station: phase-4
scope: phase-4
skill: process-phase
date: 2026-12-07
gates:
  - command: "uv run --offline --no-project --python 3.13 --with pytest --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -m pytest tests/test_python_contracts.py tests/test_python_safety_workflow.py tests/test_python_safety_workflow_review.py tests/test_reach_gate.py::test_normal_entry_points_refuse_then_accept tests/test_handoff.py::test_commit_doctor_and_passive_takeover tests/test_plugins.py -q"
    exit: 0
  - command: "/Users/nikolaosvasiloglou/.local/bin/python3.13 -B devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B /private/tmp/python-safety-refresh-reach.py 4"
    exit: 0
evidence:
  - path: .planning/milestones/python-safety-contracts/010-phase-4-spec.md
    sha256: 0abd3398e4018aed083c640fc9a4941e4d725924f64e5eb8dd016b7bfadc299f
  - path: .planning/milestones/python-safety-contracts/notes/phase-4-repair.md
    sha256: 432cfe982fd6bed384e4273c2605e6738aad59c40aca991ed3180d37e923f27c
  - path: .planning/milestones/python-safety-contracts/notes/phase-4-reach-report.json
    sha256: d046aa7753cfea1abd87151308cbc18e4bce8d174c1cea703c17d3a084de5264
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-4-r4/review.md
    sha256: a6666ffc8dd6d1cf6c620aea6288e0eae4d0531cc1bcb63c1dabbb42af94a05a
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-4-r4/FINDINGS.md
    sha256: 56c119b76a6ad80003a5882c760f99ab95f90262da4c09797df1389522364b85
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-4-r4/run.json
    sha256: d68c1353cc52523b9c3b4d10f3ee6c98ab913726f2d3846e8e427f89e9a9f391

---

# Phase 4 · Carry protected replay through phase, PR and takeover

## Gate output

The final focused selection reported `58 passed in 49.24s`. The wider 226-case consumer selection was run on the pre-repair integration and exited 0. The final cumulative and local reachability results each reported two obligations and zero missing.

## Review and refactoring

Claude Code independently reproduced a modified candidate runner bypass. The repaired phase tool materializes the authority revision before replay. Raw failure reports point to released workflow guidance. Takeover supplies a replay command from the released launcher when available, retains the selected interpreter and distinguishes an absent checkpoint. The last focused round returned APPROVE. One reviewer is one reviewer.

Reuse exists at the boundaries: phase starts use the existing Git anchor, compare uses the same trusted test replay as PR checks, and takeover separates read-only inspection from replay. Keeping output and runtime checkpoint handling at those boundaries avoids a second verifier.

## Fresh checkout evidence and boundaries

The seeded example is retained at `tests/test_python_safety_workflow.py::test_workflow_recovers_after_rename_without_believing_candidate_report`. It restores the original ref, reports the last observed revision and rejects a fake pass by doing a live replay. An absent report cannot satisfy a gate. The phase tool and PR check agree on the ordinary case; local-only changes have their own declared reach. Scope assumes Git refs and the released launcher are controlled by the project. Python’s process isolation remains an adopter responsibility for hostile product code. Phase 5 owns trial measurements.
