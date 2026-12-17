# Phase 4 · Resume a roadmap safely

## 1. Status

Delegated approval (auto=true), 2026-12-17. See [ruling](phase-4-gate.md).

## 2. Provenance

[Plan](parallel-milestones-plan.md) §§2–5 and G4–G5. [004](../004-phase-3.md) records the changed-input chain, phase-3-r1 F1–F2 repairs and the narrowed CI instruction. [Entry](../evidence/phase-4/entry.md) covers component reuse. No independent spec review.

## 3. Obligations

Discharge O7 and A5 with interruption cases 1–2. Carry plan-r1 F7 into the independent clone refusal. O8 and A6 require case 3 and both installations. Case 4 repeats A4 after cache loss. Answer the phase 3 takeover question and preserve the three close questions.

dvt-obligation {"id":"O7","producer":"phase-4","consumer":"phase-4"}

## 4. Standing rules

- A script change comes with a test. Exercise roadmap.py status and resume entry, dispatch.py reconciliation and any worker.py changes from test_process_roadmap.py. Reuse test_process_roadmap_dispatch.py subprocess host fixtures.
- The plugins are rebuilt, and released under a new version. Bump both plugins, regenerate the index and check build. No tag.
- A wording change says what prompted it. Explain the held reservations left by interrupted dispatch, and the owner journey.
- Shared skills stay general. Keep the example illustrative. Require ordinary host observations and configured roots.
- Both agents read the same file. Verify process-roadmap launcher paths and invocation from Claude Code and Codex in both installations.
- Captures on the site are real output. Use prose on the site and retain a redacted test trace in milestone evidence.
- The page that describes it is updated too. Update docs/milestone.html, README.md and shipped instructions. No change to adoption or contribution commands.

## 5. Goal

One authorized resume must restore progress without duplicate launches or lost charges. A status inquiry must be safe without any available supervisor.

## 6. Design

Extend the existing roadmap entry, dispatch loop and trusted supervisor contract. Status uses the read-only proof reader and reports active, waiting and unavailable observations, verified inputs and next action. Never create a lock or checkpoint for status. Resume takes its selection and limit from a trusted saved run. Compare fresh grant, project, provider, manifest, selection and limit. Require the host to authenticate its durable private snapshot including attempts, operation state, exclusive takeover and usage. Treat absence as missing integration. Never infer identity from PID alone.

Reconcile the complete saved operation set with shared owners under generation checks. Replay Git records including supersessions from scratch. Match attempts to checkout, ref, unit, latest ticket, slot and binding. For live processes reattach to the handle and wait for normal settlement. For confirmed stops check private settlement, receipt or absence of unauthorized effects, checkout cleanliness and history before release or retry. Preserve accepted writer pins across a lost checkpoint. Retain ambiguous reservations and block duplicate work. Require exclusive transfer evidence for handoff. No remote lock service. Recompute eligibility via the existing coordinator. Keep ordinary run and single-phase routes compatible.

dvt-premises {"claims":{"stop":{"kind":"assumption","statement":"The host can lack a complete operation history after interruption."}},"depends":[]}
dvt-observations {}

## 7. Decisions

D1. Require trusted durable operation reconciliation before resume. Distinguish live attachment from verified stop.
D2. Protect the original writer until exclusion is verified. Require transfer for a different machine. Do not infer safety from empty local state.
D3. Derive progress from committed proofs and reuse the current host interface with explicit resume callbacks. Keep status read-only.
D4. Continue measured fixture-first work, shared budgets and independent Gemini diff and close review. Retain minimal CI on this Mac.

## 8. Tests

Use uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py -k resume -q for the focused cases, selecting the standalone case first for expected failure and the installed journey and recovery controls after implementation for exit 0. Retain actual redacted event evidence for both installations. Check generated copies with uv run --no-project --python 3.11 python devtools/build_plugins.py --check and mandatory staged hook, expect 0. The owner narrowed G4, G5 and local closure CI to smoke tests. Defer broad parity, handoff, usage, sync and full tests. Keep hosted trigger unchanged.

Implementability sweep found that the existing host can pause at each effect and retains tickets. Reuse these barriers and actual Git commits with a synthetic trusted account. A missing local owner cannot exclude another clone. Require an authenticated saved scope even on a clean resume.

## 9. Out of scope

No automatic integration, new credential storage, network trial, distributed lock, editing older records, push or release.

## 10. Size

Reuse the existing scheduler and harness. Include metadata, generated copies and index movement separately.

dvt-estimate {"source":[400,3200],"tests":[180,1350],"fixtures":[1,200],"generated":[320,2500]}

## 11. Approval instrument

Bind [stories](phase-4-corpus/README.md), [answers](phase-4-answers/README.md), plan and spec under [intake](auto-intake.md). Five of 40 measured attempts including one of eight qualifications used. One of eight Gemini reviews used.
