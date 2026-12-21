# Route every prompt through a dvt skill, with evidence

Status · Amended draft for [#233](https://github.com/vasiloglou/dev-tools/issues/233), 2026-12-19.
Driver Claude Code (Opus 5.5). Gemini 4 Neon High (`--reviewer agy`) reviewed
SHA-256 `f1822f30df3b2ee5af2fca09f5b49f63c46651fc43241409fc1eb59475e978fc`
and requested changes. The [findings ledger](reviews/plan-r1/FINDINGS.md)
tracks F1–F9. This amendment has no second review. The plan ruling is the
owner's. Manual mode: no delegation, `auto=false`.

**Goal.** In an opted-in repository, every user turn in Codex and Claude Code
gets a route before task work begins, and the owner can see afterwards, per
turn, which dvt skill was selected and which was actually used. No raw prompt
text is stored.

**First useful result.** In the existing rehearsal fixture with the dvtm plugin
installed, feed the installed Claude Code hooks one turn: a prompt submit,
`route.py declare` with that turn's token and route `handle-issue`, a `Skill`
tool call for `handle-issue` and a stop. `route.py report` prints one row:
harness `claude`, declared `handle-issue`, used `handle-issue`, verdict
`routed`. A control turn that declares `handle-issue` and stops with no skill
call must report `mismatch`, never `routed`. (F2, F9)

dvt-mvp {"version":1,"outcome":"Report the declared and used skill for a turn","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py::test_turn_route_ledger","expected":"A declared and used handle-issue turn reports routed and the declaration-only control reports mismatch","checkpoint":"First focused run, within 90 implementation minutes"}

dvt-plan-review {"driver":"claude"}

**Completion.** Every obligation below is met by its named check, the live
rehearsal of §9 has run in both harnesses under the owner's spend ruling, and
the close carries the question sweep, an independent close review and the
close ruling.

## 0. Binding design rules

Each phase spec discharges the seven [standing design rules](../../../../.devtools/project.md#standing-design-rules)
by name, and the [plugin contribution rule](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins):
dvtm and dvtp ship the same source, with paired success and refusal cases.

Routing names a route. It grants no approval, records no ruling and widens
no write scope: owner gates stay where the owning skill puts them. A hook
claims only what it observes. A route the assistant declares is a claim; a
tool call the hook sees is an observation. A verdict of success needs an
observation that agrees with the claim, and a claim alone never earns one.
Prompt text never enters the journal, a record, a test artifact or CI logs.
A verifier must reject a known-bad control.

## 1. Scope, sources and authority

Base `596696d352dc69d54ab8174e481869fa4bf6bf97`, dvtm and dvtp 0.2.95. The
owner asked on 2026-12-19 to plan this as a milestone after triage classed
#233 a capability. #233 follows [#117](https://github.com/vasiloglou/dev-tools/issues/117)
and [#135](https://github.com/vasiloglou/dev-tools/pull/135), delivered by the
[automatic-workflow-routing](../../automatic-workflow-routing/006-close.md)
milestone.

Observed at the base: the prompt hook (`routing.prompt`,
`skills/workflow-routing/scripts/prompt.py`, `context`) emits workflow, phase,
gate and completion facts in `additionalContext`, and the assistant interprets
the repository instructions. Setup (`routing.setup`, `hook_setup.py`) already
manages SessionStart, UserPromptSubmit, Stop and a PreToolUse write guard,
which matches `Write|Edit` in Claude Code and `apply_patch` in Codex.
Nothing records the selected or used skill, so a configured hook gives no
evidence of routing, as #233 says. The prior close left the 40 Claude
installed-rehearsal slots and their live guard proof to the maintainer.

## 2. Contract proposal and product behavior

**Turn receipt.** On UserPromptSubmit the opted-in hook writes a turn receipt to
a private journal under the Git common directory (never tracked): harness,
session hash, turn ordinal, a random turn token, worktree hash, workflow,
phase and gate facts, the previous turn's route, and an explicit-request
token. The explicit-request token is the skill name when the prompt begins
with `/<name>` or `$<name>` for an installed skill, else empty; the hook
keeps nothing else of the prompt. A new receipt in the same session closes
any open earlier turn as `unsettled`. The hook adds the turn token and a
routing directive to `additionalContext`. (F4, F5)

**Routes.** A route is one of: a dvt skill name; `continue:<skill>` for a
follow-up inside the active skill; `read-only` for a question answered from
what exists; `clarify` for an ambiguous request, which permits reading and
asking but no consequential action; `none` when the project lane says no
skill applies. An explicit skill request wins. The configured workflow
selects between dvtm and dvtp skill names. A short approval continues the
active skill and its gate; it never becomes a ruling by itself. The
directive names the active skill and gate from the previous turn's route
and the workflow facts, which is the conversation context the hook can
see. (F5)

**Declaration.** The assistant declares with `route.py declare --token T
--route R` before any tool call that is not a read. The token binds the
declaration to one session's turn; an unknown, settled or other-session
token is refused. `R` must name an installed skill of the selected provider
or one of the fixed routes. When the receipt carries an explicit-request
token, any other route is refused. (F4, F5)

**Observation.** Claude Code: PostToolUse on every tool records the tool
name and order only, and for `Skill` the skill name when it is an installed
skill (any other value is recorded as `other`). Codex: PostToolUse records
the tool name and order, and a read of an installed `SKILL.md` path as that
skill's name. Phase 2 confirms the Codex event shapes on the supported
version before relying on them. No tool argument text is kept. (F6, F7)

**Verdicts.** On Stop the hook settles the turn. `route.py report` prints one
row per turn with the declared route, the skills used, the ordered tool
names, and one verdict, the first that applies:

| Order | Verdict | Observed condition |
| --- | --- | --- |
| 1 | `no-delivery` | A Stop or tool event arrived for a session turn with no submit receipt |
| 2 | `unsettled` | A receipt was never settled by Stop |
| 3 | `gate-skipped` | The write guard denied or saw a write before the owning gate's approval |
| 4 | `late-route` | A tool other than a read ran before the declaration |
| 5 | `unrouted` | No declaration |
| 6 | `mismatch` | Declared skill not used, a different dvt skill used, or an explicit request not followed |
| 7 | `routed` | Declared skill used, or `continue:<skill>` whose skill was used this turn or was the previous turn's used skill |
| 8 | `read-only` | Declared `read-only` and every observed tool is a read |
| 9 | `clarify` | Declared `clarify` and every observed tool is a read |
| 10 | `lane` | Declared `none` and no dvt skill used |
| 11 | `unobservable` | The harness gives no observation for the claim (Codex, if phase 2 finds so) |

A `read-only` or `clarify` turn with a write is `mismatch`. A short approval
that writes a planning record still needs that skill's own gate evidence;
routing writes no ruling. (F1, F7, F9)

**Delivery.** Per-turn `no-delivery` covers a turn where some dev-tools hook
fired but the submit receipt is missing. When no hook fires at all, or on
an install without the new handlers, the journal is empty for that session.
`route.py report` then says `no journal` for the worktree, and `doctor`
reports whether the handlers are registered, trusted and owned; it claims no
per-turn result it cannot see. (F3)

**Privacy.** The journal stores no prompt, response or tool argument text:
only installed skill names, route tokens, tool names, digests, counts and
timestamps. A test sends prompts with distinctive 8-byte-or-longer markers
and asserts no marker appears in any journal file; names of installed
skills and fixed route tokens are the only allowed vocabulary. (F6)

## 3. Dependencies and artifact homes

Reuse, from the component index search for this milestone:

| Need | Existing component | Decision |
| --- | --- | --- |
| Opt-in, workflow facts, submit context | `routing.prompt` (`context`, `opt_in`) | adapt |
| Hook registration, ownership receipt, doctor | `routing.setup` (`hook_setup.py`, `setup.py`) | adapt |
| Private turn journal under the Git common directory | `coders.capture` (`usage_capture.py`) | reuse its journal pattern, not its usage schema |
| Write guard observations | `routing.prompt` (`write_guard`) | reuse for `gate-skipped` |
| Live rehearsal fixture, grader and runners | `tests/workflow_routing/` | extend |

New code: `skills/workflow-routing/scripts/route.py` (`declare`, `report`) and
the turn-settling adapter in `prompt.py`. Incremental adoption comes from
`.devtools/gnd-adoption.json`. The new decision is `turn-route-verdict`, first
consumed by `route.report`, as a new rule in the pinned GND model.

dvt-prerequisites {"version":1,"outcome":"O1","input":{"revision":"596696d352dc69d54ab8174e481869fa4bf6bf97","path":"tests/workflow_routing","sha256":"a0c5645f522bda6bf21012d4c9f0cf07541e1f8e0961ba937c8020c0fd6cc634"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py::test_turn_route_ledger","edges":[],"adoption":{"mode":"incremental","decisions":["turn-route-verdict"],"consumer":"route.report","application":"new"}}

## 4. Phases, deliverables and obligations

### Phase 1

The turn ledger for Claude Code, from receipt to verdict, in both plugins.
Without the receipt there is no verdict and without the verdict no evidence,
so these are one phase. O1 comes first; O2–O4 follow the checkpoint.

| ID | Source | Required result and first consumer |
| --- | --- | --- |
| O1 | #233 "Show which skill was selected and actually used" | Token-bound receipt and declaration, Skill and tool-order observation, and the §2 verdict table with its precedence; consumer `route.report` |
| O2 | #233 "without storing raw prompts" | Token-only journal; the marker scan; Skill input limited to installed names |
| O3 | #233 "Distinguish missing hook delivery, incorrect selection and skipped gates" | `no-delivery`, `unsettled`, `unrouted`, `mismatch`, `late-route` and `gate-skipped` each from a synthetic turn; `no journal` and `doctor` for total non-delivery |
| O4 | CONTRIBUTING, both plugins | Setup registers the PostToolUse observer with its ownership receipt, paired dvtm and dvtp cases, rebuild and bump |

### Phase 2

Routing policy in the directive and the Codex adapter. Depends on phase 1.

| ID | Source | Required result and first consumer |
| --- | --- | --- |
| O5 | #233 "route every user turn in Codex and Claude Code before task work" | Codex receipt, tool order and skill observation, or `unobservable` with the reason |
| O6 | #233 "Honor explicit skill requests, the configured workflow, current checkout, conversation context and owner gates" | Explicit-request token and its refusal, provider selection from the workflow, worktree binding, the directive's active skill and gate from the previous turn, and gate facts carried unchanged |
| O7 | #233 "Reuse the active skill … Give read-only questions a lightweight route … clarify before consequential actions. Routing grants no approval." | `continue:`, `read-only`, `clarify` and `none` routes and verdicts; a check that a routed short approval leaves gate state and planning files unchanged |

### Phase 3

Live rehearsal with installed plugins in both harnesses. Depends on phase 2.

| ID | Source | Required result and first consumer |
| --- | --- | --- |
| O8 | #233 "Verify with real prompts covering phase continuation, issue filing, review, status, a short approval, a topic change and an ambiguous request" | Those seven scenarios plus an explicit skill request, per harness, graded from the journal and the native transcript |
| O9 | #233 "Confirm that follow-ups do not restart completed work or repeat tests" | Grader fails a follow-up turn that reruns a completed step or a test command already run with the same inputs |
| C1 | [automatic-workflow-routing close](../../automatic-workflow-routing/006-close.md#residuals-and-boundaries) | Claude installed-rehearsal slots that these scenarios cover are run; the rest stay with the maintainer, by name |
| O10 | Site and skills | `workflow-routing` skill, `docs/adopt.html` and the routing page describe routes, the report and its limits |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O5","producer":"phase-2","consumer":"phase-3"}
dvt-obligation {"id":"O6","producer":"phase-2","consumer":"phase-3"}
dvt-obligation {"id":"O7","producer":"phase-2","consumer":"phase-3"}
dvt-obligation {"id":"O8","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"O9","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"C1","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"O10","producer":"phase-3","consumer":"phase-3"}

## 5. Documentation, skills and compatibility

Each phase updates the surfaces its change touches: phase 1 the
`workflow-routing` skill's setup and doctor text; phase 2 the directive's
wording, which is skill text and needs its prompting run; phase 3 the site.
Existing installs keep working: without the new handlers the report says
`no journal` and `doctor` names the step to apply. Both clients read the same
skill file; the spec checks `${CLAUDE_PLUGIN_ROOT}` and Codex paths. Every
skill change bumps and rebuilds both plugins.

## 6. Risks and controls

- **The directive becomes noise** that the assistant ignores. Control: the
  live grader counts `unrouted` and `late-route` turns; the directive stays
  under the 2 KiB context budget the hook already enforces.
- **Self-reported routes.** Control: the §2 table; a declaration alone
  reaches `mismatch`, never `routed`, and a `read-only` claim with a write
  is `mismatch`.
- **Codex cannot observe skill use.** Control: phase 2 checks it first;
  `unobservable` is a verdict, not a pass.
- **Prompt leakage.** Control: token-only schema, installed-name allowlist,
  the marker scan, and no journal path in tracked files.
- **Extra hook latency** from an observer on every tool. Control: the
  existing bounded reads and timeouts; phase 1 measures the added time per
  event and the spec sets a ceiling.

## 7. Out of scope

Enforcing a route by refusing tool calls, a model classifier inside the hook,
inferring an explicit request from prose, storing or transmitting prompts,
changing owner gates, Claude guard work beyond C1, the unfinished-heading
parser finding owned by workflow-routing maintenance, and any release tag or
merge.

## 8. Execution, approval and review protocol

One Gemini plan review round, held (plan-r1); the owner rules on the amended
plan. Each phase: spec and owner gate, the [comparison sampling rule](../../../../.devtools/project.md#sample-coding-jobs-for-comparison)
applied before the spec gate, private token capture, test-first
implementation, focused checks on beast-3, diff review, refactoring review,
record and commit. Phase 3's live runs spend provider quota in both harnesses:
the phase 3 spec states the number of runs and needs the owner's ruling on it.

Budget the first 90 implementation minutes of phase 1 for O1. At the
checkpoint report the result or the exact blocker before O2–O4.

## 9. Verification and close

All checks focused, on beast-3. The test files below are phase deliverables
with no planning-time result.

| Criterion | Verification |
| --- | --- |
| O1 | `tests/test_workflow_routing_turns.py::test_turn_route_ledger` (the MVP and its declaration-only control); each row of the §2 table and its precedence from a synthetic turn; a refused unknown or other-session token |
| O2 | Marker scan over every journal file; a Skill call with a non-installed name is recorded as `other` |
| O3 | One synthetic turn per delivery verdict; `no journal` and `doctor` on a fixture with handlers removed |
| O4 | `tests/test_workflow_routing_setup.py -k skill_observer`, `build_plugins.py --check --parity-base`, `bash devtools/ci_local.sh parity` |
| O5–O7 | `tests/test_workflow_routing_turns.py -k 'codex or route_policy'` with recorded Codex events from the supported version; a routed short approval leaves gate facts and `.planning` bytes unchanged |
| O8, O9, C1 | Amended 2026-12-20 at close, by the owner's lean-protocol ruling in [auto-intake.md](auto-intake.md) and the phase 3 record ([004-phase-3.md](../004-phase-3.md)): four live scenarios per harness in a rehearsal clone (continuation, short approval, topic change, explicit request), judged from `prompt.py report` and the transcript, with no automated grader. Prior wording: Live run with `tests/workflow_routing/run_rehearsal.py` on the eight scenarios per harness; the grader exits 0. |
| O10 | Local link check, strict component index, `check.py --range origin/main..HEAD` |

dvt-close {"phases":["phase-1","phase-2","phase-3"],"questions":["Can Codex observe skill use on the supported version, or is it unobservable?","Did any live turn act before declaring a route, or repeat completed work?"],"requirements":{"O1":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py::test_turn_route_ledger","verdicts":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py","setup":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k skill_observer"},"slow":{"command":"bash devtools/ci_local.sh parity","trigger":"After each paired plugin rebuild and before close on beast-3","reason":"Check installed behavior across deliveries outside the first fixture"}}

## 10. Owner decisions and open questions

1. Declaration by command (proposed) or by a fixed line in the reply that the
   Stop hook reads? The command is checkable, binds to the turn token and
   keeps reply text out of the journal.
2. Journal retention: keep the last 1,000 turns per worktree (proposed) or
   a time limit?
3. Phase 3 spend. Turns per scenario: phase continuation 2, issue filing 1,
   review 1, status 1, short approval 2, topic change 2, ambiguous request 2,
   explicit request 1: 12 turns per harness per repetition. Three
   repetitions in two harnesses is 72 live turns (proposed); one repetition
   is 24. (F8)

Can Codex observe skill use on the supported version, or is it unobservable?

Did any live turn act before declaring a route, or repeat completed work?
