# Phase 4 — Verify the coding assistant behind each panel seat

## 1. Status

awaiting the delegated ruling (auto=true)

## 2. Provenance

[Plan](reliable-delivery-plan.md) §4 phase 4, SHA-256 710c892bf22f550965336520837eb0289d60bc562e706227aed44569cc4e4448,
approved in [001](../001-plan.md). Source ticket [#277](https://github.com/vasiloglou/dev-tools/issues/277).
Deferred plan findings F5 and F7 land here. Delegation: [intake](auto-intake.md). No independent reviewer
has read this spec.

## 3. Obligations

| Source | Requirement | Discharged in |
|---|---|---|
| §4, `harness` | Seven seats, two profiles, two installations: a verified route or a specific refusal each | §6.1, T1 |
| §4 | Separate the model, effort, harness version and billing route | §6.3, T1 |
| §4 | Complete packet delivery and read-only isolation | §6.2, T1, T3 |
| §4 | Refuse truncation, failed authorization, a substituted model and raw chat | §6.2, T1, T3 |
| §4 | Non-panel behavior unchanged. A simulated route qualifies no live seat | §6.4, T4 |
| §0 | `panel_harness_eligible` before `panel_cli_recipe` | §6.2, T2 |
| Plan review F7 | How API seats refuse, and what the quorum reports | §6.1, D1, T1 |
| §4, §10, plan review F5 | Decision report for #288, #209 and #221 with evidence or an explicit gap | §6.5 |
| §5 | Panel skill, routing examples, capability matrix | §6.4 |

dvt-obligation {"id":"harness","producer":"phase-4","consumer":"phase-4"}

## 4. Standing rules

- **A script change comes with a test.** Route selection uses T1–T4.
- **The plugins are rebuilt, and released under a new version.** Skills change. The branch's 0.3.2 is unreleased. Rebuild and check.
- **A wording change says what prompted it.** #277: at 887369b5 GLM, Qwen and DeepSeek received raw chat requests while four seats used coding assistants.
- **Shared skills stay general.** The rule names providers the helper already supports and no account.
- **Both agents read the same file.** One helper, copied to both plugins and both entry paths.
- **Captures on the site are real output.** The matrix quotes the test's own results.
- **The page that describes it is updated too.** The page that documents panels, found with the component index.
- **Both plugins.** T1 runs both installed helpers. Transitional maps stay empty.
- **GND-first, Incremental.** `panel_harness_eligible` is the one new decision.

## 5. Goal

`tests/test_review_tool.py::test_panel_harness_routes` exits 0. All 28 combinations are accounted for: 16 offline
routes through a coding assistant and 12 refusals that name the reason.

## 6. Design

| Capability | Component searches | Decision |
|---|---|---|
| Select a panel route | `review panel seat route` | adapt `review.rounds`: `RoutePin`, `panel_check`, `panel_cli_recipe` |
| Record the actual reviewer | same | reuse `RoutePin` and `PanelResponse` fields |

Adding Claude Code routes to other providers' endpoints was rejected. No such access is authorized or verified.

### 6.1 Default matrix

| Seat | Harness | Result in both profiles and both plugins |
|---|---|---|
| codex, claude, kimi, agy | its own CLI | route described offline |
| glm, qwen, deepseek | direct chat API | refused, `raw_chat_route` |

An owner can still pin a replacement CLI for one of the last three with the existing `cli_driver`. The record then
shows the seat, the harness and the model that actually answered.

A refused seat stops a project panel before any launch. Every seat's outcome is reported and none counts toward
the quorum. `panel_minimum` and the seven-seat roster do not change.

### 6.2 `panel_harness_eligible`

| Group | Required facts | Refusal |
|---|---|---|
| `assistant` | `harness=coding_assistant` | `raw_chat_route` |
| `model` | `model=served` | `model_incompatible` |
| `evidence` | `version=recorded`, `isolation=read_only`, `effort=capped` | `route_evidence_missing` |

`served` means the driver's own provider offers that model family. It runs in `panel_check` for a project panel or a
single-reviewer exception, and at the start of `panel_cli_recipe`. Packet size against accepted capacity, response
model, effort and packet digest keep their existing checks. Synthetic qualification keeps its own admission and
cannot activate a refused route.

### 6.3 Record

`panel_route(pin, profile)` returns `seat`, `model`, `effort`, `harness`, `harness_version` and `billing`, or the refusal.

### 6.4 Compatibility and guidance

`run --reviewer glm|qwen|deepseek` outside a panel keeps its API route. A project whose accepted panel pins use
those APIs gets the refusal until its owner accepts a replacement pin. The guide says so and gives the steps.

### 6.5 Decision report

`notes/study-decisions.md`: for each study its issue, evidence with source digests or an explicit gap, owner,
proposed budget, recommended hold and next authorization condition. It starts no study.

## 7. Decisions

| Id | Question | Readings and cost | Ruling |
|---|---|---|---|
| D1 | Existing API pins (F7) | Keep them labelled: no project breaks, and #277 stays open. Refuse them: the plan's words, and an API-based panel stops until its owner repins | open |
| D2 | Approval instrument | The matrix is the corpus and lives in the test | open |
| D3 | Model families | A short table per driver needs upkeep. Trusting the pin's text admits a model the driver cannot serve | open |

## 8. Tests

| Id | Case | Can fail |
|---|---|---|
| T1 | `test_panel_harness_routes`: 28 combinations, substituted model, truncated packet, failed authorization, tool request, quorum report | every §3 row |
| T2 | `test_panel_harness_controls`: each group at a fixed input, shipped table equals the model, a changed requirement changes admission | a bypassed rule |
| T3 | the existing panel cases, moved to CLI pins where they run a project panel | lost controls |
| T4 | the existing single-reviewer API cases, unchanged | changed non-panel behavior |

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py::test_panel_harness_routes
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
```

The obligation runs command 1. Command 2 covers every consumer of the helper. Installed parity runs separately
as the slow command. MODEL is `notes/phase-4-model/model.orm.yaml`. PROJECT is a disposable directory outside Git on beast-3.

dvt-verification {"driver":"claude","slow":{"command":"bash devtools/ci_local.sh parity","trigger":"after changes to installed behavior and at close on beast-3","reason":"Verify both packaged installations offline"}}

## 9. Out of scope

Live panel calls, new credentials or providers, reviewer substitutions, quorum changes and starting a study.

## 10. Size

dvt-estimate {"source":[70,150],"tests":[120,240],"fixtures":[0,30],"generated":[250,520]}

## 11. Approval instrument

This prose and the matrix in T1 (D2).
