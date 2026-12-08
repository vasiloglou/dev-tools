**Review of the panel coordinator diff (`review_tool.py` and tests)**

Changes are needed: six blockers, and no live-provider proof for any seat. I reviewed by reading only; nothing was executed, and file context outside the diff (`Stop`, `API_ROUTES`, `bound_packet`, the file header) is unseen.

## Blockers

**1. Possible import failure on Python 3.11–3.13 (confirm first).**
- **Sequence:** `SeatAdmission` annotates `coordinator: PanelCoordinator` and `transport: PanelTransport`, and `PanelTransport` references `PanelProjection` and `PanelResponse`, all defined later. Unless the file already has `from __future__ import annotations` (not visible, not added here), class creation raises `NameError`.
- **Consequence:** the whole tool, including existing commands, fails to load on the declared 3.11 minimum. It would pass on 3.14, where annotations are lazy, so a green local run does not settle it.
- **Fix:** reorder the classes or add the future import, and run the suite on 3.11.

**2. A seven-seat `project_panel` round yields gate evidence from one reviewer, and eligibility depends on dispatch order.**
- **Sequence A:** codex completes and the other six return `route_unavailable` (for API seats, just an unset env key). The round stays `pending`, `finalize_panel_round` marks it `eligible`, and `panel_gate_evidence(..., "codex")` returns the answer. Timeouts and `answer_invalid` behave the same way.
- **Sequence B:** if the unavailable seat is dispatched first, `round_["attempts"]` is empty, so the round becomes `refused` and later seats raise `authorization_invalid`. The test covers only the "second seat" ordering.
- **Consequence:** `single_reviewer_exception` is bypassable, and outcomes are racy under parallel dispatch.
- **Fix:** decide eligibility at finalize from an order-independent rule: all recipients completed for `project_panel`, or an explicit recorded quorum.

**3. Ordinary transport faults become control incidents.**
- **Sequence:** in `panel_api_transport.send`, a connection reset or `RemoteDisconnected` during response read, or a non-JSON 200 body, escapes as `OSError`/`ValueError`. `review_frozen_packet` maps that to `evidence_missing`, which is in `PANEL_CONTROL_FAILURES`. A CLI `TimeoutExpired` takes the same path, while an API timeout is benign `deadline_exceeded`.
- **Consequence:** one flaky response bumps the seat generation, sets a hold, clears `activated`, and permanently invalidates every prior eligible round containing that seat. Recovery needs fresh qualification, acceptance, two verification rounds and activation.
- **Related:** `http.client.HTTPException` (e.g. `IncompleteRead`) is not caught at all, leaving the attempt stuck in `started`.
- **Fix:** catch these in `send` and return `provider_error`/`timeout`; reserve incidents for observed identity, tool or policy contradictions.

**4. The required answer format is never sent to the model.**
- **Sequence:** `panel_answer` requires the last line to be exactly `VERDICT: <token>`. The fixture payload carries only `allowed_verdicts` and "state your verdict"; the `VERDICT: ` convention is in neither the payload nor the Claude system prompt. A live reply ending `Verdict: READY` or `**VERDICT: READY**` is `answer_invalid`.
- **Consequence:** no qualification record is written, `accept_pin` refuses, and activation (7/7 completed in both profiles) is unreachable or flaky. Fixture adapters hide this by returning the canned string.
- **Fix:** render the exact output instruction from the contract into the hashed payload.

**5. Four of seven seats have no dispatch path, and the boundary as written cannot host one.**
- **Sequence:** there is no CLI `PanelTransport` constructor. `panel_cli_recipe` returns arguments and a config dict that nothing writes or launches. `panel_macos_boundary` denies all network and allows exec only of the resolved executable, with `HOME` set to scratch and no credentials.
- **Consequence:** a real CLI cannot reach its provider, and a script-launched CLI could not exec its interpreter (I am assuming some of these CLIs are script-launched). `project_panel`, `panel_verification` and `activate` all need seven seats, so production activation is impossible from this diff.
- **Fix:** either scope this change to "API seats plus coordinator" and gate activation off, or add the CLI transport with an explicit, tested egress allowance for the pinned endpoint only.

**6. Authorization and control evidence are self-asserted.**
- **Sequence:** `owner_ruling` is any non-empty string, and is not persisted for `record_offline` or `recover_witness`. `PanelAuthorization` is an unsigned tuple, so any caller can mint `single_reviewer_exception` with no ruling. `adapter_digest`, `launcher_digest` and `policy_digest` are opaque hex never computed from real artifacts. The API adapter returns `"high"`, `pin.policy_digest` and its own payload hash.
- **Consequence:** the `effort_unverified`, `evidence_missing` and policy checks cannot fail for provider reasons. `panel_gate_evidence` returns a bare string, so the consumer cannot tell exception from panel, or how many seats completed.
- **Fix:** record exception grants and rulings in coordinator state under an owner step, compute digests from the actual policy and launcher bytes, set response fields only from observed provider data, and return purpose, packet hash and completed seats with gate evidence.

## Fixture proof versus live proof

- **Proven by fixture only (if the suite passes):** coordinator state transitions, hold and generation logic, witness rollback detection, stale-subject refusal, and request-body shape.
- **Not proven:** `panel_api_transport.send` is never invoked by any test. That leaves HTTP handling, tool-call detection and timeout mapping untested.
- **Unproven live risks:** exact `model` and `provider` string equality against real responses is untested, and a mismatch triggers a hold via blocker 3. CLI flags such as `--safe-mode`, `--restricted`, `--ephemeral`, `--skip-trust` and `tools.core` are asserted as list contents, not checked against pinned binaries.
- **Boundary test:** `test_panel_cli_boundary` runs one identical C probe four times; the seat parameter only names a directory. It skips off macOS or when nested unless `DVT_REQUIRE_PANEL_BOUNDARY=1`.

## Non-blocking

- Top-level `import fcntl` breaks the module on Windows if that was supported.
- A provider answer containing a lone surrogate makes `panel_json(state)` raise, surfacing as `safety_state_unavailable` with the attempt stuck in `started`.
- `verify()` never ties `review.files[].text` to the inventory hashes, leaving a race between `panel_subject` and `bound_packet`.
- Capacity is capped by the largest fixture (about 16 KB); the project-path test only passes by hand-editing coordinator state.
- All rounds and unbounded answers live in one JSON blob rewritten on every transaction.
- The witness cannot detect a paired rollback of database and witness.
- The content secret scan covers only three patterns.
- `dedup_json` is untested.

VERDICT: CHANGES_REQUESTED
