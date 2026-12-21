# Review: phase 1 diff, round 2 (`fee0a39f` → `4e1b0ace`)

All 48 SHA-256 values in the brief match the files I read.

The eight round 1 repairs hold on every input I re-ran, but I am requesting changes for two small things: the repair opened a narrow hole in the write guard's denial path (F2), and one half of round 1's F2 is marked fixed but is not (F1).

How I ran things: as in round 1, this session is read-only, so I wrote no files and ran no pytest. "In memory" means I loaded `prompt.py` from the tree under CPython 3.11.15 (`-I -B`) and called its functions, with file reads and the journal replaced by in-memory stand-ins.

## 1. Findings

**F1 — `prompt.py:1136-1137` (`context`). Round 1 F2 is repaired for Codex only; the Claude half is unchanged.**
- The new gate, `opt_in(..., observe=True)`, reads `hooks.json`. It cannot see that the observer handlers were removed from `.claude/settings.json`, which is T6's fixture.
- **Consequence:** in that state one submitted prompt still writes a receipt, and `report` prints an `open` row (later `unsettled`). `docs/adopt.html:887` and `SKILL.md:50` say it prints `no journal for this worktree`; both files are unchanged since round 1.
- The round 1 ledger marks F2 fixed for "Codex; Claude with observer removed". The regression test `test_r1_f2_no_receipt_without_observer` covers Codex only, and T6 still never submits a prompt.
- **Reproduced in memory** for the gate: with observers in the receipt and none in `settings.json`, `opt_in(observe=True)` returns a binding. The report output is by reading.
- **To confirm:** in `test_no_journal_and_doctor`, call `Session(project).submit("x")` before the report.

**F2 — `prompt.py:1437` and `prompt.py:1137`. The repair's added `opt_in` call sits outside the `try`, so the hook timer firing there changes the hook's answer.**
- In round 1's code the journal step could not affect the guard's decision: an error in `record_guard` was swallowed and the denial was still printed.
- **Reproduced in memory** by making the second `opt_in` call raise `TimeoutError`:
  - **Guard:** a decided denial becomes exit 1 with "write guard could not verify its inputs", and no `deny` JSON. The control (alarm inside `record_guard`) still prints the denial.
  - **Prompt:** the hook prints nothing, so the workflow, phase and gate context is lost. The control (alarm inside `receipt`) still prints the context without the token.
- **Consequence:** `SKILL.md:234-236` says exit 1 blocks only on harness versions that support `onFailure`. On others, a write the guard had decided to deny goes through. Spec §9 puts changes to the write guard's decisions out of scope.
- The window is one short call, so this is narrow; moving the call inside the existing `try` closes it.

**F3 — `prompt.py:1034` and `phase-1-spec.md:77`. The session check rests on an assumption the spec does not record.**
- `declare` takes its session from `CLAUDE_CODE_SESSION_ID`. The `dvt-premises` line still lists only `skill-payload` and `isolated-path`.
- Neither `SKILL.md` nor `docs/adopt.html` says `declare` needs the variable or which Claude Code version sets it.
- **Consequence if the variable is absent or differs from the hook's `session_id`:** every declaration exits 2 and every turn reports `unrouted`. Reproduced in memory: unset and empty both give "missing session", no row written.
- One supporting observation: in this session's shell the variable is set and equals the session id (checked without printing it).

**Style (no observable consequence):**
- `.devtools/components/decisions/36a64799….json` still says "install route.py".
- `phase-1-approval.json` still lists `route.py` in its paths.
- `evidence/phase-1/verification.json` holds the six requirement gates only. The parity run and the impact-closure runs (`test_consumer_startup.py`, `-k r1_`) are reported in commit messages `a473fea6` and `23aea64c`, not in the evidence file.

## 2. What I checked and found true

**Round 1 findings against the current bytes:**

| Round 1 | State | Evidence |
|---|---|---|
| F1 readiness view | repaired | Fixture now flattens `PostToolUse`; file is in the approved paths and impact closure. Read only. |
| F2 receipt without observer | Codex half repaired | No observers in the receipt gives no binding (in memory). Claude half: see F1 above. |
| F3 rows after Stop | repaired | stop, Edit, stop gives one `routed` turn; the next `continue:` turn is `routed`; stop, stop gives one turn (in memory). |
| F4 sync vocabulary | repaired, by reading | `delivery_skills` takes sync names from the `.devtools-receipt.json` inventory; T7 adds `own-skill` and asserts it is absent. |
| F5 qualified names | repaired | `dvtm:handle-issue` and `continue:dvtm:handle-issue` are accepted and recorded bare (in memory). |
| F6 journal growth | deferred | Spec §12 R6 carries it to phase 2 with the measured figure. |
| F7 other-session token | repaired | Other session, unset and empty variable are all refused with no row written (in memory). |
| F8 `skills.json` binding | repaired | Edited file, bad name, extra key, edited companion, missing file all give an empty vocabulary (in memory). |
| F9 GND rule | rejected by owner | Spec §4 now records the ruling. |
| F10 missing tests | repaired, by reading | Compaction, `--last` and text-row tests are present. |

**Controls, in memory:**
- The T1 turn is `routed` and the declaration-only turn is `mismatch`.
- Settled, superseded, second-declaration and uninstalled-route refusals each write no row.
- With an edited `skills.json`, a skill route is refused and `read-only` is still accepted.

**Variations on the repaired turn binding, in memory:**
- A guard denial after a stop gives `gate-skipped`; another skill after a stop gives `mismatch`.
- `read-only` then stop then Edit gives `mismatch`.
- Rows with no receipt merge into one `no-delivery` turn.
- Late-over-match and gate-over-late precedence are unchanged.
- Compaction with `limit=2` now drops rows after a dropped turn's stop, and keeps other worktrees' rows and rows that have no receipt.

**Matchers tried:**
- `installed_skills` name check with a name containing spaces and U+2028, a non-string, a 65-character name, and a trailing newline: all rejected.
- `_normalize_route` under plugin and sync with `dvtp:handle-issue`, `continue:`, `continue:none`, `continue:continue:handle-issue`, `None`, `read-only ` (trailing space), `Handle-Issue`, `dvtm:`, `/handle-issue`, `own-skill`, and an integer: all `None`, as the spec requires.
- The name pattern in `hook_setup.py` uses `re.fullmatch`, so a trailing newline cannot pass. Read only.

**By reading:**
- The three script copies are byte-identical across `skills/` and both plugins.
- `provider` is `None` for sync routes (`setup.py:735`), so the sync branch of `delivery_skills` is the one taken.
- The plugin-root test writes into a temporary copy, not the tree.
- `HEAD` differs from the verification head `6389d14f` only by the evidence file.
- The gate counts are consistent with the test file: 21, 2, 2 and 6.

## 3. What I could not check

- **Any pytest command, the parity run, `build_plugins.py --check`, `check.py --range`:** read-only session, and the project runs checks on beast-3. The recorded exits are the driver's.
- **The sync branch of `delivery_skills` on disk:** it reads a real `.devtools-receipt.json` and folders, so I read it only.
- **`CLAUDE_CODE_SESSION_ID` in other situations:** a subagent's Bash call, a resumed session, an older Claude Code, or a sandboxed shell.
- **Whether a sandboxed Bash call can write the journal in a linked worktree,** where the Git common directory lies outside the checkout.
- **Live payload shapes:** these remain the spec's stated assumptions for phase 3.

VERDICT: CHANGES_REQUESTED
