# Phase 1 — Diagnose Claude capture in linked worktrees

## 1. Status

awaiting the delegated ruling (auto=true)

## 2. Provenance

[Plan](reliable-delivery-plan.md) §4 phase 1, SHA-256 710c892bf22f550965336520837eb0289d60bc562e706227aed44569cc4e4448,
approved in [001](../001-plan.md). Source ticket [#292](https://github.com/vasiloglou/dev-tools/issues/292) F1–F3.
The phase starts at 0485b35828535f394d63b6933bf2ab5470536677 ([anchor](reach-start.json)), plugins 0.3.0.
There is no earlier phase record. No independent reviewer has read this spec.
Section 0 of the plan names the driver of the draft as Codex. Claude Code drives this phase.

## 3. Obligations

| Source | Requirement | Discharged in |
|---|---|---|
| §4, `delivery` | Shared handler launched from main with only B armed tells B, another checkout and no observation apart | §6.1–6.3, T1 |
| §4, `delivery` | Reject stale and repeated probes. A timeout means no observation. No probe satisfies entry or completion | §6.2, T2, T3 |
| §4, `privacy` | Private state separate from the journal. No paths, identifiers, challenge or transcript content in the diagnosis | §6.1, §6.3, T1, T4 |
| §4 | Trace-root controls with A's root and an authorized root covering both. Never widen automatically | §6.3, T5 |
| §4 | An ordinary submit and stop pair counts B alone | T6 |
| §4 | Suggest comparing the session on mismatch. Foreign and absent sessions look identical | §6.4, T7 |
| §9 row 1 | Three outcomes, identical journal bytes, no eligible run, in both plugins | T1 |
| §9 | Bind the challenge through an existing submit field and document it from sanitized evidence before claiming compatibility | §6.2, §9 |
| §5 | Coders skill, setup guidance and usage guide | §6.5, T9 |
| §0 | `capture_probe_matches` controls the hook's outcome | §6.2, T8 |
| §6 | A diagnostic could create a run | §6.2, T1–T3 |
| §7 | No change to registrations, live settings or normal eligibility | §9, T6 |
| §10 close question 1 | What a failed submit proves without a live client | Phase record |
| 001 open questions | None | — |

dvt-obligation {"id":"delivery","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"privacy","producer":"phase-1","consumer":"phase-1"}

## 4. Standing rules

- **A script change comes with a test.** `usage_capture.py`: `probe`, `probe_result` and the changed `hook` and `check_phase` use T1–T8. `plugin_parity.py`: its capture case uses T9.
- **The plugins are rebuilt, and released under a new version.** The coders skill changes. Bump once, rebuild both, run `build_plugins.py --check`.
- **A wording change says what prompted it.** #292: a submit delivered with main's directory and a submit that never fired leave the same journal, so the current text can only say they look identical.
- **Shared skills stay general.** The rule names no client account, project or machine. It holds wherever one handler serves several worktrees.
- **Both agents read the same file.** `--harness` still selects the client. T1 uses Claude Code. T3 repeats the match for Codex.
- **Captures on the site are real output.** Quote the three result lines from the T1 run. No other capture changes.
- **The page that describes it is updated too.** `docs/coders.html`.
- **Both plugins.** One shared source, both installations in T1, a paired success and refusal in T9. Both transitional maps stay empty.
- **GND-first, Incremental.** The route check exited 0 with `gnd-existing-applications`. Phase 1 owns `capture_probe_matches` only.

## 5. Goal

`tests/test_usage_capture.py::test_claude_delivery_diagnostic` exits 0 for both installed plugins.
A probe delivered to B exits 0 with `match`. Delivery elsewhere and no delivery each exit 1 with their
own message. The journal's bytes and its runs do not change in any of them.

## 6. Design

| Capability | Component searches | Decision |
|---|---|---|
| Record a submit's checkout | `diagnose hook delivery to a worktree`, `one-time challenge private state` | adapt `coders.capture`: `hook`, `trace_path`, `history.git_owner`, `history.digest` |
| Private file and lock | same | adapt `private_path` and `atomic_json`. `transaction` always reads and rewrites a journal, so its lock body moves to a shared context manager |
| Evaluate generated requirements | same, `git grep admits` | new two-line lookup. `usage_controller.admits` belongs to a module that depends on this one |

The simplest alternative is to journal a row for every unarmed event. It is rejected because it changes
the journal, retains foreign activity and still cannot show that nothing arrived.

### 6.1 Issue a probe

`usage_capture.py probe [--journal FILE] [--repo DIR]` requires an armed worktree. It writes
`<journal name>.probe` beside the journal, mode 0600, and prints one line to send as the whole next prompt:

    dvt-capture-probe:<32 lowercase hex>

`probe(location, repo) -> str` replaces any earlier probe. State, with digests in place of the nonce,
paths and identities:

```json
{"version":1,"challenge":"<sha256>","worktree":"<sha256>","issued":"<UTC ISO time>","outcome":null,"trace":null,"turn":null}
```

`outcome` is null, `match` or `different`. `trace` is null, `authorized` or `excluded`.

### 6.2 Observe it

In `hook`, before the armed-worktree check, a `UserPromptSubmit` whose stripped `prompt` is exactly the
challenge form is a probe. It never starts or supersedes a run, whether or not a probe is pending.
`prompt` is an existing field of the submit envelope in the committed fixture.

`capture_probe_matches` decides from four facts:

| Group | Required facts | Effect |
|---|---|---|
| `admit` | `freshness=current`, `correlation=equal`, `use=unused` | Otherwise record nothing |
| `match` | `checkout=equal` | `match`, otherwise `different` |

Fresh means issued no more than 600 seconds ago and not in the future. Consumption happens under the
probe lock and is final. For Claude Code `trace` comes from the existing `trace_path`. Codex leaves it null.
The digest of the event's session and turn is kept so that the same turn's end event is ignored. Without
that, the stop would add an orphan to the journal. An event without a turn ID cannot be tied to its stop,
so its orphan row can still appear. With no probe file, an unarmed event still creates no private state.

The model is `notes/phase-1-model/model.orm.yaml`. PROJECT is a disposable directory outside Git generated
from it on beast-3. The shipped table is generated from the model's preconditions.

### 6.3 Read the result

`usage_capture.py probe --result [--journal FILE] [--repo DIR]` writes nothing.

| State | stdout | Exit |
|---|---|---|
| `match`, trace authorized or null | `match: the submit event named this checkout.` | 0 |
| `match`, trace excluded | the same, then `Its transcript is outside --trace-root. Authorize the narrowest directory that holds this driver's transcripts.` | 1 |
| `different` | `different checkout: the submit event named another directory. Open the driver in this worktree.` | 1 |
| null | `no observation: no matching submit arrived. Check that UserPromptSubmit is loaded and uses this journal.` | 1 |

A missing probe, a probe for another worktree or malformed state exits 1 on stderr with one shared refusal.

### 6.4 Entry advice

The Claude Code no-match message in `check_phase` gains one sentence:
`Compare --session or CLAUDE_CODE_SESSION_ID with the hook's session_id.` It appears for absent and foreign
sessions alike. No other refusal changes.

### 6.5 Guidance

`skills/coders/SKILL.md` (capture setup and "A capture path stopped working") and `docs/coders.html`
describe the probe, the three results, their limits and the trace-root advice. Regenerate the component
index and its verification.

## 7. Decisions

| Id | Question | Readings and cost | Ruling |
|---|---|---|---|
| D1 | Approval instrument | Corpus-first is the default for an exit-code contract. The plan already pins the event fixture and its three expected outcomes. A second corpus would repeat it | open |
| D2 | Exit code for the two failures | One code keeps the command a yes or no check. Separate codes would add a contract nobody consumes. The text tells them apart | open |
| D3 | Challenge text with no pending probe | Recording a run would let a probe satisfy entry. Ignoring it leaves that prompt unmeasured | open |
| D4 | Optional spec review | One owner-approved review per phase, kept for the diff | open |
| D5 | Coder trials | The driver, claude/claude-opus-5-6, is not an eligible primary, so project rule 2 skips comparisons | open |

## 8. Tests

All in `tests/test_usage_capture.py` unless named. Every selected command exits 0 after implementation.

| Id | Case | Can fail |
|---|---|---|
| T1 | `test_claude_delivery_diagnostic[dvtp,dvtm]`: the pinned fixture's three probes, launched from main | each §6.3 outcome, journal bytes, runs, output privacy |
| T2 | `test_probe_refuses`: stale, future, repeated, wrong challenge, embedded in other text | each `admit` fact |
| T3 | `test_probe_never_enters`: armed B, no pending probe, both clients, then its stop | D3, orphan suppression |
| T4 | `test_probe_state_private`: mode, digests only, missing, foreign and malformed state | §6.1 and the shared refusal |
| T5 | `test_probe_trace_root`: A's root, then the authorized parent, A and B armed | both trace results |
| T6 | `test_probe_then_ordinary_pair`: 40 tokens in B, one observation, none in main | normal eligibility |
| T7 | the existing no-match cases with the new sentence, foreign against absent | §6.4 |
| T8 | `test_probe_decision_controls`: shipped table equals the model, and a changed requirement changes the hook's outcome at fixed input | a bypassed rule |
| T9 | `tests/fixtures/plugin-parity/cells.json` and the capture case: one match, one different | a one-sided loss |

T1 runs first and must fail before the change. Selected commands:

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_claude_delivery_diagnostic
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
```

| Obligation | Disposition | Input boundary | Justification | Invalidation |
|---|---|---|---|---|
| `delivery`, `privacy` | run, command 1 | capture script, fixture, both plugins | The plan's gate | any of them changes |
| Capture consumers | run, command 2 | capture and accounting scripts | Every other user of `hook` and `check_phase` | either changes |
| Delivery | run, commands 3 and 4 | skills, generated plugins, index | Generated copies match | a source changes |
| Installed parity | run separately, the slow command | both plugins, parity cases | The plan triggers it after installed behavior changes | a rebuild |
| Full suite | cadence, owner request only | repository | Project rule | — |

dvt-verification {"driver":"claude","slow":{"command":"bash devtools/ci_local.sh parity","trigger":"after changes to installed behavior and at close on beast-3","reason":"Verify both packaged installations offline"}}

## 9. Out of scope

Live client qualification, installed hook registrations, live settings, `delegate` and `launch`, automatic
trace-root changes, and any claim that a client delivers `prompt` beyond the synthetic envelope.

## 10. Size

dvt-estimate {"source":[90,170],"tests":[130,230],"fixtures":[80,220],"generated":[180,420]}

## 11. Approval instrument

This prose together with the plan's pinned event fixture (D1). First focused run within 60 minutes of
measured entry. On a miss, stop and report the smallest repair.
