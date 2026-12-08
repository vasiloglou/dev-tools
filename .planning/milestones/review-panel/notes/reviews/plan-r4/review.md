# Plan gate review: review-panel plan and Phase 1 spec (r3 revision)

The design is close, but the disabled-pin rules have two gaps that let a route return to project review without the owner ruling the plan promises. I used only the two drafts; linked sources, the round 3 records and `review_tool.py` were not inspected.

## Seven read-only reviewers, one frozen packet, at most `high`

Confirmed at design level for both profiles.

- **Seven seats:** plan §2 and spec §6 "Proposed route admission" run all seven in `light` and `full`, with no substitution or reduced roster (plan §5).
- **Effort:** `light` is `medium` for Codex and Claude and `high` for the other five; `full` is `high` for all. The plan §2 profile table, the spec route table and T4's 14 mappings agree.
- **One packet:** `FrozenPacket` hashes the brief, profile instructions and answer contract once, and no profile chunks, truncates or enriches a single copy (plan §0, §2; spec §6).
- **Read-only:** every route is either a tool-free API call or a CLI inside the OS-enforced boundary, with refusal otherwise (spec §6 "Envelope and runtime isolation").

The single-reviewer exception is one seat by design, but it sits outside both profiles and earns no panel credit. Proof of all this is deferred to T4, T5 and T6.

## Design question 1: sealed synthetic runs

**Mostly yes.** Spec §6 "Admission purposes and route state" does the essential things:
- **No project material:** the runner selects bytes by registry ID and refuses paths, inline content and unknown IDs.
- **Narrow waiver:** the grant waives only prior live qualification, the disabled bar for a named requalification, and existing measured capacity.
- **Controls kept:** destination, backend, model, native effort, the read-only boundary and evidence controls stay enforced.
- **Capacity bootstrap:** T6 covers first qualification from `offline_verified` with no prior capacity.
- **No self-re-enable:** a successful probe does not re-enable a pin.

The two blockers below are the exceptions.

## Design question 2: outage, stale input, interruption, incident

**Consistent in the main.** Plan §5, the spec outcome table, the "Effect on the round" table, the manifest eligibility states, and T3 and T8 agree on the four classes:
- **Ordinary outage:** before the first start, any refusal means zero sends. After the round starts, it ends only that seat's attempt.
- **Stale subject:** halts pending seats and marks the round `stale`.
- **Control incident:** halts dispatch, disables the pin and holds the round, including answers already completed.
- **Interruption:** leaves the round ineligible for a gate.

The gaps here are non-blocking and listed under lesser issues.

## Blockers

### B1. Disable scope across profiles is undefined

- **Sections:**
  - Spec §6 says "Route state is attached to the immutable route pin and profile."
  - The spec effect table says "Disable the implicated pin."
  - Plan §5 says requalification is needed "for each affected profile" and "the route remains unavailable to project review until that ruling."
  - The term "pin" is never defined, and the authorization tuple includes `native_effort`, which differs by profile for Codex and Claude.
- **Failure scenario:** a `light` advisory round records a `boundary_violation` on Claude at `medium`. A conformant implementation sets only the (Claude, light) state to `disabled`. A `full` PR-gate round then preflights (Claude, full) as `live_qualified` with the same launcher and policy digests. It sends the complete PR packet through the boundary that just failed.
- **Tests:** T6 and T8 would not catch this.
- **Fix:** define "pin", state which incident classes disable every profile sharing the recipe and policy digests, and add a cross-profile case to T8.

### B2. A replacement pin bypasses the owner-only re-enable

- **Sections:**
  - Spec §6 says a disabled pin stays disabled until the owner re-enables it.
  - The same paragraph says "a material recipe change gets a new declared pin and new evidence" and "applying accepted live evidence promotes an offline-verified state."
  - No actor is named for "accepted", or for "review and approve material control changes" under "Evidence stages".
  - Plan §5 and D5 promise owner-only re-enable. D5's re-pin rule names only "a compatible model or route".
- **Failure scenario:** Kimi's pin is disabled after an isolation incident. The fix changes the launcher policy digest, so it becomes a new `declared` pin. It passes offline probes and one sealed qualification, is promoted to `live_qualified`, and serves project panels. The disabled pin is never re-enabled and the owner never rules on readmission.
- **Why it matters:** remediation that changes the recipe creates a new pin, so this path sidesteps the re-enable ruling. The only tested path is same-pin requalification (T6).
- **Fix:** carry the hold at seat level to any successor pin, name the owner as acceptor for promotion, and add a T6 case.

## Lesser issues

- **Failed seats skip control checks.** A started seat ending in `timeout` or `transport_failed` is classed ordinary, and nothing requires inspecting its evidence. "Cannot hide a separately observed incident" does not mandate looking. For example, an OpenRouter error response naming an unapproved backend would leave the pin live. Require control evaluation for every started seat and add a T8 case.
- **Effect classes use prose, not reason codes.** Three cases are ambiguous:
  - A missing serving identity under `identity_unverified`.
  - `route_unqualified` at recheck.
  - An authorization binding invalidated at recheck, which has no outcome row and no "implicated pin".
- **Exception eligibility is unclear.** Plan §5 allows the exception for an "ordinary availability failure". A zero-send refusal caused by another seat's disabled pin is `route_unqualified`, and "cleared" is undefined for an affected subject. A strict reading stalls every gate while any one pin is disabled.
- **`panel_verification` lacks an entry point and a test.** Validation order step 1 covers it normatively, but T2 tests fixture refusal only at the qualification entry. Nothing tests consumers rejecting verification records.
- **Fixture sealing is not mechanically synthetic.** The registry should be generator-derived. The fixture's brief and answer contract are unspecified, which sits oddly with "real framing, common instructions".
- **"Disabled" is used loosely.** Plan §2 says "Missing capacity evidence disables the route" and the Codex row says "keep this seat disabled". Both collide with the `disabled` state, which requires remediation.
- **Smaller gaps in the round rules:**
  - Plan §5 omits interruption.
  - T8 does not assert that an interrupted round is ineligible, or that an incident at initial preflight disables the pin.
  - There is no eligibility value for a refused, zero-send round.
  - In-flight seats on a stale subject are unspecified.
  - The helper surface has no finalize or recover function.
  - It is unclear which part of T6 gates Phase 1 close.

## Deferred to later gates (not blocking)

- **Phase 1 owner gate:** the upstream pin and the declared per-route records (spec §6 "Evidence stages", D1–D3). The draft does not yet give these:
  - CLI versions.
  - The boundary mechanism.
  - The auth method.
  - The OpenRouter backends.
  - The capacity method.
- **Phase 1 close:** T1–T5 and T7–T10, including whether the listed CLI flags and tool-suppression settings exist and work, and whether isolated auth works.
- **Phase 2:** deadlines, starvation, and the outcome for seats left unstarted when the overall deadline expires.
- **Phase 3:**
  - T6 live qualification per seat and profile, including proof that the packet arrived intact and that capacity is representative.
  - The seven-seat verification.
  - The caller contracts.
  - Dedup digest compatibility with the profile-bearing packet hash.
  - How non-eligible rounds count toward convergence bounds.
- **Separate:** the index review of eight stale descriptions.

VERDICT: REVISE
