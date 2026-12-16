# Close repair to phase 2 of desktop-usage-capture

The owner delegated the milestone gates with auto=true. The plan, phase-2-spec.md and phase-2-gate.md still bind O3 and O5. The first close opinion at b57b1988 predates this discovery. Preserve the numbered records and correct 003-phase-2.md in a separate repair record.

The full macOS run found a blocking synced-layout regression. tests/test_from_gsd.py::test_a_converted_project_passes_the_phase_tools_check exited 1 on a29cffd0 with a missing references/verify.md relative to coders, and 0 on 31a88c74. check_skill interprets backticked relative reference paths locally. The target belongs to the roadmap skill instead. Searches for check_skill, references and sync confirmed the existing check and conversion corpus. Keep both.

Delegated approval (auto=true) covers replacing that sentence in skills/coders/SKILL.md, retaining the canonical link and the opt-in decision requirement, rebuilding both installations and refreshing the catalog and pins. No new capability or change to the checker. Use the approved measured route and prior ceilings. Expected cost is one sentence plus packaging. Require the existing red test, conversion, sync, installed guides, usage and parity gates, fresh entry and observed stop. Recheck the corrected source in a new independent integrated review. Keep the slow run on its recorded commit and check impacted cases against the correction. No claim of a clean slow run if any case fails.

## 2026-12-16 compatibility test

The macOS run exposed one further blocking compatibility assertion in test_off_mode_matches_pre_milestone_phase_commands_with_a_side_branch. It exited 0 at 31a88c74 and 1 at 73b0008e. A verbose diff confirmed only the new usage object was additional. The old invocation runs an unsynced source script against a separate legacy checkout. The settings file cannot be resolved inside the target, so retaining pending is correct for that layout.

Delegated approval (auto=true) under O1 and O5 covers only an exact assertion of all four new fields for status in this test, followed by the existing equality check for every prior output and transition. No runtime relaxation or change of authority. Use a fresh measured turn in phase 1. Keep the same gate set and check the changed test, both installed status matrices, both guide examples and synced status. Include this change and the corrected selection reference in the combined repair review.
