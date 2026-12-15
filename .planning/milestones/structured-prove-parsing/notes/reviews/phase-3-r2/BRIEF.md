# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review this dev-tools phase-3 candidate for correctness, requirements and refactoring. Try to refute concrete behavior with minimal reproducible cases. Use only the included material. Report distinct findings with IDs, paths, exact evidence and impact or explicitly no findings. Generated copies are omitted from the focused material. Verify repaired cases. Focus on concrete mistakes in production or tests, especially active grammar and visible evidence. The general CLI preserves decimal compatibility outside Prove. The AST check is a regression test for project code and explicitly excludes general planning commands. Verify end marker.
# Phase 3 — Prove validators and distribution

## 1. Status

Proposed under delegated approval after C2. The owner waived phase-specific usage gates. Use Gemini evidence under ruling 002.

## 2. Provenance

[Plan](structured-prove-parsing-plan.md) §§1–9, the two preceding phase records, the earlier prove-experiments close, PR 163 installation findings and the project rules. Use the integrated main revision and recheck drift before close.

## 3. Obligations

Cover trial registration and close, branch names, decision facts, digest and revision readers, inherited phase order, reduced event replay, fixture promotion and the fictional lending oracle. Compare exact detected scores as well as the verdict and exercise inheritance with both enforcement modes. Preserve invalid JSON rejection, frozen evidence, GND interfaces and existing public envelopes.

## 4. Standing rules

- **One interpretation.** Reuse the pin reader for SHA-256 and the phase normalizer for ordering. Leave general planning and premise parsing outside the Prove grammar.
- **No regular expressions.** Use exact ASCII productions in Prove. Inspect the source inventory and local callees with AST and exercise the live command paths with a runtime guard. Check compiled objects, aliases and forbidden fallbacks. A dynamic or external dispatch needs a recorded boundary.
- **Visible failures.** Exercise malformed and missing values. Preserve refusal signals and advisory notes. Do not silently coerce malformed values.
- **Compatibility.** Keep the public API, generated layouts, both synced clients, locked fixture format, measurement priority, coverage gaps and lending domain.
- **A script change comes with a test.** Run the negative controls on the prior revision first.
- **The plugins are rebuilt, and released under a new version.** Use the release tool for generated mirrors and proposed version only. Keep the reviewed runner pins synchronized.

## 5. Harvest and reuse

Reuse _trial_id, _pin_digest, norm_phase, phase_key, _execution_require and the existing installed phase probes. The general decision register pattern belongs to planning. Use a literal first-column parser for trial facts. Review four generated layouts, the upgrade and sync cases and the walkthrough. Confirm the component index after changes.

## 6. Grammar

Parse numeric phase segments separated by literal dots. Require one to four nonempty decimal fields. Preserve CLI normalization and require canonical prior spelling for inheritance. Branches have exactly trial, the requested phase and three ASCII digits separated by slashes. Decision rows start with a leading pipe and a complete DEC- plus three ASCII digits in the first cell. Require 64 lowercase hexadecimal characters for pins and 40 or 64 for revisions. Event deletion accepts remove-event- followed by zero or a positive ASCII decimal with no leading zero, bounded by the current list. Preserve remove-note. Apply the same decimal text production in the standalone lending oracle, preserving the integer policy.

## 7. Decisions

Use only the standard library. Restrict this audit to Prove-owned syntax and its direct and delegated validators. Shared command routing, subprocess adapters, generic planning files, GND internals and JSON decoding are outside the grammar. Independent review must check the boundaries. Reuse the authorized two-round limit.

## 8. Frozen cases and expected outcomes

| Production | Accept | Refuse |
|---|---|---|
| Trial | EXP-001-a | EXP-٠٠١-a, EXP-001--a |
| Branch for 04 | trial/04/007 | trial/04/７７７, trial/04/007/, trial/4/007 |
| Decision facts | DEC-007 in first cell | DEC-07, DEC-００７, missing closing separator |
| SHA-256 | 64 lower hex | 63, 65, uppercase, wrong type |
| Revision | 40 or 64 lower hex | 41, 63, Unicode lookalikes |
| Prior phase of 04 | 03, 03.1 | 3, 03.01, 03., 04, five fields |
| Delete from two events | 0, 1 | 2, 00, -1, １, blank, non-string, 5000 digits |
| Lending desk text | 0, 12 | 00, +1, １ |
| Installed measurement | actual numerator and denominator for all three outcomes | alter just the displayed count |
| Inheritance | covered, changed, damaged link under both modes | remove advisory evidence alone |
| Audit | live inventory, one parse per role | imported alias, compiled matcher, delegated call, extra parse, legacy reader |

Run mutations separately on each provider. Require the intended diagnostic, preserve unchanged registrations and replay fixtures during read-only checks and keep the fictional example's inadequate measurement visible.

## 9. Outside scope

No GND changes, owner policy changes, negative integer rule, clock boundary work, broad Markdown support, release, tag or merge.

## 10. Size

Estimated 80–140 implementation lines and 120–230 test lines before generated files and index changes.

## 11. Approval instrument

Use §8 as the frozen corpus. Delegated owner gate before production edits. Keep the existing review and publication boundaries.

## 12. Verification

Run the following commands on the designated remote machine with the pinned GND. Require exit 0, nonempty test selections and no required skips. Check reach evidence, changed components, the PR commit range and GitHub checks. Full CI only at milestone close.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k prove_parser_contract -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_wave_accept_alternate_review_receipt_override_and_replay -q
```
diff --git a/devtools/PLUGIN_VERSION b/devtools/PLUGIN_VERSION
index c1e088e6..14384acc 100644
--- a/devtools/PLUGIN_VERSION
+++ b/devtools/PLUGIN_VERSION
@@ -1 +1 @@
-0.2.41
+0.2.43
diff --git a/devtools/ci_local.sh b/devtools/ci_local.sh
index af58563a..e7770447 100755
--- a/devtools/ci_local.sh
+++ b/devtools/ci_local.sh
@@ -39,10 +39,10 @@ from hashlib import sha256
 from pathlib import Path
 import sys
 
 for name, expected in {
-    "devtools/plugin_parity.py": "03e7170a4e4b2b0e61a4d634eba2abf9398c032db9624f612bc406812daecda7",
-    "tests/fixtures/plugin-parity/cells.json": "7f5daae87278b0bcdc5eac74faae954c7f97cda4ffd2962d384c7e34b9849dca",
+    "devtools/plugin_parity.py": "8f4686c7e039697139ddda011b3c9ffbcc0a782b1e8621cae456810a711f8dd1",
+    "tests/fixtures/plugin-parity/cells.json": "f0c1ca758ebee3fe69d62f67103f9720e678d2a8570470628bdea8e9d9edebe5",
 }.items():
     path = Path(name)
     if path.is_symlink() or not path.is_file() or sha256(path.read_bytes()).hexdigest() != expected:
         sys.exit(f"plugin parity: missing or unreviewed {name}")
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index e7549d87..3bee2661 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -90,9 +90,9 @@ CASES = "tests/fixtures/plugin-parity/cells.json"
 WORKFLOW = ".github/workflows/gates.yml"
 WORKFLOW_SHA256 = "cce6ccd1867da03846d2e404556d8362f88706ec157835e5afa7d846f26a926b"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "7f5daae87278b0bcdc5eac74faae954c7f97cda4ffd2962d384c7e34b9849dca"
+CASE_SHA256 = "f0c1ca758ebee3fe69d62f67103f9720e678d2a8570470628bdea8e9d9edebe5"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap", "exposure"},
     "milestone": {"milestone"},
@@ -1949,9 +1949,11 @@ print(sys.argv[1])
                     data = run("check", "--prove", "04", code=int(refusal))["data"]
                 except ValueError as exc:
                     raise ValueError(f"challenge validation: {str(exc).splitlines()[0]}") from exc
                 messages = [r["message"] for r in data["issues"]] if refusal else data["notes"]
-                require(any(m.startswith(f"challenge {trial} {status},") for m in messages),
+                expected = "0/1 detected" if status == "inadequate_measurement" else "1/1 detected"
+                require(any(m.startswith(f"challenge {trial} {status},") and expected in m.split(", ")
+                            for m in messages),
                         "challenge validation: wrong score or priority")
             if status == "supported":
                 conflict = f'"fault_plan_{trial}: "{pin}"\n'
                 context.write_text(bound.replace("trial_home:", conflict + "trial_home:"))
@@ -1979,16 +1981,18 @@ print(sys.argv[1])
         for request, outcome, code in ((row, "checkout=covered", 0),
                                        (dict(row, scope={"desk": 2}), "checkout=changed", 1),
                                        (dict(row, source_sha256="0" * 64), "invalid evidence", 1)):
             root = save("inheritance.json", dict(version=1, trial=trial, source=source, obligations=[request]))
-            binding = f"inheritance_{trial}: {root}\nchallenge: required\ntrial_home:"
-            context.write_text(original.replace("trial_home:", binding))
-            try:
-                data = run("check", "--prove", "04", code=code)["data"]
-            except ValueError as exc:
-                raise ValueError(f"inheritance: {str(exc).splitlines()[0]}") from exc
-            messages = [r["message"] for r in data["issues"]] if code else data["notes"]
-            require(any(outcome in m for m in messages), "inheritance: missing " + outcome)
+            for mode in ("required", "advisory"):
+                binding = f"inheritance_{trial}: {root}\nchallenge: {mode}\ntrial_home:"
+                context.write_text(original.replace("trial_home:", binding))
+                expected = code if mode == "required" else 0
+                try:
+                    data = run("check", "--prove", "04", code=expected)["data"]
+                except ValueError as exc:
+                    raise ValueError(f"inheritance: {str(exc).splitlines()[0]}") from exc
+                messages = [r["message"] for r in data["issues"]] if expected else data["notes"]
+                require(any(outcome in m for m in messages), f"inheritance: missing {mode} {outcome}")
         (folder / "inheritance.json").unlink()
         for path in snapshot.iterdir():
             path.rename(folder / path.name)
         snapshot.rmdir()
diff --git a/devtools/release_plugins.py b/devtools/release_plugins.py
index 84bc0e08..d50d4adf 100644
--- a/devtools/release_plugins.py
+++ b/devtools/release_plugins.py
@@ -192,10 +192,10 @@ def check_exports(checker: bytes, base: str, exports: dict[str, tuple[bytes, int
 def check_behavior(head: str) -> None:
     """Exercise only committed files, without checkout filters, ignored replacements or release credentials."""
     runner = "devtools/plugin_parity.py"
     reviewed = {
-        runner: "03e7170a4e4b2b0e61a4d634eba2abf9398c032db9624f612bc406812daecda7",
-        "tests/fixtures/plugin-parity/cells.json": "7f5daae87278b0bcdc5eac74faae954c7f97cda4ffd2962d384c7e34b9849dca",
+        runner: "8f4686c7e039697139ddda011b3c9ffbcc0a782b1e8621cae456810a711f8dd1",
+        "tests/fixtures/plugin-parity/cells.json": "f0c1ca758ebee3fe69d62f67103f9720e678d2a8570470628bdea8e9d9edebe5",
     }
     inputs = [*reviewed, "devtools/build_plugins.py", ".github/workflows/gates.yml",
               ".claude-plugin/marketplace.json", "devtools/PLUGIN_VERSION"]
     packages, inventory = build_plugins.git_packages(ROOT, head)
diff --git a/docs/phase.html b/docs/phase.html
index 8be26bcb..485a5fd5 100644
--- a/docs/phase.html
+++ b/docs/phase.html
@@ -238,8 +238,14 @@ override: None
       A fenced example before a failed method could previously hide the
       failure. Trial facts and checks now read the visible table. Put a
       literal pipe inside a code span or escape it with a backslash.
       Required controls reject competing records, even identical copies.</p>
+      <p>Use ASCII phase numbers, counters and decision IDs. For example, the old reader
+      counted <code>DEC-００７</code> as a decision. Write <code>DEC-007</code>
+      in the first cell instead. Inherited evidence cites a canonical earlier
+      phase such as <code>03.1</code> and a lowercase hexadecimal revision.
+      The installed probes now compare detection counts and check both
+      advisory and required inheritance.</p>
     <p>A pair can miss branch boundaries. Freeze required variants, separate
       answers and uncovered counts in each trial before execution. By default
       <code>challenge: advisory</code> reports supplied challenges in notes.
       With <code>challenge: required</code>, missing or incomplete evidence
diff --git a/examples/prove-lending/experiment.py b/examples/prove-lending/experiment.py
index ba9210c0..e0e3bc21 100644
--- a/examples/prove-lending/experiment.py
+++ b/examples/prove-lending/experiment.py
@@ -3,9 +3,8 @@ import argparse
 from copy import deepcopy
 from itertools import combinations
 import json
 from pathlib import Path
-import re
 import runpy
 import sys
 import time
 
@@ -62,9 +61,10 @@ def oracle(payload):
     """Judge facts independently of the subject's event processing."""
     def identifier(raw):
         if type(raw) is int:
             return raw
-        if isinstance(raw, str) and re.fullmatch(r"0|[1-9][0-9]*", raw):
+        if (isinstance(raw, str) and raw.isascii() and raw.isdigit()
+                and (raw == "0" or not raw.startswith("0"))):
             return int(raw)
         raise ValueError("invalid identifier")
 
     tick, desk = payload["checkout"], identifier(payload["desk"])
diff --git a/skills/phase/process-phase/references/trials.md b/skills/phase/process-phase/references/trials.md
index d719a9a8..262bda01 100644
--- a/skills/phase/process-phase/references/trials.md
+++ b/skills/phase/process-phase/references/trials.md
@@ -438,4 +438,16 @@ The JSON envelope for `facts --trials --phase NN` holds the trial population
 in `data.facts`. To inspect a paid request, use `rehearsal --facts` with
 the same entry, request and mode as the launcher. The `data` object can be
 given to `rules_check.py check --trials FILE --format json`. Run
 `rules_check.py test --trials --require` to judge every shipped example.
+
+## Identifier and replay syntax
+
+Use ASCII digits for Prove phase identifiers, trial numbers, branch counters and decision identifiers.
+For example, a register row beginning with `| DEC-００７ |` previously looked like
+a decision to the facts reader. Use `| DEC-007 |` to name the decision.
+Use a canonical earlier phase such as `03.1` for inheritance. Pins have
+64 lowercase hexadecimal characters. Revision identifiers have 40 or 64.
+A replay deletion such as `remove-event-0` addresses the current list
+after earlier deletions. A leading zero in a longer index is invalid.
+The installed checks compare the reported detection count and exercise
+both advisory and required inheritance.
diff --git a/skills/phase/process-phase/scripts/phase_tool.py b/skills/phase/process-phase/scripts/phase_tool.py
index c9524236..f294e9a4 100644
--- a/skills/phase/process-phase/scripts/phase_tool.py
+++ b/skills/phase/process-phase/scripts/phase_tool.py
@@ -289,11 +289,12 @@ def today() -> str:
 
 def norm_phase(value) -> str:
     """Normalise up to four numeric segments, padding the first to at least two digits."""
     text = str(value).strip().strip('"').strip("'")
-    if not re.fullmatch(PHASE_ID, text):
+    parts = text.split(".")
+    if len(parts) > 4 or not all(part.isdecimal() for part in parts):
         raise ToolError("BAD_PHASE", "invalid phase id %r" % value, "use one to four numeric segments, e.g. 12.5.5", 2)
-    major, *rest = text.split(".")
+    major, *rest = parts
     return ".".join(["%02d" % int(major)] + [str(int(part)) for part in rest])
 
 
 def phase_key(value) -> tuple:
@@ -3068,10 +3069,56 @@ def _prove_settings(text, *, role):
         fields.clear()
     return ProveSettings(role, tuple(occurrences), MappingProxyType(fields), tuple(errors), body)
 
 
+def _prove_hex(value, sizes):
+    return isinstance(value, str) and len(value) in sizes and all(c in "0123456789abcdef" for c in value)
+
+
 def _pin_digest(value):
-    return isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value)
+    return _prove_hex(value, (64,))
+
+
+def _prove_phase(value):
+    """Keep generic phase normalization but require ASCII on Prove entry."""
+    if not str(value).isascii():
+        raise ToolError("BAD_PHASE", "Prove phase identifiers require ASCII digits", exit_code=2)
+    return norm_phase(value)
+
+
+def _prior_phase(previous, current):
+    """Only canonical stored identifiers can name an earlier phase."""
+    if not isinstance(previous, str) or not previous.isascii():
+        return False
+    try:
+        return norm_phase(previous) == previous and phase_key(previous) < phase_key(current)
+    except (ToolError, ValueError):
+        return False
+
+
+def _trial_decision(value):
+    return (isinstance(value, str) and len(value) == 7 and value.startswith("DEC-")
+            and value.isascii() and value[4:].isdigit())
+
+
+def _trial_decisions(text):
+    decisions = set()
+    for line in text.split("\n"):
+        if line.startswith("|"):
+            cell, separator, _ = line[1:].partition("|")
+            if separator and _trial_decision(cell.strip()):
+                decisions.add(cell.strip())
+    return decisions
+
+
+def _require_trial_decision(pl, value):
+    decision = (value or "").strip()
+    if not _trial_decision(decision):
+        raise ToolError("NEEDS_DEC", "a DEC-NNN id is required", "add the DEC row to DECISIONS.md first", 2)
+    path = pl.dir / "DECISIONS.md"
+    if not path.is_file() or decision not in _trial_decisions(path.read_text(encoding="utf-8")):
+        raise ToolError("UNKNOWN_DEC", "%s is not a row in %s/DECISIONS.md" % (decision, PLANNING),
+                        "write the DEC row (reason, human approval) before using it")
 
 
 def _resolve_pins(settings, *, trials):
     faults, imports, invalid, errors = {}, {}, set(), []
@@ -3145,10 +3192,9 @@ def read_trials(home):
                             or type(row.get("experiment")) is not bool or row.get("version") != 1):
                         raise ValueError("invalid or repeated registration")
                     if "close" in row:
                         close = row["close"]
-                        if (not isinstance(close, dict) or not isinstance(close.get("sha256"), str)
-                                or not re.fullmatch(r"[0-9a-f]{64}", close["sha256"])):
+                        if (not isinstance(close, dict) or not _pin_digest(close.get("sha256"))):
                             raise ValueError("close must contain a SHA-256 digest")
                         if "result" in close and not isinstance(close["result"], str):
                             raise ValueError("close result must be text")
                         if not row["experiment"] and ("result" not in close or close.get("disposition") not in ("kept", "dropped")):
@@ -3268,9 +3314,13 @@ def conclusions_digest(folder):
         return None
 
 
 def is_trial_branch(name, nn):
-    return isinstance(name, str) and re.fullmatch(r"trial/" + re.escape(nn) + r"/[0-9]{3}", name) is not None
+    if not isinstance(name, str):
+        return False
+    parts = name.split("/")
+    return (len(parts) == 3 and parts[:2] == ["trial", nn] and len(parts[2]) == 3
+            and parts[2].isascii() and parts[2].isdigit())
 
 
 def trial_branches(pl, nn):
     refs = git(pl.root, "for-each-ref", "--format=%(refname:short)", "refs/heads/trial/" + nn + "/")
@@ -3361,9 +3411,9 @@ def trial_facts(pl, nn, methods=None):
         add("folder_id", trial=folder)
     for branch in sorted(trial_branches(pl, nn)):
         add("local_branch", branch=branch)
     register = pl.dir / "DECISIONS.md"
-    for decision in sorted(set(DEC_ROW.findall(register.read_text(encoding="utf-8") if register.is_file() else ""))):
+    for decision in sorted(_trial_decisions(register.read_text(encoding="utf-8") if register.is_file() else "")):
         add("known_decision", decision=decision)
     native = experiment_list(pl, home) if any(r["experiment"] for r in own) else {}
     for row in own:
         ident = row["id"]
@@ -3467,9 +3517,9 @@ def save_trials(home, rows):
 
 
 def cmd_trial(pl, args):
     pl.require()
-    nn = norm_phase(args.phase)
+    nn = _prove_phase(args.phase)
     home = trial_home(pl, nn)
     if home is None:
         raise ToolError("TRIAL_HOME", f"phase {nn} CONTEXT needs a project-relative trial_home")
     with registration_lock(home / ".trials.lock", "TRIAL_LOG"):
@@ -3478,9 +3528,9 @@ def cmd_trial(pl, args):
             for name in ("question", "asset", "rerun"):
                 if not (getattr(args, name) or "").strip():
                     raise ToolError("TRIAL_INPUT", f"trial --new requires --{name}", exit_code=2)
             if args.paid:
-                require_dec(pl, args.decision)
+                _require_trial_decision(pl, args.decision)
             folders = trial_folders(home)
             ids = folders | rows.keys()
             seq = max((int(Path(i).name[4:7]) for i in ids), default=0) + 1
             ident = f"EXP-{seq:03d}-trial"
@@ -3488,9 +3538,9 @@ def cmd_trial(pl, args):
                 raise ToolError("TRIAL_ID", "no three-digit experiment id remains in this trial home")
             branch = f"trial/{nn}/{seq:03d}" if args.branch else None
             if branch:
                 state = pl.state()
-                if norm_phase(state.get("current_phase", "00")) != nn:
+                if _prove_phase(state.get("current_phase", "00")) != nn:
                     raise ToolError("TRIAL_BRANCH", f"the registered phase branch is for phase {state.get('current_phase')}, not {nn}")
                 base = state.get("phase_branch") or state.get("base_branch")
                 if not base or git(pl.root, "show-ref", "--verify", "refs/heads/" + base) is None:
                     raise ToolError("TRIAL_BRANCH", "the registered phase branch must exist before branching")
@@ -3894,12 +3944,15 @@ def _replay_deletions(value, steps):
     for step in steps:
         if step == "remove-note":
             del result["note"]
         else:
-            match = re.fullmatch(r"remove-event-(0|[1-9][0-9]*)", step)
-            _execution_require(match and isinstance(result["events"], list))
-            index = int(match[1])
-            events = result["events"]
+            _execution_require(isinstance(step, str) and step.startswith("remove-event-"))
+            digits = step.removeprefix("remove-event-")
+            events = result.get("events")
+            _execution_require(isinstance(events, list) and len(digits) <= len(str(len(events)))
+                               and digits.isascii() and digits.isdigit()
+                               and (digits == "0" or not digits.startswith("0")))
+            index = int(digits)
             _execution_require(index < len(events))
             result["events"] = events[:index] + events[index + 1:]
     return result
 
@@ -4168,9 +4221,9 @@ def _obligations(rows):
         _execution_require(isinstance(name, str) and name.strip() and name not in result)
         _execution_require(isinstance(scope, dict) and scope and all(k.strip() for k in scope))
         _challenge_digest(scope)
         _execution_fields(deps, "model generator adapter decisions gnd")
-        _execution_require(all(isinstance(v, str) and re.fullmatch("[0-9a-f]{64}", v)
+        _execution_require(all(_pin_digest(v)
                                for v in [row["rule_sha256"], *deps.values()]))
         _execution_require(isinstance(variants, list) and variants
                            and all(isinstance(v, str) and v.strip() for v in variants)
                            and len(set(variants)) == len(variants))
@@ -4223,11 +4276,10 @@ def _challenge_inheritance(folder: Path, *, phase: str, pin: str, local_pin: str
     _execution_require(type(report["version"]) is int and report["version"] == 1 and report["trial"] == folder.name)
     meta = report["source"]
     _execution_fields(meta, "phase trial revision challenge_sha256 validation_sha256 plan_sha256")
     previous, trial = meta["phase"], meta["trial"]
-    _execution_require(isinstance(previous, str) and re.fullmatch(PHASE_ID, previous)
-                       and norm_phase(previous) == previous and phase_key(previous) < phase_key(phase))
-    _execution_require(_trial_id(trial) and re.fullmatch(r"[a-f0-9]{40}(?:[a-f0-9]{24})?", meta["revision"]))
+    _execution_require(_prior_phase(previous, phase))
+    _execution_require(_trial_id(trial) and _prove_hex(meta["revision"], (40, 64)))
     home = folder / "inherited"
     _execution_require(trial_directory(folder, "inherited") and trial_directory(home, trial))
     snapshot = home / trial
     _execution_require(not _has_import(snapshot))
@@ -4289,11 +4341,8 @@ def _challenge_manifest(folder, trial, pin=None, *, proposals=None, details=None
 
     def name(value):
         return isinstance(value, str) and value.strip()
 
-    def digest(value):
-        return isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value)
-
     report = _control_file(folder, "challenge.json")
     fields(report, "version trial manifest_sha256 inputs_sha256 expectations_sha256")
     require(report["trial"] == trial)
     manifest = _control_file(folder, "manifest.json", report["manifest_sha256"])
@@ -4335,9 +4384,9 @@ def _challenge_manifest(folder, trial, pin=None, *, proposals=None, details=None
         else:
             require(case["origin"] == "authored")
         fields(case, keys)
         ident, pair = case["id"], (case["obligation"], case["variant"])
-        require(pair in required and digest(ident) and ident not in seen)
+        require(pair in required and _pin_digest(ident) and ident not in seen)
         require(isinstance(inputs[ident], dict) and inputs[ident]
                 and case["input_sha256"] == _challenge_digest(inputs[ident]))
         require(labels[ident] in ("allow", "deny", "unknown"))
         identity = {k: v for k, v in case.items() if k not in ("id", "population_sha256", "sidecar_sha256")}
@@ -6879,9 +6928,9 @@ def cmd_check(pl: Planning, args) -> dict:
         run("testlock", lambda: check_testlock(pl, norm_phase(args.testlock)))
     if args.context:
         run("context", lambda: check_doc_file(pl.root, Path(args.context).resolve(), "context", False))
     if args.prove:
-        run("prove", lambda: check_prove(pl, norm_phase(args.prove), notes))
+        run("prove", lambda: check_prove(pl, _prove_phase(args.prove), notes))
     if args.plan:
         run("plan", lambda: check_doc_file(pl.root, Path(args.plan).resolve(), "plan", True))
     if getattr(args, "probe", None):
         run("probe", lambda: probe_rehearsals(pl, norm_phase(args.probe)))
@@ -8091,9 +8140,9 @@ def cmd_facts(pl: Planning, args) -> dict:
     ones they name. A test id is written with its folder, as `check --plans` compares it.
     `task_names_file` holds `files` and `unit_tests` as written: a path, a folder ending in /,
     or a pattern with *. The plan file behind each plan is under `evidence`, for printing."""
     pl.require()
-    nn = norm_phase(args.phase)
+    nn = _prove_phase(args.phase) if getattr(args, "trials", False) else norm_phase(args.phase)
     if getattr(args, "branches", False):
         return {"phase": nn, "facts": branch_facts(pl, nn, pl.state())}
     if getattr(args, "trials", False):
         return {"phase": nn, "facts": trial_facts(pl, nn)}
diff --git a/tests/fixtures/plugin-parity/cells.json b/tests/fixtures/plugin-parity/cells.json
index b54ef0d7..a5e48a7b 100644
--- a/tests/fixtures/plugin-parity/cells.json
+++ b/tests/fixtures/plugin-parity/cells.json
@@ -514,9 +514,9 @@
       "dvtp": "dd227a7ba85d62d53846ff44bf4b60cc6fbda421d502248ba6aa9030ea744df7",
       "dvtm": "f921fb1983d3bbc1bbd1e8e19fd456b998e32bc7c9355c02a84f8467e5284e26"
     },
     "skills/process-phase/references/standing-rules.md": "83b979d30c05d2bb6eebbd790fa331fcada930bc5150ff3d62fd237eb3bb03c9",
-    "skills/process-phase/references/trials.md": "18655d08ed7ad30b89a81a770056474b982fdde19e182f469eca80f046110add",
+    "skills/process-phase/references/trials.md": "3d94f3e8d1f140755dcbf235a810b0b3276a3b1840ce855acbf18e40a5d42f7a",
     "skills/process-phase/references/verification-selection.md": "2dbc244474b57b663407ada775ca8ac3ccb54165273f3b8e195bc6313ea1bc7a",
     "skills/process-phase/references/verify.md": {
       "dvtp": "6b98aea0be27897c6d142efe542fd0b29e1f229eeac3925960cedf8b54b46097",
       "dvtm": "0753791d7d554b4254c204d7edadfdc5fc6e9d8dd12225d9ab571aa2a11053a3"
@@ -566,9 +566,9 @@
     "skills/process-roadmap-phase/references/specify.md": {
       "dvtp": "dd227a7ba85d62d53846ff44bf4b60cc6fbda421d502248ba6aa9030ea744df7",
       "dvtm": "f921fb1983d3bbc1bbd1e8e19fd456b998e32bc7c9355c02a84f8467e5284e26"
     },
-    "skills/process-roadmap-phase/references/trials.md": "18655d08ed7ad30b89a81a770056474b982fdde19e182f469eca80f046110add",
+    "skills/process-roadmap-phase/references/trials.md": "3d94f3e8d1f140755dcbf235a810b0b3276a3b1840ce855acbf18e40a5d42f7a",
     "skills/process-roadmap-phase/references/verify.md": {
       "dvtp": "6b98aea0be27897c6d142efe542fd0b29e1f229eeac3925960cedf8b54b46097",
       "dvtm": "0753791d7d554b4254c204d7edadfdc5fc6e9d8dd12225d9ab571aa2a11053a3"
     },
diff --git a/tests/test_phase_trials.py b/tests/test_phase_trials.py
index 13ced712..5a441350 100644
--- a/tests/test_phase_trials.py
+++ b/tests/test_phase_trials.py
@@ -2150,33 +2150,84 @@ def test_prove_parser_contract(project, monkeypatch, capsys, tmp_path):
         patch.setitem(namespace, "_front_tokens", lambda text, **kw: tokens(text, **kw) and tokens(text, **kw))
         with pytest.raises(AssertionError):
             command("check", "--prove", "04")
 
+    engines = {"re", "regex", "fnmatch", "glob"}
+
+    def check_import(node):
+        if isinstance(node, ast.Import):
+            assert all(item.name.split(".")[0] not in engines for item in node.names)
+        if isinstance(node, ast.ImportFrom):
+            assert (node.module or "").split(".")[0] not in engines
+
+    def globals_used(scope):
+        names = set(scope.get_globals())
+        for child in scope.get_children():
+            if child.get_type() == "function":
+                names.update(globals_used(child))
+        return names
+
     def audit(source):
         tree = ast.parse(source)
         functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
         scopes = {child.get_name(): child for child in symtable.symtable(source, str(TOOL), "exec").get_children()}
-        pending = ["_prove_settings", "_resolve_pins", "_prove_document", "_trial_id",
-                   "_prove_blocks", "_method_selection", "_selected_goals", "_claim_bindings", "literal_cell"]
+        # The standalone Prove section includes registration, facts, inheritance,
+        # promotion and dispatch. Also follow every local syntax helper it calls.
+        pending = [name for name, fn in functions.items()
+                   if functions["_trial_id"].lineno <= fn.lineno <= functions["check_prove"].lineno]
+        assert {"cmd_trial", "trial_facts", "check_challenge", "_challenge_inheritance",
+                "_replay_proposal", "_replay_deletions", "_claim_bindings"} <= set(pending)
+        external = {"rel", "issue", "git", "trial_checker", "_premise_notes", "premise_issues", "judge_phase_facts"}
+        forbidden = {"re", "regex", "fnmatch", "glob", "parse_frontmatter", "split_frontmatter",
+                     "markdown_tables", "eval", "exec", "__import__", "DEC_ROW", "DEC_ID", "PHASE_ID"}
+        for node in tree.body:
+            if isinstance(node, (ast.Import, ast.ImportFrom)):
+                for item in node.names:
+                    if (getattr(node, "module", None) or item.name).split(".")[0] in forbidden:
+                        forbidden.add(item.asname or item.name)
+            if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value and any(
+                    isinstance(x, ast.Name) and x.id in forbidden for x in ast.walk(node.value)):
+                forbidden.update(t.id for t in ast.walk(node) if isinstance(t, ast.Name)
+                                 and isinstance(t.ctx, ast.Store))
         visited = set()
         while pending:
             name = pending.pop()
             if name in visited:
                 continue
             visited.add(name)
-            for node in ast.walk(functions[name]):
+            fn = functions[name]
+            dependencies = globals_used(scopes[name])
+            # Default expressions are evaluated in the enclosing module.
+            dependencies.update(t.id for t in ast.walk(fn.args) if isinstance(t, ast.Name))
+            for node in ast.walk(fn):
+                check_import(node)
                 if isinstance(node, ast.Name):
-                    assert node.id not in {"re", "parse_frontmatter", "split_frontmatter", "markdown_tables"}
-                    if node.id in functions and node.id in scopes[name].get_globals():
+                    assert node.id not in forbidden, (name, node.id)
+                    if node.id in functions and node.id not in external and node.id in dependencies:
                         pending.append(node.id)
-                if isinstance(node, ast.Import):
-                    assert all(alias.name != "re" for alias in node.names)
-                if isinstance(node, ast.ImportFrom):
-                    assert node.module != "re"
         assert {"_front_tokens", "_quoted_scalar", "_front_entry", "_pin_prefix"} <= visited
 
     source = TOOL.read_text()
     audit(source)
+    for declaration, call in (("import re as engine", "engine.match('', value)"),
+                              ("from re import fullmatch as compare", "compare('', value)"),
+                              ("compiled = re.compile('')", "compiled.search(value)")):
+        with pytest.raises(AssertionError):
+            audit(source.replace("def _trial_id(value):", declaration + "\ndef _trial_id(value):\n    " + call))
+    for declaration, call in (
+        ("def helper(value): return re.search('', value)", "any(helper(x) for x in value)"),
+        ("def helper(value): return re.search('', value)", "def nested(arg=helper(value)): return arg"),
+        ("compiled: object = re.compile('')", "compiled.search(value)"),
+        ("compiled, _unused = re.compile(''), 1", "compiled.search(value)"),
+        ("", "import re._parser as engine"),
+    ):
+        with pytest.raises(AssertionError):
+            audit(source.replace("def _trial_id(value):", declaration + "\ndef _trial_id(value):\n    " + call))
+    adapter = ast.parse((LENDING / "experiment.py").read_text())
+    for node in ast.walk(adapter):
+        check_import(node)
+    with pytest.raises(AssertionError):
+        check_import(ast.parse("from re._parser import parse").body[0])
     for call in ("markdown_tables(text)", "re.match('', text)"):
         with pytest.raises(AssertionError):
             audit(source.replace("    doc = ProveBlocks(", "    " + call + "\n    doc = ProveBlocks("))
     for extra in ("re.match('', value)", "import re as engine\n    engine.match('', value)", "helper(value)"):
@@ -2190,8 +2241,12 @@ def test_prove_parser_contract(project, monkeypatch, capsys, tmp_path):
 
     previous = sys.getprofile()
     try:
         sys.setprofile(profile)
+        assert api["_prior_phase"]("03", "04")
+        assert api["is_trial_branch"]("trial/04/001", "04")
+        assert api["_trial_decisions"]("| DEC-001 |") == {"DEC-001"}
+        assert api["_replay_deletions"]({"events": [1]}, ["remove-event-0"]) == {"events": []}
         doc = api["_prove_settings"]("", role="proof")
         for width in (1, 2, 5000):
             example = "`" * width + "a|b" + "`" * width
             assert api["literal_cell"](example) == "a|b"
@@ -2449,4 +2504,60 @@ def test_prove_heading_marker(project, prefix):
         f"---\ntrial_home: trials/04\nchallenge: required\nfault_plan_{trial}: {pin}\n---\n")
     proof.write_text(proof.read_text() + "\n" + prefix + " Method record\n")
     assert " supported," in str(run("check", "--prove", "04", plain=True))
     assert trial in str(run("facts", "--phase", "04", "--trials", plain=True)["data"]["facts"]["method_trial"])
+
+
+def test_prove_parser_contract_scalars():
+    import runpy
+    api = runpy.run_path(str(TOOL))
+    assert api["_trial_id"]("EXP-001-a")
+    for name in ("EXP-٠٠١-a", "EXP-001--a"):
+        assert not api["_trial_id"](name)
+    assert api["is_trial_branch"]("trial/04/007", "04")
+    for branch in ("trial/04/７７７", "trial/04/007/", "trial/4/007"):
+        assert not api["is_trial_branch"](branch, "04")
+    assert api["_trial_decisions"]("| DEC-007 |\n| DEC-07 |\n|DEC-００７|\n|DEC-008") == {"DEC-007"}
+    for size in (40, 41, 63, 64, 65):
+        assert api["_pin_digest"]("a" * size) == (size == 64)
+        assert api["_prove_hex"]("f" * size, (40, 64)) == (size in (40, 64))
+    for value in (None, 123, "F" * 64, "０" * 64):
+        assert not api["_pin_digest"](value)
+    for phase in ("03", "03.1"):
+        assert api["_prior_phase"](phase, "04")
+    for phase in ("3", "03.01", "03.", "04", "03.1.2.3.4", None):
+        assert not api["_prior_phase"](phase, "04")
+    events = {"events": ["a", "b"]}
+    for i in (0, 1):
+        assert api["_replay_deletions"](events, [f"remove-event-{i}"])["events"] == [events["events"][1-i]]
+    for step in [None, 1] + ["remove-event-" + s for s in ("2", "00", "-1", "１", "", "9" * 5000)]:
+        with pytest.raises(ValueError):
+            api["_replay_deletions"](events, [step])
+    oracle = runpy.run_path(str(LENDING / "experiment.py"))["oracle"]
+    for desk in ("0", "12", "00", "+1", "１"):
+        data = dict(desk=desk, local=1, checkout=1, events=[])
+        if desk in ("0", "12"):
+            oracle(data)
+        else:
+            with pytest.raises(ValueError):
+                oracle(data)
+
+
+def test_prove_parser_contract_decision_lines():
+    import runpy
+    api = runpy.run_path(str(TOOL))
+    for sep in ("\u2028", "\u2029", "\v", "\f", "\x85"):
+        assert api["_trial_decisions"]("prose" + sep + "| DEC-123 |") == set()
+    assert api["_trial_decisions"]("prose\r\n| DEC-123 |") == {"DEC-123"}
+
+
+def test_prove_parser_contract_missing_events():
+    import runpy
+    with pytest.raises(ValueError):
+        runpy.run_path(str(TOOL))["_replay_deletions"]({}, ["remove-event-"])
+
+
+@pytest.mark.parametrize("args", [("facts", "--phase", "０４", "--trials"), ("check", "--prove", "０４")])
+def test_prove_parser_contract_phase(project, args):
+    repo, run = project
+    method(repo, register(run, plain=True))
+    assert "BAD_PHASE" in str(run(*args, plain=True, code=2))
diff --git a/tests/test_plugin_parity.py b/tests/test_plugin_parity.py
index b287deb8..40b4194e 100644
--- a/tests/test_plugin_parity.py
+++ b/tests/test_plugin_parity.py
@@ -1587,4 +1587,20 @@ def test_parity_inheritance(repo, provider, anchor, change):
     script.write_text(text.replace(anchor, change))
     rebuild(repo)
     done = run_probe(repo, "phase_tool", provider)
     assert done.returncode == 1 and "inheritance" in done.stderr, done.stderr
+
+
+@pytest.mark.parametrize("provider", SIDES)
+@pytest.mark.parametrize("anchor, change, diagnostic", [
+    ('f"{score}/{total} detected"', 'f"{score + 1}/{total} detected"', "wrong score"),
+    ('if trial in bindings.invalid:', 'if trial in bindings.invalid or (mode == "advisory" and trial in imports):',
+     "inheritance: missing"),
+])
+def test_parity_prove_numeric_and_advisory(repo, provider, anchor, change, diagnostic):
+    script = repo / "skills/phase/process-phase/scripts/phase_tool.py"
+    text = script.read_text()
+    assert text.count(anchor) == 1
+    script.write_text(text.replace(anchor, change))
+    rebuild(repo)
+    done = run_probe(repo, "phase_tool", provider)
+    assert done.returncode == 1 and diagnostic in done.stderr, done.stderr
END OF FOCUSED MATERIAL

## The change under review

The work from `c979bb6e450f98de79e10397119b49c4aa6adf5c` to the working tree at `c7c44a828e64`. Its diff is `.planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r2/diff.patch` | `84cdca87ffbc8df3795a8ed905fb9afaf452d77886df6b48b75caaa967955b5e` |
| `.devtools/components/COMPONENTS.md` | `2b7632e51e372b82f62e04485c1e159fdeddba2dad74cc949d29fdc04dcf12a3` |
| `.devtools/components/modules/_root.md` | `bcafdc65c9e35f9e93eab32dbe275cda12944f809ddab095cd85aec452e63179` |
| `.devtools/components/modules/skills.md` | `73c7cd3fefa60e7870255cff4fc628d059822a8cc8f2a1eb3fc9935534d389bf` |
| `.devtools/reach-evidence.json` | `4d67c8ff2a3cb9848c0942f34980d193826de2efe26762c603e3d828516a2611` |
| `devtools/PLUGIN_VERSION` | `f918f822180c399c25db94c46159b73c5b434ec7a86982e51c6a624d49496bc5` |
| `devtools/ci_local.sh` | `e65ccc3b69fc1bb1aa98225ff3729d90850cb04f0fb117aecb60634f28badb82` |
| `devtools/plugin_parity.py` | `8f4686c7e039697139ddda011b3c9ffbcc0a782b1e8621cae456810a711f8dd1` |
| `devtools/release_plugins.py` | `5e2e8332b8de2c3309650efe25bcafe0b1985463bff061e0c7a27cfb4bbbd1e6` |
| `docs/phase.html` | `ee2b2ac96eccaca9acac0229003992df6eb9a836b92a97583d27c0f9d147781a` |
| `examples/prove-lending/experiment.py` | `80343d3f1594f0e004217741c44e424b5ae820ebe50a2a5d581e3c3af3136b07` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `f72a031c34a553ddd8b9ce5e10a1a3c17378bf6f06e2cb46a5a30f55cb236869` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `39a4e1ed77642ecdc8258df9fb393dccfb587bca30d84fe6c5396d91639dba42` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `3d94f3e8d1f140755dcbf235a810b0b3276a3b1840ce855acbf18e40a5d42f7a` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `4e247d61c0f0345b4d16131f06cf6f761a8b08cc1f97225f42f5d4eedaef714c` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `3d94f3e8d1f140755dcbf235a810b0b3276a3b1840ce855acbf18e40a5d42f7a` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `4e247d61c0f0345b4d16131f06cf6f761a8b08cc1f97225f42f5d4eedaef714c` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `11807d6c7bc7be51ad2be6c5235d396af1f31386e0dacc7a76768d593b58ab76` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `39a4e1ed77642ecdc8258df9fb393dccfb587bca30d84fe6c5396d91639dba42` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `3d94f3e8d1f140755dcbf235a810b0b3276a3b1840ce855acbf18e40a5d42f7a` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `4e247d61c0f0345b4d16131f06cf6f761a8b08cc1f97225f42f5d4eedaef714c` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `3d94f3e8d1f140755dcbf235a810b0b3276a3b1840ce855acbf18e40a5d42f7a` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `4e247d61c0f0345b4d16131f06cf6f761a8b08cc1f97225f42f5d4eedaef714c` |
| `skills/phase/process-phase/references/trials.md` | `2db8e5f754934223e1c4453166e9bdaf04dad8af34beeab4b0cca1ac5bb824a5` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `4e247d61c0f0345b4d16131f06cf6f761a8b08cc1f97225f42f5d4eedaef714c` |
| `tests/fixtures/plugin-parity/cells.json` | `f0c1ca758ebee3fe69d62f67103f9720e678d2a8570470628bdea8e9d9edebe5` |
| `tests/test_phase_trials.py` | `b1255fccfd7c4e5bb94e54ca8923903b36f37a551bb0ff0aa528827f1fd93c34` |
| `tests/test_plugin_parity.py` | `0c01521bdbda8b0c199c545c71379f6515127b48f00daef438649e79d98580e5` |
| `.planning/milestones/structured-prove-parsing/notes/phase-3-spec.md` | `b9f32754eda8b616c162335723de44d2271fc66bbd493c1d77cef45a9442f4cf` |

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
