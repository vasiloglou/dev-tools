"""Phase 2 controller contract. All account data, turns and trace bytes are synthetic."""
from datetime import datetime, timezone
import importlib
import inspect
import json
import multiprocessing
import os
from pathlib import Path
import subprocess
import sys
import uuid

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
    trace = trace_root / f"rollout-{session}.jsonl"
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
        send(method="turn/completed", params=dict(threadId=session, turn=dict(
            id="foreign-turn" if fault == "foreign-stop" else turn, status=status)))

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
            usage_row("token_usage_record", dict(thread_id="other" if fault == "trace-session" else session,
                      turn_id=turn, root_turn_id=turn,
                      response_id="response-" + turn, model="gpt-4" if fault == "trace-model" else model,
                      content=options["private"],
                      usage=dict(input_tokens=12, cached_input_tokens=2, output_tokens=3,
                                 cache_write_input_tokens=0, reasoning_output_tokens=1)))
        terminal()
        if fault == "late-edit":
            edit()

    record("launch")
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
            result = dict(userAgent="codex-cli/0.177.4", platformFamily="unix", platformOs="macos")
        elif method == "account/read":
            result = dict(account=dict(type="apiKey" if fault == "api" else "chatgpt",
                                       email=options["account"], planType="pro"), requiresOpenaiAuth=True)
        elif method == "thread/start":
            cwd = str(repo.parent if fault == "cwd" else repo)
            if fault != "missing-trace":
                usage_row("session_meta", dict(id=session, cwd=cwd, cli_version="0.177.4",
                                               model_provider="openai"))
            result = dict(cwd=cwd, thread=dict(id=session, cwd=cwd, path=str(trace)),
                          sandbox=dict(type="workspaceWrite" if fault == "sandbox" else "readOnly",
                                       networkAccess=fault == "network"),
                          approvalPolicy="never", model="other-model" if fault == "model" else model,
                          modelProvider="other-provider" if fault == "provider" else "openai")
        elif method == "experimentalFeature/list":
            second = params.get("cursor") == "next"
            names = ("apps", "plugins") if second else ("hooks",)
            result = dict(data=[dict(name=n, enabled=n == fault) for n in names],
                          nextCursor=None if second else "next")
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
            send(id=message["id"], result=dict(turn=started))
            send(method="turn/started", params=dict(threadId=session, turn=started))
            # A real model produces its usage *after* submission. Synchronize the
            # synthetic row with the actual capture journal, without patching capture.
            deadline = time.monotonic() + 1.5
            while not matching_entry() and time.monotonic() < deadline:
                time.sleep(0.005)
            record("entry-at-peer", open=matching_entry(), contents=target.read_text())
            if fault == "disconnect":
                return
            if fault == "timeout":
                time.sleep(options["timeout"] + 0.5)
            if options["edit"]:
                edit()
            else:
                finish()
            continue
        else:
            send(id=message["id"], error=dict(code=-32601, message="unsupported method"))
            continue
        send(id=message["id"], result=result)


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
    cli.write_text('#!/bin/sh\n[ "$1" = "--version" ] || exit 97\necho "codex-cli 0.177.4"\n')
    cli.chmod(0o700)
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
        if program.name == "git":
            kwargs.setdefault("env", os.environ.copy())
            return real_popen(args, *rest, **kwargs)
        assert program.resolve() == Path(c.route["executable"]).resolve()
        if list(args[1:]) == ["--version"]:
            return real_popen(args, *rest, **kwargs)
        assert list(args[1:]) == ["--disable", "hooks", "--disable", "apps", "app-server", "--stdio"]
        assert "CONTROLLER_FIXTURE_SECRET" not in kwargs["env"]
        if c.fault == "crash-at-launch":
            os._exit(23)  # Forked fixture worker dies at the transport boundary.
        if c.fault != "replay":
            c.session, c.turn = str(uuid.uuid4()), str(uuid.uuid4())
        options = dict(c.route, log=str(c.log), session=c.session, turn=c.turn, account=c.account,
                       text=EDIT, private=PRIVATE, fault=c.fault, edit=c.edit, edit_path=c.edit_path)
        return real_popen([sys.executable, "-I", "-S", "-c", fake, json.dumps(options)], *rest, **kwargs)

    monkeypatch.setenv("CONTROLLER_FIXTURE_SECRET", PRIVATE)
    monkeypatch.setattr(subprocess, "Popen", popen)
    return c


@pytest.mark.parametrize("side", ["dvtp", "dvtm"])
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
        (case.a, case.b, "codex", None, ("checkout",)),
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
    ("reviews", -1), ("model", ""),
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


def test_t03_competing_final_reservation(case):
    case.route["max_turns"] = 1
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
                                   "network", "model", "provider", "missing-trace"])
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


def test_t07_measured_edit(case):
    import usage_capture as capture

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
    expected = capture.history.digest(json.dumps([key, "codex", identity, turn, None]))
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
