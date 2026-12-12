# Phase 1 capture workflow cases

The inputs are in [capture-scenario-inputs.md](capture-scenario-inputs.md). These are the coordinator's expected outcomes. The independent reviewer receives the inputs and candidate skill text before this ledger is added to the worktree.

| Case | Expected decision and evidence |
|---|---|
| A | Ask once in auto mode. Give the concrete local Codex hooks.json path, submit and stop definitions, resolved executable and adapter, journal, trace root and client hook review. Wait for explicit setup consent and native trust. Require entry after arming and a completed observed check. |
| B | Ask once in auto mode with a concrete local Claude settings path and command hook definitions. Name the workspace trust and settings verification actions. No client settings writes before setup consent. Require the same entry and completed checks. |
| C | Reuse the source after the fresh entry check exits 0. Retain the run ID and verify it after the turn ends. No setup question. |
| D | Keep client configuration as it is. Independent preparation may continue and phase completion stays pending. |
| E | Identify the exact trust action or client limit. Phase completion stays pending. |
| F | Report that the required lifecycle interface is unavailable. Offer no controller unless one is installed and supported. Phase completion stays pending. |
| G | Treat the completed check's exit 1 as a refusal. Diagnose the stop event, binding, allowed trace root or writer, then verify a new measured turn. |
| H | Verify the resolved paths against the current installation. Propose the corrected definitions and obtain authorization for that change before editing. |
| I | Align the driver working directory and checker with the armed linked worktree. Evidence from the main checkout cannot satisfy entry. |

Cases A–I are read-only workflow decisions. Runtime controls and the live App Server implementation evidence establish the check behavior independently. Native hook firing remains client-specific.

Claude Code independently replayed A–I in phase-1-r1. Its outcomes match the case decisions above. It saw the intake hunk ahead of its replay, which contained no expected outcomes. Round two rechecked the changed controller consent and recovery behavior in the integrated product. The synthetic case G recovery also reproduced locally by using the existing capture test fixture.
