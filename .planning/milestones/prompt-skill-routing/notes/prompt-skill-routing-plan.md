# Route every prompt through a dvt skill, with evidence

Status · Draft for [#233](https://github.com/vasiloglou/dev-tools/issues/233), 2026-12-19.
Driver Claude Code (Opus 5.5). Independent plan review not run yet: the plan
goes to one Gemini round (`--reviewer agy`) before the owner's plan ruling.
Manual mode: no delegation, `auto=false`.

**Goal.** In an opted-in repository, every user turn in Codex and Claude Code
gets a route before task work begins, and the owner can see afterwards, per
turn, which dvt skill was selected and which was actually used. No raw prompt
text is stored.

**First useful result.** In the existing rehearsal fixture with the dvtm plugin
installed, feed the installed Claude Code hooks one turn: a prompt submit, a
`Skill` tool call for `handle-issue` and a stop. `route.py report` then prints
one turn row: harness `claude`, route `handle-issue`, used `handle-issue`,
verdict `routed`. A second turn that submits and stops with no skill call
prints verdict `unrouted`. A third with no submit receipt prints `no-delivery`.
The journal holds no prompt bytes.

dvt-mvp {"version":1,"outcome":"Report the selected and used skill for each turn without storing the prompt","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py::test_turn_route_ledger","expected":"Three synthetic Claude turns report routed, unrouted and no-delivery, and no journal byte sequence matches any prompt","checkpoint":"First focused run, within 90 implementation minutes"}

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
skill tool call or skill read the hook sees is an observation; the report
keeps the two apart. Prompt text never enters the journal, a record, a test
artifact or CI logs. A verifier must reject a known-bad control.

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
manages SessionStart, UserPromptSubmit, Stop and a PreToolUse write guard.
Nothing records the selected or used skill, so a configured hook gives no
evidence of routing, as #233 says. The prior close left the 40 Claude
installed-rehearsal slots and the native Claude guard follow-up to the
maintainer.

## 2. Contract proposal and product behavior

**Turn receipt.** On UserPromptSubmit the opted-in hook writes a turn receipt to
a private journal under the Git common directory (never tracked): harness,
session hash, turn ordinal, worktree hash, workflow, phase and gate facts, and
the previous turn's route. It adds the turn ordinal and a routing directive to
`additionalContext`: name the route before task work, reuse the active skill
for a continuation, and answer read-only questions on the lightweight route.

**Routes.** A route is one of: a dvt skill name; `continue:<skill>` for a
follow-up inside the active skill; `read-only` for a question answered from
what exists; `clarify` for an ambiguous request, which permits reading and
asking but no consequential action; `none` when the project lane says no
skill applies. An explicit skill request (`/name`, `$name` or the skill
named in words) wins. The configured workflow selects between dvtm and
dvtp skill names. A short approval ("yes", "approve") continues the active
skill and its gate; it never becomes a ruling by itself.

**Declaration.** The assistant declares the route with a bounded command,
`route.py declare --turn N --route R`, before its first tool call that is not
a read. The command validates `R` against the installed skills and writes only
the route token.

**Observation.** Claude Code: PostToolUse on `Skill` records the skill name
used. Codex: PostToolUse on the shell or read tool records a read of an
installed `SKILL.md` path, mapped to its skill name. Phase 2 confirms the
Codex event shape on the supported version before relying on it; if Codex
cannot observe skill use, the report says `unobservable` for Codex and the
live rehearsal grades from the transcript.

**Verdict.** On Stop the hook settles the turn. `route.py report` prints one
row per turn with declared route, used skills and one verdict:
`routed`, `continued`, `read-only`, `unrouted` (no declaration), `mismatch`
(declared skill not used, or a different dvt skill used), `gate-skipped`
(a write the guard saw before the owning gate's approval), and
`no-delivery` (a Stop or tool event with no submit receipt for that turn).
`doctor` reports a harness whose hooks are configured but never delivered.

**Privacy.** The journal stores no prompt, response or tool argument text:
only skill names, route tokens, digests, counts and timestamps. A test asserts
that no prompt byte sequence of length 8 or more appears in any journal file.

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
so these are one phase.

| ID | Source | Required result and first consumer |
| --- | --- | --- |
| O1 | #233 "Show which skill was selected and actually used" | `route.py report` gives one row per Claude turn with declared and used skill and verdict; consumer `route.report` |
| O2 | #233 "without storing raw prompts" | Journal holds only tokens and digests; prompt-byte scan test |
| O3 | #233 "Distinguish missing hook delivery, incorrect selection and skipped gates" | `no-delivery`, `unrouted`, `mismatch` and `gate-skipped` each from a synthetic turn, and `doctor` on undelivered hooks |
| O4 | CONTRIBUTING, both plugins | Setup registers PostToolUse `Skill` with ownership receipt, paired dvtm and dvtp cases, rebuild and bump |

### Phase 2

Routing policy in the directive and the Codex adapter. Depends on phase 1.

| ID | Source | Required result and first consumer |
| --- | --- | --- |
| O5 | #233 "route every user turn in Codex and Claude Code before task work" | Codex submit receipt and skill observation, or an explicit `unobservable` verdict with the reason |
| O6 | #233 "Honor explicit skill requests, the configured workflow, current checkout, conversation context and owner gates" | Directive and `declare` validation for explicit requests, workflow-selected provider and current worktree |
| O7 | #233 "Reuse the active skill … Give read-only questions a lightweight route … clarify before consequential actions. Routing grants no approval." | `continue:`, `read-only` and `clarify` routes; a short approval continues the active gate and records no ruling |

### Phase 3

Live rehearsal with installed plugins in both harnesses. Depends on phase 2.

| ID | Source | Required result and first consumer |
| --- | --- | --- |
| O8 | #233 "Verify with real prompts covering phase continuation, issue filing, review, status, a short approval, a topic change and an ambiguous request" | Seven scenarios per harness in the rehearsal fixture, graded from the journal and the native transcript |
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
`no-delivery` and `doctor` names the step to apply. Both clients read the same
skill file; the spec checks `${CLAUDE_PLUGIN_ROOT}` and Codex paths. Every
skill change bumps and rebuilds both plugins.

## 6. Risks and controls

- **The directive becomes noise** that the assistant ignores. Control: the
  live grader counts `unrouted` turns; the directive stays under the 2 KiB
  context budget the hook already enforces.
- **Self-reported routes.** Control: the verdict compares the declaration
  with the observed skill use, and a declaration alone is never `routed`.
- **Codex cannot observe skill use.** Control: phase 2 checks it first;
  `unobservable` is a verdict, not a pass.
- **Prompt leakage.** Control: token-only schema, the byte-scan test, and no
  journal path in tracked files.
- **Extra hook latency.** Control: the existing bounded reads and timeouts;
  phase 1 measures the added time per event.

## 7. Out of scope

Enforcing a route by refusing tool calls, a model classifier inside the hook,
storing or transmitting prompts, changing owner gates, Claude native guard
work beyond C1, the unfinished-heading parser finding owned by
workflow-routing maintenance, and any release tag or merge.

## 8. Execution, approval and review protocol

One Gemini plan review round (`--reviewer agy`), then the owner's plan ruling.
Each phase: spec and owner gate, the [comparison sampling rule](../../../../.devtools/project.md#sample-coding-jobs-for-comparison)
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
| O1–O3 | `tests/test_workflow_routing_turns.py`: the MVP case, each verdict from a synthetic turn, the byte scan, and a known-bad control (a declaration with no skill use must not be `routed`) |
| O4 | `tests/test_workflow_routing_setup.py -k skill_observer`, `build_plugins.py --check --parity-base`, `bash devtools/ci_local.sh parity` |
| O5–O7 | `tests/test_workflow_routing_turns.py -k 'codex or route_policy'` with recorded Codex events from the supported version |
| O8, O9, C1 | Live run with `tests/workflow_routing/run_rehearsal.py` on the seven scenarios per harness; the grader exits 0 |
| O10 | Local link check, strict component index, `check.py --range origin/main..HEAD` |

dvt-close {"phases":["phase-1","phase-2","phase-3"],"questions":["Can Codex observe skill use on the supported version, or is it unobservable?","Did any live turn act before declaring a route, or repeat completed work?"],"requirements":{"O1":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py::test_turn_route_ledger","verdicts":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py","setup":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k skill_observer"},"slow":{"command":"bash devtools/ci_local.sh parity","trigger":"After each paired plugin rebuild and before close on beast-3","reason":"Check installed behavior across deliveries outside the first fixture"}}

## 10. Owner decisions and open questions

1. Declaration by command (proposed) or by a fixed line in the reply that the
   Stop hook reads? The command is checkable and keeps reply text out of the
   journal.
2. Journal retention: keep the last 1,000 turns per worktree (proposed) or
   a time limit?
3. Phase 3 spend: seven scenarios × two harnesses × three repetitions,
   42 live turns (proposed), or one repetition?

Can Codex observe skill use on the supported version, or is it unobservable?

Did any live turn act before declaring a route, or repeat completed work?
