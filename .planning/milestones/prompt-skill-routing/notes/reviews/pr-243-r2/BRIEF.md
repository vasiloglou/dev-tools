# Review brief: a pull request, code only (round 2)

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the diff itself, not from
any summary of it, including this brief's.

Round 1 of this pull request could not read the code: its packet was cut off inside the
planning records. This round holds only the code. It leaves out the generated plugin
exports (plugins/), the component-index metadata (.devtools/) and the planning records
(.planning/), and the 60 KB diff of tests/test_workflow_routing_turns.py, whose added
test names are listed at the end instead. Say where a missing file stops you.

## The question

Does this change do what it sets out to do for issue 233, routing every prompt through
the right dvt skill including follow-ups and read-only questions, and what does it break
for projects that already use workflow routing, the commit checks or the plugins?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Every prompt gets a turn token and a route directive, and prompt.py report judges each turn against the skill use it observed, keeping hashes, tokens and tool names, never prompt text.
- C2. A follow-up keeps the active skill across a short reply or a read-only turn.
- C3. A Codex skills.read reports unobservable rather than a wrong selection.
- C4. The directive names .devtools/bin/dvt-python when sync delivery provides it, so a Claude Code allow rule can match the declare command, and keeps the quoted DVT_PYTHON form otherwise.
- C5. Plugins move to 0.2.100 with exports, pins and the component index consistent.

## The change under review

Pull request #243 at head `7b716b9c7d6380486b0aaa86036d686a917201d1`, diff against the merge base `3215b1d28d1f0c27a2ec017c5e8fa95af6d464c9`, limited to skills/workflow-routing, devtools, docs, tests/test_workflow_routing_setup.py, tests/test_consumer_startup.py, tests/test_workflow_routing_hooks.py and tests/fixtures/plugin-parity/cells.json. The diff follows the Rules section.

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

Form your initial opinion independently. Compare the diff with its approved baseline.
For each material new or changed decision, check the following evidence.

- GND-first. Name the decision owner and guarded rule for each changed public outcome.
  Trace facts to sources. Unless Legacy applies, compare the diff with the declarations
  even when checks are clean. Challenge a procedural claim. Flag an undeclared policy or
  ignored verdict with an input and consumer. For an external predicate, inspect the unsupported
  capability, input and result contracts, unavailable case, scoped ruling and regression.
- MVP-first. Identify the first real input, public action, expected output and checkpoint.
  Challenge each prerequisite with an omission result or a scoped constraint.
- Structured inputs. Follow the existing reader from source bytes to typed values
  and check each consumer for a second parse of rendered output.
- General repairs. State the failed invariant. Reproduce the original case, then vary
  a legal input with the model fixed. For a modeled decision, try a changed model
  with the original input fixed. Show which public result changes in each challenge.
- Reuse first. Name the existing component, the search or implementation evidence,
  and what the change reuses, adapts or adds.
- Executable evidence. Record independent expected and observed public outcomes for
  the allowed case, refusal and bypass control. Report missing proof, a second decision
  owner or a reproduced failure against the affected change in the existing ledger.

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

## The diff

```diff
diff --git a/devtools/PLUGIN_VERSION b/devtools/PLUGIN_VERSION
index 556f9e2c..0b466845 100644
--- a/devtools/PLUGIN_VERSION
+++ b/devtools/PLUGIN_VERSION
@@ -1 +1 @@
-0.2.99
+0.2.100
diff --git a/devtools/ci_local.sh b/devtools/ci_local.sh
index 38500529..66be24bb 100755
--- a/devtools/ci_local.sh
+++ b/devtools/ci_local.sh
@@ -33,8 +33,8 @@ from pathlib import Path
 import sys
 
 for name, expected in {
-    "devtools/plugin_parity.py": "d6dd178061cbb1a33e62c6f106e19bf127d74f668631ea93280108e0327b1485",
-    "tests/fixtures/plugin-parity/cells.json": "4a26c5f8728f4eb9d5901ec28323c515e4958d879fec694e6892d39440947a19",
+    "devtools/plugin_parity.py": "12a1a549abe03fe85d743ec1faa997b5caf845a9f00903b4ec109787722a7790",
+    "tests/fixtures/plugin-parity/cells.json": "6eebf46880554cf7b89a777948af381a1f2b38e451a8ddf9cb94b9e81df326a0",
 }.items():
     path = Path(name)
     if path.is_symlink() or not path.is_file() or sha256(path.read_bytes()).hexdigest() != expected:
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index 8923aec6..40acd812 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -92,7 +92,7 @@ WORKFLOW = ".github/workflows/gates.yml"
 WORKFLOW_SHA256 = "ae9bcdde2200106bad932feb4fe715b3c9157077a6249566c6513dff00b689b0"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "4a26c5f8728f4eb9d5901ec28323c515e4958d879fec694e6892d39440947a19"
+CASE_SHA256 = "6eebf46880554cf7b89a777948af381a1f2b38e451a8ddf9cb94b9e81df326a0"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap", "exposure"},
@@ -474,7 +474,7 @@ def exercise_route(project, plugins, provider, mode, client):
     updates = call(provider, "apply", *args, writes=True)
     after = _snapshot(root)
     settings = ".codex/hooks.json" if client == "codex" else ".claude/settings.json"
-    changed = {"AGENTS.md", "CLAUDE.md", CONFIG, RECEIPT, COMPANION, settings}
+    changed = {"AGENTS.md", "CLAUDE.md", CONFIG, RECEIPT, COMPANION, settings, ".devtools/workflow-routing/skills.json"}
 
     actual = {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)}
     expected = {project.relative_to(root) / path for path in (*changed, ".devtools/workflow-routing")}
@@ -495,6 +495,7 @@ def exercise_route(project, plugins, provider, mode, client):
     wanted = {"hooks": {"UserPromptSubmit": [receipt["handlers"][client]]}}
     if client == "claude":
         wanted["enabledPlugins"] = {p + "@dvt": True for p in plugins}
+    wanted["hooks"].update({event: [group] for event, group in receipt["observers"][client].items()})
     require(hooks == wanted, "unexpected hook or lost project setting")
     require(f"{mode} routing is configured" in call(provider, "doctor", locator, plugin), "doctor missed route")
     selector = ["--harness", client]
@@ -4137,7 +4138,7 @@ def route_observations(lane, cell, result):
             action, code, out, err = event
             require(err and not out if code else out, f"{lane} {cell}: empty {action} observation")
             actual.append((action, code))
-    require(actual == expected and len(effects) == 7, f"incomplete route observations: {lane} {cell}")
+    require(actual == expected and len(effects) == 8, f"incomplete route observations: {lane} {cell}")
 
 
 def probe_batches(requests):
diff --git a/devtools/release_plugins.py b/devtools/release_plugins.py
index b0eabaeb..ad0a5b51 100644
--- a/devtools/release_plugins.py
+++ b/devtools/release_plugins.py
@@ -193,8 +193,8 @@ def check_behavior(head: str) -> None:
     """Exercise only committed files, without checkout filters, ignored replacements or release credentials."""
     runner = "devtools/plugin_parity.py"
     reviewed = {
-        runner: "d6dd178061cbb1a33e62c6f106e19bf127d74f668631ea93280108e0327b1485",
-        "tests/fixtures/plugin-parity/cells.json": "4a26c5f8728f4eb9d5901ec28323c515e4958d879fec694e6892d39440947a19",
+        runner: "12a1a549abe03fe85d743ec1faa997b5caf845a9f00903b4ec109787722a7790",
+        "tests/fixtures/plugin-parity/cells.json": "6eebf46880554cf7b89a777948af381a1f2b38e451a8ddf9cb94b9e81df326a0",
     }
     inputs = [*reviewed, "devtools/build_plugins.py", ".github/workflows/gates.yml",
               ".claude-plugin/marketplace.json", "devtools/PLUGIN_VERSION"]
diff --git a/docs/adopt.html b/docs/adopt.html
index 6e6ab4b1..9e72fdbc 100644
--- a/docs/adopt.html
+++ b/docs/adopt.html
@@ -876,6 +876,48 @@ python3 scripts/ontology_admission.py --root . resume --kind phase --target 01</
     <code>.claude/skills/</code> for Claude Code. Routing setup owns its delimited
     block, the import it adds and <code>.devtools/workflow-routing.json</code>.
     The adopting repository owns the remaining instructions and project policy.</p>
+  <p>For Claude Code and Codex, apply also registers a <code>PostToolUse</code> and a
+    <code>Stop</code> observer bound to the companion's digest, and writes the
+    installed skill names to <code>.devtools/workflow-routing/skills.json</code>.
+    Each prompt's context carries a turn token and the
+    <code>prompt.py declare</code> command that records the turn's route.
+    <code>declare</code> reads the session from <code>CLAUDE_CODE_SESSION_ID</code>,
+    or <code>CODEX_THREAD_ID</code> in Codex, and refuses without either. In
+    Codex a skill counts as used when a shell command reads its installed
+    <code>SKILL.md</code>; a Codex <code>read-only</code> turn that runs other
+    shell commands reports <code>unobservable</code>. The directive asks for a
+    declaration in every turn, including a read-only question or a short reply.
+    A Claude Code prompt that starts with <code>/&lt;skill&gt;</code> counts as use
+    of that skill, because Claude Code loads the skill into the prompt without
+    a tool call. Codex's <code>workspace-write</code> sandbox keeps
+    <code>.git</code> read-only, so Codex asks for approval to run
+    <code>declare</code>, which writes the journal. Approve it for the session,
+    or add <code>dev-tools/routing</code> under the Git common directory to the
+    sandbox's writable roots. The
+    observer keeps tool names and installed skill names, never prompt text, in
+    a private journal under the Git common directory. To see each turn's
+    declared route, the skills it used and its verdict, run the command below.
+    Before any prompt hook has run it prints
+    <code>no journal for this worktree</code>. If the observer is missing,
+    turns stay <code>open</code> or <code>unsettled</code>, and doctor names
+    the missing step.</p>
+<pre class="code">"${DVT_PYTHON:-python3}" .devtools/workflow-routing/prompt.py report --last 20</pre>
+  <p>The companion needs Python 3.11 or newer. Each turn's verdict is one of:</p>
+  <div class="table-scroll"><table>
+    <tr><th>Verdict</th><th>Meaning</th></tr>
+    <tr><td><code>routed</code></td><td>The declared skill, or the continued one, is the skill the turn used.</td></tr>
+    <tr><td><code>read-only</code>, <code>clarify</code></td><td>Declared so, and only reads ran.</td></tr>
+    <tr><td><code>lane</code></td><td>Declared <code>none</code>, and no skill was used.</td></tr>
+    <tr><td><code>mismatch</code></td><td>The declared route and the observed use disagree.</td></tr>
+    <tr><td><code>late-route</code></td><td>A tool other than a read ran before the declaration.</td></tr>
+    <tr><td><code>unrouted</code></td><td>The turn never declared a route.</td></tr>
+    <tr><td><code>unobservable</code></td><td>The harness ran something the observer cannot class, such as a Codex shell command.</td></tr>
+    <tr><td><code>gate-skipped</code></td><td>The write guard denied a write in the turn.</td></tr>
+    <tr><td><code>no-delivery</code></td><td>Tools ran in a session that never got a prompt receipt.</td></tr>
+    <tr><td><code>open</code>, <code>unsettled</code></td><td>No Stop yet, or a new prompt arrived before the Stop.</td></tr>
+  </table></div>
+  <p>A follow-up keeps the active skill across a turn that used none, such as a
+    short reply declared <code>none</code> or a read-only question.</p>
   <p>For guard changes and upgrades, select every active delivery explicitly.
     To disable a route or move between plugin and sync, use that client's current setup script
     while it is still installed. Supply the other client's plugin root if it
diff --git a/skills/workflow-routing/SKILL.md b/skills/workflow-routing/SKILL.md
index 3353f4b2..cedf85e7 100644
--- a/skills/workflow-routing/SKILL.md
+++ b/skills/workflow-routing/SKILL.md
@@ -41,6 +41,26 @@ Apply registers one project `UserPromptSubmit` handler per enabled harness and
 installs its portable companion and ownership receipt under
 `.devtools/workflow-routing/`. Keep them with the project hook settings. The
 hook uses `DVT_PYTHON` or `python3` and needs Python 3.11 or newer.
+For Claude Code and Codex it also registers one `PostToolUse` and one `Stop`
+observer, bound to the companion's digest, and writes the installed skill
+names to `skills.json`. In Codex a skill counts as used when a shell command
+reads its installed `SKILL.md`; other shell commands cannot be classed as
+reads, so a Codex `read-only` or `clarify` turn that runs them reports
+`unobservable`. A prompt that starts with `/<skill>` or `$<skill>` for an
+installed skill binds the turn to that skill; in Claude Code a `/<skill>`
+prompt also counts as use, since Claude Code loads the skill without a tool
+call. The directive asks for a declaration in every turn and names the active
+skill as `continue:<skill>` for a follow-up; a turn that used no skill and
+reports `lane`, `read-only` or `clarify` keeps it active. Codex's `workspace-write` sandbox keeps
+`.git` read-only, so Codex asks to approve `declare`. Each prompt's context then carries a turn token and the
+`prompt.py declare` command for its route; `declare` reads the session from
+`CLAUDE_CODE_SESSION_ID`, or `CODEX_THREAD_ID` in Codex, and refuses without
+either. The observer keeps tool names and installed skill names,
+never prompt text, in a private journal under the Git common directory.
+`prompt.py report` prints each turn's verdict, or
+`no journal for this worktree` when no prompt hook has written one. If the
+observer is missing, turns stay `open` or `unsettled`. Doctor names a
+missing, edited or tampered observer.
 After updating the delivered skills, preview and apply again. Resolve reported
 ownership conflicts before changing the installed copies.
 
diff --git a/skills/workflow-routing/scripts/hook_setup.py b/skills/workflow-routing/scripts/hook_setup.py
index da4b7864..33800ab1 100644
--- a/skills/workflow-routing/scripts/hook_setup.py
+++ b/skills/workflow-routing/scripts/hook_setup.py
@@ -56,9 +56,12 @@ def known_startup(client, release, saved):
 
 
 COMPANION = ".devtools/workflow-routing/prompt.py"
+SKILLS_FILE = ".devtools/workflow-routing/skills.json"
 RECEIPT = ".devtools/workflow-routing/hooks.json"
 EVENT = "UserPromptSubmit"
 GUARD = "PreToolUse"
+POST_TOOL = "PostToolUse"
+STOP = "Stop"
 DESTINATIONS = {"codex": ".codex/hooks.json", "claude": ".claude/settings.json"}
 ACTIVATION = {
     "codex": "restart Codex in this checkout, then review and trust the definition in /hooks",
@@ -66,12 +69,15 @@ ACTIVATION = {
 }
 
 
-def group(harness, guard_digest=None):
+def group(harness, guard_digest=None, *, observe_digest=None, matcher=None):
     command = (
         'root=$(git rev-parse --show-toplevel) || exit 0; '
         f'exec "${{DVT_PYTHON:-python3}}" -I -B "$root/{COMPANION}" {harness}'
     )
     handler = {"type": "command", "command": command, "timeout": 2}
+    if observe_digest is not None:
+        handler["command"] = command + f" --observe {observe_digest}"
+        return {"matcher": matcher, "hooks": [handler]} if matcher is not None else {"hooks": [handler]}
     if guard_digest is None:
         return {"hooks": [handler]}
     handler["command"] = command.replace("|| exit 0", "|| exit 1") + f" --guard {guard_digest}"
@@ -79,6 +85,52 @@ def group(harness, guard_digest=None):
     return {"matcher": "apply_patch" if harness == "codex" else "Write|Edit", "hooks": [handler]}
 
 
+def observer_groups(harness, digest):
+    return ({POST_TOOL: group(harness, observe_digest=digest, matcher="*"),
+             STOP: group(harness, observe_digest=digest)} if harness in DESTINATIONS else {})
+
+
+def delivery_skills(root, routes):
+    root, skills, inventory = Path(root).resolve(), set(), None
+    for route in routes.values():
+        parent = route.directory.parent
+        if route.provider:
+            names = [
+                entry.name for entry in (parent.iterdir() if parent.is_dir() else ())
+                if not entry.is_symlink() and entry.is_dir() and (entry / "SKILL.md").is_file()
+            ]
+        else:
+            if inventory is None:
+                path = checked_path(root, ".devtools-receipt.json")
+                if not path.is_file():
+                    raise ValueError(".devtools-receipt.json: missing sync receipt")
+                inventory = document(path.read_bytes(), ".devtools-receipt.json").get("files", {})
+                if not isinstance(inventory, dict):
+                    raise ValueError(".devtools-receipt.json: sync receipt has no file inventory")
+            base = parent.resolve().relative_to(root)
+            names = []
+            for dest, record in inventory.items():
+                if not isinstance(record, dict) or not isinstance(record.get("origin"), str) or not record["origin"]:
+                    continue
+                rel = Path(dest)
+                if rel.is_absolute() or ".." in rel.parts or not rel.is_relative_to(base):
+                    continue
+                parts = rel.relative_to(base).parts
+                if len(parts) != 2 or parts[1] != "SKILL.md":
+                    continue
+                if not re.fullmatch(r"[A-Za-z0-9_.:-]{1,64}", parts[0]):
+                    raise ValueError(f"{SKILLS_FILE}: invalid skill name: {parts[0]!r}")
+                entry = parent / parts[0]
+                if (not entry.is_symlink() and entry.is_dir()
+                        and not (entry / "SKILL.md").is_symlink() and (entry / "SKILL.md").is_file()):
+                    names.append(parts[0])
+        for name in names:
+            if not re.fullmatch(r"[A-Za-z0-9_.:-]{1,64}", name):
+                raise ValueError(f"{SKILLS_FILE}: invalid skill name: {name!r}")
+            skills.add(name)
+    return sorted(skills)
+
+
 def checked_path(root, name):
     path = root / name
     if path.resolve() != path or any(
@@ -138,9 +190,13 @@ def known_group(harness, saved):
 def receipt_state(value):
     if value is None:
         return
-    if (not isinstance(value, dict) or set(value) - {"guards", "startup"} != {"config", "planning_dir", "sha256", "handlers"}
+    if (not isinstance(value, dict)
+            or set(value) - {"guards", "startup", "observers", "skills_sha256"} != {"config", "planning_dir", "sha256", "handlers"}
             or not isinstance(value["config"], dict) or not isinstance(value["planning_dir"], str)
             or not isinstance(value["sha256"], str) or not re.fullmatch("[a-f0-9]{64}", value["sha256"])
+            or ("skills_sha256" in value and (
+                not isinstance(value["skills_sha256"], str) or not re.fullmatch("[a-f0-9]{64}", value["skills_sha256"])
+            ))
             or not isinstance(value["handlers"], dict) or not value["handlers"].keys() <= DESTINATIONS.keys()):
         raise ValueError(f"{RECEIPT}: invalid ownership record")
     # A companion digest alone cannot identify which of two identical
@@ -171,6 +227,11 @@ def receipt_state(value):
     expected = {harness: group(harness, value["sha256"]) for harness in value["handlers"]}
     if value.get("guards", {}) != (expected if value["config"].get("write_guard") is True else {}):
         raise ValueError(f"{RECEIPT}: invalid managed write guard definition")
+    if "observers" in value:
+        expected_obs = {harness: observer_groups(harness, value["sha256"]) for harness in value["handlers"]}
+        allowed_obs = (expected_obs, {"claude": expected_obs["claude"]}) if "claude" in expected_obs else (expected_obs,)
+        if not expected_obs or value["observers"] not in allowed_obs or "skills_sha256" not in value:
+            raise ValueError(f"{RECEIPT}: invalid managed observer definition")
 
 
 def read_receipt(content, exists):
@@ -213,6 +274,8 @@ def reserved_command(harness, event, command):
         return "DVT_READINESS_ROOT" in command or "workflow-routing/scripts/hook_setup.py" in command
     if event == EVENT:
         return known_group(harness, {"hooks": [{"type": "command", "command": command, "timeout": 2}]})
+    if event in (POST_TOOL, STOP):
+        return command.startswith(group(harness, observe_digest="")["hooks"][0]["command"])
     return event == GUARD and command.startswith(group(harness, "")["hooks"][0]["command"])
 
 
@@ -228,7 +291,8 @@ def reconcile(content, exists, harness, before, desired, event):
     commands = (handler.get("command", "") for item in groups for handler in item["hooks"])
     definitions = sum(cmd in reserved or reserved_command(harness, event, cmd) for cmd in commands)
     if len(matches) > 1 or definitions != len(matches) or (not matches and None not in before):
-        raise ValueError(f"{name}: missing, duplicate, unowned or edited managed {event} handler; "
+        label = f"{event} observer" if event in (POST_TOOL, STOP) else event
+        raise ValueError(f"{name}: missing, duplicate, unowned or edited managed {label} handler; "
                          "restore the exact definition from the routing receipt before retrying")
     actual = groups[matches[0]] if matches else None
     if actual == desired:
@@ -247,7 +311,7 @@ def reconcile(content, exists, harness, before, desired, event):
 
 def plan(root, config, routes, original, *, doctor, startup=None):
     """Return ordinary writes plus a transition receipt for interrupted apply."""
-    paths = {name: checked_path(root, name) for name in (RECEIPT, COMPANION)}
+    paths = {name: checked_path(root, name) for name in (RECEIPT, COMPANION, SKILLS_FILE)}
     before = {name: original(path) for name, path in paths.items()}
     receipt, current = read_receipt(before[RECEIPT][0], before[RECEIPT][1] is not None)
     pending = receipt is not None and "previous" in receipt
@@ -273,6 +337,10 @@ def plan(root, config, routes, original, *, doctor, startup=None):
         "sha256": hashlib.sha256(source).hexdigest(),
         "handlers": {harness: group(harness) for harness in routes},
     }
+    skills_bytes = encoded({"version": 1, "skills": delivery_skills(root, routes)}) if routes else None
+    if skills_bytes is not None:
+        desired["skills_sha256"] = hashlib.sha256(skills_bytes).hexdigest()
+        desired["observers"] = {harness: observer_groups(harness, desired["sha256"]) for harness in routes}
     if config.get("write_guard"):
         desired["guards"] = {harness: group(harness, desired["sha256"]) for harness in routes}
     if previous and previous["handlers"] and routes and previous["planning_dir"] != desired["planning_dir"]:
@@ -296,6 +364,10 @@ def plan(root, config, routes, original, *, doctor, startup=None):
     if mode is None and doctor and routes:
         raise ValueError(f"{COMPANION}: companion is missing; rerun routing apply")
     after = {COMPANION: source}
+    if skills_bytes is not None:
+        after[SKILLS_FILE] = skills_bytes
+    elif before[SKILLS_FILE][1] is not None:
+        after[SKILLS_FILE] = before[SKILLS_FILE][0]
     for harness, name in DESTINATIONS.items():
         if harness not in desired["handlers"] and not any(
             state and harness in state["handlers"] for state in options
@@ -309,6 +381,11 @@ def plan(root, config, routes, original, *, doctor, startup=None):
             new = desired.get(key, {}).get(harness)
             if new is not None or any(item is not None for item in old):
                 content = reconcile(content, mode is not None or bool(content), harness, old, new, event)
+        for event in (POST_TOOL, STOP):
+            old = [state.get("observers", {}).get(harness, {}).get(event) if state else None for state in options]
+            new = desired.get("observers", {}).get(harness, {}).get(event)
+            if new is not None or any(item is not None for item in old):
+                content = reconcile(content, mode is not None or bool(content), harness, old, new, event)
         old = [state.get("startup", {}).get("groups", {}).get(harness) if state else None for state in options]
         new = desired.get("startup", {}).get("groups", {}).get(harness)
         if new or any(old):
@@ -424,7 +501,7 @@ def allowed(path, scope):
     return None
 
 
-def effective_handlers(root, client, definitions, session, *, guard):
+def effective_handlers(root, client, definitions, session, *, guard, observer=False):
     """Only the trusted launcher can supply the actual merged, flattened handler set."""
     raw = os.environ.get("DVT_EFFECTIVE_HANDLERS")
     if raw is None and not (root / ".git").is_file():
@@ -435,7 +512,8 @@ def effective_handlers(root, client, definitions, session, *, guard):
             or view.get("session") != session or view.get("definitions") != definitions
             or view.get("fresh", True) is not True or not isinstance(view.get("hooks"), dict)):
         raise ValueError(INHERITED)
-    for event in (START, EVENT, "Stop", GUARD):
+    events = (START, EVENT, POST_TOOL, STOP, GUARD) if observer else (START, EVENT, STOP, GUARD)
+    for event in events:
         seen = view["hooks"].get(event, [])
         if not isinstance(seen, list) or any(not isinstance(item, dict) for item in seen):
             raise ValueError(INHERITED)
@@ -445,7 +523,10 @@ def effective_handlers(root, client, definitions, session, *, guard):
             raise ValueError(INHERITED)
         # The project owns one route and startup, and at most one opted-in guard.
         # Additional capture producers are classified separately by feature doctor.
-        if event != "Stop":
+        if event in (POST_TOOL, STOP):
+            if observer and sum(reserved_command(client, event, h.get("command", "")) for h in seen) != 1:
+                raise ValueError(INHERITED)
+        else:
             count = sum(reserved_command(client, event, h.get("command", "")) for h in seen)
             if count != (1 if event != GUARD else int(guard)):
                 raise ValueError(INHERITED)
@@ -469,14 +550,17 @@ def inspect_handlers(root, client, state, session):
     if disabled:
         raise ValueError(REVIEW)
     if any(reserved_command(client, event, h.get("command", ""))
-           for local in definitions[1:] for event in (START, EVENT, GUARD)
+           for local in definitions[1:] for event in (START, EVENT, GUARD, POST_TOOL, STOP)
            for item in local.get(event, []) for h in item["hooks"]):
         raise ValueError(REVIEW)
+    obs = state.get("observers", {}).get(client, {})
     for event, expected in ((START, startup_group(client)), (EVENT, group(client)),
-                            (GUARD, state.get("guards", {}).get(client))):
+                            (GUARD, state.get("guards", {}).get(client)),
+                            (POST_TOOL, obs.get(POST_TOOL)), (STOP, obs.get(STOP))):
         if expected:
             reconcile(encoded({"hooks": definitions[0]}), True, client, [expected], expected, event)
-    return effective_handlers(root, client, definitions, session, guard=client in state.get("guards", {}))
+    return effective_handlers(root, client, definitions, session, guard=client in state.get("guards", {}),
+                              observer=bool(obs))
 
 
 def readiness(root, release, client, session, *, explicit):
diff --git a/skills/workflow-routing/scripts/prompt.py b/skills/workflow-routing/scripts/prompt.py
index f8fc5ad0..3253979d 100644
--- a/skills/workflow-routing/scripts/prompt.py
+++ b/skills/workflow-routing/scripts/prompt.py
@@ -1,23 +1,43 @@
 # dev-tools write-guard-v1
 # dev-tools routing-providers-v1
-"""Read worktree-bound context and guard supported native write requests."""
+"""Read worktree-bound context, guard native writes, and maintain the turn-route ledger."""
 
+import argparse
+import contextlib
+import fcntl
 import hashlib
 import json
 import os
 from pathlib import Path
 import re
+import secrets
+import shlex
 import signal
 import stat
 import subprocess
 import sys
+import tempfile
+import time
 import tomllib
 
 
 EVENT = "UserPromptSubmit"
 GUARD = "PreToolUse"
+OBSERVE_EVENTS = ("PostToolUse", "Stop")
 TOOLS = {"codex": ("apply_patch",), "claude": ("Write", "Edit")}
 LOCAL = Path(".devtools/workflow-routing")
+SKILLS_FILE = LOCAL / "skills.json"
+ROUTING_CONFIG = Path(".devtools/workflow-routing.json")
+JOURNAL_SUBDIR = Path("dev-tools/routing")
+JOURNAL_NAME = "turns.jsonl"
+LOCK_NAME = "turns.lock"
+MAX_TURNS = 1000
+FIXED_ROUTES = frozenset({"read-only", "clarify", "none"})
+READ_TOOLS = frozenset({
+    "Read", "Grep", "Glob", "LS", "NotebookRead", "WebFetch", "WebSearch",
+    "Skill", "TodoWrite", "ToolSearch", "AskUserQuestion",
+})
+PROVIDERS = {"phase": "dvtp", "milestone": "dvtm"}
 MAX_FILE = 256 * 1024
 MAX_ROADMAP_FILE = 2 * 1024 * 1024
 PHASE_NUMBER = r"\d{1,4}(?:\.\d{1,4}){0,3}"
@@ -646,7 +666,7 @@ def provider_active(root, harness, config):
     return selected.get(bound) is not False
 
 
-def opt_in(root, harness, script, guard=False):
+def opt_in(root, harness, script, guard=False, *, observe=False):
     if script != root / LOCAL / "prompt.py":
         return None
     try:
@@ -676,15 +696,569 @@ def opt_in(root, harness, script, guard=False):
         return None
     digest = hashlib.sha256(bounded_file(root, script)).hexdigest()
     for binding in (receipt.get("current"), receipt.get("previous")):
-        key = "guards" if guard else "handlers"
+        key = "guards" if guard else "observers" if observe else "handlers"
         if (binding and binding["config"] == config and binding["sha256"] == digest
-                and harness in binding["handlers"] and harness in binding.get(key, {})):
+                and harness in binding["handlers"] and isinstance(binding.get(key), dict) and harness in binding[key]):
             planning = Path(binding["planning_dir"])
             if not planning.is_absolute() and ".." not in planning.parts:
                 return config["workflow"], planning
     return None
 
 
+class Refusal(ValueError):
+    """A route declaration was refused."""
+
+
+def worktree_root(cwd=None):
+    return Path(os.fsdecode(git(cwd or Path.cwd(), "rev-parse", "--show-toplevel").rstrip(b"\n"))).resolve()
+
+
+def journal_dir(root):
+    raw = git(root, "rev-parse", "--path-format=absolute", "--git-common-dir").rstrip(b"\n")
+    return Path(os.fsdecode(raw)).resolve() / JOURNAL_SUBDIR
+
+
+def worktree_hash(root):
+    return hashlib.sha256(os.fsencode(Path(root).resolve())).hexdigest()[:16]
+
+
+def session_hash(session_id):
+    return hashlib.sha256(session_id.encode("utf-8")).hexdigest()[:16] if isinstance(session_id, str) and session_id else None
+
+
+def directive(token, active=None, explicit=None, gate=None, root=None):
+    if explicit:
+        route = explicit
+    elif active:
+        route = f"continue:{active} (default for follow-up; or <skill|read-only|clarify|none>)"
+    else:
+        route = "<skill|continue:skill|read-only|clarify|none>"
+    python = '"${DVT_PYTHON:-python3}"'
+    if root is not None:
+        try:
+            launcher = Path(root).resolve() / ".devtools/bin/dvt-python"
+            info = launcher.lstat()
+            if (launcher.resolve() == launcher and stat.S_ISREG(info.st_mode)
+                    and bool(info.st_mode & 0o111) and os.access(launcher, os.X_OK)):
+                python = ".devtools/bin/dvt-python"
+        except TimeoutError:
+            raise
+        except (OSError, RuntimeError):
+            pass
+    return (f"Declare the route in every turn, including a read-only question or a short reply, "
+            f"before any tool other than a read. Run: {python} .devtools/workflow-routing/prompt.py "
+            f"declare --token {token} --route {route}. Gate: {gate or 'unknown'}. Routing grants no approval.")
+
+
+def sanitize_tool(name):
+    return (name if isinstance(name, str) and 1 <= len(name) <= 64
+            and all(c.isascii() and (c.isalnum() or c in "_.:-") for c in name) else "other")
+
+
+def _read_json(root, relative):
+    try:
+        raw = bounded_file(root, relative)
+        return raw, json.loads(raw, object_pairs_hook=unique_object)
+    except TimeoutError:
+        raise
+    except (OSError, ValueError, RecursionError):
+        return None, None
+
+
+def installed_skills(root):
+    root = Path(root).resolve()
+    _, config = _read_json(root, ROUTING_CONFIG)
+    _, receipt = _read_json(root, LOCAL / "hooks.json")
+    try:
+        digest = hashlib.sha256(bounded_file(root, LOCAL / "prompt.py")).hexdigest()
+    except TimeoutError:
+        raise
+    except (OSError, ValueError):
+        return set()
+    if (not isinstance(config, dict) or not isinstance(receipt, dict)
+            or type(receipt.get("version")) is not int or receipt["version"] != 1
+            or not isinstance(receipt.get("current"), dict)):
+        return set()
+    expected = {
+        sha for binding in (receipt.get("current"), receipt.get("previous"))
+        if isinstance(binding, dict) and binding.get("config") == config and binding.get("sha256") == digest
+        and isinstance(sha := binding.get("skills_sha256"), str)
+        and len(sha) == 64 and all(c in "0123456789abcdef" for c in sha)
+    }
+    if not expected:
+        return set()
+    raw, data = _read_json(root, SKILLS_FILE)
+    if (raw is None or hashlib.sha256(raw).hexdigest() not in expected
+            or not isinstance(data, dict) or set(data) != {"version", "skills"}
+            or type(data["version"]) is not int or data["version"] != 1
+            or not isinstance(data["skills"], list)
+            or not all(sanitize_tool(name) == name for name in data["skills"])):
+        return set()
+    return set(data["skills"])
+
+
+def _match_skill(root, harness, raw_skill):
+    if not isinstance(raw_skill, str) or not raw_skill:
+        return None
+    root = Path(root).resolve()
+    skills = installed_skills(root)
+    if raw_skill in skills:
+        return raw_skill
+    prefix, sep, suffix = raw_skill.partition(":")
+    if sep and suffix in skills:
+        _, cfg = _read_json(root, ROUTING_CONFIG)
+        providers = cfg.get("providers") if isinstance(cfg, dict) and isinstance(cfg.get("providers"), dict) else {}
+        if (isinstance(cfg, dict) and isinstance(cfg.get("delivery"), dict)
+                and cfg["delivery"].get(harness) == "plugin"
+                and prefix == (providers.get(harness) or PROVIDERS.get(cfg.get("workflow")))):
+            return suffix
+    return None
+
+
+def resolve_skill(root, harness, raw_skill):
+    return _match_skill(root, harness, raw_skill) or "other"
+
+
+def _explicit_skill(root, harness, prompt):
+    if not isinstance(prompt, str):
+        return None
+    words = prompt.split(None, 1)
+    if not words or words[0][:1] not in ("/", "$"):
+        return None
+    return _match_skill(root, harness, words[0][1:])
+
+
+READERS = frozenset({"cat", "head", "tail", "sed", "nl", "less", "more", "bat"})
+SHELLS = frozenset({"bash", "sh", "zsh"})
+
+
+def _split_simple(command):
+    lex = shlex.shlex(command, posix=True, punctuation_chars=True)
+    lex.whitespace_split = True
+    commands, current = [], []
+    for tok in list(lex):
+        if tok and all(ch in ";|&()" for ch in tok):
+            if current:
+                commands.append(("cmd", current))
+                current = []
+            for ch in tok:
+                if ch in "()":
+                    commands.append((ch, None))
+        else:
+            current.append(tok)
+    if current:
+        commands.append(("cmd", current))
+    return commands
+
+
+def _codex_skill_command(root, command, cwd=None, _depth=0):
+    root = Path(root).resolve()
+    cur = Path(cwd) if isinstance(cwd, (str, Path)) and str(cwd) else root
+    try:
+        items = _split_simple(command)
+    except ValueError:
+        return None
+    skills, stack = None, []
+    for kind, tokens in items:
+        if kind == "(":
+            stack.append(cur)
+            continue
+        if kind == ")":
+            cur = stack.pop() if stack else cur
+            continue
+        args, skip = [], False
+        for tok in tokens:
+            if skip:
+                skip = False
+            elif tok and all(ch in "<>|&" for ch in tok):
+                skip = tok != "<"
+            else:
+                args.append(tok)
+        while args and "=" in args[0] and args[0].split("=", 1)[0].isidentifier():
+            args.pop(0)
+        if not args:
+            continue
+        prog, rest = Path(args[0]).name, args[1:]
+        if prog == "cd":
+            target = next((a for a in rest if a not in ("-L", "-P", "--")), None)
+            try:
+                if target is None:
+                    cur = Path.home()
+                elif target != "-" and "\x00" not in target:
+                    cur = cur / (Path(target).expanduser() if target.startswith("~") else Path(target))
+            except (OSError, ValueError, RuntimeError):
+                pass
+            continue
+        if _depth == 0 and prog in SHELLS:
+            script = (rest[1] if len(rest) >= 2 and rest[0] in ("-c", "-lc", "-cl")
+                      else rest[2] if len(rest) >= 3 and rest[0] == "-l" and rest[1] == "-c" else None)
+            if script is not None and (found := _codex_skill_command(root, script, cur, _depth=1)) is not None:
+                return found
+            continue
+        if prog not in READERS:
+            continue
+        if prog == "sed" and any(
+            a == "--in-place" or a.startswith("--in-place=")
+            or (a.startswith("-") and not a.startswith(("--", "-e", "-f")) and "i" in a[1:])
+            for a in (rest[:rest.index("--")] if "--" in rest else rest)
+        ):
+            continue
+        for arg in rest:
+            if not arg or "\x00" in arg or arg.endswith("/"):
+                continue
+            try:
+                raw = Path(arg).expanduser() if arg.startswith("~/") else Path(arg)
+                path = (cur / raw).resolve()
+                if path.name != "SKILL.md" or path.parent.parent.name != "skills":
+                    continue
+                if path.is_relative_to(root) and path.parent.parent != root / ".agents/skills":
+                    continue
+                if not stat.S_ISREG(path.stat().st_mode):
+                    continue
+            except (OSError, ValueError, RuntimeError):
+                continue
+            if skills is None:
+                skills = installed_skills(root)
+            if path.parent.name in skills:
+                return path.parent.name
+    return None
+
+
+def _open_private(path, flags):
+    if path.is_symlink():
+        raise ValueError("journal path is a symlink")
+    fd = os.open(path, flags | getattr(os, "O_NOFOLLOW", 0), 0o600)
+    os.fchmod(fd, 0o600)
+    return fd
+
+
+@contextlib.contextmanager
+def _journal_lock(folder):
+    folder.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
+    folder.mkdir(mode=0o700, exist_ok=True)
+    if folder.is_symlink() or not folder.is_dir():
+        raise ValueError("journal directory is not a regular directory")
+    os.chmod(folder, 0o700)
+    fd = _open_private(folder / LOCK_NAME, os.O_CREAT | os.O_RDWR)
+    try:
+        fcntl.flock(fd, fcntl.LOCK_EX)
+        yield folder / JOURNAL_NAME
+    finally:
+        fcntl.flock(fd, fcntl.LOCK_UN)
+        os.close(fd)
+
+
+def _parse_journal(path):
+    if path.parent.is_symlink() or path.is_symlink() or not path.is_file():
+        raise ValueError("journal is not a regular file")
+    rows = []
+    for line in path.read_text(encoding="utf-8").splitlines():
+        if line.strip():
+            row = json.loads(line, object_pairs_hook=unique_object)
+            if (not isinstance(row, dict) or type(row.get("v")) is not int
+                    or row["v"] != 1 or not isinstance(row.get("kind"), str)):
+                raise ValueError("corrupt journal row")
+            rows.append(row)
+    return rows
+
+
+def _write_rows(journal_path, rows, *, append):
+    encode = lambda r: (json.dumps(r, separators=(",", ":"), ensure_ascii=True) + "\n").encode("utf-8")
+    if append:
+        with os.fdopen(_open_private(journal_path, os.O_CREAT | os.O_WRONLY | os.O_APPEND), "ab") as out:
+            out.write(encode(rows[0]))
+            out.flush()
+        return
+    fd, tmp_name = tempfile.mkstemp(prefix=".turns.", dir=journal_path.parent)
+    try:
+        os.fchmod(fd, 0o600)
+        with os.fdopen(fd, "wb") as out:
+            out.writelines(encode(row) for row in rows)
+            out.flush()
+            os.fsync(out.fileno())
+        os.replace(tmp_name, journal_path)
+    finally:
+        Path(tmp_name).unlink(missing_ok=True)
+
+
+def _compact_rows(rows, wt, limit=MAX_TURNS):
+    indices = [i for i, r in enumerate(rows) if r.get("kind") == "receipt" and r.get("worktree") == wt]
+    if len(indices) <= limit:
+        return None
+    cutoff, dropped, kept, state = indices[-limit], {rows[i].get("turn") for i in indices[:-limit]}, [], {}
+    for i, row in enumerate(rows):
+        if "worktree" in row and row["worktree"] != wt:
+            kept.append(row)
+            continue
+        kind, sess = row["kind"], row.get("session")
+        if kind == "receipt":
+            state[sess] = "dropped" if i < cutoff else "kept"
+            if i >= cutoff:
+                kept.append(row)
+        elif kind == "declare" and row.get("turn") not in dropped:
+            kept.append(row)
+        elif kind != "declare":
+            if state.get(sess) != "dropped":
+                kept.append(row)
+    return kept
+
+
+def verdict(turn):
+    if not turn.get("has_receipt"):
+        return "no-delivery"
+    if not turn.get("stopped"):
+        return "unsettled" if turn.get("superseded") else "open"
+    if turn.get("guard_denied"):
+        return "gate-skipped"
+    declared, codex = turn.get("declared"), turn.get("harness") == "codex"
+    tools, used, at = turn.get("tools") or [], turn.get("used") or [], turn.get("declared_at_index")
+    opaque = ("Bash", "other") if codex else ()
+    if declared is not None and at is not None and any(
+            t not in READ_TOOLS and t not in opaque for t in tools[:at]):
+        return "late-route"
+    if declared is None:
+        return "unrouted"
+    if turn.get("explicit") and declared != turn["explicit"]:
+        return "mismatch"
+    pre_opaque = bool(opaque and at is not None and any(t in opaque for t in tools[:at]))
+    if declared in ("read-only", "clarify"):
+        non_read = [t for i, t in enumerate(tools) if t not in READ_TOOLS and not (i == at and t == "Bash")]
+        if used or any(t not in opaque for t in non_read):
+            return "mismatch"
+        return "unobservable" if non_read else declared
+    if declared == "none":
+        return "mismatch" if used else ("unobservable" if pre_opaque else "lane")
+    has_other = codex and "other" in tools
+    if declared.startswith("continue:"):
+        target = declared.removeprefix("continue:")
+        if any(s != target for s in used):
+            return "mismatch"
+        ok = bool(target and (target in used or turn.get("previous") == target))
+        if ok:
+            return "unobservable" if pre_opaque else "routed"
+        return "unobservable" if target and not used and has_other else "mismatch"
+    ok = declared in used and all(s == declared for s in used)
+    if ok:
+        return "unobservable" if pre_opaque else "routed"
+    return "unobservable" if not used and has_other else "mismatch"
+
+
+def _active_skill(turn):
+    if turn["used"]:
+        return turn["used"][-1]
+    if not turn.get("stopped"):
+        return None
+    v = verdict(turn)
+    d = turn.get("declared")
+    if isinstance(d, str) and d.startswith("continue:") and v == "routed":
+        return d.removeprefix("continue:")
+    if v in ("lane", "read-only", "clarify"):
+        return turn.get("previous")
+    return None
+
+
+def load_turns(rows, wt):
+    turns, by_token, open_sess = [], {}, {}
+
+    def make(row, has_r, prev=None):
+        harness = row.get("harness", "claude")
+        invoked = row.get("invoked") if has_r and harness == "claude" else None
+        used = [invoked] if isinstance(invoked, str) and invoked and invoked != "other" else []
+        return {
+            "turn": row.get("turn") if has_r else None, "session": row.get("session"),
+            "harness": harness, "worktree": row.get("worktree", wt),
+            "ordinal": row.get("ordinal") if has_r else None, "workflow": row.get("workflow") if has_r else None,
+            "phase": row.get("phase") if has_r else None, "gate": row.get("gate") if has_r else None,
+            "previous": row["previous"] if has_r and "previous" in row else prev,
+            "explicit": row.get("explicit") if has_r else None, "has_receipt": has_r, "declared": None,
+            "declared_at_index": None, "tools": [], "used": used, "guard_denied": False, "stopped": False,
+            "superseded": False,
+        }
+
+    for row in rows:
+        if "worktree" in row and row["worktree"] != wt:
+            continue
+        kind, sess = row["kind"], row.get("session")
+        if kind == "receipt":
+            prev_active = None
+            if (prev := open_sess.get(sess)) is not None:
+                prev["superseded"] = prev["superseded"] or (prev["has_receipt"] and not prev["stopped"])
+                prev_active = _active_skill(prev)
+            turn = make(row, True, prev_active)
+            turns.append(turn)
+            if turn["turn"]:
+                by_token[turn["turn"]] = turn
+            open_sess[sess] = turn
+        elif kind == "declare":
+            if (turn := by_token.get(row.get("turn"))) is not None and turn["declared"] is None:
+                turn["declared"], turn["declared_at_index"] = row.get("route"), len(turn["tools"])
+        elif kind in ("tool", "guard", "stop"):
+            if (turn := open_sess.get(sess)) is None:
+                turn = make(row, False)
+                turns.append(turn)
+                open_sess[sess] = turn
+            if kind == "tool":
+                tool, skill = row.get("tool", "other"), row.get("skill")
+                turn["tools"].append(tool)
+                if tool == "Skill" and isinstance(skill, str) and skill != "other" and skill not in turn["used"]:
+                    turn["used"].append(skill)
+            elif kind == "guard":
+                turn["guard_denied"] = turn["guard_denied"] or row.get("denied") is True
+            else:
+                turn["stopped"] = True
+    return turns
+
+
+def _record_receipt(root, harness, event, *, workflow="unknown", phase="unknown", gate="unknown"):
+    sess = session_hash(event.get("session_id") if isinstance(event, dict) else None)
+    if sess is None:
+        return None, None, None
+    root, wt = Path(root).resolve(), worktree_hash(root)
+    prompt_text = event.get("prompt") if isinstance(event, dict) else None
+    explicit = _explicit_skill(root, harness, prompt_text)
+    invoked = explicit if harness == "claude" and explicit is not None and prompt_text.lstrip().startswith("/") else None
+    with _journal_lock(journal_dir(root)) as journal_path:
+        rows = _parse_journal(journal_path) if journal_path.exists() else []
+        sess_turns = [t for t in load_turns(rows, wt) if t["session"] == sess]
+        used_tokens = {r.get("turn") for r in rows if r.get("kind") == "receipt"}
+        token = secrets.token_hex(8)
+        while token in used_tokens:
+            token = secrets.token_hex(8)
+        previous = _active_skill(sess_turns[-1]) if sess_turns else None
+        row = {"v": 1, "kind": "receipt", "turn": token, "session": sess, "harness": harness, "worktree": wt,
+               "ordinal": sum(1 for t in sess_turns if t["has_receipt"]) + 1, "workflow": workflow, "phase": phase,
+               "gate": gate, "previous": previous, "at": int(time.time())}
+        if explicit is not None:
+            row["explicit"] = explicit
+        if invoked is not None:
+            row["invoked"] = invoked
+        rows.append(row)
+        compacted = _compact_rows(rows, wt)
+        _write_rows(journal_path, compacted if compacted is not None else [row], append=compacted is None)
+    return token, previous, explicit
+
+
+def receipt(root, harness, event, *, workflow="unknown", phase="unknown", gate="unknown"):
+    return _record_receipt(root, harness, event, workflow=workflow, phase=phase, gate=gate)[0]
+
+
+def _append_event(root, row):
+    with _journal_lock(journal_dir(Path(root).resolve())) as journal_path:
+        _write_rows(journal_path, [row], append=True)
+    return True
+
+
+def record_observe(root, harness, event):
+    sess = session_hash(event.get("session_id") if isinstance(event, dict) else None)
+    name = event.get("hook_event_name") if isinstance(event, dict) else None
+    if sess is None or name not in OBSERVE_EVENTS:
+        return False
+    row = {"v": 1, "kind": "tool" if name == "PostToolUse" else "stop", "session": sess,
+           "harness": harness, "worktree": worktree_hash(root), "at": int(time.time())}
+    if name == "PostToolUse":
+        tool_name = event.get("tool_name")
+        row["tool"] = "other" if harness == "codex" and tool_name == "skills.read" else sanitize_tool(tool_name)
+        inputs = event.get("tool_input")
+        if row["tool"] == "Skill":
+            row["skill"] = resolve_skill(root, harness, inputs.get("skill") if isinstance(inputs, dict) else None)
+        elif (harness == "codex" and row["tool"] == "Bash"
+              and isinstance(inputs, dict) and isinstance(inputs.get("command"), str)):
+            if (skill := _codex_skill_command(root, inputs["command"], event.get("cwd"))) is not None:
+                row["tool"], row["skill"] = "Skill", skill
+    return _append_event(root, row)
+
+
+def record_guard(root, harness, event, *, denied=True):
+    sess = session_hash(event.get("session_id") if isinstance(event, dict) else None)
+    return False if sess is None else _append_event(root, {
+        "v": 1, "kind": "guard", "session": sess, "harness": harness,
+        "worktree": worktree_hash(root), "denied": bool(denied), "at": int(time.time()),
+    })
+
+
+def _normalize_route(root, harness, route_value):
+    if not isinstance(route_value, str):
+        return None
+    if route_value in FIXED_ROUTES:
+        return route_value
+    if route_value.startswith("continue:"):
+        skill = _match_skill(root, harness, route_value.removeprefix("continue:"))
+        return f"continue:{skill}" if skill is not None else None
+    return _match_skill(root, harness, route_value)
+
+
+def declare(root, token, route_value):
+    root = Path(root).resolve()
+    if not (isinstance(token, str) and len(token) == 16 and all(c in "0123456789abcdef" for c in token)):
+        raise Refusal("unknown token")
+    if not isinstance(route_value, str):
+        raise Refusal(f"route outside installed vocabulary: {route_value}")
+    folder = journal_dir(root)
+    if not (folder / JOURNAL_NAME).exists():
+        raise Refusal("unknown token")
+    with _journal_lock(folder) as locked_path:
+        if not locked_path.exists():
+            raise Refusal("unknown token")
+        matches = [t for t in load_turns(_parse_journal(locked_path), worktree_hash(root)) if t["turn"] == token]
+        if len(matches) != 1:
+            raise Refusal("unknown token")
+        turn = matches[0]
+        env_var = {"codex": "CODEX_THREAD_ID", "claude": "CLAUDE_CODE_SESSION_ID"}.get(turn["harness"])
+        sess = session_hash(os.environ.get(env_var)) if env_var else None
+        if sess is None:
+            raise Refusal("missing session")
+        if turn["session"] != sess:
+            raise Refusal("token belongs to another session")
+        normalized = _normalize_route(root, turn["harness"], route_value)
+        if normalized is None:
+            raise Refusal(f"route outside installed vocabulary: {route_value}")
+        for flag, reason in ((turn["stopped"], "turn is already settled"), (turn["superseded"], "turn is superseded"),
+                             (turn["declared"] is not None, "turn already has a declaration"),
+                             (bool(turn.get("explicit")) and normalized != turn["explicit"], "route conflicts with explicit skill request")):
+            if flag:
+                raise Refusal(reason)
+        _write_rows(locked_path, [{"v": 1, "kind": "declare", "turn": token, "route": normalized, "at": int(time.time())}], append=True)
+
+
+def report(root, *, last=None, fmt="text"):
+    if last is not None and last <= 0:
+        raise ValueError("--last must be a positive integer")
+    journal_path = journal_dir(Path(root).resolve()) / JOURNAL_NAME
+    turns = ([] if not journal_path.exists() and not journal_path.is_symlink()
+             else load_turns(_parse_journal(journal_path), worktree_hash(root)))
+    if not turns:
+        return json.dumps({"turns": []}) if fmt == "json" else "no journal for this worktree"
+    summary = [{"turn": t["turn"], "harness": t["harness"], "ordinal": t["ordinal"], "workflow": t["workflow"],
+                "phase": t["phase"], "gate": t["gate"], "declared": t["declared"], "used": list(t["used"]),
+                "tools": list(t["tools"]), "verdict": verdict(t)} for t in (turns[-last:] if last else turns)]
+    if fmt == "json":
+        return json.dumps({"turns": summary})
+    return "\n".join(f"{r['harness']} declared={r['declared'] or '-'} used={','.join(r['used']) or '-'} "
+                     f"tools={','.join(r['tools']) or '-'} verdict={r['verdict']}" for r in summary)
+
+
+def route_cli(argv):
+    parser = argparse.ArgumentParser(description=__doc__)
+    sub = parser.add_subparsers(dest="command", required=True)
+    dec = sub.add_parser("declare", allow_abbrev=False)
+    dec.add_argument("--token", required=True)
+    dec.add_argument("--route", required=True)
+    rep = sub.add_parser("report", allow_abbrev=False)
+    rep.add_argument("--last", type=int, default=None)
+    rep.add_argument("--format", choices=("text", "json"), default="text")
+    args = parser.parse_args(argv)
+    try:
+        root = worktree_root()
+        if args.command == "declare":
+            declare(root, args.token, args.route)
+        else:
+            print(report(root, last=args.last, fmt=args.format))
+        return 0
+    except (Refusal, ValueError, OSError, UnicodeError, RecursionError, subprocess.SubprocessError) as error:
+        print(f"route: {error}", file=sys.stderr)
+        return 2
+
+
 def event_root(event, script, name=EVENT):
     if (not isinstance(event, dict) or event.get("hook_event_name") != name
             or not isinstance(event.get("cwd"), str)
@@ -699,10 +1273,10 @@ def event_root(event, script, name=EVENT):
 
 def context(event, harness, script):
     root = event_root(event, script)
-    binding = opt_in(root, harness, script) if root else None
-    if binding is None:
+    found = opt_in(root, harness, script) if root else None
+    if found is None:
         return None
-    workflow, planning = binding
+    workflow, planning = found
     head = None
     try:
         if workflow == "milestone":
@@ -722,6 +1296,18 @@ def context(event, harness, script):
             "phase": phase, "gate": gate}
     if record:
         data["milestone"], data["revision"] = record
+    if isinstance(event.get("session_id"), str) and event["session_id"]:
+        token = active = explicit = None
+        try:
+            if opt_in(root, harness, script, observe=True):
+                token, active, explicit = _record_receipt(root, harness, event, workflow=workflow, phase=phase, gate=gate)
+        except LOOKUP_ERRORS:
+            token = None
+        if token:
+            candidate = dict(data, turn=token, route=directive(token, active, explicit, gate, root))
+            probe = {"hookSpecificOutput": {"hookEventName": EVENT, "additionalContext": json.dumps(candidate)}}
+            if len(json.dumps(probe).encode()) + 1 <= 2048:
+                data = candidate
     output = {"hookEventName": EVENT, "additionalContext": json.dumps(data)}
     envelope = {"hookSpecificOutput": output}
     if completion:
@@ -731,6 +1317,14 @@ def context(event, harness, script):
     return envelope
 
 
+def observe(event, harness, script):
+    name = event.get("hook_event_name") if harness in TOOLS and isinstance(event, dict) else None
+    root = event_root(event, script, name) if name in OBSERVE_EVENTS else None
+    if root and opt_in(root, harness, script, observe=True):
+        record_observe(root, harness, event)
+    return None
+
+
 def commit_file(root, revision, path):
     """Read bounded regular blob bytes from a Git revision."""
     entry = git(root, "ls-tree", "-z", revision, "--", f":(literal){path.as_posix()}")
@@ -969,10 +1563,10 @@ def write_guard(event, harness, script):
     if not isinstance(event, dict) or event.get("tool_name") not in TOOLS[harness]:
         return None
     root = event_root(event, script, GUARD)
-    binding = opt_in(root, harness, script, guard=True) if root else None
-    if binding is None:
+    found = opt_in(root, harness, script, guard=True) if root else None
+    if found is None:
         return None
-    workflow, planning = binding
+    workflow, planning = found
     try:
         head = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
     except subprocess.CalledProcessError:
@@ -1003,6 +1597,12 @@ def write_guard(event, harness, script):
             return None
     except LOOKUP_ERRORS:
         reason = "cannot verify every write destination while " + reason
+    if isinstance(event.get("session_id"), str) and event["session_id"]:
+        try:
+            if opt_in(root, harness, script, observe=True):
+                record_guard(root, harness, event, denied=True)
+        except LOOKUP_ERRORS:
+            pass
     return {"hookSpecificOutput": {"hookEventName": GUARD, "permissionDecision": "deny",
                                    "permissionDecisionReason": "dev-tools: " + reason}}
 
@@ -1014,16 +1614,25 @@ def timeout(_signal, _frame):
     raise TimeoutError
 
 
-def main():
-    if len(sys.argv) not in (2, 4) or sys.argv[1] not in TOOLS:
+def main(argv=None):
+    args = sys.argv[1:] if argv is None else list(argv)
+    if args and args[0] in ("declare", "report"):
+        return route_cli(args)
+    if len(args) not in (1, 3) or args[0] not in TOOLS:
         return 1
-    guarding = len(sys.argv) == 4
+    mode = args[1] if len(args) == 3 else None
+    if mode not in (None, "--guard", "--observe"):
+        return 1
+    guarding = mode == "--guard"
+    observing = mode == "--observe"
     script = Path(__file__).resolve()
     signal.signal(signal.SIGALRM, timeout)
     signal.setitimer(signal.ITIMER_REAL, 1.75)
     try:
-        if guarding and (sys.argv[2] != "--guard" or hashlib.sha256(script.read_bytes()).hexdigest() != sys.argv[3]):
-            raise ValueError("guard definition does not match companion")
+        if mode is not None and hashlib.sha256(script.read_bytes()).hexdigest() != args[2]:
+            if guarding:
+                raise ValueError("guard definition does not match companion")
+            return 0
         raw = sys.stdin.buffer.read(1024 * 1024 + 1)
         if len(raw) > 1024 * 1024:
             if guarding:
@@ -1031,8 +1640,8 @@ def main():
             return int(guarding)
         event = json.loads(raw, object_pairs_hook=unique_object)
         # The dedicated command cannot be mistaken for the prompt handler.
-        callback = write_guard if guarding else context
-        result = callback(event, sys.argv[1], script)
+        callback = write_guard if guarding else observe if observing else context
+        result = callback(event, args[0], script)
         if result is not None:
             print(json.dumps(result))
         return 0
diff --git a/skills/workflow-routing/scripts/setup.py b/skills/workflow-routing/scripts/setup.py
index c74fde65..cfec035e 100644
--- a/skills/workflow-routing/scripts/setup.py
+++ b/skills/workflow-routing/scripts/setup.py
@@ -1389,7 +1389,7 @@ def configure(root, args):
     hooks = routing_hooks()
     inputs = {} if args.action == "apply" or args.readiness else None
     if inputs is not None:
-        remember_inputs(inputs, root, [hooks["RECEIPT"], hooks["COMPANION"], POLICY,
+        remember_inputs(inputs, root, [hooks["RECEIPT"], hooks["COMPANION"], hooks["SKILLS_FILE"], POLICY,
                                        ".devtools.toml", ".devtools-receipt.json",
                                        ".devtools/phase_tool.settings.json", ".devtools/review_tool.settings.json"])
     previous, state = saved_route(root, editing=args.action != "doctor", replacing=bool(args.replace_provider))
@@ -1436,7 +1436,11 @@ def configure(root, args):
             name, _ = changed[0]
             raise Conflict(f"routing setup needs reconciliation in {name}; rerun preview and apply")
         for harness, route in routes.items():
-            events = "UserPromptSubmit and PreToolUse" if config.get(WRITE_GUARD) else "UserPromptSubmit"
+            parts = ["UserPromptSubmit"]
+            if config.get(WRITE_GUARD):
+                parts.append("PreToolUse")
+            parts.append("PostToolUse and Stop observer")
+            events = " and ".join(parts) if len(parts) <= 2 else ", ".join(parts[:-1]) + " and " + parts[-1]
             print(f"{harness}: policy {route.policy.relative_to(root)}; {events} configured, "
                   f"execution and trust unverified. To activate, {hooks['ACTIVATION'][harness]}.")
         state = "configured" if routes else "disabled for both harnesses"
diff --git a/tests/fixtures/plugin-parity/cells.json b/tests/fixtures/plugin-parity/cells.json
index 0a430511..44bcacd6 100644
--- a/tests/fixtures/plugin-parity/cells.json
+++ b/tests/fixtures/plugin-parity/cells.json
@@ -641,8 +641,8 @@
       "dvtm": "ce7462ab7da40cfbe4ed4cdfe882b7c523ccd36f9a8ec432445dd4b78cc4225d"
     },
     "skills/workflow-routing/SKILL.md": {
-      "dvtp": "dd2f1fa4eb00fed3c8d9f022ed00d6022a9a089364c1856a9833946fa3cd9b9e",
-      "dvtm": "991bef3dec94986b0c3701e30c4def89857f12a21a8d947cf0218a49c8313197"
+      "dvtp": "5c2918a220490f91b5b873bd31d8b61b1323df62a43707826835372823e752d4",
+      "dvtm": "8e309e32bc3d6ad63096a45c5082410a9c61e51df87ece5670def00897dc8038"
     },
     "skills/commit-checks/references/feature-inventory.json": "8b27875f16a1c619d85790611e8821631f0819e6f25c3a2f13c7eed2c0679ca7"
   },
@@ -665,7 +665,9 @@
         ],
         [
           [
+            "PostToolUse",
             "SessionStart",
+            "Stop",
             "UserPromptSubmit"
           ],
           "Review release choices and installed units with feature choices preview.",
diff --git a/tests/test_consumer_startup.py b/tests/test_consumer_startup.py
index 618c5b6e..2bbe1432 100644
--- a/tests/test_consumer_startup.py
+++ b/tests/test_consumer_startup.py
@@ -251,7 +251,8 @@ def test_t1_setup_scope(w, provider, workflow, client):
     setup(w, "apply", *approved)
     settings = read(w.root / FILES[client])
     assert settings["other"] == "private-marker"
-    assert set(settings["hooks"]) == {"UserPromptSubmit", "SessionStart", "PreToolUse"}
+    observer = {"PostToolUse", "Stop"} if client == "claude" else set()
+    assert set(settings["hooks"]) == {"UserPromptSubmit", "SessionStart", "PreToolUse"} | observer
     assert len(settings["hooks"]["SessionStart"]) == 2 and settings["hooks"]["SessionStart"][0] == CUSTOM
     assert read(w.root / RECEIPT)["current"]["startup"]["target"] == "main"
     event(w, "permission")
@@ -509,7 +510,7 @@ def linked_checkout(w):
     names = [FILES[w.client]] + ([".claude/settings.local.json"] if w.client == "claude" else [])
     definitions = [read(linked / name)["hooks"] for name in names]
     hooks = {event: [handler for obj in definitions for group in obj.get(event, [])
-                     for handler in group["hooks"]] for event in ("SessionStart", "UserPromptSubmit", "Stop")}
+                     for handler in group["hooks"]] for event in ("SessionStart", "UserPromptSubmit", "PostToolUse", "Stop")}
     return dict(version=1, session=SESSION, checkout=str(linked), harness=w.client,
                 definitions=definitions, hooks=hooks)
 
@@ -535,7 +536,8 @@ def test_t6_effective_producers(w, provider, workflow, client):
                        ("fresh", False), ("definitions", []), ("hooks", {})):
         w.env["DVT_EFFECTIVE_HANDLERS"] = json.dumps(dict(view, **{key: value}))
         event(w, "inspect effective")
-    view["hooks"]["Stop"] *= 2
+    # Duplicate the capture producer, not the routing observer, which must stay single.
+    view["hooks"]["Stop"] += [h for h in view["hooks"]["Stop"] if "--observe" not in h.get("command", "")]
     w.env["DVT_EFFECTIVE_HANDLERS"] = json.dumps(view)
     event(w, "capture")
 
diff --git a/tests/test_workflow_routing_hooks.py b/tests/test_workflow_routing_hooks.py
index 56aadabc..060752dd 100644
--- a/tests/test_workflow_routing_hooks.py
+++ b/tests/test_workflow_routing_hooks.py
@@ -142,7 +142,9 @@ def test_b2_preserves_existing_and_disabled_handlers(project, install):
     for harness, path in FILES.items():
         current = json.loads((project / path).read_bytes())
         assert current["hooks"][EVENT][0] == initial["hooks"][EVENT][0]
-        assert current["hooks"]["Stop"] == initial["hooks"]["Stop"]
+        # Each harness keeps the existing Stop handler first and gains the turn observer.
+        assert current["hooks"]["Stop"][:1] == initial["hooks"]["Stop"]
+        assert len(current["hooks"]["Stop"]) == 2
         assert current["extra"] == initial["extra"]
         command(project, harness)
     codex = (project / FILES["codex"]).read_bytes()
diff --git a/tests/test_workflow_routing_setup.py b/tests/test_workflow_routing_setup.py
index 7c716110..028cab1f 100644
--- a/tests/test_workflow_routing_setup.py
+++ b/tests/test_workflow_routing_setup.py
@@ -1,4 +1,5 @@
 """Owner-approved offline corpus for workflow routing setup."""
+import hashlib
 import json
 import os
 import runpy
@@ -40,9 +41,12 @@ def write(root, relative, value):
 
 def snapshot(root):
     files = {}
-    for path in root.rglob("*"):
-        if ".git" in path.relative_to(root).parts:
-            continue
+    # Prune .git before descending: background git gc can remove object folders mid-walk.
+    paths = []
+    for folder, dirs, names in os.walk(root, followlinks=True):  # as rglob did
+        dirs[:] = sorted(d for d in dirs if d != ".git")
+        paths.extend(Path(folder) / name for name in (*dirs, *names) if name != ".git")
+    for path in paths:
         if path.is_symlink():
             files[path.relative_to(root)] = ("link", os.readlink(path))
         elif path.is_file():
@@ -180,7 +184,8 @@ def test_a2_preserves_existing_instructions_hooks_and_planning(
     after = snapshot(project)
     for name, value in before.items():
         if name in hook_files and after[name] != value:
-            assert set(json.loads(after[name][1])["hooks"]) == {"UserPromptSubmit"}
+            # Both harnesses also get the turn observer (prompt-skill-routing phases 1 and 2).
+            assert set(json.loads(after[name][1])["hooks"]) == {"UserPromptSubmit", "PostToolUse", "Stop"}
         elif name != Path("AGENTS.md"):
             assert after[name] == value, name
     assert original.encode() in after[Path("AGENTS.md")][1]
@@ -1078,6 +1083,7 @@ def installed_setup(project, plugin, action, *options, target=None):
 BEFORE_ROUTING = "9d289256ecb8a70d2b7c803e5620b8b85a0b9c5e"
 ORIGINAL_ROUTING = "34a215028cf9b008d1c143000f123f1d19031f8d"
 COMPANION = ".devtools/workflow-routing/prompt.py"
+SKILLS = ".devtools/workflow-routing/skills.json"
 
 
 def extract_plugin(tmp_path, revision, provider):
@@ -1253,7 +1259,7 @@ def test_parity_upgrade(project, tmp_path, revision, workflow, client, provider)
     check_exit(installed_setup(project, plugin, "apply", *request), 0)
     after = snapshot(project)
     changed = {str(p) for p in before.keys() | after.keys() if before.get(p) != after.get(p)}
-    assert changed <= {"AGENTS.md", SETTINGS, COMPANION, native, HOOK_RECEIPT}
+    assert changed <= {"AGENTS.md", SETTINGS, COMPANION, native, HOOK_RECEIPT, SKILLS}
     assert after[Path("AGENTS.md")][0] == before[Path("AGENTS.md")][0]
     guidance = (project / "AGENTS.md").read_bytes()
     assert guidance.startswith(local) and entry.encode() in guidance
@@ -1272,6 +1278,8 @@ def test_parity_upgrade(project, tmp_path, revision, workflow, client, provider)
     hooks = {"UserPromptSubmit": [state["handlers"][client]]}
     if revision == ORIGINAL_ROUTING:
         hooks["PreToolUse"] = [state["guards"][client]]
+    hooks.update({event: [rule] for event, rule in state.get("observers", {}).get(client, {}).items()})
+    assert set(state.get("observers", {}).get(client, {})) == {"PostToolUse", "Stop"}
     assert json.loads((project / native).read_bytes())["hooks"] == hooks
     assert (project / COMPANION).read_bytes() == (plugin / PLUGIN_ENTRY).with_name("prompt.py").read_bytes()
     check_exit(installed_setup(project, plugin, "doctor", *roots), 0)
@@ -1687,7 +1695,8 @@ def test_paired_sync_ownership(project, tmp_path, install, caller):
     check_exit(invoke(synced, project, "apply", "--project", ".", *options), 0)
     check_exit(installed_setup(project, plugin, "doctor", *roots), 0)
     assert not json.loads((project / ".claude/settings.json").read_bytes())["hooks"]
-    assert set(json.loads((project / ".codex/hooks.json").read_bytes())["hooks"]) == {"UserPromptSubmit", "PreToolUse"}
+    assert set(json.loads((project / ".codex/hooks.json").read_bytes())["hooks"]) == {
+        "UserPromptSubmit", "PreToolUse", "PostToolUse", "Stop"}
 
 
 def test_paired_sync_replacement(project, tmp_path, install):
@@ -1781,7 +1790,10 @@ def test_paired_setup(tmp_path, project, provider, workflow, harness):
                           delivery={"codex": "disabled", "claude": "disabled", harness: "plugin"})
     receipt = json.loads((project / HOOK_RECEIPT).read_bytes())["current"]
     assert receipt["config"] == config
-    assert json.loads(settings.read_bytes())["hooks"] == {"UserPromptSubmit": [receipt["handlers"][harness]]}
+    observers = receipt.get("observers", {}).get(harness, {})
+    assert set(observers) == {"PostToolUse", "Stop"}
+    assert json.loads(settings.read_bytes())["hooks"] == {
+        "UserPromptSubmit": [receipt["handlers"][harness]], **{event: [rule] for event, rule in observers.items()}}
     assert set(receipt["handlers"]) == {harness}
     companion = project / ".devtools/workflow-routing/prompt.py"
     assert companion.read_bytes() == (plugin / PLUGIN_ENTRY).with_name("prompt.py").read_bytes()
@@ -2220,7 +2232,10 @@ def test_required_index_delivery(tmp_path, project, provider, workflow, client,
     # Even matching project-side hashes cannot establish an installed origin.
     import hashlib
     receipt = json.loads((project / HOOK_RECEIPT).read_bytes())
-    receipt["current"]["sha256"] = hashlib.sha256(companion.read_bytes()).hexdigest()
+    digest = receipt["current"]["sha256"]
+    forged = hashlib.sha256(companion.read_bytes()).hexdigest()
+    # Forge the whole receipt, observer commands included, so only the origin check can refuse.
+    receipt = json.loads(json.dumps(receipt).replace(digest, forged))
     (project / HOOK_RECEIPT).write_text(json.dumps(receipt))
     result = invoke(scripts / "components_index.py", project, "workflow-check", "--workflow", workflow,
                     "--target", "search")
@@ -2461,6 +2476,137 @@ def test_required_index_lifecycle(tmp_path, project):
     assert json.loads(settings.read_text())["docs_dir"] == "map"
 
 
+@pytest.mark.parametrize("workflow", PLUGINS)
+@pytest.mark.parametrize("claude", ("plugin", "sync"))
+def test_skill_observer(project, install, workflow, claude):
+    """T7: one observer per event, a byte-stable reapply, and a tampered companion writes nothing."""
+    args, locators = install(workflow, "disabled", claude)
+    write(project, ".claude/skills/own-skill/SKILL.md", "---\nname: own-skill\n---\n")
+    before = snapshot(project)
+    check_exit(setup(project, "preview", *args), 0)
+    assert snapshot(project) == before
+    check_exit(setup(project, "apply", *args), 0)
+    companion = project / COMPANION
+    digest = hashlib.sha256(companion.read_bytes()).hexdigest()
+    hooks = json.loads((project / ".claude/settings.json").read_text())["hooks"]
+    for event in ("PostToolUse", "Stop"):
+        owned = [handler["command"] for group in hooks[event] for handler in group["hooks"]
+                 if COMPANION in handler["command"]]
+        assert len(owned) == 1 and owned[0].endswith(f" claude --observe {digest}"), owned
+    skills = json.loads((project / SKILLS).read_text())
+    assert skills["version"] == 1 and "workflow-routing" in skills["skills"]
+    assert "own-skill" not in skills["skills"]
+    current = json.loads((project / ".devtools/workflow-routing/hooks.json").read_text())["current"]
+    assert current["skills_sha256"] == hashlib.sha256((project / SKILLS).read_bytes()).hexdigest()
+    applied = snapshot(project)
+    check_exit(setup(project, "apply", *args), 0)
+    assert snapshot(project) == applied
+
+    companion.write_bytes(companion.read_bytes() + b"# tampered\n")
+    common = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=project,
+                            capture_output=True, text=True, check=True).stdout.strip()
+    for event in ("PostToolUse", "Stop"):
+        for group in hooks[event]:
+            for handler in group["hooks"]:
+                if COMPANION in handler["command"]:
+                    result = subprocess.run(handler["command"], shell=True, cwd=project, capture_output=True,
+                                            text=True, timeout=5, input=json.dumps({
+                                                "cwd": str(project), "hook_event_name": event, "session_id": "s",
+                                                "tool_name": "Read", "tool_input": {}, "tool_response": {}}))
+                    check_exit(result, 0)
+    assert not (Path(common) / "dev-tools/routing").exists()
+    doctor = setup(project, "doctor", *locators)
+    assert doctor.returncode != 0
+    assert "prompt.py" in doctor.stdout + doctor.stderr
+
+
+@pytest.mark.parametrize("claude", ("plugin", "sync"))
+def test_skill_observer_refuses_an_unnamed_skill(project, install, claude):
+    """R8: a delivered skill whose name breaks the tool-name characters stops setup; nothing is written."""
+    args, locators = install("milestone", "disabled", claude)
+    bad = "bad name"
+    if claude == "plugin":
+        write(Path(locators[1]), f"skills/{bad}/SKILL.md", "---\nname: bad\n---\n")
+    else:
+        receipt = project / ".devtools-receipt.json"
+        data = json.loads(receipt.read_text())
+        data["files"][f".claude/skills/{bad}/SKILL.md"] = {"origin": "skills/workflow-routing/SKILL.md"}
+        receipt.write_text(json.dumps(data))
+    before = snapshot(project)
+    result = setup(project, "apply", *args)
+    assert result.returncode != 0
+    assert f"invalid skill name: {bad!r}" in result.stdout + result.stderr
+    assert snapshot(project) == before
+
+
+@pytest.mark.parametrize("workflow", PLUGINS)
+@pytest.mark.parametrize("codex", ("plugin", "sync"))
+def test_codex_observer(project, install, workflow, codex):
+    """T9: Codex observer registers and doctors in both plugins and sync; tampering is reported."""
+    args, locators = install(workflow, codex, "disabled")
+    write(project, ".agents/skills/own-skill/SKILL.md", "---\nname: own-skill\n---\n")
+    before = snapshot(project)
+    check_exit(setup(project, "preview", *args), 0)
+    assert snapshot(project) == before
+    check_exit(setup(project, "apply", *args), 0)
+    companion = project / COMPANION
+    digest = hashlib.sha256(companion.read_bytes()).hexdigest()
+    hooks_path = project / ".codex/hooks.json"
+    hooks = json.loads(hooks_path.read_text())["hooks"]
+    for event in ("PostToolUse", "Stop"):
+        owned = [handler["command"] for group in hooks[event] for handler in group["hooks"]
+                 if COMPANION in handler["command"]]
+        assert len(owned) == 1 and owned[0].endswith(f" codex --observe {digest}"), owned
+    skills = json.loads((project / SKILLS).read_text())
+    assert skills["version"] == 1 and "workflow-routing" in skills["skills"]
+    assert "own-skill" not in skills["skills"]
+    current = json.loads((project / HOOK_RECEIPT).read_text())["current"]
+    assert current["skills_sha256"] == hashlib.sha256((project / SKILLS).read_bytes()).hexdigest()
+    assert set(current["observers"]["codex"]) == {"PostToolUse", "Stop"}
+    entry = None if codex == "plugin" else project / ".agents/skills/workflow-routing/scripts/setup.py"
+    applied = snapshot(project)
+    doctor_ok = setup(project, "doctor", *locators, entry=entry)
+    check_exit(doctor_ok, 0)
+    assert "PostToolUse and Stop observer" in doctor_ok.stdout
+    check_exit(setup(project, "apply", *args), 0)
+    assert snapshot(project) == applied
+
+    saved_hooks = hooks_path.read_bytes()
+    tampered = json.loads(saved_hooks)
+    tampered["hooks"]["PostToolUse"][0]["hooks"][0]["timeout"] = 99
+    hooks_path.write_text(json.dumps(tampered, indent=2) + "\n")
+    doctor_bad = setup(project, "doctor", *locators, entry=entry)
+    assert doctor_bad.returncode != 0
+    assert "PostToolUse observer" in doctor_bad.stdout + doctor_bad.stderr
+    hooks_path.write_bytes(saved_hooks)
+
+    tampered = json.loads(saved_hooks)
+    del tampered["hooks"]["Stop"]
+    hooks_path.write_text(json.dumps(tampered, indent=2) + "\n")
+    doctor_missing = setup(project, "doctor", *locators, entry=entry)
+    assert doctor_missing.returncode != 0
+    assert "Stop observer" in doctor_missing.stdout + doctor_missing.stderr
+    hooks_path.write_bytes(saved_hooks)
+
+    companion.write_bytes(companion.read_bytes() + b"# tampered\n")
+    common = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=project,
+                            capture_output=True, text=True, check=True).stdout.strip()
+    for event in ("PostToolUse", "Stop"):
+        for group in hooks[event]:
+            for handler in group["hooks"]:
+                if COMPANION in handler["command"]:
+                    result = subprocess.run(handler["command"], shell=True, cwd=project, capture_output=True,
+                                            text=True, timeout=5, input=json.dumps({
+                                                "cwd": str(project), "hook_event_name": event, "session_id": "s",
+                                                "tool_name": "Bash", "tool_input": {"command": "ls"},
+                                                "tool_response": ""}))
+                    check_exit(result, 0)
+    assert not (Path(common) / "dev-tools/routing").exists()
+    doctor_drift = setup(project, "doctor", *locators, entry=entry)
+    assert doctor_drift.returncode != 0
+    assert "prompt.py" in doctor_drift.stdout + doctor_drift.stderr
+
+
 @pytest.mark.parametrize("harness", DESTINATIONS)
 def test_delivered_and_installed_copies_verify_the_routing_companion(tmp_path, project, monkeypatch, harness):
     """Issue 240: the commit-checks copy and the installed plugin must agree on the routed prompt hook."""
```

## Tests added to tests/test_workflow_routing_turns.py (names only)

```
def test_turn_route_ledger(project, install):  # noqa: F811
@pytest.mark.parametrize("row", VERDICT_ROWS)
def test_verdict_table(project, install, row):  # noqa: F811
@pytest.mark.parametrize("case", REFUSALS)
def test_declare_refusals(project, install, case):  # noqa: F811
def test_journal_holds_no_prompt(project, install):  # noqa: F811
def test_observer_latency(project, install):  # noqa: F811
def test_no_journal_and_doctor(project, install):  # noqa: F811
def test_not_opted_in(project, install, tmp_path):  # noqa: F811
def test_r1_f2_codex_missing_observer_leaves_turns_unsettled(project, install):  # noqa: F811
def test_r1_f3_second_stop_stays_in_its_turn(project, install):  # noqa: F811
def test_r1_f5_declare_accepts_plugin_qualified_name(project, install):  # noqa: F811
def test_r1_f7_other_session_token_refused(project, install):  # noqa: F811
def test_r1_f7_missing_session_refused(project, install):  # noqa: F811
def test_r1_f8_unbound_skills_file_is_no_vocabulary(project, install):  # noqa: F811
def test_r1_f10_compaction_keeps_the_last_thousand(project, install):  # noqa: F811
def test_r1_f10_report_last_and_text(project, install):  # noqa: F811
def test_r2_f1_missing_observer_leaves_turns_unsettled(project, install):  # noqa: F811
@pytest.mark.parametrize("event", ["guard", "prompt"])
def test_r2_f2_slow_journal_binding_keeps_the_hook_answer(project, install, event):  # noqa: F811
def test_codex_skill_read_routed_and_private(project, install):  # noqa: F811
def test_codex_declare_only_control_mismatch(project, install):  # noqa: F811
def test_codex_late_route(project, install):  # noqa: F811
def test_codex_read_only_unobservable_and_mismatch(project, install):  # noqa: F811
@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_route_policy_explicit_request_and_refusal(project, install, harness):  # noqa: F811
@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_route_policy_directive_continuation_and_budget(project, install, harness):  # noqa: F811
def test_codex_declare_session_env(project, install):  # noqa: F811
@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_route_policy_short_approval_keeps_gate_and_planning(project, install, harness):  # noqa: F811
def test_codex_continue_clarify_and_none(project, install):  # noqa: F811
def test_p2_r1_f1_codex_skill_read_punctuation_cd_and_nested_shell(project, install):  # noqa: F811
def test_p2_r1_f2_codex_non_read_or_uninstalled_path_not_used(project, install, tmp_path):  # noqa: F811
def test_p2_r1_f3_codex_declare_selects_session_env_by_harness(project, install):  # noqa: F811
def test_p2_r1_f4_codex_bash_before_declare_unobservable(project, install):  # noqa: F811
def test_p2_r1_f5_codex_receipt_without_observers_issues_no_token_or_journal(project, install):  # noqa: F811
def test_p2_r1_f6_codex_skills_read_journaled_as_other(project, install):  # noqa: F811
def test_claude_slash_invocation_counts_as_use_and_continues(project, install):  # noqa: F811
def test_codex_dollar_invocation_without_skill_read_stays_mismatch(project, install):  # noqa: F811
@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_directive_requires_every_turn_and_uses_dvt_python(project, install, harness):  # noqa: F811
@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_close_f2_directive_prefers_synced_launcher(project, install, harness):  # noqa: F811
def test_close_r1_f10_follow_up_keeps_active_skill_across_no_skill_turns(project, install):  # noqa: F811
def test_close_r1_f5_codex_other_tool_unobservable(project, install):  # noqa: F811
```
