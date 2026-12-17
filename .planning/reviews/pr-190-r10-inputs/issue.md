## What’s missing

The [milestone coordinator](https://github.com/vasiloglou/dev-tools/blob/31a88c748421527cfab973edaedd1bf3bc7d737a/skills/milestone/process-milestone/SKILL.md) stops after one named milestone. Today the owner has to track which milestones are ready, start separate runs, relay changes to shared interfaces and decide when work can resume.

Add `/dvtm:process-roadmap` so the owner can select a set of milestones, preview their dependencies and authorize bounded parallel execution. Keep `process-milestone` responsible for each milestone’s phases, reviews, evidence and close.

## First use case

Use the [GND derivation backends roadmap](https://github.com/vasiloglou/gnd-public/blob/b6e27ecb196ba81c736c9bd147e566d544991f79/.gnd-planning/PROJECT.md#derivation-backends) from [gnd-public issue 443](https://github.com/vasiloglou/gnd-public/issues/443) as a test fixture. The numbers below are GND milestone IDs.

| Milestone | Earliest implementation |
| --- | --- |
| 26 · Prepared Python derivations | First, once its own gates permit |
| 27 · Backend contract and differential tests | After 26 supplies the prepared query and reference cases |
| 28 · DuckDB, 29 · PyRel, 30 · Soufflé | In parallel against the same verified contract from 27 |
| 31 · Constraints and remaining rules | Phases 1 and 2 can proceed in order after 27 and 28. Phase 3 also needs the support decisions from 29 and 30. |

The key test is whether DuckDB finishing early lets 31 begin while PyRel and Soufflé are still running. A barrier after every group of milestones would lose that opportunity.

## Acceptance criteria

- [ ] Provide a read-only preview from explicit, machine-readable dependencies. Show the selected milestones, ready work, outstanding owner gates, blocked phases and missing evidence. Reject cycles and unknown prerequisites before starting workers.
- [ ] On explicit authorization, dispatch ready milestones through the existing workflow up to the chosen worker limit. Give each worker a separate worktree, branch and usage capture. Detect overlapping edits to shared files and coordinate ownership before dispatch.
- [ ] Keep delegation, budgets, independent reviews and close rulings scoped to each milestone. Default to `auto=false`. Scheduling grants no additional approval, spending, publication or merge authority.
- [ ] Track which contract revision each worker used. When it changes, notify affected workers and require them to recheck their inputs before accepting results. Allow unrelated work to continue.
- [ ] Show progress and blockers per milestone. On interruption or takeover, reconcile active workers and committed evidence before resuming. Never launch a second copy of an active or completed run.
- [ ] Demonstrate the example with deterministic tests for parallel dispatch, worker limits, the phase 3 dependency, a failed worker, a changed contract and restart. Include a usage example and keep existing single-milestone invocations working.

## Prior work

Build on native agent coordination and the measured phase progression in #145. The GPTSwarm-inspired [routing trial](https://github.com/vasiloglou/dev-tools/blob/31a88c748421527cfab973edaedd1bf3bc7d737a/.planning/milestones/dependency-update-routing/README.md) associated with #112 was inconclusive and the pilot was retired. Keep the first implementation usable with ordinary coordinator messages and verified artifacts.

