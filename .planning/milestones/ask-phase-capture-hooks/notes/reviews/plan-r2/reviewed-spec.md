# Phase 1 spec: ask for capture setup

Status: draft awaiting the plan review and delegated spec gate.

## Provenance

Derived from `ask-phase-capture-hooks-plan.md` sections 0 to 10, the owner's 2026-12-08 request, released dvtm 0.1.76 `process-phase` and `coders` skills, PR #106's review ledgers and `003-phase-1-review-repair.md`. The separate token tracking close sweep is not on main. No independent review has read these bytes yet.

## Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Owner request | Ask for hook setup when needed | Design branches B2 and B3 |
| Plan §2 and §4 | Reuse a verified source | B1 |
| Plan §2 and §4 | Concrete setup proposal before config changes | B2 and B3 |
| Plan §4 | Refuse completion without an observed turn | B4 |
| Plan §5 | Generated plugins and site agree | Surfaces and verification |
| PR #106 review and phase repair record | Live hook verification remains open | Boundaries |

## Standing design rules

| Project rule | Phase discharge |
|---|---|
| A script change comes with a test | No script change is planned; if one becomes necessary, add a failing focused test before it. |
| The plugins are rebuilt, and released under a new version | Run `release_plugins.py bump`, then `build_plugins.py --check`; tagging remains an owner action after merge. |
| A wording change says what prompted it | The owner expected the skill to ask about hook creation; released 0.1.76 says “Configure” without an explicit question. |
| Shared skills stay general | The rule applies to any repo using a milestone phase and either supported harness. |
| Both agents read the same file | Source skill text is shared; inspect Codex and Claude path and trust language after regeneration. |
| Captures on the site are real output | No command-output capture is planned. |
| The page that describes it is updated too | Update `docs/coders.html` and `docs/token-accounting.html` in the same change. |

## Goal

When a phase lacks a verified capture source, the workflow asks the owner to authorize a concrete source setup and does not claim measured completion until a real turn produces observed usage.

## Design

Reuse `coders.capture` for arming and checking; no new module is proposed. `components_index.py search 'usage capture hook milestone'` and `search 'phase implementation event source'` found `coders.capture` and the milestone workflow. Adapt their instructions; a new runtime component would duplicate the existing capture capability.

| Branch | Condition | Required behavior |
|---|---|---|
| B1 | Working source already verified for current harness and checkout | Reuse it, arm the phase, then check the next completed turn. |
| B2 | No source or uncertain status | Prepare exact native hook or stream setup, including commands, paths, trace access, journal and trust; ask the owner before changing settings or starting a controller. |
| B3 | Owner declines or required client trust is unavailable | Record the missing prerequisite, continue independent work, and keep measured completion refused. |
| B4 | Setup exists but no observed turn | Explain the verification turn and refuse completion until it yields a measured row. |

`skills/milestone/process-phase/SKILL.md` is the normative home for the phase entry decision and question. `skills/coders/SKILL.md` provides the reusable setup information. `skills/milestone/process-milestone/SKILL.md` delegates to phase entry and should not repeat the detailed question. Public pages describe the same boundary. Estimate: 15 to 30 source-skill lines, 5 to 15 site lines, generated plugin copies; no new runtime code.

## Decisions

| Id | Question | Readings and cost | Ruling |
|---|---|---|---|
| D1 | Should the skill ask before writing hook config? | Asking gives a reviewable local setup; skipping can create untrusted files or claim capture too early. | Delegated gate pending after plan review. |
| D2 | Should a previously verified source be asked about again? | Repeating adds needless owner prompts; reuse still requires fresh arm and completed check. | Delegated gate pending after plan review. |
| D3 | Is a hook file enough to satisfy capture? | Treating it as enough can falsely close the phase; requiring a measured turn preserves the existing gate. | Delegated gate pending after plan review. |

## Verification cases

| Case | Branch | Expected result |
|---|---|---|
| Phase starts with a verified stream source | B1 | No new setup request; arm and check instructions remain. |
| Phase starts without hooks | B2 | One concrete owner question names setup, trust and private paths before writes. |
| Owner declines setup | B3 | Independent work may continue; phase completion remains refused. |
| Hook is written but does not fire | B4 | Phase completion remains refused until a measured turn is observed. |
| Regenerated plugin and docs | All | `build_plugins.py --check` exits 0 and the same decision is described on the site. |

## Out of scope

An installer command, plugin-install hook creation, universal client support, and changes to token parsing or the private journal format.

## Size

Estimate: 30 to 45 authored skill and site lines, plus generated copies. No runtime-code or test lines unless implementation reveals a need for a script.

## Approval instrument

The owner selected evidence lane and `auto=true` for this milestone's plan and spec gates. The exact reviewed spec digest and delegated ruling must be recorded after plan review. The instrument is this prose and the four branch cases above.
