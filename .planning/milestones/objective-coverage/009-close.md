---
milestone: objective-coverage
station: close
skill: dvtm:process-milestone
scope: close
date: 2026-12-30
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_spec_coverage"
    exit: 0
    output: "1 passed in 140.90s (0:02:20)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_stage_evidence"
    exit: 0
    output: "1 passed in 197.84s (0:03:17)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close"
    exit: 0
    output: "1 passed in 302.84s (0:05:02)"
slow_cadence:
  command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
  trigger: "After regeneration and at close on beast-3"
  reason: "Verify generated plugin contents against shared source"
evidence:
  - path: .planning/milestones/objective-coverage/001-plan.md
    sha256: 2a0a97b1760c53f455b0a9f651e8c8c7503699ddd470d29051d542212b67a7a4
  - path: .planning/milestones/objective-coverage/002-plan.md
    sha256: 80fccc1a894c696ffca4edabd59b508d8cd92e8342ccb0dc8f0362810464b6a3
  - path: .planning/milestones/objective-coverage/003-phase-1.md
    sha256: 8de4e1bcec63ae3d0c17f534e7f0b5f3f61f111f9bbb6b6f5c371744529448dc
  - path: .planning/milestones/objective-coverage/004-phase-2.md
    sha256: 623cd42b25e98e63fddc0e4bd0b34da2db95a853c39f07ac8a8e1e3d72f26b72
  - path: .planning/milestones/objective-coverage/005-plan.md
    sha256: bc58a539e81df9a6d6efc854ac0e4e58172c7cb25c9549f1813c741f13e22475
  - path: .planning/milestones/objective-coverage/006-phase-3.md
    sha256: 922f02c78090f333d0b4221daf50cf939ebc59af2317c9e602d4ae0595dce71e
  - path: .planning/milestones/objective-coverage/007-plan.md
    sha256: 75847ce691cc53c617f264bcf44b33d980eff017ba8fb1b5a6201bc4e5aa44d5
  - path: .planning/milestones/objective-coverage/008-phase-4.md
    sha256: a587f3c8d86c2d7ed220b4647ff9128b0cfe90ed78e273860674be868f7c2b92
  - path: .planning/milestones/objective-coverage/evidence/close/verification.json
    sha256: 1474efadedc0f4cc3ede16e10a9ec5dac4b1660fa5e34057bd7dcf4dfde75fa8
  - path: .planning/milestones/objective-coverage/notes/auto-intake.md
    sha256: 4c0b70b35be14f8fb22702939044f14a50a330101b641a811f98698757566c6d
  - path: .planning/milestones/objective-coverage/notes/close-ruling.md
    sha256: 49dc9db31cf8063ed9acf6c7fcea8a6d4f6b5b5a9b3d2e800dbd26afed6e1d4e
  - path: .planning/milestones/objective-coverage/notes/objective-coverage-plan.md
    sha256: 591f2170a86b97533ab8c70b2c72c0945bc0913cecbd181ab40136129596dfe9
  - path: .planning/milestones/objective-coverage/notes/reviews/close-r1/BRIEF.md
    sha256: 52fe7574ab3ded0b2efb31101a738b218bd92dd8b5a89f214877eb890b4c8125
  - path: .planning/milestones/objective-coverage/notes/reviews/close-r1/FINDINGS.md
    sha256: 38f6a5d1799967dd896766115e3aea9d7a4b24c8121d6bb5c22d8bd78dd66099
  - path: .planning/milestones/objective-coverage/notes/reviews/close-r1/brief.json
    sha256: 0923cebcf37d9a96073b213bd5a8d97721befbfa486711b3d8adeae45f058d9b
  - path: .planning/milestones/objective-coverage/notes/reviews/close-r1/review.md
    sha256: 876dd724f9d133a6b4d5f47ffdbd72d624a9b44115ef732e94a2a444fc6e9fe6
  - path: .planning/milestones/objective-coverage/notes/reviews/close-r1/run.json
    sha256: cdfd8ac5c6a35b12585d1ca885debcce2fb11c4b6b2a98a845811d7caffa9e8d
---

# Claim

All four phases completed locally and the three close gates exited 0 at 7ed111eda04b802b1ff2e8a23d3ae8993f240b7c. Both plugins now refuse a plan, phase or close that drops an approved outcome or accepts simulated work for it. The owner closed the milestone by this record. The native close command refuses it, for the reason below.

## Milestone records

- [001-plan.md](001-plan.md), [002-plan.md](002-plan.md) and [005-plan.md](005-plan.md) record the plan gates.
- [003-phase-1.md](003-phase-1.md) records the coverage check before approval.
- [004-phase-2.md](004-phase-2.md) records observed stage evidence.
- [006-phase-3.md](006-phase-3.md) records continuity, automatic close and the six observed outcomes.
- [007-plan.md](007-plan.md) adds phase 4 after the first close review.
- [008-phase-4.md](008-phase-4.md) records the replay repair and the parallel cases.
- [Close verification](evidence/close/verification.json) holds the gates and question answers.
- [Independent review](notes/reviews/close-r1/review.md) and [ledger](notes/reviews/close-r1/FINDINGS.md) hold the opinion and its disposition.
- [Close ruling](notes/close-ruling.md) records the owner's choice.

## Gate output (verbatim)

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_spec_coverage
1 passed in 140.90s (0:02:20)
exit 0
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_stage_evidence
1 passed in 197.84s (0:03:17)
exit 0
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close
1 passed in 302.84s (0:05:02)
exit 0
```

The build check, `uv run --no-project --python 3.11 python devtools/build_plugins.py --check`, also exited 0 at that revision, beside the gates.

## Native close refused

The command `milestone attest-close` of released 0.3.26 exited with BAD_RECORD at cbf11643. Its message was "missing or ambiguous record section: ## Boundary". There is no close attestation, and `milestone close` cannot report this milestone as closed.

The cause is [001-plan.md](001-plan.md). It has no Boundary section. [002-plan.md](002-plan.md) corrected it with a new record on the first day, as the record format requires, because a committed record is never edited. The close check reads every numbered record and does not accept such a correction. The candidate 0.3.27 has the same check.

In a disposable copy the tool was changed to supply that one section. The same command then exited 0 on the same commit, with the reachability check at 0. That run is a diagnosis and not an attestation.

## Close review

The review approved the close. Its seven findings block nothing and are deferred in the ledger. These points complete the answers below.

- **Third review round.** The phase 4 budget was two rounds. On 2026-12-30 the owner was asked in the active session for one extra review, to correct two wrongly marked findings and to fix the roadmap output. The owner answered "Yes, one more". No other limit changed.
- **Replay limit.** A version 1 phase that is still open at the upgrade can finish on its original release and then replay as complete without outcome evidence. The output names its outcomes as unjudged. The delegated ruling accepted this for the local close. The maintainer has not ruled on it.
- **Observed results.** The six results were read by hand and no tool judged them. The values for coverage-replay and evidence-replay show only recorded digests. The refusals and the difference between live and simulated work rest on the gates. The values predate phase 4.
- **Guide text.** The guides must explain unjudged_outcomes before 0.3.27 is released.
- **Reviewer.** The project asks for a close reviewer in a different tool. Codex wrote the product code. Claude Code wrote the close evidence and also reviewed it in a separate session. The maintainer decides whether that is enough before delivery.

## Question sweep

**A review brief for a milestone close accepts a base revision and then stores a full patch that the close check refuses. Refuse the base earlier.**

Deferred to maintainer. Target a follow-up to dev-tools#323. The refusal is safe. An earlier message would save a review.

**At close compare the 22 additional source lines with the compatibility benefit. Resolve the pending release number against the new installed release before packaging phase 3.**

Resolved. The 22 lines keep legacy gap approvals readable, which 004-phase-2.md reproduced as failures. That benefit justifies them. The release number moved to 0.3.27, above the published 0.3.26.

**Close-attempt-1 F4. Codex wrote the product code. Claude Code supervised, wrote the close evidence and supplies the reviewer in a separate session. The maintainer decides whether that separation is enough before delivery.**

Accepted residual. Owner maintainer. The review ran in a separate read-only session. The maintainer was told and can ask for another reviewer before delivery.

**Decide whether future estimates count index and reachability files apart from source.**

Deferred to maintainer. Target a follow-up to dev-tools#323. This changes the planning tool and not the coverage check.

**Outcomes that share a group can be named for a sibling's failure. Report only the outcome at fault.**

Deferred to maintainer. Target a follow-up to dev-tools#323. The refusal is correct. Only its wording can name a sibling.

**Phase 2 must verify separate live traces and checked outputs for each eligible stage.**

Resolved. Recorded in 004-phase-2.md and strengthened by witnessed calls in 006-phase-3.md. tests/test_objective_coverage.py::test_stage_evidence exits 0.

**Phase 3 inherits phase-1-r5 F1 and F2. Preserve the original source when review replay fails or a rejected declaration has recoverable malformed text.**

Resolved. The review-fault and early-ruling cases in tests/test_objective_coverage.py::test_scope_at_close retain the source after a failed replay and recover it after correction, in both plugins.

**Phase 3 must keep missing results pending across changed rulings, deferral and close. Include the outstanding authority and reader findings from phase 1.**

Resolved. The scope transition, corrected ruling, deferral and close cases in tests/test_objective_coverage.py::test_scope_at_close keep missing results pending in both plugins.

**Phase 3 must reconcile original outcomes, explicit owner scope changes and any remaining gaps at close.**

Resolved. 006-phase-3.md lists the observed result for each of the six outcomes. The owner added two clauses and removed none. The results were read by hand from one real run and are in notes/phase-3-observations.json. No released tool judged them, because the phase was approved with a version 1 proof. The new tool lists all six as unjudged_outcomes.

**Phase 3 must resolve phase-2-r4 F1. The branch at approval may be absent or superseded by a valid branch registration.**

Resolved. The two branch cases in tests/test_objective_coverage.py::test_scope_at_close cover an absent and a superseded branch at approval in both plugins.

**Phase-3-r5 F1. An observed command can write its own witness calls. Name this beside the forged identity limit.**

Deferred to maintainer. Target a follow-up to dev-tools#323. The guides already state related forgery limits. Naming this one is a documentation change.

**Phase-3-r5 F2. The focused check runs only Python 3.11. Add a newer Python so that the monitoring path has a standing check.**

Deferred to maintainer. Target a follow-up to dev-tools#323. 008-phase-4.md lists a run by hand on Python 3.11 to 3.14 with exit 0. A standing check needs a workflow change.

**Phase-4-r1 F4. Report values from failed bare assertions in the parallel cases.**

Deferred to maintainer. Target a follow-up to dev-tools#323. Every failed case still fails the test and is named.

**Phase-4-r2 F3. Mention unjudged_outcomes in the guides.**

Deferred to maintainer. Target a follow-up to dev-tools#323. The tool output names the outcomes. The guides were outside the approved paths of phase 4.

**Phase-4-r3 F1. Name the unjudged outcomes of a prerequisite in the output of a dependent phase.**

Deferred to maintainer. Target a follow-up to dev-tools#323. The prerequisite and the close already name them.

**Repair or retire the failures that predate this milestone.**

Deferred to maintainer. Target a follow-up to dev-tools#323. The failures predate this milestone and touch code outside its scope.

**Replacement phase-1-r3 F1 and F2 assign delegation scope and reader consolidation to phase 3 and observation consistency to phase 2.**

Resolved. The ranges case in tests/test_objective_coverage.py::test_scope_at_close covers grouped and ranged delegation. One marker reader now serves hook exceptions, wave decisions and rulings. Phase 2 compared observations with real evidence.

**State in the upgrade guide that a version 1 phase finished on its original release replays with unjudged outcomes.**

Deferred to maintainer. Target a follow-up to dev-tools#323. The tool output already names the outcomes. The guide text was outside the approved paths of phase 4.

**The assignment search grows quickly when many outcomes share one entry. Measure it before a plan with many outcomes per entry.**

Deferred to maintainer. Target a follow-up to dev-tools#323. Plans so far assign few outcomes to one entry. Measure before changing the method.

**The continuity gate runs 44 independent cases one after another and takes about 16 minutes. Run them in parallel and drop the repeated automatic close scenario where another check covers it.**

Resolved. Phase 4 runs the cases in parallel processes, at most eight at a time. The gate took 302.84s at close against 1118.68s before. The automatic close scenario stays, because it is the only paired run of the standing check.

**The new release shows a version 3 phase completed under 0.3.21 to 0.3.26 as pending, because it has no objective report. This milestone is one. Decide on a migration path before release.**

Resolved. Phase 4 repaired this. A completed version 1 phase replays without a report and live work stays strict. 008-phase-4.md records the test that failed before the repair.

**cost-source. At close, compare the source estimate with measured additions and account separately for index and reachability changes when sizing subsequent work.**

Accepted residual. Owner maintainer. Phase 3 added 4017 source lines against at most 3500. Component index pages were 1139 of them and reachability evidence 136. Tests were twice the estimate. Size later work with those files listed apart.

**At close identify the exact paired results and distinguish local wiring from hosted enforcement. Resolve the three questions in section 9.**

Resolved. The paired results are the dvtm and dvtp cases of devtools/auto_close.py, reported by the continuity gate. The workflow and release check are wired in this branch. GitHub has not run them and branch protection was not changed.

**The three close questions in §9 remain assigned to the close sweep.**

Resolved. Answered by the three plan questions in this sweep.

**What observations establish overlap or justify a constraint for each eligible stage?**

Resolved. Overlap needs two outermost witnessed calls to the approved code that ran at the same time on one clock. A constraint needs the consumer call to start after the producer call ends, with the producer output as its input and dependency-allowed in both declarations. tests/test_objective_coverage.py::test_stage_evidence and tests/test_objective_witness.py show both and refuse simulated and serial work.

**Which approval and close paths were exercised in both plugins?**

Resolved. Milestone and roadmap approval, amendment, resume, completion and milestone close ran in dvtm and dvtp through tests/test_objective_coverage.py::test_scope_at_close. The automatic close ran in both with one prompt and four reviews each.

**Which owner outcomes were implemented and which were explicitly changed?**

Resolved. All six were implemented, with observed results for each in 006-phase-3.md. The owner added c5 and c6 to the four criteria in the issue. Plan 005 carries both. No outcome was removed or reduced.

## Refactoring review

None needed at close. Phases 3 and 4 recorded their refactoring. The close adds only evidence and changes no product code.

## Close ruling

The owner chose to close by record after the refusal. The ruling is separate from the tests and the review.

## Boundary

Released plugin 0.3.26 completed all four phases and did not attest the close. The six outcomes were read by hand from one real run. No released tool judged them, because phase 3 was approved with a version 1 proof. The candidate 0.3.27 in this branch replays phases 3 and 4 as complete and lists the six outcomes as unjudged.

The first close review is kept as close-attempt-1. It requested changes and its dispositions are in 008-phase-4.md. The reviewer runs in the same tool as the session that wrote this evidence, in a separate read-only session.

Nothing was pushed, merged, tagged or published. GitHub has not run the new workflow check. The branch and its backup refs exist only in one local clone. The close check needs a repair before a milestone with a corrected record can close natively. Seven regression failures that predate the milestone remain, as listed in 006-phase-3.md. The scope variable on GitHub still needs the digest that the owner approved for this checkout.

The three gates ran at the same time on beast-3, once, on the recorded revision.

## Open questions

None.
