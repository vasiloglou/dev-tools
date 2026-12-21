# Phase 3 owner waivers

On 2026-12-21, in this milestone's conversation, the owner was asked how phase 3 should handle the commit-checks readiness and capture holds. The options were "Waive both for phase 3" and "Stop before phase 3". The owner answered:

> Waive both for phase 3 (Recommended)

- **Usage capture.** No capture source is configured for the Claude Code driver session. The phase record reports an unmeasured driver run (a capture gap).
- **Commit-checks readiness.** `install.py --phase-readiness` from the installed dvtm 0.2.104 exited 1, with hook state "missing": the global pre-commit lacks the project's hook line. The owner grants a phase-scoped exception. The global hook still runs the regex review, component index and component search on every commit.

These waivers cover phase 3 of generated-scope-pins only.
