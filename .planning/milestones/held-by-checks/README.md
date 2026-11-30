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
- **Phase specs:** [notes/phase-1-spec.md](notes/phase-1-spec.md), approved by the owner
  on 2026-11-29 with D1 to D8 as proposed. Phase 2 has a [spec](notes/phase-2-spec.md) and a [delegated owner gate](notes/phase-2-spec-gate.md). Phase 3 has a [spec](notes/phase-3-spec.md) and a [delegated owner gate](notes/phase-3-spec-gate.md). Phase 4 has a [spec](notes/phase-4-spec.md) and a [delegated owner gate](notes/phase-4-spec-gate.md). Phase 5 has a [spec](notes/phase-5-spec.md) and a [delegated owner gate](notes/phase-5-spec-gate.md). Phase 6 has a [spec](notes/phase-6-spec.md) and a [delegated owner gate](notes/phase-6-spec-gate.md).
- **Phase 1:** implemented and reviewed, record [002-phase-1.md](002-phase-1.md). One
  review round of the diff, `notes/reviews/phase-1-r1` (Codex, read-only): changes
  requested, 17 findings, all reproduced; 15 fixed (F8 by the owner's ruling: announced,
  `write` unchanged), 1 deferred, 1 rejected. The repairs are unreviewed.
- **Phase 2:** the owner merged phase 1 through PR 56 at `1ce90b8` and continued with
  `auto=true`. Phase 2 is implemented and recorded locally in [003-phase-2.md](003-phase-2.md).
  Claude Code requested changes in [the diff review](notes/reviews/phase-2-r1/review.md).
  The [findings ledger](notes/reviews/phase-2-r1/FINDINGS.md) records the nine dispositions.
  [PR 58](https://github.com/vasiloglou/dev-tools/pull/58) merged at `7ade622` after all three
  GitHub checks succeeded. The owner authorized a one-time review bypass at `c48bf63`.
- **Phase 3:** started from that merge with `auto=true` and local commits authorized.
  The failing search check and spec gate are in `820d0a9`. [Record 004](004-phase-3.md)
  covers the receipt, change and coder-brief checks. Claude Code returned nine findings.
  Seven repairs are in `df281ba`. The [findings ledger](notes/reviews/phase-3-r1/FINDINGS.md)
  gives the reasons for the two rejected changes. [PR 61](https://github.com/vasiloglou/dev-tools/pull/61) merged at `a2d6389` after all three GitHub checks succeeded. The owner authorized a one-time bypass at `d708e9e`.
- **Phase 4:** started on the merged main with `auto=true`. Commit `970177f` records the failing acceptance check and the spec gate. [Record 005](005-phase-4.md) covers trial registration, proof and the paid-launch checks. All twelve findings from the [Claude Code review](notes/reviews/phase-4-r1/review.md) have [recorded dispositions](notes/reviews/phase-4-r1/FINDINGS.md). The owner authorized publication after all three local CI jobs exit 0.
- [PR 65](https://github.com/vasiloglou/dev-tools/pull/65) merged at `4ccb224` after the three [GitHub gates](https://github.com/vasiloglou/dev-tools/actions/runs/46318398818) succeeded. The owner authorized a one-time review bypass at `1c882f2`.
- **Phase 5:** started on that merge with `auto=true`. Commit `0eb0a3a` records the failing registration control and the spec gate. [Record 006](006-phase-5.md) covers phase branch registration and the coder round checks. The [independent review](notes/reviews/phase-5-r1/review.md) returned six findings. The [ledger](notes/reviews/phase-5-r1/FINDINGS.md) records four fixes and the reasons for two rejections. [Record 007](007-phase-5-ci.md) covers a Git index write exposed by local CI and its regression test. [Record 008](008-phase-5-integration.md) covers the integration with agent-quality. The owner authorized publication after all three local CI jobs exit 0.
- **Phase 6** began on the merge of [PR 66](https://github.com/vasiloglou/dev-tools/pull/66) at `fef2b15` after the [three GitHub jobs](https://github.com/vasiloglou/dev-tools/actions/runs/46326833046) succeeded. [Record 009](009-phase-6.md) covers hook installation and pull-request replay. The [ledger](notes/reviews/phase-6-r2/FINDINGS.md) accounts for seven review findings.
- **CI ruling:** The owner moved the full matrix to milestone close. Phase pull requests use focused local tests and one Linux commit-range check. This supersedes earlier per-push matrix instructions.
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
- **Phase 1 rulings, 2026-11-29.** For I13, the owner ruled “Keep the capture with its
  caption.” For F8, `write` replaces an authored `runs` or `run_by` line and the release
  announces the change.
- On 2026-11-29 the owner authorized opening phase 1's pull request against `main`
  after local CI.
- **Records:** [001-plan.md](001-plan.md), the plan gate; [002-phase-1.md](002-phase-1.md),
  phase 1; [003-phase-2.md](003-phase-2.md), phase 2; [004-phase-3.md](004-phase-3.md), phase 3; [005-phase-4.md](005-phase-4.md), phase 4; [006-phase-5.md](006-phase-5.md), phase 5; [007-phase-5-ci.md](007-phase-5-ci.md), the phase 5 CI repair; [008-phase-5-integration.md](008-phase-5-integration.md), the merge of updated main; [009-phase-6.md](009-phase-6.md), phase 6.

**Milestone close.** [PR 67](https://github.com/vasiloglou/dev-tools/pull/67) merged phase 6 at `8d5cad5`. [Record 010](010-close.md) gives the delegated close ruling, obligation sweep and residuals. The [independent close review](notes/reviews/close-r1/review.md) and [findings ledger](notes/reviews/close-r1/FINDINGS.md) cover the six phases. Publication of dvt 0.1.21 requires the three-platform matrix on the merged close commit.
