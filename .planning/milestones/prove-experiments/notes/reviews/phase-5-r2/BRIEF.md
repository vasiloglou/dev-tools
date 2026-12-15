# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Round 2 of 2. Verify the two repairs first (exact flat key recognition in legacy and registered trials, and the proof template reference to Specify). Try to refute C5 and T1–T7 in this dev-tools phase 5 diff. Review the shared source and tests first. Check trial isolation, deterministic provenance and hash links, selection and prior exits, fixture comparison, red and green assertions, normal approval and lock behavior, parity and compatibility. Full coverage is not required to propose a verified individual discrepancy. Independent human checks still own source authenticity and judging labels. Give numbered findings F1, F2 etc with concrete inputs, or state no findings. Name what you verified and could not verify. Use only supplied dev-tools text.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Approved obligations follow.
# Phase 5 — Promote a reduced discrepancy into a locked regression

Owner-decided (2026-12-14, delegated under auto=true). Await measured entry before implementation.

## 2. Provenance

Plan §§0–10, 001-plan.md, records 002–005 and auto-intake.md through f263dcee. Plan-r1 F2–F6 require independent evidence and separate outcomes. Phase-4-r2 approved the diff through 634abafe (brief SHA-256 f6142c87bd8b0856e1a630161edf79d72f18617d8283fffdd91e62707fdb2e60). That review excludes this spec. The owner override in 002 still governs the missing native dependency receipt.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §§1, 4 C5, 9 and record 005 | Propose a stable test of a real failure naming source trial, rule, expected answer and replay. Demonstrate red on the faulty subject and green on the reference | D1, T1–T3 |
| §4 r1, records 003–005 and plan-r1 F2, F5 | Bind original manifest, generator, adapter, replay and expectation. Preserve transformations and the independent label. Keep the original evidence | D2, T1–T4 |
| specify.md, phase.state check_testlock and §4 C5 | Normal initial approval, exact fixture inventory, changed label or helper exits 1, no silent lock amendment | D3, T3–T5 |
| §§0, 2–4 and plan-r1 F3, F4, F6 | Preserve prior exits, incomplete evidence, coverage, legacy projects, trial roles and independent scope limits | D4, T2, T6 |
| §§5–8, CONTRIBUTING.md and intake | Public fictional inputs only, no added spend, existing GND only, both plugins and synced clients, documentation and pin sites, Gemini review | T1, T6–T7, §11 |
| §10 and 002 | Scope import belongs to C6. Carry native replay to close | §9 |

## 4. Standing rules

- Independent expectations. T1–T3 use the split key, including an opposite control. Never copy an observed answer into the oracle.
- Visible limits. T2 and T6 retain the inadequate verdict and reject incomplete replay credit.
- Reproducibility. T1 and T4 bind provenance, input and expected decision to locked bytes.
- Compatibility. T5–T6 retain legacy acceptance and paid, advisory and required trial behavior.
- A script change comes with a test. T1–T6 cover the reader and example. T7 exercises the parity runner and its pins.
- The plugins are rebuilt, and released under a new version. Run release_plugins.py bump locally and build_plugins.py --check. Publication remains with the owner.
- A wording change says what prompted it. Two failures reduced to identical facts. Explain why the source identities still matter.
- Shared skills stay general. Keep the branch policy and subject selection in the fictional example.
- Both agents read the same file. Exercise both relocated sync paths and installed deliveries in T6–T7.
- Captures on the site are real output. No new capture selected.
- The page that describes it is updated too. Update docs/phase.html with proposal and approval boundaries.

## 5. Goal

A stable reviewed regression exits 1 against ignore-branch and 0 against the reference on both seeds. check --testlock exits 0 for the approved inventory and 1 after any promoted byte is changed or removed. A proposal alone cannot change an exit, write an approval or confer support.

## 6. Design

| Capability | Component searches and inspected definitions | Decision |
|---|---|---|
| Propose a regression | challenge execution, replay reduction, git grep _challenge_execution and _challenge_manifest | Adapt phase.state validated reduction rows. No second trial reader |
| Protect the replay | testlock, fixture inventory, acceptance fixture, git grep fixture_files, check_testlock and cmd_testlock | Reuse exact inventory and the existing Specify gate. Keep milestone_tests.Acceptance separate from roadmap lock semantics |
| Paired installed checks | installed parity, plugin probe, git grep _execution_probe and _validation_probe | Adapt plugins.parity with a checked regression and tamper case in the installed layouts |

Use skills/phase/process-phase/references/trials.md for proposal semantics and references/specify.md for review and lock order. Link them from templates/PROVE.md. In skills/phase/process-phase/scripts/phase_tool.py add _replay_proposal(*, manifest: dict, execution: dict, variations: dict, reduction: dict) -> dict. Adapt _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dict) -> dict and _challenge_manifest(folder, trial, pin=None, *, proposals=None). Keep check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes: list | None) -> list. Reuse the same validated data in memory. No evidence-supplied code runs.

1. Explicit flat CONTEXT frontmatter challenge_replays: propose selects read-only suggestions in check --prove. Absence preserves existing output. Reject duplicate or invalid settings as configuration issues with exit 1. Preserve existing challenge mode. Check registered local methods, kept unchanged trials, frozen source identities and C2–C4 links first. Stage proposals per trial and expose them only after validation succeeds. An invalid trial cannot supply a proposal or discard an unrelated valid one.
2. Select each completed C3 discrepancy with an agreeing reference observation on that case and a distinct faulty subject. Exclude reference errors, absent reference, unexecuted or matching observations, truncated runs, incomplete reductions and additional C4 observations without a replay. A coverage gap elsewhere does not erase a concrete discrepancy. A zero-deletion replay is valid. Keep separate identities for identical payloads. No arbitrary evidence paths.
3. Emit a notes entry prefixed by the literal text "replay proposal " followed by deterministic compact sorted JSON for each selected pair, ordered by trial, variation ID and subject. Keep earlier diagnostics and exit codes even on CHECK_FAILED. Use raw SHA-256 for linked files and the existing canonical _challenge_digest for values, including the expected decision string. Angle brackets below stand for the actual values. Bind both the C2 dependencies and C3 adapter. Preserve every reduction field inside replay.

    {"version":1,"trial":"EXP-001-trial","seed":17,"manifest_sha256":"<hex>","obligation":"checkout","rule_sha256":"<hex>","dependencies":{"generator":"<hex>","adapter":"<hex>","model":"<hex>","decisions":"<hex>","gnd":"<hex>"},"variations_sha256":"<hex>","adapter_sha256":"<hex>","subjects_sha256":"<hex>","reductions_sha256":"<hex>","expectations_sha256":"<variation expectations file hex>","replay_sha256":"<canonical reduction hex>","expected_sha256":"<canonical decision hex>","replay":{"id":"<variation id>","source":"<source id>","original_input_sha256":"<hex>","transformations":["remove-note","remove-event-0"],"subject":"ignore-branch","expected":"deny","observed":"allow","reduced":{"checkout":10,"desk":1,"events":[["grant",2,7,9]],"local":7}}}

4. Review the proposal against the original trial and independent answer before adoption. Compare the selected JSON to fresh output using the original trusted manifest and dependencies. Never use a digest supplied only by the edited proposal as its own authority. Preserve the original trial. The reviewed fixture is a frozen copy. It does not require the old trial or GND to execute. Reject a changed label even with a recomputed self-digest in the adoption demonstration.
5. In examples/prove-lending provide a hand-authored regression test and instructions for copying it and the reviewed fixture into a disposable project. Use a test function test_checkout_replay() and a fixed local subject selector for the two reviewed implementations. Call checkout(payload, *, ignore_branch=False) with input data only. Fail on an unknown selector. Run the same assertion and identical file bytes on either subject. Keep helper and fixture under lock, leaving the application under test free to change. No generation of test code from trial data.
6. Follow Specify. Trace the rule, reproduce the expected assertion failure and review the contrast, helper, file inventory and limits. Record the initial delegated ruling in the disposable demonstration before testlock --phase 04 --write --fixture tests/fixtures/p04_replay. Use tests/acceptance/p04_replay/ for the test and local helper. Run check --testlock 04 and the identical regression on the reference. A later change needs the existing human-approved DEC and explicit relock. Never relock as part of promotion. No actual adopter lock changes.

## 7. Decisions

| ID | Cost of alternatives | Delegated ruling (o), 2026-12-14 |
|---|---|---|
| D1 | Writing tests from evidence bypasses review. Manual transcription can drop provenance | Offer data only by explicit selection and compare to a fresh read before locking |
| D2 | Deduplicating by payload loses the seed and source. Timing makes repeated proposals unstable | Preserve each exact lineage, omit wall time and select the nonempty reduction for the demonstration |
| D3 | Locking only the test permits silent relabeling. Locking the product prevents a fix | Lock the test, helper and exact fixture inventory with existing approval |
| D4 | Requiring full support hides useful failures. Treating a replay as support erases gaps | Allow verified case-local proposals independently of the overall verdict. Preserve all exits |

## 8. Tests and verification selection

| ID | File and cases | Expected outcome |
|---|---|---|
| T1 | tests/test_phase_trials.py, promotion on seeds 17 and 29 with both selectors. Compare every field and digest independently, repeat read and compare trial bytes | Two stable distinct proposals per seed. Required 1 for inherited gaps, advisory 0 |
| T2 | Same file, missing or wrong reference, matching observation, truncated and incomplete, zero deletion, altered source, missing or stale child, malformed validation and foreign or unkept trial | No unverified proposal. Zero deletion retained. Malformed selected evidence required 1, advisory preserves prior exit |
| T3 | Same file, actual example in disposable acceptance project, nonempty reduction and same-desk contrast, both seeds | Assertion red 1 for branch fault, green 0 for reference, unconditional denial fails contrast. Invalid selector refuses |
| T4 | Same file, edited label with refreshed digest before review, then separate edits to locked expectation, replay, manifest link, generator, adapter, test and helper. Remove and add fixture | Refuse edited proposal. Clean lock 0, each change 1, restoration 0 |
| T5 | Same file plus tests/test_tools.py lock selection. Existing lock, repeated write, relock without DEC, legacy inventory | Unauthorized writes refuse with unchanged bytes. Existing clean lock 0 |
| T6 | tests/test_phase_trials.py and tests/test_phase_trial_rules.py. Absent selection, invalid and duplicate settings, prior failure, mixed trials, paid and legacy, both synced clients | Existing exits preserved, bad configuration 1. Isolate malformed trial |
| T7 | devtools/plugin_parity.py and tests/test_plugin_parity.py. Both installed layouts expose a checked proposal and reject tampered locked fixture. Mutate proposal binding and lock comparison separately | Correct parity exits 0, each broken delivery detected. Mutation tests exit 0 |

Run focused gates on beast-3 with pinned GND 0.7.1, Python 3.11 and one measurement per fresh trial. Preserve 50 cases and 30 seconds per seed and the mandatory baseline. Demonstrate both seeds without tuning. Reuse measured outputs for repeated checks.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k 'testlock or relock or malformed_active_lock' -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge or promotion' -q
    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    bash devtools/ci_local.sh parity

Use strict changed index against f263dcee, staged and range checks, reach, build parity-base 378d6ef2, coder and release status. Inspect devtools/plugin_inventory.json and both transitional maps. Refresh tests/fixtures/plugin-parity/cells.json, runner pins in devtools/ci_local.sh and devtools/release_plugins.py, component descriptions and generated deliveries. Keep the rest of the historical suite and full matrix for milestone close.

## 9. Outside phase 5

No changes to GND, application code outside the fictional example, lock approval policy or historical locks. No external service, automatic promotion, import, scope credit, proof of global minimality or new native receipt. C6 owns the full walkthrough and inheritance.

## 10. Size

Estimate 85 shared reader lines, 60 example lines, 260 test lines, 70 parity lines and 65 documentation lines. Count regeneration separately.

## 11. Approval instrument

Corpus first. Read phase-5-corpus/README.md and controls.json before answers.json. Test the new behavior red first. No separate spec review. Require the independent phase diff review through agy Gemini 4 Neon High on dev-tools material only under the existing subscription. No helpers, controller or additional spending.

dvt-verification {"driver":"codex","slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
- C2. These shared changes implement them. Generated copies repeat the same logic.
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index 4883cf8f..4add1201 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -91,7 +91,7 @@ WORKFLOW = ".github/workflows/gates.yml"
 WORKFLOW_SHA256 = "9bf8acbae1f2d5d69d54e0e1227989efb127bc3b80922542e71a2ed169a18dc0"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "389e226f1c24d16c592e48696c7e1404c8e5fd70c656b350453fb7fdddc9f740"
+CASE_SHA256 = "79f2bb9326fbf6e8ba6b773f91d9fbc101249f7ab16560139df51df3d186a368"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap", "exposure"},
@@ -1103,6 +1103,7 @@ class Probes:
                 raise ValueError(f"challenge: {str(exc).splitlines()[0]}") from exc
             advisory.extend(n for n in info["data"]["notes"] if n.startswith("challenge "))
             enforced.extend(i["message"] for i in refusal["data"]["issues"])
+            return advisory[-1] if advisory else ""
 
         save("challenge.json", {})
         challenge()
@@ -1121,7 +1122,7 @@ class Probes:
              inputs_sha256=save("challenge-inputs.json", {key: value}),
              expectations_sha256=save("challenge-expectations.json", {key: "allow"})))
         challenge()
-        self._execution_probe(save, canonical_hash, frozen, key, value, challenge, trial)
+        self._execution_probe(save, canonical_hash, frozen, key, value, challenge, trial, context, run)
         context.write_text(original)
         require(len(advisory) == 5 and advisory == enforced and "2/2 executed" in advisory[2]
                 and "1 mismatches, 1 reductions" in advisory[2]
@@ -1184,7 +1185,7 @@ class Probes:
         context.write_text(original)
         return outcomes
 
-    def _execution_probe(self, save, canonical_hash, frozen, key, value, challenge, trial):
+    def _execution_probe(self, save, canonical_hash, frozen, key, value, challenge, trial, context, run):
         """A measured base case cannot cover a missing required variation."""
         digest = save("manifest.json", frozen)
         adapter = save("experiment.py", {})
@@ -1211,7 +1212,38 @@ class Probes:
                 report["observations_sha256"] = save("observations.json", dict(rows=rows))
             report["reductions_sha256"] = save("reductions.json", dict(rows=[replay] if answer == "allow" else []))
             save("execution.json", report)
-            challenge()
+            summary = challenge()
+            if answer == "allow" and reduced == value:
+                require("2/2 executed" in summary and "1 mismatches, 1 reductions" in summary,
+                        "challenge: expected invalid evidence to be distinct from a measured discrepancy")
+                self._promotion_probe(context, run, replay, report, variants, canonical_hash)
+
+    def _promotion_probe(self, context, run, replay, report, variants, canonical_hash):
+        """Compare the independent replay to the proposal and exercise the existing lock."""
+        project = context.parents[3]
+        context.write_text(context.read_text().replace("challenge: required", "challenge_replays: propose"))
+        try:
+            notes = run("check", "--prove", "04")["data"]["notes"]
+            proposed = [json.loads(n[len("replay proposal "):]) for n in notes if n.startswith("replay proposal ")]
+            require(len(proposed) == 1 and proposed[0]["replay"] == replay
+                    and proposed[0]["expected_sha256"] == canonical_hash("allow")
+                    and proposed[0]["replay_sha256"] == canonical_hash(replay)
+                    and proposed[0]["manifest_sha256"] == report["manifest_sha256"]
+                    and proposed[0]["adapter_sha256"] == variants["adapter_sha256"],
+                    "promotion: wrong replay or provenance")
+            tests = project / "tests/acceptance/p04_replay"
+            tests.mkdir(parents=True)
+            (tests / "test_case.py").write_text("# reviewed inventory control\n")
+            fixture = project / "tests/fixture.json"
+            fixture.write_text(json.dumps(proposed[0]))
+            run("testlock", "--phase", "04", "--write", "--fixture", "tests/fixture.json")
+            run("check", "--testlock", "04")
+            proposed[0]["replay"]["expected"] = "deny"
+            fixture.write_text(json.dumps(proposed[0]))
+            issues = run("check", "--testlock", "04", code=1)["data"]["issues"]
+            require(any(i["message"] == "locked fixture modified" for i in issues), "promotion: missed edit")
+        except (ValueError, KeyError) as exc:
+            raise ValueError(f"promotion: {str(exc).splitlines()[0]}") from exc
 
     def _exposure(self, path, project):
         """Exercise preview and comparison in both clients on separate sibling histories."""
diff --git a/examples/prove-lending/regression/README.md b/examples/prove-lending/regression/README.md
new file mode 100644
index 00000000..6734a53c
--- /dev/null
+++ b/examples/prove-lending/regression/README.md
@@ -0,0 +1,42 @@
+# Keep the wrong-desk failure
+
+Use a disposable phase 04 project with the kept lending trial. Follow the
+trial instructions and set `challenge_replays: propose` in CONTEXT.
+Save the JSON from `check --prove 04` as `checked.json`. Required mode
+still exits 1 because the example has coverage gaps. Inspect the issues.
+
+Find the `replay proposal ` note for the eligible source transformed to the
+other desk with two deletions. Copy only the JSON after that prefix into
+`tests/fixtures/p04_replay/checkout.json`. The second case has the same
+input but a different origin. Keep both in the original trial.
+
+Compare the source manifest, rule, generator, decisions, adapter and subject
+digests to your reviewed originals. Run a fresh check and feed its JSON to
+the comparison below. The comparison only establishes agreement with that
+report. An edited report cannot establish its own authenticity.
+
+From the project root, set `example` to the absolute path of prove-lending.
+Use a fresh acceptance directory. Copy the reviewed product separately.
+
+```sh
+python "$example/regression/review.py" tests/fixtures/p04_replay/checkout.json < checked.json
+mkdir -p tests/acceptance/p04_replay
+cp "$example/regression/test_checkout.py" "$example/regression/p04_helpers.py" tests/acceptance/p04_replay/
+cp "$example/subjects.py" .
+PYTHONPATH=. CHECKOUT_SUBJECT=ignore-branch python -B tests/acceptance/p04_replay/test_checkout.py
+```
+
+Expect exit 1 with `expected deny, observed allow`. Desk 2 granted membership
+to patron 7 at time 9. That cannot authorize desk 1 at time 10. A grant
+at desk 1 must allow checkout. Review the helper, contrast and fixture and
+trace them to the rule in 04-TESTS.md. Obtain the normal initial Specify
+approval. Only then run the installed phase tool with
+`testlock --phase 04 --write --fixture tests/fixtures/p04_replay` and
+`check --testlock 04`. Stop if a lock exists. Follow Specify for any amendment.
+
+```sh
+PYTHONPATH=. CHECKOUT_SUBJECT=reference python -B tests/acceptance/p04_replay/test_checkout.py
+```
+
+Expect exit 0 on identical locked bytes. The regression needs only Python,
+the local product, the test, the helper and the fixture.
diff --git a/examples/prove-lending/regression/p04_helpers.py b/examples/prove-lending/regression/p04_helpers.py
new file mode 100644
index 00000000..aef35602
--- /dev/null
+++ b/examples/prove-lending/regression/p04_helpers.py
@@ -0,0 +1,12 @@
+"""Check the reviewed wrong-desk and same-desk cases from prove.md section 4."""
+import os
+from subjects import checkout
+
+
+def verify(payload, expected):
+    subject = os.environ["CHECKOUT_SUBJECT"]
+    if subject not in ("reference", "ignore-branch"):
+        raise ValueError("unknown subject")
+    observed = checkout(payload, ignore_branch=subject == "ignore-branch")
+    if observed != expected:
+        raise AssertionError(f"expected {expected}, observed {observed}")
diff --git a/examples/prove-lending/regression/review.py b/examples/prove-lending/regression/review.py
new file mode 100644
index 00000000..45bf5603
--- /dev/null
+++ b/examples/prove-lending/regression/review.py
@@ -0,0 +1,23 @@
+"""Compare a candidate fixture with a trusted fresh check --prove JSON report."""
+import json
+from pathlib import Path
+import sys
+
+
+def unique(items):
+    if len(dict(items)) != len(items):
+        raise ValueError("duplicate key")
+    return dict(items)
+
+
+def canonical(value):
+    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
+
+
+if __name__ == "__main__":
+    candidate = json.loads(Path(sys.argv[1]).read_bytes(), object_pairs_hook=unique)
+    report = json.load(sys.stdin, object_pairs_hook=unique)
+    matches = [note for note in report["data"].get("notes", [])
+               if note == "replay proposal " + canonical(candidate)]
+    print("proposal matches" if len(matches) == 1 else "proposal differs")
+    sys.exit(len(matches) != 1)
diff --git a/examples/prove-lending/regression/test_checkout.py b/examples/prove-lending/regression/test_checkout.py
new file mode 100644
index 00000000..0027ad14
--- /dev/null
+++ b/examples/prove-lending/regression/test_checkout.py
@@ -0,0 +1,15 @@
+"""Copy with p04_helpers.py to tests/acceptance/p04_replay before use."""
+import json
+from pathlib import Path
+from p04_helpers import verify
+
+
+def test_checkout_replay():
+    fixture = Path(__file__).resolve().parents[2] / "fixtures/p04_replay/checkout.json"
+    replay = json.loads(fixture.read_bytes())["replay"]
+    verify(replay["reduced"], replay["expected"])
+    verify({"checkout": 10, "desk": 1, "local": 7, "events": [["grant", 1, 7, 9]]}, "allow")
+
+
+if __name__ == "__main__":
+    test_checkout_replay()
diff --git a/skills/phase/process-phase/references/specify.md b/skills/phase/process-phase/references/specify.md
index f31933b4..8d613ecc 100644
--- a/skills/phase/process-phase/references/specify.md
+++ b/skills/phase/process-phase/references/specify.md
@@ -71,6 +71,23 @@ Use `templates/TESTS.md`, one row per criterion:
 
 Every target in `prove.md` §5 (by goal id) and every retained exit criterion has ≥1 test id; Killed goals and deferred ROADMAP bullets are listed with their reasons and no locked tests; an exit criterion removed or changed by a DEC is listed with the reason, the DEC id and its destination. Every test id appears in at least one row.
 
+### Bringing a replay into acceptance
+
+For a proposal from trials.md, trace the trial, original case, variation,
+rule and test ID in NN-TESTS.md. Compare the entire fixture to a fresh
+proposal from the trusted original trial. Check the manifest and dependency
+digests against the reviewed originals. A changed answer can carry a new
+matching digest. Judge the reduced input independently before accepting it.
+
+Write a test by hand. Give the subject only the reduced input. Assert the
+independent decision and include a contrasting case that rejects a constant
+answer. Retain the assertion failure on the faulty subject and review the
+test, helper and exact fixture inventory before initial approval. Lock the
+test and helper under the phase acceptance directory and declare the fixture
+directory with `--fixture`. Keep the product outside the lock. Check the
+lock and run the same bytes against the reference. A later edit needs the
+decision and approval in section 8. Keep the original trial unchanged.
+
 ## 6. Lock
 
 Before locking, apply the vacuity check in `{{devtools:skill_root}}/phase-tests/references/checklist.md`: for each test, name the trivial implementation that would pass it and show that it fails.
diff --git a/skills/phase/process-phase/references/trials.md b/skills/phase/process-phase/references/trials.md
index b283f132..244743f7 100644
--- a/skills/phase/process-phase/references/trials.md
+++ b/skills/phase/process-phase/references/trials.md
@@ -185,6 +185,42 @@ isolated fixtures. Never change a user's application to simulate a fault.
    Only supported results for every method can leave an earlier exit 0
    unchanged. An earlier refusal always stands.
 
+## Proposing a regression
+
+Two different cases can shrink to identical input. Keep both origins so a
+reviewer can trace either failure to the rule it tested. To request suggestions,
+add one flat `challenge_replays: propose` line to phase CONTEXT frontmatter.
+Omit it for ordinary checks. A duplicate or unsupported value exits 1.
+
+Run `check --prove NN` with JSON output. Read `data.notes` even on failure.
+Each `replay proposal ` prefix introduces one compact sorted JSON object,
+ordered by trial, variation ID and subject. The check only reads evidence.
+It keeps its advisory or required verdict and all prior issues. A gap in
+another case can still withhold support.
+
+The trial must be local, registered, kept and unchanged. The checker verifies
+the manifest, execution, saved transformations and any validation report
+before offering a case. It requires a completed reduction of a mismatch
+with a distinct subject and an agreeing reference on that input. A reduction
+can need zero deletions. Truncation, missing reference observations, reference
+errors and unverified reductions cannot supply that replay. Additional fault
+observations by themselves have no reduction.
+
+Version 1 records `trial`, `seed`, `obligation`, `rule_sha256` and the original
+`dependencies` (model, generator, adapter, decisions and GND). The separate
+`adapter_sha256` identifies the variation adapter. File digests
+`manifest_sha256`, `variations_sha256`, `subjects_sha256`, `reductions_sha256`
+and `expectations_sha256` bind the original manifest, variations, subjects,
+reductions and variation expectations. Keep the complete reduction as
+`replay`, including its original identifiers, input digest, transformation
+list, reduced input and both decisions. `replay_sha256` and `expected_sha256`
+hash the replay and expected decision respectively as compact, sorted JSON
+in UTF-8 without ASCII escaping. File digests hash the original bytes.
+
+Check the source and decision independently before copying the reviewed
+object into a fixture. Follow the regression procedure in specify.md.
+Proposals grant no approval and never edit a lock.
+
 ## Paired claim controls
 
 A lending check that always allows can look right on an active member.
diff --git a/skills/phase/process-phase/scripts/phase_tool.py b/skills/phase/process-phase/scripts/phase_tool.py
index 2909b09d..ae12fc93 100644
--- a/skills/phase/process-phase/scripts/phase_tool.py
+++ b/skills/phase/process-phase/scripts/phase_tool.py
@@ -2811,7 +2811,7 @@ def _execution_variants(folder, report, manifest, labels):
             count = int(any((k, variant) in pairs for k in group))
             complete &= bool(count)
             coverage.append(f"{name}/{variant} {count}/1" + ("" if count else " missing"))
-    return cases, inputs, answers, coverage, complete
+    return cases, inputs, answers, coverage, complete, frozen
 
 
 _VALIDATION_FILES = ("validation.json", "fault-plan.json", "fault-observations.json")
@@ -2944,6 +2944,19 @@ def _fault_bindings(front, trials):
     return pins, invalid
 
 
+def _replay_proposal(*, manifest: dict, execution: dict, variations: dict, reduction: dict) -> dict:
+    """Freeze the lineage of a checked discrepancy without copying run timing."""
+    source = next(c for c in manifest["cases"] if c["id"] == reduction["source"])
+    rule = next(o for o in manifest["obligations"] if o["id"] == source["obligation"])
+    return dict(version=1, trial=execution["trial"], seed=manifest["seed"],
+                obligation=rule["id"], rule_sha256=rule["rule_sha256"], dependencies=rule["dependencies"],
+                manifest_sha256=execution["manifest_sha256"], variations_sha256=execution["variations_sha256"],
+                adapter_sha256=variations["adapter_sha256"], subjects_sha256=execution["subjects_sha256"],
+                reductions_sha256=execution["reductions_sha256"], expectations_sha256=variations["expectations_sha256"],
+                replay_sha256=_challenge_digest(reduction), expected_sha256=_challenge_digest(reduction["expected"]),
+                replay=reduction)
+
+
 def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dict) -> dict:
     """Count both subjects, retaining each discrepancy even when measurement is incomplete."""
     artifacts = ("experiment.py", "subjects.py", "execution.json", "variations.json", "variation-inputs.json",
@@ -2960,7 +2973,7 @@ def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dic
     digest = report["manifest_sha256"]
     _execution_require(_control_file(folder, "manifest.json", digest) == manifest and inputs.keys() == labels.keys())
     _execution_source(folder, "subjects.py", report["subjects_sha256"])
-    cases, values, answers, coverage, complete = _execution_variants(folder, report, manifest, labels)
+    cases, values, answers, coverage, complete, variations = _execution_variants(folder, report, manifest, labels)
 
     def rows(name):
         data = _control_file(folder, name + ".json", report[name + "_sha256"])
@@ -2980,6 +2993,7 @@ def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dic
         if row["observed"] != answers[key]:
             failures[pair] = row["observed"]
     reduced, incomplete = set(), set()
+    candidates = {}
     for row in rows("reductions"):
         keys = "id source original_input_sha256 subject transformations reduced expected observed"
         if "incomplete" in row:
@@ -2995,6 +3009,8 @@ def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dic
         replay = _replay_deletions(values[key], row["transformations"])
         _execution_require(_challenge_digest(replay) == _challenge_digest(row["reduced"]))
         reduced.add(pair)
+        if not report["truncated"] and row["subject"] != "reference" and pairs.get((key, "reference")) == answers[key]:
+            candidates[pair] = row
     _execution_require(reduced == failures.keys())
     total = len(subjects) * len(cases)
     counts = [f"{len(pairs)}/{total} executed", f"{len(failures)} mismatches", f"{len(reduced - incomplete)} reductions"]
@@ -3013,10 +3029,11 @@ def _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dic
     if _has_validation(folder):
         validation = _challenge_validation(folder, execution=report, cases=cases, answers=answers, observations=pairs)
         coverage.append(validation["summary"])
-    return dict(summary=", ".join(counts + coverage), complete=complete, validation=validation)
+    return dict(summary=", ".join(counts + coverage), complete=complete, validation=validation,
+                candidates=candidates, report=report, variations=variations)
 
 
-def _challenge_manifest(folder, trial, pin=None):
+def _challenge_manifest(folder, trial, pin=None, *, proposals=None):
     """Validate the frozen projection. No application or generator runs during prove."""
     def require(condition):
         if not condition:
@@ -3115,9 +3132,18 @@ def _challenge_manifest(folder, trial, pin=None):
               + execution["summary"] + "".join(", " + gap for gap in gaps))
     if execution.get("validation") and not pin:
         counts += ", unbound fault plan"
+    if proposals is not None:
+        proposals.extend(_replay_proposal(manifest=manifest, execution=execution["report"],
+                                          variations=execution["variations"], reduction=row)
+                         for _, row in sorted(execution.get("candidates", {}).items()))
     return status, counts
 
 
+def _replay_settings(front):
+    """Recognize only the flat setting itself, including malformed quoting for validation."""
+    return [line for line in front or [] if re.match(r"""^['"]?challenge_replays['"]?\s*(?::|$)""", line)]
+
+
 def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes: list | None) -> list:
     """Report supplied evidence by default. A frozen corpus has no subject observations."""
     phase = pl.phase_dir(nn)
@@ -3129,6 +3155,10 @@ def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes:
     settings = [line for line in front or [] if re.match(r"^challenge\s*:", line)]
     mode = parse_frontmatter(text).get("challenge", "advisory")
     location = rel(pl.root, context)
+    replay_settings = _replay_settings(front)
+    if replay_settings and (len(replay_settings) != 1 or not re.fullmatch(
+            r"""(['"]?)challenge_replays\1\s*:\s*(['"]?)propose\2(?:\s+#.*)?\s*""", replay_settings[0])):
+        return [issue(location, 0, "prove", "challenge_replays needs one propose setting")]
     if len(settings) > 1 or mode not in ("advisory", "required"):
         return [issue(location, 0, "prove", "challenge needs advisory or required")]
     home = trial_home(pl, nn)
@@ -3157,10 +3187,14 @@ def check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes:
                 messages.append(f"challenge {trial} needs an unchanged kept trial in phase {nn}")
                 continue
             try:
-                status, counts = _challenge_manifest(folder, trial, pins.get(trial))
+                proposals = [] if replay_settings and notes is not None and trial not in invalid else None
+                status, counts = _challenge_manifest(folder, trial, pins.get(trial), proposals=proposals)
             except (OSError, ValueError, TypeError, KeyError, RecursionError):
                 messages.append(f"challenge {trial} missing or invalid evidence")
             else:
+                if proposals:
+                    notes.extend("replay proposal " + json.dumps(p, sort_keys=True, separators=(",", ":"))
+                                 for p in proposals)
                 message = f"challenge {trial} {status}, {counts}"
                 if status != "supported":
                     messages.append(message)
@@ -3216,7 +3250,8 @@ def check_prove(pl: Planning, nn: str, notes=None) -> list:
     if mode is not None and (mode != "required" or version != "2"):
         issues.append(issue(rel(pl.root, path), 0, "prove", "claim_controls needs required and prove_format: 2"))
         return issues
-    if version != "2" and "challenge" in parse_frontmatter(context_text):
+    if version != "2" and ("challenge" in parse_frontmatter(context_text)
+                           or _replay_settings(split_frontmatter(context_text)[0])):
         issues.extend(check_challenge(pl, nn, [], facts={}, notes=notes))
     if version == "2":
         methods = [cells for _, cells in tables[0][1:]] if tables and tables[0][0][1] == expected else []
diff --git a/skills/phase/process-phase/templates/PROVE.md b/skills/phase/process-phase/templates/PROVE.md
index 4192e06c..49b5df1f 100644
--- a/skills/phase/process-phase/templates/PROVE.md
+++ b/skills/phase/process-phase/templates/PROVE.md
@@ -40,6 +40,11 @@ See references/trials.md. Generation alone cannot justify Go. -->
 Link execution.json, the original discrepancy and its smallest replay.
 Keep gaps and observed mismatches visible even when measurement is inadequate. -->
 
+<!-- For a proposed regression, cite trial, rule and variation ID.
+Check the replay against the independent expectation. Trace the selected
+fixture to its acceptance test in NN-TESTS.md before approval. Follow
+references/specify.md for review and lock order. -->
+
 <!-- For measurement validation, cite fault-plan.json and validation.json.
 Report designated detections, individual survivors, missing observations,
 withheld controls and reference and candidate mismatches separately. -->
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index 4312c3cc..1ef2c8a1 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -1420,3 +1420,267 @@ def test_fault_freeze(tmp_path, case, monkeypatch):
     with pytest.raises(ValueError):
         freeze(tmp_path, manifest, "a" * 64, "b" * 64, "c" * 64, cases, {}, labels)
     assert not (tmp_path / "fault-plan.json").exists()
+
+
+def promotion_notes(run, code=0):
+    result = run("check", "--prove", "04", plain=True, code=code)
+    return [json.loads(n.removeprefix("replay proposal ")) for n in result["data"].get("notes", [])
+            if n.startswith("replay proposal ")]
+
+
+def promotion_hash(value):
+    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
+
+
+@pytest.mark.skipif(not GND, reason="requires pinned GND synthesis")
+@pytest.mark.parametrize("seed", [17, 29])
+def test_promotion_replay(project, seed):
+    repo, run = project
+    corpus = ROOT / ".planning/milestones/prove-experiments/notes/phase-5-corpus"
+    controls = json.loads((corpus / "controls.json").read_text())
+    answers = json.loads((corpus / "answers.json").read_text())
+    trial = register(run, plain=True)
+    folder = repo / "trials/04" / trial
+    lending()["generate"](LENDING / "model.json", folder, seed=seed)
+    experiment()["measure"](folder, validate_faults=True)
+    run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
+    method(repo, trial)
+
+    def read(name):
+        return json.loads((folder / (name + ".json")).read_bytes())
+
+    def snapshot():
+        return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.iterdir() if p.is_file()}
+
+    hashes = snapshot()
+    context = fault_context(repo, trial, read("validation")["plan_sha256"])
+    assert not promotion_notes(run, 1)
+    context.write_text(context.read_text().replace("trial_home:", "challenge_replays: propose\ntrial_home:"))
+    proposals = promotion_notes(run, 1)
+    assert len(proposals) == 2
+    context.write_text(context.read_text().replace("required", "advisory"))
+    assert proposals == promotion_notes(run) == promotion_notes(run)
+    assert hashes == snapshot()
+    m = read("manifest")
+    ob, = [o for o in m["obligations"] if o["id"] == controls["rule"]]
+    expected = []
+    for selector, steps in zip(controls["sources"], answers["transformations"], strict=True):
+        source, = [c for c in m["cases"] if c["obligation"] == ob["id"] and c["variant"] == selector["source"]]
+        case, = [c for c in read("variations")["cases"] if c["source"] == source["id"]
+                 and c["variant"] == selector["variation"]]
+        replay = dict(id=case["id"], source=source["id"], original_input_sha256=case["input_sha256"],
+                      transformations=steps, reduced=controls["input"], subject="ignore-branch",
+                      expected=answers["input"]["expected"], observed=answers["input"]["ignore-branch"])
+        expected.append(dict(version=1, trial=trial, seed=seed, obligation=ob["id"], rule_sha256=ob["rule_sha256"],
+                             dependencies=ob["dependencies"], manifest_sha256=hashes["manifest.json"],
+                             variations_sha256=hashes["variations.json"], adapter_sha256=hashes["experiment.py"],
+                             subjects_sha256=hashes["subjects.py"], reductions_sha256=hashes["reductions.json"],
+                             expectations_sha256=hashes["variation-expectations.json"],
+                             replay_sha256=promotion_hash(replay), expected_sha256=promotion_hash(replay["expected"]),
+                             replay=replay))
+    assert proposals == sorted(expected, key=lambda p: p["replay"]["id"])
+    assert not list(repo.rglob("*TESTLOCK.json"))
+    exercise_promotion_lock(repo, run, expected[0], controls, answers)
+    assert hashes == snapshot()
+
+
+def exercise_promotion_lock(repo, run, chosen, controls, answers):
+    tests = repo / "tests/acceptance/p04_replay"
+    fixtures = repo / "tests/fixtures/p04_replay"
+    for path in (tests, fixtures):
+        path.mkdir(parents=True)
+    test = tests / "test_checkout.py"
+    helper = tests / "p04_helpers.py"
+    for dest in (test, helper):
+        shutil.copyfile(LENDING / "regression" / dest.name, dest)
+    product = repo / "subjects.py"
+    shutil.copyfile(LENDING / "subjects.py", product)
+    fixture = fixtures / "checkout.json"
+    fixture.write_text(json.dumps(chosen, sort_keys=True))
+    altered = json.loads(fixture.read_bytes())
+    altered["replay"]["expected"] = "allow"
+    altered.update(expected_sha256=promotion_hash("allow"), replay_sha256=promotion_hash(altered["replay"]))
+    fixture.write_text(json.dumps(altered))
+    review = LENDING / "regression/review.py"
+
+    def compare(code):
+        result = subprocess.run([sys.executable, "-B", review, fixture], cwd=repo, text=True,
+                                input=json.dumps(run("check", "--prove", "04", plain=True)), capture_output=True)
+        assert result.returncode == code, result.stderr
+        assert ("proposal differs" if code else "proposal matches") in result.stdout
+
+    compare(1)
+    fixture.write_text(json.dumps(chosen, sort_keys=True))
+    compare(0)
+
+    def check(subject, code, message=""):
+        result = subprocess.run([sys.executable, "-B", test], cwd=repo, text=True, capture_output=True,
+                                env=dict(os.environ, CHECKOUT_SUBJECT=subject, PYTHONPATH=str(repo)))
+        assert result.returncode == code and message in result.stderr, (result.stdout, result.stderr)
+
+    inventory = {p: p.read_bytes() for p in (fixture, helper, test)}
+    check("ignore-branch", 1, "AssertionError: expected deny, observed allow")
+    check("invalid", 1, "unknown subject")
+    product.write_text("def checkout(*args, **kwargs): return 'deny'\n")
+    check("reference", 1, "AssertionError: expected allow, observed deny")
+    shutil.copyfile(LENDING / "subjects.py", product)
+    assert all(p.read_bytes() == raw for p, raw in inventory.items())
+    assert chosen["replay"]["reduced"] == controls["input"] and answers["contrast"]["expected"] == "allow"
+    phase = repo / ".planning/phases/04-local"
+    (phase / "04-TESTS.md").write_text(
+        "checkout → test_checkout_replay. Branch mismatch red on ignore-branch. Same-desk contrast "
+        "rejects constant denial. Reviewed helper, test and exact fixture. No broader coverage. "
+        "Initial Specify approval delegated under auto=true for this disposable demonstration.\n")
+    write = ("testlock", "--phase", "04", "--write", "--fixture", str(fixtures.relative_to(repo)))
+    run(*write, plain=True)
+    lock = phase / "04-TESTLOCK.json"
+    original = lock.read_bytes()
+    verify = ("check", "--testlock", "04")
+    run(*verify, plain=True)
+    check("reference", 0)
+    for field in ("expected", "reduced", "manifest_sha256", "generator", "adapter_sha256"):
+        obj = json.loads(inventory[fixture])
+        target = (obj["replay"] if field in obj["replay"] else
+                  obj["dependencies"] if field == "generator" else obj)
+        target[field] = "allow" if field == "expected" else "changed"
+        fixture.write_text(json.dumps(obj, sort_keys=True))
+        run(*verify, plain=True, code=1)
+    run(*write, plain=True, code=1)
+    assert run(*write, "--relock", plain=True, code=2)["error"]["code"] == "NEEDS_DEC"
+    assert original == lock.read_bytes()
+    fixture.unlink()
+    run(*verify, plain=True, code=1)
+    fixture.write_bytes(inventory[fixture])
+    for p in (helper, test):
+        p.write_bytes(inventory[p] + b"\n")
+        run(*verify, plain=True, code=1)
+        p.write_bytes(inventory[p])
+    extra = fixtures / "extra.json"
+    extra.write_text("{}")
+    run(*verify, plain=True, code=1)
+    extra.unlink()
+    run(*verify, plain=True)
+    assert original == lock.read_bytes()
+
+
+@pytest.mark.parametrize("case", ["codex", "claude", "missing", "wrong", "matching", "truncated",
+                                   "incomplete", "source", "stale", "validation", "unkept", "foreign",
+                                   "prior", "duplicate", "invalid", "mixed"])
+def test_promotion_controls(project, executions, monkeypatch, case):
+    repo, run = project
+    if case in ("codex", "claude"):
+        from test_sync import mixed_example
+        skills = mixed_example(repo, "phase", case)
+        monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
+    trial = register(run, plain=True)
+    folder = repo / "trials/04" / trial
+    shutil.copytree(executions[17], folder, dirs_exist_ok=True)
+    method(repo, trial)
+    context = fault_context(repo, trial, None, "advisory")
+    enabled = context.read_text().replace("trial_home:", "challenge_replays: propose\ntrial_home:")
+    context.write_text(enabled)
+    if case == "unkept":
+        assert not promotion_notes(run)
+    run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
+    original = promotion_notes(run)
+    assert len(original) == 2
+    if case in ("codex", "claude", "unkept"):
+        return
+    if case in ("duplicate", "invalid", "prior"):
+        setting = {"duplicate": "challenge_replays: propose", "invalid": "challenge_replays: write",
+                   "prior": "claim_controls: required"}[case]
+        context.write_text(enabled.replace("challenge_replays: propose",
+                                            setting if case == "invalid" else setting + "\nchallenge_replays: propose"))
+        assert promotion_notes(run, 1) == (original if case == "prior" else [])
+        return
+    if case == "foreign":
+        method(repo, "EXP-999-trial")
+        assert not promotion_notes(run)
+        context.write_text(enabled.replace("advisory", "required"))
+        assert not promotion_notes(run, 1)
+        return
+    if case == "mixed":
+        proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
+        first = proof.read_text().splitlines()[-1]
+        second = register(run, plain=True)
+        (folder.parent / second / "challenge.json").write_text("{}")
+        run("trial", "--phase", "04", "--close", second, "--result", "bad", "--disposition", "kept", plain=True)
+        method(repo, second)
+        proof.write_text(proof.read_text() + first.replace("G1", "G2") + "\n")
+        assert promotion_notes(run) == original
+        return
+    report = json.loads((folder / "execution.json").read_bytes())
+    obs = json.loads((folder / "observations.json").read_bytes())
+    reductions = json.loads((folder / "reductions.json").read_bytes())
+    row = reductions["rows"][0]
+    reference = next(x for x in obs["rows"] if x["id"] == row["id"] and x["subject"] == "reference")
+    if case == "missing":
+        obs["rows"].remove(reference)
+    if case == "wrong":
+        reference["observed"] = row["observed"]
+        reductions["rows"].append(dict(row, subject="reference"))
+    if case == "matching":
+        next(x for x in obs["rows"] if x["id"] == row["id"] and x["subject"] == row["subject"])["observed"] = row["expected"]
+        reductions["rows"].remove(row)
+    if case in ("truncated", "incomplete"):
+        report["truncated"] = True
+        if case == "incomplete":
+            row["incomplete"] = True
+    if case == "source":
+        row["source"] = "0" * 64
+    if case == "validation":
+        (folder / "validation.json").write_text("{}")
+    for name, data in (("observations", obs), ("reductions", reductions)):
+        raw = json.dumps(data).encode()
+        (folder / (name + ".json")).write_bytes(raw)
+        report[name + "_sha256"] = hashlib.sha256(raw).hexdigest()
+    (folder / "execution.json").write_text(json.dumps(report))
+    if case == "stale":
+        (folder / "reductions.json").unlink()
+    remaining = promotion_notes(run)
+    ids = [p["replay"]["id"] for p in original if p["replay"]["id"] != row["id"]]
+    assert [p["replay"]["id"] for p in remaining] == (ids if case in ("missing", "wrong", "matching") else [])
+    context.write_text(enabled.replace("advisory", "required"))
+    assert promotion_notes(run, 1) == remaining
+
+
+@pytest.mark.parametrize("setting, code", [("challenge_replays: propose", 0),
+                                           ("challenge_replays: replace", 1),
+                                           ("'challenge_replays': write", 1),
+                                           ('"challenge_replays": propose\nchallenge_replays: propose', 1),
+                                           ("challenge_replays-note: reviewed", 0)])
+def test_promotion_legacy(project, setting, code):
+    repo, run = project
+    method(repo, version=False)
+    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
+    context.write_text(f"---\n{setting}\n---\n")
+    assert not promotion_notes(run, code)
+    assert not list(repo.rglob("*TESTLOCK.json"))
+
+
+@pytest.mark.parametrize("extra, selected", [
+    ("challenge_replays-note: reviewed", False),
+    ("'challenge_replays-note': reviewed", True),
+    ('"challenge_replays.meta": reviewed', True),
+    ("challenge_replays/other: reviewed", False),
+])
+def test_promotion_other_keys(project, executions, extra, selected):
+    repo, run = project
+    trial = register(run, plain=True)
+    shutil.copytree(executions[17], repo / "trials/04" / trial, dirs_exist_ok=True)
+    run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
+    method(repo, trial)
+    context = fault_context(repo, trial, None, "advisory")
+    setting = "'challenge_replays': \"propose\" # selected\n" if selected else ""
+    context.write_text(context.read_text().replace("trial_home:", extra + "\n" + setting + "trial_home:"))
+    assert len(promotion_notes(run)) == (2 if selected else 0)
+
+
+def test_promotion_guidance():
+    roots = [ROOT / "skills/phase/process-phase"]
+    roots.extend(ROOT / "plugins" / provider / "skills" / skill
+                 for provider in ("dvtm", "dvtp") for skill in ("process-phase", "process-roadmap-phase"))
+    for root in roots:
+        template = root / "templates/PROVE.md"
+        text = template.read_text()
+        assert "references/trials.md" in text and "references/specify.md" in text, template
diff --git a/tests/test_plugin_parity.py b/tests/test_plugin_parity.py
index 20dd19a8..801394b5 100644
--- a/tests/test_plugin_parity.py
+++ b/tests/test_plugin_parity.py
@@ -747,3 +747,18 @@ def test_parity_challenge_validation(repo, provider, anchor):
     rebuild(repo)
     done = run_probe(repo, "phase_tool", provider)
     assert done.returncode == 1 and "challenge" in done.stderr
+
+
+@pytest.mark.parametrize("provider", SIDES)
+@pytest.mark.parametrize("anchor, change", [
+    ('expected_sha256=_challenge_digest(reduction["expected"])', 'expected_sha256="0" * 64'),
+    ('elif locked_fx[path] != current_fx[path]:', 'elif False:'),
+])
+def test_parity_challenge_promotion(repo, provider, anchor, change):
+    script = repo / "skills/phase/process-phase/scripts/phase_tool.py"
+    text = script.read_text()
+    assert text.count(anchor) == 1
+    script.write_text(text.replace(anchor, change))
+    rebuild(repo)
+    done = run_probe(repo, "phase_tool", provider)
+    assert done.returncode == 1 and "promotion" in done.stderr
- C3. Relevant dependencies follow.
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


def _challenge_digest(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
    return hashlib.sha256(raw.encode()).hexdigest()


def _execution_require(condition):
    if not condition:
        raise ValueError("invalid execution evidence")


def _execution_fields(value, keys):
    _execution_require(isinstance(value, dict) and value.keys() == set(keys.split()))


def _execution_source(folder, name, expected):
    path = folder / name
    _execution_require(path.is_file() and not path.is_symlink()
                       and hashlib.sha256(path.read_bytes()).hexdigest() == expected)


def _replay_deletions(value, steps):
    """Check the saved deletion sequence without loading any subject code."""
    _execution_require(isinstance(steps, list))
    result = dict(value)
    for step in steps:
        if step == "remove-note":
            del result["note"]
        else:
            match = re.fullmatch(r"remove-event-(0|[1-9][0-9]*)", step)
            _execution_require(match and isinstance(result["events"], list))
            index = int(match[1])
            events = result["events"]
            _execution_require(index < len(events))
            result["events"] = events[:index] + events[index + 1:]
    return result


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


def _challenge_manifest(folder, trial, pin=None, *, proposals=None):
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
    if proposals is not None:
        proposals.extend(_replay_proposal(manifest=manifest, execution=execution["report"],
                                          variations=execution["variations"], reduction=row)
                         for _, row in sorted(execution.get("candidates", {}).items()))
    return status, counts


def _replay_settings(front):
    """Recognize only the flat setting itself, including malformed quoting for validation."""
    return [line for line in front or [] if re.match(r"""^['"]?challenge_replays['"]?\s*(?::|$)""", line)]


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
                proposals = [] if replay_settings and notes is not None and trial not in invalid else None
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
                           or _replay_settings(split_frontmatter(context_text)[0])):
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

The work from `f263dceef756241fbe8c5027c378292926a5ebd8` to the working tree at `bb72e4d00724`. Its diff is `.planning/milestones/prove-experiments/notes/reviews/phase-5-r2/diff.patch`.
- new: .planning/milestones/prove-experiments/evidence/phase-5/reach.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/prove-experiments/evidence/phase-5/replay.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/prove-experiments/evidence/phase-5/verification.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prove-experiments/notes/reviews/phase-5-r2/diff.patch` | `1de3f0361a0f57d3502bfbf884a702ed3d4699a5b9a0f1d0cbd05b66c28a5476` |
| `.devtools/components/COMPONENTS.md` | `162507094b4eb8adce33639e80c6d8fa82716b8e0a84d84588e0177a80abf20d` |
| `.devtools/components/modules/_root.md` | `a592c28a73375b4a56c5a98483e7192429766282114f04516edc2ea9d73d2adf` |
| `.devtools/components/modules/skills.md` | `d4c2f5a9f6d9ede3aeb3a7e59b6f3dbfb3b8fd7f563527052567c6ed43ce5a73` |
| `.devtools/reach-evidence.json` | `5ec442bd38601b82595fb062026b2401ec4b9a02e80b31a4f6ffbf1d124b44c0` |
| `.planning/milestones/prove-experiments/notes/phase-5-REACH-START.json` | `314138c2d93d396f6f02c1e7be3e63cbe51691cc140f16fa7e10356678d77b73` |
| `.planning/milestones/prove-experiments/notes/phase-5-corpus/README.md` | `5754ec805853d7dcc52e49538f60d02453bb0062af8961dc081a1b1c73a74e32` |
| `.planning/milestones/prove-experiments/notes/phase-5-corpus/answers.json` | `12d31746d038200563222f75d871c5503d9aa5057c648255f1bdbb1412ab8f2b` |
| `.planning/milestones/prove-experiments/notes/phase-5-corpus/controls.json` | `914e9851449615bd510921f409e3969797b02ceae9a599284c8282520e035bdc` |
| `.planning/milestones/prove-experiments/notes/phase-5-readiness.json` | `ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c` |
| `.planning/milestones/prove-experiments/notes/phase-5-ruling.md` | `746cc5ba13a05f19f836e6741963328de11c00597f7c3fa6918095ed9c9a54e9` |
| `.planning/milestones/prove-experiments/notes/phase-5-spec.md` | `ff68638647af0dcb6f8754a8d5f297ed1c574375894c073a8261945bf5997289` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-5-r1/BRIEF.md` | `e0a2c384087bb8c13677c8db3320e7aafaf67548bfbf0ed84dfe377c5324cffa` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-5-r1/FINDINGS.md` | `964e5b4477e6463b741d214d6054d22e5ae251f8147b812195e93b6f19516974` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-5-r1/brief.json` | `0bddb4697db3b288e53bd6449cddd48aa681c613e13bd1c17d874fc2a9575118` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-5-r1/diff.patch` | `03547d624d923980e0a7562e1440d91889895a6a9b92cf649fa31b09ed0470a2` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-5-r1/review.md` | `ee66eb974297c9485071274a2122762dc411f6522dd107737e59e1a59df6b62f` |
| `.planning/milestones/prove-experiments/notes/reviews/phase-5-r1/run.json` | `ec0ccc59ba34b6f4cc09fc0c0588b6ece8b07d318691f100e1f9bb5a5c72431b` |
| `devtools/PLUGIN_VERSION` | `49183d52c74b9a531afbf60bd254336851b09df2698d4156164845b522b8f708` |
| `devtools/ci_local.sh` | `c8f28be2c08260e344ccd7e73bf3660e4dfe1a15215570cbe0fc0b9eb0293d07` |
| `devtools/plugin_parity.py` | `92d47c6b2537ce69f2f6dd0edd387f6f8e783946459ae2a2e336c567951f5ff4` |
| `devtools/release_plugins.py` | `0122173ab73905369d0ae5c95b55517c065fb015b9242a531b85327639a28bbf` |
| `docs/phase.html` | `2680c53a741bc37238a53706576d9ccca04ea3a1821d6954573cde57e176319e` |
| `examples/prove-lending/regression/README.md` | `99df2aa658b119e3063413fae12003e9de07271f46799845a6a4c6f12e74b298` |
| `examples/prove-lending/regression/p04_helpers.py` | `972976fb073c6ca6c790aa7906af73516df7a654ff14ccd2f37235dbd8b8799d` |
| `examples/prove-lending/regression/review.py` | `afa083917f51f064e91ccef918a781bac20441926a2108761e14651bf75c4dc1` |
| `examples/prove-lending/regression/test_checkout.py` | `05517f1fb90ffdbc5ecb355399557dcb293e08b41f304e498fc6d82acc814e8d` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `9c9f989913aec84aa48e37adca9f14ad11dc98b7da93790bf84a5ae8a1c36639` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `085b2f464dc8d41dcf2d5bc54a16ea2fb87229266a986b7853a080a1d4964456` |
| `plugins/dvtm/skills/process-phase/references/specify.md` | `fab95277a8a25027eb91d999f45b38a01a90d51c8baf11bfde36dd46090a00ae` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `20343169ead939929d047599cbc4c2853d810b66384b8c7365da16a1ff77df5a` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `5ba93d2ff178b3bb7eb583758a1fe550a5505590eaf38b031836afebe93e69e0` |
| `plugins/dvtm/skills/process-phase/templates/PROVE.md` | `a02a65deb3a492c086077a33c6b4bde3fe05ad80b9ed125387c34ca6b834bda9` |
| `plugins/dvtm/skills/process-roadmap-phase/references/specify.md` | `fab95277a8a25027eb91d999f45b38a01a90d51c8baf11bfde36dd46090a00ae` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `20343169ead939929d047599cbc4c2853d810b66384b8c7365da16a1ff77df5a` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `5ba93d2ff178b3bb7eb583758a1fe550a5505590eaf38b031836afebe93e69e0` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PROVE.md` | `a02a65deb3a492c086077a33c6b4bde3fe05ad80b9ed125387c34ca6b834bda9` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `a60e90c4d87ff7a50867f8444821a68049d75745299a7972b585fb9d29e364f4` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `085b2f464dc8d41dcf2d5bc54a16ea2fb87229266a986b7853a080a1d4964456` |
| `plugins/dvtp/skills/process-phase/references/specify.md` | `46888e82deeab786602e94ae3d358a63bd03a66e32a3f305885acff4ccebc3f2` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `20343169ead939929d047599cbc4c2853d810b66384b8c7365da16a1ff77df5a` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `5ba93d2ff178b3bb7eb583758a1fe550a5505590eaf38b031836afebe93e69e0` |
| `plugins/dvtp/skills/process-phase/templates/PROVE.md` | `a02a65deb3a492c086077a33c6b4bde3fe05ad80b9ed125387c34ca6b834bda9` |
| `plugins/dvtp/skills/process-roadmap-phase/references/specify.md` | `46888e82deeab786602e94ae3d358a63bd03a66e32a3f305885acff4ccebc3f2` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `20343169ead939929d047599cbc4c2853d810b66384b8c7365da16a1ff77df5a` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `5ba93d2ff178b3bb7eb583758a1fe550a5505590eaf38b031836afebe93e69e0` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PROVE.md` | `a02a65deb3a492c086077a33c6b4bde3fe05ad80b9ed125387c34ca6b834bda9` |
| `skills/phase/process-phase/references/specify.md` | `e6f25d3d77541c583f73d8224c05c7a1defa29b460fbad3e8e415853110b947b` |
| `skills/phase/process-phase/references/trials.md` | `495c92c20e9b71b476b716d61d35c5224dd991f3eba5b43644cd26eb7f2fa40a` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `5ba93d2ff178b3bb7eb583758a1fe550a5505590eaf38b031836afebe93e69e0` |
| `skills/phase/process-phase/templates/PROVE.md` | `a02a65deb3a492c086077a33c6b4bde3fe05ad80b9ed125387c34ca6b834bda9` |
| `tests/fixtures/plugin-parity/cells.json` | `79f2bb9326fbf6e8ba6b773f91d9fbc101249f7ab16560139df51df3d186a368` |
| `tests/test_phase_trials.py` | `e24c48cfb73c37bf0840269262432252b246a98afd8072031a9b7cbc99714035` |
| `tests/test_plugin_parity.py` | `c353677849ce39376dd724804bc91d2ed778cc07f82c3c7a62806dce214c4ec8` |
| `.planning/milestones/prove-experiments/evidence/phase-5/reach.json` | `3667c8e3d048d725fb2e5b35fa42f503756c7d025d42a2d72d9b73dfa204343c` |
| `.planning/milestones/prove-experiments/evidence/phase-5/replay.json` | `e9b84a72d5b4aed45e8dba1268634ef7921f909740aeb0eb359067347d770f39` |
| `.planning/milestones/prove-experiments/evidence/phase-5/verification.json` | `0c2716bc2c9d8cecd2dcd1c00912c02ce053dbc011e14e36e821fcf2f9413c5e` |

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
