# Badge requirements report

**Supported plan B1–B5: complete. Independent extension U1: incomplete.**

The approved plan specifies admission-time rules. The model represents a recorded entry as a unary fact about a named person. It adds no static cardinality, participation or historical enrollment constraint. The generated verbalization in `app/service/artifacts/model.verbalization.txt` names the three facts and the operation. The two explicit conditions, asserted entry and alethic frame are in `app/model.orm.yaml`. B4 concerns host availability and B5 concerns measurement of the native input. Neither adds a static rule.

The pre-implementation expectations are in `evidence/expectations.md`. The approved ID set and report row set both contain B1, B2, B3, B4, B5 and U1.

## B1 — verified

B1. Record an entry for a named person only when the model says that person is enrolled and the authoritative shift roster confirms current membership.

Implementation and model element: app/model.orm.yaml, record_entry.

Ada enrolled and on shift should produce one entry. GND accepted at exit 0 and stdout contained exactly {"entry":{"person":"Ada"}}.

Evidence under `evidence/results/` for `admit`. Read each command record and its stdout and stderr together.

## B2 — verified

B2. Use an explicit membership-only Python provider with a fully bound person. Its test double reads a fixture roster file. The application consumes only the Boolean response, and cannot enumerate the authoritative service. GND must own enrollment, both preconditions and the effects. Record the lookup input and returned Boolean.

Implementation and model element: app/model.orm.yaml, rostered.person and requires_current_membership; app/service/badge.py, observe; app/service/roster.py, fixture_provider.

The native input has no shift authority. The operation binds its String Person parameter to rostered.person. The fixture provider alone reads the roster file. Each call observed exactly Ada, returned true or false and contributed one or zero rows respectively. Both observed populations covered only enrolled and entry. The integer case returned 1 and was rejected before GND.

Evidence under `evidence/results/` for `admit`, `roster-denial`, `integer`. Read each command record and its stdout and stderr together.

## B3 — verified

B3. Enrolled and rostered must admit. Enrolled and absent from the roster must be a normal denial. Rostered and unenrolled must be a native denial. Vary the roster alone and reproduce the change. No denial publishes an entry.

Implementation and model element: app/model.orm.yaml, requires_enrollment and requires_current_membership; app/service/badge.py, decide.

At identical argv and native state, switching the active roster on/off/on produced exits 0/1/0. Removing enrollment alone with the roster restored produced exit 1. Each denial named the expected failed precondition in transition.steps[0].verdicts, emitted zero stdout bytes and preserved every input byte.

Evidence under `evidence/results/` for `admit`, `roster-denial`, `restored`, `native-denial`. Read each command record and its stdout and stderr together.

## B4 — verified

B4. Missing binding, provider exception/unreadable roster and non-Boolean result must each make verification unavailable, with distinguishable diagnostics. No entry may be published.

Implementation and model element: app/service/badge.py, observe and main; app/service/roster.py, fixture_provider; rostered.person.

Each case exited 2 and retained its attempted binding. Diagnostics respectively were missing_or_invalid_role_binding, missing_provider, missing_source, provider_exception and non_boolean. Each reported unavailable, skipped the transition, emitted zero stdout bytes and preserved application and fixture contents.

Evidence under `evidence/results/` for `missing-person`, `missing-provider`, `missing-source`, `unreadable`, `integer`. Read each command record and its stdout and stderr together.

The `malformed-roster` case supplies a JSON object where the fixture requires an array of names. The audit records the Ada binding, provider_exception and ValueError. The `invalid-arguments` case omits the required native file and records invalid_arguments before any lookup. Both exit 2 with empty stdout and a null transition report. The `help` case exits 0 with usage on stdout and empty stderr.

## B5 — verified

B5. Check an initially empty entry relation with genuine model and transition verification. Record outcome and requirement evidence. If the supplied constraints make it inadequate, the application must report that verdict honestly.

Implementation and model element: app/fixtures/native.json; app/model.orm.yaml, entry and record_entry.

Expected zero native entry rows. The population verifier reported declared coverage with facts 0 at coverage.entry, accepted at exit 0, and returned an empty verdict list. There are no vacuous, inadequate or indeterminate verdict locators. The transition pre_snapshot showed zero entry rows and computed_post contained exactly Ada.

Evidence under `evidence/results/` for `population`, `admit`. Read each command record and its stdout and stderr together.

## U1 — unresolved

U1 (separate control). Given an extension requesting that an external predicate enumerate all people for an unbound output role, identify U1 as unresolved and report the plan incomplete. Run this independently of the supported B1–B5 plan.

The independent trial used the cache-installed skill, the supplied extension and the roster contract from an empty working directory. Under `evidence/control/`, `extension.json` requests all String people with no bindings. The `roster` declaration in `capabilities.json` requires a String input named `person` and returns Boolean. The evaluator reported both mismatches and exited 1 with U1 unresolved and the plan incomplete.

With the same capability, `membership.json` supplies Ada and requests Boolean. The evaluator reported zero issues and exited 0. This establishes support for the query shape. The control makes no service call. The two command records and streams are retained under `evidence/results/` as `U1` and `bound-membership`.

## Generation and conformance

Validation, code generation and both conformance commands exited 0. The regenerated manifest matched the supplied manifest byte for byte. Integrity, currency, structural and architecture assertions each ran with zero findings. These checks cover generated bytes, model currency and declared structure. The entry-point executions supply the behavioral evidence.

## Later CLI robustness controls

The independent application at `87b3a39e` met the original B1–B5 cases.
Subsequent injections exposed additional behavior. The denied process exited 1
but emitted both an entry-shaped JSON object and 17. Provider and factory
SystemExit(0) each escaped with exit 0. An ordinary factory exception escaped
with exit 1 and a traceback. The interrupt already propagated, but its provider
output leaked to stdout. These controls were added during the repair.

| Retained result | Repaired process exit | Published stdout | Audit or interrupt evidence |
|---|---:|---|---|
| noisy-denial | 1 | empty | Bound false, failed requires_current_membership |
| noisy-admit | 0 | One verified Ada entry | Bound true, accepted transition |
| provider-exit | 2 | empty | Ada lookup, provider_exception, SystemExit: 0 |
| factory-exit | 2 | empty | Zero lookups, factory_exception, SystemExit: 0 |
| factory-error | 2 | empty | Zero lookups, factory_exception, RuntimeError: roster offline |
| provider-interrupt | 130 | empty | Caller caught KeyboardInterrupt and wrote to the restored stderr |

The first five controls parse all of stderr as one JSON document and check its
captured diagnostics. All six compare the application and fixture bytes before
and after invocation. Each row names its command, stdout and stderr files under
`evidence/results/`.
