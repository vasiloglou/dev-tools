# Findings ledger for the first plan review

Claude Code requested changes on `2252a0ee5f13fe66794539d3638a243959c80f11634113a2bbf02433fd501dc2`. I classified these four findings against that draft before revising it. This is the only authorized round. The opinion covers the plan alone.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Historical and newly incomplete milestone gates are indistinguishable | yes | blocking | fixed | f17fc75b | Decide the upgrade boundary. Milestone.binding and setup at milestone_state.py 530–548 and 917–918 read no plan format. Test both a protected old ruling and fresh omission. |
| F2 | Two convergence measures lack inputs | yes | blocking | fixed | f17fc75b | Narrow automatic computation to supported evidence. review_tool.py 190 and 620–632 supply neither severity nor repair attribution. Keep real counts separate from synthetic controls. |
| F3 | Roadmaps lack approved estimates and the exit check misses C8 | yes | blocking | fixed | f17fc75b | Use the approved plan for the estimate. CONTEXT.md 29–30 is time, BRIEF.md 6 limits one round, and the reviewed §9 omits estimate cases. Add a distinct exit check. |
| F4 | The first demonstration waits for two workflows | yes | hardening | fixed | f17fc75b | Split delivery. CONTRIBUTING.md 59–78 requires paired installations. The owner requested both workflows but did not require simultaneous delivery. Retain both as mandatory. |

## Response in the revised draft

| Id | Planning action | Where to check |
|---|---|---|
| F1 | Separate historical replay from new admission. An owner-pinned pre-upgrade commit can establish the age of an unchanged plan and ruling. Merely omitting the field cannot. | Plan §§5, 10 D2 and phase 1 case D |
| F2 | Compute only what the retained evidence supports. Require the necessary per-seat severity and previous-repair citations for repeat decisions. Separate accounting tests from synthetic stop controls. | Plan C5 and phase 3 verification |
| F3 | Use existing approved roadmap plans for estimates. Add a separate estimate check, including the missing and exact-threshold cases. | Plan C8, phase 5 verification and the close selection |
| F4 | Cut roadmap work from phase 1 and retain it as the first required addition in phase 2. Both plugins ship each change. | Plan C1–C3 and phase 1 scope |

One reviewer is one reviewer. The reviewer inspected the code, links and plan and did not execute the workflow examples. The phase 1 draft was context only. Of four findings, three were blocking, one was hardening and none were completeness. There was no previous repair to compare. No further round is authorized.

On 2026-12-14 the owner authorized local commits. Commit `f17fc75b` contains the [owner-approved plan](../../../001-plan.md) and all four planning responses. The original ledger is preserved there. The rows above record repairs to the plan. Their implementation tests remain assigned in plan §9. The review opinion applies only to the original draft, which the adjacent reverse patch reconstructs from the revised plan.

| Document | Original words | Revised words |
|---|---:|---:|
| Plan | 2,420 | 2,731 |
| First spec | 2,022 | 1,776 |

Counts use whitespace-separated words. The revised plan digest is `26c77a290de79842bfb445c02e73c7d7f09f9251b2ed12d9b636c02429d30b89`.

F4 also moves the roadmap component search to phase 2. The searches `roadmap plan coverage traceability` (`d053a830fcf74c619d35db120b332f68`) and `check_prove testlock wave-start` (`b3e2a7b200c24f868e4ab11c35c73a22`) support decision `94456ef724544be99e47df23dafc4826` to adapt `phase.state`. Recheck those inputs against the phase 2 base.
