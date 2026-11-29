# Milestone: held-by-checks

The four issues open on 2026-11-28 (39, 40, 54, 55), and the owner's request that the
prove step organize a phase's trials. Each is addressed by a check with an exit code.
From phase 2 on, a check is a rule in data that GND judges over facts the scripts gather,
and a trial is a GND experiment (the owner's direction of 2026-11-29).

- **Plan:** [notes/held-by-checks-plan.md](notes/held-by-checks-plan.md). Approved by the
  owner at the plan gate on 2026-11-29, every decision as proposed: record
  [001-plan.md](001-plan.md).
- **Plan review:** three rounds, `notes/reviews/plan-r1`, `plan-r2` and `plan-r3` (Codex,
  read-only); the third on the owner's word, over the amendment for GND. All three:
  changes requested, with 20, 17 and 16 findings, all
  reproduced and answered in each round's `FINDINGS.md`. The plan and the phase 1 spec
  were amended after each, so the bytes as they stand are unreviewed. Round 3 found no
  check that GND's rule language cannot express; its findings were about the contracts
  around the rules.
- **Trials behind the amendment:** three, at no cost, with GND 0.5.1 and again with 0.5.2 (the
  plan's section 3). Their files were in the session's scratch folder and are not in the repository.
- **Asked of GND:** GR-D13, vasiloglou/gnd-public issue 357, posted 2026-11-29 on the
  owner's word.
- **The issues as read:** [notes/issues-2026-11-28.md](notes/issues-2026-11-28.md).
- **Phase specs:** [notes/phase-1-spec.md](notes/phase-1-spec.md), a draft with eight
  open decisions, not approved by the plan gate. The other phases are outlines in the plan.
- **Phases:**
  1. The index sees a script that runs another (issue 39).
  2. A hand-off note's inventory is data (issue 40).
  3. A search leaves a receipt, and a commit and a brief are judged against it (issue 54).
  4. Trials are organized, and a paid run needs a rehearsal (the owner's request;
     issue 55).
  5. Phase work on a branch the phase does not know (issue 55).
  6. The checks are installed (issues 54, 55).
  7. Close.
- **Ruled by the owner, 2026-11-28:** the lane and the four issues in one milestone (D1,
  D2); the prove step is in scope; every trial suggested in the prove step is registered;
  D16 (registration is a phase-tool command, with the prove step's text and a pointer
  line in the instruction file) and D18 (a trial is a folder; a branch only on request,
  written in the trial's row), both as proposed. **2026-11-29:** the plan is amended to
  build on GND; the GND used is the latest tag on GitHub, `v0.5.2` today (D26).
- **Pending decisions:** none of the plan's. D1 to D8 of the phase 1 spec, at its owner
  gate.
- **Next action:** the owner's: the phase 1 spec's owner gate (`process-phase`). The
  plan and its review rounds are committed at `771928b`, the ledgers and the record in
  the commit after it. Nothing is pushed.
- **Records:** [001-plan.md](001-plan.md), the plan gate.
