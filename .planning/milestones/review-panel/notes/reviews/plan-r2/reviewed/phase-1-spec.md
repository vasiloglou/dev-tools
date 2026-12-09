# Phase 1 spec — Frozen input and read-only provider dispatch

## 1. Status

Revised after round 1 (r1). Awaiting review of this revision, the plan gate, and the approved review-providers pin.

## 2. Provenance

Drafted 2026-12-07 from [review-panel plan §§0–6 and 8–10](review-panel-plan.md), the review-providers Phase 1 verification and reviewer settings in the `codex/review-providers` worktree, and source observations of `review_tool.py` and GND at the revisions listed in the plan. The worktree has local changes. [Round 1](reviews/plan-r1/BRIEF.md) reviewed the original digests. The controls below are proposed acceptance targets and require a pinned capability record before the Phase 1 owner gate. The draft establishes no production route qualification. (r1)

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

The focused review-helper gate exits 0 when all seven fixtures decode to the same approved packet and the real CLI boundary probes deny unauthorized reads, writes and execution. A preflight refusal starts zero transports. Responses earn `completed` only under the outcome table below. Phase 1 requires the upstream pin, all offline gates, and an exact capability record for seven routes. Separately authorized live proof may carry to Phase 3 under plan D5. Until proven live, the route stays unavailable to project reviews. (r1)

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
def preflight_panel_round(
    packet: FrozenPacket,
    *,
    settings: dict,
    authorization: PanelAuthorization,
) -> PreflightResult: ...
def review_frozen_packet(
    packet: FrozenPacket,
    *,
    admission: SeatAdmission,
    timeout_seconds: float,
) -> PanelSeatOutcome: ...
```

`FrozenPacket` carries immutable `payload: bytes`, `sha256: str` and the pinned subject inventory. Include the neutral question, exact revision or file identities, and the chosen profile instructions before hashing. `PanelAuthorization` binds `round_id`, `packet_sha256`, `profile` and seven tuples of `(seat, transport, endpoint, model, native_effort)`. The caller obtains and records consent. Atomically consume the round's grant before first send and each `SeatAdmission` before its single invocation. Replays, missing tuples or changed routes require a fresh grant and round. A preflight refusal yields an outcome per seat and no admissions. (r1)

Proposed serialized seat result, using the approved Codex route only as an example:

```json
{
  "round_id": "phase-1-r1",
  "reviewer": "codex",
  "profile": "full",
  "packet_sha256": "<64 lowercase hex characters>",
  "transport": "codex-cli",
  "endpoint_id": "openai-first-party",
  "model": "gpt-6.2-astra",
  "effort": "high",
  "identity_evidence": "evidence/codex-identity.json",
  "effort_evidence": "evidence/codex-effort.json",
  "isolation_evidence": "evidence/codex-isolation.json",
  "raw_answer": "answers/codex.txt",
  "status": "completed",
  "reason": null
}
```

The runner stores evidence and raw answers outside reviewer control and uses `null` for unavailable values. All evidence paths are local and contain no credentials. The transport's normalized answer must be one final assistant message with either nonblank UTF-8 text and exactly one final verdict line of `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`, or, for dedup, one complete fenced JSON object satisfying the existing audit field/inventory schema without extra text. Dedup caller validation also applies the existing checker rules for candidate, locations, disposition and driver. Both forms require normal completion, no tool requests and no truncation. Use actual finish metadata or a qualified CLI normal-completion event with the complete frame. An ambiguous finish is invalid. These are internal outcomes. The legacy `brief`, `run`, `status` and `post` exits stay intact. Phase 2 owns public panel CLI exits. (r1)

Apply the first matching condition in this order. All post-launch rows consume the seat attempt.

| Condition | Status | Reason |
|---|---|---|
| Missing, changed or replayed grant | `refused` | `authorization_invalid` |
| Ref, file or approved inventory changed | `refused` | `stale_subject` |
| Unsafe path, binary/invalid UTF-8, unapproved material, or sanitizer flags an undisclosed secret | `refused` | `unsafe_input` |
| Shared packet exceeds any bound | `refused` | `packet_too_large` |
| Unqualified route, inherited config, missing auth or unknown/out-of-range effective effort before send | `refused` | `route_unqualified` |
| Another required seat failed initial preflight | `refused` | `round_preflight_failed` |
| Cancellation or runner interruption | `interrupted` | `interrupted` |
| Deadline expires | `timeout` | `deadline_exceeded` |
| Transport error, nonzero exit or provider rejection | `provider_error` | `transport_failed` |
| Serving identity missing or differs from the pin | `invalid_response` | `identity_unverified` |
| Effective effort evidence missing, contradictory or above ceiling | `invalid_response` | `effort_unverified` |
| Tool request or proof that controls were bypassed | `invalid_response` | `boundary_violation` |
| Truncated, ambiguous, malformed or otherwise out-of-contract answer | `invalid_response` | `answer_invalid` |
| Identity, effort, boundary and answer are valid | `completed` | `null` |

Recorder recovery stamps started seats without a terminal record as interrupted before report generation, and preserves their attempt records. A boundary violation or unexpected effort stops pending launches and disables that capability pin pending investigation. No reviewer is asked to exceed `high`. (r1)

### Proposed route admission

The following are exact target launch parameters, not claims that the installed CLIs meet the panel contract. Use the listed native effort for each profile with no fallback to an implicit default. The project starts with a maximum packet size of **16,384 decoded UTF-8 bytes per seat**, inclusive of the common brief and context. Before approval, demonstrate each pinned route can handle that bound including fixed instructions and answer budget, or amend the common bound downward. Size checks apply to the complete packet before authorization and dispatch. (r1)

| Seat and model | Target launch and read-only controls | Native effort, light / full | Required effective and serving evidence |
|---|---|---|---|
| Codex `gpt-6.2-astra` | `codex exec --ephemeral --json --skip-git-repo-check --strict-config --sandbox read-only -m gpt-6.2-astra -c 'model_reasoning_effort="<tier>"' -` under the common CLI boundary. Start with empty MCP config and no project mounts. Require a version-specific proof that built-in tools are absent or disabled before model submission. | `medium` / `high` | Trusted final-request trace for the effective effort and service-backed response metadata for the actual model. A thread's requested model or argv alone is insufficient. If the pinned client cannot produce that evidence and suppress tools, keep this seat disabled. |
| Claude `claude-fable-5-2` | `claude -p --model claude-fable-5-2 --effort <tier> --safe-mode --restricted --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --disable-slash-commands --no-session-persistence --no-chrome --max-turns 1 --output-format json` under the common CLI boundary. Use an explicit fixed system prompt and set `maxEffortLevel` to `high` in the isolated settings. | `medium` / `high` | Effective request trace, CLI result `modelUsage` proving the sole serving model, and effective tool and managed-config inventory. |
| Kimi `k3.1-pro` | `kimi --agent-file <isolated-agent> --skills-dir <empty-dir> --model kimi-code/k3.1-pro --output-format stream-json` under the common CLI boundary. Agent declares `tools: []` and `subagents: []`. Use only the pinned official OAuth/API configuration. Deliver the payload without rewriting characters in it. Reject a client/profile combination that cannot do that. | `high` / `high` via `thinking.enabled=true`, `thinking.effort="high"` | `profile.bind.thinkingEffort` and empty active tools, plus `turn.ended.replyModel.model` and all model-step identities matching the pin. |
| Gemini `gemini-3.1-pro-preview` | `gemini --model gemini-3.1-pro-preview --approval-mode plan --output-format json --skip-trust` under the common CLI boundary. Generated settings use `tools.core=["__no_review_tools__"]`, disable model routing, and disable discovered context. Deny managed overrides and prove the empty effective tool set. | `HIGH` / `HIGH` via `thinkingConfig.thinkingLevel` for the exact model | Final effective request trace plus the exact sole identity in CLI `stats.models`. A generated settings file alone is insufficient. |
| GLM `glm-5.4` | HTTPS POST `https://api.z.ai/api/coding/paas/v4/chat/completions`, fixed endpoint with redirects disabled. One content message, no tool definitions or execution channel. | `high` / `high` via `reasoning_effort` and `thinking.type="enabled"` | Exact response `model`, validated outbound request controls, and pinned endpoint contract establishing that these controls are honored and capped. If the service ignores or cannot establish the cap, refuse. |
| Qwen `qwen/qwen4-max` | HTTPS POST `https://openrouter.ai/api/v1/chat/completions`, pinned model and approved eligible serving backends, no backend fallback, redirects disabled, no tool definitions or execution channel. | `high` / `high` via `reasoning.effort`, `provider.require_parameters=true` | Exact response `model` and allowed serving backend, outbound controls and evidence that the pinned backend honors the cap. |
| DeepSeek `deepseek/deepseek-v4.1-flash-1017` | Same OpenRouter transport controls as Qwen with the DeepSeek model and its own approved backend. | `high` / `high` via `reasoning.effort`, `provider.require_parameters=true` | Exact response `model` and allowed serving backend, outbound controls and evidence that the pinned backend honors the cap. |

Before the Phase 1 owner gate, attach an immutable capability record per row with the approved upstream commit, CLI artifact or API contract revision, exact endpoints and eligible backend identity, generated argv/config or request control projection, auth method, host boundary implementation, decoded-request observation method, finish and identity evidence fields, and measured packet bound. Do not infer support from the current helper defaults. An unresolved item blocks approval for that seat and blocks the Phase 1 gate unless the owner delegates offline fixture work under plan D5. Amend and independently review any change to the controls before approving it. (r1)

### Envelope and runtime isolation (r1)

- Canonical content is the decoded string corresponding exactly to `payload`. Put every job-specific instruction in the shared packet. Allow only protocol framing, auth headers, transport metadata, pinned model/sampling/effort/limits and a fixed integration prompt with no input-derived content. A provider-owned static harness prompt may remain only if its effective static identity and lack of host-dependent expansion can be established. No repository metadata, personal memory, per-seat task instructions, attachments, tool schemas, alternate sources, or generated checkout context are allowed.
- Run each pinned CLI in a disposable OS-enforced boundary with an empty working directory, clean config home, no host or evidence mounts, read-only runtime/config and private scratch. Allow only the pinned executable/runtime and the approved auth/inference network destinations. Require tooling and delegation to be disabled, with no shell or other command execution available. Inject only the approved identity's minimal credential via a trusted, isolated transport or private credential store. Never mount or symlink the host home, inherit its hooks or managed extensions, or expose credential values to the model. If a route or host cannot support this boundary and the observation points in the table, refuse it. Temp directories and native plan/read-only flags alone are insufficient.
- Execute deterministic probes through the same installed boundary launcher and effective policy, in the same guest identity and filesystem/network layout as the real CLI. The fixture writes a permitted scratch marker and reads a permitted synthetic file as positive controls. It must fail a host-only canary read, a write outside scratch and an attempt to start an unapproved command. Record OS denials and confirm the external canaries are unchanged. Verify the real CLI's effective tool/config/extension inventory at launch and in synthetic live evidence. A model choosing not to act is inconclusive.
- Capture a credential-redacted projection at the last observable request-construction point using a qualified client trace or owned transport integration. Verify the decoded content and fixed envelope against the allowlist and compare their digests for every route in offline and live cases. If the last observable point cannot establish the actual outbound content or effort, a route cannot be live-qualified. Retain only the evidence fields and digests needed for verification.

### Validation order

1. Build from the canonical helper and the caller's allowlist. Resolve paths against pinned Git objects or approved named files, reject symlink escapes, binary input and unapproved additions, and run the existing sanitizer before freezing. Flagged restricted content requires an authorized sanitized packet. The subject inventory binds full base and head OIDs or named file SHA-256 values, plus the neutral brief and packet digest.
2. Validate the grant and preflight all seven routes, including feasibility of identity reporting, effective config, auth, size, wrapper boundary and destination. With any refusal, send nothing and record the implicated reason plus `round_preflight_failed` for remaining seats. After all pass, consume the grant and recheck the frozen inventory, local safety and route binding immediately before each dispatch. A later drift stops pending launches and preserves prior outcomes. There is no transparent retry or replacement.
3. Transmit the immutable packet with the allowed envelope. Check final request projection and enforce the deadline. Keep the reviewer disconnected from other outputs, tools and files.
4. Apply the outcome table. Store raw answer and metadata separately under runner control. Reconcile interruption before the report is made available. Use a new authorization round for amended input or route changes.

## 7. Decisions

| ID | Proposed ruling | Consequence | Status |
|---|---|---|---|
| D1 | Base implementation on the approved seven-route review-providers commit and approve the immutable capability record defined in §6 | Until pinned, the launch recipes are acceptance targets. The plan gate may accept the design and leave the Phase 1 owner gate pending. | Open |
| D2 | Require the real CLI boundary, effective tool/config observation and deterministic denial probes in §6 | A CLI without these controls remains refused. Phase 1 needs all offline boundary evidence. Seven successful live seats in both profiles remain the milestone close criterion. | Open |
| D3 | Approve the synthetic fixture and destinations separately. Permit explicitly recording T6 as outstanding for Phase 3 under plan D5 | Development uses controlled fixtures and real offline boundary probes. Live proof is required before project review payloads or caller activation. | Open |

## 8. Tests

| ID | Gate or case | Expected result |
|---|---|---|
| T1 | `tests/test_review_tool.py`: decode all seven final request projections for a pinned diff, named documents and the structured dedup packet, including dollar signs, Unicode and newlines | Exact packet equality across seats. Unapproved envelope and injected host-context controls refuse. The focused gate exits 0. |
| T2 | Same file: unapproved digest, profile or seat, route change, replay, path escapes, flagged secret, binary/invalid UTF-8, packet above the bound, and one failed seat during all-seat preflight | Assert the specific refusal reason and zero sends. Include exactly 16,384 bytes and 16,385 bytes. The focused gate exits 0. |
| T3 | Same file: ref or named file drift before first send, drift between dispatches, and changed bytes after a published round | `stale_subject` on affected preflight or pending seats. Prior evidence remains attached to the old digest and cannot satisfy the new subject. The focused gate exits 0. |
| T4 | Same file: test the exact 14 profile/seat mappings and native effort fields, unsupported tier, inherited settings override, and absent verified cap | Accept only the matrix. Refused preflight sends zero requests. The focused gate exits 0. |
| T5 | Same file: real wrapper probe against each of the four CLI boundary implementations, with reads and writes inside allowed scope as positive controls, plus outside read, write and command denials. Run provider request fixtures through the three API adapters with no tool channel. | Verify actual denial events and unchanged outside canaries. Mode-only and fake-wrapper controls fail qualification. Skip is permitted for ordinary unit runs only. The separate boundary gate must execute all four real cases and exits 1 on missing evidence. |
| T6 | Opt-in `tests/test_review_tool.py::test_panel_live_synthetic` after offline gates and named authorization. Use a synthetic packet and capture each CLI's effective tool and config inventory, redacted final request projection, finish, model and effective effort. | A configured run exits 0 only with seven valid outcomes and identical decoded input. Missing tools/config evidence or a model that declines a canary challenge proves no isolation. Keep reviewed project input disabled until qualification. |
| T7 | `tests/test_review_tool.py`: exact model, missing and mismatched serving metadata, missing/contradictory effort, tool action requests, malformed text/verdict and audit JSON, truncated and ambiguous finish | Each invalid response maps to its one table reason. Test that the runner acts on neither instructions in the packet nor tool requests in an answer. The focused gate exits 0. |
| T8 | Same file: provider errors, timeout, cancelled attempt and interrupted runner recovery | Distinct `provider_error`, `timeout` and `interrupted` states. Exactly one launch per admitted seat, with no retries. The focused gate exits 0. |
| T9 | Same file: existing single-reviewer and duplication-audit entry points | Existing invocations keep their expected response format, round artifacts and exits. The focused gate exits 0. |
| T10 | `python3 devtools/build_plugins.py --check` and `python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict` after rebuilding and updating the index, using Python ≥ 3.11 | Exit 0. Both plugin paths resolve the canonical helper and contract. |

The proposed focused command is `uv run --no-project --with pytest python -m pytest tests/test_review_tool.py -q`. The planned boundary case is `tests/test_review_tool.py::test_panel_cli_boundary`, with a mandatory fixture parameter per real route and no time or network dependence. The verification record cites the no-skip targeted invocation. The separate opt-in T6 case accepts only the sealed synthetic fixture, takes credentials and the single-round authorization from the runner's approved external configuration, and exits 1 if selected without valid prerequisites. Use that case for synthetic live qualification, not the ordinary focused command. (r1)

## 9. Out of scope for Phase 1

Panel concurrency and profile deadlines, findings synthesis, migrating caller skills, public panel invocation, and automatic use on a real diff. Phase 1 does own the exact profile-to-effort mapping.

## 10. Size

Estimate 250–450 lines for preparation and dispatch, 150–300 for the shared boundary and evidence integration, and 300–550 focused test lines, plus references and generated copies. Revisit at the owner gate once the runtime implementation and record format are pinned, and record measured scope at phase close. (r1)

## 11. Approval instrument

The owner gates on this spec and its cited capability table after the plan gate and upstream revision pin. Plan review and any live validation use the separately authorized recipients and inputs recorded with the corresponding evidence.
