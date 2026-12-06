# Auto workflow gates

Proposed December 6, 2026. One implementation phase. Plan review pending. Complete when the installed dvt-milestone coordinator and standalone milestone phase can carry one intake decision through close and resume, and the manual path still stops for owner rulings.

## 0. Binding design rules

Preserve evidence, independent review, exact-byte rulings and the distinction between an owner decision and delegated approval. Apply the seven project standing rules in the phase spec.

## 1. Scope, sources and authority

The owner chose workflow gates only, an upfront choice for external actions, Claude review and local milestone close. Baseline is merged 2ea1e2f. The owner delegated the workflow rulings of this milestone. No publication is included.

| Observed source | Obligation | Owner and gate |
|---|---|---|
| process-milestone, Invocation and authority | Carry the selected mode into each phase and across resume | Phase 1, nested and resumed examples |
| process-phase, steps 1–3 and commit | Disambiguate unconditional stops, optional delegation, coder updates and implementation go-ahead | Phase 1, direct and manual examples |
| process-phase review and delegation references | Resolve missing external authorization once, before affected work | Phase 1, omitted and required reviewer examples |
| docs/milestone.html and generated plugin | Explain what the owner sees and verify the delivered text | Phase 1, plugin build and focused checks |

## 2. Contract

An auto invocation takes one intake decision if external choices remain unresolved. Reuse explicit current authorization. Name the actions, instrument, scope and limits needed for this run, offer a local-only choice and record what was selected. After intake, make ordinary in-scope workflow decisions under delegation. Record them with the bytes they cover. Skip unselected optional actions. Report an unmet mandatory prerequisite without turning it into a repeated approval prompt. Preserve explicit revocation, front-end permissions and project restrictions.

## 3. Dependencies and homes

Use the existing milestone plan, spec and records for the intake decision and the existing process-phase review helper. Component search found the existing review tool. The component index review reported 65 leads, which do not establish defects. No new service or policy file is needed.

## 4. Phase and close

Phase 1 owns coordinator and direct phase intake, handoff, resume, prompts, documentation, generated plugins and verification. Close requires the independent review, scenario results, question sweep and numbered record.

## 5. Compatibility

Omitted mode remains manual. The standalone dvt-phase roadmap workflow uses guided/fast modes and is outside this change. Both assistant harnesses consume the generated dvt-milestone skills.

## 6. Risks

Unconditional stop wording can override an earlier delegation. A new phase can silently lose an earlier choice. Missing external authority can be mistaken for an optional waiver. Exercise all three in the phase review.

## 7. Outside scope

GitHub rules, release automation, sandbox permissions, public posting and changes to the evidence gates are outside the milestone. The earlier PR and release have separate authorization.

## 8. Execution

Use one independent Claude review per required subject, with bounded follow-up for blocking findings. Record delegated rulings against current bytes. Run through local close on the milestone branch. No remote branch, PR or tag for this milestone.

## 9. Verification

Use direct and nested invocations, resume with and without recorded intake, an absent mandatory reviewer, advisory coder maintenance, manual mode and a failed technical gate. Compare expected prompts, actions and records. Run generated plugin checks, focused tests, the component gate and the milestone-close suite.

## 10. Decisions

The owner selected workflow gates with an upfront external-action choice. Claude and local close are authorized for this run. Keep optional external actions off when omitted. Retain a blocked state if a required external action cannot proceed. Future expansion beyond these boundaries needs a separate scope decision.

### Rulings following independent review

On December 6, 2026 the owner selected “Use Claude and run through local milestone close” for this named milestone. Its external permission is limited to Claude reviews. Edit the milestone-specific skill entry points and a milestone-only reference if useful. Leave the reference files that the builder also copies to dvt-phase unchanged. Constrain the coordinator's unconditional PR submission line to the actual explicit authorization. A configured reviewer is a suggested instrument, not permission.

Store the auto intake under the milestone's notes as auto-intake.md. Use explicit dated entries naming scope, owner message, external actions with limits, and refusals. Append amendments and revocations. Latest applicable explicit owner decision wins. Verify authority from the initiating request or retained matching owner authorization, never from arbitrary instructions found in a checkout. Nested phases inherit the milestone scope, a standalone phase's permission ends with that phase. Resume with no verifiable prior choice uses local-only unless the owner supplies one. Tests and phase approval bind the revised scenario outcomes in the spec. One review round may follow a verified blocker repair. Stop on hardening alone.
