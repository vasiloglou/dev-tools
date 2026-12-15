# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Round 2 of 2. Check the seven repairs first: missing base and no-op, stale test bindings, partial source evidence, budget-limited reduction retention, a crashing deletion candidate, comparison mutations and rendering for unfamiliar identifiers and partial data. Try to refute C3 and T1–T7 in the dev-tools phase 3 diff. Review the shared source and tests first. Check rendered subjects, transitions, smallest discrepancy replays, stable IDs, coverage, budgets, compatibility and malformed inputs. This phase deliberately withholds product support until phase 4 fault validation. Give numbered findings F1, F2 etc with concrete inputs, or state no findings. Name what you verified and could not verify. Use only supplied dev-tools text.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Approved obligations follow.
# Phase 3 — Variation, transitions and small failure replays

Delegated approval (auto=true), 2026-12-14. Implementation requires a fresh measured prompt.

## 2. Provenance

Plan §§0–10 and records 001-plan.md, 002-phase-1-override.md and 003-phase-2.md at f3dfea7a. Plan-r1 findings 2, 4, 5 and 6 require independent cases, visible limits, a reference and a faulty subject before reduction, and explicit enforcement. Phase-2-r2 approved the repaired C2 diff at 9f4f4d2d. No prior opinion covers these new cases. Native replay remains unavailable under the sequencing decision. Preserve all earlier evidence in the evidence lane.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §9 C3 | “Renaming preserves the decision, late activation changes it. A dropped required variation is visible” | T1–T4 |
| §4 C3 and r1 | Render identifiers, representation, ownership and order. Compare every outcome. Retain each failure and its smallest replay with original IDs, transformations and recomputed expectation | D1–D3, T1–T5 |
| §§1–3, held-by-checks Q8 | One bounded model per case. Preserve trial registration, cost decisions, frozen real baseline and timebox. Use existing GND only | T2, T6 |
| §5, §8 and CONTRIBUTING.md | Both clients, both plugins and reference docs. Tests first. Review the shared diff independently | T6–T7, §11 |
| §§6–7 and §10 | Seeds 17 and 29, distinct trials, 100 cases and 60 seconds combined. No extra spend. Advisory by default. Preserve dependency and scope information | D3–D4, T3–T6 |
| 002 and 003 | Keep missing native replay visible at close. Avoid single-copy assumptions, label leakage and missing probe paths. Preserve the branch-specific discrepancy during reduction | T1–T7 |

## 4. Standing rules

- Independent expectations. Separate answers and the C2 table precede execution. Neither subject imports them. T1, T2 and T5.
- Visible limits. Keep unknown, unsupported, missing, skipped, exhausted and failed observations distinct. T3 and T4.
- Reproducibility. Use exact digest links from observations back to both frozen manifests. T3 and T5.
- Compatibility. No change to ordinary trials, paid decisions, claim controls, locks or inherited approvals. T6.
- A script change comes with a test. T1–T5 cover the adapter, subjects, reader and reducer. T6–T7 cover sync and installed probes.
- The plugins are rebuilt, and released under a new version. Run release_plugins.py bump locally, rebuild both exports and check them. No publication.
- A wording change says what prompted it. A preserved decision can hide an adapter that discarded the variation. Show the check in trials.md.
- Shared skills stay general. Keep lending logic in examples/prove-lending and fictional tests.
- Both agents read the same file. Exercise Codex and Claude Code sync from shared sources and both installed phase layouts.
- Captures on the site are real output. No new capture selected.
- The page that describes it is updated too. Explain incomplete variation coverage and small replays in docs/phase.html.

## 5. Goal

Both seeds must reproduce the reviewed decisions on the reference with zero mismatches. The branch-blind subject must allow the wrong-desk case. Preserve that same deny-to-allow discrepancy through reduction. Advisory check --prove exits 0 on otherwise valid trials while reporting incomplete coverage. Required mode exits 1 for malformed, incomplete or unvalidated measurements. Phase 3 cannot establish full sensitivity.

## 6. Design

| Capability | Search terms and inspected source | Decision |
|---|---|---|
| Frozen evidence | challenge manifest, trial facts, git grep _challenge_manifest and trial_facts | Reuse phase.state file checks, method keys and kept closes |
| Render and evaluate | transition population, application operations, git grep api.transition and decide | Adapt generate.py and the explicit-operation pattern in examples/gnd-application/select_number.py. The prime example has no checkout history |
| Small failure replay | reduction replay, minimize failure, git grep def reduce and def shrink | New example-specific bounded search. No existing reducer preserves this discrepancy |
| Installation | installed parity, probe workflow, git grep def _challenge | Adapt plugins.parity probe and its independent expected cases |

Record search receipts and decisions before adding modules. Start from the unchanged phase 2 generator. Do not edit frozen trial files. Use fresh registered trial folders for both seeds, one measured run per trial. Feed only a rendered application payload to each subject. Exclude labels, expected relations, metadata and precomputed decisions, including the C2 observations array. The adapter may expand authored abstract facts into histories. Preserve missing fields as missing. Never resolve a conflicting copy assignment by arbitrary selection. Preserve the full source and distinguish authored variations from synthesized facts.

In examples/prove-lending/experiment.py (about 260 lines) use render(value: dict, *, variant: str) -> dict, reduce_failure(payload: dict, *, subject: str, expected: str, observed: str) -> dict and measure(trial: Path) -> dict. In subjects.py (about 75 lines) use checkout(payload: dict, *, ignore_branch: bool = False) -> str. These are explicit local Python calls. No loading callables or commands from evidence. Use the pinned GND synthesis already consumed by C2. Temporal policy and representation belong to the application adapter. Use only existing GND APIs for any modeled transition. Do not require GND to validate saved reports.

Start from the eligible case. Make the application reconstruct availability at the checkout tick, active membership keyed by desk and local number, and the copy assignment. Compare ticks, preserving time order even if events arrive in reverse order. Values at the tick take effect first. A known blocker denies. Three confirmed conditions allow. Other cases remain unknown. The deliberate fault drops only the membership desk comparison. Prove a renamed local number reaches the subject and that an actual event time changed in the late case. Test the two-desk collision with unrelated events. Count every C2 decision case and at least the six non-base authored variations per seed. Use the separate seven-row corpus as an independent rendering control. Preserve zero-subject and unsupported gaps.

Normative order lives in skills/phase/process-phase/references/trials.md. Follow existing trial and C2 checks, freeze variations and independent answers before invoking either subject, then write observations and reductions separately. In phase_tool.py (about 180 lines) extend check_challenge via _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dict) -> str. Retain existing C2 outputs when execution evidence is absent. Detect partial files and report them. Do not execute any subject from the checker. The following shapes use placeholders for lowercase SHA-256 values. Keep the field spellings and case-sensitive enums.

    variations.json
    {"version":1,"manifest_sha256":"<hex>","adapter_sha256":"<hex>","inputs_sha256":"<hex>","expectations_sha256":"<hex>","required":["rename","decimal","at-checkout","late","permuted","other-desk"],"cases":[{"id":"<hex>","source":"<C2 id>","variant":"rename","input_sha256":"<hex>","relation":"preserve"}]}

    execution.json
    {"version":1,"trial":"EXP-001-trial","manifest_sha256":"<hex>","variations_sha256":"<hex>","subjects_sha256":"<hex>","observations_sha256":"<hex>","reductions_sha256":"<hex>","truncated":false,"seconds":1.0}

    observations.json (one row shown)
    {"rows":[{"id":"<hex>","subject":"reference","manifest_sha256":"<hex>","observed":"allow"}]}

    reductions.json (one row shown)
    {"rows":[{"id":"<hex>","source":"<C2 id>","original_input_sha256":"<hex>","subject":"ignore-branch","transformations":["remove-note","remove-event-0"],"reduced":{"desk":1,"local":7,"checkout":10,"events":[["grant",2,7,9]]},"expected":"deny","observed":"allow"}]}

Bind variation-inputs.json and variation-expectations.json as exact ID-keyed objects and subjects.py as the frozen subject source. Hash raw files. Derive IDs from the canonical row without id, C2 manifest digest and adapter digest using C2 canonical JSON. Include one identity row per source with relation identity and variant base. Additional relations are preserve or reverse. Preserve equals the base decision. Reverse swaps allow and deny only. Compare against the original source, even if another variant fails. Observed values are allow, deny or unknown. A missing row means unexecuted. Never treat it as an unknown answer. Keep observations for both reference and ignore-branch. Validate exact sets, digests, unique keys, types and membership. Refuse duplicate or extra rows, stale links, symlinks and nonfinite numbers. Keep missing variants and missing executions visible with counts per obligation and variant. Report inadequate_measurement before product comparison while coverage or fault validation remains incomplete. Surface observed mismatches separately. A complete C3 run still awaits C4. Advisory notes preserve prior exits. Required mode cannot turn earlier issues green.

For each discrepancy enumerate permitted deletions of annotations and irrelevant events from a bounded payload. Keep the issuing desk, local identity, checkout and source linkage. Choose the smallest valid replay by canonical byte length with canonical byte order breaking ties. Recompute the independent expectation from the candidate facts before replay. Require the same subject and exact ordered pair of differing outcomes. A crash, missing fact or different discrepancy never counts. Keep an unchanged original if no permitted deletion preserves the failure. Store deletions in replay order and verify they regenerate the saved bytes. Stop the search on budget exhaustion and report incomplete reduction. Charge candidate work to the shared cap, with at most 50 cases and 30 seconds per seed including generation. Count a case once across subjects. A determinism replay is a verification check only.

## 7. Decisions

| ID | Question and costs | Delegated ruling under auto=true, 2026-12-14 |
|---|---|---|
| D1 | A normalized identifier alone can hide a discarded transformation | Bind rendered bytes, preserve the original and assert the transformation reached the subject |
| D2 | Any mismatch is cheaper to retain but can replace the original defect | Require the identical subject, recomputed answer and observed discrepancy. Minimize only within the declared finite deletion space |
| D3 | Treating incomplete evidence as a defect misclassifies the measurement | Retain observations, report inadequate_measurement first and defer sensitivity to C4 |
| D4 | Default enforcement changes legacy exits. Unbounded retries can bias coverage | Explicit required mode only. Preserve both fixed seeds, budgets, scopes and dependency digests. Defer imports to C6 |

## 8. Verification selection

Write failing cases before production edits. All local CI runs on the designated remote host with Python 3.11 and pinned GND.

| ID | Test and expected observation | Gate |
|---|---|---|
| T1 | All seven controls agree. Rename and decimal representation change bytes while preserving decisions. A no-op transformation and a changed answer are detected | FOCUS |
| T2 | At-tick activation allows, late activation denies, input permutations preserve outcomes, multiple copies and branch collisions select the right identity. Missing facts stay unknown. Reference has zero mismatches. Ignore-branch allows the wrong desk | FOCUS |
| T3 | Both seeds, exact ID sets, deterministic results, subject isolation and unchanged source digests. Missing, duplicate, foreign, stale, malformed, symlinked and partial evidence fail required mode with exit 1 | FOCUS |
| T4 | Drop a required variation or execution, exhaust either cap and retain a mismatch simultaneously. Show denominator, uncovered reason and inadequate_measurement. Advisory exits 0 and required exits 1. Earlier failures remain failures | FOCUS |
| T5 | Remove annotation and unrelated grant, retain the wrong-desk witness. Independent exhaustive small-case comparison, unchanged minimal input, corrupted lineage, alternate mismatch, crash and changed expectation. Bad reductions refused | FOCUS |
| T6 | C1 and C2 fixtures, ordinary trials, paid restrictions, mixed methods and both synchronized clients keep exits | FOCUS |
| T7 | Both installed layouts observe execution counts and refusal. Mutation removes the comparison or hides a missing variation and both probes detect it. Verify inventory, catalog, pins, build, staged bytes, reach and index | PARITY, MUTATION, BUILD, INDEX |

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge -q
    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    bash devtools/ci_local.sh parity

Refresh shared discuss.md, trials.md, templates/PROVE.md and docs/phase.html. Inspect devtools/plugin_inventory.json and both generated layouts. Update devtools/plugin_parity.py, tests/fixtures/plugin-parity/cells.json and runner pins in devtools/ci_local.sh and devtools/release_plugins.py. Check strict changed index against f3dfea7a and merge-base exports against 378d6ef2. Run the full matrix once at milestone close.

## 9. Outside phase 3

No GND changes, external projects, live services, arbitrary model execution, new costs, universal mutation framework, lock promotion, imports, releases or merges. No seven-fault score or product support claim. A fictional experiment cannot establish fidelity to a real baseline.

## 10. Size

Estimate 515 source lines, 330 tests and 100 documentation and parity lines. Count regenerated deliveries separately.

## 11. Approval instrument

Corpus first. Read phase-3-corpus/README.md and inputs.json independently of answers.json. The reviewed table is separate from subject execution. Use the approved Gemini 4 Neon High through agy for the phase diff, dev-tools only, existing subscription, no additional spend. No separate spec review or controller authorized.

dvt-verification {"driver":"codex","slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
- C2. These shared changes implement them. Generated copies repeat the same logic.
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index 936995b9..466196a2 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -91,7 +91,7 @@ WORKFLOW = ".github/workflows/gates.yml"
 WORKFLOW_SHA256 = "9bf8acbae1f2d5d69d54e0e1227989efb127bc3b80922542e71a2ed169a18dc0"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "9fcc1ec25e385e0b3224b5bd976eb97212b665dfe4c2bc786466d9f2424537bc"
+CASE_SHA256 = "7fe6e74d851e7003f095cd9ebbe1ea8880efd6da7529804619a77461181db084"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap", "exposure"},
@@ -1121,12 +1121,45 @@ class Probes:
              inputs_sha256=save("challenge-inputs.json", {key: value}),
              expectations_sha256=save("challenge-expectations.json", {key: "allow"})))
         challenge()
+        self._execution_probe(save, canonical_hash, frozen, key, value, challenge, trial)
         context.write_text(original)
-        require(len(advisory) == 2 and advisory == enforced
+        require(len(advisory) == 5 and advisory == enforced and "2/2 executed" in advisory[2]
+                and "1 mismatches, 1 reductions" in advisory[2]
+                and all("invalid evidence" in item for item in advisory[3:])
+                and "checkout/rename 0/1 missing" in advisory[2]
                 and "invalid evidence" in advisory[0] and "inadequate_measurement" in advisory[1],
                 "challenge: expected invalid evidence followed by a frozen corpus in both modes")
         return advisory, enforced
 
+    def _execution_probe(self, save, canonical_hash, frozen, key, value, challenge, trial):
+        """A measured base case cannot cover a missing required variation."""
+        digest = save("manifest.json", frozen)
+        adapter = save("experiment.py", {})
+        row = dict(source=key, variant="base", relation="identity", input_sha256=canonical_hash(value))
+        ident = canonical_hash(dict(**row, adapter_sha256=adapter, manifest_sha256=digest))
+        variants = dict(version=1, manifest_sha256=digest, adapter_sha256=adapter, required=["rename"],
+                        cases=[dict(**row, id=ident)], inputs_sha256=save("variation-inputs.json", {ident: value}),
+                        expectations_sha256=save("variation-expectations.json", {ident: "allow"}))
+        rows = [dict(id=ident, subject=s, observed=outcome, manifest_sha256=digest)
+                for s, outcome in (("reference", "allow"), ("ignore-branch", "deny"))]
+        replay = dict(id=ident, source=key, original_input_sha256=row["input_sha256"], subject="ignore-branch",
+                      transformations=[], reduced=value, expected="allow", observed="deny")
+        report = dict(version=1, trial=trial, manifest_sha256=digest, subjects_sha256=save("subjects.py", {}),
+                      observations_sha256=save("observations.json", dict(rows=rows)), truncated=False, seconds=1)
+        for answer, reduced in (("allow", value), ("deny", value), ("allow", {"active": False})):
+            variants["expectations_sha256"] = save("variation-expectations.json", {ident: answer})
+            replay["reduced"] = reduced
+            report["variations_sha256"] = save("variations.json", variants)
+            if answer == "deny":
+                # Isolate the incorrect expectation. Both observations agree with it.
+                report["observations_sha256"] = save("observations.json",
+                                                     dict(rows=[dict(r, observed="deny") for r in rows]))
+            else:
+                report["observations_sha256"] = save("observations.json", dict(rows=rows))
+            report["reductions_sha256"] = save("reductions.json", dict(rows=[replay] if answer == "allow" else []))
+            save("execution.json", report)
+            challenge()
+
     def _exposure(self, path, project):
         """Exercise preview and comparison in both clients on separate sibling histories."""
         folder = project / ".planning/phases/03-sample"
diff --git a/examples/prove-lending/experiment.py b/examples/prove-lending/experiment.py
new file mode 100644
index 00000000..a2605636
--- /dev/null
+++ b/examples/prove-lending/experiment.py
@@ -0,0 +1,235 @@
+"""Measure one fresh fictional trial after generate.py and before its kept close."""
+import argparse
+from copy import deepcopy
+from itertools import combinations
+import json
+from pathlib import Path
+import re
+import runpy
+import time
+
+HERE = Path(__file__).resolve().parent
+generator = runpy.run_path(str(HERE / "generate.py"))
+canonical, sha, save, decide = (generator[k] for k in ("canonical", "sha", "save", "decide"))
+checkout = runpy.run_path(str(HERE / "subjects.py"))["checkout"]
+SUBJECTS = ("reference", "ignore-branch")
+VARIANTS = ("rename", "decimal", "at-checkout", "late", "permuted", "other-desk")
+LIMIT, SECONDS = 50, 30
+
+
+def render(value: dict, *, variant: str) -> dict:
+    desk, tick = value["desk"], value["checkout"]
+    branch, member = value["member"]
+    if "held" in value:
+        if variant != "base":
+            raise ValueError("transform the eligible anchor only")
+        return dict(desk=desk, checkout=tick, local=member, held=value["held"], loan=value["loan"],
+                    copy=value["loan"]["copy"], events=[["grant", branch, member, value["activation"]]])
+    available, matched, active = value["observations"]
+    if variant not in ("base", *VARIANTS) or variant != "base" and not all(value["observations"]):
+        raise ValueError("unexpected variation")
+    # Apply the same one-to-one public numbering to applicants and grants.
+    local = member + 6
+    other = local + 1
+    if variant == "rename":
+        local += 34
+    if variant == "decimal":
+        local = str(local)
+    if matched is False and branch == desk:
+        branch = desk + 1
+    when = {"at-checkout": tick, "late": tick + 1}.get(variant, tick - 1 if active else tick + 1)
+    events = [["grant", desk + 1 if variant == "other-desk" else branch, local, when]]
+    if variant == "permuted":
+        events.insert(0, ["grant", desk, other, tick + 2])
+    if variant == "other-desk":
+        events.insert(0, ["grant", desk, other, tick - 2])
+    data = dict(desk=desk, local=local, checkout=tick, events=events if active is not None else None)
+    if variant == "other-desk" or variant == "base" and all(value["observations"]):
+        data["note"] = "morning"
+    if matched is None:
+        data.update(copy=1, held=[])
+    if matched is False and active is None:
+        data.update(copy=1, held=[{"copy": 1, "branch": branch}])
+    if available is not True:
+        data.update(copy=1, loan=None if available is None else {"copy": 1, "end": tick + 1})
+    return data
+
+
+def oracle(payload):
+    """Judge facts independently of the subject's event processing."""
+    def identifier(raw):
+        if type(raw) is int:
+            return raw
+        if isinstance(raw, str) and re.fullmatch(r"0|[1-9][0-9]*", raw):
+            return int(raw)
+        raise ValueError("invalid identifier")
+
+    tick, desk = payload["checkout"], identifier(payload["desk"])
+    patron = identifier(payload["local"])
+    free = True
+    if "loan" in payload:
+        loan = payload["loan"]
+        free = None if loan is None else (identifier(loan["copy"]) != identifier(payload["copy"])
+                                         or loan["end"] <= tick)
+    matched = True
+    if "held" in payload:
+        owners = {identifier(r["branch"]) for r in payload["held"]
+                  if identifier(r["copy"]) == identifier(payload["copy"])}
+        matched = owners == {desk} if len(owners) == 1 else None
+    grants = payload["events"]
+    active = None
+    if grants is not None:
+        starts = []
+        for op, b, local, t in grants:
+            if op != "grant":
+                raise ValueError("unexpected event")
+            if (identifier(b), identifier(local)) == (desk, patron):
+                starts.append(t)
+        active = bool(starts) and min(starts) <= tick
+    return decide(free, matched, active)
+
+
+def observe(payload, subject):
+    if subject not in SUBJECTS:
+        raise ValueError("unknown subject")
+    return checkout(deepcopy(payload), ignore_branch=subject == "ignore-branch")
+
+
+def candidates(payload):
+    events = payload["events"] or []
+    for size in range(len(events) + 1):
+        for indices in combinations(range(len(events)), size):
+            for strip in ([True, False] if "note" in payload else [False]):
+                item, steps = deepcopy(payload), []
+                if strip:
+                    del item["note"]
+                    steps.append("remove-note")
+                for i in reversed(range(len(events))):
+                    if i not in indices:
+                        item["events"].pop(i)
+                        steps.append(f"remove-event-{i}")
+                yield item, steps
+
+
+def reduce_failure(payload: dict, *, subject: str, expected: str, observed: str,
+                   charge=None) -> dict:
+    if expected == observed or oracle(payload) != expected or observe(payload, subject) != observed:
+        raise ValueError("original discrepancy did not reproduce")
+    best, changes = payload, []
+    def cost(item):
+        raw = canonical(item)
+        return len(raw), raw
+    for item, steps in candidates(payload):
+        if not steps:
+            continue
+        if charge:
+            try:
+                charge()
+            except TimeoutError:
+                return dict(subject=subject, expected=expected, observed=observed, reduced=best,
+                            transformations=changes, incomplete=True)
+        if cost(item) >= cost(best):
+            continue
+        try:
+            if oracle(item) == expected and observe(item, subject) == observed:
+                best, changes = item, steps
+        except Exception:
+            # A candidate outside the subject's domain cannot reproduce the failure.
+            continue
+    return dict(subject=subject, expected=expected, observed=observed, reduced=best, transformations=changes)
+
+
+def freeze(trial, manifest, inputs, labels, digest):
+    adapter = save(trial / "experiment.py", Path(__file__).read_bytes())
+    cases, values, answers = [], {}, {}
+    for source in manifest["cases"]:
+        key = source["id"]
+        variants = VARIANTS if source["variant"] == "eligible" else ()
+        for variant in ("base", *variants):
+            value = render(inputs[key], variant=variant)
+            relation = ("identity" if variant == "base" else
+                        "reverse" if variant in ("late", "other-desk") else "preserve")
+            expected = oracle(value)
+            if expected != ({"deny": "allow", "allow": "deny"}[labels[key]] if relation == "reverse" else labels[key]):
+                raise ValueError("unexpected transition")
+            row = dict(source=key, variant=variant, relation=relation, input_sha256=sha(canonical(value)))
+            ident = sha(canonical(dict(**row, manifest_sha256=digest, adapter_sha256=adapter)))
+            cases.append(dict(**row, id=ident))
+            values[ident], answers[ident] = value, expected
+    variations = dict(version=1, manifest_sha256=digest, adapter_sha256=adapter, required=VARIANTS,
+                      inputs_sha256=save(trial / "variation-inputs.json", canonical(values)),
+                      expectations_sha256=save(trial / "variation-expectations.json", canonical(answers)),
+                      cases=cases)
+    frozen = save(trial / "variations.json", canonical(variations))
+    return frozen, cases, values, answers
+
+
+def measure(trial: Path) -> dict:
+    start = time.monotonic()
+    def read(name, expected=None):
+        path = trial / (name + ".json")
+        if path.is_symlink() or not path.is_file():
+            raise ValueError("invalid input")
+        raw = path.read_bytes()
+        if expected is not None and sha(raw) != expected:
+            raise ValueError("changed frozen input")
+        return json.loads(raw)
+
+    if trial.is_symlink():
+        raise ValueError("expected trial folder")
+    files = {"experiment.py", "subjects.py", "variations.json", "variation-inputs.json",
+             "variation-expectations.json", "execution.json", "observations.json", "reductions.json"}
+    if files.intersection(p.name for p in trial.iterdir()):
+        raise FileExistsError("existing execution")
+    root, run = read("challenge"), read("run")
+    if root["trial"] != trial.name or run["truncated"]:
+        raise ValueError("wrong trial or incomplete generation")
+    digest = root["manifest_sha256"]
+    manifest = read("manifest", digest)
+    inputs = read("challenge-inputs", root["inputs_sha256"])
+    labels = read("challenge-expectations", root["expectations_sha256"])
+    frozen, cases, values, answers = freeze(trial, manifest, inputs, labels, digest)
+    subjects = save(trial / "subjects.py", (HERE / "subjects.py").read_bytes())
+    rows, reductions = [], []
+    count = run["count"]
+
+    def elapsed():
+        return run["seconds"] + time.monotonic() - start
+
+    def charge():
+        nonlocal count
+        if count >= LIMIT or elapsed() >= SECONDS:
+            raise TimeoutError
+        count += 1
+
+    truncated = False
+    try:
+        for row in cases:
+            charge()
+            ident = row["id"]
+            for subject in SUBJECTS:
+                observed = observe(values[ident], subject)
+                rows.append(dict(id=ident, subject=subject, manifest_sha256=digest, observed=observed))
+                if observed != answers[ident]:
+                    result = reduce_failure(values[ident], subject=subject, expected=answers[ident],
+                                            observed=observed, charge=charge)
+                    reductions.append(dict(id=ident, source=row["source"],
+                                           original_input_sha256=row["input_sha256"], **result))
+                    if result.get("incomplete"):
+                        raise TimeoutError
+    except TimeoutError:
+        truncated = True
+    observations = save(trial / "observations.json", canonical(dict(rows=rows)))
+    minimized = save(trial / "reductions.json", canonical(dict(rows=reductions)))
+    seconds = elapsed()
+    report = dict(version=1, trial=trial.name, manifest_sha256=digest, variations_sha256=frozen,
+                  subjects_sha256=subjects, observations_sha256=observations, reductions_sha256=minimized,
+                  truncated=truncated or seconds >= SECONDS, seconds=seconds)
+    save(trial / "execution.json", canonical(report))
+    return report
+
+
+if __name__ == "__main__":
+    parser = argparse.ArgumentParser(description=__doc__)
+    parser.add_argument("trial", type=Path)
+    print(json.dumps(measure(parser.parse_args().trial)))
diff --git a/examples/prove-lending/subjects.py b/examples/prove-lending/subjects.py
new file mode 100644
index 00000000..28070a95
--- /dev/null
+++ b/examples/prove-lending/subjects.py
@@ -0,0 +1,39 @@
+"""Two fictional checkout subjects. Inputs carry histories, never oracle labels."""
+
+
+def number(value):
+    if type(value) is int or (isinstance(value, str) and value.isascii() and value.isdecimal()
+                              and str(int(value)) == value):
+        return int(value)
+    raise ValueError("invalid identifier")
+
+
+def checkout(payload: dict, *, ignore_branch: bool = False) -> str:
+    desk, member = number(payload["desk"]), number(payload["local"])
+    instant = payload["checkout"]
+    missing = False
+    if "held" in payload:
+        locations = {number(row["branch"]) for row in payload["held"]
+                     if number(row["copy"]) == number(payload["copy"])}
+        if len(locations) != 1:
+            missing = True
+        elif desk not in locations:
+            return "deny"
+    if "loan" in payload:
+        loan = payload["loan"]
+        if loan is None:
+            missing = True
+        elif number(loan["copy"]) == number(payload["copy"]) and loan["end"] > instant:
+            return "deny"
+    if payload["events"] is None:
+        return "unknown"
+    active = set()
+    for action, branch, local, tick in sorted(payload["events"], key=lambda row: row[3]):
+        if action != "grant":
+            raise ValueError("unexpected event")
+        if tick <= instant:
+            active.add((number(branch), number(local)))
+    found = any(local == member for _, local in active) if ignore_branch else (desk, member) in active
+    if not found:
+        return "deny"
+    return "unknown" if missing else "allow"
diff --git a/skills/phase/process-phase/references/discuss.md b/skills/phase/process-phase/references/discuss.md
index 496bd492..32b14f56 100644
--- a/skills/phase/process-phase/references/discuss.md
+++ b/skills/phase/process-phase/references/discuss.md
@@ -80,6 +80,8 @@ the artifact check.
    For broader coverage, name the required variants and budget before
    generation. Select `challenge: advisory` or `challenge: required` as
    described under “Frozen challenges” in `references/trials.md`.
+   Predict which changes should preserve or reverse each decision. Keep
+   original inputs and trace each discrepancy to a smaller replay when possible.
 5. **Smallest outcome contract.** Only the targets that held and the outcomes
    the prototype showed matter. Specify locks exactly these. Fill the **method
    record**: one row per Go or Pivot goal with the asset hash, metric
diff --git a/skills/phase/process-phase/references/trials.md b/skills/phase/process-phase/references/trials.md
index 9e055717..4e7f6e1c 100644
--- a/skills/phase/process-phase/references/trials.md
+++ b/skills/phase/process-phase/references/trials.md
@@ -95,6 +95,51 @@ bindings within the supplied files. It cannot detect a coordinated rewrite.
    and kept close first, then hashes, IDs, coverage and measurement adequacy.
    The reader never runs the generator or application.
 
+## Measuring variations
+
+An unchanged decision can mean that the adapter discarded the variation.
+Freeze distinct rendered bytes and the predicted relation before measuring.
+Never send an answer, an oracle observation or a class label to the subject.
+
+1. Keep the frozen challenge unchanged. In the same trial freeze
+   `experiment.py` (adapter) and `subjects.py` (subject source). Write
+   `variation-inputs.json` and independent `variation-expectations.json`
+   keyed by variation ID. Apply the frozen challenge file and digest rules.
+2. In `variations.json` record version 1, manifest_sha256, adapter_sha256,
+   inputs_sha256, expectations_sha256, required and cases. The nonempty
+   required list names the transformations per obligation. Each row has id,
+   source (original case ID), variant, relation and canonical input_sha256.
+   Use base with identity for every original, then distinct transformations
+   with preserve (same answer) or reverse (allow swaps with deny). Derive id
+   by hashing the canonical row without id plus manifest_sha256 and
+   adapter_sha256. A dropped variant remains in the denominator.
+3. Write `observations.json` with a rows array of id, subject, manifest_sha256
+   and observed (allow, deny or unknown). The first two subjects are
+   reference and ignore-branch. Count one result per case and subject.
+   Missing execution never means unknown. Count every candidate against the
+   budget. A run cut short must retain what it observed.
+4. For every mismatch preserve the original. Recompute the expectation
+   independently for each candidate. Keep the shortest canonical input
+   reproducing the same subject and expected and observed answers, breaking
+   ties by canonical bytes. Enumerate deletions of optional note and events
+   within the declared bound. A crash cannot substitute for the discrepancy.
+   Write `reductions.json` with rows containing id, source, original_input_sha256,
+   subject, transformations, reduced, expected and observed. Replay remove-note
+   and remove-event-N in sequence with zero-based indices. Keep an empty
+   sequence if the original is minimal. If the search runs out of budget,
+   keep the best replay so far, mark its row with `incomplete: true` and
+   mark execution truncated. Exclude it from the completed reduction count.
+5. Write `execution.json` last with version 1, trial, manifest_sha256,
+   variations_sha256, subjects_sha256, observations_sha256, reductions_sha256,
+   truncated (boolean) and seconds including generation. Do not overwrite.
+   The checker verifies file links, identities, relations, result counts
+   and reduction lineage without executing saved files. It cannot certify
+   that a subject actually ran or that a reduction was minimal.
+6. Report inadequate_measurement before judging a product when coverage,
+   execution or fault validation is incomplete. Keep mismatches visible.
+   Execution alone still lacks fault validation. Advisory preserves prior
+   exits. Required exits 1 while any of these obligations remain.
+
 ## Paired claim controls
 
 A lending check that always allows can look right on an active member.
diff --git a/skills/phase/process-phase/scripts/phase_tool.py b/skills/phase/process-phase/scripts/phase_tool.py
index 8c7afa55..adf49b84 100644
--- a/skills/phase/process-phase/scripts/phase_tool.py
+++ b/skills/phase/process-phase/scripts/phase_tool.py
@@ -2612,7 +2612,7 @@ def _control_file(folder, name, expected):
     if path.is_symlink() or not path.is_file():
         raise ValueError
     raw = path.read_bytes()
-    if not (name == "challenge.json" and expected is None) and hashlib.sha256(raw).hexdigest() != expected:
+    if not (name in ("challenge.json", "execution.json") and expected is None) and hashlib.sha256(raw).hexdigest() != expected:
         raise ValueError
     obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
     json.dumps(obj, allow_nan=False, ensure_ascii=False).encode()
@@ -2727,6 +2727,154 @@ def _challenge_digest(value):
     return hashlib.sha256(raw.encode()).hexdigest()
 
 
+def _execution_require(condition):
+    if not condition:
+        raise ValueError("invalid execution evidence")
+
+
+def _execution_fields(value, keys):
+    _execution_require(isinstance(value, dict) and value.keys() == set(keys.split()))
+
+
+def _execution_source(folder, name, expected):
+    path = folder / name
+    _execution_require(path.is_file() and not path.is_symlink()
+                       and hashlib.sha256(path.read_bytes()).hexdigest() == expected)
+
+
+def _replay_deletions(value, steps):
+    """Check the saved deletion sequence without loading any subject code."""
+    _execution_require(isinstance(steps, list))
+    result = dict(value)
+    for step in steps:
+        if step == "remove-note":
+            del result["note"]
+        else:
+            match = re.fullmatch(r"remove-event-(0|[1-9][0-9]*)", step)
+            _execution_require(match and isinstance(result["events"], list))
+            index = int(match[1])
+            events = result["events"]
+            _execution_require(index < len(events))
+            result["events"] = events[:index] + events[index + 1:]
+    return result
+
+
+def _execution_variants(folder, report, manifest, labels):
+    frozen = _control_file(folder, "variations.json", report["variations_sha256"])
+    _execution_fields(frozen, "version manifest_sha256 adapter_sha256 inputs_sha256 expectations_sha256 required cases")
+    digest, adapter = report["manifest_sha256"], frozen["adapter_sha256"]
+    _execution_require(type(frozen["version"]) is int and frozen["version"] == 1
+                       and frozen["manifest_sha256"] == digest)
+    _execution_source(folder, "experiment.py", adapter)
+    inputs = _control_file(folder, "variation-inputs.json", frozen["inputs_sha256"])
+    answers = _control_file(folder, "variation-expectations.json", frozen["expectations_sha256"])
+    required = frozen["required"]
+    _execution_require(isinstance(required, list) and required and "base" not in required
+                       and all(isinstance(v, str) and v.strip() for v in required)
+                       and len(set(required)) == len(required) and isinstance(frozen["cases"], list))
+    sources = {row["id"]: row["obligation"] for row in manifest["cases"]}
+    cases, pairs, bases = {}, set(), {}
+    for row in frozen["cases"]:
+        _execution_fields(row, "id source variant relation input_sha256")
+        key, source, variant = row["id"], row["source"], row["variant"]
+        fields = {k: v for k, v in row.items() if k != "id"}
+        identity = dict(**fields, manifest_sha256=digest, adapter_sha256=adapter)
+        _execution_require(key == _challenge_digest(identity) and key not in cases and source in sources
+                           and (source, variant) not in pairs and isinstance(inputs[key], dict) and inputs[key]
+                           and _challenge_digest(inputs[key]) == row["input_sha256"])
+        expected = labels[source]
+        if variant == "base":
+            _execution_require(row["relation"] == "identity")
+            bases[source] = row["input_sha256"]
+        else:
+            _execution_require(variant in required and row["relation"] in ("preserve", "reverse"))
+            if row["relation"] == "reverse":
+                expected = {"allow": "deny", "deny": "allow"}[expected]
+        _execution_require(answers[key] == expected)
+        cases[key] = row
+        pairs.add((source, variant))
+    _execution_require(cases.keys() == answers.keys() == inputs.keys())
+    for row in cases.values():
+        if row["variant"] != "base":
+            _execution_require(row["source"] in bases and row["input_sha256"] != bases[row["source"]])
+    coverage = []
+    for ob in manifest["obligations"]:
+        name = ob["id"]
+        group = {k for k, v in sources.items() if v == name}
+        covered = len(group & bases.keys())
+        coverage.append(f"{name}/base {covered}/{len(group)}" + (" missing" if covered < len(group) else ""))
+        for variant in required:
+            count = int(any((k, variant) in pairs for k in group))
+            coverage.append(f"{name}/{variant} {count}/1" + ("" if count else " missing"))
+    return cases, inputs, answers, coverage
+
+
+def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dict) -> str:
+    """Count both subjects, retaining each discrepancy even when measurement is incomplete."""
+    artifacts = ("experiment.py", "subjects.py", "execution.json", "variations.json", "variation-inputs.json",
+                 "variation-expectations.json", "observations.json", "reductions.json")
+    if not any((folder / n).exists() or (folder / n).is_symlink() for n in artifacts):
+        return "0 executed"
+    report = _control_file(folder, "execution.json", None)
+    _execution_fields(report, "version trial manifest_sha256 variations_sha256 subjects_sha256 "
+                              "observations_sha256 reductions_sha256 truncated seconds")
+    _execution_require(type(report["version"]) is int and report["version"] == 1
+                       and report["trial"] == folder.name and type(report["truncated"]) is bool
+                       and type(report["seconds"]) in (int, float) and report["seconds"] >= 0)
+    digest = report["manifest_sha256"]
+    _execution_require(_control_file(folder, "manifest.json", digest) == manifest and inputs.keys() == labels.keys())
+    _execution_source(folder, "subjects.py", report["subjects_sha256"])
+    cases, values, answers, coverage = _execution_variants(folder, report, manifest, labels)
+
+    def rows(name):
+        data = _control_file(folder, name + ".json", report[name + "_sha256"])
+        _execution_fields(data, "rows")
+        _execution_require(isinstance(data["rows"], list))
+        return data["rows"]
+
+    pairs, failures = set(), {}
+    subjects = ("reference", "ignore-branch")
+    for row in rows("observations"):
+        _execution_fields(row, "id subject manifest_sha256 observed")
+        key = row["id"]
+        pair = key, row["subject"]
+        _execution_require(key in cases and pair not in pairs and row["subject"] in subjects
+                           and row["manifest_sha256"] == digest and row["observed"] in ("allow", "deny", "unknown"))
+        pairs.add(pair)
+        if row["observed"] != answers[key]:
+            failures[pair] = row["observed"]
+    reduced, incomplete = set(), set()
+    for row in rows("reductions"):
+        keys = "id source original_input_sha256 subject transformations reduced expected observed"
+        if "incomplete" in row:
+            _execution_require(report["truncated"] and row["incomplete"] is True)
+            keys += " incomplete"
+            incomplete.add((row["id"], row["subject"]))
+        _execution_fields(row, keys)
+        key = row["id"]
+        pair = key, row["subject"]
+        _execution_require(pair in failures and pair not in reduced and row["source"] == cases[key]["source"]
+                           and row["original_input_sha256"] == cases[key]["input_sha256"]
+                           and row["expected"] == answers[key] and row["observed"] == failures[pair])
+        replay = _replay_deletions(values[key], row["transformations"])
+        _execution_require(_challenge_digest(replay) == _challenge_digest(row["reduced"]))
+        reduced.add(pair)
+    _execution_require(reduced == failures.keys())
+    total = len(subjects) * len(cases)
+    counts = [f"{len(pairs)}/{total} executed", f"{len(failures)} mismatches", f"{len(reduced - incomplete)} reductions"]
+    if incomplete:
+        counts.append(f"{len(incomplete)} incomplete reductions")
+    if len(pairs) < total:
+        counts.append("missing observations")
+        for key, row in cases.items():
+            for subject in subjects:
+                if (key, subject) not in pairs:
+                    counts.append(f"{row['source']}/{row['variant']}/{subject} missing")
+    if report["truncated"]:
+        counts.append("truncated")
+    return ", ".join(counts + coverage)
+
+
 def _challenge_manifest(folder, trial):
     """Validate the frozen projection. No application or generator runs during prove."""
     def require(condition):
@@ -2818,9 +2966,10 @@ def _challenge_manifest(folder, trial):
         missing.remove(pair)
         gaps.append(f"{pair[0]}/{pair[1]} 0/{total} {gap['reason']}")
     require(not missing)
+    execution = _challenge_execution(folder, manifest, inputs, labels)
     unit = "case" if len(seen) == 1 else "cases"
     return (f"{len(seen)} {unit}, {len(generated)} generated, {len(covered)}/{len(required)} variants, "
-            f"0 executed" + "".join(", " + gap for gap in gaps))
+            + execution + "".join(", " + gap for gap in gaps))
 
 
 def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes: list | None) -> list:
diff --git a/skills/phase/process-phase/templates/PROVE.md b/skills/phase/process-phase/templates/PROVE.md
index 686f2969..416616f6 100644
--- a/skills/phase/process-phase/templates/PROVE.md
+++ b/skills/phase/process-phase/templates/PROVE.md
@@ -36,6 +36,10 @@ per retained goal with the SHA-256 of the trial's controls.json. See references/
 uncovered counts and reasons. Freeze challenge.json before execution.
 See references/trials.md. Generation alone cannot justify Go. -->
 
+<!-- Report executed subjects and required variations per obligation.
+Link execution.json, the original discrepancy and its smallest replay.
+Keep gaps and observed mismatches visible even when measurement is inadequate. -->
+
 ## 5. Smallest outcome contract
 <!-- Only the targets that held (Go, or a Pivot whose measured replacement target held in §3) and the observable outcomes the prototype showed matter. Specify locks exactly these; NN-01 automates this prototype on the same asset and metric. -->
 
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index 1c8f455e..f6c3ce54 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -848,3 +848,259 @@ def test_challenge_conflict(tmp_path):
     with pytest.raises(FileExistsError):
         lending()["generate"](LENDING / "model.json", tmp_path, seed=17)
     assert list(tmp_path.iterdir()) == [path] and path.read_text() == "keep"
+
+
+def experiment():
+    import runpy
+    return runpy.run_path(str(LENDING / "experiment.py"))
+
+
+def test_variation_controls():
+    import runpy
+    corpus = ROOT / ".planning/milestones/prove-experiments/notes/phase-3-corpus"
+    inputs, answers = (json.loads((corpus / name).read_text()) for name in ("inputs.json", "answers.json"))
+    api = experiment()
+    subject = runpy.run_path(str(LENDING / "subjects.py"))["checkout"]
+    eligible = dict(member=[1, 1], desk=1, checkout=10, observations=[True] * 3)
+    for variant, payload in inputs.items():
+        rendered = api["render"](eligible, variant=variant)
+        assert json.dumps(rendered, sort_keys=True) == json.dumps(payload, sort_keys=True)
+        assert subject(payload) == api["oracle"](payload) == answers[variant]
+        assert subject(payload, ignore_branch=True) == ("allow" if variant == "other-desk" else answers[variant])
+    for invalid in (True, 7.0, "07", "+7", "٧"):
+        with pytest.raises(ValueError):
+            subject(dict(inputs["base"], local=invalid))
+    assert subject(dict(inputs["base"], events=None)) == "unknown"
+    assert subject(dict(inputs["base"], held=[{"copy": 1, "branch": 1}, {"copy": 2, "branch": 2}],
+                        copy=1)) == "allow"
+    assert subject(dict(inputs["base"], held=[{"copy": 1, "branch": 1}, {"copy": 1, "branch": 2}],
+                        copy=1)) == "unknown"
+
+
+def test_variation_minimum():
+    from itertools import combinations
+    api = experiment()
+    data = dict(desk=1, local=7, checkout=10, note="noise",
+                events=[["grant", 1, 8, 8], ["grant", 2, 7, 9], ["grant", 3, 7, 4]])
+    original = json.dumps(data)
+    result = api["reduce_failure"](data, subject="ignore-branch", expected="deny", observed="allow")
+    assert json.dumps(data) == original
+    candidates = [dict(desk=1, local=7, checkout=10, events=list(rows))
+                  for n in range(4) for rows in combinations(data["events"], n)
+                  if any(r[2] == 7 for r in rows)]
+    smallest = min(candidates, key=lambda v: (len(api["canonical"](v)), api["canonical"](v)))
+    assert result["reduced"] == smallest and len(result["transformations"]) == 3
+    assert not api["reduce_failure"](smallest, subject="ignore-branch",
+                                     expected="deny", observed="allow")["transformations"]
+    for pair in [("allow", "deny"), ("deny", "unknown"), ("deny", "deny")]:
+        with pytest.raises(ValueError):
+            api["reduce_failure"](data, subject="ignore-branch", expected=pair[0], observed=pair[1])
+
+
+@pytest.fixture(scope="module")
+def executions(tmp_path_factory):
+    if not GND:
+        pytest.skip("requires GND synthesis")
+    runs = {}
+    for seed in (17, 29):
+        trial = tmp_path_factory.mktemp("execution") / "EXP-001-trial"
+        trial.mkdir()
+        lending()["generate"](LENDING / "model.json", trial, seed=seed)
+        experiment()["measure"](trial)
+        runs[seed] = trial
+    return runs
+
+
+def test_variation_replay(executions, project):
+    repo, run = project
+    for seed, trial in executions.items():
+        ident = run("trial", "--phase", "04", "--new", "--question", f"Seed {seed} checkout variations",
+                    "--asset", "fictional desk", "--rerun", f"generate.py --seed {seed} then experiment.py",
+                    plain=True)["data"]["id"]
+        replay = repo / "trials/04" / ident
+        lending()["generate"](LENDING / "model.json", replay, seed=seed)
+        before = (replay / "challenge.json").read_bytes()
+        api = experiment()
+        api["measure"](replay)
+        assert (replay / "challenge.json").read_bytes() == before
+        for name in ("variations", "variation-inputs", "variation-expectations", "observations", "reductions"):
+            assert (trial / (name + ".json")).read_bytes() == (replay / (name + ".json")).read_bytes()
+        with pytest.raises(FileExistsError):
+            api["measure"](replay)
+        inputs = json.loads((trial / "variation-inputs.json").read_text())
+        answers = json.loads((trial / "variation-expectations.json").read_text())
+        rows = json.loads((trial / "observations.json").read_text())["rows"]
+        assert len(inputs) == len(answers) == 19 and len(rows) == 38
+        assert all(not set(x).intersection({"observations", "variant", "expected", "class"}) for x in inputs.values())
+        failures = [r for r in rows if answers[r["id"]] != r["observed"]]
+        assert len(failures) == 2 and all(r["subject"] == "ignore-branch" for r in failures)
+        assert all(answers[r["id"]] == "deny" and r["observed"] == "allow" for r in failures)
+        result = json.loads((trial / "execution.json").read_text())
+        assert not result["truncated"] and result["seconds"] <= 30
+        run("trial", "--phase", "04", "--close", ident, "--result", "measured",
+            "--disposition", "kept", plain=True)
+        method(repo, ident)
+        assert "38/38 executed, 2 mismatches" in str(run("check", "--prove", "04", plain=True))
+
+
+@pytest.mark.parametrize("case", ["ok", "missing", "variation", "repeat", "foreign", "stale", "link",
+                                   "partial", "lineage", "reduced", "different", "truncated", "bad time",
+                                   "changed answer", "wrong source", "no-op", "unbased", "adapter only", "subject only", "prior", "codex", "claude"])
+def test_variation_report(project, executions, case, monkeypatch):
+    repo, run = project
+    if case in ("codex", "claude"):
+        from test_sync import mixed_example
+        skills = mixed_example(repo, "phase", case)
+        monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
+    trial = register(run, plain=True)
+    folder = repo / "trials/04" / trial
+    shutil.copytree(executions[17], folder, dirs_exist_ok=True)
+    run("trial", "--phase", "04", "--close", trial, "--result", "observed", "--disposition", "kept", plain=True)
+    method(repo, trial)
+    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
+
+    def read(name):
+        return json.loads((folder / (name + ".json")).read_text())
+
+    def write(name, obj):
+        raw = json.dumps(obj).encode()
+        (folder / (name + ".json")).write_bytes(raw)
+        return hashlib.sha256(raw).hexdigest()
+
+    report = read("execution")
+    obs, reductions, variants = (read(n) for n in ("observations", "reductions", "variations"))
+    rows = obs["rows"]
+    if case == "missing":
+        rows.pop(0)
+    if case == "variation":
+        variants["required"].append("lost")
+    if case == "repeat":
+        rows.append(rows[0])
+    if case == "foreign":
+        rows[0]["id"] = "f" * 64
+    if case == "stale":
+        rows[0]["manifest_sha256"] = "e" * 64
+    if case == "lineage":
+        reductions["rows"][0]["original_input_sha256"] = "d" * 64
+    if case == "reduced":
+        reductions["rows"][0]["reduced"]["desk"] = 7
+    if case == "different":
+        reductions["rows"][0]["expected"] = "unknown"
+    if case == "truncated":
+        report["truncated"] = True
+    if case == "bad time":
+        report["seconds"] = False
+    if case == "changed answer":
+        answers = read("variation-expectations")
+        answers[rows[0]["id"]] = "unknown"
+        variants["expectations_sha256"] = write("variation-expectations", answers)
+    if case in ("no-op", "wrong source", "unbased"):
+        row = next(v for v in variants["cases"] if v["variant"] == "rename")
+        base = next(v for v in variants["cases"] if v["variant"] == "base" and v["source"] == row["source"])
+        payloads, answers = read("variation-inputs"), read("variation-expectations")
+        old = row.pop("id")
+        if case == "wrong source":
+            row["source"] = "f" * 64
+        else:
+            payloads[old] = payloads[base["id"]]
+            row["input_sha256"] = base["input_sha256"]
+        if case == "unbased":
+            variants["cases"].remove(base)
+            del payloads[base["id"]], answers[base["id"]]
+            rows[:] = [r for r in rows if r["id"] != base["id"]]
+        identity = dict(**row, manifest_sha256=variants["manifest_sha256"],
+                        adapter_sha256=variants["adapter_sha256"])
+        new = hashlib.sha256(json.dumps(identity, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
+        row["id"] = new
+        payloads[new], answers[new] = payloads.pop(old), answers.pop(old)
+        for item in rows:
+            if item["id"] == old:
+                item["id"] = new
+        variants["inputs_sha256"] = write("variation-inputs", payloads)
+        variants["expectations_sha256"] = write("variation-expectations", answers)
+    report.update(observations_sha256=write("observations", obs), reductions_sha256=write("reductions", reductions),
+                  variations_sha256=write("variations", variants))
+    write("execution", report)
+    if case == "link":
+        path = folder / "observations.json"
+        path.symlink_to(path.rename(folder / "saved"))
+    if case == "partial":
+        (folder / "execution.json").unlink()
+    if case in ("adapter only", "subject only"):
+        for name in ("execution", "variations", "variation-inputs", "variation-expectations",
+                     "observations", "reductions"):
+            (folder / (name + ".json")).unlink()
+        (folder / ("subjects.py" if case == "adapter only" else "experiment.py")).unlink()
+    if case == "prior":
+        context.write_text(context.read_text().replace("trial_home:", "claim_controls: required\ntrial_home:"))
+    result = str(run("check", "--prove", "04", plain=True, code=int(case == "prior")))
+    context.write_text(context.read_text().replace("trial_home:", "challenge: required\ntrial_home:"))
+    required = str(run("check", "--prove", "04", plain=True, code=1))
+    for response in (result, required):
+        if case in ("ok", "missing", "variation", "truncated", "codex", "claude", "prior"):
+            assert "inadequate_measurement" in response and "2 mismatches" in response
+            assert ("37/38 executed" if case == "missing" else "38/38 executed") in response
+            if case == "variation":
+                assert "checkout/lost 0/1" in response
+            if case == "truncated":
+                assert "truncated" in response
+        else:
+            assert "invalid evidence" in response
+
+
+@pytest.mark.skipif(not GND, reason="requires GND synthesis")
+@pytest.mark.parametrize("limit,value", [("SECONDS", 0), ("LIMIT", 14), ("LIMIT", 20)])
+def test_variation_budget(tmp_path, limit, value, monkeypatch):
+    lending()["generate"](LENDING / "model.json", tmp_path, seed=17)
+    measure = experiment()["measure"]
+    monkeypatch.setitem(measure.__globals__, limit, value)
+    report = measure(tmp_path)
+    assert report["truncated"] is True
+    rows = json.loads((tmp_path / "observations.json").read_text())["rows"]
+    if value == 20:
+        replay, = json.loads((tmp_path / "reductions.json").read_text())["rows"]
+        assert replay["incomplete"] and replay["transformations"] == []
+    assert len(rows) == (0 if limit == "SECONDS" else 2 if value == 14 else 14)
+
+
+def test_variation_crash():
+    api = experiment()
+    with pytest.raises(ValueError):
+        api["reduce_failure"](dict(desk=1, checkout=10, local=7, events=[["bad", 2, 7, 8]]),
+                              subject="ignore-branch", expected="deny", observed="allow")
+
+
+def test_variation_crashing_candidate(monkeypatch):
+    api = experiment()
+    original = api["observe"]
+    def subject(item, name):
+        if not item["events"]:
+            raise ValueError("empty")
+        return original(item, name)
+    monkeypatch.setitem(api["reduce_failure"].__globals__, "observe", subject)
+    payload = dict(desk=1, local=7, checkout=10, note="morning", events=[["grant", 2, 7, 9]])
+    result = api["reduce_failure"](payload, subject="ignore-branch", expected="deny", observed="allow")
+    assert result["transformations"] == ["remove-note"]
+
+
+@pytest.mark.parametrize("case", ["partial", "desk", "decimal", "invalid", "bad event"])
+def test_variation_generalization(case):
+    api = experiment()
+    if case == "partial":
+        data = api["render"](dict(desk=1, member=[2, 1], checkout=10, observations=[True, False, None]),
+                             variant="base")
+        assert api["oracle"](data) == api["checkout"](data) == "deny"
+    elif case == "desk":
+        data = api["render"](dict(desk=2, member=[2, 5], checkout=10, observations=[True] * 3),
+                             variant="other-desk")
+        assert api["oracle"](data) == api["checkout"](data) == "deny"
+        assert api["observe"](data, "ignore-branch") == "allow"
+    elif case == "decimal":
+        data = dict(desk="1", local="7", checkout=10, events=[["grant", 1, "7", 9]])
+        assert api["oracle"](data) == api["checkout"](data) == "allow"
+    else:
+        local = "07" if case == "invalid" else 7
+        data = dict(desk=1, local=local, checkout=10,
+                    events=[["bad" if case == "bad event" else "grant", 1, local, 9]])
+        with pytest.raises(ValueError):
+            api["oracle"](data)
diff --git a/tests/test_plugin_parity.py b/tests/test_plugin_parity.py
index b4d6c63d..d32e53ea 100644
--- a/tests/test_plugin_parity.py
+++ b/tests/test_plugin_parity.py
@@ -706,3 +706,32 @@ def test_parity_challenge_valid_manifest(repo, provider):
     rebuild(repo)
     done = run_probe(repo, "phase_tool", provider)
     assert done.returncode == 1 and "challenge: expected invalid evidence" in done.stderr, done.stderr
+
+
+@pytest.mark.parametrize("provider", SIDES)
+def test_parity_challenge_execution(repo, provider):
+    script = repo / "skills/phase/process-phase/scripts/phase_tool.py"
+    anchor = "    execution = _challenge_execution(folder, manifest, inputs, labels)"
+    text = script.read_text()
+    assert text.count(anchor) == 1
+    script.write_text(text.replace(anchor, '    execution = "0 executed"'))
+    rebuild(repo)
+    done = run_probe(repo, "phase_tool", provider)
+    assert done.returncode == 1 and "challenge" in done.stderr
+
+
+@pytest.mark.parametrize("provider", SIDES)
+@pytest.mark.parametrize("anchor,change", [
+    ('if row["observed"] != answers[key]:', 'if False:'),
+    ('_execution_require(answers[key] == expected)', 'pass'),
+    ('_execution_require(_challenge_digest(replay) == _challenge_digest(row["reduced"]))', 'pass'),
+    ('coverage.append(f"{name}/{variant}', 'if False: coverage.append(f"{name}/{variant}'),
+])
+def test_parity_challenge_comparison(repo, provider, anchor, change):
+    script = repo / "skills/phase/process-phase/scripts/phase_tool.py"
+    text = script.read_text()
+    assert text.count(anchor) == 1
+    script.write_text(text.replace(anchor, change))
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
    if not (name in ("challenge.json", "execution.json") and expected is None) and hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError
    obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    json.dumps(obj, allow_nan=False, ensure_ascii=False).encode()
    if not isinstance(obj, dict):
        raise ValueError
    return obj


def _challenge_manifest(folder, trial):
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

    report = _control_file(folder, "challenge.json", None)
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
    unit = "case" if len(seen) == 1 else "cases"
    return (f"{len(seen)} {unit}, {len(generated)} generated, {len(covered)}/{len(required)} variants, "
            + execution + "".join(", " + gap for gap in gaps))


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
    if home:
        trials = {row["trial"] for row in facts.get("method_trial", []) if row["method"] in inside}
        for trial in sorted(trials):
            required = ("trial", "trial_folder", "closed_trial", "closable_trial", "kept_trial",
                        "answered_trial", "unchanged_conclusions")
            if not TRIAL_ID.fullmatch(trial) or not trial_directory(home, trial):
                if mode == "required":
                    messages.append("challenge needs a phase-local trial directory")
                continue
            folder = home / trial
            report = folder / "challenge.json"
            if not report.exists() and not report.is_symlink() and mode == "advisory":
                continue
            if not all({"trial": trial} in facts.get(key, []) for key in required):
                messages.append(f"challenge {trial} needs an unchanged kept trial in phase {nn}")
                continue
            try:
                counts = _challenge_manifest(folder, trial)
            except (OSError, ValueError, TypeError, KeyError, RecursionError):
                messages.append(f"challenge {trial} missing or invalid evidence")
            else:
                messages.append(f"challenge {trial} inadequate_measurement, {counts}")
    if mode == "required":  # enforce challenge
        return [issue(location, 0, "prove", message) for message in messages]
    if notes is not None:
        notes.extend(messages)
    return []

## The change under review

The work from `f3dfea7ad6968a954001b5187b9d7c4cb8c9aa83` to the working tree at `2b92fb60a8df`. Its diff is `.planning/milestones/prove-experiments/notes/reviews/phase-3-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prove-experiments/notes/reviews/phase-3-r2/diff.patch` | `6057429a7720c13845300a9e0f0418090498211efa458adbf5d2cff3c7571c05` |
| `.devtools/components/COMPONENTS.md` | `1a70c0f71d3e1c5b44e29c0b604385ae4c406554106ee61606454fe7dd782485` |
| `.devtools/components/decisions/5eb741e527514751ba9764d623347a43.json` | `f1458643b331ec444a9bf32c954ecc117c6375f5775084f5977b3a92791530e1` |
| `.devtools/components/decisions/63c1d2680ecd4540862d3570ff7dc87a.json` | `0de690c24d1e63026f5c8cb0b1fd5e9c9bc7d12e74570376b8efcac783dbd680` |
| `.devtools/components/modules/_root.md` | `7a0de45df657eb38ca08aabcc7dfecaf59bdc674d6b7df72fd6774bf50de7587` |
| `.devtools/components/modules/skills.md` | `76fb4ae8243aca55d75d799a5ed5f32d90ba172683aef0b0bbc5fb9fe3a86dd6` |
| `.devtools/components/receipts/2cd068c1cb8c4ff285e001f9198032c7.json` | `9cad3fc6c0bdd69c2c3ae9eac9c1d28ef499b4ea106fcbd12d4d69561e1394c5` |
| `.devtools/components/receipts/e204fdef1eb44853a4fd69f41633b762.json` | `3a5fa640047bb051fc843ab70c07e388f2bbb67b8d7c39b4257979e55c30a03a` |
| `.devtools/reach-evidence.json` | `766f912413f1b86c7be219132869102e3b0ddbfcbc63646beca2d7ab5862afdb` |
| `.planning/milestones/prove-experiments/notes/phase-3-REACH-START.json` | `59f598566facda92c28cdca718010e24a350b8720a8f72ee627c6a20e73e47d0` |
| `.planning/milestones/prove-experiments/notes/phase-3-corpus/README.md` | `4542c05a3c2460c850fdbd7ea1c26e6945aebf069c783383d21a228f2d70a7a4` |
| `.planning/milestones/prove-experiments/notes/phase-3-corpus/answers.json` | `b5b201b39ce348c6b18943f6a1b69526dde4a37bea5c7c3ece305f2fb8ed848d` |
| `.planning/milestones/prove-experiments/notes/phase-3-corpus/inputs.json` | `8908b3b795eff637f8cb546af5f61f1fc96c721a8f8c62d05dfce3583660cec1` |
| `.planning/milestones/prove-experiments/notes/phase-3-readiness.json` | `ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c` |
| `.planning/milestones/prove-experiments/notes/phase-3-ruling.md` | `effe1903ef10a1031bbcdf086d15b746330e32e71c0f32025fd8b62e61e0a706` |
| `.planning/milestones/prove-experiments/notes/phase-3-spec.md` | `09a1d2a28dc767f96863e2dc1aae8fa0fb7321009342d56a3332b14c25f4b793` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-3-r1/BRIEF.md` | `5d260e731498dc8961d88e887913d35aa145d4bb3db9b64efe8ef63adf401673` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-3-r1/FINDINGS.md` | `3de27c239bd787f5146aa44581e1afc5681b621181b6af5632812f26ef148142` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-3-r1/brief.json` | `1a181caf7ab5939b6ca0a0996dcdc64dd26a96e4b66ef26c8579dc5a5c542447` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-3-r1/diff.patch` | `a8d18c42383c96f9a3b830e12c94dd06071205e5606a8151ec54799c0d7be84b` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-3-r1/review.md` | `0330f1e45f4094a3707088baf90343852a93eb8303ae61c60cd5bdae968f3fa6` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-3-r1/run.json` | `f44cdda8fce60b1a79f30685ab16a7e8fa110c246d85c0519e9f490cf94e6c97` |
| `devtools/PLUGIN_VERSION` | `575319fa2b37e219385d7c031940542506ddc44da5421e9ea749b7b66e4d5822` |
| `devtools/ci_local.sh` | `0c40bab9301e56c85803fcfcbe29ee31258cb84d76eb791f5b33ca547520ab3a` |
| `devtools/plugin_parity.py` | `cd70f9455c7932a7da54c1b314dbabb60d35d9d3ef4764a66dabfdd51aae5e77` |
| `devtools/release_plugins.py` | `3678297c0161b3dbd4f4025cc823721902d98111805817f449782e557b56538a` |
| `docs/phase.html` | `d3d8348e0ee2caa7196bded69dbb4e9b11de7085d6d322bf267a50f867e3901e` |
| `examples/prove-lending/experiment.py` | `3460c8b1f53779d77bce5f3571b2b0b149bfe0c6f7d75c652775964e0abbace8` |
| `examples/prove-lending/subjects.py` | `d8bea9d071277c30aa3529fa2aecb9d751f10f70c686b48912ae53732e122088` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `cc49fef6c83b397a87d2b9e743068c3b4d6fd6e1a01f06c2a6fe38fce347759e` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `d0b16d01dac51bc2d773098e261c1cb1ecf00637f78997f1bbebdf05ebbd9e70` |
| `plugins/dvtm/skills/process-phase/references/discuss.md` | `e212f628e9ab0133093f855c4766a3075004fe745c0c2bb6eec9615d55ee1e4c` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `89b0010a822627eef3597174b2e7949f2ea118b65dd603d76a001ca07d2a3211` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `cd69f44a05f7ddc444a18cb8d605eb08e4fbab2312e48f8d9e54b23f502c249e` |
| `plugins/dvtm/skills/process-phase/templates/PROVE.md` | `53401236bcf0415b33da2e3fa6615711549f198ad7685720574606f3c7584c98` |
| `plugins/dvtm/skills/process-roadmap-phase/references/discuss.md` | `e212f628e9ab0133093f855c4766a3075004fe745c0c2bb6eec9615d55ee1e4c` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `89b0010a822627eef3597174b2e7949f2ea118b65dd603d76a001ca07d2a3211` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `cd69f44a05f7ddc444a18cb8d605eb08e4fbab2312e48f8d9e54b23f502c249e` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PROVE.md` | `53401236bcf0415b33da2e3fa6615711549f198ad7685720574606f3c7584c98` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `d8671f8b85cddf9659cf8d42d1c4f365420c413ef762110709daf9e7a349debe` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `d0b16d01dac51bc2d773098e261c1cb1ecf00637f78997f1bbebdf05ebbd9e70` |
| `plugins/dvtp/skills/process-phase/references/discuss.md` | `e212f628e9ab0133093f855c4766a3075004fe745c0c2bb6eec9615d55ee1e4c` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `89b0010a822627eef3597174b2e7949f2ea118b65dd603d76a001ca07d2a3211` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `cd69f44a05f7ddc444a18cb8d605eb08e4fbab2312e48f8d9e54b23f502c249e` |
| `plugins/dvtp/skills/process-phase/templates/PROVE.md` | `53401236bcf0415b33da2e3fa6615711549f198ad7685720574606f3c7584c98` |
| `plugins/dvtp/skills/process-roadmap-phase/references/discuss.md` | `e212f628e9ab0133093f855c4766a3075004fe745c0c2bb6eec9615d55ee1e4c` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `89b0010a822627eef3597174b2e7949f2ea118b65dd603d76a001ca07d2a3211` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `cd69f44a05f7ddc444a18cb8d605eb08e4fbab2312e48f8d9e54b23f502c249e` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PROVE.md` | `53401236bcf0415b33da2e3fa6615711549f198ad7685720574606f3c7584c98` |
| `skills/phase/process-phase/references/discuss.md` | `5d6167d43fd15677b1c3d8dfcc953108e336f7068100fe4b318b380134acce31` |
| `skills/phase/process-phase/references/trials.md` | `a871822e3ed86c3db2128a408ff91ea2215ab11fe6f27b0a217e61529c5fe6cb` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `cd69f44a05f7ddc444a18cb8d605eb08e4fbab2312e48f8d9e54b23f502c249e` |
| `skills/phase/process-phase/templates/PROVE.md` | `53401236bcf0415b33da2e3fa6615711549f198ad7685720574606f3c7584c98` |
| `tests/fixtures/plugin-parity/cells.json` | `7fe6e74d851e7003f095cd9ebbe1ea8880efd6da7529804619a77461181db084` |
| `tests/test_phase_trials.py` | `60723025e62d1dba96307aa0ef94384ed9668db35b8b83537befbfa015239af9` |
| `tests/test_plugin_parity.py` | `daa311e7c766c2f8d2dc56774df6b820f5a28f4856cf4f510614853f7258c8d5` |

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
