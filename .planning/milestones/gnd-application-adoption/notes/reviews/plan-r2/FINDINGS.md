# Adoption plan review · Findings ledger

Gemini requested changes on 2026-12-14. Antigravity returned `gemini-4-neon-high` at high effort. The owner selected this provider for both plan reviews after Claude reached its weekly limit. The first attempt produced no opinion. This is the first substantive review of these bytes.

[Plan](../../gnd-application-adoption-plan.md) SHA-256 `5b84e6ca0cb7c1afa3b86f1a0389a7939fb723619cabe7d2a9b8da58ed8ffbc6` · [Brief](BRIEF.md) · [Review](review.md) · [Run](run.json)

The IDs match Gemini’s numbered findings. Codex checked the claims by inspection at `22393e38` and assigned the classes and dispositions. Two of seven findings block the plan. The separate dependency on the extension close still applies.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Approval timing conflicts with the extension prerequisite | no | completeness | rejected | — | Lines 3, 27, 39 and 103 permit one sequence. Close and integrate extension, reconcile residuals, refresh and review the plan, obtain its ruling, then rule on the spec. The earlier deadline satisfies both. Today's review grants no approval. |
| 2 | Repeat routing, partial adoption and candidate application | yes | blocking | open | — | Lines 32–35, 49 and 63 lack a decisive test for a complete existing model versus partial adoption and for what a repeat request may do. The plan inherits diff checks, but leaves the exact authorized transfer unclear. Specify a no-write repeat outcome, evidence for each route and verification on the applied target. |
| 3 | Denial output and two failed conditions | yes | hardening | open | — | The proposed host emits a denial on stdout. Line 49 already gives overdue precedence, so the expected answer is clear. The old new-app rule is scoped to another workflow. Define the adapter boundary explicitly and test both failures together without relying on report order. No denied effect may be emitted. |
| 4 | The reservation change has no established evolution path | yes | blocking | open | — | Lines 35 and 49 depend on changing the decision in phase 2. Editing the existing operation via the pinned evolve route exits 18. Select a supported route, prove the caller uses it and bind the new artifacts separately from the original recovery evidence. |
| 5 | Codex explicit invocation | yes | hardening | deferred | — | The extension milestone owns delivery. Resolve [extension finding 1](../../../../gnd-application-extension/notes/reviews/plan-r2/FINDINGS.md) there. At adoption plan refresh require the landed policy to survive A4 in both plugins and sync. |
| 6 | Unresolved control ownership | yes | completeness | deferred | — | At the adoption plan refresh align line 25 with lines 49 and 84. T6 checks the fixture comparison, A3 owns the change and A4 replays the unsupported case through each plugin. Preserve the native-only example and reference the extension provider evidence. |
| 7 | Reviewer selection after a driver switch | yes | hardening | open | — | Lines 72–74 could select Claude to review its own close. Apply project policy lines 84–88 based on the actual driver. The owner selected Gemini for this review only. |

## Driver verification

- An explicit first-adoption request against a complete previously adopted target can trigger both the modeled-target route and the conflict rule. Distinguish identifying extension as applicable from being authorized to modify the existing model. Compare the full target before and after a repeat and a partial case separately.
- For `{"id":"L7","overdue":true,"reserved":true}`, L2 and the phase 2 preservation rule require exit 1 and the existing overdue message. Preserve that message independently of any hypothetical transition effect. Check a reservation-only denial separately.
- The [pinned operations gate](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/src/gnd/evolve/service.py#L788-L871) refuses an in-place change to `renew_loan`. One possible route is a new operation and an explicit caller change, subject to the additive restrictions. Demonstrate exactly one changed decision across the four rows. Keep the [recovery bundle](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/src/gnd/skills/gnd-model-from-code/references/recovery-contract.md) bound to the frozen source. Its verification table supports the proposed mismatch and missing-file exits of 3 and 66. No application execution or CI was part of this review.
