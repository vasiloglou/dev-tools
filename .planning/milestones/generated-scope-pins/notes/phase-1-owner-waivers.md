# Phases 1–2 owner waivers

On 2026-12-21, in this milestone's conversation, the owner was asked how phases 1–2 should handle the capture and readiness holds. The options were "Waive both; implement" and "Set up capture first". The owner answered:

> Waive both; implement (Recommended)

- **Usage capture.** No submit or stop capture source is configured for the Claude Code driver session. The owner accepts implementation without a measured driver run. Each phase record reports this as a capture gap: unmeasured, not observed.
- **Commit-checks readiness.** `install.py --phase-readiness` exited 1, because core.hooksPath runs the release's check.py rather than the project's hook line. The owner grants a phase-scoped exception for phases 1 and 2. The global hook still runs the regex review, component index and component search on every commit.

Neither waiver extends beyond phases 1 and 2 of generated-scope-pins.
