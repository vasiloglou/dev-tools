# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Round 2 of 2. The five prior findings concern contradictory GND sidecars and missing facts, grouping copies by branch, mixed method rows suppressing advisory evidence, the absence of a valid installed probe, and partial writes when a report already exists. Check the repairs for those inputs first. Try to refute C2 and T1–T7 in the dev-tools phase 2 diff. Review the shared source and tests first. Check facts, labels, stable IDs, coverage, budgets, compatibility and malformed inputs. This phase deliberately withholds product support until later execution. Give numbered findings F1, F2 etc with concrete inputs, or state no findings. Name what you verified and could not verify. Use only supplied dev-tools text.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Approved obligations follow.
# Phase 2 — Reproducible lending populations

Delegated approval (auto=true), 2026-12-14. Implementation requires a fresh measured prompt.

## 2. Provenance

Plan §§0–10 at 5e30a9db and record 001-plan.md. The plan-r1 ledger prompted separate answers and genuine synthesis. The phase 1 dependency is the owner's sequencing decision in 002-phase-1-override.md at that revision. The two Gemini phase 1 reviews cover earlier revisions. No independent opinion attaches to this spec. Native phase 1 replay remains unavailable. Use the released evidence-lane protocol and keep the owner decision distinct from every measured result.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §4 C2, §9 | Same seed reproduces case IDs and labels. Empty coverage and swapped labels cannot earn Go | T1–T4 |
| §§1, 3 and held-by-checks Q8 | One bounded model per case, explicit relationships and cardinalities, no assumed composition | T1, T2 |
| §4 amendments and plan-r1 findings 1, 2, 4, 6 | Freeze inputs and labels, separate constraint and application decisions, expose uncovered variants | T2–T6 |
| §§2, 6, 7 | Keep the real baseline, timebox and owner control. Limit the fictional run to 100 cases and 60 seconds total | T3, T5 |
| §§5, 8, 9 and phase 1 boundary | Preserve registration, paid rules, legacy and both deliveries. Separate structural support from actual execution | T4–T7 |
| §10 | Advisory default and explicit enforcement. Preserve dependency digests for phase 6 | D1–D3 |
| Owner ruling and phase 1 record | Report missing native replay at close and require independent review of this diff | §11 |

## 4. Standing rules

- Independent expectations. T2 reads a separately judged answer key. GND's label applies only to the constraint.
- Visible limits. T3 and T5 preserve denominators and refuse credit for incomplete runs.
- Reproducibility. T1 binds facts, stable case IDs, seed and version. T4 mutates raw evidence.
- Compatibility. T6 covers both unselected projects and selected controls.
- A script change comes with a test. T1–T7 cover the generator, validator and installed probe through public entry points.
- The plugins are rebuilt, and released under a new version. Use release_plugins.py bump locally, update the component index and check both exports. No publication.
- A wording change says what prompted it. A matched binary pair cannot establish case coverage. Explain that limit in trials.md.
- Shared skills stay general. Lending policy lives under examples and in fictional tests. The shared reader checks generic case bindings.
- Both agents read the same file. Test Claude Code and Codex sync paths and the two installed phase layouts.
- Captures on the site are real output. No new capture selected.
- The page that describes it is updated too. Add coverage and mode semantics to docs/phase.html.

## 5. Goal

Generate at least one conforming and one violating population using the pinned GND. Replay in an independent directory with identical canonical facts, IDs and labels. Freeze a case manifest before any subject runs. Missing evidence exits 1 when required. A valid unexecuted corpus cannot establish product support.

## 6. Design

| Capability | Searches and location | Decision |
|---|---|---|
| Generate populations | synth population, generated rule cases, git grep def generated in rules_check.py | Adapt the existing subprocess pattern. Guarded rule examples do not produce the lending populations |
| Bind reports | trial evidence, claim controls, git grep def check_claim_controls in phase_tool.py | Reuse trial_facts, trial_home, the kept-close checks and strict file reader |
| Exercise deliveries | installed parity, probe workflow, git grep def _claim_controls in plugin_parity.py | Extend the isolated phase probe and mutation controls |

Record search and reuse receipts before adding any governed module. Keep the demonstration in examples/prove-lending/ with model.json, inputs.json, answers.json and generate.py. Use generate(model: Path, out: Path, *, seed: int) -> dict and decide(available: bool | None, branch: bool | None, active: bool | None) -> str. The demonstration is run explicitly. The checker never executes a model or an application.

Use GND model version 4. A copy belongs to at most one branch. A branch can hold many copies. Membership keys combine branch and local member number. A current loan binds one copy to at most one borrower. Start with a supported copy-to-branch uniqueness constraint. Check the actual grouped facts independently for a duplicated copy with different branches. Preserve the complete population and GND sidecar. Use gnd synth with explicit --seed, --baseline-seed, --class and --out. Use seed 17 and the predeclared generalization seed 29, one registered trial per seed, one measurement per trial. Replaying generation for determinism is a generation check only. A missing or quarantined class blocks C2. No authored substitute. Use dependency version 0.7.1 at 391db8dea8f0fd488d1e07fce7fae34d3579bb52 with synth.

Independently inspect the confirmed facts, then derive application labels from a reviewed table. Any established false means deny. Three true values mean allow. All other combinations mean unknown. Check all 27 combinations and the separate anchors. Preserve branch identity and the checkout instant. Include authored boundary, empty, partial, late activation and unsupported cases separately from generated ones. Empty means zero subjects. Unsupported means no generator coverage. Do not turn either into a deny.

For each trial store challenge.json with raw SHA-256 bindings to a manifest, inputs and expectations. Keep answers out of subject inputs. Write new files only, refuse conflicting replacements. Close the manifest before evaluating any subject. Use lowercase SHA-256 and canonical UTF-8 JSON with sorted keys, compact separators and no NaN for derived IDs. Sort fact rows by canonical bytes, retaining duplicates. Exclude timestamps and machine paths from identities. Include origin, normalized facts, model digest, seed, variant and generator version. Keep wall time and truncation in a separate run summary. Bind retries to the same immutable inputs.

Illustrative field shapes, substituting actual hashes and IDs at generation time

    {"version":1,"trial":"EXP-001-trial","manifest_sha256":"<hex>","inputs_sha256":"<hex>","expectations_sha256":"<hex>"}
    {"version":1,"seed":17,"obligations":[{"id":"checkout","rule_sha256":"<hex>","scope":{"branch":"north"},"required":["eligible","inactive"],"dependencies":{"model":"<hex>","generator":"<hex>","adapter":"<hex>","decisions":"<hex>","gnd":"<hex>"}}],"cases":[{"id":"<hex>","obligation":"checkout","variant":"eligible","origin":"authored","input_sha256":"<hex>"}],"uncovered":[]}
    {"<hex>":{"available":true,"branch":true,"active":true}}
    {"<hex>":"allow"}

Use manifest.json, challenge-inputs.json and challenge-expectations.json in the registered directory. Generated cases also bind population and sidecar hashes, constraint ID and conforming or violating class. Require one unique ID per case, matching input and answer sets, explicit scope and dependencies. List missing variants by obligation with reason, count and denominator. Never silently truncate.

In skills/phase/process-phase/scripts/phase_tool.py add check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes: list | None) -> list. Normative order lives in references/trials.md. Preserve prior prove issues. CONTEXT challenge defaults to advisory for supplied evidence, required only on selection. Refuse other explicit values. No report and no selection leaves previous exits unchanged. Require phase-local registered kept trials for reported methods. Reject symlinks, escapes, malformed fields, duplicate keys, stale hashes and mismatched IDs with exit 1. A missing required report exits 1. Well-formed but incomplete evidence reports inadequate_measurement before any product comparison. Preserve observed counts even if no credit is due. Advisory findings leave a prior exit 0 unchanged. Required incomplete evidence exits 1. Execution and fault checks arrive in phases 3 and 4. A frozen corpus alone cannot yield supported, even if its generation command exited 0.

## 7. Decisions

| ID | Alternatives and cost | Ruling on 2026-12-14 under auto=true |
|---|---|---|
| D1 | Default enforcement changes legacy exits. Explicit selection limits refusal to intended consumers | Explicit required mode and advisory reporting otherwise |
| D2 | Combining synthesis and application answers would hide labeling errors. Separate labels require additional checks | Keep independent decision anchors and constraint rechecks |
| D3 | Accepting empty or merely generated evidence would overstate coverage. Withholding credit postpones support until observations exist | Withhold credit and retain uncovered obligations |
| D4 | A second seed costs part of the same budget. Expanding after seeing results biases coverage | Freeze seeds 17 and 29, 100 cases and 60 seconds combined, zero additional spend |

## 8. Verification selection

Write failing cases before production edits. Run on the designated remote host with Python 3.11 and pinned GND. Preserve exits, timing, counts and revision.

| ID | Case and expected result | Gate |
|---|---|---|
| T1 | Real synthesis both classes and independent replay exit 0. Compare exact ID, fact and label sets. Missing class, quarantine, different facts or wrong uniqueness prediction fail the evidence check | FOCUS |
| T2 | Independent 27-row truth table and nine approved anchors agree. Flip a known answer and require refusal. Confirm wrong branch, inactive, late activation and boundary outcomes | FOCUS |
| T3 | Empty, partial, unsupported and exhausted budgets expose counts and reasons. Authored cases never earn synthesis credit. Confirm one trial per seed and the combined caps | FOCUS |
| T4 | Missing file, symlink, directory, invalid encoding, duplicate key, unknown field, stale digest, duplicate or foreign case, mismatched trial and overwrite each exit 1 | FOCUS |
| T5 | Missing, extra or swapped labels refuse. Valid unexecuted manifest reports inadequate_measurement, advisory exits 0 and required exits 1. Missing required reports and invalid mode exit 1 | FOCUS |
| T6 | Unselected legacy, phase 1 claims, existing paid restrictions, synced readers and ordinary trials retain exits | FOCUS |
| T7 | Both isolated plugins observe the advisory and required branches, including a mutation that drops enforcement. Check catalog, pins, inventories, index and merge-base exports | PARITY, MUTATION, INDEX, BUILD |

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge -q
    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    bash devtools/ci_local.sh parity

Check staged bytes, applicable reachability obligations and strict changed index against the phase start. Run the broader matrix once at milestone close. No historical replay or network-dependent acceptance run selected.

## 9. Outside phase 2

No GND edits, production subject execution, mutation scoring, lock changes, evidence inheritance or public release. The fictional example cannot validate an adopter's real baseline.

## 10. Size

Estimate 230 generator lines, 180 checker lines, 300 tests and 100 documentation and parity lines. Count regenerated files separately.

## 11. Approval instrument

Corpus first. The fictional stories and separate inputs and answers in phase-2-corpus bind the decision anchors. The actual synthesis results must be discovered from the pin. The implementability sweep confirmed the pin exposes the requested class, baseline seed and seed options. T1 must establish actual support and determinism before integration. The CLI alone gives no such evidence. No separate spec review. Use the previously authorized Gemini 4 Neon High through agy on dev-tools material only for independent diff review. No controller approved.

dvt-verification {"driver":"codex","slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
- C2. These shared changes implement them. Generated copies repeat the same logic.
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index 199442e1..936995b9 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -91,7 +91,7 @@ WORKFLOW = ".github/workflows/gates.yml"
 WORKFLOW_SHA256 = "9bf8acbae1f2d5d69d54e0e1227989efb127bc3b80922542e71a2ed169a18dc0"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "f35d202f65bb0f402c33adae0beabfde66cda2450b4d486ee0798b25d2236233"
+CASE_SHA256 = "9fcc1ec25e385e0b3224b5bd976eb97212b665dfe4c2bc786466d9f2424537bc"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap", "exposure"},
@@ -1030,8 +1030,8 @@ class Probes:
         with tempfile.TemporaryDirectory() as temp:
             found, refused = self._exposure(path, project_at(Path(temp)))
         with tempfile.TemporaryDirectory() as temp:
-            pair, missing = self._claim_controls(path, project_at(Path(temp)))
-        return [entry["id"], found, pair], [denied["error"]["code"], refused, missing]
+            pair, missing, advisory, enforced = self._claim_controls(path, project_at(Path(temp)))
+        return [entry["id"], found, pair, advisory], [denied["error"]["code"], refused, missing, enforced]
 
     def _claim_controls(self, path, project):
         """Remove a negative case and rebind every digest so only the pair is missing."""
@@ -1081,8 +1081,51 @@ class Probes:
         good = {"id": "a", "observed": "allow"}
         bad = {"id": "b", "observed": "deny"}
         pair = prove({"a": "active", "b": "inactive"}, {"a": "allow", "b": "deny"}, [good, bad], 0)
+        advisory, enforced = self._challenge(phase, trial, run, save)
+        (project / "trials" / trial / "challenge.json").unlink()
         missing = prove({"a": "active"}, {"a": "allow"}, [good], 1)
-        return pair["data"]["checks"], [i["message"] for i in missing["data"]["issues"]]
+        return (pair["data"]["checks"], [i["message"] for i in missing["data"]["issues"]],
+                advisory, enforced)
+
+    def _challenge(self, phase, trial, run, save):
+        """Compare broken and frozen evidence before removing the paired controls."""
+        context = phase / "04-CONTEXT.md"
+        original = context.read_text()
+        advisory, enforced = [], []
+
+        def challenge():
+            try:
+                context.write_text(original)
+                info = run("check", "--prove", "04")
+                context.write_text(original.replace("trial_home:", "challenge: required\ntrial_home:"))
+                refusal = run("check", "--prove", "04", code=1)
+            except ValueError as exc:
+                raise ValueError(f"challenge: {str(exc).splitlines()[0]}") from exc
+            advisory.extend(n for n in info["data"]["notes"] if n.startswith("challenge "))
+            enforced.extend(i["message"] for i in refusal["data"]["issues"])
+
+        save("challenge.json", {})
+        challenge()
+
+        def canonical_hash(value):
+            return digest(json.dumps(value, sort_keys=True, separators=(",", ":")).encode())
+
+        deps = dict.fromkeys(("model", "generator", "adapter", "decisions", "gnd"), "a" * 64)
+        ob = dict(id="checkout", rule_sha256="b" * 64, scope={"desk": 1},
+                  required=["active"], dependencies=deps)
+        value = {"active": True}
+        row = dict(obligation="checkout", variant="active", origin="authored", input_sha256=canonical_hash(value))
+        key = canonical_hash(dict(**row, seed=17, dependencies=deps))
+        frozen = dict(version=1, seed=17, obligations=[ob], cases=[dict(**row, id=key)], uncovered=[])
+        save("challenge.json", dict(version=1, trial=trial, manifest_sha256=save("manifest.json", frozen),
+             inputs_sha256=save("challenge-inputs.json", {key: value}),
+             expectations_sha256=save("challenge-expectations.json", {key: "allow"})))
+        challenge()
+        context.write_text(original)
+        require(len(advisory) == 2 and advisory == enforced
+                and "invalid evidence" in advisory[0] and "inadequate_measurement" in advisory[1],
+                "challenge: expected invalid evidence followed by a frozen corpus in both modes")
+        return advisory, enforced
 
     def _exposure(self, path, project):
         """Exercise preview and comparison in both clients on separate sibling histories."""
diff --git a/examples/prove-lending/answers.json b/examples/prove-lending/answers.json
new file mode 100644
index 00000000..ce5562f4
--- /dev/null
+++ b/examples/prove-lending/answers.json
@@ -0,0 +1,11 @@
+{
+  "eligible": "allow",
+  "inactive": "deny",
+  "other-desk": "deny",
+  "on-loan": "deny",
+  "missing-membership": "unknown",
+  "missing-branch": "unknown",
+  "missing-availability": "unknown",
+  "known-blocker": "deny",
+  "unobserved": "unknown"
+}
diff --git a/examples/prove-lending/generate.py b/examples/prove-lending/generate.py
new file mode 100644
index 00000000..86cceaec
--- /dev/null
+++ b/examples/prove-lending/generate.py
@@ -0,0 +1,168 @@
+"""Freeze one fictional checkout trial per seed using GND 0.7.1 with synth."""
+import argparse
+import hashlib
+import json
+from pathlib import Path
+import subprocess
+import time
+
+TARGET = "fact_types[held].constraints[0]"
+PIN = "0.7.1@391db8dea8f0fd488d1e07fce7fae34d3579bb52"
+SECONDS = 30
+LIMIT = 50
+
+
+def canonical(value):
+    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
+                      allow_nan=False).encode()
+
+
+def sha(raw):
+    return hashlib.sha256(raw).hexdigest()
+
+
+def save(path, raw):
+    with path.open("xb") as stream:
+        stream.write(raw)
+    return sha(raw)
+
+
+def decide(available: bool | None, branch: bool | None, active: bool | None) -> str:
+    values = available, branch, active
+    if False in values:
+        return "deny"
+    return "allow" if all(values) else "unknown"
+
+
+def checkout(rows, *, copy=1, loan_end=10, activation=9):
+    """One copy and one local member at checkout. Times are integer ticks."""
+    branches = {row["branch"] for row in rows if row["copy"] == copy}
+    desk = min(branches)
+    observations = [loan_end <= 10, True if len(branches) == 1 else None, activation <= 10]
+    return dict(held=rows, desk=desk, checkout=10, member=[desk, 1], activation=activation,
+                loan={"copy": copy, "borrower": [desk, 2], "end": loan_end},
+                observations=observations)
+
+
+def population(pop, meta, kind, seed):
+    """Check actual facts independently of the generator's prediction."""
+    doc = json.loads(pop)
+    rows = sorted(doc["facts"]["held"], key=canonical)
+    groups = {}
+    for row in rows:
+        if type(row["copy"]) is not int or type(row["branch"]) is not int:
+            raise ValueError("expected integer identifiers")
+        groups.setdefault(row["copy"], set()).add(row["branch"])
+    if not groups:
+        raise ValueError("no subjects")
+    duplicates = [copy for copy, desks in groups.items() if len(desks) > 1]
+    duplicate = bool(duplicates)
+    violating = kind == "violating"
+    if (duplicate != violating or doc["population"]["label"] != kind or meta["class"] != kind
+            or meta["population_sha256"] != sha(pop) or meta["gnd_version"] != "0.7.1"
+            or meta["generator_version"] != "gnd-synth/1"
+            or meta["baseline_seed" if violating else "seed"] != seed
+            or meta["expectations"][TARGET]["expected_verdict"] != ("fail" if violating else "pass")
+            or violating and (meta["target"] != TARGET or meta["isolation_verified"] is not True)):
+        raise ValueError("wrong uniqueness prediction or provenance")
+    return checkout(rows, copy=min(duplicates or groups))
+
+
+def synthesize(model, out, seed, kind, remaining):
+    folder = out / ("raw-" + kind)
+    folder.mkdir()
+    result = subprocess.run(["gnd", "synth", str(model.resolve()), "--out", str(folder.resolve()),
+                             "--class", kind, "--seed", str(seed), "--baseline-seed", str(seed),
+                             "--format", "json"], capture_output=True, check=True, timeout=remaining)
+    report = json.loads(result.stdout)
+    if report["exit_code"] or report.get("quarantined"):
+        raise ValueError("quarantined generation")
+    selected = [p for p in report["populations"] if p["class"] == kind and
+                (kind == "conforming" or p.get("operator") == "duplicate-covered-role-value")]
+    if len(selected) != 1:
+        raise ValueError("missing or ambiguous class")
+    pop, side = (Path(selected[0][key]).read_bytes() for key in ("population", "sidecar"))
+    value = population(pop, json.loads(side), kind, seed)
+    return value, {"class": kind, "constraint": TARGET,
+                   "population_sha256": save(out / (kind + ".json"), pop),
+                   "sidecar_sha256": save(out / (kind + ".meta.json"), side)}
+
+
+def generate(model: Path, out: Path, *, seed: int) -> dict:
+    start = time.monotonic()
+    if seed not in (17, 29) or not out.is_dir() or out.is_symlink():
+        raise ValueError("use a registered trial directory and seed 17 or 29")
+    kinds = ("conforming", "violating")
+    targets = {"challenge-model.json", "challenge.json", "run.json", "manifest.json",
+               "challenge-inputs.json", "challenge-expectations.json"}
+    for kind in kinds:
+        targets.update(("raw-" + kind, kind + ".json", kind + ".meta.json"))
+    for path in out.iterdir():
+        if path.name in targets:
+            raise FileExistsError(path.name)
+    anchors = json.loads(model.with_name("inputs.json").read_bytes())
+    key = model.with_name("answers.json").read_bytes()
+    answers = json.loads(key)
+    if len(anchors) != 9 or {k: decide(*v) for k, v in anchors.items()} != answers:
+        raise ValueError("anchor mismatch")
+    code = sha(Path(__file__).read_bytes())
+    deps = dict(model=sha(model.read_bytes()), generator=code, adapter=code, decisions=sha(key),
+                gnd=sha(PIN.encode()))
+    cases, inputs, labels = [], {}, {}
+    missing = {"empty": "zero subjects", "unsupported": "no generator coverage"}
+    required = [*anchors, "boundary", "late", *kinds, *missing]
+    obligation = dict(id="checkout", scope={"checkout": 10, "selected_copies": 1}, required=required,
+                      rule_sha256=sha(canonical(anchors)), dependencies=deps)
+
+    def add(variant, value, expected, **extra):
+        row = dict(variant=variant, obligation="checkout", input_sha256=sha(canonical(value)),
+                   origin="generated" if extra else "authored", **extra)
+        identity = {k: v for k, v in row.items() if k not in ("population_sha256", "sidecar_sha256")}
+        ident = sha(canonical(dict(**identity, seed=seed, dependencies=deps)))
+        cases.append(dict(**row, id=ident))
+        inputs[ident], labels[ident] = value, expected
+
+    save(out / "challenge-model.json", model.read_bytes())
+    try:
+        if len(required) - len(missing) > LIMIT:
+            raise ValueError("case budget exhausted")
+        for name, values in anchors.items():
+            add(name, dict(checkout=10, desk=1, member=[2 if values[1] is False else 1, 1],
+                           observations=values), answers[name])
+        held = [{"copy": 1, "branch": 1}]
+        for name, activation, expected in [("boundary", 10, "allow"), ("late", 11, "deny")]:
+            value = checkout(held, activation=activation)
+            if decide(*value["observations"]) != expected:
+                raise ValueError("boundary mismatch")
+            add(name, value, expected)
+        for kind in kinds:
+            remaining = SECONDS - (time.monotonic() - start)
+            if remaining <= 0:
+                raise TimeoutError("time budget exhausted")
+            value, source = synthesize(out / "challenge-model.json", out, seed, kind, remaining)
+            add(kind, value, decide(*value["observations"]), **source)
+        gaps = [dict(obligation="checkout", variant=v, count=0, denominator=len(required), reason=r)
+                for v, r in missing.items()]
+        manifest = dict(version=1, seed=seed, cases=cases, obligations=[obligation], uncovered=gaps)
+        report = dict(version=1, trial=out.name,
+                      manifest_sha256=save(out / "manifest.json", canonical(manifest)),
+                      inputs_sha256=save(out / "challenge-inputs.json", canonical(inputs)),
+                      expectations_sha256=save(out / "challenge-expectations.json", canonical(labels)))
+        if time.monotonic() - start > SECONDS:
+            raise TimeoutError("time budget exhausted")
+    except Exception as exc:
+        save(out / "run.json", canonical(dict(count=len(cases), seconds=time.monotonic() - start,
+                                             truncated=True, reason=type(exc).__name__)))
+        raise
+    save(out / "run.json", canonical(dict(count=len(cases), seconds=time.monotonic() - start,
+                                         truncated=False)))
+    save(out / "challenge.json", canonical(report))
+    return manifest
+
+
+if __name__ == "__main__":
+    parser = argparse.ArgumentParser(description=__doc__)
+    parser.add_argument("trial", type=Path)
+    parser.add_argument("--seed", type=int, required=True, choices=(17, 29))
+    args = parser.parse_args()
+    generate(Path(__file__).with_name("model.json"), args.trial, seed=args.seed)
diff --git a/examples/prove-lending/inputs.json b/examples/prove-lending/inputs.json
new file mode 100644
index 00000000..3a0c44ad
--- /dev/null
+++ b/examples/prove-lending/inputs.json
@@ -0,0 +1,11 @@
+{
+  "eligible": [true, true, true],
+  "inactive": [true, true, false],
+  "other-desk": [true, false, true],
+  "on-loan": [false, true, true],
+  "missing-membership": [true, true, null],
+  "missing-branch": [true, null, true],
+  "missing-availability": [null, true, true],
+  "known-blocker": [false, null, null],
+  "unobserved": [null, null, null]
+}
diff --git a/examples/prove-lending/model.json b/examples/prove-lending/model.json
new file mode 100644
index 00000000..ec03a463
--- /dev/null
+++ b/examples/prove-lending/model.json
@@ -0,0 +1,55 @@
+{
+  "version": 4,
+  "model_id": "urn:example:lending@1",
+  "rejected_proposals": [],
+  "source": {
+    "kind": "text-conversation",
+    "mode": "one-shot",
+    "confidence": "standard"
+  },
+  "object_types": [
+    {
+      "id": "copy",
+      "name": "Copy",
+      "kind": "value",
+      "primitive": "Integer"
+    },
+    {
+      "id": "branch",
+      "name": "Branch",
+      "kind": "value",
+      "primitive": "Integer"
+    }
+  ],
+  "fact_types": [
+    {
+      "id": "held",
+      "reading": "{Copy} belongs to {Branch}",
+      "roles": [
+        {
+          "role_name": "copy",
+          "object_type": "copy"
+        },
+        {
+          "role_name": "branch",
+          "object_type": "branch"
+        }
+      ],
+      "constraints": [
+        {
+          "type": "uniqueness",
+          "roles": [
+            "copy"
+          ],
+          "modality": "alethic",
+          "source": "explicit",
+          "status": "confirmed",
+          "provenance": {
+            "user_quote": "A copy belongs to at most one branch."
+          }
+        }
+      ]
+    }
+  ],
+  "constraints": []
+}
diff --git a/skills/phase/process-phase/references/discuss.md b/skills/phase/process-phase/references/discuss.md
index 85e8e5be..496bd492 100644
--- a/skills/phase/process-phase/references/discuss.md
+++ b/skills/phase/process-phase/references/discuss.md
@@ -77,6 +77,9 @@ the artifact check.
    A complete method row can still describe a check that always allows.
    To require a discriminating pair, select `claim_controls: required` in
    CONTEXT and follow “Paired claim controls” in `references/trials.md`.
+   For broader coverage, name the required variants and budget before
+   generation. Select `challenge: advisory` or `challenge: required` as
+   described under “Frozen challenges” in `references/trials.md`.
 5. **Smallest outcome contract.** Only the targets that held and the outcomes
    the prototype showed matter. Specify locks exactly these. Fill the **method
    record**: one row per Go or Pivot goal with the asset hash, metric
diff --git a/skills/phase/process-phase/references/trials.md b/skills/phase/process-phase/references/trials.md
index f2c9db14..9e055717 100644
--- a/skills/phase/process-phase/references/trials.md
+++ b/skills/phase/process-phase/references/trials.md
@@ -49,6 +49,52 @@ Trial writers share `.trials.lock` in the trial home. Leave the file in
 place between commands so concurrent writers use the same lock. To keep
 it out of Git status, add `/.trials.lock` to that directory's `.gitignore`.
 
+## Frozen challenges
+
+A matched pair can miss every branch boundary. List variants before
+generation. Use `trial_home`, format 2 and a separate registered trial
+for each seed. Close the trial as kept with its result unchanged. The
+following setting in CONTEXT is independent of claim_controls.
+
+- Omit `challenge` or use `challenge: advisory` to report supplied evidence
+  in notes without changing the prior exit. No report is needed.
+- Set `challenge: required` to require each method's report. Missing,
+  invalid or incomplete evidence exits 1. Other mode values exit 1.
+- A frozen corpus has zero executed cases. Even full variant coverage
+  reports `inadequate_measurement`. No product comparison is possible.
+
+Freeze these regular UTF-8 JSON files in the trial directory before any
+subject runs. Use unique keys and finite numbers. Never overwrite a run.
+Retain the original report digest separately for replay. The reader checks
+bindings within the supplied files. It cannot detect a coordinated rewrite.
+
+1. In `manifest.json` set version 1, nonnegative integer seed, obligations,
+   cases and uncovered arrays. Each obligation has a unique id, rule_sha256,
+   a nonempty scope object, a required list of distinct variant names and
+   dependencies with model, generator, adapter, decisions and gnd digests.
+2. Each case has id, obligation, variant, origin (authored or generated)
+   and input_sha256 of the canonical input object. Generated cases also
+   have constraint, class (conforming or violating), population_sha256
+   and sidecar_sha256. Bind one pair of files per class, named after the
+   class with .json and .meta.json suffixes. Preserve the GND population
+   and sidecar. Check the constraint independently before admission.
+3. Hash the canonical case object without id or either raw artifact digest,
+   adding seed and the obligation's dependencies, to derive id. Normalize
+   fact rows by sorting canonical bytes with duplicates retained. Canonical
+   means UTF-8 JSON with sorted keys, compact separators and literal Unicode.
+   All digests are lowercase SHA-256. Keep timing and paths out of IDs.
+4. For each missing variant include one uncovered entry with obligation,
+   variant, reason, count 0 and denominator equal to the number required
+   for that obligation. Record time and truncation outside the manifest.
+5. Key `challenge-inputs.json` and `challenge-expectations.json` by exactly
+   those case IDs. Only the first supplies subject inputs. The second
+   holds independent allow, deny or unknown answers. A constraint violation
+   alone says nothing about the application outcome.
+6. Write `challenge.json` last with version 1, trial and the raw file hashes
+   manifest_sha256, inputs_sha256 and expectations_sha256. Check the method
+   and kept close first, then hashes, IDs, coverage and measurement adequacy.
+   The reader never runs the generator or application.
+
 ## Paired claim controls
 
 A lending check that always allows can look right on an active member.
diff --git a/skills/phase/process-phase/scripts/phase_tool.py b/skills/phase/process-phase/scripts/phase_tool.py
index b90ad265..8c7afa55 100644
--- a/skills/phase/process-phase/scripts/phase_tool.py
+++ b/skills/phase/process-phase/scripts/phase_tool.py
@@ -2612,9 +2612,10 @@ def _control_file(folder, name, expected):
     if path.is_symlink() or not path.is_file():
         raise ValueError
     raw = path.read_bytes()
-    if hashlib.sha256(raw).hexdigest() != expected:
+    if not (name == "challenge.json" and expected is None) and hashlib.sha256(raw).hexdigest() != expected:
         raise ValueError
     obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
+    json.dumps(obj, allow_nan=False, ensure_ascii=False).encode()
     if not isinstance(obj, dict):
         raise ValueError
     return obj
@@ -2721,6 +2722,154 @@ def check_claim_controls(pl: Planning, nn: str, methods: list, *, facts, retaine
     return problems
 
 
+def _challenge_digest(value):
+    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
+    return hashlib.sha256(raw.encode()).hexdigest()
+
+
+def _challenge_manifest(folder, trial):
+    """Validate the frozen projection. No application or generator runs during prove."""
+    def require(condition):
+        if not condition:
+            raise ValueError
+
+    def fields(obj, names):
+        require(isinstance(obj, dict) and obj.keys() == set(names.split()))
+
+    def name(value):
+        return isinstance(value, str) and value.strip()
+
+    def digest(value):
+        return isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value)
+
+    report = _control_file(folder, "challenge.json", None)
+    fields(report, "version trial manifest_sha256 inputs_sha256 expectations_sha256")
+    require(report["trial"] == trial)
+    manifest = _control_file(folder, "manifest.json", report["manifest_sha256"])
+    inputs = _control_file(folder, "challenge-inputs.json", report["inputs_sha256"])
+    labels = _control_file(folder, "challenge-expectations.json", report["expectations_sha256"])
+    fields(manifest, "version seed obligations cases uncovered")
+    for doc in (report, manifest):
+        require(type(doc["version"]) is int and doc["version"] == 1)
+    seed = manifest["seed"]
+    require(type(seed) is int and seed >= 0)
+    for key in ("obligations", "cases", "uncovered"):
+        require(isinstance(manifest[key], list))
+    obligations, required = {}, set()
+    for ob in manifest["obligations"]:
+        fields(ob, "id rule_sha256 scope dependencies required")
+        ident, variants, deps = ob["id"], ob["required"], ob["dependencies"]
+        require(name(ident) and ident not in obligations and digest(ob["rule_sha256"]))
+        require(isinstance(ob["scope"], dict) and ob["scope"] and all(map(name, ob["scope"])))
+        _challenge_digest(ob["scope"])
+        fields(deps, "model generator adapter decisions gnd")
+        require(all(map(digest, deps.values())))
+        require(isinstance(variants, list) and variants and all(map(name, variants)))
+        require(len(set(variants)) == len(variants))
+        obligations[ident] = ob
+        required.update((ident, v) for v in variants)
+    require(obligations)
+    seen, covered, generated = set(), set(), set()
+    for case in manifest["cases"]:
+        require(isinstance(case, dict))
+        keys = "id obligation variant origin input_sha256"
+        if case["origin"] == "generated":
+            keys += " class constraint population_sha256 sidecar_sha256"
+            kind = case["class"]
+            require(kind in ("conforming", "violating") and kind not in generated and name(case["constraint"]))
+            pop = _control_file(folder, kind + ".json", case["population_sha256"])
+            meta = _control_file(folder, kind + ".meta.json", case["sidecar_sha256"])
+            source_seed = meta["baseline_seed" if kind == "violating" else "seed"]
+            constraint = case["constraint"]
+            facts = pop["facts"]
+            require(isinstance(facts, dict) and any(facts.values()) and all(
+                isinstance(rows, list) and all(isinstance(row, dict) and row for row in rows)
+                for rows in facts.values()))
+            require(meta["population_sha256"] == case["population_sha256"] and meta["class"] == kind
+                    and type(source_seed) is int and source_seed == seed and pop["population"]["label"] == kind)
+            if kind == "violating":
+                require(meta["target"] == constraint and meta["isolation_verified"] is True)
+            verdict = "fail" if kind == "violating" else "pass"
+            require(isinstance(meta["expectations"], dict)
+                    and meta["expectations"][constraint]["expected_verdict"] == verdict)
+            generated.add(kind)
+        else:
+            require(case["origin"] == "authored")
+        fields(case, keys)
+        ident, pair = case["id"], (case["obligation"], case["variant"])
+        require(pair in required and digest(ident) and ident not in seen)
+        require(isinstance(inputs[ident], dict) and inputs[ident]
+                and case["input_sha256"] == _challenge_digest(inputs[ident]))
+        require(labels[ident] in ("allow", "deny", "unknown"))
+        identity = {k: v for k, v in case.items() if k not in ("id", "population_sha256", "sidecar_sha256")}
+        require(ident == _challenge_digest(dict(**identity, seed=seed, dependencies=obligations[pair[0]]["dependencies"])))
+        seen.add(ident)
+        covered.add(pair)
+    require(seen == inputs.keys() == labels.keys())
+    missing = required - covered
+    gaps = []
+    for gap in manifest["uncovered"]:
+        fields(gap, "obligation variant reason count denominator")
+        pair = gap["obligation"], gap["variant"]
+        require(pair in missing and name(gap["reason"]))
+        total = len(obligations[pair[0]]["required"])
+        require(type(gap["count"]) is int and gap["count"] == 0
+                and type(gap["denominator"]) is int and gap["denominator"] == total)
+        missing.remove(pair)
+        gaps.append(f"{pair[0]}/{pair[1]} 0/{total} {gap['reason']}")
+    require(not missing)
+    unit = "case" if len(seen) == 1 else "cases"
+    return (f"{len(seen)} {unit}, {len(generated)} generated, {len(covered)}/{len(required)} variants, "
+            f"0 executed" + "".join(", " + gap for gap in gaps))
+
+
+def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes: list | None) -> list:
+    """Report supplied evidence by default. A frozen corpus has no subject observations."""
+    phase = pl.phase_dir(nn)
+    context = phase / (nn + "-CONTEXT.md") if phase else None
+    if not context or not context.is_file():
+        return []
+    text = context.read_text(encoding="utf-8")
+    front, _ = split_frontmatter(text)
+    settings = [line for line in front or [] if re.match(r"^challenge\s*:", line)]
+    mode = parse_frontmatter(text).get("challenge", "advisory")
+    location = rel(pl.root, context)
+    if len(settings) > 1 or mode not in ("advisory", "required"):
+        return [issue(location, 0, "prove", "challenge needs advisory or required")]
+    home = trial_home(pl, nn)
+    messages = []
+    inside = {row["method"] for row in facts.get("method_inside_home", [])}
+    if mode == "required" and (not home or not methods or len(inside) != len(methods)):
+        messages.append("challenge needs a registered method inside the trial home")
+    if home:
+        trials = {row["trial"] for row in facts.get("method_trial", []) if row["method"] in inside}
+        for trial in sorted(trials):
+            required = ("trial", "trial_folder", "closed_trial", "closable_trial", "kept_trial",
+                        "answered_trial", "unchanged_conclusions")
+            if not TRIAL_ID.fullmatch(trial) or not trial_directory(home, trial):
+                if mode == "required":
+                    messages.append("challenge needs a phase-local trial directory")
+                continue
+            folder = home / trial
+            report = folder / "challenge.json"
+            if not report.exists() and not report.is_symlink() and mode == "advisory":
+                continue
+            if not all({"trial": trial} in facts.get(key, []) for key in required):
+                messages.append(f"challenge {trial} needs an unchanged kept trial in phase {nn}")
+                continue
+            try:
+                counts = _challenge_manifest(folder, trial)
+            except (OSError, ValueError, TypeError, KeyError, RecursionError):
+                messages.append(f"challenge {trial} missing or invalid evidence")
+            else:
+                messages.append(f"challenge {trial} inadequate_measurement, {counts}")
+    if mode == "required":  # enforce challenge
+        return [issue(location, 0, "prove", message) for message in messages]
+    if notes is not None:
+        notes.extend(messages)
+    return []
+
+
 def check_prove(pl: Planning, nn: str, notes=None) -> list:
     pdir = pl.phase_dir(nn)
     path = (pdir or pl.dir / "phases" / nn) / (nn + "-EVIDENCE/prove.md")
@@ -2764,9 +2913,12 @@ def check_prove(pl: Planning, nn: str, notes=None) -> list:
     if mode is not None and (mode != "required" or version != "2"):
         issues.append(issue(rel(pl.root, path), 0, "prove", "claim_controls needs required and prove_format: 2"))
         return issues
+    if version != "2" and "challenge" in parse_frontmatter(context_text):
+        issues.extend(check_challenge(pl, nn, [], facts={}, notes=notes))
     if version == "2":
         methods = [cells for _, cells in tables[0][1:]] if tables and tables[0][0][1] == expected else []
         facts = trial_facts(pl, nn, methods)
+        issues.extend(check_challenge(pl, nn, methods, facts=facts, notes=notes))
         if mode == "required":
             if not facts.get("trial_log"):
                 return issues + [issue(rel(pl.root, path), 0, "prove", "Claim controls require a trial home and log")]
diff --git a/skills/phase/process-phase/templates/PROVE.md b/skills/phase/process-phase/templates/PROVE.md
index c8addfbd..686f2969 100644
--- a/skills/phase/process-phase/templates/PROVE.md
+++ b/skills/phase/process-phase/templates/PROVE.md
@@ -32,6 +32,10 @@ per retained goal with the SHA-256 of the trial's controls.json. See references/
 | G1 | EXP-001-trial | replace with lowercase digest |
 -->
 
+<!-- For a challenge, name the kept trial and record required variants,
+uncovered counts and reasons. Freeze challenge.json before execution.
+See references/trials.md. Generation alone cannot justify Go. -->
+
 ## 5. Smallest outcome contract
 <!-- Only the targets that held (Go, or a Pivot whose measured replacement target held in §3) and the observable outcomes the prototype showed matter. Specify locks exactly these; NN-01 automates this prototype on the same asset and metric. -->
 
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index d9d0e63e..1c8f455e 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -553,3 +553,298 @@ def test_claim_controls_markdown(project, fragment, where, code):
     response = run("check", "--prove", "04", plain=True, code=code)
     if code:
         assert "Claim controls" in json.dumps(response["data"]["issues"])
+
+
+LENDING = ROOT / "examples/prove-lending"
+
+
+def lending():
+    import runpy
+    return runpy.run_path(str(LENDING / "generate.py"))
+
+
+def test_challenge_decisions(tmp_path):
+    from itertools import product
+    api = lending()
+    for values in product((True, False, None), repeat=3):
+        expected = "allow" if all(values) else "unknown" if all(x is not False for x in values) else "deny"
+        assert api["decide"](*values) == expected
+    source = ROOT / ".planning/milestones/prove-experiments/notes/phase-2-corpus"
+    for name in ("answers.json", "inputs.json"):
+        assert (LENDING / name).read_bytes() == (source / name).read_bytes()
+    shutil.copytree(LENDING, tmp_path / "bad")
+    answers = tmp_path / "bad/answers.json"
+    answers.write_text(answers.read_text().replace('"allow"', '"deny"'))
+    (tmp_path / "out").mkdir()
+    with pytest.raises(ValueError, match="anchor"):
+        api["generate"](answers.with_name("model.json"), tmp_path / "out", seed=17)
+
+
+@pytest.mark.skipif(not GND, reason="requires pinned GND with synth")
+def test_challenge_replay(project, tmp_path):
+    repo, run = project
+    generate = lending()["generate"]
+    trials = []
+    for seed in (17, 29):
+        trial = register(run, plain=True)
+        trials.append(trial)
+        folder = repo / "trials/04" / trial
+        replay = tmp_path / "replay" / trial
+        replay.mkdir(parents=True)
+        manifest = generate(LENDING / "model.json", folder, seed=seed)
+        generate(LENDING / "model.json", replay, seed=seed)
+        for name in ("challenge-inputs.json", "challenge-expectations.json"):
+            assert (folder / name).read_bytes() == (replay / name).read_bytes()
+        with pytest.raises(FileExistsError):
+            generate(LENDING / "model.json", folder, seed=seed)
+        cases = manifest["cases"]
+        labels = json.loads((folder / "challenge-expectations.json").read_text())
+        assert {c["id"] for c in cases} == set(labels)
+        assert {c["variant"]: labels[c["id"]] for c in cases if c["origin"] == "authored"} == {
+            **json.loads((LENDING / "answers.json").read_text()), "boundary": "allow", "late": "deny"}
+        generated = [c for c in cases if c["origin"] == "generated"]
+        assert sorted(c["class"] for c in generated) == ["conforming", "violating"]
+        assert {c["variant"] for c in manifest["uncovered"]} == {"empty", "unsupported"}
+        summary = json.loads((folder / "run.json").read_text())
+        assert len(cases) == summary["count"] <= 50 and summary["seconds"] <= 30
+        run("trial", "--phase", "04", "--close", trial, "--result", "generated",
+            "--disposition", "kept", plain=True)
+        method(repo, trial)
+        result = run("check", "--prove", "04", plain=True)
+        assert "inadequate_measurement" in str(result) and "13 cases, 2 generated, 13/15 variants" in str(result)
+        assert "empty 0/15 zero subjects" in str(result) and "unsupported 0/15 no generator coverage" in str(result)
+        context = repo / ".planning/phases/04-local/04-CONTEXT.md"
+        before = context.read_text()
+        context.write_text(before.replace("trial_home:", "challenge: required\ntrial_home:"))
+        assert "inadequate_measurement" in str(run("check", "--prove", "04", plain=True, code=1))
+        context.write_text(before)
+    assert len(set(trials)) == 2
+
+
+@pytest.mark.parametrize("mode,exit_code", [("required", 1), ("optional", 1), ("advisory", 0)])
+def test_challenge_mode(project, mode, exit_code):
+    claim_fixture(project, "plain")
+    context = project[0] / ".planning/phases/04-local/04-CONTEXT.md"
+    context.write_text(context.read_text().replace("trial_home:", f"challenge: {mode}\ntrial_home:"))
+    result = project[1]("check", "--prove", "04", plain=True, code=exit_code)
+    if exit_code:
+        assert "challenge" in str(result).lower()
+
+
+@pytest.mark.parametrize("case", [
+    "missing", "directory", "symlink", "encoding", "duplicate key", "field", "stale",
+    "duplicate case", "foreign", "trial", "missing label", "extra label", "swap", "nan",
+    "advisory", "required", "empty", "bad coverage", "open", "dropped", "missing class",
+])
+def test_challenge_files(project, case):
+    repo, run = project
+    trial = register(run, plain=True)
+    folder = repo / "trials/04" / trial
+    if case != "open":
+        run("trial", "--phase", "04", "--close", trial, "--result", "ready",
+            "--disposition", "dropped" if case == "dropped" else "kept", plain=True)
+    method(repo, trial)
+    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
+    if case != "advisory":
+        context.write_text(context.read_text().replace("trial_home:", "challenge: required\ntrial_home:"))
+
+    def digest(obj):
+        return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
+
+    def save(name, obj):
+        raw = json.dumps(obj).encode()
+        (folder / name).write_bytes(raw)
+        return hashlib.sha256(raw).hexdigest()
+
+    deps = dict.fromkeys(("model", "generator", "adapter", "decisions", "gnd"), "a" * 64)
+    required = ["yes", "no"]
+    obligation = dict(id="decision", rule_sha256="b" * 64, dependencies=deps,
+                      scope={"desk": "one"}, required=required)
+    inputs, answers, cases = {}, {}, []
+    for variant, label in zip(required, ("allow", "deny")):
+        value = {"x": variant}
+        row = dict(variant=variant, obligation="decision", origin="authored", input_sha256=digest(value))
+        key = digest(dict(**row, seed=17, dependencies=deps))
+        inputs[key], answers[key] = value, label
+        cases.append(dict(**row, id=key))
+    gaps = []
+    if case == "empty":
+        inputs, answers, cases = {}, {}, []
+        gaps = [dict(obligation="decision", variant=v, count=0, denominator=2, reason="empty")
+                for v in required]
+    if case == "duplicate case":
+        cases.append(cases[0])
+    if case == "foreign":
+        cases[0]["id"] = "0" * 64
+    if case == "bad coverage":
+        required.append("lost")
+    if case == "missing class":
+        cases[0]["origin"] = "generated"
+    if case == "missing label":
+        answers.pop(key)
+    if case == "extra label":
+        answers["x"] = "deny"
+    if case == "nan":
+        inputs[key]["x"] = float("nan")
+    manifest = dict(version=1, seed=17, cases=cases, obligations=[obligation], uncovered=gaps)
+    report = dict(version=1, trial="other" if case == "trial" else trial,
+                  manifest_sha256=save("manifest.json", manifest),
+                  inputs_sha256=save("challenge-inputs.json", inputs),
+                  expectations_sha256=save("challenge-expectations.json", answers))
+    if case == "swap":
+        save("challenge-expectations.json", dict(zip(answers, reversed(list(answers.values())))))
+    if case == "field":
+        report["extra"] = True
+    if case == "stale":
+        report["manifest_sha256"] = "d" * 64
+    save("challenge.json", report)
+    path = folder / "challenge.json"
+    if case == "missing":
+        path.unlink()
+    if case == "directory":
+        path.unlink()
+        path.mkdir()
+    if case == "symlink":
+        path.symlink_to(path.rename(folder / "other"))
+    if case == "encoding":
+        path.write_bytes(b"\xff")
+    if case == "duplicate key":
+        path.write_bytes(b'{"version":1,' + path.read_bytes()[1:])
+    result = run("check", "--prove", "04", plain=True, code=int(case != "advisory"))
+    if case in ("advisory", "required", "empty"):
+        assert "inadequate_measurement" in str(result)
+        assert ("0 cases" if case == "empty" else "2 cases") in str(result)
+        assert "0 generated" in str(result)
+    else:
+        assert "inadequate_measurement" not in str(result)
+        assert result["error"]["code"] == "CHECK_FAILED" and "challenge" in str(result).lower()
+
+
+@pytest.mark.parametrize("client", ["codex", "claude"])
+def test_challenge_synced(project, client, monkeypatch):
+    from test_sync import mixed_example
+    skills = mixed_example(project[0], "phase", client)
+    monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
+    test_challenge_files(project, "required")
+
+
+@pytest.mark.parametrize("fault", ["missing", "quarantine", "wrong", "timeout", "limit"])
+def test_challenge_generation_failure(tmp_path, monkeypatch, fault):
+    generate = lending()["generate"]
+    env = generate.__globals__
+    if fault == "timeout":
+        monkeypatch.setitem(env, "SECONDS", 0)
+    if fault == "limit":
+        monkeypatch.setitem(env, "LIMIT", 1)
+
+    def synth(*args, **kwargs):
+        # Contradict the expected conforming result with an actual duplicate.
+        pop = tmp_path / "facts"
+        meta = tmp_path / "meta"
+        pop.write_text(json.dumps(dict(population=dict(label="conforming"),
+                                       facts=dict(held=[dict(copy=1, branch=x) for x in [1, 2]]))))
+        meta.write_text("{}")
+        rows = [] if fault == "missing" else [
+            {"class": "conforming", "population": str(pop), "sidecar": str(meta)}]
+        return subprocess.CompletedProcess([], 0, json.dumps(dict(exit_code=0, populations=rows,
+                                                                 quarantined=fault == "quarantine")))
+
+    monkeypatch.setattr(subprocess, "run", synth)
+    with pytest.raises((ValueError, TimeoutError), match={
+            "missing": "missing", "wrong": "uniqueness", "quarantine": "quarantined",
+            "timeout": "time budget", "limit": "case budget"}[fault]):
+        generate(LENDING / "model.json", tmp_path, seed=17)
+    summary = json.loads((tmp_path / "run.json").read_text())
+    assert summary["truncated"] and summary["count"] == (0 if fault == "limit" else 11)
+    assert not (tmp_path / "challenge.json").exists()
+
+
+@pytest.mark.parametrize("fault", ["target", "isolation", "verdict", "seed", "facts", "list", "all"])
+def test_challenge_sidecar(project, fault):
+    repo, run = project
+    trial = register(run, plain=True)
+    folder = repo / "trials/04" / trial
+    method(repo, trial)
+    run("trial", "--phase", "04", "--close", trial, "--result", "ready", "--disposition", "kept", plain=True)
+
+    def save(name, obj):
+        raw = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()
+        if name:
+            (folder / name).write_bytes(raw)
+        return hashlib.sha256(raw).hexdigest()
+
+    deps = dict.fromkeys(("model", "generator", "adapter", "decisions", "gnd"), "a" * 64)
+    ob = dict(id="test", rule_sha256="b" * 64, dependencies=deps, scope={"desk": 1}, required=["v"])
+    value = {"copy": 1}
+    row = dict(variant="v", obligation="test", origin="generated", constraint="unique",
+               input_sha256=save(None, value), **{"class": "violating"})
+    ident = save(None, dict(**row, seed=0, dependencies=deps))
+    pop = {"population": {"label": "violating"}, "facts": {"held": [{"x": 1}]}}
+    if fault in ("facts", "all"):
+        del pop["facts"]
+    row["population_sha256"] = save("violating.json", pop)
+    meta = {"population_sha256": row["population_sha256"], "class": "violating", "baseline_seed": 0,
+            "expectations": {"unique": {"expected_verdict": "fail"}}, "target": "unique",
+            "isolation_verified": True}
+    changes = {"target": ("target", "other"), "isolation": ("isolation_verified", False),
+               "verdict": ("expectations", {"unique": {"expected_verdict": "pass"}}),
+               "seed": ("baseline_seed", False), "list": ("expectations", ["unique"])}
+    for key, (field, replacement) in changes.items():
+        if fault in (key, "all"):
+            meta[field] = replacement
+    row["sidecar_sha256"] = save("violating.meta.json", meta)
+    manifest = dict(version=1, seed=0, cases=[dict(**row, id=ident)], obligations=[ob], uncovered=[])
+    save("challenge.json", dict(version=1, trial=trial, manifest_sha256=save("manifest.json", manifest),
+                                inputs_sha256=save("challenge-inputs.json", {ident: value}),
+                                expectations_sha256=save("challenge-expectations.json", {ident: "deny"})))
+    assert "invalid evidence" in str(run("check", "--prove", "04", plain=True))
+
+
+@pytest.mark.parametrize("kind,pairs,expected", [
+    ("conforming", [(1, 1), (2, 1)], True),
+    ("conforming", [(1, 1), (2, 2)], True),
+    ("violating", [(1, 1), (1, 2), (2, 3)], None),
+    ("violating", [(1, 1), (2, 2), (2, 3)], None),
+    ("violating", [(1, 1), (2, 2)], "reject"),
+])
+def test_challenge_grouping(kind, pairs, expected):
+    api = lending()
+    rows = [dict(copy=c, branch=b) for c, b in pairs]
+    pop = json.dumps(dict(population=dict(label=kind), facts=dict(held=rows))).encode()
+    verdict = "fail" if kind == "violating" else "pass"
+    meta = {"class": kind, "population_sha256": hashlib.sha256(pop).hexdigest(), "target": api["TARGET"],
+            "seed": 17, "baseline_seed": 17, "isolation_verified": True, "gnd_version": "0.7.1",
+            "generator_version": "gnd-synth/1", "expectations": {api["TARGET"]: {"expected_verdict": verdict}}}
+    if expected == "reject":
+        with pytest.raises(ValueError, match="uniqueness"):
+            api["population"](pop, meta, kind, 17)
+    else:
+        value = api["population"](pop, meta, kind, 17)
+        assert value["observations"][1] is expected and len(value["held"]) == len(rows)
+        if expected is None:
+            assert value["loan"]["copy"] == pairs[1][0]
+
+
+@pytest.mark.parametrize("supplied", [False, True])
+def test_challenge_mixed_methods(project, supplied):
+    repo, run = project
+    trial = register(run, plain=True)
+    run("trial", "--phase", "04", "--close", trial, "--result", "ready", "--disposition", "kept", plain=True)
+    method(repo, trial)
+    proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
+    row = proof.read_text().splitlines()[-1].replace("G1", "G2").replace("trials/04", ".planning")
+    proof.write_text(proof.read_text() + row + "\n")
+    if supplied:
+        (repo / "trials/04" / trial / "challenge.json").write_text("{}")
+    result = run("check", "--prove", "04", plain=True)
+    assert ("invalid evidence" in str(result)) == supplied
+    assert "challenge needs" not in str(result)
+
+
+@pytest.mark.skipif(not GND, reason="requires pinned GND with synth")
+def test_challenge_conflict(tmp_path):
+    path = tmp_path / "challenge.json"
+    path.write_text("keep")
+    with pytest.raises(FileExistsError):
+        lending()["generate"](LENDING / "model.json", tmp_path, seed=17)
+    assert list(tmp_path.iterdir()) == [path] and path.read_text() == "keep"
diff --git a/tests/test_plugin_parity.py b/tests/test_plugin_parity.py
index 00e6c6e3..b4d6c63d 100644
--- a/tests/test_plugin_parity.py
+++ b/tests/test_plugin_parity.py
@@ -681,3 +681,28 @@ def test_parity_claim_controls(repo, provider):
     done = run_probe(repo, "phase_tool", provider)
     assert done.returncode == 1 and "phase_tool.py: claim controls:" in done.stderr, done.stderr
     assert "expected exit 1" in done.stderr and "got 0" in done.stderr
+
+
+@pytest.mark.parametrize("provider", SIDES)
+def test_parity_challenge(repo, provider):
+    script = repo / "skills/phase/process-phase/scripts/phase_tool.py"
+    dispatch = "if mode == \"required\":  # enforce challenge"
+    original = script.read_text()
+    assert original.count(dispatch) == 1
+    script.write_text(original.replace(dispatch, "if False:"))
+    rebuild(repo)
+    done = run_probe(repo, "phase_tool", provider)
+    assert done.returncode == 1 and "challenge" in done.stderr, done.stderr
+    assert "expected exit 1" in done.stderr and "got 0" in done.stderr
+
+
+@pytest.mark.parametrize("provider", SIDES)
+def test_parity_challenge_valid_manifest(repo, provider):
+    script = repo / "skills/phase/process-phase/scripts/phase_tool.py"
+    anchor = '    manifest = _control_file(folder, "manifest.json", report["manifest_sha256"])'
+    text = script.read_text()
+    assert text.count(anchor) == 1
+    script.write_text(text.replace(anchor, "    raise ValueError"))
+    rebuild(repo)
+    done = run_probe(repo, "phase_tool", provider)
+    assert done.returncode == 1 and "challenge: expected invalid evidence" in done.stderr, done.stderr
- C3. Surrounding phase reader definitions.
def split_frontmatter(text: str):
    """Return (frontmatter lines, body) or (None, text) when there is no frontmatter."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 3)
    if end < 0:
        return None, text
    block = text[4:end]
    body = text[end + 4:]
    return block.splitlines(), body

def parse_frontmatter(text: str) -> dict:
    lines, _ = split_frontmatter(text)
    result = {}
    for line in lines or []:
        if not line.strip() or line.startswith((" ", "\t", "#")) or ":" not in line:
            continue
        key, _, value = line.partition(":")
        result[key.strip()] = value.strip().strip('"').strip("'")
    return result

def trial_home(pl, nn):
    folder = pl.phase_dir(nn)
    context = folder / (nn + "-CONTEXT.md") if folder else None
    value = parse_frontmatter(context.read_text(encoding="utf-8")).get("trial_home") if context and context.is_file() else None
    if not value:
        return None
    relative = Path(value)
    home = pl.root / relative
    if relative.is_absolute() or ".." in relative.parts or home.resolve() == pl.root or home.resolve() != home:
        raise ToolError("TRIAL_HOME", "trial_home must name a folder inside the project without symbolic links")
    return home

def trial_directory(home, ident):
    folder = home / ident
    return folder.is_dir() and not folder.is_symlink()

def trial_facts(pl, nn, methods=None):
    facts = {"prove_document": [{"phase": nn}]}
    def add(relation, **roles):
        facts.setdefault(relation, []).append(roles)
    home = trial_home(pl, nn)
    if home is None:
        return facts
    add("trial_home", phase=nn)
    if (home / "trials.jsonl").is_file():
        add("trial_log", phase=nn)
    rows = read_trials(home)
    own = [row for row in rows.values() if row.get("phase") == nn]
    folders = trial_folders(home)
    others = {key for key, row in rows.items() if row.get("phase") != nn}
    for folder in sorted(folders - others):
        add("folder_id", trial=folder)
    for branch in sorted(trial_branches(pl, nn)):
        add("local_branch", branch=branch)
    register = pl.dir / "DECISIONS.md"
    for decision in sorted(set(DEC_ROW.findall(register.read_text(encoding="utf-8") if register.is_file() else ""))):
        add("known_decision", decision=decision)
    native = experiment_list(pl, home) if any(r["experiment"] for r in own) else {}
    for row in own:
        ident = row["id"]
        folder = home / ident
        add("trial", trial=ident)
        if isinstance(row.get("rerun"), str) and row["rerun"].strip():
            add("trial_rerun", trial=ident)
        if trial_directory(home, ident):
            add("trial_folder", trial=ident)
        meta = trial_metadata(home, row, native)
        branch = trial_branch(row, meta, nn)
        if branch:
            add("registered_branch", trial=ident, branch=branch)
        if meta.get("cost") == "paid":
            add("paid_trial", trial=ident)
        if meta.get("spend_decision"):
            add("trial_decision", trial=ident, decision=meta["spend_decision"])
        close = row.get("close")
        if not close:
            continue
        add("closed_trial", trial=ident)
        if row["experiment"]:
            disposition = meta.get("disposition")
            if meta.get("close_exit") == 0 and trial_directory(home, ident):
                add("closable_trial", trial=ident)
                if any(outcome == "answered" for _, outcome in experiment_outcomes(pl, folder)):
                    add("answered_trial", trial=ident)
            digest = conclusions_digest(folder) if trial_directory(home, ident) else None
        else:
            disposition = close.get("disposition")
            result = close.get("result", "")
            digest = hashlib.sha256(result.encode()).hexdigest()
            if result.strip() and disposition in ("kept", "dropped"):
                add("closable_trial", trial=ident)
                if disposition == "kept":
                    add("answered_trial", trial=ident)
        if digest is not None and digest == close.get("sha256"):
            add("unchanged_conclusions", trial=ident)
        if disposition == "kept":
            add("kept_trial", trial=ident)
    if methods is None:
        path = (pl.phase_dir(nn) or pl.dir / "phases" / nn) / (nn + "-EVIDENCE/prove.md")
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        _, tables = method_table(text)
        methods = [cells for _, cells in tables[0][1:]] if tables and tables[0][0][1] == PROVE_HEADER + ["Trial id"] else []
    for index, cells in enumerate(methods, 1):
        if len(cells) != len(PROVE_HEADER) + 1:
            continue
        goal = cells[0]
        evidence, trial = (literal_cell(cell) for cell in cells[-2:])
        method = f"{goal} (method row {index})"
        add("method_trial", method=method, trial=trial)
        path = pl.root / evidence
        if not Path(evidence).is_absolute() and path.resolve().is_relative_to(home) and path.is_dir():
            add("method_inside_home", method=method)
    return facts


@contextmanager
def registration_lock(lock, error):
    """Keep the lock stable across replacements of a registration file."""
    lock.parent.mkdir(parents=True, exist_ok=True)
    if lock.is_symlink():
        raise ToolError(error, f"registration lock must be a regular file: {lock}", exit_code=2)
    with lock.open("a+b") as handle:
        if os.name == "nt":
            import msvcrt
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(handle, fcntl.LOCK_EX)
        yield

def _control_file(folder, name, expected):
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
    if not (name == "challenge.json" and expected is None) and hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError
    obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    json.dumps(obj, allow_nan=False, ensure_ascii=False).encode()
    if not isinstance(obj, dict):
        raise ValueError
    return obj

def check_prove(pl: Planning, nn: str, notes=None) -> list:
    pdir = pl.phase_dir(nn)
    path = (pdir or pl.dir / "phases" / nn) / (nn + "-EVIDENCE/prove.md")
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    context = pdir / (nn + "-CONTEXT.md") if pdir else None
    context_text = context.read_text(encoding="utf-8") if context and context.is_file() else ""
    mode = parse_frontmatter(context_text).get("claim_controls")
    version = parse_frontmatter(text).get("prove_format")
    if mode == "required":
        text = _claim_markdown(text)
        context_text = _claim_markdown(context_text)
    heading, tables = method_table(text)
    expected = PROVE_HEADER + (["Trial id"] if version == "2" else [])
    issues, goals = [], set()
    if version not in (None, "2") or (version is None and trial_home(pl, nn) is not None):
        issues.append(issue(rel(pl.root, path), 0, "prove", "a phase with a trial home requires prove_format: 2"))
    if not heading or not tables or not tables[0] or tables[0][0][1] != expected:
        issues.append(issue(rel(pl.root, path), 0, "prove", "Method record requires the template's %d-column table" % len(expected)))
    else:
        offset = text[:heading.end()].count("\n")
        for lineno, cells in tables[0][1:]:
            goals.add(cells[0])
            if len(cells) != len(expected) or any(not c or "to fill" in c.lower() for c in cells):
                issues.append(issue(rel(pl.root, path), offset + lineno, "prove",
                                    "method record row has empty, To fill or missing cells"))
    goal_heading = re.search(r"^#{1,6} (?:[0-9]+\. )?Goals and targets[^\n]*$", context_text, re.M)
    goal_section = re.split(r"^#{1,6} ", context_text[goal_heading.end():], maxsplit=1, flags=re.M)[0] if goal_heading else ""
    selected = {}
    for table in markdown_tables(goal_section):
        if not table or "Verdict" not in table[0][1]:
            continue
        verdict = table[0][1].index("Verdict")
        for _, cells in table[1:]:
            if len(cells) > verdict and cells[verdict].startswith(("Go", "Pivot")) and cells[0] not in goals:
                issues.append(issue(rel(pl.root, path), 0, "prove", "missing method record for " + cells[0]))
            if mode == "required":
                value = cells[verdict] if len(cells) > verdict else ""
                if not cells[0] or cells[0] in selected or not re.fullmatch(r"Go|Pivot:\s*\S.*|Kill(?:\b.*)?", value):
                    issues.append(issue(rel(pl.root, path), 0, "prove", "expected a unique goal and measured verdict"))
                selected[cells[0]] = value
    if mode is not None and (mode != "required" or version != "2"):
        issues.append(issue(rel(pl.root, path), 0, "prove", "claim_controls needs required and prove_format: 2"))
        return issues
    if version != "2" and "challenge" in parse_frontmatter(context_text):
        issues.extend(check_challenge(pl, nn, [], facts={}, notes=notes))
    if version == "2":
        methods = [cells for _, cells in tables[0][1:]] if tables and tables[0][0][1] == expected else []
        facts = trial_facts(pl, nn, methods)
        issues.extend(check_challenge(pl, nn, methods, facts=facts, notes=notes))
        if mode == "required":
            if not facts.get("trial_log"):
                return issues + [issue(rel(pl.root, path), 0, "prove", "Claim controls require a trial home and log")]
            if not selected or len(tables) != 1 or len(re.findall(r"^### Method record\b", text, re.M)) != 1:
                issues.append(issue(rel(pl.root, path), 0, "prove", "expected goal verdicts and one method table"))
            retained = {goal for goal, value in selected.items() if value.startswith(("Go", "Pivot"))}
            issues.extend(check_claim_controls(pl, nn, methods, facts=facts, retained=retained, text=text, path=path))
        # Plain, unpaid registrations keep the original structural prove gate on a machine
        # without GND. An enabled requirement or native experiment still needs its judge.
        if (trial_gnd(pl) or SETTINGS.get("paid_entry_points") or facts.get("paid_trial")
                or not facts.get("trial_home") or not facts.get("trial_log")):
            issues.extend(judge_phase_facts(pl, facts))
        elif notes is not None:
            notes.append("GND is unavailable. The method table was checked. The trial rules were not judged.")
    return issues

## The change under review

The work from `5e30a9db96d97a64af32011c02aa044d6a13ad44` to the working tree at `9f4f4d2d79bb`. Its diff is `.planning/milestones/prove-experiments/notes/reviews/phase-2-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prove-experiments/notes/reviews/phase-2-r2/diff.patch` | `e0fe64c3c17d1227ef85cebf0d946af94cb03115eac6f022179f1ff2cd16018a` |
| `.devtools/components/COMPONENTS.md` | `9e684ef43b620fe99c7daf56b0f7cfe9e73cd5faf66e388dc1e55b7ef5e65a3e` |
| `.devtools/components/decisions/86ed714076d54b5aa22e7ddcd8f0a9e9.json` | `5b2e0892665d904de8747022024f062b162bbbcfab11d22aae074cad5df6cb83` |
| `.devtools/components/modules/_root.md` | `6e677ca360b9707f651a3439a09a37609e38ecfcfe8f3fe69893f6ccb99b1a3b` |
| `.devtools/components/modules/skills.md` | `c74f0ad281b27bbb808e7117207c64f2e999029964f7abf043fda7c95ed6d458` |
| `.devtools/components/receipts/3bfb6134f31748c6bfddfcfb6d4a06d0.json` | `22c0752c897fcd547d5f7ff25dd920a5323602724f0ff992056e40ebbaac09b9` |
| `.devtools/reach-evidence.json` | `ba21e7a35eae8cb46f625927ef7f946cfb9e6df9f81af3f6c6bb903d42f8963e` |
| `.planning/milestones/prove-experiments/notes/phase-2-REACH-START.json` | `a1cfd02d21791c97d24e11b5a096f044faccec3f94e3581ff17f0ef5debc5e62` |
| `.planning/milestones/prove-experiments/notes/phase-2-corpus/README.md` | `bd8b5cc6d43328358f3a7985e383f675ad54a0d68ea518f2d4c089d297513cd6` |
| `.planning/milestones/prove-experiments/notes/phase-2-corpus/answers.json` | `33d9acd3a56fa78096feb1df2e249bc3951d7986d3c5839ca919ba90a76fff15` |
| `.planning/milestones/prove-experiments/notes/phase-2-corpus/inputs.json` | `0c699d77f4c2fc29862e44f2fdb35825037b5257880fe3412e999a158de96e80` |
| `.planning/milestones/prove-experiments/notes/phase-2-readiness.json` | `ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c` |
| `.planning/milestones/prove-experiments/notes/phase-2-ruling.md` | `f28d71cfe9fc57dcf3168b544b020f1b9cd3bcf2a6844183317e03cd1649a83f` |
| `.planning/milestones/prove-experiments/notes/phase-2-spec.md` | `44b130b606548ed8e455d19ac999e56078f556ebd9e6400a6c0b2737fbdc5e1c` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-2-r1/BRIEF.md` | `0aeaf2b0cd091a586f3c5517f3e33d132926f84aede5d401406b8e7f68e57fde` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-2-r1/FINDINGS.md` | `95a2ca76a6193d44b23eae0dcdab2241a5cefaa07ca7662adc1adbee92ebe95d` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-2-r1/brief.json` | `eb3d67509b744150654c1d2a1e481ea4b361f4ad316b573bf391fd00f77ab5c7` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-2-r1/diff.patch` | `7b248e67828e715c32cf2246b0890b1f870d481edbf0f5dc29a8cfd65d40e4f4` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-2-r1/review.md` | `e278d4d1998b51451afbeb5814df8051f09b4b9acaee7f5de93605d46afbbd24` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-2-r1/run.json` | `d72db44cddff9a612f674c6af496e43ead80d2c8efc01d97f4c64a894c15157a` |
| `devtools/PLUGIN_VERSION` | `4ce70733152daba047916c32d0f6671601a34c45272c34a50c886235652d9c25` |
| `devtools/ci_local.sh` | `bfb82330085c7d3d6ec1e145163e959d64eb7006219a5f9acdd00f3eba79da6d` |
| `devtools/plugin_parity.py` | `8d2ab7739a00c945b7da6f9d43fe995ac72e7aec1f209a958c9279e63625f52b` |
| `devtools/release_plugins.py` | `25adc4ffeb0c0362e47aa6378ae6e5958d09c698d9563292d45c5e50d428d3df` |
| `docs/phase.html` | `3da14d28ead66542c0b256f30ebbd6fffe56bff79ff34bc07b484bafbaaf4961` |
| `examples/prove-lending/answers.json` | `33d9acd3a56fa78096feb1df2e249bc3951d7986d3c5839ca919ba90a76fff15` |
| `examples/prove-lending/generate.py` | `aab824c126d9dfeb3b12b2e9d2c07a5fe7b714391b85564f38b328e9d125ac34` |
| `examples/prove-lending/inputs.json` | `0c699d77f4c2fc29862e44f2fdb35825037b5257880fe3412e999a158de96e80` |
| `examples/prove-lending/model.json` | `be8a2323198e3d28a2fa570101666ec3324fac9bbc15274cc6b3d9825f583b54` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `3654f9b1ce7f31e2e978b82288a60feaf9386ac987ebd0510233fd3000295263` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `a9c5ce655ec64dff04dafdc99b27ed7b363836ef988d366fc0b38a3b16d6c8d4` |
| `plugins/dvtm/skills/process-phase/references/discuss.md` | `1ae7c2fc0b5bacadfbbfe40cf051abc8b3ec17c3e3d73f6ffe5ce0260d5dcb2e` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `85d333640cf816932a84254a9c4974db7c3ef128f559768e34d2a61f49f2e756` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `4e93e77be2f2955dd31d1ea86ef4f10948e7148584132bf84a1f5ee5ae6d2615` |
| `plugins/dvtm/skills/process-phase/templates/PROVE.md` | `4e678d49cdbd8db5da9dbc8c36b6e5184ed790443ef53f850eb5fea0535d6b5a` |
| `plugins/dvtm/skills/process-roadmap-phase/references/discuss.md` | `1ae7c2fc0b5bacadfbbfe40cf051abc8b3ec17c3e3d73f6ffe5ce0260d5dcb2e` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `85d333640cf816932a84254a9c4974db7c3ef128f559768e34d2a61f49f2e756` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `4e93e77be2f2955dd31d1ea86ef4f10948e7148584132bf84a1f5ee5ae6d2615` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PROVE.md` | `4e678d49cdbd8db5da9dbc8c36b6e5184ed790443ef53f850eb5fea0535d6b5a` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `a783af048e73463741cc5c3ee8fae201fdd4a19f5a975663faf45c09ca0f5110` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `a9c5ce655ec64dff04dafdc99b27ed7b363836ef988d366fc0b38a3b16d6c8d4` |
| `plugins/dvtp/skills/process-phase/references/discuss.md` | `1ae7c2fc0b5bacadfbbfe40cf051abc8b3ec17c3e3d73f6ffe5ce0260d5dcb2e` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `85d333640cf816932a84254a9c4974db7c3ef128f559768e34d2a61f49f2e756` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `4e93e77be2f2955dd31d1ea86ef4f10948e7148584132bf84a1f5ee5ae6d2615` |
| `plugins/dvtp/skills/process-phase/templates/PROVE.md` | `4e678d49cdbd8db5da9dbc8c36b6e5184ed790443ef53f850eb5fea0535d6b5a` |
| `plugins/dvtp/skills/process-roadmap-phase/references/discuss.md` | `1ae7c2fc0b5bacadfbbfe40cf051abc8b3ec17c3e3d73f6ffe5ce0260d5dcb2e` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `85d333640cf816932a84254a9c4974db7c3ef128f559768e34d2a61f49f2e756` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `4e93e77be2f2955dd31d1ea86ef4f10948e7148584132bf84a1f5ee5ae6d2615` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PROVE.md` | `4e678d49cdbd8db5da9dbc8c36b6e5184ed790443ef53f850eb5fea0535d6b5a` |
| `skills/phase/process-phase/references/discuss.md` | `ed8d747beef509d63a27f91389c6820988cd13a64d5e4320d37949d9cdaf07d5` |
| `skills/phase/process-phase/references/trials.md` | `62ae501698f8b58f7cf7adc5540075996d424073b4c53e3c804209fb146271a6` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `4e93e77be2f2955dd31d1ea86ef4f10948e7148584132bf84a1f5ee5ae6d2615` |
| `skills/phase/process-phase/templates/PROVE.md` | `4e678d49cdbd8db5da9dbc8c36b6e5184ed790443ef53f850eb5fea0535d6b5a` |
| `tests/fixtures/plugin-parity/cells.json` | `9fcc1ec25e385e0b3224b5bd976eb97212b665dfe4c2bc786466d9f2424537bc` |
| `tests/test_phase_trials.py` | `151a4b12ac444b26327d91b07d99378c6b6bb3ae9872f06cdd0756f337bba13f` |
| `tests/test_plugin_parity.py` | `45320c63bad34a6357f2324deafda237eb29ea903728624970f961b8efe24c8c` |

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
