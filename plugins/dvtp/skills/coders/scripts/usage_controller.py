#!/usr/bin/env python3
"""Drive one authorized, measured Codex App Server turn from a trusted supervisor."""

import argparse
import fcntl
import hashlib
import hmac
import json
import pwd
import math
import os
from pathlib import Path
from urllib.parse import urlsplit
import re
import runpy
import secrets
import select
import signal
import stat
import subprocess
import sys
import tempfile
import time
import uuid
from copy import deepcopy
from contextlib import ExitStack, contextmanager

import usage_capture as capture
import usage_accounting as history


REQUIRED_OFF = {"hooks", "apps", "plugins"}
# Keep only local shell facilities and protections. Discover available keys on the
# selected server so a newly enabled optional capability cannot enter a prompt.
LOCAL_FEATURES = {"shell_tool", "unified_exec", "credential_masking", "safe_image_decoder",
                  "use_linux_sandbox_bwrap", "windows_sandbox_service", "secret_auth_storage",
                  "sqlite", "enable_request_compression", "remote_models", "responses_websockets",
                  "responses_websockets_v2"}
PINNED_STAGES = dict.fromkeys(("terminal_resize_reflow", "worktrees", "tool_search_always_defer_mcp_tools",
                               "resize_all_images", "item_ids", "realtime_conversation", "tui_app_server"), "removed")
PINNED_STAGES["daemon_updates"] = "stable"
# Codex rust-v0.180.0 retired this compatibility flag with its default still on.
PINNED_STAGES["analytics_plan_history"] = "removed"
INCONCLUSIVE = {"discovering", "reserved", "starting", "uncertain"}
AUDIT_FLAGS = {"driver_stopped", "effects_known", "spend_reconciled", "files_audited", "authorized"}
ROUTE = set("repo branch executable version model state trace_root producer max_turns timeout reviews".split())
WORK = set("milestone phase purpose prompt files reviews".split())
ENV = "PATH HOME USER LANG TMPDIR SHELL LC_ALL LOGNAME TERM".split()
WRITE = dict(type="function", name="dvt_write", description="Replace the contents of an approved file.",
             inputSchema=dict(type="object", required=["path", "text"], additionalProperties=False,
                              properties={key: {"type": "string"} for key in ("path", "text")}))


class Blocked(Exception):
    """A public, redacted pending condition."""


class BudgetStop(Blocked):
    """The milestone needs an owner decision before further paid work."""


class ConfigurationDrift(Blocked):
    """Only verified, disabled configurations can reach this comparison."""


class FeatureRestriction(Blocked):
    """A pre-dispatch refusal safe to report through the supervisor."""

    def __init__(self, version, name, stage):
        # Feature catalogs come from the peer. Never print arbitrary payloads.
        if not (name.isascii() and name.isidentifier() and name.islower() and len(name) <= 64):
            name = "<invalid name>"
        if stage not in ("removed", "stable", "experimental", "underDevelopment", "deprecated", "missing"):
            stage = "unknown"
        expected = PINNED_STAGES.get(name, "disabled")
        super().__init__(f"Codex CLI {version} blocked feature {name} ({stage}). Expected {expected}. "
                         "Check the CLI and feature settings. Requalify on an approved compatible route.")


# Generated from phase-1-model/codex-protocol/model.orm.yaml by bind.py.
DECISIONS = {
    "codex_protocol": {
        "requests": {"unknown_requests": "0"},
        "events": {"started": "valid", "completed": "valid", "completion_thread": "required", "statuses": "exact"},
        "capabilities": {"contracts": "compatible"},
    },
    "codex_route_identity": {
        "version": {"banner": "equal"},
        "header": {"session": "equal", "cwd": "equal", "provider": "openai", "cli": "equal"},
        "binary": {"identity": "stable"},
        "thread": {"thread_version": "equal"},
    },
    "codex_usage_evidence": {
        "proof": {"turn": "equal", "terminal": "completed", "error": "absent", "minimum_observations": "1", "issues": "0", "model": "equal"},
    },
}


# Generated from codex-qualification-reuse/notes/phase-1-model/qualification/model.orm.yaml.
DECISIONS.update({
    "codex_qualification_reuse": {
        "admit": {"authority": "current", "identity": "confirmed", "generation": "current", "integrity": "verified", "recovery": "clear"},
        "qualify": {"binding": "absent", "capacity": "both"},
        "reuse": {"binding": "compatible", "inventory": "match"},
        "requalify": {"binding": "compatible", "inventory": "changed", "retry": "available", "capacity": "both"},
    },
    "codex_qualification_publication": {
        "publish": {"producer": "owned", "generation": "current", "identity": "confirmed", "terminal": "completed", "journal": "observed", "minimum_observations": "1", "issues": "0", "write": "none", "model": "same", "ledger": "reconciled"},
        "withhold": {"attempt": "failed"},
        "hold": {"attempt": "uncertain"},
    },
})


def admits(operation, group, **facts):
    """Evaluate the generated positive ground requirements at this boundary."""
    required = DECISIONS[operation][group]
    return required.keys() == facts.keys() and all(
        (type(facts[k]) is int and facts[k] >= int(value)) if k == "minimum_observations"
        else str(facts[k]) == value for k, value in required.items())


REASONS = {
    "path": "Select a trusted absolute Codex executable.",
    "runtime": "Check the Codex executable and its runtime.",
    "banner": "Unrecognized Codex CLI version.",
    "timeout": "Codex protocol check timed out.",
    "schema": "Invalid Codex schema export.",
    "events": "Unsupported Codex turn event format.",
    "requests": "Unsupported Codex server request.",
    "capabilities": "Missing or incompatible Codex capability.",
    "export": "Codex schema export failed.",
    "version": "Select the approved executable version.",
    "changed": "Qualify the changed Codex route.",
}


class Compatibility(Blocked):
    def __init__(self, reason):
        self.reason = reason
        super().__init__(REASONS[reason])


def time_left(deadline):
    left = deadline - time.monotonic()
    if left <= 0:
        raise Compatibility("timeout")
    return left


def identity(executable):
    try:
        path = Path(executable)
        if path.is_absolute():
            cli = path.resolve(strict=True)
            info = cli.stat()
            if stat.S_ISREG(info.st_mode) and os.access(cli, os.X_OK):
                return cli, info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns
    except (OSError, RuntimeError, ValueError):
        pass
    raise Compatibility("path")


def unchanged(executable, original):
    try:
        same = identity(executable) == original
    except Compatibility:
        same = False
    require_stable(same)


def require_stable(same):
    if not admits("codex_route_identity", "binary", identity="stable" if same else "changed"):
        raise Compatibility("changed")


def run_probe(argv, env, deadline, budget):
    output = bytearray()
    time_left(deadline)
    with subprocess.Popen(argv, cwd=env["HOME"], env=env, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True) as proc:
        streams = [proc.stdout, proc.stderr]
        try:
            while streams:
                ready, _, _ = select.select(streams, [], [], time_left(deadline))
                for stream in ready:
                    chunk = os.read(stream.fileno(), min(65536, budget + 1))
                    if not chunk:
                        streams.remove(stream)
                    budget -= len(chunk)
                    if budget < 0:
                        raise Compatibility("schema")
                    if stream is proc.stdout:
                        output.extend(chunk)
            code = proc.wait(timeout=time_left(deadline))
        except subprocess.TimeoutExpired:
            raise Compatibility("timeout") from None
        finally:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            except PermissionError:
                # Darwin can deny a group signal after the child exits.
                if proc.poll() is None:
                    proc.kill()
        if code:
            raise Compatibility("runtime" if code == 127 or argv[1] == "--version" else "export")
    return bytes(output), budget


def export_codex(executable, deadline, expected_version):
    """Transfer ownership of a completed private export to the reader."""
    original = identity(executable)
    try:
        home = tempfile.TemporaryDirectory(dir="/tmp")
        try:
            version = export_schema(executable, original, Path(home.name).resolve(), deadline, expected_version)
            return home, original, version
        except BaseException:
            home.cleanup()
            raise
    except (OSError, RuntimeError, ValueError):
        raise Compatibility("runtime") from None


def export_schema(executable, original, home, deadline, expected_version):
    cli = original[0]
    # The caller supplies the trusted runtime PATH. A package manager can
    # itself be Git-managed. Expose only its Node, never the whole checkout.
    paths = []
    checkout = Path.cwd().resolve()
    try:
        roots = history.worktree_roots(checkout)
    except subprocess.CalledProcessError:
        raise Compatibility("runtime") from None
    if checkout not in roots:
        raise Compatibility("runtime")
    for entry in os.get_exec_path():
        if not os.path.isabs(entry):
            continue
        path = Path(entry).resolve()
        if any(path.is_relative_to(root) for root in roots):
            continue
        node = path / "node"
        if node.is_symlink() and any(node.resolve().is_relative_to(root) for root in roots):
            continue
        if any((q / ".git").exists() for q in (path, *path.parents)):
            runtime = home / "runtime"
            if node.is_file() and os.access(node, os.X_OK) and not runtime.exists():
                runtime.mkdir()
                (runtime / "node").symlink_to(node.resolve())
                paths.append(str(runtime))
        else:
            paths.append(str(path))
    env = dict(HOME=str(home), PATH=os.pathsep.join(paths) or os.defpath)
    unchanged(executable, original)
    banner, budget = run_probe([cli, "--version"], env, deadline, 65536)
    unchanged(executable, original)
    match = re.fullmatch(rb"codex-cli ([!-~]+)\n?", banner)
    if not match or not history.VERSION.fullmatch(version := match[1].decode("ascii")):
        raise Compatibility("banner")
    if expected_version is not None and not admits(
            "codex_route_identity", "version", banner=agreement(version, expected_version)):
        raise Compatibility("version")
    run_probe([cli, "app-server", "generate-json-schema", "--experimental", "--out", "schema"],
              env, deadline, budget)
    unchanged(executable, original)
    return version


def probe_codex(executable, *, deadline, expected_version=None, with_facts=False):
    deadline = min(deadline, time.monotonic() + 10)
    directory, original, version = export_codex(executable, deadline, expected_version)
    facts = read_protocol(directory, deadline=deadline)
    for group, observations in facts.items():
        if not admits("codex_protocol", group, **observations):
            raise Compatibility(group)
    time_left(deadline)
    result = original[0], original, version
    return (*result, facts) if with_facts else result


def unique_object(pairs):
    result = dict(pairs)
    # A property map can itself name a field "$ref". Only string references
    # designate a location. An unconsumed root reference needs no expansion.
    ref = result.get("$ref")
    if isinstance(ref, str) and ref != "#" and not ref.startswith("#/"):
        raise ValueError
    if len(result) != len(pairs):
        raise ValueError
    return result


def finite(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError
    return number


def read_protocol(directory, *, deadline):
    """Consume a private export, or inspect a completed directory without taking ownership."""
    if isinstance(directory, tempfile.TemporaryDirectory):
        with directory as home:
            return schema_files(Path(home).resolve() / "schema", deadline)
    return schema_files(directory, deadline)


def schema_files(directory, deadline):
    """Read every file once. Schema links are document-local and never open paths."""
    documents = {}
    budget = 16 << 20
    try:
        if directory.resolve(strict=True) != directory or not directory.is_dir():
            raise ValueError
        pending = [directory]
        while pending:
            for path in pending.pop().iterdir():
                time_left(deadline)
                info = path.lstat()
                if stat.S_ISDIR(info.st_mode):
                    pending.append(path)
                    continue
                if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or len(documents) >= 1024:
                    raise ValueError
                with path.open("rb") as source:
                    raw = source.read(budget + 1)
                budget -= len(raw)
                if budget < 0:
                    raise ValueError
                document = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object,
                                      parse_float=finite, parse_constant=finite)
                if not isinstance(document, dict):
                    raise ValueError
                documents[path.relative_to(directory).as_posix()] = document
        time_left(deadline)
        return protocol_facts(documents)
    except (OSError, ValueError, TypeError, KeyError, IndexError, AttributeError, RuntimeError):
        raise Compatibility("schema") from None


SERVER_REQUESTS = {
    "item/commandExecution/requestApproval", "item/fileChange/requestApproval",
    "item/tool/requestUserInput", "mcpServer/elicitation/request", "item/permissions/requestApproval",
    "item/tool/call", "account/chatgptAuthTokens/refresh", "attestation/generate",
    "applyPatchApproval", "execCommandApproval",
}
STATUSES = {"completed", "interrupted", "failed", "inProgress"}


def resolve_shape(doc, shape):
    seen = set()
    while isinstance(shape, dict) and ("$ref" in shape or "allOf" in shape):
        if id(shape) in seen or len(seen) >= 48:
            raise ValueError
        seen.add(id(shape))
        if shape.keys() - {"$ref", "allOf", "description", "title", "default"}:
            raise ValueError
        if "allOf" in shape:
            if "$ref" in shape:
                raise ValueError
            shape, = shape["allOf"]
            continue
        pointer = shape["$ref"]
        if not pointer.startswith("#/") or len(pointer.split("/")) > 48:
            raise ValueError
        shape = doc
        for key in pointer[2:].split("/"):
            if "~" in key.replace("~0", "").replace("~1", ""):
                raise ValueError
            key = key.replace("~1", "/").replace("~0", "~")
            shape = shape[int(key) if isinstance(shape, list) and key.isdecimal() else key]
    return shape


def methods(doc):
    result = {}
    for item in doc.get("oneOf", []):
        item = resolve_shape(doc, item)
        tag = resolve_shape(doc, item["properties"]["method"])
        names = tag.get("enum", [tag.get("const")])
        if (not isinstance(names, list) or not names or tag.get("type", "string") != "string"
                or tag.keys() - {"type", "enum", "const", "description", "title", "deprecated"}
                or "enum" in tag and "const" in tag):
            raise ValueError
        for name in names:
            if not isinstance(name, str) or not name or name in result:
                raise ValueError
            result[name] = item
    return result


# Project only consumed paths. '?' marks an optional inbound property.
# Outbound objects must accept exactly the supplied keys, including nested inputs.
TURN = {"id": "string", "status": "statuses", "?error": "object?"}
PAGE = {"cursor": "string?", "threadId": "string?"}
FEATURE = {"name": "string", "enabled": "boolean", "stage": "stage"}
SERVER = {"name": "string", "?pluginId": "string?", "?runtimeStatus": "=disabled",
          "tools": "object", "resources": "array", "resourceTemplates": "array",
          "?serverCapabilities": "open", "?toolsError": "string?"}
CONTRACTS = {
    "initialize": ("v1/Initialize", {"clientInfo": {"name": "string", "version": "string"},
                                    "capabilities": {"experimentalApi": True}}, {"userAgent": "string"}),
    "account/read": ("v2/GetAccount", {"refreshToken": False},
                     {"?account": {"type": "=chatgpt", "email": "string?"}}),
    "experimentalFeature/list": ("v2/ExperimentalFeatureList", PAGE,
                                 {"data": [FEATURE], "?nextCursor": "string?"}),
    "mcpServerStatus/list": ("v2/ListMcpServerStatus", dict(PAGE, detail="=full"),
                             {"data": [SERVER], "?nextCursor": "string?"}),
    "thread/start": ("v2/ThreadStart", dict(cwd="string", model="string", modelProvider="=openai",
                     approvalPolicy="=never", sandbox="=read-only", allowProviderModelFallback=False,
                     ephemeral=False, config="config", dynamicTools=[dict(type="=function", name="string",
                     description="string", inputSchema="open")]),
                     dict(cwd="string", model="string", modelProvider="=openai", approvalPolicy="=never",
                          sandbox={"type": "=readOnly", "?networkAccess": False},
                          thread={"id": "string", "cwd": "string", "cliVersion": "string", "?path": "string?"})),
    "turn/start": ("v2/TurnStart", dict(threadId="string", input=[dict(type="=text", text="string")]),
                   dict(turn=TURN)),
    "item/tool/call": ("DynamicToolCall", dict(threadId="string", turnId="string", tool="string",
                       callId="string", arguments="open"),
                       dict(success=True, contentItems=[dict(type="=inputText", text="string")])),
}


class Incompatible(Exception):
    """A consumed schema cannot establish its required contract."""


def expect(ok):
    if not ok:
        raise Incompatible


class StatusMismatch(Incompatible):
    """The server has a different lifecycle vocabulary."""


def options(shape):
    if "enum" in shape:
        expect(isinstance(shape["enum"], list) and shape["enum"])
    if "const" in shape:
        expect("enum" not in shape)
        return [shape["const"]]
    return shape.get("enum")


def properties(shape):
    # Missing structure is a contract mismatch, not a malformed JSON document.
    fields = shape.get("properties")
    expect(isinstance(fields, dict))
    return fields


def project(doc, node, pattern, outbound=False, *, depth=0):
    """Return a comparable semantic projection or reject a missing guarantee."""
    if depth > 48:
        raise ValueError
    shape = resolve_shape(doc, node)
    if pattern == "open":
        expect(shape is True or isinstance(shape, dict) and not shape.keys() - {'description', 'title', 'default'})
        return ()
    expect(isinstance(shape, dict))
    expect(not shape.keys() - {"title", "description", "$schema", "definitions", "default", "type",
                               "properties", "required", "items", "enum", "const", "additionalProperties",
                               "oneOf", "anyOf", "deprecated"})
    nullable = False
    if "anyOf" in shape or "oneOf" in shape:
        # Constraints alongside a union apply to the whole instance. A branch's
        # declared properties cannot satisfy a closed outer object.
        expect(shape.get("additionalProperties", True) is True)
        expect(not shape.keys() & {"enum", "const", "type", "properties", "required", "items"})
    if "anyOf" in shape:
        variants = [resolve_shape(doc, v) for v in shape["anyOf"]]
        if "oneOf" in shape:
            # DynamicToolCallResponse couples its union to an exclusive property selector.
            expect(pattern == CONTRACTS["item/tool/call"][2] and
                   all("required" in v and v.keys() <= {"title", "description", "required"}
                       for v in shape["oneOf"]) and
                   sum(set(v["required"]) <= pattern.keys() for v in shape["oneOf"]) == 1)
            variants = [v for v in variants if "contentItems" in v.get("properties", {})]
        else:
            nullable = {"type": "null"} in variants
            variants = [v for v in variants if v != {"type": "null"}]
        expect(len(variants) == 1)
        if nullable:
            expect(len(shape["anyOf"]) == 2)
        # Inspect the selected branch through the same constraint checks as a direct field.
        if isinstance(pattern, str) and pattern.endswith("?"):
            expect(nullable or not outbound)
            pattern = pattern[:-1]
        elif not outbound:
            expect(not nullable or pattern in ("=disabled", CONTRACTS["account/read"][2]["?account"]))
        branch = project(doc, variants[0], pattern, outbound, depth=depth + 1)
        return (nullable, *branch[1:]) if nullable else branch
    if "oneOf" in shape:
        variants = [resolve_shape(doc, v) for v in shape["oneOf"]]
        if isinstance(pattern, dict):
            expect("type" in pattern)
            tag = pattern["type"][1:]
            # A branch without a required, finite tag can also match the sent
            # object. Prove the alternatives disjoint before selecting one.
            by_tag = {}
            for variant in variants:
                expect(isinstance(variant, dict) and variant.get("type") == "object")
                required = variant.get("required")
                expect(isinstance(required, list) and "type" in required)
                selector = resolve_shape(doc, properties(variant).get("type", {}))
                expect(isinstance(selector, dict) and selector.get("type", "string") == "string")
                choices = options(selector)
                expect(choices)
                for choice in choices:
                    expect(isinstance(choice, str) and choice not in by_tag)
                    by_tag[choice] = variant
            expect(tag in by_tag)
            variants = [by_tag[tag]]
        else:
            # Flatten only disjoint string alternatives. Object alternatives
            # cannot match a string literal such as the approval policy.
            strings = [v for v in variants if v.get("type") == "string"]
            expect(strings and (len(strings) == len(variants) or
                   isinstance(pattern, str) and pattern.startswith("=") and
                   all(v.get("type") in ("string", "object") for v in variants)))
            if len(strings) == 1:
                variants = strings
            else:
                values = []
                for variant in strings:
                    expect(variant.keys() <= {"type", "enum", "const", "title", "description", "deprecated"})
                    choices = options(variant)
                    expect(choices and all(isinstance(value, str) for value in choices))
                    values.extend(choices)
                expect(len(values) == len(set(values)))
                variants = [dict(type="string", enum=values)]
        expect(len(variants) == 1)
        return project(doc, variants[0], pattern, outbound, depth=depth + 1)
    kind = shape.get("type")
    if isinstance(kind, list):
        expect(len(kind) == 2 and "null" in kind)
        nullable = True
        kind, = [k for k in kind if k != "null"]
    if isinstance(pattern, str) and pattern.endswith("?"):
        expect(nullable or not outbound)
        pattern = pattern[:-1]
    elif not outbound and pattern != "=disabled":
        expect(not nullable)
    values = options(shape)
    if isinstance(pattern, dict):
        expect(kind == "object" and values is None)
        required = set(shape.get("required", []))
        fields = {k.lstrip("?") for k in pattern}
        mandatory = {k for k in pattern if not k.startswith("?")}
        expect(required <= fields if outbound else mandatory <= required)
        if pattern == CONTRACTS["turn/start"][1]:
            expect(fields <= required)
        result = {}
        props = properties(shape)
        for name, child in pattern.items():
            key = name.lstrip("?")
            expect(key in props)
            result[key] = (key in required, project(doc, props[key], child, outbound, depth=depth+1))
        return nullable, result
    if isinstance(pattern, list):
        expect(kind == "array" and values is None and "items" in shape)
        return nullable, project(doc, shape["items"], pattern[0], outbound, depth=depth+1)
    if isinstance(pattern, bool):
        expect(kind == "boolean" and (values is None or any(v is pattern for v in values)))
    elif pattern.startswith("="):
        expect(kind == "string" and (values is None or pattern[1:] in values))
    elif pattern == "stage":
        expect(kind == "string" and values and set(PINNED_STAGES.values()) <= set(values))
    elif pattern == "statuses":
        if kind != "string" or not values or len(values) != len(STATUSES) or set(values) != STATUSES:
            raise StatusMismatch
    elif pattern == "config":
        expect(kind == "object" and shape.get("additionalProperties", True) is True
               and not shape.get("required") and values is None and not shape.get("properties"))
    else:
        expect(kind == pattern and values is None)
    return nullable, kind, sorted(values) if values else None


def check_envelope(doc, envelope):
    # Dispatch is a oneOf at the document root. Permit annotations and
    # unrelated optional metadata (e.g. emittedAtMs), never silently drop
    # a constraint on the envelope itself.
    expect(doc.keys() <= {"oneOf", "title", "description", "$schema", "definitions", "deprecated",
                          "default", "type", "properties", "additionalProperties"})
    expect(doc.get("type", "object") == "object" and doc.get("additionalProperties", True) is True)
    expect(not {"id", "method", "params"}.intersection(doc.get("properties", {})))
    expect(envelope.get("type") == "object" and
           envelope.keys() <= {"type", "title", "description", "required", "properties", "additionalProperties"})


def contract(doc, envelope, standalone, pattern, outbound, request):
    check_envelope(doc, envelope)
    keys = {"method", "params"} | ({"id"} if request else set())
    required = set(envelope.get("required", []))
    expect(keys <= required and (not outbound or required == keys))
    props = properties(envelope)
    expect(keys <= props.keys())
    if request:
        ids = resolve_shape(doc, props["id"])
        if "anyOf" in ids:
            expect(ids.keys() <= {"anyOf", "description", "title"})
        variants = [resolve_shape(doc, v) for v in ids.get("anyOf", [ids])]
        expect(any(v.get("type") == "integer" and not v.keys() - {"type", "format", "title", "description"}
                   for v in variants))
    left = project(doc, props["params"], pattern, outbound)
    right = project(standalone, standalone, pattern, outbound)
    expect(left == right)
    return left[1]


def protocol_facts(docs):
    server = docs.get("ServerRequest.json", {})
    client = docs.get("ClientRequest.json", {})
    notices = docs.get("ServerNotification.json", {})
    requests = methods(server)
    commands = methods(client)
    events = methods(notices)
    facts = dict(started="invalid", completed="invalid", completion_thread="optional", statuses="exact")
    for kind in ("started", "completed"):
        standalone = docs.get("v2/Turn" + kind.title() + "Notification.json", {})
        thread = "?threadId" if kind == "completed" else "threadId"
        try:
            fields = contract(notices, events.get("turn/" + kind, {}), standalone,
                              {thread: "string", "turn": TURN}, False, False)
            if kind == "completed" and fields["threadId"][0]:
                facts["completion_thread"] = "required"
            facts[kind] = "valid"
        except StatusMismatch:
            facts["statuses"] = "different"
        except Incompatible:
            pass
    try:
        notifications = docs.get("ClientNotification.json", {})
        initialized = methods(notifications).get("initialized", {})
        check_envelope(notifications, initialized)
        expect(initialized.get("required") == ["method"])
        for method, (name, params, response) in CONTRACTS.items():
            outbound = method != "item/tool/call"
            envelope = (commands if outbound else requests).get(method, {})
            contract(client if outbound else server, envelope, docs.get(name + "Params.json", {}),
                     params, outbound, True)
            reply = docs.get(name + "Response.json", {})
            project(reply, reply, response, not outbound)
        contracts = "compatible"
    except Incompatible:
        contracts = "incompatible"
    return dict(requests=dict(unknown_requests=len(requests.keys() - SERVER_REQUESTS)), events=facts,
                capabilities=dict(contracts=contracts))


def require(ok, correction):
    if not ok:
        raise Blocked(correction)


# Historical imports memoize owner discovery. A controller decision must ask Git
# again even when this supervisor already visited exactly the same directory.
fresh_owner = history.git_owner.__wrapped__


def at_checkout(repo, branch, project=None, *, directory=None):
    correction = "Reopen the approved checkout and branch."
    require(Path.cwd().resolve() == repo, correction)
    # Bind the root, common Git directory and branch in one fresh lookup.
    directory = repo if directory is None else directory
    query = ("rev-parse", "--path-format=absolute", "--show-toplevel", "--git-common-dir")
    try:
        root, common, ref = history.git(directory, *query, "--symbolic-full-name", "HEAD").splitlines()
    except subprocess.CalledProcessError:
        # An unborn branch has a symbolic HEAD but no revision for rev-parse.
        root, common = history.git(directory, *query).splitlines()
        ref = history.git(directory, "symbolic-ref", "HEAD").rstrip(b"\n")
    observed = history.digest(str(Path(os.fsdecode(common)).resolve()))
    require(Path(os.fsdecode(root)).resolve() == repo and (project is None or project == observed)
            and os.fsdecode(ref) == f"refs/heads/{branch}", correction)
    return observed


def outside_git(directory):
    # A Git failure such as dubious ownership cannot establish an external directory.
    lookup = subprocess.run(["git", "-C", directory, "rev-parse", "--show-toplevel"],
                            capture_output=True, env=dict(os.environ, LC_ALL="C"))
    return (lookup.returncode == 128 and
            any(line.startswith(b"fatal: not a git repository") for line in lookup.stderr.splitlines()))


def safe_name(name):
    return (isinstance(name, str) and name and "\0" not in name and
            all(part.casefold() not in {"", ".", "..", ".git"} for part in name.split("/")))


def _route_fields(route):
    require(type(route) is dict and route.keys() - {"max_startups", "milestone_budget"} == ROUTE,
            "Supply the supported route and work fields.")
    if "milestone_budget" in route:
        limits = route["milestone_budget"]
        counters = {"implementation", "recovery", "review", "seconds", "micro_usd"}
        require(type(limits) is dict and limits.keys() == counters | {"milestone", "plan_sha256", "costs"}
                and capture.SLUG.fullmatch(limits["milestone"]) and history.SHA.fullmatch(limits["plan_sha256"])
                and type(limits["costs"]) is dict
                and limits["costs"].keys() == {"qualification", "implementation", "recovery", "review"}
                and all(type(n) is int and n >= 0 for n in [*(limits[k] for k in counters), *limits["costs"].values()]),
                "Supply the approved milestone budget and enforceable costs.")
    require(all(isinstance(route[k], str) and route[k].strip() for k in ROUTE - {"reviews", "max_turns", "timeout"})
            and history.MODEL.fullmatch(route["model"]) and route["model"].startswith(("gpt-", "codex-", "o"))
            and "/" not in route["model"] and history.VERSION.fullmatch(route["version"]) and route["producer"] == "controller"
            and Path(route["executable"]).is_absolute()
            and type(route["reviews"]) is int and route["reviews"] >= 0
            and type(route["max_turns"]) is int and route["max_turns"] > 0
            and type(route.get("max_startups", 1)) is int and route.get("max_startups", 1) > 0
            and type(route["timeout"]) in (int, float) and 0 < route["timeout"] <= 3600,
            "Select a supported bounded controller route.")


def validate(route, work):
    _route_fields(route)
    require(type(work) is dict and work.keys() == WORK, "Supply the supported route and work fields.")
    require(type(work["reviews"]) is int
            and 0 <= work["reviews"] <= route["reviews"], "Insufficient review capacity.")
    require(capture.SLUG.fullmatch(work["milestone"]) and capture.PHASE.fullmatch(work["phase"])
            and work["purpose"] in {"qualification", "implementation", "recovery"}
            and isinstance(work["prompt"], str) and work["prompt"].strip()
            and type(work["files"]) is list and all(map(safe_name, work["files"]))
            and (work["purpose"] != "qualification" or not work["files"]), "Supply scoped work.")
    require(all(str(Path(route[k]).resolve(strict=True)) == route[k] for k in ("repo", "state", "trace_root")),
            "Select canonical directory strings.")
    repo = Path(route["repo"])
    project = at_checkout(repo, route["branch"])
    check_directories(route, history.worktree_roots(repo))
    return project


def check_directories(route, roots=()):
    state, traces = (Path(route[k]) for k in ("state", "trace_root"))
    for directory in (state, traces):
        require(directory.resolve(strict=True) == directory and directory.is_dir()
                and outside_git(directory) and all(not directory.is_relative_to(r) for r in roots),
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

            if authorize_edit is None:
                info = os.fstat(directory)
                require(outside_git(root) and info.st_uid == os.getuid() and not info.st_mode & 0o077,
                        "Select a separate owner-private state directory.")
            else:
                require(fresh_owner(path.parent) == root, "Select a file in the approved checkout.")

        def target_info():
            try:
                return os.stat(path.name, dir_fd=directory, follow_symlinks=False)
            except FileNotFoundError:
                return None

        check_parent()
        mode = 0o600
        if authorize_edit is not None:
            authorize_edit(path.parent)
            check_parent()
            info = target_info()
            if info is None:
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
            if authorize_edit is not None:
                authorize_edit(path.parent)
            check_parent()
            if authorize_edit is not None:
                current = target_info()
                require((info is None and current is None) or
                        (info is not None and current is not None and os.path.samestat(info, current)
                         and current.st_mode == info.st_mode and current.st_nlink == 1),
                        "Recheck the approved project file.")
            os.replace(pending, path.name, src_dir_fd=directory, dst_dir_fd=directory)
            os.fsync(directory)
        finally:
            try:
                os.unlink(pending, dir_fd=directory)
            except FileNotFoundError:
                pass


def save(state, book):
    replace_file(state, "controller.json", history.serialize(book))


def budget_balance(book, action=None):
    """Count every reservation, including interrupted work. Never refund an uncertain launch."""
    budget = book["budget"]
    limits = budget["limits"]
    # A confirmed pre-dispatch refusal uses only its approved startup slot.
    attempts = [r["purpose"] for r in book["attempts"]
                if not (r.get("charge") == "startup" and r["status"] in ("refused", "cleared"))] + budget["actions"]
    used = dict(implementation=attempts.count("implementation"), recovery=attempts.count("recovery"),
                review=attempts.count("review"), seconds=int(time.time() - budget["start"]))
    costs = limits["costs"]
    used["micro_usd"] = sum(costs[k] for k in attempts)
    left = {k: max(0, limits[k] - n) for k, n in used.items()}
    if action and (not 0 <= used["seconds"] < limits["seconds"] or not left.get(action, 1)
                   or used["micro_usd"] + costs[action] > limits["micro_usd"]):
        raise BudgetStop("Milestone budget exhausted. Escalate remaining blockers.")
    return dict(used=used, remaining=left)


def milestone_usage(route):
    """Return only aggregate charges and remaining authority to the trusted supervisor."""
    _route_fields(route)
    check_directories(route)
    with ledger(Path(route["state"]), route["max_turns"], settling=True) as book:
        require("budget" in book and book["budget"]["limits"] == route.get("milestone_budget"),
                "Restore the milestone budget.")
        return budget_balance(book)


def capacity(book):
    """Every attempt consumes a startup. Older grants charge every attempt as a turn too."""
    rows = book["attempts"]
    return (len(rows) < book.get("max_startups", book["limit"])
            and sum(r.get("charge") != "startup" for r in rows) < book["limit"])


@contextmanager
def ledger(state, limit, *, settling=False, max_startups=None, budget=None, automatic=False):
    lock = state / "controller.lock"
    fd = os.open(lock, (0 if settling else os.O_CREAT) | os.O_NOFOLLOW | os.O_RDWR, 0o600)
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
            require(not settling and set(state.iterdir()) == {lock}, "Reconcile the existing private state.")
            stream.write(b"1")
            stream.flush()
            os.fsync(stream.fileno())
            book = dict(version=2 if automatic else 1, limit=limit, attempts=[])
            if budget is not None:
                book["budget"] = dict(limits=deepcopy(budget), start=time.time(), actions=[])
            if max_startups is not None:
                book["max_startups"] = max_startups
            save(state, book)
        else:
            require(marker == b"1", "Inspect the retained launch marker.")
            book = history.decode((state / "controller.json").read_bytes())
        require(book.keys() - {"max_startups", "budget"} == {"version", "limit", "attempts"} and type(book["version"]) is int
                and book["version"] in (1, 2) and (settling or book["version"] == (2 if automatic else 1))
                and type(book.get("max_startups", 1)) is int and book.get("max_startups", 1) > 0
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
        reservations = set()
        for number, row in enumerate(book["attempts"], 1):
            if book["version"] == 2:
                check_reservation(row, number, reservations)
            if book["version"] == 2 and "journal" not in row:
                require(row["stage"] in ("implementation", "repair", "recovery", "clear", "issue-start")
                        and row["purpose"] in ("implementation", "recovery", "qualification")
                        and not {"session", "turn", "run"}.intersection(row)
                        and ((row["status"] == "discovering" and settling and row is book["attempts"][-1]
                              and row["charge"] == "turn") or
                             (row["status"] in ("refused", "cleared")
                              and row["charge"] == ("startup" if "max_startups" in book else "turn"))),
                        "Reconcile pending discovery.")
                continue
            require(row["journal"] in {"qualification.json", "implementation.json"}
                    and (row["purpose"] == "recovery" or row["journal"] == row["purpose"] + ".json"),
                    "Reconcile the reservation and its journal.")
            if "settlement" in row:
                original = row.copy()
                settlement = original.pop("settlement")
                original["status"] = settlement["prior_status"]
                require(row["status"] == "gap" and auditable_reservation(book, original),
                        "Reconcile inconsistent settlement evidence.")
                check_audit(settlement["receipt"], number, original)
            status = row["status"]
            if status == "reused":
                require(book["version"] == 2 and row["stage"] == "issue-start"
                        and row["purpose"] == "qualification" and row["charge"] == "startup"
                        and "max_startups" in book and not {"turn", "run", "observed"}.intersection(row)
                        and read_digest(row["verified"]), "Reconcile the no-turn issue start.")
                continue
            if row.get("charge") == "startup":
                require("max_startups" in book and (status == "refused" or
                        row["purpose"] == "qualification" and "requalifies" in row),
                        "Reconcile the startup charge.")
            pending = status in INCONCLUSIVE
            require(status in {"qualified", "completed", "gap", "refused"}
                    or (pending and settling and row is book["attempts"][-1]),
                    "Reconcile the uncertain launch before dispatch.")
            if status == "refused":
                require("run" not in row, "Reconcile the refused launch.")
                continue
            if "run" not in row and (pending or status == "gap" and "settlement" in row):
                continue
            key = (row["journal"], row["run"])
            # The process may die between recording the turn ID and its submit.
            # Only this explicit window can account for an absent journal entry.
            if key not in runs and row.get("entering") is True and (pending or "settlement" in row):
                continue
            run = runs.pop(key)
            require(run["milestone"] == row["milestone"] and run["phase"] == row["phase"]
                    and run["worktree"] == history.digest(row["repo"])
                    and run["session"] == capture.identifier("codex", row["session"])
                    and run["turn"] == capture.identifier("codex", row["turn"])
                    and run["role"] == "implementation" and run["project"] == row.get("project", run["project"]),
                    "Reconcile mismatched private evidence.")
            if not pending and status != "gap":
                require((status == "qualified") == (row["journal"] == "qualification.json")
                        and run["status"] == "completed" and run["measurement"] == "observed"
                        and not any(run["issues"].values()) and run["observations"]
                        and all(r["model"] == row["model"] for r in run["observations"]),
                        "Reconcile missing completion evidence.")
        require(not runs, "Reconcile the retained journal with the launch ledger.")
        book["limit"] = min(limit, book["limit"])
        if not settling:
            require(book.get("budget", {}).get("limits") == budget, "Restore the original milestone budget.")
            require(book.get("max_startups") == max_startups, "Restore the original startup cap.")
            if automatic:
                insist(capacity(book), "capacity")
            require(capacity(book), "Controller launch cap reached.")
        yield book


class Peer:
    """Nonblocking newline framing with one deadline across all reads and writes."""

    def __init__(self, process, deadline):
        self.proc = process
        self.deadline = deadline
        self.serial = 0
        self.early_start = None
        self.account_requested = False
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

    def read(self, *, startup=False):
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
        message = history.decode(line)
        if message.get("method") == "account/updated" and not startup:
            raise QualificationBlocked("identity")
        return message

    def call(self, method, **params):
        self.serial += 1
        self.send(dict(id=self.serial, method=method, params=params))
        # Codex can announce routing readiness before the first account reply.
        # It supplies no identity. Only the solicited reply can establish one.
        startup = method == "account/read" and not self.account_requested
        if startup:
            self.account_requested = True
        routing = None
        while True:
            message = self.read(startup=startup and routing is None)
            if message.get("method") == "account/updated":
                routing = message.get("params")
                insist("id" not in message and type(routing) is dict and
                       routing.get("reason") == "workspaceRoutingReady" and
                       routing.get("authMode") == "chatgpt" and
                       type(routing.get("planType")) is str and routing["planType"], "identity")
                continue
            if "method" in message and "id" not in message:
                if message["method"] == "turn/started":
                    require(method == "turn/start" and self.early_start is None, "Unexpected turn entry.")
                    require(isinstance(message.get("params"), dict), "Missing turn entry.")
                    self.early_start = message["params"]
                require(message["method"] not in {"turn/completed", "item/tool/call", "error"},
                        "Unexpected lifecycle before response.")
                continue
            require(type(message.get("id")) is int and message["id"] == self.serial and "method" not in message
                    and isinstance(message.get("result"), dict) and "error" not in message,
                    "App Server refused the requested operation.")
            if routing is not None:
                account = message["result"].get("account")
                insist(type(account) is dict and account.get("type") == routing["authMode"]
                       and account.get("planType") == routing["planType"], "identity")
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


def feature_list(peer, version, allowed, session=None):
    features = {}
    for feature in catalog(peer, "experimentalFeature/list", threadId=session):
        name = feature["name"]
        require(isinstance(name, str) and name and name not in features and type(feature["enabled"]) is bool,
                "Unconfirmed effective feature list.")
        if feature["enabled"]:
            stage = feature.get("stage")
            if name in PINNED_STAGES and stage != PINNED_STAGES[name]:
                raise FeatureRestriction(version, name, stage)
            if session is not None and name not in allowed:
                raise FeatureRestriction(version, name, stage)
        features[name] = feature["enabled"]
    if session is not None and not REQUIRED_OFF <= features.keys():
        raise FeatureRestriction(version, min(REQUIRED_OFF - features.keys()), "missing")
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


def agreement(observed, expected):
    return "equal" if observed == expected else "different"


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
    require(header["type"] == "session_meta" and admits(
        "codex_route_identity", "header", session=agreement(meta["id"], session),
        cwd=agreement(meta["cwd"], route["repo"]), cli=agreement(meta["cli_version"], route["version"]),
        provider=meta["model_provider"]), "Unconfirmed native session.")
    return True


def initialize(peer):
    init = peer.call("initialize", clientInfo=dict(name="dvt_controller", version="1"),
              capabilities=dict(experimentalApi=True))
    require(isinstance(init.get("userAgent"), str) and init["userAgent"], "Unconfirmed server identity.")
    peer.send(dict(method="initialized"))



def verified_thread(peer, route, qualification, previous, row, persist, *, discovered_identity=False):
    if not discovered_identity:
        initialize(peer)
        account = peer.call("account/read", refreshToken=False)["account"]
        require(account["type"] == "chatgpt" and isinstance(account.get("email"), str) and account["email"],
                "Select the approved ChatGPT account.")
        row["account"] = history.digest(account["email"])
        if not qualification or "requalifies" in row or (row["purpose"] == "recovery" and previous.get("account")):
            require(previous["account"] == row["account"], "Qualify the current account.")
    # The global catalog supplies override names only. Verify effective values on
    # the new thread below, including capabilities inherited from the checkout.
    allowed = LOCAL_FEATURES | PINNED_STAGES.keys()
    defaults = feature_list(peer, route["version"], allowed)
    disabled = {name for name, on in defaults.items() if on and name not in allowed} | REQUIRED_OFF
    discovered = server_list(peer)
    overrides = {name: {"command": "/usr/bin/false", "enabled": False}
                 for name, plugin in discovered.items() if plugin is None}
    config = dict(features=dict(dict.fromkeys(disabled, False), shell_tool=True), mcp_servers=overrides, agents={"enabled": False},
                  web_search="disabled")
    row["status"] = "starting"
    persist()
    check_location(route, row["project"])
    result = peer.call("thread/start", cwd=route["repo"], model=route["model"], modelProvider="openai",
                       approvalPolicy="never", sandbox="read-only", allowProviderModelFallback=False,
                       ephemeral=False, config=config,
                       dynamicTools=[] if qualification else [WRITE])
    thread = result["thread"]
    session = thread["id"]
    require(isinstance(session, str) and str(uuid.UUID(session)) == session, "Unconfirmed new session.")
    row.update(session=session, status="reserved")
    persist()
    require(admits("codex_route_identity", "thread", thread_version=agreement(thread.get("cliVersion"), route["version"])),
            "Unconfirmed thread version.")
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
    effective = feature_list(peer, route["version"], allowed, session)
    servers = server_list(peer, session, discovered)
    # Preserve the original sorted fingerprint for existing qualifications.
    row["features"] = history.digest(json.dumps([effective, discovered, servers], sort_keys=True))
    row["configuration"] = {k: history.digest(history.serialize(v)) for k, v in
                            (("flags", effective), ("registrations", discovered), ("capabilities", servers))}
    if qualification and row["purpose"] == "qualification" and previous.get("status") == "gap":
        require(any(previous.get(k) != row[k] for k in ("route", "account", "features")),
                "Recover the pending qualification on this route.")
    if not discovered_identity and (not qualification or "requalifies" in row) and previous["features"] != row["features"]:
        old = previous.get("configuration", {})
        row["drift"] = [k for k, v in row["configuration"].items() if old and old.get(k) != v]
        changed = ", ".join(row["drift"]) or "effective configuration"
        repeated = "requalifies" in row or previous.get("requalifies") == row["work_sha256"]
        action = "Stop and stabilize the inventory." if repeated else "Requalify before dispatch."
        raise ConfigurationDrift(f"Configuration drift in {changed}. {action}")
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


def measured_turn(peer, route, work, row, trace, journal, persist, authorize_now, *, dispatch=None):
    repo, session = Path(route["repo"]), row["session"]
    binding = (journal, repo, work["milestone"], work["phase"])
    check_location(route, row["project"])
    capture.arm(*binding, "implementation")
    authorize_now()
    def send_turn():
        row["status"] = "uncertain"
        persist()
        return peer.call("turn/start", threadId=session, input=[dict(type="text", text=work["prompt"])])

    turn = (dispatch(send_turn) if dispatch else send_turn())["turn"]
    require(turn["status"] == "inProgress" and turn.get("error") is None and capture.SLUG.fullmatch(turn["id"]),
            "Unconfirmed turn entry.")

    def started(params):
        entry = params["turn"]
        require(params["threadId"] == session and entry["id"] == turn["id"]
                and entry["status"] == "inProgress" and entry.get("error") is None, "Foreign turn entry.")

    if peer.early_start is not None:
        started(peer.early_start)
    state = history.read_capture_state(journal)
    checkout = history.digest(str(repo))
    key = capture.capture_run_id(checkout, "codex", capture.identifier("codex", session),
                                 capture.identifier("codex", turn["id"]), None, state["worktrees"][checkout])
    require(all(run["id"] != key for run in state["runs"]), "Reused turn.")
    event = dict(session_id=session, turn_id=turn["id"], cwd=str(repo), transcript_path=str(trace))
    row.update(run=key, trace=str(trace), turn=turn["id"], entering=True)
    persist()

    def report(name):
        check_location(route, row["project"])
        capture.hook(journal, "codex", dict(event, hook_event_name=name), Path(route["trace_root"]))

    report("UserPromptSubmit")
    check = (*binding, "codex", session)
    require(capture.check_phase(*check, None, False, current_turn=turn["id"]) == key, "Measure a fresh implementation entry.")
    del row["entering"]
    persist()
    while not trace_ready(trace, route, session):
        remaining = peer.deadline - time.monotonic()
        require(remaining > 0, "Controller deadline reached waiting for the native trace.")
        time.sleep(min(0.025, remaining))
    def authorize_write(parent):
        authorize_now(parent)
        require(trace_ready(trace, route, session), "Unconfirmed native session.")

    events = ["reserved", "entry"]
    calls = set()
    while True:
        message = peer.read()
        method = message["method"]
        if "id" in message:
            call = message["params"]["callId"]
            require(isinstance(call, str) and call and call not in calls, "Unconfirmed tool request.")
            calls.add(call)
            require(capture.check_phase(*check, None, False, current_turn=turn["id"]) == key, "Restore the active entry.")
            require(trace_ready(trace, route, session), "Unconfirmed native session.")
            write_request(peer, message, event, work, authorize_write)
            events.append("edit")
        elif method == "turn/started":
            started(message["params"])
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
            require(admits("codex_usage_evidence", "proof", turn=agreement(proof["id"], key),
                           terminal=proof["status"], error="absent" if end["turn"].get("error") is None else "present",
                           minimum_observations=proof["observations"], issues=len(proof["trace_issues"]),
                           model="equal" if all(r["model"] == route["model"] for r in run["observations"]) else "different"),
                    "Unconfirmed native usage for the approved model.")
            return dict(status="qualified" if row["journal"] == "qualification.json" else "completed",
                        observed=proof["observations"], events=events + ["stop", "completed"])
        else:
            require(method not in {"error", "item/tool/call", "model/rerouted", "account/updated"}, "Unconfirmed driver outcome.")


def route_digest(route, project, cli, inode, mtime_ns):
    return history.digest(json.dumps([route[k] for k in sorted(ROUTE - {"reviews", "max_turns", "timeout"})]
                                     + [str(cli), inode, mtime_ns, project]))


def route_id(route, cli, project):
    info = cli.stat()
    return route_digest(route, project, cli, info.st_ino, info.st_mtime_ns)


def check_location(route, project):
    at_checkout(Path(route["repo"]), route["branch"], project)
    check_directories(route)


def check_audit(receipt, number, row):
    require(type(receipt) is dict and receipt.keys() == AUDIT_FLAGS | {"attempt", "row_sha256", "evidence_sha256"}
            and all(receipt[k] is True for k in AUDIT_FLAGS)
            and type(receipt["attempt"]) is int and receipt["attempt"] == number
            and receipt["row_sha256"] == history.digest(history.serialize(row))
            and isinstance(receipt["evidence_sha256"], str) and history.SHA.fullmatch(receipt["evidence_sha256"]),
            "Confirm the exact private audit.")


def bound_unit(row, route, work, project, fingerprint, prior_route):
    if (row["repo"], row["milestone"], row["phase"]) != (route["repo"], work["milestone"], work["phase"]):
        return False
    if "branch" in row:
        return (row["branch"], row["project"]) == (route["branch"], project)
    # Older rows bind project and branch only through the original fingerprint.
    if row["route"] == fingerprint:
        return True
    if prior_route is None:
        return False
    old = prior_route["route"]
    return (old["repo"] == route["repo"] and old["branch"] == route["branch"]
            and row["route"] == route_digest(old, project, prior_route["cli"], prior_route["inode"],
                                             prior_route["mtime_ns"]))


def auditable_reservation(book, row):
    # A matching terminal is persisted before Stop records its measurement.
    # A crash in between can strand the automatic producer at a known gap.
    return row["status"] in INCONCLUSIVE or (
        book["version"] == 2 and row["status"] == "gap" and row.get("journal") == "qualification.json"
        and row["purpose"] == "qualification" and "run" in row and "settlement" not in row)


def settle(route, work, confirm, *, prior_route=None):
    """Record a trusted private audit of the pending reservation, without dispatch."""
    try:
        project = validate(route, work)
        require(work["purpose"] == "recovery", "Supply the pending recovery unit.")
        state, repo = Path(route["state"]), Path(route["repo"])
        with ledger(state, route["max_turns"], settling=True) as book:
            rows = book["attempts"]
            number = len(rows)
            # A recovery refused during discovery never acquired a journal.
            # Its charge remains, but the audit must identify the producer.
            while (book["version"] == 2 and number > 1 and rows[number - 1]["status"] == "refused"
                   and "journal" not in rows[number - 1]):
                number -= 1
            row = rows[number - 1]
            fingerprint = None
            if "branch" not in row and prior_route is None:
                fingerprint = route_id(route, Path(route["executable"]).resolve(strict=True), project)
            require(auditable_reservation(book, row)
                    and bound_unit(row, route, work, project, fingerprint, prior_route),
                    "Confirm the exact pending reservation.")
            try:
                proof = confirm(route, work)
            except Exception:
                raise Blocked("Private settlement confirmation unavailable.") from None
            check_audit(proof, number, row)
            check_location(route, project)
            if row["status"] == "discovering":
                row.update(status="refused", discovery_audit=proof,
                           charge="startup" if "max_startups" in book else "turn")
                save(state, book)
                return
            if "run" in row:
                trace_root = (prior_route["route"]["trace_root"] if "branch" not in row and row["route"] != fingerprint
                              else row.get("trace_root", route["trace_root"]))
                require(trace_root == route["trace_root"],
                        "Select the authorized trace root for this reservation.")
                journal = state / row["journal"]
                # A crash after the journal update can resume this same settlement.
                runs = {r["id"]: r for r in history.read_capture_state(journal)["runs"]}
                run = runs.get(row["run"])
                if run is None:
                    require(row.get("entering") is True, "Reconcile the missing journal entry.")
                else:
                    require(run["project"] == project and run["status"] in {"open", "completed", "interrupted", "failed"},
                            "Reconcile the interrupted journal entry.")
                    if run["status"] == "open":
                        event = dict(hook_event_name="Interrupt", cwd=str(repo), session_id=row["session"],
                                     turn_id=row["turn"], transcript_path=row["trace"])
                        capture.hook(journal, "codex", event, Path(route["trace_root"]))
                        require(any(r["id"] == row["run"] and r["status"] == "interrupted"
                                    for r in history.read_capture_state(journal)["runs"]),
                                "Verify the interrupted journal entry.")
            check_location(route, project)
            row.update(settlement=dict(receipt=proof, prior_status=row["status"]), status="gap")
            save(state, book)
    except Blocked:
        raise
    except Exception:
        raise Blocked("Inspect the pending reservation and private settlement evidence.") from None


def last_attempt(rows):
    """A proven pre-connect refusal costs a startup but leaves drift pending."""
    return next(row for row in reversed(rows)
                if not (row["status"] == "refused" and row.get("pending_retry")))


def qualification_scope(qualified, work):
    # Roadmap units carry distinct measurement labels on the same qualified route.
    previous, current = qualified["milestone"], work["milestone"]
    return previous == current or all(re.fullmatch(r"roadmap\.\d{2,}(?:\.\d+){0,3}", name)
                                      for name in (previous, current))


def _runway(route, project, work):
    check_location(route, project)
    with ledger(Path(route["state"]), route["max_turns"], settling=True) as book:
        rows = book["attempts"]
        require(book["version"] == 1, "Check automatic capacity through the supervisor.")
        latest = {r["journal"]: r for r in rows if r["status"] != "refused"}
        qual = latest.get("qualification.json", {})
        require(qual.get("status") == "qualified"
                and qualification_scope(qual, work)
                and book.get("max_startups") == route.get("max_startups") and capacity(book)
                and all(r["status"] not in INCONCLUSIVE for r in rows),
                "Reconcile qualification and remaining controller capacity.")
        limits = route.get("milestone_budget")
        require(book.get("budget", {}).get("limits") == limits, "Restore the original milestone budget.")
        if limits:
            require(limits["milestone"] == work["milestone"], "Restore the approved milestone.")
            balance = budget_balance(book, work["purpose"])["remaining"]
        cli, _, inode, _, mtime = identity(route["executable"])
        fingerprint = route_digest(route, project, cli, inode, mtime)
        require_stable(qual["route"] == fingerprint)
        last = latest.get("implementation.json", {})
        recovery = work["purpose"] == "recovery"
        require((last.get("status") == "gap") == recovery, "Reconcile the pending measured unit.")
        if recovery:
            require(bound_unit(last, route, work, project, fingerprint, None), "Recover the pending unit first.")
        left = min(book.get("max_startups", book["limit"]) - len(rows),
                   book["limit"] - sum(r.get("charge") != "startup" for r in rows))
        if limits:
            cost = limits["costs"][work["purpose"]]
            left = min(left, balance[work["purpose"]], balance["micro_usd"] // cost if cost else left)
        return rows, left


def remaining_launches(route, work, authorize):
    """Read-only lookup for a live grant. Never infer consent from the journal."""
    project = validate(route, work)
    require(work["purpose"] != "qualification" and authorize(deepcopy(route), deepcopy(work)) is True,
            "Check current scoped authority.")
    return _runway(route, project, work)[1]


def drive(route, work, authorize, *, prior_route=None, requalify_for=None, deadline=None):
    """Reserve one launch, mediate its writes and return only measured public evidence."""
    try:
        project = validate(route, work)
        repo, state = Path(route["repo"]), Path(route["state"])
        deadline = min(time.monotonic() + route["timeout"], deadline if deadline is not None else float("inf"))

        def authorize_now(parent=None):
            try:
                allowed = authorize(route, work)
            except Exception:
                raise Blocked("Current authority unavailable.") from None
            check_location(route, project)
            if parent is not None and parent != repo:
                at_checkout(repo, route["branch"], project, directory=parent)
            require(allowed is True, "Renew scoped authority.")
            require(time.monotonic() < deadline, "Controller deadline reached.")

        authorize_now()
        cli, original, _ = probe_codex(route["executable"], deadline=deadline, expected_version=route["version"])
        env = {key: os.environ[key] for key in ENV if key in os.environ}
        unchanged(route["executable"], original)
        fingerprint = route_digest(route, project, cli, original[2], original[4])
        purpose = work["purpose"]
        check_directories(route)
        limits = route.get("milestone_budget")
        with ledger(state, route["max_turns"], max_startups=route.get("max_startups"), budget=limits) as book:
            rows = book["attempts"]
            if limits:
                require(work["milestone"] == limits["milestone"], "Restore the approved milestone.")
                budget_balance(book, purpose)
                remaining = book["budget"]["start"] + limits["seconds"] - time.time()
                deadline = min(deadline, time.monotonic() + remaining)
            # Each journal retains its pending unit across activity in the other.
            latest = {r["journal"]: r for r in rows if r["status"] != "refused"}
            previous = latest.get("qualification.json", {})
            gaps = [r for r in latest.values() if r["status"] == "gap"]
            require(all(bound_unit(r, route, work, project, fingerprint, prior_route) for r in gaps)
                    and (purpose != "implementation" or not gaps) and (purpose != "recovery" or gaps),
                    "Reconcile the pending unit with an authorized recovery.")
            qualification = purpose == "qualification" or purpose == "recovery" and previous.get("status") == "gap"
            if purpose == "recovery" and qualification:
                require(previous["route"] == fingerprint, "Qualify the changed route.")
            require(qualification or previous.get("status") == "qualified" and previous["route"] == fingerprint
                    and qualification_scope(previous, work),
                    "Qualify the current route first.")
            require(not qualification or not work["files"], "Use an empty file list for qualification.")
            name = "qualification.json" if qualification else "implementation.json"
            row = dict(reservation=secrets.token_hex(16), purpose=purpose, route=fingerprint,
                       work_sha256=history.digest(history.serialize(work)), milestone=work["milestone"],
                       phase=work["phase"], repo=str(repo), branch=route["branch"], project=project,
                       trace_root=route["trace_root"], model=route["model"], journal=name, status="reserved",
                       charge="turn")
            if requalify_for is not None:
                previous = last_attempt(rows)
                require(work == dict(requalify_for, purpose="qualification", files=[], prompt="Reply ready without editing.")
                        and previous.get("drift") and previous["status"] == "refused"
                        and previous["journal"] == "implementation.json" and previous["route"] == fingerprint
                        and bound_unit(previous, route, work, project, fingerprint, None)
                        and previous["work_sha256"] == history.digest(history.serialize(requalify_for))
                        and len(rows) + 2 <= book.get("max_startups", 0),
                        "Restore the refused unit and reserve two remaining startups.")
                row.update(requalifies=previous["work_sha256"], charge="startup")
            elif not qualification and previous.get("requalifies") and previous is next(
                    r for r in reversed(rows) if r["status"] != "refused"):
                require(row["work_sha256"] == previous["requalifies"], "Resume the pinned work after requalification.")
            authorize_now()
            rows.append(row)

            def persist():
                save(state, book)

            persist()
            at_checkout(repo, route["branch"], project)
            try:
                unchanged(route["executable"], original)
                if limits and time.time() >= book["budget"]["start"] + limits["seconds"]:
                    raise BudgetStop("Milestone budget expired.")
                require(time.monotonic() < deadline, "Controller deadline reached.")
            except Blocked:
                row["status"] = "refused"
                if "requalifies" in row:
                    row["pending_retry"] = row.pop("requalifies")
                if "max_startups" in book:
                    row["charge"] = "startup"
                persist()
                raise
            with connect(cli, repo, env, deadline) as peer:
                try:
                    session, trace = verified_thread(peer, route, qualification, previous, row, persist)
                    require(all(r.get("session") != session for r in rows[:-1]), "Reused controller session.")
                    result = measured_turn(peer, route, work, row, trace, state / name, persist, authorize_now)
                except Exception:
                    if row["status"] == "reserved":
                        row["status"] = "refused"
                        if "max_startups" in book:
                            row["charge"] = "startup"
                        persist()
                    raise
            row["status"] = result["status"]
            persist()
            return result
    except Blocked:
        raise
    except Exception:
        raise Blocked("Inspect private controller state and the approved route.") from None


def _verify_provider(provider):
    # Resolve from this script, independent of cwd, environment and install folder name.
    script = Path(__file__).absolute()
    root = script.parents[3].resolve()
    manifest = root / ".claude-plugin/plugin.json"
    skill = script.parents[1] / "SKILL.md"
    marker = "> **Installed from the `"
    body = skill.read_text(encoding="utf-8").partition("\n---\n")[2].lstrip() if skill.is_file() else ""
    if not body.startswith(marker) and not os.path.lexists(manifest):
        return  # Source and sync deliveries obtain live authority from the host.
    resolver = root / "skills/workflow-routing/scripts/setup.py"
    require(script.resolve(strict=True) == root / "skills/coders/scripts/usage_controller.py"
            and skill.resolve(strict=True) == root / "skills/coders/SKILL.md"
            and manifest.resolve(strict=True) == manifest and resolver.resolve(strict=True) == resolver
            and body.startswith(f"{marker}{provider}` plugin.**"), "Restore the selected installation.")
    routing = runpy.run_path(str(resolver))
    require(routing["verified_provider"](routing["read_object"](manifest)) == provider,
            "Verify the provider manifest.")


def _progress_route(route, measured):
    paths = ("repo",)
    if measured or type(route) is not dict or route.keys() != {"repo", "branch"}:
        _route_fields(route)
        paths = ("repo", "state", "trace_root", "executable")
    require(all(type(value) is str and value and value == value.strip() and "\0" not in value
                for key, value in route.items() if key not in {"reviews", "max_turns", "max_startups", "timeout", "milestone_budget"})
            and all(Path(route[k]).is_absolute() and str(Path(route[k])) == route[k]
                    and ".." not in Path(route[k]).parts for k in paths),
            "Supply canonical route strings.")
    if measured:
        require(all(str(Path(route[k]).resolve(strict=True)) == route[k] for k in ("repo", "state", "trace_root")),
                "Select canonical directory strings.")


def _verify_selection(selected):
    fields = {"scope", "phase", "phases", "milestone", "verification", "provider", "harness"}
    require(type(selected) is dict and selected.keys() == fields
            and selected["provider"] in {"dvtp", "dvtm"} and selected["harness"] in {"codex", "claude"},
            "Confirm the installed workflow selection.")
    verify = selected["verification"]
    require(type(verify) is dict and verify.keys() == {"native", "capture", "review", "refactoring"}
            and all(type(v) is bool for v in verify.values()), "Restore the saved verification selection.")
    require(not verify["capture"] or selected["harness"] == "codex", "Select the qualified measured harness.")
    scope, phases, unit = selected["scope"], selected["phases"], selected["phase"]
    require(type(phases) is list and phases and len(set(phases)) == len(phases), "Restore the ordered plan.")
    if scope == "roadmap":
        require(selected["milestone"] is None and phases == [unit]
                and re.fullmatch(r"(?:[0-9]{2}|[1-9][0-9]{2,})(?:\.(?:0|[1-9][0-9]*)){0,3}", unit)
                and (verify["native"] or not any(verify[k] for k in ("capture", "review", "refactoring"))),
                "Confirm one explicit roadmap phase and its saved selection.")
    else:
        require(capture.SLUG.fullmatch(selected["milestone"]) and all(capture.PHASE.fullmatch(p) for p in phases)
                and (scope == "milestone" and unit is None or scope == "direct" and unit in phases)
                and all(verify[k] for k in ("capture", "review", "refactoring")),
                "Confirm the named milestone scope and required verification.")


def _measured_proof(route, work, project, before, result):
    require(result["status"] == "completed" and result["events"][:2] == ["reserved", "entry"]
            and result["events"][-2:] == ["stop", "completed"]
            and all(e == "edit" for e in result["events"][2:-2]), "Verify the stopped implementation.")
    check_location(route, project)
    state = Path(route["state"])
    with ledger(state, route["max_turns"], settling=True) as book:
        rows = book["attempts"]
        require(rows and rows[:-1] == before, "Verify the new controller reservation.")
        row = rows[-1]
        expected = dict(status="completed", repo=route["repo"], branch=route["branch"], project=project,
                        journal="implementation.json", purpose=work["purpose"], model=route["model"],
                        milestone=work["milestone"], phase=work["phase"],
                        route=route_id(route, Path(route["executable"]).resolve(strict=True), project),
                        work_sha256=history.digest(history.serialize(work)))
        require(all(row[k] == v for k, v in expected.items())
                and re.fullmatch(r"[a-f0-9]{32}", row["reservation"])
                and all(row["reservation"] != old["reservation"] and row["session"] != old.get("session")
                        for old in before), "Verify the exact fresh implementation reservation.")
        journal = state / row["journal"]
        require(history.read_capture_state(journal)["runs"][-1]["id"] == row["run"],
                "Verify the latest implementation run.")
        coverage = json.loads(capture.check_phase(journal, Path(route["repo"]), work["milestone"],
                                                  work["phase"], "codex", row["session"], row["run"], False))
        require(not coverage["trace_issues"] and type(result["observed"]) is int
                and coverage["observations"] == result["observed"] > 0,
                "Verify observed completion before advancing.")
        return dict(journal=str(journal), session=row["session"], completed=row["run"])


# Automatic qualification uses no locations or key material from the project.
REUSE = "codex_qualification_reuse"
PUBLICATION = "codex_qualification_publication"
MAX_PROOF = 1 << 20
QUALIFY_PROMPT = "Reply ready without editing."
ADVICE = {
    "identity": "Confirm the signed-in user and workspace or use explicit manual qualification.",
    "evidence": "Inspect private qualification evidence before retrying.",
    "capacity": "Supply sufficient startup, time and work capacity.",
    "authority": "Renew scoped supervisor authority.",
    "pending": "Reconcile the original pending reservation.",
    "timeout": "Retry within a fresh authorized deadline.",
    "checkout": "Restore the approved checkout and branch.",
    "inventory": "Stabilize the inventory or authorize a bounded requalification.",
}


class QualificationBlocked(Blocked):
    def __init__(self, reason):
        self.reason = reason
        super().__init__(ADVICE[reason])


def insist(condition, reason="evidence"):
    if not condition:
        raise QualificationBlocked(reason)


def qualification_root():
    return Path(pwd.getpwuid(os.getuid()).pw_dir) / ".devtools" / "qualification-v1"


def sealed(key, domain, *values):
    raw = json.dumps([domain, *values], sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    return hmac.digest(key, raw, "sha256").hex()


def read_account(response, *, key):
    account = response.get("account")
    routing = response.get("workspaceRouting")
    insist(type(account) is dict and account.get("type") == "chatgpt" and type(routing) is dict, "identity")
    user, workspace = response.get("userId"), routing.get("chatgptAccountId")
    plan, origin = account.get("planType"), routing.get("backendOrigin")
    override = routing.get("accountRoutingOverride")
    insist(all(type(v) is str and v.strip() == v and v and v.isprintable()
               for v in (account.get("email"), user, workspace, plan, origin, override))
           and override in ("NO_CONSTRAINT", "us", "us_cr")
           and plan in ("free", "go", "plus", "pro", "prolite", "promax", "team", "self_serve_business_prolite",
                        "self_serve_business_usage_based", "business", "ent26", "hc_consumption", "law", "finserv",
                        "enterprise_cbp_automation", "enterprise_cbp_usage_based", "enterprise", "edu", "edu_plus",
                        "edu_pro", "sci", "sci_plus", "unknown"), "identity")
    try:
        endpoint = urlsplit(origin)
        insist(endpoint.scheme == "https" and endpoint.hostname and endpoint.username is None
               and (endpoint.port is None or endpoint.port > 0) and not any(c.isspace() for c in origin)
               and not endpoint.fragment and not endpoint.query and "\\" not in origin, "identity")
    except ValueError:
        raise QualificationBlocked("identity") from None
    return user, workspace, sealed(key, "routing", plan, origin, override, account["email"])


def qualification_identity(response, route, *, key):
    user, workspace, routing = read_account(response, key=key)
    return sealed(key, "combination", route["version"], user, workspace, route["model"]), routing


def proof_object(pairs):
    insist(len(dict(pairs)) == len(pairs))
    return dict(pairs)


def read_digest(value):
    """Decode one canonical SHA-256 field from private state."""
    insist(type(value) is str and len(value) == 64 and all(c in "0123456789abcdef" for c in value))
    return value


def read_qualification(body, combination, *, key):
    if body is None:
        return None
    insist(len(body) <= MAX_PROOF)
    data = json.loads(body.decode("utf-8"), object_pairs_hook=proof_object)
    insist(type(data) is dict and set(data) == {
        "version", "combination", "generation", "binding", "producer", "variants", "tag"})
    tag = data.pop("tag")
    insist(hmac.compare_digest(read_digest(tag), sealed(key, "record", data)))
    read_digest(data["binding"])
    if data["producer"] is not None:
        read_digest(data["producer"])
    insist(type(data["version"]) is int and data["version"] == 1 and data["combination"] == combination
           and type(data["generation"]) is int and data["generation"] > 0
           and type(data["variants"]) is list)
    seen = set()
    for variant in data["variants"]:
        fields = ("flags", "registrations", "capabilities")
        insist(type(variant) is dict and set(variant) == {*fields, "proof", "observations"}
               and type(variant["observations"]) is int and variant["observations"] > 0)
        read_digest(variant["proof"])
        identity = tuple(read_digest(variant[k]) for k in fields)
        insist(identity not in seen)
        seen.add(identity)
    return data


def select_qualification(body, combination, facts, *, key):
    record = read_qualification(body, combination, key=key)
    generation = record["generation"] if record else 1
    insist(admits(REUSE, "admit",
                  authority="current" if facts["authority"] else "expired",
                  identity="confirmed" if facts["identity"] else "changed",
                  generation="current" if facts["generation"] in (None, generation) else "stale",
                  integrity="verified" if facts["integrity"] else "corrupt",
                  recovery="clear" if facts["recovery"] else "pending"))
    return record


def check_reservation(row, number, reservations):
    fields = {"reservation", "route", "work_sha256", "purpose", "milestone", "phase", "repo",
              "branch", "project", "trace_root", "model", "stage", "charge", "status"}
    bound = {"journal", "generation", "account", "session", "features", "configuration", "trace", "turn",
             "run", "entering", "verified", "observed", "requalifies", "drift", "binding", "settlement"}
    insist(fields <= row.keys() <= fields | (bound if "journal" in row else {"discovery_audit"})
           and all(type(row[k]) is str and row[k] for k in fields)
           and re.fullmatch("[0-9a-f]{32}", row["reservation"]) and row["reservation"] not in reservations
           and read_digest(row["work_sha256"]) and read_digest(row["route"])
           and row["stage"] in ("implementation", "repair", "recovery", "clear", "issue-start")
           and row["charge"] in ("startup", "turn"))
    reservations.add(row["reservation"])
    if "discovery_audit" in row:
        original = dict(row, status="discovering", charge="turn")
        check_audit(original.pop("discovery_audit"), number, original)
        insist(row["status"] == "refused")
    if "journal" in row:
        insist(type(row["generation"]) is int and row["generation"] > 0 and read_digest(row["account"])
               and row["stage"] != "clear")
        if row["status"] in ("qualified", "completed"):
            insist(type(row["observed"]) is int and row["observed"] > 0 and read_digest(row["verified"])
                   and set(row["configuration"]) == {"flags", "registrations", "capabilities"}
                   and all(map(read_digest, row["configuration"].values())))


def private_file(fd, directory=False):
    info = os.fstat(fd)
    insist(info.st_uid == os.getuid() and
           (stat.S_ISDIR(info.st_mode) and stat.S_IMODE(info.st_mode) == 0o700 if directory else
            stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and stat.S_IMODE(info.st_mode) == 0o600))


@contextmanager
def proof_lock(directory, name, deadline):
    # Race only to create the inode. If a peer won creation, open the existing
    # entry without creation and recheck its identity after acquiring the lock.
    flags = os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK
    try:
        fd = os.open(name, flags | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=directory)
    except (FileExistsError, FileNotFoundError):
        fd = os.open(name, flags, dir_fd=directory)
    try:
        private_file(fd)
        while True:
            insist(time.monotonic() < deadline, "timeout")
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                time.sleep(0.02)
        insist(os.path.samestat(os.fstat(fd), os.stat(name, dir_fd=directory, follow_symlinks=False)))
        yield
    finally:
        os.close(fd)


class QualificationStore:
    def __init__(self, root, directory):
        self.root, self.directory = root, directory

    def read(self, name):
        fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=self.directory)
        with os.fdopen(fd, "rb") as stream:
            private_file(fd)
            data = stream.read(MAX_PROOF + 1)
            insist(len(data) <= MAX_PROOF)
            return data

    def current(self):
        insist(self.root.resolve(strict=True) == self.root and
               os.path.samestat(os.fstat(self.directory), self.root.stat()) and outside_git(self.root))
        private_file(self.directory, True)

    def replace(self, name, data):
        self.current()
        insist(len(data) <= MAX_PROOF)
        tmp = secrets.token_hex(16) + ".tmp"
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=self.directory)
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(data)
                stream.flush()
                os.fsync(fd)
            self.current()
            os.replace(tmp, name, src_dir_fd=self.directory, dst_dir_fd=self.directory)
            os.fsync(self.directory)
        finally:
            try:
                os.unlink(tmp, dir_fd=self.directory)
            except FileNotFoundError:
                pass

    def load(self):
        self.current()
        try:
            head = self.read(self.combo + ".head")
        except FileNotFoundError:
            insist(not any(n.startswith(self.combo + ".") and n.endswith(".json")
                           for n in os.listdir(self.directory)))
            return None
        pointer, signature = head.decode("ascii").split(" ")
        insist(hmac.compare_digest(signature, sealed(self.key, "head", self.combo, read_digest(pointer))))
        body = self.read(self.combo + "." + pointer + ".json")
        insist(history.digest(body) == pointer)
        return body

    def commit(self, record):
        body = history.serialize(dict(record, tag=sealed(self.key, "record", record)))
        pointer = history.digest(body)
        name = self.combo + "." + pointer + ".json"
        self.replace(name, body)
        self.replace(self.combo + ".head", (pointer + " " + sealed(self.key, "head", self.combo, pointer)).encode())
        for stale in os.listdir(self.directory):
            if stale.startswith(self.combo + ".") and stale.endswith(".json") and stale != name:
                os.unlink(stale, dir_fd=self.directory)

    def lock(self, deadline):
        return proof_lock(self.directory, self.combo + ".lock", deadline)


@contextmanager
def private_store(route, deadline):
    root = qualification_root()
    insist(root.is_absolute() and root.resolve() == root and
           all(not root.is_relative_to(Path(route[k])) and not Path(route[k]).is_relative_to(root)
               for k in ("state", "trace_root", "repo")))
    for path in (root.parent, root):
        if not path.exists():
            insist(outside_git(path.parent))
            path.mkdir(mode=0o700, exist_ok=True)
        insist(path.resolve(strict=True) == path and path.stat().st_uid == os.getuid()
               and not path.stat().st_mode & 0o022)
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        store = QualificationStore(root, fd)
        store.current()
        with proof_lock(fd, "init.lock", deadline):
            if "key" not in os.listdir(fd):
                insist(set(os.listdir(fd)) == {"init.lock"})
                store.replace("key", secrets.token_bytes(32))
            store.key = store.read("key")
            insist(len(store.key) == 32)
        yield store
    finally:
        os.close(fd)


def qualification_candidate(record, binding):
    """Prepare a new generation in memory while the durable head retains the last success."""
    if record["binding"] == binding:
        return record
    return dict(record, binding=binding, variants=[], generation=record["generation"] + 1)


def publish_qualification(root, record, proof, *, key, generation):
    row, state, producer = proof
    record = qualification_candidate(record, row["verified"])
    book = history.decode((state / "controller.json").read_bytes())
    journal = history.read_capture_state(state / row["journal"])
    run, = [r for r in journal["runs"] if r["id"] == row["run"]]
    count = len(run["observations"])
    reconciled = (book["attempts"].count(row) == 1 and count == row["observed"]
                  and run["session"] == capture.identifier("codex", row["session"])
                  and run["turn"] == capture.identifier("codex", row["turn"]))
    insist(admits(PUBLICATION, "publish",
                  producer="owned" if producer == record["producer"] else "foreign",
                  generation="current" if generation == row["generation"] == record["generation"] else "stale",
                  identity="confirmed" if row["account"] == record["combination"] else "changed",
                  terminal=run["status"] if row["status"] == "qualified" else "failed",
                  journal=run["measurement"], minimum_observations=count,
                  issues=sum(bool(v) for v in run["issues"].values()),
                  write="none" if row["journal"] == "qualification.json" else "work",
                  model="same" if all(r["model"] == row["model"] for r in run["observations"]) else "changed",
                  ledger="reconciled" if reconciled else "missing"))
    variant = dict(row["configuration"], observations=count, proof=sealed(key, "measurement", row))
    record["variants"].append(variant)
    record["producer"] = None
    root.commit(record)
    return record


def current_identity(peer, route, key):
    return qualification_identity(peer.call("account/read", refreshToken=False), route, key=key)


def proof_binding(key, original, protocol, routing):
    cli = original[0]
    policy = [sorted(REQUIRED_OFF), sorted(LOCAL_FEATURES), PINNED_STAGES, DECISIONS,
              CONTRACTS, QUALIFY_PROMPT, "read-only:no-network:no-tools:v1"]
    with cli.open("rb") as stream:
        binary = hashlib.file_digest(stream, "sha256").hexdigest()
    return sealed(key, "binding", str(cli), list(original[1:]), binary, protocol, routing, policy)


def pending_gaps(rows):
    """A no-edit qualification cannot settle the local work recovery."""
    gaps = {}
    for row in rows:
        if row["status"] == "gap":
            gaps[row["journal"]] = row
        elif row["status"] == "completed" and row["purpose"] == "recovery":
            gaps.clear()
    return list(gaps.values())


class Admission:
    """One precharged connection. Never keep the ledger locked over a host callback."""

    def __init__(self, route, project, work, stage, deadline):
        self.route, self.project, self.work, self.stage = route, project, work, stage
        self.state, self.deadline = Path(route["state"]), deadline
        self.limits = route.get("milestone_budget")
        self.row = None

    def check(self):
        check_location(self.route, self.project)
        unchanged(self.route["executable"], self.original)
        insist(time.monotonic() < self.deadline, "timeout")

    def reserve(self):
        route = self.route
        self.cli, self.original, version, self.protocol = probe_codex(
            route["executable"], deadline=self.deadline, expected_version=route["version"], with_facts=True)
        if self.stage == "issue-start":
            route["version"] = version
        self.check()
        with ledger(self.state, route["max_turns"], max_startups=route.get("max_startups"),
                    budget=self.limits, automatic=True) as book:
            rows = book["attempts"]
            insist(all(r["repo"] == route["repo"] and r["branch"] == route["branch"]
                       and r["project"] == self.project for r in rows), "checkout")
            gaps = pending_gaps(rows)
            fingerprint = route_digest(route, self.project, self.cli, self.original[2], self.original[4])
            if self.stage != "clear":
                insist(bool(gaps) == (self.stage == "recovery") and all(
                    bound_unit(r, route, self.work, self.project, fingerprint, None)
                    and r["route"] == fingerprint for r in gaps), "pending")
            self.recovering = gaps if self.stage == "recovery" else []
            if self.limits:
                insist(self.work["milestone"] == self.limits["milestone"], "authority")
                budget_balance(book, self.work["purpose"])
                self.deadline = min(self.deadline, time.monotonic() + book["budget"]["start"]
                                    + self.limits["seconds"] - time.time())
            self.before = deepcopy(rows)
            self.row = dict(reservation=secrets.token_hex(16), route=fingerprint, status="discovering",
                            work_sha256=history.digest(history.serialize(self.work)), purpose=self.work["purpose"],
                            milestone=self.work["milestone"], phase=self.work["phase"], repo=route["repo"],
                            branch=route["branch"], project=self.project, trace_root=route["trace_root"],
                            model=route["model"] or "pending", stage=self.stage, charge="turn")
            self.book = book
            rows.append(self.row)
            save(self.state, book)
            self.saved = history.serialize(book)

    def persist(self):
        # The last reservation excludes other launches. Compare the exact private
        # bytes too, including after every callback and any concurrent settlement.
        fd = os.open(self.state / "controller.lock", os.O_RDWR | os.O_NOFOLLOW)
        with os.fdopen(fd, "rb") as lock:
            # A short-lived reader must not interrupt the paid driver. Bound
            # this wait by the same absolute deadline as the connection.
            while True:
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    insist(time.monotonic() < self.deadline, "timeout")
                    time.sleep(0.01)
            insist(lock.read(2) == b"1" and (self.state / "controller.json").read_bytes() == self.saved,
                   "pending")
            save(self.state, self.book)
            self.saved = history.serialize(self.book)

    def refuse(self, status="refused"):
        self.row["status"] = status
        if "max_startups" in self.book:
            self.row["charge"] = "startup"
        self.persist()

    @contextmanager
    def open(self, store):
        self.reserve()
        try:
            self.check()
            env = {k: os.environ[k] for k in ENV if k in os.environ}
            with connect(self.cli, Path(self.route["repo"]), env, self.deadline) as peer:
                self.peer = peer
                initialize(peer)
                response = peer.call("account/read", refreshToken=False)
                if self.stage == "issue-start":
                    self.bind_issue_model(peer)
                self.identity = qualification_identity(response, self.route, key=store.key)
                store.combo, routing = self.identity
                insist(all(r.get("account", store.combo) == store.combo for r in self.recovering), "identity")
                self.binding = proof_binding(store.key, self.original, self.protocol, routing)
                self.store = store
                self.check()
                yield self
        finally:
            if self.row["status"] in ("discovering", "starting", "reserved"):
                self.refuse()

    def bind_issue_model(self, peer):
        route = self.route
        if route["model"] is None:
            config = peer.call("config/read", includeLayers=False)["config"]
            route["model"] = config.get("model")
            if route["model"] is None:
                defaults = [item["model"] for item in catalog(peer, "model/list") if item.get("isDefault") is True]
                require(len(defaults) == 1, "Select one exact Codex model.")
                route["model"] = defaults[0]
        require(isinstance(route["model"], str) and history.MODEL.fullmatch(route["model"])
                and route["model"].startswith(("gpt-", "codex-", "o")), "Select one exact Codex model.")
        validate(route, self.work)
        self.row.update(model=route["model"], route=route_id(route, self.cli, self.project))
        self.persist()

    def owner(self, row):
        return sealed(self.store.key, "producer", row["reservation"], row["route"])

    def record(self):
        store = self.store
        self.check()
        identity = current_identity(self.peer, self.route, store.key)
        facts = dict(authority=self.authorized and time.monotonic() < self.deadline,
                     identity=identity == self.identity, generation=self.row.get("generation"),
                     integrity=store.read("key") == store.key and
                     (self.state / "controller.json").read_bytes() == self.saved,
                     recovery=self.stage == "clear" or self.recovering == pending_gaps(self.before))
        try:
            data = select_qualification(store.load(), store.combo, facts, key=store.key)
        except QualificationBlocked:
            if identity != self.identity:
                raise QualificationBlocked("identity") from None
            raise
        if data is None:
            return dict(version=1, generation=1, combination=store.combo, binding=self.binding,
                        producer=None, variants=[])
        if data["producer"]:
            prior = next((r for r in reversed(self.before) if self.owner(r) == data["producer"]), None)
            insist(prior is not None, "pending")
            if prior["status"] == "qualified" and prior.get("verified") == self.binding:
                data = publish_qualification(store, data, (prior, self.state, self.owner(prior)),
                                             key=store.key, generation=prior["generation"])
            elif prior["status"] == "refused" or prior.get("settlement"):
                data["producer"] = None
                store.commit(data)
            else:
                raise QualificationBlocked("pending")
        return data

    def confirm(self):
        self.check()
        insist(current_identity(self.peer, self.route, self.store.key) == self.identity, "identity")
        insist((self.state / "controller.json").read_bytes() == self.saved, "pending")
        insist(self.store.read("key") == self.store.key)
        self.check()

    def room(self, retry):
        book, limits = self.book, self.limits
        if len(book["attempts"]) + 1 > book.get("max_startups", book["limit"]):
            return False
        if not retry and sum(r["charge"] == "turn" for r in book["attempts"]) >= book["limit"]:
            return False
        if limits:
            balance = budget_balance(book)["remaining"]
            if balance["micro_usd"] < limits["costs"]["qualification"] or not balance["seconds"]:
                return False
        return True

    def thread(self, work, qualification, generation):
        self.check()
        row = self.row
        if qualification and self.retry:
            row.update(requalifies=row["work_sha256"], charge="startup")
        row.update(status="reserved", purpose=work["purpose"], journal=work["purpose"] + ".json"
                   if qualification else "implementation.json", generation=generation,
                   account=self.identity[0], work_sha256=history.digest(history.serialize(work)))
        self.persist()
        self.session, self.trace = verified_thread(self.peer, self.route, qualification, {}, row, self.persist,
                                                   discovered_identity=True)
        insist(all(r.get("session") != self.session for r in self.before))

    def measured(self, work, authorize, *, dispatch=None):
        result = measured_turn(self.peer, self.route, work, self.row, self.trace, self.state / self.row["journal"],
                               self.persist, authorize, dispatch=dispatch)
        self.confirm()
        self.row.update(status=result["status"], verified=self.binding, observed=result["observed"])
        self.persist()
        with ledger(self.state, self.route["max_turns"], settling=True) as book:
            insist(book["attempts"] == self.before + [self.row])
        return result

    def qualify(self, walk, unit, record, retry, target):
        work = dict(self.work, purpose="qualification", prompt=QUALIFY_PROMPT, files=[], reviews=0)
        stage = "requalification" if retry else "qualification"
        enough = self.room(retry)
        candidate = qualification_candidate(record, self.binding)
        binding = binding_status(candidate, self.binding)
        capacity = "both" if enough else "low"
        if retry:
            insist(admits(REUSE, "requalify", binding=binding, inventory=inventory_status(record, target),
                          retry="available" if target and "max_startups" in self.book else "missing",
                          capacity=capacity), "capacity")
        else:
            insist(admits(REUSE, "qualify", binding=binding, capacity=capacity), "capacity")

        def authorized(parent=None):
            walk.authorize(unit, stage, work)
            self.check()

        authorized()
        self.retry = retry
        self.thread(work, True, candidate["generation"])
        if target:
            insist(target == self.row["configuration"], "inventory")
        self.publish_measurement(record, work, authorized)

    def publish_measurement(self, record, work, authorized):
        store = self.store
        producer = self.owner(self.row)
        # Mark the attempt on the old binding. A refusal or audited failure
        # can then remove only the marker, even after a process restart.
        record["producer"] = producer
        store.commit(record)

        def submit(send_turn):
            self.confirm()
            return send_turn()

        try:
            self.measured(work, authorized, dispatch=submit)
        except Exception:
            outcome = "failed" if self.row["status"] in ("gap", "reserved") else "uncertain"
            if admits(PUBLICATION, "withhold", attempt=outcome):
                record["producer"] = None
                store.commit(record)
            else:
                insist(admits(PUBLICATION, "hold", attempt=outcome))
            raise
        self.confirm()
        publish_qualification(store, record, (self.row, self.state, producer),
                              key=store.key, generation=self.row["generation"])


CLAUDE_FLAGS = ("-p", "--safe-mode", "--restricted", "--tools", "", "--strict-mcp-config",
                "--mcp-config", '{"mcpServers":{}}', "--disable-slash-commands", "--no-session-persistence",
                "--no-chrome", "--max-turns", "1", "--permission-mode", "dontAsk", "--output-format", "json")


def claude_command(cli, args, directory, deadline, correction, prompt=None):
    remaining = deadline - time.monotonic()
    insist(remaining > 0, "capacity")
    try:
        result = subprocess.run([cli, *args], cwd=directory, env={k: os.environ[k] for k in ENV if k in os.environ},
                                capture_output=True, input=prompt or b"", timeout=remaining)
    except subprocess.TimeoutExpired:
        raise QualificationBlocked("timeout") from None
    except OSError:
        raise Blocked("Check permission to run the installed Claude Code CLI.") from None
    require(result.returncode == 0, correction)
    if args == ["--version"]:
        return result.stdout.strip()
    try:
        data = json.loads(result.stdout, object_pairs_hook=proof_object)
    except ValueError:
        raise Blocked(correction) from None
    require(type(data) is dict, correction)
    return data


def claude_identity(cli, directory, deadline, key, model):
    incompatible = "Select a compatible Claude Code CLI with measured no-tools print mode."
    banner = claude_command(cli, ["--version"], directory, deadline, incompatible)
    match = re.fullmatch(rb"(2\.[0-9]+\.[0-9]+) \(Claude Code\)", banner)
    require(match, incompatible)
    version = match[1].decode()
    login = "Sign in to Claude Code with a confirmed first-party account and workspace."
    auth = claude_command(cli, ["auth", "status", "--json"], directory, deadline, login)
    user, workspace = auth.get("email"), auth.get("orgId")
    require(auth.get("loggedIn") is True and auth.get("authMethod") == "claude.ai"
            and auth.get("apiProvider") == "firstParty" and workspace == auth.get("storedLoginOrganizationUuid")
            and all(type(v) is str and v.strip() == v and v and v.isprintable() for v in (user, workspace)), login)
    return version, sealed(key, "claude-issue-v1", version, user, workspace, model)


def claude_measure(cli, directory, deadline, model):
    session = str(uuid.uuid4())
    args = [*CLAUDE_FLAGS, "--model", model, "--session-id", session]
    result = claude_command(cli, args, directory, deadline,
                            "Check Claude Code print-mode compatibility, model authorization and available capacity.",
                            QUALIFY_PROMPT.encode())
    require(result.get("type") == "result" and result.get("subtype") == "success"
            and result.get("is_error") is False and result.get("stop_reason") == "end_turn"
            and result.get("session_id") == session and result.get("permission_denials") == []
            and type(result.get("num_turns")) is int and result["num_turns"] == 1,
            "Claude Code did not complete one authorized no-tools turn. Check permissions and capacity.")
    models, usage = result.get("modelUsage"), result.get("usage")
    require(type(models) is dict and set(models) == {model} and type(models[model]) is dict
            and models[model].get("provider") == "firstParty" and type(usage) is dict,
            "Confirm the exact Claude Code model and first-party usage reporting.")
    counts = {}
    for field, name in (("input_tokens", "inputTokens"), ("output_tokens", "outputTokens"),
                        ("cache_read_input_tokens", "cacheReadInputTokens"),
                        ("cache_creation_input_tokens", "cacheCreationInputTokens")):
        count = usage.get(field)
        require(type(count) is int and count >= 0 and type(models[model].get(name)) is int
                and models[model][name] == count, "Claude Code returned incomplete or inconsistent usage.")
        counts[field] = count
    require(counts["input_tokens"] and counts["output_tokens"], "Claude Code returned no measured usage.")
    return counts


def start_claude_issue(root, issue, model):
    """Bind one issue request to an isolated turn or an authenticated compatibility hit."""
    import shutil

    require(re.fullmatch(r"[1-9][0-9]{0,17}", issue), "Supply a positive issue number.")
    require(model and re.fullmatch(r"claude-[a-z]+-[0-9]+(?:-[0-9]+)*", model),
            "Use the exact active Claude Code model ID.")
    require(not any(os.environ.get(k) for k in ("CLAUDE_CONFIG_DIR", "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN",
            "ANTHROPIC_BASE_URL", "CLAUDE_CODE_OAUTH_TOKEN", "CLAUDE_CODE_USE_BEDROCK", "CLAUDE_CODE_USE_VERTEX",
            "CLAUDE_CODE_USE_FOUNDRY")), "Use the default signed-in Claude Code account and workspace.")
    cli = shutil.which("claude")
    require(cli and Path(cli).is_absolute() and all(
        not Path(cli).resolve().is_relative_to(tree) and not Path(cli).is_relative_to(tree)
        for tree in history.worktree_roots(root)), "Select a trusted Claude Code executable outside the checkout.")
    binary = identity(cli)
    branch = history.git(root, "symbolic-ref", "--short", "HEAD").decode().strip()
    project = at_checkout(root, branch)
    parent = qualification_root().parent
    require(outside_git(parent.parent), "Keep qualification state outside Git checkouts.")
    parent.mkdir(mode=0o700, exist_ok=True)
    insist(parent.resolve() == parent and parent.stat().st_uid == os.getuid()
           and not parent.stat().st_mode & 0o022 and outside_git(parent))
    state = Path(tempfile.mkdtemp(prefix="issue-start-", dir=parent))
    row = dict(driver="claude", issue=issue, branch=branch, model=model, purpose="qualification",
               status="pending", charge="startup", reviews=0)
    save(state, row)
    deadline = time.monotonic() + 120
    try:
        with tempfile.TemporaryDirectory(dir=state) as directory:
            route = dict(repo=root, state=state, trace_root=directory)
            with private_store(route, deadline) as store:
                version, combo = claude_identity(cli, directory, deadline, store.key, model)
                row.update(version=version)
                store.combo = "claude-" + combo
                binding = sealed(store.key, "claude-no-tools-v1", combo, list(map(str, binary)),
                                 CLAUDE_FLAGS, QUALIFY_PROMPT)
                with store.lock(deadline):
                    body = store.load()
                    if body is not None:
                        proof = json.loads(body, object_pairs_hook=proof_object)
                        tag = read_digest(proof.pop("tag"))
                        insist(hmac.compare_digest(tag, sealed(store.key, "record", proof))
                               and proof["combo"] == combo)
                    if body is None or proof["binding"] != binding:
                        at_checkout(root, branch, project)
                        insist(identity(cli) == binary and claude_identity(
                            cli, directory, deadline, store.key, model) == (version, combo), "identity")
                        row.update(charge="turn")
                        save(state, row)
                        row.update(usage=claude_measure(cli, directory, deadline, model))
                    at_checkout(root, branch, project)
                    insist(identity(cli) == binary and claude_identity(
                        cli, directory, deadline, store.key, model) == (version, combo), "identity")
                    store.current()
                    if "usage" in row:
                        store.commit(dict(combo=combo, binding=binding, usage=row["usage"]))
                        outcome = "performed"
                    else:
                        outcome = "reused"
        row.update(status=outcome)
        return dict(qualification=outcome, version=version, model=model)
    finally:
        if row["status"] == "pending":
            row.update(status="blocked")
        save(state, row)


def start_evidence_issue(root, issue, model=None):
    """Authorize one no-edit measurement for this issue only. Never start work."""
    import shutil

    require(re.fullmatch(r"[1-9][0-9]{0,17}", issue), "Supply a positive issue number.")
    home = Path.home() / ".codex"
    require(Path(os.environ.get("CODEX_HOME", home)).resolve() == home.resolve(),
            "Use the signed-in default Codex home for evidence-lane qualification.")
    require((home / "sessions").is_dir(), "Open the signed-in CLI to initialize its native session directory.")
    cli = shutil.which("codex")
    require(cli and Path(cli).is_absolute() and all(
        not Path(cli).resolve().is_relative_to(tree) and not Path(cli).is_relative_to(tree)
        for tree in history.worktree_roots(root)), REASONS["path"])
    try:
        branch = history.git(root, "symbolic-ref", "--short", "HEAD").decode().strip()
    except subprocess.CalledProcessError:
        raise QualificationBlocked("checkout") from None
    project = at_checkout(root, branch)
    parent = qualification_root().parent
    require(outside_git(parent.parent), "Keep qualification state outside Git checkouts.")
    parent.mkdir(mode=0o700, exist_ok=True)
    insist(parent.resolve() == parent and parent.stat().st_uid == os.getuid()
           and not parent.stat().st_mode & 0o022 and outside_git(parent))
    state = tempfile.mkdtemp(prefix="issue-start-", dir=parent)
    route = dict(repo=str(root), branch=branch, executable=cli, version=None, model=model,
                 producer="controller", state=state, trace_root=str(home / "sessions"),
                 max_turns=1, max_startups=1, timeout=120, reviews=0)
    work = dict(milestone="issue-" + issue, phase="phase-1", purpose="qualification",
                prompt=QUALIFY_PROMPT, files=[], reviews=0)
    check_directories(route, history.worktree_roots(root))
    deadline = time.monotonic() + route["timeout"]
    attempt = Admission(route, project, work, "issue-start", deadline)
    attempt.authorized = True
    with private_store(route, deadline) as store, attempt.open(store), store.lock(deadline):
        record = attempt.record()
        candidate = qualification_candidate(record, attempt.binding)
        attempt.retry = False
        # Prepare a read-only thread to check the effective inventory even on
        # a hit. Only the miss path can send turn/start.
        attempt.thread(work, True, candidate["generation"])
        if matches_variant(record, attempt.row["configuration"], attempt.binding):
            attempt.confirm()
            attempt.row.update(status="reused", charge="startup", verified=attempt.binding)
            attempt.persist()
            outcome = "reused"
        else:
            attempt.publish_measurement(record, work, attempt.check)
            outcome = "performed"
    return dict(qualification=outcome, version=route["version"], model=route["model"])


def clear_qualification(route, supervisor):
    """Clear only the combination observed on this authorized connection."""
    try:
        source = route
        route = deepcopy(source)
        _progress_route(route, True)

        def authorize(stage):
            request = deepcopy(route)
            insist(supervisor.authorize_clear(request, stage) is True
                   and history.serialize(request) == history.serialize(route) == history.serialize(source),
                   "authority")
            return True

        project = at_checkout(Path(route["repo"]), route["branch"])
        check_directories(route, history.worktree_roots(Path(route["repo"])))

        approved = authorize("discovery")
        work = dict(milestone=route.get("milestone_budget", {}).get("milestone", "clear"),
                    phase="phase-1", purpose="qualification")
        deadline = time.monotonic() + route["timeout"]
        admission = Admission(route, project, work, "clear", deadline)
        admission.authorized = approved
        with private_store(route, deadline) as store, admission.open(store), store.lock(admission.deadline):
            record = admission.record()
            authorize("clear-qualification")
            admission.confirm()
            record.update(generation=record["generation"] + 1, variants=[])
            store.commit(record)
            admission.refuse("cleared")
            return {"status": "cleared"}
    except QualificationBlocked:
        raise
    except Exception:
        raise QualificationBlocked("evidence") from None


def binding_status(record, binding):
    if not record["variants"]:
        return "absent"
    return "compatible" if record["binding"] == binding else "changed"


def inventory_status(record, inventory):
    for item in record["variants"]:
        if all(item[k] == inventory[k] for k in ("flags", "registrations", "capabilities")):
            return "match"
    return "changed"


def matches_variant(record, inventory, binding):
    return admits(REUSE, "reuse", binding=binding_status(record, binding),
                  inventory=inventory_status(record, inventory))


class Checks:
    """Run the shared tools once at the boundary where their inputs exist."""

    def __init__(self, walk, unit, config):
        self.cfg, self.walk, self.unit = deepcopy(config), walk, unit
        self.root = Path(walk.route["repo"])
        ticket = getattr(walk.host, "ticket", None) or getattr(walk.host, "t", {})
        self.base = ticket.get("tip") or config.get("base") or self.head()
        self.skills = Path(__file__).resolve().parents[2]
        self.phase = ("phase/process-phase" if (self.skills / "phase").exists() else "process-roadmap-phase")
        self.index = "components/scripts/components_index.py"
        self.pins, self.report = {}, {}
        if unit is not None:
            self.policy()

    def head(self):
        return history.git(self.root, "rev-parse", "HEAD").decode().strip()

    def run(self, name, tool, *args, red=False):
        argv = [sys.executable, "-I", "-B", self.skills / tool, *args] if tool else self.cfg["test"]
        result = subprocess.run(argv, cwd=self.root, stdin=subprocess.DEVNULL, capture_output=True,
                                timeout=self.walk.route["timeout"])
        require(result.returncode == int(red) and (not red or self.cfg["red"].strip()
                and self.cfg["red"].encode() in result.stdout + result.stderr), "Check failed: " + name)
        output = result.stdout.decode()
        self.report[name] = "verified"
        if name == "commit checks":
            self.report["policy"] = [line for line in output.splitlines()
                                     if line.startswith(("skip:", "reachability:")) or " exited " in line]
        return output

    def policy(self):
        self.walk.authorize(self.unit, "tools")
        c = self.cfg
        require(c.get("test") and c.get("test_files") and c.get("query", "").strip(), "Supply the focused MVP checks.")
        if c.get("mvp_case"):
            require(c["mvp_case"] in c["test"], "Use the approved case in the focused command.")
        for name in ("ontology", "broader-tests", "extra-review"):
            if name == "ontology" and name in c:
                continue
            choice = c.get("skip", {}).get(name, {})
            require(all(isinstance(choice.get(k), str) and choice[k].strip() for k in ("reason", "risk")),
                    "Explain the optional choice for " + name)
            self.report[name] = choice
        if "application" in c:
            self.application = self.application_route()
            return
        rules = c.get("adoption", [])
        subject = (["--phase", self.unit] if self.walk.roadmap else
                   ["--milestone", self.walk.selection["milestone"]]) if rules else []
        require(("--rule" in rules and any(rules[i:i+2] == subject for i in range(len(rules))))
                or not rules and c.get("procedural", "").strip(), "Identify this unit's GND decision or procedural scope.")
        self.run("adoption", self.phase + "/scripts/phase_tool.py", "adoption", *rules, *(["--verify"] if rules else []))

    def application_route(self):
        """Inspect the declared model through the installed reader, never through project argv."""
        app = self.cfg["application"]
        require("procedural" not in self.cfg and "adoption" not in self.cfg and
                isinstance(app, dict) and app.keys() == {"permit", "coverage", "prerequisites_sha256"}
                and app["permit"] in ("first", "extend", "new")
                and callable(getattr(self.walk.host, "verify_application", None)),
                "Supply a single application binding and a trusted verifier.")
        subject = (["--phase", self.unit] if self.walk.roadmap else
                   ["--milestone", self.walk.selection["milestone"]])
        result = json.loads(self.run("application route", self.phase + "/scripts/phase_tool.py",
                                     "adoption", *subject, "--permit", app["permit"], "--route-only",
                                     "--format", "json"))
        data = result["data"]
        require(result["ok"] is True and data["prerequisites_sha256"] == app["prerequisites_sha256"]
                and data["route"]["application"] == app["permit"], "Restore the approved application route.")
        # One milestone declaration may assign decisions to different phases.
        coverage = app["coverage"]
        allowed = [self.unit] if self.walk.roadmap else self.walk.phases
        require(isinstance(coverage, dict) and self.unit in coverage and all(
            unit in allowed and isinstance(ids, list) and ids and all(isinstance(key, str) for key in ids)
            and len(ids) == len(set(ids)) for unit, ids in coverage.items())
            and {key for ids in coverage.values() for key in ids} == set(data["route"]["decisions"]),
            "Cover the approved decisions with explicit phase assignments.")
        return dict(subject=subject, unit=self.unit, route=data["route"], decisions=coverage[self.unit],
                    prerequisites_sha256=data["prerequisites_sha256"])

    def verify_application(self, revision):
        """Only a trusted host can observe the exact commit and its two independent controls."""
        self.report.pop("application", None)

        def current():
            self.walk.authorize(self.unit, "application")
            require(self.head() == revision and not history.git(self.root, "status", "--porcelain",
                    "--untracked-files=all", "--ignore-submodules=none"), "Restore the clean application revision.")

        current()
        require(self.application_route() == self.application, "Restore the original application route.")
        request = dict(self.application, revision=revision, nonce=secrets.token_hex(32))
        receipt = self.walk.host.verify_application(deepcopy(request))
        current()
        require(type(receipt) is dict and receipt.keys() == {"request_sha256", "observations"}
                and receipt["request_sha256"] == history.digest(history.serialize(request))
                and type(receipt["observations"]) is dict
                and receipt["observations"].keys() == set(request["decisions"]),
                "Supply fresh application evidence for every assigned decision.")
        for rows in receipt["observations"].values():
            require(type(rows) is dict and rows.keys() == {"baseline", "changed_input", "changed_model"},
                    "Supply the baseline and both application controls.")
            for row in rows.values():
                require(type(row) is dict and row.keys() == {"input_sha256", "model_sha256",
                        "expected_sha256", "actual_sha256"} and all(
                            isinstance(v, str) and history.SHA.fullmatch(v) and v != "0" * 64 for v in row.values())
                        and row["expected_sha256"] == row["actual_sha256"],
                        "Match each independent expectation to the observed result.")
            baseline = rows["baseline"]
            for case, changed, fixed in (("changed_input", "input_sha256", "model_sha256"),
                                         ("changed_model", "model_sha256", "input_sha256")):
                row = rows[case]
                require(row[changed] != baseline[changed] and row[fixed] == baseline[fixed]
                        and row["actual_sha256"] != baseline["actual_sha256"],
                        "Change one application input at a time and demonstrate a different verdict.")
        self.report["application"] = dict(revision=revision, decisions=request["decisions"],
                                          request_sha256=receipt["request_sha256"],
                                          evidence_sha256=history.digest(history.serialize(receipt)))

    def search(self):
        c = self.cfg
        matches = self.run("search", self.index, "search", "--", c["query"])
        if "ontology" in c:
            snapshot, concept = c["ontology"]
            matches += self.run("ontology", self.index, "search", "--ontology", snapshot, "--", concept)
        require(self.walk.host.stage("reuse", self.unit, matches) is True, "Supply component matches to the coder.")

    def brief(self, work):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "brief"
            path.write_text(work["prompt"])
            self.run("brief", self.index, "brief", "--check", path)

    def test(self, red=False):
        paths = self.cfg["test_files"]
        require(paths and all((self.root / p).resolve() == self.root / p and not Path(p).is_absolute()
                              for p in paths), "Pin focused tests in this checkout.")
        pins = {p: history.digest((self.root / p).read_bytes()) for p in paths}
        require(not self.pins or self.pins == pins, "Restore the approved tests.")
        self.pins = pins
        getattr(self.walk.host, "pins", {}).update(pins)
        self.walk.authorize(self.unit, "test-first" if red else "focused")
        self.run("red" if red else "green", None, red=red)

    def commits(self, base, tip):
        require(history.git(self.root, "merge-base", base, tip).decode().strip() == base, "Restore the approved base.")
        self.run("commit checks", "commit-checks/scripts/check.py", "--range", base + ".." + tip)
        require(tip == self.head(), "Recheck changed candidate.")

    def finish(self, provisional):
        rich = self.unit is not None and "application" in self.cfg
        require(not (rich and provisional), "Use a committed candidate for application verification.")
        if not provisional:
            self.walk.authorize(self.unit, "tools")
            tip = self.head()
            planning = getattr(getattr(self.walk.host, "ctx", None), "planning", ".planning")
            if self.walk.roadmap and any((self.root / planning).glob(f"phases/{self.unit}-*/{self.unit}-DEDUP-CONTRACT.json")):
                require(self.cfg.get("dedup", "").startswith(self.unit + "-"), "Require this phase's dedup audit.")
            require(tip != self.base, "Supply the tested candidate.")
            if "dedup" in self.cfg:
                self.run("dedup", self.phase + "/scripts/phase_tool.py", "check", "--dedup", self.cfg["dedup"],
                         "--base", self.base, "--candidate", tip)
            else:
                self.report["duplicate leads"] = self.run("dedup search", self.index, "review", "--all")
            self.commits(self.base, tip)
            if rich:
                self.verify_application(tip)
        require(self.walk.host.stage("tools", self.unit, deepcopy(self.report)) is True, "Report tool choices.")
        if rich:
            require(self.head() == tip, "Recheck the application after a revision change.")


class _Progress:
    """Run one approved walk. Durable checkpoints and all workflow effects belong to the host."""

    def __init__(self, route, selection, host):
        self.sources = route, selection
        self.route, self.selection = deepcopy(self.sources)
        self.approved = history.serialize(self.sources)
        _verify_selection(self.selection)
        _verify_provider(self.selection["provider"])
        self.verify = self.selection["verification"]
        _progress_route(self.route, self.verify["capture"])
        self.expected_recovery = None if self.verify["capture"] else False
        self.host = host
        self.checks = None
        require(all(callable(getattr(host, name, None)) for name in
                    ("authorize", "state", "receipt", "reconcile", "work", "stage", "review")),
                "Supply the trusted supervisor operations.")
        self.project = at_checkout(Path(self.route["repo"]), self.route["branch"])
        self.phases = self.selection["phases"]
        self.roadmap = self.selection["scope"] == "roadmap"
        self.boundary = "admission"

    def current(self):
        require(history.serialize(self.sources) == self.approved, "Restore the authorized inputs.")
        at_checkout(Path(self.route["repo"]), self.route["branch"], self.project)

    def authorize(self, unit, stage, work=None):
        self.boundary = stage
        self.current()
        approved = (self.route, self.selection, unit, stage, work)
        args = deepcopy(approved)
        allowed = self.host.authorize(*args)
        self.current()
        if getattr(self, "auto", False):
            insist(allowed is True and history.serialize(args) == history.serialize(approved), "authority")
            return True
        require(allowed is True and history.serialize(args) == history.serialize(approved),
                f"Renew current authority for {stage}.")
        return True

    def state(self, *, repair=False):
        state = deepcopy(self.host.state())
        require(type(state) is dict and state.keys() == {"completed", "closed", "repair", "recovery"},
                "Restore the checkpoint fields.")
        done = state["completed"]
        require(type(done) is list and done == self.phases[:len(done)]
                and all(type(state[k]) is bool for k in ("closed", "repair", "recovery"))
                and (self.expected_recovery is None or state["recovery"] is self.expected_recovery)
                and not (state["recovery"] and state["repair"])
                and (repair is None or state["repair"] is repair)
                and (not state["closed"] or not self.roadmap and done == self.phases),
                "Reconcile the ordered workflow checkpoint.")
        for unit in self.phases:
            require(self.host.receipt(unit) is (unit in done), "Verify the current phase receipts.")
        require(self.host.receipt(None) is state["closed"], "Verify the close receipt.")
        require(history.serialize(self.host.state()) == history.serialize(state),
                "Reconcile the checkpoint changed during receipt verification.")
        self.current()
        if not state["recovery"]:
            self.expected_recovery = False
        return state

    def review(self, stage, unit):
        limits = self.route.get("milestone_budget")
        if not limits:
            return self.host.review(stage, unit)
        repo, state = Path(self.route["repo"]), Path(self.route["state"])
        with ledger(state, self.route["max_turns"], settling=True) as book:
            budget = book["budget"]
            attempts = book["attempts"]
            require(budget["limits"] == limits and limits["milestone"] == self.selection["milestone"]
                    and attempts and all(r["status"] not in INCONCLUSIVE and r["repo"] == str(repo)
                                         and r["branch"] == self.route["branch"] and r["project"] == self.project
                                         for r in attempts),
                    "Reconcile milestone authority before review.")
            if stage == "close-review" and "checkpoint" in budget:
                last = budget["checkpoint"]
                if (last["head"] == history.git(repo, "rev-parse", "HEAD").strip().decode()
                        and not history.git(repo, "status", "--porcelain")
                        and self.host.review_current(stage, unit) is True):
                    return last["result"]
            action = "recovery" if stage == "close-recovery" else "review"
            budget_balance(book, action)
            budget["actions"].append(action)
            budget.pop("checkpoint", None)
            save(state, book)
            ok = (self.host.stage(stage, unit, None) if action == "recovery" else self.host.review(stage, unit))
            if time.time() >= budget["start"] + limits["seconds"]:
                raise BudgetStop("Milestone budget expired.")
            if (stage == "close-review" and (ok is True or ok == "repair-evidence")
                    and not history.git(repo, "status", "--porcelain")):
                budget["checkpoint"] = dict(head=history.git(repo, "rev-parse", "HEAD").strip().decode(), result=ok)
                save(state, book)
            return ok

    def effect(self, unit, stage, evidence=None):
        if stage in ("gates", "affected-gates") and self.checks:
            self.checks.test()
        self.authorize(unit, stage)
        self.eligible(repair=None if stage == "affected-gates" else stage == "repair")
        # A review, repair or host checkpoint may have invalidated the original proof.
        proof = _measured_proof(*evidence) if evidence else getattr(self, "adopted", None)
        if stage in {"diff", "close-review", "close-recovery"}:
            ok = self.review(stage, unit)
        else:
            expected = proof if stage == "attest" else None
            supplied = deepcopy(expected)
            closing = self.checks and stage in ("local-close", "close")
            if closing:
                parent = self.checks.head()
            ok = self.host.stage(stage, unit, supplied)
            if closing and ok is True and (tip := self.checks.head()) != parent:
                self.checks.commits(parent, tip)
            require(supplied == expected, "Restore the verified completion proof.")
        self.current()
        if stage == "close-review" and "milestone_budget" in self.route and ok == "repair-evidence":
            self.eligible()
            return ok
        require(ok is True, f"Reconcile the {stage} checkpoint.")

        if stage == "close":
            accept = getattr(type(self.host), "accept_close", None)
            if callable(accept):
                accept(self.host)
        if stage in {"complete", "local-close"}:
            self.prefix.append(unit)
        saved = self.state(repair=None if stage in {"diff", "repair"} else False)
        require(saved["completed"] == self.prefix and saved["closed"] is (stage == "close"),
                "Verify the expected workflow receipt.")
        return saved

    def eligible(self, *, repair=False):
        state = self.state(repair=repair)
        require(state["completed"] == self.prefix and not state["closed"], "Reconcile changed eligibility.")
        return state

    def binding(self, unit):
        if self.roadmap:
            return "roadmap." + unit, "phase-" + unit.split(".")[0]
        return self.selection["milestone"], unit

    def worker(self, unit, stage):
        if not self.verify["capture"]:
            self.effect(unit, {"implementation": "ordinary", "repair": "repair"}[stage])
            return None
        self.boundary = stage
        work = deepcopy(self.host.work(unit, stage))
        purpose = "recovery" if stage == "recovery" else "implementation"
        require((work["milestone"], work["phase"]) == self.binding(unit) and work["purpose"] == purpose,
                "Restore the authorized measured unit.")
        validate(self.route, work)
        if self.checks:
            self.checks.brief(work)

        deadline = time.monotonic() + self.route["timeout"]

        def launch(action, request):
            def authorized(route, proposed):
                require(route == self.route and proposed == request, "Restore the authorized measured work.")
                self.authorize(unit, action, request)
                self.eligible(repair=stage == "repair")
                return True

            authorized(self.route, request)
            require(self.host.reconcile(unit) is True, "Reconcile the workflow before dispatch.")
            self.eligible(repair=stage == "repair")
            return drive(deepcopy(self.route), deepcopy(request), authorized, deadline=deadline,
                         requalify_for=work if action == "requalification" else None)

        before, _ = _runway(self.route, self.project, work)
        key = history.digest(history.serialize(work))
        # A previous process may already have recorded this exact refusal.
        previous = last_attempt(before)
        retry = ("max_startups" in self.route and previous["status"] == "refused"
                 and previous.get("drift") and previous["work_sha256"] == key)
        if not retry:
            try:
                result = launch(stage, work)
            except ConfigurationDrift as drift:
                if "max_startups" not in self.route:
                    raise
                if len(before) + 3 > self.route["max_startups"]:
                    raise ConfigurationDrift(f"{drift} Insufficient startups for requalification and work.") from None
                retry = True
        if retry:
            if any(r.get("requalifies") == key for r in before):
                raise ConfigurationDrift("Repeated configuration drift. Stop and stabilize the inventory.")
            check = dict(work, purpose="qualification", files=[], prompt="Reply ready without editing.")
            launch("requalification", check)
            before, _ = _runway(self.route, self.project, work)
            result = launch(stage, work)
        self.current()
        evidence = self.route, work, self.project, before, result
        _measured_proof(*evidence)
        if stage == "recovery":
            self.expected_recovery = None  # The verified gap can now be cleared by the host.
        self.eligible(repair=None if stage == "repair" else False)
        return evidence

    def notice(self, outcome, reason):
        try:
            self.host.qualification_status(outcome, reason)
        except Exception:
            raise QualificationBlocked("evidence") from None

    def automatic(self, unit, stage, prepare):
        try:
            return self.supervised(unit, stage, prepare)
        except Compatibility:
            self.notice("blocked", "evidence")
            raise
        except (QualificationBlocked, BudgetStop) as exc:
            reason = exc.reason if isinstance(exc, QualificationBlocked) else "capacity"
            self.notice("blocked", reason)
            raise QualificationBlocked(reason) from None
        except Blocked:
            # Preserve the outer workflow stage for a failed operation.
            if self.boundary in ("qualification", "requalification", "discovery"):
                self.notice("blocked", "evidence")
            raise
        except Exception:
            self.notice("blocked", "evidence")
            raise QualificationBlocked("evidence") from None

    def supervised(self, unit, stage, prepare):
        preview = deepcopy(self.host.preview_work(unit, stage))
        insist((preview["milestone"], preview["phase"]) == self.binding(unit)
               and preview["purpose"] == ("recovery" if stage == "recovery" else "implementation"), "authority")
        validate(self.route, preview)
        if self.checks:
            self.checks.brief(preview)
        deadline = time.monotonic() + self.route["timeout"]
        self.authorize(unit, "work-intent")
        self.authorize(unit, "discovery")
        self.eligible(repair=stage == "repair")
        with private_store(self.route, deadline) as store:
            with self.admit(unit, stage, preview, store, deadline=deadline) as attempt:
                bind = getattr(self.host, "prepare_authorized", None)
                if callable(bind):
                    bind(unit, attempt.row["reservation"])
                if prepare:
                    prepare()
                work = deepcopy(self.host.work(unit, stage))
                insist(history.serialize(work) == history.serialize(preview), "authority")
                require(self.host.reconcile(unit) is True, "Reconcile the workflow before dispatch.")

                def authorized(parent=None):
                    attempt.authorized = self.authorize(unit, stage, work)
                    self.eligible(repair=stage == "repair")
                    attempt.check()
                    if parent is not None and parent != Path(self.route["repo"]):
                        at_checkout(Path(self.route["repo"]), self.route["branch"], self.project, directory=parent)

                def submit(send_turn):
                    with store.lock(attempt.deadline):
                        current = attempt.record()
                        insist(current["generation"] == attempt.row["generation"]
                               and current["binding"] == attempt.binding
                               and matches_variant(current, attempt.row["configuration"], attempt.binding), "evidence")
                        attempt.confirm()
                        return send_turn()

                authorized()
                result = attempt.measured(work, authorized, dispatch=submit)
        evidence = self.route, work, self.project, attempt.before, result
        _measured_proof(*evidence)
        if stage == "recovery":
            self.expected_recovery = None  # Let the host clear its checkpoint after verifying the gap.
        self.eligible(repair=None if stage == "repair" else False)
        return evidence

    @contextmanager
    def admit(self, unit, stage, preview, store, *, deadline):
        expected = None
        performed = False
        for _ in range(3):
            attempt = Admission(self.route, self.project, preview, stage, deadline)
            attempt.authorized = self.authorize(unit, "discovery")
            with attempt.open(store):
                deadline = attempt.deadline
                with store.lock(deadline):
                    record = attempt.record()
                    key = attempt.row["work_sha256"]
                    previous = attempt.before
                    identity = (attempt.identity, attempt.binding, record["generation"])
                    insist(expected is None or expected == identity, "identity")
                    retry = next((r for r in reversed(previous) if r.get("work_sha256") == key and
                                  r.get("drift") and r["status"] == "refused"), None)
                    retried = any(r.get("requalifies") == key for r in previous)
                    invalid = record["binding"] != attempt.binding
                    if retry:
                        insist(retry.get("account") == store.combo and retry["route"] == attempt.row["route"],
                               "identity")
                        if retry["generation"] != record["generation"] or invalid:
                            retry = None  # A cleared generation needs ordinary qualification capacity.
                        else:
                            insist(retry.get("binding") == attempt.binding, "identity")
                    if invalid or not record["variants"]:
                        insist(not performed and not retry, "pending")
                        attempt.qualify(self, unit, record, False, None)
                        if invalid:
                            self.notice("invalidated", "binding")
                        expected = attempt.identity, attempt.binding, attempt.row["generation"]
                        performed = True
                        self.notice("performed", "binding" if invalid else
                                    "cleared" if record["generation"] > 1 else "first-use")
                        continue
                    expected = identity
                    if retry and not retried and not matches_variant(record, retry["configuration"], attempt.binding):
                        insist("max_startups" in self.route, "inventory")
                        attempt.qualify(self, unit, record, True, retry["configuration"])
                        performed = True
                        self.notice("performed", "inventory")
                        continue
                    attempt.thread(preview, False, record["generation"])
                    inventory = attempt.row["configuration"]
                    if not matches_variant(record, inventory, attempt.binding):
                        insist(not retried and not performed and retry is None, "inventory")
                        attempt.row.update(drift=[k for k in inventory if inventory[k] != record["variants"][-1][k]],
                                           binding=attempt.binding)
                        attempt.refuse()
                        self.notice("invalidated", "inventory")
                        insist("max_startups" in self.route and len(previous) + 3 <= self.route["max_startups"],
                               "capacity")
                        continue
                if not performed:
                    self.notice("reused", "match")
                yield attempt
                return
        raise QualificationBlocked("inventory")

    def project_checks(self, unit, provisional=False):
        config = getattr(self.host, "checks", None)
        root = Path(self.route["repo"])
        require(config or not provisional and not any((root / p).exists() for p in (
            ".devtools/gnd-adoption.json", ".devtools/governed-completion.json",
            ".devtools/components_index.settings.json", ".devtools/components/COMPONENTS.md", "docs/components/COMPONENTS.md")),
            "Supply project checks before development.")
        selected = config.get(unit, config) if config else None
        require(not provisional or not selected or "application" not in selected,
                "Use ordinary development for application verification.")
        return Checks(self, unit, selected) if config else None

    def phase(self, unit, *, first, provisional=False):
        self.checks = self.project_checks(unit, provisional)

        def prepare(reuse=False):
            if first and not self.roadmap and not provisional:
                self.effect(None, "plan")
            for stage in ("prepare", "ready"):
                self.effect(unit, stage)
            if self.checks and not reuse and action == "implementation":
                self.checks.test(red=True)

        action = "recovery" if self.state()["recovery"] else "implementation"
        resume = getattr(type(self.host), "adopt_implementation", None)
        self.adopted = (resume(self.host, unit, prepare, self.binding(unit)) if self.auto and self.checks and not provisional
                        and action == "implementation" and callable(resume) else None)
        if self.adopted:
            self.checks.report["reuse"] = "measured draft, checked brief and red test"
            evidence = None
        else:
            if self.checks:
                self.checks.search()
            if self.auto:
                evidence = self.automatic(unit, action, prepare)
            else:
                prepare()
                evidence = self.worker(unit, action)
        self.effect(unit, "gates")
        if provisional:
            self.checks.finish(True)
            return _measured_proof(*evidence)
        if self.verify["review"] and self.effect(unit, "diff")["repair"]:
            evidence = self.automatic(unit, "repair", None) if self.auto else self.worker(unit, "repair")
            self.effect(unit, "affected-gates")

        if self.verify["refactoring"]:
            self.effect(unit, "refactoring")
        if self.roadmap:
            self.effect(unit, "regression")
            if self.checks:
                self.checks.finish(False)
        if self.verify["native"]:
            self.effect(unit, "attest", evidence)
        for stage in (("local-close",) if self.roadmap else ("record", "commit", "complete")):
            if stage == "complete" and self.checks:
                self.checks.finish(False)
            self.effect(unit, stage, evidence)
        self.expected_recovery = False

    def run(self, *, provisional=None):
        self.authorize(None, "admission")
        pending = False
        self.auto = self.verify["capture"]
        if self.verify["capture"] and (Path(self.route["state"]) / "controller.lock").exists():
            with ledger(Path(self.route["state"]), self.route["max_turns"], settling=True) as book:
                self.auto = book["version"] == 2
                pending = self.auto and any(r["status"] in INCONCLUSIVE for r in book["attempts"])
                limits = self.route.get("milestone_budget")
                require(book.get("budget", {}).get("limits") == limits
                        and (not limits or limits["milestone"] == self.selection["milestone"]),
                        "Restore the original milestone budget.")
        checkpoint = self.state()
        self.prefix = checkpoint["completed"]
        self.expected_recovery = checkpoint["recovery"]
        direct = self.selection["scope"] == "direct"
        target = self.selection["phase"]
        require(not checkpoint["recovery"] or self.prefix != self.phases and target not in self.prefix,
                "Reconcile recovery at the completed boundary.")
        if provisional is not None:
            require(not checkpoint["closed"] and self.phases[len(self.prefix):][:1] == [provisional],
                    "No provisional work pending.")
        if checkpoint["closed"] or target in self.prefix:
            if target is None:
                self.boundary = "close-reconciliation"
            require(self.host.reconcile(target) is True, "Reconcile the completed workflow boundary.")
            require(self.state() == checkpoint, "Verify the reconciled completion receipt.")
            return
        if pending:
            self.notice("blocked", "pending")
            raise QualificationBlocked("pending")
        remaining = self.phases[len(self.prefix):]
        if direct:
            require(remaining[:1] == [target], "Complete the named phase prerequisites.")
            remaining = [target]
        for index, unit in enumerate(remaining):
            self.authorize(unit, "admission")
            require(self.host.reconcile(unit) is True, "Reconcile the pending workflow effects.")
            pending = self.eligible()
            if self.verify["capture"] and not self.auto:
                milestone, phase = self.binding(unit)
                _runway(self.route, self.project, dict(milestone=milestone, phase=phase,
                                                       purpose="recovery" if pending["recovery"] else "implementation"))
            if provisional is not None:
                require(unit == provisional and self.verify["capture"] and not pending["recovery"],
                        "Restore the provisional unit.")
                return self.phase(unit, first=index == 0, provisional=True)
            self.phase(unit, first=index == 0)
        if not self.roadmap and not direct:
            self.boundary = "close-reconciliation"
            require(self.host.reconcile(None) is True, "Reconcile the close checkpoint.")
            self.eligible()
            if not remaining:
                self.checks = self.project_checks(None)
                self.effect(None, "plan")
            self.effect(None, "exit-gates")
            while self.effect(None, "close-review") == "repair-evidence":
                self.effect(None, "close-recovery")
                self.effect(None, "exit-gates")
            for stage in ("sweep", "close-ruling", "close-record", "close"):
                self.effect(None, stage)


def advance(route, selection, supervisor):
    """Advance one selected workflow under fresh authority in the supervisor's process."""
    walk = None
    try:
        walk = _Progress(route, selection, supervisor)
        walk.run()
        return dict(status="completed")
    except BudgetStop:
        raise Blocked(f"Milestone budget exhausted at {walk.boundary}. Escalate unresolved blockers.") from None
    except (ConfigurationDrift, QualificationBlocked, FeatureRestriction):
        raise
    except Compatibility as problem:
        raise Blocked(REASONS[problem.reason]) from None
    except Exception:
        stage = walk.boundary if walk else "admission"
        raise Blocked(f"Progress pending at {stage}. Reconcile the checkpoint and current authority.") from None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    inspect = parser.add_subparsers(dest="command", required=True).add_parser("inspect")
    inspect.add_argument("--repo", required=True, type=Path)
    inspect.add_argument("--client", required=True)
    inspect.add_argument("--executable", type=Path)
    args = parser.parse_args(argv)
    if args.client != "codex":
        print("Select the supported Codex client.", file=sys.stderr)
    elif fresh_owner(args.repo.resolve()) != args.repo.resolve():
        print("Select a Git checkout root.", file=sys.stderr)
    elif Path.cwd().resolve() != args.repo.resolve():
        print("Checkout mismatch. Change directory to the target checkout root.", file=sys.stderr)
    else:
        if args.executable is None:
            print("Codex checkout available. CLI unchecked. Use --executable PATH to check the protocol. Qualification pending.")
            return 0
        try:
            _, _, version = probe_codex(args.executable, deadline=time.monotonic() + 10)
        except Compatibility as problem:
            print(problem, file=sys.stderr)
            return 1
        print(f"Codex CLI {version} protocol checked. Account, effective features, native header and usage unverified. Qualification pending.")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
