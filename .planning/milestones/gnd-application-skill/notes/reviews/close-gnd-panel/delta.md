## .planning/milestones/gnd-application-skill/002-phase-1.md

---
milestone: gnd-application-skill
station: "phase-1"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-11
gates:
  - command: "uv run --no-project --python 3.11 --with pytest --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -m pytest tests/test_gnd_application.py -q -rs --junitxml=$TMP/p1-focused.xml"
    exit: 0
    output: "35 passed in 5.42s"
  - command: "phase-1-spec-amendment.md item 4 XML check $TMP/p1-focused.xml"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application.py -q -rs --junitxml=$TMP/p1-ci.xml"
    exit: 0
    output: "35 passed in 5.72s"
  - command: "phase-1-spec-amendment.md item 4 XML check $TMP/p1-ci.xml"
    exit: 0
    output: ""
  - command: "usage_capture.py check --repo . --milestone gnd-application-skill --phase phase-1 --harness codex --session <new-phase-session> [--completed <run>] for each of three turns"
    exit: 0
    output: "Completed checks exited 0 with 21, 24 and 23 observations."
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-skill/notes/phase-1/reach-start.json --output .planning/milestones/gnd-application-skill/notes/phase-1/reach-report.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "gnd review panel request.json --out panel-run --reviewer-timeout 600 --overall-timeout 900 --max-output-bytes 1048576"
    exit: 0
    output: "quorum-established (5 of 6)"
  - command: "gnd review finalize panel-run synthesis.json --out PANEL-REVIEW.md"
    exit: 0
    output: "1 agreed concern, 5 divergent concerns, 1 prioritized fix"
slow_cadence:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  trigger: "Milestone close and close-record CI on main"
  reason: "The example and its focused adapter tests cover phase 1. The broad suite runs once at milestone close."
evidence: omitted from this panel excerpt; full path and digest list retained in the immutable record
---

# Named Boolean predicate in a new GND application

The model names the external fact in the select operation. The application invokes the registered provider with a bound integer and retains the Boolean observation. GND evaluates the precondition and computes the effect. The public command publishes one integer only after an accepted, ready transition selects that integer. The prime probe establishes that this binding works in a new application.

## Phase gates and observations

The model, command and README shipped at cb0fe2b3. The first repair is 8f094979 and the GND panel repair is abc7814d. The worktree-scoped Codex driver checked its own session at entry and the controller checked the completed run after each turn. Only those three new implementation transcripts were supplied to capture. Commands and output above redact private identifiers and abbreviate the temporary test-report directory as $TMP. The CI-style run used a pytest-only interpreter and a pinned gnd tool on PATH. In both environments the JUnit gate required actual executed cases with zero failures, errors or skips.

17 printed 17 and exited 0. 15 exited 1 at prime_only with empty selection output even though the raw report had a hypothetical selected row. The direct external fact had undeclared coverage. Missing, raising, exiting and wrong-type providers made the command exit 2. Broken bindings never reached the checker. A real native uniqueness constraint on an initially empty selected relation produced inadequate, handled as unavailable verification.

## Test case inventory

- test_selection[17-True]
- test_selection[15-False]
- test_binding_failure[missing-missing provider]
- test_binding_failure[raising-provider raised]
- test_binding_failure[invalid-must return bool]
- test_renamed_model_fact
- test_ill_formed_model
- test_unavailable_dependency
- test_invalid_input[non-integer]
- test_invalid_input[no-args]
- test_invalid_input[two-args]
- test_vacuous_native_uniqueness
- test_checker_error[unchecked]
- test_checker_error[internal-error]
- test_missing_selection
- test_provider_exit[0]
- test_provider_exit[1]
- test_provider_exit[lookup unavailable]
- test_provider_interrupt
- test_unsupported_term["number"]
- test_unsupported_term[17]
- test_unsupported_term["$"]
- test_operation_parameter
- test_unsupported_effect
- test_provider_diagnostic[True]
- test_provider_diagnostic[False]
- test_checker_diagnostic[return]
- test_checker_diagnostic[exit]
- test_output_guard[violated-zero-violated]
- test_output_guard[accepted-one-accepted]
- test_output_guard[unready-accepted]
- test_output_guard[truthy-ready-accepted]
- test_output_guard[bool-row-selected]
- test_reject_unpinned_distribution[https://github.com/vasiloglou/gnd-public-0000000000000000000000000000000000000000]
- test_reject_unpinned_distribution[https://example.org/other-391db8dea8f0fd488d1e07fce7fae34d3579bb52]

## Independent review

The first reviewer requested changes. It independently exercised both interpreter layouts on macOS, reproduced the three command exit classes, killed eight defective variants and checked the partial-relation and hypothetical-post assertions. It did not run the full suite, see a separately installed uv tool, check Windows or observe token capture. Six findings have dispositions in the round 1 findings ledger. The first repair red run had twelve failures, one of which was a wrong test expectation about GND's own validation. For the previously correct output guards, four mutation cases demonstrated the value of the new tests.

## Refactoring review

None needed in existing GND or plugin components. The only application here has a single operation and a single binding. The adapter keeps retrieval of the Boolean distinct from interpretation of the transition report. A second application with different native facts and its own local binding belongs in the installed-skill trial.

## Size and boundary

The new example comprises 28 model lines, 128 command lines and 30 README lines. The 364-line test file includes two dependency layouts, fault injections and mutations of the input model. This exceeds the original 75-line test estimate because the reviewed contract requires subprocess isolation, checker failure controls and a verified dependency revision. The phase establishes a bound Boolean application dispatch at GND 391db8de. It establishes neither an engine callback nor a need for Python to compute primality. Raw reports can contain a hypothetical post for a violation. The first reviewer was one Claude seat. An owner-authorized GND panel subsequently reviewed the repaired commit. Publication, unbound relations and the effectiveness of the installed skill are outside this phase.

## Refuted premises and open questions

Provider process exits did masquerade as success or ordinary rejection in cb0fe2b3. The regression now distinguishes both. Merely importing GND also allowed a different revision to qualify for the verification gate. The two source-provenance cases reproduce that failure. Neither repair changes the approved plan. The remaining milestone question is whether a clean consumer can use the shared instructions to produce and verify the badge application; phase 2 owns its trial.

## GND panel and disposition

The owner authorized the GND panel on repair 8f094979 with a minimum of three valid responses and resolution of all blocking findings. Five of six returned valid responses. The shared concern reproduced when a rejected provider wrote 99 directly to stdout. The repair at abc7814d directs descriptor-level diagnostics to stderr during synchronous CLI verification, then restores stdout for the verified selection. The test exercises an inheriting child process. An injected checker exit also maps to unavailable verification. This is a single-process CLI boundary, not an isolation mechanism for hostile code. The panel did not read the later repair. Its regression controls ran in both environments. See reviews/phase-1-gnd-panel/FINDINGS.md in the notes directory for all seven concerns and the repeated mutation. Delegated phase ruling: P1.1–3 are met. Phase 2 owns B1–B5 and U1.


## .planning/milestones/gnd-application-skill/003-phase-2.md

---
milestone: gnd-application-skill
station: "phase-2"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-11
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q -rs"
    exit: 0
    output: "191 passed in 50.42s"
  - command: "python -m pytest tests/test_gnd_application.py tests/test_plugins.py tests/test_sync.py -q -rs (configured Python 3.11)"
    exit: 0
    output: "226 passed in 54.07s"
  - command: "python evidence/replay.py <fresh-output-directory> in a clean archive of the badge trial at 571c60a9"
    exit: 0
    output: "26 commands matched expected exits; requirement sets match"
  - command: "gnd review panel request.json --out panel-run --reviewer-timeout 660 --overall-timeout 900 --max-output-bytes 1048576"
    exit: 0
    output: "{\"advisory\":true,\"attempted_reviewer_ids\":[\"claude\",\"codex\",\"qwen\",\"gemini\",\"kimi\",\"glm\"],\"command\":\"review panel\",\"gnd_version\":\"0.7.1\",\"outcome\":\"quorum-established\",\"quorum_met\":true,\"request_kind\":\"spec-results-delta\",\"request_sha256\":\"37f11003683ae5f4ae65f237602175c5ca1b36f7a63bf8acc362d93d8911c9c6\",\"required_successes\":3,\"reviewed_artifacts_unchanged\":true,\"reviewer_effort\":\"xhigh\",\"reviewer_statuses\":[{\"reviewer_id\":\"claude\",\"status\":\"nonzero\"},{\"reviewer_id\":\"codex\",\"status\":\"success\"},{\"reviewer_id\":\"qwen\",\"status\":\"success\"},{\"reviewer_id\":\"gemini\",\"status\":\"success\"},{\"reviewer_id\":\"kimi\",\"status\":\"success\"},{\"reviewer_id\":\"glm\",\"status\":\"success\"}],\"run_directory\":\"panel-run\",\"run_sha256\":\"5f855afe26a8886cfded9d837aa6cff64afde1ba3ca501cc365d101e9b289769\",\"schema_version\":1,\"successful_reviewer_ids\":[\"codex\",\"qwen\",\"gemini\",\"kimi\",\"glm\"],\"tool\":\"gnd\"}"
  - command: "gnd review finalize panel-run synthesis.json --out PANEL-REVIEW.md"
    exit: 0
    output: "quorum-established; 2 agreed groups and 7 divergent concerns"
  - command: "python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "python plugins/dvtm/skills/components/scripts/ontology_admission.py --root . start --kind milestone --target ci-ownership-check"
    exit: 0
    output: "{\"action\": \"start\", \"current_receipt_sha256\": \"5b3ec3172351c11784f5498bce18d2b5a55b8e522a40e45532848c9f3a1a4ac8\", \"id\": \"da0fe7740a942981c2f7051ca0bb8584524855f23d9d730606c0bead03fe2faf\", \"kind\": \"milestone\", \"receipt_sha256\": \"bb740c3193f2bfacf6d11fc974d872d9abd3c99f6307217a1a7a64e3d6fe27fd\", \"reuse\": true, \"status\": \"admitted\", \"target\": \"ci-ownership-check\"}"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-skill/notes/phase-2/reach-start.json --output .planning/milestones/gnd-application-skill/notes/phase-2/reach-report.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "check.py --staged"
    exit: 0
    output: "component index exited 0; component search exited 0"
  - command: "check.py --range origin/main..571c60a9"
    exit: 0
    output: "component index exited 0; component search exited 0"
  - command: "usage_capture.py check --repo . --milestone gnd-application-skill --phase phase-2 --harness codex --session <session> [--completed <run>]"
    exit: 0
    output: "Four entry/completed checks exited 0; observations 26, 15, 26, 14."
slow_cadence:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  trigger: "Milestone close and close-record CI on main"
  reason: "The milestone close owns the full-suite selection. These phase gates cover new packaging, actual consumer execution, and the reviewed fault controls."
evidence: omitted from this panel excerpt; full path and digest list retained in the immutable record
---

# Installed GND application skill and independent badge trial

The opt-in gnd-application skill ships in both plugin distributions and both example sync configurations. The two installed plugin copies add their distribution-specific installation note to the same canonical guidance. On a new badge-entry plan, the independent consumer produced a GND model, generated application, evidence of bound roster lookups, and a requirement-by-requirement verdict. The independent replay matched all 26 expected command exits.

## What shipped and why

Issue 113 asked for a workflow for new GND applications that uses native behavior first and binds nameable project computations where needed. The observed direct-call refusal, hypothetical post on a violation, missing versus false observation and direct stdout leak account for the wording in skills/gnd-application/SKILL.md. The skill asks for an approved plan, an empty destination, a pinned GND revision and explicit sources for host observations. It reuses GND modeling, code generation, conformance and transition verification. The builder and sync examples handle packaging. The final canonical skill is 129 lines against the 80–150 line estimate. The badge adapter is 164 lines, its replay driver is 196 lines and the tracked trial contains 114 files including each command and both output streams.

## Measured criteria

- P2.1. The consumer used a fresh local cache installation and an empty app directory, given the pinned tool, installed instructions, badge plan and evidence path. It generated and ran a badge application without author coaching. The independent generation trial preceded the later fault-injection repairs. A second clean U1 consumer used the installed instructions with only the extension and membership contract. The fresh archive replay at 571c60a9 reran the standalone control, manifest generation, model validation, both conformance checks and the public entry point.
- P2.2. The approved plan and report each have exactly B1–B5 and U1. An enrolled person on the roster was admitted. Changing the roster alone denied and then restored entry. An unenrolled but rostered person was denied on the native precondition. These came from GND verdicts. Missing, unavailable and invalid observations were retained separately. The initially empty, covered entry relation was verified. U1 was unresolved because the service requires a bound String and returns Boolean. The unsupported query exited 1 and the supported counterfactual exited 0. The supported plan is complete and the extended plan is incomplete.
- P2.3. The distribution cases first failed on the baseline and then verified both plugin copies and both sync configurations. Generated bytes, strict component index, reachability, staged checks and range checks exited 0. The owner approved the plugins.build assertion after the source changed. The CI admission command exited 0 on the committed ruling. The local release counter was bumped to 0.1.91 above the observed 0.1.90 tag.

The four measured phase 2 driver turns recorded successful entry and completion checks. Observations were 26 for authoring, 15 for the independent badge trial, 26 for the CLI repair and 14 for the independent U1 repair. Only the newly created worktree-scoped phase sessions supplied capture evidence. Private identifiers are elided in the command above.

## Review and findings

Five of six GND reviewers returned valid responses for 87b3a39e, meeting the owner’s quorum of three. The independent panel examined a selected packet. Two reported blockers did not reproduce in the pinned Git tree. Its test module compiled without error, and the full trial archive contained the fixtures and replayed successfully. The U1 import dependency did reproduce and was repaired at 571c60a9. Factory handling and noisy providers were verified in 82da231d. The panel did not read these later bytes. The revised standalone trial, counterfactual and clean-copy replay are the regression evidence for the repairs. See the findings ledger for the disposition of all eleven concerns.

## Refactoring review

None needed in the shared builder, sync tool or GND runtime. The requirements changed only the existing registries and instructions. The two demonstration hosts have different input models and output contracts; with just two independent examples and no shared downstream runtime dependency, the phase leaves the implementation with each consumer. The standalone capability check intentionally has no import from the badge app.

## Boundaries, refuted premises and open questions

The original U1 signature check depended on the supported app and could not run alone. The corrected control derives compatibility from declared inputs and outputs and verifies the opposite result for a supported query. The phase does not establish unbound enumeration, a native engine callback, live roster integration, a registry installation or platform-wide CI. The one-candidate operating boundary for previous provider isolation continued to matter for the second application's synchronous CLI. Neither finding widened the approved scope. The milestone close owns the broad-suite evidence, remaining question sweep and separate panel ruling. No phase acceptance blocker is carried.


## .planning/milestones/gnd-application-skill/004-phase-2-evidence.md

---
milestone: gnd-application-skill
station: "phase-2-evidence"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2-evidence
date: 2026-12-11
gates:
  - command: "Compare the 003-phase-2 evidence rows with git ls-tree -r 72fdb172, then hash git show 72fdb172:<path> for every tracked row"
    exit: 0
    output: "146 tracked digests verified; 2 untracked Python cache files excluded."
evidence: omitted from this panel excerpt; full path and digest list retained in the immutable record
---

# Corrected phase 2 evidence inventory

Record 003 enumerated the trial directory from disk. That included two locally generated Python bytecode files under app/service/__pycache__ alongside committed source and results. Neither cache file belongs to the replay bundle. The corrected inventory is notes/phase-2/tracked-evidence.json. It identifies both exclusions and the original Git revision. All 146 tracked evidence digests matched their Git objects, and the original trial archive contained 114 tracked files. Records 001 and 002 independently reproduced all 14 and 33 digests respectively.

The correction is limited to the evidence inventory. The clean-archive replay, panel quorum, findings dispositions and phase 2 ruling were all based on tracked inputs. The clean checkout verified admission, normal denials, unavailable results and the independent U1 control without either cache. No new product behavior or residual is introduced.


## skills/gnd-application/SKILL.md

---
name: gnd-application
description: Use on explicit request to build and verify a new GND application from an approved plan in an empty destination with a pinned GND revision.
disable-model-invocation: true
---

# Build a new GND application

Start only when the user selects this workflow. Obtain the approved plan, the empty
destination, and the immutable GND revision. Inspect the destination including hidden
files before writing. Stop if it contains anything. Keep input plans and independent
control results outside that directory. Existing application changes require a different workflow.

## Bind the plan to a model

1. Preserve the approved text and list every requirement ID. For each, write a concrete
   input and expected observable result before implementation. Resolve ambiguous scope
   with the user or mark the affected ID unresolved.
2. Use one project environment for Python, the GND CLI and its library. Check the
   installed get-nick-done distribution's direct_url.json against the requested source
   and commit. Record that pin and the replay command. Locate its shipped workflows
   with the same interpreter:

       python -c "from importlib.resources import files; print(files('gnd') / 'skills')"

3. Read gnd-model/SKILL.md there and follow its gnd-model-from-text procedure
   for forward design. Use the approved statements for provenance. Produce the ORM
   model and its verbalization. Express native facts, constraints, operation
   parameters, preconditions, frame and effects in the model. Check the verbalization
   against each requirement. Preserve the difference between required and inferred constraints.
4. Use an external predicate only for a fact the model cannot establish from available
   inputs. Document its fact type, role names and types, how each role is bound,
   the authoritative source, why access is needed and the strict Boolean return
   contract. Represent its observation as a direct fact atom in the operation.
   Direct calls to Python functions in a model are unsupported. A membership query
   can answer a fully bound tuple in a direct positive operation precondition.
   Mark unbound roles, enumeration and static derivations that depend on a partial
   external relation unresolved. Those uses require a different completeness proof.

## Generate the project and connect its inputs

Follow the installed gnd-build generation and conformance stations
(gnd-codegen and gnd-conformance, including their contract references).
From the application root use project-relative paths, for example:

    gnd validate model.orm.yaml
    gnd codegen model.orm.yaml --out app/
    gnd conformance model.orm.yaml app/ --format json

Record each exit and save the manifest. Put the public entry point and the host
bindings in authored extension files, declare the entry point in the architecture
contract and run conformance again on the finished tree. Require all conformance
assertions to run and the command to exit 0. Keep generated files under the generator's ownership.

Build the pre-population from the actual native state, including known empty
relations. Declare a fact type in population.covers only when its entire extension
is known. A complete native input can be covered. If a decision requires a
native tuple whose presence or absence is unknown, report verification unavailable.
One bound service observation leaves the service relation partially known. Keep
its fact type out of covers.

Keep the declared external fact names separate from the registered providers so
a missing provider cannot turn an external atom into an empty native relation.
Read the operation’s preconditions from the model. Supply native facts from the
native population. For every requested external atom, resolve its typed role
bindings, look up its named provider and call it with the fully bound tuple.
Keep the fact name, actual bindings and exact result for each call. A Python result
must satisfy type(result) is bool. True contributes the bound row, False contributes
no row for that tuple. Missing provider, source or provider exception, and wrong
return type each require a distinguishable diagnostic and unavailable verification.
Retain failed lookup evidence and stop before the transition on an unavailable lookup.
Guard provider construction as well as each bound call. In Python, handle ordinary
exceptions and SystemExit (including code 0) as unavailable. Preserve the failure
stage, type and detail, and let KeyboardInterrupt propagate.

Let GND evaluate every precondition and compute effects from the observed population.

## Verify the model and exercise the entry point

- Run the pinned population verifier on actual inputs (for an authored fixture,
  use gnd verify MODEL POPULATION --no-extraction --format json). Inspect its
  verdicts and exit band. Exercise required empty relations as empty. Report vacuous,
  inadequate and indeterminate results with their locators. Preserve the approved
  constraints and input state even when a stronger verdict would be convenient.
- Execute the pinned transition using the same model and pre-population. For the
  Python API, load the model and population, build steps_schema 1 with model_digest,
  operations_digest and each operation's ID and bindings, then call
  gnd.api.transition(model, pre, steps). Retain the raw report for each case.
- Publish an effect only for outcome accepted, integer exit_code 0 and
  acceptance_ready exactly True. First verify that the computed post contains
  the exact required effect for the bound arguments, including role types.
  A violated outcome with integer exit_code 1 is a denial: retain the failed
  precondition and its diagnostic. Other bands, inconsistent or malformed reports,
  checker errors and unexpected effects leave verification incomplete. A violated
  transition can contain a hypothetical post. Keep diagnostics and reports apart
  from published effects and leave output and persistent state untouched on failure.
- Reserve CLI stdout for the accepted effect. Before constructing providers or
  invoking the checker, flush and divert diagnostic output for the whole decision.
  In a single-process CLI, save and redirect the underlying descriptors, including
  fd 1, so direct writes and inherited output follow the same rule. Flush and
  restore the descriptors on every exit before publishing. If stderr is a JSON
  audit, capture incidental output from both streams and serialize it as a separate
  field, or use a separately verified diagnostic channel.
- Run the public entry point from a clean copy outside the authoring checkout.
  Exercise acceptance and independently falsify each native and external
  precondition with the others satisfied. Change the external source alone and
  replay. Where external predicates are required, exercise missing providers, provider
  errors and non-Boolean returns. Inject a bound false provider that writes an
  effect-shaped value directly to fd 1. Inject a provider and a factory that raise
  SystemExit(0), and a factory that throws an ordinary exception. Read the complete
  audit stream as one document and check stdout bytes and process status independently.
  Compare actual lookup evidence, GND verdict, process exit and published effects
  separately, including the absence of effects on every unsuccessful path.

## Report acceptance

Keep the approved input, runnable source, fixtures, pinned setup and exact commands
with working directories, stdout, stderr, exits and reports needed for a clean replay.
For each requirement record its ID and text, implementation path and model element,
host observation and necessity where applicable, executable case, expected and
actual outcome, evidence location and status. Compare the set of row IDs with the
approved set. Report complete only when every required case supplies the agreed
evidence and every requirement is verified. List unresolved IDs and reasons and
report incomplete whenever evidence or support falls short.

Evaluate an unsupported extension independently of the supported plan. Preserve
the extension text, identify the unsupported ID and input role, and record an
incomplete verdict for that plan. Do not broaden the provider API or manufacture
rows to satisfy the control.


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/badge.py

"""Publish one verified entry on stdout. Retain observations and reports on stderr."""
from contextlib import contextmanager, ExitStack
import argparse
import json
import os
import sys
import tempfile
from pathlib import Path

from gnd import api
from gnd.model import load_model
from gnd.population import load_population_bytes
from gnd.transition import operations_digest, transition_model_identity

if __package__:
    from .roster import MissingSource, fixture_provider
else:
    from roster import MissingSource, fixture_provider

EXTERNAL = {"rostered": {"person": "person"}}
MODEL = Path(__file__).resolve().parents[1] / "model.orm.yaml"


class Unavailable(ValueError):
    pass


def observe(op, bindings, population, providers, audit):
    facts = population["facts"]
    covers = set(population["population"]["covers"])
    if covers != {"enrolled", "entry"} or set(facts) != covers:
        raise Unavailable("incomplete_native_state")
    params = {p["name"]: p["object_type"] for p in op["parameters"]}
    for condition in op["preconditions"]:
        for atom in condition["require"]:
            name = atom["fact_type"]
            if name in covers:
                continue
            roles = EXTERNAL[name]
            row = {}
            call = {"fact_type": name, "bindings": row, "role_types": roles}
            audit["lookups"].append(call)
            for role, expected_type in roles.items():
                term = atom["bind"][role]
                param = term.removeprefix("$")
                value = bindings.get(param)
                if not term.startswith("$") or params.get(param) != expected_type or type(value) is not str or not value.strip():
                    raise Unavailable("missing_or_invalid_role_binding")
                row[role] = value
            if name not in providers:
                raise Unavailable("missing_provider")
            try:
                result = providers[name](**row)
            except MissingSource as exc:
                raise Unavailable("missing_source") from exc
            except (Exception, SystemExit) as exc:
                call.update(error_type=type(exc).__name__, error=str(exc))
                raise Unavailable("provider_exception") from exc
            call["result_type"] = type(result).__name__
            if type(result) is not bool:
                call["invalid_result_repr"] = repr(result)
                raise Unavailable("non_boolean")
            call["result"] = result
            facts.setdefault(name, [])
            if result and row not in facts[name]:
                facts[name].append(row)


def decide(native, bindings, providers, audit):
    model = load_model(MODEL)
    op = next(o for o in model.operations if o["id"] == "record_entry")
    pre = json.loads(native.read_text())
    observe(op, bindings, pre, providers, audit)
    pop = load_population_bytes(json.dumps(pre).encode(), source="observed.json", model=model)
    steps = dict(steps_schema=1, model=MODEL.name, model_digest=transition_model_identity(model),
                 operations_digest=operations_digest(model.operations),
                 steps=[dict(op=op["id"], bindings=bindings)])
    audit.update(pre=pre, steps=steps)
    report = api.transition(model, pop, steps)
    audit["transition_report"] = report
    band = report["exit_code"]
    walk = report["transition"]
    step, = walk["steps"]
    if (type(band) is not int or walk["evaluated"] is not True or report["error"] is not None
            or walk["model_digest"] != steps["model_digest"] or walk["operations_digest"] != steps["operations_digest"]
            or step["operation"] != op["id"] or step["bindings"] != bindings):
        raise Unavailable("inconsistent_transition")
    failures = [v for v in step["verdicts"] if v["kind"] == "precondition" and v["verdict"] == "fail"]
    if (report["outcome"], band) == ("violated", 1) and report["acceptance_ready"] is False and failures:
        audit.update(status="denied", failed_preconditions=failures)
        return 1, None
    if (report["outcome"], band) != ("accepted", 0) or report["acceptance_ready"] is not True or failures:
        raise Unavailable("transition_incomplete")
    effect = {"person": bindings["person"]}
    expected = {name: list(rows) for name, rows in pre["facts"].items()}
    if effect not in expected["entry"]:
        expected["entry"].append(effect)
    actual = walk["computed_post"]["facts"]
    def canonical(rows):
        return sorted(json.dumps(row, sort_keys=True) for row in rows)
    if set(expected) != set(actual) or any(canonical(rows) != canonical(actual[k]) for k, rows in expected.items()):
        raise Unavailable("unexpected_effect")
    audit["status"] = "accepted"
    return 0, {"entry": next(row for row in actual["entry"] if row == effect)}


@contextmanager
def cli_diagnostics(audit):
    """Capture both CLI descriptors until the decision is ready to publish."""
    with tempfile.TemporaryFile() as output:
        with ExitStack() as restore:
            for stream, fd in ((sys.stdout, 1), (sys.stderr, 2)):
                stream.flush()
                saved = restore.enter_context(os.fdopen(os.dup(fd), "wb"))
                inheritable = os.get_inheritable(fd)
                os.dup2(output.fileno(), fd, inheritable=inheritable)
                restore.callback(os.dup2, saved.fileno(), fd, inheritable=inheritable)
                restore.callback(stream.flush)
            yield
        output.seek(0)
        data = output.read()
        if data:
            audit["diagnostics"] = data.decode("utf-8", errors="backslashreplace")


class BadgeArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        raise argparse.ArgumentError(None, message)


def main(argv=None, provider_factory=fixture_provider):
    parser = BadgeArgumentParser()
    parser.add_argument("--person")
    parser.add_argument("--native", type=Path, required=True)
    parser.add_argument("--roster", type=Path)
    audit = {"lookups": [], "transition_report": None}
    try:
        opts = parser.parse_args(argv)
    except argparse.ArgumentError as exc:
        audit.update(status="unavailable", diagnostic="invalid_arguments", detail=str(exc))
        print(json.dumps(audit), file=sys.stderr)
        return 2
    with cli_diagnostics(audit):
        try:
            providers = {"rostered": provider_factory(opts.roster)} if provider_factory is not None else {}
        except (Exception, SystemExit) as exc:
            audit.update(status="unavailable", diagnostic="factory_exception",
                         detail=f"{type(exc).__name__}: {exc}")
            code, effect = 2, None
        else:
            try:
                code, effect = decide(opts.native, {"person": opts.person}, providers, audit)
            except (Exception, SystemExit) as exc:
                audit.update(status="unavailable", diagnostic=str(exc) if isinstance(exc, Unavailable) else "checker_or_input_error",
                             detail=str(exc))
                code, effect = 2, None
    print(json.dumps(audit), file=sys.stderr)
    if effect is not None:
        print(json.dumps(effect))
    return code


if __name__ == "__main__":
    sys.exit(main())


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/control/evaluate.py

"""Check whether a declared request can be answered by a service signature."""
import json
import sys
from pathlib import Path

capabilities, request = (json.loads(Path(name).read_text()) for name in sys.argv[1:])
signature = capabilities[request["service"]]
issues = []
for role, kind in signature["inputs"].items():
    if role not in request["bindings"]:
        issues.append(f"unbound required input: {kind} {role}")
    elif kind != "String" or type(request["bindings"][role]) is not str:
        issues.append(f"incompatible binding: {kind} {role}")
for role in request["bindings"].keys() - signature["inputs"].keys():
    issues.append(f"undeclared input: {role}")
if request["output"] != signature["output"]:
    issues.append(f"requested {request['output']}, service returns {signature['output']}")
print(json.dumps({"request": request, "capability": signature, "issues": issues,
                  "unresolved": [request["id"]] if issues else [],
                  "verdict": "incomplete" if issues else "supported"}, indent=2))
sys.exit(1 if issues else 0)


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/control/capabilities.json

{
  "roster": {
    "inputs": {"person": "String"},
    "output": "Boolean"
  }
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/control/extension.json

{"id":"U1","service":"roster","bindings":{},"output":"all String person"}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/control/membership.json

{"id":"counterfactual","service":"roster","bindings":{"person":"Ada"},"output":"Boolean"}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/U1.stdout

{
  "request": {
    "id": "U1",
    "service": "roster",
    "bindings": {},
    "output": "all String person"
  },
  "capability": {
    "inputs": {
      "person": "String"
    },
    "output": "Boolean"
  },
  "issues": [
    "unbound required input: String person",
    "requested all String person, service returns Boolean"
  ],
  "unresolved": [
    "U1"
  ],
  "verdict": "incomplete"
}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/results/bound-membership.stdout

{
  "request": {
    "id": "counterfactual",
    "service": "roster",
    "bindings": {
      "person": "Ada"
    },
    "output": "Boolean"
  },
  "capability": {
    "inputs": {
      "person": "String"
    },
    "output": "Boolean"
  },
  "issues": [],
  "unresolved": [],
  "verdict": "supported"
}
