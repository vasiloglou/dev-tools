---
milestone: python-safety-contracts
station: phase-5
scope: phase-5
skill: process-phase
date: 2026-12-07
gates:
  - command: "uv run --offline --no-project --python 3.13 --with pytest python examples/python-safety/pilot.py --repo ."
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with pytest python -m pytest tests/test_python_safety_workloads.py tests/test_python_safety_workflow.py::test_workflow_recovers_after_rename_without_believing_candidate_report -q"
    exit: 0
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B /private/tmp/python-safety-refresh-reach.py 5"
    exit: 0
evidence:
  - path: .planning/milestones/python-safety-contracts/012-phase-5-spec.md
    sha256: d68b2f6aa76f9f4573d071f1886ed14bdb4aab19b93c87c54641252a6aac757b
  - path: .planning/milestones/python-safety-contracts/notes/phase-5-pilot.json
    sha256: fdef1bfc33a0c7275747c4fbb586ebfd41f3f3af2d707d8d9ab90f0d3002ec76
  - path: .planning/milestones/python-safety-contracts/notes/phase-5-pilot-summary.md
    sha256: 5a2abcd6d1015f6457dc642183b284a7e9a04a6b70b7181c2135c14ccc375388
  - path: .planning/milestones/python-safety-contracts/notes/phase-5-natural.json
    sha256: ebd1121e4d57a3a9ae0913112bd7c1f7258c70b7fa14388598cbeaf054b84725
  - path: .planning/milestones/python-safety-contracts/notes/phase-5-reach-report.json
    sha256: 043123b40d1e5b8c5bfac3eb17ef99fc3e98c11ece88e76ca985e783c97c80b6
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/FINDINGS.md
    sha256: 257d9df8127928b128d37573c7fee3383b235764af0fba97daf6f28e86cdcdd3
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-5-r2/review.md
    sha256: 0d92673fbe38de1d04fa8a445bdd44b18a9173bce99313e7694cdd66fbd70b2c
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-5-r2/FINDINGS.md
    sha256: 18941cfef06a028784ccfb1bdfbb324df74a8fdf21cb96d7fe6d6ca81e561e92
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-5-r2/run.json
    sha256: 57f3fee055f87268d927aaeb0cebbc74f514f3c834943f74e03cc12b1872e43f

---

# Phase 5 · Measure local adoption, liveness and memory retention

## Observed outcomes

The three focused tests completed successfully. Both projects met the proposed 5-second and 30-second warm-pair targets. The dev-tools medians were 0.032 seconds with no selected case and 1.629 seconds for two cases. The independent fixture medians were 0.028 and 0.343 seconds. Each seeded regression reported a trial violation with exit 0 and a required violation with exit 1. Results include per-pair timings and raw controls. The deadline run reaped its stalled direct child. The registry control distinguished growth from a cap of 20, with process-wide allocation deltas recorded separately.

## Review, refactoring and delegated rollout

Claude Code independently reviewed the pilot. Round 1 found that command runtime was mislabeled as human triage time, and that the registry and workload boundaries needed clarifying. The dated evidence, deterministic journal fixture and example wording now use the demonstrated measurements. The measured pilot uses the existing comparison engine, the workload command has its own focused test, and the report requires no second replay implementation. Round 2 corroborated the repaired claims.

Delegated approval (auto=true) keeps both static rules advisory and makes required replay an adopter decision after trial. It keeps dev-tools self-adoption at pilot scope and publishes runnable workload examples. The Phase 2 holdbacks support an advisory rollout. The two seeded controls and the one already known journal crash provide no field precision or median field triage time. Workload supervision of descendants and whole-process retention remain separate responsibilities. The reviewed summary and artifact digests above bind the decision.
