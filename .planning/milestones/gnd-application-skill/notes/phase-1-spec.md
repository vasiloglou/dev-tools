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
