# Phase 1 review: panel coordinator, source and test diff

Changes are needed before this merges. I found no sequence where an honest caller using the three public preflight wrappers sends to a held seat, exceeds high effort, or sends bytes other than the frozen payload. The blockers are binding gaps at the shared choke point, a crash window whose only recovery erases holds, untested gate-bearing paths, and one conditional import failure. Nothing was run; this is from reading the diff only.

## Blocking issues

**B1. Packet binding covers only the payload hash.**
- **Location:** `FrozenPacket.verify`, `review_frozen_packet`, `panel_answer`.
- **Sequence 1:** freeze `spec.md`, pass `preflight_panel_round`, edit `spec.md`, then call `review_frozen_packet(packet._replace(root=None), ...)`. `verify()` skips `panel_subject`, the seat completes, and the round finalizes `eligible`.
- **Sequence 2:** pass `packet._replace(answer_contract=b'{"form":"text"}')`. Any non-empty answer is then `completed`, because `panel_answer` reads the tuple field rather than the contract inside the hashed payload.
- **Impact:** the stale-subject refusal and the answer contract are both bypassable, including by accident if a packet is rebuilt after a restart.
- **Minimal fix:** in `verify()`, parse the payload and require `profile`, `answer_contract` and `subject_inventory` to equal the tuple fields. Record at preflight whether the round is subject-bound (and its root), and refuse at review when `root` is missing or different.

**B2. The local-only fixture rule is not enforced in `panel_preflight`.**
- **Location:** the purpose check in `panel_preflight`.
- **Sequence:** call `panel_preflight(freeze_panel_packet(...), settings=..., grant=<qualification grant with that sha>, qualification=<matching authorization>)`. There is no fixture requirement for `qualification`. The `panel_verification` check trusts the unhashed `fixture_id` label, so `_replace(fixture_id="qualification-v1")` passes it.
- **Impact:** real project bytes can be admitted under the one purpose that skips activation and pin selection and may target a held seat. No caller in this packet does this, but this function is the choke point.
- **Minimal fix:** for both synthetic purposes, require `packet.payload == panel_fixture(packet.fixture_id, grant.profile).payload` inside `panel_preflight`, and make that function private.

**B3. Commit and witness are not atomic, and the only recovery erases holds.**
- **Location:** `PanelCoordinator.transaction`, where `db.commit()` is followed by `self.write_witness(...)`.
- **Sequence:** SIGKILL, ENOSPC or EIO between the two calls leaves the database at revision n+1 and the witness at n.
- **Impact:** every later transaction raises `safety_state_unavailable`, and `initialize` refuses because the files exist. The only exit is deleting the state, which resets generations to 0 and drops every hold and consumed round ID.
- **Minimal fix:** under the lock, if the stored revision is exactly the witness revision plus one, roll the witness forward; keep refusing when the database is behind. Add a test that fails between commit and witness.

**B4. The gate-bearing path and recovery are untested.**
- **Location:** `tests/test_review_tool.py`.
- **Gap:** no test runs a `project_panel` or `single_reviewer_exception` round. `panel_gate_evidence` is asserted only to refuse, `freeze_panel_packet` output never reaches preflight, and `finalize_panel_round(recover=True)` is never called.
- **Impact:** the Phase 1 purpose (frozen packet to gate evidence) and crash recovery are unproven, though both are testable offline with the existing fake transports.
- **Minimal fix:** add tests for these cases:
  - Activated end-to-end success through `panel_gate_evidence`.
  - Refusal before activation.
  - Gate evidence withdrawn after a later hold.
  - A stale subject at review, giving `stale`.
  - Recovery of a `started` attempt.
  - `packet_too_large`.

**B5. Forward references may break import on Python 3.11–3.13 (conditional).**
- **Location:** `SeatAdmission` (names `PanelCoordinator`, `PanelTransport`) and `PanelTransport` (names `PanelProjection`, `PanelResponse`) annotate with classes defined later.
- **Sequence:** if the file lacks `from __future__ import annotations`, which this packet does not show, importing the module raises `NameError` on the declared minimum of 3.11.
- **Impact:** the whole tool fails to load, including existing commands.
- **Minimal fix:** reorder the classes or confirm the future import is present.

## Hardening (not blocking)

- **Activation is permanent:** `activated` is never cleared, so an accepted successor pin serves project rounds without a new seven-seat verification. This needs an owner ruling.
- **Candidate failures hold production:** a control failure by a candidate pin in qualification holds the seat's selected production pin.
- **Lost incidents on crash:** a crash after `send` returns but before the second transaction loses any control failure; recovery marks `interrupted` with no hold.
- **Recovery over-marks:** `recover=True` turns a fully completed pending round into `interrupted`.
- **Transport faults become holds:** malformed JSON, a connection reset mid-body, or `subprocess.TimeoutExpired` map to `evidence_missing` and a seat hold. `http.client.HTTPException` escapes and leaves the attempt `started`.
- **GLM error bodies:** the `HTTPError` path passes `body.get("provider")` without the `pin.backend` guard, so a GLM error body with that key causes a hold.
- **Timeout is per socket operation:** the API timeout is not a total deadline.
- **Boundary path check is too narrow:** `panel_macos_boundary` rejects only exact `/` and home, so `/Users` as scratch grants write over home.
- **SBPL quoting:** `json.dumps` emits `\uXXXX` for non-ASCII paths.
- **Grandchildren survive timeout:** `panel_boundary_run` does not kill the process group.
- **Secret scan is thin:** it covers only `files[].text` and three patterns, not the question, notes or any diff body.
- **Unconditional imports:** top-level `fcntl` and `sqlite3` imports break every existing command where either is missing.
- **State growth:** state is one JSON blob holding all rounds and full answers, rewritten on every transaction.
- **Misleading refusals:** `KeyError` or `TypeError` from a caller's block surfaces as `safety_state_unavailable`, and a malformed brief raises a raw `KeyError`.

## What the tests exercise

- **Exercised:**
  - Qualification with `qualification-v1`.
  - `accept_pin` success and three refusals.
  - Seven-seat verification in both profiles.
  - Two control failures (identity, tool request).
  - Mid-round `route_unavailable`.
  - A hold across profiles.
  - Database-behind-witness rollback.
  - Successor readmission.
  - A plain-document freeze with a direct `verify()` staleness check.
  - The `text_final_verdict` contract.
  - `panel_api_request` wire shape.
  - CLI recipe fields.
- **Not exercised:**
  - All of `panel_api_transport`.
  - `capacity-v1`.
  - The `text` and `dedup_json` contracts and invalid contracts.
  - `effort_unverified`, `evidence_missing`, timeout and interrupted outcomes.
  - Both `control_mismatch` paths.
  - Preflight or first-seat unavailability.
  - Diff subjects, `panel_refs`, and symlink or secret refusals.
  - `RoutePin.validate` refusals.
  - `activate` refusals.
  - Supersession while in flight.
  - Concurrency.
- **Weak evidence:**
  - Effort assertions are circular, because the fake transport echoes `projection.effort`.
  - `test_panel_cli_boundary` is parametrized by seat but never uses the seat recipe, so it is four identical probes.
  - The boundary test skips off macOS or when nested unless `DVT_REQUIRE_PANEL_BOUNDARY=1`.

## What this packet cannot prove

- **Test results:** no run output is included, so I cannot confirm any test passes, including the real boundary probe.
- **Unseen helpers:** `Stop`, `git`, `sha256`, `looks_secret`, `bound_packet`, `DIFF_SUBJECTS`, `MODELS`, `NoReviewRedirect` and `API_ROUTES` are not shown. That includes whether the API control dictionaries cap effort at high or can override `model` and `messages`.
- **CLI seats:** there is no CLI transport. The recipe's config dictionary is never installed, the flags are unverified, and the boundary denies all network, so no CLI seat can reach its provider as written.
- **Pin fields:** `adapter_digest`, `launcher_digest`, `policy_digest` and `client_version` are never computed from anything real.
- **Authorization:** owner rulings and grants are unauthenticated in-process values; any non-empty string passes.
- **Provider identity strings:** whether returned `model` and `provider` values equal the pinned strings is a live-qualification question.
- **Policy:** quorum for an `eligible` round with refused seats, and high effort for light-profile API seats, depend on a spec not in the packet.
- **Compatibility:** the change looks additive, but no caller or subcommand uses the new code here.

VERDICT: CHANGES_REQUESTED
