# Phase 1 spec — Frozen input and read-only provider dispatch

## 1. Status

Revised after round 4 (r4). Awaiting review of this revision, the plan gate, and the approved review-providers pin.

## 2. Provenance

Drafted 2026-12-07 from [review-panel plan §§0–6 and 8–10](review-panel-plan.md), the review-providers Phase 1 verification and reviewer settings in the `codex/review-providers` worktree, and source observations of `review_tool.py` and GND at the revisions listed in the plan. The worktree has local changes. [Round 4](reviews/plan-r4/BRIEF.md) reviewed the preceding plan and spec digests. The controls below are proposed acceptance targets. The Phase 1 owner gate approves a declared design against an approved upstream pin. Qualification evidence is due at the later gates in §6. (r4)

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

Phase 1 close requires the approved upstream pin, a focused gate covering all seven packet and adapter fixtures, and a separate required gate covering the four real CLI boundaries. Both commands must exit 0. A panel preflight refusal starts zero transports. Responses earn `completed` only under the outcome table below. Declared controls are due at spec approval, offline proof at Phase 1 close, and synthetic live qualification before Phase 3 activation. Until proven live, a route stays unavailable to project reviews. (r2)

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
def preflight_synthetic_qualification(
    fixture_id: str,
    *,
    settings: dict,
    authorization: QualificationAuthorization,
) -> PreflightResult: ...
def review_frozen_packet(
    packet: FrozenPacket,
    *,
    admission: SeatAdmission,
    timeout_seconds: float,
) -> PanelSeatOutcome: ...
```

`FrozenPacket` carries immutable `payload: bytes`, `sha256: str` and the pinned subject inventory. Before hashing, include the neutral question, revision or file identities, profile instructions and the caller's answer contract. `PanelAuthorization` binds `round_id`, `purpose`, `packet_sha256`, `profile` and seven tuples of `(seat, pin_digest, seat_generation, transport, endpoint, serving_backend, model, native_effort)`. Use `null` for a backend on a direct route without a configurable backend. OpenRouter requires a specific pinned backend per seat and disables fallback. The caller obtains and records consent. The grant is single-use and claimed atomically on its first authorized preflight invocation, including a later refusal. Consume each `SeatAdmission` once immediately before its transport launch. A seat is started once its admission and launch intent are durably recorded in that operation. The first such record starts the round for recheck handling. Replays, missing tuples, changed routes or a superseded generation require a fresh grant and round. An initial refusal yields an outcome per seat and no launches. The Phase 3 single-reviewer exception from plan §5 gets its own one-tuple grant and requires the exact live-qualified pin with no active seat hold. (r4)

### Reviewer seat, route pin and safety hold (r4)

A **seat** is a stable roster ID, one of `codex`, `claude`, `kimi`, `glm`, `qwen`, `gemini` or `deepseek`. A seat is independent of profile, machine, driving host, routing preferences or configuration. A **route pin** is the digest of the canonical, versioned route recipe for that seat. The recipe binds exact transport, endpoint, serving backend, model, credential mode, adapter and client versions, launcher and boundary-policy digests, and both profiles' effective settings and native effort controls. Credential values stay out of the recipe and evidence. Changing any bound control produces a successor pin for the same seat. Profile qualification belongs to the exact pair `(pin_digest, profile)` and can be `declared`, `offline_verified` or `live_qualified`. Only the owner may accept live evidence and record `live_qualified`. Acceptance of capability evidence has no readmission effect.

An authoritative runner-owned safety record is keyed by the owner-established project ID and stable seat ID. It stores a monotonically increasing seat generation, the selected production pin, and any active hold with incident ID, originating pin/profile and evidence reference. One project coordinator owns the transaction for all callers on both driving hosts. The Phase 1 owner gate pins that coordinator and storage location. All panel, exception, qualification and verification entry points consult it. A missing, unreadable or stale record refuses dispatch. An existing project cannot initialize an empty replacement when state is unavailable. A profile change, config edit, rollback, new worktree, different host, credential change or successor pin cannot clear a hold. Any isolation, destination or effort-control incident affecting a seat places or refreshes its hold, advances its generation, and fences off both profiles and every pin for that seat. Store the hold and affected round in the incident transaction. Recheck the seat generation and hold with the authoritative state when acquiring a launch intent, and before finalizing or consuming gate evidence. A held seat cannot start new production or verification work. Active affected attempts are cancelled where possible and their results are ineligible. The runner never resumes a held round.

The owner may separately authorize a synthetic remediation probe for an exact pin, profile and active incident/generation with current offline evidence. This lets the owner evaluate a successor pin while the hold stays in force. To readmit the seat, the owner records an explicit ruling naming the seat, current incident ID and generation, selected pin digest and accepted offline and live remediation evidence for **both** profiles under that pin and generation. Applying it atomically verifies the current hold, approves the selected pin for both profiles, clears only that hold and advances the generation again. An older ruling, new incident, changed pin, one-profile result, or missing evidence refuses readmission. Other pins remain unselected. Past rounds and previously issued grants retain their old generations, and a project dispatch after readmission needs a fresh grant at the new generation. A configuration edit or automated promotion cannot produce this ruling.

### Admission purposes (r4)

| Purpose | Admission | Permitted use of results |
|---|---|---|
| `project_panel` | Seven selected, live-qualified pins with no seat holds, actual project workflow activated, and the caller-authorized pinned packet within all established limits. | Project panel synthesis, quorum and eligible caller gate evidence. |
| `single_reviewer_exception` | One selected, live-qualified gate-bearing pin with no seat hold, plan §5 eligibility and separate authorization, with the full pinned packet within its established capacity. | That caller's single-reviewer evidence. No panel or activation credit. |
| `qualification` | Dedicated entry point takes only a sealed synthetic fixture ID with a `QualificationAuthorization` as specified below. | Capability or requalification evidence only. No project review, quorum, gate or seven-seat verification credit. |
| `panel_verification` | Seven selected, live-qualified pins with no seat holds, production-equivalent panel preflight including established capacity and a grant bound to a sealed synthetic fixture. Available before project activation. | Phase 3 activation and milestone close evidence only. No project review or quorum credit. |

`QualificationAuthorization` is single-use and binds purpose, round ID, the sealed fixture digest and byte count, one profile, an owner-approved probe byte ceiling, exact recipient tuples and each recipient's approved offline evidence and policy digests. For a held seat it also binds the current incident ID and generation and requires recorded remediation and renewed offline evidence for the exact candidate pin. Allow one seat or the full seven. A checked generator supplies fixture bytes, fixed brief and answer contract without checkout, document or project inputs. The runner selects bytes by registered ID, verifies registry and grant digests, and refuses file paths, inline content and unknown IDs. The synthetic purpose may probe an `offline_verified` or `live_qualified` pin. It does not require measured capacity, production selection or the absence of a hold when the grant names the current hold. It still enforces the approved probe size, known hard provider/transport limits, request destination and backend, pinned model and effort, read-only boundary, and same final input and evidence controls. If any required control cannot be established, the probe cannot launch. A successful probe records capability evidence and leaves seat admission unchanged.

Purpose is immutable from grant through reporting. Project entry points reject qualification grants, qualification entry points reject project and exception grants, and review consumers reject capability-only and verification records. Synthetic success alone supplies no project content authorization.

The trusted caller chooses one tagged answer contract from its existing requirements. Bind the same contract for all seats and include it in the neutral brief. Provider output and reviewed text cannot change it.

| Form | Validation |
|---|---|
| `{"form":"text"}` | One complete final assistant message with nonblank UTF-8 prose. A verdict is optional. |
| `{"form":"text_final_verdict","allowed_verdicts":["READY","REVISE"]}` | One complete final assistant message with nonblank UTF-8 prose. The last nonblank line must equal `VERDICT: ` plus one declared token, case-sensitive. Earlier quotations or discussion do not count. The example tokens are for a plan brief with that vocabulary. The caller must supply its own nonempty set of distinct single-line tokens. |
| `{"form":"dedup_json","schema":"existing_dedup_v1"}` | The existing audit parser and field/inventory checks over the one complete final message with the fenced JSON object. The caller still validates candidate, locations, disposition and driver before the checker accepts it. |

No form accepts truncation, an ambiguous finish or tool requests. The trusted runner records normal completion from the service or qualified CLI event. Phase 3 tests the plan §5 mapping through the effective caller entry points. (r2)

Proposed serialized seat result, using the approved Codex route only as an example:

```json
{
  "round_id": "phase-1-r1",
  "purpose": "project_panel",
  "reviewer": "codex",
  "pin_digest": "<64 lowercase hex characters>",
  "seat_generation": 4,
  "profile": "full",
  "packet_sha256": "<64 lowercase hex characters>",
  "transport": "codex-cli",
  "endpoint_id": "openai-first-party",
  "serving_backend": null,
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

The runner stores evidence and raw answers outside reviewer control and uses `null` for unavailable values. All evidence paths are local and contain no credentials. These are internal outcomes. The legacy `brief`, `run`, `status` and `post` exits stay intact. Phase 2 owns public panel CLI exits. (r2)

Use the validation stages below, with first-match precedence within each stage. A global refusal applies to all seven roster entries in the local attempt record. A failing initial seat receives its preflight reason and otherwise eligible seats receive `round_preflight_failed`. After admission, an unstarted seat gets the applicable pre-launch terminal outcome. All started seats consume their single attempt. (r2)

| Stage and condition | Status | Reason |
|---|---|---|
| Prepare. Unsafe path, binary/invalid UTF-8, unapproved material or sanitizer flags an undisclosed secret | `refused` | `unsafe_input` |
| Prepare. Trust boundary rejects the caller's answer contract | `refused` | `answer_contract_invalid` |
| Prepare or immediate pre-launch recheck. Ref, file or approved inventory changed | `refused` | `stale_subject` |
| Authorize. Missing, changed or replayed grant | `refused` | `authorization_invalid` |
| Preflight or immediate pre-launch recheck. Authoritative seat state unavailable, stale, or unverifiable | `refused` | `safety_state_unavailable` |
| Preflight or immediate pre-launch recheck. Active hold bars the purpose or the seat generation no longer matches the admission | `refused` | `seat_held_or_superseded` |
| Preflight or immediate pre-launch recheck. Inherited config, isolation pin mismatch or a changed destination or route tuple | `refused` | `control_mismatch` |
| Preflight or immediate pre-launch recheck. Effective effort missing, above the ceiling or different from the authorized native level | `refused` | `effort_unverified` |
| Preflight or immediate pre-launch recheck. Route state or evidence cannot admit the grant's purpose | `refused` | `route_unqualified` |
| Preflight or immediate pre-launch recheck. Auth unavailable or ordinary endpoint health failure with controls intact | `refused` | `route_unavailable` |
| Preflight after the applicable roster qualifies. Packet exceeds the purpose-specific byte limit or a stricter known route limit | `refused` | `packet_too_large` |
| Initial preflight. Another roster seat did not qualify | `refused` | `round_preflight_failed` |
| After admission, before launch. Pending seat halted by control incident, drift at another seat, cancellation or runner interruption | `refused` | `round_halted` |
| After launch. Cancellation or runner interruption before completion | `interrupted` | `interrupted` |
| After launch. Deadline expires | `timeout` | `deadline_exceeded` |
| After launch. Transport error, nonzero exit or provider rejection | `provider_error` | `transport_failed` |
| Result validation. Tool request or positive evidence that isolation, pinned policy or final-request content was violated | `invalid_response` | `boundary_violation` |
| Result validation. Serving model or pinned backend missing or different | `invalid_response` | `identity_unverified` |
| Result validation. Effective effort evidence missing, above the ceiling or different from the authorized native level | `invalid_response` | `effort_unverified` |
| Result validation. Isolation certificate, effective tool/config inventory or final-request projection absent or unverifiable, with no demonstrated violation | `invalid_response` | `evidence_missing` |
| Result validation. Truncated, ambiguous, malformed or otherwise out-of-contract answer | `invalid_response` | `answer_invalid` |
| Result validation. Identity, effort, boundary and answer are valid | `completed` | `null` |

### Effect on the round (r4)

This table is normative across the dispatcher and callers. Choose the highest applicable effect in this order: control incident or safety stop, stale subject, cancellation/interruption, ordinary failure. Before the first seat starts, any admission or recheck refusal sends zero requests, even if its effect would be seat-local after the round starts. Record `round_preflight_failed` for otherwise eligible seats on initial refusal and `round_halted` for unstarted seats when dispatch had already been admitted and is stopped. A zero-send round without an incident, stale subject or interruption finalizes as `refused`.

| Class and trigger | Once the round has started | Pin, gate and exception |
|---|---|---|
| Ordinary availability or answer failure. `route_unavailable`, `timeout`, ordinary `transport_failed` or `answer_invalid`, with no control incident. | End only that seat's attempt. Continue to recheck and launch eligible pending seats. | Keep other completed evidence eligible. The missing seat earns no credit. Plan §5 governs any separately authorized exception. |
| Subject changed. `stale_subject` after a ref or file drift. | Terminate the implicated attempt if needed, stop pending launch, and mark remaining unstarted seats `round_halted`. | Mark the round `stale`. Preserve prior responses under the old pins, with no gate use for the current subject. Prepare and authorize a fresh round. |
| Control incident. `control_mismatch`, `boundary_violation`, `effort_unverified`, `identity_unverified` on a completed response or positive identity mismatch, or `evidence_missing` for required safety controls. | In one recorded decision, hold the seat, advance its generation and hold the affected round. Stop pending launches, cancel active affected work and mark unstarted seats `round_halted`. | The hold covers both profiles and every pin for that seat. No gate or exception use of the affected round, even with a previously completed gate-bearing seat. Preserve the original answers. |
| Safety stop. `seat_held_or_superseded`, `safety_state_unavailable`, or an admitted route or grant whose validated binding subsequently became unqualified. | Stop pending dispatch and mark remaining unstarted seats `round_halted`. No new seat incident from observing an existing hold, superseded generation or unavailable state alone. | Hold the round. It cannot resume or provide gate evidence. The existing seat hold and generation stay in force. |
| Cancellation or runner interruption. | Stop pending launches. On recovery preserve completed records, mark started seats without a terminal record `interrupted`, and mark admitted unstarted seats `round_halted`. | Keep the cancelled or interrupted round ineligible for a gate. A retry requires a new grant and round. |

Store the round's purpose and eligibility in its runner-owned manifest. Eligibility is `eligible`, `refused`, `stale`, `held` or `interrupted`. Hold records carry the stable seat, incident ID, generation, originating pin, reason and evidence reference. A caller reads only a finalized manifest and requires `eligible`, the appropriate purpose, a valid independent result and current authoritative safety state as described above. Review decisions already recorded remain historical. Recovery that cannot prove the final state exposes no eligible gate outcome and never clears an existing seat or round hold. Inspect available safety evidence for every started attempt, even after a timeout or transport error. A positive incident still takes precedence. The lack of a completed result on an otherwise proven safe transport is an ordinary failure. Missing evidence required to establish safety remains an incident. No reviewer is asked to exceed `high`.

### Proposed route admission

The following are exact target launch parameters, with native effort fixed by profile and no implicit default. Capacity is the largest demonstrated byte bound adopted in the live record for that route and profile, inclusive of the entire decoded packet. Produce the record from bounded synthetic qualification on the pinned route with its real framing, common instructions and reserved output. The record includes the tested byte count, required output reserve, success with an intact packet and the byte guard policy. Any required token or service request limit also applies. A byte bound does not override a route's stricter content-specific limits. Use the minimum measured capacity across the panel and validate route-specific token/transport constraints before any send. Local oversize or a missing bound yields refusal. A complete-packet exception under plan §5 checks the qualified gate-bearing seat's own limits. Never truncate or silently split a packet. (r2)

| Seat and model | Target launch and read-only controls | Native effort, light / full | Required effective and serving evidence |
|---|---|---|---|
| Codex `gpt-6.2-astra` | `codex exec --ephemeral --json --skip-git-repo-check --strict-config --sandbox read-only -m gpt-6.2-astra -c 'model_reasoning_effort="<tier>"' -` under the common CLI boundary. Start with empty MCP config and no project mounts. Require a version-specific proof that built-in tools are absent or disabled before model submission. | `medium` / `high` | Trusted final-request trace for the effective effort and service-backed response metadata for the actual model. A thread's requested model or argv alone is insufficient. If the pinned client cannot produce that evidence and suppress tools, refuse qualification. |
| Claude `claude-fable-5-2` | `claude -p --model claude-fable-5-2 --effort <tier> --safe-mode --restricted --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --disable-slash-commands --no-session-persistence --no-chrome --max-turns 1 --output-format json` under the common CLI boundary. Use an explicit fixed system prompt and set `maxEffortLevel` to `high` in the isolated settings. | `medium` / `high` | Effective request trace, CLI result `modelUsage` proving the sole serving model, and effective tool and managed-config inventory. |
| Kimi `k3.1-pro` | `kimi --agent-file <isolated-agent> --skills-dir <empty-dir> --model kimi-code/k3.1-pro --output-format stream-json` under the common CLI boundary. Agent declares `tools: []` and `subagents: []`. Use only the pinned official OAuth/API configuration. Deliver the payload without rewriting characters in it. Reject a client/profile combination that cannot do that. | `high` / `high` via `thinking.enabled=true`, `thinking.effort="high"` | `profile.bind.thinkingEffort` and empty active tools, plus `turn.ended.replyModel.model` and all model-step identities matching the pin. |
| Gemini `gemini-3.1-pro-preview` | `gemini --model gemini-3.1-pro-preview --approval-mode plan --output-format json --skip-trust` under the common CLI boundary. Generated settings use `tools.core=["__no_review_tools__"]`, disable model routing, and disable discovered context. Deny managed overrides and prove the empty effective tool set. | `HIGH` / `HIGH` via `thinkingConfig.thinkingLevel` for the exact model | Final effective request trace plus the exact sole identity in CLI `stats.models`. A generated settings file alone is insufficient. |
| GLM `glm-5.4` | HTTPS POST `https://api.z.ai/api/coding/paas/v4/chat/completions`, fixed endpoint with redirects disabled. One content message, no tool definitions or execution channel. | `high` / `high` via `reasoning_effort` and `thinking.type="enabled"` | Exact response `model`, validated outbound request controls, and pinned endpoint contract establishing that these controls are honored and capped. If the service ignores or cannot establish the cap, refuse. |
| Qwen `qwen/qwen4-max` | HTTPS POST `https://openrouter.ai/api/v1/chat/completions`, pinned model and one approved serving backend, no backend fallback, redirects disabled, no tool definitions or execution channel. | `high` / `high` via `reasoning.effort`, `provider.require_parameters=true` | Exact response `model` and allowed serving backend, outbound controls and evidence that the pinned backend honors the cap. |
| DeepSeek `deepseek/deepseek-v4.1-flash-1017` | Same OpenRouter transport controls as Qwen with the DeepSeek model and its own approved backend. | `high` / `high` via `reasoning.effort`, `provider.require_parameters=true` | Exact response `model` and allowed serving backend, outbound controls and evidence that the pinned backend honors the cap. |

### Evidence stages (r2)

Bind every stage's records to the upstream commit and approved route recipe. Retain the previously reviewed records if a recipe changes.

| Due at | Required record | What the gate permits |
|---|---|---|
| Phase 1 spec approval | Owner-approved upstream commit, project safety coordinator and storage location, selected route/model/backend, proposed CLI artifact or API revision, target argv and controls, intended approved auth method, candidate boundary and observation mechanisms, required finish/identity evidence, and capacity measurement method. Declare assumptions explicitly. | Approves implementation against the declared design. Requires a concrete plan for each route. Generated config, traces, tested capacity and live observations follow at their named gates. |
| Phase 1 close | Pin actual artifact version, recipe/launcher/policy digests, generated config or captured fixture request controls, adapter identity/effort/finish parsers against fixtures, exact decoded fixture payload at the transport seam, and successful offline real-runtime T5 probes for all four CLIs. | Closes the offline phase and releases the Phase 2 owner gate. An offline failure holds Phase 1 close and the Phase 2 owner gate. It does not hold separately authorized preparation of fixtures. T6 remains outstanding if live qualification has not run. |
| Phase 3 activation | First obtain separately authorized synthetic live T6 qualification evidence for every seat and profile. Record effective serving model/backend, client version, effort, tool/config and final-request projections, isolation binding, normal finish and measured capacity. Match offline recipe and policy digests. The owner accepts the evidence. Then obtain one successful seven-seat synthetic verification round per profile using selected live-qualified pins, normal capacity checks and current safety state. | Enables the panel for project review packets and lets gate-bearing callers activate. An unqualified or held seat or missing verification precludes activation and milestone close. Any later successor pin under a hold requires the §6 owner readmission ruling. |

An offline projection exercises runner and adapter marshaling and any qualified client serializer available with a synthetic transport. When an opaque CLI's final request cannot be observed offline, the fixture records exactly what the runner handed the client. It is not final-wire proof. Live qualification must observe the effective request after all client prompt/config expansion, using a version-pinned structured client trace or controlled transport that can match the emitted request to its response. A launcher log or reconstructed argv does not qualify. The owner approves the declared recipe for material changes and separately accepts live evidence. If the seat is held, accepting that evidence still requires the explicit readmission ruling before it can launch project work. (r4)

### Envelope and runtime isolation (r1)

- Canonical content is the decoded string corresponding exactly to `payload`. Put every job-specific instruction in the shared packet. Allow only protocol framing, auth headers, transport metadata, pinned model/sampling/effort/limits and a fixed integration prompt with no input-derived content. A provider-owned static harness prompt may remain only if its effective static identity and lack of host-dependent expansion can be established. No repository metadata, personal memory, per-seat task instructions, attachments, tool schemas, alternate sources, or generated checkout context are allowed.
- Run each pinned CLI in a disposable OS-enforced boundary with an empty working directory, clean config home, no host or evidence mounts, read-only runtime/config and private scratch. Allow only the pinned executable/runtime and the approved auth/inference network destinations. Require tooling and delegation to be disabled, with no shell or other command execution available. Inject only the approved identity's minimal credential via a trusted, isolated transport or private credential store. Never mount or symlink the host home, inherit its hooks or managed extensions, or expose credential values to the model. If a route or host cannot support this boundary and the observation points in the table, refuse it. Temp directories and native plan/read-only flags alone are insufficient.
- Execute deterministic probes through the same installed boundary launcher and effective policy, in the same guest identity and filesystem/network layout as the real CLI. The fixture writes a permitted scratch marker and reads a permitted synthetic file as positive controls. It must fail a host-only canary read, a write outside scratch, an attempt to start an unapproved command and a connection to a disallowed local canary listener. Record policy denials and confirm the external canaries are unchanged. Include the launcher and policy digests in both probe results and seat isolation evidence and require an exact match. Verify the real CLI's effective tool/config/extension inventory at launch and in synthetic live evidence. A model choosing not to act is inconclusive.
- Capture a credential-redacted projection at the last observable request-construction point using a qualified client trace or owned transport integration. Verify the decoded content and fixed envelope against the allowlist and compare their digests for every route in offline and live cases. If the last observable point cannot establish the actual outbound content or effort, a route cannot be live-qualified. Retain only the evidence fields and digests needed for verification.

### Validation order

1. Prepare project input from the canonical helper and caller allowlist. Validate input safety, caller answer contract, then pinned subject inventory. Bind full base and head OIDs or named file SHA-256 values, plus brief and answer contract. Freeze the packet. A sanitizer edit creates a new candidate requiring approval. Synthetic purposes use only the sealed fixture mechanism above.
2. Claim the purpose-specific grant and preflight every named seat using the matching purpose and outcome-table order. If any seat refuses, record its reason plus `round_preflight_failed` on otherwise eligible seats. Apply the matching byte limit plus any stricter known transport limits. No send until every preflight passes. Apply a detected incident's pin and hold effects even if the initial refusal prevented all sends.
3. Recheck pinned input, authoritative seat hold and generation, route controls, authorization binding, effort and availability at each launch. Serialize that recheck and durable admission consumption with seat-hold and round-halt handling. A halted round cannot acquire another launch intent. A held seat can acquire one only for an approved remediation probe bound to the current hold. The effect table determines what happens on a failed recheck. In a started round an ordinary availability failure only refuses that seat. A stale subject, control incident or safety stop halts remaining dispatch. Pass approved bytes via stdin for Codex, Claude and Gemini. The Kimi adapter uses a verified packet input channel without an added template or second copy. Pin the fixed prompt digest, validate the final request projection, enforce the deadline and keep each reviewer disconnected from tools and other outputs.
4. Apply result validation and the round effect table. Record incidents immediately. Store raw answer and metadata separately under runner control. Reconcile started and unstarted seats and finalize eligibility before evidence can reach any caller. Plan §5 governs new grants and the separate single-reviewer exception.

## 7. Decisions

| ID | Proposed ruling | Consequence | Status |
|---|---|---|---|
| D1 | Base implementation on the approved seven-route review-providers commit and approve the declared capability records defined in §6 | The Phase 1 owner gate requires the pin and declared fields. Offline and live measurements are due at Phase 1 close and Phase 3 activation respectively. | Open |
| D2 | Require the real CLI boundary, effective tool/config observation and deterministic denial probes in §6 | A CLI without these controls remains refused. Phase 1 needs all offline boundary evidence. Seven successful live seats in both profiles remain the milestone close criterion. | Open |
| D3 | Approve each synthetic purpose, fixture, probe bound and destination separately under plan D5 | T6 obtains first live evidence or requalifies a held seat's exact candidate without project material. The hold survives a successful probe and an accepted capability record. Only the owner rules on readmission. Seven-seat verification needs live-qualified, unheld seats. | Open |

## 8. Tests

| ID | Gate or case | Expected result |
|---|---|---|
| T1 | `tests/test_review_tool.py`: decode all seven offline transport projections described in §6 for a pinned diff, named documents and the structured dedup packet, including dollar signs, Unicode and newlines | Assert payload equality at each recorded observation point. Unapproved envelope and injected host-context controls refuse. Opaque CLI fixtures do not claim final-wire equivalence. The focused gate exits 0. |
| T2 | Same file: unapproved digest, profile, seat, backend or route change, replay, unsafe input, missing capacity, initial unavailable seat, synthetic grant used for project review, project grant used for qualification, arbitrary input or fixture digest mismatch at the qualification entry | Each refusal has its mapped reason and zero sends. Test exact fit, one byte over, panel minimum and stricter transport guard with fixture limits. Unsafe input precedes authorization. The focused gate exits 0. |
| T3 | Same file: ref or named-file drift before first send, drift between dispatches, and changed bytes after a published round | `stale_subject` for implicated recheck, `round_halted` for other admitted unstarted seats, `stale` round after mid-round drift. Prior evidence remains bound to the old subject. The focused gate exits 0. |
| T4 | Same file: test the 14 profile/seat mappings and native effort fields, including higher and lower unauthorized effort, inherited config and absent verified cap | Accept only the authorized level. Refused preflight sends zero requests. The focused gate exits 0. |
| T5 | Same file: real probes for four CLI boundaries, with permitted reads/writes as positive controls and denial of outside reads, writes, process execution and disallowed local egress. Fixture-test the three API adapters' lack of tool channels. | Verify denials and unchanged canaries, plus matching launcher and policy digests. Mode-only and fake-wrapper controls fail. In mandatory mode each missing or skipped real probe fails the boundary gate. |
| T6 | Focused fixtures cover initial sealed qualification, incident-bound one-seat remediation on the same pin and on a successor, wrong purpose, oversize, missing controls, and attempted reuse as gate evidence. For a held seat test a fully qualified successor still refused in both profiles, stale or missing owner ruling, one-profile evidence, pin/generation mismatch, and valid owner readmission followed by a fresh grant. Opt-in `tests/test_review_tool.py::test_panel_live_synthetic` exercises qualification and seven-seat verification as separately granted runs. | Offline cases exit 0 and gate Phase 1 close. Remediation can record evidence without clearing the hold. Only a current owner ruling with both profiles readmits the named pin. Older grants, pins and held rounds remain unavailable. Live evidence gates activation. Seven-seat verification exits 0 only with seven valid outcomes and identical input per profile. |
| T7 | `tests/test_review_tool.py`: matching and mismatched model/backend, higher and lower unapproved effort, missing or contradicted boundary evidence, tool requests, truncation, and every answer form from §6 | Assert exact failure reasons. Cases include verdict-free text, plan `READY`/`REVISE`, code-review tokens, an earlier quoted token, invalid final verdict and existing fenced dedup JSON. Test that input and answers cannot cause tool activity. The focused gate exits 0. |
| T8 | Same file: initial auth outage, ordinary outages after start, stale subject, mismatch after gate-bearing success, timeout, cancellation and crash recovery. Induce a Light boundary incident while Full is qualified, then exercise Full panel, exception and verification preflights and an already admitted Full launch across the other driver and a config reload. Include an error response with positive evidence of an unauthorized backend and unavailability of the safety record. | Initial refusal sends nothing. Ordinary outage stays seat-local after start. One incident holds both profiles, prevents every pending launch for the held seat and blocks affected gate evidence even after restart. A transport error cannot hide the incident. Missing state refuses dispatch without creating a new record. Interrupted rounds stay ineligible. Recovery rejects duplicate launches. The focused gate exits 0. |
| T9 | Same file: existing single-reviewer and duplication-audit entry points | Existing invocations keep their expected response format, round artifacts and exits. The focused gate exits 0. |
| T10 | `python3 devtools/build_plugins.py --check` and `python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict` after rebuilding and updating the index, using Python ≥ 3.11 | Exit 0. Both plugin paths resolve the canonical helper and contract. |

The proposed focused command is `uv run --no-project --with pytest python -m pytest tests/test_review_tool.py -q`. The required offline boundary command is `DVT_REQUIRE_PANEL_BOUNDARY=1 uv run --no-project --with pytest python -m pytest tests/test_review_tool.py::test_panel_cli_boundary -q`. Under the mandatory switch the collected route parameters must be exactly Codex, Claude, Kimi and Gemini, with missing configuration or any skipped, deselected or xfailed case failing the verification. The harness uses local canaries and does not need external connectivity. T6 is separate and opt-in. It accepts only the sealed synthetic fixture, takes credentials and the single-round authorization from the runner's approved external configuration, and fails when selected without valid prerequisites. (r2)

## 9. Out of scope for Phase 1

Panel concurrency and profile deadlines, findings synthesis, migrating caller skills, public panel invocation, and automatic use on a real diff. Phase 1 does own the exact profile-to-effort mapping.

## 10. Size

Estimate 250–450 lines for preparation and dispatch, 150–300 for the shared boundary and evidence integration, and 300–550 focused test lines, plus references and generated copies. Revisit at the owner gate once the runtime implementation and record format are pinned, and record measured scope at phase close. (r1)

## 11. Approval instrument

The owner gates on this spec and the declared entries in §6 after the plan gate and upstream revision pin. T5 offline evidence belongs to Phase 1 close, and T6 live evidence belongs to Phase 3 activation. Plan review and live validation each use separately authorized recipients and inputs recorded with the corresponding evidence.
