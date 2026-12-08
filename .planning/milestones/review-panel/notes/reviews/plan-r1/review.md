**Overall:** the plan's structure is sound, with coherent phases, explicit authority boundaries and failed seats kept separate from disagreement. It is not ready because six gaps leave the seven-seat, read-only, identical-input and gate-preservation requirements unprovable as written.

## Blockers

**B1. The route capability table has nothing concrete to approve.** (`phase-1-spec.md` §6 "Proposed route admission", §7 D1, §11; `review-panel-plan.md` §10 D3)
- **Failure:** Every row defers to "verified" or "reviewed upstream" evidence, with no flags, native effort values or mechanism. The owner approves targets, the implementer picks tiers, and a route whose native scale runs above `high` or has no effort control is admitted. The spec also allows `effort: null` without barring `completed`.
- **Fix:** After the upstream pin, reissue the spec under a new digest. Each route needs its exact invocation or API parameters, native effort value per profile, ceiling basis, isolation mechanism, identity source and size bound. State that unknown effort cannot be `completed`, and re-review those bytes.

**B2. The read-only tests cannot prove real CLI behavior.** (`phase-1-spec.md` §8 T5–T6; `review-panel-plan.md` §6 row 1)
- **Failure:** T5 runs against fixtures, so it only proves how the runner builds the invocation. T6 records an "established isolation control" but has no adversarial probe. A live model that declines to try a read looks the same as a denied read.
- **Fix:** Add a case per executable adapter that runs the real isolation wrapper with a deterministic non-model probe for canary read, out-of-scratch write and subprocess launch. In T6, capture each CLI's own reported tool, MCP and hook inventory. Classify "model did not attempt" as inconclusive.

**B3. "Identical input" stops at the packet.** (`review-panel-plan.md` §0 rule 1; `phase-1-spec.md` §6 route table and step 3, §8 T1)
- **Failure:** "Transport envelopes may vary" is unbounded. The spec itself says Claude Code can inherit plugins, MCP, hooks and repo context. A CLI seat can therefore receive host-derived instructions or working-directory context the API seats never see, and T1's fakes pass anyway.
- **Fix:** Define an envelope allowlist: authentication, the fixed harness prompt, and pinned sampling and effort parameters. Forbid host-derived content, run from an empty working directory with an isolated config home, and assert in T1 that the decoded content equals `payload`. Verify absence of extra context live in T6.

**B4. No rule says how a seven-seat result satisfies an existing gate.** (`review-panel-plan.md` §2, §5, §10 D1–D2, §4 P3-A)
- **Failure 1:** The summary is advisory and D2 says quorum cannot replace a "required reviewer", but no seat is named as that reviewer. If the different-harness seat times out while four others complete, the caller either blocks after spending seven calls or passes wrongly.
- **Failure 2:** `check --dedup` consumes one verdict, and nothing derives it from seven answers.
- **Failure 3:** `light` as the default would put a concise, medium-effort review behind a gate that today gets a full one.
- **Fix:** Add a per-caller table to §5 covering the gate-bearing seats, mandatory profile, verdict derivation and behavior when a required seat is not `completed`. It should also say whether the seat sharing the driver's harness counts toward `agreed` and quorum. Make this a P3-A criterion.

**B5. The seven-success criterion is contradictory and has no fallback.** (`review-panel-plan.md` intro, §4 final paragraph, §10 D3; `phase-1-spec.md` §5, §7 D2, §8 T6)
- **Failure:** An unverified route is called a "named residual", yet it also prevents close. Phase 1 cannot close without live evidence for all seven. One CLI with no qualifying isolation mode, or one retired pinned model, stalls Phases 2 and 3 indefinitely.
- **Fix:** Add an owner decision stating whether Phase 2 may start once fixtures are complete but live evidence is not. It should also say whether close with fewer than seven is allowed, and how an owner-approved route re-pin works.

**B6. `completed` is not decidable.** (`phase-1-spec.md` §5, §6 seat result, §8 T7–T8; `review-panel-plan.md` §4 P1-C, §6 row 2)
- **Failure 1:** "Schema checks" and "answer shape" are cited, but no answer schema exists.
- **Failure 2:** The plan says compare identity "when available", while the spec says unknown identity can never complete. A CLI that emits no model identifier is permanently invalid, or an implementer quietly accepts the requested model as proof.
- **Failure 3:** Interruption has no status value, and T7 allows "`invalid_response` or `refused`" without saying which applies.
- **Fix:** Define the minimal answer shape, including truncation. Set accepted identity evidence per route. Add a table mapping each condition to one status and reason code.

## Lesser issues

1. **Profile-to-effort resolution has no owner.** (plan §2 profiles; spec §6 signature, §9, T4) "Prefer `medium`" is not testable. The helper takes `profile`, but profiles are out of Phase 1 scope. Fix: state a deterministic selection rule and test both profiles across all seven routes in T4.
2. **Authorization can be replayed and binds names, not routes.** (spec §6 `PanelAuthorization`; plan §0 rule 4, §6 last row) One grant could launch repeated rounds, or survive a settings change to a seat's endpoint. Fix: bind a round identifier and the resolved transport, endpoint and model per seat, and add replay and route-change refusals to T2.
3. **Preflight scope is ambiguous.** (plan §2 "stops before transmission"; spec §6 step 2) Early seats can receive the packet before a later seat's refusal makes seven impossible. Fix: preflight all seven before any send, then recheck each seat.
4. **Size bounds are undefined.** (plan §2; spec §6 step 1, T2) No unit is given, and "too large for any" is ambiguous. Narrowed scope may not cover a gate's pinned diff. Fix: use byte bounds in settings with the minimum governing, and require recorded coverage across rounds for gate callers.
5. **Packet-only review loses checkout context.** (plan §5; spec §6 design row 2) Callers with checkout access today may miss defects outside the diff. Fix: set a context allowlist per caller and add a seeded out-of-diff fixture to P3-A.
6. **Synthesis is inconsistent.** (plan §2, §4 P2-B, §9) There are five fixture outcomes against "four" in §9, "unresolved evidence" has no label, and assistant-resolved matching is untestable. Fix: align the counts and scope tests to validating a synthesis against raw answers.
7. **Admission terms are undefined.** (spec §6 steps 1–2, T2–T3) "Disallowed content" has no rule or test, and "brief fingerprint" and "known drift" are unexplained. Fix: define each, and add a secret or binary case and a named stale-subject reason.
8. **The seat record omits required evidence.** (spec §6 JSON; plan §0 rule 2, §2) Fix: add route, profile, identity evidence, isolation mechanism and the raw-answer reference.
9. **Some tests are not executable as written.** (spec §8 T6, T7, T10) T6 has no driver without a CLI. T7's "ignored instructions" cannot be asserted against fakes. T10's index gate is unnamed, and the plan reports stale index entries. Fix: name the commands, baseline the index, and reword T7 as "the runner never acts on packet or answer content".
10. **Host execution is not covered.** (plan §6, §4 P3-B; spec §6) Nothing says how an isolated CLI authenticates without inherited config, or whether seats launch from inside either host. Fix: add a risk row and a per-host test.
11. **Housekeeping.** (spec §2, §3, §10) Provenance cites plan §§0–4 and 9–10, but the obligations use §§6 and 8. The estimate of 150–250 source lines looks low against the T1–T9 matrix.

## Evidence limits

I read only the two documents. I did not see `.devtools/project.md`, `review_tool.py`, the review-providers worktree, the GND sources or any test file. Route capabilities, model identifiers, the upstream guarantees and the count of standing rules are therefore unverified. Feasibility findings point to missing proof in the documents, not to demonstrated impossibility. I ran no tools and saw no digest or authorization record.

VERDICT: REVISE
