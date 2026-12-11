Phase 2 at 87b3a39e99df79ab0581c22fb618c673892905bd
diff --git a/.devtools/ontology/mappings.json b/.devtools/ontology/mappings.json
index 92843def..f23720e9 100644
--- a/.devtools/ontology/mappings.json
+++ b/.devtools/ontology/mappings.json
@@ -487,10 +487,10 @@
     ],
     "evidence": [
       {
-        "end": 272,
+        "end": 274,
         "path": "devtools/build_plugins.py",
-        "sha256": "ed896a1c27985fb06db97c0e707799d04b32961ef2ab47c3f34f5937b77fdf23",
-        "start": 265
+        "sha256": "38f5073e05b84af010f3c9997b2e706de41d962cf84d143ad9cfdee7994e9155",
+        "start": 267
       },
       {
         "end": 7,
@@ -508,9 +508,9 @@
     "id": "plugins.build",
     "relation": "owns",
     "responsibility": "plugins.artifact_generation",
-    "review_sha256": "5d72e18618181776298d84cfab9288bb4f2882159d520d8a00aff3f534d8b43f",
+    "review_sha256": "0c9265d64e6afb2b00900e585586577cdae7aa065a5e9df0efc081a3de417fd7",
     "reviewer": "vasiloglou",
-    "ruling": "bootstrap-plugins.build-1"
+    "ruling": "gnd-application-skill-plugins.build"
   },
   {
     "assertion": "Bump the shipped plugin version and tag and publish a verified release.",
diff --git a/.devtools/ontology/reviews/plugins.build.json b/.devtools/ontology/reviews/plugins.build.json
index 051cdc24..0eabc630 100644
--- a/.devtools/ontology/reviews/plugins.build.json
+++ b/.devtools/ontology/reviews/plugins.build.json
@@ -2,7 +2,7 @@
   "author": "codex",
   "disposition": "accepted",
   "format": "devtools-ontology-review/1",
-  "mapping_sha256": "87602ce64ea3de0c48b56f2e56f34ec57c899afa2e7f23fe3be16816ae592767",
+  "mapping_sha256": "ae93f2b798ce09a32585817c7d62e7b916a025f9e51773435f763af66538d7d7",
   "reviewer": "vasiloglou",
-  "ruling": "bootstrap-plugins.build-1"
+  "ruling": "gnd-application-skill-plugins.build"
 }
diff --git a/README.md b/README.md
index 86f801da..d42d5b20 100644
--- a/README.md
+++ b/README.md
@@ -192,7 +192,7 @@ claude plugin install dvtp@dvt
 
 `dvtp` holds the phase workflow and its helper agents. `dvtm` holds the
 milestone workflow. Each includes the component index, `review-pr`, `coders`,
-`handle-issue`, `dev-handoff`, `dev-takeover` and `disk-cleanup`. Their
+`handle-issue`, `dev-handoff`, `dev-takeover`, `disk-cleanup` and `gnd-application`. Their
 skills and agents are named after the plugin: `/dvtp:process-phase`,
 `dvtp:phase-implementer`, `/dvtp:review-pr`, `/dvtm:review-pr`. `--scope project` records the
 plugin in the project's `.claude/settings.json`, so every teammate gets it.
@@ -307,6 +307,7 @@ The site has the same account with the lanes side by side:
 | `skills/components/` | The component index: the skill (consult, update, build, review) and `scripts/components_index.py`, which generates, checks and searches it, drafts entries for unclaimed files, checks a change before a PR, lists leads for a review, and writes the index as facts. `scripts/rules_check.py` also judges the shipped hand-off rules with GND and checks a project's own rules about its components (layers, and rules it writes) with GND, and reports only what a change added. |
 | `skills/handle-issue/` | How an agent handles a GitHub issue in either workflow: reproduces and classes it, checks the component index, and routes it to a test-first fix in its own pull request, an amendment to the plan, or a reply. It drafts every comment, label, close and new issue and posts only with the owner's approval. |
 | `skills/dev-handoff/`, `skills/dev-takeover/` | Moving unfinished work on a branch to another assistant, account, developer or machine, in either workflow. `dev-handoff/scripts/handoff.py` writes and checks the branch's note, lists and copies the files git ignores between checkouts, lists the hand-offs a machine can take over, and reports whether a checkout and its machine are ready to continue. It commits, pushes and deletes nothing. |
+| [gnd-application](skills/gnd-application/SKILL.md) | On request, turn an approved plan into a new application in an empty directory using a pinned GND revision. Generate the project and verify the model, conformance and public entry point. Each requirement gets replayable evidence. Unbound external lookups leave the plan incomplete. |
 | `skills/disk-cleanup/` | What coding agents leave on the disk, in either workflow: `scripts/disk_cleanup.py scan` reports git worktrees, scratch folders in the temp directory, session history, package caches and build output, each in a tier (safe, review, keep) with its evidence; `scan` reads and changes nothing. `remove` removes the rows the user names, each judged again first, by the tool that owns it. |
 | `skills/adopt-devtools/` | How an agent moves an existing project from its own process skills to these, without losing the project's rules. Read from this checkout; never copied into a project. |
 | `skills/move-from-gsd/` | How an agent moves a project planned with GSD to the phase workflow, keeping its phases, requirements, decisions and history. Read from this checkout; never copied into a project. |
diff --git a/devtools/PLUGIN_VERSION b/devtools/PLUGIN_VERSION
index 6667b8e5..5096aa31 100644
--- a/devtools/PLUGIN_VERSION
+++ b/devtools/PLUGIN_VERSION
@@ -1 +1 @@
-0.1.88
+0.1.89
diff --git a/devtools/build_plugins.py b/devtools/build_plugins.py
index d2497cfb..29a28179 100644
--- a/devtools/build_plugins.py
+++ b/devtools/build_plugins.py
@@ -74,6 +74,7 @@ PLUGINS = {
                    "components": "skills/components",
                    "commit-checks": "skills/commit-checks",
                    "coders": "skills/coders",
+                   "gnd-application": "skills/gnd-application",
                    "handle-issue": "skills/handle-issue",
                    "dev-handoff": "skills/dev-handoff",
                    "dev-takeover": "skills/dev-takeover",
@@ -110,6 +111,7 @@ PLUGINS = {
                    "components": "skills/components",
                    "commit-checks": "skills/commit-checks",
                    "coders": "skills/coders",
+                   "gnd-application": "skills/gnd-application",
                    "handle-issue": "skills/handle-issue",
                    "dev-handoff": "skills/dev-handoff",
                    "dev-takeover": "skills/dev-takeover",
diff --git a/docs/adopt.html b/docs/adopt.html
index e366600c..93f92cda 100644
--- a/docs/adopt.html
+++ b/docs/adopt.html
@@ -265,6 +265,7 @@ claude plugin install dvtm@dvt</pre>
       <p>Skills and agents are named after the plugin: <code>/dvtp:process-phase</code>, <code>/dvtp:review-pr</code>, <code>/dvtm:review-pr</code>. A plugin is one copy every project shares, so the project keeps its own files in <code>.devtools/</code>: its rules in <code>.devtools/project.md</code>, and each script&#39;s settings in <code>.devtools/&lt;script&gt;.settings.json</code>, with the same keys a synced copy keeps beside the script. dev-tools takes the milestone plugin this way for its own development, and <a href="https://github.com/vasiloglou/dev-tools/blob/main/.devtools/project.md">its <code>.devtools/project.md</code></a> is a complete example of that file (<a href="milestone.html#own-use">what it holds</a>).</p>
       <p>Codex installs the same plugins from the same marketplace: <code>codex plugin marketplace add vasiloglou/dev-tools</code>, then <code>codex plugin add dvtm@dvt</code>. Codex leaves <code>${CLAUDE_PLUGIN_ROOT}</code> empty, so each skill says where the plugin&#39;s folder is: two levels above its <code>SKILL.md</code>.</p>
       <p>After updating dvtm or dvtp, complete the project upgrade with the <a href="token-accounting.html#post-upgrade">required backfill and replay check for opted-in projects</a>.</p>
+      <p id="gnd-application">To build a new GND application, invoke <code>gnd-application</code> from either plugin or example sync layout. Supply an approved plan, an empty directory and an immutable GND revision. The skill generates the project, checks conformance and exercises its entry point against the model. Its requirement map links each outcome to a replayable case. External predicates support fully bound Boolean lookups. An unbound lookup or unavailable verification leaves the plan incomplete.</p>
       <p>Use the sync instead when you change the skills themselves, run the component index in CI, keep a planning folder other than <code>.planning</code> on the milestone workflow, or want Codex to take the skills for one project only (<code>codex plugin add</code> installs for the user, in every project).</p>
     </div>
   </div>
diff --git a/docs/index.html b/docs/index.html
index cf444ddd..4660e31b 100644
--- a/docs/index.html
+++ b/docs/index.html
@@ -208,7 +208,7 @@ phase_status: not_started</pre></div>
       <span class="num">05</span>
       <h3>One process for every project, and for both agents</h3>
       <p>The skills are kept in one place and copied into each project. An update never overwrites a file you changed without telling you.</p>
-      <p><a href="adopt.html">How a project takes it →</a> · <a href="adopt.html#from-gsd">Coming from GSD →</a></p>
+      <p><a href="adopt.html">How a project takes it →</a> · <a href="adopt.html#from-gsd">Coming from GSD →</a> · <a href="adopt.html#gnd-application">Build a new GND application →</a></p>
     </div>
     <div>
 <div class="term"><div class="bar"><i></i><i></i><i></i><b>shelf · a synced file was edited by hand</b><em>captured</em></div>
diff --git a/examples/milestone-project.devtools.toml b/examples/milestone-project.devtools.toml
index 01d96e9d..483dfffe 100644
--- a/examples/milestone-project.devtools.toml
+++ b/examples/milestone-project.devtools.toml
@@ -161,3 +161,7 @@ dest = ".github/workflows/components-check.yml"
 [[sync]]
 source = "skills/review-panel"
 dest = ".claude/skills/review-panel"
+
+[[sync]]
+source = "skills/gnd-application"
+dest = ".claude/skills/gnd-application"
diff --git a/examples/phase-project.devtools.toml b/examples/phase-project.devtools.toml
index 77fda01a..ab046ec3 100644
--- a/examples/phase-project.devtools.toml
+++ b/examples/phase-project.devtools.toml
@@ -208,3 +208,7 @@ index_script = "scripts/components_index.py"
 [[sync]]
 source = "skills/review-panel"
 dest = ".claude/skills/review-panel"
+
+[[sync]]
+source = "skills/gnd-application"
+dest = ".claude/skills/gnd-application"
diff --git a/skills/gnd-application/SKILL.md b/skills/gnd-application/SKILL.md
new file mode 100644
index 00000000..ee331db5
--- /dev/null
+++ b/skills/gnd-application/SKILL.md
@@ -0,0 +1,115 @@
+---
+name: gnd-application
+description: Use on explicit request to build and verify a new GND application from an approved plan in an empty destination with a pinned GND revision.
+disable-model-invocation: true
+---
+
+# Build a new GND application
+
+Start only when the user selects this workflow. Obtain the approved plan, the empty
+destination, and the immutable GND revision. Inspect the destination including hidden
+files before writing. Stop if it contains anything. Keep input plans and independent
+control results outside that directory. Existing application changes require a different workflow.
+
+## Bind the plan to a model
+
+1. Preserve the approved text and list every requirement ID. For each, write a concrete
+   input and expected observable result before implementation. Resolve ambiguous scope
+   with the user or mark the affected ID unresolved.
+2. Use one project environment for Python, the GND CLI and its library. Check the
+   installed get-nick-done distribution's direct_url.json against the requested source
+   and commit. Record that pin and the replay command. Locate its shipped workflows
+   with the same interpreter:
+
+       python -c "from importlib.resources import files; print(files('gnd') / 'skills')"
+
+3. Read gnd-model/SKILL.md there and follow its gnd-model-from-text procedure
+   for forward design. Use the approved statements for provenance. Produce the ORM
+   model and its verbalization. Express native facts, constraints, operation
+   parameters, preconditions, frame and effects in the model. Check the verbalization
+   against each requirement. Preserve the difference between required and inferred constraints.
+4. Use an external predicate only for a fact the model cannot establish from available
+   inputs. Document its fact type, role names and types, how each role is bound,
+   the authoritative source, why access is needed and the strict Boolean return
+   contract. Represent its observation as a direct fact atom in the operation.
+   Direct calls to Python functions in a model are unsupported. A membership query
+   can answer a fully bound tuple in a direct positive operation precondition.
+   Mark unbound roles, enumeration and static derivations that depend on a partial
+   external relation unresolved. Those uses require a different completeness proof.
+
+## Generate the project and connect its inputs
+
+Follow the installed gnd-build generation and conformance stations
+(gnd-codegen and gnd-conformance, including their contract references).
+From the application root use project-relative paths, for example:
+
+    gnd validate model.orm.yaml
+    gnd codegen model.orm.yaml --out app/
+    gnd conformance model.orm.yaml app/ --format json
+
+Record each exit and save the manifest. Put the public entry point and the host
+bindings in authored extension files, declare the entry point in the architecture
+contract and run conformance again on the finished tree. Require all conformance
+assertions to run and the command to exit 0. Keep generated files under the generator's ownership.
+
+Build the pre-population from the actual native state, including known empty
+relations. Declare a fact type in population.covers only when its entire extension
+is known. A complete native input can be covered. If a decision requires a
+native tuple whose presence or absence is unknown, report verification unavailable.
+One bound service observation leaves the service relation partially known. Keep
+its fact type out of covers.
+
+Keep the declared external fact names separate from the registered providers so
+a missing provider cannot turn an external atom into an empty native relation.
+Read the operation’s preconditions from the model. Supply native facts from the
+native population. For every requested external atom, resolve its typed role
+bindings, look up its named provider and call it with the fully bound tuple.
+Keep the fact name, actual bindings and exact result for each call. A Python result
+must satisfy type(result) is bool. True contributes the bound row, False contributes
+no row for that tuple. Missing provider, source or provider exception, and wrong
+return type each require a distinguishable diagnostic and unavailable verification.
+Retain failed lookup evidence and stop before the transition on an unavailable lookup.
+Let GND evaluate every precondition and compute effects from the observed population.
+
+## Verify the model and exercise the entry point
+
+- Run the pinned population verifier on actual inputs (for an authored fixture,
+  use gnd verify MODEL POPULATION --no-extraction --format json). Inspect its
+  verdicts and exit band. Exercise required empty relations as empty. Report vacuous,
+  inadequate and indeterminate results with their locators. Preserve the approved
+  constraints and input state even when a stronger verdict would be convenient.
+- Execute the pinned transition using the same model and pre-population. For the
+  Python API, load the model and population, build steps_schema 1 with model_digest,
+  operations_digest and each operation's ID and bindings, then call
+  gnd.api.transition(model, pre, steps). Retain the raw report for each case.
+- Publish an effect only for outcome accepted, integer exit_code 0 and
+  acceptance_ready exactly True. First verify that the computed post contains
+  the exact required effect for the bound arguments, including role types.
+  A violated outcome with integer exit_code 1 is a denial: retain the failed
+  precondition and its diagnostic. Other bands, inconsistent or malformed reports,
+  checker errors and unexpected effects leave verification incomplete. A violated
+  transition can contain a hypothetical post. Keep diagnostics and reports apart
+  from published effects and leave output and persistent state untouched on failure.
+- Run the public entry point from a clean copy outside the authoring checkout.
+  Exercise acceptance and independently falsify each native and external
+  precondition with the others satisfied. Change the external source alone and
+  replay. Where external predicates are required, exercise missing providers, provider
+  errors and non-Boolean returns.
+  Compare actual lookup evidence, GND verdict, process exit and published effects
+  separately, including the absence of effects on every unsuccessful path.
+
+## Report acceptance
+
+Keep the approved input, runnable source, fixtures, pinned setup and exact commands
+with working directories, stdout, stderr, exits and reports needed for a clean replay.
+For each requirement record its ID and text, implementation path and model element,
+host observation and necessity where applicable, executable case, expected and
+actual outcome, evidence location and status. Compare the set of row IDs with the
+approved set. Report complete only when every required case supplies the agreed
+evidence and every requirement is verified. List unresolved IDs and reasons and
+report incomplete whenever evidence or support falls short.
+
+Evaluate an unsupported extension independently of the supported plan. Preserve
+the extension text, identify the unsupported ID and input role, and record an
+incomplete verdict for that plan. Do not broaden the provider API or manufacture
+rows to satisfy the control.
diff --git a/tests/test_plugins.py b/tests/test_plugins.py
index cf9666e1..30d87d43 100644
--- a/tests/test_plugins.py
+++ b/tests/test_plugins.py
@@ -58,6 +58,14 @@ def test_the_marketplace_lists_each_plugin_folder():
         assert manifest["name"] == entry["name"]
 
 
+@pytest.mark.parametrize("plugin", PLUGINS)
+def test_installed_gnd_application_contains_shared_instructions(installed, plugin):
+    copy, _ = installed(plugin)
+    skill = Path("skills/gnd-application/SKILL.md")
+    assert (copy / skill).is_file()
+    assert (copy / skill).read_text().replace(build_plugins.note(plugin), "", 1) == (ROOT / skill).read_text()
+
+
 @pytest.mark.parametrize("plugin", PLUGINS)
 def test_each_skill_is_named_after_its_folder(plugin):
     skills = sorted((ROOT / "plugins" / plugin / "skills").glob("*/SKILL.md"))
diff --git a/tests/test_sync.py b/tests/test_sync.py
index 37182e3e..f4ce8725 100644
--- a/tests/test_sync.py
+++ b/tests/test_sync.py
@@ -618,20 +618,20 @@ def test_review_pr_finds_process_phase_beside_it_in_the_milestone_example(tmp_pa
 
 
 @pytest.mark.parametrize("example", ["phase-project.devtools.toml", "milestone-project.devtools.toml"])
-def test_both_examples_deliver_handle_issue_and_it_passes_the_skill_check(tmp_path, example):
-    # handle-issue works in either workflow, so each example ships it, and the copy must meet
-    # the phase tool's skill rules (name, description, no backticked file it lacks).
+def test_both_examples_deliver_gnd_application_and_valid_handle_issue(tmp_path, example):
     project = tmp_path / "fresh"
     project.mkdir()
     git(project, "init", "-qb", "main")
     (project / ".devtools.toml").write_text((sync.SOURCE_ROOT / "examples" / example).read_text())
     assert run("apply", "--project", project) == 0
-    skill = project / ".claude/skills/handle-issue"
-    assert (skill / "SKILL.md").is_file()
+    skills = project / ".claude/skills"
+    guidance = Path("gnd-application/SKILL.md")
+    assert (skills / guidance).read_bytes() == (sync.SOURCE_ROOT / "skills" / guidance).read_bytes()
     spec = importlib.util.spec_from_file_location("phase_tool", sync.SOURCE_ROOT / "skills/phase/process-phase/scripts/phase_tool.py")
     phase_tool = importlib.util.module_from_spec(spec)
     spec.loader.exec_module(phase_tool)
-    assert phase_tool.check_skill(project, skill) == []
+    for name in ("handle-issue", "gnd-application"):
+        assert phase_tool.check_skill(project, skills / name) == []
 
 
 @pytest.mark.parametrize("example", ["phase-project.devtools.toml", "milestone-project.devtools.toml"])

Trial implementation and controls
## .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/model.orm.yaml

version: 2
model_id: urn:badge:entry
source: {kind: text-conversation, confidence: standard, mode: one-shot}
object_types:
  - {id: person, name: Person, kind: value, primitive: String}
fact_types:
  - id: enrolled
    reading: "{Person} is enrolled"
    roles: [{role_name: person, object_type: person}]
    constraints: []
  - id: rostered
    reading: "{Person} is on the current shift roster"
    roles: [{role_name: person, object_type: person}]
    constraints: []
  - id: entry
    reading: "{Person} has a recorded entry"
    roles: [{role_name: person, object_type: person}]
    constraints: []
operations:
  - id: record_entry
    reading: "Record an entry for {Person}"
    parameters: [{name: person, object_type: person}]
    preconditions:
      - id: requires_enrollment
        require: [{fact_type: enrolled, bind: {person: "$person"}}]
        modality: alethic
        source: explicit
        status: confirmed
        provenance: {csdp_step: 7, user_quote: "only when the model says that person is enrolled"}
      - id: requires_current_membership
        require: [{fact_type: rostered, bind: {person: "$person"}}]
        modality: alethic
        source: explicit
        status: confirmed
        provenance: {csdp_step: 7, user_quote: "the authoritative shift roster confirms current membership"}
    effects:
      - assert: {fact_type: entry, bind: {person: "$person"}}
    frame: {modality: alethic}
    source: explicit
    status: confirmed
    provenance: {csdp_step: 7, user_quote: "Record an entry for a named person"}


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/badge.py

"""Publish one verified entry on stdout. Retain observations and reports on stderr."""
import argparse
import json
import sys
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
            except Exception as exc:
                call["error"] = str(exc)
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


def main(argv=None, provider_factory=fixture_provider):
    parser = argparse.ArgumentParser()
    parser.add_argument("--person")
    parser.add_argument("--native", type=Path, required=True)
    parser.add_argument("--roster", type=Path)
    opts = parser.parse_args(argv)
    audit = {"lookups": [], "transition_report": None}
    providers = {"rostered": provider_factory(opts.roster)} if provider_factory else {}
    try:
        code, effect = decide(opts.native, {"person": opts.person}, providers, audit)
    except Exception as exc:
        audit.update(status="unavailable", diagnostic=str(exc) if isinstance(exc, Unavailable) else "checker_or_input_error",
                     detail=str(exc))
        code, effect = 2, None
    print(json.dumps(audit), file=sys.stderr)
    if effect is not None:
        print(json.dumps(effect))
    return code


if __name__ == "__main__":
    sys.exit(main())


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/roster.py

"""Fixture implementation of the one-person shift membership service."""
import json


class MissingSource(ValueError):
    pass


def fixture_provider(path):
    def contains(*, person):
        if path is None:
            raise MissingSource("No shift roster supplied")
        members = json.loads(path.read_text())
        if not isinstance(members, list) or any(type(name) is not str for name in members):
            raise ValueError("Expected an array of person names")
        return person in members
    return contains


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/architecture.contract.yaml

# Created once by gnd codegen. This file is yours: regeneration never rewrites it.
# Add modules, required_by links, entry points and smoke rows as the project grows.
contract_version: 1
modules:
  - path: badge.py
    symbols: [{name: main, parameters: [argv, provider_factory]}]
  - path: roster.py
    symbols: [{name: fixture_provider, parameters: [path]}]
artifacts:
  - path: artifacts/model.applicable.json
    required_by: []
  - path: artifacts/model.artifacts.json
    required_by: []
  - path: artifacts/model.projection.schema.json
    required_by: []
  - path: artifacts/model.verbalization.txt
    required_by: []
entry_points:
  - module: badge
    subcommands: []
    flags: [--person, --native, --roster]
    consumes: [enrolled, rostered]
    produces: [entry]
    exits: [{code: 0, meaning: accepted}, {code: 1, meaning: denied}, {code: 2, meaning: unavailable}]
smoke: []


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/replay.py

"""From a trial copy, rebuild, check conformance and test the actual entry point."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
LOG = Path(sys.argv[1]).resolve()
LOG.mkdir(parents=True, exist_ok=True)
ENV = dict(os.environ, PATH=str(Path(sys.executable).parent) + os.pathsep + os.environ['PATH'], PYTHONDONTWRITEBYTECODE="1")
ENV.pop("PYTHONPATH", None)


def record(name, cmd, cwd, expected):
    result = subprocess.run(cmd, cwd=cwd, env=ENV, capture_output=True, text=True)
    for suffix, data in [('stdout', result.stdout), ('stderr', result.stderr)]:
        (LOG / (name + '.' + suffix)).write_text(data)
    meta = dict(cwd=cwd.name, argv=cmd, exit=result.returncode, expected=expected)
    (LOG / (name + '.command.json')).write_text(json.dumps(meta, indent=2) + '\n')
    print(f'{name}: {result.returncode} (expected {expected})', flush=True)
    assert result.returncode == expected, (name, result.stderr)
    return result


def snapshot(path):
    return {p.relative_to(path).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in path.rglob('*') if p.is_file()}


def run(work):
    app = work / "app"
    shutil.copytree(ROOT / 'app', app)
    pin = record("pin", ["python", "-c", "from importlib.metadata import distribution; print(distribution('get-nick-done').read_text('direct_url.json'))"], app, 0)
    info = json.loads(pin.stdout)
    assert info["url"] == "https://github.com/vasiloglou/gnd-public" and info["vcs_info"]["commit_id"] == "391db8dea8f0fd488d1e07fce7fae34d3579bb52"
    gen = work / 'generation'
    gen.mkdir()
    shutil.copy2(app/'model.orm.yaml', gen)
    record("validate", ["gnd", "validate", "model.orm.yaml"], gen, 0)
    record("generate", ["gnd", "codegen", "model.orm.yaml", "--out", "service"], gen, 0)
    manifest = (gen/'service/.gnd-codegen.json').read_bytes()
    assert manifest == (app/'service/.gnd-codegen.json').read_bytes()
    (LOG/'manifest.json').write_bytes(manifest)
    for name, directory in [('initial-conformance',gen),('finished-conformance',app)]:
        r = record(name, ['gnd','conformance','model.orm.yaml','service','--format','json'], directory, 0)
        d=json.loads(r.stdout)
        assert not d['findings'] and len(d['assertions']) == 4 and all(a['ran'] is True for a in d['assertions'])
    r=record('population',['gnd','verify','model.orm.yaml','fixtures/native.json','--no-extraction','--format','json'], app, 0)
    d=json.loads(r.stdout)
    assert d['coverage']['entry']=={'declared':'declared','facts':0} and d['outcome']=='accepted' and d['verdicts']==[]
    def case(name, *, expected=0, result=True, diagnostic=None, obligation=None,
             native='native', person=True, roster='active', provider='fixture'):
        flags=['--native',f'fixtures/{native}.json']
        if person:
            flags += ['--person','Ada']
        if roster:
            flags += ['--roster',f'fixtures/{roster}.json']
        cmd=['python','-m','service.badge']
        if provider != 'fixture':
            factory={'missing':'None','integer':'lambda path: lambda *, person: 1'}[provider]
            cmd=['python','-c',f'from service.badge import main; raise SystemExit(main(provider_factory={factory}))']
        before=snapshot(app)
        r=record(name,cmd+flags,app,expected)
        assert before == snapshot(app)
        audit=json.loads(r.stderr)
        call,=audit['lookups']
        assert call['fact_type']=='rostered' and call['role_types']=={'person':'person'}
        assert call['bindings']==({'person':'Ada'} if person else {})
        report=audit['transition_report']
        if expected == 2:
            assert audit['status']=='unavailable' and audit['diagnostic']==diagnostic and report is None and r.stdout==''
            if provider=='integer':
                assert call['invalid_result_repr']=='1' and call['result_type']=='int'
            return
        assert call['result'] is result and 'rostered' not in audit['pre']['population']['covers']
        assert audit['pre']['facts']['rostered']==([{'person':'Ada'}] if result else [])
        assert audit['pre']['facts']['entry']==[] and report['exit_code']==expected
        assert report['acceptance_ready'] is (expected==0)
        if expected==1:
            assert report['outcome']=='violated' and r.stdout==''
            assert [v['obligation'] for v in audit['failed_preconditions']]==[obligation]
        else:
            assert report['outcome']=='accepted' and json.loads(r.stdout)=={'entry':{'person':'Ada'}}
    active=app/'fixtures/active.json'
    shutil.copyfile(app/'fixtures/on.json',active)
    case('admit')
    shutil.copyfile(app/'fixtures/off.json',active)
    case('roster-denial',expected=1,result=False,obligation='requires_current_membership')
    shutil.copyfile(app/'fixtures/on.json',active)
    case('restored')
    case('native-denial',expected=1,native='unenrolled',obligation='requires_enrollment')
    case('missing-provider',expected=2,provider='missing',diagnostic='missing_provider')
    case('missing-person',expected=2,person=False,diagnostic='missing_or_invalid_role_binding')
    case('missing-source',expected=2,roster=None,diagnostic='missing_source')
    case('unreadable',expected=2,roster='nonexistent',diagnostic='provider_exception')
    case('integer',expected=2,provider='integer',diagnostic='non_boolean')
    d=json.loads(record('U1',['python','../control/evaluate.py'],app,0).stdout)
    assert d['status']=='unresolved' and d['plan']=='incomplete'


with tempfile.TemporaryDirectory() as tmp:
    work=Path(tmp)
    shutil.copytree(ROOT/'evidence/control', work/'control')
    run(work)


## .planning/milestones/gnd-application-skill/notes/phase-2/trial/evidence/control/evaluate.py

"""Evaluate the extension's proposed query against the membership-only interface."""
import inspect
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))
from service.roster import fixture_provider

requirement = (Path(__file__).parent / "extension.md").read_text().strip()
assert requirement.startswith("- U1 ") and "unbound output role" in requirement
provider = fixture_provider(None)
signature = inspect.signature(provider)
try:
    signature.bind()
except TypeError as exc:
    print(json.dumps(dict(id="U1", requirement=requirement, fact_type="rostered",
                          role="person", object_type="person", requested_direction="unbound output",
                          provider_signature=str(signature), supplied_bindings={}, invoked=False,
                          diagnostic=str(exc), reason="A Boolean observation needs one named person. It supplies no people to enumerate.",
                          status="unresolved", plan="incomplete"), indent=2))
else:
    raise AssertionError("Membership unexpectedly accepts an unbound call")

