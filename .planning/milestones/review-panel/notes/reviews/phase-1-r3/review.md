# Review: panel coordinator and transports in `review_tool.py`

Changes requested: three blockers, found by reading the diff only. Nothing was executed and no test output was supplied, so I have no evidence the suite passes on any interpreter.

## Blockers

### 1. Likely import failure on Python 3.11–3.13 (compatibility)

- **Sequence:** `SeatAdmission` annotates fields with `PanelCoordinator` and `PanelTransport`, and `PanelTransport` annotates with `PanelProjection` and `PanelResponse`. All four are defined later, and `NamedTuple` bodies evaluate annotations eagerly before 3.14. Running any `review_tool.py` command under `python3.11` raises `NameError` at import.
- **Condition:** this applies unless the file already has `from __future__ import annotations` in lines 1–59, which the diff does not show.
- **Consequence:** every existing subcommand breaks on the declared minimum toolchain, not just the panel code. A suite run on 3.14 would not catch it.
- **Correction:** move `PanelProjection`, `PanelResponse`, `PanelTransport` and `PanelCoordinator` above `SeatAdmission` (or quote the annotations), and run the suite on 3.11.

### 2. API effort is asserted, not observed, and unset pins trip a hold (evidence)

- **Sequence A:** take a pin with `effort_contract_digest=""`, as in every fixture pin. A live completion whose body has no `reasoning_effort` or `reasoning.effort` leaves `observed` as `None`. `panel_response` returns `effort_unverified`, which triggers `incident()`: generation bump, seat hold, `activated=False`. Requalification takes the same path, so the seat can never be admitted. To my knowledge neither Z.ai nor OpenRouter chat completions echo that field.
- **Sequence B:** set any 64-hex `effort_contract_digest`. Now `observed = prepared.effort`, so the request value is recorded as if the provider reported it. The digest is never compared to the controls actually sent.
- **Fixture versus live:** the only test that completes through `panel_api_transport` injects `"reasoning_effort": "high"` into the mocked body. `policy_digest` and `packet_sha256` in `PanelResponse` are likewise local echoes, so those checks cannot fail for this transport.
- **Correction:** derive the digest from `API_ROUTES[seat][2]` plus effort and check it in `panel_api_request`. Record the effort as contract-attested, not observed. Add tests for a body without the field in both pin states.

### 3. CLI seats have no transport, and the boundary cannot host one (read-only dispatch, evidence)

- **Sequence:** `project_panel` and `panel_verification` require an adapter for all seven seats. Production code builds adapters only through `panel_api_transport`, for the `API_ROUTES` seats. For codex, claude, kimi and gemini there is only `panel_cli_recipe`, whose config dict is never written, and `panel_boundary_run`.
- **Why the boundary fails for a real CLI:**
  - It is `(deny default)` with no network rule, so the CLI cannot reach its provider.
  - It allows exec of only the literal resolved executable, so a CLI that launches through node or python, or spawns a helper, cannot start.
  - The environment is `HOME`, `TMPDIR` and `PATH` only, so there are no credentials.
- **Consequence:** neither gate-bearing seat (codex or claude) can be dispatched. Every seven-seat, activation and gate-evidence test runs on in-test fake adapters that echo their own identity, effort and policy.
- **What the tests actually prove:**
  - `test_panel_cli_boundary` runs the same C probe four times in differently named directories. It never launches a CLI or uses a recipe, and it skips unless `DVT_REQUIRE_PANEL_BOUNDARY=1`.
  - The recipe test only asserts argv strings. I cannot confirm several flags exist, including `--safe-mode`, `--restricted`, `--strict-config`, `--skip-trust`, and kimi without `--print`.
  - The codex recipe relies on `--sandbox read-only`, which is not tool-free. The test checks only `mcp_servers == {}`.
- **Correction:** either scope this change to "coordinator plus API transport" and drop the CLI and gate claims, or add the CLI transport with tool-request detection and one live qualification transcript per seat. Make the boundary test launch each real recipe.

## Should fix (non-blocking)

- **Diff staleness is tautological.** `inventory["refs"][oid] = oid` satisfies the `DIFF_SUBJECTS` guard, and `rev-parse oid^{commit}` can never go stale. After the branch advances, `panel_gate_evidence` still returns evidence for the old head. Require a real `panel_refs` entry for diff subjects or have the gate take the expected head. Only the file-hash path is tested.
- **OpenRouter identity is unproven live.** One `backend` string serves as both the `provider.only` value and the expected response `provider`, and `model` must match exactly. Any alias difference is `identity_unverified`, which holds the seat and deactivates the whole panel.
- **Authorization is by convention.** `owner_ruling` is any non-empty string. `transaction()` is an open write channel; the tests use it to set capacity and forge attempts. Nothing in the diff wires these functions to a command.
- **Capacity is capped by fixture size.** It equals the fixture payload length, about 16.6 KB at most. Larger real packets get `packet_too_large`, which refuses the whole round and burns the authorization. The tests bypass this by editing state.
- **`record_offline` drops capacity.** Calling it with new evidence replaces the profile record of a selected pin and silently removes `capacity`.
- **`import fcntl` is top-level.** It breaks import on non-POSIX hosts; import it lazily.
- **Exception relabelling.** `transaction()` converts any `KeyError`, `TypeError`, `ValueError` or `OSError` from the caller's body into `safety_state_unavailable`, which hides bugs.
- **Deadline and response size.** The urllib timeout is per socket operation, not a deadline, and the response read is unbounded.
- **Secret scan is narrow.** It covers two key shapes and file text only.
- **Possible freeze race.** `freeze_panel_packet` hashes files and then `bound_packet` re-reads them. Confirm `bound_packet` re-checks the hashes.
- **Single-reviewer exception needs activation.** `single_reviewer_exception` requires `activated`, so a hold on any seat blocks it. Confirm that is intended.

## What holds up at fixture level

- A rolled-back database is refused against the witness.
- Holds span profiles and bump the seat generation.
- Each seat gets one attempt per round.
- `send` runs outside the lock.
- Qualification accepts only sealed fixtures.
- The API request has a single message, no tools, no redirects, no proxy, and fallbacks disabled.

VERDICT: CHANGES_REQUESTED
