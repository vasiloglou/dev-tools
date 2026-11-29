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
  so there is no third round. The repaired bytes are unreviewed, and nothing is
  committed.
- **Lane:** the evidence lane, as this milestone of six phases (D1), ruled by the owner
  on 2026-11-29.
- **Phase specs:** [notes/phase-1-spec.md](notes/phase-1-spec.md), a draft awaiting its
  own owner gate.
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
- **Pending decisions:** S1 to S7 of the phase 1 spec, at that spec's owner gate.
- **Execution:** `process-phase 1 agent-quality`, with `auto=false`: each spec's owner
  gate and the close stop for the owner. Committing, pushing, the pull request, merging,
  tagging and anything posted to GitHub need the owner.
- **Next action:** `process-phase 1 agent-quality`: complete the draft spec (step 0's
  harvest, the anchor check) and stop at its owner gate, where S1 to S7 are ruled. The
  plan and the plan gate are committed at `c7ca629`. Either ledger's "Repaired at" cells
  still say "uncommitted"; `c7ca629` is the commit that holds those repairs.
- **Records:** [001-plan.md](001-plan.md): the plan gate and the two review rounds.
