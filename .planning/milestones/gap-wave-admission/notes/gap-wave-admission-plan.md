# Gap wave admission

Awaiting independent plan review. Claude Code exited 1 at its weekly usage limit before issuing a verdict. The retained run is in reviews/plan-r1. The owner gate is pending.

The phase owner can finish verification, register a gap plan and start its wave. Completion requires an observed successful successor wave after the real Verify route and a refusal when unrelated branch movement accompanies that same route.

## 0. Binding design rules

Phase 1 discharges the seven CONTRIBUTING.md rules in its spec. Preserve the existing approval, ancestry and audit checks for previously accepted waves.

## 1. Scope, sources and authority

Issue #129 describes dvtp 0.1.90. On e647dced the existing approved-plan integration fixture with a committed verification report returned WAVE_BLOCKED for wave 2. The owner chose the evidence lane. The separate ownership repair in 303aa99 admitted this milestone. Approval of that repair applies only to those mappings.

## 2. Contract proposal

Allow the active phase's verification report, append-only discussion log, and new search receipts bound to a newly approved gap plan at the inter-wave boundary. Apply the same rule when replaying that boundary. Existing callers and stored records retain their formats.

## 3. Dependencies and artifact homes

Reuse phase.state for committed inventories and plan approvals and components.index for receipt generation. Phase artifacts and review rounds live beside this plan. Product changes belong to phase_tool.py, tests/test_tools.py, the workflow reference and docs/phase.html.

## 4. Obligations and phases

| Source | Phase | Deliverable and acceptance |
|---|---|---|
| #129 reproduction and expected behavior | 1 | Exercise implemented → gaps_found → plan_approved → wave-start and subsequent replay. |
| phase_tool.py wave_boundary and wave_approved_plan_additions | 1 | Apply narrowly scoped exceptions to a proven plan addition. Keep unrelated movement blocked. |
| wave-adoption/002-verification.md, open questions | 1 | Keep retrospective wave adoption behavior intact. |
| CONTRIBUTING.md, standing design rules | 1 | Regression tests, user-facing documentation, generated plugins and refreshed index. |
| .devtools/project.md, workflow and gates | 1 and close | Record private token capture, reviews, gate exits and any residual. |

## 5. Documentation and delivery

Describe the boundary in the implementation reference and the public phase page. Rebuild and bump once for the authored skill change. Check the generated dvtp copy and sync delivery.

## 6. Risks and controls

Test with a custom receipt directory and with default settings. Use committed evidence at the compared revisions so later changes cannot alter replay. Reject overwritten receipts, log rewrites, foreign phase artifacts and product edits.

## 7. Exclusions

The scope excludes override flags, legacy wave adoption changes and changes to review or receipt formats.

## 8. Execution and review

Use the released dvtm workflow. One independent Claude Code review of the plan precedes the owner gate. Phase 1 needs a spec ruling, red regression, focused verification, independent diff review, refactoring review and phase record. Close needs a question sweep, independent review and close record. Use the project close CI routing. Budget two plan review rounds before applying the review-convergence stop rules.

## 9. Verification

Phase 1 runs the new cases and existing wave/replan tests in tests/test_tools.py, the generated plugin check and the strict component index check. Use the pinned GND dependency. Retain the exact commands and exits. Refresh ownership evidence for edited governed source at its final digest and submit it for independent review before any dependent workflow start.

## 10. Owner decisions

Plan and phase spec await owner rulings. Use the phase spec for decision D1. The owner controls commit and publication.
