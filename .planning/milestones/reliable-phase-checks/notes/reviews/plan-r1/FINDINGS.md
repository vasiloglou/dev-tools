# Reliable phase checks — plan review round 1

Claude Opus returned **CHANGES_REQUESTED** on December 6, 2026 (ET). It found an accountable phase and a testable completion criterion for all seven issues. It identified five findings and judged that none blocks phase 1. The owner requested one review and the findings before implementation. The plan gate and phase 1 owner gate are open.

The helper exited 0. Its [brief](brief.json) identifies the reviewed plan SHA-256 as `e3b0da992d2d046d26393d94821f1df60dc1f7bf3f2ab1327e3b3fddbe45e3eb`. The [run record](run.json) binds the [verbatim review](review.md) to SHA-256 `01890ca85facae318a1791780e74b31ac1baac5169b8e3d5c3a8bf3a0de81df4`. Read this ledger for the review status after the draft was written. Findings are reproduced against the plan and baseline `7a3b194`. Dispositions below are the driver's triage for the owner.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Phase 2 lacks an acceptance case for milestone-workflow entry. | yes | blocking | open | — | **Phase 2 acceptance.** Plan §§4, 5 and 9 name the milestone workflow, but its entry check has no command and expected exit. The released `dvtm` process-phase scripts contain only `review_tool.py`. Its SKILL.md line 34 conditionally invokes the reach companion. `dvtp` supplies the phase-state CLI, and `check.py --range` is shared. The listed cases can all succeed without demonstrating `dvtm` entry. Name the entry command, refusal and success case in the phase 2 contract. |
| F2 | The transition policy for an active phase upgrading without a hook is unspecified. | yes | hardening | open | — | **Phase 2 owner gate.** In a disposable Git checkout that never adopted the unit, the shipped installer’s `--doctor --passive` exited 0 and returned `[]`. Plan §4 already proposes a per-phase opt-out for a *new* hookless entry, including a never-installed checkout. It does not decide what happens on the next wave of an already-active phase. Exercise that upgrade separately and settle whether a durable project-level decline is wanted. |
| F3 | Overlapping releases require integration ordering for parallel phases. | yes | hardening | open | — | **Before integrating parallel phases.** Running the actual release bump in two independent temporary copies of the 0.1.54 tree yielded 0.1.55 in both, each at exit 0. Both phases touch generated releases and the adoption page. The asserted functional dependency on phase 2's `inspect` JSON was not reproduced. Phase 2 requires displaying an invocation of an existing command. It does not require changing its output. Keep parallel development available and sequence version bumps and regeneration at integration. |
| F4 | Recovery of an already hand-advanced wave has no named destination in this milestone. | yes | completeness | open | — | **Phase 3 record or milestone close.** With no `accepted.json`, the predecessor reader raised `missing wave accepted evidence`. Plan §§4 and 7 explicitly exclude retrospective reconstruction. The prior duplication-audit close assigns a related interrupted-acceptance case to future wave recovery. Name who owns the reported no-receipt case or record the owner's decision to leave it out when disposing of #90. |
| F5 | A local GND revision check does not establish the pin in an adopter’s copied CI workflow. | yes | hardening | open | — | **Phase 1 spec.** In a disposable project, changing only the GND SHA in the copied `components-check.yml` left the real `check.py --doctor-gnd` output identical with a version-compatible local command. Baseline doctor checks version. The phase 1 spec proposes local revision identity and tests the shipped templates. Document how to refresh or inspect an existing CI copy, or add a separate diagnostic for recognized workflows. Preserve owner edits. |

F1 is blocking for proving the phase 2 deliverable. The reviewer called it completeness. F3 is confirmed for release integration only. The plan's existing GND identity, runtime and CI decisions remain at the phase 1 owner gate.

## Proposed dispositions for the owner

The amended [milestone plan](../../reliable-phase-checks-plan.md) and [phase 1 spec](../../phase-1-spec.md) are before the owner. The [original plan](reviewed-plan.md) preserves the reviewed bytes. The ledger rows remain open pending rulings and their applicable evidence.

| Finding | Proposed disposition |
|---|---|
| F1 | Plan §§4, 5 and 9 name the dvtm readiness command, expected exits and acceptance cases. Phase 2 owns the working evidence. |
| F2 | Plan §§4 and 10 propose an explicit missing-hook result for new phases and a diagnostic at the next wave of a phase already active at upgrade. Phase 2 owns the ruling and fixture. |
| F3 | Plan §3 keeps the dependency graph and sequences final version bumps, regeneration and checks on the integrated tree. |
| F4 | Plan §4 assigns pre-existing no-receipt recovery to the plugin maintainer and carries the proposed residual to the close sweep for the #90 disposition. |
| F5 | Phase 1 owns documented verification and refresh for existing CI copies. D4 selects this remedy and T8 exercises managed and customized workflows. |
