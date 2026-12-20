# Phase 1 owner waivers

2026-12-19, in this milestone's conversation. Asked "How should phase 1 handle the capture and readiness holds?", with the options "Waive both; implement" and "Set up capture first", the owner answered:

> Waive both; implement

- **Usage capture.** The Claude Code driver session has no capture source, and the released dvtm 0.2.95 cannot bind a Claude Code turn without DVT_CURRENT_TURN (issue 231; the fix is in unmerged PR 232). The owner accepts implementation without a measured driver run. The phase record reports this as a capture gap: unmeasured, not observed.
- **Commit-checks readiness.** `install.py --phase-readiness` exited 1: core.hooksPath runs a Codex marketplace copy of check.py rather than the project's hook line. The owner grants a phase-scoped exception for phase 1. The hook still ran the regex review, component index and component search on every commit.

Neither waiver extends beyond phase 1 of ci-scope-approval.
