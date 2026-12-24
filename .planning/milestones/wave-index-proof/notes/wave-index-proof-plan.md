# Wave index proof

Owner-approved on 2026-12-23, together with the phase 1 spec and D1 to D3 as recommended. No independent review of this
plan ran before the ruling. Text marked (a1) was amended during implementation.

A wave that changes indexed source can land with a refreshed component index proof and continue. A wave that carries
anything else outside its approved scope is still refused.

## 0. Binding design rules

Phase 1 binds the seven [standing design rules](../../../../.devtools/project.md#standing-design-rules) in its spec.

## 1. Scope, sources and authority

Commit 00c48fd6 (#177) made a current component index mandatory for phase and milestone work. The wave boundary checks
were not taught about its proof file, `verification.json`. Two defects follow, one in each workflow. Both were
reproduced on beast-3 at 7c57c0cd. The [spec](phase-1-spec.md#2-provenance) gives the results.

This is evidence-lane work because it changes what a gate refuses. Commits, pushes and pull requests need a separate
owner request.

## 2. Product behavior

1. Roadmap: a legacy wave may change the proof file along with its approved files.
2. Native milestone: the reviewed combined candidate may carry the refreshed proof and generated index pages
   (spec D3, second ruling), and must have a current index.

## 3. Dependencies

None (a1). The new tests build their own indexed fixtures, so they do not need the uncommitted repairs in
`claude/lucid-bartik-1ef04b`. That branch and pull request 309 also move the plugin version to 0.3.5, so whichever lands
later bumps again.

## 4. Phases

| Phase | Deliverable | Acceptance |
|---|---|---|
| 1 | Both boundary repairs, tests, guidance, rebuilt plugins | The spec's tests T1 to T7 exit 0 |

## 5. Documentation and delivery

Update the native wave guidance and `docs/milestone.html`. Bump the plugin version once and rebuild.

## 6. Risks and controls

| Risk | Control |
|---|---|
| A forged or stale proof is admitted | The installed `workflow-check` judges the exact candidate tree |
| Other product changes slip through | Only the proof and generated pages are excluded, on the combined candidate only |
| Accepted waves stop replaying | Packet, admission and acceptance formats do not change (T6) |

## 7. Exclusions

The generated lines inside `COMPONENTS.md`, other failing tests on `main`, and any change to `workflow-check` itself.

## 8. Execution and review

One phase, then close. One independent review round of the diff with `--reviewer agy`, following the owner's standing
preference.

## 9. Verification

Focused tests on beast-3 only. No full suite.

## 10. Owner decisions

This plan, and D1 to D3 in the spec.
