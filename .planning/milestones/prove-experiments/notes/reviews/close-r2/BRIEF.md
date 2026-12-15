# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Close round 2 of 2. Check dispositions of close-r1 findings 1–3 in the supplied ledger and amended sweep. Independently review the actual shared diffs and regression tests for f649e09f, e6328345 and 87cc55e6 included here. Explicitly say what is and is not verified for these three. Phase reviews remain historically bounded. Independently assess whether the six phases meet amended plan sections 0, 4, 9 and 10 for a bounded demonstration. Try to refute the evidence, phase sequencing, controls, honest residuals or sweep. Separate local evidence-lane acceptance under the owner's explicit record 002 override from unavailable native attestation. The two close exits ran on 0c55a01f. The additional three-platform matrix is running separately and remains a condition of final disposition. Do not presume its result. Return numbered concrete findings or No findings, state scope and give verdict. Only supplied public dev-tools text.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. First review findings, corrections and original repairs for independent review. 
# Close review round 1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Final phase 5 and phase 3 changes lacked phase review and sweep disposition | yes | blocking | fixed | 5695a5b | Compare 006 and 004 with b20e79d. Preserve both gaps in the sweep and supply all three outstanding shared diffs to close round 2. No owner override inferred for phases 3 or 5. |
| 2 | Seed 29 has the wrong source trial | no | blocking | rejected | n/a | The ID difference reproduces. The claimed misbinding does not. Each parameterized test_promotion_replay has its own project. Both original inventories and registrations match exactly. The separate two-trial check below addresses the requested replay. |
| 3 | The sweep underreported evidence limitations | yes | hardening | fixed | 5695a5b | Compared earlier status errors, final repair commits, review ledgers and the intake prefix. Record all five MISSING_APPROVAL results, phase 1 verification scope, plan and ledger limitations, append-only intake and independent review boundaries. |

Gemini 4 Neon High requested changes. The packet included the later records and replay summaries as claims. The reviewer reported truncated file entries and did not execute the matrix. Budget two rounds. Stop after the second or earlier under the convergence rule. The first three findings had no earlier close repair.

## Trial identity check on beast-3

Re-read both original single-trial test projects. Compare the exact parsed proposals, inventory hashes, durations, truncation flags, faulty assertion and reference outputs with evidence/phase-5/replay.json. The comparison exited 0. No repeated measurement.

For each installed phase tool, clone the retained disposable walkthrough at its committed pre-approval revision into two fresh directories. Run check --prove 04 and select the proposal with a reduction for the given seed. Compare all fields to the single-project proposal. Verify the manifest digest and reductions row. Write that canonical fixture and corresponding goal trace before the first disposable lock. Use testlock --phase 04 --write --fixture tests/fixtures/p04_replay and check --testlock 04. Recompute all three protected hashes and run the same test on both subjects. Check the lock again before changing the fixture to {} and requiring locked fixture modified. All four probes exited 0. No existing lock was changed. No provider generated new cases.

```json
[
  {
    "provider": "dvtm",
    "seed": 17,
    "single": "EXP-001-trial",
    "paired": "EXP-001-trial",
    "changed_proposal_fields": [],
    "manifest_sha256": "d941d4cd13caa4bc2a175ad5070c9ca718822c8d5ebb6eba976969f7f9edd611",
    "replay_sha256": "9eb256ea7fd727c277a0b7c34f3aec67931a0a69283dce5694070ab65d3ad392",
    "inventory": {
      "tests/acceptance/p04_replay/p04_helpers.py": "972976fb073c6ca6c790aa7906af73516df7a654ff14ccd2f37235dbd8b8799d",
      "tests/acceptance/p04_replay/test_checkout.py": "05517f1fb90ffdbc5ecb355399557dcb293e08b41f304e498fc6d82acc814e8d",
      "tests/fixtures/p04_replay/checkout.json": "85e2464e2791989a2237affee09328466aed65a368dbbad57a94c02a680cc3df"
    },
    "runs": [
      [
        "ignore-branch",
        1
      ],
      [
        "reference",
        0
      ]
    ],
    "lock_exit": 0,
    "altered_fixture_exit": 1
  },
  {
    "provider": "dvtm",
    "seed": 29,
    "single": "EXP-001-trial",
    "paired": "EXP-002-trial",
    "changed_proposal_fields": [
      "trial"
    ],
    "manifest_sha256": "bf43b6df0271fb1062fd6ba7af19ce1a18aea10d8a65a4ee354715c7e2b30c30",
    "replay_sha256": "4ec489345912fad128ca8cd45c96760a0dfb0e9f4e736a986267de1733fe6d4e",
    "inventory": {
      "tests/acceptance/p04_replay/p04_helpers.py": "972976fb073c6ca6c790aa7906af73516df7a654ff14ccd2f37235dbd8b8799d",
      "tests/acceptance/p04_replay/test_checkout.py": "05517f1fb90ffdbc5ecb355399557dcb293e08b41f304e498fc6d82acc814e8d",
      "tests/fixtures/p04_replay/checkout.json": "c79b4ee317880311127e28a83f452c5c5cb4a5482911148432da5797577fa45e"
    },
    "runs": [
      [
        "ignore-branch",
        1
      ],
      [
        "reference",
        0
      ]
    ],
    "lock_exit": 0,
    "altered_fixture_exit": 1
  },
  {
    "provider": "dvtp",
    "seed": 17,
    "single": "EXP-001-trial",
    "paired": "EXP-001-trial",
    "changed_proposal_fields": [],
    "manifest_sha256": "d941d4cd13caa4bc2a175ad5070c9ca718822c8d5ebb6eba976969f7f9edd611",
    "replay_sha256": "9eb256ea7fd727c277a0b7c34f3aec67931a0a69283dce5694070ab65d3ad392",
    "inventory": {
      "tests/acceptance/p04_replay/p04_helpers.py": "972976fb073c6ca6c790aa7906af73516df7a654ff14ccd2f37235dbd8b8799d",
      "tests/acceptance/p04_replay/test_checkout.py": "05517f1fb90ffdbc5ecb355399557dcb293e08b41f304e498fc6d82acc814e8d",
      "tests/fixtures/p04_replay/checkout.json": "85e2464e2791989a2237affee09328466aed65a368dbbad57a94c02a680cc3df"
    },
    "runs": [
      [
        "ignore-branch",
        1
      ],
      [
        "reference",
        0
      ]
    ],
    "lock_exit": 0,
    "altered_fixture_exit": 1
  },
  {
    "provider": "dvtp",
    "seed": 29,
    "single": "EXP-001-trial",
    "paired": "EXP-002-trial",
    "changed_proposal_fields": [
      "trial"
    ],
    "manifest_sha256": "bf43b6df0271fb1062fd6ba7af19ce1a18aea10d8a65a4ee354715c7e2b30c30",
    "replay_sha256": "4ec489345912fad128ca8cd45c96760a0dfb0e9f4e736a986267de1733fe6d4e",
    "inventory": {
      "tests/acceptance/p04_replay/p04_helpers.py": "972976fb073c6ca6c790aa7906af73516df7a654ff14ccd2f37235dbd8b8799d",
      "tests/acceptance/p04_replay/test_checkout.py": "05517f1fb90ffdbc5ecb355399557dcb293e08b41f304e498fc6d82acc814e8d",
      "tests/fixtures/p04_replay/checkout.json": "c79b4ee317880311127e28a83f452c5c5cb4a5482911148432da5797577fa45e"
    },
    "runs": [
      [
        "ignore-branch",
        1
      ],
      [
        "reference",
        0
      ]
    ],
    "lock_exit": 0,
    "altered_fixture_exit": 1
  }
]
```
# Plan review dispositions

Gemini 4 Neon High requested changes on the original plan and draft spec in brief.json. Each issue was checked against those files. Changes marked r1 belong to the amended plan and spec in the plan record commit. No second opinion is claimed.

| ID | Reproduced | Class | Disposition | Repair and verification |
|---|---|---|---|---|
| 1 | Yes, feature allocation deferred in §3 | hardening | fixed | §3 distinguishes mandatory seeded generation from authored cases. Pin 391db8de supplies synth, exp, measure and transition. C2 must demonstrate deterministic coverage. |
| 2 | Yes, spec §6 combined observations and answers | blocking | fixed | Separate bound files in §6 and independent application table in C2. T4 changes labels. C2 checks a wrong anchor. |
| 3 | Yes, C4 only checked aggregate detection | blocking | fixed | Seven designated pairs, a surviving fault experiment and explicit inadequate verdict in C4. |
| 4 | Yes, binary schema alone cannot cover later outcomes | blocking | fixed | §4 separates binary controls, challenge classification, inheritance and mixed trial retention. Spec T1 and T4 cover mixed results and parsing. |
| 5 | Yes, C3 lacked the reduction subject | blocking | fixed | C3 now supplies both reference and first faulty subject. |
| 6 | Yes, §9 omitted enforcement details | hardening | fixed | §4 names gate, status priority, digest links and one trial per seed. |

One round, six findings, four blocking. No repeated review loop. Exercise runtime claims in the assigned phases. The review confirmed the original plan binding, legacy opt-in, binary example and close selection. It did not execute the toolchain.
# Milestone intake, 2026-12-14

The owner selected process-milestone prove-experiments auto=true and confirmed that the milestone stays in dev-tools, consuming existing GND capabilities only. Delegated plan, spec and close rulings remain subject to the required evidence. The owner selected Gemini instead of Claude for review. Use agy, gemini-4-neon-high, high effort, only this project's review packets on the existing subscription. No added spending, publication, push, merge, release, external project changes or optional helpers. Capture setup requires separate consent.

Owner approved the worktree-local Codex submit and stop hooks for private phase usage capture. Verify on a fresh prompt. Local CI runs on the designated remote host. Plan amendments preserve all six phases. Phase 1 needs a separate spec ruling and live capture before implementation.

dvt-decision {"project": "e8a08fc66fcb11b91cdd3c46d2256863f9997e4a", "planning_dir": ".planning", "milestone": "prove-experiments", "scope": "plan", "plan_sha256": "3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7", "decision": "owner delegated (auto=true)"}

2026-12-14 · Phase 1 under the same milestone delegation. Gemini diff review only. No added spending. Entry check requires a fresh prompt in the armed checkout with both hooks trusted. Capture check reported that submit must follow arming.

dvt-decision {"project": "e8a08fc66fcb11b91cdd3c46d2256863f9997e4a", "planning_dir": ".planning", "milestone": "prove-experiments", "phase": "phase-1", "plan_sha256": "3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7", "spec_sha256": "6fc2f6e42a3220fe447216e8bc0e4a59d2145d8bb2826c4f5c03682d5931763b", "scope": "spec", "decision": "owner delegated (auto=true)"}

2026-12-14 · Delegated approval (auto=true) under the same owner invocation for the phase 1 §12 amendment. Extend T7 paths for its probe, mutation, pins and local bump. Preserve D1, D2, T1–T7, remote gates, Gemini 4 Neon High only and zero added spend. No publication or change to the attestation rule.

dvt-decision {"project": "e8a08fc66fcb11b91cdd3c46d2256863f9997e4a", "planning_dir": ".planning", "milestone": "prove-experiments", "phase": "phase-1", "plan_sha256": "3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7", "spec_sha256": "0ae642001d80d6b3de43e38d34ec1b22d022752481840cf9d142446a9be91173", "scope": "spec", "decision": "owner delegated (auto=true)"}
f649e09f063b9cef120f41dfb56697d7bf0a466a

diff --git a/skills/phase/process-phase/scripts/phase_tool.py b/skills/phase/process-phase/scripts/phase_tool.py
index 2c676c21..b90ad265 100644
--- a/skills/phase/process-phase/scripts/phase_tool.py
+++ b/skills/phase/process-phase/scripts/phase_tool.py
@@ -2535,49 +2535,77 @@ def cmd_trial(pl, args):
             close = {"result": args.result, "disposition": disposition, "sha256": hashlib.sha256(args.result.encode()).hexdigest()}
         row["close"] = close
         save_trials(home, rows)
         return {"id": ident, "disposition": disposition, "sha256": close["sha256"]}
 
 
 def method_table(text):
     heading = re.search(r"^### Method record(?:[ \t].*)?$", text, re.M)
     section = re.split(r"^#{1,3} ", text[heading.end():], maxsplit=1, flags=re.M)[0] if heading else ""
     return heading, markdown_tables(section)
 
 
+def _claim_comment(line):
+    """Find a comment opener outside a literal span on a heading or table line."""
+    # Pair maximal runs of equal length as in workflow routing's claude_imports.
+    following, pairs = {}, {}
+    for mark in reversed(list(re.finditer(r"`+", line))):
+        width = len(mark[0])
+        if width in following:
+            pairs[mark.start()] = following[width]
+        following[width] = mark.end()
+    end = 0
+    for token in re.finditer(r"\\.|<!--|`+", line):
+        if token.start() < end:
+            continue
+        if token[0] == "<!--":
+            return token.start()
+        end = pairs.get(token.start(), token.end())
+    return -1
+
+
 def _claim_markdown(text):
     """Keep line positions while excluding fenced examples and HTML comments."""
     lines, fence, comment = [], None, False
     for line in text.split("\n"):
         # Follow plan_reuse_fields for fence length, indentation and info strings.
         marker = re.match(r" {0,3}(`{3,}|~{3,})", line)
         if fence:
             if marker and marker[1].startswith(fence) and not line[marker.end():].strip():
                 fence = None
             lines.append("")
             continue
         if not comment and marker and not (marker[1][0] == "`" and "`" in line[marker.end():]):
             fence = marker[1]
             lines.append("")
             continue
-        visible = ""
+        if not comment and line.expandtabs(4).startswith("    "):
+            lines.append("")
+            continue
+        # An HTML block owns the entire closing line. Never shift a suffix
+        # into column zero where it could become a new heading or table.
+        block = comment or line.lstrip().startswith("<!--")
+        visible = []
         while line:
+            start = 0 if comment else _claim_comment(line)
+            if start < 0:
+                visible.append(line)
+                break
+            visible.append(line[:start])
+            end = line.find("-->", start if comment else start + 2)
+            comment = end < 0
             if comment:
-                _, end, line = line.partition("-->")
-                comment = not end
-            else:
-                prefix, start, line = line.partition("<!--")
-                visible += prefix
-                comment = bool(start)
-        lines.append(visible)
+                break
+            line = line[end + 3:]
+        lines.append("" if block else "".join(visible))
     return "\n".join(lines)
 
 
 def _control_file(folder, name, expected):
     """Read exactly the bytes bound by the parent document."""
     def unique(pairs):
         result = dict(pairs)
         if len(result) != len(pairs):
             raise ValueError
         return result
 
     path = folder / name
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index 735eb0ab..d9d0e63e 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -515,29 +515,41 @@ def test_claim_controls_synced(project, client, monkeypatch):
     run("check", "--prove", "04", plain=True)
     (folder / "inputs.json").unlink()
     refused = run("check", "--prove", "04", plain=True, code=1)
     assert "invalid claim files" in json.dumps(refused)
 
 
 @pytest.mark.parametrize("fragment,where,code", [
     ("~~~sh\n# replay\n~~~", "before", 0),
     ("````sh\n```\n# replay\n````", "inside", 0),
     ("<!-- draft\n### Claim controls\n### Method record\n-->", "before", 0),
     ("<!--\n{table}\n-->", "replace", 1),
     ("~~~md\n{table}\n~~~", "replace", 1),
+    ("Uncomment the `<!--` block.", "before", 0),
+    ("| C1 | ``<!-- hidden `` |", "before", 0),
+    ("<!-->", "before", 0),
+    ("<!-- note -->", "prefix", 1),
+    ("    ", "indent", 1),
+    ("\t", "indent", 1),
+    ("    ", "example", 0),
 ])
 def test_claim_controls_markdown(project, fragment, where, code):
     repo, run = project
     claim_fixture(project, "plain")
     proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
     start, heading, tail = proof.read_text().partition("### Claim controls\n")
     table, rest = tail.split("\n## 5.", 1)
-    if where == "replace":
+    if where in ("indent", "example"):
+        code_block = "\n".join(fragment + line for line in table.splitlines())
+        table = "\n" + code_block + ("\n\n" + table if where == "example" else "")
+    elif where == "prefix":
+        heading = fragment + heading
+    elif where == "replace":
         table = fragment.format(table=table)
     elif where == "before":
         start += fragment + "\n"
     else:
         heading += fragment + "\n"
     proof.write_text(start + heading + table + "\n## 5." + rest)
     response = run("check", "--prove", "04", plain=True, code=code)
     if code:
         assert "Claim controls" in json.dumps(response["data"]["issues"])
e632834533360ea3b452f39510177eb34fd16b3b

diff --git a/examples/prove-lending/subjects.py b/examples/prove-lending/subjects.py
index 28070a95..18adfff4 100644
--- a/examples/prove-lending/subjects.py
+++ b/examples/prove-lending/subjects.py
@@ -22,18 +22,19 @@ def checkout(payload: dict, *, ignore_branch: bool = False) -> str:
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
+        key = number(branch), number(local)
         if tick <= instant:
-            active.add((number(branch), number(local)))
+            active.add(key)
     found = any(local == member for _, local in active) if ignore_branch else (desk, member) in active
     if not found:
         return "deny"
     return "unknown" if missing else "allow"
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index f6c3ce54..84086059 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -936,25 +936,26 @@ def test_variation_replay(executions, project):
         assert len(failures) == 2 and all(r["subject"] == "ignore-branch" for r in failures)
         assert all(answers[r["id"]] == "deny" and r["observed"] == "allow" for r in failures)
         result = json.loads((trial / "execution.json").read_text())
         assert not result["truncated"] and result["seconds"] <= 30
         run("trial", "--phase", "04", "--close", ident, "--result", "measured",
             "--disposition", "kept", plain=True)
         method(repo, ident)
         assert "38/38 executed, 2 mismatches" in str(run("check", "--prove", "04", plain=True))
 
 
 @pytest.mark.parametrize("case", ["ok", "missing", "variation", "repeat", "foreign", "stale", "link",
                                    "partial", "lineage", "reduced", "different", "truncated", "bad time",
-                                   "changed answer", "wrong source", "no-op", "unbased", "adapter only", "subject only", "prior", "codex", "claude"])
+                                   "changed answer", "wrong source", "no-op", "unbased", "adapter only", "subject only", "prior", "codex", "claude",
+                                   "incomplete", "false incomplete", "not truncated"])
 def test_variation_report(project, executions, case, monkeypatch):
     repo, run = project
     if case in ("codex", "claude"):
         from test_sync import mixed_example
         skills = mixed_example(repo, "phase", case)
         monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
     trial = register(run, plain=True)
     folder = repo / "trials/04" / trial
     shutil.copytree(executions[17], folder, dirs_exist_ok=True)
     run("trial", "--phase", "04", "--close", trial, "--result", "observed", "--disposition", "kept", plain=True)
     method(repo, trial)
     context = repo / ".planning/phases/04-local/04-CONTEXT.md"
@@ -977,24 +978,27 @@ def test_variation_report(project, executions, case, monkeypatch):
     if case == "repeat":
         rows.append(rows[0])
     if case == "foreign":
         rows[0]["id"] = "f" * 64
     if case == "stale":
         rows[0]["manifest_sha256"] = "e" * 64
     if case == "lineage":
         reductions["rows"][0]["original_input_sha256"] = "d" * 64
     if case == "reduced":
         reductions["rows"][0]["reduced"]["desk"] = 7
     if case == "different":
         reductions["rows"][0]["expected"] = "unknown"
+    if case in ("incomplete", "false incomplete", "not truncated"):
+        reductions["rows"][0]["incomplete"] = case != "false incomplete"
+        report["truncated"] = case != "not truncated"
     if case == "truncated":
         report["truncated"] = True
     if case == "bad time":
         report["seconds"] = False
     if case == "changed answer":
         answers = read("variation-expectations")
         answers[rows[0]["id"]] = "unknown"
         variants["expectations_sha256"] = write("variation-expectations", answers)
     if case in ("no-op", "wrong source", "unbased"):
         row = next(v for v in variants["cases"] if v["variant"] == "rename")
         base = next(v for v in variants["cases"] if v["variant"] == "base" and v["source"] == row["source"])
         payloads, answers = read("variation-inputs"), read("variation-expectations")
@@ -1028,29 +1032,31 @@ def test_variation_report(project, executions, case, monkeypatch):
         (folder / "execution.json").unlink()
     if case in ("adapter only", "subject only"):
         for name in ("execution", "variations", "variation-inputs", "variation-expectations",
                      "observations", "reductions"):
             (folder / (name + ".json")).unlink()
         (folder / ("subjects.py" if case == "adapter only" else "experiment.py")).unlink()
     if case == "prior":
         context.write_text(context.read_text().replace("trial_home:", "claim_controls: required\ntrial_home:"))
     result = str(run("check", "--prove", "04", plain=True, code=int(case == "prior")))
     context.write_text(context.read_text().replace("trial_home:", "challenge: required\ntrial_home:"))
     required = str(run("check", "--prove", "04", plain=True, code=1))
     for response in (result, required):
-        if case in ("ok", "missing", "variation", "truncated", "codex", "claude", "prior"):
+        if case in ("ok", "missing", "variation", "truncated", "codex", "claude", "prior", "incomplete"):
             assert "inadequate_measurement" in response and "2 mismatches" in response
             assert ("37/38 executed" if case == "missing" else "38/38 executed") in response
             if case == "variation":
                 assert "checkout/lost 0/1" in response
+            if case == "incomplete":
+                assert "1 incomplete reductions" in response
             if case == "truncated":
                 assert "truncated" in response
         else:
             assert "invalid evidence" in response
 
 
 @pytest.mark.skipif(not GND, reason="requires GND synthesis")
 @pytest.mark.parametrize("limit,value", [("SECONDS", 0), ("LIMIT", 14), ("LIMIT", 20)])
 def test_variation_budget(tmp_path, limit, value, monkeypatch):
     lending()["generate"](LENDING / "model.json", tmp_path, seed=17)
     measure = experiment()["measure"]
     monkeypatch.setitem(measure.__globals__, limit, value)
@@ -1095,12 +1101,20 @@ def test_variation_generalization(case):
                              variant="other-desk")
         assert api["oracle"](data) == api["checkout"](data) == "deny"
         assert api["observe"](data, "ignore-branch") == "allow"
     elif case == "decimal":
         data = dict(desk="1", local="7", checkout=10, events=[["grant", 1, "7", 9]])
         assert api["oracle"](data) == api["checkout"](data) == "allow"
     else:
         local = "07" if case == "invalid" else 7
         data = dict(desk=1, local=local, checkout=10,
                     events=[["bad" if case == "bad event" else "grant", 1, local, 9]])
         with pytest.raises(ValueError):
             api["oracle"](data)
+
+
+def test_variation_future_identifier():
+    api = experiment()
+    payload = dict(desk=1, local=7, checkout=10, events=[["grant", 1, "07", 12]])
+    for evaluate in (api["oracle"], api["checkout"]):
+        with pytest.raises(ValueError, match="invalid identifier"):
+            evaluate(payload)
87cc55e6c3ed3ef904ed871ab7d5c10dce0c0154

diff --git a/skills/phase/process-phase/scripts/phase_tool.py b/skills/phase/process-phase/scripts/phase_tool.py
index ae12fc93..cd0902a0 100644
--- a/skills/phase/process-phase/scripts/phase_tool.py
+++ b/skills/phase/process-phase/scripts/phase_tool.py
@@ -3132,25 +3132,34 @@ def _challenge_manifest(folder, trial, pin=None, *, proposals=None):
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
-    return [line for line in front or [] if re.match(r"""^['"]?challenge_replays['"]?\s*(?::|$)""", line)]
+    settings = []
+    for line in front or []:
+        # A colon inside a quoted key belongs to its name.
+        quoted = re.match(r"""^("(?:[^"\\]|\\.)*"|'(?:[^']|'')*')\s*(?::|$)""", line)
+        if quoted:
+            if quoted[1][1:-1] == "challenge_replays":
+                settings.append(line)
+        elif re.match(r"""^['"]?challenge_replays['"]?\s*(?::|$)""", line):
+            settings.append(line)
+    return settings
 
 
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
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index 1ef2c8a1..03f62b0f 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -1639,39 +1639,46 @@ def test_promotion_controls(project, executions, monkeypatch, case):
         (folder / "reductions.json").unlink()
     remaining = promotion_notes(run)
     ids = [p["replay"]["id"] for p in original if p["replay"]["id"] != row["id"]]
     assert [p["replay"]["id"] for p in remaining] == (ids if case in ("missing", "wrong", "matching") else [])
     context.write_text(enabled.replace("advisory", "required"))
     assert promotion_notes(run, 1) == remaining
 
 
 @pytest.mark.parametrize("setting, code", [("challenge_replays: propose", 0),
                                            ("challenge_replays: replace", 1),
                                            ("'challenge_replays': write", 1),
                                            ('"challenge_replays": propose\nchallenge_replays: propose', 1),
+                                           ('"challenge_replays:note": reviewed', 0),
+                                           ("'challenge_replays:note': reviewed", 0),
+                                           ('"challenge_replays :note": reviewed', 0),
+                                           ("'challenge_replays\": propose", 1),
                                            ("challenge_replays-note: reviewed", 0)])
 def test_promotion_legacy(project, setting, code):
     repo, run = project
     method(repo, version=False)
     context = repo / ".planning/phases/04-local/04-CONTEXT.md"
     context.write_text(f"---\n{setting}\n---\n")
     assert not promotion_notes(run, code)
     assert not list(repo.rglob("*TESTLOCK.json"))
 
 
 @pytest.mark.parametrize("extra, selected", [
     ("challenge_replays-note: reviewed", False),
     ("'challenge_replays-note': reviewed", True),
     ('"challenge_replays.meta": reviewed', True),
     ("challenge_replays/other: reviewed", False),
+    ('"challenge_replays:note": reviewed', False),
+    ("'challenge_replays:note': reviewed", True),
+    ('"challenge_replays :note": reviewed', True),
 ])
 def test_promotion_other_keys(project, executions, extra, selected):
     repo, run = project
     trial = register(run, plain=True)
     shutil.copytree(executions[17], repo / "trials/04" / trial, dirs_exist_ok=True)
     run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
     method(repo, trial)
     context = fault_context(repo, trial, None, "advisory")
     setting = "'challenge_replays': \"propose\" # selected\n" if selected else ""
     context.write_text(context.read_text().replace("trial_home:", extra + "\n" + setting + "trial_home:"))
     assert len(promotion_notes(run)) == (2 if selected else 0)
 

@pytest.mark.skipif(not GND, reason="requires pinned GND synthesis")
@pytest.mark.parametrize("seed", [17, 29])
def test_promotion_replay(project, seed):
    repo, run = project
    corpus = ROOT / ".planning/milestones/prove-experiments/notes/phase-5-corpus"
    controls = json.loads((corpus / "controls.json").read_text())
    answers = json.loads((corpus / "answers.json").read_text())
    trial = register(run, plain=True)
    folder = repo / "trials/04" / trial
    lending()["generate"](LENDING / "model.json", folder, seed=seed)
    experiment()["measure"](folder, validate_faults=True)
    run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
    method(repo, trial)

    def read(name):
        return json.loads((folder / (name + ".json")).read_bytes())

    def snapshot():
        return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.iterdir() if p.is_file()}

    hashes = snapshot()
    context = fault_context(repo, trial, read("validation")["plan_sha256"])
    assert not promotion_notes(run, 1)
    context.write_text(context.read_text().replace("trial_home:", "challenge_replays: propose\ntrial_home:"))
    proposals = promotion_notes(run, 1)
    assert len(proposals) == 2
    context.write_text(context.read_text().replace("required", "advisory"))
    assert proposals == promotion_notes(run) == promotion_notes(run)
    assert hashes == snapshot()
    m = read("manifest")
    ob, = [o for o in m["obligations"] if o["id"] == controls["rule"]]
    expected = []
    for selector, steps in zip(controls["sources"], answers["transformations"], strict=True):
        source, = [c for c in m["cases"] if c["obligation"] == ob["id"] and c["variant"] == selector["source"]]
        case, = [c for c in read("variations")["cases"] if c["source"] == source["id"]
                 and c["variant"] == selector["variation"]]
        replay = dict(id=case["id"], source=source["id"], original_input_sha256=case["input_sha256"],
                      transformations=steps, reduced=controls["input"], subject="ignore-branch",
                      expected=answers["input"]["expected"], observed=answers["input"]["ignore-branch"])
        expected.append(dict(version=1, trial=trial, seed=seed, obligation=ob["id"], rule_sha256=ob["rule_sha256"],
                             dependencies=ob["dependencies"], manifest_sha256=hashes["manifest.json"],
                             variations_sha256=hashes["variations.json"], adapter_sha256=hashes["experiment.py"],
                             subjects_sha256=hashes["subjects.py"], reductions_sha256=hashes["reductions.json"],
                             expectations_sha256=hashes["variation-expectations.json"],
                             replay_sha256=promotion_hash(replay), expected_sha256=promotion_hash(replay["expected"]),
                             replay=replay))
    assert proposals == sorted(expected, key=lambda p: p["replay"]["id"])
    assert not list(repo.rglob("*TESTLOCK.json"))
    exercise_promotion_lock(repo, run, expected[0], controls, answers)
    assert hashes == snapshot()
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
- C2. The plan and seven immutable records follow. All 161 artifact hashes verified at their respective introduction commits. Record 001 binds the pre-amendment intake. The later intake preserves that decision. The old plan ledger has six dispositions in its original five-column format, which the current ledger checker does not parse.
# Prove experiments that challenge a claim

Amended draft · 2026-12-14 · Gemini 4 Neon High requested changes on bb91ab08fef0f24ffbfe172172b23598519d9ba5c0c9f72954ea4c19b65ee269. The [round 1 ledger](reviews/plan-r1/FINDINGS.md) identifies the repairs. That opinion covers only the original. See the latest numbered plan record for the ruling. No phase has started.

**Goal.** Before a project relies on a successful prototype, give it a way to ask which observations would overturn the conclusion. Keep the real baseline. Turn useful counterexamples into reproducible acceptance tests.

**Complete when** both packaged workflows can take a claim from a registered trial through a bounded challenge, distinguish an incorrect product from an ineffective measurement, preserve a minimized failure in locked tests and show a later phase exactly where the evidence stops. Demonstrate the whole path on a self-contained public example. Record the close review, verification and question sweep.

## 0. Binding design rules

- **Independent expectations.** Derive expected outcomes from reviewed facts and controls before calling the application. A production parser, checker or summarizer cannot label its own cases.
- **Visible limits.** Report counts and denominators by rule and variation. Missing, empty, skipped, unsupported or indeterminate evidence cannot establish a positive claim.
- **Reproducibility.** Bind evidence to the model, generator, adapter, inputs, decisions and versions. Keep a deterministic small replay for each promoted failure.
- **Compatibility.** Reuse the existing experiment log, Go/Pivot/Kill decisions and lock approvals. Explicit selection enables stricter checks. Preserve legacy behavior and both delivery paths.
- Apply all seven standing design rules in .devtools/project.md at each spec. Shared code and documentation have one source. Keep project policy local.

## 1. Scope, sources and authority

Owner request of 2026-12-14, planning only. Baseline 378d6ef2. The roadmap lists independent work on command reachability. No dependency on its delivery or approval. No prior approval carries over.

| Source and obligation | Observed evidence or inherited limit | Owner and gate |
|---|---|---|
| skills/phase/process-phase/references/discuss.md §5 and templates/PROVE.md §§1–5 | Real baseline, oracle controls, method and verdict already required. A recorded method alone cannot establish sensitivity. | Phase 1, C1 |
| .planning/milestones/held-by-checks/010-close.md OO.1, OO.2, OO.7 and Q6 | Registered trials and native conclusions already exist in phase.state. Keep paid decisions and plain-folder compatibility. | Phase 1, C1 |
| Same close, Q8 and phases 2–4 residuals | Combining multiple fact sources remains unevaluated. A project controls how faithfully its fixture represents real use. | Phases 2–3, C2–C3, one bounded model per case |
| skills/components/scripts/rules_check.py generated(), components.rules | Guarded examples test rule applicability. Intent still needs independent examples. | Phases 2 and 4, C2 and C4 |
| skills/phase/process-phase/references/specify.md and phase.state check_testlock | Locked helpers and fixtures already exist. No automatic amendment of approved bytes. | Phase 5, C5 |
| Owner request for inheritance, PROVE.md method record | Earlier evidence can be reused. Its demonstrated scope must travel with it. | Phase 6, C6 |
| CONTRIBUTING.md, Every feature ships in both plugins, plugins.parity | Both installations require success and refusal evidence. | Every phase, §9 |

## 2. Contract proposal and product behavior

During Discuss, record a hypothesis, its scope, what would falsify it, and what the measurement cannot establish. Select relevant experiment kinds from feasibility, effectiveness, falsification, generalization and measurement validation. One trial may answer several questions. Preserve the frozen baseline and timebox. Never require a fixed experiment count.

Use a fictional lending desk. A patron may borrow an available copy with an active membership at the issuing branch. A second branch may use the same local member number. Moving activation after checkout must invalidate the earlier loan. Renaming the member consistently must preserve the answer. A missing observation in a partial population must remain unknown.

A counterexample is a successful discovery. Keep its evidence even when it leads to Pivot or Kill. A Go needs agreement on all required controls within the declared scope. When a measurement misses a deliberately wrong answer, report the measurement as inadequate. Do not treat that as product success or product failure. Preserve owner control of changes to exit criteria.

## 3. Dependencies and artifact homes

Linear sequence 1 → 2 → 3 → 4 → 5 → 6. Use the GND revision and synth extra in CONTRIBUTING.md. (r1) Consume existing GND only. The 391db8de pin provides exp, synth with explicit seeds, measure and gnd.api.transition. GND labels concern its checker. The project adapter owns event permutations, coverage and application comparisons. Require at least one genuinely generated conforming and one generated violating population from a supported constraint plus a replay with identical hashes of canonical facts and IDs. If unavailable, C2 remains blocked. Use separate fixed fixtures for partial data, empty sets, transitions and unsupported boundaries. Count these separately. An authored case cannot discharge a synthesis requirement. Keep authored finite fixtures for cases outside synthesis support and identify their origin. Never label an authored case as generated.

Keep protocol text in the shared phase sources, reports in the registered trial folder, summaries in prove.md and promoted fixtures under the project's acceptance lock. Keep example inputs separate from answers. Use temporary exports with local synthetic fixtures for installation checks. No project checkout, credentials or network service is required by the example.

## 4. Phases and completion criteria

1. **Claim and controls (C1).** [Draft spec](phase-1-spec.md). Validate a bounded claim with paired controls linked to a kept trial. Exercise legacy behavior. This establishes structural validity only.
2. **Worlds and constraints (C2).** Build small, versioned lending models with distinct relationships and cardinalities. Synthesize populations with GND and verify labels against independently written controls. Cover conforming, violating, boundary, empty and undecidable cases. Report unreachable requirements. Freeze the case manifest before evaluating the subject.
3. **Variation and transitions (C3).** (r1) Supply the working lending reference and the ignore-branch defect here to exercise reduction before phase 4. Render cases through a project adapter. Vary identifiers, representation, ownership and event order. Check predicted preservation or reversal at each decision. Compare expected and observed outcomes per case. Keep the smallest replay that retains each failure. Preserve original input and lineage.
4. **Measurement validation (C4).** Substitute faulty subjects in an isolated fixture, covering always allow, always deny, ignore branch, read future events, ignore copy availability, depend on literal patron name and coerce unknown to deny. Require the correct reference to agree and every designated fault to be detected by a relevant control. Record surviving faults individually. Do not modify user code.
5. **Promotion (C5).** Propose stable regression tests with source trial, rule, expected outcome and replay inputs. Demonstrate red on the faulty subject and green on the reference. Require normal approval and lock integrity. Detect changed labels and helpers. An existing lock cannot be silently rewritten.
6. **Inheritance and integration (C6).** Import evidence by digest, scope and revision. Distinguish covered, changed, unknown and untested assumptions. Reuse matching evidence. A new branch policy requires focused evidence for the new scope only. Deliver the end-to-end example, upgrade guidance and disposable offline installation recipe.

### Review amendments to C1–C6 (r1)

- C1 keeps separate input, expectation and observation files. The structural check verifies binding, not authorship or order. A trial keeps all exploration in its conclusions and raw results. Only promoted Go and measured Pivot controls enter the summary. A mixed Go/Kill example must retain the failed evidence outside that projection.
- C2 adds a separate challenge manifest. Each obligation carries a stable ID, rule digest, scope dimensions, required variants and dependency digests. The independently authored decision table maps availability, branch match and membership at checkout to the decision. An established disqualifier means deny, all three confirmed means allow, otherwise unknown. Freeze inputs and expected case IDs and labels before invoking any subject. The subject receives only inputs and implements its own state updates without importing the answer table. Include a deliberately wrong label against a hand-judged anchor. Neither GND's checker verdict nor the subject supplies application labels.
- C3 records each output against its manifest digest. Every reduction retains the original ID, original input digest, transformation list, reduced input and independently recomputed expectation. Check that the same discrepancy persists. C4 pairs the seven faults in listed order with inactive, eligible, wrong branch, late activation, unavailable copy, renamed eligible patron and incomplete membership. Remove all cross-branch cases and confirm that ignore-branch survives. An unrelated failure earns no credit.
- C2–C6 extend phase_tool.py check --prove. A separate challenge setting is advisory by default for supplied reports and required only by selection. Absent reports on legacy projects leave existing exits unchanged. Malformed selected evidence exits 1. For well-formed reports, classify missing coverage, missing execution or surviving required faults as inadequate_measurement before comparing the product. Otherwise report product_defect for any mismatch or supported for full agreement. Report observations even when credit is withheld. Expected unknown matching observed unknown tests uncertainty handling only. Missing execution never counts as unknown. Advisory findings do not change an otherwise successful exit. Required reports exit 1 for any outstanding obligation and 0 only for supported results with all prior gates satisfied.
- C5 additionally requires check --testlock to reject altered promoted bytes. Bind the replay, expectation, generator and adapter digests to the original manifest in the locked fixture. C6 imports earlier evidence into a new local registered trial, checking the source digest per obligation before reuse. Reject foreign method IDs. Compare structured dimensions only. Preserve ordinary unselected inheritance. Unknown or changed obligations receive no credit until measured.
- Each seed gets its own registered trial and measurement within the combined example budget. Problems with a generated case may be explored without changing the mandatory real baseline.

## 5. Documentation and compatibility

Each phase owns its affected skill text, docs/phase.html, both agent paths, inventory, installed cases, generated plugins and component index. Check synced use without a repository dependency. Phase 6 owns the complete walkthrough and any diagram or capture, taken from an actual run. Follow release bump policy, leaving publication to the owner.

## 6. Risks and controls

Start with advisory reporting for generated challenges. Require explicit selection before enforcement. Cap the initial example at 100 cases and 60 seconds per run, one measurement per trial, zero spend. Record wall time and truncation. A budget stop leaves remaining obligations uncovered. Keep the existing default two-hour trial ceiling. Use a predeclared second seed for a bounded generalization check. Never tune thresholds after observing results without a recorded decision. No claim of exhaustive correctness.

## 7. Outside scope

No arbitrary code generation or execution from model text, external applications, live services, universal mutation engine, automatic releases, new approval system or migration of existing locks. No requirement for every project to install GND for ordinary trials.

## 8. Execution, approval and review

Use released dvtm. Plan review through review_tool.py with agy and gemini-4-neon-high, then owner plan gate. Each numbered phase requires harvest, private token capture, spec and owner ruling, focused red and green, independent diff review, refactoring review, record and commit. Use the project's applicable readiness, reachability and safety gates. No delegation assumed. Close separately with independent review and a question sweep. Tagging, posting and merging require owner authority.

## 9. Verification and affected consumers

| Gate | Required observation | Consumer |
|---|---|---|
| C1 | Valid controls exit 0, missing or contradictory controls exit 1, existing trials unchanged | Phase authors |
| C2 | Same seed reproduces case IDs and labels. Empty coverage and swapped labels cannot earn Go | Generator authors |
| C3 | Renaming preserves the decision, late activation changes it. A dropped required variation is visible | Adapter authors |
| C4 | Detect 7/7 faults on designated controls. Withhold branch controls and require inadequate measurement. Require zero reference mismatches | Reviewers |
| C5 | Minimal replay fails on the faulty subject, succeeds on reference and detects fixture edits | Test authors |
| C6 | Matching evidence reused, expanded scope flagged, offline example reproduces C1–C5 in both plugins | Adopters |

Run local CI on the designated remote build host. Use focused pytest, strict index, plugin rebuild check, installed parity and staged checks from .devtools/project.md. Later case names await their phase specs. Full matrix once at close. Retain command, exit, revision, covered cases and residuals.

```text
dvt-close {"phases":["phase-1","phase-2","phase-3","phase-4","phase-5","phase-6"],"questions":["Which claims require enforcement?","What evidence can a later phase reuse?"],"requirements":{"exit":"bash devtools/ci_local.sh parity","build":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check"},"slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
```

## 10. Owner decisions and open questions

- Which claims require enforcement? Proposed default is advisory with explicit project selection for required claims.
- What evidence can a later phase reuse? Proposed default is exact scope and dependency matches with changed assumptions listed separately.
- Confirm the bounded lending example and budgets at the plan gate. All proposals remain open.
---
milestone: prove-experiments
station: plan
skill: process-milestone
scope: plan
date: 2026-12-14
gate:
  command: "ruling: delegated (auto=true) amended .planning/milestones/prove-experiments/notes/prove-experiments-plan.md sha256 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 74d90aab7354f987db8c25ef561a61272c52344a85fc9dcb97762cb0c342d1de
  - path: .planning/milestones/prove-experiments/notes/reviews/plan-r1/brief.json
    sha256: 2672f868f31430bd6313b2ee98f8aa7d74536f5a44ce65923d97be7eaef8cbc7
  - path: .planning/milestones/prove-experiments/notes/reviews/plan-r1/review.md
    sha256: abdc438d2a33d090b95f65c0bc1b92023fb201237ff936f82f0fa3d427c478de
  - path: .planning/milestones/prove-experiments/notes/reviews/plan-r1/FINDINGS.md
    sha256: f9caca5297415314cda6d1f6b6f28975fe791abbfffcc778f9f4d0747bbbdcd2
---

# Claim

Delegated approval covers the amended plan and six ordered phases.

## Gate output (verbatim)

    @dvtm:process-milestone prove-experiments auto=true
    Keep the milestone in dev-tools and consume existing GND capabilities only

    2026-12-14 delegated approval (auto=true) for .planning/milestones/prove-experiments/notes/prove-experiments-plan.md sha256 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7. Approve the amended plan, explicit enforcement, advisory reporting by default, reuse only for matching evidence, and the offline lending example with 100 cases and 60 seconds total. No additional spend. No publication.

The owner delegated this ruling. Gemini 4 Neon High through review_tool.py exited 0 with CHANGES_REQUESTED on bb91ab08fef0f24ffbfe172172b23598519d9ba5c0c9f72954ea4c19b65ee269. The [ledger](notes/reviews/plan-r1/FINDINGS.md) records all six dispositions. The amendments define the GND boundary, separate answers, require ineffective controls to be detected, reconcile formats, move the reference earlier and assign enforcement. No reviewer opinion attaches to the amendments.

## Boundary

The review and plan check do not establish runtime behavior. Each phase requires its own gate. Only phase 1 can proceed to its spec gate. Phases 2 through 6 each await the previous phase.

## Open questions

None outstanding at plan level. Verify enforcement and reuse in the close sweep.

## Refuted premises

Detecting every named fault alone could leave the inadequate-measurement verdict untested.
---
milestone: prove-experiments
station: phase-1-override
skill: process-milestone-phase
scope: phase-1-override
date: 2026-12-14
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 1
    output: |
      1 failed, 70 passed in 96.98s (0:01:36)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      ........................................................................ [ 82%]
      ...............                                                          [100%]
      87 passed in 79.27s (0:01:19)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=7bf601cb35aeff6b6156772ce07a98cbaea203d1027f19bc0803f4c6ab58410d
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k claim_controls -q"
    exit: 0
    output: |
      2 passed, 143 deselected in 14.03s
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      0.2.23 is ready: after the merge, run `release_plugins.py tag` on main
  - command: "phase_tool.py milestone attest --name prove-experiments --phase phase-1 --harness codex --format json --expect <token> --usage-stdin"
    exit: 1
    output: |
      BAD_REVIEW: the reviewed patch differs from the tested diff
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close
  reason: full platform matrix once at close
evidence:
  - path: .planning/milestones/prove-experiments/001-plan.md
    sha256: 480f08f90cac9868831968cf5d870eb3e2b740d2c709b12237d08caa113fdc97
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/phase-1-spec.md
    sha256: 0ae642001d80d6b3de43e38d34ec1b22d022752481840cf9d142446a9be91173
  - path: .planning/milestones/prove-experiments/notes/phase-1-ruling.md
    sha256: 7a7a8552fa13bc00248ac94570f82d6486e1739130f5ae56d1f6806026435a0d
  - path: .planning/milestones/prove-experiments/notes/phase-1-approval.json
    sha256: 0d94b6d82c33d148bb7884e023bbf635245f134acd39c18c22fffd89691695c3
  - path: .planning/milestones/prove-experiments/notes/phase-1-progress.json
    sha256: 2b48a4cb80f5eaf78b1b1e87f3c4e180f21fa6452203b2f9684feebd1789f7c9
  - path: .planning/milestones/prove-experiments/notes/phase-1-readiness.json
    sha256: ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c
  - path: .planning/milestones/prove-experiments/notes/phase-1-REACH-START.json
    sha256: 0ddf46751b6569d02320323014d30b1218379c100f10bb8c6c8d125527ba298e
  - path: .planning/milestones/prove-experiments/notes/reviews/gemini/README.md
    sha256: be63b1bb0313a726a118cbcc49bd9d11b859515fb17ae665a16109778ad6b351
  - path: .planning/milestones/prove-experiments/evidence/phase-1/verification.json
    sha256: 0900a87f58679b9681b8a5995cefec46492c09f197ac4e6dfd5de3360fd610f4
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 559358d7a05e422b23539068810c295ffe537973809bb4a261f683aec67eb4e3
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: c0a8af57cdf0322203efa8392fb67f4a7732ee36c5c2d163ee542f27bba80508
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r1/brief.json
    sha256: 0808e7541018d61b23833dc89f77c0d2aa3d970779c396db2bfb710423b0c728
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r1/diff.patch
    sha256: 89d5647ac7549db1e65abc895d0425d05a1961fa8d9c6c86a79bcf61f9ee4308
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r1/review.md
    sha256: 960a0d1126e77c7c6d6d58a12abb3146af292fff0519d563c3e80a2322459f62
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r1/run.json
    sha256: 4b0833579a402dabf3be8c01bd6f2a34ca2545f3b1fffee706eb608c466eddac
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 5f61ab4824af8a3346599615fff002e89677b78eafb106d9fac91a3b16137697
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 2f68813ad0fced2be123f8b37fc7defefbd0b68268c63d5b2f9696e207e8ad53
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r2/brief.json
    sha256: bc78849486c5e0abf4dd76a095071e68332a4fea911fc3a552f10b316994ef07
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r2/diff.patch
    sha256: a7a55ce56eaf2dbfff63b2e6adcf81f8defad2fddfb0fb5db882b64e1b3eba6c
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r2/review.md
    sha256: d836a9a8471d9e5b67e8a08a25fce7d3b0b99eedbdbefb2995dc2ec8446f1685
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r2/run.json
    sha256: df38ef196e4d8353d95fa0ccbe520fa736a14d5cdff0972ae07fa9fbb1b41af3
---

# Claim

The owner accepts C1 for progression to phase 2 under the evidence lane. Native attestation exited 1. This record preserves that distinction and leaves the native completion path available.

## Gate output (verbatim)

Owner messages on 2026-12-14, following the reported reviewer and review-base requirements of released dvtm 0.2.14

    the gemini is enough
    I override it

Native refusal at 8a87fc72

    "code": "BAD_REVIEW",
    "message": "the reviewed patch differs from the tested diff",

Final focused and parity results at f649e09f

    ........................................................................ [ 82%]
    ...............                                                          [100%]
    87 passed in 79.27s (0:01:19)
    plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=7bf601cb35aeff6b6156772ce07a98cbaea203d1027f19bc0803f4c6ab58410d

    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing

## Decision and evidence

The owner overrides the phase 1 review impediment for sequencing. Preserve both rounds and the independent record of what they reviewed. Do not repeat Claude review. This decision grants no publication, extra spend, controller use or waiver of later verification. The technical result remains unavailable for replay as a native prerequisite. Use this decision and its digest for manual dependency checks. Keep future owner gates, admission, capture, focused verification, independent review and close separate.

Gemini 4 Neon High requested changes at d668165f and 0a316d6c. One reviewer is one reviewer. The base was 78ec64ec instead of the original 85dd74ec. Both packets had truncated tails. Five regressions reproduced the first finding and seven reproduced the next two. Repairs 76b7b7de and f649e09f addressed all three. The second ledger contains the repair evidence. The verification JSON describes the earlier reviewed head only. The replacement attempt produced no opinion. The final repair received no further independent review.

FOCUS covers T1–T6, including compatibility, paid-trial behavior and the synced clients. PARITY covers T7 in both installations. BUILD and INDEX exited 0 without output. The initial missing-home case exited 2 instead of 1 and was corrected before the first review. Staged checks, changed index, export parity and reachability exited 0 on the final repair. Release status exited 1 to signal a local version ready for release. The owner retains publication. The full matrix remains at milestone close.

Private usage_capture.py check for Codex phase-1 exited 0 at implementation entry. The matching check --completed exited 0 with 138 observations and no trace issues. Three subsequent completed checks exited 0 with 5, 16 and 5 observations. Two earlier prompts had no open run and made no implementation changes. Private identifiers and raw observations stay outside Git.

The phase tool gained 200 lines and removed 3. The two test files gained 227 lines. The parity runner gained 55 and removed 2. Generated copies are counted separately from those source totals.

## Boundary

Structural agreement on binary controls cannot prove authorship, execution order, measurement sensitivity or generalization. The Markdown reader supports the tested conventions. No synthesis, fault detection, acceptance promotion or automatic lock change is claimed. No attestation was created. This override does not change the installed verifier or its results.

## Open questions

At close, how will the milestone report the absence of native replay for phase 1 and its dependent phases?

## Refuted premises

The amendment parent did not become the activation base. Native status retained 85dd74ec and the recorded patch comparison refused the other base. Review helper support for Gemini did not establish support in native attestation.

## Refactoring review

None needed. Reuse the existing phase trial facts and keep optional Markdown handling separate from the legacy reader. The handed-off file inventory and hand-off rule judge do not implement trial binding. The changes preserve the existing rules and phase status surfaces.
---
milestone: prove-experiments
station: phase-2
skill: process-milestone-phase
scope: phase-2
date: 2026-12-14
gates:
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-2 --harness codex --session <private>"
    exit: 0
    output: |
      Private run ID withheld.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_plugin_parity.py -k challenge -q"
    exit: 1
    output: |
      6 failed, 1 passed, 226 deselected in 45.12s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k challenge_files -q"
    exit: 1
    output: |
      21 failed, 88 deselected in 9.35s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k 'challenge_sidecar or challenge_grouping or challenge_mixed_methods or challenge_conflict' -q"
    exit: 1
    output: |
      15 failed, 114 deselected in 3.81s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge_valid_manifest' -q"
    exit: 1
    output: |
      2 failed, 147 deselected in 16.05s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      ........................................................................ [ 53%]
      ...............................................................          [100%]
      135 passed in 75.55s (0:01:15)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=20fd558add2b0a2d8cf4fcc05201c7a0b72279c3fb1df50b2d9ad6b862da25cb
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge -q"
    exit: 0
    output: |
      ....                                                                     [100%]
      4 passed, 145 deselected in 19.34s
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 378d6ef2"
    exit: 0
    output: |
      No output.
  - command: "python ../reach_gate.py phase --target codex/prove-base-378d6ef2 --state .planning/milestones/prove-experiments/notes/phase-2-REACH-START.json --output ../p2reach.json --summary"
    exit: 0
    output: |
      enforced cumulative: 0 obligations, 0 missing
      enforced local: 1 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      version in the tree: 0.2.24
      released: none yet
      a release is due: run `release_plugins.py tag` on main
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 5e30a9db --strict"
    exit: 0
    output: |
      changed against 5e30a9db (5e30a9d): 64 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range aed3a2ef..HEAD"
    exit: 0
    output: |
      component search exited 0
  - command: "python ../released214/coders/scripts/coders_tool.py check --base 5e30a9db --pending ../phase2-message"
    exit: 0
    output: |
      check: 2 commit(s) checked after 5e30a9db, 0 refused
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-2 --harness codex --session <private> --completed <private>"
    exit: 0
    output: |
      115 observations, 0 unknown rows, 0 trace issues. Private identifiers withheld.
  - command: "phase_tool.py milestone status --name prove-experiments --phase phase-2 --harness codex --format json"
    exit: 1
    output: |
      "code": "MISSING_APPROVAL",
      "message": "missing committed .planning/milestones/prove-experiments/notes/phase-2-approval.json",
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close
  reason: full platform matrix once at close
evidence:
  - path: .planning/milestones/prove-experiments/001-plan.md
    sha256: 480f08f90cac9868831968cf5d870eb3e2b740d2c709b12237d08caa113fdc97
  - path: .planning/milestones/prove-experiments/002-phase-1-override.md
    sha256: f0412a77a11d237563a19c13f0d0e5ae224dee0ffe7b264d65706f6c617f5c7e
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/phase-2-REACH-START.json
    sha256: a1cfd02d21791c97d24e11b5a096f044faccec3f94e3581ff17f0ef5debc5e62
  - path: .planning/milestones/prove-experiments/notes/phase-2-readiness.json
    sha256: ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c
  - path: .planning/milestones/prove-experiments/notes/phase-2-ruling.md
    sha256: f28d71cfe9fc57dcf3168b544b020f1b9cd3bcf2a6844183317e03cd1649a83f
  - path: .planning/milestones/prove-experiments/notes/phase-2-spec.md
    sha256: 44b130b606548ed8e455d19ac999e56078f556ebd9e6400a6c0b2737fbdc5e1c
  - path: .planning/milestones/prove-experiments/notes/phase-2-corpus/README.md
    sha256: bd8b5cc6d43328358f3a7985e383f675ad54a0d68ea518f2d4c089d297513cd6
  - path: .planning/milestones/prove-experiments/notes/phase-2-corpus/answers.json
    sha256: 33d9acd3a56fa78096feb1df2e249bc3951d7986d3c5839ca919ba90a76fff15
  - path: .planning/milestones/prove-experiments/notes/phase-2-corpus/inputs.json
    sha256: 0c699d77f4c2fc29862e44f2fdb35825037b5257880fe3412e999a158de96e80
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 0aeaf2b0cd091a586f3c5517f3e33d132926f84aede5d401406b8e7f68e57fde
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 95a2ca76a6193d44b23eae0dcdab2241a5cefaa07ca7662adc1adbee92ebe95d
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r1/brief.json
    sha256: eb3d67509b744150654c1d2a1e481ea4b361f4ad316b573bf391fd00f77ab5c7
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r1/diff.patch
    sha256: 7b248e67828e715c32cf2246b0890b1f870d481edbf0f5dc29a8cfd65d40e4f4
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r1/review.md
    sha256: e278d4d1998b51451afbeb5814df8051f09b4b9acaee7f5de93605d46afbbd24
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r1/run.json
    sha256: d72db44cddff9a612f674c6af496e43ead80d2c8efc01d97f4c64a894c15157a
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r2/BRIEF.md
    sha256: 7681855a4d165b90cec836d20674e27a9337811581315042656dd2f8e9688c0f
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: f3b4d56ccbd8d3fe99ff4c748873ea50a452162f41076e5536d19a84e81d3524
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r2/brief.json
    sha256: 58a1b3ef5032f713e21afa1400e596bf91e497a168d2d0594507ab8133cccf07
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r2/diff.patch
    sha256: e0fe64c3c17d1227ef85cebf0d946af94cb03115eac6f022179f1ff2cd16018a
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r2/review.md
    sha256: 18101f5526208e56e16d75c31ad5efa0db696ffb32228ddf96ac3ff51ecd55b9
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-2-r2/run.json
    sha256: 590dea5ece03cdc4b8e8fd009f7fc50d9e2eba9b3526d877d8b4e82bbbb3acb3
  - path: .planning/milestones/prove-experiments/evidence/phase-2/reach.json
    sha256: 9071c9a7fd07d7338c63e468cb2445a4c0a6146aae9af8deafda66e1af5246d5
  - path: .planning/milestones/prove-experiments/evidence/phase-2/replay.json
    sha256: 1f251ce4cffad2781f0de6efbb69ad98db1aae37defcc14d33da5bfd030e8a31
  - path: .planning/milestones/prove-experiments/evidence/phase-2/verification.json
    sha256: af46b43f9527fef92b6ef76e2ed294819d7a6e3b0249c59141a64cc5a9586acd
---

# Claim

The phase 2 focused gates exited 0 for C2 at 1e52b20a. The evidence lane records generation and replay under the delegated ruling and the sequencing decision in 002-phase-1-override.md.

## Gate output (verbatim)

    135 passed in 75.55s (0:01:15)
    4 passed, 145 deselected in 19.34s
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 1 obligations, 0 missing
    VERDICT: APPROVE

## Decision and evidence

The owner delegated phase 2 under auto=true. The approved spec and ruling bind D1–D4. T1–T6 exercised the public command, example and synced readers. T7 exercised both installed layouts. Initial missing behavior and all five reproduced findings are recorded separately from the final exits. A swapped-answer fixture first stopped on its missing directory. Creating that directory let the test reach the anchor check. The second parity mutation exposed that the inner probe returned a discrepancy without refusing it. Both layers now check the frozen result.

Two kept trials, EXP-001-trial and EXP-002-trial, used seeds 17 and 29 with GND 0.7.1. Each produced eleven authored cases and two generated cases in under half a second. Every manifest, challenge report, input and answer hash matched its independent replay. The hash inventory is in evidence/phase-2/replay.json. Full trial directories and private usage records stay outside Git. The replay gate can regenerate the cases. Each trial reports 13/15 variants and zero executions. Empty and unsupported variants remain uncovered.

Gemini 4 Neon High found five issues at ecddd4c7. All reproduced before repair. The repair at 1e52b20a corrected the sidecar checks, per-copy grouping, mixed methods, installed probes and overwrite handling. The second review at 9f4f4d2d confirmed all five repairs and returned no findings. One reviewer is one reviewer. The reviewer inspected text and could not run tests or inspect every generated copy due to packet truncation. The remote gates directly checked those deliveries. The retained patch and brief preserve diff context whitespace.

The component changes cover phase.state, plugins.parity, plugins.release, subsystem.release, subsystem.rule_check and subsystem.phase_status. The index originally required six rereads. All six entries now describe the changed behavior. The replays in .devtools/reach-evidence.json discharge the changed digest branch for the build root. The focused tests check its actual behavior. The phase reader gained 153 lines and removed one. The tests gained 320 lines, the generator 168 and the parity runner 47 with four removed. Generated deliveries are separate.

The completed implementation capture exited 0 with 115 observations, 105692 fresh input tokens, 9147144 cache reads, zero cache writes, 33102 output tokens and 1620 reasoning output tokens. No unknown rows or trace issues were reported. The pending coder check exited 0. The record commit is checked separately after commit.

## Boundary

Native status exited 1 because the manual dependency decision supplies no native approval JSON. No native receipt or verifier change is claimed. Release status exited 1 for a local version awaiting publication. No publication was authorized. No pull request exists for this branch. The full suite remains due at milestone close.

Generation cannot establish product support, application execution, independent authorship or protection against coordinated replacement of every file. Application labels and GND constraint labels have separate meanings. The generator expects integer seeds. The CLI and evidence reader enforce that contract. The subject, transformations, reductions and later fault controls are outside this phase.

## Open questions

How should phase 3 preserve a branch-specific discrepancy while shrinking the input? Carry the missing native replay question from record 002 to close.

## Refuted premises

The initial implementation assumed a single copy when checking branch uniqueness. The phase-2-r1 ledger F2 and five grouping regressions disprove that premise. The installed probe initially observed only invalid evidence. F4 showed that it missed a mutation rejecting all valid reports. Both ledger and repair review digests appear above.

## Refactoring review

Executed. Extracted the installed challenge probe, retaining the paired-control fixture and registration setup. Reused trial_facts method keys. The milestone test report reader judges pytest calls and cannot verify a challenge manifest. The release pin edit preserved the existing inventory checks. No additional refactor deferred.
---
milestone: prove-experiments
station: phase-3
skill: process-milestone-phase
scope: phase-3
date: 2026-12-14
gates:
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-3 --harness codex --session <private>"
    exit: 0
    output: |
      Private run ID withheld.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_plugin_parity.py -k 'variation or challenge_execution' -q"
    exit: 1
    output: |
      4 failed, 278 deselected, 20 errors in 1.59s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k variation -q"
    exit: 1
    output: |
      19 failed, 3 passed, 129 deselected in 10.69s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k variation -q"
    exit: 1
    output: |
      10 failed, 25 passed, 129 deselected in 20.88s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge_comparison -q"
    exit: 1
    output: |
      6 failed, 2 passed, 151 deselected in 86.54s (0:01:26)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k 'future_identifier or incomplete or not_truncated' -q"
    exit: 1
    output: |
      1 failed, 2 passed, 165 deselected in 2.68s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      ........................................................................ [ 41%]
      ........................................................................ [ 82%]
      ..............................                                           [100%]
      174 passed in 123.12s (0:02:03)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=7dc6f6977fd7b55a470e04d5bede84e282bbf427d6fb480e1773149bcf00bacc
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge -q"
    exit: 0
    output: |
      ..............                                                           [100%]
      14 passed, 145 deselected in 99.75s (0:01:39)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 378d6ef2"
    exit: 0
    output: |
      No output.
  - command: "python ../reach_gate.py phase --target codex/prove-base-378d6ef2 --state .planning/milestones/prove-experiments/notes/phase-3-REACH-START.json --output ../p3reach.json --summary"
    exit: 0
    output: |
      enforced cumulative: 0 obligations, 0 missing
      enforced local: 1 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      version in the tree: 0.2.25
      released: none yet
      a release is due: run `release_plugins.py tag` on main
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base f3dfea7a --strict"
    exit: 0
    output: |
      changed against f3dfea7a (f3dfea7): 64 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range 90c9ff54..HEAD"
    exit: 0
    output: |
      component search exited 0
  - command: "python ../released214/coders/scripts/coders_tool.py check --base f3dfea7a --pending ../phase3-message"
    exit: 0
    output: |
      check: 3 commit(s) checked after f3dfea7a, 0 refused
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-3 --harness codex --session <private> --completed <private>"
    exit: 0
    output: |
      87 observations, 0 unknown rows, 0 trace issues. Private identifiers withheld.
  - command: "phase_tool.py milestone status --name prove-experiments --phase phase-3 --harness codex --format json"
    exit: 1
    output: |
      "code": "MISSING_APPROVAL",
      "message": "missing committed .planning/milestones/prove-experiments/notes/phase-3-approval.json",
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close
  reason: full platform matrix once at close
evidence:
  - path: .planning/milestones/prove-experiments/001-plan.md
    sha256: 480f08f90cac9868831968cf5d870eb3e2b740d2c709b12237d08caa113fdc97
  - path: .planning/milestones/prove-experiments/002-phase-1-override.md
    sha256: f0412a77a11d237563a19c13f0d0e5ae224dee0ffe7b264d65706f6c617f5c7e
  - path: .planning/milestones/prove-experiments/003-phase-2.md
    sha256: 08599a616e1ad4702dfa3022212b070386b0b0e61bfc3a528dede9b261821ead
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/phase-3-REACH-START.json
    sha256: 59f598566facda92c28cdca718010e24a350b8720a8f72ee627c6a20e73e47d0
  - path: .planning/milestones/prove-experiments/notes/phase-3-readiness.json
    sha256: ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c
  - path: .planning/milestones/prove-experiments/notes/phase-3-ruling.md
    sha256: effe1903ef10a1031bbcdf086d15b746330e32e71c0f32025fd8b62e61e0a706
  - path: .planning/milestones/prove-experiments/notes/phase-3-spec.md
    sha256: 09a1d2a28dc767f96863e2dc1aae8fa0fb7321009342d56a3332b14c25f4b793
  - path: .planning/milestones/prove-experiments/notes/phase-3-corpus/README.md
    sha256: 4542c05a3c2460c850fdbd7ea1c26e6945aebf069c783383d21a228f2d70a7a4
  - path: .planning/milestones/prove-experiments/notes/phase-3-corpus/answers.json
    sha256: b5b201b39ce348c6b18943f6a1b69526dde4a37bea5c7c3ece305f2fb8ed848d
  - path: .planning/milestones/prove-experiments/notes/phase-3-corpus/inputs.json
    sha256: 8908b3b795eff637f8cb546af5f61f1fc96c721a8f8c62d05dfce3583660cec1
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 5d260e731498dc8961d88e887913d35aa145d4bb3db9b64efe8ef63adf401673
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 3de27c239bd787f5146aa44581e1afc5681b621181b6af5632812f26ef148142
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r1/brief.json
    sha256: 1a181caf7ab5939b6ca0a0996dcdc64dd26a96e4b66ef26c8579dc5a5c542447
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r1/diff.patch
    sha256: a8d18c42383c96f9a3b830e12c94dd06071205e5606a8151ec54799c0d7be84b
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r1/review.md
    sha256: 0330f1e45f4094a3707088baf90343852a93eb8303ae61c60cd5bdae968f3fa6
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r1/run.json
    sha256: f44cdda8fce60b1a79f30685ab16a7e8fa110c246d85c0519e9f490cf94e6c97
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r2/BRIEF.md
    sha256: 6fbcba3b9957f4bc31aee4763aa42f5312b8ada38599dc4c843b2b968e1fef2d
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: 7b79e381787253f44f0c46cd4cf1fb2b90496b7b727cf780c5e9daf74504cdc9
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r2/brief.json
    sha256: a19256c97ffe808748e6ebc189d81e55aa597b775fe9f0dc245f95368c4c312a
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r2/diff.patch
    sha256: 6057429a7720c13845300a9e0f0418090498211efa458adbf5d2cff3c7571c05
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r2/review.md
    sha256: 9b9e47715d970a729a9730bcd4bcb8628e9052ead97a617556b8d103811af821
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r2/run.json
    sha256: 57d2f48af832c42ba153d208dcd96045e77837bb4c4691d689905ead3950ed7e
  - path: .planning/milestones/prove-experiments/evidence/phase-3/reach.json
    sha256: da53fe46290fe1fb96a185f7f41d233cc4e65d7a3c0b1b5555ba23dc32f19a46
  - path: .planning/milestones/prove-experiments/evidence/phase-3/replay.json
    sha256: 17051716bbb3f2222689ad9c685ad53096703311237c4ecd5d41f44f846937c8
  - path: .planning/milestones/prove-experiments/evidence/phase-3/verification.json
    sha256: 007382b6aed860c0088fd78df7d5812c0e00fa165eba00ca92679d397044112a
---

# Claim

The phase 3 focused gates exited 0 for C3. The delegated ruling and record 003 establish the evidence-lane sequence. Phase 3 measures variations and retains discrepancies. Phase 4 owns the fault score.

## Gate output (verbatim)

    174 passed in 123.12s (0:02:03)
    14 passed, 145 deselected in 99.75s (0:01:39)
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 1 obligations, 0 missing
    VERDICT: APPROVE

## Decision and evidence

The owner delegated D1–D4 through auto=true. Readiness, admission and the original reach anchor at f3dfea7a preceded the specification. The phase 3 ruling binds seven controls separately from their answers. T1–T6 cover the adapter and subjects, trial evidence and both synced clients. T7 covers the installed workflows. The initial tests exposed missing scripts and then a reader that ignored execution. All gates ran at the approved focused cadence. The pending coder check exited 0, with a post-commit check due on the record.

In the final registered trials, seed 17 and seed 29 each produced 19 rendered cases and 38 observations. Neither run was truncated. Each took less than a second including generation. The reference had zero mismatches. Ignore-branch returned allow instead of deny twice per seed. The reduction removed an annotation and the unrelated grant from the larger witness. The other witness needed no deletion. The replay inventory binds the exact execution reports, original inputs and retained reductions. Complete trial folders remain outside history on the build host. The tests can regenerate them. Unknown and unexecuted observations remain distinct. The C2 zero-subject and unsupported gaps stay visible.

One reviewer is one reviewer. Gemini 4 Neon High found seven issues at 39d72779. The first ledger binds each reproduction. The old no-op test stayed green with its target guard removed. Re-keying the altered input isolated the intended check. Ten variation and six mutation cases exposed problems before 98faee7e. Gemini approved the repairs at 2b92fb60 with no new findings. The review was by inspection and did not cover the whole truncated packet. Installed parity and mutations ran separately. The retained review patch and brief preserve their original whitespace.

The second round noted missing incomplete-replay tests and a malformed identifier on a future event. The latter reproduced. Follow-up e6328345 validates identifiers before applying event time and adds regression coverage. It received no further independent opinion under the two-round budget. The final focused gate covered this follow-up. The installed reader and runner remained unchanged from 98faee7e.

The component edits cover phase.state, plugins.parity, plugins.release, subsystem.release, subsystem.rule_check and subsystem.phase_status. The reach replay exercises the packaging root and the focused cases verify child digest checks directly. The example gained 275 lines. The phase reader gained 151 and removed two. The parity runner gained 35 and removed two. The two test files gained 299 lines. These totals exclude regenerated files.

Private usage capture exited 0 at entry and completion with 87 observations, 49820 fresh input tokens, 14885473 cache reads, zero cache writes, 25374 output tokens and 1594 reasoning output tokens. No unknown rows or trace issues were reported. Identifiers and raw observations remain private.

## Boundary

Native status exited 1 for missing approval JSON. The sequencing decision in record 002 remains distinct from native replay. No substitute approval or attestation was issued. Release status exited 1 for unpublished local version 0.2.25. No pull request exists. Full CI remains at milestone close.

The frozen fictional cases do not establish fidelity to an adopter's baseline. The checker validates submitted links and deletion sequences without running subjects or proving minimality. Exhausted searches preserve incomplete replays. No claim of seven-fault coverage, product support, lock promotion or inherited evidence.

## Open questions

How will phase 4 demonstrate that an unrelated discrepancy earns no credit when all branch controls are withheld? Carry the missing native replay question from record 002 to close.

## Refuted premises

The first ledger F1 and F2 show why stale IDs could conceal a missing transformation check. F4 shows that a budget stop once discarded the best replay. F7 refutes the assumption that a single fixed desk number exercises the policy. The bound ledgers and replay evidence above retain these outcomes.

## Refactoring review

Executed. Extracted the installed execution probe while reusing the registered challenge fixture. Kept execution reading separate from rendering and application evaluation. Independent identifier interpretation keeps a subject implementation out of the oracle. The release inventory check still serves both deliveries. No additional refactor deferred.
---
milestone: prove-experiments
station: phase-4
skill: process-milestone-phase
scope: phase-4
date: 2026-12-14
gates:
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-4 --harness codex --session <private>"
    exit: 0
    output: |
      Private run ID withheld.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_plugin_parity.py -k 'test_fault or challenge_validation' -q"
    exit: 1
    output: |
      35 failed, 1 passed, 327 deselected in 26.81s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k test_fault -q"
    exit: 1
    output: |
      12 failed, 50 passed, 168 deselected in 20.09s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k test_fault -q"
    exit: 0
    output: |
      62 passed, 168 deselected in 23.35s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      ........................................................................ [ 30%]
      ........................................................................ [ 61%]
      ........................................................................ [ 91%]
      ....................                                                     [100%]
      236 passed in 107.16s (0:01:47)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=355890eaac9a9c9c7f2c9dd4b66bbc757b1d9b5c29e3eb906190eab17574daf2
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge -q"
    exit: 0
    output: |
      ..................                                                       [100%]
      18 passed, 145 deselected in 88.71s (0:01:28)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 378d6ef2"
    exit: 0
    output: |
      No output.
  - command: "python ../reach_gate.py phase --target codex/prove-base-378d6ef2 --state .planning/milestones/prove-experiments/notes/phase-4-REACH-START.json --output ../p4reach.json --summary"
    exit: 0
    output: |
      enforced cumulative: 0 obligations, 0 missing
      enforced local: 2 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      version in the tree: 0.2.26
      released: none yet
      a release is due: run `release_plugins.py tag` on main
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base a60f1dfd --strict"
    exit: 0
    output: |
      changed against a60f1dfd (a60f1df): 47 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range aec4429a..HEAD"
    exit: 0
    output: |
      component search exited 0
  - command: "python ../released214/coders/scripts/coders_tool.py check --base a60f1dfd --pending ../phase4-message"
    exit: 0
    output: |
      check: 2 commit(s) checked after a60f1dfd, 0 refused
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-4 --harness codex --session <private> --completed <private>"
    exit: 0
    output: |
      65 observations, 0 unknown rows, 0 trace issues. Private identifiers withheld.
  - command: "phase_tool.py milestone status --name prove-experiments --phase phase-4 --harness codex --format json"
    exit: 1
    output: |
      "code": "MISSING_APPROVAL",
      "message": "missing committed .planning/milestones/prove-experiments/notes/phase-4-approval.json",
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close
  reason: full platform matrix once at close
evidence:
  - path: .planning/milestones/prove-experiments/001-plan.md
    sha256: 480f08f90cac9868831968cf5d870eb3e2b740d2c709b12237d08caa113fdc97
  - path: .planning/milestones/prove-experiments/002-phase-1-override.md
    sha256: f0412a77a11d237563a19c13f0d0e5ae224dee0ffe7b264d65706f6c617f5c7e
  - path: .planning/milestones/prove-experiments/003-phase-2.md
    sha256: 08599a616e1ad4702dfa3022212b070386b0b0e61bfc3a528dede9b261821ead
  - path: .planning/milestones/prove-experiments/004-phase-3.md
    sha256: dd4327fe6a3dae26d977c7cd32ef7f70b7b72d18f22070f221d201e8931fff0c
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/phase-4-REACH-START.json
    sha256: 6a0c6f441ff7a2322e04a90d563d32fcf1681bd7df6cfb13a1ff094ee38bce27
  - path: .planning/milestones/prove-experiments/notes/phase-4-readiness.json
    sha256: ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c
  - path: .planning/milestones/prove-experiments/notes/phase-4-ruling.md
    sha256: 534460b3dbc6cfb9e5ce36053b8defafbe2c8b2e1f57b58da3c17430c5581a4c
  - path: .planning/milestones/prove-experiments/notes/phase-4-spec.md
    sha256: 169b44d01de30240d3f0f86e767114144833ee624480608ea81ff648814258d7
  - path: .planning/milestones/prove-experiments/notes/phase-4-corpus/README.md
    sha256: 642b5393362e1c3dd91cbab5beea5de008f29275e6d0c2dda6b42c01ddbceff6
  - path: .planning/milestones/prove-experiments/notes/phase-4-corpus/answers.json
    sha256: bc52ff8295107824533f61188fb99fb4dab562bd4d47da4c650715db1caf59f7
  - path: .planning/milestones/prove-experiments/notes/phase-4-corpus/controls.json
    sha256: 0b2b1991a542bbac6580392ed926cae835fe152da86799609bc58150497edbf3
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r1/BRIEF.md
    sha256: 12405009614d1ce7089d0f6fd94ecc517d3e5d11b9faa673cb86c1e83fe20ab3
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: cfcca425c6480b1659c0c37ef963c224cf84fb49d73cd69aebc88d67753ee648
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r1/brief.json
    sha256: 8d7d8ba873ce481f0be53f1c366b362eb1085c6d6a1bea1c3a5ffb9ecc79d9be
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r1/diff.patch
    sha256: 6c2c695c71deb9c86181374e8260f61eaff953feb0fec71d36013f1e46caff11
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r1/review.md
    sha256: f20eac90862bd8b42b57629ba3e34d6f35b815b0f02b4ca90e906630aec42aeb
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r1/run.json
    sha256: fed466b9b62d63e22757fcfa5c5e750432fe7976fd788b874d01503c21ef81b3
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r2/BRIEF.md
    sha256: f6142c87bd8b0856e1a630161edf79d72f18617d8283fffdd91e62707fdb2e60
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r2/FINDINGS.md
    sha256: 6a2de35ef92d1a90b1be884ae461555f30e0e28d7b519b02be94bf76d2f70a7b
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r2/brief.json
    sha256: 87d76f2637739f02fb2f64e45a2ba56f3e2190e77bf454181cdb194acc70dcf5
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r2/diff.patch
    sha256: f8efbf6a446abe57f8f07f72d71b19afffa4ededdd47f31b919438b2dbe0bc4b
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r2/review.md
    sha256: bdc31096b97a9419bf0cf6e8841991d84e13c8e2292828ac22e1ea2eecd19447
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-4-r2/run.json
    sha256: 371c2155e9c994370e17c37c74ef5bb953ed96e38e378a6675abf4e82be47044
  - path: .planning/milestones/prove-experiments/evidence/phase-4/reach.json
    sha256: 252dfe3a40be337563ff21ffb00900583d9684ce063c7155f364912d650a0c14
  - path: .planning/milestones/prove-experiments/evidence/phase-4/replay.json
    sha256: 8261594a750793f98e71f20a46abc953ad432444dacbad67864df038fe448dfa
  - path: .planning/milestones/prove-experiments/evidence/phase-4/verification.json
    sha256: 7e99c75b18c2c2e9e188131e4476052e5f1f6c47a308b140eb20181b8577c370
---

# Claim

Phase 4 meets C4 for the seven declared faults. Record 004 and the delegated ruling establish the evidence-lane sequence. The example still reports inadequate_measurement because the C2 gaps remain.

## Gate output (verbatim)

    236 passed in 107.16s (0:01:47)
    18 passed, 145 deselected in 88.71s (0:01:28)
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 2 obligations, 0 missing
    VERDICT: APPROVE

## Decision and evidence

The delegated ruling approved D1–D4 after admission and readiness at a60f1dfd. The initial red gate preceded 2c0695dc. On beast-3 the T1–T7 focused, mutation, installed parity, build, index, reach and range checks exited 0 on the repaired implementation c98e0cc0. The final evidence tree through 480c43e5 also cleared staged and reach checks. The pending coder check exited 0.

Seeds 17 and 29 each yielded 19 cases and 152 observations in under one second without truncation. Each registered trial reused the reference and ignore-branch and exercised six other faults. Each reference had zero mismatches. All seven distinct designated outcomes appeared. Withholding both cross-branch cases left ignore-branch alive, with no retained mismatch. The score fell to 6/7. An unrelated difference earns no credit. The independent complete fixture demonstrates support and product defect, with adequacy taking priority over a candidate error. The replay inventory binds both measurements and lists the withheld case IDs.

One reviewer is one reviewer. Gemini 4 Neon High reported five findings. Twelve tests reproduced problems on 2c0695dc. Three contrasts exposed overly broad substitutes in disposable copies. The repairs at c98e0cc0 protect digest checks, retained scoring, trial isolation, fault contrasts and flat quoted bindings. Gemini approved the diff through 634abafe with zero new findings. Both opinions were by inspection with limited packet coverage. The original briefs and patches retain their whitespace.

The reader gained 173 lines and removed 19. The example gained 99 and removed four. The two test modules gained 314 lines and the parity runner gained 55 and removed two. Regenerated copies are separate. Components cover phase.state, plugins.parity, plugins.release, subsystem.release, subsystem.rule_check and subsystem.phase_status.

Private usage capture exited 0 at entry and completion with 65 observations, 66997 fresh input tokens, 11683138 cache reads, zero cache writes, 25219 output tokens and 1002 reasoning output tokens. Zero unknown rows and trace issues. Identifiers and raw observations remain private.

## Boundary

Native status exited 1 for missing approval JSON. Record 002 governs sequencing. No substitute receipt or attestation. Release status exited 1 for unpublished 0.2.26. No pull request exists. Full CI remains at close. This bounded demonstration gives no credit for unmeasured scope. Promotion and inheritance remain C5 and C6.

## Open questions

Which exact bytes must the approved lock protect so a later replay cannot silently change its expectation or helper? Carry the missing native replay question to close.

## Refuted premises

Withholding an unrelated case need not invalidate every control. A malformed trial binding need not invalidate other trials. A positive example alone cannot distinguish a named fault from a broader substitute. See F2–F4.

## Refactoring review

Executed. Reuse the frozen execution matrix, separate control plan binding and share verdict priority across both cohorts. Extract the installed validation probe. The component search matches for milestone report checks and ignored hand-off inventory serve different formats and cannot verify challenge reports or the release inventory. Keep their existing consumers separate.
---
milestone: prove-experiments
station: phase-5
skill: process-milestone-phase
scope: phase-5
date: 2026-12-14
gates:
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-5 --harness codex --session <private>"
    exit: 0
    output: |
      Private run ID withheld.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_plugin_parity.py -k promotion -q"
    exit: 1
    output: |
      23 failed, 1 passed, 393 deselected in 34.19s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge or promotion' -q"
    exit: 1
    output: |
      6 failed, 16 passed, 145 deselected in 119.14s (0:01:59)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k promotion -q"
    exit: 1
    output: |
      6 failed, 22 passed, 230 deselected in 15.04s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k promotion -q"
    exit: 0
    output: |
      28 passed, 230 deselected in 19.01s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k 'promotion_legacy or promotion_other_keys' -q"
    exit: 1
    output: |
      6 failed, 10 passed, 249 deselected in 4.31s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k 'promotion_legacy or promotion_other_keys' -q"
    exit: 0
    output: |
      16 passed, 249 deselected in 5.34s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      ........................................................................ [ 26%]
      ........................................................................ [ 53%]
      ........................................................................ [ 79%]
      .......................................................                  [100%]
      271 passed in 124.51s (0:02:04)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=847e71f91d89197c5f32551cef26532c6d62adfa2d5550729eb1ac8395297470
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k 'testlock or relock or malformed_active_lock' -q"
    exit: 0
    output: |
      .....................                                                    [100%]
      21 passed, 604 deselected in 250.91s (0:04:10)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge or promotion' -q"
    exit: 0
    output: |
      ......................                                                   [100%]
      22 passed, 145 deselected in 110.22s (0:01:50)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 378d6ef2"
    exit: 0
    output: |
      No output.
  - command: "python ../reach_gate.py phase --target codex/prove-base-378d6ef2 --state .planning/milestones/prove-experiments/notes/phase-5-REACH-START.json --output ../p5reach.json --summary"
    exit: 0
    output: |
      enforced cumulative: 0 obligations, 0 missing
      enforced local: 1 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      version in the tree: 0.2.27
      released: none yet
      a release is due: run `release_plugins.py tag` on main
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base f263dcee --strict"
    exit: 0
    output: |
      changed against f263dcee (f263dce): 53 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range 569d9427..HEAD"
    exit: 0
    output: |
      component search exited 0
  - command: "python ../released214/coders/scripts/coders_tool.py check --base f263dcee --pending ../phase5-record"
    exit: 0
    output: |
      check: 4 commit(s) checked after f263dcee, 0 refused
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-5 --harness codex --session <private> --completed <private>"
    exit: 0
    output: |
      102 observations, 0 unknown rows, 0 trace issues. Private identifiers withheld.
  - command: "phase_tool.py milestone status --name prove-experiments --phase phase-5 --harness codex --format json"
    exit: 1
    output: |
      "code": "MISSING_APPROVAL",
      "message": "missing committed .planning/milestones/prove-experiments/notes/phase-5-approval.json",
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close
  reason: full platform matrix once at close
evidence:
  - path: .planning/milestones/prove-experiments/001-plan.md
    sha256: 480f08f90cac9868831968cf5d870eb3e2b740d2c709b12237d08caa113fdc97
  - path: .planning/milestones/prove-experiments/002-phase-1-override.md
    sha256: f0412a77a11d237563a19c13f0d0e5ae224dee0ffe7b264d65706f6c617f5c7e
  - path: .planning/milestones/prove-experiments/003-phase-2.md
    sha256: 08599a616e1ad4702dfa3022212b070386b0b0e61bfc3a528dede9b261821ead
  - path: .planning/milestones/prove-experiments/004-phase-3.md
    sha256: dd4327fe6a3dae26d977c7cd32ef7f70b7b72d18f22070f221d201e8931fff0c
  - path: .planning/milestones/prove-experiments/005-phase-4.md
    sha256: 4675b4e887000890e6dd7562b73749799b306bb3b722058bdf1e052e855b7070
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/phase-5-REACH-START.json
    sha256: 314138c2d93d396f6f02c1e7be3e63cbe51691cc140f16fa7e10356678d77b73
  - path: .planning/milestones/prove-experiments/notes/phase-5-readiness.json
    sha256: ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c
  - path: .planning/milestones/prove-experiments/notes/phase-5-ruling.md
    sha256: 746cc5ba13a05f19f836e6741963328de11c00597f7c3fa6918095ed9c9a54e9
  - path: .planning/milestones/prove-experiments/notes/phase-5-spec.md
    sha256: ff68638647af0dcb6f8754a8d5f297ed1c574375894c073a8261945bf5997289
  - path: .planning/milestones/prove-experiments/notes/phase-5-corpus/README.md
    sha256: 5754ec805853d7dcc52e49538f60d02453bb0062af8961dc081a1b1c73a74e32
  - path: .planning/milestones/prove-experiments/notes/phase-5-corpus/answers.json
    sha256: 12d31746d038200563222f75d871c5503d9aa5057c648255f1bdbb1412ab8f2b
  - path: .planning/milestones/prove-experiments/notes/phase-5-corpus/controls.json
    sha256: 914e9851449615bd510921f409e3969797b02ceae9a599284c8282520e035bdc
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r1/BRIEF.md
    sha256: e0a2c384087bb8c13677c8db3320e7aafaf67548bfbf0ed84dfe377c5324cffa
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r1/FINDINGS.md
    sha256: 964e5b4477e6463b741d214d6054d22e5ae251f8147b812195e93b6f19516974
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r1/brief.json
    sha256: 0bddb4697db3b288e53bd6449cddd48aa681c613e13bd1c17d874fc2a9575118
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r1/diff.patch
    sha256: 03547d624d923980e0a7562e1440d91889895a6a9b92cf649fa31b09ed0470a2
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r1/review.md
    sha256: ee66eb974297c9485071274a2122762dc411f6522dd107737e59e1a59df6b62f
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r1/run.json
    sha256: ec0ccc59ba34b6f4cc09fc0c0588b6ece8b07d318691f100e1f9bb5a5c72431b
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r2/BRIEF.md
    sha256: e0e668254f9a75f09a96085e061f2cf02d5c47b385ad904f0afdca99be1230c0
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r2/FINDINGS.md
    sha256: d8f47a2779330d4ec873aa8f3ca2a7ce5a5a9a319888ba668d8ba20b68cfbf74
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r2/brief.json
    sha256: 27ab012c7955cf7ec76ce3f20a151c500fcf827e404646f685399502fb3b541d
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r2/diff.patch
    sha256: 1de3f0361a0f57d3502bfbf884a702ed3d4699a5b9a0f1d0cbd05b66c28a5476
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r2/review.md
    sha256: aad2cb00dcd554e95aad07aa317f8038ff910ef1db8e2dce538540e7550ef626
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-5-r2/run.json
    sha256: a3bb9c6d4330afb71ad52daf469c2731195f072a7d59667c7c97431d1a8fc1da
  - path: .planning/milestones/prove-experiments/evidence/phase-5/reach.json
    sha256: 854b7106c633c3d3f9fec33c7dba284da8f178d288ab7462b3b1b0957669e499
  - path: .planning/milestones/prove-experiments/evidence/phase-5/replay.json
    sha256: bd6ccbd3a0615c5444d5372a4eb458f3adfc0eaae374a6dfeff4662e26ff22f7
  - path: .planning/milestones/prove-experiments/evidence/phase-5/verification.json
    sha256: c027b95f5986d4b1333f4b8f85d9969e0788892798f417cb0e43a359a01f017a
---

# Claim

Phase 5 meets C5 on the two approved lending trials. An explicitly requested proposal preserves the original discrepancy and its provenance. The same reviewed regression reproduced the error and succeeded on the reference with unchanged test, helper and fixture bytes.

## Gate output (verbatim)

    AssertionError: expected deny, observed allow
    271 passed in 124.51s (0:02:04)
    21 passed, 604 deselected in 250.91s (0:04:10)
    22 passed, 145 deselected in 110.22s (0:01:50)
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 1 obligations, 0 missing
    VERDICT: CHANGES_REQUESTED

## Decision and evidence

Record 005 at f263dcee, the split corpus and delegated D1–D4 ruling at 569d9427 establish the sequence. All 13 bound input hashes verified. The tests at f93b097d exposed missing proposals and probes. The legacy compatibility control retained exit 0. The implementation at 0b844bd7 used the existing Specify and lock procedures. Initial test development corrected two assumptions. An open advisory trial without GND withholds proposals while preserving exit 0. A missing DEC on relock returns NEEDS_DEC and exit 2. Six mutations exposed premature promotion diagnostics. The installed probe now checks execution first.

On beast-3, seeds 17 and 29 each produced two distinct proposal identities for the same reduced facts. The demonstration selected the eligible case transformed to the other desk. Removing a note and an unrelated event preserved the denial. Each original trial remained unchanged. Under the disposable initial Specify ruling the exact fixture inventory and acceptance lock protected checkout.json, p04_helpers.py and test_checkout.py. On both seeds the selected faulty subject exited 1 and the reference exited 0. The contrast rejected constant denial. The retained replay inventory includes each proposal, all three protected hashes and both results. Tests independently changed decisions, input, manifest and dependency links, helper and test, removed and added fixtures and attempted unauthorized rewrites. T1–T7 and applicable gates ran at the approved focused cadence.

One reviewer is one reviewer. Gemini 4 Neon High identified the setting matcher and the missing Specify reference at 0b844bd7. Six regressions including a related legacy setting case reproduced before 8491136b. Round two through bb72e4d0 confirmed the template repair and found a colon inside a quoted key still caused a false selection. Six cases reproduced. The final change at 87cc55e6 recognizes whole quoted keys. The reviewer count fell from two to one. One of one second-round findings concerned the prior repair. The convergence rule and two-round budget ended review. The final repair received all selected gates and no independent approval. Both opinions were by inspection with limited packet coverage. The retained packets preserve original whitespace. Evidence through 4bc6f4e0 includes the final results.

The reader gained 50 lines and removed six. The parity runner gained 36 and removed four. The example gained 92 and tests gained 286, excluding regeneration. Reach covered the legacy check_prove branch. The strict index and staged checks exited 0 after updating the six affected entries and reach evidence. Pending coder check exited 0.

Private entry and completion exited 0 with 102 observations, 79477 fresh input tokens, 12744863 cache reads, zero cache writes, 26524 output tokens and 1936 reasoning output tokens. No unknown rows or trace issues. Identifiers and raw observations remain private.

## Boundary

The owner override in 002 governs sequencing. Native status exited 1 for missing approval JSON. No substitute receipt. Release status exited 1 for unpublished 0.2.27. There is no pull request. Full CI remains at close. A proposal neither grants approval nor changes an existing lock. Trust in the original trial and independent review of the expected decision remain necessary. The C2 gaps still prevent full support. Inheritance belongs to C6.

## Open questions

How will a later phase reuse verified obligations without extending them to a new branch policy? Carry the missing native replay question in 002 to close.

## Refuted premises

Distinct sources can reduce to identical facts. A self-consistent digest cannot prove an edited label agrees with a trusted original. A word boundary cannot identify an exact flat setting. Even a colon can be part of a quoted key.

## Refactoring review

Executed. Project validated rows into proposals separately from verdict calculation. Share setting recognition across legacy and registered methods. Reuse the existing lock, without a second approval mechanism. The component search matches for milestone_tests.check_reports and handoff.ignored_inventory address different schemas and cannot verify these records or the release inventory.
---
milestone: prove-experiments
station: phase-6
skill: process-milestone-phase
scope: phase-6
date: 2026-12-14
gates:
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-6 --harness codex --session <private>"
    exit: 0
    output: |
      Private run ID withheld.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_plugins.py tests/test_plugin_parity.py -k 'inheritance or prove_lending' -q"
    exit: 1
    output: |
      70 failed, 3 passed, 657 deselected in 25.80s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k inheritance_priority -q"
    exit: 1
    output: |
      4 failed, 328 deselected in 2.58s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k 'inheritance_dimensions or inheritance_absent' -q"
    exit: 1
    output: |
      2 failed, 8 passed, 332 deselected in 3.36s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k 'inheritance_dimensions or inheritance_absent' -q"
    exit: 0
    output: |
      10 passed, 332 deselected in 3.02s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py -k 'test_paired_catalog or test_paired_invocation' -q"
    exit: 1
    output: |
      4 failed, 3 passed, 218 deselected in 1.35s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge or inheritance' -q"
    exit: 1
    output: |
      2 failed, 24 passed, 145 deselected in 147.78s (0:02:27)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      ........................................................................ [ 20%]
      ........................................................................ [ 41%]
      ........................................................................ [ 62%]
      ........................................................................ [ 82%]
      ............................................................             [100%]
      348 passed in 166.65s (0:02:46)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=905aa730fd0fb955b17c100c71b1fdf48eac3e6a83e8e0d0e006add522c41bf7
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py -k 'paired or prove_lending' -q"
    exit: 0
    output: |
      ........................................................................ [ 81%]
      ................                                                         [100%]
      88 passed, 139 deselected in 18.90s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_release_plugins.py tests/test_ci_local.py -k parity -q"
    exit: 0
    output: |
      ............................................................             [100%]
      60 passed, 11 deselected in 304.39s (0:05:04)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge or inheritance' -q"
    exit: 0
    output: |
      ..........................                                               [100%]
      26 passed, 145 deselected in 142.89s (0:02:22)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 378d6ef2"
    exit: 0
    output: |
      No output.
  - command: "python ../reach_gate.py phase --target codex/prove-base-378d6ef2 --state .planning/milestones/prove-experiments/notes/phase-6-REACH-START.json --output ../p6reach.json --summary"
    exit: 0
    output: |
      enforced cumulative: 0 obligations, 0 missing
      enforced local: 6 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      version in the tree: 0.2.28
      released: none yet
      a release is due: run `release_plugins.py tag` on main
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 522f4c4d --strict"
    exit: 0
    output: |
      changed against 522f4c4d (522f4c4): 48 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range 72297ddc..HEAD"
    exit: 0
    output: |
      component search exited 0
  - command: "python ../released214/coders/scripts/coders_tool.py check --base 522f4c4d"
    exit: 0
    output: |
      check: 2 commit(s) checked after 522f4c4d, 0 refused
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-6 --harness codex --session <private> --completed <private>"
    exit: 0
    output: |
      82 observations, 0 unknown rows, 0 trace issues. Private identifiers withheld.
  - command: "phase_tool.py milestone status --name prove-experiments --phase phase-6 --harness codex --format json"
    exit: 1
    output: |
      "code": "MISSING_APPROVAL",
      "message": "missing committed .planning/milestones/prove-experiments/notes/phase-6-approval.json",
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close
  reason: full platform matrix once at close
evidence:
  - path: .planning/milestones/prove-experiments/001-plan.md
    sha256: 480f08f90cac9868831968cf5d870eb3e2b740d2c709b12237d08caa113fdc97
  - path: .planning/milestones/prove-experiments/002-phase-1-override.md
    sha256: f0412a77a11d237563a19c13f0d0e5ae224dee0ffe7b264d65706f6c617f5c7e
  - path: .planning/milestones/prove-experiments/003-phase-2.md
    sha256: 08599a616e1ad4702dfa3022212b070386b0b0e61bfc3a528dede9b261821ead
  - path: .planning/milestones/prove-experiments/004-phase-3.md
    sha256: dd4327fe6a3dae26d977c7cd32ef7f70b7b72d18f22070f221d201e8931fff0c
  - path: .planning/milestones/prove-experiments/005-phase-4.md
    sha256: 4675b4e887000890e6dd7562b73749799b306bb3b722058bdf1e052e855b7070
  - path: .planning/milestones/prove-experiments/006-phase-5.md
    sha256: 7cd5499c9c3f2fedb1d7b76895a08187022ff875166383f3737e7c015a00eac5
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/phase-6-REACH-START.json
    sha256: 98a0bf8b63dee6b7f8ff232c22ad7d14f6767c45ecde39bf0df6d9e9ef02a543
  - path: .planning/milestones/prove-experiments/notes/phase-6-readiness.json
    sha256: ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c
  - path: .planning/milestones/prove-experiments/notes/phase-6-ruling.md
    sha256: b61f8bc9dabc51fab0af41341a755cfa5f4bebf5b82801b29d896a785dd83830
  - path: .planning/milestones/prove-experiments/notes/phase-6-spec.md
    sha256: 9bcd6f74b0e4a22b36178c1082014e03e96df9f5f9de7264b8939171e0d91a21
  - path: .planning/milestones/prove-experiments/notes/phase-6-corpus/README.md
    sha256: ec2bb4ae1b9b99ef6d07d3aed38e08e97922a96cfa0c53f12b14bc5786c67782
  - path: .planning/milestones/prove-experiments/notes/phase-6-corpus/answers.json
    sha256: d00548c8f6ff4b5690e1ee8a71133b9969d6d7f15133d7b2771829a6222fc233
  - path: .planning/milestones/prove-experiments/notes/phase-6-corpus/controls.json
    sha256: 571487e53de5525fc3707a11df4b588820afa5d4b448e28eb26f39f0bdb52d20
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-r1/BRIEF.md
    sha256: be0d9c86ecef9d4eeeb49c6f56862cd4ec83cc49192ac5cc542d0fbd2719ab2f
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-r1/FINDINGS.md
    sha256: 521dc2410f2ccf0d959f09c5fc2e6796311757da7108900b585c6be3564e11ea
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-r1/brief.json
    sha256: 93df2565f85fc189117162ec2726fe39caab41084e6296f857317ef37624b8a7
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-r1/diff.patch
    sha256: 2421e6c58c318c393dca0b8e0f4bd44373d0eebc65c3dc3a0de43f720bd71d81
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-r1/review.md
    sha256: 819a79d71f6fcfab74eececc66c4c964a94faa80249e9249ed53f1a787e244b1
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-r1/run.json
    sha256: af40859f6d56e66d4a423c29b52af57ba83c53423f6c438ec17f323aebd17003
  - path: .planning/milestones/prove-experiments/evidence/phase-6/reach.json
    sha256: 2bb2047c41fd79707386fcd296ae34282ea4ae6be6df6c19623d7386e73b694b
  - path: .planning/milestones/prove-experiments/evidence/phase-6/replay.json
    sha256: 16093c358d0b333b5dc6c32be72754f3d9134348b76406a401075dadf807a1c8
  - path: .planning/milestones/prove-experiments/evidence/phase-6/verification.json
    sha256: 93bc1a74517e557bc6e4b5b2ecc1dfdb3e77b7f727482e636bccabf3b7f0f669
---

# Claim

Phase 6 meets C6. The checker revalidates pinned prior evidence, compares each requested obligation and lists what remains. A changed policy requires focused measurement. Replaying the bounded example preserves its coverage gaps.

## Gate output (verbatim)

    348 passed in 166.65s (0:02:46)
    88 passed, 139 deselected in 18.90s
    26 passed, 145 deselected in 142.89s (0:02:22)
    60 passed, 11 deselected in 304.39s (0:05:04)
    enforced local: 6 obligations, 0 missing
    VERDICT: APPROVE

## Decision and evidence

Record 006 at 522f4c4d precedes the delegated spec at 72297ddc. All 14 bound hashes verified. The tests at 00d4ffcf exposed all twelve corpus controls. Stronger priority assertions checked the reused and remaining IDs. Two unrelated keys exposed overbroad selection. The reader now reserves inheritance_EXP-. Four plugin failures reproduced at the clean phase base. Correct the shared inventory count to 180 and verify current protocol bodies against 378d6ef2 while preserving the original migration test. Two mutations triggered earlier inheritance diagnostics. Check that refusal explicitly. Implementation d05e2731 and evidence 7548b005 cover T1–T7 on beast-3.

Both offline installations ran seeds 17 and 29 without truncation. Each achieved 7/7 designated detections and 6/7 after withholding branch controls. Each locked replay check exited 0. Required inherited checkout exited 1 with reused=0/1 because empty and unsupported variants remained uncovered. The independent corpus includes exact reuse, expanded scope and local completion.

Gemini 4 Neon High approved the shared changes with no findings. The packet was partially truncated. The reviewer did not execute gates. The ledger records a separate four-case probe for local replay proposals. Retain original packet whitespace.

Private Codex entry and completion exited 0 with 82 observations, 113248 fresh input tokens, 11073791 cache reads, zero cache writes, 30521 output tokens and 1386 reasoning output tokens. No unknown rows or trace issues.

## Boundary

Record 002 governs the evidence lane. Native status exited 1 for missing approval JSON. No substitute receipt. Release status exited 1 for unpublished 0.2.28. Full CI belongs to close. The reader cannot authenticate an asserted source revision or the original review.

## Open questions

How will close distinguish demonstrated coverage from the two lending gaps and the native replay limitation in 002?

## Refuted premises

Historical migration bytes had diverged from the later approved protocol. A shared validation mutation can first be detected by the inheritance probe. Neither requires a plan change.

## Refactoring review

Executed. Share obligation parsing and measurement priority. Separate scope comparison from source validation. Reuse one walkthrough for both installations. The component suggestions for milestone_tests.check_reports and handoff.ignored_inventory serve different data and checks.
{
  "head": "0c55a01fbcbbe55ad677b184731cdcadc4aae01b",
  "approval_sha256": "3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7",
  "gates": [
    {
      "command": "bash devtools/ci_local.sh parity",
      "exit": 0,
      "output": "plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=905aa730fd0fb955b17c100c71b1fdf48eac3e6a83e8e0d0e006add522c41bf7"
    },
    {
      "command": "uv run --no-project --python 3.11 python devtools/build_plugins.py --check",
      "exit": 0,
      "output": "No output."
    }
  ],
  "slow": {
    "command": "devtools/ci_local.sh",
    "trigger": "milestone close",
    "reason": "full platform matrix once at close"
  },
  "round": 2,
  "refactoring": {
    "decision": "none needed",
    "reason": "Records 002–007 retain phase decisions. Close adds no product behavior."
  },
  "sweep": {
    "Which claims require enforcement?": {
      "answer": "Advisory by default. Record 001 approves explicit enforcement. Records 002 and 005 exercise required refusals for missing controls and inadequate measurements. A real baseline is still required."
    },
    "What evidence can a later phase reuse?": {
      "answer": "Record 007 and phase-6-corpus/answers.json show exact reuse only with revalidated source links, matching rule, required variants, typed scope and all dependencies. Explicitly measure uncovered assumptions. Preserve defects and gaps. Verify original revision and trust separately."
    },
    "None outstanding at plan level. Verify enforcement and reuse in the close sweep.": {
      "answer": "Records 002 and 007 demonstrate the two decisions at the plan gate. The offline example remains inadequate on both seeds. No plan amendment is needed."
    },
    "At close, how will the milestone report the absence of native replay for phase 1 and its dependent phases?": {
      "owner": "dev-tools owner",
      "residual": "Record 002 authorizes manual evidence sequencing only. Phase 1 attestation failed BAD_REVIEW. Its verification JSON covers 0a316d6c only. The phase-1-r2 ledger and 002 document the checks after f649e09f. All five status checks in 003–007 exited 1 with MISSING_APPROVAL. No native completion, attestation or replay for this milestone. The original plan received changes requested. The amended plan received delegated approval at 001 without a second plan opinion. The five-column plan ledger has six manual dispositions that the released status reader cannot count. Record 001 binds the intake prefix at 1a3b3238 (SHA256 74d90aab7354f987db8c25ef561a61272c52344a85fc9dcb97762cb0c342d1de). Two phase decisions were appended, resulting in SHA256 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a. Verify immutable records against their introduction commits. All 161 cited digests matched there. Phase 1 and 5 second reviews requested changes. Phase 3 second review had no findings. The two-round budgets left f649e09f, e6328345 and 87cc55e6 without subsequent phase review. Retain that limitation. Phase 3 and 5 verification files bind their final repairs. Close review round 2 separately examines all three diffs. No retrospective phase approval is inferred."
    },
    "How should phase 3 preserve a branch-specific discrepancy while shrinking the input? Carry the missing native replay question from record 002 to close.": {
      "answer": "Record 004 retains the original case, transformations and reduced input. Removing an annotation and unrelated grant preserves the branch mismatch on both seeds. The native limitation applies throughout as in 002."
    },
    "How will phase 4 demonstrate that an unrelated discrepancy earns no credit when all branch controls are withheld? Carry the missing native replay question from record 002 to close.": {
      "answer": "Record 005 binds detection to designated pairs. Withholding branch controls leaves ignore-branch alive at 6/7 and yields inadequate_measurement on both seeds. Native limitation per 002."
    },
    "Which exact bytes must the approved lock protect so a later replay cannot silently change its expectation or helper? Carry the missing native replay question to close.": {
      "answer": "Record 006 binds checkout.json, p04_helpers.py and test_checkout.py under the ordinary approved lock. The changed fixture is refused. Native limitation per 002. Phase 5 used a fresh project per seed. Both first registrations are EXP-001-trial. Close rechecked both original inventories and two-trial layouts on both installations. Seed 29 becomes EXP-002-trial with only the trial field changed. Both subjects and tamper refusals reproduce. See close-r1/FINDINGS.md F2."
    },
    "How will a later phase reuse verified obligations without extending them to a new branch policy? Carry the missing native replay question in 002 to close.": {
      "answer": "Record 007 and the 12 frozen cases retain demo credit while reciprocal is untested. A separate local measurement can complete it. Native limitation per 002."
    },
    "How will close distinguish demonstrated coverage from the two lending gaps and the native replay limitation in 002?": {
      "answer": "Record 007 and evidence/phase-6/replay.json show 13/15 variants, empty and unsupported uncovered, reused=0/1 and required exit 1 in both installations. Accept the bounded demonstration only. Record 002 governs all six phases and excludes native replay."
    }
  }
}
- C3. Observed independent replay summaries and expected inheritance cases follow.
[
  {
    "proposal": {
      "adapter_sha256": "074e9e65a04d8a2c80fd5eee0c2999c1a264b57c107ff02e2b284b5543db205a",
      "dependencies": {
        "adapter": "aab824c126d9dfeb3b12b2e9d2c07a5fe7b714391b85564f38b328e9d125ac34",
        "decisions": "33d9acd3a56fa78096feb1df2e249bc3951d7986d3c5839ca919ba90a76fff15",
        "generator": "aab824c126d9dfeb3b12b2e9d2c07a5fe7b714391b85564f38b328e9d125ac34",
        "gnd": "4444246c3b010613c05fd534e714fadabc3072e29886aac93f3ad34c81d60b26",
        "model": "be8a2323198e3d28a2fa570101666ec3324fac9bbc15274cc6b3d9825f583b54"
      },
      "expectations_sha256": "9cbdac1b7299ac60dd689a3088287661e8b6d8130c6e799ee6609d78aa3471f4",
      "expected_sha256": "d2a00b488ac374247aa72cf83ed3a7637985deb3f6f282a4c420af0cc45c5277",
      "manifest_sha256": "d941d4cd13caa4bc2a175ad5070c9ca718822c8d5ebb6eba976969f7f9edd611",
      "obligation": "checkout",
      "reductions_sha256": "6a318a9a5708aa7d59862c2ba6379523200379aaf1497599f4a578608b2b37fc",
      "replay": {
        "expected": "deny",
        "id": "e2069d6cf1af1e3ff56a632d4e69c1922ec17a5821ffec1c035f7357fa783961",
        "observed": "allow",
        "original_input_sha256": "518eea334244e4bc6b91245a6276e5e8683f3659e97bfb909b564e04675483bd",
        "reduced": {
          "checkout": 10,
          "desk": 1,
          "events": [
            [
              "grant",
              2,
              7,
              9
            ]
          ],
          "local": 7
        },
        "source": "ff2ed2d54c28199ef1545be1fb2254095c1065d5d1feadc96a3ff71067a44aba",
        "subject": "ignore-branch",
        "transformations": [
          "remove-note",
          "remove-event-0"
        ]
      },
      "replay_sha256": "9eb256ea7fd727c277a0b7c34f3aec67931a0a69283dce5694070ab65d3ad392",
      "rule_sha256": "a2c0eb9503ef8b7d76cca3be7cedf13f9d9b044d3a18f84df11a1df6dcf87669",
      "seed": 17,
      "subjects_sha256": "09bb98bf896b3e8391b889f9bf106bdce5423f6a62be3d9d17c2f1687adae2a2",
      "trial": "EXP-001-trial",
      "variations_sha256": "71c53d9a7b4cf443707d1c534574d560153b103397a0bcd53f5c139869a11e40",
      "version": 1
    },
    "inventory": {
      "tests/acceptance/p04_replay/p04_helpers.py": "972976fb073c6ca6c790aa7906af73516df7a654ff14ccd2f37235dbd8b8799d",
      "tests/acceptance/p04_replay/test_checkout.py": "05517f1fb90ffdbc5ecb355399557dcb293e08b41f304e498fc6d82acc814e8d",
      "tests/fixtures/p04_replay/checkout.json": "b17f24cf8921d44414aba6835f3abf6db32a2d02beff2b6b8b77925aaa21ae7a"
    },
    "runs": [
      {
        "subject": "ignore-branch",
        "exit": 1,
        "output": "AssertionError: expected deny, observed allow"
      },
      {
        "subject": "reference",
        "exit": 0,
        "output": "No output."
      }
    ],
    "seconds": 0.4880406251177192,
    "truncated": false
  },
  {
    "proposal": {
      "adapter_sha256": "074e9e65a04d8a2c80fd5eee0c2999c1a264b57c107ff02e2b284b5543db205a",
      "dependencies": {
        "adapter": "aab824c126d9dfeb3b12b2e9d2c07a5fe7b714391b85564f38b328e9d125ac34",
        "decisions": "33d9acd3a56fa78096feb1df2e249bc3951d7986d3c5839ca919ba90a76fff15",
        "generator": "aab824c126d9dfeb3b12b2e9d2c07a5fe7b714391b85564f38b328e9d125ac34",
        "gnd": "4444246c3b010613c05fd534e714fadabc3072e29886aac93f3ad34c81d60b26",
        "model": "be8a2323198e3d28a2fa570101666ec3324fac9bbc15274cc6b3d9825f583b54"
      },
      "expectations_sha256": "2889b9c2c87c3d6228c8d7e9fc6f55fe6a0e46887aea7857ee4ee21624528179",
      "expected_sha256": "d2a00b488ac374247aa72cf83ed3a7637985deb3f6f282a4c420af0cc45c5277",
      "manifest_sha256": "bf43b6df0271fb1062fd6ba7af19ce1a18aea10d8a65a4ee354715c7e2b30c30",
      "obligation": "checkout",
      "reductions_sha256": "c2eba01ca056a10dc62dbb15769eca7a8dcd1790d00a561bdc5826e2578e51eb",
      "replay": {
        "expected": "deny",
        "id": "a1c0d2095c96fb726af745eb6039cfd192365a15737fb83fecbd5952e2599063",
        "observed": "allow",
        "original_input_sha256": "518eea334244e4bc6b91245a6276e5e8683f3659e97bfb909b564e04675483bd",
        "reduced": {
          "checkout": 10,
          "desk": 1,
          "events": [
            [
              "grant",
              2,
              7,
              9
            ]
          ],
          "local": 7
        },
        "source": "51fa06022b4fa57fd0d40799f02ccfdc188d54924e8728af679de95f725eb5ad",
        "subject": "ignore-branch",
        "transformations": [
          "remove-note",
          "remove-event-0"
        ]
      },
      "replay_sha256": "4ec489345912fad128ca8cd45c96760a0dfb0e9f4e736a986267de1733fe6d4e",
      "rule_sha256": "a2c0eb9503ef8b7d76cca3be7cedf13f9d9b044d3a18f84df11a1df6dcf87669",
      "seed": 29,
      "subjects_sha256": "09bb98bf896b3e8391b889f9bf106bdce5423f6a62be3d9d17c2f1687adae2a2",
      "trial": "EXP-001-trial",
      "variations_sha256": "e249e6b77ac84d5c8c101548dcad847422b53f2e431604c536c7bd82a4337c70",
      "version": 1
    },
    "inventory": {
      "tests/acceptance/p04_replay/p04_helpers.py": "972976fb073c6ca6c790aa7906af73516df7a654ff14ccd2f37235dbd8b8799d",
      "tests/acceptance/p04_replay/test_checkout.py": "05517f1fb90ffdbc5ecb355399557dcb293e08b41f304e498fc6d82acc814e8d",
      "tests/fixtures/p04_replay/checkout.json": "6e91b3a5cee6a090683383c30258ebab9a0adf936ce093500de827b47539f138"
    },
    "runs": [
      {
        "subject": "ignore-branch",
        "exit": 1,
        "output": "AssertionError: expected deny, observed allow"
      },
      {
        "subject": "reference",
        "exit": 0,
        "output": "No output."
      }
    ],
    "seconds": 0.4826127076521516,
    "truncated": false
  }
]
[
  {
    "provider": "dvtm",
    "trial": "EXP-001-trial",
    "source": {
      "challenge_sha256": "00bf615acd02da8853b75dc9d2d2c7d2ccc28245b30d08de5d2f45502612ba55",
      "phase": "04",
      "plan_sha256": "f9772f196ab7d01b4d3f202b9360fdb6b308578fda5379066af03a775068427b",
      "revision": "0da9aee5965ed69c9d0ab094e90a54554b2f746f",
      "trial": "EXP-001-trial",
      "validation_sha256": "d36c346fa4f119f9bfae82e6737aee13d42b94289e8c2e23d01d91b21c896a56"
    },
    "seed": 17,
    "seconds": 0.5655590845271945,
    "truncated": false,
    "inheritance_sha256": "9d0ceb75dbb1b629099c3635c5772f54ab78e148e7d44b0a38339c6755cf10b8",
    "check_prove_exit": 1,
    "check_testlock_exit": 0,
    "verdict": "challenge EXP-001-trial inadequate_measurement, source 04/EXP-001-trial revision 0da9aee5965ed69c9d0ab094e90a54554b2f746f inadequate_measurement (13 cases, 2 generated, 13/15 variants, 38/38 executed, 2 mismatches, 2 reductions, checkout/base 13/13, checkout/rename 1/1, checkout/decimal 1/1, checkout/at-checkout 1/1, checkout/late 1/1, checkout/permuted 1/1, checkout/other-desk 1/1, 7/7 detected, always-allow detected, always-deny detected, ignore-branch detected, read-future detected, ignore-availability detected, literal-patron detected, unknown-as-deny detected, 0 reference mismatches, 0 candidate mismatches, 0 missing results, withheld 6/7 inadequate_measurement, always-allow detected, always-deny detected, ignore-branch survived, read-future detected, ignore-availability detected, literal-patron detected, unknown-as-deny detected, checkout/empty 0/15 zero subjects, checkout/unsupported 0/15 no generator coverage), checkout=untested, reused=0/1, remaining=checkout"
  },
  {
    "provider": "dvtm",
    "trial": "EXP-002-trial",
    "source": {
      "challenge_sha256": "bede0513e026f62993fcbbe08f6f5e0f0b17032a4984e96b832f2b7356245f36",
      "phase": "04",
      "plan_sha256": "9dc2c9ccfa4b99b90fbe52834e21eb5d0462f7a16c45698abef5df6b314f6877",
      "revision": "0da9aee5965ed69c9d0ab094e90a54554b2f746f",
      "trial": "EXP-002-trial",
      "validation_sha256": "8f4e24fd7ffd4c70f56ddb2316f4b3d750db0897dc9a6c95c8892708ae83c9f6"
    },
    "seed": 29,
    "seconds": 0.5920638330280781,
    "truncated": false,
    "inheritance_sha256": "34881c8bad442156a55dbf39acd14b379a0bc37cbb0c1a2278a1585e94acc72a",
    "check_prove_exit": 1,
    "check_testlock_exit": 0,
    "verdict": "challenge EXP-002-trial inadequate_measurement, source 04/EXP-002-trial revision 0da9aee5965ed69c9d0ab094e90a54554b2f746f inadequate_measurement (13 cases, 2 generated, 13/15 variants, 38/38 executed, 2 mismatches, 2 reductions, checkout/base 13/13, checkout/rename 1/1, checkout/decimal 1/1, checkout/at-checkout 1/1, checkout/late 1/1, checkout/permuted 1/1, checkout/other-desk 1/1, 7/7 detected, always-allow detected, always-deny detected, ignore-branch detected, read-future detected, ignore-availability detected, literal-patron detected, unknown-as-deny detected, 0 reference mismatches, 0 candidate mismatches, 0 missing results, withheld 6/7 inadequate_measurement, always-allow detected, always-deny detected, ignore-branch survived, read-future detected, ignore-availability detected, literal-patron detected, unknown-as-deny detected, checkout/empty 0/15 zero subjects, checkout/unsupported 0/15 no generator coverage), checkout=untested, reused=0/1, remaining=checkout"
  },
  {
    "provider": "dvtp",
    "trial": "EXP-001-trial",
    "source": {
      "challenge_sha256": "00bf615acd02da8853b75dc9d2d2c7d2ccc28245b30d08de5d2f45502612ba55",
      "phase": "04",
      "plan_sha256": "f9772f196ab7d01b4d3f202b9360fdb6b308578fda5379066af03a775068427b",
      "revision": "65c4bdd274033f57ac987d9975ba5e9ea82fa421",
      "trial": "EXP-001-trial",
      "validation_sha256": "5ae9cf0c63cbd3cf4a71e29d4d7b15d97af917c4d71301a8d770e68cfda6dca0"
    },
    "seed": 17,
    "seconds": 0.6170290410518646,
    "truncated": false,
    "inheritance_sha256": "7a5dbd64aa61ccd1e1bef97769635ec023cbdbc2097ca9d31c8fa5edf15e98a4",
    "check_prove_exit": 1,
    "check_testlock_exit": 0,
    "verdict": "challenge EXP-001-trial inadequate_measurement, source 04/EXP-001-trial revision 65c4bdd274033f57ac987d9975ba5e9ea82fa421 inadequate_measurement (13 cases, 2 generated, 13/15 variants, 38/38 executed, 2 mismatches, 2 reductions, checkout/base 13/13, checkout/rename 1/1, checkout/decimal 1/1, checkout/at-checkout 1/1, checkout/late 1/1, checkout/permuted 1/1, checkout/other-desk 1/1, 7/7 detected, always-allow detected, always-deny detected, ignore-branch detected, read-future detected, ignore-availability detected, literal-patron detected, unknown-as-deny detected, 0 reference mismatches, 0 candidate mismatches, 0 missing results, withheld 6/7 inadequate_measurement, always-allow detected, always-deny detected, ignore-branch survived, read-future detected, ignore-availability detected, literal-patron detected, unknown-as-deny detected, checkout/empty 0/15 zero subjects, checkout/unsupported 0/15 no generator coverage), checkout=untested, reused=0/1, remaining=checkout"
  },
  {
    "provider": "dvtp",
    "trial": "EXP-002-trial",
    "source": {
      "challenge_sha256": "bede0513e026f62993fcbbe08f6f5e0f0b17032a4984e96b832f2b7356245f36",
      "phase": "04",
      "plan_sha256": "9dc2c9ccfa4b99b90fbe52834e21eb5d0462f7a16c45698abef5df6b314f6877",
      "revision": "65c4bdd274033f57ac987d9975ba5e9ea82fa421",
      "trial": "EXP-002-trial",
      "validation_sha256": "b5f9ce95cc385e2cef014425d792da7107c1839b946be653a2c5624c54aa4b8e"
    },
    "seed": 29,
    "seconds": 0.6097579579800367,
    "truncated": false,
    "inheritance_sha256": "6e8d124d69394257abce8d4bb93fb063f6ba9571ce4d537dfe3b67b2ef1819c9",
    "check_prove_exit": 1,
    "check_testlock_exit": 0,
    "verdict": "challenge EXP-002-trial inadequate_measurement, source 04/EXP-002-trial revision 65c4bdd274033f57ac987d9975ba5e9ea82fa421 inadequate_measurement (13 cases, 2 generated, 13/15 variants, 38/38 executed, 2 mismatches, 2 reductions, checkout/base 13/13, checkout/rename 1/1, checkout/decimal 1/1, checkout/at-checkout 1/1, checkout/late 1/1, checkout/permuted 1/1, checkout/other-desk 1/1, 7/7 detected, always-allow detected, always-deny detected, ignore-branch detected, read-future detected, ignore-availability detected, literal-patron detected, unknown-as-deny detected, 0 reference mismatches, 0 candidate mismatches, 0 missing results, withheld 6/7 inadequate_measurement, always-allow detected, always-deny detected, ignore-branch survived, read-future detected, ignore-availability detected, literal-patron detected, unknown-as-deny detected, checkout/empty 0/15 zero subjects, checkout/unsupported 0/15 no generator coverage), checkout=untested, reused=0/1, remaining=checkout"
  }
]
{
  "exact":{"prior":{"demo":"covered"},"remaining":[],"exit":0},
  "desk":{"prior":{"demo":"changed"},"remaining":["demo"],"exit":1},
  "typed":{"prior":{"demo":"changed"},"remaining":["demo"],"exit":1},
  "extra":{"prior":{"demo":"changed"},"remaining":["demo"],"exit":1},
  "unknown":{"prior":{"demo":"unknown"},"remaining":["demo"],"exit":1},
  "rule":{"prior":{"demo":"changed"},"remaining":["demo"],"exit":1},
  "generator":{"prior":{"demo":"changed"},"remaining":["demo"],"exit":1},
  "adapter":{"prior":{"demo":"changed"},"remaining":["demo"],"exit":1},
  "decisions":{"prior":{"demo":"changed"},"remaining":["demo"],"exit":1},
  "variants":{"prior":{"demo":"changed"},"remaining":["demo"],"exit":1},
  "new-policy":{"prior":{"demo":"covered","reciprocal":"untested"},"remaining":["reciprocal"],"exit":1},
  "follow-up":{"prior":{"demo":"covered","reciprocal":"untested"},"remaining":[],"exit":0}
}

## The change under review

The files below, as they stand at `1d5c26437c73`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prove-experiments/notes/prove-experiments-plan.md` | `3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7` |
| `.planning/milestones/prove-experiments/001-plan.md` | `480f08f90cac9868831968cf5d870eb3e2b740d2c709b12237d08caa113fdc97` |
| `.planning/milestones/prove-experiments/002-phase-1-override.md` | `f0412a77a11d237563a19c13f0d0e5ae224dee0ffe7b264d65706f6c617f5c7e` |
| `.planning/milestones/prove-experiments/003-phase-2.md` | `08599a616e1ad4702dfa3022212b070386b0b0e61bfc3a528dede9b261821ead` |
| `.planning/milestones/prove-experiments/004-phase-3.md` | `dd4327fe6a3dae26d977c7cd32ef7f70b7b72d18f22070f221d201e8931fff0c` |
| `.planning/milestones/prove-experiments/005-phase-4.md` | `4675b4e887000890e6dd7562b73749799b306bb3b722058bdf1e052e855b7070` |
| `.planning/milestones/prove-experiments/006-phase-5.md` | `7cd5499c9c3f2fedb1d7b76895a08187022ff875166383f3737e7c015a00eac5` |
| `.planning/milestones/prove-experiments/007-phase-6.md` | `88a7772bc5635a718413912aa3c9e42345203fa8fae612a9f6f5fa0481979f71` |
| `.planning/milestones/prove-experiments/evidence/close/verification.json` | `39f2729b186cd412144f647ea77a7c45906a9fed3822feb9c5d443575bf9209d` |

You may read anything else in the repository that helps you answer.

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
