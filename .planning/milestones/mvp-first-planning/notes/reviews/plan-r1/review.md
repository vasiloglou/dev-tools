**Plan review `plan-r1`: milestone plan `mvp-first-planning`**

The plan's SHA-256 matches the brief (`2252a0ee…1dc2`). The file is untracked, so it does not exist "at `f1b498de7c8d`"; I read the working-tree bytes. I only read and ran read-only commands; no tests or tool commands were run.

## 1. Findings

**F1. The milestone side has no way to tell a new plan from a historical one (plan lines 40, 58, 66, 89).**
- **What is wrong.** Line 40 makes the strategy the default, line 58 refuses empty core paths, and line 89 keeps historical approvals unchanged. Nothing versioned exists at the milestone plan gate to separate the two cases.
  - `Milestone.binding` reads only the plan bytes and the latest plan ruling (`skills/phase/process-phase/scripts/milestone_state.py:530-548`).
  - The record header has no format field (`milestone_state.py:397-429`), and `setup` returns `plan_approved` from that alone (`:917-918`).
  - The roadmap precedent works because `init` writes a template marker (`evidence_gate: required`, `phase_tool.py:4086`).
  - The milestone precedent refuses approved-but-unstarted older units (`milestone_state.py:1013-1014`, `tests/test_tools.py:8631`).
- **Consequence.** After phase 1, one of two things is observed.
  - A new plan that omits the declaration still gets `plan_approved`, so the line-34 baseline stays reachable and the default holds by skill wording only.
  - Or approved-but-unstarted plans are refused, which line 89 forbids. This includes the marker-less fixture plan at `tests/test_tools.py:6066-6070`, behind 46 `prepare()` call sites.
  - The same choice returns in phase 2 at line 66: the record format allows a plan gate with no review and a reason (`milestone-record-format.md:181-183`).
  - Phase-1 spec line 80 leaves the discriminator to be found during the phase, while D2 asks the owner to rule on both halves now.
- **Reproduce.** Read the cited lines.
- **Smallest remedy.** Add one §10 decision: on the milestone side, enforcement is triggered by the declaration. A plan that carries one is held to it and cannot drop it; a plan without one keeps 0.2.14 behaviour and status says so. Line 58 then reads "refuse a declared empty path". This needs no new marker and no fixture change.

**F2. Two of the three "existing" review stops have no source of evidence (plan line 68).**
- **What is wrong.** Only the majority-completeness stop can be computed from what a review round keeps.
  - The ledger columns are Id, Finding, Reproduced, Class, Disposition, Repaired at, Notes (`skills/milestone/process-phase/scripts/review_tool.py:190`).
  - There is no severity and no self-inflicted mark; `grep -c severity review_tool.py` returns 0, and the brief asks reviewers for no severity.
  - The repair ratio and the trend live only in a hand-kept table (`review-convergence.md:148-156`), and C4 adds only the planning-action column.
  - The trend stop needs three rounds from one seat (`review-convergence.md:18-19`), while the default is one round.
- **Consequence.** "Apply before dispatch and verify the history at approval" cannot be checked for the repair-ratio and trend stops. The phase-2 tests would assert on invented severity and self-inflicted values for the 42 findings, of which only counts survive (line 34).
- **Reproduce.** Read the cited lines and run the grep.
- **Smallest remedy.** Cut the mechanical ratio and trend stops. Keep the round counter with explicit owner selection, plus majority-completeness from the Class column. Leave ratio and trend as figures the owner reads in the predeclared stop rule when selecting an extra round.

**F3. C8 has no required observation in §9, and its roadmap half has no estimate to compare (plan lines 78, 118, 122).**
- **What is wrong.** The phase-4 row and the `dvt-close` journeys require only growth behaviour (`planning_growth`). Nothing requires a case for estimate against actual, unestimated work or the 2× question.
  - The roadmap has no approved line estimate: CONTEXT holds a time budget in hours (`templates/CONTEXT.md:29-30`), BRIEF a per-round line cap (`templates/BRIEF.md:6`), and SUMMARY only actuals.
- **Consequence.** Phase 4 can exit 0 on its gate with C8 unbuilt, and every roadmap phase would report "unestimated".
- **Reproduce.** Read the cited lines.
- **Smallest remedy.** Add one observation to the phase-4 row: a phase above twice its upper estimate raises a question, and a missing estimate is reported as missing. Limit C8 to milestone spec §10 and let the roadmap report actuals only.
- **Style.** `spec-note-contract.md:108-110` already calls three times the estimate a finding; line 78 adds a second threshold of 2×.

**F4. Scope option, not blocking: phase 1 carries both workflows (plan lines 7, 43, 84).**
- **What is wrong.** The parity rule requires each feature in both plugins, tested in each installation (`CONTRIBUTING.md:59-78`). One workflow satisfies that, because both plugins ship both workflows. The second workflow does not meet line 43's own test for the core path.
- **Consequence.** The first result waits on two state machines (`milestone_state.py` and `phase_tool.py`) and a new `wave-accept --mvp-result` input. The phase-1 spec (line 114) estimates 80–130 lines for the milestone checks and 130–220 for the roadmap checks. One diff review covers both.
- **Smallest remedy.** Make phase 1 the milestone workflow in both plugins, with the roadmap as the first addition. If both workflows in phase 1 is the owner's own requirement, say so in D2.

**How the three claims fare.**
- **C1.** I found no dependency of phase 1 on phases 2–4 in §2 steps 1–5 or C1–C3, and no approved outcome lost; F4 concerns size only.
- **C2.** Not met on the milestone side until F1 is ruled.
- **C3.** Met for the premise checks and C7. Not met for the two stops in F2 and for C8 in F3.

## 2. Checked and found true

- **Release.** `devtools/PLUGIN_VERSION` is 0.2.14, and the tag `plugins-v0.2.14` resolves to `f1b498de`.
- **Baseline (read, not run).**
  - `setup` checks no core path or review evidence.
  - `gate_problems` for `plan_approved` never calls `check_plans` (`phase_tool.py:4062-4082`).
  - `tests/test_tools.py:396-416` shows `check --plans` exiting 1 on `test_skips_hidden`.
- **`dvt-close` line.** There is exactly one, it parses as JSON, and it has the four keys `close_check` requires. Its phases end at `phase-4` and the slow command differs from every requirement (`phase_verification.py:525-538`).
- **Links.** All ten local links resolve; Discuss §5 and Plan §3.2 exist.
- **Components.** The five named component ids are in `.devtools/components/COMPONENTS.md`.
- **Both plugins offline.** `ProgressProject` copies `plugins/dvtp` and `plugins/dvtm` (`tests/test_tools.py:5939-5946`), so evidence for both is feasible without live clients.
- **Test names.** The four `-k` names match no existing test.
- **Review defaults.** They match today's contracts.
  - One milestone plan review: `.devtools/project.md` and `start-milestone/SKILL.md:179-181`.
  - Roadmap plan review optional: `plan.md:101`.
- **Ledger change.** It can be prospective, because `brief.json` carries `version`.
- **Proposals and exclusions.** Proposals 1–7 are each assigned once across O1–O4, and 15 + 13 + 14 = 42. No phase row touches the three §7 exclusions; §8's token capture requirement is the released rule (`start-milestone/SKILL.md:55`).
- **C6.** The roadmap already has a baseline and oracle cases before test lock (`discuss.md` §5, steps 2 and 4).
- **Parity pins.** §5 line 89 names the pins that `ci_local.sh parity` enforces (two SHA-256 values and the exact count line).

## 3. Could not check

- **Issue #146.** It is an external service and there is no local copy. I could not confirm the seven refined proposals, the three related problems or the owner-reported figures.
- **Baseline runs and admission.** They create or write project state, so I relied on the code and existing tests. I did not check the admission exit or the grace policy.
- **Live behaviour.** I could not check whether either client follows the §2 strategy when planning. The plan excludes live qualification, so C3's teaching is checked by reading only.
- **Phase-1 spec.** I read it for context only; it is not under review.

VERDICT: CHANGES_REQUESTED
