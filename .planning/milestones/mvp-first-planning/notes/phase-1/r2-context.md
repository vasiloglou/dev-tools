# Phase 1 · focus for the repair review

The initial reviewer reported truncated context in F4. The following historical excerpts omit trailing spaces on empty diff lines for display. Apply the new diff in this round to these starting points. The full spec is the approved one in 44ba0b73. Tests and history rules below are from 3bf218ec. The prior review did not execute the examples.

## Approved spec

~~~~markdown
# Phase 1 · Prove one useful result before expanding

## 1. Status

The owner approved the revised plan in 001-plan.md. Phase 1 received delegated approval (auto=true) on 2026-12-13. See phase-1-gate.md for the exact inputs. Implementation awaits measured entry.

## 2. Provenance

[Milestone plan](mvp-first-planning-plan.md) §§0–10, [#146](https://github.com/vasiloglou/dev-tools/issues/146) proposal 4 and the owner's December 13 request to emphasize a fast MVP followed by additions. Based on `f1b498de` and the 0.2.14 disposable-project observations in plan §1. No review opinion covers this spec. The released planning skill requires this draft. The proposed change to drafting order applies to future runs. The plan review placed roadmap delivery in phase 2 (F4). This draft covers the milestone path in both installations.

## 3. Obligations

| Source | Required result | Discharge |
|---|---|---|
| §§0–4 O1, C1–C2 | First demonstration, recovery and one addition across both plugins | §§5–8 A–D |
| §9 phase 1 | “`tests/test_tools.py -k mvp_first` must show a failed milestone demonstration blocking expansion, a successful demonstration admitting one addition, unchanged legacy replay and refusal of a fresh omission in both plugins.” | §8 A–D |
| §§1, 5 O5 and parity close | Shared implementation, historical replay, paired observations, guidance and pins | §§4, 6, 8 D–E |
| §6 R1–R5 | Counterexample for each failure | §8 A–E |
| §§7–8 and §10 D1–D2 | Scope, delegated gates, evidence and decisions | §§7–11 |

## 4. Standing rules

| Binding rule | Application |
|---|---|
| Prove the core first | §5 shows the complete example. Case A breaks the output. |
| Keep each obligation with its consumer | Only the scanner, filter and approval fixtures belong here. Subsequent phases own their own controls. |
| Preserve the approved contract | B retains the original invocation and limits follow-on work. D covers legacy and delegated boundaries. |
| Reuse existing evidence | Verify the named requirement in the original phase record. No new test runner. |
| Every feature ships in both plugins | The same source, paired success and refusal, no transitional map. Case E. |
| A script change comes with a test | §6 readers and §8 cases A–E. Show red before implementation. |
| The plugins are rebuilt, and released under a new version | Run the project bump, review regenerated files and check parity. No tag. |
| A wording change says what prompted it | Cite #146 and the two baseline observations in the change description. |
| Shared skills stay general | The scanner is test data. Product guidance accepts any observable deliverable. |
| Both agents read the same file | Test Claude Code and Codex paths, canonical entries, routing guards and aliases. |
| Captures on the site are real output | Retain unaffected captures. Replace any changed example output from an actual installed run. |
| The page that describes it is updated too | Edit `docs/milestone.html` with the milestone behavior. Phase 2 owns `docs/phase.html`. |

## 5. Goal

In a disposable project, freeze a folder containing `a.txt` and `b.csv`. The first command `python scan.py sample` must exit 0 and print both names in that order, one per line. Returning just one name with exit 0 must fail the locked example. Only after the first proof may the next approved addition implement `python scan.py sample --suffix .txt`. It must exit 0 with only `a.txt`. The original invocation must still work. No export facility, filter fixture framework or later-phase planning machinery is needed to list the files. This milestone's first-result checkpoint is the first focused run after the minimal change to admission. Compare against the pre-change refusal cases before extending the work.

## 6. Design

### Reuse decisions

Search receipts are under `.devtools/components/receipts/`. The project index covers 38 of 38 modules with no external entries. The index review flagged one older description in unrelated `cleanup.scan`. A search of HEAD, origin/main and the parity branch found the thin first plan in the roadmap guidance. No existing shared core-path declaration surfaced.

| Capability and queries | Receipt IDs | Decision |
|---|---|---|
| Milestone order · `milestone plan approval dependencies`, `verify milestone obligations coverage` | `774fd4b578314939aa4aa517168eb47b`, `c765a5f3043249d9942a6080c8e5e383` | Adapt `phase.state` in `milestone_state.py`. Decision `b3aea122bf954303ab3aa3b688908ed7`. |
| Installation behavior · `paired plugin parity`, `installation behavior refusal` | `6f407a1dcbf449719dcfeb96589912a4`, `a40f0465d0fa4fa8a79ed7ed22fe6d44` | Adapt `plugins.parity` in `devtools/plugin_parity.py`. Decision `8505569b790e40d79b4dffd1255c6e3b`. |

### Minimum contract

The planning skill owns the strategy. Show the first example, time budget, mandatory constraints and deferred items before detailing the first unit. Explain each extra core prerequisite. Reuse evidence from the real example. When no result is available by the checkpoint, stop adding work and report the shortest recovery. Do not invent elapsed time. One proof can be sufficient for the entire approved scope.

**Milestones.** In the proposed new format put one JSON declaration on a physical line in the plan, alongside the existing close selection when native progress is used. Illustrative input for the scanner follows.

```text
dvt-mvp {"version":1,"outcome":"List all files","core":["phase-1"],"requirement":"LIST","command":"python -m pytest -q tests/test_scan.py::test_lists_files","expected":"a.txt and b.csv in order","checkpoint":"first focused run"}
```

Use `Milestone.binding(self, rev)` to check the declaration against the approved plan and the existing `dvt-close` phase order for native runs. In `Milestone.coverage(self, rev, receipt, spec)` check the final core phase's named requirement and exact focused command. Require the core IDs to form a nonempty unique prefix of the required sequence. Each successive core unit must depend on the previous one. The first and all later additions require verified completion of the terminal core unit, directly or transitively. A single core unit may finish the milestone. Read historical inputs at their original revisions. Continue using `Milestone.completion` and the existing successful requirement evidence. A free-standing status sentence cannot release the next phase.

Apply the same sequencing in `start-milestone`, `process-milestone` and direct milestone phase guidance, including on resume. In a sync-only milestone the driver checks the recorded command, result and owner ruling. Keep native progress optional and report this difference in enforcement. A stated expected output is an owner-readable criterion. Its executable test judges the output.

**Compatibility (r1 F1).** For live native admission require a single well-formed `dvt-mvp` declaration unless the owner has pinned an older approval. Proposed upgrade input in the existing planning root's `PROJECT.md` is one line `dvt-legacy-base {"commit":"<full pre-upgrade Git ID>"}`. This is an explicit owner decision for the project. Use the committed original pin, require ancestry and compare both the canonical plan and latest approving record with their exact blobs at that base. Only an unchanged pre-existing unmarked pair can use the earlier rules. A new, amended or stripped declaration cannot fall back. Distinguish legacy status in the report. Preserve replay of already completed phases at their original revisions and do not rewrite prior approvals. Exercise both pending and active upgrades before adoption.

**Delivery.** Update milestone start, coordinator, direct phase and the record reference. Extend `Probes.milestone_state(self, path)` and review the catalog, inventory and pins in plan §5. Preserve the roadmap probes. No new export is planned.

## 7. Decisions

| ID | Ruling and cost | State |
|---|---|---|
| D1 | Default to the first observable outcome for new plans. Detailed milestone specs follow settled scope. This moves work from initial planning to the first approved phase. | delegated approval (auto=true), 2026-12-13 |
| D2 | Use existing milestone completion for the proof. A project retaining unmarked approvals supplies a one-time historical base, which avoids guessing age from a missing field. | delegated approval (auto=true), 2026-12-13 |
| D3 | Approve the small corpus in §8 before implementation. A prose-only ruling would leave compatibility and refusal semantics less precise. | delegated approval (auto=true), 2026-12-13 |

## 8. Tests and verification selection

Proposed cases in `tests/test_tools.py`, parameterized over both installations and clients. Exercise the actual tool in disposable projects. Positive commands exit 0. Negative workflow commands must exit 1 with the named reason, without advancing state or changing branches. A test that only detects an unknown argument is insufficient.

| Case | Test and observation |
|---|---|
| A · C1, C2, R1 | `test_mvp_first_milestone` accepts the one-phase path and a necessary two-phase prefix. Refuse missing, empty, repeated, later-only or optional IDs, mismatched commands and incomplete dependencies. A zero-exit scanner missing one file makes its focused test exit 1 and blocks the addition. Repair it, observe exit 0 and admit the filter. |
| B · C2, R2 | `test_mvp_first_increment` keeps the original listing and filter checks green, preserves unselected export as deferred and refuses to treat the core result as completion with a required addition outstanding. |
| C · C1, R3 | `test_mvp_first_resume` refuses a direct later-phase start on missing core completion, changed evidence or a stale spec. Exercise resumption after valid proof with a transitive dependency and no extra planning round. |
| D · C1–C2, R3–R4 | `test_mvp_first_compatibility` replays previous completions, accepts pinned unmoved older rulings and refuses a fresh omission, nonancestor, altered pin or downgrade. Check manual and delegated scope, sync-only instructions and budget recovery by reading the delivered protocols separately. |
| E · O5, R5 | In `tests/test_plugin_parity.py` mutate one installation to accept a missing proof. The parity check must exit 1. Restore it and require the isolated success and refusal cases in both. |

Use the phase 1 command in plan §9 first. Its pytest exit must be 1 on the reproduced defect, then 0 after implementation. Run `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or verified_native or progress_cross_project_and_plan_gate'` for affected historical callers. Run the same pytest prefix with `tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'` for packaging and sync. Require exit 0.

Follow project gates for the version bump, regenerated plugins, index write and strict check, merge-base parity, local parity and applicable reachability and commit checks. Record actual outputs. Defer the full matrix to milestone close. No live model qualification or paid trial is selected. Reuse existing results while their inputs remain current.

## 9. Outside phase 1

Roadmap delivery, review enforcement, premise validation and measurement reports belong to later phases. Keep plan §7 exclusions. No automatic adoption, review launch, new capture setup, external action or release.

## 10. Size

Estimated added lines after narrowing scope are 100–165 for milestone checks, 15–35 for parity probes, 125–205 for tests, 25–55 for fixtures and 40–75 for guidance. Count generated output separately. Reconsider the design at the first focused run if the example needs more infrastructure.

## 11. Approval instrument

Use the [corpus](phase-1-corpus/README.md) and its sample files. Keep the [answer key](phase-1-answers.json) separate for blind review. The executable harness follows approval. No optional spec review. Include the phase notes, component receipts and decisions, and the shared and generated surfaces in §§4–8 in phase scope. The approved plan and its independent review remain separate evidence.
~~~~

## Pre-repair approval history and prerequisite preservation

~~~~python
    def state(self, revision):
        binding, receipt, latest = self.approval_at(revision)
        previous, versions = None, {}
        clarified = set()
        for rev in self.git.history(revision, self.approval):
            _, row, sha = self.approval_at(rev)
            parent = self.git.parent(rev, "BAD_APPROVAL")
            require(row["previous"] == previous and sha not in versions
                    and self.matches_previous(parent, self.approval, previous)
                    and all(row[k] == receipt[k] for k in ("branch", "base_branch")),
                    "BAD_APPROVAL", "approval history must retain the unit and cite the previous receipt")
            if previous:
                old = versions[previous]
                if "verification" in old:
                    require(old["verification"] == row.get("verification"), "VERIFICATION_REQUIRED",
                            "keep the approved verification contract through amendments")
                if "execution" in old:
                    past = old["execution"]
                    require("execution" in row and row["execution"]["base"] == past["base"]
                            and encode(row["execution"]["waves"][:len(past["waves"])]) == encode(past["waves"]),
                            "BAD_EXECUTION", "preserve approved waves and append a new wave for a gap")
                    spec = self.read(rev, self.spec, "NO_SPEC")
                    if spec.rstrip().split(b"\n")[-1] == b"dvt-clarification " + previous.encode():
                        renewed = ("previous", "spec_sha256", "ruling_sha256", "delegation_sha256")
                        require(encode(old | {k: row[k] for k in renewed}) == encode(row),
                                "BAD_EXECUTION", "changed scope requires a gap, not a clarification")
                        clarified.add(previous)
                    else:
                        clarified.clear()
                if "acceptance" in old:
                    require("acceptance" in row and old["acceptance"]["cases"].keys() <= row["acceptance"]["cases"].keys(),
                            "BAD_ACCEPTANCE", "amendments must retain the acceptance gate and selected cases")
                require(all(all(i in row["obligations"].get(key, []) for i in ids)
                            for key, ids in old["obligations"].items())
                        and all(row["requirements"].get(k) == v for k, v in old["requirements"].items())
                        and all(row["dependencies"].get(k) == v for k, v in old["dependencies"].items())
                        and all(p in row["paths"] for p in old["paths"]),
                        "BAD_APPROVAL", "amendments must retain earlier obligations, gates, dependencies and paths")
            previous = sha
            versions[sha] = row
        require(previous == latest, "BAD_APPROVAL", "approval not in the current history")
        status, checkpoint, start, activation = self.checkpoint(revision, versions, latest)
        return State(binding, receipt, latest, status, checkpoint, start, activation, frozenset(clarified))

~~~~

## Original test and delivery controls

~~~~diff
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index dac74e3c..95e5b0ea 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -91,7 +91,7 @@ WORKFLOW = ".github/workflows/gates.yml"
 WORKFLOW_SHA256 = "9bf8acbae1f2d5d69d54e0e1227989efb127bc3b80922542e71a2ed169a18dc0"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "4d98625d6860dfa723794ad6fb70a22ba8c006e5e466d4b9e1d9ee551a26d762"
+CASE_SHA256 = "0829046c2ac825a644ff9d7e7c062523ca407ea64506d6d4d28ca6a8a566ba76"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap"},
@@ -480,6 +480,14 @@ def exercise_route(project, plugins, provider, mode, client):
     return normalized, effects


+SAMPLE_PLAN = """# Plan
+## 4. Phase 1
+O1 List tracked sources
+dvt-mvp {"version":1,"outcome":"List sources","core":["phase-1"],"requirement":"LIST","command":"git ls-files src/sample.py","expected":"src/sample.py","checkpoint":"first run"}
+dvt-close {"phases":["phase-1","phase-2"],"questions":[],"requirements":{"exit":"git ls-files"},"slow":{"command":"pytest tests"}}
+"""
+
+
 def milestone_setup(project, plugin, client):
     """Read a native plan gate, then request an unapproved unit in the same checkout."""
     env = environment(project.parent)
@@ -487,7 +495,7 @@ def milestone_setup(project, plugin, client):
     (home / "notes").mkdir(parents=True)
     (project / ".planning/PROJECT.md").write_text("# Disposable project\n")
     plan = home / "notes/sample-plan.md"
-    plan.write_text("# Plan\n## 4. Phase 1\nO1 Read Git state\n")
+    plan.write_text(SAMPLE_PLAN)
     name = plan.relative_to(project)
     checksum = digest(plan.read_bytes())
     (home / "001-plan.md").write_text(f"""---
@@ -517,16 +525,18 @@ None
            "commit", "-qm", "Record fixture plan", env=env)
     before = _snapshot(project.parent)
     answers = []
-    for unit, code in (("sample", 0), ("missing", 1)):
+    for unit, phase, refusal in (("sample", "phase-1", None), ("missing", "phase-1", "NO_PLAN"),
+                                 ("sample", "phase-3", "BAD_PLAN")):
         tool = plugin / "skills/process-phase/scripts/phase_tool.py"
         out, _ = invoke(project, sys.executable, "-I", "-S", "-B", tool, "milestone", "setup", "--name", unit,
-                        "--phase", "phase-1", "--harness", client, "--format", "json", env=env, code=code)
+                        "--phase", phase, "--harness", client, "--format", "json", env=env, code=int(bool(refusal)))
         require(_snapshot(project.parent) == before, "milestone setup changed project files")
         reply = json.loads(out)
-        if code:
-            answers.append(observed(reply["error"]["code"], "NO_PLAN"))
+        if refusal:
+            answers.append(observed(reply["error"]["code"], refusal))
         else:
             data = reply["data"]
+            observed(data["legacy"], False)
             answers.append(observed([data["target"], data["status"], data["plan_sha256"]],
                                     ["sample/phase-01", "plan_approved", checksum]))
     return {"milestone": answers}
@@ -941,10 +951,26 @@ class Probes:
         return entry["id"], denied["error"]["code"]

     def milestone_state(self, path):
-        read = load(path)["record_header"]
+        state = load(path)
+        read = state["record_header"]
         header = "---\nstation: phase-1\ngates:\n  - command: check\n    exit: 0\n"
-        return (observed(read(header), {"station": "phase-1", "gates": [{"command": "check", "exit": "0"}]}),
-                refused("duplicate or misplaced", read, header + "station: phase-2\n"))
+        good = observed(read(header), {"station": "phase-1", "gates": [{"command": "check", "exit": "0"}]})
+        duplicate = refused("duplicate or misplaced", read, header + "station: phase-2\n")
+        db = state["Checkout"](self.root, None)
+        receipt = dict(obligations={"O1": ["LIST"]}, requirements={"LIST": "git ls-files src/sample.py"},
+                       dependencies={}, paths=["src/sample.py"])
+        spec = "O1 LIST\ngit ls-files src/sample.py\n"
+        first, later = [state["Milestone"](db, ".planning", "sample", p) for p in ("phase-1", "phase-2")]
+        for unit in (first, later):
+            unit.contracts[db.head] = state["core_contract"](SAMPLE_PLAN.encode(), unit.phase)
+        observed(first.coverage(db.head, receipt, spec), None)
+        try:
+            later.coverage(db.head, receipt, spec)
+        except state["Refusal"] as exc:
+            missing = observed(exc.args[0], "DEPENDENCY")
+        else:
+            raise ValueError("missing refusal: DEPENDENCY")
+        return [good, first.contracts[db.head]["requirement"]], [duplicate, missing]

     def coder_pool(self, path):
         tool = load(path)
@@ -1122,8 +1148,8 @@ def route_observations(lane, cell, result):
     for event in events:
         if isinstance(event, dict):
             if "milestone" in event:
-                positive, negative = event["milestone"]
-                require(positive[:2] == ["sample/phase-01", "plan_approved"] and negative == "NO_PLAN",
+                positive, *negative = event["milestone"]
+                require(positive[:2] == ["sample/phase-01", "plan_approved"] and negative == ["NO_PLAN", "BAD_PLAN"],
                         "missing native setup controls")
                 actual.append(("milestone", 0))
             else:
diff --git a/skills/phase/process-phase/scripts/phase_verification.py b/skills/phase/process-phase/scripts/phase_verification.py
index f9910835..5253d28a 100644
--- a/skills/phase/process-phase/scripts/phase_verification.py
+++ b/skills/phase/process-phase/scripts/phase_verification.py
@@ -525,14 +525,9 @@ def question_sweep(questions, sweep):
 def close_check(m, state, rev):
     db = m.git
     plan = m.read(rev, m.plan, BAD)
-    declarations = [line for line in plan.decode().split("\n") if line.strip().startswith("dvt-close")]
-    require(len(declarations) == 1 and declarations[0].startswith("dvt-close "), BAD,
-            "bind one dvt-close selection in the approved milestone plan")
-    contract = document(declarations[0].removeprefix("dvt-close ").encode(), BAD)
+    contract = close_selection(plan, BAD)
     require(contract.keys() == {"phases", "requirements", "questions", "slow"}
-            and isinstance(contract["phases"], list) and contract["phases"] and contract["phases"][-1] == m.phase
-            and all(text(p) and re.fullmatch(PHASE, p) for p in contract["phases"])
-            and len(set(contract["phases"])) == len(contract["phases"])
+            and contract["phases"][-1] == m.phase
             and isinstance(contract["questions"], list) and all(map(text, contract["questions"])),
             BAD, "name the required phases, terminal phase, questions and exit gates")
     validate_commands(contract["requirements"], contract["slow"])
@@ -555,6 +550,9 @@ def close_check(m, state, rev):
             peer = Milestone(db, m.unit["planning_dir"], m.name, scope)
             proof = peer.completion()
             require(proof.details["record_sha256"] == digest(m.read(rev, path, BAD)), BAD, "stale phase record")
+            core = m.contracts[rev]
+            if core and scope == core["core"][-1]:
+                require(proof.core == core, "DEPENDENCY", "the completed core must prove the approved dvt-mvp")
         body = m.read(rev, path, BAD).decode().replace("\r\n", "\n").partition("\n---\n")[2]
         section = check_sections(body, scope if scope in phases else "plan")["## Open questions"]
         questions.update(line.strip() for line in section.splitlines() if line.strip() not in ("", "None."))
diff --git a/tests/fixtures/plugin-parity/cells.json b/tests/fixtures/plugin-parity/cells.json
index 44e4127a..75049e41 100644
--- a/tests/fixtures/plugin-parity/cells.json
+++ b/tests/fixtures/plugin-parity/cells.json
@@ -137,8 +137,8 @@
     },
     "milestone": {
       "mode": "milestone",
-      "positive": "Resolve the two coordinators and read the gate of a native numbered record",
-      "negative": "Refuse duplicate record fields and missing spec or ruling instructions",
+      "positive": "Resolve the two coordinators, read a native numbered record and bind the first listing check",
+      "negative": "Refuse duplicate record fields, missing spec or ruling instructions, unselected phases and additions without core proof",
       "owners": {
         "skills/start-milestone/SKILL.md": "Check the existing plan gate",
         "skills/process-milestone/SKILL.md": "attest-close",
@@ -398,12 +398,12 @@
     },
     "skills/phase-tests/references/examples.md": "6255f2070ecea2a973a1233c469dd74db21b000f1bd8f3becdeb530bd9dbc23e",
     "skills/process-milestone-phase/SKILL.md": {
-      "dvtp": "e28aa8d486410de80fde6c570ff3eca17d702e296ce2abb5085017708825cb82",
-      "dvtm": "ab40f8b824fa62161eaf26a1b22ba9143ac70f8a9dae009dbefb91e7f0e487e1"
+      "dvtp": "0ea4b35a41cd6f774eebde18c7dcb7486efec67f606ac343c391638d19c248f1",
+      "dvtm": "e7e448fa68ddb8d99272fa2a6c8f9baa886a4aefc2e33e61e30f9e9750c3642f"
     },
     "skills/process-milestone-phase/references/agent-delegation.md": "820a8f256d3b5f3b9b10eae7482752b2f96620fae3802a027204c8266da65164",
     "skills/process-milestone-phase/references/architect-overrides.md": "468d535ea4216e7974ef2c285677088dd5ab976782f591d7dea0d21d70180638",
-    "skills/process-milestone-phase/references/milestone-record-format.md": "996d893a53c8986eb5237d71876e9745d82e3265358d6a5eee7660471b571ddc",
+    "skills/process-milestone-phase/references/milestone-record-format.md": "ce8e9344606d79e7abd0854dd46cbda9a98b10514fc5c7d1755cd82ed3598881",
     "skills/process-milestone-phase/references/review-and-record.md": "034ad8ce0d410a47eb3398fa8c18a60cf052416b3caa625120e17bf6e819e14d",
     "skills/process-milestone-phase/references/review-convergence.md": "6a7bbf58729302332db99aba16fc4cb20ac5777ca08410fc993e482a01db387e",
     "skills/process-milestone-phase/references/review-tool.md": "3c2fa0c6a6ad04bc767eb7c2324570f92d0eee044ce749068b938ad010b423c4",
@@ -412,8 +412,8 @@
     "skills/process-milestone-phase/references/standing-rules.md": "83b979d30c05d2bb6eebbd790fa331fcada930bc5150ff3d62fd237eb3bb03c9",
     "skills/process-milestone-phase/references/verification-selection.md": "1a772a1e4d1a5afffd5a2c01938d7fd8ecc2b28a8650cc0d49ede34eb4022977",
     "skills/process-milestone/SKILL.md": {
-      "dvtp": "50eeec2c248fcd295eee9360cb4d7be4a7d7d7a9080c778c1407d6df4a99530e",
-      "dvtm": "cbc6446e383076dd6104ed41290df52f5868bc5bb913855d31ad2ee869043e2e"
+      "dvtp": "8a9e4477c7d60bb4016e0af5f410641a65774fcc94692688f14efd7344c42b1a",
+      "dvtm": "f3e833d625db05a3ae38e450ccfdf2f0dadb390ceb7867b20200cfb38c57f06a"
     },
     "skills/process-phase/SKILL.md": {
       "dvtp": "783ca3f5a3a09dbbb7c47943d625195b65c2900c06aa4dabc4641534deb8c3bf",
@@ -433,7 +433,7 @@
       "dvtp": "f1b9a5e0509cbfe1813f38dedc1d804b5fa56459eeb83df3ffff5908b92e3f91",
       "dvtm": "c31829727aecafdbcb4479f312f8cb74b114c8bd1f92c1a96253bc063b6626d3"
     },
-    "skills/process-phase/references/milestone-record-format.md": "996d893a53c8986eb5237d71876e9745d82e3265358d6a5eee7660471b571ddc",
+    "skills/process-phase/references/milestone-record-format.md": "ce8e9344606d79e7abd0854dd46cbda9a98b10514fc5c7d1755cd82ed3598881",
     "skills/process-phase/references/orient.md": "b71053f8fb5e8de06887c151499ffb5ba3232a1bd1fb8a53c534007adf76905b",
     "skills/process-phase/references/plan.md": {
       "dvtp": "58d79e4ff5a1c70247c7ef1dd381b78ba9111be5dee5651b5b0983ec0408a53b",
@@ -544,8 +544,8 @@
     },
     "skills/route-roadmap-phase/agents/openai.yaml": "8619a54e8c098122a7f3881394f84ca89b684366e848233a29ad18b6ec363935",
     "skills/start-milestone/SKILL.md": {
-      "dvtp": "2b8d92ee2d40cbc1abdb46da50198ff9719a9bcc88fea0ba932d402e48924f2f",
-      "dvtm": "c5b34e422150944660a6635b8ba6752d0a65a2bcfe525771e2d38e96d1d0b162"
+      "dvtp": "093bfaf48b2e4c2308a1e99820de8d2817dccb1b6885c4340e390becd94206ac",
+      "dvtm": "f5ffe8180bc7aef4d749e1e1084d951f8d69da351eb87fcd9d5ca8e2e0ffca8e"
     },
     "skills/workflow-routing/SKILL.md": {
       "dvtp": "4c5ae36ac87da129d68cbd4e6d9bf6386db4434abf6145f9968cf72c30adcb61",
@@ -581,16 +581,22 @@
       "UNKNOWN_PHASE"
     ],
     "milestone_state": [
-      {
-        "station": "phase-1",
-        "gates": [
-          {
-            "command": "check",
-            "exit": "0"
-          }
-        ]
-      },
-      "('BAD_RECORD', 'duplicate or misplaced record field: station')"
+      [
+        {
+          "station": "phase-1",
+          "gates": [
+            {
+              "command": "check",
+              "exit": "0"
+            }
+          ]
+        },
+        "LIST"
+      ],
+      [
+        "('BAD_RECORD', 'duplicate or misplaced record field: station')",
+        "DEPENDENCY"
+      ]
     ],
     "phase_selection": [
       [
diff --git a/tests/test_plugin_parity.py b/tests/test_plugin_parity.py
index 12b6e4f9..0be71dff 100644
--- a/tests/test_plugin_parity.py
+++ b/tests/test_plugin_parity.py
@@ -213,19 +213,48 @@ def test_parity_dead_cli(repo, name):
     assert output_state(repo) == before


-def run_probe(repo, name):
+def run_probe(repo, name, provider="dvtp", mutation=""):
     script = """
 import json, runpy, sys
+from pathlib import Path
 gate = runpy.run_path(sys.argv[1])
 probes = gate['probe_requests'](gate['catalog']()[0])
 requests = {p: request for p, request in probes.items() if request[0] == sys.argv[2]}
 assert requests
-print(json.dumps(gate['installed_probes']('dvtp', requests)))
+# Mutate after the byte comparison so only the installed behavior can catch the defect.
+if sys.argv[4]:
+    path = Path('plugins') / sys.argv[3] / min(requests)
+    path.write_text(path.read_text() + sys.argv[4])
+print(json.dumps(gate['installed_probes'](sys.argv[3], requests)))
 """
-    return subprocess.run([sys.executable, "-I", "-S", "-B", "-c", script, RUNNER, name],
+    return subprocess.run([sys.executable, "-I", "-S", "-B", "-c", script, RUNNER, name, provider, mutation],
                           cwd=repo, capture_output=True, text=True)


+def test_parity_mvp_first_missing_proof(repo):
+    path = repo / "plugins/dvtp/skills/process-phase/scripts/milestone_state.py"
+    original = path.read_bytes()
+    mutation = """
+checked = require
+def require(condition, code, message):
+    if code != "DEPENDENCY":
+        checked(condition, code, message)
+"""
+    try:
+        broken = run_probe(repo, "milestone_state", mutation=mutation)
+        assert path.read_bytes() == original + mutation.encode()
+    finally:
+        path.write_bytes(original)
+    expected = json.loads((repo / CELLS).read_bytes())["observations"]["milestone_state"]
+    for side in SIDES:
+        restored = run_probe(repo, "milestone_state", side)
+        assert restored.returncode == 0, restored.stderr
+        assert all(pair == expected for pair in json.loads(restored.stdout).values())
+    assert broken.returncode == 1 and "milestone_state.py:" in broken.stderr, broken
+    assert re.search("missing refusal|got 0|observed 0", broken.stderr), broken.stderr
+    assert re.search("DEPENDENCY|core|LIST", json.dumps(expected[1]))
+
+
 def test_parity_git_warning(repo):
     # Apple Git can warn on stderr before the snapshot tool reports its own refusal.
     name = "skills/components/scripts/ontology_snapshot.py"
diff --git a/tests/test_plugins.py b/tests/test_plugins.py
index 735d472c..fb77cae8 100644
--- a/tests/test_plugins.py
+++ b/tests/test_plugins.py
@@ -1094,8 +1094,16 @@ def test_paired_invocation(installed, side):
         fields, header, body = build_plugins.skill_parts(data, side, path)
         assert header == original_header.replace(b"name: process-phase\n", f"name: {entry}\n".encode(), 1)
         if origin == "dvtm":
-            protocol = protocol.replace(b"process-phase PHASE MILESTONE", b"process-milestone-phase PHASE MILESTONE")
-        assert body.endswith(protocol)
+            # The migrated suffix changed only for the canonical call, MVP checkpoint and delayed spec.
+            boundary = b"\n# Process Phase\n\n"
+            assert body.count(boundary) == 1
+            suffix = body[body.index(boundary):]
+            assert b"process-milestone-phase PHASE MILESTONE" in suffix
+            assert hashlib.sha256(suffix).hexdigest() == (
+                "4b3146232eef2abbd7f4f7c3df7a960ee99a427aeec4dbc011eec82637f2aeab"
+            )
+        else:
+            assert body.endswith(protocol)
         assert ("allowed-tools" in fields) == (origin == "dvtp")
         policy = plugin / POLICY.replace("process-phase", entry)
         assert (not policy.exists() or build_plugins.implicit_invocation(policy.read_bytes())) == (origin == "dvtm")
diff --git a/tests/test_tools.py b/tests/test_tools.py
index a0615141..75fb86cf 100644
--- a/tests/test_tools.py
+++ b/tests/test_tools.py
@@ -4,6 +4,7 @@ import hashlib
 import importlib.util
 import json
 import os
+import re
 import shutil
 import subprocess
 import sys
@@ -5974,7 +5975,10 @@ class ProgressProject:
         reply = json.loads(result.stdout)
         if error:
             assert result.returncode == code and not reply["ok"], reply
-            assert reply["error"]["code"] == error, reply
+            if isinstance(error, re.Pattern):
+                assert error.search(reply["error"]["message"]), reply
+            else:
+                assert reply["error"]["code"] == error, reply
             assert progress_files(self.root) == before
             if message:
                 assert message in reply["error"]["message"], reply
@@ -5997,11 +6001,14 @@ class ProgressProject:
         """Seed a historical /1 checkpoint for tests of its consumers. New starts require /2."""
         status = self.unit("status", name, phase)
         assert status["status"] == "ready" and "verification" not in status
+        self.seed_start(status)
+        return self.unit("status", name, phase)
+
+    def seed_start(self, status):
         fields = ("project", "planning_dir", "milestone", "phase", "head", "approval_sha256")
         checkpoint = dict({k: status[k] for k in fields}, action="start", previous=None)
         (self.root / status["checkpoint"]).write_text(json.dumps(checkpoint, sort_keys=True, indent=2) + "\n")
         commit(self.root)
-        return self.unit("status", name, phase)

     def record(self, name, scope, number, command, files, exit_code="0", output=None):
         home = self.planning / "milestones" / name
@@ -6061,12 +6068,19 @@ None needed for a Git observation.
         ruling.write_text("Spec ruling.\n\ndvt-decision " + json.dumps(decision) + "\n")
         receipt["ruling_sha256"] = progress_digest(ruling)

-    def prepare(self, name="reader", delegated=False, acceptance=None, execution=None, verification=None, close=None):
+    def prepare(self, name="reader", delegated=False, acceptance=None, execution=None, verification=None, close=None,
+                *, unmarked=False):
         notes = self.planning / "milestones" / name / "notes"
         notes.mkdir(parents=True)
         plan = notes / f"{name}-plan.md"
         plan.write_text("# Plan\n## 4. Phase 1\nO1 Read Git state\n### Phase 2\nO2 Report changes\n")
-        if close:
+        if not unmarked:
+            core = dict(version=1, outcome="Read Git state", core=["phase-1"], requirement="REQ-1",
+                        command=FOCUSED, expected="true", checkpoint="first focused run")
+            plan.write_text(plan.read_text() + "dvt-mvp " + json.dumps(core) + "\n")
+            if close is None:
+                close = dict(CLOSE, phases=["phase-1", "phase-2"])
+        if close is not None:
             plan.write_text(plan.read_text() + "dvt-close " + json.dumps(close) + "\n")
         command = f"ruling: owner approved {plan.relative_to(self.root)} sha256 {progress_digest(plan)}"
         gate = self.record(name, "plan", 1, command, [plan], '"n/a -- ruling"')
@@ -6539,7 +6553,7 @@ def test_progress_r1_predecessor(native_progress, defect):

 def test_progress_r1_transitive(native_progress):
     p = native_progress
-    notes = p.prepare()
+    notes = p.prepare(close=dict(CLOSE, phases=["phase-1", "phase-2", "phase-3"]))
     p.legacy_start()
     first = p.finish(notes)
     commit(p.root)
@@ -8625,6 +8639,361 @@ def verified_record(p, notes, path, result, extra=()):
     return record


+# The plan locks the command. The test judges stdout.
+LIST = "python -m pytest -q tests/test_scan.py::test_lists_files"
+BOTH = "python -m pytest -q tests/test_scan.py"
+MVP = dict(version=1, outcome="List all files", core=["phase-1"], requirement="LIST", command=LIST,
+           expected="a.txt and b.csv in order", checkpoint="first focused run")
+READ_FILES = """from pathlib import Path
+def files(folder):
+    return sorted(p.name for p in Path(folder).iterdir() if p.is_file())
+"""
+SCAN = READ_FILES + "import sys\nnames = files(sys.argv[1])\n"
+PRINT_NAMES = 'print(*names, sep="\\n")\n'
+FILTER = "names = [n for n in names if n.endswith(sys.argv[3])] if sys.argv[2:3] == ['--suffix'] else names\n"
+LIST_TEST = r"""import subprocess
+
+def test_lists_files():
+    assert subprocess.check_output(['python', 'scan.py', 'sample']) == b'a.txt\nb.csv\n'
+"""
+FILTER_TEST = r"""
+def test_filters_files():
+    assert subprocess.check_output(['python', 'scan.py', 'sample', '--suffix', '.txt']) == b'a.txt\n'
+"""
+
+
+class MvpProject(ProgressProject):
+    def unit(self, *args, **options):
+        return super().unit(*args, harness=self.harness, **options)
+
+    def refuse(self, action, reason=None, phase="phase-1", **options):
+        before = git_in(self.root, "status", "--porcelain=v2", "--branch")
+        if reason:
+            options["error"] = re.compile(reason, re.I)
+        self.unit(action, phase=phase, **options)
+        assert git_in(self.root, "status", "--porcelain=v2", "--branch") == before
+
+    def transition(self, action, phase="phase-1", name="reader", token=None):
+        token = token or self.unit("check" if action == "start" else "status", name, phase)["token"]
+        result = self.unit(action, name, phase, expect=token)
+        assert result["status"] == ("paused" if action == "pause" else "active")
+        if action == "start":
+            self.review_base = result["head"]  # A later pause or resume replaces the checkpoint.
+        commit(self.root)
+
+    def historical_start(self, notes):
+        approval = notes / "phase-1-approval.json"
+        self.seed_start(dict(json.loads(approval.read_bytes()), approval_sha256=progress_digest(approval),
+                             head=git_in(self.root, "rev-parse", "HEAD"), checkpoint=notes / "phase-1-progress.json"))
+
+    def rule(self, number=1):
+        verb = "approved" if number == 1 else "amended"
+        command = f"ruling: owner {verb} {self.plan.relative_to(self.root)} sha256 {progress_digest(self.plan)}"
+        self.gate = self.record("reader", "plan", number, command, [self.plan], '"n/a -- ruling"')
+        commit(self.root)
+
+    def declare(self, declaration=MVP, count=2):
+        self.notes.mkdir(parents=True)
+        close = dict(CLOSE, phases=[f"phase-{n}" for n in range(1, count + 1)], requirements={"exit": BOTH})
+        line = "" if declaration is None else "dvt-mvp " + json.dumps(declaration) + "\n"
+        self.plan.write_text("# Scan\nOptional phase-4 CSV export deferred.\n" + line +
+                             "dvt-close " + json.dumps(close) + "\n")
+        self.rule()
+
+    def approve(self, phase="phase-1", key="LIST", command=LIST, prior=None, *, legacy=False, delegated=False):
+        spec = self.notes / f"{phase}-spec.md"
+        selection = dict(VERIFICATION, driver=self.harness)
+        spec.write_text(f"# {phase}\nO1 covers {key}\n{command}\n" +
+                        ("" if legacy else "dvt-verification " + json.dumps(selection) + "\n"))
+        row = dict(project=self.project, planning_dir="my plans", milestone="reader", phase=phase,
+                   project_sha256=progress_digest(self.planning / "PROJECT.md"), plan_sha256=progress_digest(self.plan),
+                   plan_record=self.gate.name, plan_record_sha256=progress_digest(self.gate),
+                   spec_sha256=progress_digest(spec), branch="topic/work", base_branch="main", previous=None,
+                   paths=["reader.py" if key == "READ" else "scan.py", "tests/test_scan.py"],
+                   dependencies={prior.stem[4:]: progress_digest(prior)} if prior else {},
+                   decision="delegated (auto=true) approved" if delegated else "owner approved",
+                   hook_exception="owner approved", delegation_sha256=None,
+                   obligations={"O1": [key]}, requirements={key: command})
+        row.update(dict(format="milestone-phase/1") if legacy else dict(format="milestone-phase/2", verification=selection))
+        self.decide(self.notes, row)
+        (self.notes / f"{phase}-approval.json").write_text(json.dumps(row))
+        commit(self.root)
+
+    def sample(self):
+        corpus = ROOT / ".planning/milestones/mvp-first-planning/notes/phase-1-corpus/sample"
+        shutil.copytree(corpus, self.root / "sample")
+        self.tests.parent.mkdir()
+        self.tests.write_text(LIST_TEST)
+
+    def historical_listing(self, count=2, *, broken=False):
+        self.declare(count=count)
+        self.approve(legacy=True)
+        self.historical_start(self.notes)
+        self.sample()
+        self.scanner.write_text(SCAN + ("print(names[0])\n" if broken else PRINT_NAMES))
+        self.observe("python scan.py sample", output="a.txt\n" if broken else "a.txt\nb.csv\n")
+        return self.prove(legacy=True, code=int(broken))
+
+    def observe(self, command, code=0, output=None):
+        done = subprocess.run(command.split(), cwd=self.root, env=self.env, text=True, capture_output=True, timeout=30)
+        assert done.returncode == code, (command, done.stdout, done.stderr)
+        if output is not None:
+            assert done.stdout == output
+        return done.stdout.strip()
+
+    def prove(self, phase="phase-1", command=LIST, *, legacy=False, code=0):
+        from test_review_tool import fixture_round
+        from test_usage_capture import fixture_driver
+
+        commit(self.root)
+        output = self.observe(command, code)
+        files = [self.notes / f"{phase}-{suffix}" for suffix in ("spec.md", "approval.json", "progress.json")]
+        folder = self.notes.parent / "evidence" / phase
+        if legacy:
+            folder.mkdir(parents=True)
+            files.append(folder / "result.txt")
+            files[-1].write_text(output + "\n")
+        else:
+            review = self.notes / f"reviews/{phase}-r1"
+            fixture_round(self, review, self.review_base, files[:1], driver=self.harness)
+            path = folder / "verification.json"
+            verification_fixture(self, files[1], path, (), gates=[dict(command=command, exit=0, output=output)])
+            commit(self.root)
+            token = self.unit("status", phase=phase)["token"]
+            result = self.run("milestone", "attest", "--name", "reader", "--phase", phase, "--harness", self.harness,
+                              "--expect", token, "--usage-stdin",
+                              private=fixture_driver(self, phase=phase, harness=self.harness))
+            files.extend([path, self.root / result["attestation"], *sorted(review.iterdir())])
+        record = self.record("reader", phase, int(phase.removeprefix("phase-")) + 1, command, files, code, output)
+        commit(self.root)
+        return record
+
+
+@pytest.fixture(params=["dvtp-claude", "dvtp-codex", "dvtm-claude", "dvtm-codex"])
+def mvp(tmp_path, request):
+    side, harness = request.param.split("-")
+    p = MvpProject(tmp_path, side, "milestone")
+    p.harness = harness
+    p.env.update(PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", PYTEST_ADDOPTS="-p no:cacheprovider")
+    p.notes = p.planning / "milestones/reader/notes"
+    p.plan = p.notes / "reader-plan.md"
+    p.tests = p.root / "tests/test_scan.py"
+    p.scanner = p.root / "scan.py"
+    return p
+
+
+@pytest.mark.parametrize("declaration", [
+    None, dict(MVP, core=[]), dict(MVP, core=["phase-1", "phase-1"]), dict(MVP, core=["phase-2"]),
+    dict(MVP, core=["phase-1", "phase-4"]), dict(MVP, version=2), dict(MVP, expected=""), dict(MVP, command=""),
+], ids=["omitted", "empty", "duplicate", "later", "optional", "version", "expected", "command"])
+def test_mvp_first_milestone_declaration(mvp, declaration):
+    mvp.declare(declaration)
+    mvp.refuse("setup", "dvt-mvp|core|expected|command")
+
+
+def test_mvp_first_physical_lines(native_progress):
+    import runpy
+    state = runpy.run_path(str(native_progress.plugin / "skills/process-phase/scripts/milestone_state.py"))
+    parse = state["core_contract"]
+    example = dict(MVP, expected="a\u0085b\u2028c\u2029d")
+    line = "dvt-mvp " + json.dumps(example, ensure_ascii=False)
+    close = "dvt-close " + json.dumps(CLOSE)
+    for sep in ("\r", "\r\n", "\n"):
+        assert parse((line + sep + close).encode(), "phase-1") == example
+    invalid = [line + "\n" + line, "dvt-mvp", "dvt-mvp {}", line.replace("{", '{"version":1,', 1)]
+    for edit in (dict(version=True), dict(core="phase-1"), dict(outcome=[]), dict(checkpoint=0),
+                 dict(requirement=None), dict(command="pytest --collect-only")):
+        invalid.append("dvt-mvp " + json.dumps(MVP | edit))
+    for wrong in invalid:
+        with pytest.raises(state["Refusal"], match="BAD_PLAN"):
+            parse((wrong + "\n" + close).encode(), "phase-1")
+    for wrong in ("", close + "\n" + close, "dvt-close {}", 'dvt-close {"phases":[1]}',
+                  'dvt-close {"phases":["phase-1","phase-1"]}'):
+        with pytest.raises(state["Refusal"], match="BAD_PLAN"):
+            parse((line + "\n" + wrong).encode(), "phase-1")
+
+
+@pytest.mark.parametrize("key,command", [("LIST", BOTH), ("OTHER", LIST)], ids=["wrong-command", "wrong-key"])
+def test_mvp_first_milestone_selection(mvp, key, command):
+    mvp.declare(count=1)
+    mvp.approve(key=key, command=command)
+    mvp.refuse("check", "LIST|dvt-mvp|core")
+
+
+@pytest.mark.parametrize("reader", [False, True])
+def test_mvp_first_milestone_path(mvp, reader):
+    p = mvp
+    core = ["phase-1", "phase-2"] if reader else ["phase-1"]
+    p.declare(dict(MVP, core=core), len(core))
+    assert p.unit("setup")["status"] == "plan_approved"
+    prior = None
+    if reader:
+        p.approve(key="READ", command=BOTH, legacy=True)
+        p.historical_start(p.notes)
+        p.sample()
+        (p.root / "reader.py").write_text(READ_FILES)
+        p.tests.write_text("from reader import files\n\ndef test_read():\n    assert files('sample') == ['a.txt', 'b.csv']\n")
+        prior = p.prove(command=BOTH, legacy=True)
+    p.approve(core[-1], prior=prior)
+    p.transition("start", core[-1])
+    if reader:
+        p.tests.write_text(p.tests.read_text() + "\n" + LIST_TEST)
+    else:
+        p.sample()
+    p.scanner.write_text((SCAN.replace(READ_FILES, "from reader import files\n") if reader else SCAN) + PRINT_NAMES)
+    p.observe("python scan.py sample", output="a.txt\nb.csv\n")
+    p.observe(LIST)
+
+
+def test_mvp_first_milestone(mvp):
+    p = mvp
+    failed = p.historical_listing(broken=True)
+    assert "b.csv" in failed.read_text()
+    p.refuse("complete", "latest exit 0|successful LIST")
+    p.approve("phase-2", "FILTER", BOTH)
+    p.refuse("check", "LIST|core|phase-1", "phase-2")
+    # Replay the same candidate with only the scanner repaired.
+    git_in(p.root, "reset", "--hard", "HEAD~2")
+    assert p.tests.read_text() == LIST_TEST
+    p.scanner.write_text(SCAN + PRINT_NAMES)
+    p.observe("python scan.py sample", output="a.txt\nb.csv\n")
+    p.approve("phase-2", "FILTER", BOTH, p.prove(legacy=True))
+    p.transition("start", "phase-2")
+
+
+def test_mvp_first_increment(mvp):
+    p = mvp
+    p.declare()
+    original = p.plan.read_bytes()
+    p.approve(delegated=p.harness == "claude")
+    p.transition("start")
+    p.sample()
+    p.scanner.write_text(SCAN + PRINT_NAMES)
+    first = p.prove()
+    done = p.unit("complete")
+    assert done["record_sha256"] == progress_digest(first)
+    p.refuse("attest-close", "terminal phase|complete every approved", expect=done["token"])
+    p.approve("phase-2", "FILTER", BOTH, first)
+    p.transition("start", "phase-2")
+    assert p.tests.read_text() == LIST_TEST
+    p.tests.write_text(LIST_TEST + FILTER_TEST)
+    p.scanner.write_text(SCAN + FILTER + PRINT_NAMES)
+    p.observe("python scan.py sample", output="a.txt\nb.csv\n")
+    p.observe("python scan.py sample --suffix .txt", output="a.txt\n")
+    assert "2 passed" in p.observe(BOTH)
+    p.scanner.write_text(SCAN + "names = [n for n in names if n.endswith('.txt')]\n" + PRINT_NAMES)
+    assert "b.csv" in p.observe(LIST, code=1)
+    assert p.plan.read_bytes() == original and b"CSV export deferred" in original
+    p.refuse("check", "phase-4|not selected", "phase-4")
+
+
+@pytest.mark.parametrize("core", [["phase-1"], ["phase-1", "phase-2"], ["phase-1", "phase-2", "phase-3"]],
+                         ids=["filter", "reader", "missing-middle"])
+def test_mvp_first_resume_unfinished(mvp, core):
+    mvp.declare(dict(MVP, core=core), max(2, len(core)))
+    phase = core[-1] if len(core) > 1 else "phase-2"
+    key, command = ("LIST", LIST) if len(core) > 1 else ("FILTER", BOTH)
+    mvp.approve(phase, key, command, delegated=mvp.harness == "codex")
+    for action in ("check", "start"):
+        mvp.refuse(action, error="DEPENDENCY", phase=phase, message="phase-2" if len(core) == 3 else "phase-1",
+                   expect="unused" if action == "start" else None)
+
+
+def test_mvp_first_resume_amended_command(mvp):
+    p = mvp
+    prior = p.historical_listing()
+    p.plan.write_text(p.plan.read_text().replace(LIST, BOTH))
+    p.rule(3)
+    assert p.unit("complete")["record_sha256"] == progress_digest(prior)
+    p.approve("phase-2", "FILTER", BOTH, prior)
+    p.refuse("check", "core|LIST|command", "phase-2")
+
+
+def test_mvp_first_resume(mvp):
+    p = mvp
+    first = p.historical_listing(count=3)
+    p.approve("phase-2", "FILTER", BOTH, first)
+    evidence = p.notes.parent / "evidence/phase-1/result.txt"
+    spec = p.notes / "phase-2-spec.md"
+    for action in ("start", "resume"):
+        token = p.unit("status", phase="phase-2")["token"]
+        stale = (p.notes / "phase-1-spec.md", "changed phase evidence") if action == "start" else (spec, "stale.*spec")
+        for path, reason in ((evidence, "changed phase evidence"), stale):
+            path.write_bytes(path.read_bytes() + b"changed\n")
+            commit(p.root)
+            p.refuse(action, reason, "phase-2", expect=token)
+            git_in(p.root, "reset", "--hard", "HEAD~")
+        p.transition(action, "phase-2", token=token)
+        if action == "start":
+            p.transition("pause", "phase-2")
+    p.tests.write_text(LIST_TEST + FILTER_TEST)
+    p.scanner.write_text(SCAN + FILTER + PRINT_NAMES)
+    second = p.prove("phase-2", BOTH)
+    p.approve("phase-3", "KEEP", BOTH, second)
+    p.transition("start", "phase-3")
+    assert list(p.notes.parent.glob("???-plan.md")) == [p.gate]
+
+
+def pin_legacy(p, base):
+    project = p.planning / "PROJECT.md"
+    project.write_text("# Example project\ndvt-legacy-base " + json.dumps({"commit": base}) + "\n")
+    commit(p.root)
+
+
+def test_mvp_first_compatibility(mvp):
+    p = mvp
+    selection = dict(VERIFICATION, driver=p.harness)
+    p.prepare("pending", verification=selection, unmarked=True)
+    active = p.prepare("active", delegated=True, verification=selection, unmarked=True)
+    p.prepare(unmarked=True)
+    # Populate pre-upgrade history without invoking today's admission on an unmarked plan.
+    for notes in (active, p.notes):
+        p.historical_start(notes)
+    record = p.finish(p.notes)
+    commit(p.root)
+    base = git_in(p.root, "rev-parse", "HEAD")
+    pin_legacy(p, base)
+    project = p.planning / "PROJECT.md"
+    project.write_bytes(project.read_bytes() + b"Unrelated change\n")
+    commit(p.root)
+    p.refuse("check", name="pending", error="BAD_APPROVAL")
+    git_in(p.root, "reset", "--hard", "HEAD~")
+    before = progress_files(p.root)
+    done = p.unit("complete")
+    assert done["record_revision"] == base and done["record_sha256"] == progress_digest(record)
+    assert progress_files(p.root) == before
+    p.transition("start", name="pending")
+    p.transition("pause", name="active")
+    p.transition("resume", name="active")
+    assert p.unit("setup", "pending")["legacy"] is True
+    p.plan.write_text("Revised\n" + "dvt-mvp " + json.dumps(MVP) + "\ndvt-close " + json.dumps(CLOSE) + "\n")
+    p.rule(3)
+    assert p.unit("complete")["record_revision"] == base
+
+
+@pytest.mark.parametrize("defect", ["fresh", "edit", "ruling", "nonancestor", "pin", "downgrade"])
+def test_mvp_first_compatibility_refusal(mvp, defect):
+    p = mvp
+    p.declare(MVP if defect == "downgrade" else None)
+    base = git_in(p.root, "rev-parse", "HEAD")
+    if defect == "nonancestor":
+        base = git_in(p.root, "commit-tree", "HEAD^{tree}", "-m", "Same files, unrelated history")
+    pin_legacy(p, base)
+    if defect == "fresh":
+        p.prepare("fresh", close=CLOSE, unmarked=True)
+        p.refuse("setup", "legacy|dvt-mvp|pin", name="fresh")
+        return
+    if defect == "pin":
+        pin_legacy(p, git_in(p.root, "rev-parse", "HEAD"))
+    if defect in ("edit", "ruling", "downgrade"):
+        if defect == "edit":
+            p.plan.write_text(p.plan.read_text() + "Amended scope.\n")
+        if defect == "downgrade":
+            p.plan.write_text(p.plan.read_text().replace("dvt-mvp " + json.dumps(MVP) + "\n", ""))
+        p.rule(2)
+    p.refuse("setup", "legacy|dvt-mvp|pin|ancestor")
+
+
 def test_verified_native_floor(native_progress):
     p = native_progress
     p.prepare()
~~~~
