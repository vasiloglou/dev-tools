## .planning/milestones/gnd-application-skill/notes/phase-1-spec.md

SHA-256 bc53568388a38ec187889542418ff3ae6ab123bd5814cac40381f9cf33b62191

# Phase 1 — Named Boolean predicate

**Status:** awaiting owner review under the delegated workflow, following milestone plan review.

## Provenance

The [milestone plan](gnd-application-skill-plan.md), sections 0, 2, 4, 6 and 9, and the 2026-12-11 prime probe supply the contract. The prototype ran on GND 391db8de and 69abaff. It selected 17, rejected 15 and distinguished absent and raising providers. Round 1 requested changes on 920d3378bec50316d18c34d5e757c5b983731f9938f26e58164490dd8a718bb5. This revision awaits review.

## Obligations

| Requirement | Discharge |
|---|---|
| P1.1 and native composition | Design and valid selection case |
| P1.2 and plan §9 | Exercise the public entry point with 17 and 15 |
| P1.3 and plan §6 | Inject three distinct provider failures and inspect status and output |
| Project policy, plan §0 | Standing rules below, phase capture and reachability gates in the phase record |
| Portable consumer execution | Run from an isolated application directory against the pinned GND package |

## Standing rules

- **A script change comes with a test.** Exercise select_number and the command entry point in tests/test_gnd_application.py.
- **The plugins are rebuilt, and released under a new version.** This phase changes the example and tests only. Phase 2 owns the skill and its release bump.
- **A wording change says what prompted it.** The direct-call probe produced a model validation refusal. The example README explains where binding occurs.
- **Shared skills stay general.** Phase 1 places the prime-specific policy in the example.
- **Both agents read the same file.** The example instructions use one project-relative command for either client.
- **Captures on the site are real output.** Phase 2 captures the actual shipped application invocation.
- **The page that describes it is updated too.** Document the example beside its runnable source in this phase. Phase 2 owns public skill discovery.

## Goal

One command selects 17 with exit 0, refuses 15 with exit 1, and reports provider errors with exit 2. Only the successful case outputs a selected number.

## Design

| Capability | Searches and observation | Decision |
|---|---|---|
| Native model evaluation | Component index searches for GND and verification located components.rules. Application and predicate searches plus repository text search found no plan-to-app runner. | Reuse GND's model loader and transition API. |
| Project callable binding | Searches for predicate and application, and inspection of the successful prime probe | Adapt the probe into an example scoped to one operation and one bound integer. |

Use examples/gnd-application/model.orm.yaml, select_number.py and README.md. The model declares the is_prime fact, selected fact and select operation. Primality is a binding test fixture. A bounded application could model it using divisor facts, modulo and negation. Its precondition requires is_prime for the operation's integer. Its effect asserts selected. The Python surface is is_prime(number: int) -> bool and select_number(number: int, *, providers, model_path: Path) returning the checked transition report or raising a named binding error. The example command takes one integer and uses the default binding. For tests the callable map is injectable. Resolve the model-declared name, bind the integer, call once, enforce a strict Boolean result and pass the resulting fact population to GND. Check the transition verdict before exposing the selected result. A single command handler main(argv, *, providers, model_path) handles default and injected bindings. Defer GND import into its protected execution path. Return application exit 0 only for an accepted transition with a valid selected output, 1 only for a GND violation, and 2 for any other report, dependency, binding, input or runtime error. Write the error category to stderr. A GND internal or input failure carries its GND status or cause. Handle ordinary exceptions without catching interrupts. Keep diagnostic output separate from selection output.

## Decisions

| ID | Proposed ruling and consequence |
|---|---|
| D1 | Bind in the application. Native callback syntax is unavailable at the pin. |
| D2 | Restrict the example to one operation and one candidate per invocation. Leave is_prime outside covers. The evidence separately records the requested candidate and true or false. GND checks the direct operation atom. |
| D3 | Use separate exits for rule violation and unavailable verification. A broken provider cannot masquerade as a composite number. |

## Tests

In tests/test_gnd_application.py assert that 17 exits 0 and the GND computed post contains selected(17). Assert that 15 exits 1 with the prime precondition identified and no published selection. With an empty registry, a raising provider and a provider returning integer 1, require three identifiable diagnostics and exit 2 at the application command boundary or its injected command handler. Use a temporary model copy and the model_path argument for the rename test. Test an ill-formed model, unavailable import and the mapping of vacuous, unchecked and internal reports to application exit 2. Require an accepted report with a missing selection to exit 2. For the rejected 15 case verify that stdout is empty even when the checker computed a hypothetical selected row. Assert that partial is_prime rows never appear in covers. Use the same interpreter for the test runner and subprocess invocations. Import GND normally in the test module so that a missing dependency fails collection. Require all listed test cases to run with zero skips.

`uv run --no-project --python 3.11 --with pytest --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -m pytest tests/test_gnd_application.py -q -rs`

## Out of scope

Reusable skill packaging, the second application, multi-operation dispatch and predicates producing unbound outputs.

## Size

Estimated 40 lines of model, 80 of Python, 75 of tests and 30 of example instructions. Measure the actual change in the record.

## Approval instrument

The plan-gate record and this concrete spec precede implementation. The delegated ruling must identify the approved bytes. Phase work arms and verifies the required private token capture before editing implementation files.


## .planning/milestones/gnd-application-skill/notes/phase-1-spec-amendment.md

SHA-256 8b2b52c0d2e4cbf409c691d01e1242a7ce45a422ab637b6616e3196233fb429b

# Phase 1 spec amendment after plan review 2

2026-12-11. This amendment governs the conflicting clauses in the Tests and Design sections of phase-1-spec.md at 754f4c71. The plan and original spec retain the bytes reviewed at round 2. The amendment is the driving agent's disposition and carries no independent review opinion. Phase 1 diff review must verify the implementation against both documents.

1. **Interpreter for application tests (F1).** Collect tests using standard-library imports and pytest. Run each GND-dependent case in a subprocess. In the focused combined environment use the current interpreter when it imports GND. In the full-suite pytest-only environment use the Python next to the resolved pinned gnd executable on PATH, following the existing python_for_gnd pattern. Probe the selected interpreter and fail the test with the install instruction if GND is unavailable. Never skip on missing GND. Use the same adapter for injected and default providers. A local reproduction under the CI-style pytest environment gave exit 2 on module-level import and exit 0 on subprocess import using the pinned tool's Python. Retain both the focused gate and a run of this file with the pytest-only environment and pinned gnd on PATH.
2. **Evaluation evidence (F2).** select_number returns an application result with the raw transition report and an ordered evaluations list. Each completed observation has fact_type, bindings and result. For 15 require exactly one observation with is_prime, number 15 and false. For 17 require the corresponding true observation. Assert the provider call count and bound argument, and compare them to this list. Missing, raising and invalid results cannot emit a successful observation or selection. The badge trial must retain the same evidence and independently exercise the native enrollment precondition. The published selection remains a verdict-gated value.
3. **Empty native relations (F3).** Use the real initially empty selected relation with an added native uniqueness constraint to observe GND's inadequate outcome and exit 2. Assert application exit 2, a checker diagnostic and empty selection output. Phase 2 must test the intended empty initial state and surface an unverifiable requirement if its native constraints make that initial operation inadequate.
4. **Zero skips (F4).** Run the exact focused command from the spec with an additional --junitxml pointing to a disposable XML file. Follow pytest exit 0 with the XML gate below, passing that file as its argument. This is a separate mandatory gate and the phase record must enumerate the case IDs against the required cases. A skip-only rehearsal exited 0 under pytest, confirming why both checks are needed.

       python -c 'import sys, xml.etree.ElementTree as E; cases=E.parse(sys.argv[1]).findall(".//testcase"); sys.exit(0 if cases and all(all(c.find(k) is None for k in ("skipped","failure","error")) for c in cases) else 1)' REPORT.xml

5. **Fact coverage (F5).** Assert that the identifier is_prime is absent from the population covers list and has undeclared pre-snapshot coverage. Keep selected covered. Positive preconditions on supplied or absent rows were independently exercised on 391db8de.

Review convergence: four findings (F1, F2, F4, F5) directly address clauses introduced in the round 1 repair. The ratio is 4/5 even counting F3 separately. This exceeds the released stop threshold of one half. The next evidence is executable phase tests and diff review.
