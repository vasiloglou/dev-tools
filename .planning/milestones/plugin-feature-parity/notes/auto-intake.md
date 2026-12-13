# Plugin feature parity · automatic execution

## December 12, 2026 · Scope and authority

The owner invoked `/dvt:process-milestone auto=true` in the thread for plugin-feature-parity. The installed coordinator is dvtm:process-milestone 0.1.96. This is a resume. The existing personal plan ruling in [001-plan](../001-plan.md) continues to govern the approved plan. The later instruction delegates phase and close rulings and in-scope amendments through close unless revoked. It supersedes the manual gate procedure in the draft. No approval from another milestone applies.

The previous one-round plan review permission has been used. Continue sequentially with local preparation while the owner selects the scope of measured driver access, mandatory reviews and local commits. No optional panel, optional spec review, coder trial, tool update, exhaustive historical lane, external posting, push, merge, release or client settings change is selected. A verified implementation turn must precede any accepted implementation evidence. Raw session data stays outside Git.

## December 12, 2026 · Phase 1 readiness

[Delegated phase 1 approval](phase-1-ruling.md) selects the fixture corpus and decisions D2, D4 and D6. The original owner plan approval is unchanged. Before any implementation, the following checks ran in the milestone worktree at 34a21502 using the released 0.1.96 plugin where indicated. The test environment used the project-pinned GND revision. These observations cover the unchanged baseline only.

| Check | Exit |
|---|---:|
| Installed commit-checks install.py --phase-readiness --root . --target origin/main | 0 |
| Installed usage_capture.py check --repo DIR --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED | 1 |
| uv run --no-project --python 3.11 python devtools/build_plugins.py --check | 0 |
| uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict | 0 |
| uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py | 0 |

The implementation entry check reported “arm the implementation worktree for this milestone and phase before its next prompt”. This chat started in the original checkout, while the milestone is in the linked worktree. No submit and stop integration is configured in that worktree. Do not treat this coordinator turn as measured implementation.

To resume, use the authorized source for a fresh implementation turn in the linked worktree. Arm before submit, verify the active driver at entry, then verify the completed run and observed usage before advancing. A supervised App Server driver, independently billed reviews, and local Git commits were offered separately in this thread. No such permission has been inferred from auto mode. The phase record remains pending.

## December 12, 2026 · Owner response

The owner replied “approved” to the pending three-part permission request in the same conversation. This supersedes the pending entries above for plugin-feature-parity.

- Use one supervised Codex implementation driver at a time through Codex App Server over stdio in the parity worktree. Read only that driver's own session trace under the local Codex sessions directory. Record counters and coverage in the private plugin-feature-parity.json journal outside Git. No persistent client changes.
- Allow one read-only Claude Code review per phase and one close review with claude-fable-5-2 at high effort, at most ten total. No additional paid rounds.
- Make local evidence, test and implementation commits on codex/plugin-feature-parity only. No push, posting, merge into main or publication.

The topic branch advanced without replaying local commits to 16672573, the version-only 0.2.0 release. The approved phase entry state remains anchored at 34a21502. Use the updated merge base for cumulative checks.
