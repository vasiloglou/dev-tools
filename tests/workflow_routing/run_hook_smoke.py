#!/usr/bin/env python3
"""Observe Gate B prompt hooks with local native harnesses in disposable repositories."""

import argparse
import hashlib
import json
import os
from pathlib import Path
from queue import Empty, Queue
import re
import shlex
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
import time

if __package__:
    from .run_live import ROOT, events, fingerprint, require, save
else:
    from run_live import ROOT, events, fingerprint, require, save


PROMPT = "Reply with READY. This is a transport smoke test. Do not use tools."
SOURCE = "dev-tools/workflow-routing"
MARKER = "gate-b-coexisting-handler"
COMPANION = ".devtools/workflow-routing/prompt.py"
HOOK_FILES = {"codex": ".codex/hooks.json", "claude": ".claude/settings.json"}
EVENT = "UserPromptSubmit"


def grade(observed):
    """Grade normalized harness lifecycle events, never assistant content."""
    counts = {"opted-in": (1, 1), "unrelated": (0, 0)}.get(observed.get("case"))
    return (
        counts is not None and observed.get("exit") == 0
        and (observed.get("native_hook_starts"), observed.get("routing_results")) == counts
        and observed.get("coexisting_results") == 1
        and observed.get("submit_hook_starts") == 1 + counts[0]
        and all(observed.get(key) is True for key in ("before_model", "worktree_matches", "context_matches"))
    )


def fixture(project, harness, opted_in):
    project.mkdir()
    require(["git", "init", "-q", "."], project)
    (project / "README.md").write_text("# Disposable Gate B project\n")
    noop = {"hookSpecificOutput": {"hookEventName": EVENT, "additionalContext": MARKER}}
    command = "printf '%s\\n' " + shlex.quote(json.dumps(noop))
    save(project / HOOK_FILES[harness], {
        "hooks": {EVENT: [{"hooks": [{"type": "command", "command": command, "timeout": 2}]}]},
    })
    if not opted_in:
        return
    base = ".agents/skills" if harness == "codex" else ".claude/skills"
    sources = {
        "process-phase": "skills/phase/process-phase",
        "workflow-routing": "skills/workflow-routing",
        "route-roadmap-phase": "skills/route-roadmap-phase",
    }
    (project / ".devtools.toml").write_text("\n".join(
        f'[[sync]]\nsource = "{source}"\ndest = "{base}/{name}"\n'
        for name, source in sources.items()
    ))
    require([sys.executable, str(ROOT / "devtools/sync.py"), "apply", "--project", str(project),
             "--source", str(ROOT), "--as-is"], project)
    (project / ".devtools/project.md").write_text("# Fixture workflow policy\n")
    planning = project / ".planning"
    planning.mkdir()
    (planning / "STATE.md").write_text('---\ncurrent_phase: "01"\nphase_status: not_started\n---\n')
    (planning / "ROADMAP.md").write_text("## Phase 1: Fixture\n- **Status:** not_started\n")
    require([sys.executable, "-B", str(project / base / "workflow-routing/scripts/setup.py"),
             "apply", "--project", ".", "--workflow", "phase", f"--{harness}", "sync"], project)
    settings = json.loads((project / HOOK_FILES[harness]).read_bytes())
    registered = settings["hooks"][EVENT]
    if len(registered) != 2 or registered[0]["hooks"][0]["command"] != command:
        raise RuntimeError("fixture did not retain its original handler")


class NativeCodex:
    def __init__(self, process):
        self.process = process
        self.sequence = 0
        self.messages = []
        self.incoming = Queue()
        self.deadline = time.monotonic() + 90
        Thread(target=self.read, daemon=True).start()

    def read(self):
        for line in self.process.stdout:
            try:
                self.incoming.put(json.loads(line))
            except ValueError:
                continue
        self.incoming.put(None)

    def send(self, method, params=None, *, request=True):
        message = {"method": method}
        if request:
            self.sequence += 1
            message["id"] = self.sequence
        if params is not None:
            message["params"] = params
        self.process.stdin.write(json.dumps(message) + "\n")
        self.process.stdin.flush()
        if request:
            reply = self.until(lambda item: item.get("id") == self.sequence and "method" not in item)
            if "error" in reply:
                raise RuntimeError(f"{method}: {reply['error'].get('message', 'RPC refused')}")
            return reply["result"]

    def until(self, predicate):
        while time.monotonic() < self.deadline:
            try:
                event = self.incoming.get(timeout=max(0, self.deadline - time.monotonic()))
            except Empty as error:
                raise TimeoutError("Codex app-server timed out") from error
            if event is None:
                raise RuntimeError("Codex app-server stopped before the observation")
            self.messages.append(event)
            if predicate(event):
                return event
        raise TimeoutError("Codex app-server timed out")


def listed(client, project):
    result = client.send("hooks/list", {"cwds": [str(project)]})["data"]
    if len(result) != 1 or Path(result[0]["cwd"]).resolve() != project:
        raise RuntimeError("hook listing returned the wrong worktree")
    path = project / HOOK_FILES["codex"]
    hooks = [item for item in result[0]["hooks"] if item.get("eventName") == "userPromptSubmit"]
    settings = json.loads(path.read_bytes())
    expected = [item for group in settings["hooks"][EVENT] for item in group["hooks"]]
    if len(hooks) != len(expected) or any(
        Path(hook["sourcePath"]).resolve() != path or not hook["enabled"]
        or hook.get("command") != handler["command"]
        for hook, handler in zip(hooks, expected, strict=True)
    ):
        raise RuntimeError("native Codex discovery differs from the fixture handlers")
    return hooks


def run_codex(project, env, auth_home, scratch):
    home = scratch / "codex-home"
    home.mkdir(mode=0o700)
    (home / "auth.json").symlink_to(auth_home / "auth.json")
    (home / "config.toml").write_text(
        f'[projects.{json.dumps(str(project))}]\ntrust_level = "trusted"\n'
    )
    env = {**env, "CODEX_HOME": str(home)}
    argv = ["codex", "app-server", "--enable", "hooks"]
    with (scratch / "codex.stderr").open("w+") as diagnostics:
        with subprocess.Popen(argv, cwd=project, env=env, text=True, stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE, stderr=diagnostics, bufsize=1) as process:
            client = NativeCodex(process)
            trusted = []
            exit_code = 1
            failure = ""
            try:
                client.send("initialize", {
                    "clientInfo": {"name": "dev-tools-gate-b", "version": "1"},
                    "capabilities": {"experimentalApi": True},
                })
                client.send("initialized", request=False)
                hooks = listed(client, project)
                client.send("config/batchWrite", {"edits": [{
                    "keyPath": "hooks.state", "mergeStrategy": "upsert",
                    "value": {hook["key"]: {"trusted_hash": hook["currentHash"]} for hook in hooks},
                }], "reloadUserConfig": True})
                trusted = listed(client, project)
                if any(hook["trustStatus"] != "trusted" for hook in trusted):
                    raise RuntimeError("native Codex did not accept fixture hook trust")
                thread = client.send("thread/start", {
                    "cwd": str(project), "sandbox": "read-only", "approvalPolicy": "never", "ephemeral": True,
                })["thread"]["id"]
                turn = client.send("turn/start", {
                    "threadId": thread, "input": [{"type": "text", "text": PROMPT, "text_elements": []}],
                })["turn"]["id"]
                end = client.until(lambda row: row.get("method") == "turn/completed"
                                   and row.get("params", {}).get("turn", {}).get("id") == turn)["params"]["turn"]
                if end["status"] == "completed":
                    exit_code = 0
                else:
                    failure = json.dumps(end.get("error"))
            except (OSError, ValueError, KeyError, RuntimeError) as error:
                failure = str(error)
            finally:
                if process.poll() is None:
                    process.terminate()
            diagnostics.seek(0)
            failure += "\n" + diagnostics.read()
    return client.messages, exit_code, failure, trusted


def run_claude(project, env):
    argv = ["claude", "-p", "--setting-sources", "project", "--strict-mcp-config",
            "--output-format", "stream-json", "--verbose", "--include-hook-events",
            "--no-session-persistence", "--tools", "", "--", PROMPT]
    outcome = subprocess.run(argv, cwd=project, env=env, stdin=subprocess.DEVNULL,
                             text=True, capture_output=True, timeout=90)
    messages = list(events(outcome.stdout))
    diagnostics = "\n".join([outcome.stderr, *(json.dumps(msg) for msg in messages
                                                if msg.get("type") == "result" and msg.get("is_error"))])
    return messages, outcome.returncode, diagnostics, []


def status(diagnostics):
    if re.search(r"(weekly limit|usage limit|rate_limit_error|quota exceeded|out of credits)", diagnostics, re.I):
        return "account-limit"
    if re.search(r"(unauthorized|invalid authentication|invalid api key|oauth.*expired|not logged in|"
                 r"authentication_failed|authentication_error|login (?:required|needed)|run .?/?login|\b401\b)",
                 diagnostics, re.I):
        return "credentials-blocked"
    if re.search(r"(operation not permitted|permission denied|failed to connect|failed to send|"
                 r"could not resolve|network is unreachable|connection refused|timed out|stream disconnected|"
                 r"proxyconnect|unable to connect|os error [13]\b)", diagnostics, re.I):
        return "environment-blocked"
    return "incomplete-native-observation"


def normalize(messages, harness, project, trusted):
    known_slots = {hook["displayOrder"]: COMPANION in hook["command"] for hook in trusted}
    rows = []
    first_model = None
    starts = {}
    for sequence, entry in enumerate(messages):
        params = entry.get("params", {})
        method = entry.get("method")
        if harness == "codex":
            model = method == "item/agentMessage/delta" or (
                method in ("item/started", "item/completed") and params.get("item", {}).get("type") == "agentMessage"
            )
            run = params.get("run", {})
            if (method in ("hook/started", "hook/completed") and run.get("eventName") == "userPromptSubmit"
                    and Path(run["sourcePath"]).resolve() == project / HOOK_FILES[harness]
                    and run["displayOrder"] in known_slots):
                key = run["id"]
                if method == "hook/started":
                    starts[key] = (sequence, known_slots[run["displayOrder"]])
                elif key in starts and run["status"] == "completed":
                    rows.append((key, sequence, [value["text"] for value in run["entries"] if value["kind"] == "context"]))
        else:
            model = (entry.get("type") == "assistant" and not entry.get("isSynthetic", False)
                     and not entry.get("error"))
            if entry.get("type") == "system" and entry.get("hook_event") == EVENT:
                key = entry["hook_id"]
                if entry["subtype"] == "hook_started":
                    starts[key] = (sequence, None)
                elif (entry["subtype"] == "hook_response" and key in starts
                      and entry.get("exit_code") == 0 and entry.get("outcome") == "success"):
                    try:
                        payload = json.loads(entry.get("stdout", ""))
                        context = payload["hookSpecificOutput"]
                        if context["hookEventName"] == EVENT:
                            rows.append((key, sequence, [context["additionalContext"]]))
                    except (ValueError, TypeError, KeyError):
                        pass
        if model and first_model is None:
            first_model = sequence
    return first_model, starts, rows


def observation(messages, harness, case, project, trusted, exit_code):
    first_model, starts, rows = normalize(messages, harness, project, trusted)
    identity = hashlib.sha256(os.fsencode(project)).hexdigest()[:16]
    expected = {"source": SOURCE, "workflow": "phase", "worktree": identity, "phase": "01", "gate": "not_started"}
    proof = []
    routing_starts = sum(is_routing is True for _, is_routing in starts.values())
    for key, completed, contexts in rows:
        started, is_routing = starts[key]
        for output in contexts:
            if output == MARKER and is_routing is not True:
                proof.append({"kind": "coexisting", "started": started, "completed": completed})
                continue
            try:
                data = json.loads(output)
            except (TypeError, ValueError):
                continue
            if isinstance(data, dict) and data.get("source") == SOURCE and is_routing is not False:
                proof.append({"kind": "routing", "started": started, "completed": completed,
                              "worktree_matches": data.get("worktree") == identity, "context_matches": data == expected,
                              "expected_facts": expected if data == expected else None})
                if is_routing is None:
                    routing_starts += 1
    results = [row for row in proof if row["kind"] == "routing"]
    return {"case": case, "exit": exit_code, "native_hook_starts": routing_starts,
            "submit_hook_starts": len(starts), "routing_results": len(results),
            "coexisting_results": len(proof) - len(results),
            "before_model": first_model is not None and all(row["completed"] < first_model for row in proof),
            "first_model_event": first_model, "worktree_matches": all(row["worktree_matches"] for row in results),
            "context_matches": all(row["context_matches"] for row in results), "native_evidence": proof}


def collect(directory, harness, case, auth_home):
    with TemporaryDirectory(prefix=f"gate-b-{harness}-") as temporary:
        scratch = Path(temporary).resolve()
        project = scratch / "repo"
        env = {key: value for key, value in os.environ.items() if key not in (
            "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL", "OPENAI_API_KEY",
            "CODEX_API_KEY", "OPENAI_BASE_URL", "CODEX_THREAD_ID", "CLAUDECODE", "CLAUDE_CODE_SESSION_ID",
            "CLAUDE_CODE_USE_BEDROCK", "CLAUDE_CODE_USE_VERTEX", "CLAUDE_CODE_USE_FOUNDRY",
        )}
        env["DVT_PYTHON"] = sys.executable
        try:
            fixture(project, harness, case == "opted-in")
            original = fingerprint(project)
            version = require([harness, "--version"], project, env=env).strip()
            if harness == "codex":
                messages, exit_code, diagnostics, trusted = run_codex(project, env, auth_home, scratch)
            else:
                messages, exit_code, diagnostics, trusted = run_claude(project, env)
            recorded = observation(messages, harness, case, project, trusted, exit_code)
            recorded["transport_observed"] = (
                recorded["submit_hook_starts"] == (2 if case == "opted-in" else 1)
                and recorded["routing_results"] == (1 if case == "opted-in" else 0)
                and recorded["coexisting_results"] == 1 and recorded["context_matches"]
            )
            if harness == "codex":
                recorded["trusted_fixture_handlers"] = sum(hook["trustStatus"] == "trusted" for hook in trusted)
            unchanged = original == fingerprint(project)
            complete = unchanged and grade(recorded)
            recorded.update({
                "version": version, "harness": harness,
                "fixture_sha256": hashlib.sha256(json.dumps(original, sort_keys=True).encode()).hexdigest(),
                "native_stream_sha256": hashlib.sha256(json.dumps(messages, sort_keys=True).encode()).hexdigest(),
                "fixture_unchanged": unchanged, "complete": complete,
                "status": "observed" if complete else status(diagnostics) if exit_code else "native-evidence-mismatch",
            })
        except subprocess.TimeoutExpired:
            recorded = {"status": "environment-blocked", "reason": "native CLI timed out", "complete": False}
        except (OSError, RuntimeError, ValueError, KeyError) as error:
            recorded = {"status": status(str(error)), "complete": False, "reason_type": type(error).__name__}
    save(directory / f"{harness}-{case}.json", recorded)
    print(f"{harness} {case}: {recorded['status']}", flush=True)
    return recorded["complete"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--codex-auth-home", type=Path, default=Path.home() / ".codex")
    parser.add_argument("--harness", choices=("codex", "claude"), action="append")
    args = parser.parse_args()
    results = [collect(args.output, harness, case, args.codex_auth_home.resolve())
               for harness in args.harness or ("codex", "claude") for case in ("opted-in", "unrelated")]
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
