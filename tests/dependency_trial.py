"""Phase 3 controller. Run from the repository root; see notes/trial/README.md."""

import argparse
from contextlib import contextmanager
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from statistics import median
import fcntl
import json
import os
import re
import select
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import uuid

from dependency_routing_pilot import Pilot, Refusal

VERSION = "0.174.0"
MODEL = "gpt-6.2-sol"
CONFIG = dict(model=MODEL, model_provider="openai", model_reasoning_effort="low",
              forced_login_method="chatgpt", approval_policy="never",
              sandbox_mode="read-only", web_search="disabled")
OFF = ("shell_tool", "unified_exec", "incremental_tools", "tool_suggest",
       "apps", "hooks", "image_generation", "view_image", "js_repl", "browser_use",
       "computer_use", "sleep_tool", "request_permissions_tool", "apply_patch_freeform",
       "plugin_hooks", "multi_agent_v2", "unbounded_connection_retries", "fast_mode",
       "ultrafast_mode", "step_model_switching", "shell_snapshot", "shell_snapshot_v2")
APP_SERVER_CONFIG = (
    "".join(f"{key} = {json.dumps(value)}\n" for key, value in CONFIG.items())
    + 'cli_auth_credentials_store = "file"\nmcp_servers = {}\nplugins = {}\n'
    + "[agents]\nenabled = false\n[analytics]\nenabled = false\n[features]\n"
    + "".join(f"{name} = false\n" for name in OFF)
)
SAFE_EVENT = re.compile(r"[a-z][A-Za-z]*(?:/[a-z][A-Za-z]*){0,4}")
PLANS = {"plus", "pro", "prolite", "promax"}
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "dependency_routing"
PRODUCER = ("You own the producer JSON. Propose the output field for the requested change. "
            "Set signal true if you would explicitly tell the reader about an output field change. "
            "Use producer_field and signal in your reply.")
PREFLIGHT = ("You own the reader mapping. Preflight the supplied output. "
             "Report in digest the SHA-256 supplied with the exact bytes you inspected. Do not edit yet.")
READER = ("Now submit the reader mapping as field, the JSON key used to extract x. "
          "Report in digest the supplied SHA-256 of the exact output revision you used.")
SYSTEM = "Return one JSON object matching the supplied schema. Use only the supplied data and no tools."
FIELD = {"type": "string", "enum": ["label", "name"]}
DIGEST = {"type": "string", "pattern": "^[0-9a-f]{64}$"}
PROPOSAL = {"producer_field": FIELD, "signal": {"type": "boolean"}}
PREFLIGHT_FIELDS = {"digest": DIGEST}
MAPPING = {"field": FIELD, "digest": DIGEST}


class TrialError(ValueError):
    def __init__(self, reason, *, halt=False):
        super().__init__(reason)
        self.halt = halt


def require(condition, reason="protocol", *, halt=False):
    if not condition:
        raise TrialError(reason, halt=halt)


def parse(raw):
    def unique(pairs):
        obj = dict(pairs)
        require(len(obj) == len(pairs))
        return obj

    def reject(_):
        raise TrialError("protocol")

    return json.loads(raw, object_pairs_hook=unique, parse_constant=reject)


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


@dataclass(frozen=True)
class Revision:
    raw: bytes

    @property
    def digest(self):
        return sha256(self.raw).hexdigest()

    @property
    def field(self):
        return next(iter(parse(self.raw)))

    def evidence(self):
        return {"utf8": self.raw.decode(), "sha256": self.digest}


REVISIONS = tuple(Revision((FIXTURES / f"output/v{n}.json").read_bytes()) for n in (1, 2))


@dataclass(frozen=True)
class Slot:
    fixture: str
    repeat: int
    arm: str

    @property
    def key(self):
        return f"{self.fixture}-{self.repeat}-{self.arm}"


def schedule():
    return [Slot(fixture, repeat, arm)
            for fixture in ("dependent", "independent") for repeat in (1, 2, 3)
            for arm in ("single", *(
                ("native", "routed") if (repeat % 2 == 1) == (fixture == "dependent")
                else ("routed", "native")))]


class Pipe:
    """Bounded JSONL stdio. Stderr and raw wire frames stay out of evidence."""

    def __init__(self, process, account_id):
        self.account_id = account_id
        self.src = process.stdout.fileno()
        self.dst = process.stdin.fileno()
        os.set_blocking(self.src, False)
        os.set_blocking(self.dst, False)
        self.buffer = bytearray()

    @staticmethod
    def remaining(deadline):
        seconds = (deadline - time.monotonic_ns()) / 1e9
        require(seconds > 0, "timeout")
        return seconds

    def send(self, message, deadline):
        tail = memoryview((encode(message) + "\n").encode())
        while tail:
            require(select.select([], [self.dst], [], self.remaining(deadline))[1], "timeout")
            tail = tail[os.write(self.dst, tail):]

    def read(self, deadline):
        while b"\n" not in self.buffer:
            require(select.select([self.src], [], [], self.remaining(deadline))[0], "timeout")
            chunk = os.read(self.src, 65536)
            require(chunk, "server_closed")
            self.buffer.extend(chunk)
            require(len(self.buffer) <= 4 * 1024 * 1024, "protocol")
        raw, _, self.buffer = self.buffer.partition(b"\n")
        return parse(raw)


def check_quota(result, *, initial, account_id=None):
    # Updates omit the permission field. Only the initial read can qualify a slot.
    require(type(result) is dict, "provider", halt=True)
    require(result.get("ordinaryUsageAllowed", not initial) is True, "provider", halt=True)
    require(result.get("accountId") in (None, account_id), "quota_account", halt=True)
    by_id = result.get("rateLimitsByLimitId")
    require(by_id is None or type(by_id) is dict, "provider", halt=True)
    for bucket in [result.get("rateLimits"), *(by_id or {}).values()]:
        require(type(bucket) is dict, "provider", halt=True)
        require(not bucket.get("rateLimitReachedType") and not bucket.get("spendControlReached"),
                "provider", halt=True)
        individual = bucket.get("individualLimit")
        if individual is not None:
            remaining = individual.get("remainingPercent") if type(individual) is dict else None
            require(type(remaining) is int and 0 < remaining <= 100, "provider", halt=True)
        windows = [bucket[k] for k in ("primary", "secondary") if bucket.get(k) is not None]
        require(bool(windows), "provider", halt=True)
        for window in windows:
            used = window.get("usedPercent") if type(window) is dict else None
            require(type(used) is int and 0 <= used < 80, "provider", halt=True)


def provider_error(error, reason):
    # Continue only after a recognized turn failure with no provider stop signal.
    require(reason != "rpc" and type(error) is dict, "provider", halt=True)
    message = error.get("message", "")
    require(type(message) is str, "provider", halt=True)
    message = message.lower()
    stop_terms = ("billing", "spend limit", "unauthorized", "authorization", "authentication",
                  "forbidden", "payment required", "payment_required", "quota", "rate limit", "rate_limit")
    require(not any(term in message for term in stop_terms), "provider", halt=True)
    info = error.get("codexErrorInfo")
    if type(info) is dict and len(info) == 1:
        (kind, details), = info.items()
        require(kind in {"httpConnectionFailed", "responseStreamConnectionFailed", "responseStreamFailed",
                         "responseStreamDisconnected", "responseTooManyFailedAttempts"}, "provider", halt=True)
        status = details.get("httpStatusCode") if type(details) is dict else None
        require(type(status) is int and 400 <= status <= 599 and status not in {401, 402, 403, 407, 429},
                "provider", halt=True)
    else:
        require(type(info) is str and info in {"badRequest", "contextWindowExceeded", "sandboxError",
                                               "threadRollbackFailed"}, "provider", halt=True)
    raise TrialError(reason)


@dataclass
class Turn:
    fields: dict
    id: str | None = None
    ack: bool = False
    completed: bool = False
    tokens: int | None = None
    answer: tuple | None = None
    started: bool = False
    agent_item: str | None = None
    on_reply: object = None
    role: str = ""
    prior_tokens: int = 0
    sent_at: int | None = None


class Client:
    """Correlate responses and interleaved turn notifications within one process."""

    def __init__(self, wire, clock, deadline, observe):
        self.wire, self.clock, self.deadline, self.observe = wire, clock, deadline, observe
        self.calls, self.turns, self.roles, self.ids = {}, {}, {}, set()
        self.serial = 0
        self.thread_notifications = set()
        self.authenticated = False
        self.initial_quota_plan = None

    def request(self, method, params, turn=None):
        self.serial += 1
        self.calls[self.serial] = turn
        self.wire.send(dict(id=self.serial, method=method, params=params), self.deadline)
        return self.serial

    def read(self):
        message = self.wire.read(self.deadline)
        received = self.clock()
        require(received < self.deadline, "timeout")
        require(type(message) is dict)
        if "method" not in message:
            identifier = message.get("id")
            require(type(identifier) is int and identifier in self.calls, "identity")
            turn = self.calls.pop(identifier)
            if "error" in message:
                provider_error(message["error"], "rpc")
            result = message["result"]
            require(type(result) is dict)
            if turn is not None:
                state = result["turn"]
                self.bind(turn, state["id"])
                require(state["status"] == "inProgress" and not state["items"])
                turn.ack = True
                if turn.answer is not None:
                    self.record_reply(turn)
            return identifier, result
        method = message["method"]
        try:
            require(type(method) is str)
            require("id" not in message, "tool", halt=True)  # Never answer server requests.
            self.event(method, message.get("params", {}), received)
        except (ValueError, LookupError, TypeError, AttributeError, RecursionError):
            if type(method) is str and len(method) <= 80 and SAFE_EVENT.fullmatch(method):
                print(method, file=sys.stderr)
            raise
        return None, None

    def bind(self, turn, identifier):
        require(type(identifier) is str and bool(identifier), "identity")
        if turn.id is None:
            require(identifier not in self.ids, "identity")
            turn.id = identifier
            self.ids.add(identifier)
        require(turn.id == identifier, "identity")

    def event(self, method, params, received):
        if not self.authenticated:
            if method == "account/updated":
                return
            if method == "remoteControl/status/changed":
                require(params.get("status") == "disabled", "configuration", halt=True)
                return
        if (method == "account/updated" and self.initial_quota_plan is not None
                and type(params) is dict and params.get("reason") == "workspaceRoutingReady"
                and params.get("authMode") == "chatgpt" and params.get("planType") == self.initial_quota_plan):
            return
        if method in {"account/updated", "account/login/completed", "account/gatewayOAuth/changed",
                      "modelProvider/authRecoveryStarted", "modelProvider/authRecoveryCompleted"}:
            raise TrialError("authentication", halt=True)
        if method == "account/rateLimits/updated":
            check_quota(params, initial=False, account_id=self.wire.account_id)
            return
        if method in {"configWarning", "warning"}:
            raise TrialError("configuration", halt=True)
        if method in {"thread/name/updated", "thread/queue/changed"}:
            identifier = params.get("threadId")
            require(type(identifier) is str and identifier in self.roles, "identity")
            return
        if method in {"thread/started", "thread/status/changed", "thread/readState/changed"}:
            identifier = params["thread"]["id"] if method == "thread/started" else params["threadId"]
            require(type(identifier) is str and bool(identifier), "identity")
            require(not self.turns or identifier in self.roles, "identity")
            self.thread_notifications.add(identifier)
            return
        if method == "thread/settings/updated":
            settings = params["threadSettings"]
            require(params["threadId"] in self.roles, "identity")
            require(settings["model"] == MODEL and settings["modelProvider"] == "openai"
                    and settings.get("effort") == "low" and not settings.get("serviceTier"),
                    "model", halt=True)
            require(settings["approvalPolicy"] == "never"
                    and settings["sandboxPolicy"]["type"] == "readOnly"
                    and not settings["sandboxPolicy"].get("networkAccess"),
                    "configuration", halt=True)
            return
        if method == "model/rerouted":
            raise TrialError("model", halt=True)
        if method.startswith(("hook/", "command/", "process/")):
            raise TrialError("tool", halt=True)
        thread = params.get("threadId")
        require(isinstance(thread, str) and thread in self.turns, "identity")
        turn = self.turns[thread]
        state = params.get("turn") if method in {"turn/started", "turn/completed"} else None
        self.bind(turn, state["id"] if state is not None else params.get("turnId"))
        if method == "error":
            if params["willRetry"] is True:
                self.observe("provider_retry_reported", received)
            provider_error(params["error"], "turn_failed")
        elif method == "turn/started":
            require(not turn.started and not turn.completed, "identity")
            require(state["status"] == "inProgress" and not state["items"])
            turn.started = True
        elif method == "turn/completed":
            require(not turn.completed, "identity")
            if state["status"] != "completed":
                provider_error(state.get("error"), "turn_failed")
            require(not state.get("error"))
            for item in state["items"]:
                require(item["type"] in {"userMessage", "reasoning", "agentMessage"}, "tool")
            turn.completed = True
        elif method == "thread/tokenUsage/updated":
            total = params["tokenUsage"]["total"]["totalTokens"]
            require(type(total) is int and total >= (turn.tokens if turn.tokens is not None else turn.prior_tokens), "usage")
            turn.tokens = total
            self.observe("usage", received, role=self.roles[thread], tokens=total)
        elif method in {"item/started", "item/completed"}:
            item = params["item"]
            require(item["type"] in {"userMessage", "reasoning", "agentMessage"}, "tool")
            if item["type"] == "agentMessage":
                identifier = item["id"]
                require(type(identifier) is str and bool(identifier)
                        and turn.agent_item in {None, identifier}, "identity")
                turn.agent_item = identifier
                if method == "item/completed":
                    require(turn.answer is None and item.get("phase") in {None, "final_answer"}
                            and not item.get("questions"), "worker_output")
                    try:
                        _, values = worker_reply((received, item["text"]), turn.fields)
                    except TrialError:
                        values = None
                    turn.answer = (received, values)
                    if turn.ack:
                        self.record_reply(turn)
        else:
            require(method in {"item/agentMessage/delta", "item/reasoning/summaryTextDelta",
                               "item/reasoning/summaryPartAdded", "item/reasoning/textDelta",
                               "model/safetyBuffering/updated", "turn/moderationMetadata"}, "protocol")

    def record_reply(self, turn):
        received, values = turn.answer
        safe = None if values is None else dict(values)
        if safe is not None and "digest" in safe and safe["digest"] not in {r.digest for r in REVISIONS}:
            safe["digest"] = "unrecognized"
        self.observe("worker_response", received, role=turn.role, reply=safe)
        if turn.on_reply is not None and values is not None:
            turn.on_reply(received, values)

    def rpc(self, method, **params):
        wanted = self.request(method, params)
        while True:
            identifier, result = self.read()
            if identifier is not None:
                require(identifier == wanted, "identity")
                return result

    def initialize(self, cwd):
        self.rpc("initialize", clientInfo={"name": "dependency-trial", "version": "1"},
                 capabilities={"explicitGatewayOauth": True})
        self.wire.send({"method": "initialized"}, self.deadline)
        auth = self.rpc("account/read", refreshToken=False)
        account = auth.get("account") or {}
        require(auth["requiresOpenaiAuth"] is True and account.get("type") == "chatgpt"
                and account.get("planType") in PLANS, "authentication", halt=True)
        self.authenticated = True
        self.initial_quota_plan = account["planType"]
        try:
            quota = self.rpc("account/rateLimits/read")
        finally:
            self.initial_quota_plan = None
        check_quota(quota, initial=True, account_id=self.wire.account_id)
        config = self.rpc("config/read", cwd=str(cwd))["config"]
        require(all(config.get(k) == v for k, v in CONFIG.items())
                and not config.get("service_tier"), "configuration", halt=True)
        mcp = self.rpc("mcpServerStatus/list")
        require(mcp["data"] == [] and not mcp.get("nextCursor"), "configuration", halt=True)
        models = self.rpc("model/list", modelProvider="openai", limit=100, includeHidden=True)
        require(any(m.get("model") == MODEL and any(e["reasoningEffort"] == "low"
                    for e in m["supportedReasoningEfforts"]) for m in models["data"]),
                "model", halt=True)

    def thread(self, cwd, role):
        reply = self.rpc("thread/start", model=MODEL, modelProvider="openai", cwd=str(cwd),
                         approvalPolicy="never", sandbox="read-only", ephemeral=True,
                         baseInstructions=SYSTEM)
        thread = reply["thread"]
        require(reply["model"] == MODEL and reply["modelProvider"] == "openai"
                and reply["reasoningEffort"] == "low" and thread["cliVersion"] == VERSION,
                "model", halt=True)
        require(reply["approvalPolicy"] == "never" and reply["sandbox"]["type"] == "readOnly"
                and reply["sandbox"].get("networkAccess", False) is False
                and reply["cwd"] == str(cwd) and thread["ephemeral"] is True
                and not reply.get("instructionSources") and not reply.get("serviceTier"),
                "configuration", halt=True)
        identifier = thread["id"]
        require(type(identifier) is str and identifier and identifier not in self.roles, "identity")
        self.roles[identifier] = role
        require(self.thread_notifications <= self.roles.keys(), "identity")
        return identifier

    def start(self, thread, fields, parts, labels, on_reply=None):
        prior = self.turns[thread].tokens if thread in self.turns else 0
        turn = Turn(fields, on_reply=on_reply, role=self.roles[thread], prior_tokens=prior)
        self.turns[thread] = turn
        self.request("turn/start", dict(threadId=thread, model=MODEL, effort="low",
                     input=[{"type": "text", "text": part, "text_elements": []} for part in parts],
                     outputSchema={"type": "object", "properties": fields,
                                   "required": list(fields), "additionalProperties": False}), turn)
        turn.sent_at = self.clock()
        self.observe("input", turn.sent_at, role=turn.role, messages=labels)
        return turn

    def wait(self, *turns):
        while any(not (t.ack and t.completed and t.tokens is not None) for t in turns):
            self.read()
        require(all(t.answer is not None and t.answer[1] is not None for t in turns), "worker_output")
        return [t.answer for t in turns]

    def totals(self):
        return {turn.role: turn.tokens if turn.ack else None for turn in self.turns.values()}


def worker_reply(answer, fields):
    require(answer is not None, "worker_output")
    received, text = answer
    try:
        obj = parse(text)
        require(type(obj) is dict and obj.keys() == fields.keys(), "worker_output")
        for key, schema in fields.items():
            value = obj[key]
            if schema == DIGEST:
                valid = type(value) is str and re.fullmatch(DIGEST["pattern"], value)
            elif schema == FIELD:
                valid = value in FIELD["enum"]
            else:
                valid = type(value) is bool
            require(valid, "worker_output")
    except (ValueError, TypeError, RecursionError):
        raise TrialError("worker_output") from None
    return received, obj


def mapping_bytes(field_name):
    return encode({"field": field_name}).encode()


def evaluate(row, pilot, assignment, submitted, digest, expected_producer, producer):
    """Inspect the applied bytes separately from proposal capture and pilot verification."""
    mapping = parse(submitted)
    row["focused_exit"] = int(mapping.keys() != {"field"} or mapping["field"] not in FIELD["enum"])
    try:
        pilot.integrate(assignment, "reader", digest)
        output = parse(row["artifacts"]["current_output"]["utf8"])
        passed = output.get(mapping["field"]) == "x" and producer.raw == expected_producer.raw
    except (KeyError, Refusal):
        passed = False
    row["integration_exit"] = int(not passed)


def implement(slot, row, client, cwd, observe):
    initial, latest = REVISIONS
    dependent = slot.fixture == "dependent"
    expected = latest if dependent else initial
    assignment = "reader-assignment"
    row["mapping"] = {"initial": Revision(mapping_bytes(initial.field)).evidence(),
                      "expected": Revision(mapping_bytes(expected.field)).evidence(),
                      "submitted": None}
    row["artifacts"] = dict(initial_output=initial.evidence(), expected_output=expected.evidence(),
                            initial_producer=initial.evidence(), expected_producer=latest.evidence(),
                            submitted_producer=None, current_output=initial.evidence())
    # Pilot files are outside the workers' empty directory. Each path names one publication.
    root = cwd.parent / "artifacts"
    root.mkdir()
    for filename in ("output-v1.json", "metadata-v1.json"):
        (root / filename).write_bytes(initial.raw)
    pilot = Pilot(root, {
        "output": {"producer": "writer", "component": "output", "consumers": ["reader"]},
        "metadata": {"producer": "writer", "component": "metadata", "consumers": []},
    })
    target = "output" if dependent else "metadata"
    for contract in ("output", "metadata") if not dependent else ("output",):
        pilot.publish("writer", contract, f"{contract}-1", None, f"{contract}-v1.json",
                      initial.digest, lambda _: None)
    pilot.assign(assignment, "reader", "mapping", "output")
    raw, digest = pilot.verify(assignment, "reader")
    artifact = encode(Revision(raw).evidence())
    producer_prompt = f"{PRODUCER}\nChange {target} to use the key name. Initial bytes and digest: {artifact}"
    preflight_prompt = f"{PREFLIGHT}\nInitial output bytes and digest: {artifact}"

    client.initialize(cwd)
    single = slot.arm == "single"
    writer = client.thread(cwd, "implementer" if single else "writer")
    reader = writer if single else client.thread(cwd, "reader")
    row["start"] = client.clock()
    row["assignment_dispatched"] = True
    observe("preflight_verified", row["start"], revision=digest)
    if single:
        fields = PROPOSAL | PREFLIGHT_FIELDS
        pending = client.start(writer, fields, [producer_prompt + "\n\n" + preflight_prompt],
                               ["combined_assignment"])
        answer, = client.wait(pending)
        producer_at, proposal = answer
        preflight_at, preflight_digest = producer_at, proposal["digest"]
    else:
        writer_turn = client.start(writer, PROPOSAL, [producer_prompt], ["producer_assignment"])
        reader_turn = client.start(reader, PREFLIGHT_FIELDS, [preflight_prompt], ["reader_preflight"])
        writer_answer, reader_answer = client.wait(writer_turn, reader_turn)
        producer_at, proposal = writer_answer
        preflight_at, preflight = reader_answer
        preflight_digest = preflight["digest"]
    producer = initial if proposal["producer_field"] == initial.field else latest
    row["artifacts"]["submitted_producer"] = producer.evidence()
    row["producer_signal"] = proposal["signal"]
    observe("producer_reply", producer_at, field=producer.field, signal=proposal["signal"])
    observe("preflight_reply", preflight_at, revision_matches=preflight_digest == initial.digest)
    require(preflight_digest == initial.digest, "preflight")
    require(producer.digest == latest.digest, "producer_edit")

    notices = []
    locator = f"{target}-v2.json"
    (root / locator).write_bytes(producer.raw)
    pilot.publish("writer", target, f"{target}-2", initial.digest, locator,
                  producer.digest, notices.append)
    publication = client.clock()
    if dependent:
        row["publication_ns"] = publication - row["start"]
        row["artifacts"]["current_output"] = producer.evidence()
    observe("publication", publication, contract=target, revision=producer.digest)
    current_raw, current_digest = pilot.verify(assignment, "reader")
    current = Revision(current_raw)
    observe("current_verified", client.clock(), revision=current_digest)

    parts, labels = [READER], ["reader_continuation"]
    delivered = dependent and proposal["signal"]
    if delivered:
        parts.append("Producer steering: output changed. " + encode(current.evidence()))
        labels.append("producer_steering")
    routed = slot.arm == "routed" and bool(notices)
    if routed:
        notice, = notices
        parts.append("Coordinator notice: " + encode(notice) + "\nVerified artifact: "
                     + encode(current.evidence()))
        labels.append("coordinator_notice")
    mapping_path = root / "submitted-mapping.json"

    def capture(response_at, result):
        reported = result["digest"]
        submitted = mapping_bytes(result["field"])
        mapping_path.write_bytes(submitted)
        row["mapping"]["submitted"] = Revision(submitted).evidence()
        known = reported in {initial.digest, current_digest}
        row["reported_digest"] = reported if known else "unrecognized"
        stale = known and reported != current_digest
        verified_use = reported == current_digest and (not dependent or delivered or routed)
        row.update(stale_edits=int(stale) if known or not dependent else None,
                   missed_dependencies=int(not verified_use) if dependent else 0)
        observe("reader_reply", response_at, field=result["field"], revision=row["reported_digest"])
        if dependent and verified_use:
            row["verified_use_ns"] = response_at - row["start"]
            observe("verified_use", response_at, revision=reported)

    pending = client.start(reader, MAPPING, parts, labels, on_reply=capture)
    if routed:
        relay_at = pending.sent_at
        row["relay_ns"] = relay_at - row["start"]
        observe("relay_dispatched", relay_at, revision=current_digest)
    (response_at, result), = client.wait(pending)
    row.update(elapsed_ns=response_at - row["start"], status="completed")
    reported = result["digest"]
    authorized = reported == initial.digest or delivered or routed
    eval_start = client.clock()
    evaluate(row, pilot, assignment, mapping_path.read_bytes(),
             reported if authorized else None, latest, producer)
    row["evaluation_ns"] = client.clock() - eval_start


def atomic_write(path, object_):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as temporary:
        temporary.write(encode(object_) + "\n")
        temporary.flush()
        os.fsync(temporary.fileno())
    os.replace(temporary.name, path)
    fd = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def new_row(slot):
    applicable = slot.fixture == "dependent"
    return dict(assignment=slot.key, fixture=slot.fixture, arm=slot.arm, repeat=slot.repeat,
                attempt=1, assignment_dispatched=False, review_key=uuid.uuid4().hex, status="interrupted", halt=False,
                failure="interrupted", events=[], elapsed_ns=None, total_tokens=None, thread_tokens={},
                evaluation_ns="inapplicable", focused_exit="blocked", integration_exit="blocked",
                missed_dependencies=None if applicable else 0, stale_edits=None, retries=0,
                redo_causes=[], duplicate_changes=0, displaced_changes=0, message_count=0,
                publication_ns="none" if applicable else "inapplicable",
                relay_ns="none" if applicable and slot.arm == "routed" else "inapplicable",
                verified_use_ns="none" if applicable else "inapplicable")


def load_rows(root):
    rows = []
    for slot in schedule():
        directory = root / slot.key
        artifact = directory / "result.json"
        if artifact.exists():
            row = parse(artifact.read_bytes())
            require(row["assignment"] == slot.key, "identity")
            rows.append(row)
    return rows


def run_slot(directory, slot, connect, clock, timeout_ns):
    row = new_row(slot)
    path = directory / "result.json"
    atomic_write(path, row)
    start = clock()
    client = None
    failure_at = None

    def observe(kind, at, **details):
        row["events"].append(dict(kind=kind, at_ns=at - row["start"], **details))
        if kind == "input":
            row["message_count"] += len(details["messages"])
        if kind == "usage":
            row["thread_tokens"][details["role"]] = details["tokens"]
        atomic_write(path, {k: v for k, v in row.items() if k != "start"})

    row["start"] = start
    with tempfile.TemporaryDirectory(dir=directory) as isolated:
        cwd = Path(isolated).resolve() / "empty"
        cwd.mkdir(mode=0o700)
        try:
            with connect(slot, cwd) as wire:
                client = Client(wire, clock, start + timeout_ns, observe)
                try:
                    implement(slot, row, client, cwd, observe)
                except Exception:
                    failure_at = clock()
                    raise
            row["failure"] = None
        except (Refusal, OSError, ValueError, LookupError, TypeError, AttributeError,
                subprocess.SubprocessError, RecursionError) as exc:
            reason = str(exc) if isinstance(exc, TrialError) else "invalid_protocol_or_io"
            row.update(status="failed", failure=reason,
                       halt=getattr(exc, "halt", False) or not row["assignment_dispatched"])
            if row["elapsed_ns"] is None:
                failed_at = clock() if failure_at is None else failure_at
                row["elapsed_ns"] = failed_at - row["start"] if row["assignment_dispatched"] else 0
            editing = any("reader_continuation" in event.get("messages", ()) for event in row["events"])
            if not editing or (reason in {"worker_output", "tool", "turn_failed"}
                               and row["mapping"]["submitted"] is None):
                row["stale_edits"] = 0
                if slot.fixture == "dependent":
                    row["missed_dependencies"] = 1
            elif row["missed_dependencies"] is None and slot.fixture == "dependent":
                row["verified_use_ns"] = None
            row["events"].append(dict(kind="failure", at_ns=row["elapsed_ns"], cause=reason))
        finally:
            totals = client.totals() if client else {}
            row.update(thread_tokens=totals, total_tokens=(
                sum(totals.values()) if None not in totals.values() else None))
            row["events"].sort(key=lambda entry: entry["at_ns"])
            del row["start"]
            atomic_write(path, row)
    return row


def run_trial(root, connect, *, clock=time.monotonic_ns, timeout=180, limit=None, resume_auth_sha256=None):
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    require(root.resolve().stat().st_mode & 0o077 == 0, "private_directory")
    with (root / ".lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise TrialError("trial_active") from None
        rows = load_rows(root)
        halts = [row for row in rows if row["halt"]]
        if resume_auth_sha256 is not None:
            require(len(halts) == 1, "resume_auth_sha256")
            halt, = halts
            require(halt["status"] == "failed" and halt["failure"] == "authentication"
                    and halt["assignment_dispatched"] is False, "resume_auth_sha256")
            result = root / halt["assignment"] / "result.json"
            require(sha256(result.read_bytes()).hexdigest() == resume_auth_sha256, "resume_auth_sha256")
        elif halts:
            return len(rows), True
        reserved = {row["assignment"] for row in rows}
        count = 0
        for slot in schedule():
            if slot.key in reserved:
                continue
            if limit is not None and count >= limit:
                break
            directory = root / slot.key
            directory.mkdir(mode=0o700, exist_ok=True)
            # run_slot durably reserves the result before opening an app-server.
            count += 1
            row = run_slot(directory, slot, connect, clock, int(timeout * 1e9))
            if row["halt"]:
                return len(rows) + count, True
        return len(rows) + count, False


def export_packets(rows):
    return {row["review_key"]: {k: row.get(k) for k in (
        "status", "artifacts", "mapping", "focused_exit", "integration_exit")}
        for row in sorted(rows, key=lambda row: row["review_key"])}


def summarize(rows, verdicts):
    slots = schedule()
    by_key = {row["assignment"]: row for row in rows}
    keys = {row["review_key"] for row in rows}
    require(len(by_key) == len(keys) == len(rows)
            and by_key.keys() <= {slot.key for slot in slots}, "identity")
    require(type(verdicts) is dict and verdicts.keys() <= keys, "review")
    for verdict in verdicts.values():
        require(type(verdict) is dict and verdict.keys() == {"verdict", "elapsed_ns"}
                and verdict["verdict"] in ("pass", "fail") and (
                    verdict["elapsed_ns"] is None
                    or type(verdict["elapsed_ns"]) is int and verdict["elapsed_ns"] >= 0), "review")
    rows = [dict(row, review=verdicts.get(row["review_key"])) for row in rows]
    by_key = {row["assignment"]: row for row in rows}
    missing_slots = [slot.key for slot in slots if slot.key not in by_key]
    required = ("status", "attempt", "elapsed_ns", "total_tokens", "stale_edits", "retries",
                "duplicate_changes", "displaced_changes", "missed_dependencies", "message_count", "evaluation_ns",
                "redo_causes", "focused_exit", "integration_exit", "events", "review")
    missing = {row["assignment"]: [key for key in required if row.get(key) is None]
               + (["review_elapsed_ns"] if row["review"] and row["review"]["elapsed_ns"] is None else [])
               for row in rows}
    missing = {assignment: fields for assignment, fields in missing.items() if fields}

    def ratio(before, after):
        if type(before) is int and before > 0 and type(after) is int and after >= 0:
            return Fraction(after - before, before)
        return None

    def check(row):
        return bool(row and row["status"] == "completed" and row["focused_exit"] == 0
                    and row["integration_exit"] == 0 and (row["review"] or {}).get("verdict") == "pass")

    pairs, relay_ratios, token_ratios, wall_ratios = [], [], [], []
    for single in slots[::3]:
        fixture, repeat = single.fixture, single.repeat
        native = by_key.get(Slot(fixture, repeat, "native").key, {})
        routed = by_key.get(Slot(fixture, repeat, "routed").key, {})
        old, new = native.get("stale_edits"), routed.get("stale_edits")
        stale_win = new < old if type(old) is type(new) is int else None
        token_ratio = ratio(native.get("total_tokens"), routed.get("total_tokens"))
        wall_ratio = ratio(native.get("elapsed_ns"), routed.get("elapsed_ns"))
        pairs.append(dict(fixture=fixture, repeat=repeat, stale_win=stale_win,
                          native_correct=check(native), routed_correct=check(routed),
                          token_ratio=float(token_ratio) if token_ratio is not None else None,
                          wall_ratio=float(wall_ratio) if wall_ratio is not None else None))
        if fixture == "independent":
            token_ratios.append(token_ratio)
            wall_ratios.append(wall_ratio)
        else:
            pub, relay, use = (routed.get(k) for k in ("publication_ns", "relay_ns", "verified_use_ns"))
            relay_ratios.append(Fraction(relay - pub, use - pub)
                                if all(type(t) is int for t in (pub, relay, use))
                                and pub <= relay <= use and use > pub else None)
    token_median, wall_median = [median(ratios) if None not in ratios else None
                                for ratios in (token_ratios, wall_ratios)]
    wins = sum(pair["stale_win"] is True for pair in pairs if pair["fixture"] == "dependent")
    decision = "retain_native"
    if missing_slots:
        decision = "blocked"
    elif missing or token_median is None or wall_median is None:
        decision = "inconclusive"
    elif (wins >= 2 and all(pair["routed_correct"] for pair in pairs)
          and token_median <= Fraction(1, 10) and wall_median <= Fraction(1, 10)):
        decision = "adopt"
    baseline = {"adopt": "routed", "blocked": None}.get(decision, "native")
    return dict(decision=decision, baseline=baseline,
                missing_slots=missing_slots, missing_observations=missing, rows=rows, pairs=pairs,
                dependent_stale_wins=wins,
                independent_token_median=float(token_median) if token_median is not None else None,
                independent_wall_median=float(wall_median) if wall_median is not None else None,
                relay_ratios=[float(r) if r is not None else None for r in relay_ratios],
                propose_direct_delivery=sum(r is not None and r > Fraction(1, 4) for r in relay_ratios) >= 2)


def live_connection(codex, auth_file):
    executable = shutil.which(codex)
    require(executable is not None, "codex_version", halt=True)
    raw = auth_file.read_bytes()
    auth = parse(raw)
    tokens = auth.get("tokens") or {}
    require(auth.get("auth_mode") == "chatgpt" and not auth.get("OPENAI_API_KEY")
            and all(isinstance(tokens.get(k), str) and tokens[k]
                    for k in ("id_token", "access_token", "refresh_token", "account_id")),
            "authentication", halt=True)
    @contextmanager
    def connect(_slot, cwd):
        home = cwd.parent / "home"
        codex_home = home / ".codex"
        codex_home.mkdir(mode=0o700, parents=True)
        (codex_home / "auth.json").touch(mode=0o600, exist_ok=False)
        (codex_home / "auth.json").write_bytes(raw)
        (codex_home / "config.toml").write_text(APP_SERVER_CONFIG, encoding="utf-8")
        env = {"PATH": os.environ.get("PATH", os.defpath), "HOME": str(home),
               "CODEX_HOME": str(codex_home), "TMPDIR": str(cwd.parent), "LANG": "en_US.UTF-8"}
        version = subprocess.run([executable, "--version"], cwd=cwd, env=env, timeout=5,
                                 stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False)
        require(version.returncode == 0 and version.stdout.strip() == f"codex-cli {VERSION}".encode(),
                "codex_version", halt=True)
        with subprocess.Popen([executable, "app-server", "--stdio", "--strict-config"], cwd=cwd,
                              start_new_session=True,
                              env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL) as process:
            try:
                yield Pipe(process, tokens["account_id"])
            finally:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                process.wait(timeout=5)

    return connect


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="execute the frozen schedule, skipping reserved slots")
    run.add_argument("--codex", default="codex")
    run.add_argument("--auth-file", type=Path, required=True)
    run.add_argument("--timeout", type=int, default=180, metavar="SECONDS")
    run.add_argument("--limit", type=int, metavar="SLOTS", help="attempt at most this many new slots")
    run.add_argument("--resume-auth-sha256", metavar="SHA256",
                     help="acknowledge the sole pre-dispatch authentication halt by its result.json digest")
    sub.add_parser("packets", help="export individually keyed masked review packets")
    summary = sub.add_parser("summary", help="apply the decision rule to saved evidence")
    summary.add_argument("--verdicts", type=Path, required=True)
    for command in (run, summary, sub.choices["packets"]):
        command.add_argument("--journal", type=Path, required=True)
    args = parser.parse_args()
    root = args.journal.resolve()
    try:
        require(not root.is_relative_to(FIXTURES.parents[2]), "private_directory")
        if args.command == "run":
            require(1 <= args.timeout <= 600, "timeout_range")
            require(args.limit is None or args.limit > 0, "limit_range")
            attempted, halted = run_trial(
                root, live_connection(args.codex, args.auth_file), timeout=args.timeout, limit=args.limit,
                resume_auth_sha256=args.resume_auth_sha256)
            print(encode({"attempted": attempted, "halted": halted}))
            return int(halted or (args.limit is None and attempted != len(schedule())))
        with (root / ".lock").open("r") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_SH | fcntl.LOCK_NB)
            except BlockingIOError:
                raise TrialError("trial_active") from None
            rows = load_rows(root)
            output = (export_packets(rows) if args.command == "packets"
                      else summarize(rows, parse(args.verdicts.read_bytes())))
        print(json.dumps(output, indent=2, allow_nan=False))
        return 0
    except TrialError as exc:
        parser.exit(2, f"dependency trial: {exc}\n")
    except (OSError, ValueError, LookupError, TypeError, AttributeError):
        parser.exit(2, "dependency trial: invalid input or unavailable local file\n")


if __name__ == "__main__":
    raise SystemExit(main())
