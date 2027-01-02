"""Phase 2 controller contract. All account data, turns and trace bytes are synthetic."""
from datetime import datetime, timezone
import hashlib
import importlib
import inspect
import json
import multiprocessing
import os
import shutil
from pathlib import Path
import subprocess
import sys
import uuid
import time
from copy import deepcopy

import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/coders/scripts"
SCRIPT = SCRIPTS / "usage_controller.py"
MODEL = "gpt-6.2-astra"
PRIVATE = "private-fixture-canary"
ORIGINAL = "original bytes\n"
EDIT = "approved change\n"


def capture_journals(directory):
    for path in Path(directory).rglob("*"):
        if not path.is_file():
            continue
        try:
            data = json.loads(path.read_bytes())
        except (FileNotFoundError, UnicodeError, ValueError):
            continue
        if isinstance(data, dict) and "runs" in data and "worktrees" in data:
            yield path, data


def stdio_server(options):
    """Disposable peer. Only the test adapter decides when a transport can start."""
    import hashlib
    import signal
    import time

    signal.alarm(12)

    repo, state, trace_root = (Path(options[k]) for k in ("repo", "state", "trace_root"))
    fault = options["fault"]
    session, turn = options["session"], options["turn"]
    trace = trace_root / f"rollout-2026-12-13T08-30-00-{session}.jsonl"
    model = options["model"]
    target = repo / "note.txt"

    def record(event, **fields):
        with open(options["log"], "a") as log:
            print(json.dumps(dict(event=event, **fields)), file=log, flush=True)

    def send(**fields):
        print(json.dumps(fields), flush=True)

    def usage_row(kind, payload):
        with trace.open("a") as output:
            print(json.dumps(dict(timestamp=datetime.now(timezone.utc).isoformat(),
                                  type=kind, payload=payload)), file=output)

    def terminal():
        status = fault if fault in ("failed", "interrupted") else "completed"
        final = dict(id="foreign-turn" if fault == "foreign-stop" else turn,
                     status="paused" if fault == "paused" else status)
        if fault == "missing-id":
            del final["id"]
        if fault == "terminal-error":
            final["error"] = options["private"]
        send(method="turn/completed", params=dict(threadId=session, turn=final))

    def edit():
        send(id="write-1", method="item/tool/call", params=dict(
            threadId="foreign" if fault == "foreign-session" else session,
            turnId="foreign" if fault == "foreign-turn" else turn,
            tool="shell" if fault == "shell" else "dvt_write", callId="call-1",
            arguments=dict(path=options["edit_path"], text=options["text"])))

    def matching_entry():
        key = hashlib.sha256(("codex:" + turn).encode()).hexdigest()
        return any(run.get("turn") == key and run["status"] == "open"
                   for _, data in capture_journals(state) for run in data["runs"])

    def finish():
        if fault != "no-observation":
            row = dict(thread_id="other" if fault == "trace-session" else session,
                       turn_id=turn, root_turn_id=turn, response_id="response-" + turn,
                       model="gpt-4" if fault == "trace-model" else model, content=options["private"],
                       usage=dict(input_tokens=12, cached_input_tokens=2, output_tokens=3,
                                  cache_write_input_tokens=0, reasoning_output_tokens=1))
            if fault == "wrong-turn":
                row.update(turn_id="other", root_turn_id="other")
            if fault == "missing-response":
                del row["response_id"]
            if fault.startswith("counter:"):
                _, field, value = fault.split(":")
                if value == "missing":
                    del row["usage"][field]
                else:
                    row["usage"][field] = json.loads(value)
            if fault == "snapshot":
                usage_row("event_msg", dict(type="token_count", info=row["usage"]))
            else:
                usage_row("token_usage_record", row)
        terminal()
        if fault == "late-edit":
            edit()

    record("launch")
    reads = 0
    for line in sys.stdin:
        message = json.loads(line)
        method, params = message.get("method"), message.get("params", {})
        if method is None:
            record("reply", message=message, contents=target.read_text(), open=matching_entry())
            if message["id"] == "write-1":
                finish()
            continue
        record(method, params=params)
        if "id" not in message:
            continue
        if method == "initialize":
            result = dict(userAgent="codex-cli/" + options["version"], platformFamily="unix", platformOs="macos")
        elif method == "config/read":
            result = dict(config=dict(model=options.get("configured_model")))
        elif method == "model/list":
            result = dict(data=[dict(model=model, isDefault=True)], nextCursor=None)
        elif method == "account/read":
            reads += 1
            if fault == "account-update":
                send(method="account/updated", params={})
            if reads == options.get("notify_read"):
                event = dict(authMode="chatgpt", planType="pro", reason="workspaceRoutingReady")
                event.update(options.get("notification", {}))
                for _ in range(options.get("copies", 1)):
                    send(method="account/updated", params=event)
            result = dict(account=dict(type="apiKey" if fault == "api" else "chatgpt",
                                       email=options["account"], planType=options.get("plan", "pro")), requiresOpenaiAuth=True,
                          userId=options["private"] if reads == options.get("switch") else options.get("user", "user-a"),
                          workspaceRouting=dict(backendOrigin="https://example.invalid",
                                                accountRoutingOverride=options.get("routing", "NO_CONSTRAINT"),
                                                chatgptAccountId=options.get("workspace", "workspace-a")))
        elif method == "thread/start":
            if options.get("automatic"):
                options["edit"] = bool(params["dynamicTools"])
            cwd = str(repo.parent if fault == "cwd" else repo)
            meta = dict(id=session, cwd=cwd, cli_version=options["version"], model_provider="openai")
            if fault == "header-version":
                meta["cli_version"] = "0.177.4"
            path = str(trace)
            if fault == "missing-trace":
                path = None
            elif fault == "unsafe-trace":
                path = str(repo / trace.name)
            elif fault == "invalid-session":
                session = "bad-session"
                path = str(trace_root / f"rollout-2026-12-13T08-30-00-{session}.jsonl")
            elif fault == "unrelated-trace":
                path = str(trace_root / ("other-" + trace.name))
            elif fault == "linked-trace":
                trace.symlink_to(repo / "absent")
            elif not fault.startswith("lazy-"):
                usage_row("session_meta", meta)
            result = dict(cwd=cwd, thread=dict(id=session, cwd=cwd, path=path, cliVersion=options["version"]),
                          sandbox=dict(type="workspaceWrite" if fault == "sandbox" else "readOnly",
                                       networkAccess=fault == "network"),
                          approvalPolicy="never", model="other-model" if fault == "model" else model,
                          modelProvider="other-provider" if fault == "provider" else "openai")
            if fault == "thread-version":
                result["thread"]["cliVersion"] = "0.177.4"
            if fault == "thread-missing":
                del result["thread"]["cliVersion"]
        elif method == "mcpServerStatus/list":
            if fault.startswith("mcp-"):
                second = bool(params.get("cursor"))
                effective = bool(params.get("threadId"))
                names = ["local-b"] if second else ["local-a", "from-plugin"]
                if fault == "mcp-reordered":
                    names = ["from-plugin", "local-a"] if second else ["local-b"]
                if fault == "mcp-changed" and second:
                    names = [options["private"]]
                data = []
                for name in names:
                    server = dict(name=name, pluginId="example@fixtures" if name == "from-plugin" else None,
                                  runtimeStatus="disabled", tools={}, resourceTemplates=[], resources=[])
                    if effective and name == "from-plugin":
                        continue
                    if effective and second:
                        if fault in {"mcp-tools", "mcp-resources", "mcp-resourceTemplates"}:
                            server[fault[4:]] = ["exposed"]
                        elif fault == "mcp-active":
                            server["runtimeStatus"] = "connected"
                        elif fault == "mcp-unknown":
                            server["runtimeStatus"] = "unknown"
                        elif fault == "mcp-malformed":
                            del server["resources"]
                        elif fault == "mcp-capabilities":
                            server["serverCapabilities"] = {"tools": {}}
                        elif fault == "mcp-undiscovered":
                            server["name"] = "unexpected"
                        else:
                            server.update(tools=[], resources={})
                    data.append(server)
                result = dict(data=data, nextCursor="next" if not second or (
                    fault == "mcp-truncated" and effective) else None)
            else:
                result = dict(data=[{"name": "fixture-extension"}] if fault == "external-mcp" else [], nextCursor=None)
        elif method == "experimentalFeature/list":
            second = params.get("cursor") == "next"
            effective = bool(params.get("threadId"))
            names = ("apps", "plugins") if second else ("hooks",)
            if effective and fault == "missing-hooks" and not second:
                names = ()
            always_on = ("terminal_resize_reflow", "worktrees", "tool_search_always_defer_mcp_tools",
                         "resize_all_images", "item_ids", "realtime_conversation", "tui_app_server",
                         "daemon_updates")
            if second and fault in {"live-features", "changed-stage"}:
                names += always_on
            if second and fault == "unknown-effective" and effective:
                names += (fault,)
            data = []
            for name in names:
                removed = name in always_on[:-1] and (fault != "changed-stage" or name != "worktrees")
                enabled = name == fault or name in always_on or (
                    name == "plugins" and fault == "live-features" and not effective)
                data.append(dict(name=name, stage="removed" if removed else "stable", enabled=enabled))
            if second:
                data.extend(options.get("thread_flags" if effective else "global_flags", []))
            result = dict(data=data, nextCursor=None if second else "next")
        elif method == "turn/start":
            record("armed", bound=any(data["worktrees"] for _, data in capture_journals(state)))
            if fault == "early-edit":
                edit()
            if fault == "early-stop":
                terminal()
            if fault == "unknown-dispatch":
                return
            if fault == "server-error":
                send(id=message["id"], error=dict(code=-32000, message=options["private"]))
                continue
            started = dict(id=turn, status="inProgress", items=[])
            notice = dict(threadId=session, turn=started.copy())
            if fault == "early-foreign":
                notice["turn"]["id"] = "foreign"
            if fault in ("early-start", "early-foreign"):
                send(method="turn/started", params=notice)
            send(id=message["id"], result=dict(turn=started))
            if fault == "start-status":
                notice["turn"]["status"] = "completed"
            if fault not in ("early-start", "early-foreign", "reply-only"):
                send(method="turn/started", params=notice)
            # A real model produces its usage *after* submission. Synchronize the
            # synthetic row with the actual capture journal, without patching capture.
            deadline = time.monotonic() + 1.5
            while not matching_entry() and time.monotonic() < deadline:
                time.sleep(0.005)
            record("entry-at-peer", open=matching_entry(), contents=target.read_text())
            if fault.startswith("lazy-") and options["edit"]:
                edit()  # Queue the authorized request while the trace is still missing.
            if fault.startswith("lazy-") and fault != "lazy-missing":
                field = fault.removeprefix("lazy-")
                if field != "valid":
                    meta[field] = "wrong"
                header = json.dumps(dict(type="session_meta", payload=meta))
                with trace.open("w") as output:
                    output.write(header[:10])
                    output.flush()
                    time.sleep(0.08)
                    record("partial-header", contents=target.read_text())
                    print(header[10:], file=output)
            if fault == "disconnect":
                return
            if fault == "timeout":
                time.sleep(options["timeout"] + 0.5)
            if not options["edit"]:
                finish()
            elif not fault.startswith("lazy-"):
                edit()
            continue
        else:
            send(id=message["id"], error=dict(code=-32601, message="unsupported method"))
            continue
        send(id=message["id"], result=result)
        if method == "mcpServerStatus/list" and params.get("threadId") and fault == "stall-input":
            time.sleep(10)


class Case:
    @property
    def controller(self):
        return importlib.import_module("usage_controller")

    def events(self, kind):
        if not self.log.exists():
            return []
        return [row for line in self.log.read_text().splitlines()
                if (row := json.loads(line))["event"] == kind]

    def drive(self, purpose="qualification", authorize=None, **work):
        request = dict(milestone="fixture", phase="phase-2", purpose=purpose,
                       prompt=PRIVATE, files=[] if purpose == "qualification" else ["note.txt"], reviews=0)
        return self.controller.drive(self.route, request | work,
                                     authorize if authorize is not None else lambda route, work: True)

    def verify_private(self, value):
        public = json.dumps(value)
        for secret in (PRIVATE, self.session, self.turn, str(self.base), self.account):
            if secret:
                assert secret not in public


@pytest.fixture
def case(tmp_path, monkeypatch):
    git_binary = shutil.which("git")
    assert git_binary
    c = Case()
    c.base = tmp_path.resolve()
    c.a, c.b = c.base / "A", c.base / "B"
    monkeypatch.setattr(os, "environ", dict(PATH=os.defpath))
    monkeypatch.setenv("HOME", str(c.base))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("CODEX_HOME", str(c.base / "synthetic-home"))
    subprocess.run(["git", "init", "-q", "--template=", "-b", "base", c.a], env=os.environ, check=True)
    subprocess.run(["git", "-C", c.a, "-c", "user.name=Fixture", "-c", "user.email=f@invalid",
                    "commit", "-qm", "base", "--allow-empty"], env=os.environ, check=True)
    subprocess.run(["git", "-C", c.a, "worktree", "add", "-qb", "fixture", c.b], env=os.environ, check=True)
    c.target = c.b / "note.txt"
    c.target.write_text(ORIGINAL)
    c.state, traces = c.base / "state", c.base / "sessions"
    for path in (c.state, traces):
        path.mkdir(mode=0o700)
    cli = c.base / "npm" / "codex"
    cli.parent.mkdir()
    install_probe(cli, "0.177.4", schemas("0.177.4"))
    link = c.base / "codex"
    link.symlink_to(cli)
    c.route = dict(repo=str(c.b), branch="fixture", executable=str(link), version="0.177.4",
                   model=MODEL, state=str(c.state), trace_root=str(traces), producer="controller",
                   max_turns=6, timeout=4, reviews=0)
    c.log = c.base / "rpc.jsonl"
    c.edit, c.edit_path, c.fault = False, "note.txt", ""
    c.account = PRIVATE + "@example.invalid"
    c.session, c.turn = "", ""
    monkeypatch.chdir(c.b)
    monkeypatch.syspath_prepend(str(SCRIPTS))
    real_popen = subprocess.Popen
    fake = ("from datetime import datetime, timezone\nfrom pathlib import Path\nimport json, sys\n"
            + inspect.getsource(capture_journals) + inspect.getsource(stdio_server)
            + "\nstdio_server(json.loads(sys.argv[1]))")

    def popen(args, *rest, **kwargs):
        assert isinstance(args, (tuple, list)) and not kwargs.get("shell")
        program = Path(args[0])
        if program == Path(sys.executable) and list(args[1:4]) == ["-E", "-s", "-B"] and Path(args[4]).name == SCRIPT.name:
            return real_popen(args, *rest, **kwargs)
        if program.name == "git":
            kwargs.setdefault("env", os.environ.copy())
            # Keep the selected Git under the isolated environment. On macOS
            # /usr/bin/git can be a slow developer-tools launcher.
            return real_popen([git_binary, *args[1:]], *rest, **kwargs)
        assert program.resolve() == Path(c.route["executable"]).resolve()
        if list(args[1:]) in (["--version"], ["app-server", "generate-json-schema", "--experimental", "--out", "schema"]):
            return real_popen(args, *rest, **kwargs)
        assert list(args[1:]) == ["--disable", "hooks", "--disable", "apps", "app-server", "--stdio"]
        assert "CONTROLLER_FIXTURE_SECRET" not in kwargs["env"]
        if c.fault == "crash-at-launch":
            os._exit(23)  # Forked fixture worker dies at the transport boundary.
        if c.fault != "replay":
            c.session, c.turn = str(uuid.uuid4()), str(uuid.uuid4())
        options = dict(c.route, **getattr(c, "identity", {}), log=str(c.log), session=c.session, turn=c.turn, account=c.account,
                       text=EDIT, private=PRIVATE, fault=c.fault, edit=c.edit, edit_path=c.edit_path)
        return real_popen([sys.executable, "-I", "-S", "-c", fake, json.dumps(options)], *rest, **kwargs)

    monkeypatch.setenv("CONTROLLER_FIXTURE_SECRET", PRIVATE)
    monkeypatch.setattr(subprocess, "Popen", popen)
    return c


@pytest.mark.parametrize("side", ["dvtm"])
def test_t01_passive_inspect(case, side, capsys, monkeypatch):
    script = SCRIPTS.parents[2] / "plugins" / side / "skills/coders/scripts" / SCRIPT.name
    # Invoke the installed parser in-process under the fixture's process guard.
    import runpy

    def snapshot():
        return {p.relative_to(case.base): p.read_bytes() if p.is_file() else None
                for p in case.base.rglob("*")}

    before = snapshot()
    for cwd, repo, client, expected, words in [
        (case.b, case.b, "codex", 0, ("qualif",)),
        (case.a, case.b, "codex", 1, ("checkout",)),
        (case.b, case.base / "missing", "codex", 1, ("git",)),
        (case.b, case.b, "claude", 1, ("codex",)),
    ]:
        monkeypatch.chdir(cwd)
        monkeypatch.setattr(sys, "argv", [str(script), "inspect", "--repo", str(repo), "--client", client])
        try:
            runpy.run_path(str(script), run_name="__main__")
            code = 0
        except SystemExit as exit_status:
            code = exit_status.code
        if expected is not None:
            assert code == expected
        out, err = capsys.readouterr()
        summary = (out + err).lower()
        assert all(word in summary for word in words)
        if expected == 0:
            assert any(word in summary for word in ("pending", "unqualified", "required", "not qualified"))
        if cwd == case.a:
            assert any(word in summary for word in ("mismatch", "different", "reopen", "switch"))
        assert snapshot() == before
    assert not case.events("launch") and not list(case.state.iterdir())
    assert not (case.base / "synthetic-home").exists()
    assert {p.name for p in case.b.iterdir()} == {".git", "note.txt"}


@pytest.mark.parametrize("key,value", [
    ("branch", "different"), ("producer", "hooks+controller"), ("version", "unknown"),
    ("max_turns", 0), ("timeout", 0), ("timeout", 3601), ("monetary_ceiling", 1),
    ("reviews", -1), ("model", ""), ("max_startups", 0), ("max_startups", True),
])
def test_t02_invalid_route(case, key, value):
    case.route[key] = value
    with pytest.raises(case.controller.Blocked):
        case.drive()
    assert not case.events("turn/start")


@pytest.mark.parametrize("denial", ["authority", "truthy", "review", "revoked-before-dispatch"])
def test_t02_current_authority(case, denial):
    def authorize(route, work):
        assert route["repo"] == str(case.b) and work["purpose"] == "qualification"
        if denial == "truthy":
            return "yes"
        return denial != "authority" and not case.events("thread/start")
    with pytest.raises(case.controller.Blocked):
        case.drive(authorize=authorize, reviews=int(denial == "review"))
    assert not case.events("turn/start")
    if denial != "revoked-before-dispatch":
        assert not case.events("launch")


@pytest.mark.parametrize("startups", [None, 2])
def test_t03_competing_final_reservation(case, startups):
    case.route["max_turns"] = 1
    if startups:
        case.route["max_startups"] = startups
    ctx = multiprocessing.get_context("fork")
    blocked = case.controller.Blocked
    start = ctx.Event()

    def compete():
        start.wait(3)
        try:
            result = case.drive()
        except blocked:
            sys.exit(2)
        assert result["status"] == "qualified"

    processes = [ctx.Process(target=compete) for _ in range(2)]
    try:
        for proc in processes:
            proc.start()
        start.set()
        for proc in processes:
            proc.join(8)
        assert sorted(p.exitcode for p in processes) == [0, 2]
    finally:
        for proc in processes:
            if proc.is_alive():
                proc.kill()
                proc.join()
    assert len(case.events("launch")) == 1
    with pytest.raises(case.controller.Blocked):
        case.drive()
    assert len(case.events("launch")) == 1


@pytest.mark.parametrize("fault", ["api", "hooks", "apps", "plugins", "cwd", "sandbox",
                                   "network", "model", "provider", "missing-trace", "unsafe-trace",
                                   "unrelated-trace", "linked-trace", "invalid-session"])
def test_t04_effective_route(case, fault):
    case.fault = fault
    with pytest.raises(case.controller.Blocked):
        case.drive()
    assert not case.events("turn/start")
    assert case.target.read_text() == ORIGINAL


@pytest.mark.parametrize("change", ["unqualified", "checkout", "account", "executable", "retarget", "model"])
def test_t05_route_bound_qualification(case, change):
    if change != "unqualified":
        assert case.drive()["status"] == "qualified"
    if change == "checkout":
        case.route.update(repo=str(case.a), branch="base")
    elif change == "account":
        case.account = "changed@example.invalid"
    elif change in ("executable", "retarget"):
        other = case.base / "replacement"
        other.write_bytes(Path(case.route["executable"]).read_bytes())
        other.chmod(0o700)
        if change == "retarget":
            link = Path(case.route["executable"])
            link.unlink()
            link.symlink_to(other)
        else:
            case.route["executable"] = str(other)
    elif change == "model":
        case.route["model"] = "gpt-6.2-sol"
    before = case.events("turn/start")
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    assert case.events("turn/start") == before


@pytest.mark.parametrize("fault", ["early-edit", "foreign-session", "foreign-turn", "shell", "revocation",
                                   "absolute", "traversal", "unlisted", "symlink", "hardlink", "metadata"])
def test_t06_write_barrier(case, fault):
    assert case.drive()["status"] == "qualified"
    case.edit, case.fault = True, fault
    files = ["note.txt"]
    if fault in ("symlink", "hardlink"):
        alias = case.b / "alias.txt"
        if fault == "symlink":
            alias.symlink_to(case.target)
        else:
            os.link(case.target, alias)
        case.edit_path = alias.name
        files = [alias.name]
    elif fault in ("absolute", "traversal", "unlisted", "metadata"):
        case.edit_path = {"absolute": str(case.target), "traversal": "../B/note.txt",
                          "unlisted": "other.txt", "metadata": ".git"}[fault]

    def authorized(route, work):
        return fault != "revocation" or not case.events("entry-at-peer")[1:]
    if fault == "metadata":
        files = [".git"]
    gitfile = (case.b / ".git").read_bytes()
    try:
        case.drive("implementation", files=files, authorize=authorized)
    except case.controller.Blocked:
        pass
    assert not any(r["message"].get("result", {}).get("success") for r in case.events("reply"))
    assert case.target.read_text() == ORIGINAL
    if fault in ("symlink", "hardlink"):
        assert alias.read_text() == ORIGINAL
    assert not (case.b / "other.txt").exists()
    assert (case.b / ".git").read_bytes() == gitfile


@pytest.mark.parametrize("with_family", [False, True])
def test_t07_measured_edit(case, with_family):
    import usage_capture as capture

    suffix = []
    if with_family:
        _, family = capture.history.capture_identity(case.a, create=True)
        assert family
        suffix.append(family)

    qualified = case.drive()
    assert qualified["status"] == "qualified" and qualified["observed"] == 1
    case.verify_private(qualified)
    assert not case.events("thread/start")[0]["params"].get("dynamicTools")
    qualification = {path for path, data in capture_journals(case.state) if data["runs"]}
    assert qualification
    case.edit = True
    completed = case.drive("implementation")
    assert completed["status"] == "completed" and completed["observed"] == 1
    case.verify_private(completed)
    events = completed["events"]
    assert [e for e in events if e in {"reserved", "entry", "edit", "stop", "completed"}] == [
        "reserved", "entry", "edit", "stop", "completed"]
    assert case.events("initialize")[-1]["params"]["capabilities"]["experimentalApi"] is True
    assert case.events("account/read")[-1]["params"]["refreshToken"] is False
    start = case.events("thread/start")[-1]["params"]
    assert start["sandbox"] == "read-only" and start["approvalPolicy"] == "never"
    assert start["allowProviderModelFallback"] is False and start["ephemeral"] is False
    features = start["config"]["features"]
    assert all(features[key] is False for key in ("apps", "hooks", "plugins"))
    tool, = start["dynamicTools"]
    assert tool["type"] == "function" and tool["name"] == "dvt_write"
    assert set(tool["inputSchema"]["properties"]) == {"path", "text"}
    assert any(r["params"].get("threadId") == case.session and r["params"].get("cursor") == "next"
               for r in case.events("experimentalFeature/list"))
    assert all(r["bound"] for r in case.events("armed"))
    entry = case.events("entry-at-peer")[-1]
    assert entry["open"] and entry["contents"] == ORIGINAL
    reply, = case.events("reply")
    assert reply["open"] and reply["contents"] == EDIT and case.target.read_text() == EDIT
    result = reply["message"]["result"]
    assert result["success"] is True and result["contentItems"][0]["type"] == "inputText"
    journal, = [p for p, data in capture_journals(case.state) if p not in qualification and data["runs"]]
    key = capture.history.digest(str(case.b))
    identity = capture.identifier("codex", case.session)
    turn = capture.identifier("codex", case.turn)
    expected = capture.history.digest(json.dumps([key, "codex", identity, turn, None] + suffix))
    proof = capture.check_phase(journal, case.b, "fixture", "phase-2", "codex", case.session,
                                expected, False)
    assert json.loads(proof)["observations"] == 1
    assert expected not in json.dumps(completed)
    assert any(case.session.encode() in p.read_bytes() for p in case.state.rglob("*") if p.is_file())


@pytest.mark.parametrize("fault", ["early-stop", "foreign-stop", "no-observation", "failed",
                                   "interrupted", "disconnect", "timeout", "unknown-dispatch"])
def test_t08_incomplete_turn(case, fault):
    assert case.drive()["status"] == "qualified"
    case.fault = fault
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    before = len(case.events("turn/start"))
    assert before == 2
    case.fault = ""
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    assert len(case.events("turn/start")) == before
    if fault == "interrupted":
        assert case.drive("recovery")["status"] == "completed"
        statuses = [run["status"] for _, data in capture_journals(case.state) for run in data["runs"]]
        assert "interrupted" in statuses and statuses.count("completed") == 2
    elif fault == "unknown-dispatch":
        with pytest.raises(case.controller.Blocked):
            case.drive("recovery")
        assert len(case.events("turn/start")) == before


@pytest.mark.parametrize("location", ["target", "sibling", "symlink", "public"])
def test_t09_unsafe_state(case, location):
    path = case.base / "alias"
    if location == "symlink":
        path.symlink_to(case.state)
    elif location == "public":
        path.mkdir()
        path.chmod(0o755)
    else:
        path = (case.b if location == "target" else case.a) / ".private"
    case.route["state"] = str(path)
    with pytest.raises(case.controller.Blocked):
        case.drive()
    assert not case.events("launch")
    if location in ("target", "sibling"):
        assert not path.exists()


def test_t09_server_error_redacted(case, capsys):
    case.fault = "server-error"
    with pytest.raises(case.controller.Blocked) as refused:
        case.drive()
    out, err = capsys.readouterr()
    case.verify_private([str(refused.value), out, err])


@pytest.mark.parametrize("field,value", [("files", ["../escape"]), ("files", ["/outside"]),
                                         ("reviews", -1), ("reviews", True), ("purpose", "review")])
def test_t02_invalid_work(case, field, value):
    with pytest.raises(case.controller.Blocked):
        case.drive(**{field: value})
    assert not case.events("turn/start")


def test_t04_reused_turn(case):
    assert case.drive()["status"] == "qualified"
    assert case.drive("implementation")["status"] == "completed"
    case.fault, case.edit = "replay", True
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    assert case.target.read_text() == ORIGINAL


@pytest.mark.parametrize("damage", ["missing", "foreign", "stale-turn", "wrong-role"])
def test_t04_damaged_entry(case, monkeypatch, damage):
    import usage_capture as capture

    assert case.drive()["status"] == "qualified"
    original = capture.hook

    def damaged(location, harness, event, trace_root):
        if event["hook_event_name"] == "UserPromptSubmit":
            if damage == "missing":
                return
            if damage == "foreign":
                capture.arm(location, case.a, "fixture", "phase-2", "implementation")
                event = event | {"cwd": str(case.a)}
            if damage == "stale-turn":
                event = event | {"turn_id": "old-turn"}
            if damage == "wrong-role":
                capture.arm(location, case.b, "fixture", "phase-2", "review")
        return original(location, harness, event, trace_root)

    monkeypatch.setattr(capture, "hook", damaged)
    # Also cover an adapter importing hook directly from the capture module.
    for name, function in list(vars(case.controller).items()):
        if function is original:
            monkeypatch.setattr(case.controller, name, damaged)
    case.edit = True
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    assert case.target.read_text() == ORIGINAL


def test_t06_qualification_cannot_write(case):
    case.edit = True
    try:
        case.drive()
    except case.controller.Blocked:
        pass
    assert not case.events("thread/start")[0]["params"].get("dynamicTools")
    assert case.target.read_text() == ORIGINAL


def test_t09_corrupt_retained_state(case):
    assert case.drive()["status"] == "qualified"
    journal, = [p for p, data in capture_journals(case.state) if data["runs"]]
    journal.write_text(PRIVATE)
    with pytest.raises(case.controller.Blocked) as refused:
        case.drive()
    case.verify_private(str(refused.value))
    assert journal.read_text() == PRIVATE


def test_t03_crash_with_reservation(case):
    blocked = case.controller.Blocked
    case.fault = "crash-at-launch"
    proc = multiprocessing.get_context("fork").Process(target=case.drive)
    proc.start()
    try:
        proc.join(8)
        assert proc.exitcode == 23
    finally:
        if proc.is_alive():
            proc.kill()
            proc.join()
    case.fault = ""
    with pytest.raises(blocked):
        case.drive()
    assert not case.events("launch")


@pytest.mark.parametrize("fault", ["trace-model", "trace-session"])
def test_t04_confirmation_matches_native_source(case, fault):
    case.fault = fault
    with pytest.raises(case.controller.Blocked):
        case.drive()


def test_t06_late_write(case):
    assert case.drive()["status"] == "qualified"
    case.fault = "late-edit"
    try:
        case.drive("implementation")
    except case.controller.Blocked:
        pass
    assert case.target.read_text() == ORIGINAL
    assert not any(r["message"].get("result", {}).get("success") for r in case.events("reply"))


@pytest.mark.parametrize("fault", ["external-mcp", "unknown-effective", "changed-stage", "account-update"])
def test_extension_refused_before_dispatch(case, fault):
    case.fault = fault
    with pytest.raises(case.controller.Blocked):
        case.drive()
    assert not case.events("turn/start")


def test_recover_matching_terminal_without_usage(case):
    assert case.drive()["status"] == "qualified"
    case.fault = "no-observation"
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    case.fault = ""
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    assert case.drive("recovery")["status"] == "completed"


def test_truncated_ledger_cannot_reset_cap(case):
    assert case.drive()["status"] == "qualified"
    book = case.state / "controller.json"
    stored = json.loads(book.read_bytes())
    stored["attempts"].clear()
    book.write_text(json.dumps(stored))
    with pytest.raises(case.controller.Blocked):
        case.drive()
    assert len(case.events("launch")) == 1


def test_changed_parent_during_authorization(case):
    assert case.drive()["status"] == "qualified"
    case.edit, case.edit_path = True, "sub/note.txt"
    outside = case.a / "outside"
    outside.mkdir()
    original = outside / "note.txt"
    original.write_text(ORIGINAL)
    parent = case.b / "sub"
    parent.mkdir()

    def switch_parent(route, work):
        if len(case.events("entry-at-peer")) == 2:
            parent.rename(case.b / "old")
            parent.symlink_to(outside)
        return True

    with pytest.raises(case.controller.Blocked):
        case.drive("implementation", files=[case.edit_path], authorize=switch_parent)
    assert original.read_text() == ORIGINAL
    assert not (case.b / "old/note.txt").exists()


def test_deadline_with_full_input_pipe(case):
    import time

    case.fault = "stall-input"
    case.route["timeout"] = 1
    start = time.monotonic()
    with pytest.raises(case.controller.Blocked, match="deadline"):
        case.drive(prompt="x" * (1024 * 1024))
    assert time.monotonic() - start < 5
    assert case.events("mcpServerStatus/list") and not case.events("turn/start")


def test_recover_no_edit_qualification(case):
    case.fault = "interrupted"
    with pytest.raises(case.controller.Blocked):
        case.drive()
    case.fault = ""
    with pytest.raises(case.controller.Blocked):
        case.drive("recovery", files=["note.txt"])
    assert case.drive("recovery", files=[])["status"] == "qualified"
    assert not case.events("thread/start")[-1]["params"]["dynamicTools"]
    assert case.drive("implementation")["status"] == "completed"


@pytest.mark.parametrize("fault", ["lazy-valid", "lazy-missing", "lazy-id", "lazy-cwd",
                                   "lazy-cli_version", "lazy-model_provider"])
def test_t11_lazy_trace_before_edit(case, fault):
    assert case.drive()["status"] == "qualified"
    case.fault, case.edit = fault, True
    if fault == "lazy-missing":
        case.route["timeout"] = 2
    if fault == "lazy-valid":
        assert case.drive("implementation")["status"] == "completed"
        assert case.target.read_text() == EDIT
    else:
        with pytest.raises(case.controller.Blocked):
            case.drive("implementation")
        assert case.target.read_text() == ORIGINAL
        assert not case.events("reply")
    if fault != "lazy-missing":
        assert case.events("partial-header") == [dict(event="partial-header", contents=ORIGINAL)]
    assert len(case.events("turn/start")) == 2
    assert len(case.events("entry-at-peer")) == 2 and case.events("entry-at-peer")[-1]["open"]


def test_t11_live_effective_flags(case):
    case.fault = "live-features"
    assert case.drive()["status"] == "qualified"
    assert case.events("thread/start")[0]["params"]["config"]["features"]["plugins"] is False


@pytest.mark.parametrize("fault", ["missing-hooks", "unsafe-name", "wrong-stage"])
def test_feature_diagnostic(case, fault):
    case.route.update(max_turns=1, max_startups=2)
    if fault == "missing-hooks":
        case.fault = fault
        expected = "hooks (missing)"
    elif fault == "unsafe-name":
        case.identity = dict(thread_flags=[dict(name=PRIVATE, stage=PRIVATE, enabled=True)])
        expected = "<invalid name> (unknown)"
    else:
        case.identity = dict(global_flags=[dict(name="analytics_plan_history", stage="experimental", enabled=True)])
        expected = "analytics_plan_history (experimental)"
    with pytest.raises(case.controller.Blocked) as failure:
        case.drive()
    case.verify_private(str(failure.value))
    assert expected in str(failure.value) and "Requalify" in str(failure.value)
    assert not case.events("turn/start")
    assert review_attempts(case)[0]["charge"] == "startup"


@pytest.mark.parametrize("fault", ["mcp-disabled", "mcp-active", "mcp-unknown", "mcp-tools",
                                   "mcp-resourceTemplates", "mcp-resources", "mcp-malformed",
                                   "mcp-undiscovered", "mcp-truncated", "mcp-capabilities"])
def test_t11_inherited_servers(case, fault):
    case.fault = fault
    if fault == "mcp-disabled":
        assert case.drive()["status"] == "qualified"
    else:
        with pytest.raises(case.controller.Blocked):
            case.drive()
        assert not case.events("turn/start")
    requests = case.events("mcpServerStatus/list")
    assert all(r["params"].get("detail") == "full" for r in requests)
    assert [r["params"].get("cursor") for r in requests] == [None, "next", None, "next"]
    overrides = case.events("thread/start")[0]["params"]["config"]["mcp_servers"]
    assert overrides == {name: {"enabled": False, "command": "/usr/bin/false"} for name in ("local-a", "local-b")}


def test_t11_wrong_header_blocks_completion_without_edit(case):
    case.fault = "lazy-id"
    with pytest.raises(case.controller.Blocked):
        case.drive()
    assert case.events("entry-at-peer")[0]["open"]
    assert json.loads((case.state / "controller.json").read_bytes())["attempts"][0]["status"] != "qualified"


def review_attempts(case):
    return json.loads((case.state / "controller.json").read_bytes())["attempts"]


def test_preflight_reordered_catalog(case):
    case.fault = "mcp-disabled"
    case.drive()
    case.fault = "mcp-reordered"
    assert case.drive("implementation")["status"] == "completed"


@pytest.mark.parametrize("fault,category", [("mcp-changed", "registrations"), ("live-features", "flags")])
def test_preflight_drift_and_resume(case, fault, category):
    case.route.update(max_turns=2, max_startups=3)
    case.fault = "mcp-disabled"
    case.drive()
    case.fault = fault
    with pytest.raises(case.controller.Blocked, match=category) as failure:
        case.drive("implementation")
    before = review_attempts(case)
    assert before[-1]["status"] == "refused" and before[-1]["charge"] == "startup"
    assert len(case.events("turn/start")) == 1
    case.verify_private(str(failure.value))
    assert PRIVATE not in (case.state / "controller.json").read_text()
    case.fault = "mcp-disabled"
    assert case.drive("implementation")["status"] == "completed"
    assert review_attempts(case)[:-1] == before
    with pytest.raises(case.controller.Blocked, match="cap"):
        case.drive("implementation")


@pytest.mark.parametrize("startups", [None, 3])
def test_preflight_limits_survive_restart(case, startups):
    case.route.update(max_turns=2)
    if startups:
        case.route["max_startups"] = startups
    case.drive()
    case.fault = "mcp-disabled"
    for _ in range((startups or 2) - 1):
        with pytest.raises(case.controller.Blocked, match="registrations"):
            case.drive("implementation")
    before = review_attempts(case)
    case.fault = ""
    case.route.update(max_turns=50, max_startups=50)
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    assert review_attempts(case) == before and len(case.events("turn/start")) == 1


def test_completed_batch_retained_under_continuing_authority(case):
    case.route["max_turns"] = 2
    parent = case.state.parent
    approved = case.route.copy()

    def covered(route, work):
        return (Path(route["state"]).parent == parent and route == approved | {"state": route["state"]}
                and work["milestone"] == "fixture" and work["phase"] == "phase-2")

    assert case.drive(authorize=covered)["status"] == "qualified"
    assert case.drive("implementation", authorize=covered)["status"] == "completed"
    original = case.state
    retained = {p: p.read_bytes() for p in original.glob("*.json")}
    with pytest.raises(case.controller.Blocked, match="cap"):
        case.drive("implementation", authorize=covered)

    case.state = parent / "correction"
    case.state.mkdir(mode=0o700)
    case.route["state"] = str(case.state)
    with pytest.raises(case.controller.Blocked):
        case.drive(authorize=covered, phase="phase-3")
    assert case.drive(authorize=covered)["status"] == "qualified"
    assert case.drive("implementation", authorize=covered)["status"] == "completed"
    assert len(case.events("turn/start")) == 4
    assert retained == {p: p.read_bytes() for p in original.glob("*.json")}


def test_preflight_uncertain_still_charged(case):
    case.route.update(max_turns=2, max_startups=8)
    case.drive()
    case.fault = "unknown-dispatch"
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    assert review_attempts(case)[-1]["status"] == "uncertain"
    review_settle(case, review_confirmation(case))
    with pytest.raises(case.controller.Blocked, match="cap"):
        case.drive("recovery")
    assert len(case.events("turn/start")) == 2


def review_confirmation(case):
    history = case.controller.history
    rows = review_attempts(case)
    return dict(attempt=len(rows), row_sha256=history.digest(history.serialize(rows[-1])),
                driver_stopped=True, effects_known=True, spend_reconciled=True,
                files_audited=True, authorized=True, evidence_sha256=history.digest("fixture audit"))


def review_settle(case, proof, **work):
    recovery = dict(milestone="fixture", phase="phase-2", purpose="recovery",
                    prompt=PRIVATE, files=["note.txt"], reviews=0)
    case.controller.settle(case.route, recovery | work, lambda route, unit: proof)


@pytest.mark.parametrize("fault", ["disconnect", "timeout", "denied", "invalid-session", "unknown-dispatch",
                                   "crash-at-launch"])
def test_review_settled_recovery(case, fault):
    case.route["max_turns"] = 3
    case.drive()
    case.edit, case.edit_path = fault == "denied", "other.txt"
    case.fault = fault
    if fault == "crash-at-launch":
        proc = multiprocessing.get_context("fork").Process(target=case.drive, args=("implementation",))
        proc.start()
        proc.join(8)
        assert proc.exitcode == 23
    else:
        with pytest.raises(case.controller.Blocked):
            case.drive("implementation")
    before = review_attempts(case)
    expected_status = {"crash-at-launch": "reserved", "invalid-session": "starting"}.get(fault, "uncertain")
    assert before[-1]["status"] == expected_status
    assert ("run" in before[-1]) == (fault in {"denied", "timeout", "disconnect"})
    assert len(case.events("turn/start")) == (2 if expected_status == "uncertain" else 1)
    proof = review_confirmation(case)
    case.fault, case.edit = "", False
    for purpose in ("implementation", "recovery", "qualification"):
        with pytest.raises(case.controller.Blocked):
            case.drive(purpose)
    for invalid in (None, True, proof | {"attempt": 1}, proof | {"row_sha256": "0"*64},
                    proof | {"driver_stopped": False}, proof | {"effects_known": 1},
                    proof | {"spend_reconciled": False}, proof | {"files_audited": False},
                    proof | {"authorized": False}, proof | {"evidence_sha256": ""}):
        with pytest.raises(case.controller.Blocked):
            review_settle(case, invalid)
    with pytest.raises(case.controller.Blocked):
        review_settle(case, proof, phase="phase-1")
    assert review_attempts(case) == before
    review_settle(case, proof)
    with pytest.raises(case.controller.Blocked):
        review_settle(case, proof)
    after = review_attempts(case)
    assert len(after) == len(before) and after[0] == before[0] and after[-1]["status"] == "gap"
    if "run" in before[-1]:
        run, = json.loads((case.state / "implementation.json").read_bytes())["runs"]
        assert run["id"] == before[-1]["run"] and run["status"] == "interrupted"
    assert case.drive("recovery")["status"] == "completed"
    case.route["max_turns"] = 30
    with pytest.raises(case.controller.Blocked, match="cap"):
        case.drive("implementation")


@pytest.mark.parametrize("change", ["account", "executable"])
@pytest.mark.parametrize("purpose", ["qualification", "implementation"])
def test_review_gap_route_change(case, change, purpose):
    if purpose == "implementation":
        case.drive()
    case.fault = "interrupted"
    with pytest.raises(case.controller.Blocked):
        case.drive(purpose)
    case.fault = ""
    if change == "account":
        case.account = "second@example.invalid"
    else:
        replacement = case.base / "replacement"
        replacement.write_bytes(Path(case.route["executable"]).read_bytes())
        replacement.chmod(0o700)
        case.route["executable"] = str(replacement)
    with pytest.raises(case.controller.Blocked):
        case.drive("recovery", files=[] if purpose == "qualification" else ["note.txt"])
    with pytest.raises(case.controller.Blocked):
        case.drive("qualification", phase="phase-1")
    assert case.drive()["status"] == "qualified"
    assert not case.events("thread/start")[-1]["params"]["dynamicTools"]
    if purpose == "implementation":
        with pytest.raises(case.controller.Blocked):
            case.drive("implementation")
        with pytest.raises(case.controller.Blocked):
            case.drive("recovery", phase="phase-1")
        assert case.drive("recovery")["status"] == "completed"
    assert case.drive("implementation")["status"] == "completed"


@pytest.mark.parametrize("shared_root", [False, True])
def test_review_parent_now_owned_by_nested_repo(case, shared_root):
    case.drive()
    parent = case.b / "sub"
    parent.mkdir()
    case.edit, case.edit_path = True, "sub/note.txt"
    case.drive("implementation", files=[case.edit_path])
    target = parent / "note.txt"
    target.write_text(ORIGINAL)
    subprocess.run(["git", "init", "-q", parent], check=True)
    if shared_root:
        subprocess.run(["git", "-C", parent, "config", "core.worktree", str(case.b)], check=True)
        assert Path(subprocess.check_output(["git", "-C", parent, "rev-parse", "--show-toplevel"],
                                            text=True).strip()) == case.b
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation", files=[case.edit_path])
    assert target.read_text() == ORIGINAL


@pytest.mark.parametrize("boundary", ["dispatch", "edit"])
def test_review_branch_switched_by_authority(case, boundary):
    case.drive()
    case.edit = True

    def switch(route, work):
        if len(case.events("thread/start" if boundary == "dispatch" else "entry-at-peer")) == 2:
            subprocess.run(["git", "checkout", "-qB", "other"], check=True)
        return True

    with pytest.raises(case.controller.Blocked):
        case.drive("implementation", authorize=switch)
    assert case.target.read_text() == ORIGINAL
    if boundary == "dispatch":
        assert len(case.events("turn/start")) == 1


def test_review_private_directory_new_owner(case):
    case.drive()
    parent = case.base / "private"
    parent.mkdir()
    traces = parent / "sessions"
    traces.mkdir()
    case.route["trace_root"] = str(traces)
    case.drive()
    subprocess.run(["git", "init", "-q", parent], check=True)
    with pytest.raises(case.controller.Blocked):
        case.drive()
    assert len(case.events("launch")) == 2


@pytest.mark.parametrize("field", ["repo", "state", "trace_root", "model", "provider_prefix"])
def test_review_reject_route_before_charge(case, field):
    if field in ("model", "provider_prefix"):
        case.route["model"] = "claude-fable-5-2" if field == "model" else "openai/" + MODEL
    else:
        case.route[field] += "/"
    with pytest.raises(case.controller.Blocked):
        case.drive()
    assert not case.events("launch") and not list(case.state.iterdir())


def test_review_inspect_subdirectory(case, monkeypatch, capsys):
    sub = case.b / "sub"
    sub.mkdir()
    monkeypatch.chdir(sub)
    assert case.controller.main(["inspect", "--repo", str(case.b), "--client", "codex"]) == 1
    assert "root" in capsys.readouterr().err.lower()


def test_review_checkout_changes_at_replace(case, monkeypatch):
    case.drive()
    case.edit = True
    sync = os.fsync

    def switch(fd):
        sync(fd)
        if list(case.b.glob(".dvt-*")):
            subprocess.run(["git", "checkout", "-qB", "other"], check=True)

    monkeypatch.setattr(os, "fsync", switch)
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    assert case.target.read_text() == ORIGINAL


def test_review_legacy_gap_original_route(case):
    case.drive()
    case.fault = "interrupted"
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    # Version 0.2.17 bound the project and branch only in the route hash.
    path = case.state / "controller.json"
    book = json.loads(path.read_bytes())
    for row in book["attempts"]:
        for field in ("branch", "project", "reservation", "work_sha256", "trace_root"):
            row.pop(field, None)
    path.write_bytes(case.controller.history.serialize(book))
    cli = Path(case.route["executable"]).resolve()
    stat = cli.stat()
    original = dict(route=case.route.copy(), cli=str(cli), inode=stat.st_ino, mtime_ns=stat.st_mtime_ns)
    case.route["model"] = "o3"
    case.fault = ""
    work = dict(milestone="fixture", phase="phase-2", purpose="qualification", files=[], prompt=PRIVATE, reviews=0)
    with pytest.raises(case.controller.Blocked):
        case.controller.drive(case.route, work, lambda *_: True, prior_route=original | {"inode": 0})
    for purpose, expected in (("qualification", "qualified"), ("recovery", "completed")):
        work["purpose"] = purpose
        assert case.controller.drive(case.route, work, lambda *_: True, prior_route=original)["status"] == expected
    assert review_attempts(case)[:2] == book["attempts"]


def test_review_leaf_changed_before_replace(case, monkeypatch):
    case.drive()
    case.edit = True
    sync = os.fsync
    victim = case.b / "other.txt"
    victim.write_text(ORIGINAL)

    def change_leaf(fd):
        sync(fd)
        if list(case.b.glob(".dvt-*")):
            case.target.unlink()
            case.target.symlink_to(victim)

    monkeypatch.setattr(os, "fsync", change_leaf)
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    assert case.target.is_symlink() and victim.read_text() == ORIGINAL


PROTOCOL = SCRIPT.parents[3] / "tests/fixtures/codex-protocol"
ANSWERS = SCRIPT.parents[3] / ".planning/milestones/codex-usage-compatibility/notes/phase-1-corpus/expected.json"


def schemas(version="0.179.0"):
    return json.loads((PROTOCOL / f"{version}.json").read_bytes())["documents"]


def omit_thread(documents):
    for shape in (documents["ServerNotification.json"]["definitions"]["TurnCompletedNotification"],
                  documents["v2/TurnCompletedNotification.json"]):
        shape["required"].remove("threadId")


def install_probe(cli, version, documents, *, banner="", export=""):
    data = cli.with_suffix(".json")
    data.write_text(json.dumps(documents))
    cli.write_text(f"""#!{sys.executable} -I
import json, os, sys, time
from pathlib import Path
data = Path({str(data)!r})
with data.with_suffix(".calls").open("a") as log:
    print(json.dumps([sys.argv[1:], os.getcwd()]), file=log)
assert not any(k in os.environ for k in ('CODEX_HOME', 'CONTROLLER_FIXTURE_SECRET', 'OPENAI_API_KEY'))
assert Path.cwd() == Path.home().resolve()
if sys.argv[1:] == ['--version']:
    {banner or 'pass'}
    print('codex-cli {version}')
else:
    assert sys.argv[1:] == ['app-server', 'generate-json-schema', '--experimental', '--out', 'schema']
    root = Path('schema')
    root.mkdir()
    for name, document in json.loads(data.read_bytes()).items():
        path = root / name
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps(document))
    {export or 'pass'}
""")
    cli.chmod(0o700)


@pytest.mark.parametrize("side", ["dvtm"])
@pytest.mark.parametrize("story", [f"P{i}" for i in range(16)])
def test_inspect_codex_protocol(case, side, story):
    script = SCRIPTS.parents[2] / "plugins" / side / "skills/coders/scripts" / SCRIPT.name
    isolated = shutil.copytree(script.parent, case.base / side)
    cli = Path(case.route["executable"]).resolve()
    version = {"P4": "0.177.4", "P5": "0.180.1"}.get(story, "0.179.0")
    documents = schemas("0.177.4" if story == "P4" else "0.179.0")
    if story == "P5":
        entries = documents["ClientRequest.json"]["oneOf"]
        entries.reverse()
        entries.append(dict(properties=dict(method=dict(const="future")), description=PRIVATE))
    if story == "P10":
        omit_thread(documents)
    if story == "P11":
        for name in ("ServerNotification", "v2/TurnCompletedNotification", "v2/TurnStartedNotification"):
            documents[name + ".json"]["definitions"]["TurnStatus"]["enum"].append("paused")
    if story == "P12":
        documents["ServerRequest.json"]["oneOf"].append(dict(properties=dict(method=dict(const="item/tool/other"))))
    if story == "P13":
        documents["ClientRequest.json"]["oneOf"].pop(3)
    banner = {"P6": f"sys.exit(127) if print({PRIVATE!r},file=sys.stderr) is None else None",
              "P7": f"print({PRIVATE!r})"}.get(story)
    export = {"P8": "time.sleep(15)", "P9": "(root/'bad').symlink_to(data)", "P14": f"sys.exit({PRIVATE!r})",
              "P15": """(root/'bad').write_text('{"method":1,"method":2}')"""}.get(story)
    install_probe(cli, version, documents, banner=banner, export=export)
    expected = json.loads(ANSWERS.read_bytes())["inspection"][story]
    extra = [] if story == "P0" else ["--executable", "codex" if story == "P3" else case.route["executable"]]
    result = subprocess.run([sys.executable, "-E", "-s", "-B", isolated / SCRIPT.name,
                             "inspect", "--repo", case.b, "--client", "codex", *extra],
                            cwd=case.a if story == "P2" else case.b, capture_output=True, text=True,
                            env=dict(os.environ, PATH=str(cli.parent) + os.pathsep + os.defpath))
    assert [result.returncode, result.stdout, result.stderr] == expected[:3]
    log = cli.with_suffix(".calls")
    calls = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
    assert [args[0] for args, _ in calls] == ["--version"] * expected[3] + ["app-server"] * expected[4]
    assert all(not Path(cwd).exists() for _, cwd in calls)
    assert not list(case.state.iterdir()) and not case.events("launch")
    assert {p.name for p in case.b.iterdir()} == {".git", "note.txt"}


@pytest.mark.parametrize("fault", [
    "banner", "schema", "thread-version", "thread-missing", "header-version",
    "lazy-cli_version", "retarget", "changed", "revoked",
])
def test_codex_route_identity(case, fault):
    link = Path(case.route["executable"])
    cli = link.resolve()
    documents = schemas()
    if fault == "schema":
        omit_thread(documents)
    install_probe(cli, "0.179.0", documents)
    if fault != "banner":
        case.route["version"] = "0.179.0"
    implementation = fault in {"changed", "lazy-cli_version"}
    if implementation:
        case.drive()
        case.edit = True
    if fault == "changed":
        cli.write_text(cli.read_text() + "\n")
    case.fault = fault
    calls = []

    def authorize(*args):
        calls.append(1)
        if fault == "retarget" and len(calls) == 2:
            other = cli.with_name("other")
            shutil.copy2(cli, other)
            link.unlink()
            link.symlink_to(other)
        return fault != "revoked"

    with pytest.raises(case.controller.Blocked) as problem:
        case.drive("implementation" if implementation else "qualification", authorize=authorize)
    case.verify_private(str(problem.value))
    if fault in {"schema", "banner", "revoked"}:
        assert not list(case.state.iterdir()) and not case.events("launch")
        if fault == "banner":
            assert str(problem.value) == "Select the approved executable version."
            assert len(cli.with_suffix(".calls").read_text().splitlines()) == 1
        if fault == "schema":
            assert str(problem.value) == "Unsupported Codex turn event format."
        if fault == "revoked":
            assert not cli.with_suffix(".calls").exists()
    elif fault == "changed":
        assert len(review_attempts(case)) == len(case.events("launch")) == 1
    elif fault == "lazy-cli_version":
        assert review_attempts(case)[-1]["status"] == "uncertain"
    else:
        assert not case.events("turn/start")
        assert review_attempts(case)[-1]["status"] == "refused"
        assert len(case.events("launch")) == int(fault != "retarget")
    assert case.target.read_text() == ORIGINAL


@pytest.mark.parametrize("fault", [
    "0.177.4", "0.179.0", "early-start", "reply-only", "lazy-valid",
    "foreign-stop", "missing-id", "paused", "early-foreign", "start-status", "terminal-error",
    "snapshot", "wrong-turn", "missing-response", "trace-model", "trace-session", "no-observation",
    "counter:reasoning_output_tokens:4", "counter:cached_input_tokens:13", "counter:cache_write_input_tokens:1",
    *[f"counter:{key}:{value}" for key in ("input_tokens", "cached_input_tokens", "output_tokens")
      for value in ("missing", "-1", "true")],
])
def test_codex_usage_evidence(case, fault):
    version = "0.177.4" if fault == "0.177.4" else "0.179.0"
    case.route["version"] = version
    install_probe(Path(case.route["executable"]).resolve(), version, schemas(version))
    case.fault = fault
    if fault in ("0.177.4", "0.179.0", "early-start", "reply-only", "lazy-valid"):
        assert case.drive()["observed"] == 1
        case.edit = True
        assert case.drive("implementation") == dict(status="completed", observed=1,
            events=["reserved", "entry", "edit", "stop", "completed"])
        assert case.target.read_text() == EDIT
        assert [row["status"] for row in review_attempts(case)] == ["qualified", "completed"]
        return
    with pytest.raises(case.controller.Blocked):
        case.drive()
    uncertain = {"foreign-stop", "missing-id", "paused", "early-foreign", "start-status", "terminal-error"}
    row, = review_attempts(case)
    assert row["charge"] == "turn" and row["status"] == ("uncertain" if fault in uncertain else "gap")
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    assert review_attempts(case) == [row] and case.target.read_text() == ORIGINAL


@pytest.mark.parametrize("fault", [
    "budget", "excess", "timeout", "descendant", "root-link", "loop", "nested-link",
    "fifo", "hard-link", "encoding", "nonfinite", "overflow", "external",
    "files", "files-plus", "bytes", "bytes-plus", "runtime", "control", "unsafe-path",
])
def test_inspect_codex_protocol_limits(case, fault, monkeypatch):
    cli = Path(case.route["executable"]).resolve()
    size = 65536 - len(b"codex-cli 0.179.0\n") - 32768
    snippets = {
        "root-link": "root.rename('real'); root.symlink_to('real')",
        "loop": "(root/'v2/loop').symlink_to('..')",
        "nested-link": "(root/'v2/outside').symlink_to(data)",
        "fifo": "os.mkfifo(root/'fifo')",
        "hard-link": "os.link(data, root/'linked')",
        "encoding": "(root/'bad').write_bytes(bytes([255]))",
        "nonfinite": """(root/'bad').write_text('{"x":NaN}')""",
        "overflow": """(root/'bad').write_text('{"x":1e999}')""",
        "external": """(root/'bad').write_text('{"$ref":"../outside"}')""",
        "timeout": "time.sleep(8)",
        "descendant": "time.sleep(8) if os.fork() == 0 else sys.exit(0)",
        "unsafe-path": "assert all(os.path.isabs(p) and p != " + repr(str(case.b)) +
                       " for p in os.get_exec_path()); print('temporary warning',file=sys.stderr)",
    }
    banner = {"runtime": "sys.exit(127)", "control": "sys.stdout.write(chr(1))"}.get(fault)
    export = snippets.get(fault)
    if fault in ("budget", "excess"):
        banner = "sys.stderr.write('a'*32768)"
        export = f"sys.stdout.write('b'*{size + int(fault == 'excess')})"
    if fault.startswith("files"):
        count = 1024 + int(fault.endswith("plus")) - len(schemas())
        export = f"[(root/str(i)).write_text('{{}}') for i in range({count})]"
    if fault.startswith("bytes"):
        total = (16 << 20) + int(fault.endswith("plus"))
        export = f"size = {total} - sum(p.stat().st_size for p in root.rglob('*') if p.is_file()); " \
                 "(root/'limit').write_text('{}'.ljust(size))"
    if fault == "unsafe-path":
        monkeypatch.setenv("PATH", f".::{case.b}:" + os.defpath)
    install_probe(cli, "0.179.0", schemas(), banner=banner, export=export)
    timeout = fault in ("timeout", "descendant")
    deadline = time.monotonic() + (1.5 if timeout else 10)
    if fault in ("files", "bytes", "budget", "unsafe-path"):
        assert case.controller.probe_codex(cli, deadline=deadline)[2] == "0.179.0"
    else:
        expected = "P8" if timeout else {"control": "P7", "runtime": "P6"}.get(fault, "P9")
        with pytest.raises(case.controller.Blocked) as refused:
            case.controller.probe_codex(cli, deadline=deadline)
        assert str(refused.value) + "\n" == json.loads(ANSWERS.read_bytes())["inspection"][expected][2]
    calls = [json.loads(line) for line in cli.with_suffix(".calls").read_text().splitlines()]
    assert len(calls) == (1 if fault in ("runtime", "control") else 2)
    assert all(not Path(cwd).exists() for _, cwd in calls)
    assert not case.events("launch") and not list(case.state.iterdir())


@pytest.mark.parametrize("version,digest", [
    ("0.177.4", "b719d5ba3536073f47a7bfe7bb2d791375910702e346e65ed09c83ad608d4308"),
    ("0.179.0", "48d9f30bfd214352f0b8b0e21a178dd9f59da0d524a7e4c737f4932581c84b0d"),
])
def test_codex_protocol_exports(case, version, digest):
    controller = case.controller
    assert json.loads((PROTOCOL / f"{version}.json").read_bytes())["tree_sha256"] == digest
    original = schemas(version)
    canonical = json.dumps(original, sort_keys=True, separators=(",", ":")).encode()
    assert hashlib.sha256(canonical).hexdigest() == {
        "0.177.4": "cdf05e7e6e72ee495f62e63bba29b1f0fd4f999c2ee85f72e04fe4a33d4b28b2",
        "0.179.0": "6057b8fadfb6edd94a700bad137467152725e96ec74520a1dccd902f6ccb4e4c",
    }[version]

    def decision(docs):
        for group, observations in controller.protocol_facts(docs).items():
            if not controller.admits("codex_protocol", group, **observations):
                return group
        return "accepted"

    assert decision(original) == "accepted"
    for name in ("ClientRequest", "ClientNotification", "ServerRequest", "ServerNotification"):
        for index, entry in enumerate(original[name + ".json"]["oneOf"]):
            docs = deepcopy(original)
            docs[name + ".json"]["oneOf"].pop(index)
            method = entry["properties"]["method"]["enum"][0]
            expected = "events" if name == "ServerNotification" else "capabilities"
            if name == "ServerRequest" and method != "item/tool/call":
                expected = "accepted"
            assert decision(docs) == expected, method
    for name, doc in original.items():
        if name.endswith("Params.json") and name != "DynamicToolCallParams.json":
            docs = deepcopy(original)
            docs[name].setdefault("required", []).append("newInput")
            docs["ClientRequest.json"]["definitions"][Path(name).stem].setdefault("required", []).append("newInput")
            assert decision(docs) == "capabilities", name
    for name, definition, keys in [
        ("v1/InitializeParams", "ClientInfo", "version name"),
        ("v1/InitializeParams", "InitializeCapabilities", "experimentalApi"),
        ("v1/InitializeResponse", "", "userAgent"),
        ("v2/GetAccountParams", "", "refreshToken"),
        ("v2/GetAccountResponse", "", "account"),
        ("v2/ExperimentalFeatureListResponse", "ExperimentalFeature", "name enabled stage"),
        ("v2/ListMcpServerStatusResponse", "McpServerStatus",
         "name pluginId runtimeStatus tools resources resourceTemplates serverCapabilities toolsError"),
        ("v2/ThreadStartParams", "", "cwd model modelProvider approvalPolicy sandbox allowProviderModelFallback ephemeral config dynamicTools"),
        ("v2/ThreadStartResponse", "", "cwd model modelProvider approvalPolicy sandbox thread"),
        ("v2/ThreadStartResponse", "Thread", "id cwd cliVersion path"),
        ("v2/TurnStartParams", "", "threadId input"),
        ("v2/TurnStartResponse", "", "turn"),
        ("DynamicToolCallParams", "", "threadId turnId callId tool arguments"),
        ("DynamicToolCallResponse", "DynamicToolCallContentItems", "success contentItems"),
        *[("v2/" + kind + "List" + suffix, "", fields)
          for kind in ["ExperimentalFeature"] for suffix, fields in
          [("Params", "cursor threadId"), ("Response", "data nextCursor")]],
        ("v2/ListMcpServerStatusParams", "", "cursor threadId detail"),
        ("v2/ListMcpServerStatusResponse", "", "data nextCursor"),
        *[(name, "Turn", "id status error") for name in
          ("v2/TurnStartedNotification", "v2/TurnCompletedNotification", "v2/TurnStartResponse")],
    ]:
        for key in keys.split():
            for change in ("missing", "type", "required"):
                docs = deepcopy(original)
                shape = docs[name + ".json"]
                if definition:
                    shape = shape["definitions"][definition]
                if change == "required":
                    if key not in shape.get("required", []) or name == "DynamicToolCallResponse":
                        continue
                    shape["required"].remove(key)
                elif change == "type":
                    shape["properties"][key] = {"type": "integer"}
                else:
                    del shape["properties"][key]
                expected = "events" if name.endswith("Notification") else "capabilities"
                assert decision(docs) == expected, (name, key, change)
                # Challenge the field check independently of standalone disagreement.
                # Relaxing required on a sent field still permits our payload.
                if change == "required" and name.endswith("Params") and name != "DynamicToolCallParams":
                    continue
                if name.endswith(("Params", "Notification")) or definition == "Turn":
                    target = definition or Path(name).name
                    for document in docs.values():
                        if target in document.get("definitions", {}):
                            document["definitions"][target] = deepcopy(shape)
                    # A shared Turn mutation also invalidates both higher-priority events.
                    linked = "events" if target == "Turn" else expected
                    assert decision(docs) == linked, ("linked", name, key, change)
    docs = deepcopy(original)
    feature = docs["v2/ExperimentalFeatureListParams.json"]["properties"]
    feature["cursor"] = dict(anyOf=[dict(type="null"), dict(type="string")])
    feature["unused"] = dict(type="number")
    docs["v2/ListMcpServerStatusResponse.json"]["definitions"]["McpServerStatus"]["properties"]["serverCapabilities"] = dict(description="optional")
    assert decision(docs) == "accepted"
    for ref in ("#/definitions/Turn", "#/definitions/Missing", "../bad"):
        doc = deepcopy(original)
        doc["ServerNotification.json"]["definitions"]["Turn"] = {"$ref": ref}
        with pytest.raises((ValueError, KeyError)):
            controller.protocol_facts(doc)
    docs = deepcopy(original)
    variants = docs["ServerNotification.json"]["oneOf"]
    variants.append(variants[0])
    with pytest.raises(ValueError):
        controller.protocol_facts(docs)


@pytest.mark.parametrize("constraint", ["config", "envelope", "id", "selector"])
def test_codex_outbound_constraints(case, constraint):
    docs = schemas()
    if constraint == "config":
        config = docs["v2/ThreadStartParams.json"]["properties"]["config"]
        config.update(properties={"features": {"type": "string"}})
    elif constraint == "envelope":
        docs["ClientRequest.json"]["oneOf"][0]["maxProperties"] = 1
    elif constraint == "id":
        docs["ClientRequest.json"]["definitions"]["RequestId"]["enum"] = ["1"]
    else:
        docs["DynamicToolCallResponse.json"]["oneOf"][0]["properties"] = {"contentItems": {"maxItems": 0}}
    install_probe(Path(case.route["executable"]).resolve(), "0.177.4", docs)
    with pytest.raises(case.controller.Blocked, match="Missing or incompatible Codex capability"):
        case.drive()
    assert not case.events("launch") and not list(case.state.iterdir())


@pytest.mark.parametrize("side", ["dvtp", "dvtm", "drive"])
@pytest.mark.parametrize("variant,answer", [
    ("untagged", "P13"), ("free-tag", "P13"), ("optional-tag", "P13"),
    ("tool-input", "P13"), ("tool-output", "P13"),
    ("request-limit", "P13"), ("notification-input", "P13"), ("tool-result", "P13"),
    ("nested-input", "P13"), ("completion", "P10"), ("event-limit", "P10"),
])
def test_inspect_codex_protocol_close(case, side, variant, answer):
    docs = schemas()
    if variant in ("untagged", "free-tag", "optional-tag", "tool-input", "tool-output"):
        files = ("ClientRequest.json", "v2/TurnStartParams.json")
        name = "UserInput"
        alternative = {"type": "object", "properties": {"text": {"type": "string"}}}
        if variant == "untagged":
            alternative["required"] = ["text"]
        elif variant == "free-tag":
            alternative["properties"]["type"] = {"type": "string"}
        elif variant == "optional-tag":
            alternative["properties"]["type"] = {"enum": ["other"]}
        elif variant == "tool-input":
            files = ("ClientRequest.json", "v2/ThreadStartParams.json")
            name = "DynamicToolSpec"
            alternative = {"type": "object", "properties": {}}
        else:
            files = ("DynamicToolCallResponse.json",)
            name = "DynamicToolCallOutputContentItem"
            alternative = {"type": "object", "properties": {}}
        for file in files:
            docs[file]["definitions"][name]["oneOf"].append(alternative)
    elif variant == "request-limit":
        docs["ClientRequest.json"]["maxProperties"] = 1
    elif variant == "notification-input":
        docs["ClientNotification.json"]["required"] = ["jsonrpc"]
    elif variant == "tool-result":
        docs["DynamicToolCallResponse.json"]["additionalProperties"] = False
    elif variant == "nested-input":
        for obj in (docs["ClientRequest.json"]["definitions"]["InitializeParams"],
                    docs["v1/InitializeParams.json"]):
            obj["properties"]["capabilities"]["additionalProperties"] = False
    elif variant == "completion":
        for obj in (docs["ServerNotification.json"]["definitions"]["TurnCompletedNotification"],
                    docs["v2/TurnCompletedNotification.json"]):
            del obj["properties"]
    else:
        docs["ServerNotification.json"]["maxProperties"] = 1
    case.route["version"] = "0.179.0"
    cli = Path(case.route["executable"]).resolve()
    install_probe(cli, case.route["version"], docs)
    expected = json.loads(ANSWERS.read_bytes())["inspection"][answer]
    if side == "drive":
        with pytest.raises(case.controller.Blocked) as error:
            case.drive()
        assert str(error.value) + "\n" == expected[2]
    else:
        script = SCRIPTS.parents[2] / "plugins" / side / "skills/coders/scripts" / SCRIPT.name
        isolated = shutil.copytree(script.parent, case.base / side)
        run = subprocess.run([sys.executable, "-E", "-s", "-B", isolated / SCRIPT.name, "inspect",
                              "--repo", case.b, "--client", "codex", "--executable", cli],
                             capture_output=True, text=True)
        assert [run.returncode, run.stdout, run.stderr] == expected[:3]
    assert not case.events("launch") and not case.events("turn/start") and not list(case.state.iterdir())


@pytest.mark.parametrize("source", ["current", "parent", "linked-node"])
def test_probe_runtime_prefix(case, monkeypatch, source):
    # A package manager can itself be Git-managed. Only the external runtime is trusted.
    prefix = case.base / "prefix"
    runtime = prefix / "bin"
    runtime.mkdir(parents=True)
    (prefix / ".git").mkdir()
    (runtime / "node").symlink_to(sys.executable)
    decoy = case.b if source == "current" else case.a
    (decoy / "node").symlink_to("/usr/bin/false")
    if source == "linked-node":
        # Resolve an external PATH entry whose runtime lives inside a linked checkout.
        marker = case.a / "other"
        marker.write_text("#!/bin/sh\nexit 1\n")
        marker.chmod(0o700)
        decoy = case.base / "alias"
        decoy.mkdir()
        (decoy / "node").symlink_to(marker)
    monkeypatch.setenv("PATH", f".::{decoy}:{runtime}")
    cli = Path(case.route["executable"]).resolve()
    cli.write_text("#!/usr/bin/env node\n" + cli.read_text().split("\n", 1)[1])
    assert case.controller.probe_codex(cli, deadline=time.monotonic() + 10)[2] == "0.177.4"


def test_probe_cleanup_preserves_refusal(case, monkeypatch):
    cli = Path(case.route["executable"]).resolve()
    install_probe(cli, "0.179.0", schemas(), export="sys.stderr.write('x'*65537)")

    def inaccessible_group(*_):
        raise PermissionError

    monkeypatch.setattr(os, "killpg", inaccessible_group)
    with pytest.raises(case.controller.Blocked, match="Invalid Codex schema export"):
        case.controller.probe_codex(cli, deadline=time.monotonic() + 10)


@pytest.mark.parametrize("variation", [
    "TurnStatus", "AskForApproval", "SandboxMode", "McpServerStatusDetail",
    "ExperimentalFeatureStage", "email", "unused", "local-ref",
])
def test_protocol_equivalents(case, variation):
    docs = schemas()
    if variation == "email":
        account = docs["v2/GetAccountResponse.json"]["definitions"]["Account"]
        account["oneOf"][1]["properties"]["email"] = {"type": "string"}
    elif variation == "unused":
        tag = dict(type="string", enum=["future", "other"], deprecated=True)
        docs["ClientRequest.json"]["oneOf"].append(dict(properties=dict(method=tag)))
    elif variation == "local-ref":
        docs["unused.json"] = {"properties": {"$ref": {"type": "string"}, "child": {"$ref": "#"}}}
    else:
        for doc in docs.values():
            shape = doc.get("definitions", {}).get(variation)
            if shape is None:
                continue
            if variation == "ExperimentalFeatureStage":
                values = [v["enum"][0] for v in shape["oneOf"]]
                shape.clear()
                shape.update(type="string", enum=values)
            else:
                branches = shape.get("oneOf", [shape])
                split = [dict(type="string", enum=[value]) for v in branches for value in v.get("enum", [])]
                others = [v for v in branches if "enum" not in v]
                assert split
                shape.clear()
                shape.update(oneOf=split + others)
    cli = Path(case.route["executable"]).resolve()
    install_probe(cli, "0.179.0", docs)
    assert case.controller.probe_codex(cli, deadline=time.monotonic() + 10)[2] == "0.179.0"


def test_remaining_launches_across_phases(case):
    case.route["max_turns"] = 10
    assert case.drive(phase="phase-1")["status"] == "qualified"
    for _ in range(7):
        assert case.drive("implementation", phase="phase-1")["status"] == "completed"
    lookup = case.controller.remaining_launches
    work = dict(milestone="fixture", phase="phase-2", purpose="implementation", files=["note.txt"],
                prompt=PRIVATE, reviews=0)
    before = (case.state / "controller.json").read_bytes()
    assert lookup(case.route, work, lambda *_: True) == 2
    with pytest.raises(case.controller.Blocked):
        lookup(case.route, work, lambda *_: False)
    with pytest.raises(case.controller.Blocked):
        lookup(case.route, dict(work, milestone="other"), lambda *_: True)
    assert (case.state / "controller.json").read_bytes() == before
    for _ in range(2):
        assert case.drive("implementation")["status"] == "completed"
    with pytest.raises(case.controller.Blocked):
        lookup(case.route, work, lambda *_: True)


def test_remaining_launches_route_and_cost(case):
    from test_usage_progress import milestone_limits
    case.route["milestone_budget"] = milestone_limits(micro_usd=3)
    case.drive()
    work = dict(milestone="fixture", phase="phase-1", purpose="implementation", files=["note.txt"],
                prompt=PRIVATE, reviews=0)
    assert case.controller.remaining_launches(case.route, work, lambda *_: True) == 1


def test_roadmap_qualification_follows_route(case):
    case.drive(milestone="roadmap.18.1", phase="phase-18")
    assert case.drive("implementation", milestone="roadmap.18.6", phase="phase-18")["status"] == "completed"
