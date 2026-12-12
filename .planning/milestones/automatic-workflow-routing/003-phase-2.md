---
milestone: automatic-workflow-routing
station: phase-2
skill: process-phase
scope: phase-2
date: 2026-12-11
gates:
  - command: python -m pytest tests/test_workflow_routing_hooks.py tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py -q -s --tb=short
    exit: 0
    output: 327 passed
  - command: python tests/workflow_routing/run_hook_smoke.py --harness codex --output HOST_SMOKE
    exit: 0
  - command: python tests/workflow_routing/run_hook_smoke.py --harness claude --output HOST_SMOKE
    exit: 1
    output: account-limit in both cases
---

# Phase 2 — Prompt context and hook wiring

The delegated spec is in notes/phase-2-spec.md. Measured Codex implementation started with 30 failing corpus cases. The completed run captured 66 observations. The focused suite, generated plugins, strict component index, staged checks and cumulative and local reachability checks exited 0. See evidence/phase-2 for the commands, logs, fixture hashes, measurement and native event positions.

## Gate B

Both installed harnesses delivered the expected context once in the opted-in checkout, delivered none in the unrelated checkout and ran the existing handler once in each. Codex produced model output. In the independent Claude native run the opted-in submit callbacks completed at positions 2 and 3 before the provider rejection at position 5. The unrelated handler completed at 1 before rejection at 3. The provider reported its weekly quota. The smoke command requires successful inference and exited 1 on Claude. Gate B covers native hook delivery before inference. The retained native traces meet that criterion. Gate C and D model behavior remains to be measured independently.

## Review and refactoring review

Gemini approved the frozen implementation with no findings in notes/reviews/phase-2-r1. The setup writer retains ownership of the apply transaction. Hook reconciliation is isolated in hook_setup.py. The deployed companion reads bounded local inputs and emits enumerated state. The shared adapter is copied into each release by the plugin builder. The self-contained runtime and setup script each require a JSON duplicate-key check in their own deployment context. No refactor was assigned.

## Refuted premises

A provider quota rejection can occur after the native harness has delivered routing context. The smoke exit alone does not localize a routing failure.

## Open questions

Phase 3 must measure which native write surfaces support explicit denial or allow, including pending approval and planning-only work. Phase 4 retains the full installed-artifact matrix.
