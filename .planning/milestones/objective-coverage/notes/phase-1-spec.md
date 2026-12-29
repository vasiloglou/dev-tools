# Phase 1 — Protect the requested scope

Owner-decided under auto=true on 2026-12-29.

## 2. Provenance

Use objective-coverage-plan.md at b609c99a, sections 0–10, approved by 002-plan.md at bc94b5d1. Claude Code reviewed ff949c37 only. Its seven findings were repaired in the plan. Neither this spec nor the amended plan has its own review opinion.

## 3. Obligations

| Source | Obligation | Decision under delegation on 2026-12-29 |
|---|---|---|
| #323 criteria 1 and 4, §§1–4 and 9 | coverage | Require the two-stage refusal and complete case through each installed workflow. |
| F1, F4 | Source and intended proof | Require clause coverage and minimum observations before approval. |
| F2, F3 | Migration and roadmap | Protect new starts and both approval paths. |
| F5 | Original anchor | Bind the first approved declaration now. Phase 3 owns the change chain and close refusal. |
| F6, F7 and §§0,5,6 | Consumer and installation | Use shipped GND decisions, public package paths and negative controls. |
| §§7,8,10 | Limits | No product parallelization or independent trials. Preserve authority and verified evidence. |

No predecessor phase. Phase 2 verifies actual events. Phase 3 replays scope. No deferred phase-1 obligation.

## 4. Standing rules

- A script change comes with a test. Bind the readers, coverage, new-start boundary, roadmap approval and rule entry to cases 1–5.
- The plugins are rebuilt, and released under a new version. Regenerate through release_plugins.py bump, refresh the index and verify on beast-3. Publication remains separate.
- A wording change says what prompted it. Cite #323's offline benchmark.
- Shared skills stay general. Apply the rule to any requested outcome. Only explicit concurrency requires overlap.
- Both agents read the same file. Check Claude Code and Codex paths and both plugin namespaces.
- Captures on the site are real output. No new capture planned.
- The page that describes it is updated too. Update docs/milestone.html and docs/phase.html.

## 5. Goal

Reject the weakened comparison spec before approval and identify the evidence needed. Accept equally strong intent without requiring a future result.

## 6. Design

| Capability | Index searches and source | Decision |
|---|---|---|
| Source and obligation comparison | phase status, approval history, git grep obligation_map | Adapt phase.state planning rows and change reporting. |
| Milestone and roadmap approval | plan approval, phase status, git grep approval_at and _plan_approval_problems | Adapt phase.state at each existing entry. Keep history replay separate from new starts. |
| Fact evaluation | prerequisite, phase facts, git grep judge_phase_facts | Adapt components.rules and phase.state. Use the existing shipped prerequisite model and checker. |

dvt-obligation {"id":"coverage","producer":"phase-1","consumer":"phase-1"}

The spec owns this proposed format. Reject extra keys and duplicates. For example, one complete stage has these declarations in its respective artifacts.

```text
dvt-objectives {"version":1,"revision":"owner-request-1","clauses":{"c1":"Parallelize comparisons"},"outcomes":[{"id":"comparisons","clause":"c1","phase":"phase-1","behavior":"Parallel comparisons","kind":"live-overlap","observations":["stage","work-ids","nonempty","intervals","common-clock","positive-overlap","outputs"]}]}
dvt-proof {"version":1,"rows":[{"id":"comparisons","phase":"phase-1","kind":"live-overlap","path":"src/compare.py","requirement":"compare","command":"python -m pytest tests/test_compare.py","observations":["stage","work-ids","nonempty","intervals","common-clock","positive-overlap","outputs"]}]}
```

Use phase_tool.py objective_facts(plan, spec, phase, requirements) to extract facts and judge_phase_facts(pl, facts, family="prerequisites") for policy. Reuse Milestone.coverage(self, rev, receipt, spec) for enforcement. Resolve source, then assignment, proof kind, required observation set and command binding in that order. For live-effect require effect and outputs. Future implementation paths are repository-relative and need not exist yet. Bind objectives_sha256 and proof_sha256 to exact declaration bytes in milestone-phase/3. A v2 start on a past checkpoint must remain readable. A migrated plan cannot override a historical approval.

The unchanged model validates on pinned GND cec8cc3673df6e32307e6969930f3cd453db62a5. The installed rule reader constructs a model dynamically. Direct conformance on skills/components exited 66 for lack of a generated manifest. A fresh disposable generation from the same model exited 0 for conformance. Verify the actual shipped consumer independently. Baseline T1-edges exited 0 for both package and harness pairs. No new external predicate or live service is needed.

Under the project planning root put a single unfenced dvt-objectives JSON object in the canonical plan or roadmap context. Version 1 carries source revision, clauses keyed by stable ID with verbatim nonblank text and an outcomes list. Each outcome has a unique id, clause, phase, behavior, kind and observations. Require every clause to be mapped. Refuse unresolved clauses. Use the excerpt in review and require a person to resolve ambiguity. Compare intent to the first approved bytes at the plan gate and again at phase entry. Never infer semantic equivalence from prose.

In phase specs and roadmap plans use dvt-proof with one row per assigned outcome keyed by id, carrying phase, kind, implementation path, requirement, command and observations. Join commands to the existing requirement map. For concurrency require live-overlap and stage, work-ids, nonempty, intervals, common-clock, positive-overlap and outputs. For live effects require the declared observable effect and output. Compare sets independently of order. Reject duplicates, mismatches, absent or weaker proof and missing paths with a stable diagnostic naming the outcome and remedy. Parse strictly and preserve existing fenced example handling.

Extend phase.state in skills/phase/process-phase/scripts. Use phase_tool.py for status, roadmap plan approval and advancement. Use milestone_state.py binding, coverage, approval_at and start for milestone validation. Bind v3 receipts to the declaration digest and proof digest. Reuse existing verified history for earlier starts. Keep historical replay independent of current draft files. Existing completed histories remain valid. Require a reviewed migration before any new start on a legacy plan. Apply the new-start boundary at the installed consumer, including when no new declaration is present. Preserve the current milestone's recorded v2 approvals under the installed 0.3.19 workflow.

Send normalized facts to the shared components rules checker via judge_phase_facts. Extend the installed family using the GND application process. Prove objective_covered on a complete and incomplete case, then reverse the decision in a disposable installation. Parsing and mapping errors are separate test targets. No reliance on the earlier planning probe for correctness.

## 7. Decisions

Choose structured requirements because matching command strings cannot distinguish a timer from an assertion. The gate checks declared intent. It cannot establish that an implementation ran or that a source was transcribed faithfully. A missing declaration cannot opt a new start into legacy handling. Check each proposed integration at its public boundary before expanding work.

## 8. Tests and verification selection

The approved fixture stories in phase-1-cases.md are the oracle for coverage. First reproduce case 2 against the unchanged consumer. Lock the failures before implementation. Use all cases in one targeted node and fail if any package or mode is absent. Check the installed rule and compare a real unchanged caller. Inspect the parity catalog, inventory, both generated packages and amended guidance. Retain the focused parity evidence with the review. Exclude the full historical suite per owner instruction.

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_spec_coverage

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","trigger":"After regeneration and at close on beast-3","reason":"Verify generated plugin contents against shared source"}}

## 9. Out of scope

Live execution evidence, scope amendments and close remain assigned to phases 2 and 3. A synthetic acceptance case cannot prove live concurrency in an adopter.

## 10. Size

dvt-estimate {"source":[180,620],"tests":[170,540],"fixtures":[5,100],"generated":[420,2600]}

## 11. Approval instrument

Corpus first. The five stories distinguish missing mapping, weaker evidence, authority, replay and positive behavior. No optional spec review. All mapped inputs are observable before execution. No assumption about natural language understanding or future measurements is needed. Retain mandatory independent diff and refactoring reviews.
