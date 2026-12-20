# Phase 2 spec: routing policy and the Codex adapter

## 1. Status

Draft 2026-12-20. This phase runs under the lean protocol of
[auto-intake.md](auto-intake.md), so it has no native phase checker. The
spec ruling is delegated (auto=true) and recorded in
[phase-2-ruling.md](phase-2-ruling.md).

Driver: Claude Code. Coder: agy (gemini-4-neon-high). One independent review
round on the finished diff.

## 2. Obligations

| ID | Source | Required result | Test |
| --- | --- | --- | --- |
| O5 | Plan section 4, phase 2 | Codex receipt, tool order and skill observation, or `unobservable` with the reason | T1, T2, T3 |
| O6 | Plan section 4, phase 2 | Explicit-request token and its refusal; provider selection; worktree binding; a directive that names the active skill and gate from the previous turn; gate facts unchanged | T4, T5, T6 |
| O7 | Plan section 4, phase 2 | `continue:`, `read-only`, `clarify` and `none` routes and verdicts in both harnesses; a routed short approval leaves gate state and planning files unchanged | T7, T8 |

Inherited from the [phase 1 record](../002-phase-1.md):
- **R6 (journal bound):** deferred again. It is more than a few lines, so it
  moves to a later milestone (owner ruling of 2026-12-20).
- **refactor-tool-name-rule, refactor-sync-name-check, refactor-prompt-size:**
  deferred to a later milestone by the same ruling.

Already delivered by phase 1, and only extended here:
- the verdict table, including `continue:`, `read-only`, `clarify` and `lane`;
- refusal of a declaration that conflicts with `explicit`;
- the previous turn's active skill;
- worktree binding.

## 3. Standing design rules

- **GND-first.** The decision `turn-route-verdict` keeps one owner, `verdict`
  in `prompt.py`. The Codex rows below are new arms of that decision, not a
  second verdict function.
- **MVP-first.** The first real input is the probe's own Codex event, a Bash
  `cat` of `SKILL.md` (section 4). The public action is `prompt.py report`.
  The expected output is the Codex turn's verdict `routed`. The checkpoint
  is T1.
- **Structured inputs.** The Codex command is split with `shlex`. No regular
  expression runs over the whole command string.
- **General repairs.** None are carried in.
- **Reuse first.** This phase extends `routing.prompt` and `routing.setup`
  only. It adds no new module.
- **Executable evidence.** Each obligation gets a test with independent
  expected outcomes, and a known-bad control for each new verdict arm.
- **Privacy (plan section 0).** For Codex, the command text is read in memory
  only. The journal keeps the tool name and an installed skill name, never the
  command.

Both plugins ship the same source. Setup is covered by paired dvtm and dvtp
cases.

## 4. Premises

dvt-premises {"claims":{"codex-posttooluse":{"kind":"observation","statement":"Codex 0.178 project hooks fire PostToolUse with tool_name Bash and tool_input {command: str}, and Stop, and UserPromptSubmit with prompt and session_id; observed 2026-12-20 in a scratch repository with codex exec --trust."},"codex-skill-read":{"kind":"observation","statement":"Codex uses a repository skill by running cat on its SKILL.md path; observed in the same run."},"codex-session-env":{"kind":"assumption","statement":"Codex sets CODEX_THREAD_ID in its shell to the session_id its hooks receive."}},"depends":[]}

- **Plugin skills.** How Codex reads an installed plugin skill (a `cat` of
  the cached `SKILL.md` or the `skills.read` tool) was not observed. A
  `skills.read` call is recorded as tool `other`. Phase 3 observes it live.
- **Session variable.** If `codex-session-env` is false, every Codex
  declaration is refused and Codex turns report `unrouted`, the same failure
  mode as phase 1's `session-env` premise. Phase 3's live run checks it.

## 5. Design

### A. Codex observer (O5)

- **Setup.** `observer_groups` returns `PostToolUse` and `Stop` groups for
  Codex too. `skills.json` and the receipt's `observers` cover every routed
  harness, not only Claude. Doctor reports a missing or tampered Codex
  observer as it does for Claude.
- **Observing.** `observe` accepts Codex events. For a Codex `PostToolUse`
  whose `tool_input.command` is a string, the command is split with `shlex`.
  If any token is a path ending in `<name>/SKILL.md`, with `<name>` in the
  installed vocabulary, the row records tool `Skill` and that name. Every
  other call records the sanitized tool name. A split that fails records
  tool `Bash` with no skill. The command text is never written.
- **Receipts.** With the observer bound, a Codex prompt gets a receipt and a
  token, exactly as a Claude prompt does.

### B. Codex verdict arms (O5, O7)

- **Reads.** For Codex, a skill read (tool `Skill`) counts as a read. Any
  other Bash call cannot be classed as read or write from the tool name
  alone.
- **late-route.** For Codex, only a non-Bash tool other than a read before
  the declaration (for example `apply_patch`) gives `late-route`.
- **read-only and clarify.** A Codex `read-only` or `clarify` turn with a
  Bash call other than the declaration and skill reads reports
  `unobservable` (plan section 2, row 11), never `read-only`. An
  `apply_patch` in such a turn is still `mismatch`.
- **Claude.** Claude verdicts are unchanged.

### C. Explicit request (O6)

- **Parsing.** The receipt reads `event["prompt"]` in memory. If its first
  word is `/<name>` or `$<name>`, optionally qualified as `dvtm:` or `dvtp:`,
  and `<name>` is installed, the receipt stores `explicit: <name>`.
  Otherwise it stores nothing. Prompt text is never stored.
- **Effect.** The existing declare refusal and the verdict arm then apply.

### D. Directive (O6)

`directive(token, active, explicit, gate)` names the route to declare:
- the explicit skill, when there is one;
- otherwise the previous turn's active skill, as `continue:<skill>`, as the
  default for a follow-up;
- and the current gate, with the sentence "Routing grants no approval."

The whole context stays within the 2 KiB budget. Without a token, the
context is unchanged.

### E. Session for declare (O6)

`declare` reads `CLAUDE_CODE_SESSION_ID`. When that is unset, it reads
`CODEX_THREAD_ID`.

## 6. Tests

All tests go in `tests/test_workflow_routing_turns.py` and are named
`*codex*` or `*route_policy*`, except T9 in `tests/test_workflow_routing_setup.py`.

| Test | Feeds | Expected |
| --- | --- | --- |
| T1 | Codex submit, declare `handle-issue`, Bash `cat .../handle-issue/SKILL.md`, stop | `routed`; the journal has no command text (marker scan) |
| T2 | Codex declare-only control | `mismatch` |
| T3 | Codex `read-only` with Bash `ls`, and Codex `read-only` with `apply_patch` | `unobservable`; `mismatch` |
| T4 | Prompt `/handle-issue fix` and `$dvtm:handle-issue`; declare `read-only` | refused, no row; receipt `explicit` is `handle-issue`; an uninstalled `/foo` stores nothing |
| T5 | Second turn after a routed `handle-issue` turn | the directive names `continue:handle-issue` and the gate; the context is at most 2048 bytes |
| T6 | Codex declare with only `CODEX_THREAD_ID` set, then with neither variable | accepted; refused |
| T7 | Short approval `yes`, declared `continue:handle-issue` | `routed`; `.planning` bytes and the context's gate facts are the same before and after |
| T8 | Codex `continue:`, `clarify` and `none` turns | `routed`, `clarify` or `unobservable`, `lane` |
| T9 | Codex setup | registers and doctors the observer, in both plugins; a tampered Codex observer is reported |

## 7. Commands

During the phase:

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k "codex or route_policy"
```

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k "skill_observer or codex_observer"
```

Once at the end of the phase:

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py
```

```bash
uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q -n 4 tests/test_workflow_routing_setup.py tests/test_workflow_routing_guard.py tests/test_workflow_routing_hooks.py
```

```bash
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 596696d352dc69d54ab8174e481869fa4bf6bf97
```

```bash
bash devtools/ci_local.sh parity
```

The full suite runs only on the owner's explicit request.

## 8. Out of scope

- R6 and the three deferred refactors.
- Enforcing a route.
- Codex `skills.read` observation (phase 3 observes it).
- The live rehearsal (phase 3).
- Any release.

## 9. Size

dvt-estimate {"source":[120,220],"tests":[150,300],"fixtures":[0,20],"generated":[300,800]}

Pins are refreshed once, before the implementation commit.

## 10. Implementation findings

None yet.
