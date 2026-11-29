# Milestone: agent-quality

A project can say which coding agent wrote each component, how many of its lines were
repaired or rewritten, and how its coding rounds went; dev-tools asks, on a cadence,
whether the agents it runs are still the ones to run; and secondary coders can be tried
on the same task as the primary.

- **Plan:** [notes/agent-quality-plan.md](notes/agent-quality-plan.md), approved by the
  owner at the plan gate on 2026-11-29, with every open decision as proposed.
- **Plan review:** two rounds (Codex), `notes/reviews/plan-r1` and `plan-r2`, each chosen
  by the owner on 2026-11-29. r1: 15 findings, all reproduced and repaired. r2: 17
  findings, all reproduced, 15 repaired and 2 deferred (to the phase 1 spec's S7 and to
  phase 2's spec). The stop rule fired on r2 (14 of 17 findings attacked r1's repairs),
  so there is no third round. At the plan gate, the repairs from round 2 had yet to receive independent review.
  Record 001 identifies the committed plan.
- **Lane:** the evidence lane, as this milestone of six phases (D1), ruled by the owner
  on 2026-11-29.
- **Phase 1 spec:** [approved spec](notes/phase-1-spec.md) and [delegated gate](notes/phase-1-gate.md).
- **Phases:**
  1. A commit names its coder: the `Coded-By` trailer, a check that refuses a commit
     without one, and lines by coder and component.
  2. Repairs and rewrites, from history: the report.
  3. The question about the agents: versions and models, asked on a cadence.
  4. Implement's rounds are data: rounds and refusals by coder (phase workflow).
  5. Secondary coders can code a task: `qwen` and `kimi` in the pool, each proven on one
     real brief.
  6. Trials: the same brief to a secondary coder, scored and never merged.
  7. Close.
- **Ruled by the owner, 2026-11-29:** D1 to D19 of the plan, as proposed.
- **Execution, 2026-11-29.** The owner invoked `process-milestone agent-quality auto=true` and authorized local milestone commits and Claude Code subscription reviews.
- **Paid run approvals.** On 2026-11-29 the owner separately authorized each phase’s provider use in the milestone conversation.
  - Phase 5: “Authorize one paid phase 5 prove run each for qwen/deepseek-v4-pro, qwen/qwen4-max, qwen/glm-5.2, kimi, and gemini. Proceed with phase 5.”
  - Phase 6: “Authorize one paid phase 6 trial for qwen/qwen4-max. Proceed with phase 6.”
- **Readiness.** Phase 1 is recorded in [002-phase-1.md](002-phase-1.md). The full repository gate exited 0 with 670 passed and 3 skipped. Phase 2 is recorded in [003-phase-2.md](003-phase-2.md). Its full gate exited 0 with 680 passed and 3 skipped. Phase 3 is recorded in [004-phase-3.md](004-phase-3.md). Its final full gate exited 0 with 686 passed and 3 skipped. Phase 4 is recorded in [005-phase-4.md](005-phase-4.md). Its final full gate exited 0 with 692 passed and 3 skipped. Phase 5 is recorded in [006-phase-5.md](006-phase-5.md). The full gate exited 0 with 696 passed and 3 skipped. All five authorized working trees passed scope and task tests. Four CLIs exited 0 and Gemini reached the supervisor timeout. Phase 6 is recorded in [007-phase-6.md](007-phase-6.md). The single authorized qwen/qwen4-max trial completed both gates in one round and retained the primary state. The final full gate exited 0 with 712 passed and 3 filesystem skips on CI-pinned GND. The [close record](008-close.md) gives the delegated ruling, and the [close sweep](notes/close-sweep.md) assigns the remaining owner actions.
- **Records:** [001-plan.md](001-plan.md): the plan gate and the two review rounds.
