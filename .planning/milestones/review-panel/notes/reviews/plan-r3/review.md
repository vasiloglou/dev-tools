# Plan gate review: review-panel plan and Phase 1 spec

The design is close, but two gaps would force an implementer to invent safety-relevant behaviour, so I recommend a narrow revision. I could not check linked sources or any CLI flag from these two documents.

## Blockers

**B1. The live qualification that preflight depends on has no admission path.**
- **Locations:**
  - Spec §6 outcome table, `route_unqualified` row, and T2 refuse a route that is disabled or lacks qualification or capacity, with zero sends.
  - Spec §6 "Proposed route admission" and T6 produce that capacity from a live synthetic panel run on the same route.
  - Plan §5 has the same loop for a disabled pin: re-enabling needs live requalification, but a disabled route is refused.
- **Failure scenario:** At Phase 3, T6 runs with no live record for any route, so preflight refuses all seven and capacity can never be measured. After an incident, `PanelAuthorization` needs seven tuples and the only one-tuple grant is the single-reviewer exception, so requalifying one seat alone is undefined.
- **Remedy:** Add a qualification admission class to spec §6.
  - Name the route states: declared, offline-verified, live-qualified, disabled.
  - Accept only the sealed synthetic fixture digest under a named grant of one or seven tuples.
  - Waive only the live-qualification and capacity checks, and keep every boundary, effort and identity check.
  - Bar its outcomes from gate, quorum or review evidence.
  - Add T2 and T6 cases for both directions of misuse.

**B2. Mid-round recheck failure is specified inconsistently.**
- **Locations:**
  - Spec §6 "Validation order" step 3 halts all remaining unstarted seats on any recheck failure (subject, qualification or effort).
  - The `round_halted` row lists only control incident, drift at another seat, cancellation and runner interruption.
  - Plan §5 treats an ordinary advisory outage after launch as non-halting for gate evidence.
- **Failure scenario:** With a Codex driver, Claude is scheduled in wave 3 and DeepSeek's auth lapses at its wave 2 recheck. Under step 3 Claude gets `round_halted` and the gate stays pending. Under the table the round continues. T3 and T8 cover neither reading.
- **Remedy:**
  - Add a contingency-class column to the outcome table (global refusal, ordinary, control incident) stating the effect on pending seats, pin disablement, gate hold and exception eligibility.
  - Align step 3 and T3 with it, and add a T8 case.
  - Consider requiring the gate-bearing seat in the first wave.

## Status of the five topics

| Topic | Status |
|---|---|
| Caller answer contracts | Sound. Plan §5 maps every caller to one of the three spec §6 forms, bound in the packet for all seats. Vocabularies are due at Phase 3. |
| Packet capacity and single-reviewer contingency | Coherent rules (panel minimum, no truncation, separate one-tuple grant, never counts toward the panel). How capacity is first obtained is B1. |
| Unavailable seats and requalification | Authority and preconditions are clear. The mechanism is missing (B1). |
| Terminal outcome precedence and recovery | Prepare, authorize, preflight and result-validation orders agree between table, validation order and T2. Mid-round handling is B2. |
| Capability evidence timing | Consistent across plan §4 and §9 and spec §5, §6, D1–D3 and §11. Two stale sentences are listed under hardening. |

## Same packet, read-only, at most high

These are consistent across both documents.
- **Same packet:** identical decoded bytes with brief, profile instructions and answer contract hashed in, plus an allowlisted fixed envelope per transport.
- **Read-only:** an OS boundary for the four CLIs and no tool channel for the three APIs.
- **Effort:** all 14 profile and seat mappings are at or below `high`, and lower-than-authorized effort is also rejected.
- **Open ruling:** for GLM, Qwen and DeepSeek, effort evidence is the outbound request plus an endpoint contract. Plan §6 says a requested value alone proves nothing, so the owner should rule explicitly that this suffices.

## Due at a later named gate (not blockers)

- **Phase 1 spec approval:** the upstream pin, CLI artifact versions, named OpenRouter backends, auth methods, the concrete OS boundary and the request-trace mechanism per CLI. The draft route table does not yet carry these.
- **Phase 1 close:** offline projections and T5 probes.
- **Phase 2 gate:** deadlines and budgets.
- **Phase 3 activation:** T6 live evidence, caller inventory, exception tests and seven-seat rounds in both profiles.
- **Accepted risk:** seven-seat feasibility (for example Codex tool suppression and final-request trace) is proven only at Phase 3. This is intentional, but an early spike would reduce it.

## Lesser hardening

- **Hold record:** the gate hold has no record. The seat JSON has only `status` and `reason`, and the plan §5 acceptance rule does not say "round not held". A completed gate seat could be accepted from a held round.
- **Identity mismatch:** a different served model or backend is disclosure outside the grant, yet it is not an incident and leaves the pin enabled.
- **Advisory callers:** they have no path when any seat is unavailable. The exception covers gates only, while plan §8 requires a refactoring review per phase.
- **Oversized gate packet:** a packet too large for the gate seat leaves the gate pending with no exit. Name the re-scoping path.
- **Recovery terms:** define "started" as admission consumed, and say whether a preflight refusal consumes the grant.
- **Stale wording:**
  - Plan §1 says "actual route capabilities before Phase 1 starts".
  - Plan §2 sets Phase 2 budgets from "observed route latency" before live data exists.
  - The Qwen row says "backends" where the grant tuple holds one.
  - T3 expects `stale_subject` on pending seats where step 3 gives `round_halted`.
- **Smaller gaps:**
  - Plan §8 names Claude Code as the instrument without naming the driver.
  - Plan §5 lacks a per-caller exception-eligibility column.

VERDICT: REVISE
