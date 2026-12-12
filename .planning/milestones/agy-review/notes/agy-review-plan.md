# Use Antigravity CLI for independent reviews

Draft, 2026-12-11. One phase. Close when the explicit review route and both panel recipes use agy, all selected gates exit 0, all findings have a disposition and independent close review and the close ruling are recorded.

## 0. Binding design rules

Preserve the independent review boundary, verify the selected model and reject incomplete evidence. Follow the seven standing rules in the project policy. Keep the old reports readable.

## 1. Scope, sources and authority

The owner requested “use agy cli instead of gemini” and “replace it everywhere” and selected both lanes. The fast lane owns coding and hand-offs. This milestone owns the reviewer, whose existing route refuses the requested model. Baseline fa7dc5308443bc88264c4c340465f0d3b8dc01c7. Admission 58eeace62b529e4f9f6290044bd3ad0801cc9596172c6743d69a33af557ac1c2.

| Source | Obligation | Owner and evidence |
|---|---|---|
| skills/milestone/process-phase/scripts/review_tool.py, packet_review and status | Preserve digest binding, credentials, isolation and verdict checks | Phase 1, focused packet tests |
| review-panel/007-close.md, Boundary and residuals | Prior qualification belongs to specific bytes and routes. No transferred trust | Phase 1, pin and quota tests |
| review-panel/008-close.md, Gate output | Preserve independent timeout and earlier outcomes | Phase 1, panel regression tests |
| agy 1.5.29 help, models and observed stream | Neon High, stream identity and result binding | Phase 1, transcript cases |
| .devtools/project.md, Gates | Both plugin copies, index, website and release | Phase 1, §9 |

## 2. Contract

Select agy explicitly. Keep automatic selection of the other harness unchanged. Use gemini-4-neon-high, the supported model slug, with high effort. A fresh CLI session gets only the frozen packet. Verify the stream identity and final verdict and refuse tool calls. Fail closed on ambiguity, old configuration or stale panel pins. Do not execute the retired CLI or silently route a failure to another model.

## 3. Dependencies and artifacts

One phase follows local fast-lane commits ca3833c4 and 80038b8b on 365052c6. The earlier baseline above identifies the draft. Both plugin variants share review.rounds. Bump from the local 0.1.93. Keep the plan, spec, reviews and redacted evidence here. Keep raw private streams outside Git. A new admission and the plan and spec rulings precede implementation.

## 4. Phase 1 · Replace the review transport

Update the explicit reviewer and its project settings, the panel driver and its recipes, tests and shared guidance. Verify accepted and refused packets, both profiles, stable identities for the other seats, historical status and removal of active Gemini CLI selection. Record the actual version of the generated plugins and the review boundary.

## 5. Documentation and compatibility

Update the review helper reference, review-panel skill and docs/phase.html. Document the settings migration. Preserve historical records and real Gemini model identifiers. A changed recipe requires fresh qualification before panel use.

## 6. Risks and controls

An init event proves the CLI selected a model. It cannot attest to an upstream provider's internal routing. Check the exact slug, single session, expected events and one successful terminal result. Deny file, network tool, command and MCP actions. Keep credentials out of the packet. Reject output from an unexpected tool or second session. Test wrong identity, stale config, invalid output and changed bytes.

## 7. Out of scope

No live panel qualification, production activation, historical rewrite, new provider account, release publication or expansion of review authority.

## 8. Execution and review

Use released dvtm, measured implementation with a private controller, phase readiness, reachability, approved spec, focused tests, independent diff review, refactoring review and numbered record. Review the plan and close independently. The owner selected agy. Bootstrap every plan, diff and close round with the released 0.1.91 brief and bound_packet. Use a separate agy process from scratch for transport, never the branch implementation or released --reviewer agy (unsupported). Send only PACKET_RULES, the frozen packet and review instructions. Bind the original result to both brief digests, prompt and stream hashes in run.json. Reject drift and record the word-for-word verdict. Use the released status and findings ledger. No branch code judges itself. Stop if more than half the findings attack the previous repair or if same-seat counts are flat or rising for two consecutive rounds while severity falls. Stop at three completed rounds per artifact or earlier under the released convergence rules. No paid fallback. Close includes residuals and a question sweep.

## 9. Verification

Phase 1 requires exit 0 for the direct review tests, settings and attribution consumers, generated plugins, strict and changed index, staged and range checks, release status inspection, recorded live stream replay and reachability in the [spec](phase-1-spec.md). No previous campaign counts as qualification. Recheck affected commands after repairs. Full CI runs on merge of the numbered close record per project policy.

## 10. Decisions

Confirm the model, migration behavior, independent review limits and compatibility boundary in the plan ruling. Keep live panel requalification separate.
