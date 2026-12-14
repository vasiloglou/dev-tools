# Phase 5 · Installed intake and two-milestone journey

## 1. Status

Awaiting owner review under auto=true. No permission to use the feature for its own implementation.

## 2. Provenance

[Plan](milestone-permissions-plan.md) §§0–10 at e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513. Start at 06d1ace34c27c9bb4e7d9bdbcdede63f90838e74. The [plan ruling](../001-plan.md), [intake](auto-intake.md), [reviewer amendment](reviewer-change.md) and first four phase records apply. Phase 4 round 2 approved its repair packet. No earlier opinion covers this phase.

Released dvtm 0.2.14 resolved milestone. Admission, hook readiness and reach begin exited 0. The managed hook is active and reach enforcement starts at origin/main. Searches 165cc12ad7d44481a76c521c6285c7b0 and 730f44ab2e8340f999fca76123c39f8f located the existing comparison, signed ledger, capture verifier and router. Reuse those components. Add a separate intake module and an installed journey because no existing path combines those decisions.

## 3. Obligations

| Source | Assigned work | Proof |
|---|---|---|
| Plan §§0,3–4, review F1/F7, [phase 1](../002-phase-1.md) | 5A. Choose whole alternatives and verified worktree/ref pairs. Group only material differences. | A1 and A3 question counts and exact fields |
| Plan F2/F3/F6, [phase 2](../003-phase-2.md) | 5A–B. Signed owner proof, current delegation, private restrictions and counters survive resume and transfer. | A1, A4 and dual tests |
| [Phase 3](../004-phase-3.md), plan §§5–6 | 5B–C. Diagnose the actual source before editing and keep one producer. | A2 upgrade and both usage boundaries |
| [Phase 4](../005-phase-4.md), plan F4/F5/F8 | 5B–C. Use verified local scope, live balances, installed effects and real Git. | A1–A4, two clients, two providers, six dual cases |
| Plan §§5–9, auto-workflow-gates carryover | Keep hand-off local when proof is missing. Preserve one-time intake, routing, records and redaction. | A4, legacy consumers, parity and guidance |

## 4. Standing rules

- **Owner authority.** Resolve workflow and provider before intake. Recheck private authority at each effect.
- **Independent evidence.** Measure entry and completion independently from prompts and delegation.
- **Bounded effects.** The dispatcher alone can spend. No automatic cloud route or controller.
- **Private by default.** Check exact public keys and canary absence. Keep sensitive answers in the trusted channel.
- **Paired delivery.** Exercise both providers and aliases. Preserve both empty transitional maps.
- **A script change comes with a test.** Drive the installed intake decision, restriction, comparison and plugin_parity probes with positive and refusal controls in test_milestone_permissions_journey.py. Test each new public function and changed behavior before implementing it.
- **The plugins are rebuilt, and released under a new version.** Run release_plugins.py bump and build_plugins.py --check. Maintain both inventory and parity pins and the strict index.
- **A wording change says what prompted it.** Existing intake treats each wider invocation as fresh. Explain how separately delegated milestones can reuse selected terms and when to ask.
- **Shared skills stay general.** Keep this project's reviewer choice and publication limits outside the product.
- **Both agents read the same file.** Check Codex resolved paths and Claude Code plugin-root invocation for start, coordinator, phase, hand-off and takeover.
- **Captures on the site are real output.** Add no invented output.
- **The page that describes it is updated too.** Update milestone.html, handoff.html and adopt.html alongside the skills.
- **Every feature ships in both plugins.** Check both installations, inventory, behavioral probes and digest consumers with a refusal mutation.

## 5. Goal

One verified permission decision can cover the specified actions in two independently delegated milestones without another permission question. An uncovered difference prompts only for that difference. A denial or uncertain resume cannot create an action.

## 6. Design

Use skills/milestone/process-phase/scripts/milestone_intake.py as an installed library for a trusted host outside the checkout. Keep the host assumption and limitations explicit. Bind the verified active invocation, mode, client, provider, worktree, milestone and complete requested terms. Use one read-only decision for coordinator, nested phases, hand-off and resume. Distinguish fresh scope from existing private state. No checkout flag, receipt or boolean creates authority. Resolve restrictions before offering additions. On an answer require the existing owner verification and a fresh read. Keep narrower markers durable. The comparison and public output can never dispatch.

Use GrantStore for live checks and writes and compare_scope for complete alternatives. Do not infer permission by combining choices. Distinguish differences, current refusals and technical diagnostics. Emit at most one ordered group of field names. Keep balances private and append only the bounded public scope, date, source category, action labels and outcome. Preserve native terminal decision lines and renew digests. The actual use path retains signed invocation, measurement and reservation checks. Missing mandatory authority leaves a pending gate while local preparation continues.

## 7. Decisions

Retain D1–D6. The qualified automatic review route is offline MLX only. Use a controlled transport for journeys. Use disposable signing identities and synthetic client events. No live permission or host setup changes. Keep one-time approval as default. No optional spec review.

## 8. Tests and selection

Run the following cases with dvtm and dvtp under both Codex and Claude Code. Use real linked repositories, isolated homes, current installed helpers, independent expectations and a controlled clock. Count actual emitted permission questions separately from trust diagnostics, measured turns, reviews and owner rulings.

- A1. One initial question then zero repeats, fresh second delegation, both worktrees and two allowed refs in one checkout. Check action counts and both balances after each effect. No reused ruling or usage proof.
- A2. Evict the referenced installation, inspect inherited settings, surface exact trust change, migrate real fixture bytes and verify one producer with submit and stop observations. Missing usage must refuse completion.
- A3. Change reviewer, budget, data and branch separately, then reviewer plus budget and new worktree plus branch. Assert exact groups. No offer for forbidden actions. Cover expiry, revocation, wrong repository and missing trust.
- A4. Exercise every §4 5B case including deleted notes, changed worktree, lost state, one-time proof loss, private decline, direct phase, settings alone, unverified hand-off and unavailable installation. Require zero affected uses. Check private canaries.
- Dual. Run the six §9 configurations with distinct versions. Check the active provider, one producer, unbound stop before writes, transfer and return, trust, balances and revocation. Retain phase 2 and 4 rollback controls.

Run uv run --no-project --python 3.11 --with pytest python -m pytest with tests/test_milestone_permissions_journey.py -q, then plugins, affected tools, sync, hand-off, grant, capture, action, index, toolchain and parity consumers. Require exit 0 and exact outcomes. Run the plan's G gates including merge-base exports, offline parity, strict and changed index, reach, staged, range and attribution. Full matrix on numbered close reaching main.

## 9. Out of scope

Live client discovery, human trust approval, paid qualification, native activation, new credentials, remote publication and the broader #142 audit remain outside this work.

## 10. Size

One installed module, one journey suite, existing helpers as needed, paired probes, affected guidance and generated copies. Estimate 400–900 source lines plus fixtures and generated data.

## 11. Approval instrument

A separate delegated ruling binds this spec, approved plan, admission, readiness and reach anchor. Keep the supervised measured driver, Gemini review, refactoring review and 006-phase-5.md. One independent opinion plus at most one follow-up for blocking repairs under the existing convergence rule. Close separately.
