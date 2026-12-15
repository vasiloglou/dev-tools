# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Round 2 of 2. Check the five repairs first: null execution digest, withheld view with all designations retained, malformed trial isolation, contrasting behavior and pre-freeze checks, and flat quoted plan bindings. Try to refute C4 and T1–T7 in the dev-tools phase 4 diff. Review the shared source and tests first. Check designated fault detection, withheld controls, independent anchors, subject roles, priority and coverage, compatibility and malformed input. The full example remains inadequate due to inherited C2 gaps. A complete generic fixture can support a correct candidate. Give numbered findings F1, F2 etc with concrete inputs, or state no findings. Name what you verified and could not verify. Use only supplied dev-tools text.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Approved obligations follow.
# Phase 4 — Validate the measurement with seven controlled faults

Delegated approval (auto=true), 2026-12-14. Implementation requires a fresh measured prompt.

## 2. Provenance

Approved plan §§0–10, 001-plan.md, 002-phase-1-override.md, 003-phase-2.md and 004-phase-3.md at a60f1dfd. Plan-r1 findings 2–6 require independent answers, designated controls, a surviving fault and verdict precedence. Phase-3-r2 approved repairs at 2b92fb60. Its opinion excludes e6328345 and this spec. Record 004 preserves that boundary. The native dependency limitation in record 002 remains open at close. Use the evidence lane without inventing a native receipt.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §4 C4 and §9 | “Detect 7/7 faults on designated controls. Withhold branch controls and require inadequate measurement. Require zero reference mismatches” | T1–T3 |
| §4 r1 and plan-r1 F3 | Seven specific pairings, all cross-branch cases removed in the negative view, individual survivors, no credit for unrelated errors | D1–D2, T1–T4 |
| §§0–3, held-by-checks Q8, records 003 and 004 | Independently judged controls, authentic pinned GND cases, distinct fault and product roles. Preserve missing variants, reductions and trial lineage | T2–T6 |
| §4 r1, §10 and plan-r1 F4–F6 | Separate malformed evidence from inadequate measurement, product defect and support. Retain observed counts. Explicit enforcement only | D3–D4, T3–T6 |
| §§5 and 8, CONTRIBUTING.md | Single shared source, dual installations, both sync paths, pin sites and Gemini diff review | T6–T7, §11 |
| §§6–7 and owner intake | Two predeclared seeds, one measurement per registered trial, real baseline and default timebox unchanged. Zero additional spend. Never change user code or GND | T2–T3, T6 |
| §4 C5–C6 and prior open questions | Retain original discrepancy, rule, subject, inputs, versions and dependency links for later promotion and scope matching. Carry unavailable native replay to close | D4, §9 |

## 4. Standing rules

- Independent expectations. Freeze designations and reviewed answers before executing any subject. T1 mutates an answer and duplicates a control.
- Visible limits. Report seven distinct outcomes, gaps, reference errors and observed product results even if credit is withheld. T2–T5.
- Reproducibility. Bind original manifest and variation IDs, plan, subject code and observations. T2 and T5.
- Compatibility. Preserve paid rules, plain trials, claim controls, old reports and all prior refusals. T6.
- A script change comes with a test. T1–T3 exercise example subjects and measurement, T3–T6 exercise the phase reader, T7 exercises installed probes.
- The plugins are rebuilt, and released under a new version. Run release_plugins.py bump locally and check both exports. No publication.
- A wording change says what prompted it. Explain why an unrelated difference cannot demonstrate detection in trials.md.
- Shared skills stay general. Put lending fault names and policy in examples and fictional tests. Score the declared generic pairings in shared code.
- Both agents read the same file. Exercise Codex and Claude Code sync and the installed phase layouts.
- Captures on the site are real output. No new capture selected.
- The page that describes it is updated too. Add the measurement and product distinction to docs/phase.html.

## 5. Goal

Each seed must detect all seven designated faults and have zero reference mismatches. Removing all cross-desk membership cases must leave ignore-branch undetected, with 6/7 credit and inadequate_measurement. A complete independent fixture with a correct candidate exits 0 in required mode. The same fixture with a wrong candidate exits 1 for product_defect. The real example retains C2 gaps and therefore cannot earn supported merely by detecting seven faults.

## 6. Design

| Capability | Searches and inspected definitions | Decision |
|---|---|---|
| Controlled faults | measurement validation, fault detection, git grep generated, observe, checkout and measure | Adapt the explicit examples/prove-lending subject and adapter. Guarded-case synthesis in rules_check.py targets constraints, not the application |
| Coverage and result | execution variants, challenge evidence, git grep _execution_variants, _challenge_execution and check_challenge | Reuse phase.state strict readers, trial facts, execution links and earlier issue handling |
| Installed checks | probe workflow, installed parity, git grep _execution_probe | Extend plugins.parity with independent measured success and refusal controls |

Search and record reuse decisions before adding modules. Keep the existing generation and two-subject path available. Use the phase-4-corpus controls in the fictional tests. Author a matching, public example control plan under examples/prove-lending, independent of .planning at runtime. Freeze the plan before measuring. Keep input facts separate from the answer key, fault label and control ID.

In examples/prove-lending/subjects.py add faulty_checkout(payload: dict, *, fault: str) -> str. Use explicit local substitutions. Always allow and always deny return their named decision. Ignore branch uses the C3 faulty implementation. Read future counts grants after the checkout instant. Ignore availability disregards the existing loan. Literal patron accepts the original identifier and wrongly rejects the renamed eligible member. Unknown as deny changes only the unknown result. Each fault must be independently demonstrable using a relevant case and a contrasting control, where applicable. Do not switch behavior by case ID or consume the answer file. Unknown fault names are errors.

In examples/prove-lending/experiment.py extend measure(trial: Path, *, validate_faults: bool = False) -> dict. Add --validate-faults for the example. Keep the old call valid. Use one generation and one measured invocation per seed in fresh trial folders. Freeze the control plan using the resolved variation rows before subject calls. Supply each subject only a fresh copy of the rendered payload. Collect one observation per case and subject. Reuse C3 reference and ignore-branch observations without executing them twice for scoring. Keep C3 reductions. The other faulty results are measurement controls, separate from product failures. Use the reference implementation as the known-correct candidate for demonstration, with its role stated explicitly. No external commands from evidence.

Check both seeds 17 and 29 independently using existing GND 0.7.1 at the project pin. Share the same 50-case and 30-second per-seed cap across generation, transformations, validation and reduction. Count cases once across subjects and charge every reduction candidate. Include all validation time in elapsed seconds. Stop on either limit, retain partial observations and report truncation. Never refreeze criteria after seeing results. Keep original trial folders immutable. The withheld view is a controlled subset of the same measurements. Verify every remaining ignore-branch result against the reference and explicitly identify which case IDs were withheld. A different error on an unrelated case never detects this fault.

In skills/phase/process-phase/scripts/phase_tool.py add _challenge_validation(folder: Path, *, execution: dict, cases: dict, answers: dict, observations: dict) -> dict. Adapt _challenge_execution, _challenge_manifest and check_challenge to propagate structured counts, failures and status. Preserve existing C2 and C3 reports without validation. Keep the existing check --prove command. Validate artifacts as data only. Use references/trials.md as the normative home for order, field names and exit behavior.

Versioned additions, with one illustrative pairing and one observation shown. Replace angle-bracket values with actual lowercase SHA-256 digests or IDs. Keep C3 execution.json version 1 as written. Retain raw file digest links to the original execution in the new validation report.

    fault-plan.json
    {"version":1,"trial":"EXP-001-trial","manifest_sha256":"<hex>","variations_sha256":"<hex>","subjects_sha256":"<hex>","candidate":"reference","controls":[{"fault":"always-allow","case":"<variation id>","expected":"deny","faulty":"allow"}]}

    fault-observations.json
    {"rows":[{"id":"<variation id>","subject":"always-allow","observed":"allow"}]}

    validation.json
    {"version":1,"trial":"EXP-001-trial","execution_sha256":"<hex>","plan_sha256":"<hex>","observations_sha256":"<hex>","withheld":["<variation id>"]}

Freeze the SHA-256 of the plan separately before measuring. Use the trial's CONTEXT front matter key fault_plan_<trial-id> with the raw lowercase plan hash to anchor each selected trial. Keep this independent of challenge mode. A missing anchor cannot yield support. Changing all report links cannot silently shrink the approved fault set. A foreign, duplicate or malformed binding must be reported. Absent validation and absent binding retain C2/C3 behavior. Use a dedicated negative fixture for a complete but unbound report.

Plan entries name distinct faulty subjects, one designated case each, and the exact independent and faulty outcomes. Require a nonempty plan, distinct roles and valid IDs. A control’s expected answer must agree with the frozen variation answer and differ from its designated faulty outcome. Names are opaque to shared code. A candidate can be reference or a distinct product subject, never a fault. Reuse already-bound C3 observations for subjects present there. Additional subjects use fault-observations.json. Reject duplicate observations across both sources. Only allow, deny and unknown are decisions. A missing row, invalid response or crash never counts as a detection. Never count an expected unknown as evidence of an ordinary binary decision. Check each trial separately. A second seed cannot repair a gap in the first.

Order for check --prove

1. Preserve all prior issues. Check selection, methods, kept registrations and C2/C3 integrity before reading validation. Validate exact field sets and unique keys, types, file locations, actual raw hashes, IDs, observation pairs, subjects and answer links. Reject malformed or contradictory evidence in required mode with exit 1. Treat an orphan validation artifact as partial evidence. Never follow symlinks or execute saved code.
2. Count reference, candidate and control observations over the declared case set. Detect a fault only if the designated reference agrees with the independent answer and the designated faulty subject gives exactly the predicted different decision. Record each fault as detected, survived or untested. Report numerator and denominator, distinct survivor names, missing controls and mismatches. Do not trust submitted scores. A wrong answer elsewhere earns zero credit on the designated pair.
3. Evaluate the withheld view separately, keeping its original denominator. The primary score uses the full case set. In the withheld view a designated case deliberately removed leaves its fault undetected. Report survived when the faulty subject agrees on the retained nonempty controls. Missing evidence without an executed contrast is untested. Keep the negative view visible without treating it as a failure of the full run.
4. Missing or empty required coverage, missing executions, truncation, incomplete reductions, an unreliable reference, unbound criteria or any undetected required fault yield inadequate_measurement before product comparison. Report product mismatches even then. A valid complete measurement with a wrong candidate yields product_defect. Only full agreement with complete validation yields supported. Required mode exits 0 only when all methods are supported and all earlier gates permit it. Advisory notes preserve prior exits. Older frozen examples cannot gain support by omission.

## 7. Decisions

| ID | Alternatives and cost | Delegated ruling under auto=true, 2026-12-14 |
|---|---|---|
| D1 | Counting any difference overstates detection when the wrong case fails | Score the exact designated outcome against independent and reference answers |
| D2 | Removing controls from the denominator hides a blind spot | Fix the denominator and show full and withheld views separately |
| D3 | Aggregating candidate and faulty mismatches makes a working instrument look defective | Keep roles distinct. Withhold product credit first on measurement gaps. Required enforcement stays opt-in |
| D4 | Self-reported criteria allow an easier plan to replace the original | Pin each trial plan independently. Preserve the original dependency chain and defer imports and locks |

## 8. Verification selection

Tests first on the designated remote host with pinned GND and Python 3.11. Record red and final exits, timing, case counts, revision and review limits.

| ID | Cases and expected results | Gate |
|---|---|---|
| T1 | Seven independent pairs match the approved selectors and split key. Each fault exhibits its own behavior. Invalid name, same outcome, repeated fault, wrong control, altered answer and role overlap refuse | FOCUS |
| T2 | Both registered seeds detect 7/7 with zero reference errors. Distinct stable IDs, exact observation sets, timing, immutable inputs and preserved C3 replays. Full fictional coverage gaps still withhold support | FOCUS |
| T3 | Drop all cross-branch evidence in the negative view. Ignore-branch survives with no retained mismatches, 6/7 and inadequate_measurement. Wrong-case differences, unrelated errors, no retained cases, missing rows, crash and either exhausted cap earn no false credit | FOCUS |
| T4 | Independent complete fixture gives supported and required exit 0. A wrong candidate gives product_defect and exit 1. Reference mismatch plus wrong candidate, surviving fault plus wrong candidate, missing base, missing variant, missing reduction or unexecuted case never yields support. Advisory preserves the prior exit | FOCUS |
| T5 | Duplicate and foreign IDs, stale hashes, invalid encoding, links, unknown fields, nonfinite numbers, partial files, omitted anchor and rebound shorter plan. Exercise changed semantic fields with all dependent hashes recomputed | FOCUS |
| T6 | C1–C3 reports, legacy, paid, native and mixed trial methods, prior failures, multi-trial isolation and both synced clients retain their contracts | FOCUS |
| T7 | Both installed layouts exercise complete support, required refusal and advisory reporting. Mutations erase a paired comparison or bypass adequacy priority and both probes catch them. Check inventory, pins, staged tree, index and reach | PARITY, MUTATION, BUILD, INDEX |

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge -q
    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    bash devtools/ci_local.sh parity

Refresh references/discuss.md, references/trials.md, templates/PROVE.md, docs/phase.html, devtools/plugin_parity.py and tests/fixtures/plugin-parity/cells.json. Inspect devtools/plugin_inventory.json, both generated delivery maps and runner pins in devtools/ci_local.sh and devtools/release_plugins.py. Strict changed index uses a60f1dfd. Merge-base exports use 378d6ef2. Full matrix once at milestone close.

## 9. Outside phase 4

No GND changes, live services, external applications, automatic code generation, universal mutation framework, lock promotion, scope imports, publication or merge. The fault score measures these declared controls only. Do not narrow the full fictional trial to erase known gaps.

## 10. Size

Estimate 200 example lines, 225 reader lines, 350 tests and 115 documentation and parity lines. Count regenerated copies separately.

## 11. Approval instrument

Corpus first. Read phase-4-corpus/README.md and controls.json before answers.json. These hand-judged pairings are independent of any implementation. No separate spec review. Use agy Gemini 4 Neon High for the independent phase diff review on dev-tools material only, existing subscription, no additional spending. No helpers or stream controller approved.

dvt-verification {"driver":"codex","slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
- C2. These shared changes implement them. Generated copies repeat the same logic.
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index 466196a2..4883cf8f 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -91,7 +91,7 @@ WORKFLOW = ".github/workflows/gates.yml"
 WORKFLOW_SHA256 = "9bf8acbae1f2d5d69d54e0e1227989efb127bc3b80922542e71a2ed169a18dc0"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "7fe6e74d851e7003f095cd9ebbe1ea8880efd6da7529804619a77461181db084"
+CASE_SHA256 = "389e226f1c24d16c592e48696c7e1404c8e5fd70c656b350453fb7fdddc9f740"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap", "exposure"},
@@ -1129,7 +1129,60 @@ class Probes:
                 and "checkout/rename 0/1 missing" in advisory[2]
                 and "invalid evidence" in advisory[0] and "inadequate_measurement" in advisory[1],
                 "challenge: expected invalid evidence followed by a frozen corpus in both modes")
-        return advisory, enforced
+        results = self._validation_probe(context, trial, save, run, canonical_hash, frozen, key)
+        return advisory + results, enforced + results
+
+    def _validation_probe(self, context, trial, save, run, canonical_hash, frozen, source):
+        """Separate product agreement, product defects and an ineffective control."""
+        original = context.read_text()
+        manifest = save("manifest.json", frozen)
+        adapter = save("experiment.py", {})
+        subjects = save("subjects.py", {})
+        cases, values = [], {}
+        for name, relation, value in (("base", "identity", {"active": True}),
+                                      ("rename", "preserve", {"active": True, "name": "new"})):
+            row = dict(source=source, variant=name, relation=relation, input_sha256=canonical_hash(value))
+            ident = canonical_hash(dict(**row, adapter_sha256=adapter, manifest_sha256=manifest))
+            cases.append(dict(**row, id=ident))
+            values[ident] = value
+        first, second = values
+        variations = save("variations.json", dict(version=1, manifest_sha256=manifest, adapter_sha256=adapter,
+                          required=["rename"], cases=cases, inputs_sha256=save("variation-inputs.json", values),
+                          expectations_sha256=save("variation-expectations.json", dict.fromkeys(values, "allow"))))
+        frozen_links = dict(version=1, trial=trial, manifest_sha256=manifest, variations_sha256=variations,
+                            subjects_sha256=subjects)
+        control = dict(fault="ignore-branch", case=first, expected="allow", faulty="deny")
+        pin = save("fault-plan.json", dict(**frozen_links, candidate="candidate", controls=[control]))
+        bound = original.replace("trial_home:", f"fault_plan_{trial}: {pin}\ntrial_home:")
+        outcomes = []
+        for status in ("supported", "product_defect", "inadequate_measurement"):
+            wrong = second if status == "inadequate_measurement" else first
+            rows = [dict(id=k, subject=s, manifest_sha256=manifest,
+                         observed="deny" if k == wrong and s == "ignore-branch" else "allow")
+                    for k in values for s in ("reference", "ignore-branch")]
+            replay = dict(id=wrong, source=source, original_input_sha256=canonical_hash(values[wrong]),
+                          subject="ignore-branch", transformations=[], reduced=values[wrong],
+                          expected="allow", observed="deny")
+            execution = save("execution.json", dict(**frozen_links, truncated=False, seconds=1,
+                             observations_sha256=save("observations.json", dict(rows=rows)),
+                             reductions_sha256=save("reductions.json", dict(rows=[replay]))))
+            candidate = [dict(id=k, subject="candidate", observed="allow" if k == first or status == "supported"
+                              else "deny") for k in values]
+            save("validation.json", dict(version=1, trial=trial, plan_sha256=pin, execution_sha256=execution,
+                 observations_sha256=save("fault-observations.json", dict(rows=candidate)), withheld=[]))
+            for required in (False, True):
+                context.write_text(bound.replace("trial_home:", "challenge: required\ntrial_home:") if required else bound)
+                refusal = required and status != "supported"
+                try:
+                    data = run("check", "--prove", "04", code=int(refusal))["data"]
+                except ValueError as exc:
+                    raise ValueError(f"challenge validation: {str(exc).splitlines()[0]}") from exc
+                messages = [r["message"] for r in data["issues"]] if refusal else data["notes"]
+                require(any(m.startswith(f"challenge {trial} {status},") for m in messages),
+                        "challenge validation: wrong score or priority")
+            outcomes.append(status)
+        context.write_text(original)
+        return outcomes
 
     def _execution_probe(self, save, canonical_hash, frozen, key, value, challenge, trial):
         """A measured base case cannot cover a missing required variation."""
diff --git a/examples/prove-lending/experiment.py b/examples/prove-lending/experiment.py
index a2605636..ba9210c0 100644
--- a/examples/prove-lending/experiment.py
+++ b/examples/prove-lending/experiment.py
@@ -6,12 +6,15 @@ import json
 from pathlib import Path
 import re
 import runpy
+import sys
 import time
 
 HERE = Path(__file__).resolve().parent
 generator = runpy.run_path(str(HERE / "generate.py"))
 canonical, sha, save, decide = (generator[k] for k in ("canonical", "sha", "save", "decide"))
-checkout = runpy.run_path(str(HERE / "subjects.py"))["checkout"]
+subject_api = runpy.run_path(str(HERE / "subjects.py"))
+checkout = subject_api["checkout"]
+faulty_checkout = subject_api["faulty_checkout"]
 SUBJECTS = ("reference", "ignore-branch")
 VARIANTS = ("rename", "decimal", "at-checkout", "late", "permuted", "other-desk")
 LIMIT, SECONDS = 50, 30
@@ -164,7 +167,34 @@ def freeze(trial, manifest, inputs, labels, digest):
     return frozen, cases, values, answers
 
 
-def measure(trial: Path) -> dict:
+def freeze_faults(trial, manifest, digest, frozen, subjects, cases, values, answers):
+    """Resolve independently authored controls before any subject sees an input."""
+    selectors = json.loads((HERE / "fault-controls.json").read_bytes())
+    key = json.loads((HERE / "fault-answers.json").read_bytes())
+    names = {"always-allow", "always-deny", "ignore-branch", "read-future", "ignore-availability",
+             "literal-patron", "unknown-as-deny"}
+    if len(selectors) != len(names) or set(key) != names or {s["fault"] for s in selectors} != names:
+        raise ValueError("expected seven distinct faults")
+    sources = {r["id"]: r["variant"] for r in manifest["cases"] if r["obligation"] == "checkout"}
+    controls = []
+    for item in selectors:
+        matches = [r["id"] for r in cases if sources.get(r["source"]) == item["source"]
+                   and r["variant"] == item["variation"]]
+        expected, faulty = key[item["fault"]]
+        if (len(matches) != 1 or answers[matches[0]] != expected or expected == faulty
+                or faulty not in ("allow", "deny", "unknown")):
+            raise ValueError("invalid fault designation")
+        controls.append(dict(fault=item["fault"], case=matches[0], expected=expected, faulty=faulty))
+    plan = dict(version=1, trial=trial.name, manifest_sha256=digest, variations_sha256=frozen,
+                subjects_sha256=subjects, candidate="reference", controls=controls)
+    pin = save(trial / "fault-plan.json", canonical(plan))
+    withheld = sorted(k for k, v in values.items()
+                      if any(int(branch) != int(v["desk"]) for _, branch, _, _ in v["events"] or []))
+    print(f"fault_plan_{trial.name}: {pin}", flush=True, file=sys.stderr)
+    return pin, withheld, [name for name in key if name not in SUBJECTS]
+
+
+def measure(trial: Path, *, validate_faults: bool = False) -> dict:
     start = time.monotonic()
     def read(name, expected=None):
         path = trial / (name + ".json")
@@ -179,6 +209,7 @@ def measure(trial: Path) -> dict:
         raise ValueError("expected trial folder")
     files = {"experiment.py", "subjects.py", "variations.json", "variation-inputs.json",
              "variation-expectations.json", "execution.json", "observations.json", "reductions.json"}
+    files.update(("fault-plan.json", "fault-observations.json", "validation.json"))
     if files.intersection(p.name for p in trial.iterdir()):
         raise FileExistsError("existing execution")
     root, run = read("challenge"), read("run")
@@ -190,6 +221,9 @@ def measure(trial: Path) -> dict:
     labels = read("challenge-expectations", root["expectations_sha256"])
     frozen, cases, values, answers = freeze(trial, manifest, inputs, labels, digest)
     subjects = save(trial / "subjects.py", (HERE / "subjects.py").read_bytes())
+    extra, results = [], []
+    if validate_faults:
+        pin, withheld, extra = freeze_faults(trial, manifest, digest, frozen, subjects, cases, values, answers)
     rows, reductions = [], []
     count = run["count"]
 
@@ -217,19 +251,39 @@ def measure(trial: Path) -> dict:
                                            original_input_sha256=row["input_sha256"], **result))
                     if result.get("incomplete"):
                         raise TimeoutError
+            for fault in extra:
+                if elapsed() >= SECONDS:
+                    raise TimeoutError
+                try:
+                    outcome = faulty_checkout(deepcopy(values[ident]), fault=fault)
+                except Exception as exc:
+                    print(f"{fault} unavailable: {type(exc).__name__}", file=sys.stderr)
+                    truncated = True
+                    break
+                results.append(dict(id=ident, subject=fault, observed=outcome))
+            if truncated:
+                break
     except TimeoutError:
         truncated = True
     observations = save(trial / "observations.json", canonical(dict(rows=rows)))
     minimized = save(trial / "reductions.json", canonical(dict(rows=reductions)))
+    if validate_faults:
+        observations_hash = save(trial / "fault-observations.json", canonical(dict(rows=results)))
     seconds = elapsed()
     report = dict(version=1, trial=trial.name, manifest_sha256=digest, variations_sha256=frozen,
                   subjects_sha256=subjects, observations_sha256=observations, reductions_sha256=minimized,
                   truncated=truncated or seconds >= SECONDS, seconds=seconds)
-    save(trial / "execution.json", canonical(report))
+    execution = save(trial / "execution.json", canonical(report))
+    if validate_faults:
+        validation = dict(version=1, trial=trial.name, plan_sha256=pin, withheld=withheld,
+                          execution_sha256=execution, observations_sha256=observations_hash)
+        save(trial / "validation.json", canonical(validation))
     return report
 
 
 if __name__ == "__main__":
     parser = argparse.ArgumentParser(description=__doc__)
     parser.add_argument("trial", type=Path)
-    print(json.dumps(measure(parser.parse_args().trial)))
+    parser.add_argument("--validate-faults", action="store_true")
+    args = parser.parse_args()
+    print(json.dumps(measure(args.trial, validate_faults=args.validate_faults)))
diff --git a/examples/prove-lending/fault-answers.json b/examples/prove-lending/fault-answers.json
new file mode 100644
index 00000000..5064a0de
--- /dev/null
+++ b/examples/prove-lending/fault-answers.json
@@ -0,0 +1,9 @@
+{
+  "always-allow": ["deny", "allow"],
+  "always-deny": ["allow", "deny"],
+  "ignore-branch": ["deny", "allow"],
+  "read-future": ["deny", "allow"],
+  "ignore-availability": ["deny", "allow"],
+  "literal-patron": ["allow", "deny"],
+  "unknown-as-deny": ["unknown", "deny"]
+}
diff --git a/examples/prove-lending/fault-controls.json b/examples/prove-lending/fault-controls.json
new file mode 100644
index 00000000..da60a40d
--- /dev/null
+++ b/examples/prove-lending/fault-controls.json
@@ -0,0 +1,9 @@
+[
+  {"fault":"always-allow","source":"inactive","variation":"base"},
+  {"fault":"always-deny","source":"eligible","variation":"base"},
+  {"fault":"ignore-branch","source":"other-desk","variation":"base"},
+  {"fault":"read-future","source":"eligible","variation":"late"},
+  {"fault":"ignore-availability","source":"on-loan","variation":"base"},
+  {"fault":"literal-patron","source":"eligible","variation":"rename"},
+  {"fault":"unknown-as-deny","source":"missing-membership","variation":"base"}
+]
diff --git a/examples/prove-lending/subjects.py b/examples/prove-lending/subjects.py
index 18adfff4..3e0f8e08 100644
--- a/examples/prove-lending/subjects.py
+++ b/examples/prove-lending/subjects.py
@@ -38,3 +38,26 @@ def checkout(payload: dict, *, ignore_branch: bool = False) -> str:
     if not found:
         return "deny"
     return "unknown" if missing else "allow"
+
+
+def faulty_checkout(payload: dict, *, fault: str) -> str:
+    """Change one behavior at a time, without access to the control table."""
+    if fault == "always-allow":
+        return "allow"
+    if fault == "always-deny":
+        return "deny"
+    if fault == "ignore-branch":
+        return checkout(payload, ignore_branch=True)
+    if fault == "read-future":
+        grants = payload["events"]
+        if grants is not None:
+            grants = [[op, desk, local, min(tick, payload["checkout"])] for op, desk, local, tick in grants]
+        return checkout(dict(payload, events=grants))
+    if fault == "ignore-availability":
+        return checkout({key: value for key, value in payload.items() if key != "loan"})
+    if fault == "literal-patron":
+        return checkout(payload) if number(payload["local"]) == 7 else "deny"
+    if fault == "unknown-as-deny":
+        decision = checkout(payload)
+        return "deny" if decision == "unknown" else decision
+    raise ValueError("unknown checkout fault")
diff --git a/skills/phase/process-phase/references/discuss.md b/skills/phase/process-phase/references/discuss.md
index 32b14f56..19f18a3a 100644
--- a/skills/phase/process-phase/references/discuss.md
+++ b/skills/phase/process-phase/references/discuss.md
@@ -82,6 +82,9 @@ the artifact check.
    described under “Frozen challenges” in `references/trials.md`.
    Predict which changes should preserve or reverse each decision. Keep
    original inputs and trace each discrepancy to a smaller replay when possible.
+   Before running the subjects, name each deliberate fault and the case
+   that should detect it. Bind the plan digest independently in CONTEXT.
+   See “Validating a measurement” in `references/trials.md`.
 5. **Smallest outcome contract.** Only the targets that held and the outcomes
    the prototype showed matter. Specify locks exactly these. Fill the **method
    record**: one row per Go or Pivot goal with the asset hash, metric
diff --git a/skills/phase/process-phase/references/trials.md b/skills/phase/process-phase/references/trials.md
index 4e7f6e1c..b283f132 100644
--- a/skills/phase/process-phase/references/trials.md
+++ b/skills/phase/process-phase/references/trials.md
@@ -140,6 +140,51 @@ Never send an answer, an oracle observation or a class label to the subject.
    Execution alone still lacks fault validation. Advisory preserves prior
    exits. Required exits 1 while any of these obligations remain.
 
+## Validating a measurement
+
+A faulty subject can disagree on a case unrelated to its intended fault.
+That difference earns no credit. Before execution, designate the exact
+case, its independent answer and the predicted faulty decision. Keep the
+same case set across subjects and never give them the key. Work on
+isolated fixtures. Never change a user's application to simulate a fault.
+
+1. After freezing the variations and before measuring, write
+   `fault-plan.json` in the trial directory. Include version 1, trial,
+   manifest_sha256, variations_sha256 and subjects_sha256 as for execution,
+   candidate (reference or a distinct product name) and a nonempty controls
+   list. Each row contains a unique fault name, case (variation ID),
+   expected and faulty. The independent answer must equal expected and
+   differ from faulty. No fault can also be the reference or candidate.
+   Retain the plan's raw digest outside the run before using results.
+   In CONTEXT front matter bind it under `fault_plan_<trial-id>`, for
+   example `fault_plan_EXP-001-trial: <lowercase SHA-256>`.
+   Use a flat key and digest. Either may have matching single or double
+   quotes. Separate a trailing comment from the digest with whitespace.
+   A conflicting binding invalidates its own trial. Other trials retain
+   their own bindings. Required mode still refuses the phase.
+2. Keep the execution and reductions intact. Supply `fault-observations.json`
+   with a rows list of id, subject and observed for each additional
+   subject and case. Reuse the original reference and ignore-branch rows.
+   Keep each pair once. Never convert a missing result or crash to unknown.
+3. Write `validation.json` last with version 1, trial, execution_sha256,
+   plan_sha256, observations_sha256 (of fault-observations.json) and
+   withheld (distinct variation IDs to exclude in a separate negative
+   control, or an empty list). Use the same file and digest rules as the
+   frozen challenge. No report field supplies a trusted score.
+4. Verify earlier gates, trial, links, IDs, roles and the independent plan
+   digest. A designated fault is detected only when the reference agrees
+   and that fault produces the exact predicted difference on its case.
+   Report survivors, untested cases and mismatches. Recompute the withheld
+   view without shrinking the denominator or changing the primary score.
+5. Report inadequate_measurement first for incomplete coverage, missing
+   results or plan binding, truncation, reference errors or undetected
+   faults. Otherwise a wrong candidate yields product_defect, and full
+   agreement yields supported within the declared scope. Unknown agreement
+   establishes uncertainty handling only. Advisory preserves prior exits.
+   Required exits 1 on malformed evidence or any outstanding obligation.
+   Only supported results for every method can leave an earlier exit 0
+   unchanged. An earlier refusal always stands.
+
 ## Paired claim controls
 
 A lending check that always allows can look right on an active member.
diff --git a/skills/phase/process-phase/scripts/phase_tool.py b/skills/phase/process-phase/scripts/phase_tool.py
index adf49b84..2909b09d 100644
--- a/skills/phase/process-phase/scripts/phase_tool.py
+++ b/skills/phase/process-phase/scripts/phase_tool.py
@@ -2600,7 +2600,10 @@ def _claim_markdown(text):
     return "\n".join(lines)
 
 
-def _control_file(folder, name, expected):
+_REPORT_ROOT = object()
+
+
+def _control_file(folder, name, expected=_REPORT_ROOT):
     """Read exactly the bytes bound by the parent document."""
     def unique(pairs):
         result = dict(pairs)
@@ -2612,7 +2615,7 @@ def _control_file(folder, name, expected):
     if path.is_symlink() or not path.is_file():
         raise ValueError
     raw = path.read_bytes()
-    if not (name in ("challenge.json", "execution.json") and expected is None) and hashlib.sha256(raw).hexdigest() != expected:
+    if not (name in ("challenge.json", "execution.json", "validation.json") and expected is _REPORT_ROOT) and hashlib.sha256(raw).hexdigest() != expected:
         raise ValueError
     obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
     json.dumps(obj, allow_nan=False, ensure_ascii=False).encode()
@@ -2797,25 +2800,158 @@ def _execution_variants(folder, report, manifest, labels):
     for row in cases.values():
         if row["variant"] != "base":
             _execution_require(row["source"] in bases and row["input_sha256"] != bases[row["source"]])
-    coverage = []
+    coverage, complete = [], True
     for ob in manifest["obligations"]:
         name = ob["id"]
         group = {k for k, v in sources.items() if v == name}
         covered = len(group & bases.keys())
+        complete &= bool(group) and covered == len(group)
         coverage.append(f"{name}/base {covered}/{len(group)}" + (" missing" if covered < len(group) else ""))
         for variant in required:
             count = int(any((k, variant) in pairs for k in group))
+            complete &= bool(count)
             coverage.append(f"{name}/{variant} {count}/1" + ("" if count else " missing"))
-    return cases, inputs, answers, coverage
+    return cases, inputs, answers, coverage, complete
+
+
+_VALIDATION_FILES = ("validation.json", "fault-plan.json", "fault-observations.json")
+
+
+def _has_validation(folder):
+    return any((folder / name).exists() or (folder / name).is_symlink() for name in _VALIDATION_FILES)
+
+
+def _fault_score(controls, keys, observations, answers):
+    """Count only a designated difference with an independently confirmed reference."""
+    detected, details = 0, []
+    for control in controls:
+        fault, key = control["fault"], control["case"]
+        actual = observations.get((key, fault))
+        if key not in keys:
+            retained = [k for k in keys if (k, fault) in observations
+                        and observations.get((k, "reference")) == answers[k]]
+            if retained and len(retained) == len(keys) and all(observations[k, fault] == answers[k] for k in keys):
+                details.append(f"{fault} survived")
+            else:
+                details.append(f"{fault} untested")
+        elif actual is None or observations.get((key, "reference")) != answers[key]:
+            details.append(f"{fault} untested")
+        elif actual == control["faulty"]:
+            detected += 1
+            details.append(f"{fault} detected")
+        else:
+            details.append(f"{fault} survived")
+    return detected, ", ".join(details)
+
+
+def _challenge_validation(folder: Path, *, execution: dict, cases: dict, answers: dict, observations: dict) -> dict:
+    """Verify the score from saved observations, never from subject code or submitted totals."""
+    report = _control_file(folder, "validation.json")
+    _execution_fields(report, "version trial execution_sha256 plan_sha256 observations_sha256 withheld")
+    plan = _control_file(folder, "fault-plan.json", report["plan_sha256"])
+    _execution_fields(plan, "version trial manifest_sha256 variations_sha256 subjects_sha256 candidate controls")
+    for doc in (report, plan):
+        _execution_require(type(doc["version"]) is int and doc["version"] == 1 and doc["trial"] == folder.name)
+    _execution_require(_control_file(folder, "execution.json", report["execution_sha256"]) == execution)
+    for field in ("manifest_sha256", "variations_sha256", "subjects_sha256"):
+        _execution_require(plan[field] == execution[field])
+    candidate, controls = plan["candidate"], plan["controls"]
+    _execution_require(isinstance(candidate, str) and candidate.strip() and candidate == candidate.strip()
+                       and candidate != "ignore-branch" and isinstance(controls, list) and controls)
+    names = set()
+    decisions = ("allow", "deny", "unknown")
+    for control in controls:
+        _execution_fields(control, "fault case expected faulty")
+        fault, key = control["fault"], control["case"]
+        _execution_require(isinstance(fault, str) and fault.strip() and fault == fault.strip()
+                           and fault not in names and fault not in ("reference", candidate)
+                           and key in cases and control["expected"] == answers[key]
+                           and control["faulty"] in decisions and control["faulty"] != answers[key])
+        names.add(fault)
+    withheld = report["withheld"]
+    _execution_require(isinstance(withheld, list) and len(set(withheld)) == len(withheld)
+                       and set(withheld) <= cases.keys())
+    extra = _control_file(folder, "fault-observations.json", report["observations_sha256"])
+    _execution_fields(extra, "rows")
+    _execution_require(isinstance(extra["rows"], list))
+    required = names | {"reference", candidate}
+    for row in extra["rows"]:
+        _execution_fields(row, "id subject observed")
+        pair = row["id"], row["subject"]
+        _execution_require(pair[0] in cases and pair[1] in required and pair[1] not in ("reference", "ignore-branch")
+                           and pair not in observations and row["observed"] in decisions)
+        observations[pair] = row["observed"]
+    keys = cases.keys()
+    missing = [(key, subject) for key in keys for subject in sorted(required) if (key, subject) not in observations]
+    def errors(subject, selected):
+        return sum(observations[k, subject] != answers[k] for k in selected if (k, subject) in observations)
+
+    reference, product = errors("reference", keys), errors(candidate, keys)
+    score, details = _fault_score(controls, keys, observations, answers)
+    total = len(controls)
+    counts = [f"{score}/{total} detected", details, f"{reference} reference mismatches",
+              f"{product} candidate mismatches", f"{len(missing)} missing results"]
+    counts.extend(f"{key}/{subject} untested" for key, subject in missing)
+    result = dict(pin=report["plan_sha256"], adequate=bool(keys) and score == total and not reference and not missing,
+                  product=product, summary=", ".join(counts))
+    if withheld:
+        retained = keys - set(withheld)
+        subset, outcomes = _fault_score(controls, retained, observations, answers)
+        sufficient = (bool(retained) and subset == total and not errors("reference", retained)
+                      and not any(key in retained for key, _ in missing))
+        result["withheld"] = dict(summary=f"withheld {subset}/{total}", details=outcomes,
+                                  adequate=sufficient, product=errors(candidate, retained))
+    return result
+
+
+def _measurement_verdict(adequate, mismatches):
+    if not adequate:  # validation priority
+        return "inadequate_measurement"
+    return "product_defect" if mismatches else "supported"
+
+
+def _validation_status(execution, pin, gaps):
+    validation = execution.get("validation")
+    if not validation:
+        _execution_require(pin is None)
+        return "inadequate_measurement"
+    _execution_require(pin is None or pin == validation["pin"])
+    eligible = pin and execution["complete"] and not gaps
+    if "withheld" in validation:
+        view = validation["withheld"]
+        status = _measurement_verdict(eligible and view["adequate"], view["product"])
+        execution["summary"] += f", {view['summary']} {status}, {view['details']}"
+    return _measurement_verdict(eligible and validation["adequate"], validation["product"])
+
+
+def _fault_bindings(front, trials):
+    """Parse plain or quoted flat scalars and isolate conflicts to the named trial."""
+    pins, invalid = {}, set()
+    for line in front or []:
+        if not re.match(r"""^['"]?fault_plan_""", line):
+            continue
+        raw_key, separator, value = line.partition(":")
+        key = raw_key.rstrip()
+        if len(key) >= 2 and key[0] in ("'", '"') and key[0] == key[-1]:
+            key = key[1:-1]
+        trial = key.removeprefix("fault_plan_")
+        match = re.fullmatch(r"""\s*(['"]?)([a-f0-9]{64})\1(?:\s+#.*)?\s*""", value)
+        if not separator or not match or trial not in trials or trial in pins or trial in invalid:
+            invalid.add(trial)
+            pins.pop(trial, None)
+        else:
+            pins[trial] = match[2]
+    return pins, invalid
 
 
-def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dict) -> str:
+def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dict) -> dict:
     """Count both subjects, retaining each discrepancy even when measurement is incomplete."""
     artifacts = ("experiment.py", "subjects.py", "execution.json", "variations.json", "variation-inputs.json",
                  "variation-expectations.json", "observations.json", "reductions.json")
     if not any((folder / n).exists() or (folder / n).is_symlink() for n in artifacts):
-        return "0 executed"
-    report = _control_file(folder, "execution.json", None)
+        _execution_require(not _has_validation(folder))
+        return dict(summary="0 executed")
+    report = _control_file(folder, "execution.json")
     _execution_fields(report, "version trial manifest_sha256 variations_sha256 subjects_sha256 "
                               "observations_sha256 reductions_sha256 truncated seconds")
     _execution_require(type(report["version"]) is int and report["version"] == 1
@@ -2824,7 +2960,7 @@ def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dic
     digest = report["manifest_sha256"]
     _execution_require(_control_file(folder, "manifest.json", digest) == manifest and inputs.keys() == labels.keys())
     _execution_source(folder, "subjects.py", report["subjects_sha256"])
-    cases, values, answers, coverage = _execution_variants(folder, report, manifest, labels)
+    cases, values, answers, coverage, complete = _execution_variants(folder, report, manifest, labels)
 
     def rows(name):
         data = _control_file(folder, name + ".json", report[name + "_sha256"])
@@ -2832,7 +2968,7 @@ def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dic
         _execution_require(isinstance(data["rows"], list))
         return data["rows"]
 
-    pairs, failures = set(), {}
+    pairs, failures = {}, {}
     subjects = ("reference", "ignore-branch")
     for row in rows("observations"):
         _execution_fields(row, "id subject manifest_sha256 observed")
@@ -2840,7 +2976,7 @@ def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dic
         pair = key, row["subject"]
         _execution_require(key in cases and pair not in pairs and row["subject"] in subjects
                            and row["manifest_sha256"] == digest and row["observed"] in ("allow", "deny", "unknown"))
-        pairs.add(pair)
+        pairs[pair] = row["observed"]
         if row["observed"] != answers[key]:
             failures[pair] = row["observed"]
     reduced, incomplete = set(), set()
@@ -2872,10 +3008,15 @@ def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dic
                     counts.append(f"{row['source']}/{row['variant']}/{subject} missing")
     if report["truncated"]:
         counts.append("truncated")
-    return ", ".join(counts + coverage)
+    complete = complete and len(pairs) == total and not report["truncated"]
+    validation = None
+    if _has_validation(folder):
+        validation = _challenge_validation(folder, execution=report, cases=cases, answers=answers, observations=pairs)
+        coverage.append(validation["summary"])
+    return dict(summary=", ".join(counts + coverage), complete=complete, validation=validation)
 
 
-def _challenge_manifest(folder, trial):
+def _challenge_manifest(folder, trial, pin=None):
     """Validate the frozen projection. No application or generator runs during prove."""
     def require(condition):
         if not condition:
@@ -2890,7 +3031,7 @@ def _challenge_manifest(folder, trial):
     def digest(value):
         return isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value)
 
-    report = _control_file(folder, "challenge.json", None)
+    report = _control_file(folder, "challenge.json")
     fields(report, "version trial manifest_sha256 inputs_sha256 expectations_sha256")
     require(report["trial"] == trial)
     manifest = _control_file(folder, "manifest.json", report["manifest_sha256"])
@@ -2967,9 +3108,14 @@ def _challenge_manifest(folder, trial):
         gaps.append(f"{pair[0]}/{pair[1]} 0/{total} {gap['reason']}")
     require(not missing)
     execution = _challenge_execution(folder, manifest, inputs, labels)
+    require(isinstance(execution, dict))
+    status = _validation_status(execution, pin, gaps)
     unit = "case" if len(seen) == 1 else "cases"
-    return (f"{len(seen)} {unit}, {len(generated)} generated, {len(covered)}/{len(required)} variants, "
-            + execution + "".join(", " + gap for gap in gaps))
+    counts = (f"{len(seen)} {unit}, {len(generated)} generated, {len(covered)}/{len(required)} variants, "
+              + execution["summary"] + "".join(", " + gap for gap in gaps))
+    if execution.get("validation") and not pin:
+        counts += ", unbound fault plan"
+    return status, counts
 
 
 def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes: list | None) -> list:
@@ -2990,8 +3136,11 @@ def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes:
     inside = {row["method"] for row in facts.get("method_inside_home", [])}
     if mode == "required" and (not home or not methods or len(inside) != len(methods)):
         messages.append("challenge needs a registered method inside the trial home")
+    trials = {row["trial"] for row in facts.get("method_trial", []) if row["method"] in inside}
+    pins, invalid = _fault_bindings(front, trials)
+    if invalid:
+        messages.append("challenge invalid evidence for fault plan bindings")
     if home:
-        trials = {row["trial"] for row in facts.get("method_trial", []) if row["method"] in inside}
         for trial in sorted(trials):
             required = ("trial", "trial_folder", "closed_trial", "closable_trial", "kept_trial",
                         "answered_trial", "unchanged_conclusions")
@@ -3001,17 +3150,22 @@ def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes:
                 continue
             folder = home / trial
             report = folder / "challenge.json"
-            if not report.exists() and not report.is_symlink() and mode == "advisory":
+            if (not report.exists() and not report.is_symlink() and mode == "advisory"
+                    and trial not in pins and not _has_validation(folder)):
                 continue
             if not all({"trial": trial} in facts.get(key, []) for key in required):
                 messages.append(f"challenge {trial} needs an unchanged kept trial in phase {nn}")
                 continue
             try:
-                counts = _challenge_manifest(folder, trial)
+                status, counts = _challenge_manifest(folder, trial, pins.get(trial))
             except (OSError, ValueError, TypeError, KeyError, RecursionError):
                 messages.append(f"challenge {trial} missing or invalid evidence")
             else:
-                messages.append(f"challenge {trial} inadequate_measurement, {counts}")
+                message = f"challenge {trial} {status}, {counts}"
+                if status != "supported":
+                    messages.append(message)
+                elif notes is not None:
+                    notes.append(message)
     if mode == "required":  # enforce challenge
         return [issue(location, 0, "prove", message) for message in messages]
     if notes is not None:
diff --git a/skills/phase/process-phase/templates/PROVE.md b/skills/phase/process-phase/templates/PROVE.md
index 416616f6..4192e06c 100644
--- a/skills/phase/process-phase/templates/PROVE.md
+++ b/skills/phase/process-phase/templates/PROVE.md
@@ -40,6 +40,10 @@ See references/trials.md. Generation alone cannot justify Go. -->
 Link execution.json, the original discrepancy and its smallest replay.
 Keep gaps and observed mismatches visible even when measurement is inadequate. -->
 
+<!-- For measurement validation, cite fault-plan.json and validation.json.
+Report designated detections, individual survivors, missing observations,
+withheld controls and reference and candidate mismatches separately. -->
+
 ## 5. Smallest outcome contract
 <!-- Only the targets that held (Go, or a Pivot whose measured replacement target held in §3) and the observable outcomes the prototype showed matter. Specify locks exactly these; NN-01 automates this prototype on the same asset and metric. -->
 
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index 84086059..4312c3cc 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -1118,3 +1118,305 @@ def test_variation_future_identifier():
     for evaluate in (api["oracle"], api["checkout"]):
         with pytest.raises(ValueError, match="invalid identifier"):
             evaluate(payload)
+
+
+def fault_context(repo, trial, pin, mode="required"):
+    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
+    anchor = f"fault_plan_{trial}: {pin}\n" if pin else ""
+    context.write_text(f"---\ntrial_home: trials/04\nchallenge: {mode}\n{anchor}---\n")
+    return context
+
+
+def test_fault_controls():
+    import runpy
+    approved = ROOT / ".planning/milestones/prove-experiments/notes/phase-4-corpus"
+    for name in ("controls", "answers"):
+        assert (LENDING / f"fault-{name}.json").read_bytes() == (approved / f"{name}.json").read_bytes()
+    fault = runpy.run_path(str(LENDING / "subjects.py"))["faulty_checkout"]
+    payload = dict(desk=1, local="7", events=[["grant", 1, 7, 10]], checkout=10)
+    for name in json.loads((approved / "answers.json").read_text()):
+        assert fault(payload, fault=name) == ("deny" if name == "always-deny" else "allow")
+    with pytest.raises(ValueError):
+        fault(payload, fault="other")
+
+
+@pytest.mark.skipif(not GND, reason="requires pinned GND synthesis")
+def test_fault_measurement(project):
+    repo, run = project
+    approved = ROOT / ".planning/milestones/prove-experiments/notes/phase-4-corpus"
+    answers = json.loads((approved / "answers.json").read_text())
+    for seed in (17, 29):
+        trial = register(run, plain=True)
+        folder = repo / "trials/04" / trial
+        lending()["generate"](LENDING / "model.json", folder, seed=seed)
+        report = experiment()["measure"](folder, validate_faults=True)
+        assert not report["truncated"] and report["seconds"] <= 30
+        def read(name):
+            return json.loads((folder / (name + ".json")).read_text())
+        plan, validation = read("fault-plan"), read("validation")
+        assert {x["fault"]: [x["expected"], x["faulty"]] for x in plan["controls"]} == answers
+        rows = read("observations")["rows"] + read("fault-observations")["rows"]
+        matrix = {(r["id"], r["subject"]): r["observed"] for r in rows}
+        assert len(matrix) == len(rows) == 19 * 8
+        omitted = set(validation["withheld"])
+        assert omitted == {k for k, v in read("variation-inputs").items()
+                           if any(b != v["desk"] for _, b, _, _ in v["events"] or [])}
+        assert len(omitted) == 2
+        for key, expected in read("variation-expectations").items():
+            assert matrix[key, "reference"] == expected
+            assert (matrix[key, "ignore-branch"] != expected) == (key in omitted)
+        for control in plan["controls"]:
+            assert matrix[control["case"], control["fault"]] == control["faulty"]
+        with pytest.raises(FileExistsError):
+            experiment()["measure"](folder, validate_faults=True)
+        run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
+        method(repo, trial)
+        fault_context(repo, trial, validation["plan_sha256"])
+        result = str(run("check", "--prove", "04", plain=True, code=1))
+        assert "inadequate_measurement" in result and "7/7 detected" in result and "0 reference mismatches" in result
+        assert "withheld 6/7" in result and "ignore-branch survived" in result
+
+
+@pytest.mark.skipif(not GND, reason="requires pinned GND synthesis")
+@pytest.mark.parametrize("key", ["LIMIT", "SECONDS", "crash"])
+def test_fault_budget(tmp_path, monkeypatch, key):
+    lending()["generate"](LENDING / "model.json", tmp_path, seed=17)
+    api = experiment()
+    if key == "crash":
+        def crash(*args, **kwargs):
+            raise ValueError("unavailable")
+        monkeypatch.setitem(api["measure"].__globals__, "faulty_checkout", crash)
+    else:
+        monkeypatch.setitem(api["measure"].__globals__, key, 14 if key == "LIMIT" else 0)
+    result = api["measure"](tmp_path, validate_faults=True)
+    assert result["truncated"]
+    assert len(json.loads((tmp_path / "fault-observations.json").read_text())["rows"]) <= 6
+
+
+def fault_fixture(project, case):
+    repo, run = project
+    trial = register(run, plain=True)
+    folder = repo / "trials/04" / trial
+    run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
+    method(repo, trial)
+
+    def save(name, obj):
+        raw = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()
+        if name:
+            (folder / name).write_bytes(raw)
+        return hashlib.sha256(raw).hexdigest()
+
+    deps = dict.fromkeys(("model", "generator", "adapter", "decisions", "gnd"), "a" * 64)
+    ob = dict(id="demo", rule_sha256="b" * 64, dependencies=deps, scope={"desk": 1}, required=["eligible"])
+    item = dict(local=1)
+    row = dict(obligation="demo", variant="eligible", origin="authored", input_sha256=save(None, item))
+    source = save(None, dict(**row, seed=17, dependencies=deps))
+    manifest = dict(version=1, seed=17, cases=[dict(**row, id=source)], obligations=[ob], uncovered=[])
+    digest = save("manifest.json", manifest)
+    save("challenge.json", dict(version=1, trial=trial, manifest_sha256=digest,
+         inputs_sha256=save("challenge-inputs.json", {source: item}),
+         expectations_sha256=save("challenge-expectations.json", {source: "allow"})))
+    adapter = save("experiment.py", {})
+    inputs, cases = {}, []
+    additional = case in ("retained", "retained error", "neutral reference")
+    for name, local in [("base", 1), ("rename", 2)] + ([("third", 3)] if additional else []):
+        payload = dict(local=local)
+        variant = dict(source=source, variant=name, relation="identity" if local == 1 else "preserve",
+                       input_sha256=save(None, payload))
+        key = save(None, dict(**variant, adapter_sha256=adapter, manifest_sha256=digest))
+        inputs[key] = payload
+        cases.append(dict(**variant, id=key))
+    a, b, *rest = inputs
+    variants = dict(version=1, manifest_sha256=digest, adapter_sha256=adapter, cases=cases,
+                    required=["rename", "absent"] if case == "gap" else ["rename"] + (["third"] if additional else []),
+                    inputs_sha256=save("variation-inputs.json", inputs),
+                    expectations_sha256=save("variation-expectations.json", dict.fromkeys(inputs, "allow")))
+    observations, reductions = [], []
+    for i, key in enumerate(inputs):
+        for name in ("reference", "ignore-branch"):
+            wrong = (name == "reference" and case == "reference" and key == b)
+            wrong |= name == "reference" and case == "neutral reference" and key in rest
+            wrong |= name == "ignore-branch" and (key == b if case == "unrelated" else key == a)
+            observed = "deny" if wrong else "allow"
+            observations.append(dict(id=key, subject=name, observed=observed, manifest_sha256=digest))
+            if wrong:
+                reductions.append(dict(id=key, subject=name, observed=observed, expected="allow", source=source,
+                                  original_input_sha256=cases[i]["input_sha256"], transformations=[], reduced=inputs[key]))
+    if case == "no reduction":
+        reductions.clear()
+    if case == "no execution":
+        observations.pop()
+    execution = dict(version=1, trial=trial, manifest_sha256=digest, variations_sha256=save("variations.json", variants),
+                     subjects_sha256=save("subjects.py", {}), truncated=case == "truncated", seconds=1,
+                     observations_sha256=save("observations.json", dict(rows=observations)),
+                     reductions_sha256=save("reductions.json", dict(rows=reductions)))
+    controls = [dict(fault="ignore-branch", case=a, expected="allow", faulty="deny"),
+                dict(fault="reject", case=b, expected="allow", faulty="deny")]
+    plan = dict(version=1, trial=trial, manifest_sha256=digest, variations_sha256=execution["variations_sha256"],
+                subjects_sha256=execution["subjects_sha256"], candidate="product", controls=controls)
+    pin = save(None, plan)
+    rows = [dict(id=key, subject=name, observed="allow") for name in ("reject", "product") for key in inputs]
+    rows[1]["observed"] = "allow" if case == "survives" else "deny"
+    if case in ("defect", "survives", "reference", "gap", "truncated"):
+        rows[-1]["observed"] = "deny"
+    if case == "missing":
+        rows.pop()
+    if case == "repeat":
+        rows.append(rows[0])
+    if case in ("no fault", "retained error"):
+        rows.pop(0)
+    if case == "duplicate":
+        controls.append(controls[0])
+    if case == "overlap":
+        plan["candidate"] = "reject"
+    if case == "same":
+        controls[0]["faulty"] = "allow"
+    if case == "answer":
+        controls[0].update(expected="unknown")
+    if case == "foreign":
+        rows[-1]["id"] = "e" * 64
+    if case == "shorter":
+        controls.pop()
+        rows = rows[2:]
+    if case == "cross":
+        rows.append(dict(id=a, subject="reference", observed="allow"))
+    report = dict(version=1, trial=trial, plan_sha256=save("fault-plan.json", plan),
+                  execution_sha256=save("execution.json", execution), withheld=[a],
+                  observations_sha256=save("fault-observations.json", dict(rows=rows)))
+    if case == "field":
+        report["extra"] = True
+    if case == "stale":
+        report["execution_sha256"] = "a" * 64
+    if case == "all":
+        report["withheld"] = [a, b]
+    if additional:
+        report["withheld"] = rest
+    if case == "null":
+        report["execution_sha256"] = None
+    save("validation.json", report)
+    path = folder / "validation.json"
+    if case == "partial":
+        path.unlink()
+    if case == "link":
+        path.symlink_to(path.rename(folder / "saved"))
+    if case == "encoding":
+        path.write_bytes(b"\xff")
+    if case == "nan":
+        report["version"] = float("nan")
+        save("validation.json", report)
+    return trial, None if case == "unbound" else pin if case == "shorter" else report["plan_sha256"]
+
+
+@pytest.mark.parametrize("case", ["ok", "defect", "reference", "unrelated", "survives", "missing", "gap",
+    "truncated", "unbound", "all", "repeat", "cross", "foreign", "duplicate", "overlap", "same", "answer",
+    "field", "stale", "shorter", "partial", "link", "encoding", "nan", "prior", "codex", "claude",
+    "retained", "retained error", "null", "neutral reference", "no fault", "no execution", "no reduction"])
+def test_fault_status(project, case, monkeypatch):
+    repo, run = project
+    if case in ("codex", "claude"):
+        from test_sync import mixed_example
+        skills = mixed_example(repo, "phase", case)
+        monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
+    trial, pin = fault_fixture(project, case)
+    for mode in ("advisory", "required"):
+        context = fault_context(repo, trial, pin, mode)
+        if case == "prior":
+            context.write_text(context.read_text().replace("challenge:", "claim_controls: required\nchallenge:"))
+        good = case in ("ok", "codex", "claude", "all", "retained")
+        result = str(run("check", "--prove", "04", plain=True,
+                         code=int(case == "prior" or (mode == "required" and not good))))
+        if good:
+            assert " supported," in result and "2/2 detected" in result
+            if case == "all":
+                assert "untested" in result
+            if case == "retained":
+                assert "withheld 2/2 supported" in result
+        elif case == "defect":
+            assert "product_defect" in result
+        elif case in ("reference", "unrelated", "survives", "missing", "gap", "truncated", "unbound",
+                      "retained error", "no fault", "no execution", "neutral reference"):
+            assert "inadequate_measurement" in result and "detected" in result
+            if case == "retained error":
+                assert "withheld 2/2 inadequate_measurement" in result
+            if case in ("survives", "unrelated"):
+                assert "1/2 detected" in result and "survived" in result
+        elif case != "prior":
+            assert "invalid evidence" in result
+
+
+@pytest.mark.parametrize("binding", ["both", "absent", "duplicate", "foreign", "stale", "malformed"])
+def test_fault_multiple_trials(project, binding):
+    repo, run = project
+    first, one = fault_fixture(project, "ok")
+    proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
+    row = proof.read_text().splitlines()[-1]
+    second, two = fault_fixture(project, "ok")
+    assert first != second and one != two
+    proof.write_text(proof.read_text() + row.replace("G1", "G2") + "\n")
+    context = fault_context(repo, first, one)
+    extra = {"both": f"fault_plan_{second}: {two}", "absent": "",
+             "duplicate": f"fault_plan_{first}: {one}\nfault_plan_{second}: {two}",
+             "foreign": f"fault_plan_EXP-099-trial: {two}\nfault_plan_{second}: {two}",
+             "malformed": f"fault_plan_{second}: not-hex",
+             "stale": f"fault_plan_{second}: {one}"}[binding]
+    context.write_text(context.read_text().replace("trial_home:", extra + "\ntrial_home:"))
+    response = str(run("check", "--prove", "04", plain=True, code=int(binding != "both")))
+    if binding == "both":
+        assert all(f"challenge {trial} supported," in response for trial in (first, second))
+    elif binding == "absent":
+        assert f"challenge {second} inadequate_measurement" in response
+    else:
+        assert "invalid evidence" in response
+        unaffected = second if binding == "duplicate" else first
+        assert f"challenge {unaffected} supported," in response
+        if binding == "foreign":
+            assert f"challenge {second} supported," in response
+
+
+@pytest.mark.parametrize("pattern", [
+    'fault_plan_{trial}: "{pin}"', "fault_plan_{trial}: '{pin}'", '"fault_plan_{trial}": {pin}',
+    "fault_plan_{trial}: {pin} # measured", "'fault_plan_{trial}': '{pin}' # measured",
+])
+def test_fault_frontmatter(project, pattern):
+    repo, run = project
+    trial, pin = fault_fixture(project, "ok")
+    context = fault_context(repo, trial, pin)
+    context.write_text(context.read_text().replace(f"fault_plan_{trial}: {pin}", pattern.format(trial=trial, pin=pin)))
+    assert " supported," in str(run("check", "--prove", "04", plain=True))
+
+
+@pytest.mark.parametrize("name,expected", [
+    ("read-future", "deny"), ("ignore-availability", "deny"), ("literal-patron", "deny"),
+    ("unknown-as-deny", "deny"), ("ignore-branch", "deny"), ("always-deny", "deny"), ("always-allow", "allow"),
+])
+def test_fault_contrast(name, expected):
+    data = dict(desk=1, local=7, checkout=10, events=[])
+    assert experiment()["faulty_checkout"](data, fault=name) == expected
+
+
+@pytest.mark.parametrize("case", ["bogus", "duplicate", "reference", "same", "wrong"])
+def test_fault_freeze(tmp_path, case, monkeypatch):
+    api = experiment()
+    freeze = api["freeze_faults"]
+    controls, answers = (json.loads((LENDING / f"fault-{name}.json").read_text()) for name in ("controls", "answers"))
+    manifest = {"cases": []}
+    cases, labels = [], {}
+    for i, control in enumerate(controls):
+        key = str(i)
+        manifest["cases"].append(dict(id=key, obligation="checkout", variant=control["source"]))
+        cases.append(dict(id=key, source=key, variant=control["variation"]))
+        labels[key] = answers[control["fault"]][0]
+    if case == "duplicate":
+        controls[0] = controls[1]
+    elif case == "reference":
+        controls[0]["fault"] = "reference"
+        answers["reference"] = answers.pop("always-allow")
+    else:
+        answers["always-allow"] = {"bogus": ["deny", "bogus"], "same": ["deny", "deny"],
+                                   "wrong": ["allow", "deny"]}[case]
+    (tmp_path / "fault-controls.json").write_text(json.dumps(controls))
+    (tmp_path / "fault-answers.json").write_text(json.dumps(answers))
+    monkeypatch.setitem(freeze.__globals__, "HERE", tmp_path)
+    with pytest.raises(ValueError):
+        freeze(tmp_path, manifest, "a" * 64, "b" * 64, "c" * 64, cases, {}, labels)
+    assert not (tmp_path / "fault-plan.json").exists()
diff --git a/tests/test_plugin_parity.py b/tests/test_plugin_parity.py
index d32e53ea..20dd19a8 100644
--- a/tests/test_plugin_parity.py
+++ b/tests/test_plugin_parity.py
@@ -735,3 +735,15 @@ def test_parity_challenge_comparison(repo, provider, anchor, change):
     rebuild(repo)
     done = run_probe(repo, "phase_tool", provider)
     assert done.returncode == 1 and "challenge" in done.stderr
+
+
+@pytest.mark.parametrize("provider", SIDES)
+@pytest.mark.parametrize("anchor", ["if actual == control[\"faulty\"]:", "if not adequate:  # validation priority"])
+def test_parity_challenge_validation(repo, provider, anchor):
+    script = repo / "skills/phase/process-phase/scripts/phase_tool.py"
+    text = script.read_text()
+    assert text.count(anchor) == 1
+    script.write_text(text.replace(anchor, "if False:"))
+    rebuild(repo)
+    done = run_probe(repo, "phase_tool", provider)
+    assert done.returncode == 1 and "challenge" in done.stderr
- C3. Relevant dependencies follow.
"""Freeze one fictional checkout trial per seed using GND 0.7.1 with synth."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import time

TARGET = "fact_types[held].constraints[0]"
PIN = "0.7.1@391db8dea8f0fd488d1e07fce7fae34d3579bb52"
SECONDS = 30
LIMIT = 50


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def save(path, raw):
    with path.open("xb") as stream:
        stream.write(raw)
    return sha(raw)


def decide(available: bool | None, branch: bool | None, active: bool | None) -> str:
    values = available, branch, active
    if False in values:
        return "deny"
    return "allow" if all(values) else "unknown"


def checkout(rows, *, copy=1, loan_end=10, activation=9):
    """One copy and one local member at checkout. Times are integer ticks."""
    branches = {row["branch"] for row in rows if row["copy"] == copy}
    desk = min(branches)
    observations = [loan_end <= 10, True if len(branches) == 1 else None, activation <= 10]
    return dict(held=rows, desk=desk, checkout=10, member=[desk, 1], activation=activation,
                loan={"copy": copy, "borrower": [desk, 2], "end": loan_end},
                observations=observations)


def population(pop, meta, kind, seed):
    """Check actual facts independently of the generator's prediction."""
    doc = json.loads(pop)
    rows = sorted(doc["facts"]["held"], key=canonical)
    groups = {}
    for row in rows:
        if type(row["copy"]) is not int or type(row["branch"]) is not int:
            raise ValueError("expected integer identifiers")
        groups.setdefault(row["copy"], set()).add(row["branch"])
    if not groups:
        raise ValueError("no subjects")
    duplicates = [copy for copy, desks in groups.items() if len(desks) > 1]
    duplicate = bool(duplicates)
    violating = kind == "violating"
    if (duplicate != violating or doc["population"]["label"] != kind or meta["class"] != kind
            or meta["population_sha256"] != sha(pop) or meta["gnd_version"] != "0.7.1"
            or meta["generator_version"] != "gnd-synth/1"
            or meta["baseline_seed" if violating else "seed"] != seed
            or meta["expectations"][TARGET]["expected_verdict"] != ("fail" if violating else "pass")
            or violating and (meta["target"] != TARGET or meta["isolation_verified"] is not True)):
        raise ValueError("wrong uniqueness prediction or provenance")
    return checkout(rows, copy=min(duplicates or groups))


def synthesize(model, out, seed, kind, remaining):
    folder = out / ("raw-" + kind)
    folder.mkdir()
    result = subprocess.run(["gnd", "synth", str(model.resolve()), "--out", str(folder.resolve()),
                             "--class", kind, "--seed", str(seed), "--baseline-seed", str(seed),
                             "--format", "json"], capture_output=True, check=True, timeout=remaining)
    report = json.loads(result.stdout)
    if report["exit_code"] or report.get("quarantined"):
        raise ValueError("quarantined generation")
    selected = [p for p in report["populations"] if p["class"] == kind and
                (kind == "conforming" or p.get("operator") == "duplicate-covered-role-value")]
    if len(selected) != 1:
        raise ValueError("missing or ambiguous class")
    pop, side = (Path(selected[0][key]).read_bytes() for key in ("population", "sidecar"))
    value = population(pop, json.loads(side), kind, seed)
    return value, {"class": kind, "constraint": TARGET,
                   "population_sha256": save(out / (kind + ".json"), pop),
                   "sidecar_sha256": save(out / (kind + ".meta.json"), side)}


def generate(model: Path, out: Path, *, seed: int) -> dict:
    start = time.monotonic()
    if seed not in (17, 29) or not out.is_dir() or out.is_symlink():
        raise ValueError("use a registered trial directory and seed 17 or 29")
    kinds = ("conforming", "violating")
    targets = {"challenge-model.json", "challenge.json", "run.json", "manifest.json",
               "challenge-inputs.json", "challenge-expectations.json"}
    for kind in kinds:
        targets.update(("raw-" + kind, kind + ".json", kind + ".meta.json"))
    for path in out.iterdir():
        if path.name in targets:
            raise FileExistsError(path.name)
    anchors = json.loads(model.with_name("inputs.json").read_bytes())
    key = model.with_name("answers.json").read_bytes()
    answers = json.loads(key)
    if len(anchors) != 9 or {k: decide(*v) for k, v in anchors.items()} != answers:
        raise ValueError("anchor mismatch")
    code = sha(Path(__file__).read_bytes())
    deps = dict(model=sha(model.read_bytes()), generator=code, adapter=code, decisions=sha(key),
                gnd=sha(PIN.encode()))
    cases, inputs, labels = [], {}, {}
    missing = {"empty": "zero subjects", "unsupported": "no generator coverage"}
    required = [*anchors, "boundary", "late", *kinds, *missing]
    obligation = dict(id="checkout", scope={"checkout": 10, "selected_copies": 1}, required=required,
                      rule_sha256=sha(canonical(anchors)), dependencies=deps)

    def add(variant, value, expected, **extra):
        row = dict(variant=variant, obligation="checkout", input_sha256=sha(canonical(value)),
                   origin="generated" if extra else "authored", **extra)
        identity = {k: v for k, v in row.items() if k not in ("population_sha256", "sidecar_sha256")}
        ident = sha(canonical(dict(**identity, seed=seed, dependencies=deps)))
        cases.append(dict(**row, id=ident))
        inputs[ident], labels[ident] = value, expected

    save(out / "challenge-model.json", model.read_bytes())
    try:
        if len(required) - len(missing) > LIMIT:
            raise ValueError("case budget exhausted")
        for name, values in anchors.items():
            add(name, dict(checkout=10, desk=1, member=[2 if values[1] is False else 1, 1],
                           observations=values), answers[name])
        held = [{"copy": 1, "branch": 1}]
        for name, activation, expected in [("boundary", 10, "allow"), ("late", 11, "deny")]:
            value = checkout(held, activation=activation)
            if decide(*value["observations"]) != expected:
                raise ValueError("boundary mismatch")
            add(name, value, expected)
        for kind in kinds:
            remaining = SECONDS - (time.monotonic() - start)
            if remaining <= 0:
                raise TimeoutError("time budget exhausted")
            value, source = synthesize(out / "challenge-model.json", out, seed, kind, remaining)
            add(kind, value, decide(*value["observations"]), **source)
        gaps = [dict(obligation="checkout", variant=v, count=0, denominator=len(required), reason=r)
                for v, r in missing.items()]
        manifest = dict(version=1, seed=seed, cases=cases, obligations=[obligation], uncovered=gaps)
        report = dict(version=1, trial=out.name,
                      manifest_sha256=save(out / "manifest.json", canonical(manifest)),
                      inputs_sha256=save(out / "challenge-inputs.json", canonical(inputs)),
                      expectations_sha256=save(out / "challenge-expectations.json", canonical(labels)))
        if time.monotonic() - start > SECONDS:
            raise TimeoutError("time budget exhausted")
    except Exception as exc:
        save(out / "run.json", canonical(dict(count=len(cases), seconds=time.monotonic() - start,
                                             truncated=True, reason=type(exc).__name__)))
        raise
    save(out / "run.json", canonical(dict(count=len(cases), seconds=time.monotonic() - start,
                                         truncated=False)))
    save(out / "challenge.json", canonical(report))
    return manifest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trial", type=Path)
    parser.add_argument("--seed", type=int, required=True, choices=(17, 29))
    args = parser.parse_args()
    generate(Path(__file__).with_name("model.json"), args.trial, seed=args.seed)
def _control_file(folder, name, expected=_REPORT_ROOT):
    """Read exactly the bytes bound by the parent document."""
    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError
        return result

    path = folder / name
    if path.is_symlink() or not path.is_file():
        raise ValueError
    raw = path.read_bytes()
    if not (name in ("challenge.json", "execution.json", "validation.json") and expected is _REPORT_ROOT) and hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError
    obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    json.dumps(obj, allow_nan=False, ensure_ascii=False).encode()
    if not isinstance(obj, dict):
        raise ValueError
    return obj


def _execution_variants(folder, report, manifest, labels):
    frozen = _control_file(folder, "variations.json", report["variations_sha256"])
    _execution_fields(frozen, "version manifest_sha256 adapter_sha256 inputs_sha256 expectations_sha256 required cases")
    digest, adapter = report["manifest_sha256"], frozen["adapter_sha256"]
    _execution_require(type(frozen["version"]) is int and frozen["version"] == 1
                       and frozen["manifest_sha256"] == digest)
    _execution_source(folder, "experiment.py", adapter)
    inputs = _control_file(folder, "variation-inputs.json", frozen["inputs_sha256"])
    answers = _control_file(folder, "variation-expectations.json", frozen["expectations_sha256"])
    required = frozen["required"]
    _execution_require(isinstance(required, list) and required and "base" not in required
                       and all(isinstance(v, str) and v.strip() for v in required)
                       and len(set(required)) == len(required) and isinstance(frozen["cases"], list))
    sources = {row["id"]: row["obligation"] for row in manifest["cases"]}
    cases, pairs, bases = {}, set(), {}
    for row in frozen["cases"]:
        _execution_fields(row, "id source variant relation input_sha256")
        key, source, variant = row["id"], row["source"], row["variant"]
        fields = {k: v for k, v in row.items() if k != "id"}
        identity = dict(**fields, manifest_sha256=digest, adapter_sha256=adapter)
        _execution_require(key == _challenge_digest(identity) and key not in cases and source in sources
                           and (source, variant) not in pairs and isinstance(inputs[key], dict) and inputs[key]
                           and _challenge_digest(inputs[key]) == row["input_sha256"])
        expected = labels[source]
        if variant == "base":
            _execution_require(row["relation"] == "identity")
            bases[source] = row["input_sha256"]
        else:
            _execution_require(variant in required and row["relation"] in ("preserve", "reverse"))
            if row["relation"] == "reverse":
                expected = {"allow": "deny", "deny": "allow"}[expected]
        _execution_require(answers[key] == expected)
        cases[key] = row
        pairs.add((source, variant))
    _execution_require(cases.keys() == answers.keys() == inputs.keys())
    for row in cases.values():
        if row["variant"] != "base":
            _execution_require(row["source"] in bases and row["input_sha256"] != bases[row["source"]])
    coverage, complete = [], True
    for ob in manifest["obligations"]:
        name = ob["id"]
        group = {k for k, v in sources.items() if v == name}
        covered = len(group & bases.keys())
        complete &= bool(group) and covered == len(group)
        coverage.append(f"{name}/base {covered}/{len(group)}" + (" missing" if covered < len(group) else ""))
        for variant in required:
            count = int(any((k, variant) in pairs for k in group))
            complete &= bool(count)
            coverage.append(f"{name}/{variant} {count}/1" + ("" if count else " missing"))
    return cases, inputs, answers, coverage, complete


_VALIDATION_FILES = ("validation.json", "fault-plan.json", "fault-observations.json")


def _has_validation(folder):
    return any((folder / name).exists() or (folder / name).is_symlink() for name in _VALIDATION_FILES)


def _fault_score(controls, keys, observations, answers):
    """Count only a designated difference with an independently confirmed reference."""
    detected, details = 0, []
    for control in controls:
        fault, key = control["fault"], control["case"]
        actual = observations.get((key, fault))
        if key not in keys:
            retained = [k for k in keys if (k, fault) in observations
                        and observations.get((k, "reference")) == answers[k]]
            if retained and len(retained) == len(keys) and all(observations[k, fault] == answers[k] for k in keys):
                details.append(f"{fault} survived")
            else:
                details.append(f"{fault} untested")
        elif actual is None or observations.get((key, "reference")) != answers[key]:
            details.append(f"{fault} untested")
        elif actual == control["faulty"]:
            detected += 1
            details.append(f"{fault} detected")
        else:
            details.append(f"{fault} survived")
    return detected, ", ".join(details)


def _challenge_validation(folder: Path, *, execution: dict, cases: dict, answers: dict, observations: dict) -> dict:
    """Verify the score from saved observations, never from subject code or submitted totals."""
    report = _control_file(folder, "validation.json")
    _execution_fields(report, "version trial execution_sha256 plan_sha256 observations_sha256 withheld")
    plan = _control_file(folder, "fault-plan.json", report["plan_sha256"])
    _execution_fields(plan, "version trial manifest_sha256 variations_sha256 subjects_sha256 candidate controls")
    for doc in (report, plan):
        _execution_require(type(doc["version"]) is int and doc["version"] == 1 and doc["trial"] == folder.name)
    _execution_require(_control_file(folder, "execution.json", report["execution_sha256"]) == execution)
    for field in ("manifest_sha256", "variations_sha256", "subjects_sha256"):
        _execution_require(plan[field] == execution[field])
    candidate, controls = plan["candidate"], plan["controls"]
    _execution_require(isinstance(candidate, str) and candidate.strip() and candidate == candidate.strip()
                       and candidate != "ignore-branch" and isinstance(controls, list) and controls)
    names = set()
    decisions = ("allow", "deny", "unknown")
    for control in controls:
        _execution_fields(control, "fault case expected faulty")
        fault, key = control["fault"], control["case"]
        _execution_require(isinstance(fault, str) and fault.strip() and fault == fault.strip()
                           and fault not in names and fault not in ("reference", candidate)
                           and key in cases and control["expected"] == answers[key]
                           and control["faulty"] in decisions and control["faulty"] != answers[key])
        names.add(fault)
    withheld = report["withheld"]
    _execution_require(isinstance(withheld, list) and len(set(withheld)) == len(withheld)
                       and set(withheld) <= cases.keys())
    extra = _control_file(folder, "fault-observations.json", report["observations_sha256"])
    _execution_fields(extra, "rows")
    _execution_require(isinstance(extra["rows"], list))
    required = names | {"reference", candidate}
    for row in extra["rows"]:
        _execution_fields(row, "id subject observed")
        pair = row["id"], row["subject"]
        _execution_require(pair[0] in cases and pair[1] in required and pair[1] not in ("reference", "ignore-branch")
                           and pair not in observations and row["observed"] in decisions)
        observations[pair] = row["observed"]
    keys = cases.keys()
    missing = [(key, subject) for key in keys for subject in sorted(required) if (key, subject) not in observations]
    def errors(subject, selected):
        return sum(observations[k, subject] != answers[k] for k in selected if (k, subject) in observations)

    reference, product = errors("reference", keys), errors(candidate, keys)
    score, details = _fault_score(controls, keys, observations, answers)
    total = len(controls)
    counts = [f"{score}/{total} detected", details, f"{reference} reference mismatches",
              f"{product} candidate mismatches", f"{len(missing)} missing results"]
    counts.extend(f"{key}/{subject} untested" for key, subject in missing)
    result = dict(pin=report["plan_sha256"], adequate=bool(keys) and score == total and not reference and not missing,
                  product=product, summary=", ".join(counts))
    if withheld:
        retained = keys - set(withheld)
        subset, outcomes = _fault_score(controls, retained, observations, answers)
        sufficient = (bool(retained) and subset == total and not errors("reference", retained)
                      and not any(key in retained for key, _ in missing))
        result["withheld"] = dict(summary=f"withheld {subset}/{total}", details=outcomes,
                                  adequate=sufficient, product=errors(candidate, retained))
    return result


def _measurement_verdict(adequate, mismatches):
    if not adequate:  # validation priority
        return "inadequate_measurement"
    return "product_defect" if mismatches else "supported"


def _validation_status(execution, pin, gaps):
    validation = execution.get("validation")
    if not validation:
        _execution_require(pin is None)
        return "inadequate_measurement"
    _execution_require(pin is None or pin == validation["pin"])
    eligible = pin and execution["complete"] and not gaps
    if "withheld" in validation:
        view = validation["withheld"]
        status = _measurement_verdict(eligible and view["adequate"], view["product"])
        execution["summary"] += f", {view['summary']} {status}, {view['details']}"
    return _measurement_verdict(eligible and validation["adequate"], validation["product"])


def _fault_bindings(front, trials):
    """Parse plain or quoted flat scalars and isolate conflicts to the named trial."""
    pins, invalid = {}, set()
    for line in front or []:
        if not re.match(r"""^['"]?fault_plan_""", line):
            continue
        raw_key, separator, value = line.partition(":")
        key = raw_key.rstrip()
        if len(key) >= 2 and key[0] in ("'", '"') and key[0] == key[-1]:
            key = key[1:-1]
        trial = key.removeprefix("fault_plan_")
        match = re.fullmatch(r"""\s*(['"]?)([a-f0-9]{64})\1(?:\s+#.*)?\s*""", value)
        if not separator or not match or trial not in trials or trial in pins or trial in invalid:
            invalid.add(trial)
            pins.pop(trial, None)
        else:
            pins[trial] = match[2]
    return pins, invalid


def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dict) -> dict:
    """Count both subjects, retaining each discrepancy even when measurement is incomplete."""
    artifacts = ("experiment.py", "subjects.py", "execution.json", "variations.json", "variation-inputs.json",
                 "variation-expectations.json", "observations.json", "reductions.json")
    if not any((folder / n).exists() or (folder / n).is_symlink() for n in artifacts):
        _execution_require(not _has_validation(folder))
        return dict(summary="0 executed")
    report = _control_file(folder, "execution.json")
    _execution_fields(report, "version trial manifest_sha256 variations_sha256 subjects_sha256 "
                              "observations_sha256 reductions_sha256 truncated seconds")
    _execution_require(type(report["version"]) is int and report["version"] == 1
                       and report["trial"] == folder.name and type(report["truncated"]) is bool
                       and type(report["seconds"]) in (int, float) and report["seconds"] >= 0)
    digest = report["manifest_sha256"]
    _execution_require(_control_file(folder, "manifest.json", digest) == manifest and inputs.keys() == labels.keys())
    _execution_source(folder, "subjects.py", report["subjects_sha256"])
    cases, values, answers, coverage, complete = _execution_variants(folder, report, manifest, labels)

    def rows(name):
        data = _control_file(folder, name + ".json", report[name + "_sha256"])
        _execution_fields(data, "rows")
        _execution_require(isinstance(data["rows"], list))
        return data["rows"]

    pairs, failures = {}, {}
    subjects = ("reference", "ignore-branch")
    for row in rows("observations"):
        _execution_fields(row, "id subject manifest_sha256 observed")
        key = row["id"]
        pair = key, row["subject"]
        _execution_require(key in cases and pair not in pairs and row["subject"] in subjects
                           and row["manifest_sha256"] == digest and row["observed"] in ("allow", "deny", "unknown"))
        pairs[pair] = row["observed"]
        if row["observed"] != answers[key]:
            failures[pair] = row["observed"]
    reduced, incomplete = set(), set()
    for row in rows("reductions"):
        keys = "id source original_input_sha256 subject transformations reduced expected observed"
        if "incomplete" in row:
            _execution_require(report["truncated"] and row["incomplete"] is True)
            keys += " incomplete"
            incomplete.add((row["id"], row["subject"]))
        _execution_fields(row, keys)
        key = row["id"]
        pair = key, row["subject"]
        _execution_require(pair in failures and pair not in reduced and row["source"] == cases[key]["source"]
                           and row["original_input_sha256"] == cases[key]["input_sha256"]
                           and row["expected"] == answers[key] and row["observed"] == failures[pair])
        replay = _replay_deletions(values[key], row["transformations"])
        _execution_require(_challenge_digest(replay) == _challenge_digest(row["reduced"]))
        reduced.add(pair)
    _execution_require(reduced == failures.keys())
    total = len(subjects) * len(cases)
    counts = [f"{len(pairs)}/{total} executed", f"{len(failures)} mismatches", f"{len(reduced - incomplete)} reductions"]
    if incomplete:
        counts.append(f"{len(incomplete)} incomplete reductions")
    if len(pairs) < total:
        counts.append("missing observations")
        for key, row in cases.items():
            for subject in subjects:
                if (key, subject) not in pairs:
                    counts.append(f"{row['source']}/{row['variant']}/{subject} missing")
    if report["truncated"]:
        counts.append("truncated")
    complete = complete and len(pairs) == total and not report["truncated"]
    validation = None
    if _has_validation(folder):
        validation = _challenge_validation(folder, execution=report, cases=cases, answers=answers, observations=pairs)
        coverage.append(validation["summary"])
    return dict(summary=", ".join(counts + coverage), complete=complete, validation=validation)


def _challenge_manifest(folder, trial, pin=None):
    """Validate the frozen projection. No application or generator runs during prove."""
    def require(condition):
        if not condition:
            raise ValueError

    def fields(obj, names):
        require(isinstance(obj, dict) and obj.keys() == set(names.split()))

    def name(value):
        return isinstance(value, str) and value.strip()

    def digest(value):
        return isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value)

    report = _control_file(folder, "challenge.json")
    fields(report, "version trial manifest_sha256 inputs_sha256 expectations_sha256")
    require(report["trial"] == trial)
    manifest = _control_file(folder, "manifest.json", report["manifest_sha256"])
    inputs = _control_file(folder, "challenge-inputs.json", report["inputs_sha256"])
    labels = _control_file(folder, "challenge-expectations.json", report["expectations_sha256"])
    fields(manifest, "version seed obligations cases uncovered")
    for doc in (report, manifest):
        require(type(doc["version"]) is int and doc["version"] == 1)
    seed = manifest["seed"]
    require(type(seed) is int and seed >= 0)
    for key in ("obligations", "cases", "uncovered"):
        require(isinstance(manifest[key], list))
    obligations, required = {}, set()
    for ob in manifest["obligations"]:
        fields(ob, "id rule_sha256 scope dependencies required")
        ident, variants, deps = ob["id"], ob["required"], ob["dependencies"]
        require(name(ident) and ident not in obligations and digest(ob["rule_sha256"]))
        require(isinstance(ob["scope"], dict) and ob["scope"] and all(map(name, ob["scope"])))
        _challenge_digest(ob["scope"])
        fields(deps, "model generator adapter decisions gnd")
        require(all(map(digest, deps.values())))
        require(isinstance(variants, list) and variants and all(map(name, variants)))
        require(len(set(variants)) == len(variants))
        obligations[ident] = ob
        required.update((ident, v) for v in variants)
    require(obligations)
    seen, covered, generated = set(), set(), set()
    for case in manifest["cases"]:
        require(isinstance(case, dict))
        keys = "id obligation variant origin input_sha256"
        if case["origin"] == "generated":
            keys += " class constraint population_sha256 sidecar_sha256"
            kind = case["class"]
            require(kind in ("conforming", "violating") and kind not in generated and name(case["constraint"]))
            pop = _control_file(folder, kind + ".json", case["population_sha256"])
            meta = _control_file(folder, kind + ".meta.json", case["sidecar_sha256"])
            source_seed = meta["baseline_seed" if kind == "violating" else "seed"]
            constraint = case["constraint"]
            facts = pop["facts"]
            require(isinstance(facts, dict) and any(facts.values()) and all(
                isinstance(rows, list) and all(isinstance(row, dict) and row for row in rows)
                for rows in facts.values()))
            require(meta["population_sha256"] == case["population_sha256"] and meta["class"] == kind
                    and type(source_seed) is int and source_seed == seed and pop["population"]["label"] == kind)
            if kind == "violating":
                require(meta["target"] == constraint and meta["isolation_verified"] is True)
            verdict = "fail" if kind == "violating" else "pass"
            require(isinstance(meta["expectations"], dict)
                    and meta["expectations"][constraint]["expected_verdict"] == verdict)
            generated.add(kind)
        else:
            require(case["origin"] == "authored")
        fields(case, keys)
        ident, pair = case["id"], (case["obligation"], case["variant"])
        require(pair in required and digest(ident) and ident not in seen)
        require(isinstance(inputs[ident], dict) and inputs[ident]
                and case["input_sha256"] == _challenge_digest(inputs[ident]))
        require(labels[ident] in ("allow", "deny", "unknown"))
        identity = {k: v for k, v in case.items() if k not in ("id", "population_sha256", "sidecar_sha256")}
        require(ident == _challenge_digest(dict(**identity, seed=seed, dependencies=obligations[pair[0]]["dependencies"])))
        seen.add(ident)
        covered.add(pair)
    require(seen == inputs.keys() == labels.keys())
    missing = required - covered
    gaps = []
    for gap in manifest["uncovered"]:
        fields(gap, "obligation variant reason count denominator")
        pair = gap["obligation"], gap["variant"]
        require(pair in missing and name(gap["reason"]))
        total = len(obligations[pair[0]]["required"])
        require(type(gap["count"]) is int and gap["count"] == 0
                and type(gap["denominator"]) is int and gap["denominator"] == total)
        missing.remove(pair)
        gaps.append(f"{pair[0]}/{pair[1]} 0/{total} {gap['reason']}")
    require(not missing)
    execution = _challenge_execution(folder, manifest, inputs, labels)
    require(isinstance(execution, dict))
    status = _validation_status(execution, pin, gaps)
    unit = "case" if len(seen) == 1 else "cases"
    counts = (f"{len(seen)} {unit}, {len(generated)} generated, {len(covered)}/{len(required)} variants, "
              + execution["summary"] + "".join(", " + gap for gap in gaps))
    if execution.get("validation") and not pin:
        counts += ", unbound fault plan"
    return status, counts


def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes: list | None) -> list:
    """Report supplied evidence by default. A frozen corpus has no subject observations."""
    phase = pl.phase_dir(nn)
    context = phase / (nn + "-CONTEXT.md") if phase else None
    if not context or not context.is_file():
        return []
    text = context.read_text(encoding="utf-8")
    front, _ = split_frontmatter(text)
    settings = [line for line in front or [] if re.match(r"^challenge\s*:", line)]
    mode = parse_frontmatter(text).get("challenge", "advisory")
    location = rel(pl.root, context)
    if len(settings) > 1 or mode not in ("advisory", "required"):
        return [issue(location, 0, "prove", "challenge needs advisory or required")]
    home = trial_home(pl, nn)
    messages = []
    inside = {row["method"] for row in facts.get("method_inside_home", [])}
    if mode == "required" and (not home or not methods or len(inside) != len(methods)):
        messages.append("challenge needs a registered method inside the trial home")
    trials = {row["trial"] for row in facts.get("method_trial", []) if row["method"] in inside}
    pins, invalid = _fault_bindings(front, trials)
    if invalid:
        messages.append("challenge invalid evidence for fault plan bindings")
    if home:
        for trial in sorted(trials):
            required = ("trial", "trial_folder", "closed_trial", "closable_trial", "kept_trial",
                        "answered_trial", "unchanged_conclusions")
            if not TRIAL_ID.fullmatch(trial) or not trial_directory(home, trial):
                if mode == "required":
                    messages.append("challenge needs a phase-local trial directory")
                continue
            folder = home / trial
            report = folder / "challenge.json"
            if (not report.exists() and not report.is_symlink() and mode == "advisory"
                    and trial not in pins and not _has_validation(folder)):
                continue
            if not all({"trial": trial} in facts.get(key, []) for key in required):
                messages.append(f"challenge {trial} needs an unchanged kept trial in phase {nn}")
                continue
            try:
                status, counts = _challenge_manifest(folder, trial, pins.get(trial))
            except (OSError, ValueError, TypeError, KeyError, RecursionError):
                messages.append(f"challenge {trial} missing or invalid evidence")
            else:
                message = f"challenge {trial} {status}, {counts}"
                if status != "supported":
                    messages.append(message)
                elif notes is not None:
                    notes.append(message)
    if mode == "required":  # enforce challenge
        return [issue(location, 0, "prove", message) for message in messages]
    if notes is not None:
        notes.extend(messages)
    return []



"""Measure one fresh fictional trial after generate.py and before its kept close."""
import argparse
from copy import deepcopy
from itertools import combinations
import json
from pathlib import Path
import re
import runpy
import sys
import time

HERE = Path(__file__).resolve().parent
generator = runpy.run_path(str(HERE / "generate.py"))
canonical, sha, save, decide = (generator[k] for k in ("canonical", "sha", "save", "decide"))
subject_api = runpy.run_path(str(HERE / "subjects.py"))
checkout = subject_api["checkout"]
faulty_checkout = subject_api["faulty_checkout"]
SUBJECTS = ("reference", "ignore-branch")
VARIANTS = ("rename", "decimal", "at-checkout", "late", "permuted", "other-desk")
LIMIT, SECONDS = 50, 30


def render(value: dict, *, variant: str) -> dict:
    desk, tick = value["desk"], value["checkout"]
    branch, member = value["member"]
    if "held" in value:
        if variant != "base":
            raise ValueError("transform the eligible anchor only")
        return dict(desk=desk, checkout=tick, local=member, held=value["held"], loan=value["loan"],
                    copy=value["loan"]["copy"], events=[["grant", branch, member, value["activation"]]])
    available, matched, active = value["observations"]
    if variant not in ("base", *VARIANTS) or variant != "base" and not all(value["observations"]):
        raise ValueError("unexpected variation")
    # Apply the same one-to-one public numbering to applicants and grants.
    local = member + 6
    other = local + 1
    if variant == "rename":
        local += 34
    if variant == "decimal":
        local = str(local)
    if matched is False and branch == desk:
        branch = desk + 1
    when = {"at-checkout": tick, "late": tick + 1}.get(variant, tick - 1 if active else tick + 1)
    events = [["grant", desk + 1 if variant == "other-desk" else branch, local, when]]
    if variant == "permuted":
        events.insert(0, ["grant", desk, other, tick + 2])
    if variant == "other-desk":
        events.insert(0, ["grant", desk, other, tick - 2])
    data = dict(desk=desk, local=local, checkout=tick, events=events if active is not None else None)
    if variant == "other-desk" or variant == "base" and all(value["observations"]):
        data["note"] = "morning"
    if matched is None:
        data.update(copy=1, held=[])
    if matched is False and active is None:
        data.update(copy=1, held=[{"copy": 1, "branch": branch}])
    if available is not True:
        data.update(copy=1, loan=None if available is None else {"copy": 1, "end": tick + 1})
    return data


def oracle(payload):
    """Judge facts independently of the subject's event processing."""
    def identifier(raw):
        if type(raw) is int:
            return raw
        if isinstance(raw, str) and re.fullmatch(r"0|[1-9][0-9]*", raw):
            return int(raw)
        raise ValueError("invalid identifier")

    tick, desk = payload["checkout"], identifier(payload["desk"])
    patron = identifier(payload["local"])
    free = True
    if "loan" in payload:
        loan = payload["loan"]
        free = None if loan is None else (identifier(loan["copy"]) != identifier(payload["copy"])
                                         or loan["end"] <= tick)
    matched = True
    if "held" in payload:
        owners = {identifier(r["branch"]) for r in payload["held"]
                  if identifier(r["copy"]) == identifier(payload["copy"])}
        matched = owners == {desk} if len(owners) == 1 else None
    grants = payload["events"]
    active = None
    if grants is not None:
        starts = []
        for op, b, local, t in grants:
            if op != "grant":
                raise ValueError("unexpected event")
            if (identifier(b), identifier(local)) == (desk, patron):
                starts.append(t)
        active = bool(starts) and min(starts) <= tick
    return decide(free, matched, active)


def observe(payload, subject):
    if subject not in SUBJECTS:
        raise ValueError("unknown subject")
    return checkout(deepcopy(payload), ignore_branch=subject == "ignore-branch")


def candidates(payload):
    events = payload["events"] or []
    for size in range(len(events) + 1):
        for indices in combinations(range(len(events)), size):
            for strip in ([True, False] if "note" in payload else [False]):
                item, steps = deepcopy(payload), []
                if strip:
                    del item["note"]
                    steps.append("remove-note")
                for i in reversed(range(len(events))):
                    if i not in indices:
                        item["events"].pop(i)
                        steps.append(f"remove-event-{i}")
                yield item, steps


def reduce_failure(payload: dict, *, subject: str, expected: str, observed: str,
                   charge=None) -> dict:
    if expected == observed or oracle(payload) != expected or observe(payload, subject) != observed:
        raise ValueError("original discrepancy did not reproduce")
    best, changes = payload, []
    def cost(item):
        raw = canonical(item)
        return len(raw), raw
    for item, steps in candidates(payload):
        if not steps:
            continue
        if charge:
            try:
                charge()
            except TimeoutError:
                return dict(subject=subject, expected=expected, observed=observed, reduced=best,
                            transformations=changes, incomplete=True)
        if cost(item) >= cost(best):
            continue
        try:
            if oracle(item) == expected and observe(item, subject) == observed:
                best, changes = item, steps
        except Exception:
            # A candidate outside the subject's domain cannot reproduce the failure.
            continue
    return dict(subject=subject, expected=expected, observed=observed, reduced=best, transformations=changes)


def freeze(trial, manifest, inputs, labels, digest):
    adapter = save(trial / "experiment.py", Path(__file__).read_bytes())
    cases, values, answers = [], {}, {}
    for source in manifest["cases"]:
        key = source["id"]
        variants = VARIANTS if source["variant"] == "eligible" else ()
        for variant in ("base", *variants):
            value = render(inputs[key], variant=variant)
            relation = ("identity" if variant == "base" else
                        "reverse" if variant in ("late", "other-desk") else "preserve")
            expected = oracle(value)
            if expected != ({"deny": "allow", "allow": "deny"}[labels[key]] if relation == "reverse" else labels[key]):
                raise ValueError("unexpected transition")
            row = dict(source=key, variant=variant, relation=relation, input_sha256=sha(canonical(value)))
            ident = sha(canonical(dict(**row, manifest_sha256=digest, adapter_sha256=adapter)))
            cases.append(dict(**row, id=ident))
            values[ident], answers[ident] = value, expected
    variations = dict(version=1, manifest_sha256=digest, adapter_sha256=adapter, required=VARIANTS,
                      inputs_sha256=save(trial / "variation-inputs.json", canonical(values)),
                      expectations_sha256=save(trial / "variation-expectations.json", canonical(answers)),
                      cases=cases)
    frozen = save(trial / "variations.json", canonical(variations))
    return frozen, cases, values, answers


def freeze_faults(trial, manifest, digest, frozen, subjects, cases, values, answers):
    """Resolve independently authored controls before any subject sees an input."""
    selectors = json.loads((HERE / "fault-controls.json").read_bytes())
    key = json.loads((HERE / "fault-answers.json").read_bytes())
    names = {"always-allow", "always-deny", "ignore-branch", "read-future", "ignore-availability",
             "literal-patron", "unknown-as-deny"}
    if len(selectors) != len(names) or set(key) != names or {s["fault"] for s in selectors} != names:
        raise ValueError("expected seven distinct faults")
    sources = {r["id"]: r["variant"] for r in manifest["cases"] if r["obligation"] == "checkout"}
    controls = []
    for item in selectors:
        matches = [r["id"] for r in cases if sources.get(r["source"]) == item["source"]
                   and r["variant"] == item["variation"]]
        expected, faulty = key[item["fault"]]
        if (len(matches) != 1 or answers[matches[0]] != expected or expected == faulty
                or faulty not in ("allow", "deny", "unknown")):
            raise ValueError("invalid fault designation")
        controls.append(dict(fault=item["fault"], case=matches[0], expected=expected, faulty=faulty))
    plan = dict(version=1, trial=trial.name, manifest_sha256=digest, variations_sha256=frozen,
                subjects_sha256=subjects, candidate="reference", controls=controls)
    pin = save(trial / "fault-plan.json", canonical(plan))
    withheld = sorted(k for k, v in values.items()
                      if any(int(branch) != int(v["desk"]) for _, branch, _, _ in v["events"] or []))
    print(f"fault_plan_{trial.name}: {pin}", flush=True, file=sys.stderr)
    return pin, withheld, [name for name in key if name not in SUBJECTS]


def measure(trial: Path, *, validate_faults: bool = False) -> dict:
    start = time.monotonic()
    def read(name, expected=None):
        path = trial / (name + ".json")
        if path.is_symlink() or not path.is_file():
            raise ValueError("invalid input")
        raw = path.read_bytes()
        if expected is not None and sha(raw) != expected:
            raise ValueError("changed frozen input")
        return json.loads(raw)

    if trial.is_symlink():
        raise ValueError("expected trial folder")
    files = {"experiment.py", "subjects.py", "variations.json", "variation-inputs.json",
             "variation-expectations.json", "execution.json", "observations.json", "reductions.json"}
    files.update(("fault-plan.json", "fault-observations.json", "validation.json"))
    if files.intersection(p.name for p in trial.iterdir()):
        raise FileExistsError("existing execution")
    root, run = read("challenge"), read("run")
    if root["trial"] != trial.name or run["truncated"]:
        raise ValueError("wrong trial or incomplete generation")
    digest = root["manifest_sha256"]
    manifest = read("manifest", digest)
    inputs = read("challenge-inputs", root["inputs_sha256"])
    labels = read("challenge-expectations", root["expectations_sha256"])
    frozen, cases, values, answers = freeze(trial, manifest, inputs, labels, digest)
    subjects = save(trial / "subjects.py", (HERE / "subjects.py").read_bytes())
    extra, results = [], []
    if validate_faults:
        pin, withheld, extra = freeze_faults(trial, manifest, digest, frozen, subjects, cases, values, answers)
    rows, reductions = [], []
    count = run["count"]

    def elapsed():
        return run["seconds"] + time.monotonic() - start

    def charge():
        nonlocal count
        if count >= LIMIT or elapsed() >= SECONDS:
            raise TimeoutError
        count += 1

    truncated = False
    try:
        for row in cases:
            charge()
            ident = row["id"]
            for subject in SUBJECTS:
                observed = observe(values[ident], subject)
                rows.append(dict(id=ident, subject=subject, manifest_sha256=digest, observed=observed))
                if observed != answers[ident]:
                    result = reduce_failure(values[ident], subject=subject, expected=answers[ident],
                                            observed=observed, charge=charge)
                    reductions.append(dict(id=ident, source=row["source"],
                                           original_input_sha256=row["input_sha256"], **result))
                    if result.get("incomplete"):
                        raise TimeoutError
            for fault in extra:
                if elapsed() >= SECONDS:
                    raise TimeoutError
                try:
                    outcome = faulty_checkout(deepcopy(values[ident]), fault=fault)
                except Exception as exc:
                    print(f"{fault} unavailable: {type(exc).__name__}", file=sys.stderr)
                    truncated = True
                    break
                results.append(dict(id=ident, subject=fault, observed=outcome))
            if truncated:
                break
    except TimeoutError:
        truncated = True
    observations = save(trial / "observations.json", canonical(dict(rows=rows)))
    minimized = save(trial / "reductions.json", canonical(dict(rows=reductions)))
    if validate_faults:
        observations_hash = save(trial / "fault-observations.json", canonical(dict(rows=results)))
    seconds = elapsed()
    report = dict(version=1, trial=trial.name, manifest_sha256=digest, variations_sha256=frozen,
                  subjects_sha256=subjects, observations_sha256=observations, reductions_sha256=minimized,
                  truncated=truncated or seconds >= SECONDS, seconds=seconds)
    execution = save(trial / "execution.json", canonical(report))
    if validate_faults:
        validation = dict(version=1, trial=trial.name, plan_sha256=pin, withheld=withheld,
                          execution_sha256=execution, observations_sha256=observations_hash)
        save(trial / "validation.json", canonical(validation))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trial", type=Path)
    parser.add_argument("--validate-faults", action="store_true")
    args = parser.parse_args()
    print(json.dumps(measure(args.trial, validate_faults=args.validate_faults)))

"""Two fictional checkout subjects. Inputs carry histories, never oracle labels."""


def number(value):
    if type(value) is int or (isinstance(value, str) and value.isascii() and value.isdecimal()
                              and str(int(value)) == value):
        return int(value)
    raise ValueError("invalid identifier")


def checkout(payload: dict, *, ignore_branch: bool = False) -> str:
    desk, member = number(payload["desk"]), number(payload["local"])
    instant = payload["checkout"]
    missing = False
    if "held" in payload:
        locations = {number(row["branch"]) for row in payload["held"]
                     if number(row["copy"]) == number(payload["copy"])}
        if len(locations) != 1:
            missing = True
        elif desk not in locations:
            return "deny"
    if "loan" in payload:
        loan = payload["loan"]
        if loan is None:
            missing = True
        elif number(loan["copy"]) == number(payload["copy"]) and loan["end"] > instant:
            return "deny"
    if payload["events"] is None:
        return "unknown"
    active = set()
    for action, branch, local, tick in sorted(payload["events"], key=lambda row: row[3]):
        if action != "grant":
            raise ValueError("unexpected event")
        key = number(branch), number(local)
        if tick <= instant:
            active.add(key)
    found = any(local == member for _, local in active) if ignore_branch else (desk, member) in active
    if not found:
        return "deny"
    return "unknown" if missing else "allow"


def faulty_checkout(payload: dict, *, fault: str) -> str:
    """Change one behavior at a time, without access to the control table."""
    if fault == "always-allow":
        return "allow"
    if fault == "always-deny":
        return "deny"
    if fault == "ignore-branch":
        return checkout(payload, ignore_branch=True)
    if fault == "read-future":
        grants = payload["events"]
        if grants is not None:
            grants = [[op, desk, local, min(tick, payload["checkout"])] for op, desk, local, tick in grants]
        return checkout(dict(payload, events=grants))
    if fault == "ignore-availability":
        return checkout({key: value for key, value in payload.items() if key != "loan"})
    if fault == "literal-patron":
        return checkout(payload) if number(payload["local"]) == 7 else "deny"
    if fault == "unknown-as-deny":
        decision = checkout(payload)
        return "deny" if decision == "unknown" else decision
    raise ValueError("unknown checkout fault")

## The change under review

The work from `a60f1dfd6de3bb2adb7cbeb3c0e05708babd71e0` to the working tree at `634abafe03c4`. Its diff is `.planning/milestones/prove-experiments/notes/reviews/phase-4-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prove-experiments/notes/reviews/phase-4-r2/diff.patch` | `f8efbf6a446abe57f8f07f72d71b19afffa4ededdd47f31b919438b2dbe0bc4b` |
| `.devtools/components/COMPONENTS.md` | `906bbd6d659d3187a1aab8e66ca970d4ea32d102b7f4dc9b9389136be6148d06` |
| `.devtools/components/modules/_root.md` | `f2f975b2de1ce5b20bdad62b7a77c5e9e13131fca58a21a1f654b2acf52dd328` |
| `.devtools/components/modules/skills.md` | `3856a7d18857ee15fcea8ff047081f91f75c40566f379debe0f2f351d94fa57a` |
| `.devtools/reach-evidence.json` | `be69e33b874e10576c52c61aaf57d61e5abe7022ad6da6ed1b33df680c1b07e5` |
| `.planning/milestones/prove-experiments/notes/phase-4-REACH-START.json` | `6a0c6f441ff7a2322e04a90d563d32fcf1681bd7df6cfb13a1ff094ee38bce27` |
| `.planning/milestones/prove-experiments/notes/phase-4-corpus/README.md` | `642b5393362e1c3dd91cbab5beea5de008f29275e6d0c2dda6b42c01ddbceff6` |
| `.planning/milestones/prove-experiments/notes/phase-4-corpus/answers.json` | `bc52ff8295107824533f61188fb99fb4dab562bd4d47da4c650715db1caf59f7` |
| `.planning/milestones/prove-experiments/notes/phase-4-corpus/controls.json` | `0b2b1991a542bbac6580392ed926cae835fe152da86799609bc58150497edbf3` |
| `.planning/milestones/prove-experiments/notes/phase-4-readiness.json` | `ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c` |
| `.planning/milestones/prove-experiments/notes/phase-4-ruling.md` | `534460b3dbc6cfb9e5ce36053b8defafbe2c8b2e1f57b58da3c17430c5581a4c` |
| `.planning/milestones/prove-experiments/notes/phase-4-spec.md` | `169b44d01de30240d3f0f86e767114144833ee624480608ea81ff648814258d7` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-4-r1/BRIEF.md` | `12405009614d1ce7089d0f6fd94ecc517d3e5d11b9faa673cb86c1e83fe20ab3` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-4-r1/FINDINGS.md` | `cfcca425c6480b1659c0c37ef963c224cf84fb49d73cd69aebc88d67753ee648` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-4-r1/brief.json` | `8d7d8ba873ce481f0be53f1c366b362eb1085c6d6a1bea1c3a5ffb9ecc79d9be` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-4-r1/diff.patch` | `6c2c695c71deb9c86181374e8260f61eaff953feb0fec71d36013f1e46caff11` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-4-r1/review.md` | `f20eac90862bd8b42b57629ba3e34d6f35b815b0f02b4ca90e906630aec42aeb` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-4-r1/run.json` | `fed466b9b62d63e22757fcfa5c5e750432fe7976fd788b874d01503c21ef81b3` |
| `devtools/PLUGIN_VERSION` | `11a14e9a0376a16d1c8c9a8f53dcdc43f441589ec789807e1a112df4949c3630` |
| `devtools/ci_local.sh` | `8a546bc64c790e77ab22a35665dcb9f08f446fbbfd38ffde2084c71a053c6f06` |
| `devtools/plugin_parity.py` | `458d17ced0a38736370101a17f6bb5c8e3a83282a9ef35b707b9e541fd5936f7` |
| `devtools/release_plugins.py` | `cf43d528b78204482fee8b12954f1bf2e02149bd193ab38e47a393f120092a07` |
| `docs/phase.html` | `b9fa98f4e3296c50fc5a90bf9106fec7b29c6c32b246791b2a39cecfe4581477` |
| `examples/prove-lending/experiment.py` | `074e9e65a04d8a2c80fd5eee0c2999c1a264b57c107ff02e2b284b5543db205a` |
| `examples/prove-lending/fault-answers.json` | `bc52ff8295107824533f61188fb99fb4dab562bd4d47da4c650715db1caf59f7` |
| `examples/prove-lending/fault-controls.json` | `0b2b1991a542bbac6580392ed926cae835fe152da86799609bc58150497edbf3` |
| `examples/prove-lending/subjects.py` | `09bb98bf896b3e8391b889f9bf106bdce5423f6a62be3d9d17c2f1687adae2a2` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `b065498fba710c53c927f4730bbffb07ad2ad02fa86ce5d463f3d108fa8a2577` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `dddf49e3f896874a0d1da68bb5913ae92ee11ff79204f30320315df57de80606` |
| `plugins/dvtm/skills/process-phase/references/discuss.md` | `835b7391ee953cebb725f0e380aeba34b465b6940c6c6f99229cd59e1001b7d7` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `82d2a5049cb3ad2e998c08b1d7c8393230abd48ad7ae4d81e0fbb1fe12c8d343` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `162adbe63865d75d46b25b356b0be086e86f41eee98a740c04ef85ae41d0266a` |
| `plugins/dvtm/skills/process-phase/templates/PROVE.md` | `e3278230705a09a801e0532f0451a795a0245783457863122dd258afb7cd0572` |
| `plugins/dvtm/skills/process-roadmap-phase/references/discuss.md` | `835b7391ee953cebb725f0e380aeba34b465b6940c6c6f99229cd59e1001b7d7` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `82d2a5049cb3ad2e998c08b1d7c8393230abd48ad7ae4d81e0fbb1fe12c8d343` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `162adbe63865d75d46b25b356b0be086e86f41eee98a740c04ef85ae41d0266a` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PROVE.md` | `e3278230705a09a801e0532f0451a795a0245783457863122dd258afb7cd0572` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `3268ed471bd474d392b1a965241f76657965397f9c3885d52fc047589507d8e8` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `dddf49e3f896874a0d1da68bb5913ae92ee11ff79204f30320315df57de80606` |
| `plugins/dvtp/skills/process-phase/references/discuss.md` | `835b7391ee953cebb725f0e380aeba34b465b6940c6c6f99229cd59e1001b7d7` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `82d2a5049cb3ad2e998c08b1d7c8393230abd48ad7ae4d81e0fbb1fe12c8d343` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `162adbe63865d75d46b25b356b0be086e86f41eee98a740c04ef85ae41d0266a` |
| `plugins/dvtp/skills/process-phase/templates/PROVE.md` | `e3278230705a09a801e0532f0451a795a0245783457863122dd258afb7cd0572` |
| `plugins/dvtp/skills/process-roadmap-phase/references/discuss.md` | `835b7391ee953cebb725f0e380aeba34b465b6940c6c6f99229cd59e1001b7d7` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `82d2a5049cb3ad2e998c08b1d7c8393230abd48ad7ae4d81e0fbb1fe12c8d343` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `162adbe63865d75d46b25b356b0be086e86f41eee98a740c04ef85ae41d0266a` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PROVE.md` | `e3278230705a09a801e0532f0451a795a0245783457863122dd258afb7cd0572` |
| `skills/phase/process-phase/references/discuss.md` | `74ff2c82007c53bdd65c951d9873a61d3c5dfb66ca75cf5da3e6200e8a489cf2` |
| `skills/phase/process-phase/references/trials.md` | `792d305231ca40b141549b06c581e89a94bf33f5b8c78138be0e5fcce21b7c4a` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `162adbe63865d75d46b25b356b0be086e86f41eee98a740c04ef85ae41d0266a` |
| `skills/phase/process-phase/templates/PROVE.md` | `e3278230705a09a801e0532f0451a795a0245783457863122dd258afb7cd0572` |
| `tests/fixtures/plugin-parity/cells.json` | `389e226f1c24d16c592e48696c7e1404c8e5fd70c656b350453fb7fdddc9f740` |
| `tests/test_phase_trials.py` | `0f3075c54583c5f4249c7f55606067f79bb65dedbc3b9d0e1e1bdf36933db880` |
| `tests/test_plugin_parity.py` | `e295b3be53759e7fc02792490d1518a7d7aba7aa0c05ede19373731ef9c5f930` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

## Rules

- Read only. Do not edit, create, stage, commit, push or post anything.
- Do not open `.env` files, keys, tokens, `auth.json` or any other credential file, and do
  not print environment variables. If you need one, name it and go on without it.
- A finding names its file and line and the consequence someone would observe. Run what
  you can to show it; where you only read, say so.

## What to return

1. Findings, each with an id (F1, F2, ...), file and line, what is wrong, the observable
   consequence, and how to reproduce it. A finding with no observable consequence is
   style: label it so.
2. What you checked and found true.
3. What you could not check, and why.
4. A last line: `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
