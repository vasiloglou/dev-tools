# Phase 2 — Verify the behavior

## 2. Provenance

Use the reviewed and amended objective-coverage plan at b609c99a and ruling 002-plan.md. The owner delegated all phases and repairs under auto=true. Phase 1 at add48e1f demonstrated that a structurally valid spec cannot establish execution.

## 3. Obligations

| Source | Obligation | Delegated decision |
|---|---|---|
| #323 criteria 2 and 4, plan §§0–4, 9 | evidence | Require checked results in both workflows in both installations. |
| 003-phase-1.md | Per-stage traces and outputs | Exercise the live stages and effect from the approved examples. |
| Replacement phase-1-r3 F2 | Consistent minima | Reuse the proof vocabulary and check the shipped examples against the real reader. |
| Plan §§5–8,10 | Limits | Keep private journals and review authority separate. No publication or trials. |

Phase 3 owns scope rulings, historical anchor repairs, delegation breadth and close. Keep the cost question for close.

## 4. Standing rules

- A script change comes with a test. Exercise cases 1–5 and the installed consumer.
- The plugins are rebuilt, and released under a new version. Use the milestone's pending 0.3.20 bump, regenerate both copies and verify before recording. Publication remains separate.
- A wording change says what prompted it. Explain the simulation in #323.
- Shared skills stay general. Only overlap requests require concurrency.
- Both agents read the same file. Exercise both packages and both public workflows.
- Captures on the site are real output. No new capture.
- The page that describes it is updated too. Update docs/milestone.html and docs/phase.html.

## 5. Goal

An exit of 0 from a timing script cannot stand in for working comparisons. Show which stage is pending and what would establish its behavior.

## 6. Design

dvt-obligation {"id":"evidence","producer":"phase-2","consumer":"phase-2"}

Adapt phase.state and components.rules. Component searches for verification, phase_check, overlap, objective and phase_facts and source searches for phase_check, Verification.results and cmd_complete locate the readers and judge. Apply Incremental. Derive facts from the recorded inputs. Have the shipped prerequisite model decide evidence_sufficient through judge_phase_facts. Reverse this decision in a disposable installation and observe the public refusal. Keep unrelated rules unchanged.

Bind a compact versioned observation per approved outcome to the exact approved declaration and proof, implementation path and Git blob at the tested commit, executed command and exit, phase, stage and checked output. Use the existing evidence directory and verification results. Require committed evidence in the tested history or its verification commit and retain it on replay. Avoid a self-referential revision. Allow an explicit check of the same evidence before finalization. Enforce in milestone phase_check through the verification reader and roadmap completion before deferrals even without optional selection. Preserve legacy completions. Reject unsafe paths, duplicates, substitutions and missing rows.

Use actual nonempty inputs, distinct work IDs, observed integer intervals on the same monotonic clock and per-item expected and observed output digests. Require positive intersection. A dependency must link produced output to consumed input and enforce order with an explanation. Keep functional checks. Scope changes remain pending. For a live effect check bytes read back through the production path. Report execution and measurement separately. Retain the trust boundary of manually reported gate output. Never execute commands read from a record.

## 7. Decisions

Check structured observations because aggregate elapsed time hides serial work. Expose counterexamples per outcome. Use a barrier in the live fixture, never a speed threshold. Reports can be fabricated by a dishonest recorder. Retain test output and verify bindings independently.

## 8. Tests and verification selection

Lock phase-2-cases.md. Reproduce an unsupported success or missing verification on the prior implementation before fixing it. Exercise the four installations and workflows with no skips. Include live and negative installed parity controls. Run focused checks only on beast-3.

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_stage_evidence

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","trigger":"After regeneration and at close on beast-3","reason":"Verify generated plugin contents against shared source"}}

## 9. Out of scope

No production workload changes, new service, generalized tracing platform or owner scope decisions.

## 10. Size

dvt-estimate {"source":[320,2200],"tests":[180,820],"fixtures":[4,120],"generated":[500,3600]}

## 11. Approval instrument

Use the five corpus stories with exact negative controls. The observable inputs settle the contract. Retain independent diff review, refactoring review, measurement and native attestation.
