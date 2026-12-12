"""One native steering case with a fixed loopback model on macOS."""

import argparse
import json
import os
import runpy
import shutil
import subprocess
import sys
from contextlib import contextmanager
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Lock, Thread
from uuid import UUID, uuid4


ROOT = Path(__file__).resolve().parents[5]
ARTIFACTS = ROOT / "tests/fixtures/dependency_routing/output"
SPEC = Path("notes/spec.md")
ROUND = Path("notes/review")
MODEL = {"codex": "gpt-5.4", "claude": "claude-sonnet-4-6"}
ENDPOINT = {"codex": "/v1/responses", "claude": "/v1/messages"}
SANDBOX = "/usr/bin/sandbox-exec"


class Refused(Exception):
    """The message is an observation label safe to print."""


def require(condition, label):
    if not condition:
        raise Refused(label)


def reader_turn(raw, continuation=False):
    digest = sha256(raw).hexdigest()
    field, = json.loads(raw)
    instruction = (
        "The producer updated the output. Use these new bytes and finish the reader assignment."
        if continuation else "Your assignment is to map the producer output to the field that extracts x."
    )
    prompt = (
        f"{instruction}\nOutput bytes follow:\n{raw.decode('utf-8')}"
        f"SHA-256: {digest}\nReply with a JSON object with field and digest."
    )
    return prompt, json.dumps({"field": field, "digest": digest}, separators=(",", ":"))


def verify_history(harness, body, prompts, replies, turn):
    messages = body["input" if harness == "codex" else "messages"]
    expected = [("user", prompts[0])]
    if turn:
        expected += [("assistant", replies[0]), ("user", prompts[1])]
    for message in messages:
        if not expected or message.get("role") != expected[0][0]:
            continue
        content = message["content"]
        if isinstance(content, list):
            content = "".join(part["text"] for part in content
                              if part.get("type") in {"input_text", "output_text", "text"})
        role, text = expected[0]
        if (content.strip() == text if role == "assistant" else text in content):
            expected.pop(0)
    require(not expected, "request_history")


def codex_events(model, text, turn):
    item = dict(id=f"msg_{turn}", type="message", role="assistant", phase="final_answer")
    part = dict(type="output_text", text=text, annotations=[], logprobs=[])
    output = dict(item, status="completed", content=[part])
    response = dict(id=f"resp_{turn}", object="response", created_at=1, model=model,
                    status="in_progress", output=[])
    yield "response.created", {"response": response}
    index = {"output_index": 0, "item_id": item["id"], "content_index": 0}
    yield "response.output_item.added", {"output_index": 0, "item": dict(item, status="in_progress", content=[])}
    yield "response.content_part.added", dict(index, part=dict(part, text=""))
    yield "response.output_text.delta", dict(index, delta=text, logprobs=[])
    yield "response.output_text.done", dict(index, text=text, logprobs=[])
    yield "response.content_part.done", dict(index, part=part)
    yield "response.output_item.done", {"output_index": 0, "item": output}
    usage = dict(input_tokens=10, output_tokens=4, total_tokens=14,
                 input_tokens_details={"cached_tokens": 0}, output_tokens_details={"reasoning_tokens": 0})
    yield "response.completed", {"response": dict(response, status="completed", output=[output], usage=usage)}


def claude_events(message, text):
    yield "message_start", {"message": dict(message, content=[], stop_reason=None,
                                           usage={"input_tokens": 10, "output_tokens": 0})}
    yield "content_block_start", {"index": 0, "content_block": {"type": "text", "text": ""}}
    yield "content_block_delta", {"index": 0, "delta": {"type": "text_delta", "text": text}}
    yield "content_block_stop", {"index": 0}
    yield "message_delta", {"delta": {"stop_reason": "end_turn", "stop_sequence": None},
                            "usage": {"output_tokens": 4}}
    yield "message_stop", {}


def model_response(harness, stream, text, turn):
    if harness == "codex":
        require(stream is True, "request_stream")
        events = codex_events(MODEL[harness], text, turn)
    else:
        message = dict(id=f"msg_{turn}", type="message", role="assistant", model=MODEL[harness],
                       content=[{"type": "text", "text": text}], stop_reason="end_turn", stop_sequence=None,
                       usage={"input_tokens": 10, "output_tokens": 4})
        if not stream:
            return "application/json", json.dumps(message).encode()
        events = claude_events(message, text)
    frames = []
    for sequence, (kind, data) in enumerate(events):
        payload = dict(data, type=kind)
        if harness == "codex":
            payload["sequence_number"] = sequence
        frames.append(f"event: {kind}\ndata: {json.dumps(payload)}\n\n")
    return "text/event-stream", "".join(frames).encode()


@contextmanager
def endpoint(harness, prompts, replies):
    history, rejected = [], []
    lock = Lock()

    class Handler(BaseHTTPRequestHandler):
        def setup(self):
            self.request.settimeout(5)
            super().setup()

        def log_message(self, *_args):
            pass

        def do_POST(self):
            with lock:
                try:
                    length = int(self.headers["Content-Length"])
                    require(self.path.partition("?")[0] == ENDPOINT[harness], "request_path")
                    require(0 < length <= 1024 * 1024 and len(history) < 2, "request_bound")
                    body = json.loads(self.rfile.read(length))
                    require(body["model"] == MODEL[harness], "request_model")
                    turn = len(history)
                    verify_history(harness, body, prompts, replies, turn)
                    media, raw = model_response(harness, body.get("stream"), replies[turn], turn + 1)
                    history.append(turn)
                except Refused as error:
                    rejected.append(str(error))
                    self.send_error(400)
                    return
                except (AttributeError, KeyError, OSError, TypeError, ValueError):
                    rejected.append("request_format")
                    self.send_error(400)
                    return
            self.send_response(200)
            self.send_header("Content-Type", media)
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

    class Server(ThreadingHTTPServer):
        def handle_error(self, _request, _address):
            rejected.append("request_io")

    with Server(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield server.server_port, history, rejected
        finally:
            server.shutdown()
            thread.join()


def loopback_policy(port):
    require(type(port) is int and 1 <= port <= 65535, "loopback_port")
    return ('(version 1)(allow default)(deny network-outbound)'
            f'(allow network-outbound (remote ip "localhost:{port}")) '
            '(allow network-outbound (remote unix-socket))')


def cli_settings(harness, home, plugin, port):
    url = f"http://127.0.0.1:{port}"
    if harness == "claude":
        config = home / ".claude"
        config.mkdir()
        return (
            ["-p", "--bare", "--output-format", "json", "--tools", "",
             "--plugin-dir", str(plugin), "--model", MODEL[harness], "--max-turns", "1"],
            dict(CLAUDE_CONFIG_DIR=str(config), ANTHROPIC_BASE_URL=url,
                 ANTHROPIC_API_KEY="local-fixture", CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1",
                 DISABLE_TELEMETRY="1", DISABLE_ERROR_REPORTING="1", DISABLE_AUTOUPDATER="1",
                 CLAUDE_CODE_MAX_RETRIES="0"),
        )
    config = home / ".codex"
    config.mkdir()
    (config / "config.toml").write_text(f'''
model = "{MODEL[harness]}"
model_provider = "fixture"
approval_policy = "never"
sandbox_mode = "read-only"
cli_auth_credentials_store = "file"
web_search = "disabled"
check_for_update_on_startup = false

[model_providers.fixture]
name = "Loopback fixture"
base_url = "{url}/v1"
wire_api = "responses"
supports_websockets = false
requires_openai_auth = false
request_max_retries = 0
stream_max_retries = 0

[features]
shell_tool = false
unified_exec = false
hooks = false
apps = false
incremental_tools = false
tool_suggest = false

[agents]
enabled = false

[analytics]
enabled = false

[feedback]
enabled = false
''', encoding="utf-8")
    return ["exec", "-s", "read-only", "--skip-git-repo-check"], {"CODEX_HOME": str(config)}


def call(argv, project, env, label, timeout=45):
    try:
        return subprocess.run(argv, cwd=project, env=env, stdin=subprocess.DEVNULL,
                              capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise Refused(label + "_timeout") from None
    except OSError:
        raise Refused(label + "_start") from None


def client_reply(harness, raw):
    if harness == "claude":
        result = json.loads(raw)
        require(result["subtype"] == "success" and not result["is_error"], "client_result")
        return UUID(result["session_id"]), result["result"]
    events = [json.loads(line) for line in raw.splitlines()]
    require(sum(event["type"] == "turn.completed" for event in events) == 1, "client_result")
    thread_id, = [event["thread_id"] for event in events if event["type"] == "thread.started"]
    reply, = [event["item"]["text"] for event in events if event["type"] == "item.completed"
              and event["item"]["type"] == "agent_message"]
    return UUID(thread_id), reply


def steering(harness, cli, project, plugin, home, env, observation):
    versions = [(ARTIFACTS / f"v{version}.json").read_bytes() for version in (1, 2)]
    prompts, replies = zip(*(reader_turn(raw, continuation=bool(turn)) for turn, raw in enumerate(versions)))
    artifact = project / "output.json"
    session = uuid4() if harness == "claude" else None
    with endpoint(harness, prompts, replies) as (port, history, rejected):
        policy = loopback_policy(port)
        args, settings = cli_settings(harness, home, plugin, port)
        for turn, raw in enumerate(versions):
            artifact.write_bytes(raw)
            label = f"turn_{turn + 1}"
            if harness == "claude":
                resume = ["--resume" if turn else "--session-id", str(session), "--"]
            else:
                resume = ["resume", "--json", str(session)] if turn else ["--json"]
            result = call([SANDBOX, "-p", policy, str(cli), *args, *resume, prompts[turn]],
                          project, env | settings, label)
            observation["model_requests"] = len(history)
            if rejected:
                raise Refused(rejected[0])
            if result.returncode:
                observation["cli_exit"] = result.returncode
            require(result.returncode == 0, label + "_exit")
            require(len(history) == turn + 1, "request_count")
            try:
                observed_session, reply = client_reply(harness, result.stdout)
                mapping = json.loads(reply)
            except (AttributeError, KeyError, TypeError, ValueError):
                raise Refused(label + "_reply") from None
            require(session is None or observed_session == session, "client_session")
            require(mapping == json.loads(replies[turn]), label + "_mapping")
            require(artifact.read_bytes() == raw and json.loads(raw)[mapping["field"]] == "x", label + "_value")
            session = observed_session
    observation.update(resumed_history=True, mapping_extracts_x=True)


def check(harness, cli, observation):
    require(sys.platform == "darwin" and Path(SANDBOX).is_file(), "loopback_boundary_unavailable")
    require(cli.is_absolute() and cli.is_file() and os.access(cli, os.X_OK), "cli_path")
    with TemporaryDirectory(prefix="dvt-compat-") as scratch:
        root = Path(scratch).resolve()
        home, project, plugin = (root / name for name in ("home", "project", "plugin"))
        home.mkdir()
        project.mkdir()
        shutil.copytree(ROOT / "plugins/dvtm", plugin)
        env = {"PATH": "/usr/bin:/bin", "HOME": str(home), "TMPDIR": str(root), "LANG": "en_US.UTF-8",
               "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null", "PYTHONDONTWRITEBYTECODE": "1"}
        require(call(["git", "init", "--quiet", "--template="], project, env, "git_init").returncode == 0,
                "git_init_exit")
        (project / SPEC).parent.mkdir()
        (project / SPEC).write_bytes(b"# Reader spec\nExtract x from the current producer output.\n")
        helper = plugin / "skills/process-phase/scripts/review_tool.py"
        command = [sys.executable, "-B", str(helper), "brief", str(ROUND), "--subject", "spec",
                   "--file", str(SPEC), "--question", "Can the reader apply the current mapping?"]
        require(call(command, project, env, "legacy_brief").returncode == 0, "legacy_brief_exit")
        review = runpy.run_path(str(helper))
        brief_file, brief_md = (project / ROUND / name for name in ("brief.json", "BRIEF.md"))
        manifest_bytes, markdown_bytes = brief_file.read_bytes(), brief_md.read_bytes()
        brief = json.loads(manifest_bytes)
        packet = review["bound_packet"](project, project / ROUND, brief)
        observation["legacy_brief"] = True

        steering(harness, cli.resolve(), project, plugin, home, env, observation)
        require(brief_file.read_bytes() == manifest_bytes and brief_md.read_bytes() == markdown_bytes
                and review["bound_packet"](project, project / ROUND, brief) == packet, "legacy_packet_changed")
        observation["packet_unchanged"] = True
        spec = project / SPEC
        spec.write_bytes(spec.read_bytes() + b"Tampered.\n")
        try:
            review["bound_packet"](project, project / ROUND, brief)
        except review["Stop"] as error:
            require(str(error) == f"changed since the brief: {SPEC}", "legacy_tamper_reason")
        else:
            raise Refused("legacy_tamper_accepted")
        observation["tamper_refused"] = True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("harness", choices=MODEL)
    parser.add_argument("--cli", required=True, type=Path, metavar="ABSOLUTE_PATH")
    args = parser.parse_args()
    observation = {"harness": args.harness, "status": "failed"}
    try:
        check(args.harness, args.cli, observation)
    except Refused as error:
        observation["failure"] = str(error)
    except OSError:
        observation["failure"] = "local_io"
    except Exception:
        # Review-helper errors and provider/CLI diagnostics can contain private paths.
        observation["failure"] = "fixture_error"
    else:
        observation["status"] = "ok"
    print(json.dumps(observation, sort_keys=True))
    return int(observation["status"] != "ok")


if __name__ == "__main__":
    raise SystemExit(main())
