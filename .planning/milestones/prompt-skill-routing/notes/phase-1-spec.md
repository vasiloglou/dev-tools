# Phase 1 · The turn-route ledger for Claude Code

## 1. Status

Owner-decided (2026-12-19): approved as proposed, D1–D10 as proposed; D7
amended the same day (agy coder, Claude Code reviewer); D3 amended the same
day (route code folded into `prompt.py`, finding F1 in §12); amended again
the same day after review round phase-1-r1 (owner “Approve as proposed”: the
dispositions in §12 R1–R10); amended again the same day after T9 (owner
“yes”: finding F4 in §12); amended again after review round phase-1-r2
(owner “Approve as proposed”: the dispositions in §12 R2-F1 to R2-S3). The
ruling in [phase-1-ruling.md](phase-1-ruling.md) binds these exact bytes. Implementation
started at the phase-start checkpoint; see §12.

## 2. Provenance

[Plan](prompt-skill-routing-plan.md) §§0–10 at SHA-256
`8287e4e3487e7a25cdd7861eca188441b30e377cda5ebda3e5741dcfc5d8aa6e`, approved
in [001-plan.md](../001-plan.md). Gemini reviewed the original plan digest
`f1822f30…` ([plan-r1](reviews/plan-r1/FINDINGS.md)); the amended plan and this
spec carry no independent review opinion. Base `596696d352dc69d54ab8174e481869fa4bf6bf97`,
plan gate at `fff18780`. Ontology admission for `prompt-skill-routing/phase-01`
exited 0 (`admitted`); the component workflow check exited 0 (`Ready`).

## 3. Obligations

| Source | Obligation | Discharge |
| --- | --- | --- |
| §4 O1, §9 O1 row, dvt-mvp | Token-bound receipt and declaration, Skill and tool-order observation, the §2 verdict table with its precedence; `prompt.py report` is the first consumer | §6 A–D; §8 T1–T3 |
| §4 O2, §9 O2 row | Token-only journal, marker scan, Skill input limited to installed names | §6 C, E; §8 T4 |
| §4 O3, §9 O3 row | `no-delivery`, `unsettled`, `unrouted`, `mismatch`, `late-route`, `gate-skipped` each from a synthetic turn; `no journal` and `doctor` on total non-delivery | §6 D, F; §8 T2, T6 |
| §4 O4, §9 O4 row | Setup registers the observer with its ownership receipt; paired dvtm and dvtp cases; rebuild and bump | §6 F; §8 T7–T9 |
| §0 rules | A claim never earns a success verdict alone; prompt text never stored; reject a known-bad control | §6 D; §8 T1 control, T4 |
| §2 Verdicts, rows 7–10 | `continue:`, `read-only`, `clarify`, `none` verdicts are part of the one verdict function | §6 D; §8 T2 (D6) |
| §6 risks | Self-reported routes; prompt leakage; extra hook latency | §8 T1, T4, T5 |
| §8 checkpoint | First 90 implementation minutes for O1, report before O2–O4 | §10 |
| §10 decisions 1–2 (ruled) | Declaration by token-bound command; keep the last 1,000 turns per worktree | §6 B, C |
| Prior close residual | Claude installed-rehearsal slots stay with phase 3 (C1) | §9 |

The plan's §9 rows for this phase, quoted: “`tests/test_workflow_routing_turns.py::test_turn_route_ledger`
(the MVP and its declaration-only control); each row of the §2 table and its
precedence from a synthetic turn; a refused unknown or other-session token”;
“Marker scan over every journal file; a Skill call with a non-installed name is
recorded as `other`”; “One synthetic turn per delivery verdict; `no journal`
and `doctor` on a fixture with handlers removed”; “`tests/test_workflow_routing_setup.py -k skill_observer`,
`build_plugins.py --check --parity-base`, `bash devtools/ci_local.sh parity`”.

## 4. Standing design rules

- **A script change comes with a test.** `prompt.py` (`context`, `main`, new
  `observe`, and the new `declare`, `report`, `verdict`) and
  `hook_setup.py` (`group`, `effective_handlers`) are each exercised by T1–T9,
  which fail on the base because the module and handlers do not exist.
- **The plugins are rebuilt, and released under a new version.** The
  `workflow-routing` skill changes, so `release_plugins.py bump` and
  `build_plugins.py --check --parity-base` run (T8).
- **A wording change says what prompted it.** The skill's setup and doctor
  text gains the report and observer because #233 says a configured hook
  gives no evidence of routing.
- **Shared skills stay general.** The ledger, routes and verdicts hold for any
  opted-in repository; nothing names dev-tools paths or this owner.
- **Both agents read the same file.** The skill text names the companion path
  `.devtools/workflow-routing/prompt.py`, which both clients run the same way;
  Codex handlers stay unregistered in this phase and the text says so.
- **Captures on the site are real output.** No site capture in this phase;
  phase 3 owns the site (O10).
- **The page that describes it is updated too.** `docs/adopt.html` describes
  setup handlers; its handler list gains the Claude observer in this phase.
  The routing page's report section is phase 3.

**GND-first (Incremental).** Decision `turn-route-verdict`, sole rule owner
`verdict` in `prompt.py`; by the owner's ruling on review finding R9 the pinned
GND model holds no rule for it, and `verdict` stays its only owner. First public result `prompt.py report` on the T1 turn. Reuse:
none for the rule; it is new. Independent expected results are the §8 T2
table rows, written before code. Refusal control: T3. Bypass control: the T1
declaration-only turn must not be `routed`.

dvt-premises {"claims":{"skill-payload":{"kind":"assumption","statement":"Claude Code PostToolUse for the Skill tool carries tool_name Skill and the skill name in tool_input.skill."},"isolated-path":{"kind":"assumption","statement":"python -I leaves the script directory off sys.path, so the journal code must live in the companion file itself."},"session-env":{"kind":"assumption","statement":"Claude Code sets CLAUDE_CODE_SESSION_ID in its Bash tool's environment to the session_id its hooks receive, so prompt.py declare can bind a token to its session."}},"depends":[]}

All three are assumptions: the synthetic tests feed the payload shape and the
session variable directly, and phase 3's live run is the first observation of
them. Without the variable every declaration is refused and turns report
`unrouted`. A different field name
changes one adapter line, not the design.

## 5. Goal

`prompt.py report` exits 0 and prints the §6 D verdict for every synthetic
Claude turn in T2, with `routed` for the MVP turn and `mismatch` for its
declaration-only control; every refusal in T3 exits 2 and writes no row; the
marker scan in T4 finds zero prompt markers; the setup cases in T7 exit 0 on
both plugins and refuse a tampered companion.

## 6. Design

Reuse, from the index searches recorded for this phase (receipts
`c297a42070f64db5aa7389fb71982e1d` “turn route verdict report” and
`9d2966a9de0946808e84bb8bbc3d8d63` “skill tool observation journal”, and the
milestone search “prompt hook routing context”):

| Capability | Found | Decision |
| --- | --- | --- |
| Opt-in, root and provider checks | `routing.prompt` `opt_in`, `event_root` | reuse |
| Hook groups, ownership receipt, effective-handler check | `routing.setup` `group`, `effective_handlers` | adapt |
| Private store under the Git common directory | `coders.capture` journal pattern, `usage_accounting` common-dir lookup | adapt the pattern; new file, no import (the companion runs with `-I`) |
| Turn journal, declaration, verdicts, report | nothing | new functions in `skills/workflow-routing/scripts/prompt.py` (D3 amended) |

### A. Companion layout

The journal, declaration, verdict and report code lives in the one companion,
`.devtools/workflow-routing/prompt.py`, bound by the existing `sha256` in
`hooks.json`. No second companion file is installed: an adopter's component
index exempts only the verified `prompt.py` (finding F1). A companion whose
bytes no longer match makes the observer a silent no-op and `doctor` reports
it. (D3, amended)

### B. Receipt and declaration

On UserPromptSubmit, after `opt_in` succeeds and only when the receipt also
binds the observer for this harness (`opt_in(..., observe=True)`), `context`
calls `receipt(root, harness, event)` and adds two keys to the existing
`additionalContext` object, keeping the 2 KiB envelope bound:

```json
{"turn": "<16 hex>", "route": "Before any tool other than a read, run: python3 .devtools/workflow-routing/prompt.py declare --token <16 hex> --route <skill|continue:skill|read-only|clarify|none>"}
```

Phase 2 owns the directive's wording and policy; this phase ships the one
sentence above.

```text
prompt.py declare --token T --route R     exit 0 wrote, 2 refused (stderr names the reason)
prompt.py report [--last N] [--format text|json]  exit 0, 2 on an unreadable journal
```

`declare` takes its session from `CLAUDE_CODE_SESSION_ID`, hashed as the
receipt hashes `session_id`. A plugin-qualified name (`<provider>:<skill>`,
including after `continue:`) is accepted when the observer's `resolve_skill`
rule accepts it, and the bare name is recorded. `declare` refuses, writing
nothing: an unknown token; a missing session or a token whose receipt belongs
to another session; a token whose turn is settled or superseded; a route outside the vocabulary (installed skill names
from `.devtools/workflow-routing/skills.json`, `continue:<installed skill>`,
`read-only`, `clarify`, `none`); a second declaration for the same turn.

### C. Journal

`<git common dir>/dev-tools/routing/turns.jsonl`, mode 0600 in a 0700
directory, one JSON object per line, appended under `fcntl.flock` on
`turns.lock`. Rows:

```json
{"v":1,"kind":"receipt","turn":"<token>","session":"<sha256(session_id)[:16]>","harness":"claude","worktree":"<16 hex>","ordinal":3,"workflow":"milestone","phase":"phase-1","gate":"approved","previous":"handle-issue","at":1766150000}
{"v":1,"kind":"declare","turn":"<token>","route":"handle-issue","at":1766150001}
{"v":1,"kind":"tool","session":"<16 hex>","tool":"Skill","skill":"handle-issue","at":1766150002}
{"v":1,"kind":"guard","session":"<16 hex>","denied":true,"at":1766150003}
{"v":1,"kind":"stop","session":"<16 hex>","at":1766150004}
```

`tool` is the tool name if it matches `[A-Za-z0-9_.:-]{1,64}`, else `other`;
`skill` is present only for `Skill` and is an installed name or `other`. No
other event field is written. Compaction keeps the last 1,000 receipts per
worktree and their rows, rewriting through a temporary file and `os.replace`
under the lock. The prompt is read only to compute nothing: phase 1 stores no
explicit-request token (phase 2, O6).

### D. Verdicts

`verdict(turn) -> str` applies the plan's §2 table in its order; the
first match wins. Rows bind to a turn by token (declare) or by session in
file order between that session's receipt and its next receipt (tool, guard,
stop). A Stop settles the turn; later tool, guard and stop rows of that session
stay with it until the next receipt. Tool rows with no open receipt for their session form a `no-delivery`
turn. A receipt followed by another receipt in the same session with no stop
is `unsettled`; the last receipt with no stop yet reports `open`, not a
verdict. Read tools for Claude: `Read`, `Grep`, `Glob`, `LS`, `NotebookRead`,
`WebFetch`, `WebSearch`, `Skill`, `TodoWrite`, `ToolSearch`, `AskUserQuestion`.
Every other tool, including `Bash` and MCP tools, is not a read. The `Bash`
call that runs `prompt.py declare` writes its declare row before its own
PostToolUse row, so it never counts as late. (D5, D6)

### E. Observer

`prompt.py claude --observe DIGEST` handles PostToolUse (matcher `*`) and Stop
for an opted-in worktree; it writes one row and prints nothing. The existing
write guard appends a `guard` row when it denies. Outside opt-in, or when the
digest or companion check fails, it exits 0 and writes nothing.

### F. Setup and doctor

`hook_setup.group` gains the observer groups for Claude; `effective_handlers`
counts exactly one observer for PostToolUse and Stop when routing is enabled
for Claude. When Claude is routed, setup writes `skills.json` from the selected installation's skill
directory names, under sync only the skills the `.devtools-receipt.json`
inventory says were delivered; each name must match the tool-name characters
of §6 C. A setup that routes only Codex writes no `skills.json`. The ownership
receipt keeps its one companion digest and, with `skills.json`, adds
`skills_sha256`, the digest of `skills.json`; the observer and `declare` treat
a mismatching or invalid `skills.json` as an empty vocabulary. `doctor` reports
the observer as missing, tampered or present. `prompt.py report` with no
journal file prints `no journal for this worktree` and exits 0.

## 7. Decisions

| # | Question | Readings, cost and ruling |
| --- | --- | --- |
| D1 | Approval instrument | (a) this prose with the §8 T2 table as the narrated corpus, approved before code (proposed: the verdict table is a validation predicate, so the corpus rows are the expected results); (b) a separate fixture corpus first, about one extra session Ruling (o) 2026-12-19: owner approved the proposed reading. |
| D2 | Vocabulary source | (a) setup writes `skills.json` from the selected installation (proposed: one file, bound by the receipt); (b) scan plugin and sync folders at every declare: slower, and the hook cannot see the plugin root Ruling (o) 2026-12-19: owner approved the proposed reading. |
| D3 | Where the journal code lives | (a) `route.py` companion loaded by digest (proposed); (b) all inside `prompt.py`: one file but 1,048 lines already and the CLI would share its harness-only `main` Ruling (o) 2026-12-19: owner approved the proposed reading. Amendment (o) 2026-12-19, owner “Fold into prompt.py”: reading (b), after finding F1; `prompt.py` takes `declare` and `report` as its first argument beside the harness names. |
| D4 | Journal format | JSON lines with a lock and per-worktree compaction (proposed); SQLite would add locking for free but a binary private file the report cannot show Ruling (o) 2026-12-19: owner approved the proposed reading. |
| D5 | Read-tool set | The §6 D list (proposed). Counting `TodoWrite` and `AskUserQuestion` as reads changes `late-route` verdicts only Ruling (o) 2026-12-19: owner approved the proposed reading. |
| D6 | Phase split for verdict rows 7–10 | The one verdict function covers all routes now (proposed); phase 2 owns the directive and the live meaning of those routes. The other reading defers rows 7–10, leaving O1's table incomplete Ruling (o) 2026-12-19: owner approved the proposed reading. |
| D7 | Implementation driver | Claude Code in this session (proposed); the comparison selector for the Codex primary returned `[]`, so no trials either way. Reviewer: one Gemini round (`--reviewer agy`) on the diff Ruling (o) 2026-12-19: owner approved the proposed reading. Amendment (o) 2026-12-19, owner “Proceed with agy”: the coder is Gemini 4 Neon High through Antigravity CLI (`agy`), run by the implement guide's agy recipe in its own sandboxed worktree with a per-round scope check; Claude Code in this session stays the driver and supervisor; the diff review is Claude Code in print mode (`--reviewer claude`), since the coder cannot review its own work. No execution wave is selected. agy implementation usage has no installed capture source, so the phase record stays pending on usage evidence until a measured turn re-verifies the work. |
| D8 | Commit-hook readiness | The inspector exited 1: the shared hook at `~/.local/share/dev-tools/git-hooks/pre-commit` runs the Codex marketplace copy of `check.py`, not the project line. (a) a phase-scoped owner exception, since commits are checked by that hook and by `check.py --range` before the PR (proposed); (b) add the project line to the shared hook, which changes every repository using it Ruling (o) 2026-12-19: owner approved the proposed reading. |
| D9 | Observer latency ceiling | p95 under 150 ms per event on beast-3 (proposed), measured in T5 Ruling (o) 2026-12-19: owner approved the proposed reading. |
| D10 | Spec review | None (proposed): the plan had its round; the diff gets one Ruling (o) 2026-12-19: owner approved the proposed reading. |

## 8. Tests

All focused, on beast-3, Python 3.11. New file `tests/test_workflow_routing_turns.py`
reuses the `project` and `install` fixtures of `test_workflow_routing_setup.py`.

| Test | Case | Expected |
| --- | --- | --- |
| T1 `test_turn_route_ledger` | Receipt, declare `handle-issue`, Skill `handle-issue`, stop; then a turn declaring `handle-issue` with no Skill call | report exits 0: `routed`, then `mismatch` |
| T2 `test_verdict_table[...]` | One turn per row: no receipt + tool + stop → `no-delivery`; receipt, receipt → `unsettled`; guard denial → `gate-skipped`; Bash before declare → `late-route`; no declare → `unrouted`; declare X, Skill Y → `mismatch`; `continue:X` with previous X → `routed`; `read-only` with only Read → `read-only`; `read-only` with Edit → `mismatch`; `clarify` with Grep → `clarify`; `none` with Bash → `lane`. Precedence: guard denial + late tool → `gate-skipped`; late tool + matching Skill → `late-route`; tool rows with no receipt but a Skill → `no-delivery` | each exact verdict |
| T3 `test_declare_refusals[...]` | Unknown token; settled token; superseded token; `route=publish-site` (not installed); `continue:nope`; second declare | exit 2, journal bytes unchanged |
| T4 `test_journal_holds_no_prompt` | Prompts with 12-byte canaries; Skill `tool_input` with an extra canary field and a non-installed name; Bash with a canary command | no canary in any file under the journal directory; skill recorded `other` |
| T5 `test_observer_latency` | 50 PostToolUse events | p95 below D9's ceiling |
| T6 `test_no_journal_and_doctor` | Opted-in project with observer handlers removed | report prints `no journal for this worktree`, exit 0; doctor names the missing observer |
| T6b `test_not_opted_in` | Same events in a project without routing | no journal directory created |
| T7 `test_workflow_routing_setup.py -k skill_observer` | Preview, apply, reapply on both plugins and sync; tampered `prompt.py` | one observer per event, byte-stable reapply; tampered companion writes nothing and doctor reports it |
| T8 | Packaging | `build_plugins.py --check --parity-base` exits 0 |
| T9 | Installed parity | `bash devtools/ci_local.sh parity` exits 0 (slow, once before the record) |

Requirements. Each ID maps to the command on its own line below it.

| ID | Obligations |
| --- | --- |
| O1 | O1, the plan's first result (dvt-mvp) |
| VERDICTS | O1 |
| PRIVACY | O2 |
| DELIVERY | O3 |
| SETUP | O4 |
| PACKAGE | O4 |

O1

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py::test_turn_route_ledger
```

VERDICTS

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k "turn_route_ledger or verdict_table or declare_refusals"
```

PRIVACY

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k "holds_no_prompt or observer_latency"
```

DELIVERY

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k "no_journal or not_opted_in"
```

SETUP

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k skill_observer
```

PACKAGE

```sh
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 596696d352dc69d54ab8174e481869fa4bf6bf97
```

Impact closure: `tests/test_workflow_routing_hooks.py` and
`tests/test_workflow_routing_guard.py` (the changed `context` and guard),
`tests/test_consumer_startup.py` (readiness through `effective_handlers` and
`inspect_handlers`, review finding R1; `test_t6_silence_never_arms_a_governed_turn`
is a known red at the base), the review round's regression cases
`tests/test_workflow_routing_turns.py -k r1_`,
strict component index, `components_index.py changed --base 596696d3 --strict`,
`check.py --range origin/main..HEAD`, `reach_gate.py phase`. The full suite
and the rehearsal suite stay unselected.

dvt-verification {"driver":"claude","slow":{"command":"bash devtools/ci_local.sh parity","trigger":"After the paired plugin rebuild and before the phase record on beast-3","reason":"Check installed behavior across deliveries outside the first fixture"}}

## 9. Out of scope for this phase

Codex handlers and observation (phase 2, O5); the directive's routing policy,
explicit-request token and live meaning of `continue:`, `read-only`, `clarify`
and `none` (phase 2, O6–O7); live prompts, C1 and the site (phase 3);
enforcing a route; any change to owner gates or the write guard's decisions.

## 10. Size

`prompt.py` about 360 added (D3 amended); `hook_setup.py`
and `setup.py` about 80; skill text and `docs/adopt.html` about 30. Budget the
first 90 implementation minutes for T1, then report before T2–T9.

dvt-estimate {"source":[380,620],"tests":[350,650],"fixtures":[0,60],"generated":[800,1500]}

## 11. Approval instrument

Proposed: this prose, with §8 T2 as the narrated corpus (D1). One Gemini
review of the diff. (o) Amended by D7: one Claude Code review of the diff. No spec review round (D10), no trials, no full suite.

## 12. Implementation findings

- **F1 (refutes D3 reading (a)).** With a separate `route.py` installed under
  `.devtools/workflow-routing/`, the adopter-side component index refuses with
  `ambiguous_scope` at `.devtools/workflow-routing/route.py`: it exempts only
  the verified `prompt.py` (`skills/components/scripts/components_index.py`,
  the `verified_routing_companion` branch), which is outside this phase's
  paths. Seen on beast-3 in 12 cases of `tests/test_workflow_routing_setup.py`
  (agy round 2). Repair: D3 amended to reading (b).
- **F2 (impact, expected).** Existing setup and hook tests pin the pre-observer
  hook set and installed files (`test_workflow_routing_setup.py` lines 183,
  1256, 1784; `test_workflow_routing_hooks.py` `test_b2`). They change with the
  observer and `skills.json`, inside the approved paths.
- **F3 (impact, missed by this spec; review R1).** Readiness reads the
  effective handler view through `hook_setup.effective_handlers` and
  `inspect_handlers`, which `tests/test_consumer_startup.py` covers. Its
  fixture flattens `SessionStart`, `UserPromptSubmit` and `Stop` only, so the
  required Claude observer makes 16 cases fail. The file joins the approved
  paths and the impact closure; its fixture flattens `PostToolUse`, and the
  Stop-duplication case duplicates the capture producer only.
- **F4 (impact, missed by this spec; found by T9).** The installed-parity
  runner pins the reviewed bytes of both `workflow-routing/SKILL.md` copies in
  `tests/fixtures/plugin-parity/cells.json`, the Claude hook set and the
  number of files setup changes, and `devtools/ci_local.sh` and
  `devtools/release_plugins.py` pin the runner's and the catalog's SHA-256.
  A Codex-only setup also wrote a `skills.json` nothing reads. Repair, owner
  ruling 2026-12-19 “yes”: setup writes `skills.json` only when Claude is
  routed (§6 F); the catalog takes the two reviewed `SKILL.md` digests; the
  runner expects the Claude observer groups and `skills.json` for a Claude
  setup; `devtools/ci_local.sh` and `devtools/release_plugins.py` join the
  approved paths for those two pins only.

Review round [phase-1-r1](reviews/phase-1-r1/FINDINGS.md), owner ruling
2026-12-19 “Approve as proposed”:

- **R1** blocking: F3 above.
- **R2** blocking: a receipt only where the observer is bound (§6 B).
- **R3** blocking: rows after a Stop stay in their turn (§6 D).
- **R4** hardening: sync vocabulary limited to delivered skills (§6 F).
- **R5** blocking: plugin-qualified names in `declare` (§6 B).
- **R6** hardening, deferred to phase 2 as an open question: the journal is
  bounded in receipts only, and each prompt re-parses it under the 1.75 s
  alarm (the reviewer measured 1.56 s CPU at 5 worktrees × 1,000 turns × 100
  tools).
- **R7** blocking: other-session tokens refused through `CLAUDE_CODE_SESSION_ID` (§6 B).
- **R8** hardening: `skills.json` validated and bound by `skills_sha256` (§6 F).
- **R9** completeness: no GND model rule; `verdict` is the sole owner (§4).
- **R10** completeness: tests for compaction, `report --last`, text rows and
  `effective_handlers(observer=True)` come with the fixes.

Review round [phase-1-r2](reviews/phase-1-r2/FINDINGS.md), owner ruling
2026-12-20 “Approve as proposed”:

- **R2-F1** hardening: with the observer removed from settings, prompts still
  get receipts and the report shows those turns `open` or `unsettled`; the
  documents say so instead of “no journal”, which stays the answer when no
  prompt hook has run.
- **R2-F2** blocking: the observer binding check runs inside the existing
  error handling in `context` and in the guard's denial path, so the hook
  alarm there never changes the hook's answer.
- **R2-F3** completeness: the `session-env` premise above; the documents name
  `CLAUDE_CODE_SESSION_ID`.
- **R2-S1 to R2-S3** rejected: committed records are not edited, approval
  paths are retained, and the native verifier reads exactly the approved
  requirement commands.
