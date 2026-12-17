# Phase 3 · Recheck changed inputs

## 1. Status

Delegated approval (auto=true), 2026-12-17. See [ruling](phase-3-gate.md).

## 2. Provenance

[Plan](parallel-milestones-plan.md) §§2–4, 8–9 and [001](../001-plan.md) bind the revised plan after plan-r1 F3. [003](../003-phase-2.md) records dispatch and the limits of Gemini's phase-2-r1 opinion. [Entry](../evidence/phase-3/entry.md) records searches. No independent spec opinion.

## 3. Obligations

O6 and A4 require independently verified refresh and ordinary steering. Address the phase 2 replacement question with G3 cases 1–4. O8 and A6 require paired G5 observations. Carry interruption, takeover and the three close questions to phase 4 and close.

dvt-obligation {"id":"O6","producer":"phase-3","consumer":"phase-3"}

## 4. Standing rules

- A script change comes with a test. Exercise roadmap.py Evidence and dispatch.py pin checks, worker transitions and steering from test_process_roadmap.py. Cover plugin_parity.py probes and packaging in paired delivery tests.
- The plugins are rebuilt, and released under a new version. Bump both with release_plugins.py bump and verify build and merge-base parity. Publication stays with the owner.
- A wording change says what prompted it. Explain the phase 2 changed-output hold and the evidence needed to clear it.
- Shared skills stay general. Use configured roots, named units and Git histories independent of engine or project.
- Both agents read the same file. Check process-roadmap instructions and installed paths under both plugin roots for Claude Code and Codex.
- Captures on the site are real output. Add no captures.
- The page that describes it is updated too. Update docs/milestone.html with changed-input handling. Provider setup and adoption are unchanged.

## 5. Goal

Refuse stale results without idling independent work. A reviewer must be able to reconstruct the transition from committed evidence with no scheduling cache.

## 6. Design

Adapt milestone.preview and existing paired probes per entry. Extend Evidence.accept and its callers. Keep the first record format. For ordinary workflow replacements require a new numbered record with an explicit exact prior pin, fresh bound checks and ruling, and matching independent verification. Replay immutable earlier records, inputs and authorizing facts on the topic ref. Check lineage, uniqueness and current bytes, including equal-output descendants. Never permit a downgrade from native verification. Where the verifier cannot authorize replacement keep a visible wait.

Use existing dispatch reservation and acceptance checks. Compare the recorded input links and current proofs under the lock. Follow predecessor and upstream links. Provide ordinary host steering to affected workers with the artifact path, old and current revisions, affected comparisons and required refresh. Delivery is advisory and can fail. Preserve visible waits, grants, history, writer serialization and account charges. Base edges require verified ancestry, artifact edges require scoped exact copies. Recheck shared integration after writer refresh. No automatic merge or rewrite.

dvt-premises {"claims":{"delivery":{"kind":"assumption","statement":"Host steering can arrive after proof invalidation or be lost."}},"depends":[]}
dvt-observations {}

## 7. Decisions

D1. Reuse numbered records, immutable pins and the verifier. No second authority database.
D2. Require owner-authorized follow-up for closed units. Hold unsupported integrations.
D3. Use optional ordinary host notification and authoritative revalidation on each effect. Acknowledgement confers no rights.
D4. Keep measured controller, fixture-first ordering, independent Gemini diff review and shared intake ceilings.

## 8. Tests

On beast-3 use the phase 2 §8 Python and pytest prefixes. Run tests/test_process_roadmap.py -k refresh -q before edits (expect failures) and after (expect 0), including two active consumers, final receipt race, independent work and grant renewal. Run direct forward progress regressions and focused installed delivery tests. Repeat phase 2 G5 build, merge-base parity, offline parity, strict and changed index, release status, staged, reach and range commands with phase-3 and 95cb097e substituted. Expect 0 except unpublished release status 1. Retain slow CI at close on main.

Implementability sweep found that a producer tip alone cannot distinguish a new proof from unrelated movement. Use real Git commits, distinct topic refs, immutable old pins and observable host calls. Keep a valid unchanged control for each refusal. No live provider required.

## 9. Out of scope

No alternate messaging protocol, automatic rebase, recovery of interrupted attempts, live trial or publication.

## 10. Size

Count reach evidence and index changes within source. Reuse existing modules and fixtures. Review patches separately from generated copies.

dvt-estimate {"source":[850,4500],"tests":[300,1500],"fixtures":[1,280],"generated":[500,3400]}

## 11. Approval instrument

Bind [stories](phase-3-corpus/README.md), [answers](phase-3-answers/README.md), plan and spec under [one-time intake](auto-intake.md). No optional spec review.
