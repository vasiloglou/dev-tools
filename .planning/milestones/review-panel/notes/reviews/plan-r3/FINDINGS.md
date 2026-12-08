# Findings ledger — plan-r3

Claude Fable 5.2 returned `REVISE` at `high`. [The brief](BRIEF.md) binds this review to the preserved round-three [plan](reviewed/review-panel-plan.md) and [spec](reviewed/phase-1-spec.md). [The full review](review.md) acknowledges that it assessed only the two drafts. The plan gate remains pending.

| ID | Finding | Reproduced against the drafts | Class | Disposition | Notes |
|---|---|---|---|---|---|
| B1 | Synthetic live qualification lacks a way to launch an offline-verified or disabled seat | Yes | Blocking | Open | Spec §6 preflight rejects missing live capacity and disabled pins. T6 must establish capacity, and plan §5 requires requalification before re-enabling. Give only a sealed synthetic fixture its own narrowly approved admission path. Retain all effort, boundary, identity and disclosure checks, and exclude these results from project reviews and quorum. |
| B2 | Mid-round ordinary seat outage conflicts with unconditional halt on recheck failure | Yes | Blocking | Open | Spec §6 step 3 halts pending seats on any pre-launch recheck failure. Its `round_halted` row is narrower and plan §5 preserves ordinary advisory-outage behavior. Separate ordinary unavailability from subject drift and control incidents, and test continuation when the gate-bearing seat has not yet launched. |

The review also requests a durable round-hold record, treating actual model/backend mismatches as incidents, clarifying advisory and oversize recovery paths, and tightening recovery and exception wording. It accepts the caller answer contracts, shared packet, read-only boundary, effort mappings and evidence staging as design proposals. See the full review for the hardening items and their locations.

## Repairs submitted in round 4

| Finding | Draft change |
|---|---|
| B1 | Spec §6 defines a single-use synthetic qualification grant, route states and purpose-specific admission and evidence rules. A qualified seat establishes capacity for normal preflight. A disabled seat stays disabled after requalification until the owner re-enables it. T2 and T6 test both directions of grant misuse and distinguish qualification from seven-seat verification. |
| B2 | Plan §5 and the spec's normative effect table distinguish initial refusal, seat-local outage after launch, stale subjects, interruption and control incidents. A durable hold blocks even previously completed gate evidence. T3 and T8 map recheck, launch, halt and gate results to the same policy. |
