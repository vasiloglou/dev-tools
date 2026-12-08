# Review of the plan-r2 brief: entry and completion contracts against the released capture code

Both files match the SHA-256 values the brief names, at HEAD `347b915`. I only read, apart from one in-memory Python check that wrote no files. I did not touch the repository or the round's folder (`review.md` and `FINDINGS.md` there are still unfilled).

## 1. Findings

**F1. The phase spec and the plan disagree on what a binding holds** (completeness)
- **Where:** `phase-1-spec.md:21` says "Bind worktree and harness before the first development prompt". `enforce-phase-token-tracking-plan.md:41` allows only "one optional activation timestamp" to be added to bindings.
- **What is wrong:** a binding today (`skills/coders/scripts/usage_capture.py:75-78`) has no harness field. A run gets its harness from the hook's `--harness` argument (`usage_capture.py:319`). The plan's completion check still has to "exclude different harnesses" (spec line 21), and neither document says where the check gets the active harness from.
- **Observable consequence:** whoever implements this either adds a second binding field, which breaks the plan, or invents a `--harness` argument on the check. If neither happens, a finished Claude turn in the same checkout satisfies a Codex driver's check.
- **Reproduce:** read only; compare the lines above.

**F2. The entry and completion checks cannot tell which session is calling** (hardening)
- **Where:** `plan.md:39` ("Check an open driver run for the active phase and harness").
- **What is wrong:** a run's session is a hashed id taken from the hook's payload (`usage_capture.py:148`, `:92`). The agent running the check has no session input, so the check can only ask whether some open run exists in the checkout with the right harness and activation.
- **Observable consequence:**
  1. Session A arms phase-N and checks in the same turn, without crossing a prompt boundary.
  2. Session B, the same harness in the same worktree, submits any prompt after the arm.
  3. A's entry check passes on B's open run.
  4. A's completion check later passes on B's finished run, although none of A's tokens were measured.
- **Reproduce:** read only. I did not run it, because running it means writing a journal and a git worktree.

**F3. The promised refusal remedy does not work for Claude or for Homebrew Codex** (blocking for the "actionable diagnostics" contract)
- **Where:** `plan.md:39` says "refuse and explain the supported stream path". `plan.md:12` requires actionable diagnostics.
- **What is wrong:** the documented stream path (`docs/coders.html:90`) also sends `Stop` with a `transcript_path`. That reaches `measure_trace`, then `claude_observation`, which accepts only Claude version 2.1.334 exactly (`usage_accounting.py:21`, `:179`). Codex accepts only `0.173.0` and `0.174.0-alpha.17` (`usage_accounting.py:22`).
- **Observable consequence:**
  - The installed clients on this machine are `2.1.337 (Claude Code)` and `codex-cli 0.174.0`.
  - In memory, a 2.1.337 Claude row and a Codex 0.174.0 row both return `None` and count as `unsupported_source`.
  - So every Claude-driven phase is refused, and pointing the user to the stream path does not help.
  - Because the version match is exact, every client auto-update breaks phase completion for every dvtm user until a new plugin is released.
  - The plan accepts the allowlist, but its remedy text promises a path that does not exist for these clients.
- **Reproduce:** call `claude_observation({"version":"2.1.337",...})` and `codex_observation(..., {"cli_version":"0.174.0","model_provider":"openai"}, ...)` under Python 3.11.

**F4. The workflow cannot find out which journal the configured hooks write to** (completeness, can cause a permanent refusal)
- **Where:** `plan.md:41` ("Use the same explicit journal option or private default ... in arm, hook and check"). `plan.md:15` keeps explicit paths.
- **What is wrong:** hooks live in client settings with `--journal FILE`, which is required today (`usage_capture.py:318`; documented at `docs/coders.html:90`). The workflow calls `arm` and `check` from skill text, and no released setting or environment variable records the hooks' path.
- **Observable consequence:**
  1. A user who followed the 0.1.57 docs has hooks writing to their own file.
  2. The workflow arms the default `~/.local/state/dev-tools-usage/journal.json`.
  3. Each hook call finds no binding in its own file and returns at `usage_capture.py:153`.
  4. The check refuses for good, with "unmeasured" as the reason.
- **Reproduce:** read only.

**F5. The turn that arms a phase is credited to the previous binding** (hardening)
- **Where:** `usage_capture.py:86-97` and `:165`. `plan.md:39` says "At entry arm before the implementation driver's prompt".
- **What is wrong:** a run copies the binding when its prompt is submitted, and `arm` never re-labels a run that is already open.
- **Observable consequence:** with `auto=true`, the turn that closes phase N and arms phase N+1 reports its tokens under phase N, or they go uncaptured if there was no binding. Phase N+1's observed subtotal leaves out its own entry work, and nothing in the plan says this happens.
- **Reproduce:** read only.

**F6. "Finished" is not defined for interrupted or failed runs** (completeness)
- **Where:** `plan.md:39` ("finished") and `phase-1-spec.md:9` ("completed measured driver run").
- **What is wrong:** `Interrupt` and `SessionEnd` map to `interrupted`, and `StopFailure` maps to `failed` (`usage_capture.py:22-23`). These runs can still carry observed rows. The spec's tests cover "interrupted events" without saying whether such a run qualifies.
- **Observable consequence:** two implementations could both match the text and still disagree on the same journal.

**F7. The "at least one known counter" clause is always true** (style)
- **Where:** `plan.md:41`.
- **What is wrong:** every adapter already drops rows that have no known counter (`usage_accounting.py:167-169`, `:190`; `usage_capture.py:232`, `:256`), so the condition can never fail.

## 2. What I checked and found true

- **Activation timestamp fits version 1.** `read_capture_state` checks only `version`, `worktrees` and `runs` (`usage_accounting.py:385`), so an extra key in a binding is accepted.
  - `start_run`'s `**config` copies the activation into runs, even when older hook code does the copying.
  - `annotate` does not copy it into rows, so `validate_observations` and `merge_capture` are unaffected.
- **The partial-row rule is needed and can be implemented.** Every native row is `partial`: the Claude adapter leaves output unknown, and Codex rows have no cache-write counter (checked in memory). Without the rule, nothing could ever qualify.
- **Turn boundaries:**
  - Codex runs are keyed by digested `turn_id`, and rows are filtered by `root_turn_id`/`turn_id`.
  - Claude has no turn id. Its runs use the `[started, ended]` time window, and a new prompt supersedes that session's open runs.
- **Every field the completion check needs is on a run:** worktree, project, milestone, phase, role, harness, status, measurement, started, and each observation's role. So excluding review-only and child-only runs is possible.
  - The check must look at the role of each observation, not at `run["measurement"]`, because a `SubagentStop` alone marks a run `observed` (`usage_capture.py:197`).
- **Review launches can be excluded.** They get `role="review"` (`usage_capture.py:274`), so the check can leave them out.
- **The default journal path works** with `private_path` and `transaction` when the home directory is not behind a symlink.

## 3. What I could not check

- Live hook payloads: whether Codex sends `turn_id` on both boundaries, and whether Claude fires `Stop` when a turn is interrupted with Esc.
- The version of the bundled Codex app.
- Whether either client exposes the current session id to the agent, which would fix F2.
- Running the F2 and F4 scenarios, which needs a journal and a worktree written to disk.

VERDICT: CHANGES_REQUESTED
