# Phase 1 spec — ask for capture setup

Delegated spec ruling recorded on 2026-12-08. Implementation awaits a live phase entry witness. See [ruling](phase-1-ruling.md).

## Provenance

Derived from the milestone plan sections 0 to 10, the owner request of 2026-12-08, dvtm 0.1.76 and PR #106. [Plan round two](reviews/plan-r2/review.md) reviewed the initial draft spec with SHA-256 `e473e51f7c1540fa5777c9e6b248a3b9a8c27445740eb7be02eff84be8bc5788`. Round three approved the revised plan and identified spec refinements. Its reviewed spec digest is `c7804221732840ba293975093090ff66cf3454c0978bd072863c3533285c04c3`, retained in commit `0fd67a3048a8329e9c666ba7d6a6e33004a1b533`. The current spec incorporates those refinements (r3) under delegated authority. Round three read the earlier spec bytes.

## Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §0 and §6 | Private storage, consent, source identity, compatible paths and evidence | Design, V1–V6 |
| §4.1 | Concrete owner question before new setup, including in auto mode | B2, B3, V1 and V5 |
| §4.2 | Reuse with a fresh witness and retain completed check | B1, B5, V2 and V6 |
| §4.3 | Refusal after decline, unavailable trust or support, or missing stop evidence | B3–B5, V3 and V4 |
| §4.4 | Same evidence model and client-specific setup for Codex and Claude | V1 and V5 |
| §4.5 and §5 | Pin sites, generated copies, site agreement, no schema change | Design pin sites, V5 and V7 |
| §4 inherited limit and PR #106 reviews | Capture proof for this phase with the other client reported as unverified unless exercised | Boundary, V6 |
| §7 | No installer, new controller, parser or historical replay | Out of scope |
| §8 and §9 | Review and bind exact bytes, scenario ledger, focused controls, actual capture and project gates | V1–V8 |
| §10 | Review authorization separate from a local setup choice | D1–D4 |

**Plan §9 verification row**

> Use a scenario ledger over the changed skill text with concrete Codex and Claude cases: missing source in auto mode, a configured source with live submit evidence, declined setup, unavailable trust or support, and a missing observed stop. Run the existing focused capture tests as controls for phase binding and entry/completed exits. Use the authorized phase reviewer to replay the missing-source scenario against the generated candidate in read-only mode and retain the proposed question. For this milestone's own phase, use the owner's selected event source in the milestone worktree, arm before a fresh implementation turn, require an entry check before edits and a completed observed check afterward. Retain the diagnostics if native reload, trust or the linked worktree boundary fails. Run the plugin build check, strict component index check, staged commit check and the applicable reachability gate. Check source, generated text and site correspondence. The full suite runs at milestone close per the project cadence.

## Standing design rules

| Rule | Phase discharge |
|---|---|
| A script change comes with a test | The runtime stays in place. Existing capture tests bound the check contract (V8). |
| The plugins are rebuilt, and released under a new version | Bump and run the build check (V7). Release tagging follows the owner's merge. |
| A wording change says what prompted it | 0.1.76 said “Configure” without asking. Plan round two reproduced why old evidence cannot witness a new binding. |
| Shared skills stay general | The rule depends on the active client, source and worktree, with project-independent defaults. |
| Both agents read the same file | Check both generated distributions and both client contexts (V5, V7). |
| Captures on the site are real output | This phase changes instructions in prose. |
| The page that describes it is updated too | Change milestone, coders and token-accounting pages in the same branch. |

## Goal

The phase driver asks before altering capture setup, proceeds through an existing source when the fresh entry check exits 0 and refuses phase completion until the matching completed check exits 0 with observed usage.

## Design

| Capability | Search and reuse |
|---|---|
| Bind capture to phase and verify turns | `components_index.py search --record 'usage capture hook'` (receipt `7bf438b878ad42c28b3b3a33c5a9178a`) and `search --record 'phase implementation event source'` (receipt `bd53a08fd5d84760aaab4104435dc873`). Reuse `coders.capture` and the current phase entry and completion commands. |
| Explain client-local setup and workflow decisions | Search the milestone capture section and the public capture pages. Adapt the existing phase, milestone and coders skills and all three public instructions. No new component or function. |

| Case | Condition | Required action |
|---|---|---|
| B1 (r2) | Candidate configured source, `check` exits 0 on a fresh prompt after arming this worktree, journal and phase | Reuse, retain run ID, require completed check afterward. |
| B2 (r2) | Source absent or incompatible, or fresh check refuses after cwd/journal diagnostics | Present the exact scoped proposal with a Skip setup action that leaves phase completion pending. Native proposal quotes the actual executable, script and paths; do not offer a controller that is not present. |
| B3 (r2) | Decline, no supported setup or no client trust | Make no configuration change beyond the scope already authorized. Report the missing prerequisite and keep phase completion pending. |
| B4 (r2) | Authorizes a concrete setup | Apply only that setup. Ask for the client trust/reload action when needed. Arm and require a fresh entry witness before implementation. |
| B5 (r2) | Entry succeeds but completed check refuses | Report the failure and resolve stop, cwd/journal, trace or writer issue. Phase completion remains pending. |

The phase skill owns that order and the explicit exception to delegated intake rulings. The milestone skill references the exception. The coders skill gives native hook shapes, the client trust steps and links, and explains verifying the resolved script path on plugin upgrades. Pin the paragraphs on capture, setup and auto consent in `skills/milestone/process-phase/SKILL.md`, `skills/milestone/process-milestone/SKILL.md` and `skills/coders/SKILL.md`. Verify both generated distributions. Model a project-local `.codex/hooks.json` with `UserPromptSubmit` and `Stop` and Codex hook review, and a `.claude/settings.local.json` with those lifecycle events, workspace trust and the read-only Claude hook browser. If the event cwd and requested repo resolve to different Git worktrees, fix the session context before retrying. A globally active source may be recognized. This phase proposes worktree-local setup. At install or upgrade, check the actual script and interpreter paths before offering setup. The generated examples use explicit placeholders for the resolved command. In a concrete proposal replace all placeholders with real, quoted paths. In particular, no generated hook command may rely on `CLAUDE_PLUGIN_ROOT` being available at hook execution. (r3)

## Decisions

| ID | Question | Tradeoff | Ruling |
|---|---|---|---|
| D1 | How is setup consent recorded? | Explicit matching authorization costs one choice; folding it into delegated gates permits local config changes the owner did not approve. | Delegated approval (auto=true), 2026-12-08. Require explicit consent for the current client and checkout, including under auto. Offer Skip setup with completion pending. |
| D2 | What proves a working source? | Fresh entry evidence costs the native prompt boundary; a remembered hook can be stale and earlier runs cannot cross activations. | Delegated approval (auto=true), 2026-12-08. Require a fresh entry check against the present binding, session and worktree. |
| D3 | When can the phase record completion? | The completed gate can require recovery, while an open run gives no proof of usage. | Delegated approval (auto=true), 2026-12-08. Require the matching completed check with an observed implementation row. |
| D4 | Which user scope and controller apply? | Local config limits exposure; an available equivalent controller avoids native trust changes. Use the actual authorized source and record boundary evidence. | Delegated approval (auto=true), 2026-12-08. Use the separately authorized worktree-local Codex definitions and their private journal. Trust and measured evidence remain mandatory. |

## Verification selection

| ID | File or evidence | Case and expected result |
|---|---|---|
| V1 | `notes/capture-workflow-cases.md`, auto plus missing-source cases for Codex and Claude | Each asks once before changes and supplies the exact hook settings path, event command, private data and trust action. The read-only scenario records zero config writes. A local-only choice is available. |
| V2 | Same ledger, fresh successful submit | Entry exit 0 and no setup question. Replacing that witness with a previous binding does not allow implementation. |
| V3 | Same ledger, decline, trust pending and unsupported client | No setup side effect and completion refused, with a different next action for each input. |
| V4 | Same ledger, submit with missing stop or usage | Entry exits 0, completed check exits 1, no phase completion. |
| V5 | Retained phase review of generated candidate and scenario ledger | Independent reviewer applies the generated skill text to the inputs in `notes/capture-scenario-inputs.md` before consulting the author's outcomes. Retain the result for all scenarios and name any untested surface. |
| V6 | Sanitized arm, entry and completed outputs for this phase | Commands exit 0 with a matching worktree, driver session and run; completed output contains at least one implementation observation. A failed actual run is a blocker that a fixture cannot clear. |
| V7 | Plugin build, strict current and changed component index, staged commit and phase reachability commands | Applicable checks exit 0. Compare both generated distributions and sites. Resolve and quote proposed paths without relying on a plugin environment variable (r3). |
| V8 | `python3.12 -B -m unittest discover -s tests -p test_usage_capture.py -q` | Exits 0. Contains cross-activation refusal, entry and completed result controls. Broader replay follows milestone-close cadence. |

| V9 (r3) | `tests/test_coders.py`, `tests/test_plugins.py` | Direct skill and generated plugin consumer tests exit 0. |
| V10 (r3) | Scenario input file and separate outcomes ledger | A stale interpreter or script path requires a revised proposal before editing config. A submit hook for a different worktree does not clear entry and calls for reopening the correct checkout. |

| Selection | Input boundary | Disposition and invalidation |
|---|---|---|
| V1–V5 and V10 | Exact generated skill text and declared scenarios | Run after regeneration. Re-run affected scenarios if a decision, example or generated text changes. |
| V6 | Actual linked worktree, journal binding, driver and live events | Required. A new activation, device, source or worktree is checked in its own turn. Fixture status cannot substitute. |
| V7 | Staged authored and generated paths, index and phase start | Required. Run `python3.12 devtools/build_plugins.py --check`, `python3.12 plugins/dvtm/skills/components/scripts/components_index.py --check --strict`, its `changed --base 425b570 --strict`, `python3.12 skills/commit-checks/scripts/check.py --staged` and `python3.12 plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/ask-phase-capture-hooks/notes/reach-start.json`. Re-run affected gates after a staged path, index, generated text or target changes. |
| V8 and V9 | Capture CLI, generated markdown and direct skill consumers | Required. Run V8 and `python -m pytest -p no:cacheprovider tests/test_coders.py tests/test_plugins.py -q` using the project test environment. Re-run focused consumers when the bytes they read change. |
| Milestone close | Historical suite | Keep at the project close cadence. No broad replay at phase entry. |

The sibling `codex/enforce-token-tracking-close` branch edits the same auto-mode text in `docs/milestone.html`. When reconciling the two, retain both the native prompt boundary and the explicit setup consent. The phase's site gate checks those two requirements. (r3)

## Out of scope

An installer, plugin hook registration, a new controller, token adapter changes, private format changes, approval for another project, universal support and a claim that installing the plugin creates hook files.

## Boundary

The PR #106 review did not observe native Claude Code and interactive Codex hook firing under 0.1.76 or an end-to-end measured phase under that text. Evidence is specific to the actual driver and linked worktree used here. Synthetic or paper cases exercise the decision and known CLI outcomes and carry no claim about another client's real firing.

## Size

Approximately 40 to 80 authored skill and site lines, plus the scenario ledger and generated copies. No new runtime implementation is planned.

## Approval instrument

This prose is the approval instrument. The plan gate is committed at `0fd67a3`. The companion ruling records the exact digest and the implementability sweep. Previous packets remain available in the review record or in Git.
