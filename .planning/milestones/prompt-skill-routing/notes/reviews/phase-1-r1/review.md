# Review: phase 1 diff (`fee0a39f` → `0ba249fb`)

All 34 SHA-256 values in the brief match the files I read.

How I ran things: this session is read-only, so I wrote no files and ran no pytest. Reproductions marked "in memory" loaded `prompt.py` / `hook_setup.py` from the tree under CPython 3.11.15 (`-I -B`) and called their functions on rows shaped as `receipt`, `record_observe` and `record_guard` write them. Everything else is marked "read only".

## 1. Findings

**F1 — `skills/workflow-routing/scripts/hook_setup.py:476-489`. Claude readiness on a linked checkout now refuses the handler view the existing tests supply.**
- With an observer in the receipt, `effective_handlers` requires `PostToolUse` in the view and exactly one reserved handler for `PostToolUse` and `Stop`.
- `tests/test_consumer_startup.py:511-512` builds the view from `SessionStart`, `UserPromptSubmit` and `Stop` only.
- **Consequence:** the Claude cases that use `linked_checkout` should now print "Inspect effective session handlers…" where they expect silence: `test_t6_effective_producers[dvtm-milestone-claude]` (line 532), the nine `test_r1_inherited_handlers` cases (line 635) and `test_startup_linked_rechecks_git_paths`.
- That file is not in the diff, not in the spec's impact closure, and not in the approved paths of `phase-1-approval.json`.
- **Reproduced in memory:** with the test's three-event view, `observer=False` is accepted and `observer=True` is refused; adding `PostToolUse` to the view is accepted.
- **To confirm on beast-3:** `pytest tests/test_consumer_startup.py -k "effective_producers or inherited_handlers or linked_rechecks" -q`. I predict failures; I did not run it.

**F2 — `prompt.py:1091-1100` (`context`). Every harness gets a receipt and the declare directive, but only Claude has an observer.**
- A Codex `UserPromptSubmit` with a `session_id` writes a `harness: codex` receipt and adds `turn` and `route` to Codex's context.
- No Codex `Stop` is ever recorded, so every Codex turn reports `unsettled` (or `open` for the last).
- Spec §9 and plan O5 put the Codex receipt in phase 2, and the plan's verdict for an unobserved harness is `unobservable`.
- No test sends `session_id` through the Codex handler (`tests/test_workflow_routing_hooks.py` has none).
- **Same cause on Claude:** with the observer handlers removed, one submitted prompt makes `report` print an `open` row. `docs/adopt.html:886-887` and `SKILL.md:49-50` say it prints `no journal for this worktree`. T6 passes only because it never submits a prompt.
- **Reproduced in memory:** receipt, declare, receipt with no stop gives `unsettled`, `open`. The `context` path is read only.
- **To confirm:** `install("milestone", "plugin", "disabled")`, apply, fire the Codex submit command twice with a `session_id`, then `prompt.py report`. For the Claude variant, add `Session(project).submit("x")` before the report in T6.

**F3 — `prompt.py:922-936` (`load_turns`). Events after a turn's first `Stop` become a phantom `no-delivery` turn.**
- Spec §6 D binds rows "between that session's receipt and its next receipt"; the code closes the turn at the first stop.
- A legal sequence: another Stop hook blocks, Claude continues, and a second `Stop` arrives with `stop_hook_active: true`. The fixture sends that field; `record_observe` ignores it.
- **Reproduced in memory:**
  - receipt, declare X, Bash, Skill X, stop, Edit, stop gives `routed`, then `no-delivery` with tools `[Edit]`.
  - receipt … stop, stop gives `routed`, then an empty `no-delivery`.
  - The next receipt stores `previous: None` (`prompt.py:955`), so a following `continue:X` turn is `mismatch`; the control without the second stop is `routed`.
- By reading, a declare after the first stop is refused with "turn is already settled".

**F4 — `hook_setup.py:93-98` (`delivery_skills`). Sync delivery puts the adopter's own skills in the vocabulary.**
- The function lists every non-symlink folder with a `SKILL.md` under `route.directory.parent`. For sync that is `.claude/skills` (`setup.py:29, 586-593`), which the adopter shares.
- `.devtools-receipt.json` already holds the delivered inventory with `origin`; this is a second matcher beside an existing reader.
- **Consequence:** `declare --route <own-skill>` is accepted, and a `none` turn that uses the adopter's skill is `mismatch` under sync but `lane` under plugin delivery.
- **Reproduced in memory** for the consequences (`deploy-prod` in `skills.json` passes the vocabulary check; `none` plus an in-vocabulary Skill gives `mismatch`). The setup side is read only.
- **To confirm:** in T7's sync case add `.claude/skills/own-skill/SKILL.md` before apply and read `skills.json`.

**F5 — `prompt.py:996-998` against `751-767`. `declare` refuses the plugin-qualified name the observer accepts.**
- **Reproduced in memory**, plugin delivery: `resolve_skill("dvtm:handle-issue")` returns `handle-issue`, but `declare --route dvtm:handle-issue` gives "route outside installed vocabulary" (exit 2). `continue:dvtm:handle-issue` is refused the same way.
- **Consequence:** the name Claude Code shows for a plugin skill is refused, and the directive lists no names.
- If the failed Bash call's `PostToolUse` is delivered, the corrected declaration yields `late-route` (receipt, Bash, declare, Bash, Skill, stop gives `late-route` in memory). Whether Claude Code delivers that event is unverified.

**F6 — `prompt.py:941-962` (`receipt`). Each prompt re-parses the whole journal under the 1.75 s timer, and the journal is not bounded.**
- Compaction caps receipts per worktree. It does not cap rows per turn, other worktrees' rows, or rows with no receipt.
- Past 1,000 receipts, every prompt rewrites the whole file.
- **Measured in memory** (parse, `load_turns`, `_compact_rows`, re-encode; no file read, fsync, interpreter start or git calls):

| Worktrees × turns × tools per turn | Rows | Size | CPU time |
|---|---|---|---|
| 1 × 1000 × 100 | 103k | 13 MB | 0.33 s |
| 1 × 1000 × 300 | 303k | 39 MB | 0.93 s |
| 5 × 1000 × 100 | 515k | 67 MB | 1.56 s |
| 10 × 1000 × 100 | 1.03M | 135 MB | 3.27 s |

- **Consequence past the limit (read only):** `context` swallows the `TimeoutError` (`prompt.py:1094`) and the prompt goes out with no token. Every later turn is `no-delivery`, and nothing compacts again because only `receipt` compacts while the observer keeps appending.
- T5 measures the append path only.

**F7 — `prompt.py:1003` (`declare`). Another session's open token is accepted.**
- Plan §2 and §9 O1 (quoted in spec §3) require refusing an other-session token.
- `declare` takes no session input and T3 has no such case.
- Read only. **To confirm:** two `Session` objects each submit, then declare with the first token; it exits 0.

**F8 — `prompt.py:738-748` (`installed_skills`). `skills.json` is not bound by the receipt and its names are unvalidated.**
- D2 says "bound by the receipt". `hooks.json` holds only the companion digest, and the hook never checks the file.
- **Reproduced in memory:** an entry of free text with spaces and U+2028 is accepted as a route by the vocabulary check and returned verbatim by `resolve_skill`.
- **Consequence:** the plan's "installed names only" journal vocabulary is whatever that file says at the moment, and doctor is the only check.

**F9 — GND-first: `turn-route-verdict` has no rule in the pinned model.**
- Plan §3 says the decision is "a new rule in the pinned GND model", and `skills/components/references/rules.md:343` says to create the rule before its consumer.
- The diff adds no `.devtools/gnd-decisions/`, leaves `gnd-adoption.json` unchanged, and shows no `--verify` result.
- The decision lives in `verdict()` (`prompt.py:853`), `READ_TOOLS` and the refusal list in `declare`.
- **Consequence:** the range gate replays nothing for it. If spec §4's "sole rule owner `route.verdict`" is the owner's ruling that the model does not support this table, no record says so.

**F10 — Missing proof (spec §4, "A script change comes with a test").**
- `_compact_rows` and the 1,000-turn retention (plan decision 2) have no test. In memory with `limit=2` it kept the right receipts, but rows after a dropped turn's stop survive.
- The `explicit` branches (`prompt.py:866, 1009`) are phase 2 behaviour (spec §6 C); nothing writes that field.
- `report --last` and the text rows are untested.
- `effective_handlers(observer=True)` has no test (see F1).

**Style (no observable consequence):**
- `.devtools/components/decisions/36a64799….json` still says "install route.py".
- `phase-1-approval.json` still lists `route.py` in its paths.
- The spec still names `route.verdict` and `route.receipt`.
- Tool, guard and stop rows carry `harness` and `worktree`, which spec §6 C's row shapes omit.
- After compaction `receipt` can reuse an ordinal (`prompt.py:954`), but only for a session with more than 1,000 turns.
- T5's index takes the 47th of 50 samples.
- The setup message reads "UserPromptSubmit and PostToolUse and Stop observer".
- `verdict` exempts the literal `Bash` at the declaration index (`prompt.py:869`); I found no input the hook could tell apart.

## 2. What I checked and found true

- **Controls, in memory:** the T1 turn is `routed`, and the declaration-only turn is `mismatch` (bypass control). `declare` refuses `None`, `read-only ` (trailing space) and four malformed tokens before any write.
- **Precedence, in memory:** a guard row with no receipt is `no-delivery`; two interleaved sessions bind their rows correctly.
- **Matchers tried:**
  - `sanitize_tool` with `Bash`, `mcp__srv__tool`, `Bash\n`, 64 and 65 characters, the empty string, full-width `Ｂash`, `x y`, `Skill ` (trailing space), `None`, `5`, `a.b:c-d_e`: correct on all.
  - `resolve_skill` with bare, `dvtm:`, `dvtp:`, `dvt-milestone:`, `/handle-issue`, `Handle-Issue`, trailing space, a double prefix and a dict, under plugin and sync: correct against the spec.
  - Token check with uppercase, 15 characters, a trailing newline and a full-width digit: all refused.
  - `reserved_command` for `Stop`: Claude observer true, Codex false, unrelated command false.
- **By reading:**
  - The three script copies are byte-identical across `skills/` and both plugins.
  - The observer is a no-op for Codex, on a digest mismatch and outside opt-in.
  - The journal directory is 0700 and its files 0600, opened with `O_NOFOLLOW`.
  - Refused routes go to stderr only.
  - The tests read `--format json`, not the rendered text.
  - `opt_in` and `event_root` are reused, and `group` is adapted.
  - T1 was committed failing (`58938617`) before the code (`e96934a6`).
  - T2 has all 14 rows and T3 all six refusals.

## 3. What I could not check

- **Any pytest command, `build_plugins.py --check`, the parity run, `check.py --range`:** this session is read-only, and the project runs checks on beast-3. F1 is therefore a prediction from a function-level reproduction.
- **Live Claude Code payloads:** whether `tool_input.skill` is bare or plugin-qualified, whether `PostToolUse` fires for a failing Bash call, and what follows a blocked Stop. Spec §4 already marks the payload as an assumption.
- **Whether Codex's submit event carries `session_id`.** The repository's `usage_capture.py:322` reads it for both harnesses; I did not see a recorded Codex event.
- **How `feature_report` in `commit-checks/scripts/install.py` classifies the new `Stop` observer** in the effective view.
- **An older plugin's `receipt_state` reading a receipt that has `observers`** (mixed versions across clients).

VERDICT: CHANGES_REQUESTED
