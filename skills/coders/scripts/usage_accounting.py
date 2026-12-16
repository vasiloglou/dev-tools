#!/usr/bin/env python3
"""Recover bounded project token observations from authorized local traces."""

import argparse
from collections import Counter, defaultdict
from datetime import date, datetime, timezone
from decimal import Decimal, localcontext
from functools import lru_cache
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
import tempfile

HARNESSES = ("codex", "claude")
BUCKETS = ("fresh_input", "cache_read", "cache_write", "output", "reasoning_output")
WRITERS = {"codex": "0.174.0-alpha.17", "claude": "2.1.334"}
SHA = re.compile(r"[0-9a-f]{64}")
MODEL = re.compile(
    r"(?:(?:openai/)?(?:gpt-[0-9][A-Za-z0-9_.-]{0,91}|o[1-9](?:-[A-Za-z0-9_.-]{1,90})?|"
    r"codex-(?:auto-review|mini)(?:-[A-Za-z0-9.]{1,20})*)|"
    r"(?:anthropic/|(?:us|eu|apac|global)\.anthropic\.)?"
    r"claude-(?:[0-9]|(?:opus|sonnet|haiku|fable)-[0-9])[A-Za-z0-9_.-]{0,80}"
    r"(?::[0-9]+|@[0-9]{8})?)"
)


def serialize(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def digest(value):
    if isinstance(value, str):
        value = value.encode()
    return sha256(value).hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], stderr=subprocess.DEVNULL)


def worktree_roots(repo):
    raw = git(repo, "worktree", "list", "--porcelain", "-z")
    return {
        Path(os.fsdecode(item[9:])).resolve()
        for item in raw.split(b"\0") if item.startswith(b"worktree ")
    }


def project_identity(worktree):
    common = git(worktree, "rev-parse", "--path-format=absolute", "--git-common-dir").decode().strip()
    return digest(str(Path(common).resolve()))


def historical_map(repo, path):
    if path is None:
        return {}
    mappings = defaultdict(set)
    rows = json.loads(path.read_bytes())
    if not isinstance(rows, list):
        raise ValueError("expected a historical mapping list")
    for row in rows:
        cwd, commit, checksum = row["cwd"], row["commit"], row["sha256"]
        if (not Path(cwd).is_absolute() or not re.fullmatch(r"[0-9a-f]{40,64}", commit)
                or not SHA.fullmatch(checksum)):
            raise ValueError("historical mapping requires an absolute cwd, commit and source digest")
        try:
            git(repo, "merge-base", "--is-ancestor", commit, "HEAD")
        except subprocess.CalledProcessError as error:
            raise ValueError("historical mapping commit is outside this checkout's history") from error
        mappings[Path(cwd).resolve()].add(checksum)
    return mappings


@lru_cache(maxsize=512)
def git_owner(folder):
    try:
        return Path(os.fsdecode(git(folder, "rev-parse", "--show-toplevel")).strip()).resolve()
    except (OSError, subprocess.CalledProcessError):
        return None


def scope(cwd, roots, mappings, checksum=None):
    if not isinstance(cwd, str) or not Path(cwd).is_absolute():
        return None
    try:
        recorded = Path(cwd).resolve()
    except (OSError, RuntimeError):
        return None
    if any(recorded.is_relative_to(root) for root in roots) and git_owner(recorded) in roots:
        return "worktree"
    if recorded in mappings and (checksum is None or checksum in mappings[recorded]):
        return "historical_file"
    return None


def unresolved_local_scope(cwd, roots):
    if not isinstance(cwd, str) or not Path(cwd).is_absolute():
        return False
    path = Path(os.path.normpath(cwd))
    return not path.exists() and any(path.is_relative_to(root) for root in roots)


def source_paths(harness, root, roots, mappings):
    if root is None:
        return []
    root = root.expanduser().resolve()
    if harness == "codex":
        paths = [*root.glob("sessions/*/*/*/rollout-*.jsonl"),
                 *root.glob("archived_sessions/rollout-*.jsonl")]
    else:
        folders = {re.sub(r"[^A-Za-z0-9-]", "-", str(path)) for path in roots | mappings.keys()}
        projects = root / "projects"
        candidates = [folder for folder in projects.glob("*")
                      if any(folder.name == name or folder.name.startswith(name + "-") for name in folders)]
        paths = [child for folder in candidates for pattern in ("*.jsonl", "*/subagents/*.jsonl")
                 for child in folder.glob(pattern)]
    return sorted({path for path in paths if path.resolve() == path and path.is_file()})


def decode(raw):
    value = json.loads(raw)
    if not isinstance(value, dict):
        raise ValueError("trace row must be an object")
    return value


def wanted_time(value, start, end):
    if not isinstance(value, str):
        return None
    try:
        instant = datetime.fromisoformat(value)
    except ValueError:
        return None
    if instant.tzinfo is None:
        return None
    utc = instant.astimezone(timezone.utc)
    return utc.isoformat() if start <= utc.date() < end else None


def counter(usage, key):
    value = usage.get(key)
    if value is not None and (type(value) is not int or value < 0):
        raise ValueError("invalid usage counter")
    return value


def codex_observation(payload, metadata, issues, *, partial=False):
    if not isinstance(metadata.get("cli_version"), str) or not VERSION.fullmatch(metadata["cli_version"]) or metadata.get("model_provider") != "openai":
        issues["unsupported_source"] += 1
        return None
    response_id, usage = payload.get("response_id"), payload.get("usage")
    if not isinstance(response_id, str) or not response_id or not isinstance(usage, dict):
        issues["unavailable_usage"] += 1
        return None
    input_tokens, cached, write, output, reasoning = (
        counter(usage, field) for field in ("input_tokens", "cached_input_tokens",
                                             "cache_write_input_tokens", "output_tokens",
                                             "reasoning_output_tokens")
    )
    if write not in (None, 0):
        issues["unsupported_cache_write"] += 1
        return None
    if input_tokens is None or cached is None or output is None:
        if not partial or all(n is None for n in (input_tokens, cached, write, output, reasoning)):
            issues["unavailable_usage"] += 1
            return None
    if (cached is not None and input_tokens is not None and cached > input_tokens
            or reasoning is not None and output is not None and reasoning > output):
        raise ValueError("invalid inclusive usage")
    return (response_id, payload.get("thread_id") or metadata.get("id"), payload.get("model"),
            "sampling_or_configured", "openai",
            (input_tokens - cached if input_tokens is not None and cached is not None else None,
             cached, write, output, reasoning))


def claude_observation(row, issues):
    if not isinstance(row.get("version"), str) or not VERSION.fullmatch(row["version"]):
        issues["unsupported_source"] += 1
        return None
    message = row.get("message")
    if not isinstance(message, dict) or not isinstance(message.get("usage"), dict):
        issues["unavailable_usage"] += 1
        return None
    request, message_id = row.get("requestId"), message.get("id")
    if not all(isinstance(part, str) and part for part in (request, message_id)):
        issues["unavailable_usage"] += 1
        return None
    amounts = tuple(counter(message["usage"], field) for field in
                    ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
    if all(value is None for value in amounts):
        issues["unavailable_usage"] += 1
        return None
    return (json.dumps([request, message_id]), row.get("sessionId"), message.get("model"),
            "transcript_model", None, (*amounts, None, None))


def normalized(harness, observation, at, basis):
    identity, session, model, model_basis, provider, amounts = observation
    if not isinstance(model, str) or not model or model in {"synthetic", "<synthetic>"}:
        model = None
    elif not MODEL.fullmatch(model):
        model = "alias-" + digest(model)[:24]
        model_basis = "pseudonymous_alias"
    return {
        "id": digest(harness + ":" + identity), "harness": harness,
        "source_version": WRITERS[harness], "timestamp": at,
        "session": digest(harness + ":" + session) if isinstance(session, str) and session else None,
        "model": model, "model_basis": model_basis if model else "unknown", "provider": provider,
        "role": "unknown", "phase": None, "scope": "project", "scope_basis": basis,
        "usage_basis": "partial" if any(amount is None for amount in amounts[:4]) else "observed",
        "tokens": dict(zip(BUCKETS, amounts)),
    }


def read_file(harness, path, roots, mappings, start, end, issues, *, window_fingerprint=False,
              native_session=None, native_turn=None, partial=False):
    observations = []
    metadata = {}
    try:
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), "rb") as stream:
            first = stream.readline()
            if harness == "codex":
                header = decode(first)
                candidate = header.get("payload")
                if header.get("type") != "session_meta" or not isinstance(candidate, dict):
                    issues["unusable_header"] += 1
                    return None, observations
                metadata = candidate
                if native_session is not None and metadata.get("id") != native_session:
                    issues["unconfirmed_child"] += 1
                    return None, observations
                if not scope(metadata.get("cwd"), roots, mappings):
                    if native_session is not None:
                        issues["unconfirmed_child"] += 1
                    if unresolved_local_scope(metadata.get("cwd"), roots):
                        issues["unresolved_scope_files"] += 1
                    return None, observations
            if harness == "claude":
                prefix = [first]
                for line in stream:
                    try:
                        candidate = decode(prefix[-1]).get("cwd")
                    except (ValueError, UnicodeError):
                        candidate = None
                    if candidate:
                        if not (scope(candidate, roots, mappings) or unresolved_local_scope(candidate, roots)):
                            if native_session is not None:
                                issues["unconfirmed_child"] += 1
                            return None, observations
                        prefix.append(line)
                        break
                    prefix.append(line)
                raw = b"".join(prefix) + stream.read()
            else:
                raw = first + stream.read()
    except (OSError, ValueError):
        issues["unreadable_or_malformed_source"] += 1
        return None, observations
    checksum = digest(raw)
    # Keep the full file digest for historical mappings. Backfill fingerprints
    # only the project rows in its window and the Codex session metadata.
    bounded = sha256(first if harness == "codex" else b"") if window_fingerprint else None
    matched_activity = False
    other_turn = False
    had_snapshot = had_native = False
    codex_basis = scope(metadata.get("cwd"), roots, mappings, checksum)
    if harness == "codex" and codex_basis is None:
        return None, observations
    for line in raw.splitlines():
        try:
            row = decode(line)
        except (ValueError, UnicodeError):
            issues["malformed_rows"] += 1
            continue
        at = wanted_time(row.get("timestamp"), start, end)
        if not at:
            continue
        if harness == "codex":
            basis = codex_basis
            payload = row.get("payload")
            if not isinstance(payload, dict):
                continue
            had_snapshot |= row.get("type") == "event_msg" and payload.get("type") == "token_count"
            relevant = row.get("type") == "token_usage_record"
            had_native |= relevant
        else:
            basis = scope(row.get("cwd"), roots, mappings, checksum)
            relevant = row.get("type") == "assistant"
        turn = None
        if harness == "codex" and relevant:
            turn = payload.get("root_turn_id") or payload.get("turn_id")
        if native_session is not None:
            if not relevant:
                continue
            session = (payload.get("thread_id", metadata["id"]) if harness == "codex"
                       else row.get("sessionId"))
            if session != native_session or not basis:
                issues["unconfirmed_child"] += 1
                return None, []
            # One rollout can contain several turns of the same session.
            if native_turn is not None and (not isinstance(turn, str) or
                                            digest(harness + ":" + turn) != native_turn):
                other_turn = True
                continue
        if not basis:
            if harness == "claude" and unresolved_local_scope(row.get("cwd"), roots):
                issues["unresolved_scope_rows"] += 1
            continue
        matched_activity = True
        if bounded is not None:
            bounded.update(line + b"\n")
        if not relevant:
            continue
        try:
            observation = (codex_observation(payload, metadata, issues, partial=partial) if harness == "codex"
                           else claude_observation(row, issues))
        except ValueError:
            issues["invalid_usage"] += 1
            continue
        if observation:
            item = normalized(harness, observation, at, basis)
            if harness == "claude":
                item["source_version"] = row["version"]
            if harness == "codex":
                item["source_version"] = metadata["cli_version"]
                if partial and item["tokens"]["cache_read"] is None and payload["usage"].get("input_tokens") is not None:
                    item["inclusive_input"] = payload["usage"]["input_tokens"]
                if isinstance(turn, str) and turn:
                    item["turn"] = digest(harness + ":" + turn)
            observations.append(item)
    if other_turn and not matched_activity:
        issues["unconfirmed_child"] += 1
    if had_snapshot and not had_native:
        issues["snapshot_only"] += 1
    fingerprint = checksum if bounded is None else bounded.hexdigest()
    return fingerprint if matched_activity else None, observations


def review_patterns():
    for label, pattern in (
        ("milestone", ".planning/milestones/*/notes/reviews/*/run.json"),
        ("pull_request", ".planning/reviews/pr-*/run.json"),
    ):
        yield label, pattern


def review_inventory(repo):
    inventory = {basis: {place: {tool: Counter() for tool in (*HARNESSES, "unknown")}
                         for place, _ in review_patterns()} for basis in ("tracked", "local_only")}
    tracked = {os.fsdecode(name) for name in
               git(repo, "ls-tree", "-r", "-z", "--name-only", "HEAD", "--", ".planning").split(b"\0")}
    for place, pattern in review_patterns():
        tracked_here = {name for name in tracked if PurePosixPath(name).match(pattern)}
        local_here = {path.relative_to(repo).as_posix() for path in repo.glob(pattern)
                      if path.is_file() and path.resolve() == path}
        for name in sorted(tracked_here | local_here):
            basis = "tracked" if name in tracked_here else "local_only"
            try:
                raw = git(repo, "show", f"HEAD:{name}") if basis == "tracked" else (repo / name).read_bytes()
                data = decode(raw)
            except (ValueError, OSError, subprocess.CalledProcessError):
                inventory[basis][place]["unknown"]["unreadable"] += 1
                continue
            tool = data.get("reviewer")
            counts = inventory[basis][place][tool if tool in HARNESSES else "unknown"]
            state = data.get("state")
            counts[{"done": "completed", "failed": "failed"}.get(state, "other")] += 1
            argv = data.get("argv")
            if isinstance(argv, list) and "--ephemeral" in argv:
                counts["ephemeral"] += 1
    inventory["usage_join_status"] = "not_attempted"
    return inventory


def equivalent(first, second):
    keys = ("harness", "provider", "model", "model_basis", "tokens")
    return all(first[key] == second[key] for key in keys)


def select_evidence(files, issues):
    selected, conflicts = {}, set()
    for event in sorted(files, key=lambda row: (row["id"], row["timestamp"], serialize(row))):
        identity = event["id"]
        prior = selected.setdefault(identity, event)
        if prior is event:
            continue
        if not equivalent(prior, event):
            conflicts.add(identity)
        else:
            issues["duplicate_rows"] += 1
    issues["conflicting_identity"] += len(conflicts)
    return [event for key, event in selected.items() if key not in conflicts]


def summarize(events):
    return {bucket: {
        "known": sum(row["tokens"][bucket] or 0 for row in events),
        "unknown_rows": sum(row["tokens"][bucket] is None for row in events),
    } for bucket in BUCKETS}


def read_capture_state(path):
    path = path.expanduser().absolute()
    if path.is_symlink() or path.parent.resolve() != path.parent:
        raise ValueError("usage journal must not use a symbolic link")
    try:
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), "rb") as source:
            if os.fstat(source.fileno()).st_mode & 0o077:
                raise ValueError("usage journal must be private")
            state = decode(source.read())
    except FileNotFoundError:
        return {"version": 1, "worktrees": {}, "runs": []}
    if state.get("version") != 1 or not isinstance(state.get("worktrees"), dict) or not isinstance(state.get("runs"), list):
        raise ValueError("unsupported usage journal")
    return state


def private_directory(path):
    info = path.lstat()
    if (not path.is_absolute() or path.resolve() != path or not stat.S_ISDIR(info.st_mode)
            or info.st_uid != os.getuid() or info.st_mode & 0o077):
        raise ValueError("expected an owner-private directory")


def private_regular(info):
    if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid()
            or info.st_nlink != 1 or info.st_mode & 0o077):
        raise ValueError("expected an unaliased owner-private file")


def private_object(path):
    private_directory(path.parent)
    private_regular(path.lstat())
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW), "rb") as stream:
        private_regular(os.fstat(stream.fileno()))
        return decode(stream.read())


def delegated_time(value):
    at = wanted_time(value, date.min, date.max)
    if at is None:
        raise ValueError("expected a dated delegated event")
    return at


def read_delegated(path, *, create=False):
    private_directory(path.parent)
    try:
        state = private_object(path)
    except FileNotFoundError:
        if create:
            return dict(version=2, kind="delegated", scopes=[], attempts=[], issues=[])
        raise
    shape(state, ("version", "kind", "scopes", "attempts", "issues"))
    if (type(state["version"]) is not int or state["version"] != 2 or state["kind"] != "delegated"
            or not all(isinstance(state[key], list) for key in ("scopes", "attempts", "issues"))):
        raise ValueError("unsupported delegated journal")
    validate_delegated(state)
    if any(s["journal"] != digest(str(path)) for s in state["scopes"]):
        raise ValueError("delegated journal path differs from its binding")
    return state


def resolve_capture_bindings(captured, issues):
    bindings = defaultdict(set)
    for row in captured:
        bindings[row["id"]].add((row["milestone"], row["phase"], row["role"]))
    conflicted = {identity for identity, scopes in bindings.items() if len(scopes) > 1}
    if conflicted:
        issues["conflicting_binding"] += len(conflicted)
    return [
        {**row, "milestone": None, "phase": None, "role": "unknown", "scope": "project",
         "scope_basis": "conflicting_binding", "run": None}
        if row["id"] in conflicted else row
        for row in captured
    ]


def merge_capture(journal, repo, roots, observations, start, end, issues, *, state=None):
    if state is None:
        state = read_capture_state(journal)
    authorized = {digest(str(root)) for root in roots}
    project = project_identity(repo)
    dated = [
        run for run in state["runs"]
        if wanted_time(run["started"], start, end)
        or any(wanted_time(row["timestamp"], start, end) for row in run["observations"])
    ]
    runs = [run for run in dated if run.get("project") == project
            or (run.get("project") is None and run["worktree"] in authorized)]
    retired = sum(run["worktree"] not in authorized for run in runs)
    captured = [row for run in runs for row in run["observations"]
                if wanted_time(row["timestamp"], start, end)]
    summaries = defaultdict(list)
    for run in runs:
        if run["summary"] and run["session"] and any(
            wanted_time(row["timestamp"], start, end) for row in run["observations"]
        ):
            summaries[run["harness"], run["session"]].append((run["started"], run["ended"]))
    captured = resolve_capture_bindings(captured, issues)
    by_id = {row["id"]: row for row in captured}
    selection = []
    for row in observations:
        overlap = by_id.get(row["id"])
        intervals = summaries.get((row["harness"], row["session"]), ())
        covered = any(begin <= row["timestamp"] <= end for begin, end in intervals)
        if covered or overlap and equivalent(row, overlap):
            issues["overlap_suppressed"] += 1
        else:
            selection.append(row)
    selection.extend(captured)
    statuses = Counter(run["status"] for run in runs)
    missing = sum(run["measurement"] == "unavailable" for run in runs)
    reasons = Counter()
    for run in runs:
        reasons.update(run.get("issues", {}))
    for event in state.get("orphan_events", []):
        if wanted_time(event["timestamp"], start, end) and (event.get("project") == project
                or event.get("project") is None and event["worktree"] in authorized):
            reasons[event["reason"]] += 1
    return selection, {"statuses": dict(statuses), "unavailable": missing,
                       "retired_worktree_runs": retired, "issues": dict(reasons)}


SUMMARY_FIELDS = ("input_tokens", "cached_input_tokens", "cache_write_input_tokens",
                  "output_tokens", "reasoning_output_tokens")
GAPS = {"missing", "pending", "interrupted", "failed", "unsupported", "unbound",
        "conflicting_identity", "conflicting_binding", "conflicting_summary", "unknown_counters"}


def summary_tokens(harness, amounts):
    shape(amounts, (), SUMMARY_FIELDS)
    if not amounts or any(type(n) is not int or n < 0 for n in amounts.values()):
        raise ValueError("invalid delegated summary counters")
    inclusive, read, write, output, reasoning = (amounts.get(key) for key in SUMMARY_FIELDS)
    if reasoning is not None and output is not None and reasoning > output:
        raise ValueError("invalid inclusive output")
    result = dict(zip(BUCKETS, (inclusive, read, write, output, reasoning)))
    if harness == "codex":
        if inclusive is not None and read is not None and read > inclusive:
            raise ValueError("invalid inclusive input")
        result["inclusive_input"] = inclusive
        result["fresh_input"] = inclusive - read if inclusive is not None and read is not None else None
    return {key: n for key, n in result.items() if n is not None}


def validate_delegated(state):
    scopes = {}
    for s in state["scopes"]:
        shape(s, ("project", "worktree", "harness", "milestone", "phase", "activation",
                  "root", "driver", "source", "journal", "id", "turn", "close"))
        if (s["id"] in scopes or s["harness"] not in HARNESSES or not LABEL.fullmatch(s["milestone"])
                or not PHASE.fullmatch(s["phase"]) or not all(SHA.fullmatch(s[k]) for k in
                    ("project", "worktree", "id", "source", "journal", "root"))
                or any(s[k] is not None and not SHA.fullmatch(s[k]) for k in ("driver", "turn"))):
            raise ValueError("invalid private delegated binding")
        delegated_time(s["activation"])
        scopes[s["id"]] = s
        close = s["close"]
        if close is not None:
            shape(close, ("at", "expected", "summaries"))
            delegated_time(close["at"])
            members = close["expected"]
            if (not isinstance(members, list) or not members or len(set(members)) != len(members)
                    or not all(SHA.fullmatch(key) for key in members) or not isinstance(close["summaries"], list)):
                raise ValueError("invalid private launch inventory")
            for item in close["summaries"]:
                shape(item, ("covers", "amounts"))
                covers = item["covers"]
                if (not isinstance(covers, list) or not covers or len(set(covers)) != len(covers)
                        or not set(covers) <= set(members)):
                    raise ValueError("invalid private summary membership")
                summary_tokens(s["harness"], item["amounts"])
    seen = set()
    for a in state["attempts"]:
        shape(a, ("scope", "id", "parent", "started", "ended", "status", "observations", "issues"), ("end_event",))
        s = scopes[a["scope"]]
        pair = (a["scope"], a["id"])
        if (pair in seen or not SHA.fullmatch(a["id"]) or not SHA.fullmatch(a["parent"])
                or a["id"] == s["root"] or a["status"] not in
                ("pending", "measured", "missing", "failed", "interrupted", "unsupported")):
            raise ValueError("invalid private delegated attempt")
        seen.add(pair)
        started = delegated_time(a["started"])
        if ((a["status"] == "pending") != (a["ended"] is None)
                or a["ended"] is not None and delegated_time(a["ended"]) < started):
            raise ValueError("invalid delegated lifecycle")
        count_map(a["issues"], SNAPSHOT_ISSUES | CAPTURE_ISSUES)
        if not isinstance(a["observations"], list):
            raise ValueError("invalid private delegated observations")
        for row in a["observations"]:
            validate_observations([row], date.min, date.max, native=True)
            if (row["run"] != digest(s["id"] + a["id"]) or row["session"] != a["id"]
                    or row["role"] != "subagent" or row["scope_basis"] != "explicit_binding"
                    or any(row[k] != s[k] for k in ("harness", "milestone", "phase"))
                    or s["harness"] == "codex" and (not s["turn"] or row.get("turn") != s["turn"])):
                raise ValueError("invalid private delegated observation binding")
    for item in state["issues"]:
        shape(item, ("scope", "at", "reason"))
        if item["scope"] not in scopes or item["reason"] != "unbound":
            raise ValueError("invalid delegated issue")
        delegated_time(item["at"])


def delegated_model(row):
    model = row["model"]
    if model is None or re.fullmatch(
            r"""(?:
                (?:openai/)?(?:
                    gpt-(?:4o|[0-9]{1,2}(?:\.[0-9]{1,2})?)
                    (?:-(?:mini|nano|pro|turbo|codex(?:-(?:mini|max))?))?
                    |o[1-9](?:-(?:mini|pro|preview))?
                    |codex-mini-latest
                )(?:-20[0-9]{2}-[0-9]{2}-[0-9]{2})?
                |(?:anthropic/|(?:us|eu|apac|global)\.anthropic\.)?claude-(?:
                    (?:opus|sonnet|haiku|fable)-[0-9]{1,2}(?:-[0-9]{1,2})?
                    |[0-9]{1,2}(?:-[0-9]{1,2})?-(?:opus|sonnet|haiku)
                )(?:-latest|[-@]20[0-9]{6})?(?:-v[0-9]:[0-9])?
                |alias-[0-9a-f]{24}
            )""", model, re.VERBOSE):
        return row
    return {**row, "model": "alias-" + digest(model)[:24], "model_basis": "pseudonymous_alias"}


def reconcile_native(rows, issues):
    groups = defaultdict(list)
    for row in rows:
        groups[row["id"]].append(row)
    selected, rejected = [], {}
    for key, candidates in sorted(groups.items()):
        first = candidates[0]
        bound = [r for r in candidates if r.get("run") or r["scope_basis"] == "conflicting_binding"]
        if any(not equivalent(first, r) or first.get("inclusive_input") != r.get("inclusive_input") for r in candidates):
            reason = "conflicting_identity"
        elif (any(r["scope_basis"] == "conflicting_binding" for r in bound)
              or len({r["session"] for r in candidates if r["session"]}) > 1
              or len({(r.get("run"), r["role"], r.get("milestone"), r["phase"]) for r in bound}) > 1):
            reason = "conflicting_binding"
            selected.append({**first, "role": "unknown", "scope": "project", "milestone": None,
                             "phase": None, "run": None, "scope_basis": reason})
        else:
            selected.append(min(bound or candidates, key=lambda r: (r["timestamp"], serialize(r))))
            if len(candidates) > 1:
                issues["duplicate_rows"] += len(candidates) - 1
            continue
        issues[reason] += 1
        rejected[key] = reason
    return selected, rejected


def native_amount(row, bucket):
    tokens = row["tokens"]
    if bucket == "inclusive_input":
        if "inclusive_input" in row:
            return row["inclusive_input"]
        if row["harness"] != "codex" or tokens["fresh_input"] is None or tokens["cache_read"] is None:
            return None
        return tokens["fresh_input"] + tokens["cache_read"]
    return tokens[bucket]


def has_trace_gaps(problems):
    return any(count for issue, count in problems.items() if issue not in ("duplicate_rows", "overlap_suppressed"))


def merge_delegated(state, observations, *, project, start, end, driver_state=None, driver_source=None, issues=None):
    issues = Counter() if issues is None else issues
    scopes = {s["id"]: s for s in state["scopes"] if s["project"] == project}
    if not scopes and state["scopes"]:
        raise ValueError("delegated journal belongs to another project")
    attempts = defaultdict(dict)
    for a in state["attempts"]:
        if a["scope"] in scopes:
            attempts[a["scope"]][a["id"]] = a
    if driver_source and scopes and not any(s["source"] == driver_source for s in scopes.values()):
        raise ValueError("independent journal differs from delegated scope")
    drivers = {r["id"]: r for r in (driver_state or {}).get("runs", [])}
    candidates = list(observations)
    families = {}
    for key, s in scopes.items():
        local = attempts[key]
        family = {}
        for identity, a in local.items():
            ancestor, seen = a["parent"], {identity}
            while ancestor != s["root"] and ancestor in local and ancestor not in seen:
                seen.add(ancestor)
                ancestor = local[ancestor]["parent"]
            bound = ancestor == s["root"]
            family[identity] = (a["started"], a["status"] if bound else "unbound",
                                a["observations"] if bound else [], a["ended"], a["issues"])
            if bound:
                candidates.extend(r for r in a["observations"] if wanted_time(r["timestamp"], start, end))
        run = drivers.get(s["driver"])
        if run and s["source"] == driver_source and run["role"] == "implementation" and all(
                run.get(k) == s[k] for k in ("project", "worktree", "milestone", "phase", "activation", "harness")):
            rows = [r for r in run["observations"] if r.get("role") == "implementation" and
                    r.get("run") == run["id"] and all(r.get(k) == s[k] for k in ("milestone", "phase", "harness"))]
            status = "measured" if rows and run["status"] == "completed" and run["measurement"] == "observed" else (
                {"open": "pending", "interrupted": "interrupted", "failed": "failed"}.get(run["status"], "missing"))
            family[s["root"]] = (run["started"], status, rows, run["ended"], run.get("issues", {}))
        families[key] = family
    selected, rejected = reconcile_native([delegated_model(r) for r in candidates], issues)
    by_id = {r["id"]: r for r in selected}
    def in_window(at):
        return bool(at and wanted_time(at, start, end))

    coverage, proposals = [], []
    for key, s in scopes.items():
        family = families[key]
        close = s["close"]
        inventory = set(close["expected"]) if close else set()
        gaps = Counter(item["reason"] for item in state["issues"] if item["scope"] == key and in_window(item["at"]))
        registered = measured = carried = resolved_later = 0
        measured_driver = False
        relevant = bool(gaps or close and in_window(close["at"]))
        for member in inventory - family.keys():
            if in_window(close["at"]):
                registered += 1
                gaps["missing"] += 1
        for identity, (began, status, rows, ended, problems) in family.items():
            window_rows = [r for r in rows if in_window(r["timestamp"])]
            local = in_window(began)
            if not (local or window_rows or in_window(ended)):
                continue
            relevant = True
            registered += int(bool(local))
            trusted = [by_id[r["id"]] for r in window_rows if r["id"] in by_id and r["id"] not in rejected
                       and by_id[r["id"]].get("run") == r.get("run")]
            if trusted:
                measured += 1
                carried += int(not local)
                if identity == s["root"] and status == "measured":
                    measured_driver = True
                if any(None in r["tokens"].values() for r in trusted):
                    gaps["unknown_counters"] += 1
            elif local and ended and not in_window(ended) and rows:
                resolved_later += 1
            for reason in {rejected[r["id"]] for r in window_rows if r["id"] in rejected}:
                gaps[reason] += 1
            if status != "measured":
                gaps[status] += 1
            elif has_trace_gaps(problems):
                gaps["unsupported"] += 1
        if not relevant:
            continue
        closed = bool(close and inventory == family.keys())
        row = dict(milestone=s["milestone"], phase=s["phase"], attempts=registered, measured=measured,
                   carried_in=carried, resolved_later=resolved_later, driver_measured=measured_driver,
                   inventory_closed=closed, gaps=dict(gaps))
        coverage.append(row)
        for item in close["summaries"] if close else ():
            covered = []
            complete = True
            phases = {(s["milestone"], s["phase"])}
            for member in item["covers"]:
                records = [(s, family[member])] if member in family else [
                    (scopes[other], f[member]) for other, f in families.items()
                    if member in f and scopes[other]["harness"] == s["harness"]]
                if len(records) != 1:
                    complete = False
                    continue
                owner, (_, status, detail, _, problems) = records[0]
                phases.add((owner["milestone"], owner["phase"]))
                complete &= status == "measured" and bool(detail) and not has_trace_gaps(problems)
                covered.extend(detail)
            scope = next(iter(phases)) if len(phases) == 1 else (None, None)
            for bucket, amount in summary_tokens(s["harness"], item["amounts"]).items():
                details = {r["id"]: r for r in covered}
                values = [native_amount(r, bucket) for r in details.values()]
                subtotal = sum(v for v in values if v is not None)
                exhaustive = complete and None not in values
                disputed = any(k in rejected for k in details) or subtotal > amount or exhaustive and subtotal != amount
                ids = sorted(k for k in details if k in by_id)
                proposals.append(dict(members=set(item["covers"]), scope=scope, harness=s["harness"],
                                      bucket=bucket, amount=amount, ids=ids, exhaustive=exhaustive,
                                      disputed=disputed, apply=bool(in_window(close["at"])), coverage=row))
    adjustments = reconcile_summaries(proposals)
    return selected, combine_coverage(coverage), adjustments


def reconcile_summaries(proposals):
    result = []
    for index, p in enumerate(proposals):
        related = [q for q in proposals if q["harness"] == p["harness"] and q["bucket"] == p["bucket"]
                   and q["members"] & p["members"]]
        disputed = p["disputed"] or any(q["members"] != p["members"] or q["amount"] != p["amount"]
                                        or q["scope"] != p["scope"] or q["disputed"] for q in related)
        if disputed:
            p["coverage"]["gaps"]["conflicting_summary"] = 1
        elif p["exhaustive"] or any(q["exhaustive"] for q in related):
            continue
        if any(all(q[k] == p[k] for k in ("members", "scope", "bucket", "harness", "ids"))
               and (disputed or q["apply"] == p["apply"]) for q in proposals[:index]):
            continue
        result.append(dict(milestone=p["scope"][0], phase=p["scope"][1], harness=p["harness"],
                           bucket=p["bucket"], amount=None if disputed or not p["apply"] else p["amount"],
                           detail=p["ids"], basis="disputed" if disputed else "trusted_summary"))
    return result


def combine_coverage(rows):
    groups = {}
    for row in rows:
        key = row["milestone"], row["phase"]
        if key not in groups:
            groups[key] = row.copy()
            continue
        group = groups[key]
        for k in ("attempts", "measured", "carried_in", "resolved_later"):
            group[k] += row[k]
        group["gaps"] = dict(Counter(group["gaps"]) + Counter(row["gaps"]))
        for k in ("driver_measured", "inventory_closed"):
            group[k] &= row[k]
    for row in groups.values():
        row["coverage"] = coverage_status(row)
    return [groups[key] for key in sorted(groups)]


def coverage_status(row):
    if any(row["gaps"].values()) or not row["driver_measured"] or row["resolved_later"]:
        return "partial"
    return "complete" if row["inventory_closed"] else "unknown"


def build_snapshot(args, *, window_fingerprints=False):
    repo = Path(os.fsdecode(git(args.repo, "rev-parse", "--show-toplevel")).strip()).resolve()
    roots, mappings = worktree_roots(repo), historical_map(repo, args.historical_map)
    destination = args.snapshot.expanduser().absolute().resolve()
    if any(destination.is_relative_to(root) for root in roots):
        raise ValueError("the private snapshot must be outside the project's worktrees")
    observations, sources = [], {}
    issues = Counter()
    for harness, root in (("codex", args.codex_root), ("claude", args.claude_root)):
        if root is None:
            continue
        manifest = set()
        source_issues = Counter()
        for path in source_paths(harness, root, roots, mappings):
            fingerprint, observed = read_file(harness, path, roots, mappings, args.start, args.end, source_issues,
                                              window_fingerprint=window_fingerprints,
                                              partial=bool(getattr(args, "delegated_journal", None)))
            if fingerprint:
                manifest.add(fingerprint)
            observations.extend(observed)
        sources[harness] = {"writer": WRITERS[harness], "fingerprints": sorted(manifest)}
        issues.update(source_issues)
    capture = None
    delegated = getattr(args, "delegated_journal", None)
    driver_state, driver_source = None, None
    if args.journal:
        if delegated:
            driver = args.journal.expanduser().absolute()
            driver_state = private_object(driver)
            if driver_state.get("version") != 1 or not isinstance(driver_state.get("runs"), list):
                raise ValueError("invalid independent driver journal")
            driver_source = digest(str(driver))
        observations, capture = merge_capture(args.journal, repo, roots, observations, args.start, args.end, issues,
                                               state=driver_state)
    version = {"schema_version": 1}
    if delegated:
        path = delegated.expanduser().absolute()
        if any(path.is_relative_to(root) for root in roots) or git_owner(path.parent) is not None:
            raise ValueError("delegated journal must be outside a worktree")
        state = read_delegated(path)
        selected, coverage, adjustments = merge_delegated(
            state, observations, project=project_identity(repo), start=args.start, end=args.end,
            driver_state=driver_state, driver_source=driver_source, issues=issues)
        version = dict(schema_version=2, delegated=coverage, summaries=adjustments)
    else:
        selected = select_evidence(observations, issues)
    return {**version, **({"capture": capture} if capture is not None else {}), "start_utc": args.start.isoformat(), "end_utc": args.end.isoformat(),
            "capture_date": datetime.now(timezone.utc).date().isoformat(), "sources": sources,
            "observations": selected, "issues": dict(sorted(issues.items())), "reviews": review_inventory(repo)}


def delegated_totals(events, summaries, *, level="project", milestone=None, phase=None):
    totals = summarize(events)
    codex = [r for r in events if r["harness"] == "codex"]
    if codex or any(s["bucket"] == "inclusive_input" for s in summaries):
        amounts = [native_amount(r, "inclusive_input") for r in codex]
        totals["inclusive_input"] = dict(known=sum(v for v in amounts if v is not None),
                                         unknown_rows=amounts.count(None))
    by_id = {row["id"]: row for row in events}
    excluded = set()
    details = []
    for s in summaries:
        bucket = s["bucket"]
        applies = (level == "project" or level == "milestone" and s["milestone"] == milestone
                   or level == "phase" and (s["milestone"], s["phase"]) == (milestone, phase))
        covered = sorted(by_id.keys() & set(s["detail"]))
        if not covered and not applies:
            continue
        total = totals[bucket]
        within = 0
        for identity in covered:
            amount = native_amount(by_id[identity], bucket)
            within += amount or 0
            if (identity, bucket) in excluded:
                continue
            excluded.add((identity, bucket))
            total["known"] -= amount or 0
            total["unknown_rows"] -= int(amount is None)
        if applies:
            total["known"] += s["amount"] or 0
            total["unknown_rows"] += int(s["basis"] == "disputed")
        details.append(dict(bucket=bucket, harness=s["harness"], basis=s["basis"],
                            total=s["amount"] if applies else None, non_additive_detail=within))
    return totals, details


def mark_summary_detail(group, rows, summaries):
    totals, details = delegated_totals(rows, summaries, level="detail")
    # A role or model owns only the detailed observations. Show the portion
    # covered by a summary separately, even when that summary spans roles.
    group["tokens"] = totals
    if details:
        group["within_summaries"] = details


def report(snapshot):
    events = snapshot["observations"]
    grouped = defaultdict(list)
    for row in events:
        grouped[(row["harness"], row["provider"] or "unknown", row["model"] or "unknown",
                 row["model_basis"])].append(row)
    result = {
        "schema_version": snapshot["schema_version"],
        "start_utc": snapshot["start_utc"], "end_utc": snapshot["end_utc"],
        "capture_date": snapshot["capture_date"],
        "snapshot_sha256": digest(serialize(snapshot)),
        "totals": summarize(events),
        "by_model": [
            {"harness": harness, "provider": provider, "model": model, "model_basis": basis,
             "observations": len(rows), "tokens": summarize(rows)}
            for (harness, provider, model, basis), rows in sorted(grouped.items())
        ],
        "coverage": {
            "observations": len(events), "unassigned_phase": sum(row["phase"] is None for row in events),
            **({"assigned_by_phase": dict(sorted(Counter(row["phase"] for row in events if row["phase"]).items())),
                "capture": snapshot["capture"]} if "capture" in snapshot else {}),
            "project_history_completeness": "unknown", "issues": snapshot["issues"],
            "issue_units": "Raw rows except conflicting identities, snapshot-only files and source failures.",
            "sources": {name: {"writer": item["writer"], "matched_files": len(item["fingerprints"])}
                        for name, item in snapshot["sources"].items()},
            "reviews": snapshot["reviews"],
        },
    }
    if snapshot["schema_version"] == 2:
        summaries = snapshot["summaries"]
        result["coverage"]["phases"] = snapshot["delegated"]
        result["totals"], result["summaries"] = delegated_totals(events, summaries)
        for group in result["by_model"]:
            key = tuple(group[k] for k in ("harness", "provider", "model", "model_basis"))
            mark_summary_detail(group, grouped[key], summaries)
    return result


def write_private(path, snapshot):
    raw = serialize(snapshot)
    path = path.expanduser().absolute()
    if path.parent.resolve() != path.parent:
        raise ValueError("snapshot directory cannot be symlinked")
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if path.parent.stat().st_mode & 0o077:
        raise ValueError("snapshot directory must be private and cannot be symlinked")
    fd, name = tempfile.mkstemp(prefix=".usage-snapshot-", dir=path.parent)
    pending = Path(name)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(raw)
        try:
            os.link(pending, path)
        except FileExistsError:
            if path.is_symlink() or path.stat().st_mode & 0o077:
                raise ValueError("snapshot already exists with unsafe permissions")
            recorded = path.read_bytes()
            existing = decode(recorded)
            date.fromisoformat(existing["capture_date"])
            if existing != {**snapshot, "capture_date": existing["capture_date"]}:
                raise ValueError("snapshot already exists with different evidence")
            if recorded != serialize(existing):
                raise ValueError("snapshot bytes differ from canonical encoding")
            return existing
    finally:
        pending.unlink()
    return snapshot


SNAPSHOT_ISSUES = {
    "unusable_header", "unresolved_scope_files", "unreadable_or_malformed_source",
    "malformed_rows", "unresolved_scope_rows", "invalid_usage", "snapshot_only",
    "unsupported_cache_write", "unsupported_source", "unavailable_usage", "duplicate_rows",
    "conflicting_identity", "conflicting_binding", "excluded_capture_runs", "overlap_suppressed",
}
CAPTURE_ISSUES = {
    "missing_transcript", "unconfigured_trace_root", "outside_trace_root", "unconfirmed_child",
    "no_matching_native_rows", "missing_review_usage", "invalid_review_usage", "ambiguous_start",
    "late_child", "unmatched_lifecycle",
}
ROLE_VALUES = {
    "unknown", "implementation", "planning", "verification", "repair", "orchestration",
    "review", "trial", "subagent",
}
MODEL_BASES = {
    "unknown", "reported", "declared", "pseudonymous_alias", "sampling_or_configured",
    "transcript_model", "review_result_model",
}
PRICE_SOURCES = {
    "openai": "https://developers.openai.com/api/docs/pricing?latest-pricing=standard",
    "anthropic": "https://platform.claude.com/docs/en/about-claude/pricing",
}
LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,95}")
PHASE = re.compile(r"phase-[0-9]+[a-z]?")
TTL = re.compile(r"[1-9][0-9]{0,2}[mh]")
VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[a-z0-9.]+)?")
AMOUNT = re.compile(r"(?:0|[1-9][0-9]{0,5})(?:\.[0-9]{1,8})?")
BILLABLE_BUCKETS = BUCKETS[:4]


def shape(value, required, optional=()):
    if (not isinstance(value, dict) or not set(required) <= value.keys()
            or value.keys() - set(required) - set(optional)):
        raise ValueError("invalid object shape")


def count_map(value, allowed):
    shape(value, (), allowed)
    if any(type(count) is not int or count < 0 for count in value.values()):
        raise ValueError("invalid count")


def validate_observations(rows, start, end, *, native=False):
    required = ("id", "session", "harness", "source_version", "timestamp", "provider",
                "model", "model_basis", "phase", "role", "scope", "scope_basis", "usage_basis", "tokens")
    optional = ("milestone", "run", "turn", "tier", "cache_write_ttl")
    if native:
        optional += ("inclusive_input",)
    versions = {"codex-exec-json-v1", "claude-stream-result-v1"}
    if not isinstance(rows, list):
        raise ValueError("invalid observations")
    seen = set()
    for row in rows:
        shape(row, required, optional)
        for key in ("id", "session", "run", "turn"):
            value = row.get(key)
            if (key == "id" or value is not None) and not SHA.fullmatch(value or ""):
                raise ValueError("invalid private identifier")
        if row["id"] in seen:
            raise ValueError("duplicate observation")
        seen.add(row["id"])
        if (row["harness"] not in HARNESSES or row["provider"] not in (None, *PRICE_SOURCES)
                or row["role"] not in ROLE_VALUES or row["model_basis"] not in MODEL_BASES
                or row["scope"] not in ("project", "milestone", "phase")
                or row["scope_basis"] not in ("worktree", "historical_file", "explicit_binding",
                                              "review_launch", "conflicting_binding")
                or row["usage_basis"] not in ("observed", "partial")
                or wanted_time(row["timestamp"], start, end) is None
                or not (VERSION.fullmatch(row["source_version"]) or row["source_version"] in versions)):
            raise ValueError("invalid observation metadata")
        for key, pattern in (("milestone", LABEL), ("phase", PHASE), ("tier", LABEL),
                             ("cache_write_ttl", TTL)):
            if row.get(key) is not None and not pattern.fullmatch(row[key]):
                raise ValueError("invalid observation label")
        model = row["model"]
        if model is not None and not (MODEL.fullmatch(model) or re.fullmatch(r"alias-[0-9a-f]{24}", model)):
            raise ValueError("invalid model")
        scope_labels = (row.get("milestone") is not None, row["phase"] is not None)
        if scope_labels != {"project": (False, False), "milestone": (True, False),
                            "phase": (True, True)}[row["scope"]]:
            raise ValueError("inconsistent scope binding")
        tokens = row["tokens"]
        shape(tokens, BUCKETS)
        if any(value is not None and (type(value) is not int or value < 0) for value in tokens.values()):
            raise ValueError("invalid token counter")
        reasoning, output = tokens["reasoning_output"], tokens["output"]
        if "inclusive_input" in row and (row["harness"] != "codex" or tokens["cache_read"] is not None
                                         or type(row["inclusive_input"]) is not int or row["inclusive_input"] < 0):
            raise ValueError("invalid unsplit input")
        if reasoning is not None and (output is None and not native or output is not None and reasoning > output):
            raise ValueError("reasoning exceeds output")


def validate_native_snapshot(snapshot):
    phase_keys = set()
    if not isinstance(snapshot["delegated"], list) or not isinstance(snapshot["summaries"], list):
        raise ValueError("invalid delegated snapshot")
    for row in snapshot["delegated"]:
        counts = ("attempts", "measured", "carried_in", "resolved_later")
        shape(row, (*counts, "phase", "milestone", "gaps", "coverage", "driver_measured", "inventory_closed"))
        key = row["milestone"], row["phase"]
        if key in phase_keys or not LABEL.fullmatch(key[0]) or not PHASE.fullmatch(key[1]):
            raise ValueError("invalid delegated coverage scope")
        phase_keys.add(key)
        count_map({k: row[k] for k in counts}, counts)
        count_map(row["gaps"], GAPS)
        if (type(row["driver_measured"]) is not bool or type(row["inventory_closed"]) is not bool
                or row["carried_in"] > row["measured"] or row["measured"] > row["attempts"] + row["carried_in"]
                or row["resolved_later"] > row["attempts"] or row["coverage"] != coverage_status(row)):
            raise ValueError("inconsistent delegated coverage")
    rows = {r["id"]: r for r in snapshot["observations"]}
    if any(delegated_model(r) != r for r in rows.values()):
        raise ValueError("unexpected delegated model label")
    for s in snapshot["summaries"]:
        shape(s, ("milestone", "phase", "harness", "bucket", "amount", "detail", "basis"))
        if ((s["milestone"], s["phase"]) not in phase_keys | {(None, None)}
                or s["harness"] not in HARNESSES or s["bucket"] not in (*BUCKETS, "inclusive_input")
                or s["bucket"] == "inclusive_input" and s["harness"] != "codex"
                or s["basis"] not in ("disputed", "trusted_summary")
                or s["amount"] is not None and (s["basis"] == "disputed" or type(s["amount"]) is not int
                                                 or s["amount"] < 0)
                or not isinstance(s["detail"], list) or s["detail"] != sorted(set(s["detail"]))
                or any(k not in rows or rows[k]["harness"] != s["harness"] for k in s["detail"])):
            raise ValueError("invalid delegated summary")


def read_snapshot(path, expected):
    path = path.expanduser()
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as source:
        mode = os.fstat(source.fileno()).st_mode
        if not stat.S_ISREG(mode) or mode & 0o077:
            raise ValueError("snapshot must be a private regular file")
        raw = source.read()
    if expected is not None and (not SHA.fullmatch(expected) or digest(raw) != expected):
        raise ValueError("snapshot digest mismatch")
    return validate_snapshot(decode(raw), raw)


def validate_snapshot(snapshot, raw=None):
    version = snapshot.get("schema_version")
    native = ("delegated", "summaries") if version == 2 else ()
    shape(snapshot, ("schema_version", "start_utc", "end_utc", "capture_date", "observations",
                     "sources", "issues", "reviews", *native), ("capture",))
    if type(version) is not int or version not in (1, 2) or raw is not None and raw != serialize(snapshot):
        raise ValueError("invalid snapshot version or encoding")
    start, end, captured = (date.fromisoformat(snapshot[key]) for key in
                            ("start_utc", "end_utc", "capture_date"))
    if (start >= end or (snapshot["start_utc"], snapshot["end_utc"], snapshot["capture_date"])
            != (start.isoformat(), end.isoformat(), captured.isoformat())):
        raise ValueError("invalid snapshot window")
    validate_observations(snapshot["observations"], start, end, native=version == 2)
    if version == 2:
        validate_native_snapshot(snapshot)
    count_map(snapshot["issues"], SNAPSHOT_ISSUES)
    sources = snapshot["sources"]
    shape(sources, (), HARNESSES)
    for item in sources.values():
        shape(item, ("writer", "fingerprints"))
        if (not VERSION.fullmatch(item["writer"]) or not isinstance(item["fingerprints"], list)
                or any(not SHA.fullmatch(value) for value in item["fingerprints"])):
            raise ValueError("invalid source manifest")
    reviews = snapshot["reviews"]
    shape(reviews, ("usage_join_status",), ("local_only", "tracked"))
    if reviews["usage_join_status"] != "not_attempted":
        raise ValueError("invalid review join status")
    for basis in ("local_only", "tracked"):
        tree = reviews.get(basis, {})
        shape(tree, (), ("milestone", "pull_request"))
        for group in tree.values():
            shape(group, (), (*HARNESSES, "unknown"))
            for counts in group.values():
                count_map(counts, ("completed", "failed", "other", "ephemeral", "unreadable"))
    if "capture" in snapshot:
        capture = snapshot["capture"]
        shape(capture, ("statuses", "unavailable"), ("retired_worktree_runs", "issues"))
        count_map(capture["statuses"], ("open", "superseded", "completed", "failed", "interrupted"))
        count_map({name: capture[name] for name in ("unavailable", "retired_worktree_runs") if name in capture},
                  ("unavailable", "retired_worktree_runs"))
        count_map(capture.get("issues", {}), CAPTURE_ISSUES | SNAPSHOT_ISSUES)
    return snapshot


def direct_model(provider, model):
    if not MODEL.fullmatch(model):
        return False
    if provider == "openai":
        return model.startswith(("gpt-", "o1", "o2", "o3", "o4", "o5", "o6", "o7", "o8", "o9", "codex-"))
    return provider == "anthropic" and model.startswith("claude-") and not re.search(r"[:@]", model)


def ttl_minutes(ttl):
    return int(ttl[:-1]) * (60 if ttl[-1] == "h" else 1)


def read_prices(path):
    raw = path.expanduser().read_bytes()
    card = decode(raw)
    shape(card, ("schema_version", "scenario_date", "currency", "unit", "rates"))
    scenario = date.fromisoformat(card["scenario_date"])
    if (type(card["schema_version"]) is not int or card["schema_version"] != 1
            or card["currency"] != "USD" or card["unit"] != "per_million_tokens"
            or card["scenario_date"] != scenario.isoformat() or not isinstance(card["rates"], list)):
        raise ValueError("invalid pricing scenario")
    rates = {}
    for rate in card["rates"]:
        shape(rate, ("provider", "model", "tier", "source_url", "effective_as_of",
                     "fresh_input", "cache_read", "output", "cache_write_by_ttl"))
        key = (rate["provider"], rate["model"], rate["tier"])
        effective = date.fromisoformat(rate["effective_as_of"])
        if (key in rates or PRICE_SOURCES.get(key[0]) != rate["source_url"] or rate["source_url"] is None
                or not direct_model(key[0], key[1]) or not LABEL.fullmatch(key[2])
                or rate["effective_as_of"] != effective.isoformat() or effective > scenario):
            raise ValueError("invalid or duplicate rate identity")
        writes = rate["cache_write_by_ttl"]
        if (not isinstance(writes, dict) or any(not TTL.fullmatch(ttl) for ttl in writes)
                or any(not AMOUNT.fullmatch(value) for value in
                       (rate["fresh_input"], rate["cache_read"], rate["output"], *writes.values()))):
            raise ValueError("invalid rate amount")
        normalized_writes = {ttl_minutes(ttl): amount for ttl, amount in writes.items()}
        if len(normalized_writes) != len(writes):
            raise ValueError("duplicate cache-write duration")
        rates[key] = {**rate, "cache_write_by_ttl": normalized_writes}
    metadata = {key: card[key] for key in ("scenario_date", "currency", "unit")}
    metadata.update(label="API-equivalent estimate", rate_card_sha256=digest(raw),
                    sources=[{key: rate[key] for key in ("provider", "model", "tier", "source_url", "effective_as_of")}
                             for _, rate in sorted(rates.items())])
    return rates, metadata


def price_event(row, rates):
    if (not row["provider"] or not row["model"] or not direct_model(row["provider"], row["model"])
            or row["model_basis"] not in {"reported", "transcript_model", "review_result_model"}):
        return None, "unmeasured_model"
    if row.get("tier") is None:
        return None, "missing_tier"
    rate = rates.get((row["provider"], row["model"], row["tier"]))
    if rate is None:
        return None, "missing_rate"
    tokens = row["tokens"]
    if any(tokens[bucket] is None for bucket in BILLABLE_BUCKETS):
        return None, "unknown_tokens"
    write = Decimal(0)
    if tokens["cache_write"]:
        ttl = row.get("cache_write_ttl")
        if ttl is None:
            return None, "missing_cache_write_ttl"
        price = rate["cache_write_by_ttl"].get(ttl_minutes(ttl))
        if price is None:
            return None, "missing_cache_write_rate"
        write = Decimal(price) * tokens["cache_write"]
    subtotal = write + sum(Decimal(rate[bucket]) * tokens[bucket]
                           for bucket in ("fresh_input", "cache_read", "output"))
    return subtotal / 1_000_000, None


def usd(amount):
    return format(amount.normalize(), "f")


def price_summary(events, rates):
    by_provider, unpriced = defaultdict(Decimal), Counter()
    priced = 0
    unpriced_rows = []
    # Precision covers an arbitrary-sized accepted counter, rate and aggregate.
    digits = max((len(str(row["tokens"][name] or 0)) for row in events for name in BILLABLE_BUCKETS), default=1)
    with localcontext() as context:
        context.prec = digits + len(str(len(events))) + 16
        for row in events:
            amount, reason = price_event(row, rates)
            if reason:
                unpriced[reason] += 1
                unpriced_rows.append(row)
            else:
                by_provider[row["provider"]] += amount
                priced += 1
        return {"estimated_usd": usd(sum(by_provider.values(), Decimal(0))) if priced else None,
                "by_provider": {provider: usd(amount) for provider, amount in by_provider.items()},
                "priced_observations": priced, "unpriced": dict(unpriced),
                "unpriced_tokens": summarize(unpriced_rows)}


def scope_totals(events, rates):
    roles = defaultdict(list)
    for row in events:
        roles[(row["role"], row["harness"], row["provider"] or "unknown",
               row["model"] or "unknown", row["model_basis"])].append(row)
    result = {"observations": len(events), "tokens": summarize(events), "by_role_model": [
        {"role": role, "harness": harness, "provider": provider, "model": model,
         "model_basis": basis, "observations": len(rows), "tokens": summarize(rows)}
        for (role, harness, provider, model, basis), rows in sorted(roles.items())
    ]}
    if rates is not None:
        result["pricing"] = price_summary(events, rates)
    return result


def rollup(events, rates, *, native=None):
    milestones, phases, unassigned = defaultdict(list), defaultdict(list), []
    for row in events:
        milestone, phase = row.get("milestone"), row["phase"]
        if milestone is None:
            unassigned.append(row)
            continue
        milestones[milestone].append(row)
        if phase is not None:
            phases[(milestone, phase)].append(row)
    if native is not None:
        for row in native["delegated"]:
            milestones.setdefault(row["milestone"], [])
            phases.setdefault((row["milestone"], row["phase"]), [])
    result = {
        "project": scope_totals(events, rates),
        "milestones": [
            {"milestone": name, **scope_totals(rows, rates),
             "unassigned_phase": scope_totals([row for row in rows if row["phase"] is None], rates)}
            for name, rows in sorted(milestones.items())
        ],
        "phases": [{"milestone": name, "phase": phase, **scope_totals(rows, rates)}
                   for (name, phase), rows in sorted(phases.items())],
        "unassigned": scope_totals(unassigned, rates),
    }
    if native is not None:
        summaries = native["summaries"]
        def adjust(group, rows, level, milestone=None, phase=None):
            group["tokens"], detail = delegated_totals(rows, summaries, level=level, milestone=milestone, phase=phase)
            if detail:
                group["summaries"] = detail
            grouped = defaultdict(list)
            for r in rows:
                grouped[(r["role"], r["harness"], r["provider"] or "unknown",
                         r["model"] or "unknown", r["model_basis"])].append(r)
            for model in group["by_role_model"]:
                key = tuple(model[k] for k in ("role", "harness", "provider", "model", "model_basis"))
                mark_summary_detail(model, grouped[key], summaries)
        adjust(result["project"], events, "project")
        adjust(result["unassigned"], unassigned, "detail")
        for group in result["phases"]:
            key = group["milestone"], group["phase"]
            adjust(group, phases[key], "phase", *key)
        for group in result["milestones"]:
            name = group["milestone"]
            adjust(group, milestones[name], "milestone", name)
            adjust(group["unassigned_phase"], [r for r in milestones[name] if r["phase"] is None], "detail")
    return result


def replay(args):
    try:
        snapshot = read_snapshot(args.snapshot, args.sha256)
    except (OSError, ValueError, TypeError, OverflowError, RecursionError):
        print("usage accounting: invalid private snapshot or digest", file=sys.stderr)
        return 1
    result = report(snapshot)
    rates = None
    if args.prices:
        try:
            rates, metadata = read_prices(args.prices)
        except (OSError, ValueError, TypeError, OverflowError, RecursionError):
            print("usage accounting: invalid pricing scenario", file=sys.stderr)
            return 1
        result["pricing"] = {**metadata, **price_summary(snapshot["observations"], rates)}
    if args.rollups:
        result["rollups"] = rollup(snapshot["observations"], rates, native=snapshot if snapshot["schema_version"] == 2 else None)
    sys.stdout.buffer.write(serialize(result))
    return 0


def backfill_settings(repo, path):
    """Read the owner's bounded settings outside every project worktree."""
    if not path.is_absolute() or path.resolve() != path:
        raise ValueError("backfill settings must be an absolute path without symlinks")
    roots = worktree_roots(repo)
    if any(path.is_relative_to(root) for root in roots):
        raise ValueError("backfill settings must be outside the project's worktrees")
    directory = path.parent.stat()
    if directory.st_uid != os.getuid() or directory.st_mode & 0o077:
        raise ValueError("backfill settings directory must be private and owned by the current user")
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as stream:
        metadata = os.fstat(stream.fileno())
        if (not stat.S_ISREG(metadata.st_mode) or metadata.st_mode & 0o077
                or metadata.st_uid != os.getuid()):
            raise ValueError("backfill settings must be a private file owned by the current user")
        settings = decode(stream.read())
    required = ("start", "end", "snapshot")
    trace_keys = ("codex_root", "claude_root")
    shape(settings, required, trace_keys)
    if any(not isinstance(value, str) for value in settings.values()):
        raise ValueError("backfill settings values must be strings")
    start, end = (date.fromisoformat(settings[key]) for key in ("start", "end"))
    locations = {key: Path(settings[key]) if key in settings else None for key in ("snapshot", *trace_keys)}
    if any(path is not None and not path.is_absolute() for path in locations.values()):
        raise ValueError("backfill settings require absolute snapshot and trace paths")
    if (start >= end or start.isoformat() != settings["start"] or end.isoformat() != settings["end"]
            or not any(locations[key] for key in trace_keys)):
        raise ValueError("backfill needs an increasing YYYY-MM-DD UTC window and at least one trace root")
    if end > datetime.now(timezone.utc).date():
        raise ValueError("historical backfill cannot use a future UTC end date")
    if locations["snapshot"].resolve() != locations["snapshot"]:
        raise ValueError("backfill snapshot location must not use a symbolic link")
    return argparse.Namespace(repo=repo, start=start, end=end, historical_map=None, journal=None, **locations)


def backfill_coverage(settings, verified_report):
    observed = {row["harness"] for row in verified_report["by_model"]}
    sources = verified_report["coverage"]["sources"]
    result = {}
    for harness in HARNESSES:
        root = getattr(settings, f"{harness}_root")
        if root is None:
            status = "not-configured"
        elif harness in observed:
            status = "observed"
        elif not os.access(root, os.R_OK | os.X_OK) or not root.is_dir():
            status = "unavailable"
        elif sources[harness]["matched_files"]:
            status = "no-observations"
        else:
            status = "no-matching-files"
        result[harness] = status
    return result


def _write_digest_receipt(path, expected):
    """Retain the importer digest and verify the receipt from disk without replacing it."""
    record = (expected + "\n").encode("ascii")
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".usage-digest-") as pending:
        pending.write(record)
        pending.flush()
        try:
            os.link(pending.name, path)
        except FileExistsError:
            pass
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as source:
        mode = os.fstat(source.fileno()).st_mode
        if not stat.S_ISREG(mode) or mode & 0o077:
            raise ValueError("digest receipt must be a private regular file")
        stored = source.read(len(record) + 1)
    if stored != record:
        raise ValueError("snapshot digest receipt mismatch")
    return stored[:-1].decode("ascii")


def _backfill_paths(configured, revision):
    """Keep readable names when they fit both artifacts, or use a bounded name."""
    directory = next(parent for parent in configured.parents if parent.is_dir())
    limit = os.pathconf(directory, "PC_NAME_MAX")
    name = f"{configured.stem}.{revision}{configured.suffix}"
    if 0 < limit < len(os.fsencode(name + ".sha256")):
        namespace = digest(os.fsencode(configured.name) + b"\0" + revision.encode("ascii"))
        name = f"usage-{namespace}.json"
    return configured.with_name(name), configured.with_name(name + ".sha256")


def verified_backfill(settings):
    """Retain immutable backfill versions and replay using the saved digest."""
    snapshot = build_snapshot(settings, window_fingerprints=True)
    evidence = {key: value for key, value in snapshot.items() if key != "capture_date"}
    revision = digest(serialize(evidence))
    path, receipt = _backfill_paths(settings.snapshot, revision)
    expected = report(write_private(path, snapshot))
    saved_digest = _write_digest_receipt(receipt, expected["snapshot_sha256"])
    replayed = read_snapshot(path, saved_digest)
    result = report(replayed)
    if result != expected:
        raise ValueError("snapshot replay differs from the imported report")
    result["rollups"] = rollup(replayed["observations"], None)
    return {"status": "verified", "snapshot": path.name, "digest_receipt": receipt.name,
            "sources": backfill_coverage(settings, result), "report": result}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    importer = commands.add_parser("import", help="collect bounded local historical usage")
    importer.add_argument("--repo", type=Path, default=Path.cwd())
    importer.add_argument("--start", type=date.fromisoformat, required=True)
    importer.add_argument("--end", type=date.fromisoformat, required=True)
    importer.add_argument("--snapshot", type=Path, required=True)
    importer.add_argument("--codex-root", type=Path)
    importer.add_argument("--claude-root", type=Path)
    importer.add_argument("--historical-map", type=Path)
    importer.add_argument("--delegated-journal", type=Path)
    importer.add_argument("--journal", type=Path, help="merge opt-in phase capture from a private journal")
    backfill = commands.add_parser("backfill", help="import and verify an owner-configured historical window")
    backfill.add_argument("--repo", type=Path, default=Path.cwd())
    backfill.add_argument("--config", type=Path, required=True)
    reader = commands.add_parser("report", help="replay a private usage snapshot")
    reader.add_argument("--snapshot", type=Path, required=True)
    reader.add_argument("--sha256", help="require the original snapshot digest")
    reader.add_argument("--rollups", action="store_true", help="include milestone and phase totals")
    reader.add_argument("--prices", type=Path, help="estimate a dated API-equivalent scenario")
    args = parser.parse_args(argv)
    if args.command == "report":
        return replay(args)
    if args.command == "backfill":
        try:
            result = verified_backfill(backfill_settings(args.repo, args.config))
        except (ValueError, KeyError, OSError, TypeError, OverflowError, RuntimeError,
                subprocess.CalledProcessError) as error:
            print(f"usage accounting backfill: {error}", file=sys.stderr)
            return 1
        sys.stdout.buffer.write(serialize(result))
        return 0
    if args.start >= args.end or not (args.codex_root or args.claude_root or args.journal or args.delegated_journal):
        parser.error("specify an increasing UTC date window and at least one source root")
    try:
        snapshot = build_snapshot(args)
        if args.delegated_journal:
            validate_snapshot(snapshot)
        snapshot = write_private(args.snapshot, snapshot)
    except (ValueError, KeyError, OSError, TypeError, IndexError, AttributeError, RuntimeError, OverflowError,
            subprocess.CalledProcessError) as error:
        detail = "invalid delegated import or private destination" if args.delegated_journal else str(error)
        print(f"usage accounting: {detail}", file=sys.stderr)
        return 1
    sys.stdout.buffer.write(serialize(report(snapshot)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
