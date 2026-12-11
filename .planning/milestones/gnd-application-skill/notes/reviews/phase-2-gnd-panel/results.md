## .planning/milestones/gnd-application-skill/notes/phase-2/verification.md

# Skill distribution and clean-consumer verification

The scope is the approved phase 2 spec at 0edb3106. The authoring driver and the independent badge driver passed their released capture checks on entry and completion, with 26 and 15 observations respectively. Only the new drivers’ phase transcripts were supplied. No session identifiers are recorded here.

## Distribution

The packaging and sync controls first returned four failures without the new skill. Both generated distributions and both example sync configurations subsequently met their checks. The builder's installed note is specific to each plugin. Its remaining skill content matches the canonical file. The release counter is 0.1.89.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q -rs
    191 passed in 50.42s

The command exited 0. The plugin consistency and strict component index commands exited 0. The first staged verification identified two component entries to reread. After the catalogue was updated, the staged verification exited 0.

## Trial

Copied the whole generated dvtm plugin into a fresh local cache using the repository's cache-install convention. Compared the installed SKILL.md to its packaged copy. The consumer received the installed path, approved badge-plan.md, empty app directory, pinned GND environment, and an evidence directory. It generated and checked the application without access to implementation guidance from the author. The generated model, host adapter, commands, observations and requirement report are retained under trial/. The replay README substitutes a portable pinned setup command for the original local interpreter path.

From a fresh copy containing just badge-plan.md, app/ and evidence/, the coordinator ran the following with the pinned interpreter and tool on PATH.

    python evidence/replay.py <fresh-output-directory>

The replay exited 0. It checked the dependency revision, validated the model, regenerated the same manifest, verified the empty initial relation, and ran conformance before and after implementing the host. All four conformance assertions executed. The approved requirement IDs B1–B5 and U1 matched the report IDs exactly.

| Runtime case | Exit and published behavior |
|---|---|
| Enrolled and rostered, including restoration of a changed roster | 0, one entry |
| Enrolled but absent from the roster | 1, no entry |
| Rostered but unenrolled | 1, no entry |
| Missing provider, person or source; unreadable roster; non-Boolean response | 2, no entry |
| Independent U1 request for unbound enumeration | Control command exited 0 and reported the extended plan incomplete |

The runtime used the membership-only interface and an authoritative file fixture. This trial establishes one new consumer application on GND 391db8de. It does not exercise a published plugin installation or a live production roster service. No release was tagged or published.


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/requirements.md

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

## B5 — verified

B5. Check an initially empty entry relation with genuine model and transition verification. Record outcome and requirement evidence. If the supplied constraints make it inadequate, the application must report that verdict honestly.

Implementation and model element: app/fixtures/native.json; app/model.orm.yaml, entry and record_entry.

Expected zero native entry rows. The population verifier reported declared coverage with facts 0 at coverage.entry, accepted at exit 0, and returned an empty verdict list. There are no vacuous, inadequate or indeterminate verdict locators. The transition pre_snapshot showed zero entry rows and computed_post contained exactly Ada.

Evidence under `evidence/results/` for `population`, `admit`. Read each command record and its stdout and stderr together.

## U1 — unresolved

U1 (separate control). Given an extension requesting that an external predicate enumerate all people for an unbound output role, identify U1 as unresolved and report the plan incomplete. Run this independently of the supported B1–B5 plan.

Implementation and model element: evidence/control/evaluate.py; rostered.person requested as an unbound output.

Expected unresolved. The independent evaluator attempted to bind the membership-only signature with zero arguments. It reported the missing person argument, made zero provider calls and returned an incomplete plan verdict.

Evidence under `evidence/results/` for `U1`. Read each command record and its stdout and stderr together.

## Generation and conformance

Validation, code generation and both conformance commands exited 0. The regenerated manifest matched the supplied manifest byte for byte. Integrity, currency, structural and architecture assertions each ran with zero findings. These checks cover generated bytes, model currency and declared structure. The entry-point executions supply the behavioral evidence.

Commands and exits
## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/U1.command.json

{
  "cwd": "app",
  "argv": [
    "python",
    "../control/evaluate.py"
  ],
  "exit": 0,
  "expected": 0
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/admit.command.json

{
  "cwd": "app",
  "argv": [
    "python",
    "-m",
    "service.badge",
    "--native",
    "fixtures/native.json",
    "--person",
    "Ada",
    "--roster",
    "fixtures/active.json"
  ],
  "exit": 0,
  "expected": 0
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/finished-conformance.command.json

{
  "cwd": "app",
  "argv": [
    "gnd",
    "conformance",
    "model.orm.yaml",
    "service",
    "--format",
    "json"
  ],
  "exit": 0,
  "expected": 0
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/generate.command.json

{
  "cwd": "generation",
  "argv": [
    "gnd",
    "codegen",
    "model.orm.yaml",
    "--out",
    "service"
  ],
  "exit": 0,
  "expected": 0
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/initial-conformance.command.json

{
  "cwd": "generation",
  "argv": [
    "gnd",
    "conformance",
    "model.orm.yaml",
    "service",
    "--format",
    "json"
  ],
  "exit": 0,
  "expected": 0
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/integer.command.json

{
  "cwd": "app",
  "argv": [
    "python",
    "-c",
    "from service.badge import main; raise SystemExit(main(provider_factory=lambda path: lambda *, person: 1))",
    "--native",
    "fixtures/native.json",
    "--person",
    "Ada",
    "--roster",
    "fixtures/active.json"
  ],
  "exit": 2,
  "expected": 2
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/missing-person.command.json

{
  "cwd": "app",
  "argv": [
    "python",
    "-m",
    "service.badge",
    "--native",
    "fixtures/native.json",
    "--roster",
    "fixtures/active.json"
  ],
  "exit": 2,
  "expected": 2
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/missing-provider.command.json

{
  "cwd": "app",
  "argv": [
    "python",
    "-c",
    "from service.badge import main; raise SystemExit(main(provider_factory=None))",
    "--native",
    "fixtures/native.json",
    "--person",
    "Ada",
    "--roster",
    "fixtures/active.json"
  ],
  "exit": 2,
  "expected": 2
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/missing-source.command.json

{
  "cwd": "app",
  "argv": [
    "python",
    "-m",
    "service.badge",
    "--native",
    "fixtures/native.json",
    "--person",
    "Ada"
  ],
  "exit": 2,
  "expected": 2
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/native-denial.command.json

{
  "cwd": "app",
  "argv": [
    "python",
    "-m",
    "service.badge",
    "--native",
    "fixtures/unenrolled.json",
    "--person",
    "Ada",
    "--roster",
    "fixtures/active.json"
  ],
  "exit": 1,
  "expected": 1
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/pin.command.json

{
  "cwd": "app",
  "argv": [
    "python",
    "-c",
    "from importlib.metadata import distribution; print(distribution('get-nick-done').read_text('direct_url.json'))"
  ],
  "exit": 0,
  "expected": 0
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/population.command.json

{
  "cwd": "app",
  "argv": [
    "gnd",
    "verify",
    "model.orm.yaml",
    "fixtures/native.json",
    "--no-extraction",
    "--format",
    "json"
  ],
  "exit": 0,
  "expected": 0
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/restored.command.json

{
  "cwd": "app",
  "argv": [
    "python",
    "-m",
    "service.badge",
    "--native",
    "fixtures/native.json",
    "--person",
    "Ada",
    "--roster",
    "fixtures/active.json"
  ],
  "exit": 0,
  "expected": 0
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/roster-denial.command.json

{
  "cwd": "app",
  "argv": [
    "python",
    "-m",
    "service.badge",
    "--native",
    "fixtures/native.json",
    "--person",
    "Ada",
    "--roster",
    "fixtures/active.json"
  ],
  "exit": 1,
  "expected": 1
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/unreadable.command.json

{
  "cwd": "app",
  "argv": [
    "python",
    "-m",
    "service.badge",
    "--native",
    "fixtures/native.json",
    "--person",
    "Ada",
    "--roster",
    "fixtures/nonexistent.json"
  ],
  "exit": 2,
  "expected": 2
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/validate.command.json

{
  "cwd": "generation",
  "argv": [
    "gnd",
    "validate",
    "model.orm.yaml"
  ],
  "exit": 0,
  "expected": 0
}

Ownership admission exited 0 after owner approval.

