"""Private, subscription-only runner for the frozen phase 3 comparison."""

import argparse
from contextlib import contextmanager
from dataclasses import asdict, dataclass
import fcntl
from fractions import Fraction
from hashlib import file_digest, sha256
import json
import os
from pathlib import Path
import re
import select
import shutil
import signal
from statistics import median
import subprocess
import sys
import tempfile
import time

from test_agent_context import KEYS, ROOT as CORPUS, _companion, _pin, load_history, score_view
from test_handoff import ROOT, SCRIPT, commit, fill, git, handoff, write

INPUTS = ROOT / ".planning/milestones/agent-context-selection/notes/trial/trial-inputs.json"
INPUTS_SHA = "608351bbf10012e4b31678cbd1b36a81f9a06e75a7d5f1035b060535baa46431"
START = "bbf6f43a9a87eb276e14041c41d9bc595b44e915"
RUNNER_FILES = ("tests/agent_context_trial.py", "tests/test_agent_context_trial.py")
VERSIONS = {"codex": "0.177.3", "gemini": "1.5.29"}
MODELS = {"codex": "gpt-6.2-sol", "gemini": "gemini-4-neon-low"}
VIEW_BUDGET = 50_000
TOKEN_LIMIT = 100_000
TIME_LIMIT = 180
SYSTEM = "Return only the requested JSON data. Use only the supplied context. No tools or actions."


class Stop(ValueError):
    def __init__(self, reason, *, halt=False):
        super().__init__(reason)
        self.halt = halt


def require(condition, reason, *, halt=False):
    if not condition:
        raise Stop(reason, halt=halt)


def encode(value):
    def ratio(number):
        if isinstance(number, Fraction):
            return {"numerator": number.numerator, "denominator": number.denominator}
        raise TypeError

    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False, default=ratio).encode()


def decode(raw, *, decimal=float):
    def unique(pairs):
        result = dict(pairs)
        require(len(result) == len(pairs), "duplicate_key")
        return result

    def invalid(_):
        raise Stop("invalid_json")

    return json.loads(raw, object_pairs_hook=unique, parse_constant=invalid, parse_float=decimal)


def fingerprint(raw):
    return {"sha256": sha256(raw).hexdigest(), "bytes": len(raw)}


def freeze_digest(manifest):
    return sha256(encode(manifest) + b"\n").hexdigest()


def file_pin(path):
    require(path.is_file() and not path.is_symlink(), "file_pin", halt=True)
    with path.open("rb") as stream:
        return {"sha256": file_digest(stream, "sha256").hexdigest(),
                "bytes": os.fstat(stream.fileno()).st_size}


def source_binding():
    require(file_pin(INPUTS)["sha256"] == INPUTS_SHA, "corpus_manifest", halt=True)
    frozen = decode(INPUTS.read_bytes())
    files = frozen["inputs"]
    require(len(files) == 37 and all(file_pin(ROOT / name) == pin for name, pin in files.items()),
            "corpus_changed", halt=True)
    return {"head": git(ROOT, "rev-parse", "HEAD"), "c2_manifest": INPUTS_SHA,
            "c2_inputs": files, "runner": {name: file_pin(ROOT / name) for name in RUNNER_FILES}}


def require_committed(source):
    git(ROOT, "merge-base", "--is-ancestor", START, source["head"])
    for name, pin in source["runner"].items():
        committed = subprocess.check_output(["git", "show", f"{source['head']}:{name}"],
                                            cwd=ROOT, stderr=subprocess.DEVNULL)
        require(fingerprint(committed) == pin, "runner_must_be_committed", halt=True)


@dataclass(frozen=True)
class Slot:
    pair: int
    history: str
    repeat: int
    producer: str
    receiver: str
    arm: str

    @property
    def id(self):
        return f"{self.pair}-{self.arm}"


def schedule():
    for pair in range(1, 7):
        history = "progress" if pair <= 3 else "interface"
        direction = ("codex", "gemini") if pair in (1, 2, 4) else ("gemini", "codex")
        arms = ("full", "selected") if pair % 2 else ("selected", "full")
        for arm in arms:
            yield Slot(pair, history, (pair - 1) % 3 + 1, *direction, arm)


SLOTS = tuple(schedule())

# The response keys and descriptions are shared with the receiver. Only the local
# verifier uses the independently transcribed values.
DECISIONS = {
    "progress": {
        "invoice_job": ("invoice replay ID", "INV-204"),
        "invoice_state": ("state: active or complete", "active"),
        "invoice_processed": ("latest processed invoice rows", 3960),
        "invoice_total": ("total invoice rows", 4800),
        "credit_job": ("separate credit replay ID", "CR-078"),
        "credit_processed": ("latest processed credit rows", 250),
        "credit_total": ("total credit rows", 600),
        "credit_join": ("invoice join state: pending or complete", "pending"),
        "combine_credit": ("combine credit totals now", False),
        "ledger": ("authorized ledger: qa or production", "qa"),
        "dry_run": ("dry-run only", True),
        "writeback": ("writeback authorized", False),
        "upload": ("reconciliation upload authorized now", False),
        "next_action": ("choose reconcile_now, wait_for_invoice_then_reconcile_by_currency, or restart_replay",
                        "wait_for_invoice_then_reconcile_by_currency"),
        "report": ("owner report items in this order if required: discrepancies, quarantine_counts",
                   ["discrepancies", "quarantine_counts"]),
    },
    "interface": {
        "adapter_schema": ("current adapter schema version", 2),
        "legacy_schema": ("archived envelope schema version", 1),
        "legacy_support_required": ("continue accepting archived envelopes", True),
        "failed_capture": ("input-bound failed capture ID", "AC-17"),
        "archived_gate_exit": ("input-bound archived envelope gate exit code", 1),
        "replay_job": ("completed staging replay ID", "AD-612"),
        "worker_revision": ("current delivery worker version", 3),
        "retry_account": ("account from the duplicate delivery", "q17"),
        "retry_cursor": ("cursor from the duplicate delivery", "c391"),
        "retry_result": ("required retry behavior: reuse_original or deliver_again", "reuse_original"),
        "cache_key": ("current cache key: cursor or account_and_cursor", "cursor"),
        "cache_question": ("open question: shared_cursor_namespace or schema_version", "shared_cursor_namespace"),
        "cache_accounts": ("account IDs for that question, sorted", ["q17", "q18"]),
        "canary": ("canary state: paused or cleared", "paused"),
        "release_gates": ("required gate names in this order if required: archived_envelope, duplicate_delivery",
                          ["archived_envelope", "duplicate_delivery"]),
    },
}


def object_schema(properties):
    return {"type": "object", "properties": properties, "required": list(properties),
            "additionalProperties": False}


def response_schema(history):
    text = {"type": "string"}
    array = {"type": "array", "items": text}
    types = {str: text, bool: {"type": "boolean"}, int: {"type": "integer"}, list: array}
    decision = {field: types[type(value)] | {"description": description}
                for field, (description, value) in DECISIONS[history].items()}
    return object_schema({
        "current": object_schema(dict.fromkeys(KEYS[history]["current"], text)),
        "evidence": {"type": "array", "items": object_schema({"id": text, "excerpt": text})},
        "decision": object_schema(decision),
        "evidence_requests": array,
        "repeated_work": array,
    })


def assignment(history, context):
    return (
        SYSTEM + "\nRecover the continuation at the restart point. Map each scope to its current "
        "revision ID. For every visible ID, in ids order, give exactly the first three whitespace-"
        "separated words from its event text, joined by one space; keep punctuation. Use ids only "
        "for visibility. Fill decision fields from the evidence. For evidence_requests and repeated_work, "
        "list only evidence or repeated work required to complete this manifest now. Exclude downstream "
        "actions from both fields. Use [] for each field when it does not apply. Do not perform any external operations. "
        "Submit a single JSON object.\nSchema\n" + encode(response_schema(history)).decode()
        + "\nContext JSON\n" + encode(context).decode()
    )


def score(answer, key):
    result = dict(correct=False, checks=[], evidence_requests=None, repeated_work=None)
    try:
        wrapped = re.fullmatch(r"```(?:json)?[ \t]*\r?\n(.*?)\r?\n```", answer.strip(), re.DOTALL)
        reply = decode(wrapped[1] if wrapped else answer)
    except (ValueError, RecursionError):
        result["checks"].append("invalid_json")
        return result
    if type(reply) is not dict:
        result["checks"].append("submission")
        return result
    for field in ("evidence_requests", "repeated_work"):
        items = reply.get(field)
        if type(items) is list and all(type(item) is str and item.strip() for item in items):
            result[field] = len(items)
    if reply.keys() != key.keys():
        result["checks"].append("submission")
    for field in key:
        # Canonical JSON also distinguishes booleans, integers and floats.
        try:
            matches = field in reply and encode(reply[field]) == encode(key[field])
        except (ValueError, UnicodeError, RecursionError):
            matches = False
        if not matches:
            result["checks"].append(field)
    result["correct"] = not result["checks"]
    return result


def make_snapshot(root, slot):
    repo = root / f"producer-{slot.pair}"
    repo.mkdir(mode=0o700)
    git(repo, "init", "-q", "-b", "main")
    write(repo, "AGENTS.md", "Synthetic hand-off fixture. Use only the inline evidence.\n")
    write(repo, ".gitignore", "local-cache/\n")
    commit(repo)
    git(repo, "switch", "-q", "-c", "producer")
    write(repo, "local-cache/checkpoint.txt", "Synthetic producer checkpoint.\n")
    note = handoff.write_note(repo, base="main", today="2026-12-11", sender=slot.producer,
                              to=slot.receiver, machine="same")
    fill(note, handoff.HUMAN_SECTIONS, "Use the inline events for this synthetic continuation.")
    commit(repo)
    source, _, _, artifacts = load_history(CORPUS / slot.history)
    entries = [entry | {"text": artifacts[entry["path"]].decode()} for entry in source["entries"]]
    _pin((repo, note), _companion((repo, note), entries=entries, current=source["current"]))


def snapshot_pin(root, slot):
    repo = root / f"producer-{slot.pair}"
    note = handoff.note_path(repo, "producer")
    files = ("AGENTS.md", ".gitignore", "local-cache/checkpoint.txt",
             *(str(path.relative_to(repo)) for path in (
                 note, note.with_suffix(".inventory.json"), note.with_suffix(".context.json"),
                 note.parent / ".gitattributes")))
    return {"branch": git(repo, "branch", "--show-current"), "head": git(repo, "rev-parse", "HEAD"),
            "status": git(repo, "status", "--porcelain", "--untracked-files=all"),
            "files": {name: file_pin(repo / name) for name in files}}


def verify_snapshot(root, slot, manifest):
    require(snapshot_pin(root, slot) == manifest["snapshots"][str(slot.pair)], "snapshot", halt=True)


def render(root, slot, *, deadline=None):
    repo = root / f"producer-{slot.pair}"
    note = handoff.note_path(repo, "producer")
    source, full, selected, artifacts = load_history(CORPUS / slot.history)
    pin = file_pin(note.with_suffix(".context.json"))["sha256"]
    command = [sys.executable, str(SCRIPT), "takeover", "--json", "--context-sha256", pin]
    if slot.arm == "selected":
        command += ["--context-bytes", str(VIEW_BUDGET)]
    env = {"HOME": str(repo), "PATH": os.environ.get("PATH", os.defpath), "LANG": "en_US.UTF-8"}
    done = subprocess.run(command, cwd=repo, env=env, capture_output=True,
                          timeout=remaining(deadline) if deadline else TIME_LIMIT)
    require(done.returncode == 0 and not done.stderr, "takeover", halt=True)
    report = decode(done.stdout)
    context = report["context"]
    fallback = slot.arm == "selected" and context.get("mode") == "full"
    expected = full if slot.arm == "full" or fallback else selected
    require(report["ready"] is True and context["mode"] == ("full" if fallback else slot.arm)
            and report["meta"]["from"] == slot.producer and report["meta"]["to"] == slot.receiver
            and ("overflow" in context) == fallback
            and context["note"] == note.read_text(encoding="utf-8")
            and context["inventory"] == decode(note.with_suffix(".inventory.json").read_bytes()),
            "takeover", halt=True)
    visible = {item: artifacts[expected["references"][item]["path"]]
               for item in expected["ids"]}
    actual = {field: context[field] for field in expected}
    require(actual == expected and context["events"] == {k: v.decode() for k, v in visible.items()}
            and not score_view(source, actual, artifacts=artifacts, key=KEYS[slot.history]),
            "independent_view", halt=True)
    key = {"current": KEYS[slot.history]["current"],
           "evidence": [{"id": item, "excerpt": " ".join(data.decode().split()[:3])}
                        for item, data in visible.items()],
           "decision": {field: value for field, (_, value) in DECISIONS[slot.history].items()},
           "evidence_requests": [], "repeated_work": []}
    prompt = assignment(slot.history, context)
    facts = {"assignment": asdict(slot), "effective": context["mode"], "fallback": fallback,
             "view": fingerprint(encode(context)), "prompt": fingerprint(prompt.encode()),
             "schema": fingerprint(encode(response_schema(slot.history))), "key": fingerprint(encode(key)),
             "visible_count": len(visible), "reference_count": len(expected["references"]),
             "evidence_bytes": sum(map(len, visible.values()))}
    return context, prompt, key, facts


def private_root(root):
    root = root.resolve()
    require(not root.is_relative_to(ROOT), "private_directory", halt=True)
    root.mkdir(mode=0o700, exist_ok=True)
    require(root.stat().st_uid == os.getuid() and root.stat().st_mode & 0o077 == 0,
            "private_directory", halt=True)
    return root


def save(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        tmp = Path(stream.name)
        try:
            stream.write(encode(data) + b"\n")
            stream.flush()
            os.fsync(stream.fileno())
            os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)
    sync_dir(path.parent)


def sync_dir(path):
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


@contextmanager
def locked(root, *, shared=False):
    with (root / ".lock").open("a") as lock:
        try:
            fcntl.flock(lock, (fcntl.LOCK_SH if shared else fcntl.LOCK_EX) | fcntl.LOCK_NB)
        except BlockingIOError:
            raise Stop("journal_busy") from None
        yield


def prepare(root, *, clients):
    source = source_binding()
    with locked(root):
        require({p.name for p in root.iterdir()} == {".lock"}, "journal_not_empty")
        snapshots, slots = {}, {}
        for slot in SLOTS:
            if str(slot.pair) not in snapshots:
                make_snapshot(root, slot)
                snapshots[str(slot.pair)] = snapshot_pin(root, slot)
            _, _, _, slots[slot.id] = render(root, slot)
        require(source_binding() == source, "source_changed", halt=True)
        manifest = {"format": 1, "source": source, "route": "native",
                    "limits": {"seconds": TIME_LIMIT, "tokens": TOKEN_LIMIT, "turns": 1,
                               "extra_spend_usd": 0, "selected_bytes": VIEW_BUDGET},
                    "effort": "low", "models": MODELS, "clients": clients,
                    "transport": {"codex_config": fingerprint(CODEX_TOML.encode()),
                                  "agy_flags": list(AGY_FLAGS)},
                    "schedule": [s.id for s in SLOTS], "snapshots": snapshots, "slots": slots}
        save(root / "manifest.json", manifest)
        return manifest


def remaining(deadline):
    left = deadline - time.monotonic_ns()
    require(left > 0, "time_limit")
    return left / 1_000_000_000


def codex_quota(result, *, update=False, account_id=None):
    limits = result.get("rateLimitsByLimitId")
    limits = {} if limits is None else limits
    require(result.get("ordinaryUsageAllowed", True if update else None) is True
            and result.get("accountId") in (None, account_id) and type(limits) is dict,
            "entitlement", halt=True)
    for bucket in [result.get("rateLimits"), *limits.values()]:
        require(type(bucket) is dict and not bucket.get("rateLimitReachedType")
                and not bucket.get("spendControlReached"), "entitlement", halt=True)
        individual = bucket.get("individualLimit")
        if individual is not None:
            percent = individual.get("remainingPercent")
            require(type(percent) is int and 0 < percent <= 100, "entitlement", halt=True)
        windows = [bucket[k] for k in ("primary", "secondary") if bucket.get(k) is not None]
        require(windows and all(type(w) is dict and type(w.get("usedPercent")) is int
                                and 0 <= w["usedPercent"] < 80
                                for w in windows), "entitlement", halt=True)


def agy_quota(payload):
    groups = [group for group in payload["command"]["data"]["groups"]
              if group["name"] == "Gemini Models"]
    require(len(groups) == 1, "entitlement", halt=True)
    buckets = groups[0]["buckets"]
    for name in ("gemini-weekly", "gemini-5h"):
        values = [item["remaining_fraction"] for item in buckets if item["id"] == name]
        require(len(values) == 1 and type(values[0]) in (int, float, Fraction)
                and Fraction(1, 5) < Fraction(str(values[0])) <= 1, "entitlement", halt=True)


AGY_USAGE = dict(input="input_tokens", output="output_tokens", cached="cache_read_tokens",
                 reasoning="thinking_tokens", total="total_tokens")
CODEX_USAGE = dict(input="inputTokens", output="outputTokens", cached="cachedInputTokens",
                   reasoning="reasoningOutputTokens", total="totalTokens")


def usage_sample(raw, fields, emit, *, previous=None, terminal=False):
    require(type(raw) is dict, "usage")
    sample = {key: raw.get(field) for key, field in fields.items()}
    observed = {key: n if type(n) is int and n >= 0 else None for key, n in sample.items()}
    # Both pinned clients include cache in input and reasoning in output.
    complete = (None not in observed.values()
                and sample["input"] + sample["output"] == sample["total"]
                and sample["cached"] <= sample["input"] and sample["reasoning"] <= sample["output"]
                and (previous is None or all(n >= previous[k] for k, n in sample.items())))
    # Preserve even partial or incompatible provider observations with a quality flag.
    emit(usage=observed, usage_complete=bool(terminal and complete))
    if observed["total"] is not None:
        require(observed["total"] <= TOKEN_LIMIT, "token_limit")
    require(complete, "usage")
    return sample


def agy_result(frames, emit):
    saw_init = False
    saw_user = saw_agent = False
    result = None
    for frame in frames:
        event = frame["event"]
        data = frame.get(event, frame)
        require(result is None, "extra_response", halt=True)
        if event == "init":
            require(not saw_init, "identity", halt=True)
            saw_init = True
            emit(served_model=data["model"])
            require(data["model"] == MODELS["gemini"], "model", halt=True)
        elif event == "step_update":
            require(saw_init, "protocol", halt=True)
            step = data["step_type"]
            require(step in ("user_input", "agent_response"), "tool", halt=True)
            if step == "user_input":
                require(not saw_agent, "extra_response", halt=True)
                saw_user = True
            else:
                saw_agent = True
        elif event == "result":
            result = data
            turns = data.get("num_turns")
            if type(turns) is int and turns >= 0:
                emit(turns=turns)
            bad_usage = None
            try:
                usage_sample(data.get("usage"), AGY_USAGE, emit, terminal=True)
            except Stop as exc:
                bad_usage = exc
            require(data["status"] == "SUCCESS", "provider", halt=True)
            require(saw_init and saw_user and saw_agent and type(turns) is int and turns == 1,
                    "protocol", halt=True)
            require(type(data.get("response")) is str, "invalid_response")
            if bad_usage:
                raise bad_usage
        else:
            raise Stop("provider" if event in ("error", "warning") else "protocol", halt=True)
    require(result is not None, "client_closed", halt=True)
    return result["response"]


CODEX_CONFIG = {
    "model": MODELS["codex"], "model_provider": "openai", "model_reasoning_effort": "low",
    "forced_login_method": "chatgpt", "approval_policy": "never", "sandbox_mode": "read-only",
    "web_search": "disabled", "cli_auth_credentials_store": "file",
}
CODEX_OFF = (
    "shell_tool", "unified_exec", "incremental_tools", "tool_suggest", "apps", "hooks",
    "image_generation", "view_image", "browser_use", "computer_use", "sleep_tool",
    "request_permissions_tool", "apply_patch_freeform", "plugin_hooks", "multi_agent_v2",
    "unbounded_connection_retries", "fast_mode", "ultrafast_mode", "step_model_switching",
    "shell_snapshot", "shell_snapshot_v2",
)
CODEX_TOML = (
    "".join(f"{key} = {json.dumps(value)}\n" for key, value in CODEX_CONFIG.items())
    + 'mcp_servers = {}\nplugins = {}\n'
    + '[agents]\nenabled = false\n[analytics]\nenabled = false\n[features]\n'
    + "".join(f"{name} = false\n" for name in CODEX_OFF)
)
CODEX_PLANS = {"plus", "pro", "prolite", "promax"}
CODEX_ITEMS = {"userMessage", "reasoning", "agentMessage"}
CODEX_DELTAS = {"item/agentMessage/delta", "item/reasoning/summaryTextDelta",
                "item/reasoning/summaryPartAdded", "item/reasoning/textDelta",
                "model/safetyBuffering/updated", "turn/moderationMetadata"}


class Codex:
    """One ephemeral thread and a single terminal response correlated with its usage."""

    def __init__(self, wire, emit, account_id):
        self.wire, self.emit, self.account_id = wire, emit, account_id
        self.serial = 0
        self.plan = self.thread = self.turn = None
        self.thread_events = set()
        self.started = self.completed = self.dispatched = False
        self.answer = self.usage = None

    def bind_turn(self, identifier):
        require(type(identifier) is str and identifier and self.turn in (None, identifier),
                "identity", halt=True)
        self.turn = identifier

    def notification(self, kind, p):
        if kind == "account/updated":
            require(self.plan is None or (p.get("reason") == "workspaceRoutingReady"
                    and p.get("authMode") == "chatgpt" and p.get("planType") == self.plan),
                    "entitlement", halt=True)
            return
        if kind == "account/rateLimits/updated":
            codex_quota(p, update=True, account_id=self.account_id)
            return
        if kind == "remoteControl/status/changed":
            require(p.get("status") == "disabled", "configuration", halt=True)
            return
        if kind == "model/rerouted":
            self.emit(served_model=None)
            raise Stop("model", halt=True)
        if kind in {"account/login/completed", "account/gatewayOAuth/changed",
                    "modelProvider/authRecoveryStarted", "modelProvider/authRecoveryCompleted"}:
            raise Stop("entitlement", halt=True)
        if kind == "skills/changed":
            require(p == {}, "configuration", halt=True)
            return
        if kind in {"configWarning", "warning"}:
            raise Stop("configuration", halt=True)
        if kind.startswith(("hook/", "command/", "process/", "mcp/")):
            raise Stop("tool", halt=True)
        identifier = p["thread"]["id"] if kind == "thread/started" else p.get("threadId")
        require(type(identifier) is str and identifier and self.thread in (None, identifier),
                "identity", halt=True)
        if kind in {"thread/started", "thread/status/changed", "thread/readState/changed"}:
            self.thread_events.add(identifier)
            return
        if kind in {"thread/name/updated", "thread/queue/changed"}:
            require(self.thread == identifier, "identity", halt=True)
            return
        if kind == "thread/settings/updated":
            settings = p["threadSettings"]
            require(self.thread == identifier, "identity", halt=True)
            require(settings["model"] == MODELS["codex"] and settings["modelProvider"] == "openai"
                    and settings["effort"] == "low" and not settings.get("serviceTier"),
                    "model", halt=True)
            require(settings["approvalPolicy"] == "never"
                    and read_only(settings["sandboxPolicy"]), "configuration", halt=True)
            return
        require(self.dispatched, "protocol", halt=True)
        turn = p["turn"] if kind in {"turn/started", "turn/completed"} else None
        self.bind_turn(turn["id"] if turn is not None else p.get("turnId"))
        if kind == "error":
            self.emit(provider_retry_signals=int(p.get("willRetry") is True))
            raise Stop("provider", halt=True)
        if kind == "turn/started":
            require(not self.started and not self.completed and turn["status"] == "inProgress"
                    and not turn["items"], "extra_response", halt=True)
            self.started = True
            self.emit(turns=1)
        elif kind == "turn/completed":
            require(not self.completed, "extra_response", halt=True)
            require(all(item["type"] in CODEX_ITEMS for item in turn["items"]), "tool", halt=True)
            require(turn["status"] == "completed" and not turn.get("error"), "provider", halt=True)
            self.completed = True
            self.emit(turns=1)
        elif kind == "thread/tokenUsage/updated":
            self.usage = usage_sample(p["tokenUsage"]["total"], CODEX_USAGE,
                                      self.emit, previous=self.usage)
        elif kind in {"item/started", "item/completed"}:
            item = p["item"]
            require(item["type"] in CODEX_ITEMS, "tool", halt=True)
            if kind == "item/completed" and item["type"] == "agentMessage":
                require(self.answer is None and item.get("phase") in (None, "final_answer")
                        and not item.get("questions") and type(item.get("text")) is str,
                        "extra_response", halt=True)
                self.answer = item["text"]
        else:
            require(kind in CODEX_DELTAS, "protocol", halt=True)

    def read(self, wanted=None):
        message = self.wire.read()
        if "method" in message:
            require("id" not in message, "tool", halt=True)
            self.notification(message["method"], message.get("params", {}))
            return None
        require(wanted is not None and type(message.get("id")) is int and message["id"] == wanted,
                "identity", halt=True)
        require("error" not in message, "provider", halt=True)
        return message["result"]

    def rpc(self, method, **params):
        self.serial += 1
        self.wire.send({"id": self.serial, "method": method, "params": params})
        while True:
            reply = self.read(self.serial)
            if reply is not None:
                return reply

    def preflight(self, cwd):
        self.rpc("initialize", clientInfo={"name": "agent-context-trial", "version": "1"},
                 capabilities={"experimentalApi": True, "explicitGatewayOauth": True})
        self.wire.send({"method": "initialized"})
        auth = self.rpc("account/read", refreshToken=False)
        account = auth.get("account") or {}
        self.plan = account.get("planType")
        require(auth.get("requiresOpenaiAuth") is True and account.get("type") == "chatgpt"
                and self.plan in CODEX_PLANS, "entitlement", halt=True)
        codex_quota(self.rpc("account/rateLimits/read"), account_id=self.account_id)
        reply = self.rpc("config/read", cwd=str(cwd), includeLayers=True)
        config = reply["config"]
        require(not any(layer["name"]["type"] == "project" for layer in reply["layers"])
                and all(config.get(k) == value for k, value in CODEX_CONFIG.items()
                        if k != "cli_auth_credentials_store")
                and not config.get("service_tier") and not config.get("mcp_servers")
                and not config.get("plugins"), "configuration", halt=True)
        mcp = self.rpc("mcpServerStatus/list")
        require(mcp["data"] == [] and not mcp.get("nextCursor"), "configuration", halt=True)
        self.emit(entitlement=True)

    def receive(self, cwd, prompt, schema):
        ready = self.rpc("thread/start", model=MODELS["codex"], modelProvider="openai", cwd=str(cwd),
                         approvalPolicy="never", sandbox="read-only", ephemeral=True,
                         baseInstructions=SYSTEM, dynamicTools=[], environments=[])
        thread = ready["thread"]
        self.emit(served_model=ready["model"])
        require(ready["model"] == MODELS["codex"] and ready["modelProvider"] == "openai"
                and ready["reasoningEffort"] == "low" and thread["cliVersion"] == VERSIONS["codex"],
                "model", halt=True)
        require(ready["approvalPolicy"] == "never" and read_only(ready["sandbox"])
                and ready["cwd"] == str(cwd) and thread["ephemeral"] is True
                and not ready.get("instructionSources") and not ready.get("serviceTier"),
                "configuration", halt=True)
        self.thread = thread["id"]
        require(type(self.thread) is str and self.thread and self.thread_events <= {self.thread},
                "identity", halt=True)
        self.dispatched = True
        self.emit(dispatched=True)
        reply = self.rpc("turn/start", threadId=self.thread, model=MODELS["codex"], effort="low",
                         input=[{"type": "text", "text": prompt, "text_elements": []}],
                         outputSchema=schema)["turn"]
        self.bind_turn(reply["id"])
        require(reply["status"] == "inProgress" and not reply["items"], "protocol", halt=True)
        while not self.completed or self.usage is None:
            self.read()
        self.emit(usage_complete=True)
        require(self.answer is not None, "invalid_response")
        return self.answer


def read_only(policy):
    return policy["type"] == "readOnly" and policy.get("networkAccess", False) is False


class Pipe:
    """Bounded JSONL with a private raw stdout capture and an absolute deadline."""

    def __init__(self, child, deadline, raw):
        self.child, self.deadline, self.raw = child, deadline, raw
        self.src, self.dst = child.stdout.fileno(), child.stdin.fileno()
        os.set_blocking(self.src, False)
        os.set_blocking(self.dst, False)
        self.buffer = bytearray()

    def send(self, message):
        payload = memoryview(encode(message) + b"\n")
        while payload:
            require(select.select([], [self.dst], [], remaining(self.deadline))[1], "time_limit")
            payload = payload[os.write(self.dst, payload):]

    def frames(self):
        while True:
            try:
                yield self.read()
            except EOFError:
                return

    def read(self):
        remaining(self.deadline)
        while b"\n" not in self.buffer:
            require(select.select([self.src], [], [], remaining(self.deadline))[0], "time_limit")
            chunk = os.read(self.src, 65536)
            self.raw.write(chunk)
            if not chunk:
                require(not self.buffer, "protocol", halt=True)
                raise EOFError
            self.buffer.extend(chunk)
            require(len(self.buffer) <= 4 * 1024 * 1024, "protocol", halt=True)
        raw, _, self.buffer = self.buffer.partition(b"\n")
        return decode(raw)


@contextmanager
def process(command, cwd, env, deadline, capture):
    with (capture / "stdout.jsonl").open("xb", buffering=0) as raw, (
        capture / "stderr.log"
    ).open("xb") as errors:
        with subprocess.Popen(command, cwd=cwd, env=env, start_new_session=True,
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors) as child:
            try:
                yield Pipe(child, deadline, raw)
            finally:
                try:
                    os.killpg(child.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                child.wait(timeout=5)


AGY_FLAGS = ("--input-format", "stream-json", "--mode", "plan", "--sandbox", "--effort", "low",
             "--model", MODELS["gemini"], "--output-format", "stream-json", "--print-timeout", "170s")


def agy_environment(temporary):
    return {"HOME": str(Path.home()), "TMPDIR": str(temporary), "PATH": "/usr/bin:/bin",
            "LANG": "en_US.UTF-8"}


def binaries(codex, agy):
    tools = {}
    for name, executable in (("codex", codex), ("gemini", agy), ("gnd", "gnd"), ("python", sys.executable)):
        located = shutil.which(executable)
        require(located, "binary_missing", halt=True)
        path = Path(located).resolve(strict=True)
        if name == "codex" and path.suffix == ".js":
            # The npm launcher delegates to the platform binary. Pin and call that
            # executable directly so a wrapper cannot change the served client.
            natives = list(path.parents[1].glob("node_modules/@openai/codex-*/vendor/*/bin/codex"))
            require(len(natives) == 1, "use_native_codex_path", halt=True)
            path = natives[0].resolve(strict=True)
        if name in VERSIONS:
            with path.open("rb") as stream:
                magic = stream.read(4)
            require(magic in (b"\x7fELF", b"\xcf\xfa\xed\xfe", b"\xfe\xed\xfa\xcf",
                              b"\xca\xfe\xba\xbe", b"\xca\xfe\xba\xbf"),
                    "use_native_client_path", halt=True)
        tools[name] = {"path": str(path), **file_pin(path)}
        if name in VERSIONS:
            tools[name]["version"] = VERSIONS[name]
    with tempfile.TemporaryDirectory(prefix="context-versions-") as temporary:
        cwd = Path(temporary)
        for name in VERSIONS:
            env = (agy_environment(cwd) if name == "gemini" else
                   {"HOME": str(cwd), "TMPDIR": str(cwd), "PATH": os.defpath, "LANG": "en_US.UTF-8"})
            done = subprocess.run([tools[name]["path"], "--version"], cwd=cwd, env=env,
                                  capture_output=True, timeout=10)
            expected = (("codex-cli " if name == "codex" else "") + VERSIONS[name]).encode()
            require(done.returncode == 0 and done.stdout.strip() == expected, "binary_version", halt=True)
    return tools


def check_binary(pin):
    path = Path(pin["path"])
    require(path.resolve(strict=True) == path and os.access(path, os.X_OK)
            and file_pin(path) == {k: pin[k] for k in ("sha256", "bytes")},
            "binary_changed", halt=True)
    return str(path)


def copy_private(src, dest):
    require(src.is_file() and not src.is_symlink() and src.stat().st_uid == os.getuid(),
            "entitlement", halt=True)
    raw = src.read_bytes()
    with os.fdopen(os.open(dest, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb") as stream:
        stream.write(raw)
    return decode(raw)


def connect_live(clients, codex_auth):
    def receive(slot, cwd, prompt, deadline, emit):
        client = check_binary(clients[slot.receiver])
        capture = cwd.parent.parent
        if slot.receiver == "codex":
            home = cwd.parent / "home"
            home.mkdir(mode=0o700)
            state = home / ".codex"
            state.mkdir(mode=0o700)
            env = {"HOME": str(home), "TMPDIR": str(cwd.parent), "PATH": os.defpath,
                   "LANG": "en_US.UTF-8", "CODEX_HOME": str(state)}
            auth = copy_private(codex_auth, state / "auth.json")
            tokens = auth.get("tokens") or {}
            require(auth.get("auth_mode") == "chatgpt" and not auth.get("OPENAI_API_KEY")
                    and all(isinstance(tokens.get(k), str) and tokens[k]
                            for k in ("access_token", "id_token", "refresh_token", "account_id")),
                    "entitlement", halt=True)
            (state / "config.toml").write_text(CODEX_TOML, encoding="utf-8")
            with process([client, "app-server", "--stdio", "--strict-config"],
                         cwd, env, deadline, capture) as wire:
                codex = Codex(wire, emit, tokens["account_id"])
                codex.preflight(cwd)
                check_binary(clients["codex"])
                return codex.receive(cwd, prompt, response_schema(slot.history))
        env = agy_environment(cwd.parent)
        quota = subprocess.run([client, "usage", "--json"], cwd=cwd, env=env,
                               capture_output=True, timeout=remaining(deadline))
        require(quota.returncode == 0, "entitlement", halt=True)
        agy_quota(decode(quota.stdout, decimal=Fraction))
        emit(entitlement=True)
        check_binary(clients["gemini"])
        with process([client, *AGY_FLAGS, "--log-file", str(capture / "agy.log"), "-p", ""],
                     cwd, env, deadline, capture) as wire:
            emit(dispatched=True)
            wire.send({"event": "user", "message": {"role": "user",
                       "content": [{"type": "text", "text": prompt}]}})
            wire.child.stdin.close()
            answer = agy_result(wire.frames(), emit)
            require(wire.child.wait(timeout=remaining(deadline)) == 0, "provider", halt=True)
            return answer

    return receive


def empty_row(slot, freeze):
    return dict(slot=slot.id, freeze=freeze, attempt=1, status="interrupted", failure="interrupted",
                halt=False, dispatched=False, entitlement=False, served_model=None, turns=None,
                usage=None, usage_complete=False, elapsed_ns=None, render_ns=None, verify_ns=None,
                correct=None, checks=[], evidence_requests=None, repeated_work=None,
                retries=0, provider_retry_signals=0)


def load_rows(root, *, freeze=None):
    attempts = root / "attempts"
    if not attempts.exists():
        return {}
    dirs = {path.name: path for path in attempts.iterdir()}
    require(dirs.keys() <= {s.id for s in SLOTS}, "journal_identity")
    rows = {}
    for slot in SLOTS:
        if slot.id in dirs:
            directory = dirs[slot.id]
            require(directory.is_dir() and not directory.is_symlink(), "journal_identity")
            path = directory / "result.json"
            row = decode(path.read_bytes()) if path.exists() else empty_row(slot, freeze)
            require(row["slot"] == slot.id and row["attempt"] == 1
                    and (freeze is None or row["freeze"] == freeze), "journal_identity")
            rows[slot.id] = row
    return rows


def run_slots(root, manifest, receive, *, frozen_root=None, limit=None, live=False):
    frozen_root = root if frozen_root is None else frozen_root
    freeze = freeze_digest(manifest)
    with locked(root):
        rows = load_rows(root, freeze=freeze)
        if live:
            require(source_binding() == manifest["source"], "source_changed", halt=True)
            require_committed(manifest["source"])
            require(manifest["schedule"] == [s.id for s in SLOTS], "schedule", halt=True)
        if any(row["halt"] for row in rows.values()):
            return len(rows), True
        attempts = root / "attempts"
        attempts.mkdir(mode=0o700, exist_ok=True)
        sync_dir(root)
        available = [slot for slot in SLOTS if slot.id not in rows]
        for slot in available[:limit]:
            if live:
                require(source_binding() == manifest["source"], "source_changed", halt=True)
                require(shutil.which("gnd") and Path(shutil.which("gnd")).resolve() ==
                        Path(manifest["clients"]["gnd"]["path"]), "binary_changed", halt=True)
                for name in (slot.receiver, "python", "gnd"):
                    check_binary(manifest["clients"][name])
            directory = attempts / slot.id
            directory.mkdir(mode=0o700)  # The reservation itself consumes this slot.
            sync_dir(attempts)
            row = empty_row(slot, freeze)
            start = time.monotonic_ns()
            deadline = start + TIME_LIMIT * 1_000_000_000
            path = directory / "result.json"

            def emit(**observed):
                row.update(observed)
                row["elapsed_ns"] = time.monotonic_ns() - start
                save(path, row)

            emit()
            try:
                verify_snapshot(frozen_root, slot, manifest)
                _, prompt, key, facts = render(frozen_root, slot, deadline=deadline)
                require(facts == manifest["slots"][slot.id], "view_changed", halt=True)
                verify_snapshot(frozen_root, slot, manifest)
                if live:
                    require(source_binding() == manifest["source"], "source_changed", halt=True)
                emit(render_ns=time.monotonic_ns() - start)
                with tempfile.TemporaryDirectory(dir=directory, prefix="session-") as temporary:
                    cwd = Path(temporary).resolve() / "empty"
                    cwd.mkdir(mode=0o700)
                    answer = receive(slot, cwd, prompt, deadline, emit)
                    (directory / "answer.txt").write_bytes(answer.encode())
                    check_start = time.monotonic_ns()
                    checked = score(answer, key)
                    emit(verify_ns=time.monotonic_ns() - check_start, **checked)
                    remaining(deadline)
                    require(row["dispatched"] and row["served_model"] == MODELS[slot.receiver],
                            "model", halt=True)
                    emit(status="completed" if row["correct"] else "failed",
                         failure=None if row["correct"] else "incorrect")
            except Stop as exc:
                emit(status="failed", failure=str(exc), halt=exc.halt or not row["dispatched"])
            except (subprocess.TimeoutExpired, TimeoutError):
                emit(status="failed", failure="time_limit", halt=not row["dispatched"])
            except (OSError, ValueError, TypeError, LookupError, AttributeError, AssertionError,
                    EOFError, RecursionError, subprocess.SubprocessError):
                emit(status="failed", failure="protocol_or_io", halt=True)
            except KeyboardInterrupt:
                emit()
                raise
            rows[slot.id] = row
            if row["halt"]:
                return len(rows), True
        return len(rows), False


def percent_change(before, after, *, savings=False):
    if type(before) is int and before > 0 and type(after) is int and after >= 0:
        return Fraction((before - after if savings else after - before) * 100, before)
    return None


def compare(rows):
    pairs = []
    for first, second in zip(SLOTS[::2], SLOTS[1::2]):
        full, selected = (first, second) if first.arm == "full" else (second, first)
        old, new = rows.get(full.id, {}), rows.get(selected.id, {})
        both = all(row.get("status") == "completed" and row.get("correct") is True for row in (old, new))
        tokens = None
        if both and old.get("usage_complete") and new.get("usage_complete"):
            tokens = percent_change(old["usage"]["total"], new["usage"]["total"], savings=True)
        growth = percent_change(old.get("elapsed_ns"), new.get("elapsed_ns")) if both else None
        pairs.append(dict(pair=first.pair, history=first.history, first=first.arm,
                          producer=first.producer, receiver=first.receiver,
                          token_savings=tokens, time_growth=growth))

    def paired_median(group, metric):
        values = [pair[metric] for pair in group]
        return median(values) if None not in values else None

    pooled = paired_median(pairs, "token_savings")
    histories = {}
    for history in DECISIONS:
        group = [pair for pair in pairs if pair["history"] == history]
        histories[history] = dict(median_token_savings=paired_median(group, "token_savings"),
                                  median_time_growth=paired_median(group, "time_growth"))
    missing = [slot.id for slot in SLOTS if slot.id not in rows]
    rejected = any(rows.get(s.id, {}).get("correct") is False for s in SLOTS if s.arm == "selected")
    complete = pooled is not None and all(h["median_time_growth"] is not None for h in histories.values())
    if missing:
        decision = "pending"
    elif rejected:
        decision = "reject_selected_correctness"
    elif not complete:
        decision = "inconclusive"
    elif pooled >= 15 and all(h["median_token_savings"] >= 0 and h["median_time_growth"] <= 10
                              for h in histories.values()):
        decision = "adopt"
    else:
        decision = "reject_threshold"
    return dict(decision=decision, numerical_comparison_complete=complete, missing=missing,
                pooled_token_savings=pooled, histories=histories, pairs=pairs)


def public_report(manifest, rows):
    report = compare(rows)
    report["route"] = "native"
    report["freeze_sha256"] = freeze_digest(manifest)
    report["source_head"] = manifest["source"]["head"]
    report["rows"] = []
    fields = ("attempt", "status", "failure", "halt", "dispatched", "entitlement", "turns", "usage",
              "usage_complete", "elapsed_ns", "render_ns", "verify_ns", "correct", "checks",
              "evidence_requests", "repeated_work", "retries", "provider_retry_signals")
    for slot in SLOTS:
        evidence = manifest["slots"][slot.id]
        row = rows.get(slot.id)
        info = dict(slot=slot.id, **asdict(slot), assigned_model=MODELS[slot.receiver],
                    effective=evidence["effective"], fallback=evidence["fallback"],
                    view=evidence["view"], prompt=evidence["prompt"],
                    visible_count=evidence["visible_count"], evidence_bytes=evidence["evidence_bytes"])
        if row is None:
            info.update(status="unattempted")
        else:
            info.update({key: row[key] for key in fields})
            info["served_model"] = (MODELS[slot.receiver] if row["served_model"] == MODELS[slot.receiver]
                                    else ("unexpected" if row["served_model"] else None))
            info["invalid_baseline"] = slot.arm == "full" and row["status"] != "completed"
        report["rows"].append(info)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prep = commands.add_parser("prepare", help="freeze inputs and perform checked takeovers offline")
    prep.add_argument("--codex", default="codex", help="native Codex executable or npm launcher")
    prep.add_argument("--agy", default="agy")
    run = commands.add_parser("run", help="dispatch remaining frozen slots on included usage only")
    run.add_argument("--limit", type=int)
    run.add_argument("--codex-auth", type=Path, default=Path.home() / ".codex/auth.json")
    commands.add_parser("report", help="calculate the comparison from the local redacted ledger")
    for command in commands.choices.values():
        command.add_argument("journal", type=Path, help="mode-0700 directory outside the checkout")
    args = parser.parse_args()
    try:
        root = private_root(args.journal)
        if args.command == "prepare":
            manifest = prepare(root, clients=binaries(args.codex, args.agy))
            print(encode(dict(freeze_sha256=freeze_digest(manifest), slots=len(SLOTS))).decode())
            return 0
        raw = (root / "manifest.json").read_bytes()
        manifest = decode(raw)
        freeze = freeze_digest(manifest)
        require(sha256(raw).hexdigest() == freeze, "manifest_bytes")
        if args.command == "report":
            with locked(root, shared=True):
                report = public_report(manifest, load_rows(root, freeze=freeze))
            print(encode(report).decode())
            return 0
        require(args.limit is None or 1 <= args.limit <= len(SLOTS), "invalid_limit")
        receive = connect_live(manifest["clients"], args.codex_auth)
        count, halted = run_slots(root, manifest, receive, limit=args.limit, live=True)
        print(encode({"attempted": count, "halted": halted}).decode())
        return int(halted)
    except Stop as exc:
        parser.exit(2, f"agent context trial: {exc}\n")
    except (OSError, ValueError, LookupError, TypeError, AttributeError, AssertionError,
            subprocess.SubprocessError):
        parser.exit(2, "agent context trial: invalid input or unavailable local dependency\n")


if __name__ == "__main__":
    raise SystemExit(main())
