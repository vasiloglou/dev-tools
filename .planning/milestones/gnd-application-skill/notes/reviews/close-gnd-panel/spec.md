## .planning/milestones/gnd-application-skill/notes/gnd-application-skill-plan.md

# GND application skill

Revised for plan review, 2026-12-11. Claude Code requested changes on the first draft (bf3aa97d263c302609d04e53c3e120a6b1dd86475c9df1727fdc982c7f868410). See the plan-r1 findings ledger. Approval of this revision is pending. Local baseline 644af0b1 includes the ownership repair. The milestone start was admitted with receipt 5f10090c1e27be12eb13e273b329981695a2d2640fee8b30ba22715984fbffe8.

**Goal.** Given an approved plan for a new application, produce a runnable GND application and evidence linking every requirement to its implementation and verification. Completion requires both numbered phases, a reviewed end-to-end run on a second plan, disposition of every unresolved requirement, and the milestone close.

## 0. Binding design rules

Keep decisions, composition and effects in the model. For applications generated from a plan, use project-defined Python only for a named computation the selected GND revision cannot express directly. Record the inputs, output and reason for each binding. Follow all seven standing rules in [the project policy](../../../../.devtools/project.md). Run focused gates in each phase. Record the private token capture and reachability gates through the released phase workflow.

## 1. Scope, sources and authority

The owner selected new applications and invoked this milestone with auto=true. Delegation covers plan, spec and close rulings after their required evidence. The issue requests native GND behavior and Python-backed predicates. The direct-call experiment found that the pinned model validator rejects project function names. The subsequent prime experiment used application-side dispatch and GND transition verification.

| Obligation and source | Owner and evidence |
|---|---|
| Prefer native facts, rules, constraints and operations, issue #113 body | Phase 2, P2.1 and requirement map |
| Bind a named Python predicate with documented inputs, output and necessity, issue #113 body | Phase 1, P1.1–3 exercises dispatch. Phase 2, P2.1–2 establishes necessity in a generated application |
| Cover every approved requirement and report unresolved ones, issue #113 body | Phase 2, P2.2 |
| Reuse upstream modeling, generation and conformance, issue #113 body | Phase 2, P2.1 and P2.3 |
| Demonstrate valid, violating and unavailable predicate cases, issue #113 acceptance | Phase 1, P1.2–3 and independent Phase 2 example |
| Start with new applications, owner discussion | Both phases begin in an empty application directory |
| Distribution, site, review and close, project policy | Phase 2 packaging and documentation, followed by milestone close |

[Issue #113](https://github.com/vasiloglou/dev-tools/issues/113) · [Upstream agent workflows](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/docs/agents/index.md)

## 2. Proposed application contract

The application binds selected model fact names to explicit Python callables. For the first release each supported external predicate accepts fully bound input roles and returns a Boolean. For each supported invocation, distinguish configured external fact names from native input facts. Evaluate every requested fully bound external tuple before verification. Supply the positive rows, preserve native inputs, and omit partial external relations from the population's covers list. A false evaluation supplies no matching row. Retain the evaluated tuple and its Boolean in application evidence, so it can be distinguished from a skipped evaluation. GND can check direct positive preconditions on these rows. Restrict external reads to this operation boundary. A static derivation that depends on a partial external relation requires a different completeness proof and is reported unresolved in this release. A missing binding, exception or invalid return stops verification before publishing success. GND evaluates the operation and its effects. A transition with a failing verdict cannot publish a successful application result.

## 3. Dependencies and artifact homes

Use the GND revision in CONTRIBUTING.md, 391db8de, in the application test environment. The component index identified components.rules and components.reach as existing GND consumers, and plugins.build and sync.copies as distribution machinery. The catalog and skill search yielded no plan-to-application implementation. Use upstream GND model and transition APIs. Preserve local project independence from the dev-tools checkout. Proposed homes are examples/gnd-application/, skills/gnd-application/, tests/, and docs/. Milestone evidence belongs alongside this plan and its numbered records. No prerequisite milestone was assigned in the project roadmap.

## 4. Phases and criteria

**Phase 1 — Prove the contract.** Ship the prime-selection binding exercise and focused tests. Treat primality as a test double for exercising dispatch. On finite input and divisor relations GND can decide primality using modulo and negation. The exercise cannot establish that a real application needs Python. P1.1 binds a model name to a callable in the application. P1.2 selects 17 and rejects 15 at the model precondition. P1.3 distinguishes a missing, raising or non-Boolean binding from a false result. The application publishes a selected value only after GND accepts. [First draft spec](phase-1-spec.md)

**Phase 2 — Deliver the skill.** Depends on P1.1–3. P2.1 runs the installed skill against a different approved plan in a clean directory. Use an approved badge-entry plan: admission requires both a native enrolled-person fact and confirmation from the current shift roster, supplied through a project Python lookup over a separately maintained roster file. Pin the roster fixture per trial. The GND operation demands both positive atoms and owns the entry effect. Change only the external roster and require the decision to change. An unreadable roster makes verification unavailable. Also exercise a rostered person without enrollment to show the native precondition acts independently. The necessity row cites the file lookup and the pin's closed term vocabulary. The host may read the roster but may never decide entry. P2.2 traces all requirements to model elements or bindings and concrete positive and negative verification cases. An additional plan containing an unsupported requirement must yield a named unresolved row and an incomplete result. P2.3 uses the applicable upstream modeling, codegen and conformance workflows, checks actual runtime behavior, delivers the skill through supported distribution paths and documents the invocation. Preserve the full second plan and actual run evidence at close.

## 5. Compatibility and documentation

Phase 1 owns example instructions and executable fixtures. Phase 2 owns the shared skill, repository-specific descriptors for sync and both plugins as applicable, consumer-facing site guidance, actual output captures and focused distribution tests. Verify the same authored instructions are usable from Claude Code and Codex. Rebuild generated plugins and bump the plugin version when changing a skill.

## 6. Risks and controls

A clean conformance report describes generated structure. Exercise the public application entry point to establish behavior. A missing provider can resemble false if the host emits an empty relation on error. Force each error independently and assert the source of the outcome. Repeated inputs can lose rows when replacing a relation. Bind only supported input domains and exercise any multi-input behavior the shipped skill claims. Keep pre-existing native facts outside provider control. Review the native alternative for each Python function.

## 7. Scope limits

Existing application migration, upstream native callback syntax, output-variable enumeration and external side effects are outside this milestone. Record a requirement that needs any of these as unresolved.

## 8. Execution and review

Plan review precedes delegated plan approval. Each numbered phase requires its spec, delegated gate, measured implementation, focused tests, diff review, refactoring review and record. Use the project's cross-tool review helper when authorized for this milestone. Budget one required round per subject plus up to one follow-up for materially changed findings before reassessing convergence. Apply the released review-convergence rules. At close sweep questions, audit requirement coverage, review the close and record the full-suite evidence under project policy.

## 9. Verification

| Gate | Expected evidence and consumer |
|---|---|
| P1.1–3 | Run the exact phase 1 test gate in the linked spec, section Tests. Require all listed cases to execute and exit 0 overall. Inspect the rule identifier, application output and unavailable-verification diagnostics. |
| P2.1–2 | A clean install produces an application from the second plan. Capture invocation, model verification, public-entry-point outcomes and requirement map. Compare mapped IDs with the complete input plan. Verify the unsupported control remains incomplete. Exact invocation belongs in the phase 2 spec. |
| P2.3 | Targeted plugin and sync tests, build_plugins.py --check and component index --check --strict exit 0. Verify consumer checkout operation. |
| Close | Confirm both phase records, independent reviews, full-suite gate per project policy and question dispositions. |

## 10. Decisions and open questions

Proposed for the plan gate: treat the application's explicit binding of a GND-named predicate as satisfying the requested call. A direct engine callback would require upstream work. Use a finite Boolean predicate first, and name unsupported requirements explicitly. The prime probe is feasibility evidence only. The second application and its approved input must be fixed in the phase 2 spec before running that trial.


## .planning/milestones/gnd-application-skill/notes/phase-1-spec-amendment.md

# Phase 1 spec amendment after plan review 2

2026-12-11. This amendment governs the conflicting clauses in the Tests and Design sections of phase-1-spec.md at 754f4c71. The plan and original spec retain the bytes reviewed at round 2. The amendment is the driving agent's disposition and carries no independent review opinion. Phase 1 diff review must verify the implementation against both documents.

1. **Interpreter for application tests (F1).** Collect tests using standard-library imports and pytest. Run each GND-dependent case in a subprocess. In the focused combined environment use the current interpreter when it imports GND. In the full-suite pytest-only environment use the Python next to the resolved pinned gnd executable on PATH, following the existing python_for_gnd pattern. Probe the selected interpreter and fail the test with the install instruction if GND is unavailable. Never skip on missing GND. Use the same adapter for injected and default providers. A local reproduction under the CI-style pytest environment gave exit 2 on module-level import and exit 0 on subprocess import using the pinned tool's Python. Retain both the focused gate and a run of this file with the pytest-only environment and pinned gnd on PATH.
2. **Evaluation evidence (F2).** select_number returns an application result with the raw transition report and an ordered evaluations list. Each completed observation has fact_type, bindings and result. For 15 require exactly one observation with is_prime, number 15 and false. For 17 require the corresponding true observation. Assert the provider call count and bound argument, and compare them to this list. Missing, raising and invalid results cannot emit a successful observation or selection. The badge trial must retain the same evidence and independently exercise the native enrollment precondition. The published selection remains a verdict-gated value.
3. **Empty native relations (F3).** Use the real initially empty selected relation with an added native uniqueness constraint to observe GND's inadequate outcome and exit 2. Assert application exit 2, a checker diagnostic and empty selection output. Phase 2 must test the intended empty initial state and surface an unverifiable requirement if its native constraints make that initial operation inadequate.
4. **Zero skips (F4).** Run the exact focused command from the spec with an additional --junitxml pointing to a disposable XML file. Follow pytest exit 0 with the XML gate below, passing that file as its argument. This is a separate mandatory gate and the phase record must enumerate the case IDs against the required cases. A skip-only rehearsal exited 0 under pytest, confirming why both checks are needed.

       python -c 'import sys, xml.etree.ElementTree as E; cases=E.parse(sys.argv[1]).findall(".//testcase"); sys.exit(0 if cases and all(all(c.find(k) is None for k in ("skipped","failure","error")) for c in cases) else 1)' REPORT.xml

5. **Fact coverage (F5).** Assert that the identifier is_prime is absent from the population covers list and has undeclared pre-snapshot coverage. Keep selected covered. Positive preconditions on supplied or absent rows were independently exercised on 391db8de.

Review convergence: four findings (F1, F2, F4, F5) directly address clauses introduced in the round 1 repair. The ratio is 4/5 even counting F3 separately. This exceeds the released stop threshold of one half. The next evidence is executable phase tests and diff review.


## .planning/milestones/gnd-application-skill/notes/phase-2/badge-plan.md

# Badge-entry application

- B1. Record an entry for a named person only when the model says that person is enrolled and the authoritative shift roster confirms current membership.
- B2. Use an explicit membership-only Python provider with a fully bound person. Its test double reads a fixture roster file. The application consumes only the Boolean response, and cannot enumerate the authoritative service. GND must own enrollment, both preconditions and the effects. Record the lookup input and returned Boolean.
- B3. Enrolled and rostered must admit. Enrolled and absent from the roster must be a normal denial. Rostered and unenrolled must be a native denial. Vary the roster alone and reproduce the change. No denial publishes an entry.
- B4. Missing binding, provider exception/unreadable roster and non-Boolean result must each make verification unavailable, with distinguishable diagnostics. No entry may be published.
- B5. Check an initially empty entry relation with genuine model and transition verification. Record outcome and requirement evidence. If the supplied constraints make it inadequate, the application must report that verdict honestly.
- U1 (separate control). Given an extension requesting that an external predicate enumerate all people for an unbound output role, identify U1 as unresolved and report the plan incomplete. Run this independently of the supported B1–B5 plan.
