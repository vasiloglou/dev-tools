# Phase 2 — Prompt context and hook wiring

Status: delegated approval (auto=true), December 11, 2026.

The approved milestone plan §§0, 2–6, 9–10 and phase 1 record 002 govern this phase. Base c9fe2620. The owner authorized measured Codex work, Gate B/C harness checks, 80 Gate D traces, and one Gemini review for each remaining phase and at close. Gemini reviews the phase diff. The spec and fixture cases below are the approval instrument.

| Obligation | Verification |
|---|---|
| R2, F4, N7: plugin, sync, mixed delivery and single-harness setup and upgrades | B1–B4, B8 |
| R3: one bounded context, selected worktree and workflow, unknown when binding is ambiguous | B5–B8 |
| R6: observe execution independently from the reply; isolate opt-out | B8 |
| R7: setup, trust, version upgrade, recheck public adoption guidance and both generated plugins | B1, B4, B8 and parity |
| Phase 1 boundary and plan §0: policy stays with adopter; routing cannot grant approval | B5–B7, no write or delegation decision in output |

## Standing rules

A script change comes with a test: first run the B cases against the phase 1 tree. The plugins are rebuilt, and released under a new version: bump and rebuild when the product skill changes. A wording change says what prompted it: phase 1 doctor currently says prompt hooks come later. Shared skills stay general: derive delivery and policy from the selected worktree. Both agents read the same file: one reader, separate registration destinations. Captures on the site are real output: use setup commands and retained smoke evidence for claims. The page that describes it is updated too: update README, docs/adopt.html, routing skill guidance and the example adoption paths where needed.

## Design and decisions

| Capability and index searches | Decision |
|---|---|
| Repository configuration: configure workflow routing, planning root | Adapt routing.setup's existing validated artifact selection, preview, apply, doctor, conflict checks and atomic replacement. |
| Hook reconciliation: install hook, hook configuration | Adapt commits.install's ownership checks to JSON handler arrays. A Git hook installation cannot manage these arrays. |
| Callback state: phase status, planning root; repository search for UserPromptSubmit | Reuse phase.state semantics and project-bound planning roots. coders.capture receives the same event but observes usage and has a separate lifecycle. |

D1. Register a repo-local stable companion command for UserPromptSubmit during normal routing setup. Derive it from delivered bytes and ownership evidence. A plugin cache version or the driver machine's home path must not be baked into committed config. Resolve relative to the actual project root in fresh clones, nested launch directories, moved checkouts and linked worktrees. If companion content drifts, report a conflict before writes.

D2. Reconcile one owned handler for each enabled harness in .codex/hooks.json or .claude/settings.json. Validate the entire proposed change before writing. Preserve unrelated settings, handlers, event ordering and disabled harness data. Track exactly the owned bytes/handler shape. Remove a previously installed owned entry when routing is explicitly disabled for that harness. Refuse duplicate, malformed or edited managed definitions. Only repair stale paths when proven owned; never remove a lookalike by substring. Byte-identical inputs on reapply produce zero changes. Doctor distinguishes configured from observed execution/trust and gives the exact corrective action.

D3. Shared callback interface: a local command accepting harness codex|claude and one JSON event on stdin, emitting either nothing or one JSON object with hookSpecificOutput.hookEventName=UserPromptSubmit and hookSpecificOutput.additionalContext. Route using the event worktree and selected config; never store, echo, execute or transmit the prompt. Unknown phase/gate is explicit for opted-in projects. In roadmap mode consult authoritative state; in milestone mode bind only unambiguous records to their scope and revision. Use bounded identifiers and enumerated statuses, never lift free-form planning prose into context. Invalid event or unrelated checkout yields silence. No authorization to mutate follows from any hook output.

D4. Test floor: Codex CLI 0.174.0 and Claude Code 2.1.337 (actual installed versions). Target 1 second p95 wall time over 20 local callback processes on a small fixture, hard stop at 2 seconds for internal lookups and at most 2 KiB output. Include startup. Pin fixture, command, timings and observed environment. Hook transport follows the documented UserPromptSubmit additionalContext envelope. [Codex](https://learn.chatgpt.com/docs/hooks#userpromptsubmit) · [Claude Code](https://code.claude.com/docs/en/hooks#userpromptsubmit)

## Acceptance corpus and gates

| Case | Fixture and expected observation |
|---|---|
| B1 | Fresh plugin/sync, mixed in both directions and one disabled harness: preview is read-only, apply exits 0, each enabled harness has exactly one owned handler and repeat apply has an empty diff. |
| B2 | Pre-existing unrelated submit and stop handlers/settings survive. A hand-edited or duplicate owned handler, malformed JSON or redirected destination refuses all changes. |
| B3 | Positively identified stale managed command upgrades once. A similar adopter command survives. Interruption followed by reapply converges or reports the precise repair. |
| B4 | A moved checkout and fresh clone with the selected delivery restored can execute the same committed command. Missing required companion or delivery is diagnosed. Reload/restart or re-trust advice is specific to the harness; file presence alone cannot establish activation. |
| B5 | Roadmap active state, milestone uniquely bound state, missing, stale, conflicting records and sibling worktrees produce scoped facts or explicit unknown. No approved result from prose, prompt data or a stale binding. |
| B6 | Disabled/unrelated repo and malformed or different event produce no routing context. Prompt canary and untrusted free-form fields are absent from output, repo files and routing logs. |
| B7 | One bounded result per event; timed local runs stay within D4. Wrong worktree and fabricated evidence must fail negative controls. |
| B8 | Real trusted project fixtures in both harnesses emit context once before the model responds; an existing handler still runs. Unrelated repo control emits none. Retain sanitized native hook evidence, invocation versions and fixture hashes. A reply claiming success is insufficient. |

Run python -m pytest tests/test_workflow_routing_hooks.py tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py -q with Python 3.12 and pinned GND, then build_plugins.py --check and components_index.py --check --strict. Run the phase's real smoke collector against disposable installed fixtures. Separate the native observations from offline adapter tests. Estimate 250–500 product lines plus fixtures and the smoke collector. Broad CI remains at milestone close.

## Implementability sweep

Both pinned harnesses expose UserPromptSubmit and additionalContext. Git worktree roots, delivery selection and callback process output can be observed independently. Existing unknown state can therefore be represented without designing new approval semantics. Runtime trust and callback delivery still need a real witness. Issue #126's owner policy is already in force.
