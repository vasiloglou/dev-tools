# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute C6 and T1–T7 in this dev-tools phase 6 diff. Check structured per-obligation inheritance, local and source isolation, trust boundaries, missing and defective evidence, mixed method and exit priority, compatibility and both offline installations. Only the supplied dev-tools text. Review shared source and tests first. Verify two corrected historical checks. Failures reproduced clean on phase-start 522f4c4d, original transition test remains, paired invocation now asserts exact protocol body against unchanged milestone baseline 378d6ef2. Give numbered findings F1 etc with concrete inputs or state no findings. Name what verified and could not verify.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Approved obligations follow.
# Phase 6 — Reuse measured scope and run the lending example offline

Owner-decided (2026-12-14, delegated under auto=true). Implementation requires measured entry on the next prompt.

## 2. Provenance

The approved plan §§0–10 at SHA-256 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7, auto-intake.md and records 001–006 through 522f4c4d. Plan-r1 F1–F6 drove the amendments on generation, independent controls, measurement and enforcement. Phase-5-r2 read the diff through bb72e4d0 (brief e0e668254f9a75f09a96085e061f2cf02d5c47b385ad904f0afdca99be1230c0) and requested changes. The last repair at 87cc55e6 has executable verification. No review opinion covers that repair or this spec. Record 002 governs the continuing evidence lane.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §§1, 4 C6, 9, 10 and record 006 | Carry the demonstrated scope with earlier evidence. Compare revision, source digests, rule and assumptions. Keep unaffected credit when a new policy needs focused measurement | D1–D3, T1–T4 |
| §4 r1, plan-r1 F4 and F6, PROVE.md method record | Import into a new local registered trial. Reject foreign methods and verify each source obligation separately. Preserve ordinary unselected inheritance, prior exits and advisory default | T2–T5 |
| §§0, 2, 3, 6, records 002–005, held-by-checks Q6 and Q8 | Reproduce refutable claims, genuine pinned synthesis, independent labels, variations, reductions, seven designated faults, negative view and honest gaps. Preserve limits of a single bounded model | T4–T7 |
| C5 and record 006 | Reproduce the failing assertion, reference success, normal initial approval and unchanged exact lock. Keep approval separate from reuse | T5–T6 |
| §§5, 8, 9, CONTRIBUTING.md | Public end-to-end example, upgrade and offline recipe, both installed workflows, both sync paths, documentation, pins, inventory and independent diff review | T5–T7, §11 |
| Intake, §7 and 002 | Only dev-tools, existing GND and fictional inputs. Preserve native limitation, open questions and separate close verification | §9, §11 |

## 4. Standing rules

- Independent expectations. Freeze the requested scope and compare to the separate phase-6-corpus key. Preserve earlier decision and fault keys. T1, T4, T6.
- Visible limits. Report exact counts, missing assumptions, source defects and remaining work. T1–T4.
- Reproducibility. Pin immutable challenge and validation roots, source revision and each obligation. Keep the two seed identities. T2, T6.
- Compatibility. Keep ordinary method rows, paid rules, explicit enforcement, approval and legacy behavior. T5.
- A script change comes with a test. T1–T5 cover the reader. T6 runs the example. T7 checks installed probes and mutations.
- The plugins are rebuilt, and released under a new version. Apply release_plugins.py bump locally and build_plugins.py --check. Leave publication to the owner.
- A wording change says what prompted it. Explain why copying the earlier method row can misstate coverage for a new policy.
- Shared skills stay general. Compare structured obligations without borrower or branch semantics. Keep the policy and examples in examples/prove-lending and tests.
- Both agents read the same file. Check both relocated clients and paired plugin deliveries. T5–T7.
- Captures on the site are real output. No simulated output or diagram. Use only observed output for any excerpt.
- The page that describes it is updated too. Update docs/phase.html and point to the example and its limits.

## 5. Goal

A complete matching source satisfies the registered target with zero new measurements and required exit 0. Adding reciprocal borrowing preserves the original credit and leaves exactly one untested obligation with exit 1. Measuring that obligation alone to support restores exit 0. An exact copy of the real lending trial retains its empty and unsupported gaps and required exit 1. Both offline deliveries demonstrate C1–C5 and the new scope comparison.

## 6. Design

| Capability | Component searches and inspected definitions | Decision |
|---|---|---|
| Registration and import | inherit evidence, trial facts, git grep trial_facts, check_challenge and _fault_bindings | Adapt phase.state and reuse its local method, kept-close and strict file checks. The existing copy instruction cannot bind a later trial |
| Compare obligations | challenge manifest, scope comparison, git grep _challenge_manifest, _challenge_validation and _validation_status | Reuse the validated manifest and verdict. Add typed comparison here. Component search scope_parameters describes Python parameters |
| Run an offline example | fixture lock, acceptance test, git grep generate, measure, exercise_promotion_lock and mixed_example | Reuse C1–C5 commands, example and lock. Provide a self-contained walkthrough without importing tests or .planning |
| Installed checks | installed parity, offline plugin, git grep installed_probes, _validation_probe and _promotion_probe | Adapt plugins.parity and tests/test_plugins.py installation pattern. Keep the base parity gate independent of GND |

### Selection and files

Use skills/phase/process-phase/references/trials.md as the normative home. In scripts/phase_tool.py under the same skill, extend check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes: list | None) -> list. Add _challenge_inheritance(folder: Path, *, phase: str, pin: str, local_pin: str | None, proposals: list | None) -> tuple[str, str] and _scope_match(source: dict | None, target: dict) -> str. Adapt _challenge_manifest(folder, trial, pin=None, *, proposals=None, details=None) to return the existing status and counts and expose validated data to an optional internal dictionary. Avoid a second verdict calculator. Reuse the C4 flat binding grammar with an exact inheritance_ prefix. Record searches and reuse decisions before adding governed modules.

Use the normal local method row and kept close in the new phase. Pin the raw SHA-256 of the target's inheritance.json as inheritance_<local-trial-id> in CONTEXT. Freeze the reviewed source and requested obligations before any focused measurement. Keep the normal separate fault_plan_<local-trial-id> binding for a new local measurement. Neither selection nor import runs saved code, writes files, creates a trial or changes a lock. An unbound report or dangling binding gets no credit. Omission of both preserves ordinary behavior. The method table names only local registrations. Ordinary unselected inheritance guidance remains available.

Use one prior source snapshot per import trial. Multiple methods can import independently. Copy the original C2–C4 evidence to the fixed directory inherited/<source-trial-id>/ inside the new trial. Keep original bytes and IDs. Validate the trial ID before constructing any path. Require real directories within the trial and refuse links, traversal and nested import chains. The source is a snapshot of a previously reviewed kept trial, never a foreign method registration. Check its phase, revision, plan and root hashes against the reviewed original when preparing the import. The checker validates the supplied bindings offline. It cannot authenticate a Git revision, authorship or an owner who replaces the external pin.

Illustrative inheritance.json. Replace angle brackets with actual lowercase hashes. revision is the full 40- or 64-digit source Git object ID. phase is a canonical numbered source phase. Require the source phase to precede the local phase in numeric phase order. A later phase may reuse a phase-local ID string.

    {"version":1,"trial":"EXP-002-trial","source":{"phase":"04","trial":"EXP-001-trial","revision":"<commit>","challenge_sha256":"<hex>","validation_sha256":"<hex>","plan_sha256":"<hex>"},"obligations":[{"id":"demo","rule_sha256":"<hex>","scope":{"desk":1},"required":["eligible"],"dependencies":{"model":"<hex>","generator":"<hex>","adapter":"<hex>","decisions":"<hex>","gnd":"<hex>"},"source_sha256":"<hex>"}]}

Each requested row is a C2 obligation plus source_sha256. For an ID present in the source, compute the canonical SHA-256 of the following object with the actual entire source descriptor and original C2 row. The source roots transitively bind the manifest, seed, cases, expectations, C3 adapter, subjects, variations, observations, reductions, controls and outcomes. For a new ID only, require JSON null for source_sha256. Compare every requested ID independently. A change to the measured subject, variant protocol or designated control set requires an explicit change to the reviewed descriptor. Represent a changed application or protocol by updating the relevant reviewed dependency or rule digest. A later checkout revision alone supplies no evidence of equivalence.

    {"source":{"phase":"04","trial":"EXP-001-trial","revision":"<commit>","challenge_sha256":"<hex>","validation_sha256":"<hex>","plan_sha256":"<hex>"},"obligation":{"id":"demo","rule_sha256":"<hex>","scope":{"desk":1},"required":["eligible"],"dependencies":{"model":"<hex>","generator":"<hex>","adapter":"<hex>","decisions":"<hex>","gnd":"<hex>"}}}

### Order and results

1. Preserve prior proof checks and the existing advisory or required setting. Resolve registered methods inside the configured local home. Check phase, kept close, answered result and unchanged conclusions. An invalid method, orphaned report, invalid binding or missing snapshot cannot earn credit. A malformed import fails required mode and is reported in advisory mode. Isolate unrelated methods.
2. Validate exact schemas, version, nonempty unique requested IDs and variants, strict UTF-8, finite JSON, raw hashes and trial links. Reject duplicate keys, unexpected fields, malformed digests, missing children and source row substitutions even if the outer pin is recomputed. Recheck the full prior challenge with its pinned plan and existing C2–C4 readers. Require complete linked roots for this format. Incomplete but well-formed measurements retain their verdict. Reject a source from the current phase. Never attach a proposal to the new trial for an inherited discrepancy.
3. Compare the current request to the bound source by ID. An unknown target scope always remains unknown. Otherwise an absent source row is untested. An unknown scope value (JSON null at any depth) in a matched pair is unknown and cannot establish equivalence. Otherwise compare rule, dependency map, required variant set and complete typed scope. Object key order is irrelevant. Scope arrays retain order. Keep booleans distinct from numbers. A differing dimension, addition or removal is changed. Report the affected obligation and differing fields. Do not interpret free text, infer subsets or expand an old claim. Malformed data is distinct from unknown.
4. A matching, adequately measured source row is covered. Coverage describes the scope of the measurement. Carry its product_defect if present. A matching inadequate source is untested. Preserve missing counts and reasons. Never use a different seed or remove source requirements to repair an inadequate measurement. Where the original report supplies only a joint verdict, conservatively apply it to matching obligations and expose that limitation.
5. A target may supply ordinary C2–C4 files in its own root for a focused measurement. Match the local manifest to the requested IDs it measures with exactly the same typed comparisons. Reject unrelated or conflicting local evidence. Keep the source classification visible. A valid new measurement can discharge a changed or untested row with known dimensions. Unknown scope needs clarification first. No local observation can turn an unrelated source defect into support. A prior defect on matching scope stays visible. Validate all supplied local reports and pins, including incomplete or orphaned files. Preserve C5 selection only for verified local reductions.
6. Emit the source revision and trial, sorted per-ID classifications (covered, changed, unknown, untested), changed dimensions, local outcomes, reused count over requested count, and remaining IDs. No caller-supplied score. Missing coverage, unknown scope or inadequate applicable measurement takes priority over product_defect. Any applicable defect then outranks supported. Required exits 0 only for full support with all prior gates satisfied. Advisory notes preserve prior exits. A recorded application answer of unknown retains its C4 meaning.

### Integration

Update references/discuss.md, references/trials.md and templates/PROVE.md to distinguish ordinary copying from verified local imports. Include upgrade and opt-out instructions. In examples/prove-lending/README.md supply the disposable installation and end-to-end commands. Provide a small local walkthrough driver if needed, with main() -> int in examples/prove-lending/walkthrough.py. Use only the explicitly supplied installed tool, public example and a fresh disposable project. Fail on an occupied destination. Keep an explicit review boundary before the initial demonstration lock. No automatic re-lock. Exercise the same path in T6. Avoid copying a checkout into the example. Preserve separate control inputs and answers and use existing GND 0.7.1 with synth at 391db8de. Prepare dependencies before going offline.

## 7. Decisions

| ID | Cost of alternatives | Delegated ruling (o), 2026-12-14 |
|---|---|---|
| D1 | Copying a foreign row loses local registration. Re-executing every source defeats reuse | Bind a checked snapshot to a new local trial. Keep ordinary unselected behavior |
| D2 | Free-text comparison or subset inference can silently extend coverage. Whole-phase invalidation discards matching obligations | Compare typed descriptors per ID with independent digest links and preserve joint measurement limits |
| D3 | Counting an unverified new policy changes required exit 1 to 0. Requiring a full repeat loses focused reuse | Preserve matching credit, measure just the new scope and retain verdict priority |
| D4 | A demonstration that prunes real gaps overstates support. Requiring GND for base parity breaks plain users | Demonstrate positive reuse on complete controls, real gaps on both seeds and offline installation separately |

## 8. Tests and verification selection

| ID | Cases and expected exits | Gate |
|---|---|---|
| T1 | tests/test_phase_trials.py resolves all 12 corpus rows. Exact required 0, scope or dependency change 1, new policy 1, focused follow-up 0. Verify each count and remaining ID | FOCUS |
| T2 | Same file. Mutate revision, trial, root, plan, manifest, row mapping and individual dependencies. Recompute outer pin independently. Swap source rows, use duplicate IDs, foreign method, wrong phase, open or dropped trial, stale close, bad encoding, nonfinite numbers, links, path escape, missing child or recursive import. Invalid evidence required 1 and advisory diagnostic | FOCUS |
| T3 | Same file. Multiple IDs, methods, identical trial names in distinct phases, reordered object keys and variants, lists, typed numbers, nested unknown, missing dimension, changed model or GND, absent new row and contradictory local evidence. Preserve unaffected results. All covered 0, outstanding or conflicting 1 | FOCUS |
| T4 | Same file. Complete, defective and inadequate sources and local trials. Withhold credit for gaps, missing observations, truncation and survivors. Preserve counts and defect priority. New unmeasured scope required 1. An unrelated local success cannot clear it | FOCUS |
| T5 | Same file and tests/test_phase_trial_rules.py. Advisory and required, legacy copying, plain, paid, native, mixed trials, C1–C5 including proposals, prior refusal and both sync clients. Preserve existing exits and reject orphan selections | FOCUS |
| T6 | tests/test_phase_trials.py or tests/test_plugins.py. Run the public recipe outside the repository with each copied installation. Include claim controls, both genuine seeds, transformations, 7/7 and 6/7, gaps, locked assertion 1 then 0 on unchanged bytes and altered fixture 1. Verify inherited lending gaps required 1. Record command, elapsed time and truncation. No network calls | EXAMPLE |
| T7 | tests/test_plugin_parity.py and devtools/plugin_parity.py. Both isolated providers reuse a complete matching obligation and refuse expanded or corrupted evidence. Mutate the comparison and row binding separately. Broken copies detected, intact parity and mutation tests exit 0 | PARITY, MUTATION |

Run tests first on beast-3. Use the pinned environment, one measurement per fresh registered trial, seeds 17 and 29, at most 50 cases and 30 seconds per seed within the combined example budget. Repeat checks by reading retained outputs. Keep the mandatory baseline and default two-hour ceiling. Keep base parity free of synthesis dependencies.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py -k 'paired or prove_lending' -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge or inheritance' -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_release_plugins.py tests/test_ci_local.py -k parity -q
    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    bash devtools/ci_local.sh parity

Refresh tests/fixtures/plugin-parity/cells.json and runner pins in devtools/ci_local.sh and devtools/release_plugins.py. Inspect devtools/plugin_inventory.json, both delivery maps and the relevant docs. Keep both transitional maps empty. Run strict changed index against 522f4c4d, staged and range checks, reach, coder, parity-base 378d6ef2 and release status. The full matrix and remaining historical suites run once at close.

## 9. Outside phase 6

No automatic trust decision, migration, lock change, remote fetch, GND change, external application, unbounded import chains, automatic approval of a real project's tests, publication or merge. Close review, full matrix, decision sweep, residuals and native replay limitation remain separate. Carry enforcement choice and evidence reuse limits to the question sweep.

## 10. Size

Estimate 200 reader lines, 170 example lines, 330 test lines, 65 parity lines and 100 documentation lines. Count regenerated files separately.

## 11. Approval instrument

Corpus first. Read phase-6-corpus/README.md and controls.json before answers.json. Author lifecycle and adversarial cases around the frozen meanings. No separate spec review. Require the phase diff review through agy Gemini 4 Neon High on dev-tools material only under the existing subscription. No added spending, helpers or controller.

dvt-verification {"driver":"codex","slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
- C2. These shared changes implement them. Generated copies repeat the same logic.
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index 4add1201..1d7b46fb 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -91,7 +91,7 @@ WORKFLOW = ".github/workflows/gates.yml"
 WORKFLOW_SHA256 = "9bf8acbae1f2d5d69d54e0e1227989efb127bc3b80922542e71a2ed169a18dc0"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "79f2bb9326fbf6e8ba6b773f91d9fbc101249f7ab16560139df51df3d186a368"
+CASE_SHA256 = "61d864adea5ab965e43995f11d2abe14c290ab9214131a65fa54dc19fff83f49"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap", "exposure"},
@@ -1181,10 +1181,43 @@ class Probes:
                 messages = [r["message"] for r in data["issues"]] if refusal else data["notes"]
                 require(any(m.startswith(f"challenge {trial} {status},") for m in messages),
                         "challenge validation: wrong score or priority")
+            if status == "supported":
+                self._inheritance_probe(context, original, trial, run, save, canonical_hash, frozen["obligations"][0], pin)
             outcomes.append(status)
         context.write_text(original)
         return outcomes
 
+    def _inheritance_probe(self, context, original, trial, run, save, canonical_hash, obligation, pin):
+        """Compare a complete snapshot with both an expanded scope and an altered link."""
+        folder = context.parents[3] / "trials" / trial
+        snapshot = folder / "inherited" / trial
+        snapshot.mkdir(parents=True)
+        for path in list(folder.iterdir()):
+            if path.is_file() and path.name not in ("inputs.json", "expectations.json", "controls.json"):
+                path.rename(snapshot / path.name)
+        source = dict(phase="03", trial=trial, revision="c" * 40, plan_sha256=pin,
+                      challenge_sha256=digest((snapshot / "challenge.json").read_bytes()),
+                      validation_sha256=digest((snapshot / "validation.json").read_bytes()))
+        link = canonical_hash(dict(source=source, obligation=obligation))
+        row = dict(obligation, source_sha256=link)
+        for request, outcome, code in ((row, "checkout=covered", 0),
+                                       (dict(row, scope={"desk": 2}), "checkout=changed", 1),
+                                       (dict(row, source_sha256="0" * 64), "invalid evidence", 1)):
+            root = save("inheritance.json", dict(version=1, trial=trial, source=source, obligations=[request]))
+            binding = f"inheritance_{trial}: {root}\nchallenge: required\ntrial_home:"
+            context.write_text(original.replace("trial_home:", binding))
+            try:
+                data = run("check", "--prove", "04", code=code)["data"]
+            except ValueError as exc:
+                raise ValueError(f"inheritance: {str(exc).splitlines()[0]}") from exc
+            messages = [r["message"] for r in data["issues"]] if code else data["notes"]
+            require(any(outcome in m for m in messages), "inheritance: missing " + outcome)
+        (folder / "inheritance.json").unlink()
+        for path in snapshot.iterdir():
+            path.rename(folder / path.name)
+        snapshot.rmdir()
+        snapshot.parent.rmdir()
+
     def _execution_probe(self, save, canonical_hash, frozen, key, value, challenge, trial, context, run):
         """A measured base case cannot cover a missing required variation."""
         digest = save("manifest.json", frozen)
diff --git a/examples/prove-lending/README.md b/examples/prove-lending/README.md
new file mode 100644
index 00000000..3ea12d76
--- /dev/null
+++ b/examples/prove-lending/README.md
@@ -0,0 +1,84 @@
+# Which desk can authorize a loan?
+
+A local patron number can identify different people at different desks.
+At time 10, desk 1 sees a grant for patron 7 from desk 2 at time 9.
+Should it lend the copy? The independent answer is **deny**. A subject
+that ignores the desk answers **allow**. This example turns that difference
+into a regression and checks what a later phase can reuse.
+
+## Prepare once
+
+Use Python 3.11 or newer, Git, and GND 0.7.1 with synth. Before going
+offline install the pin in CONTRIBUTING.md and copy the entire example and
+one built plugin to a disposable directory. From the dev-tools root run
+
+```sh
+uv tool install --python 3.11 "get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52"
+demo=$(mktemp -d)
+cp -R examples/prove-lending "$demo/example"
+cp -R plugins/dvtp plugins/dvtm "$demo/"
+cd "$demo"
+gnd --version
+```
+
+Disconnect from the network. Only the example, plugin, Python, Git and the
+installed GND executable on PATH are needed. The driver creates a new local
+Git project with a synthetic author and one snapshot commit. It refuses an
+occupied destination. No service, model, push or payment is involved.
+
+## Measure and inspect
+
+```sh
+provider=dvtp
+tool="$PWD/$provider/skills/process-phase/scripts/phase_tool.py"
+project="$PWD/lending-$provider"
+python3 -B example/walkthrough.py "$tool" "$project"
+```
+
+The driver registers two plain trials in phase 04, one each for seeds 17
+and 29. The local phase tool sees Git alone on PATH for these registrations.
+GND generates conforming and violating populations. The adapter also uses
+authored controls and separate decision keys. The shared budget is 50 cases
+and 30 seconds per seed. Keep the original baseline for real work.
+
+Inspect `trials/04` in the new project. Compare the paired controls, manifest,
+variation inputs, observations and reductions. Each run detects all seven
+designated faults. Withholding the cross-desk cases leaves ignore-branch
+undetected. The required proof check exits 1 because empty and unsupported
+variants remain uncovered. The driver checks this refusal. Both discrepancies
+reduce to the same facts but have different origins.
+
+Review `.planning/phases/04-example/04-TESTS.md`, the test and helper under
+`tests/acceptance/p04_replay` and `tests/fixtures/p04_replay/checkout.json`.
+Compare the proposal to the original seed 17 row and verify the decision.
+The test must fail only on the expected wrong answer. The same-desk
+contrast must allow the loan. See [the manual procedure](regression/README.md).
+
+## Approve only the disposable lock
+
+After reviewing the unchanged demonstration, explicitly authorize its first
+lock. This command is only for the project prepared above.
+
+```sh
+python3 -B example/walkthrough.py "$tool" "$project" --approve-demo
+```
+
+The driver checks the proposal again, locks the fixture, helper and test,
+runs the reference and proves an edit in a separate copy is refused.
+Phase 05 registers fresh local methods and imports the earlier snapshots
+without executing the subjects again. Inspect each `inheritance.json`
+and the phase 05 CONTEXT pins. Even an exact match leaves checkout untested
+because the source measurement was inadequate. Both driver invocations
+exit 0 when the expected successes and refusals occur. To check the other
+installation repeat both sections with `provider=dvtm` and its own project.
+
+## Upgrade an existing workflow
+
+Update the installed or synced reader and references together. Existing
+methods need no migration. Start in advisory mode and retain previous
+approvals. For verified reuse follow the installed `references/trials.md`.
+Bind each requested obligation to the original descriptor and its reviewed
+source. If a fully covered issuing-desk policy stays unchanged and a
+reciprocal policy is added, request both IDs. Reuse the first and measure
+only the second locally. Unknown dimensions need clarification. Switch to
+required mode only when the project elects to enforce all methods.
diff --git a/examples/prove-lending/walkthrough.py b/examples/prove-lending/walkthrough.py
new file mode 100644
index 00000000..e36dbe40
--- /dev/null
+++ b/examples/prove-lending/walkthrough.py
@@ -0,0 +1,198 @@
+"""Offline lending walkthrough. Use only with a fresh disposable project."""
+import argparse
+import hashlib
+import json
+import os
+from pathlib import Path
+import shutil
+import subprocess
+import sys
+import tempfile
+
+from experiment import measure, observe
+from generate import canonical, generate, save
+
+HERE = Path(__file__).resolve().parent
+HEADER = ("Goal", "Asset (hash)", "Metric before → after; items lost", "Inputs given (paths)",
+          "Tools allowed", "Instruction file (path, sha256)", "Model, effort", "Turns", "Wall",
+          "Spend", "Evidence folder", "Trial id")
+
+
+def digest(path):
+    return hashlib.sha256(path.read_bytes()).hexdigest()
+
+
+def require(condition, why):
+    if not condition:
+        raise ValueError(why)
+
+
+def table(*rows):
+    return "".join("| " + " | ".join(row) + " |\n" for row in (rows[0], ["---"] * len(rows[0]), *rows[1:]))
+
+
+def controls(folder, goal):
+    payloads = {name: dict(checkout=10, desk=1, local=7, events=[["grant", branch, 7, 9]])
+                for name, branch in (("same", 1), ("other", 2))}
+    inputs = save(folder / "inputs.json", canonical({k: canonical(v).decode() for k, v in payloads.items()}))
+    expected = save(folder / "expectations.json", canonical({"same": "allow", "other": "deny"}))
+    claim = dict(goal=goal, hypothesis="Only the issuing desk can grant membership", scope="Two desks",
+                 falsifier="A grant at the other desk authorizes checkout", limits="One available copy",
+                 controls=[dict(id=k, observed=observe(v, "reference")) for k, v in payloads.items()])
+    return save(folder / "controls.json", canonical(dict(version=1, trial=folder.name, claims=[claim],
+                                                       inputs_sha256=inputs, expectations_sha256=expected)))
+
+
+def inherit(folder, old, revision):
+    snapshot = folder / "inherited" / old.name
+    snapshot.mkdir(parents=True)
+    for path in old.iterdir():
+        if path.is_file():
+            shutil.copyfile(path, snapshot / path.name)
+    source = dict(phase="04", trial=old.name, revision=revision, challenge_sha256=digest(old / "challenge.json"),
+                  validation_sha256=digest(old / "validation.json"), plan_sha256=digest(old / "fault-plan.json"))
+    ob, = json.loads((old / "manifest.json").read_bytes())["obligations"]
+    link = hashlib.sha256(canonical(dict(source=source, obligation=ob))).hexdigest()
+    request = dict(version=1, trial=folder.name, source=source, obligations=[dict(ob, source_sha256=link)])
+    return save(folder / "inheritance.json", canonical(request))
+
+
+def demonstrate(work, run, revision=None):
+    nn = "05" if revision else "04"
+    phase = work / ".planning/phases" / (nn + "-example")
+    evidence = phase / (nn + "-EVIDENCE")
+    evidence.mkdir(parents=True)
+    context = phase / (nn + "-CONTEXT.md")
+    front = f"---\ntrial_home: trials/{nn}\nchallenge: required\n"
+    if not revision:
+        front += "challenge_replays: propose\nclaim_controls: required\n"
+    context.write_text(front + "---\n")
+    methods, bindings, goals = [], [], []
+    for index, seed in enumerate((17, 29), 1):
+        goal = f"G{index}"
+        trial = run("trial", "--phase", nn, "--new", "--question", f"Check branch membership for seed {seed}",
+                    "--asset", "lending", "--rerun", "See the lending walkthrough")["id"]
+        folder = work / "trials" / nn / trial
+        if revision:
+            old = sorted((work / "trials/04").glob("EXP-*"))[index - 1]
+            front += f"inheritance_{trial}: {inherit(folder, old, revision)}\n"
+        else:
+            bindings.append((goal, trial, controls(folder, goal)))
+            goals.append((goal, "Pivot: keep the wrong-desk regression"))
+            generate(HERE / "model.json", folder, seed=seed)
+            result = measure(folder, validate_faults=True)
+            print(f"seed {seed} seconds={result['seconds']} truncated={result['truncated']}")
+            require(not result["truncated"], "budget exhausted")
+            front += f"fault_plan_{trial}: {digest(folder / 'fault-plan.json')}\n"
+        run("trial", "--phase", nn, "--close", trial, "--result", "Incomplete coverage", "--disposition", "kept")
+        methods.append((goal, *(["none"] * 9), f"trials/{nn}", trial))
+    body = "---\nprove_format: 2\n---\n"
+    context.write_text(front + "---\n## Goals and targets\n" + table(("Goal id", "Verdict"), *goals))
+    if bindings:
+        body += "## 4. Validated oracle cases\n### Claim controls\n" + table(("Goal", "Trial id", "SHA256"), *bindings)
+    body += "## 5. Contract\n### Method record\n" + table(HEADER, *methods)
+    (evidence / "prove.md").write_text(body)
+    return check_proof(run, nn)
+
+
+def check_proof(run, nn):
+    result = run("check", "--prove", nn, code=1)
+    messages = [i["message"] for i in result["issues"]]
+    for message in messages:
+        print(message)
+    require(len(messages) == 2 and all(all(token in m for token in
+            ("inadequate_measurement", "7/7 detected", "withheld 6/7", "ignore-branch survived",
+             "empty", "unsupported", "checkout=untested" if nn == "05" else "2 mismatches"))
+            for m in messages), "unexpected verdict")
+    return [json.loads(n.removeprefix("replay proposal ")) for n in result.get("notes", [])
+            if n.startswith("replay proposal ")]
+
+
+def regression(work, selector):
+    result = subprocess.run([sys.executable, "-B", "tests/acceptance/p04_replay/test_checkout.py"],
+                            env=dict(os.environ, PYTHONPATH=str(work), CHECKOUT_SUBJECT=selector),
+                            cwd=work, capture_output=True, text=True)
+    print(selector, "exit", result.returncode)
+    if selector == "ignore-branch":
+        require(result.returncode == 1 and result.stderr.endswith("AssertionError: expected deny, observed allow\n"),
+                result.stderr)
+        print(result.stderr.splitlines()[-1])
+    else:
+        require(result.returncode == 0, result.stderr)
+
+
+def main() -> int:
+    parser = argparse.ArgumentParser(description=__doc__)
+    parser.add_argument("tool", type=Path)
+    parser.add_argument("project", type=Path)
+    parser.add_argument("--approve-demo", action="store_true")
+    args = parser.parse_args()
+    work, tool = args.project.absolute(), args.tool.resolve()
+    fixture = work / "tests/fixtures/p04_replay/checkout.json"
+    phase = work / ".planning/phases/04-example"
+
+    def git(*args):
+        return subprocess.check_output(["git", "-c", "core.hooksPath=" + os.devnull, *args],
+                                       cwd=work, text=True).strip()
+
+    with tempfile.TemporaryDirectory() as temp:
+        # Use plain trial registrations. Only generation needs the installed GND.
+        (Path(temp) / "git").symlink_to(shutil.which("git"))
+
+        def run(*args, code=0, root=work):
+            proc = subprocess.run([sys.executable, "-B", tool, "--root", root, "--format", "json", *args],
+                                  cwd=root, text=True, capture_output=True, env=dict(os.environ, PATH=temp))
+            require(proc.returncode == code, proc.stderr + proc.stdout)
+            return json.loads(proc.stdout)["data"]
+
+        if not args.approve_demo:
+            work.mkdir()
+            git("init", "-q", "-b", "main", "--template=")
+            planning = work / ".planning"
+            planning.mkdir()
+            (planning / "STATE.md").write_text("---\ncurrent_phase: 04\nphase_status: context_approved\n---\n")
+            (planning / "ROADMAP.md").write_text("## Phase 4: Example\n- **Slug:** example\n"
+                                                  "## Phase 5: Example\n- **Slug:** example\n")
+            (planning / "DECISIONS.md").write_text("# Decisions\n")
+            proposals = demonstrate(work, run)
+            chosen, = [p for p in proposals if p["seed"] == 17 and p["replay"]["transformations"]]
+            require(len(proposals) == 4 and chosen["replay"]["expected"] == "deny", "unexpected proposals")
+            fixture.parent.mkdir(parents=True)
+            save(fixture, canonical(chosen))
+            tests = work / "tests/acceptance/p04_replay"
+            tests.mkdir(parents=True)
+            for name in ("test_checkout.py", "p04_helpers.py"):
+                shutil.copyfile(HERE / "regression" / name, tests / name)
+            shutil.copyfile(HERE / "subjects.py", work / "subjects.py")
+            regression(work, "ignore-branch")
+            (phase / "04-TESTS.md").write_text("G1 checkout → test_checkout_replay. Expected deny, observed allow. "
+                                               "Same-desk control allows. No claim about empty or unsupported cases.\n")
+            git("add", ".planning", "trials/04", "tests", "subjects.py")
+            git("-c", "user.name=Example", "-c", "user.email=example@example.invalid",
+                "commit", "--no-gpg-sign", "-qm", "Retain the lending demonstration before approval")
+            print("Review the fixture, test, helper and trace before approving.")
+            return 0
+
+        require((work / ".git").is_dir() and not (phase / "04-TESTLOCK.json").exists()
+                and not git("status", "--porcelain"), "expected the unchanged prepared project")
+        revision = git("rev-parse", "HEAD")
+        proposals = check_proof(run, "04")
+        require(sum(canonical(p) == fixture.read_bytes() for p in proposals) == 1, "proposal differs")
+        with (phase / "04-TESTS.md").open("a") as stream:
+            stream.write("Initial disposable lock approved with --approve-demo.\n")
+        run("testlock", "--phase", "04", "--write", "--fixture", "tests/fixtures/p04_replay")
+        run("check", "--testlock", "04")
+        regression(work, "reference")
+        with tempfile.TemporaryDirectory() as altered:
+            copy = shutil.copytree(work, Path(altered) / "copy", ignore=shutil.ignore_patterns(".git"))
+            (copy / fixture.relative_to(work)).write_text("{}")
+            result = run("check", "--testlock", "04", code=1, root=copy)
+            require(any(i["message"] == "locked fixture modified" for i in result["issues"]), "missing refusal")
+            print("edited fixture exit 1")
+        run("check", "--testlock", "04")
+        demonstrate(work, run, revision)
+        return 0
+
+
+if __name__ == "__main__":
+    raise SystemExit(main())
diff --git a/skills/phase/process-phase/references/discuss.md b/skills/phase/process-phase/references/discuss.md
index 19f18a3a..1e43b0f9 100644
--- a/skills/phase/process-phase/references/discuss.md
+++ b/skills/phase/process-phase/references/discuss.md
@@ -103,6 +103,12 @@ Reuse the baseline on the frozen asset. Keep full replays and review rounds on
 `prove.md` outside the trial loop. Promote the positive and negative controls
 that held into Specify and TDD. A changed product contract needs an owner decision.
 
+When reusing a trial, record the earlier revision and the structured
+assumptions that still hold. A new policy can require a new obligation
+without changing an earlier one. Freeze the requested rows before focused
+measurement. Follow “Reusing scope from an earlier phase” in
+`references/trials.md` for a verified import into a new local registration.
+
 ## 6. Write the artifacts
 
 `NN-CONTEXT.md` (from `templates/CONTEXT.md`) must contain:
diff --git a/skills/phase/process-phase/references/trials.md b/skills/phase/process-phase/references/trials.md
index 244743f7..0ce940bc 100644
--- a/skills/phase/process-phase/references/trials.md
+++ b/skills/phase/process-phase/references/trials.md
@@ -221,6 +221,64 @@ Check the source and decision independently before copying the reviewed
 object into a fixture. Follow the regression procedure in specify.md.
 Proposals grant no approval and never edit a lock.
 
+## Reusing scope from an earlier phase
+
+Copying a method row cannot show whether a new rule was measured. For
+ordinary narrative inheritance keep the existing procedure. For verified
+reuse, use a fresh format 2 method with its own registration in the new
+phase. Never put a foreign trial ID in the local method table. Keep any
+local claim controls, conclusions, paid decisions and approval gates.
+
+1. Choose one reviewed, kept source trial per import. Verify its Git
+   revision, recorded plan pin and original results. Copy the original
+   challenge, execution and validation files and every linked input, sidecar,
+   subject and adapter intact to `inherited/<source-trial-id>/` within the
+   new trial. The name must be the original trial ID. Never follow links
+   or chain imports. Local IDs can recur across phases.
+2. Freeze `inheritance.json` in the new trial before any focused measurement.
+   Use version 1, the local `trial`, a `source` object and a nonempty
+   `obligations` array. Use the frozen challenge JSON rules above. In
+   `source` put the earlier canonical numbered `phase` (such as `"04"`),
+   original `trial`, full lowercase Git object ID `revision` (40 or 64 hex
+   digits), and raw SHA-256 digests `challenge_sha256`, `validation_sha256`
+   and `plan_sha256` of challenge.json, validation.json and fault-plan.json.
+3. Each requested row has the exact manifest obligation fields plus
+   `source_sha256`. For a matching ID, hash the canonical JSON object with
+   keys `source` (the entire source object) and `obligation` (the original
+   manifest row). For an ID absent in the original use JSON null. The
+   linked roots bind both the original observations and the control plan.
+   Change the rule or dependency digests when product behavior, transformations
+   or controls change. A revision alone cannot establish equivalence.
+4. In CONTEXT frontmatter set `inheritance_<local-trial-id>` to the raw
+   SHA-256 of inheritance.json. Use the flat quoting rules for fault plans.
+   To measure a new or changed obligation, put its ordinary challenge and
+   measurement files in the local trial root. Give the local fault plan its
+   own pin. Close the local trial as kept and run `check --prove NN`.
+   This command reads supplied data only. It cannot authenticate a source
+   revision or detect replacement of the trusted pins.
+
+The checker verifies registrations, roots, row links and the original
+measurement before comparing IDs. It reports the prior classification for
+each request, local verdict, reused fraction and remaining IDs.
+
+- **unknown** means a scope contains a null dimension. Clarify it first.
+- **untested** means no source row or an inadequate matching measurement.
+- **changed** names differences in the rule digest, dependencies, required
+  variant set or scope. Compare complete structured values. Object key order
+  is immaterial. Array order and JSON types matter.
+- **covered** means the matching scope was adequately measured. A defect
+  remains a defect. A joint measurement verdict applies conservatively to
+  each matching row.
+
+A valid focused measurement can discharge just the named obligations.
+Unrelated local rows and conflicts are invalid. Missing or inadequate
+evidence takes precedence over defects. Only full agreement earns support.
+Advisory mode reports problems without changing prior exits. Required mode
+refuses missing, invalid or unsupported methods. Only local reductions can
+supply local replay proposals. Without import files or bindings, existing
+challenge checks continue unchanged. Upgrade both the reader and instructions
+before selecting import checks. Earlier readers cannot enforce this format.
+
 ## Paired claim controls
 
 A lending check that always allows can look right on an active member.
diff --git a/skills/phase/process-phase/scripts/phase_tool.py b/skills/phase/process-phase/scripts/phase_tool.py
index cd0902a0..e12d0b84 100644
--- a/skills/phase/process-phase/scripts/phase_tool.py
+++ b/skills/phase/process-phase/scripts/phase_tool.py
@@ -2924,17 +2924,18 @@ def _validation_status(execution, pin, gaps):
     return _measurement_verdict(eligible and validation["adequate"], validation["product"])
 
 
-def _fault_bindings(front, trials):
+def _trial_bindings(front, trials, prefix):
     """Parse plain or quoted flat scalars and isolate conflicts to the named trial."""
     pins, invalid = {}, set()
+    marker = prefix + "EXP-" if prefix == "inheritance_" else prefix
     for line in front or []:
-        if not re.match(r"""^['"]?fault_plan_""", line):
+        if not re.match(r"""^['"]?""" + re.escape(marker), line):
             continue
         raw_key, separator, value = line.partition(":")
         key = raw_key.rstrip()
         if len(key) >= 2 and key[0] in ("'", '"') and key[0] == key[-1]:
             key = key[1:-1]
-        trial = key.removeprefix("fault_plan_")
+        trial = key.removeprefix(prefix)
         match = re.fullmatch(r"""\s*(['"]?)([a-f0-9]{64})\1(?:\s+#.*)?\s*""", value)
         if not separator or not match or trial not in trials or trial in pins or trial in invalid:
             invalid.add(trial)
@@ -2957,11 +2958,13 @@ def _replay_proposal(*, manifest: dict, execution: dict, variations: dict, reduc
                 replay=reduction)
 
 
+_EXECUTION_FILES = ("experiment.py", "subjects.py", "execution.json", "variations.json", "variation-inputs.json",
+                 "variation-expectations.json", "observations.json", "reductions.json")
+
+
 def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dict) -> dict:
     """Count both subjects, retaining each discrepancy even when measurement is incomplete."""
-    artifacts = ("experiment.py", "subjects.py", "execution.json", "variations.json", "variation-inputs.json",
-                 "variation-expectations.json", "observations.json", "reductions.json")
-    if not any((folder / n).exists() or (folder / n).is_symlink() for n in artifacts):
+    if not any((folder / n).exists() or (folder / n).is_symlink() for n in _EXECUTION_FILES):
         _execution_require(not _has_validation(folder))
         return dict(summary="0 executed")
     report = _control_file(folder, "execution.json")
@@ -3033,7 +3036,127 @@ def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dic
                 candidates=candidates, report=report, variations=variations)
 
 
-def _challenge_manifest(folder, trial, pin=None, *, proposals=None):
+def _obligations(rows):
+    """Validate the common requested and measured obligation schema."""
+    _execution_require(isinstance(rows, list) and rows)
+    result = {}
+    for row in rows:
+        _execution_fields(row, "id rule_sha256 scope dependencies required")
+        name, scope, deps, variants = (row[k] for k in ("id", "scope", "dependencies", "required"))
+        _execution_require(isinstance(name, str) and name.strip() and name not in result)
+        _execution_require(isinstance(scope, dict) and scope and all(k.strip() for k in scope))
+        _challenge_digest(scope)
+        _execution_fields(deps, "model generator adapter decisions gnd")
+        _execution_require(all(isinstance(v, str) and re.fullmatch("[0-9a-f]{64}", v)
+                               for v in [row["rule_sha256"], *deps.values()]))
+        _execution_require(isinstance(variants, list) and variants
+                           and all(isinstance(v, str) and v.strip() for v in variants)
+                           and len(set(variants)) == len(variants))
+        result[name] = row
+    return result
+
+
+def _scope_changes(source, target):
+    fields = [] if source["rule_sha256"] == target["rule_sha256"] else ["rule_sha256"]
+    if set(source["required"]) != set(target["required"]):
+        fields.append("required")
+    for group in ("dependencies", "scope"):
+        old, new = source[group], target[group]
+        for key in sorted(old.keys() | new.keys()):
+            if key not in old or key not in new or _challenge_digest(old[key]) != _challenge_digest(new[key]):
+                fields.append(f"{group}.{key}")
+    return fields
+
+
+def _unknown_dimension(value):
+    if isinstance(value, dict):
+        return any(map(_unknown_dimension, value.values()))
+    if isinstance(value, list):
+        return any(map(_unknown_dimension, value))
+    return value is None
+
+
+def _scope_match(source: dict | None, target: dict) -> str:
+    if _unknown_dimension(target["scope"]):
+        return "unknown"
+    if source is None:
+        return "untested"
+    if _unknown_dimension(source["scope"]):
+        return "unknown"
+    if _scope_changes(source, target):
+        return "changed"
+    return "covered"
+
+
+def _has_import(folder):
+    return any((folder / name).exists() or (folder / name).is_symlink()
+               for name in ("inheritance.json", "inherited"))
+
+
+def _challenge_inheritance(folder: Path, *, phase: str, pin: str, local_pin: str | None,
+                           proposals: list | None) -> tuple[str, str]:
+    """Rejudge a pinned prior snapshot and any focused local measurement separately."""
+    report = _control_file(folder, "inheritance.json", pin)
+    _execution_fields(report, "version trial source obligations")
+    _execution_require(type(report["version"]) is int and report["version"] == 1 and report["trial"] == folder.name)
+    meta = report["source"]
+    _execution_fields(meta, "phase trial revision challenge_sha256 validation_sha256 plan_sha256")
+    previous, trial = meta["phase"], meta["trial"]
+    _execution_require(isinstance(previous, str) and re.fullmatch(PHASE_ID, previous)
+                       and norm_phase(previous) == previous and phase_key(previous) < phase_key(phase))
+    _execution_require(TRIAL_ID.fullmatch(trial) and re.fullmatch(r"[a-f0-9]{40}(?:[a-f0-9]{24})?", meta["revision"]))
+    home = folder / "inherited"
+    _execution_require(trial_directory(folder, "inherited") and trial_directory(home, trial))
+    snapshot = home / trial
+    _execution_require(not _has_import(snapshot))
+    for name in ("challenge", "validation", "plan"):
+        _execution_source(snapshot, "fault-plan.json" if name == "plan" else name + ".json", meta[name + "_sha256"])
+    prior = {}
+    status, counts = _challenge_manifest(snapshot, trial, meta["plan_sha256"], details=prior)
+    rows = report["obligations"]
+    _execution_require(isinstance(rows, list))
+    for row in rows:
+        _execution_fields(row, "id rule_sha256 scope dependencies required source_sha256")
+        old = prior.get(row["id"])
+        expected = _challenge_digest(dict(source=meta, obligation=old)) if old else None
+        _execution_require(row["source_sha256"] == expected)
+    requested = _obligations([{k: v for k, v in row.items() if k != "source_sha256"} for row in rows])
+
+    local, local_status, local_counts = {}, None, ""
+    artifacts = ("challenge.json", "manifest.json", "challenge-inputs.json", "challenge-expectations.json",
+                 "challenge-model.json", "conforming.json", "violating.json", "conforming.meta.json",
+                 "violating.meta.json", *_EXECUTION_FILES, *_VALIDATION_FILES)
+    if local_pin or any((folder / name).exists() or (folder / name).is_symlink() for name in artifacts):
+        local_status, local_counts = _challenge_manifest(folder, folder.name, local_pin, proposals=proposals,
+                                                          details=local)
+        for name, observed in local.items():
+            _execution_require(name in requested and _scope_match(observed, requested[name]) == "covered")
+
+    summary = [f"source {previous}/{trial} revision {meta['revision']} {status} ({counts})"]
+    if local_status:
+        summary.append(f"local={local_status} ({local_counts})")
+    reused, remaining = 0, []
+    for name, target in sorted(requested.items()):
+        old = prior.get(name)
+        kind = _scope_match(old, target)
+        if kind == "covered" and status == "inadequate_measurement":
+            kind = "untested"
+        label = f"{name}={kind}"
+        if kind == "changed":
+            label += " (" + ", ".join(_scope_changes(old, target)) + ")"
+        summary.append(label)
+        if kind == "covered":
+            reused += 1
+        elif name not in local:
+            remaining.append(name)
+        if name in local and local_status == "inadequate_measurement":
+            remaining.append(name)
+    summary.extend([f"reused={reused}/{len(requested)}", "remaining=" + (",".join(remaining) or "none")])
+    defect = local_status == "product_defect" or (reused and status == "product_defect")
+    return _measurement_verdict(not remaining, defect), ", ".join(summary)
+
+
+def _challenge_manifest(folder, trial, pin=None, *, proposals=None, details=None):
     """Validate the frozen projection. No application or generator runs during prove."""
     def require(condition):
         if not condition:
@@ -3061,20 +3184,8 @@ def _challenge_manifest(folder, trial, pin=None, *, proposals=None):
     require(type(seed) is int and seed >= 0)
     for key in ("obligations", "cases", "uncovered"):
         require(isinstance(manifest[key], list))
-    obligations, required = {}, set()
-    for ob in manifest["obligations"]:
-        fields(ob, "id rule_sha256 scope dependencies required")
-        ident, variants, deps = ob["id"], ob["required"], ob["dependencies"]
-        require(name(ident) and ident not in obligations and digest(ob["rule_sha256"]))
-        require(isinstance(ob["scope"], dict) and ob["scope"] and all(map(name, ob["scope"])))
-        _challenge_digest(ob["scope"])
-        fields(deps, "model generator adapter decisions gnd")
-        require(all(map(digest, deps.values())))
-        require(isinstance(variants, list) and variants and all(map(name, variants)))
-        require(len(set(variants)) == len(variants))
-        obligations[ident] = ob
-        required.update((ident, v) for v in variants)
-    require(obligations)
+    obligations = _obligations(manifest["obligations"])
+    required = {(name, v) for name, ob in obligations.items() for v in ob["required"]}
     seen, covered, generated = set(), set(), set()
     for case in manifest["cases"]:
         require(isinstance(case, dict))
@@ -3136,6 +3247,8 @@ def _challenge_manifest(folder, trial, pin=None, *, proposals=None):
         proposals.extend(_replay_proposal(manifest=manifest, execution=execution["report"],
                                           variations=execution["variations"], reduction=row)
                          for _, row in sorted(execution.get("candidates", {}).items()))
+    if details is not None:
+        details.update(obligations)
     return status, counts
 
 
@@ -3176,7 +3289,10 @@ def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes:
     if mode == "required" and (not home or not methods or len(inside) != len(methods)):
         messages.append("challenge needs a registered method inside the trial home")
     trials = {row["trial"] for row in facts.get("method_trial", []) if row["method"] in inside}
-    pins, invalid = _fault_bindings(front, trials)
+    imports, bad_imports = _trial_bindings(front, trials, "inheritance_")
+    if bad_imports:
+        messages.append("challenge invalid evidence for inheritance bindings")
+    pins, invalid = _trial_bindings(front, trials, "fault_plan_")
     if invalid:
         messages.append("challenge invalid evidence for fault plan bindings")
     if home:
@@ -3184,12 +3300,13 @@ def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes:
             required = ("trial", "trial_folder", "closed_trial", "closable_trial", "kept_trial",
                         "answered_trial", "unchanged_conclusions")
             if not TRIAL_ID.fullmatch(trial) or not trial_directory(home, trial):
-                if mode == "required":
+                if mode == "required" or trial in imports:
                     messages.append("challenge needs a phase-local trial directory")
                 continue
             folder = home / trial
+            importing = trial in imports or trial in bad_imports or _has_import(folder)
             report = folder / "challenge.json"
-            if (not report.exists() and not report.is_symlink() and mode == "advisory"
+            if (not importing and not report.exists() and not report.is_symlink() and mode == "advisory"
                     and trial not in pins and not _has_validation(folder)):
                 continue
             if not all({"trial": trial} in facts.get(key, []) for key in required):
@@ -3197,7 +3314,12 @@ def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes:
                 continue
             try:
                 proposals = [] if replay_settings and notes is not None and trial not in invalid else None
-                status, counts = _challenge_manifest(folder, trial, pins.get(trial), proposals=proposals)
+                if importing:
+                    _execution_require(trial not in invalid and trial in imports)
+                    status, counts = _challenge_inheritance(folder, phase=nn, pin=imports[trial],
+                                                            local_pin=pins.get(trial), proposals=proposals)
+                else:
+                    status, counts = _challenge_manifest(folder, trial, pins.get(trial), proposals=proposals)
             except (OSError, ValueError, TypeError, KeyError, RecursionError):
                 messages.append(f"challenge {trial} missing or invalid evidence")
             else:
@@ -3260,7 +3382,8 @@ def check_prove(pl: Planning, nn: str, notes=None) -> list:
         issues.append(issue(rel(pl.root, path), 0, "prove", "claim_controls needs required and prove_format: 2"))
         return issues
     if version != "2" and ("challenge" in parse_frontmatter(context_text)
-                           or _replay_settings(split_frontmatter(context_text)[0])):
+                           or _replay_settings(split_frontmatter(context_text)[0])
+                           or _trial_bindings(split_frontmatter(context_text)[0], set(), "inheritance_")[1]):
         issues.extend(check_challenge(pl, nn, [], facts={}, notes=notes))
     if version == "2":
         methods = [cells for _, cells in tables[0][1:]] if tables and tables[0][0][1] == expected else []
diff --git a/skills/phase/process-phase/templates/PROVE.md b/skills/phase/process-phase/templates/PROVE.md
index 49b5df1f..6aadfe4c 100644
--- a/skills/phase/process-phase/templates/PROVE.md
+++ b/skills/phase/process-phase/templates/PROVE.md
@@ -45,6 +45,11 @@ Check the replay against the independent expectation. Trace the selected
 fixture to its acceptance test in NN-TESTS.md before approval. Follow
 references/specify.md for review and lock order. -->
 
+<!-- Verified inheritance uses a new local method row instead of copying
+the source trial ID. Record the original revision, the per-obligation links,
+changed dimensions, local results and remaining work. See references/trials.md.
+The copy instruction below applies only to ordinary narrative inheritance. -->
+
 <!-- For measurement validation, cite fault-plan.json and validation.json.
 Report designated detections, individual survivors, missing observations,
 withheld controls and reference and candidate mismatches separately. -->
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index 03f62b0f..8839acd3 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -1193,7 +1193,7 @@ def test_fault_budget(tmp_path, monkeypatch, key):
     assert len(json.loads((tmp_path / "fault-observations.json").read_text())["rows"]) <= 6
 
 
-def fault_fixture(project, case):
+def fault_fixture(project, case, *, obligation=None, scope=None):
     repo, run = project
     trial = register(run, plain=True)
     folder = repo / "trials/04" / trial
@@ -1207,9 +1207,9 @@ def fault_fixture(project, case):
         return hashlib.sha256(raw).hexdigest()
 
     deps = dict.fromkeys(("model", "generator", "adapter", "decisions", "gnd"), "a" * 64)
-    ob = dict(id="demo", rule_sha256="b" * 64, dependencies=deps, scope={"desk": 1}, required=["eligible"])
+    ob = obligation or dict(id="demo", rule_sha256="b" * 64, dependencies=deps, scope=scope or {"desk": 1}, required=["eligible"])
     item = dict(local=1)
-    row = dict(obligation="demo", variant="eligible", origin="authored", input_sha256=save(None, item))
+    row = dict(obligation=ob["id"], variant="eligible", origin="authored", input_sha256=save(None, item))
     source = save(None, dict(**row, seed=17, dependencies=deps))
     manifest = dict(version=1, seed=17, cases=[dict(**row, id=source)], obligations=[ob], uncovered=[])
     digest = save("manifest.json", manifest)
@@ -1691,3 +1691,260 @@ def test_promotion_guidance():
         template = root / "templates/PROVE.md"
         text = template.read_text()
         assert "references/trials.md" in text and "references/specify.md" in text, template
+
+
+INHERIT = ROOT / ".planning/milestones/prove-experiments/notes/phase-6-corpus"
+
+
+def inheritance_fixture(project, *, case="ok", local=None, scope=None):
+    repo, run = project
+    source, pin = fault_fixture(project, case, scope=scope)
+    home = repo / "trials/04"
+    old = home / source
+    ob, = json.loads((old / "manifest.json").read_bytes())["obligations"]
+    extra = dict(ob, id="reciprocal", scope={"desk": 2})
+    if local:
+        trial, local_pin = fault_fixture(project, local, obligation=extra)
+        folder = home / trial
+        snapshot = folder / "inherited" / source
+        shutil.copytree(old, snapshot)
+    else:
+        trial, local_pin, folder = source, None, old
+        snapshot = folder / "inherited" / source
+        snapshot.mkdir(parents=True)
+        for p in list(folder.iterdir()):
+            if p.is_file():
+                p.rename(snapshot / p.name)
+    meta = dict(phase="03", revision="c" * 40, trial=source, plan_sha256=pin)
+    for name in ("challenge", "validation"):
+        meta[name + "_sha256"] = hashlib.sha256((snapshot / (name + ".json")).read_bytes()).hexdigest()
+    row = dict(ob, source_sha256=promotion_hash(dict(source=meta, obligation=ob)))
+    report = dict(version=1, trial=trial, source=meta, obligations=[row])
+    return folder, snapshot, report, local_pin
+
+
+def bind_inheritance(repo, folder, report, local_pin=None, mode="required"):
+    raw = json.dumps(report).encode()
+    (folder / "inheritance.json").write_bytes(raw)
+    ctx = fault_context(repo, folder.name, local_pin, mode)
+    binding = f"inheritance_{folder.name}: {hashlib.sha256(raw).hexdigest()}"
+    ctx.write_text(ctx.read_text().replace("trial_home:", binding + "\ntrial_home:"))
+    return ctx
+
+
+def inheritance_result(run, code):
+    data = run("check", "--prove", "04", plain=True, code=code)["data"]
+    messages = data.get("notes", []) + [r["message"] for r in data.get("issues", [])]
+    return "\n".join(messages)
+
+
+@pytest.mark.parametrize("control", json.loads((INHERIT / "controls.json").read_bytes()), ids=lambda c: c["case"])
+def test_inheritance_corpus(project, control):
+    repo, run = project
+    answer = json.loads((INHERIT / "answers.json").read_bytes())[control["case"]]
+    folder, _, report, pin = inheritance_fixture(project, local="ok" if "local" in control else None)
+    row, = report["obligations"]
+    if "change" in control:
+        key = control["change"]
+        (row if key == "rule_sha256" else row["dependencies"])[key] = "d" * 64
+    for field in ("scope", "required"):
+        if field in control:
+            row[field] = control[field]
+    if "add" in control:
+        report["obligations"].append(dict(row, **control["add"], source_sha256=None))
+    for mode in ("required", "advisory"):
+        bind_inheritance(repo, folder, report, pin, mode)
+        summary = inheritance_result(run, answer["exit"] if mode == "required" else 0)
+        for name, status in answer["prior"].items():
+            assert f"{name}={status}" in summary
+        assert "remaining=" + (",".join(answer["remaining"]) or "none") in summary
+        assert ("inadequate_measurement" if answer["exit"] else "supported") in summary
+        assert "reused=" + str(list(answer["prior"].values()).count("covered")) + "/" + str(len(answer["prior"])) in summary
+        assert report["source"]["revision"] in summary
+        if "change" in control:
+            assert control["change"] in summary
+        if "local" in control:
+            assert "local=supported" in summary
+
+
+@pytest.mark.parametrize("case", [
+    "revision", "trial", "phase", "future", "root", "plan", "manifest", "row", "swap", "duplicate",
+    "foreign", "dropped", "open", "stale close", "encoding", "nan", "link", "parent", "escape", "missing",
+    "recursive", "unbound", "dangling", "unrelated", "orphan", "extra", "duplicate pin", "bad pin", "no row",
+    "stale pin", "empty", "version", "duplicate key", "source id", "new digest", "local link",
+])
+def test_inheritance_invalid(project, case):
+    repo, run = project
+    folder, snap, report, pin = inheritance_fixture(project, local="ok" if case == "unrelated" else None)
+    meta, rows = report["source"], report["obligations"]
+    if case in ("revision", "phase", "future", "root", "plan", "escape", "source id"):
+        field, value = {"revision": ("revision", "d" * 40), "phase": ("phase", "04"), "future": ("phase", "11"),
+                        "root": ("validation_sha256", "0" * 64), "plan": ("plan_sha256", "0" * 64),
+                        "escape": ("trial", "../" + snap.name), "source id": ("trial", "EXP-999-trial")}[case]
+        meta[field] = value
+        if case != "revision":
+            ob, = json.loads((snap / "manifest.json").read_bytes())["obligations"]
+            rows[0]["source_sha256"] = promotion_hash(dict(source=meta, obligation=ob))
+    if case == "trial":
+        report["trial"] = "EXP-900-other"
+    if case == "manifest":
+        (snap / "manifest.json").write_text("{}")
+    if case == "row":
+        rows[0]["source_sha256"] = "1" * 64
+    if case == "no row":
+        rows[0]["source_sha256"] = None
+    if case == "swap":
+        rows.append(dict(rows[0], id="another"))
+        rows[0]["source_sha256"] = None
+    if case == "new digest":
+        rows.append(dict(rows[0], id="new"))
+    if case == "duplicate":
+        rows.append(rows[0])
+    if case == "empty":
+        rows.clear()
+    if case == "version":
+        report["version"] = True
+    if case == "extra":
+        report["status"] = "supported"
+    if case == "foreign":
+        method(repo, "EXP-999-trial")
+    if case in ("open", "dropped", "stale close"):
+        log = folder.parent / "trials.jsonl"
+        item = json.loads(log.read_bytes())
+        if case == "open":
+            del item["close"]
+        elif case == "dropped":
+            item["close"]["disposition"] = "dropped"
+        else:
+            item["close"]["result"] = "edited"
+        log.write_text(json.dumps(item) + "\n")
+    if case in ("link", "parent"):
+        path = snap.parent if case == "parent" else snap / "observations.json"
+        path.symlink_to(path.rename(repo / "outside"))
+    if case == "missing":
+        (snap / "reductions.json").unlink()
+    if case == "recursive":
+        (snap / "inheritance.json").write_text("{}")
+    if case == "orphan":
+        (folder / "observations.json").write_text("{}")
+    if case == "nan":
+        rows[0]["scope"]["desk"] = float("nan")
+    ctx = bind_inheritance(repo, folder, report, pin)
+    path = folder / "inheritance.json"
+    if case in ("encoding", "duplicate key"):
+        raw = path.read_bytes()
+        new = b"\xff" if case == "encoding" else b'{"version":1,' + raw[1:]
+        ctx.write_text(ctx.read_text().replace(hashlib.sha256(raw).hexdigest(), hashlib.sha256(new).hexdigest()))
+        path.write_bytes(new)
+    if case == "local link":
+        path.symlink_to(path.rename(repo / "outside"))
+    if case == "stale pin":
+        path.write_bytes(path.read_bytes() + b"\n")
+    if case == "dangling":
+        path.unlink()
+    if case == "unbound":
+        ctx = fault_context(repo, folder.name, None)
+    if case in ("duplicate pin", "bad pin"):
+        line = next(x for x in ctx.read_text().splitlines() if x.startswith("inheritance_"))
+        ctx.write_text(ctx.read_text().replace(line, line + "\n" + line if case == "duplicate pin" else line[:-2]))
+    for mode in ("required", "advisory"):
+        ctx.write_text(ctx.read_text().replace("challenge: required", "challenge: " + mode))
+        message = inheritance_result(run, int(mode == "required"))
+        assert "challenge" in message and "demo=covered" not in message
+
+
+@pytest.mark.parametrize("case", ["ok", "defect", "gap", "missing", "truncated", "survives", "reference",
+                                   "codex", "claude", "prior", "mixed", "nested", "model", "gnd", "array"])
+def test_inheritance_verdict(project, case, monkeypatch):
+    repo, run = project
+    if case in ("codex", "claude"):
+        from test_sync import mixed_example
+        skills = mixed_example(repo, "phase", case)
+        monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
+    folder, _, report, pin = inheritance_fixture(project, case=case)
+    row = report["obligations"][0]
+    if case in ("model", "gnd"):
+        row["dependencies"][case] = "9" * 64
+    if case in ("nested", "array"):
+        row["scope"]["desk"] = [{"id": None if case == "nested" else 1}]
+    ctx = bind_inheritance(repo, folder, report, pin)
+    if case == "mixed":
+        proof = ctx.parent / "04-EVIDENCE/prove.md"
+        first = proof.read_text().splitlines()[-1]
+        second = register(run, plain=True)
+        method(repo, second)
+        proof.write_text(proof.read_text() + first.replace("G1", "G2") + "\n")
+    setting = "claim_controls: required\n" if case == "prior" else ""
+    ctx.write_text(ctx.read_text().replace("trial_home:", setting + "challenge_replays: propose\ntrial_home:"))
+    message = inheritance_result(run, int(case not in ("ok", "codex", "claude")))
+    if case in ("ok", "codex", "claude", "prior", "mixed", "defect"):
+        assert "demo=covered" in message
+        assert ("product_defect" if case == "defect" else "supported") in message
+    else:
+        kind = "changed" if case in ("model", "gnd", "array") else "unknown" if case == "nested" else "untested"
+        assert f"demo={kind}" in message and "inadequate_measurement" in message
+    assert "replay proposal " not in message
+
+
+@pytest.mark.parametrize("source, local, status", [
+    ("ok", "defect", "product_defect"), ("defect", "ok", "product_defect"),
+    ("defect", "gap", "inadequate_measurement"), ("ok", "truncated", "inadequate_measurement"),
+])
+def test_inheritance_priority(project, source, local, status):
+    repo, run = project
+    folder, _, report, pin = inheritance_fixture(project, case=source, local=local)
+    row = report["obligations"][0]
+    report["obligations"].append(dict(row, id="reciprocal", scope={"desk": 2}, source_sha256=None))
+    bind_inheritance(repo, folder, report, pin)
+    result = inheritance_result(run, 1)
+    assert f"challenge {folder.name} {status}," in result
+    assert "demo=covered" in result and "reciprocal=untested" in result
+
+
+@pytest.mark.parametrize("setting", ["inheritance_notes: previous result", "inheritance_policy: unchanged"])
+def test_inheritance_absent(project, setting):
+    repo, run = project
+    trial, pin = fault_fixture(project, "ok")
+    context = fault_context(repo, trial, pin)
+    context.write_text(context.read_text().replace("trial_home:", setting + "\ntrial_home:"))
+    assert " supported," in inheritance_result(run, 0)
+
+
+@pytest.mark.parametrize("case", ["ordered", "missing", "array", "source null", "same revision",
+                                   "local conflict", "quoted", "unbound local"])
+def test_inheritance_dimensions(project, case):
+    scope = {"desk": 1, "members": ["a", "b"]}
+    if case == "source null":
+        scope["desk"] = None
+    local = "ok" if case in ("local conflict", "unbound local") else None
+    repo, run = project
+    folder, _, report, pin = inheritance_fixture(project, local=local, scope=scope)
+    row, = report["obligations"]
+    row["scope"] = {"members": ["a", "b"], "desk": 1}
+    if case == "array":
+        row["scope"]["members"].reverse()
+    if case == "missing":
+        del row["scope"]["desk"]
+    if case == "same revision":
+        report["source"]["revision"] = "a" * 64
+        original = {k: v for k, v in row.items() if k != "source_sha256"}
+        row["source_sha256"] = promotion_hash(dict(source=report["source"], obligation=original))
+    if local:
+        report["obligations"].append(dict(row, id="reciprocal", source_sha256=None,
+                                          scope={"desk": 1 if case == "local conflict" else 2}))
+    ctx = bind_inheritance(repo, folder, report, None if case == "unbound local" else pin)
+    if case == "quoted":
+        key = "inheritance_" + folder.name
+        ctx.write_text(ctx.read_text().replace(key + ":", f'"{key}" :').replace("\ntrial_home:", " # approved\ntrial_home:"))
+    ok = case in ("ordered", "same revision", "quoted")
+    result = inheritance_result(run, int(not ok))
+    if ok:
+        assert "demo=covered" in result
+    elif case == "local conflict":
+        assert "invalid evidence" in result
+    elif case == "unbound local":
+        assert "inadequate_measurement" in result and "remaining=reciprocal" in result
+    elif case == "source null":
+        assert "demo=unknown" in result
+    else:
+        assert "demo=changed" in result and "scope." in result
diff --git a/tests/test_plugin_parity.py b/tests/test_plugin_parity.py
index 801394b5..9293d4bb 100644
--- a/tests/test_plugin_parity.py
+++ b/tests/test_plugin_parity.py
@@ -746,7 +746,9 @@ def test_parity_challenge_validation(repo, provider, anchor):
     script.write_text(text.replace(anchor, "if False:"))
     rebuild(repo)
     done = run_probe(repo, "phase_tool", provider)
-    assert done.returncode == 1 and "challenge" in done.stderr
+    # The expanded inheritance case reaches the shared priority rule first.
+    diagnostic = "inheritance: python expected exit 1" if "validation priority" in anchor else "challenge"
+    assert done.returncode == 1 and diagnostic in done.stderr, done.stderr
 
 
 @pytest.mark.parametrize("provider", SIDES)
@@ -762,3 +764,18 @@ def test_parity_challenge_promotion(repo, provider, anchor, change):
     rebuild(repo)
     done = run_probe(repo, "phase_tool", provider)
     assert done.returncode == 1 and "promotion" in done.stderr
+
+
+@pytest.mark.parametrize("provider", SIDES)
+@pytest.mark.parametrize("anchor, change", [
+    ('if _scope_changes(source, target):', 'if False:'),
+    ('_execution_require(row["source_sha256"] == expected)', 'pass'),
+])
+def test_parity_inheritance(repo, provider, anchor, change):
+    script = repo / "skills/phase/process-phase/scripts/phase_tool.py"
+    text = script.read_text()
+    assert text.count(anchor) == 1
+    script.write_text(text.replace(anchor, change))
+    rebuild(repo)
+    done = run_probe(repo, "phase_tool", provider)
+    assert done.returncode == 1 and "inheritance" in done.stderr, done.stderr
diff --git a/tests/test_plugins.py b/tests/test_plugins.py
index 5c4895f5..b3525cb5 100644
--- a/tests/test_plugins.py
+++ b/tests/test_plugins.py
@@ -1105,7 +1105,7 @@ def test_paired_catalog(installed, side):
               if path.is_file() and "__pycache__" not in path.parts}
     assert assets == paths
     inventory = json.loads((ROOT / INVENTORY).read_bytes())
-    assert len(inventory["shared"]) == 179 and len(inventory["executable"]) == 7
+    assert len(inventory["shared"]) == 180 and len(inventory["executable"]) == 7
     assert inventory["transitional"] == {"dvtp": {}, "dvtm": {}}
     assert sorted(inventory["shared"]) == sorted(paths.keys() - {MANIFEST})
     assert len(list((package / "agents").glob("*.md"))) == 5
@@ -1147,12 +1147,15 @@ def test_paired_invocation(installed, side):
         path = PHASE.replace("process-phase", entry)
         data = (plugin / path).read_bytes()
         original = guarded_file(f"plugins/{origin}/{PHASE}")
-        _, original_header, protocol = build_plugins.skill_parts(original, origin, PHASE)
+        _, original_header, _ = build_plugins.skill_parts(original, origin, PHASE)
         fields, header, body = build_plugins.skill_parts(data, side, path)
         assert header == original_header.replace(b"name: process-phase\n", f"name: {entry}\n".encode(), 1)
-        if origin == "dvtm":
-            protocol = protocol.replace(b"process-phase PHASE MILESTONE", b"process-milestone-phase PHASE MILESTONE")
-        assert body.endswith(protocol)
+        # test_paired_first_transition checks the migration. Later protocol edits
+        # are part of the reviewed milestone baseline, including the routing guard.
+        baseline = subprocess.check_output(["git", "--no-replace-objects", "cat-file", "blob",
+                                            f"378d6ef2c65a084f0ba29c4567e9121f95cb23eb:plugins/{side}/{path}"],
+                                           cwd=ROOT)
+        assert body == build_plugins.skill_parts(baseline, side, path)[2]
         assert ("allowed-tools" in fields) == (origin == "dvtp")
         policy = plugin / POLICY.replace("process-phase", entry)
         assert (not policy.exists() or build_plugins.implicit_invocation(policy.read_bytes())) == (origin == "dvtm")
@@ -1433,3 +1436,43 @@ def test_verified_native_guidance(installed, side):
     offline = issue.split("## Local issue export")[1].split("## What the issue is")[0]
     assert "verification" in offline and "approval" in offline and "gh " not in offline
     assert "ROADMAP" in issue and "start-milestone" in issue and "explicit approval for that" in issue
+
+
+@pytest.mark.parametrize("provider", ["dvtm", "dvtp"])
+def test_prove_lending(installed, provider):
+    assert shutil.which("gnd"), "preinstall the pinned GND synth extra"
+    plugin, project = installed(provider)
+    example = project.parent / "public example"
+    shutil.copytree(ROOT / "examples/prove-lending", example)
+    tool = plugin / "skills/process-phase/scripts/phase_tool.py"
+    work = project / "walkthrough"
+    command = [sys.executable, "-B", example / "walkthrough.py", tool, work]
+
+    def invoke(*args, code=0):
+        result = subprocess.run([*command, *args], cwd=project, capture_output=True, text=True,
+                                env=dict(os.environ, UV_OFFLINE="1", PYTHONPATH=""))
+        assert result.returncode == code, (result.stdout, result.stderr)
+        return result.stdout
+
+    prepared = invoke()
+    assert "expected deny, observed allow" in prepared and "7/7 detected" in prepared
+    assert "withheld 6/7" in prepared and "ignore-branch survived" in prepared
+    assert not list(work.rglob("*TESTLOCK.json"))
+    invoke(code=1)
+    raw = invoke("--approve-demo")
+    assert "reference exit 0" in raw and "edited fixture exit 1" in raw
+    assert "checkout=untested" in raw and "inadequate_measurement" in raw
+    assert "empty" in raw and "unsupported" in raw
+    locks = list(work.rglob("*TESTLOCK.json"))
+    assert len(locks) == 1
+    original = locks[0].read_bytes()
+    invoke("--approve-demo", code=1)
+    assert locks[0].read_bytes() == original
+    trials = sorted((work / "trials/04").glob("EXP-*"))
+    assert [json.loads((t / "manifest.json").read_bytes())["seed"] for t in trials] == [17, 29]
+    for trial in trials:
+        run_data = json.loads((trial / "execution.json").read_bytes())
+        assert not run_data["truncated"] and run_data["seconds"] <= 30
+        assert {x["class"] for x in json.loads((trial / "manifest.json").read_bytes())["cases"]
+                if x["origin"] == "generated"} == {"conforming", "violating"}
+        assert (trial / "controls.json").is_file()
- C3. Relevant dependencies follow.
def acceptance_files(root: Path, nn: str) -> dict:
    """Hash acceptance files belonging to this exact phase."""
    base = root / SETTINGS["acceptance_dir"]
    files = []
    prefix = "p%s_" % nn.replace(".", "_")
    for pdir in sorted(base.glob(prefix + "*")) if base.is_dir() else []:
        if re.match(r"\d+_", pdir.name[len(prefix):]):
            continue
        if pdir.is_dir():
            files.extend(p for p in pdir.rglob("*") if hashable(p))
    return {rel(root, p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)}


def fixture_files(root: Path, declared) -> dict:
    """sha256 of declared fixture files; a directory entry expands to every file under it."""
    files = []
    for entry in declared:
        path = (root / entry) if not Path(entry).is_absolute() else Path(entry)
        if not path.is_relative_to(root) or path.resolve() != path:
            raise ToolError("UNSAFE_PATH", f"expected a literal fixture path inside the project: {entry}")
        if path.is_dir():
            for member in path.rglob("*"):
                if member.is_symlink():
                    raise ToolError("UNSAFE_PATH", f"redirected fixture: {member}")
                if hashable(member):
                    files.append(member)
        elif path.is_file():
            files.append(path)
        else:
            raise ToolError("NO_FIXTURE", "declared fixture %s does not exist" % entry,
                            "pass existing files or directories to --fixture", 2)
    return {rel(root, p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(set(files))}


def current_fixture_hashes(root: Path, locked: dict) -> dict:
    return {p: hashlib.sha256((root / p).read_bytes()).hexdigest() for p in locked if (root / p).is_file()}


def check_testlock(pl: Planning, nn: str) -> list:
    pdir = pl.phase_dir(nn)
    lock = pdir / ("%s-TESTLOCK.json" % nn) if pdir else None
    if lock is None or not lock.is_file():
        return [issue(PLANNING + "/phases/%s-*/%s-TESTLOCK.json" % (nn, nn), 0, "testlock",
                      "no lock for phase %s (run testlock --phase %s --write)" % (nn, nn))]
    f = rel(pl.root, lock)
    try:
        payload = json.loads(lock.read_text(encoding="utf-8"))
    except ValueError as exc:
        return [issue(f, 0, "testlock", "unreadable lock: %s" % exc)]
    if not (isinstance(payload, dict) and all(
            isinstance(payload.get(key, {}), dict) and all(isinstance(v, str) for v in payload.get(key, {}).values())
            for key in ("files", "fixtures"))):
        return [issue(f, 0, "testlock", "malformed lock: expected an object whose files and fixtures map paths to digests")]
    if payload.get("phase") != nn:
        return [issue(f, 0, "testlock", "wrong phase in test lock")]
    locked = payload.get("files", {})
    current = acceptance_files(pl.root, nn)
    issues = []
    for path in sorted(set(locked) | set(current)):
        if path not in current:
            issues.append(issue(path, 0, "testlock", "locked test removed"))
        elif path not in locked:
            issues.append(issue(path, 0, "testlock", "test added after lock"))
        elif locked[path] != current[path]:
            issues.append(issue(path, 0, "testlock", "locked test modified"))
    locked_fx = payload.get("fixtures", {})
    if "fixture_inventory" in payload:
        sources = payload.get("fixture_sources")
        if (payload["fixture_inventory"] != "exact" or not isinstance(sources, list) or not sources
                or not all(isinstance(p, str) and p for p in sources)):
            return [issue(f, 0, "testlock", "malformed lock: expected fixture source paths")]
        try:
            current_fx = fixture_files(pl.root, sources)
        except (ToolError, OSError, ValueError, RuntimeError) as exc:
            return issues + [issue(f, 0, "testlock", f"unavailable fixture source: {exc}")]
    else:
        # Older locks used fixture_sources only to repeat the declarations on re-lock.
        current_fx = current_fixture_hashes(pl.root, locked_fx)
    for path in sorted(locked_fx.keys() | current_fx.keys()):
        if path not in current_fx:
            issues.append(issue(path, 0, "testlock", "locked fixture removed"))
        elif path not in locked_fx:
            issues.append(issue(path, 0, "testlock", "fixture added after lock"))
        elif locked_fx[path] != current_fx[path]:
            issues.append(issue(path, 0, "testlock", "locked fixture modified"))
    return issues


def cmd_testlock(pl: Planning, args) -> dict:
    pl.require()
    nn = norm_phase(args.phase)
    files = acceptance_files(pl.root, nn)
    if not files:
        raise ToolError("NO_TESTS", "no tests under %s/p%s_*/" % (SETTINGS["acceptance_dir"], nn.replace(".", "_")),
                        "write the phase acceptance tests first (phase-tests skill)")
    data = {"phase": nn, "files": files}
    if not args.write:
        if args.relock or args.fixture:
            raise ToolError("USAGE", "--relock and --fixture need --write", "testlock --phase NN --write ...", 2)
        return data
    pdir = pl.phase_dir(nn)
    lock = (pdir or pl.ensure_phase_dir(nn)) / ("%s-TESTLOCK.json" % nn)
    previous = {}
    if lock.is_file():
        if not args.relock:
            raise ToolError("LOCK_EXISTS", "%s already exists; a locked test changes only by DEC" % rel(pl.root, lock),
                            "write a DEC row, get human approval, then testlock --write --relock --dec DEC-NNN",
                            1, {"lock": rel(pl.root, lock)})
        try:
            previous = json.loads(lock.read_text(encoding="utf-8"))
        except ValueError:
            previous = {}
    elif args.relock:
        raise ToolError("NO_LOCK", "nothing to re-lock for phase %s" % nn, "drop --relock for the first lock", 2)
    dec = require_dec(pl, args.dec) if args.relock else None
    declared = list(args.fixture or []) or previous.get("fixture_sources") or sorted(previous.get("fixtures", {}))
    fixtures = fixture_files(pl.root, declared)
    payload = {"phase": nn, "created": previous.get("created", today()), "files": files}
    if declared:
        payload["fixture_sources"] = [rel(pl.root, pl.root / f) for f in declared]
        payload["fixture_inventory"] = "exact"
    if fixtures:
        payload["fixtures"] = fixtures
    if args.relock:
        payload["relocks"] = previous.get("relocks", []) + [{"date": today(), "dec": dec}]
    lock.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    data.update({"lock": rel(pl.root, lock), "fixtures": fixtures, "relock": dec})
    return data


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
    return cases, inputs, answers, coverage, complete, frozen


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


def _trial_bindings(front, trials, prefix):
    """Parse plain or quoted flat scalars and isolate conflicts to the named trial."""
    pins, invalid = {}, set()
    marker = prefix + "EXP-" if prefix == "inheritance_" else prefix
    for line in front or []:
        if not re.match(r"""^['"]?""" + re.escape(marker), line):
            continue
        raw_key, separator, value = line.partition(":")
        key = raw_key.rstrip()
        if len(key) >= 2 and key[0] in ("'", '"') and key[0] == key[-1]:
            key = key[1:-1]
        trial = key.removeprefix(prefix)
        match = re.fullmatch(r"""\s*(['"]?)([a-f0-9]{64})\1(?:\s+#.*)?\s*""", value)
        if not separator or not match or trial not in trials or trial in pins or trial in invalid:
            invalid.add(trial)
            pins.pop(trial, None)
        else:
            pins[trial] = match[2]
    return pins, invalid


def _replay_proposal(*, manifest: dict, execution: dict, variations: dict, reduction: dict) -> dict:
    """Freeze the lineage of a checked discrepancy without copying run timing."""
    source = next(c for c in manifest["cases"] if c["id"] == reduction["source"])
    rule = next(o for o in manifest["obligations"] if o["id"] == source["obligation"])
    return dict(version=1, trial=execution["trial"], seed=manifest["seed"],
                obligation=rule["id"], rule_sha256=rule["rule_sha256"], dependencies=rule["dependencies"],
                manifest_sha256=execution["manifest_sha256"], variations_sha256=execution["variations_sha256"],
                adapter_sha256=variations["adapter_sha256"], subjects_sha256=execution["subjects_sha256"],
                reductions_sha256=execution["reductions_sha256"], expectations_sha256=variations["expectations_sha256"],
                replay_sha256=_challenge_digest(reduction), expected_sha256=_challenge_digest(reduction["expected"]),
                replay=reduction)


_EXECUTION_FILES = ("experiment.py", "subjects.py", "execution.json", "variations.json", "variation-inputs.json",
                 "variation-expectations.json", "observations.json", "reductions.json")


def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dict) -> dict:
    """Count both subjects, retaining each discrepancy even when measurement is incomplete."""
    if not any((folder / n).exists() or (folder / n).is_symlink() for n in _EXECUTION_FILES):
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
    cases, values, answers, coverage, complete, variations = _execution_variants(folder, report, manifest, labels)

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
    candidates = {}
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
        if not report["truncated"] and row["subject"] != "reference" and pairs.get((key, "reference")) == answers[key]:
            candidates[pair] = row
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
    return dict(summary=", ".join(counts + coverage), complete=complete, validation=validation,
                candidates=candidates, report=report, variations=variations)


def _obligations(rows):
    """Validate the common requested and measured obligation schema."""
    _execution_require(isinstance(rows, list) and rows)
    result = {}
    for row in rows:
        _execution_fields(row, "id rule_sha256 scope dependencies required")
        name, scope, deps, variants = (row[k] for k in ("id", "scope", "dependencies", "required"))
        _execution_require(isinstance(name, str) and name.strip() and name not in result)
        _execution_require(isinstance(scope, dict) and scope and all(k.strip() for k in scope))
        _challenge_digest(scope)
        _execution_fields(deps, "model generator adapter decisions gnd")
        _execution_require(all(isinstance(v, str) and re.fullmatch("[0-9a-f]{64}", v)
                               for v in [row["rule_sha256"], *deps.values()]))
        _execution_require(isinstance(variants, list) and variants
                           and all(isinstance(v, str) and v.strip() for v in variants)
                           and len(set(variants)) == len(variants))
        result[name] = row
    return result


def _scope_changes(source, target):
    fields = [] if source["rule_sha256"] == target["rule_sha256"] else ["rule_sha256"]
    if set(source["required"]) != set(target["required"]):
        fields.append("required")
    for group in ("dependencies", "scope"):
        old, new = source[group], target[group]
        for key in sorted(old.keys() | new.keys()):
            if key not in old or key not in new or _challenge_digest(old[key]) != _challenge_digest(new[key]):
                fields.append(f"{group}.{key}")
    return fields


def _unknown_dimension(value):
    if isinstance(value, dict):
        return any(map(_unknown_dimension, value.values()))
    if isinstance(value, list):
        return any(map(_unknown_dimension, value))
    return value is None


def _scope_match(source: dict | None, target: dict) -> str:
    if _unknown_dimension(target["scope"]):
        return "unknown"
    if source is None:
        return "untested"
    if _unknown_dimension(source["scope"]):
        return "unknown"
    if _scope_changes(source, target):
        return "changed"
    return "covered"


def _has_import(folder):
    return any((folder / name).exists() or (folder / name).is_symlink()
               for name in ("inheritance.json", "inherited"))


def _challenge_inheritance(folder: Path, *, phase: str, pin: str, local_pin: str | None,
                           proposals: list | None) -> tuple[str, str]:
    """Rejudge a pinned prior snapshot and any focused local measurement separately."""
    report = _control_file(folder, "inheritance.json", pin)
    _execution_fields(report, "version trial source obligations")
    _execution_require(type(report["version"]) is int and report["version"] == 1 and report["trial"] == folder.name)
    meta = report["source"]
    _execution_fields(meta, "phase trial revision challenge_sha256 validation_sha256 plan_sha256")
    previous, trial = meta["phase"], meta["trial"]
    _execution_require(isinstance(previous, str) and re.fullmatch(PHASE_ID, previous)
                       and norm_phase(previous) == previous and phase_key(previous) < phase_key(phase))
    _execution_require(TRIAL_ID.fullmatch(trial) and re.fullmatch(r"[a-f0-9]{40}(?:[a-f0-9]{24})?", meta["revision"]))
    home = folder / "inherited"
    _execution_require(trial_directory(folder, "inherited") and trial_directory(home, trial))
    snapshot = home / trial
    _execution_require(not _has_import(snapshot))
    for name in ("challenge", "validation", "plan"):
        _execution_source(snapshot, "fault-plan.json" if name == "plan" else name + ".json", meta[name + "_sha256"])
    prior = {}
    status, counts = _challenge_manifest(snapshot, trial, meta["plan_sha256"], details=prior)
    rows = report["obligations"]
    _execution_require(isinstance(rows, list))
    for row in rows:
        _execution_fields(row, "id rule_sha256 scope dependencies required source_sha256")
        old = prior.get(row["id"])
        expected = _challenge_digest(dict(source=meta, obligation=old)) if old else None
        _execution_require(row["source_sha256"] == expected)
    requested = _obligations([{k: v for k, v in row.items() if k != "source_sha256"} for row in rows])

    local, local_status, local_counts = {}, None, ""
    artifacts = ("challenge.json", "manifest.json", "challenge-inputs.json", "challenge-expectations.json",
                 "challenge-model.json", "conforming.json", "violating.json", "conforming.meta.json",
                 "violating.meta.json", *_EXECUTION_FILES, *_VALIDATION_FILES)
    if local_pin or any((folder / name).exists() or (folder / name).is_symlink() for name in artifacts):
        local_status, local_counts = _challenge_manifest(folder, folder.name, local_pin, proposals=proposals,
                                                          details=local)
        for name, observed in local.items():
            _execution_require(name in requested and _scope_match(observed, requested[name]) == "covered")

    summary = [f"source {previous}/{trial} revision {meta['revision']} {status} ({counts})"]
    if local_status:
        summary.append(f"local={local_status} ({local_counts})")
    reused, remaining = 0, []
    for name, target in sorted(requested.items()):
        old = prior.get(name)
        kind = _scope_match(old, target)
        if kind == "covered" and status == "inadequate_measurement":
            kind = "untested"
        label = f"{name}={kind}"
        if kind == "changed":
            label += " (" + ", ".join(_scope_changes(old, target)) + ")"
        summary.append(label)
        if kind == "covered":
            reused += 1
        elif name not in local:
            remaining.append(name)
        if name in local and local_status == "inadequate_measurement":
            remaining.append(name)
    summary.extend([f"reused={reused}/{len(requested)}", "remaining=" + (",".join(remaining) or "none")])
    defect = local_status == "product_defect" or (reused and status == "product_defect")
    return _measurement_verdict(not remaining, defect), ", ".join(summary)


def _challenge_manifest(folder, trial, pin=None, *, proposals=None, details=None):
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
    obligations = _obligations(manifest["obligations"])
    required = {(name, v) for name, ob in obligations.items() for v in ob["required"]}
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
    if proposals is not None:
        proposals.extend(_replay_proposal(manifest=manifest, execution=execution["report"],
                                          variations=execution["variations"], reduction=row)
                         for _, row in sorted(execution.get("candidates", {}).items()))
    if details is not None:
        details.update(obligations)
    return status, counts


def _replay_settings(front):
    """Recognize only the flat setting itself, including malformed quoting for validation."""
    settings = []
    for line in front or []:
        # A colon inside a quoted key belongs to its name.
        quoted = re.match(r"""^("(?:[^"\\]|\\.)*"|'(?:[^']|'')*')\s*(?::|$)""", line)
        if quoted:
            if quoted[1][1:-1] == "challenge_replays":
                settings.append(line)
        elif re.match(r"""^['"]?challenge_replays['"]?\s*(?::|$)""", line):
            settings.append(line)
    return settings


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
    replay_settings = _replay_settings(front)
    if replay_settings and (len(replay_settings) != 1 or not re.fullmatch(
            r"""(['"]?)challenge_replays\1\s*:\s*(['"]?)propose\2(?:\s+#.*)?\s*""", replay_settings[0])):
        return [issue(location, 0, "prove", "challenge_replays needs one propose setting")]
    if len(settings) > 1 or mode not in ("advisory", "required"):
        return [issue(location, 0, "prove", "challenge needs advisory or required")]
    home = trial_home(pl, nn)
    messages = []
    inside = {row["method"] for row in facts.get("method_inside_home", [])}
    if mode == "required" and (not home or not methods or len(inside) != len(methods)):
        messages.append("challenge needs a registered method inside the trial home")
    trials = {row["trial"] for row in facts.get("method_trial", []) if row["method"] in inside}
    imports, bad_imports = _trial_bindings(front, trials, "inheritance_")
    if bad_imports:
        messages.append("challenge invalid evidence for inheritance bindings")
    pins, invalid = _trial_bindings(front, trials, "fault_plan_")
    if invalid:
        messages.append("challenge invalid evidence for fault plan bindings")
    if home:
        for trial in sorted(trials):
            required = ("trial", "trial_folder", "closed_trial", "closable_trial", "kept_trial",
                        "answered_trial", "unchanged_conclusions")
            if not TRIAL_ID.fullmatch(trial) or not trial_directory(home, trial):
                if mode == "required" or trial in imports:
                    messages.append("challenge needs a phase-local trial directory")
                continue
            folder = home / trial
            importing = trial in imports or trial in bad_imports or _has_import(folder)
            report = folder / "challenge.json"
            if (not importing and not report.exists() and not report.is_symlink() and mode == "advisory"
                    and trial not in pins and not _has_validation(folder)):
                continue
            if not all({"trial": trial} in facts.get(key, []) for key in required):
                messages.append(f"challenge {trial} needs an unchanged kept trial in phase {nn}")
                continue
            try:
                proposals = [] if replay_settings and notes is not None and trial not in invalid else None
                if importing:
                    _execution_require(trial not in invalid and trial in imports)
                    status, counts = _challenge_inheritance(folder, phase=nn, pin=imports[trial],
                                                            local_pin=pins.get(trial), proposals=proposals)
                else:
                    status, counts = _challenge_manifest(folder, trial, pins.get(trial), proposals=proposals)
            except (OSError, ValueError, TypeError, KeyError, RecursionError):
                messages.append(f"challenge {trial} missing or invalid evidence")
            else:
                if proposals:
                    notes.extend("replay proposal " + json.dumps(p, sort_keys=True, separators=(",", ":"))
                                 for p in proposals)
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
    if version != "2" and ("challenge" in parse_frontmatter(context_text)
                           or _replay_settings(split_frontmatter(context_text)[0])
                           or _trial_bindings(split_frontmatter(context_text)[0], set(), "inheritance_")[1]):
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

The work from `522f4c4dfa4417dc3846e2252eae046af6556d0a` to the working tree at `d05e27316eea`. Its diff is `.planning/milestones/prove-experiments/notes/reviews/phase-6-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prove-experiments/notes/reviews/phase-6-r1/diff.patch` | `2421e6c58c318c393dca0b8e0f4bd44373d0eebc65c3dc3a0de43f720bd71d81` |
| `.devtools/components/COMPONENTS.md` | `0a7bc8ec5e22ecdb37c1aabf97d086876c24a8f1c6707c7ab1730c3b1739d35e` |
| `.devtools/components/decisions/886f50f3fcaa4b93934d2d9f40e3d956.json` | `8ddfedb08911bd7376d046a15e8eff5c73e80d9322551934d67d8d25b5117d83` |
| `.devtools/components/modules/_root.md` | `a21e58f8017512a40646781683606ec8a682d97a778b05edd569b7d260d58d6f` |
| `.devtools/components/modules/skills.md` | `4c487d0632f7fe1681e8b959c78d69c315ea7bf95ccf6a442078718e55443aa7` |
| `.devtools/components/receipts/db3dcc194ea8480ba40b4f593b1d5a24.json` | `1585eeea812317dbe6f7cafca4be255271de3f2a467d5c309982a6a1a07cb175` |
| `.devtools/reach-evidence.json` | `6470222e7d18119378010dcabe21a9d085799021930659c97b7ff47e3f0637fa` |
| `.planning/milestones/prove-experiments/notes/phase-6-REACH-START.json` | `98a0bf8b63dee6b7f8ff232c22ad7d14f6767c45ecde39bf0df6d9e9ef02a543` |
| `.planning/milestones/prove-experiments/notes/phase-6-corpus/README.md` | `ec2bb4ae1b9b99ef6d07d3aed38e08e97922a96cfa0c53f12b14bc5786c67782` |
| `.planning/milestones/prove-experiments/notes/phase-6-corpus/answers.json` | `d00548c8f6ff4b5690e1ee8a71133b9969d6d7f15133d7b2771829a6222fc233` |
| `.planning/milestones/prove-experiments/notes/phase-6-corpus/controls.json` | `571487e53de5525fc3707a11df4b588820afa5d4b448e28eb26f39f0bdb52d20` |
| `.planning/milestones/prove-experiments/notes/phase-6-readiness.json` | `ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c` |
| `.planning/milestones/prove-experiments/notes/phase-6-ruling.md` | `b61f8bc9dabc51fab0af41341a755cfa5f4bebf5b82801b29d896a785dd83830` |
| `.planning/milestones/prove-experiments/notes/phase-6-spec.md` | `9bcd6f74b0e4a22b36178c1082014e03e96df9f5f9de7264b8939171e0d91a21` |
| `devtools/PLUGIN_VERSION` | `636418acc9d222c5da1706a876f2052fcc1f1f8599fb131cbeb514344a0dbe93` |
| `devtools/ci_local.sh` | `734ba44984bf84102b64d6bd49a691d6755482cf7c3067c8bba44adc647b92ae` |
| `devtools/plugin_parity.py` | `c2d17de67844c24aba9734283f8357c50c2b43b35008b1ad8745d2fc9522a073` |
| `devtools/release_plugins.py` | `cb3a7d5541a740bcc119af414ef39127ea174219ef1c23787f8aefaf2a3ba25f` |
| `docs/phase.html` | `3dcc6903bf8f5bae7e1dd6b480434211396dc13300473ddbd7c06b315fc94889` |
| `examples/prove-lending/README.md` | `f630ad3afc75146fff8e4d8fdc9d62ae4248a6733c4ab0126f47b08c143d8eb7` |
| `examples/prove-lending/walkthrough.py` | `51f1d73e6083fd2fed444641528de2474a5e82fa0e7d0340317f4bfb11d6b790` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `1940f474c60102e184a2edb2495ece2e60adab76652d2b16cb72f1676d0e3f8d` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `216dd24cc9532a38b52c80f3d30324cfe47d987b4c8a5aec246346efae315a56` |
| `plugins/dvtm/skills/process-phase/references/discuss.md` | `5f381f4769455b621a6ca677aab26671b1c39c220d59718991a1b2c6d7bfe394` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `ab92c8877d25d65bc44c5a8306cfdf24c2051fe488ea814ef85942565aecd94a` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `fbbeba29e970b746f151de59552db89fcbb78c5b1e99fcd97ba2722b9a6d8ef7` |
| `plugins/dvtm/skills/process-phase/templates/PROVE.md` | `59f8f4548f845281fe55c5a2bc36e6c99bca1e6105fade75c3d9346cbcf8ab22` |
| `plugins/dvtm/skills/process-roadmap-phase/references/discuss.md` | `5f381f4769455b621a6ca677aab26671b1c39c220d59718991a1b2c6d7bfe394` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `ab92c8877d25d65bc44c5a8306cfdf24c2051fe488ea814ef85942565aecd94a` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `fbbeba29e970b746f151de59552db89fcbb78c5b1e99fcd97ba2722b9a6d8ef7` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PROVE.md` | `59f8f4548f845281fe55c5a2bc36e6c99bca1e6105fade75c3d9346cbcf8ab22` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `738909d107838662b5a87d54cef2387b295fea1e9ac409b1b9fd2b21bd2a225f` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `216dd24cc9532a38b52c80f3d30324cfe47d987b4c8a5aec246346efae315a56` |
| `plugins/dvtp/skills/process-phase/references/discuss.md` | `5f381f4769455b621a6ca677aab26671b1c39c220d59718991a1b2c6d7bfe394` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `ab92c8877d25d65bc44c5a8306cfdf24c2051fe488ea814ef85942565aecd94a` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `fbbeba29e970b746f151de59552db89fcbb78c5b1e99fcd97ba2722b9a6d8ef7` |
| `plugins/dvtp/skills/process-phase/templates/PROVE.md` | `59f8f4548f845281fe55c5a2bc36e6c99bca1e6105fade75c3d9346cbcf8ab22` |
| `plugins/dvtp/skills/process-roadmap-phase/references/discuss.md` | `5f381f4769455b621a6ca677aab26671b1c39c220d59718991a1b2c6d7bfe394` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `ab92c8877d25d65bc44c5a8306cfdf24c2051fe488ea814ef85942565aecd94a` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `fbbeba29e970b746f151de59552db89fcbb78c5b1e99fcd97ba2722b9a6d8ef7` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PROVE.md` | `59f8f4548f845281fe55c5a2bc36e6c99bca1e6105fade75c3d9346cbcf8ab22` |
| `skills/phase/process-phase/references/discuss.md` | `6ec142555836698820e7fae2f089fa5a85b2774b5ebf7e57ff581656f3b820f5` |
| `skills/phase/process-phase/references/trials.md` | `1dcc2734c62d204fc5f8aa6d840cbfe612a26c2ff31bea6aa5b0347a015c8a8a` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `fbbeba29e970b746f151de59552db89fcbb78c5b1e99fcd97ba2722b9a6d8ef7` |
| `skills/phase/process-phase/templates/PROVE.md` | `59f8f4548f845281fe55c5a2bc36e6c99bca1e6105fade75c3d9346cbcf8ab22` |
| `tests/fixtures/plugin-parity/cells.json` | `61d864adea5ab965e43995f11d2abe14c290ab9214131a65fa54dc19fff83f49` |
| `tests/test_phase_trials.py` | `cd0fac8d4f8e0701af5b815ffe48b47db4bce1f1a73543c0afdd44e17bc8a2b5` |
| `tests/test_plugin_parity.py` | `2a4b66808844139ba3d0744a61fde50f16196a03009cd0f9206a9570d521ded9` |
| `tests/test_plugins.py` | `ad62faef1540094da6332c9fba540d4d8e95c71a3983f1aa407b3c94534dffa3` |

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
