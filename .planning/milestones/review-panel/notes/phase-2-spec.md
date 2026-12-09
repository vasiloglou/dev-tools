# Phase 2 spec — Panel profiles, scheduling and synthesis

Status: delegated approval (auto=true), 2026-12-07. Phase 1 is closed at aa4b60fb134b24198c93cf956721a04b446c4138. Scope is bounded local scheduling, evidence validation and the shared skill. No live calls or publication are part of this phase.

## Provenance and obligations

Derived from the approved [milestone plan](review-panel-plan.md), §§2, 4 and 9, and the Phase 1 packet and admission contracts. P2-A requires both profiles to schedule all seven seats from one frozen packet with bounded concurrency and one attempt each. P2-B requires evidence-backed agreement, explicit dispute, lone findings, no findings and unresolved grouping. P2-C requires durable partial outputs and an explicit insufficient-review state below three completed seats. The existing phase and PR gate integrations are Phase 3 obligations.

## Proposed implementation interface

Extend the canonical review helper and publish a read-only phase-workflow skill in both generated plugins. Search and reuse the Phase 1 coordinator, freeze and review entry points and the existing review evidence functions. Test the coordinator integration with synthetic transports. Use the admitted seven-seat roster and unique round ID, refuse duplicate or foreign seats, and keep an existing record intact when a fresh authorization is needed. Schedule at most three active seats. For a governing review, start the gate-bearing seat in the first group. On deadline, stale subject or control incident, stop scheduling where required and record all remaining outcomes. Per-seat timeouts remain short for Light and longer for Full. Do not infer evidence from refusals, timeouts, silence or unverified outputs.

Define a proposed evidence input for synthesized clusters with source seat, immutable answer digest, verbatim excerpt, optional file location, and an explicit relation of support or refutation. The driving assistant proposes cluster membership. Validate source membership, excerpt, relation and optional location against recorded eligible answers and the frozen packet. A report derives the existing labels `agreed`, `contested`, and `single-reviewer` from evidence and keeps ambiguous clusters unresolved. A result with fewer than three completed seats keeps individual findings and reports insufficient coverage.

## Acceptance corpus to finalize after Phase 1

| Case | Observable expectation |
|---|---|
| Both profiles, one complete synthetic round each | Seven distinct admissions receive the same bytes. Peak active count is at most three. Each seat starts once. |
| Gate-bearing seat with a failing advisory transport | Gate-bearing seat is scheduled in the first group. Ordinary failure retains other evidence. |
| Hold, interruption or deadline | No later forbidden work starts. Every pending seat gets a terminal reason and no unsupported gate evidence is emitted. |
| Matching evidence from two eligible seats | One agreed finding, with independently attributable sources. |
| Explicit conflicting evidence | Contested, with both positions quoted. Silence produces no dissent. |
| Lone, empty and unresolved results | Lone claim stays visible, empty result is valid, and ambiguous grouping stays unasserted. |
| Forged digest, excerpt or seat | Validator refuses the claim. Prior report remains intact. |
| Two valid results and five failed | Completed denominator is two of seven and coverage is insufficient. |
| Repeated round ID | Refuses replay and preserves original outcomes. |

## Verification and gate

Use a frozen corpus with a separate answer key, focused panel tests, existing review-tool tests, generated-plugin and index checks, and the project's reachability gate. Apply the existing standing design rules to each touched surface. Bind the final spec and phase anchor before implementing. Independent review must use a separately authorized packet and tools disabled at high or lower.

### Refined acceptance inputs

Proposed dispatcher signature is `run_panel_round(packet, result, *, timeouts, gate_seat=None)`, with Phase 1 admissions produced by the authorized coordinator rather than reconstructed from the packet. Use monotonic deadlines, at most three active slots, first placement for a gate-bearing seat, and one result per admission. A safety stop prevents new launches and allows only bounded cleanup of started operations. Overall expiry cancels pending seats and leaves incomplete evidence ineligible. Set separate total and per-seat deadlines under the Phase 2 delegated gate.

The normalized evidence input uses a list of proposed clusters. Each cluster has a stable identifier, its described claim, explicit support or refutation citations, and a flag for unresolved grouping. Every citation gives a completed seat, exact answer digest, verbatim excerpt and stance. Reject empty or fabricated citations and cross-round or cross-seat references. Derive status and counts from validated evidence, not model-supplied labels. The independent reviewer corpus will exercise disagreement, silence, legitimate empty findings, partial results and duplicate identities. No synthesis call is implicit.

## Gate decisions

Use three workers maximum. Light uses 60 seconds per seat and 150 seconds overall. Full uses 120 seconds per seat and 300 seconds overall. One scheduled launch per seat with no fallback. Overall deadline stops pending dispatch. Cluster records require verbatim source quotes matched to completed seat answers and explicit support/refutation labels. Ordinary caller wiring remains Phase 3. Phase 2 verification uses only fixture transports. Independent review is limited to affected source and test diffs at high with tools disabled.
