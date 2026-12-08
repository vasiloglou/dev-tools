# Plan gate review: review-panel plan and Phase 1 spec

The design is close, but five defects need fixing before the plan gate; none of them is merely evidence owed later at the Phase 1 owner gate. I reviewed only the text of the two drafts, ran nothing, and did not check the CLI flags against real clients.

## Blockers

**B1. The answer contract hard-codes one verdict vocabulary** (spec §6, paragraph after the seat-result JSON; T7; plan §5 table)
- **Defect:** Non-dedup answers must end with `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`. Plan §5 promises each caller its existing verdict verbatim, and neither draft shows that plan, spec, phase, close and advisory callers use those tokens.
- **Evidence:** This plan-gate request itself asks for READY or REVISE, which the spec would classify as `answer_invalid` (this comes from the request, not the drafts).
- **Also unspecified:** how the runner knows whether the text or dedup-JSON form applies, and what "exactly one final verdict line" means when an answer quotes the token.
- **Fix:** Have the caller declare the answer form and allowed verdict tokens in the brief, hashed into `FrozenPacket`. Validate only the last non-blank line against that set, and add T7 fixtures per caller vocabulary, including advisory reviews with no verdict.

**B2. The 16,384-byte bound makes migrated gates unpassable** (spec §6 "Proposed route admission"; plan §2 last paragraph, §5)
- **Defect:** Oversized gate inputs stay pending until a coverage-rule adapter exists, and no phase delivers one. Once a caller selects the panel, the legacy path is gone, and the bound may only be amended downward.
- **Evidence:** By my estimate (not measured), these two drafts together exceed the bound, so the plan-review caller would stall on its own milestone's inputs.
- **Fix:** Do one of three things: set the bound from measured route limits, put the coverage adapter in Phase 2 or 3 with exit criteria, or define an explicit, recorded fallback to the single-reviewer path for oversized gate inputs.

**B3. No operating rule for an unavailable seat after activation** (plan §2 "Local refusal prevents all initial sends", §4, §5, D5; spec §6 validation order step 2 and recovery paragraph)
- **Defect:** One seat failing local preflight, or a pin disabled after a boundary or effort event, refuses all seven seats, including a healthy gate-bearing seat. The same seat failing after launch does not block the gate.
- **Gap:** D5 covers only milestone close. Nothing says whether this all-or-nothing behavior is intended in operation, who re-enables a disabled pin, or whether a failed gate seat can be re-attempted alone.
- **Fix:** State the rule as an owner decision. If a reduced roster is allowed, add a terminal outcome such as `refused` / `seat_disabled` that never counts as completed or toward close. Name the re-enable authority and the rerun scope.

**B4. The outcome table has holes** (spec §6 outcome table, recovery paragraph, validation order)
- **Missing evidence:** Missing or mismatched isolation evidence, tool inventory or final-request projection matches no row. `boundary_violation` needs a tool request or proof of bypass, so such a seat is neither `completed` nor failed.
- **Halted seats:** Seats never launched because another seat's violation stopped the round have no status. Neither do admitted-but-unstarted seats after a crash.
- **Precedence:** The table puts `authorization_invalid` before `unsafe_input`, but validation order sanitizes and freezes before checking the grant. T2 asserts "the specific reason".
- **Effort:** Effort below the authorized level is not clearly covered by "contradictory".
- **Fix:** Add rows for `evidence_missing` and `round_halted`, align precedence with validation order, and treat any effort that differs from the authorized tuple as `effort_unverified`.

**B5. The capability record is due before it can exist** (spec §2, §6 paragraph after the route table, §11; plan D3, §4)
- **Defect:** The record is required before the Phase 1 owner gate, which precedes implementation. It includes the host boundary implementation, generated argv and config, the request observation method and a measured packet bound.
- **Why circular:** Those come from implementation, T5, or live calls that D4 and T6 authorize later, possibly in Phase 3.
- **Related ambiguity:** Plan §4 lets Phase 1 close while a route's "Phase 1 criterion" stays open, and "its phase gate pending" does not say whose gate.
- **Fix:** Split the record into declared fields (due at spec approval), offline-measured fields (due at Phase 1 close) and live-measured fields (due before activation). State which gate each blocks.

## Lesser issues

- **No egress probe** (spec §6 runtime isolation; T5): the boundary promises a network allowlist, but probes cover only read, write and exec. Add a deterministic denial against a local canary listener.
- **Serving backend not bound** (spec §6 helper surface; plan §0): the authorization tuple and seat record omit the OpenRouter serving backend, which is the real destination. Add it to both.
- **T1 offline meaning for CLI seats** (spec §6 last isolation bullet; T1): say what "final request projection" is offline, and define what makes a trace "qualified" or "trusted". Otherwise P1-A can pass on stdin equality alone.
- **No-skip boundary command** (spec §5, §8): the goal says the focused gate includes the probes, but T5 lets it skip them. Give the exact no-skip invocation.
- **Probe-to-launch binding:** require a launcher and policy digest in both the probe evidence and each seat's `isolation_evidence`, and compare them.
- **Delivery channel** (route table): stdin or argument is unspecified for Claude, Kimi and Gemini. Also say whether the fixed integration prompt is shared or per seat, and pin its digest.
- **"Required seat" collision** (outcome table row 6 against plan §5): rename one of the two uses.
- **Packet-only gate reviews** (plan §5, §10): the reviewer loses checkout access and the driver curates the context. Record this as an explicit owner decision.
- **Synthesis actor** (plan §2): with no synthesis call, name who groups claims and confirm that the validator is deterministic.

## Evidence properly deferred to the Phase 1 owner gate

These are not design defects:
- whether the listed flags and settings exist and suppress tools;
- whether each client exposes effort and serving-model evidence;
- whether backends honor the effort cap;
- which boundary mechanism each platform uses;
- whether authentication works under isolation;
- the upstream pin.

The spec labels these as targets and refuses routes that fail them.

## Topic summary

| Topic | Status |
|---|---|
| 1. Bounded effort and model evidence | Adequate as a proposal: exact 14-cell matrix, T4 and per-route evidence. Lesser fixes only. |
| 2. Deterministic real-CLI isolation tests | Mostly adequate. Add the egress probe and the no-skip command. |
| 3. Identical model-visible content | Rule and envelope allowlist are adequate. Clarify T1 offline semantics. |
| 4. Compatibility with caller gates | Not adequate (B1, B2). |
| 5. Unavailable seats and dependency progression | Not adequate (B3, B5). |
| 6. Unambiguous outcomes and validation | Not adequate (B4, and the verdict part of B1). |

VERDICT: REVISE
