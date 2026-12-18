---
name: gnd-application
description: Use on explicit request to build and verify a new GND application from an approved plan in an empty destination with a pinned GND revision.
disable-model-invocation: true
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

# Build a new GND application

Use this skill for an authorized new application in an empty destination.
Inspect it including hidden files before writing. Stop if it contains anything.
Confirm the immutable GND revision. Keep plans and independent control results
outside the destination. Existing applications use `gnd-existing-applications`.

Use `phase_tool.py adoption --permit new` with `--milestone NAME`, `--phase NN`
or `--fast-lane ID`. Check the route against the approved plan. In the fast
lane use the owner's requested decision, first consumer and fixed example as
the plan. The route alone grants no permission to build.

For a single Boolean input include `--rule ID FILE.py:FUNCTION FACT=true|false`
for each decision as described in GND-first in
`components/references/rules.md`. Run from the project
root outside any empty generation destination. Use `--route-only` for a
read-only route inspection before applying a richer model.
For an isolated `--rule` change, bind the rule before coding, then repeat
the command with `--verify` in isolation. Stop on missing proof. The full
application procedure below applies when building or migrating an application
or changing its model beyond that single guard.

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
