# Phase 3 review (round 2): do the repairs close R1's findings and hold up C3?

All 14 files match the SHA-256 values in the brief. `./check-packet` passes: digests verified, 8 of 8 capture tests and 10 of 10 accounting tests. I ran it with `PYTHONDONTWRITEBYTECODE=1`, so it wrote nothing to the repository.

Every probe ran on synthetic Git repositories in a `mktemp` folder under `/tmp`, deleted afterwards. I didn't run the live witness driver or open any private traces or journals. Nothing in the packet changed.

The plan-file, Write and ExitPlanMode tools weren't available here, so this message is the whole review.

## 1. Findings

**F1 — A Claude review that fails is counted twice in the import (blocking).** `skills/coders/scripts/usage_capture.py:275`, used at `skills/coders/scripts/usage_accounting.py:410`.
- **What's wrong:** `capture_review` stores the review's usage rows whatever the exit code. It sets `summary=True` only when `code == 0`, and `merge_capture` hides the matching history rows only when `summary` is true. So a Claude reviewer that exits non-zero, but still reports `modelUsage` with a verified `session_id`, adds its own rows and keeps the session's history rows too.
- **Spec it breaks:** "A completed per-review summary and native historical rows for the exact same explicitly bound session must contribute once."
- **Reproduced:** I used a fake `claude` that prints one `result` event (session `claude-review`, 100 input tokens) and a matching history transcript row (100 input tokens).

  | Fake reviewer exit | Journal run | Import observations | `fresh_input` known | `overlap_suppressed` |
  |---|---|---|---|---|
  | 0 | completed, summary True | 1 | 100 | 1 |
  | 1 | failed, summary False | 2 | **200** | none |

- **Consequence:** every failed or stopped Claude review that reported usage doubles its tokens in the phase totals, and nothing in the issues says so. Codex isn't affected, because its reviewer runs `--ephemeral` and leaves no history rows.
- **To fix:** decide suppression by whether a verified session has usage rows, not by the exit code. Or keep the failed run's rows out of the totals.

**F2 — A Codex child event can relabel the parent's own usage as `subagent` (hardening).** `usage_capture.py:114-124`, `:130-136`.
- **What's wrong:** for Codex, the only check on a child is that the row's session equals `agent_id` and its turn equals the parent's turn. Nothing checks that `agent_id` differs from the parent `session_id`.
- **Reproduced:** `UserPromptSubmit` for thread `parent-thread`, turn `t1`; then `SubagentStop` with `agent_id="parent-thread"` and `agent_transcript_path` set to the parent's own rollout; then `Stop`. The journal holds `[('subagent', 50)]`. It should have been `implementation` and flagged `unconfirmed_child`. Because `Stop` uses `setdefault`, the wrong label stays.
- **Consequence:** with a malformed or replayed event, the parent's turn shows up as child usage in the role breakdown. Phase totals are unchanged. The Claude path doesn't have this problem, because it requires `<parent>/subagents/agent-<id>.jsonl`.

**F3 — Lifecycle events that find no open run leave no trace (hardening, against "keeps unavailable usage explicit").** `usage_capture.py:166-168`.
- **What's wrong:** when a closing or child event doesn't match exactly one open run, `hook` returns without writing anything.
- **Reproduced:** a Claude `SubagentStop` that arrives after the parent's `Stop` (as a background subagent would), with a valid `p/subagents/agent-bg.jsonl` holding 9 tokens. The run stays `completed` with `observations: []` and only the earlier `missing_transcript` reason. No `late_child` or similar count is added.
- **From reading only:** a Codex `Stop` for a turn already marked `superseded` is dropped the same way.
- **Consequence:** child usage that arrives late is missing from the captured phase, and the journal gives no sign of it. If the history importer runs with `--claude-root`, it still appears there, but as unassigned.

**Style (no breaking input found):**
- `usage_accounting.py:20`: `CODEX_WRITERS` is a fixed version list. Any other version is counted as `unsupported_source`, so the gap stays visible.
- `usage_capture.py:620` (in diff): `declared_model == "codex default"` compares against the sentinel that `review_tool.py:578` itself writes, so it isn't fitted to a fixture.
- A hook whose `cwd` is a subdirectory of the armed worktree is accepted (probe C). That matches the Phase 2 rule for subdirectories. The spec's wording ("cwd equals that worktree's repository root") is stricter.

## 2. Checked and found true

- **R1 F1, child attribution:** R1's exact repro (an unrelated transcript passed as `agent_transcript_path`) now records nothing and adds `unconfirmed_child: 1`. A child with the wrong `agent_id` is refused (test, plus probe). Except for F2, it is fixed.
- **R1 F2, worktree removal:** after `git worktree remove`, the runs are kept through the `project_identity` digest (from `git-common-dir`), and `retired_worktree_runs: 1` is reported. Runs from another repository in the same journal are left out and counted as `excluded_capture_runs: 1` (probe D). Old journals with no `project` field fall back to the worktree-list check. Fixed.
- **R1 F3, missing reasons:** `missing_transcript`, `outside_trace_root`, `missing_review_usage` and `unconfirmed_child` are kept on each run and added up in `coverage.capture.issues` (probes B and D). Fixed.
- **R1 F4, setup failure stops the review:** a journal folder with mode 0755, a journal inside the worktree, and an unarmed absent journal each give `state: done` and `usage_capture: setup_unavailable`, and the review is still produced (probes plus test). Fixed.
- **R1 F5, duplicate start:** a second Claude `UserPromptSubmit` marks the first run `superseded` with `ambiguous_start` instead of `interrupted` (test). Fixed.
- **Phase crossing and resume:** an open turn keeps the settings from its own start even after re-arming. A later prompt in the same session binds to the new phase. Interrupted, failed and completed runs are kept per worktree when two sessions run at once (tests).
- **Review argv insertion:** `review_argv` slices `argv[:2]` and uses `argv.index("--")`. Both fit the fixed argv that `command()` builds (`review_tool.py:536-547`).
- **Matchers I tried:**
  - the Claude child path check, with a path outside the `subagents` layout: refused;
  - `SLUG` on `agent_id`/`session_id`, and `PHASE`: complete grammars of flat tokens;
  - the timestamp window comparison as text, at a whole second with no microseconds: ordering holds.

## 3. Could not check

- The live evidence JSON. Its journal and review hashes refer to private files I was told not to open, so `resumed_at_phase` and `interactive_turns` are unverified.
- What the real Codex `SubagentStop`/`Interrupt` and Claude `SubagentStop` payloads look like, and whether a real `claude -p` exits non-zero after printing a `result` with `modelUsage`. F1 assumes it can (`is_error` results exist).
- The plugin copies, `tests/test_review_tool.py` and the plugin tests. They aren't in the packet.

VERDICT: CHANGES_REQUESTED
