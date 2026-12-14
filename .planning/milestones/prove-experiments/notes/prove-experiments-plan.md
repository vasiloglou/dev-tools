# Prove experiments that challenge a claim

Draft · 2026-12-14 · Plan review has not run. This request covers planning only. The independent Claude review through review_tool.py and the owner ruling are pending. No phase has started.

**Goal.** Before a project relies on a successful prototype, give it a way to ask which observations would overturn the conclusion. Keep the real baseline. Turn useful counterexamples into reproducible acceptance tests.

**Complete when** both packaged workflows can take a claim from a registered trial through a bounded challenge, distinguish an incorrect product from an ineffective measurement, preserve a minimized failure in locked tests and show a later phase exactly where the evidence stops. Demonstrate the whole path on a self-contained public example. Record the close review, verification and question sweep.

## 0. Binding design rules

- **Independent expectations.** Derive expected outcomes from reviewed facts and controls before calling the application. A production parser, checker or summarizer cannot label its own cases.
- **Visible limits.** Report counts and denominators by rule and variation. Missing, empty, skipped, unsupported or indeterminate evidence cannot establish a positive claim.
- **Reproducibility.** Bind evidence to the model, generator, adapter, inputs, decisions and versions. Keep a deterministic small replay for each promoted failure.
- **Compatibility.** Reuse the existing experiment log, Go/Pivot/Kill decisions and lock approvals. Explicit selection enables stricter checks. Preserve legacy behavior and both delivery paths.
- Apply all seven standing design rules in .devtools/project.md at each spec. Shared code and documentation have one source. Keep project policy local.

## 1. Scope, sources and authority

Owner request of 2026-12-14, planning only. Baseline 378d6ef2. The roadmap lists independent work on command reachability. No dependency on its delivery or approval. No prior approval carries over.

| Source and obligation | Observed evidence or inherited limit | Owner and gate |
|---|---|---|
| skills/phase/process-phase/references/discuss.md §5 and templates/PROVE.md §§1–5 | Real baseline, oracle controls, method and verdict already required. A recorded method alone cannot establish sensitivity. | Phase 1, C1 |
| .planning/milestones/held-by-checks/010-close.md OO.1, OO.2, OO.7 and Q6 | Registered trials and native conclusions already exist in phase.state. Keep paid decisions and plain-folder compatibility. | Phase 1, C1 |
| Same close, Q8 and phases 2–4 residuals | Combining multiple fact sources remains unevaluated. A project controls how faithfully its fixture represents real use. | Phases 2–3, C2–C3, one bounded model per case |
| skills/components/scripts/rules_check.py generated(), components.rules | Guarded examples test rule applicability. Intent still needs independent examples. | Phases 2 and 4, C2 and C4 |
| skills/phase/process-phase/references/specify.md and phase.state check_testlock | Locked helpers and fixtures already exist. No automatic amendment of approved bytes. | Phase 5, C5 |
| Owner request for inheritance, PROVE.md method record | Earlier evidence can be reused. Its demonstrated scope must travel with it. | Phase 6, C6 |
| CONTRIBUTING.md, Every feature ships in both plugins, plugins.parity | Both installations require success and refusal evidence. | Every phase, §9 |

## 2. Contract proposal and product behavior

During Discuss, record a hypothesis, its scope, what would falsify it, and what the measurement cannot establish. Select relevant experiment kinds from feasibility, effectiveness, falsification, generalization and measurement validation. One trial may answer several questions. Preserve the frozen baseline and timebox. Never require a fixed experiment count.

Use a fictional lending desk. A patron may borrow an available copy with an active membership at the issuing branch. A second branch may use the same local member number. Moving activation after checkout must invalidate the earlier loan. Renaming the member consistently must preserve the answer. A missing observation in a partial population must remain unknown.

A counterexample is a successful discovery. Keep its evidence even when it leads to Pivot or Kill. A Go needs agreement on all required controls within the declared scope. When a measurement misses a deliberately wrong answer, report the measurement as inadequate. Do not treat that as product success or product failure. Preserve owner control of changes to exit criteria.

## 3. Dependencies and artifact homes

Linear sequence 1 → 2 → 3 → 4 → 5 → 6. Use the GND revision and synth extra in CONTRIBUTING.md. Verify supported generation and transition features against that pin in phase 2. Keep authored finite fixtures for cases outside synthesis support and identify their origin. Never label an authored case as generated.

Keep protocol text in the shared phase sources, reports in the registered trial folder, summaries in prove.md and promoted fixtures under the project's acceptance lock. Keep example inputs separate from answers. Use temporary exports with local synthetic fixtures for installation checks. No project checkout, credentials or network service is required by the example.

## 4. Phases and completion criteria

1. **Claim and controls (C1).** [Draft spec](phase-1-spec.md). Validate a bounded claim with paired controls linked to a kept trial. Exercise legacy behavior. This establishes structural validity only.
2. **Worlds and constraints (C2).** Build small, versioned lending models with distinct relationships and cardinalities. Synthesize populations with GND and verify labels against independently written controls. Cover conforming, violating, boundary, empty and undecidable cases. Report unreachable requirements. Freeze the case manifest before evaluating the subject.
3. **Variation and transitions (C3).** Render cases through a project adapter. Vary identifiers, representation, ownership and event order. Check predicted preservation or reversal at each decision. Compare expected and observed outcomes per case. Keep the smallest replay that retains each failure. Preserve original input and lineage.
4. **Measurement validation (C4).** Substitute faulty subjects in an isolated fixture, including always allow, always deny, ignore branch and read future events. Require the correct reference to agree and every designated fault to be detected by a relevant control. Record surviving faults individually. Do not modify user code.
5. **Promotion (C5).** Propose stable regression tests with source trial, rule, expected outcome and replay inputs. Demonstrate red on the faulty subject and green on the reference. Require normal approval and lock integrity. Detect changed labels and helpers. An existing lock cannot be silently rewritten.
6. **Inheritance and integration (C6).** Import evidence by digest, scope and revision. Distinguish covered, changed, unknown and untested assumptions. Reuse matching evidence. A new branch policy requires focused evidence for the new scope only. Deliver the end-to-end example, upgrade guidance and disposable offline installation recipe.

## 5. Documentation and compatibility

Each phase owns its affected skill text, docs/phase.html, both agent paths, inventory, installed cases, generated plugins and component index. Check synced use without a repository dependency. Phase 6 owns the complete walkthrough and any diagram or capture, taken from an actual run. Follow release bump policy, leaving publication to the owner.

## 6. Risks and controls

Start with advisory reporting for generated challenges. Require explicit selection before enforcement. Cap the initial example at 100 cases and 60 seconds per run, one measurement per trial, zero spend. Record wall time and truncation. A budget stop leaves remaining obligations uncovered. Keep the existing default two-hour trial ceiling. Use a predeclared second seed for a bounded generalization check. Never tune thresholds after observing results without a recorded decision. No claim of exhaustive correctness.

## 7. Outside scope

No arbitrary code generation or execution from model text, external applications, live services, universal mutation engine, automatic releases, new approval system or migration of existing locks. No requirement for every project to install GND for ordinary trials.

## 8. Execution, approval and review

Use released dvtm. Plan review through review_tool.py with the other tool, then owner plan gate. Each numbered phase requires harvest, private token capture, spec and owner ruling, focused red and green, independent diff review, refactoring review, record and commit. Use the project's applicable readiness, reachability and safety gates. No delegation assumed. Close separately with independent review and a question sweep. Tagging, posting and merging require owner authority.

## 9. Verification and affected consumers

| Gate | Required observation | Consumer |
|---|---|---|
| C1 | Valid controls exit 0, missing or contradictory controls exit 1, existing trials unchanged | Phase authors |
| C2 | Same seed reproduces case IDs and labels. Empty coverage and swapped labels cannot earn Go | Generator authors |
| C3 | Renaming preserves the decision, late activation changes it. A dropped required variation is visible | Adapter authors |
| C4 | Detect 4/4 named faults and zero disagreements on supported reference cases. Report undecided separately | Reviewers |
| C5 | Minimal replay fails on the faulty subject, succeeds on reference and detects fixture edits | Test authors |
| C6 | Matching evidence reused, expanded scope flagged, offline example reproduces C1–C5 in both plugins | Adopters |

Use focused pytest, strict index, plugin rebuild check, installed parity and staged checks from .devtools/project.md. Later case names await their phase specs. Full matrix once at close. Retain command, exit, revision, covered cases and residuals.

```text
dvt-close {"phases":["phase-1","phase-2","phase-3","phase-4","phase-5","phase-6"],"questions":["Which claims require enforcement?","What evidence can a later phase reuse?"],"requirements":{"exit":"bash devtools/ci_local.sh parity","build":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check"},"slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
```

## 10. Owner decisions and open questions

- Which claims require enforcement? Proposed default is advisory with explicit project selection for required claims.
- What evidence can a later phase reuse? Proposed default is exact scope and dependency matches with changed assumptions listed separately.
- Confirm the bounded lending example and budgets at the plan gate. All proposals remain open.
