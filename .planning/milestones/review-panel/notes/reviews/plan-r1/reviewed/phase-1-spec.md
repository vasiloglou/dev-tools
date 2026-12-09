# Phase 1 spec — Frozen input and read-only provider dispatch

## 1. Status

Awaiting owner review after the plan gate and confirmation of the approved review-providers commit.

## 2. Provenance

Drafted 2026-12-07 from [review-panel plan §§0–4 and 9–10](review-panel-plan.md), the review-providers Phase 1 verification and reviewer settings in the `codex/review-providers` worktree, and source observations of `review_tool.py` and GND at the revisions listed in the plan. The review-providers worktree has local changes. Record its approved upstream revision before implementation. No independent review has run over these spec bytes.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan O1, P1-A | Approve and send one immutable packet of a pinned diff or named artifact, refusing unauthorized, stale or oversized input | §6 packet and validation order, §8 T1–T3 |
| Plan O1, P1-B | Enforce the at-most-`high` ceiling and read-only behavior for seven configured seats | §6 route table and outcome rules, §8 T4–T6 |
| Plan P1-C | Preserve response evidence and classify failures while keeping the existing single-reviewer entry point compatible | §6 outcomes, §8 T7–T9 |
| Plan O4, §§6 and 8 | Preserve independence, disclosure bounds and gate evidence | §6 validation order, §8 T2 and T7–T9 |
| Plan §3, D3–D4 | Pin upstream and record a defensible capability for every route | §§6–7, §8 T4–T6 |
| Plan O5, project distribution rules | Keep the canonical shared helper and generated copies aligned | §4, §8 T9–T10 |

## 4. Standing design rules

- **One packet per round.** T1–T3 check the full bytes, pre-dispatch refusal and revision evidence.
- **Read-only review at high or below.** T4–T6 exercise effective configuration, tool denial and CLI isolation.
- **Independent evidence.** T1 and T7 verify the initial payload contains no other reviewers' output and assert attributable results per seat.
- **Explicit disclosure scope.** T2 binds the approved digest, routes and profile using the grant the calling workflow has established. T3 and T7 exercise drift and identity changes.
- **A script change comes with a test.** T1–T9 exercise the canonical helper in `tests/test_review_tool.py`.
- **The plugins are rebuilt, and released under a new version.** Rebuild the shared helper copies. If the helper reference or a skill changes, bump the version and verify the build via T10.
- **A wording change says what prompted it.** The helper reference will describe frozen-packet admission because the observed single-reviewer path binds its own input for each invocation, and plan-mode alone does not establish that the CLI can access only that input.
- **Shared skills stay general.** Provider mappings use settings. The local roster, phase gates and specific model choices live in project planning and settings.
- **Both agents read the same file.** Exercise the canonical script from both built plugin paths. Host mechanisms and their failure conditions belong to the adapters.
- **Captures on the site are real output.** Phase 1 changes no site capture unless a visible existing command changes output. Any replacement will come from a recorded run.
- **The page that describes it is updated too.** Describe the Phase 1 transport contract in the helper reference. Public panel invocation and examples land with the calling workflow in Phase 3.

## 5. Goal

The focused review-helper gate exits 0 when all seven approved route fixtures admit the same approved packet and enforce read-only access and bounded effort. A blocked route invokes no transport. A response that fails identity or schema checks is excluded and retained as an attributable outcome. Each route needs evidence of the upper effort bound and read-only mechanism before the phase can close.

## 6. Design

| Capability | Searches and findings | Decision |
|---|---|---|
| Pin diff or artifact and bind packet bytes | Component searches `review packet` and `independent reviewer` matched `review.rounds`. Source names include `review_packet`, `bound_packet`, `cmd_brief` and `watch`. | **Reuse** the existing brief and packet builder. Freeze the result once and keep the existing pin checks. |
| Evaluate effective settings and deliver read-only input | Searches `read-only provider` and `independent reviewer` matched `review.rounds`. Source inspection found API, packet CLI and ordinary CLI paths with different guarantees. | **Adapt** existing adapters. Codex and Claude need packet-only admission separate from their ordinary checkout-based commands. Reuse applicable validation for the other five. |
| Attribute outcomes | Searches `independent reviewer` and `findings synthesis` surfaced `review.rounds` and `coders.capture`. Existing round paths and optional usage capture give attribution. | **Reuse** round evidence and established capture. Panel comparison belongs to Phase 2. |

Record the required component search and decision receipts before creating the implementation. `skills/milestone/process-phase/scripts/review_tool.py` is the canonical implementation path. Its `references/review-tool.md` is the canonical contract. Keep generated plugin files synchronized through the builder.

### Proposed helper surface

```python
def freeze_panel_packet(root: Path, round_dir: Path, brief: dict) -> FrozenPacket: ...
def review_frozen_packet(
    packet: FrozenPacket,
    *,
    reviewer: str,
    settings: dict,
    profile: str,
    authorization: PanelAuthorization,
    timeout_seconds: float,
) -> PanelSeatOutcome: ...
```

`FrozenPacket` carries immutable `payload: bytes` and `sha256: str`. The brief includes the neutral question, review scope and revision or file identities. Keep the same payload structure across recipients, with the shared profile instructions included before approval. `PanelAuthorization` carries the caller-established `packet_sha256`, `profile` and permitted `reviewers`. It is the local admission input, and the calling workflow owns obtaining approval and recording evidence of it. Reviewers and review content cannot supply this input.

Proposed serialized seat result, using the approved Codex route only as an example:

```json
{
  "reviewer": "codex",
  "packet_sha256": "<64 lowercase hex characters>",
  "model": "gpt-6.2-astra",
  "effort": "high",
  "status": "completed",
  "reason": null
}
```

`status` is `completed`, `refused`, `timeout`, `provider_error` or `invalid_response`. The run stores raw answers separately from the outcome manifest, outside reviewer control. Record identity evidence and the effective effort bound used at dispatch, and use JSON `null` in the model or effort fields if unknown. Unknown identity cannot be `completed`. Refusal and failure reasons must omit credentials. These are internal outcomes. Phase 1 leaves the existing `brief`, `run`, `status` and `post` exit contracts intact and adds no public CLI. Phase 2 owns panel CLI exit codes.

### Proposed route admission

| Route | Read-only admission target | Effort and identity evidence |
|---|---|---|
| Codex CLI | Run in a packet-only, tool-free session or an independently enforced sandbox. Ordinary `--sandbox read-only` in the host checkout is insufficient for packet-only access. | Explicit pinned model and verified reasoning-effort control. Validate actual route/model evidence available from the CLI. |
| Claude Code | Use a verified tool-free, isolated session. Reject inherited plugins, MCP, hooks, permission overrides and repo context that would restore reviewer capabilities. Plan mode alone is insufficient. | Explicit pinned model and supported high-or-lower control with no overriding settings. Validate CLI model evidence. |
| Kimi Code | Reuse its restricted packet agent with no tools, and prove config, hooks and environment cannot reintroduce source access or writes. | Use the reviewed upstream effort mapping and actual model metadata. |
| Gemini CLI | Reuse the isolated packet route if it meets the tool, host access and config tests. | Use the verified route ceiling and model evidence from the CLI. |
| Z.ai GLM, OpenRouter Qwen Max, OpenRouter DeepSeek | Use the pinned packet-only API endpoints. Send no tool definitions or extra context. Accept a review answer only if it requests no tool action. | Reuse the verified per-route mapping and compare response model identity to the pinned model or a previously confirmed exact alias. |

The approved upstream commit must identify the effective settings and evidence for each row. A route with no enforceable effort or read-only mechanism stays refused. Scratch writes required to start a CLI are confined to an isolated temporary runtime directory and managed by the runner. No reviewer receives a write capability or access to the evidence directory, host checkout, shell, or credential values. The trusted transport may use its own approved provider credential for the request.

### Validation order

1. Build the packet with the canonical helper using the named revision or artifact bytes, a neutral brief and the explicit input allowlist. Validate identity and disclosure scope. Reject paths that escape scope, disallowed content and an input too large for any of the seven approved bounds. Use one packet for the whole roster.
2. Freeze the UTF-8 bytes and compare their digest and profile, and the requested reviewer, with the caller's authorization. Revalidate the brief fingerprint before dispatch. Resolve and preflight each route's latest effective effort, pinned model and read-only controls before its invocation. If a route's preflight fails, record its refusal. Never rebuild or adjust the packet to accommodate a seat.
3. Pass the immutable packet as data to the selected adapter. Authentication and transport metadata stay outside the packet. Enforce the deadline and keep the process isolated. Spawn no code from the reviewed artifact.
4. Validate returned identity and answer shape, reject attempted tool requests, and persist one terminal outcome. Timeouts and interruptions do not start a second attempt automatically. Keep evidence attached to the original packet and use a new round for changed bytes.

## 7. Decisions

| ID | Proposed ruling | Consequence | Status |
|---|---|---|---|
| D1 | Base implementation on the approved seven-route review-providers commit | Until pinned, dispatch capabilities are hypotheses and this phase is awaiting its prerequisite. | Open |
| D2 | Admit each CLI through a verified tool-free route or independently enforced isolation, with synthetic denial evidence | A CLI with no qualifying route remains refused. Seven successful seats remain a close criterion. | Open |
| D3 | Approve the synthetic fixture and destinations when the preflights are ready | Fixtures suffice for offline development. Live route evidence is recorded only after the named authorization. | Open |

## 8. Tests

| ID | Gate or case | Expected result |
|---|---|---|
| T1 | `tests/test_review_tool.py`: capture all seven inputs for a pinned diff, named documents and the structured dedup packet | All invocations in each round receive the same approved bytes and digest. The focused gate exits 0. |
| T2 | Same file: unapproved digest, profile or seat, unsafe path, extra context, invalid encoding and packet above the smallest supported bound | Local refusal and zero transmissions for unauthorized input. Oversize refuses the whole packet. The focused gate exits 0. |
| T3 | Same file: ref or document drift between preparation and launch, and changed bytes after a published round | Refusal before affected dispatch for known drift. Prior evidence keeps its original digest and remains intact. The focused gate exits 0. |
| T4 | Same file: seven good effective settings, plus unsupported tier, overrides that produce higher effort, and unknown ceiling | Accept admitted tiers only. Refused routes transmit zero requests. The focused gate exits 0. |
| T5 | Same file: attempt tool use for each route and read or write canaries for each executable route, plus ordinary Claude plan mode and ordinary Codex checkout mode as denial controls | No reviewer reads the host-only canary, performs the write, launches a tool or inspects other provider output. Unsupported isolation refuses before transport. The focused gate exits 0. |
| T6 | Separately authorized live synthetic fixture after offline gates | Record one result per route with model, effective effort, same packet digest and established isolation control. Any missing route leaves the criterion open. |
| T7 | `tests/test_review_tool.py`: matching and mismatched provider identities, confirmed alias, missing identity, tool request, invalid response and ignored instructions embedded in input | Only valid matching results reach `completed`. Others produce attributable `invalid_response` or `refused` outcomes without secrets. The focused gate exits 0. |
| T8 | Same file: provider errors, timeout and interrupted attempt | Record failure and preserve available evidence. One launch per admitted route, with no fallback. The focused gate exits 0. |
| T9 | Same file: existing single-reviewer and duplication-audit entry points | Existing invocations keep their expected response format, round artifacts and exits. The focused gate exits 0. |
| T10 | `python3 devtools/build_plugins.py --check` and the project's component-index gate after rebuilding | Exit 0. Both plugin paths resolve the canonical helper and contract. |

## 9. Out of scope for Phase 1

Panel concurrency, light and full scheduling policy, findings synthesis, migrating caller skills, public panel invocation, and automatic use on a real diff.

## 10. Size

Estimate 150–250 source lines in the canonical helper and 180–300 focused test lines, plus the helper reference and generated copies. Revisit the estimate at the owner gate if CLI portability requires a new isolation component. Record measured scope at phase close.

## 11. Approval instrument

The owner gates on this spec and its cited capability table after the plan gate and upstream revision pin. Plan review and any live validation use the separately authorized recipients and inputs recorded with the corresponding evidence.
