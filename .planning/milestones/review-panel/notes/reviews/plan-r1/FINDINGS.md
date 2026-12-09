# Findings ledger — plan-r1

Claude Code reported `REVISE` for the two digests recorded in [BRIEF.md](BRIEF.md). The checks below concern omissions and conflicts in the reviewed text. They establish no production route behavior. The exact round-one [plan](reviewed/review-panel-plan.md) and [spec](reviewed/phase-1-spec.md) are retained here. The owner authorized the round. The plan gate is pending.

| ID | Finding | Reproduced against the drafts | Class | Disposition | Notes |
|---|---|---|---|---|---|
| B1 | Route admission criteria need exact controls | Yes | Blocking | Open | Phase 1 §6 defers effective effort values and identity evidence to upstream. Pin the approved provider commit and specify native settings, isolation, identity proof and size bound per seat. Unknown effort must preclude completion. |
| B2 | Fixture dispatch does not prove CLI read-only isolation | Yes | Blocking | Open | T5 checks fixtures and T6 calls for live evidence without specifying how to demonstrate denial. Require deterministic canary tests against each real runtime boundary and require observable tool/config controls. |
| B3 | Provider-specific envelopes could add review context | Yes | Blocking | Open | Plan §0 and spec §6 allow different transports without a content allowlist or a decoded-content test. Define allowed metadata and fixed instructions and test that host-derived context is absent. |
| B4 | Existing gate rules lack a concrete panel mapping | Yes | Blocking | Open | Plan §5 names callers but omits the gate-bearing seat, failure rule and dedup verdict source. The current dedup helper returns one independent reviewer and validates a structured verdict. Specify each mapping, including the required profile and whether the driver's seat counts for each purpose. |
| B5 | A failed route stalls dependent phases under the current exit criteria | Yes | Blocking | Open | Plan §4 requires seven for close and spec §5 requires seven for Phase 1 close. The barrier is coherent if intentional, but the draft has no ruling on beginning dependent fixture work while live evidence is pending or re-pinning an unavailable model. Keep the seven-seat close requirement unless the owner changes it. |
| B6 | Terminal outcomes lack a complete truth table | Yes | Blocking | Open | Spec §6 lists outcomes and names answer-shape checks without defining that shape or a status for interruption. The plan says to compare identity when available and the spec requires known identity for completion. Specify accepted evidence and one status per failure case. |
| L1 | Profile effort selection is underspecified | Yes | Hardening | Open | Define deterministic selection and exercise both profiles against the route matrix. |
| L2 | Authorization can survive a transport change or be replayed | Yes | Hardening | Open | Bind it to one round and to the resolved recipient tuple for each seat. |
| L3 | Whole-panel preflight timing is ambiguous | Yes | Hardening | Open | Decide which failures prevent any send and which permit a partial result under the caller's authorization. |
| L4 | Packet budgets and coverage when narrowing are underspecified | Yes | Completeness | Open | Use explicit byte bounds and require coverage accounting when a gate permits a narrowed review. |
| L5 | Packet-only review can omit necessary context | Yes | Hardening | Open | Define per-caller context allowlists and test a seeded finding that needs an approved file outside the diff. |
| L6 | Synthesis fixture counts disagree | Yes | Completeness | Open | P2-B lists five cases and §9 says four. Require checkable raw evidence for claims, including uncertain matches. |
| L7 | Content and drift admission rules lack exact definitions | Yes | Hardening | Open | Name rejection rules and stable reasons for unsafe input and stale subjects. |
| L8 | Proposed seat result omits evidence fields | Yes | Completeness | Open | State the wire shape for route, profile, identity, isolation and raw-answer reference. |
| L9 | Some test commands and assertions are underspecified | Yes | Completeness | Open | Define a runnable T6 driver, narrow T7 to runner behavior, and name the T10 index gate. |
| L10 | Authentication under isolated config is unproven | Yes | Hardening | Open | Specify how approved auth reaches each real route and test launch from both supported driving hosts. |
| L11 | Provenance references omit two sections and sizing needs review | Partial | Completeness | Open | Spec §2 omits cited plan §§6 and 8. The size estimate is provisional and cannot be reproduced before the isolation approach is pinned. |

## Proposed repairs sent for round 2

| Finding | Changes in the revised drafts |
|---|---|
| B1 | Phase 1 §6 adds an exact effort and launch matrix, required non-self-reported evidence, common byte bound and a pre-approval capability record. |
| B2 | Phase 1 §§6 and 8 add real-wrapper probes with positive controls and a mandatory no-skip gate, plus separate live inventory evidence. |
| B3 | Phase 1 §6 defines the model-visible packet, envelope allowlist and final-request projection checks. |
| B4 | Plan §5 specifies which seat and profile satisfy each caller, which verdict reaches the duplication checker and what happens when required evidence is missing. |
| B5 | Plan §§4 and 10 define offline progress, live activation and close gates, and the re-pin process. |
| B6 | Phase 1 §6 defines answer shape, completion evidence, stable terminal outcomes and an ordered failure mapping. |
