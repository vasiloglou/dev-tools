# Phase 5 admission design draft

Phase 4 closure is the implementation prerequisite. This draft does not authorize entry or change Gate E.

## Entry surfaces

- Invoke one shared check before workflow writes in the milestone planner, direct milestone phase, milestone coordinator, and dvtp setup, init, and phase-advance entry points. Keep orchestration and direct starts on the same admission implementation.
- Guard pre-existing resumed phase state at its first governed transition. Existing state is evidence of an earlier start, not proof of a current ontology.
- Deliver the same bootstrap, status, repair and cancellation behavior through both plugins and synced projects. Detect missing or incompatible prior artifacts locally and preserve the pending request.

## Verification design

Bind the accepted snapshot, catalogue and effective scope to a repository identity, immutable Git source inputs and tool/contract identity. Derive the census from tracked Git inputs separately from the exporter. Refuse omissions, incomplete governed component coverage, stale reviews or source evidence, and an empty accepted model over populated source. Bind review authority to an owner-controlled identity policy independent of the mapping author. Reconciliation from Phase 4 remains the source of mapping and locator verification.

Make publication and the requested transition atomic under a per-repository start lock. Continue a recorded pending request only when its original action and target match. Check for the persisted end state before resuming an interrupted request. Recovery and cancellation must not create start artifacts. A verified receipt is rechecked against current input identities before starting.

Freeze the Gate E fixture table before implementation. Exercise both delivery modes, historical upgrades, independent census and reviewer absence, interrupted and concurrent runs, a cold populated bootstrap and a zero-source bootstrap, plus the required warm and incremental timings. Use the existing component delivery and Git selected-view infrastructure. Do not infer admission from the mechanical Gate D fixture result.

## Delegated scope and frozen fixture key

2026-12-08. Owner directed continuation after accepting the Gate D residuals. Auto=true applies. Phase 4 base b3764f7. Approval scope is implemented admission, recovery, distribution, start wiring and focused verification. Publication remains separate.

| Fixture | Census and starting condition | Invocation coverage | Expected | Starts |
|---|---|---|---|---:|
| E1 | Governed Python module with reviewed ownership, no receipt | New milestone, direct and orchestrated starts, manual and auto, plugin and synced | Build and verify, then admit | 1 per operation ID |
| E2 | Same inputs, current receipt | All E1 entry shapes | Same receipt, idempotent duplicate | 1 total for a duplicate |
| E3 | Tracked out-of-scope or unowned file, missing signature, wrong reviewer, or stale source | New start in each delivery and mode | Pending, previous good state retained | 0 |
| E4 | True zero-source census under explicit exclusions | New start in both delivery modes | Verified zero-source receipt | 1 |
| E5 | Mixed and non-Python-only source | New start and repair | Accept only with complete reviewed manual coverage | 1 after verification |
| E6 | Cancellation, repeat, interruption before start publication and after publication | Status, cancel, explicit resume | Recover same operation, cancel pending or admit once | 0 or 1 |
| E7 | New installation or tool identity change, foreign receipt and stale input | Existing current and pending starts | Rebuild or preserve pending, never rely on foreign or stale proof | 0 until verified |
| E8 | Populated fresh and upgraded adopters | First admission, then 5 warm checks and incremental repair | Observe required source coverage, timing and owner budget | 1 after verification |

The repository-local verifier consumes a committed owner policy and peer review signatures over the policy and mapping-ruling bytes. A role is authorized only for its listed author identities and independent harness or human identity. The Git-tracked source inventory is classified independently of the structural exporter. Receipts and requests live in a writable local Git administration directory. State changes are serialized. Project files are untouched while pending. Existing bare legacy phase tools remain available to unconfigured callers under the explicit pre-upgrade transition contract. Delivered new-start skills invoke the shared admission command before writing start artifacts. A configured bare phase tool uses the same command.

Phase records, production runtime timing and the rollout gate use the commands and coverage actually observed, including any gaps. New scripts require focused adopter tests, synced and plugin copies, strict index evidence, an independent review, and the existing doc site.
