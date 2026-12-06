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
- **Phase specs:** [notes/phase-1-spec.md](notes/phase-1-spec.md), approved by the owner
  2026-12-04 with P1-D1 to P1-D6 as proposed; amended after the gate by the owner's ruling
  on F1 (its I12).
- **Phases:**
  1. The scan, and a skill that reports. Nothing is removed by the script. Done:
     [002-phase-1.md](002-phase-1.md). Review round `phase-1-r1`: 14 findings, all
     reproduced and fixed at `ebe8623`; the repairs are unreviewed.
  2. The removal, the site's page and one rehearsal on the owner's machine. Done:
     [003-phase-2.md](003-phase-2.md). Spec
     [notes/phase-2-spec.md](notes/phase-2-spec.md), approved by the owner 2026-12-04
     with P2-D1 to P2-D4 as proposed. Review round `phase-2-r1`: 12 findings, all
     reproduced and fixed at `ac7495b`; the repairs are unreviewed. The rehearsal removed
     one `safe` group of two cache rows, on the owner's approval of that group.
  3. Close. Done: [004-close.md](004-close.md), ruled by the owner 2026-12-05. Close
     review rounds `close-r1` (10 findings) and `close-r2` (8), repaired at `bf60fc4`
     and `3c5b2aa`; no third round (the stop rule); the repairs are unreviewed. The plan
     carries the close amendments A1 to A5.
- **Next action:** none in this milestone. The owner merges #76 and #77, then tags
  0.1.34 with `release_plugins.py tag`. Q2 and Q4 are carried to the owner.
