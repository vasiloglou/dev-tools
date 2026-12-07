# Phase 3 review (round 1): scoped capture, lifecycle outcomes, overlapping history and review-text compatibility

All 12 files match the SHA-256 values in the brief. `./check-packet` prints "Review packet digests verified" and passes: 5 of 5 capture tests and 10 of 10 accounting tests. I didn't look at the earlier `FINDINGS.md`, `review.md` or `review.log` in the round folder. I didn't run the live witness driver or open any private traces. The probes used synthetic Git repositories in a temporary folder that deleted itself afterwards, and nothing in the packet was changed.

## 1. Findings

**F1 — A child transcript is credited to the parent without any check that they're related.** `skills/coders/scripts/usage_capture.py:115-116`, reached from `:149`.
- **What's wrong:** for `SubagentStop`, `child=True` turns off both the session check and the Codex turn check. Any transcript under the trace root, in the same worktree and time window, gets counted as the open run's subagent usage. The spec says to "count child usage only when native metadata corroborates its parent or a subgroup registration". The code never looks at the parent.
- **Reproduced:** arm `phase-1`, send `UserPromptSubmit` for session `parent`, then `SubagentStop` with `agent_transcript_path` pointing at a transcript whose `sessionId` is `UNRELATED-session` (999 input tokens). The journal recorded `[('subagent', <digest of the unrelated session>, 999)]` against the parent's phase-1 run. It should have recorded nothing, or flagged the rows as unconfirmed.
- **Consequence:** another session's tokens can be charged to this phase.

**F2 — Captured runs from a removed worktree vanish from the import, and nothing counts them.** `skills/coders/scripts/usage_accounting.py:394-396`.
- **What's wrong:** `merge_capture` keeps only runs whose worktree is still listed by `git worktree list`. Linked phase worktrees are normally removed after merge, and their runs are then dropped silently. There's no issue counter, no status and no unavailable entry. Phase 2's rule (`test_deleted_project_directory_is_visible…`) is that a deleted directory stays visible.
- **Reproduced:** arm a linked worktree as `phase-2` and capture one Claude turn (50 tokens). Importing with `--journal`, then removing the linked worktree with `git worktree remove` and importing again:

  | Import | Observations | `assigned_by_phase` | `capture` | Issues |
  |---|---|---|---|---|
  | Worktree present | 1 | `{'phase-2': 1}` | `statuses {'completed': 1}` | none |
  | Worktree removed | 0 | `{}` | `statuses {}`, `unavailable` 0 | none |

  The second import should have counted the run as dropped or out of scope.

**F3 — Different causes of missing usage all look the same in the journal.** `usage_capture.py:103, 106, 109` and `:242`.
- **What's wrong:** these four cases each record `('completed', 'unavailable', 0)` with no reason field:
  - no transcript path was sent;
  - the path is outside `--trace-root`;
  - the transcript writer is unsupported (`2.1.335`);
  - the stream counters were invalid.
- `measure_trace` builds an `issues` counter and then throws it away. The review path catches `ValueError` and still records `completed`.
- The spec asks for transparency about "any unsupported usage path" and says optional-capture failures should "record a measurement problem".
- **Reproduced** for the first three cases. A correctly placed supported transcript gave `observed`, 1 observation. The invalid-counter case (`:242`) is from reading only.
- **Consequence:** "unavailable" is accurate but tells the operator nothing about why, so it can't be fixed or audited from the journal.

**F4 — A capture setup error stops the review from running at all.** `usage_capture.py:230`; read only, not run.
- **What's wrong:** if the worktree isn't armed, or the journal directory isn't private (`transaction`), `capture_review` raises `ValueError` before the reviewer starts. `watch` then marks the round `failed`. Spec: "Failures in optional capture preserve the review's own result."
- **Consequence:** a typo in the journal path or a missing `arm` means no review is produced.

**F5 (minor, debatable) — A duplicated Claude `UserPromptSubmit` leaves a false "interrupted" run.**
- **Reproduced:** sending the event twice for one session and then `Stop` gives `[('interrupted','unavailable'), ('completed','observed')]`. Codex is protected because its run id comes from the turn; Claude's run id includes the time.
- The spec does allow an explicit status for overlapping bindings, so this is minor. Still, spec check 3 lists "duplicate callbacks", and no test covers them for Claude.

**Style (no breaking input found):**
- `usage_accounting.py:20` adds `"0.173.0"` to the supported Codex writers. Nothing in the tests uses it, so it looks fitted to the live witness. Each row does record its `source_version`, so it stays visible.
- `phase-3-stream-witness.py` rebuilds the Claude project folder name with the same regex as `source_paths` (`usage_accounting.py:110`). That's a duplicate matcher, but only in a notes script.
- The witness sends `UserPromptSubmit` only after `turn/start` returns, and it turns off the client's own hooks (`features.hooks=false`). So the live evidence covers the two controllers, not the installed terminal hooks. The spec amendment says so openly.

## 2. Checked and found true
- **Phase scoping:** an open turn keeps the settings it started with even if the phase is re-armed (tests plus reading). Codex rows match the exact root turn through the same `codex:`+turn digest on both sides.
- **Worktree scoping:** `hook` maps `cwd` through `git_owner`, so a nested repository that isn't armed is ignored. The same session in two worktrees stays separate. Hooks running at the same time are serialized by `flock` and an atomic replace.
- **Review text:** `review.md` bytes and digest are unchanged for both reviewers (tested). The Codex `--json` insertion and the Claude insertion before `--` fit the fixed argv built in `command()`.
- **Counting once:** review summary sessions use the same `harness:session` digest as history rows, so the suppression lines up. Interactive rows suppress identical history rows by id plus `equivalent`. A response bound to two different phases is left unassigned (tested).
- **Timestamps:** the window comparison works on UTC `isoformat()` text from both sides. I checked the case where microseconds are zero.
- **Matchers I checked:**
  - `SLUG` and `PHASE` describe flat tokens completely;
  - `END_EVENTS` maps fixed protocol names;
  - `decode` rejects JSON lines that aren't objects, so stream parsing doesn't crash on them.

## 3. Could not check
- The live evidence JSON: its journal and review hashes point at private files I was told not to open.
- `tests/test_review_tool.py`: it isn't in the packet.
- Whether the real Codex `Interrupt` and Claude `SubagentStop` payloads look like the spec says.
- Whether the plugin copies match: they aren't in the packet.

I couldn't write a plan file or call ExitPlanMode because those tools weren't available, so this report is the whole output.

VERDICT: CHANGES_REQUESTED
