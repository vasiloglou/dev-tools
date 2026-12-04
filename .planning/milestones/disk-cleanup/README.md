# Milestone: disk-cleanup

A shared skill, `disk-cleanup`, with one script. It says what coding agents have left on
the disk (git worktrees, scratch folders, session history, package caches and build
output), ranks each item by what removing it would lose, and removes only what the owner
approved, judged again at the moment it is removed.

- **Plan:** [notes/disk-cleanup-plan.md](notes/disk-cleanup-plan.md). Written
  2026-12-04 and repaired the same day after review rounds 1 and 2. Approved by the
  owner at the plan gate, 2026-12-04, with D3 to D14 as proposed:
  [001-plan.md](001-plan.md).
- **Plan review:** two rounds (Codex), `notes/reviews/plan-r1` and `plan-r2`, both
  `CHANGES_REQUESTED`: 13 findings (8 blocking), then 15 (4 blocking by the ledger).
  Every finding but one was reproduced; 27 are repaired and one is a stated boundary.
  8 of round 2's 15 attacked text that round 1's repairs wrote, which is the stop rule,
  and the budget was two rounds: no third round is run. The repaired plan and spec are
  unreviewed, and were approved as such; phase 1's code, tests and diff review are the
  next instrument.
- **Owner rulings so far:** the lane (a milestone), the scope (all four kinds) and the
  plan with D3 to D14, all on 2026-12-04. `auto=false`.
- **Phase specs:** [notes/phase-1-spec.md](notes/phase-1-spec.md), a draft that waits for
  its own owner gate. The plan gate does not approve it.
- **Phases:**
  1. The scan, and a skill that reports. Nothing is removed by the script.
  2. The removal, the site's page and one rehearsal on the owner's machine.
  3. Close.
- **Pending decisions:** P1-D1 to P1-D6 in section 7 of the phase 1 spec. Round 1
  changed the proposal of P1-D5 and added P1-D6; round 2 changed P1-D6.
- **Next action:** `process-phase` for phase 1, whose first stop is the spec's owner
  gate. No code is written before it. The branch takes `main` first.
