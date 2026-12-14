#!/usr/bin/env python3
"""Drive one authorized, measured Codex App Server turn from a trusted supervisor."""

import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import secrets
import select
import signal
import stat
import subprocess
import sys
import time
import uuid
from contextlib import ExitStack, contextmanager

import usage_capture as capture
import usage_accounting as history


VERSION = "0.177.4"
REQUIRED_OFF = {"hooks", "apps", "plugins"}
# Keep only local shell facilities and protections. Discover available keys on the
# pinned server so a newly enabled optional capability cannot enter a prompt.
LOCAL_FEATURES = {"shell_tool", "unified_exec", "credential_masking", "safe_image_decoder",
                  "use_linux_sandbox_bwrap", "windows_sandbox_service", "secret_auth_storage",
                  "sqlite", "enable_request_compression", "remote_models", "responses_websockets",
                  "responses_websockets_v2"}
PINNED_STAGES = dict.fromkeys(("terminal_resize_reflow", "worktrees", "tool_search_always_defer_mcp_tools",
                               "resize_all_images", "item_ids", "realtime_conversation", "tui_app_server"), "removed")
PINNED_STAGES["daemon_updates"] = "stable"
ROUTE = set("repo branch executable version model state trace_root producer max_turns timeout reviews".split())
WORK = set("milestone phase purpose prompt files reviews".split())
ENV = "PATH HOME USER LANG TMPDIR SHELL LC_ALL LOGNAME TERM".split()
WRITE = dict(type="function", name="dvt_write", description="Replace the contents of an approved file.",
             inputSchema=dict(type="object", required=["path", "text"], additionalProperties=False,
                              properties={key: {"type": "string"} for key in ("path", "text")}))


class Blocked(Exception):
    """A public, redacted pending condition."""


def require(ok, correction):
    if not ok:
        raise Blocked(correction)


def at_checkout(repo, branch):
    require(Path.cwd().resolve() == repo == history.git_owner(repo)
            and history.git(repo, "branch", "--show-current").decode().rstrip("\n") == branch,
            "Reopen the approved checkout and branch.")


def safe_name(name):
    return (isinstance(name, str) and name and "\0" not in name and
            all(part.casefold() not in {"", ".", "..", ".git"} for part in name.split("/")))


def validate(route, work):
    require(type(route) is dict and route.keys() == ROUTE and type(work) is dict and work.keys() == WORK,
            "Supply the supported route and work fields.")
    require(all(isinstance(route[k], str) and route[k].strip() for k in ROUTE - {"reviews", "max_turns", "timeout"})
            and history.MODEL.fullmatch(route["model"]) and route["version"] == VERSION and route["producer"] == "controller"
            and Path(route["executable"]).is_absolute()
            and type(route["max_turns"]) is int and route["max_turns"] > 0
            and type(route["timeout"]) in (int, float) and 0 < route["timeout"] <= 3600,
            "Select a supported bounded controller route.")
    require(type(work["reviews"]) is int and type(route["reviews"]) is int
            and 0 <= work["reviews"] <= route["reviews"], "Insufficient review capacity.")
    require(capture.SLUG.fullmatch(work["milestone"]) and capture.PHASE.fullmatch(work["phase"])
            and work["purpose"] in {"qualification", "implementation", "recovery"}
            and isinstance(work["prompt"], str) and work["prompt"].strip()
            and type(work["files"]) is list and all(map(safe_name, work["files"]))
            and (work["purpose"] != "qualification" or not work["files"]), "Supply scoped work.")
    repo = Path(route["repo"])
    at_checkout(repo, route["branch"])
    state, traces = (Path(route[k]) for k in ("state", "trace_root"))
    roots = history.worktree_roots(repo)
    for directory in (state, traces):
        require(directory.resolve(strict=True) == directory and directory.is_dir()
                and history.git_owner(directory) is None and all(not directory.is_relative_to(r) for r in roots),
                "Select canonical directories outside all worktrees.")
    require(not state.is_relative_to(traces) and not traces.is_relative_to(state)
            and state.stat().st_uid == os.getuid() and not state.stat().st_mode & 0o077,
            "Select a separate owner-private state directory.")


def replace_file(root, relative, data, authorize_edit=None):
    """Replace at an anchored parent descriptor, including across authority rechecks."""
    path = root / relative
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    with ExitStack() as stack:
        directory = os.open(root, flags)
        stack.callback(os.close, directory)
        for part in Path(relative).parts[:-1]:
            directory = os.open(part, flags, dir_fd=directory)
            stack.callback(os.close, directory)

        def check_parent():
            require(path.parent.resolve() == path.parent and
                    os.path.samestat(path.parent.stat(), os.fstat(directory)), "Recheck the approved directory.")

        check_parent()
        mode = 0o600
        if authorize_edit is not None:
            authorize_edit()
            check_parent()
            require(history.git_owner(path.parent) == root, "Select a file in the approved checkout.")
            try:
                info = os.stat(path.name, dir_fd=directory, follow_symlinks=False)
            except FileNotFoundError:
                mode = 0o644
            else:
                require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
                        and not os.path.samestat(info, (root / ".git").stat()),
                        "Select a regular unaliased project file.")
                mode = info.st_mode & 0o777
        pending = ".dvt-" + secrets.token_hex(16)
        fd = os.open(pending, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=directory)
        try:
            with os.fdopen(fd, "wb") as out:
                out.write(data)
                os.fchmod(out.fileno(), mode)
                out.flush()
                os.fsync(out.fileno())
            check_parent()
            os.replace(pending, path.name, src_dir_fd=directory, dst_dir_fd=directory)
            os.fsync(directory)
        finally:
            try:
                os.unlink(pending, dir_fd=directory)
            except FileNotFoundError:
                pass


def save(state, book):
    replace_file(state, "controller.json", history.serialize(book))


@contextmanager
def ledger(state, limit):
    lock = state / "controller.lock"
    fd = os.open(lock, os.O_CREAT | os.O_NOFOLLOW | os.O_RDWR, 0o600)
    with os.fdopen(fd, "rb+") as stream:
        try:
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise Blocked("Another supervisor holds the controller reservation.") from None
        for path in state.iterdir():
            info = path.lstat()
            require(stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid() and info.st_nlink == 1
                    and not info.st_mode & 0o077 and path.name in {
                        lock.name, "controller.json", "qualification.json", "qualification.json.lock",
                        "implementation.json", "implementation.json.lock"}, "Inspect private controller state.")
        marker = stream.read(2)
        if not marker:
            require(set(state.iterdir()) == {lock}, "Reconcile the existing private state.")
            stream.write(b"1")
            stream.flush()
            os.fsync(stream.fileno())
            book = dict(version=1, limit=limit, attempts=[])
            save(state, book)
        else:
            require(marker == b"1", "Inspect the retained launch marker.")
            book = history.decode((state / "controller.json").read_bytes())
        require(book.keys() == {"version", "limit", "attempts"} and book["version"] == 1
                and type(book["limit"]) is int and type(book["attempts"]) is list,
                "Inspect the retained launch ledger.")
        # Account for every retained run. A truncated ledger cannot open a new
        # budget while its journal still contains evidence of earlier launches.
        runs = {}
        for name in ("qualification.json", "implementation.json"):
            for run in history.read_capture_state(state / name)["runs"]:
                key = (name, run["id"])
                require(key not in runs, "Reconcile duplicate journal records.")
                runs[key] = run
        for row in book["attempts"]:
            status = row["status"]
            require(status in {"qualified", "completed", "gap", "refused"},
                    "Reconcile the uncertain launch before dispatch.")
            if status == "refused":
                require("run" not in row, "Reconcile the refused launch.")
                continue
            run = runs.pop((row["journal"], row["run"]))
            require(run["milestone"] == row["milestone"] and run["phase"] == row["phase"]
                    and run["worktree"] == history.digest(row["repo"])
                    and run["session"] == capture.identifier("codex", row["session"])
                    and run["turn"] == capture.identifier("codex", row["turn"])
                    and run["role"] == "implementation", "Reconcile mismatched private evidence.")
            if status != "gap":
                require((status == "qualified") == (row["journal"] == "qualification.json")
                        and run["status"] == "completed" and run["measurement"] == "observed"
                        and not any(run["issues"].values()) and run["observations"]
                        and all(r["model"] == row["model"] for r in run["observations"]),
                        "Reconcile missing completion evidence.")
        require(not runs, "Reconcile the retained journal with the launch ledger.")
        require(len(book["attempts"]) < min(limit, book["limit"]), "Controller launch cap reached.")
        yield book


class Peer:
    """Nonblocking newline framing with one deadline across all reads and writes."""

    def __init__(self, process, deadline):
        self.proc = process
        self.deadline = deadline
        self.serial = 0
        self.buffer = bytearray()
        for stream in (process.stdin, process.stdout):
            os.set_blocking(stream.fileno(), False)

    def ready(self, write):
        left = self.deadline - time.monotonic()
        require(left > 0, "Controller deadline reached.")
        read, writable, _ = select.select([] if write else [self.proc.stdout],
                                          [self.proc.stdin] if write else [], [], left)
        require(read or writable, "Controller deadline reached.")

    def send(self, message):
        data = memoryview(json.dumps(message).encode() + b"\n")
        while data:
            self.ready(True)
            try:
                sent = os.write(self.proc.stdin.fileno(), data)
            except BlockingIOError:
                continue
            data = data[sent:]

    def read(self):
        require(time.monotonic() < self.deadline, "Controller deadline reached.")
        while b"\n" not in self.buffer:
            self.ready(False)
            try:
                chunk = os.read(self.proc.stdout.fileno(), 65536)
            except BlockingIOError:
                continue
            require(chunk and len(self.buffer) + len(chunk) <= (16 << 20), "Controller stream unavailable.")
            self.buffer.extend(chunk)
        line, _, rest = self.buffer.partition(b"\n")
        self.buffer = rest
        return history.decode(line)

    def call(self, method, **params):
        self.serial += 1
        self.send(dict(id=self.serial, method=method, params=params))
        while True:
            message = self.read()
            if "method" in message and "id" not in message:
                require(message["method"] not in {"turn/completed", "item/tool/call", "error"},
                        "Unexpected lifecycle before response.")
                continue
            require(type(message.get("id")) is int and message["id"] == self.serial and "method" not in message
                    and isinstance(message.get("result"), dict) and "error" not in message,
                    "App Server refused the requested operation.")
            return message["result"]


@contextmanager
def connect(cli, repo, env, deadline):
    proc = subprocess.Popen([cli, "--disable", "hooks", "--disable", "apps", "app-server", "--stdio"],
                            cwd=repo, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, start_new_session=True)
    try:
        yield Peer(proc, deadline)
    finally:
        proc.stdin.close()
        proc.stdout.close()
        try:
            proc.wait(timeout=0.25)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            except PermissionError:
                # Some hosts permit signalling only the direct child.
                proc.kill()
            proc.wait(timeout=2)


def catalog(peer, method, **params):
    cursors = set()
    cursor = None
    while True:
        page = peer.call(method, cursor=cursor, **params)
        require(isinstance(page.get("data"), list), "Unconfirmed capability catalog.")
        yield from page["data"]
        cursor = page["nextCursor"]
        if cursor is None:
            return
        require(isinstance(cursor, str) and cursor and cursor not in cursors, "Invalid capability pagination.")
        cursors.add(cursor)


def feature_list(peer, session=None):
    features = {}
    for feature in catalog(peer, "experimentalFeature/list", threadId=session):
        name = feature["name"]
        require(isinstance(name, str) and name and name not in features and type(feature["enabled"]) is bool,
                "Unconfirmed effective feature list.")
        if name in PINNED_STAGES and feature["enabled"]:
            require(feature.get("stage") == PINNED_STAGES[name], "Unconfirmed feature lifecycle.")
        features[name] = feature["enabled"]
    return features


def server_list(peer, session=None, discovered=None):
    servers = {}
    for server in catalog(peer, "mcpServerStatus/list", detail="full", threadId=session):
        name, plugin = server["name"], server.get("pluginId")
        require(isinstance(name, str) and name.strip() and name not in servers
                and (plugin is None or isinstance(plugin, str) and plugin.strip()), "Unconfirmed MCP registration.")
        if session is not None:
            require(name in discovered and discovered[name] == plugin and server.get("runtimeStatus") == "disabled"
                    and all(server.get(key) in ([], {}) for key in ("tools", "resourceTemplates", "resources"))
                    and server.get("serverCapabilities") in (None, {}) and server.get("toolsError") is None,
                    "Disable external MCP tools.")
        servers[name] = plugin
    return servers


def trace_ready(trace, route, session):
    """Return false only for an absent rollout or an unfinished first line."""
    require(trace.resolve() == trace and trace.is_relative_to(route["trace_root"]), "Unconfirmed native trace.")
    try:
        fd = os.open(trace, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
    except FileNotFoundError:
        return False
    with os.fdopen(fd, "rb") as stream:
        info = os.fstat(fd)
        require(stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid() and info.st_nlink == 1
                and trace.resolve(strict=True) == trace and os.path.samestat(info, trace.stat()),
                "Unconfirmed native trace.")
        line = stream.readline((1 << 20) + 1)
    require(len(line) <= 1 << 20, "Invalid native trace header.")
    if not line.endswith(b"\n"):
        return False
    header = history.decode(line)
    meta = header["payload"]
    require(header["type"] == "session_meta" and meta["id"] == session and meta["cwd"] == route["repo"]
            and meta["cli_version"] == VERSION and meta["model_provider"] == "openai", "Unconfirmed native session.")
    return True


def verified_thread(peer, route, qualification, previous, row, persist):
    peer.call("initialize", clientInfo=dict(name="dvt_controller", version="1"),
              capabilities=dict(experimentalApi=True))
    peer.send(dict(method="initialized"))
    account = peer.call("account/read", refreshToken=False)["account"]
    require(account["type"] == "chatgpt" and isinstance(account.get("email"), str) and account["email"],
            "Select the approved ChatGPT account.")
    row["account"] = history.digest(account["email"])
    require((qualification and row["purpose"] != "recovery") or previous["account"] == row["account"], "Qualify the current account.")
    # The global catalog supplies override names only. Verify effective values on
    # the new thread below, including capabilities inherited from the checkout.
    allowed = LOCAL_FEATURES | PINNED_STAGES.keys()
    disabled = {name for name, on in feature_list(peer).items() if on and name not in allowed} | REQUIRED_OFF
    discovered = server_list(peer)
    overrides = {name: {"command": "/usr/bin/false", "enabled": False}
                 for name, plugin in discovered.items() if plugin is None}
    config = dict(features=dict(dict.fromkeys(disabled, False), shell_tool=True), mcp_servers=overrides, agents={"enabled": False},
                  web_search="disabled")
    row["status"] = "starting"
    persist()
    result = peer.call("thread/start", cwd=route["repo"], model=route["model"], modelProvider="openai",
                       approvalPolicy="never", sandbox="read-only", allowProviderModelFallback=False,
                       ephemeral=False, config=config,
                       dynamicTools=[] if qualification else [WRITE])
    thread = result["thread"]
    session = thread["id"]
    require(isinstance(session, str) and str(uuid.UUID(session)) == session, "Unconfirmed new session.")
    row.update(session=session, status="reserved")
    persist()
    require(result["cwd"] == thread["cwd"] == route["repo"] and result["model"] == route["model"]
            and result["modelProvider"] == "openai" and result["approvalPolicy"] == "never"
            and result["sandbox"]["type"] == "readOnly" and result["sandbox"]["networkAccess"] is False,
            "Unconfirmed model, checkout or read-only sandbox.")
    trace = Path(thread["path"])
    require(str(trace) == thread["path"] and
            re.fullmatch(r"rollout-[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}-[0-9]{2}-[0-9]{2}-"
                         + re.escape(session) + r"\.jsonl", trace.name), "Unconfirmed native rollout path.")
    ready = trace_ready(trace, route, session)
    require(ready or not trace.exists(), "Unconfirmed native session.")
    effective = feature_list(peer, session)
    require(REQUIRED_OFF <= effective.keys() and not any(on and key not in allowed
                                                          for key, on in effective.items()),
            "Unconfirmed effective feature restrictions.")
    servers = server_list(peer, session, discovered)
    row["features"] = history.digest(json.dumps([effective, discovered, servers], sort_keys=True))
    require(qualification or previous["features"] == row["features"], "Qualify the effective configuration.")
    return session, trace


def write_request(peer, message, event, work, authorize_now):
    params = message["params"]
    require(work["purpose"] != "qualification" and message.get("method") == "item/tool/call"
            and params["tool"] == "dvt_write" and params["threadId"] == event["session_id"]
            and params["turnId"] == event["turn_id"] and params["callId"], "Unapproved tool request.")
    args = params["arguments"]
    require(args.keys() == {"path", "text"} and args["path"] in work["files"] and isinstance(args["text"], str),
            "Edit outside the approved files.")
    repo = Path(event["cwd"])
    replace_file(repo, args["path"], args["text"].encode(), authorize_now)
    peer.send(dict(id=message["id"], result=dict(success=True, contentItems=[dict(type="inputText", text="Written.")])))


def measured_turn(peer, route, work, row, trace, journal, persist, authorize_now):
    repo, session = Path(route["repo"]), row["session"]
    binding = (journal, repo, work["milestone"], work["phase"])
    capture.arm(*binding, "implementation")
    authorize_now()
    row["status"] = "uncertain"
    persist()
    turn = peer.call("turn/start", threadId=session, input=[dict(type="text", text=work["prompt"])])["turn"]
    require(turn["status"] == "inProgress" and capture.SLUG.fullmatch(turn["id"]), "Unconfirmed turn entry.")
    key = history.digest(json.dumps([history.digest(str(repo)), "codex", capture.identifier("codex", session),
                                    capture.identifier("codex", turn["id"]), None]))
    require(all(run["id"] != key for run in history.read_capture_state(journal)["runs"]), "Reused turn.")
    event = dict(session_id=session, turn_id=turn["id"], cwd=str(repo), transcript_path=str(trace))
    row.update(run=key, trace=str(trace), turn=turn["id"])
    persist()

    def report(name):
        capture.hook(journal, "codex", dict(event, hook_event_name=name), Path(route["trace_root"]))

    report("UserPromptSubmit")
    check = (*binding, "codex", session)
    require(capture.check_phase(*check, None, False) == key, "Measure a fresh implementation entry.")
    while not trace_ready(trace, route, session):
        remaining = peer.deadline - time.monotonic()
        require(remaining > 0, "Controller deadline reached waiting for the native trace.")
        time.sleep(min(0.025, remaining))
    events = ["reserved", "entry"]
    calls = set()
    while True:
        message = peer.read()
        method = message["method"]
        if "id" in message:
            call = message["params"]["callId"]
            require(isinstance(call, str) and call and call not in calls, "Unconfirmed tool request.")
            calls.add(call)
            require(capture.check_phase(*check, None, False) == key, "Restore the active entry.")
            require(trace_ready(trace, route, session), "Unconfirmed native session.")
            write_request(peer, message, event, work, authorize_now)
            events.append("edit")
        elif method == "turn/started":
            start = message["params"]
            require(start["threadId"] == session and start["turn"]["id"] == turn["id"], "Foreign turn entry.")
        elif method == "turn/completed":
            end = message["params"]
            require(end["threadId"] == session and end["turn"]["id"] == turn["id"], "Foreign terminal event.")
            status = end["turn"]["status"]
            if status in {"interrupted", "failed"}:
                report("Interrupt" if status == "interrupted" else "StopFailure")
                row["status"] = "gap"
                persist()
                raise Blocked("Reverify interrupted work in an authorized recovery.")
            require(status == "completed" and end["turn"].get("error") is None, "Unconfirmed terminal state.")
            # The matching terminal settles dispatch even if measurement fails.
            # Keep that known gap until a new authorized turn verifies the unit.
            row["status"] = "gap"
            persist()
            require(trace_ready(trace, route, session), "Unconfirmed native session.")
            report("Stop")
            try:
                proof = json.loads(capture.check_phase(*check, key, False))
            except ValueError:
                raise Blocked("Completion evidence unavailable. Reverify in an authorized recovery.") from None
            run, = [r for r in history.read_capture_state(journal)["runs"] if r["id"] == key]
            require(not proof["trace_issues"] and all(r["model"] == route["model"] for r in run["observations"]),
                    "Unconfirmed native usage for the approved model.")
            return dict(status="qualified" if row["journal"] == "qualification.json" else "completed",
                        observed=proof["observations"], events=events + ["stop", "completed"])
        else:
            require(method not in {"error", "item/tool/call", "model/rerouted", "account/updated"}, "Unconfirmed driver outcome.")


def drive(route, work, authorize):
    """Reserve one launch, mediate its writes and return only measured public evidence."""
    try:
        validate(route, work)
        repo, state = Path(route["repo"]), Path(route["state"])
        deadline = time.monotonic() + route["timeout"]

        def authorize_now():
            at_checkout(repo, route["branch"])
            try:
                allowed = authorize(route, work)
            except Exception:
                raise Blocked("Current authority unavailable.") from None
            require(allowed is True and time.monotonic() < deadline, "Renew scoped authority.")

        authorize_now()
        cli = Path(route["executable"]).resolve(strict=True)
        env = {key: os.environ[key] for key in ENV if key in os.environ}
        version = subprocess.check_output([cli, "--version"], env=env, stdin=subprocess.DEVNULL,
                                          stderr=subprocess.DEVNULL, timeout=route["timeout"])
        require(version.strip() == f"codex-cli {VERSION}".encode(), "Select the approved executable version.")
        info = cli.stat()
        fingerprint = history.digest(json.dumps([route[k] for k in sorted(ROUTE - {"reviews", "max_turns", "timeout"})]
                                                + [str(cli), info.st_ino, info.st_mtime_ns, history.project_identity(repo)]))
        purpose = work["purpose"]
        with ledger(state, route["max_turns"]) as book:
            rows = book["attempts"]
            last = next((r for r in reversed(rows) if r["status"] != "refused"), {})
            gap = last.get("status") == "gap"
            require(gap == (purpose == "recovery") and (not gap or
                    (last["milestone"], last["phase"], last["route"]) == (work["milestone"], work["phase"], fingerprint)),
                    "Reconcile the pending unit with an authorized recovery.")
            qualification = purpose == "qualification" or gap and last["journal"] == "qualification.json"
            previous = next((r for r in reversed(rows) if r["journal"] == "qualification.json"), {})
            require(qualification or previous.get("status") == "qualified" and previous["route"] == fingerprint,
                    "Qualify the current route first.")
            require(not qualification or not work["files"], "Use an empty file list for qualification.")
            name = "qualification.json" if qualification else "implementation.json"
            row = dict(purpose=purpose, route=fingerprint, milestone=work["milestone"], phase=work["phase"],
                       repo=str(repo), model=route["model"], journal=name, status="reserved")
            authorize_now()
            rows.append(row)

            def persist():
                save(state, book)

            persist()
            with connect(cli, repo, env, deadline) as peer:
                try:
                    expected = last if gap else previous
                    session, trace = verified_thread(peer, route, qualification, expected, row, persist)
                    require(all(r.get("session") != session for r in rows[:-1]), "Reused controller session.")
                    result = measured_turn(peer, route, work, row, trace, state / name, persist, authorize_now)
                except Exception:
                    if row["status"] == "reserved":
                        row["status"] = "refused"
                        persist()
                    raise
            row["status"] = result["status"]
            persist()
            return result
    except Blocked:
        raise
    except Exception:
        raise Blocked("Inspect private controller state and the approved route.") from None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    inspect = parser.add_subparsers(dest="command", required=True).add_parser("inspect")
    inspect.add_argument("--repo", required=True, type=Path)
    inspect.add_argument("--client", required=True)
    args = parser.parse_args(argv)
    if args.client != "codex":
        print("Select the supported Codex client.", file=sys.stderr)
    elif history.git_owner(args.repo.resolve()) != args.repo.resolve():
        print("Select a Git checkout root.", file=sys.stderr)
    elif history.git_owner(Path.cwd()) != args.repo.resolve():
        print("Checkout mismatch. Reopen the target checkout.", file=sys.stderr)
    else:
        print("Codex checkout available. Qualification pending.")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
