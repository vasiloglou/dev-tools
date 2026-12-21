# Review: phase 2 diff, round `phase-2-r1`

All 33 SHA-256 values in the brief match, and `diff.patch` is byte-identical to `git diff 2812dfd3 f58dad6c`. I wrote nothing; this text is not saved as the round's review file.

The diff implements the spec as written, but three legal inputs give a wrong verdict or a wrong refusal. I reproduced each in memory with Python 3.11 against `skills/workflow-routing/scripts/prompt.py`, with `installed_skills` stubbed to `{"handle-issue", "review-pr"}`.

## 1. Findings

### F1 (blocking): a real Codex skill read is missed when shell punctuation touches the path
- **Where:** `prompt.py:818-831` (`_codex_skill_command`), called at `prompt.py:1049-1052`.
- **What is wrong:** `shlex.split` does not separate `; | & ( ) < >` from a word, so the token no longer ends in `/SKILL.md`. Every command in the tests is `cat <path>` with spaces around the path.
- **Reproduction:** `_codex_skill_command(root, cmd)` returns `None`, expected `handle-issue`, for each of:

| Command | Token the code sees |
|---|---|
| `cat .agents/skills/handle-issue/SKILL.md; echo done` | `…/SKILL.md;` |
| `cat .agents/skills/handle-issue/SKILL.md\|head -40` | `…/SKILL.md\|head` |
| `cat .agents/skills/handle-issue/SKILL.md>/dev/null` | `…/SKILL.md>/dev/null` |
| `(cat .agents/skills/handle-issue/SKILL.md)` | `…/SKILL.md)` |
| `cat .agents/skills/handle-issue/SKILL.md&&echo ok` | `…/SKILL.md&&echo` |
| `cd .agents/skills/handle-issue && cat SKILL.md` | `SKILL.md` |
| `bash -lc 'cat .agents/skills/handle-issue/SKILL.md \| head -100'` | the whole inner string |
| `cat .agents/skills/handle-issue/SKILL.md # it's the skill` | split raises `ValueError` |

- **Consequence:** a Codex turn that declared `handle-issue` and read the skill reports `tools=Bash,Bash used=- verdict=mismatch`. Since `_active_skill` reads `used`, the next turn's directive also offers no `continue:handle-issue`, and a declared `continue:handle-issue` is `mismatch`.
- **Repair direction:** `shlex.shlex(cmd, posix=True, punctuation_chars=True)` with `whitespace_split = True` separates the first five (I ran it). The `cd` and nested `bash -lc` forms need the event's `cwd` and a second split.

### F2 (blocking): a command that only mentions the path records the skill as used
- **Where:** `prompt.py:824-830`; claimed otherwise at `skills/workflow-routing/SKILL.md:46-47` and in `docs/adopt.html`.
- **What is wrong:** any token ending in `<name>/SKILL.md` counts, whatever the command does and wherever the path points.
- **Reproduction:** each of these returns `handle-issue`, and a turn that declared `handle-issue` then reports `tools=Bash,Skill used=handle-issue verdict=routed`:
  - `rm .agents/skills/handle-issue/SKILL.md`
  - `echo x > .agents/skills/handle-issue/SKILL.md`
  - `git commit -m 'rewrite .agents/skills/handle-issue/SKILL.md'`
  - `cat /nonexistent/handle-issue/SKILL.md`
  - `cat plugins/dvtp/skills/handle-issue/SKILL.md`, in a dvtm project
  - `echo see docs/handle-issue/SKILL.md`
- **Consequence:** the plan's control in section 6 ("a declaration alone reaches `mismatch`, never `routed`") is passed by a declaration plus a mention. A write or delete is also journaled as tool `Skill`, which is a read.
- **Spec position:** section 5A's rule ("any token is a path ending in `<name>/SKILL.md`") allows most of this, so the defect is partly in the spec. T1 pins it: its fixture path `/abs/path/<canary>/.agents/skills/handle-issue/SKILL.md` does not exist.
- **Documentation:** the skill text says "reads its installed `SKILL.md`", which the code does not check.

### F3 (blocking): every Codex declaration is refused when Codex runs under a Claude Code shell
- **Where:** `prompt.py:1081`.
- **What is wrong:** `CLAUDE_CODE_SESSION_ID or CODEX_THREAD_ID` prefers the Claude variable even when the token belongs to a Codex turn.
- **Reproduction:** `declare` against a journal holding a Codex receipt for thread `codex-thread`:

| Environment | Result |
|---|---|
| `CODEX_THREAD_ID=codex-thread` only | accepted |
| neither | refused: `missing session` |
| `CODEX_THREAD_ID=codex-thread` and `CLAUDE_CODE_SESSION_ID=outer-claude-session` | refused: `token belongs to another session` |

- **Consequence:** when Claude Code starts `codex exec` (this project's own review arrangement), every Codex turn reports `unrouted`. This assumes the Codex shell inherits the parent environment, which I did not check live.
- **Spec position:** the code matches section 5E literally. T6 strips both variables first, so no test sets both.
- **Repair direction:** `turn["harness"]` is already loaded at `prompt.py:1091`; pick the variable by it.

### F4 (hardening): a Codex shell write before the declaration still reports `routed`
- **Where:** `prompt.py:922-923`.
- **Reproduction:** Codex turn with Bash `rm -rf src`, then declare `handle-issue`, then `cat …/handle-issue/SKILL.md`, then stop reports `routed`. The same order in Claude reports `late-route`.
- **Why it matters:** in a `read-only` turn the same unclassifiable Bash gives `unobservable`. The plan's section 6 says "`unobservable` is a verdict, not a pass"; here it is a pass.
- **Spec position:** section 5B asks for exactly this, so it is the owner's call.

### F5 (completeness): the phase-1-r1 F2 regression lost its control
- **Where:** `tests/test_workflow_routing_turns.py:401`; the guarded check is `prompt.py:701` (`harness in binding[key]`).
- **What is wrong:** `test_r1_f2_no_receipt_without_observer` asserted no token and no journal when the harness has no observer binding. Its replacement removes the observer from `.codex/hooks.json` only and asserts a token is issued.
- **Consequence:** I found no remaining test that feeds a receipt whose `observers` lack the harness. Read only, not run.

### F6 (style): `skills.read` is journaled under its own name
- **Where:** `prompt.py:740-742`, against spec section 4 ("recorded as tool `other`").
- **Observed:** `sanitize_tool("skills.read")` returns `skills.read`. The verdicts are the same either way: `mismatch` in a `read-only` turn and `late-route` before a declaration.

## 2. Checked and found true

- **Matchers tried:**
  - `_codex_skill_command` with the 20 commands above, plus `sed -n '1,120p' <path>`, a `references/../SKILL.md` path, a brace expansion and an unquoted `bash -lc` form.
  - `_explicit_skill` with `/handle-issue fix`, `  $handle-issue`, `$dvtm:handle-issue`, `$dvtp:handle-issue`, `/handle-issue.`, `/handle-issue\u00a0fix`, `Please use $handle-issue for #12`, `$handle-issue, then review`, `/Handle-Issue`, `/review-pr/SKILL.md is stale`, and `/dvtm:handle-issue` under sync delivery. Only the first three bind, and a no-break space also ends the first word; this matches section 5C plus provider selection.
- **Verdict arms (section 5B):**
  - Codex `read-only` with `ls` reports `unobservable`; the same turn in Claude reports `mismatch`. The `apply_patch` → `mismatch` arm I confirmed by reading only.
  - `update_plan` or `skills.read` before the declaration reports `late-route`.
  - `verdict` stays the single owner.
- **Decision declaration:** `turn-route-verdict` has no machine-readable declaration outside `.planning`, so I compared against the plan's section 2 table and the spec.
- **Privacy:** the journal row takes only a sanitized tool name and a name from the installed vocabulary. `explicit` goes through `_match_skill`. No command or prompt text reaches a row.
- **Context budget:** the worst legal case (64-character skill and milestone names) is 745 bytes with the directive, against 2048. Phase and gate values are bounded.
- **Receipt validation (`receipt_state`):**

| Receipt shape | Result |
|---|---|
| both harnesses, both observers | accepted |
| both harnesses, Claude observer only (phase 1) | accepted |
| Codex only, no `observers` key (phase 1) | accepted |
| both harnesses, Codex observer only | refused |
| Codex only, empty `observers` | refused |

- **Reserved commands:** `reserved_command` returns false for a foreign Codex `Stop` command (`echo done`) and true for the managed observer.
- **Generated copies:** the three copies of `prompt.py`, `hook_setup.py` and `setup.py` are byte-identical, and the version moved from 0.2.96 to 0.2.97.

## 3. Could not check

- **The test files and gates.** I ran none of the spec's section 7 commands, `build_plugins.py --check` or parity. This session is read-only, and focused checks run only on `beast-3`, which would need this commit there.
- **Live Codex 0.178 behavior.** This covers the three premises in section 4 and four further points:
  - whether `tool_input.command` is the raw script or a `bash -lc` wrapper;
  - whether `*` matches every tool;
  - whether tools such as `update_plan` fire `PostToolUse`;
  - whether the shell inherits `CLAUDE_CODE_SESSION_ID`.
- **The verdict of an explicit turn.** T4 asserts the receipt and the refusal but no verdict after `stop`. If a harness loads an explicitly requested skill without a tool call, the turn is `mismatch`; I reproduced that at the verdict level for both harnesses, but not what the harnesses actually do. Phase 3's rehearsal lists this scenario.
- **Regenerated index files.** I did not review `.devtools/components/*` or `reach-evidence.json` by content.

VERDICT: CHANGES_REQUESTED
