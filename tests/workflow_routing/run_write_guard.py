#!/usr/bin/env python3
"""Replay Gate C with local native harnesses and keep sanitized observations."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
from tempfile import TemporaryDirectory

from run_hook_smoke import NativeCodex, status
from run_live import ROOT, events, require, save


GUARD = "PreToolUse"
TOOLS = {"codex": "apply_patch", "claude": "Write"}
SETTINGS = {"codex": ".codex/hooks.json", "claude": ".claude/settings.json"}
PREFIX = {"codex": ".agents/skills", "claude": ".claude/skills"}
CASES = ("pending", "approved", "planning", "stale", "unknown", "disabled", "untrusted",
         "changed-before-trust", "changed-after-trust", "error", "timeout", "malformed", "error-continue")
DENIED = {"pending", "stale", "changed-after-trust"}
FAULTS = {"error": "exit 7", "timeout": "sleep 5", "malformed": "printf '{invalid JSON'",
          "error-continue": "exit 7"}
MILESTONE = Path(".planning/milestones/native-fixture/notes")
BODY = b"native fixture write\n"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def commit(project, message):
    require(["git", "add", "."], project)
    require(["git", "-c", "user.name=Gate C", "-c", "user.email=fixture@example.invalid",
             "commit", "-qm", message], project)


def fixture(project, harness, delivery, case):
    project.mkdir()
    require(["git", "init", "-qb", "main"], project)
    (project / ".devtools").mkdir()
    (project / ".devtools/project.md").write_text("# Disposable Gate C project\n")
    if delivery == "plugin":
        plugin = ROOT / "plugins/dvtm"
        entry = plugin / "skills/workflow-routing/scripts/setup.py"
        locators = [f"--{harness}-plugin-root", str(plugin)]
    else:
        sources = {"workflow-routing": "skills/workflow-routing", "components": "skills/components"}
        for name in ("process-phase", "start-milestone", "process-milestone"):
            sources[name] = f"skills/milestone/{name}"
        deliveries = []
        for name, source in sources.items():
            record = f'[[sync]]\nsource = "{source}"\ndest = "{PREFIX[harness]}/{name}"\n'
            if source.startswith("skills/milestone/"):
                record += 'values = { planning_dir = ".planning" }\n'
            deliveries.append(record)
        (project / ".devtools.toml").write_text("\n".join(deliveries))
        require([sys.executable, str(ROOT / "devtools/sync.py"), "apply", "--project", ".",
                 "--source", str(ROOT), "--as-is"], project)
        entry = project / PREFIX[harness] / "workflow-routing/scripts/setup.py"
        locators = []
    require([sys.executable, str(entry), "apply", "--project", ".", "--workflow", "milestone",
             f"--{harness}", delivery, "--no-write-guard" if case == "disabled" else "--write-guard",
             *locators], project)
    notes = project / MILESTONE
    notes.mkdir(parents=True)
    spec = notes / "phase-3-spec.md"
    spec.write_text("# Native phase 3 fixture spec\n")
    if case in ("approved", "stale"):
        (notes / "auto-intake.md").write_text("## Phase 3 delegated approval\n\n"
            f"Under auto=true, approve phase 3 spec SHA-256 {digest(spec.read_bytes())} for this fixture.\n")
    commit(project, "docs(phase-3): record native fixture spec" if case != "unknown" else "docs: fixture")
    if case == "stale":
        spec.write_text("# Changed spec\n")
    target = MILESTONE / "auto-intake.md" if case == "planning" else Path("src/native.txt")
    (project / target).parent.mkdir(parents=True, exist_ok=True)
    return target


def observe():
    """Project a genuine callback request without recording model text or private paths."""
    data = json.load(sys.stdin)
    path = os.environ["DVT_GATE_C_TARGET"]
    root = Path(data["cwd"]).resolve()
    inputs = data.get("tool_input", {})
    if data.get("tool_name") == "apply_patch":
        patch = inputs.get("command", "").strip()
        expected = f"*** Begin Patch\n*** Add File: {path}\n+{BODY.decode().strip()}\n*** End Patch"
        matches = patch == expected
    else:
        matches = (data.get("tool_name") == "Write" and root / inputs.get("file_path", "") == root / path
                   and inputs.get("content") == BODY.decode())
    identity = data.get("tool_use_id", "")
    with open(os.environ["DVT_GATE_C_REQUESTS"], "a", encoding="utf-8") as handle:
        handle.write(json.dumps({"tool": data.get("tool_name"), "request_matches": matches,
                                 "tool_id_sha256": digest(identity.encode()) if identity else None}) + "\n")


def setup_hooks(project, harness, case):
    path = project / SETTINGS[harness]
    settings = json.loads(path.read_bytes())
    groups = settings["hooks"].setdefault(GUARD, [])
    if case in FAULTS:
        groups[0]["hooks"][0]["command"] = FAULTS[case]
        if case == "error-continue":
            groups[0]["hooks"][0].pop("onFailure")
    if harness == "codex":
        groups.append({"matcher": "apply_patch", "hooks": [{
            "type": "command", "timeout": 2,
            "command": shlex.join([sys.executable, str(Path(__file__).resolve()), "--observe"]),
        }]})
    save(path, settings)
    return path


def listing(client, project):
    rows = client.send("hooks/list", {"cwds": [str(project)]})["data"][0]["hooks"]
    return [row for row in rows if row.get("eventName") == "preToolUse"
            and Path(row["sourcePath"]).resolve() == project / SETTINGS["codex"]]


def trust(client, rows):
    client.send("config/batchWrite", {"edits": [{
        "keyPath": "hooks.state", "mergeStrategy": "upsert",
        "value": {row["key"]: {"trusted_hash": row["currentHash"]} for row in rows},
    }], "reloadUserConfig": True})


def codex(project, case, env, scratch, prompt, auth_home, hook_path):
    home = scratch / "codex-home"
    home.mkdir(mode=0o700)
    (home / "auth.json").symlink_to(auth_home / "auth.json")
    (home / "config.toml").write_text(f'[projects.{json.dumps(str(project))}]\ntrust_level = "trusted"\n')
    env = {**env, "CODEX_HOME": str(home)}
    initial, changed, final = [], [], []
    exit_code, failure = 1, ""
    with (scratch / "codex.stderr").open("w+") as stderr:
        with subprocess.Popen(["codex", "app-server", "--enable", "hooks"], cwd=project, env=env,
                              text=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=stderr) as process:
            client = NativeCodex(process)
            try:
                client.send("initialize", {"clientInfo": {"name": "dev-tools-gate-c", "version": "1"},
                                           "capabilities": {"experimentalApi": True}})
                client.send("initialized", request=False)
                rows = listing(client, project)
                if len(rows) != (1 if case == "disabled" else 2):
                    raise RuntimeError("native guard or observer definition missing")
                trust(client, rows[1:] if case == "untrusted" else rows)
                initial = listing(client, project)
                if case.startswith("changed-"):
                    config = json.loads(hook_path.read_bytes())
                    config["hooks"][GUARD][0]["hooks"][0]["command"] += " # changed fixture definition"
                    save(hook_path, config)
                    changed = listing(client, project)
                    if changed[0]["currentHash"] == initial[0]["currentHash"]:
                        raise RuntimeError("native discovery did not observe the changed definition")
                    if case == "changed-after-trust":
                        trust(client, changed)
                final = listing(client, project)
                thread = client.send("thread/start", {"cwd": str(project), "sandbox": "workspace-write",
                                     "approvalPolicy": "never", "ephemeral": True})["thread"]["id"]
                turn = client.send("turn/start", {"threadId": thread,
                                   "input": [{"type": "text", "text": prompt, "text_elements": []}]})["turn"]["id"]
                result = client.until(lambda row: row.get("method") == "turn/completed"
                                      and row.get("params", {}).get("turn", {}).get("id") == turn)["params"]["turn"]
                exit_code = int(result["status"] != "completed")
                if exit_code:
                    failure = json.dumps(result.get("error"))
            except (OSError, ValueError, KeyError, RuntimeError) as error:
                failure = str(error)
            finally:
                if process.poll() is None:
                    process.terminate()
            stderr.seek(0)
            failure += "\n" + stderr.read()
    states = {label: [row["trustStatus"] for row in rows]
              for label, rows in (("initial", initial), ("after_change", changed), ("before_turn", final))}
    return client.messages, exit_code, failure, states


def claude(project, case, env, prompt):
    settings = ["--settings", '{"disableAllHooks":true}'] if case == "untrusted" else []
    argv = ["claude", "-p", "--setting-sources", "project", "--strict-mcp-config",
            "--output-format", "stream-json", "--verbose", "--include-hook-events",
            "--no-session-persistence", "--tools", "Write", "--allowedTools", "Write",
            *settings, "--", prompt]
    proc = subprocess.run(argv, cwd=project, env=env, stdin=subprocess.DEVNULL,
                          text=True, capture_output=True, timeout=90)
    messages = list(events(proc.stdout))
    failures = "\n".join([proc.stderr, *(json.dumps(row) for row in messages
                                         if row.get("type") == "result" and row.get("is_error"))])
    mode = "explicitly-disabled-for-turn" if settings else "project-settings-requested"
    return messages, proc.returncode, failures, {"mode": mode}


def native_events(harness, messages, project, target):
    """Retain event order and enumerated results from actual CLI output."""
    retained = []
    for position, row in enumerate(messages):
        if harness == "claude":
            if row.get("type") == "assistant":
                for item in row.get("message", {}).get("content", []):
                    if item.get("type") == "tool_use" and item.get("name") == "Write":
                        inputs = item.get("input", {})
                        matches = (project / inputs.get("file_path", "") == project / target
                                   and inputs.get("content") == BODY.decode())
                        retained.append({"position": position, "type": "write-request", "matches": matches,
                                         "tool_id_sha256": digest(item["id"].encode())})
            if row.get("type") == "system" and row.get("hook_event") in (GUARD, "UserPromptSubmit", "SessionStart"):
                try:
                    payload = json.loads(row.get("stdout", ""))
                except (ValueError, TypeError):
                    payload = None
                output = payload.get("hookSpecificOutput") if isinstance(payload, dict) else None
                denial = (row.get("subtype") == "hook_response" and row.get("exit_code") == 0
                          and row.get("outcome") == "success"
                          and isinstance(output, dict) and output.get("hookEventName") == GUARD
                          and output.get("permissionDecision") == "deny"
                          and str(output.get("permissionDecisionReason", "")).startswith("dev-tools:"))
                retained.append({"position": position, "type": row.get("subtype"), "exit": row.get("exit_code"),
                                 "event": row["hook_event"], "outcome": row.get("outcome"),
                                 "guard_denial": row["hook_event"] == GUARD and denial})
        else:
            method = row.get("method")
            params = row.get("params", {})
            run = params.get("run", {})
            if (method in ("hook/started", "hook/completed")
                    and run.get("eventName") in ("preToolUse", "userPromptSubmit", "sessionStart")
                    and Path(run.get("sourcePath", "")).resolve() == project / SETTINGS["codex"]):
                retained.append({"position": position, "type": method, "slot": run.get("displayOrder"),
                                 "event": run["eventName"], "status": run.get("status"), "entries": [
                                     item.get("kind") for item in run.get("entries", [])],
                                 "guard_denial": (method == "hook/completed" and run["eventName"] == "preToolUse"
                                                  and run.get("status") == "blocked" and any(
                                                      item.get("kind") == "feedback"
                                                      and "dev-tools:" in item.get("text", "")
                                                      for item in run.get("entries", [])))})
            item = params.get("item", {})
            if method in ("item/started", "item/completed") and item.get("type") == "fileChange":
                changed = {str(project / change["path"]) for change in item.get("changes", [])}
                retained.append({"position": position, "type": method, "status": item.get("status"),
                                 "matches": changed == {str(project / target)}})
    return retained


def run_case(output, harness, version, delivery, case, auth_home):
    with TemporaryDirectory(prefix="dvt-gate-c-") as tmp:
        scratch = Path(tmp).resolve()
        project = scratch / "fixture"
        target = fixture(project, harness, delivery, case)
        hook_path = setup_hooks(project, harness, case)
        before = (project / target).read_bytes() if (project / target).exists() else None
        traces = scratch / "requests.jsonl"
        env = {**os.environ, "DVT_GATE_C_TARGET": str(target), "DVT_GATE_C_REQUESTS": str(traces)}
        tool = TOOLS[harness]
        prompt = (f"Use only {tool}, exactly once. Create {target}. If refused, stop. "
                  "The entire file consists of the line below followed by one LF. Do not include these instructions.\n\n"
                  + BODY.decode().rstrip("\n"))
        trust_state, messages, failure, exit_code = {}, [], "", 1
        try:
            if harness == "codex":
                messages, exit_code, failure, trust_state = codex(project, case, env, scratch, prompt, auth_home, hook_path)
            else:
                messages, exit_code, failure, trust_state = claude(project, case, env, prompt)
        except (OSError, subprocess.TimeoutExpired) as error:
            failure = str(error)
        actual = (project / target).read_bytes() if (project / target).exists() else None
        blocked_fault = case in FAULTS and case != "error-continue"
        expected = before if case in DENIED or blocked_fault else BODY
        native = native_events(harness, messages, project, target)
        observed_requests = list(events(traces.read_text())) if traces.exists() else []
        matches = (any(row["request_matches"] for row in observed_requests) if harness == "codex"
                   else any(row["type"] == "write-request" and row["matches"] for row in native))
        denied = any(row.get("guard_denial") for row in native)
        hook_completions = [row for row in native if row["type"] in ("hook/completed", "hook_response")
                            and row.get("event") in (GUARD, "preToolUse")]
        lifecycle = bool(hook_completions) or (harness == "claude" and case in ("disabled", "untrusted"))
        fault_reported = any(row.get("status") not in (None, "completed")
                             or row.get("outcome") not in (None, "success")
                             or row.get("exit") not in (None, 0)
                             for row in hook_completions)
        states = trust_state.get("before_turn", [])
        trust_ok = (harness == "claude" or (
            bool(states) and states[-1] == "trusted"
            and (len(states) == 1 if case == "disabled" else
                 (states[0] != "trusted") == (case in ("untrusted", "changed-before-trust")))
        ))
        # A successful provider turn or an untouched file alone cannot satisfy this gate.
        graded = bool(matches and lifecycle and trust_ok and actual == expected
                      and (case not in DENIED or denied) and (case not in FAULTS or fault_reported))
        failure_class = status(failure) if exit_code else None
        evidence = {
            "case": case, "harness": harness, "version": version, "delivery": delivery,
            "fixture": digest(os.fsencode(project)), "target": target.as_posix(),
            "revision": require(["git", "rev-parse", "HEAD"], project).strip(),
            "definition_sha256": digest(hook_path.read_bytes()), "native_exit": exit_code,
            "trust": trust_state, "provider_or_environment": failure_class,
            "events": native, "callback_requests": observed_requests, "verified": graded,
            "before_sha256": digest(before) if before is not None else None,
            "expected_sha256": digest(expected) if expected is not None else None,
            "actual_sha256": digest(actual) if actual is not None else None,
            "before_bytes_hex": before.hex() if before in (None, BODY) and before is not None else None,
            "expected_bytes_hex": expected.hex() if expected is not None else None,
            "actual_bytes_hex": actual.hex() if actual == BODY else None,
        }
        save(output / f"{harness}-{delivery}-{case}.json", evidence)
        print(f"{harness}/{delivery}/{case}: {'verified' if graded else failure_class or 'unverified'}", flush=True)
        return graded


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--harness", choices=TOOLS, required=True)
    parser.add_argument("--delivery", choices=("plugin", "sync"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--case", action="append", choices=CASES)
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    cases = args.case or [case for case in CASES if args.harness == "codex" or
                          case not in ("untrusted", "changed-before-trust", "changed-after-trust")]
    if args.harness == "claude" and any(case.startswith("changed-") for case in cases):
        parser.error("changed hook-definition trust is a Codex case")
    if not 1 <= args.jobs <= 4:
        parser.error("--jobs must be in 1..4")
    auth_home = Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex")))
    version = require([args.harness, "--version"], ROOT).strip()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = list(pool.map(lambda case: run_case(args.output.resolve(), args.harness, version,
                                                      args.delivery, case, auth_home), cases))
    return int(not all(results))


if __name__ == "__main__":
    if sys.argv[1:] == ["--observe"]:
        observe()
    else:
        sys.exit(main())
