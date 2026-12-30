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
# Generated Claude scope tables (delegated, matched)
# 5e07565a49c1d3f9738bf8e206f2a1b8580d591603d0ca5be0a436542bee99b1
CLAUDE_FILE_SCOPE = {False: False, True: True}
CLAUDE_IMPORT_DIAGNOSTICS = {False: False, True: True}
# End Claude scope tables
BUCKETS = ("fresh_input", "cache_read", "cache_write", "output", "reasoning_output")
WRITERS = {"agy": "agy-step-v1", "codex": "0.174.0-alpha.17", "claude": "2.1.334"}
SHA = re.compile(r"[0-9a-f]{64}")
MODEL = re.compile(
    r"(?:gemini-4-neon-high|(?:openai/)?(?:gpt-[0-9][A-Za-z0-9_.-]{0,91}|o[1-9](?:-[A-Za-z0-9_.-]{1,90})?|"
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


def common_directory(worktree):
    common = git(worktree, "rev-parse", "--path-format=absolute", "--git-common-dir").decode().strip()
    return Path(common).resolve()


def project_identity(worktree):
    return digest(str(common_directory(worktree)))


def capture_identity(worktree, *, create=False):
    """Keep path-based v1 identity and distinguish generations of the same checkout."""
    common = common_directory(worktree)
    path = common / "dvt-usage-family"
    if create and not path.exists():
        # Publish a complete ID once, even when linked checkouts arm concurrently.
        with tempfile.NamedTemporaryFile(dir=common) as pending:
            pending.write(os.urandom(32))
            pending.flush()
            try:
                os.link(pending.name, path)
            except FileExistsError:
                pass
    try:
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW), "rb") as stream:
            if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                raise ValueError("invalid checkout family")
            data = stream.read(33)
    except FileNotFoundError:
        if create:
            raise
        return digest(str(common)), None
    if len(data) != 32:
        raise ValueError("invalid checkout family")
    return digest(str(common)), digest(data)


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
    except (OSError, RuntimeError, ValueError):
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
              native_session=None, native_turn=None, partial=False, project_import=False):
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
            # Only a delegated trace needs file-level child corroboration. Ordinary
            # Claude transcripts can span checkouts, so scope each row below.
            if harness == "claude" and CLAUDE_FILE_SCOPE[native_session is not None]:
                prefix = [first]
                for line in stream:
                    try:
                        candidate = decode(prefix[-1]).get("cwd")
                    except (ValueError, UnicodeError):
                        candidate = None
                    if candidate:
                        if not (scope(candidate, roots, mappings) or unresolved_local_scope(candidate, roots)):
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
    importing_claude = project_import and harness == "claude"
    project_file = False
    malformed = 0
    other_turn = False
    had_snapshot = had_native = False
    codex_basis = scope(metadata.get("cwd"), roots, mappings, checksum)
    if harness == "codex" and codex_basis is None:
        return None, observations
    for line in raw.splitlines():
        try:
            row = decode(line)
        except (ValueError, UnicodeError):
            if importing_claude:
                malformed += 1
            else:
                issues["malformed_rows"] += 1
            continue
        at = wanted_time(row.get("timestamp"), start, end)
        # A broken line has no reliable timestamp. Establish file ownership
        # independently of the activity window, using the same verified scope.
        if harness == "claude" and (at or (importing_claude and not project_file)):
            basis = scope(row.get("cwd"), roots, mappings, checksum)
            project_file |= basis is not None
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
    if malformed and CLAUDE_IMPORT_DIAGNOSTICS[project_file]:
        issues["malformed_rows"] += malformed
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


LAUNCH_SOURCES = {"codex-exec", "review-codex", "review-claude", "review-agy"}
LAUNCH_ISSUES = {"missing", "unsupported", "truncated", "uncertain_overlap", "conflicting_identity",
                 "conflicting_binding", "conflicting_summary", "invalid_usage", "unsupported_cache_write",
                 "unavailable_usage"}


def read_launches(path, *, create=False):
    private_directory(path.parent)
    try:
        state = private_object(path)
    except FileNotFoundError:
        if create:
            return dict(version=3, kind="launches", scopes=[], attempts=[], issues=[])
        raise
    validate_launches(state)
    if any(scope["journal"] != digest(str(path)) for scope in state["scopes"]):
        raise ValueError("launch journal path differs from its binding")
    return state


def launch_response_proof(row):
    return digest(serialize(["codex-response", row["run"], row["session"], row["id"]]))


def validate_launch_rows(attempt, scope):
    rows = attempt["observations"]
    validate_observations(rows, date.min, date.max, launch=True)
    source = attempt["source"]
    helper = source == "codex-exec"
    claude = source == "review-claude"
    harness, provider, version = (("claude", "anthropic", "claude-stream-result-v1") if claude else
                                 ("codex", "openai", "codex-exec-json-v1"))
    if source == "review-agy":
        harness, provider, version = "agy", "google", WRITERS["agy"]
    sessions = set()
    for row in rows:
        sessions.add(row["session"])
        if "covers" in row:
            covers = row["covers"]
            if (harness != "codex" or not isinstance(covers, list) or not covers or covers != sorted(set(covers))
                    or row["id"] in covers or not all(isinstance(k, str) and SHA.fullmatch(k) for k in covers)):
                raise ValueError("invalid launch summary membership")
        model = row["model"]
        basis = row["model_basis"]
        tokens = row["tokens"]
        known = any(n is not None for n in tokens.values()) or "inclusive_input" in row
        partial = any(tokens[k] is None for k in BILLABLE_BUCKETS)
        if (row["harness"] != harness or row["provider"] != provider
                or row["source_version"] != version or row.get("run") != attempt["id"]
                or row["session"] is None or row["scope"] != "phase"
                or row["role"] != ("helper" if helper else "review")
                or row["scope_basis"] != ("helper_launch" if helper else "review_launch")
                or any(row[k] != scope[k] for k in ("milestone", "phase"))
                or delegated_time(row["timestamp"]) < delegated_time(attempt["started"])
                or attempt["ended"] and delegated_time(row["timestamp"]) > delegated_time(attempt["ended"])
                or row.keys() & {"tier", "cache_write_ttl", "turn"}
                or not known or row["usage_basis"] != ("partial" if partial else "observed")
                or not claude and (tokens["cache_write"] not in (None, 0) or
                                   tokens["fresh_input"] is not None and tokens["cache_read"] is None)
                or claude and tokens["reasoning_output"] is not None
                or "inclusive_input" in row and tokens["fresh_input"] is not None
                or delegated_model(row) != row or (model is None) != (basis == "unknown")
                or model and (model.startswith("alias-") != (basis == "pseudonymous_alias")
                              or not model.startswith("alias-") and
                              (("claude-" in model) != claude or basis not in
                               (("review_result_model",) if claude else ("declared", "reported"))))):
            raise ValueError("invalid launch observation")
        if "response_proof" in row and (claude or "covers" in row
                                        or row["response_proof"] != launch_response_proof(row)):
            raise ValueError("invalid launch response binding")
    if len(sessions) > 1:
        raise ValueError("conflicting launch sessions")


def validate_launches(state):
    shape(state, ("version", "kind", "scopes", "attempts", "issues"))
    if (type(state["version"]) is not int or state["version"] != 3 or state["kind"] != "launches"
            or not all(isinstance(state[k], list) for k in ("scopes", "attempts"))
            or state["issues"] != []):
        raise ValueError("unsupported launch journal")
    scopes, members, consents = {}, defaultdict(dict), set()
    for s in state["scopes"]:
        shape(s, ("id", "scope_file", "project", "worktree", "journal", "driver_journal", "native_journal",
                  "milestone", "phase", "activation", "parent", "sources", "close"))
        consent = (s["scope_file"], delegated_time(s["activation"]))
        sources = s["sources"]
        if (consent in consents or s["id"] in scopes or not LABEL.fullmatch(s["milestone"])
                or not PHASE.fullmatch(s["phase"]) or not isinstance(sources, list) or not sources
                or set(sources) - LAUNCH_SOURCES or len(set(sources)) != len(sources)
                or not all(SHA.fullmatch(s[k]) for k in ("id", "scope_file", "project", "worktree", "journal"))
                or any(s[k] is not None and not SHA.fullmatch(s[k])
                       for k in ("parent", "driver_journal", "native_journal"))
                or s["parent"] and not (s["driver_journal"] or s["native_journal"])):
            raise ValueError("invalid launch binding")
        paths = [s[k] for k in ("scope_file", "journal", "driver_journal", "native_journal") if s[k]]
        if len(set(paths)) != len(paths):
            raise ValueError("aliased launch binding")
        scopes[s["id"]] = s
        consents.add(consent)
    seen = set()
    for a in state["attempts"]:
        shape(a, ("scope", "id", "source", "started", "ended", "status", "observations", "issues"))
        s = scopes.get(a["scope"])
        started = delegated_time(a["started"])
        if (not s or a["id"] in seen or not SHA.fullmatch(a["id"]) or a["source"] not in s["sources"]
                or started < delegated_time(s["activation"])
                or a["status"] not in ("pending", "completed", "failed", "interrupted")
                or (a["status"] == "pending") != (a["ended"] is None)
                or a["ended"] is not None and delegated_time(a["ended"]) < started):
            raise ValueError("invalid launch registration or lifecycle")
        seen.add(a["id"])
        members[s["id"]][a["id"]] = started
        count_map(a["issues"], LAUNCH_ISSUES)
        validate_launch_rows(a, s)
        if a["status"] == "completed" and not a["observations"] and not any(a["issues"].values()):
            raise ValueError("missing launch measurement disposition")
    for s in scopes.values():
        close = s["close"]
        if close is not None:
            shape(close, ("at", "expected"))
            at = delegated_time(close["at"])
            local = members[s["id"]]
            if (close["expected"] != sorted(local) or at < delegated_time(s["activation"])
                    or any(t > at for t in local.values())):
                raise ValueError("invalid launch inventory")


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
    project, family = capture_identity(repo)

    def belongs(row):
        # v1 history predates the family field and retains the original path semantics.
        return (row.get("family", family) == family and
                (row.get("project") == project or row.get("project") is None and row["worktree"] in authorized))

    dated = [
        run for run in state["runs"]
        if wanted_time(run["started"], start, end)
        or any(wanted_time(row["timestamp"], start, end) for row in run["observations"])
    ]
    runs = [run for run in dated if belongs(run)]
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
        if wanted_time(event["timestamp"], start, end) and belongs(event):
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
                |gemini-4-neon-high|alias-[0-9a-f]{24}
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
    scopes, families, candidates = native_families(state, project, driver_state, driver_source)
    rows = [r for r in candidates if wanted_time(r["timestamp"], start, end)]
    selected, rejected = reconcile_native([delegated_model(r) for r in [*observations, *rows]], issues)
    coverage, proposals = native_coverage(state, scopes, families, selected, rejected, start, end)
    adjustments = reconcile_summaries(proposals)
    return selected, combine_coverage(coverage), adjustments


def native_families(state, project, driver_state, driver_source):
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
    candidates = []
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
                candidates.extend(a["observations"])
        run = drivers.get(s["driver"])
        if run and s["source"] == driver_source and run["role"] == "implementation" and all(
                run.get(k) == s[k] for k in ("project", "worktree", "milestone", "phase", "activation", "harness")):
            rows = [r for r in run["observations"] if r.get("role") == "implementation" and
                    r.get("run") == run["id"] and all(r.get(k) == s[k] for k in ("milestone", "phase", "harness"))]
            status = "measured" if rows and run["status"] == "completed" and run["measurement"] == "observed" else (
                {"open": "pending", "interrupted": "interrupted", "failed": "failed"}.get(run["status"], "missing"))
            family[s["root"]] = (run["started"], status, rows, run["ended"], run.get("issues", {}))
        families[key] = family
    return scopes, families, candidates


def native_coverage(state, scopes, families, selected, rejected, start, end, *, unique_drivers=False):
    by_id = {r["id"]: r for r in selected}
    def in_window(at):
        return bool(at and wanted_time(at, start, end))

    coverage, proposals = [], []
    counted_drivers = set()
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
            if unique_drivers and identity == s["root"] and s["driver"]:
                if s["driver"] in counted_drivers:
                    measured_driver = status == "measured" and any(
                        r["id"] in by_id and r["id"] not in rejected for r in window_rows)
                    continue
                counted_drivers.add(s["driver"])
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
                                      bucket=bucket, amount=amount, ids=ids, at=close["at"], exhaustive=exhaustive,
                                      disputed=disputed, apply=bool(in_window(close["at"])), coverage=row))
    return coverage, proposals


def reconcile_summaries(proposals):
    result = []
    for index, p in enumerate(proposals):
        related = [q for q in proposals if q["harness"] == p["harness"] and q["bucket"] == p["bucket"]
                   and q["members"] & p["members"]]
        disputed = p["disputed"] or any(q["members"] != p["members"] or q["amount"] != p["amount"]
                                        or q["scope"] != p["scope"] or q["disputed"] for q in related)
        if disputed:
            p["coverage"]["gaps"][p.get("reason", "conflicting_summary")] = 1
        elif p["exhaustive"] or any(q["exhaustive"] for q in related):
            continue
        if any(all(q[k] == p[k] for k in ("members", "scope", "bucket", "harness", "ids"))
               and (disputed or q["apply"] == p["apply"]) for q in proposals[:index]):
            continue
        result.append(dict(milestone=p["scope"][0], phase=p["scope"][1], harness=p["harness"],
                           bucket=p["bucket"], amount=None if disputed or not p["apply"] else p["amount"],
                           detail=p["ids"], basis="disputed" if disputed else "trusted_summary"))
    return result


def combine_coverage(rows, *, by_source=False):
    groups = {}
    for row in rows:
        key = row["milestone"], row["phase"]
        if by_source:
            key += (row["source"],)
        if key not in groups:
            groups[key] = row.copy()
            continue
        group = groups[key]
        for k in ("attempts", "measured", "carried_in", "resolved_later"):
            group[k] += row[k]
        group["gaps"] = dict(Counter(group["gaps"]) + Counter(row["gaps"]))
        group["inventory_closed"] &= row["inventory_closed"]
        if not by_source:
            group["driver_measured"] &= row["driver_measured"]
    if not by_source:
        for row in groups.values():
            row["coverage"] = coverage_status(row)
    return [groups[key] for key in sorted(groups)]


def coverage_status(row):
    if any(row["gaps"].values()) or not row["driver_measured"] or row["resolved_later"]:
        return "partial"
    return "complete" if row["inventory_closed"] else "unknown"


def launch_origin(row):
    return tuple(row.get(k) for k in ("project", "worktree", "milestone", "phase", "activation"))


def launch_inputs(scopes, native, driver, native_source, driver_source):
    """Select independently bound records before including any of their observations."""
    def origins(field, source):
        matched = {launch_origin(s) for s in scopes if s[field] == source}
        if not matched:
            raise ValueError("journal differs from launch binding")
        return matched

    if native is not None:
        allowed = origins("native_journal", native_source)
        bound = [s for s in native["scopes"] if launch_origin(s) in allowed and any(
            launch_origin(s) == launch_origin(l) and l["native_journal"] == native_source
            and l["driver_journal"] in (None, s["source"]) for l in scopes)]
        if allowed != {launch_origin(s) for s in bound}:
            raise ValueError("unrelated native journal")
        native = {**native, "scopes": bound}
    if driver is not None:
        if type(driver.get("version")) is not int or not isinstance(driver.get("worktrees"), dict):
            raise ValueError("invalid independent driver journal")
        allowed = origins("driver_journal", driver_source)
        runs = [r for r in driver["runs"] if launch_origin(r) in allowed]
        registered = {launch_origin({**v, "worktree": k}) for k, v in driver["worktrees"].items()
                      if v.get("role") == "implementation"}
        if allowed - registered - {launch_origin(r) for r in runs if r["role"] == "implementation"}:
            raise ValueError("unrelated driver journal")
        parents = defaultdict(set)
        for s in scopes:
            if s["driver_journal"] == driver_source:
                parents[launch_origin(s)].add(s["parent"])
        for s in (native or {}).get("scopes", []):
            if s["source"] == driver_source and s["driver"]:
                parents[launch_origin(s)].add(s["driver"])
        for r in driver["runs"]:
            if any(r["id"] in ids and (origin != launch_origin(r) or r["role"] != "implementation")
                   for origin, ids in parents.items()):
                raise ValueError("unrelated implementation parent")
        runs = [r for r in runs if r["role"] != "implementation" or
                parents[launch_origin(r)].intersection((None, r["id"]))]
        driver = {**driver, "runs": runs, "orphan_events": []}
    return native, driver


def reconcile_launch_rows(rows, issues):
    groups = defaultdict(list)
    for row in rows:
        groups[row["id"]].append(delegated_model(row))
    selected, rejected = {}, {}
    for identity, group in sorted(groups.items()):
        bound = [r for r in group if r.get("run")]
        row = min(bound or group, key=lambda r: (delegated_time(r["timestamp"]), serialize(r))).copy()
        models = [r for r in group if r["model"]]
        observed = [r for r in models if r["model_basis"] not in ("declared", "unknown")]
        choices = observed or models
        if choices:
            names = {r["model"] for r in choices}
            model = min(choices, key=lambda r: (r["model_basis"], serialize(r)))
            row.update(model=model["model"] if len(names) == 1 else None,
                       model_basis=model["model_basis"] if len(names) == 1 else "unknown")
        amounts = {}
        conflict = len({r["harness"] for r in group}) != 1
        for bucket in (*BUCKETS, "inclusive_input"):
            known = {v for r in group if (v := native_amount(r, bucket)) is not None}
            conflict |= len(known) > 1
            amounts[bucket] = next(iter(known), None)
        inclusive = amounts.pop("inclusive_input")
        if inclusive is not None and amounts["cache_read"] is not None:
            fresh = inclusive - amounts["cache_read"]
            conflict |= fresh < 0 or amounts["fresh_input"] not in (None, fresh)
            amounts["fresh_input"] = fresh
            row.pop("inclusive_input", None)
        elif inclusive is not None:
            row["inclusive_input"] = inclusive
        if amounts["output"] is not None and amounts["reasoning_output"] is not None:
            conflict |= amounts["reasoning_output"] > amounts["output"]
        binding_conflict = (len({(r.get("milestone"), r["phase"]) for r in group if r["phase"]}) > 1
                           or len({(r.get("milestone"), r["phase"], r["run"], r["role"]) for r in bound}) > 1
                           or len(group) > 1 and len({r["session"] for r in group}) != 1
                           or len(group) > 1 and bound and row["session"] is None
                           or any(r["scope_basis"] == "conflicting_binding" for r in group))
        if conflict:
            if binding_conflict:
                issues["conflicting_binding"] += 1
            rejected[identity] = "conflicting_identity"
        else:
            row["tokens"] = amounts
            row["usage_basis"] = "partial" if any(amounts[k] is None for k in BILLABLE_BUCKETS) else "observed"
            if binding_conflict:
                rejected[identity] = "conflicting_binding"
                row.update(scope="project", scope_basis="conflicting_binding", role="unknown",
                           milestone=None, phase=None, run=None)
            selected[identity] = row
        if identity in rejected:
            issues[rejected[identity]] += 1
        elif len(group) > 1:
            issues["duplicate_rows"] += len(group) - 1
    return selected, rejected


def launch_proposals(attempt, retained, rejected, history, in_window, gaps):
    """Resolve each structured total against the call IDs its adapter actually covered."""
    proposals = []
    detail = {r["id"] for r in attempt["observations"] if "covers" not in r}
    for row in attempt["observations"]:
        aggregate = "covers" in row
        result_total = row["source_version"] == "claude-stream-result-v1" or attempt.get("summary")
        if not aggregate and not result_total and "response_proof" in row:
            # Codex history also identifies each call by provider response ID.
            # Matching IDs were reconciled already. Other IDs identify disjoint calls.
            continue
        members = set(row["covers"]) if aggregate else {row["id"]}
        # A same-session trace in the interval is a possible overlap, never proof of membership.
        session = {r["id"] for r in history if r["harness"] == row["harness"] and r["session"] == row["session"]
                   and delegated_time(attempt["started"]) <= delegated_time(r["timestamp"])
                   <= delegated_time(attempt["ended"] or row["timestamp"])}
        if not aggregate and not result_total and (not session or row["id"] in session):
            continue
        nearby = session - members - detail
        phases = {(retained[k].get("milestone"), retained[k]["phase"]) for k in members if k in retained}
        phases.add((row["milestone"], row["phase"]))
        base = dict(scope=next(iter(phases)) if len(phases) == 1 else (None, None), harness=row["harness"], at=row["timestamp"],
                    apply=in_window(row["timestamp"]), coverage={"gaps": gaps}, owners={attempt["id"]})
        for bucket in (*BUCKETS, "inclusive_input"):
            amount = native_amount(row, bucket)
            if amount is None:
                continue
            known = {k: native_amount(retained[k], bucket) for k in members if k in retained}
            known = {k: v for k, v in known.items() if v is not None}
            exhaustive = known.keys() == members
            subtotal = sum(known.values())
            ambiguous = {k for k in nearby if k in retained and native_amount(retained[k], bucket) is not None}
            reason = "conflicting_summary"
            if ambiguous and (not aggregate or not exhaustive):
                reason = "uncertain_overlap"
                gaps["uncertain_overlap"] = 1
                # Quarantine the unproven total and unmatched history in this bucket.
                # Explicit increments inside a structured total remain independently attributable.
                ids = ambiguous | members if result_total and not aggregate else ambiguous
                disputed, exhaustive, amount = True, False, 0
            elif aggregate:
                ids = members
                disputed = (bool(members & rejected.keys()) or subtotal > amount or exhaustive and subtotal != amount
                            or any(retained[k]["session"] != row["session"] for k in members if k in retained))
            else:
                continue
            window_ids = sorted(k for k in ids if k in retained and in_window(retained[k]["timestamp"]))
            within = sum(known.get(k, 0) for k in window_ids)
            proposals.append(dict(base, members=ids, bucket=bucket, amount=amount, ids=window_ids,
                                  exhaustive=exhaustive, disputed=disputed, reason=reason, subtotal=subtotal, within=within))
    return proposals


def cumulative_proposals(proposals):
    """Reduce overlapping totals to a single maximal proven membership per bucket."""
    pending = [p for p in proposals if not p["exhaustive"] or p["disputed"]]
    result = []
    while pending:
        group = [pending.pop()]
        members = set(group[0]["members"])
        for item in group:
            for other in pending[:]:
                if (other["harness"] == item["harness"] and other["bucket"] == item["bucket"]
                        and other["members"] & item["members"]):
                    group.append(other)
                    members.update(other["members"])
                    pending.remove(other)
        largest = [p for p in group if p["members"] == members]
        winner = min(largest or group, key=lambda p: delegated_time(p["at"]))
        disputed = not largest or any(p["disputed"] for p in group)
        for p in group:
            for q in group:
                if p["members"] <= q["members"]:
                    disputed |= p["amount"] > q["amount"] or p["members"] == q["members"] and p["amount"] != q["amount"]
                elif p["members"] & q["members"] and not q["members"] < p["members"]:
                    disputed = True
        scope = winner["scope"] if all(p["scope"] == winner["scope"] for p in group) else (None, None)
        owners = set().union(*(p.get("owners", set()) for p in group))
        if owners and not disputed and scope != (None, None):
            # Each total supplies only its excess over known detail and prior
            # subtotals with proven membership. Date each excess at first observation.
            residuals = {}
            window_amount = winner["within"]
            applicable = False
            for p in sorted(group, key=lambda q: (len(q["members"]), delegated_time(q["at"]))):
                keys = frozenset(p["members"])
                if keys in residuals:
                    continue
                residual = p["amount"] - p["subtotal"] - sum(v for k, v in residuals.items() if k < keys)
                disputed |= residual < 0
                residuals[keys] = residual
                if p["apply"]:
                    applicable = True
                    window_amount += residual
            if not applicable and not disputed:
                continue
            winner = {**winner, "amount": window_amount, "apply": applicable}
        if not any(p["apply"] or p["ids"] for p in group):
            continue
        if disputed:
            for p in group:
                p["coverage"]["gaps"][p.get("reason", "conflicting_summary")] = 1
        result.append({**winner, "members": members, "disputed": disputed, "scope": scope, "owners": owners,
                       "ids": sorted({k for p in group for k in p["ids"]})})
    return result


def attempt_tokens(rows, adjustments):
    totals, _ = delegated_totals(rows, adjustments)
    tokens = {}
    for bucket, total in totals.items():
        summaries = [s for s in adjustments if s["bucket"] == bucket]
        excluded = {k for s in summaries for k in s["detail"]}
        known = (any(r["id"] not in excluded and native_amount(r, bucket) is not None for r in rows)
                 or any(s["amount"] is not None for s in summaries))
        tokens[bucket] = total["known"] if known else None
    return tokens, None in tokens.values() or any(t["unknown_rows"] for t in totals.values())


def merge_launches(state, observations, *, project, start, end, native_state=None, driver_state=None,
                   driver_source=None, issues=None):
    issues = Counter() if issues is None else issues
    def in_window(at):
        return bool(at and wanted_time(at, start, end))

    launch_scopes = {s["id"]: s for s in state["scopes"]}
    if not launch_scopes or any(s["project"] != project for s in launch_scopes.values()):
        raise ValueError("unrelated launch journal")
    native = native_state or {"scopes": [], "attempts": [], "issues": []}
    scopes, families, children = native_families(native, project, driver_state, driver_source)
    runs = (driver_state or {}).get("runs", [])
    candidates = list(observations) + children
    legacy_summaries = []
    for run in runs:
        rows = [r for r in run["observations"] if r.get("run") == run["id"] and all(
            r.get(k) == run[k] for k in ("milestone", "phase", "harness"))]
        candidates.extend(rows)
        if run.get("summary"):
            legacy_summaries.append({**run, "observations": rows})

    members = defaultdict(list)
    for ordinal, a in enumerate(state["attempts"], 1):
        members[a["scope"]].append((ordinal, a))
        for row in a["observations"]:
            if "covers" not in row:
                candidates.append({k: v for k, v in row.items() if k != "response_proof"})
                continue
            # A covered history call with the same session has explicit membership.
            for r in observations:
                if r["id"] in row["covers"] and (r["harness"], r["session"]) == (row["harness"], row["session"]):
                    candidates.append({**r, **{k: row[k] for k in (
                        "run", "scope", "scope_basis", "milestone", "phase", "role")}})
    retained, rejected = reconcile_launch_rows(candidates, issues)
    selected = [r for r in retained.values() if in_window(r["timestamp"])]
    coverage, proposals = native_coverage(native, scopes, families, selected, rejected, start, end, unique_drivers=True)
    # Native aggregates name attempts. Stream aggregates name provider calls.
    for p in proposals:
        p["members"] = {("attempt", k) for k in p["members"]}
    by_run = defaultdict(list)
    for r in selected:
        if r.get("run") and r["id"] not in rejected:
            by_run[r["run"]].append(r)

    native_drivers = {s["driver"] for s in scopes.values() if s["root"] in families[s["id"]]}
    verified = defaultdict(set)
    for run in runs:
        rows = [r for r in by_run[run["id"]] if r["role"] == run["role"] == "implementation"]
        measured = bool(rows and run["status"] == "completed" and run["measurement"] == "observed")
        if measured:
            verified[launch_origin(run)].add(run["id"])
        if run["id"] in native_drivers or run["role"] != "implementation":
            continue
        local = in_window(run["started"])
        if not (local or rows or in_window(run["ended"])):
            continue
        gaps = {}
        if not measured:
            reason = {"open": "pending", "failed": "failed", "interrupted": "interrupted"}.get(run["status"], "missing")
            gaps[reason] = 1
        if any(None in r["tokens"].values() for r in rows):
            gaps["unknown_counters"] = 1
        coverage.append(dict(milestone=run["milestone"], phase=run["phase"], attempts=int(local),
                             measured=int(bool(rows)), carried_in=int(bool(rows) and not local),
                             resolved_later=int(local and bool(run["ended"]) and not in_window(run["ended"])),
                             driver_measured=measured, inventory_closed=True, gaps=gaps))

    source_rows, breakdown = [], []
    for s in launch_scopes.values():
        local = members[s["id"]]
        close = s["close"]
        relevant = (delegated_time(s["activation"])[:10] < end.isoformat() and
                    (not close or delegated_time(close["at"])[:10] >= start.isoformat()))
        driver_ids = verified[launch_origin(s)] if driver_source and s["driver_journal"] == driver_source else set()
        if s["parent"] and s["parent"] not in driver_ids:
            driver_ids = {n["driver"] for n in scopes.values() if n["driver"] in driver_ids
                          and launch_origin(n) == launch_origin(s) and s["parent"] in families[n["id"]]
                          and families[n["id"]][s["parent"]][1] != "unbound"}
        sources = {source: dict(milestone=s["milestone"], phase=s["phase"], source=source, attempts=0,
                                measured=0, carried_in=0, resolved_later=0, inventory_closed=bool(close),
                                gaps=Counter()) for source in s["sources"]}
        for ordinal, a in local:
            registered = in_window(a["started"])
            ended = in_window(a["ended"])
            evidence = [r for r in a["observations"] if in_window(r["timestamp"])]
            rows = by_run[a["id"]]
            pending = (a["status"] == "pending" and delegated_time(a["started"])[:10] < end.isoformat())
            if not (registered or ended or evidence or rows or pending):
                continue
            relevant = True
            source = sources[a["source"]]
            gaps = Counter({k: 1 for k, n in a["issues"].items() if n})
            if a["status"] != "completed":
                gaps[a["status"]] = 1
            elif not a["observations"] and not gaps["unsupported"]:
                gaps["missing"] = 1
            for r in evidence:
                if r["id"] in rejected:
                    gaps[rejected[r["id"]]] = 1
            proposals.extend(launch_proposals(a, retained, rejected, observations, in_window, gaps))
            source["attempts"] += int(registered)
            source["resolved_later"] += int(registered and bool(a["ended"]) and not ended)
            breakdown.append((ordinal, a, source, registered, rows, gaps))
        if relevant:
            source_rows.extend(sources.values())
            coverage.append(dict(milestone=s["milestone"], phase=s["phase"], attempts=0, measured=0,
                                 carried_in=0, resolved_later=0, driver_measured=bool(driver_ids),
                                 inventory_closed=bool(close), gaps={"missing": 1} if
                                 s["native_journal"] and not any(n["journal"] == s["native_journal"] and
                                 launch_origin(n) == launch_origin(s) for n in scopes.values()) else {}))

    for run in legacy_summaries:
        if any(in_window(r["timestamp"]) for r in run["observations"]):
            gaps = {}
            proposals.extend(launch_proposals(run, retained, rejected, observations, in_window, gaps))
            if gaps:
                issues.update(gaps)
                coverage.append(dict(milestone=run["milestone"], phase=run["phase"], attempts=0, measured=0,
                                     carried_in=0, resolved_later=0, driver_measured=True,
                                     inventory_closed=True, gaps=gaps))
    adjustments = []
    by_attempt = defaultdict(list)
    for proposal in cumulative_proposals(proposals):
        for adjustment in reconcile_summaries([proposal]):
            adjustments.append(adjustment)
            owners = proposal["owners"]
            affected = owners | {retained[k].get("run") for k in adjustment["detail"]}
            for owner in affected:
                amount = adjustment["amount"] if owners == {owner} else None
                by_attempt[owner].append({**adjustment, "amount": amount})

    attempts = []
    for ordinal, a, source, registered, rows, gaps in sorted(breakdown, key=lambda item: item[0]):
        tokens, unknown = attempt_tokens(rows, by_attempt[a["id"]])
        measured = any(v is not None for v in tokens.values())
        if measured and unknown:
            gaps["unknown_counters"] = 1
        source["measured"] += int(measured)
        source["carried_in"] += int(measured and not registered)
        source["gaps"].update(gaps)
        attempts.append(dict(ordinal=ordinal, source=a["source"], status=a["status"],
                             tokens=tokens if measured else None, gaps=dict(gaps)))
    coverage.extend({**r, "driver_measured": True} for r in source_rows)
    return selected, combine_coverage(coverage), adjustments, combine_coverage(source_rows, by_source=True), attempts


def build_snapshot(args, *, window_fingerprints=False):
    repo = Path(os.fsdecode(git(args.repo, "rev-parse", "--show-toplevel")).strip()).resolve()
    roots, mappings = worktree_roots(repo), historical_map(repo, args.historical_map)
    destination = args.snapshot.expanduser().absolute().resolve()
    if any(destination.is_relative_to(root) for root in roots):
        raise ValueError("the private snapshot must be outside the project's worktrees")
    launch = getattr(args, "launch_journal", None)
    delegated = getattr(args, "delegated_journal", None)
    if launch:
        inputs = [p.expanduser().absolute() for p in (launch, delegated, args.journal) if p]
        if (len(set([*inputs, destination])) != len(inputs) + 1 or any(
                p.resolve() != p or git_owner(p.parent) is not None for p in inputs)):
            raise ValueError("invalid launch import paths")
        if os.path.lexists(args.snapshot.expanduser()):
            private_regular(args.snapshot.expanduser().lstat())
        launch_state = read_launches(inputs[0])
        project, worktree = project_identity(repo), digest(str(repo))
        if any(s["worktree"] != worktree or s["project"] != project
               or s["scope_file"] == digest(str(destination)) for s in launch_state["scopes"]):
            raise ValueError("unrelated launch scope")
    observations, sources = [], {}
    issues = Counter()
    for harness, root in (("codex", args.codex_root), ("claude", args.claude_root)):
        if root is None:
            continue
        manifest = set()
        source_issues = Counter()
        for path in source_paths(harness, root, roots, mappings):
            fingerprint, observed = read_file(harness, path, roots, mappings, args.start, args.end, source_issues,
                                              window_fingerprint=window_fingerprints, project_import=True,
                                              partial=bool(delegated or launch))
            if fingerprint:
                manifest.add(fingerprint)
            observations.extend(observed)
        sources[harness] = {"writer": WRITERS[harness], "fingerprints": sorted(manifest)}
        issues.update(source_issues)
    capture = None
    state, native_source = None, None
    driver_state, driver_source = None, None
    if args.journal:
        if delegated or launch:
            driver = args.journal.expanduser().absolute()
            driver_state = private_object(driver)
            if driver_state.get("version") != 1 or not isinstance(driver_state.get("runs"), list):
                raise ValueError("invalid independent driver journal")
            driver_source = digest(str(driver))
        if not launch:
            observations, capture = merge_capture(args.journal, repo, roots, observations, args.start, args.end,
                                                  issues, state=driver_state)
    version = {"schema_version": 1}
    if delegated:
        path = delegated.expanduser().absolute()
        if any(path.is_relative_to(root) for root in roots) or git_owner(path.parent) is not None:
            raise ValueError("delegated journal must be outside a worktree")
        state = read_delegated(path)
        native_source = digest(str(path))
    if launch:
        state, driver_state = launch_inputs(launch_state["scopes"], state, driver_state, native_source, driver_source)
        if driver_state is not None:
            _, capture = merge_capture(args.journal, repo, roots, [], args.start, args.end, Counter(), state=driver_state)
        selected, coverage, adjustments, launches, attempts = merge_launches(
            launch_state, observations, project=project, start=args.start, end=args.end,
            native_state=state, driver_state=driver_state, driver_source=driver_source, issues=issues)
        version = dict(schema_version=3, delegated=coverage, summaries=adjustments, launches=launches,
                       launch_attempts=attempts)
    elif delegated:
        selected, coverage, adjustments = merge_delegated(
            state, observations, project=project_identity(repo), start=args.start, end=args.end,
            driver_state=driver_state, driver_source=driver_source, issues=issues)
        version = dict(schema_version=2, delegated=coverage, summaries=adjustments)
    else:
        selected = select_evidence(observations, issues)
    return {**version, **({"capture": capture} if capture is not None else {}), "start_utc": args.start.isoformat(), "end_utc": args.end.isoformat(),
            "capture_date": datetime.now(timezone.utc).date().isoformat(), "sources": sources,
            "observations": selected, "issues": dict(sorted(issues.items())), "reviews": review_inventory(repo)}


def delegated_totals(events, summaries, *, level="project", milestone=None, phase=None, launch=False):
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
    if launch:
        harnesses = {r["harness"] for r in events} | {s["harness"] for s in details}
        if harnesses != {"codex"}:
            totals.pop("inclusive_input", None)
    return totals, details


def mark_summary_detail(group, rows, summaries, *, launch=False):
    totals, details = delegated_totals(rows, summaries, level="detail", launch=launch)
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
    if snapshot["schema_version"] >= 2:
        launch = snapshot["schema_version"] == 3
        if launch:
            result["coverage"]["launches"] = snapshot["launches"]
        summaries = snapshot["summaries"]
        result["coverage"]["phases"] = snapshot["delegated"]
        result["totals"], result["summaries"] = delegated_totals(events, summaries, launch=launch)
        for group in result["by_model"]:
            key = tuple(group[k] for k in ("harness", "provider", "model", "model_basis"))
            mark_summary_detail(group, grouped[key], summaries, launch=launch)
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


def validate_observations(rows, start, end, *, native=False, launch=False):
    required = ("id", "session", "harness", "source_version", "timestamp", "provider",
                "model", "model_basis", "phase", "role", "scope", "scope_basis", "usage_basis", "tokens")
    optional = ("milestone", "run", "turn", "tier", "cache_write_ttl")
    if native or launch:
        optional += ("inclusive_input",)
    if launch:
        optional += ("covers", "response_proof")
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
        agy = launch and row["harness"] == "agy" and row["provider"] == "google" and (
            row["source_version"] == WRITERS["agy"] and row["scope_basis"] == "review_launch"
            and row["role"] == "review" and row["model"] == "gemini-4-neon-high" and row["model_basis"] == "reported")
        if (not agy and (row["harness"] not in HARNESSES or row["provider"] not in (None, *PRICE_SOURCES))
                or row["role"] not in ROLE_VALUES and not (launch and row["role"] == "helper")
                or row["model_basis"] not in MODEL_BASES
                or row["scope"] not in ("project", "milestone", "phase")
                or row["scope_basis"] not in ("worktree", "historical_file", "explicit_binding",
                                              "review_launch", "conflicting_binding")
                and not (launch and row["scope_basis"] == "helper_launch")
                or row["usage_basis"] not in ("observed", "partial")
                or wanted_time(row["timestamp"], start, end) is None
                or not (agy or VERSION.fullmatch(row["source_version"]) or row["source_version"] in versions)):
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
        if reasoning is not None and (output is None and not (native or launch) or output is not None and reasoning > output):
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
        count_map(row["gaps"], GAPS | LAUNCH_ISSUES if snapshot["schema_version"] == 3 else GAPS)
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


def validate_launch_snapshot(snapshot):
    phases = {(r["milestone"], r["phase"]): r for r in snapshot["delegated"]}
    counts = ("attempts", "measured", "carried_in", "resolved_later")
    sources = set()
    by_phase = defaultdict(Counter)
    measured = Counter()
    minimum = Counter()
    gaps = defaultdict(Counter)
    if not all(isinstance(snapshot[k], list) for k in ("launches", "launch_attempts")):
        raise ValueError("invalid launch snapshot")
    for row in snapshot["launches"]:
        shape(row, (*counts, "milestone", "phase", "source", "inventory_closed", "gaps"))
        phase = row["milestone"], row["phase"]
        source = row["source"]
        if (phase not in phases or source not in LAUNCH_SOURCES or (phase, source) in sources
                or type(row["inventory_closed"]) is not bool):
            raise ValueError("invalid launch source coverage")
        sources.add((phase, source))
        count_map(row["gaps"], GAPS | LAUNCH_ISSUES)
        values = {k: row[k] for k in counts}
        count_map(values, counts)
        if (row["carried_in"] > row["measured"] or row["measured"] - row["carried_in"] > row["attempts"]
                or row["resolved_later"] > row["attempts"]
                or phases[phase]["inventory_closed"] and not row["inventory_closed"]):
            raise ValueError("inconsistent launch source counts")
        measured[source] += row["measured"]
        minimum[source] += row["attempts"] + row["carried_in"]
        by_phase[phase].update(values)
        by_phase[phase].update(row["gaps"])
        gaps[source].update(row["gaps"])
    for phase, totals in by_phase.items():
        if any(v > phases[phase].get(k, phases[phase]["gaps"].get(k, 0)) for k, v in totals.items()):
            raise ValueError("launch counts exceed phase coverage")
    known_sources = {source for _, source in sources}
    last = 0
    for a in snapshot["launch_attempts"]:
        shape(a, ("ordinal", "source", "status", "tokens", "gaps"))
        source = a["source"]
        if (type(a["ordinal"]) is not int or a["ordinal"] <= last or source not in known_sources
                or a["status"] not in ("pending", "completed", "failed", "interrupted")):
            raise ValueError("invalid private launch attempt")
        last = a["ordinal"]
        minimum[source] -= 1
        count_map(a["gaps"], GAPS | LAUNCH_ISSUES)
        gaps[source].subtract(a["gaps"])
        if a["status"] != "completed" and not a["gaps"].get(a["status"]):
            raise ValueError("inconsistent private launch status")
        tokens = a["tokens"]
        if tokens is None:
            continue
        measured[source] -= 1
        shape(tokens, BUCKETS, ("inclusive_input",) if source != "review-claude" else ())
        known = {k: n for k, n in tokens.items() if n is not None}
        count_map(known, tokens.keys())
        if (not known or source == "review-claude" and tokens["reasoning_output"] is not None
                or source != "review-claude" and tokens["cache_write"] not in (0, None)):
            raise ValueError("invalid private launch counters")
    if +minimum or any(measured.values()) or any(any(g.values()) for g in gaps.values()):
        raise ValueError("private attempts differ from launch coverage")
    for row in snapshot["observations"]:
        tokens = row["tokens"]
        if (row.keys() & {"covers", "response_proof"} or "inclusive_input" in row and tokens["fresh_input"] is not None
                or row["harness"] == "codex" and (tokens["cache_write"] not in (None, 0)
                or tokens["fresh_input"] is not None and tokens["cache_read"] is None)
                or row["role"] == "helper" and (row["scope_basis"] != "helper_launch"
                or row["provider"] != "openai" or row["harness"] != "codex" or not row.get("run"))
                or row["scope_basis"] == "review_launch" and (row["role"] != "review" or not row.get("run"))
                or row["scope_basis"] == "helper_launch" and (row["role"] != "helper" or row["scope"] != "phase")):
            raise ValueError("invalid normalized launch observation")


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
    native = ("delegated", "summaries") if version in (2, 3) else ()
    if version == 3:
        native += ("launches", "launch_attempts")
    shape(snapshot, ("schema_version", "start_utc", "end_utc", "capture_date", "observations",
                     "sources", "issues", "reviews", *native), ("capture",))
    if type(version) is not int or version not in (1, 2, 3) or raw is not None and raw != serialize(snapshot):
        raise ValueError("invalid snapshot version or encoding")
    start, end, captured = (date.fromisoformat(snapshot[key]) for key in
                            ("start_utc", "end_utc", "capture_date"))
    if (start >= end or (snapshot["start_utc"], snapshot["end_utc"], snapshot["capture_date"])
            != (start.isoformat(), end.isoformat(), captured.isoformat())):
        raise ValueError("invalid snapshot window")
    validate_observations(snapshot["observations"], start, end, native=version >= 2, launch=version == 3)
    if version >= 2:
        validate_native_snapshot(snapshot)
    if version == 3:
        validate_launch_snapshot(snapshot)
    count_map(snapshot["issues"], SNAPSHOT_ISSUES | LAUNCH_ISSUES if version == 3 else SNAPSHOT_ISSUES)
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
    helpers = set()
    driver_observations = 0
    for row in events:
        roles[(row["role"], row["harness"], row["provider"] or "unknown",
               row["model"] or "unknown", row["model_basis"])].append(row)
        if row.get("run") and (row["role"], row["scope_basis"]) in (
                ("helper", "helper_launch"), ("review", "review_launch")):
            helpers.add((row["role"], row["harness"], row["run"]))
        if row["scope_basis"] != "explicit_binding" or not row.get("run"):
            continue
        if row["role"] == "implementation":
            driver_observations += 1
        elif row["role"] == "review":
            helpers.add(("review", row["harness"], row["run"]))
        elif row["role"] == "subagent" and row["session"]:
            helpers.add(("subagent", row["harness"], row["session"]))
    tokens = summarize(events)
    result = {"observations": len(events), "tokens": tokens, "by_role_model": [
        {"role": role, "harness": harness, "provider": provider, "model": model,
         "model_basis": basis, "observations": len(rows), "tokens": summarize(rows)}
        for (role, harness, provider, model, basis), rows in sorted(roles.items())
    ]}
    result.update(
        coverage="partial" if events else "unavailable", driver="unverified", phase_total=None,
        driver_observations=driver_observations, observed_helpers=len(helpers),
        observed_input=sum(tokens[key]["known"] for key in ("fresh_input", "cache_read", "cache_write")),
    )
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
        launch = native.get("schema_version") == 3
        def adjust(group, rows, level, milestone=None, phase=None):
            group["tokens"], detail = delegated_totals(rows, summaries, level=level, milestone=milestone,
                                                       phase=phase, launch=launch)
            if detail:
                group["observed_input"] = sum(group["tokens"][k]["known"]
                                              for k in ("fresh_input", "cache_read", "cache_write"))
                group["summaries"] = detail
            grouped = defaultdict(list)
            for r in rows:
                grouped[(r["role"], r["harness"], r["provider"] or "unknown",
                         r["model"] or "unknown", r["model_basis"])].append(r)
            for model in group["by_role_model"]:
                key = tuple(model[k] for k in ("role", "harness", "provider", "model", "model_basis"))
                mark_summary_detail(model, grouped[key], summaries, launch=launch)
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
        result["rollups"] = rollup(snapshot["observations"], rates, native=snapshot if snapshot["schema_version"] >= 2 else None)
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
    importer.add_argument("--launch-journal", type=Path)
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
    if args.start >= args.end or not (args.codex_root or args.claude_root or args.journal or args.delegated_journal or args.launch_journal):
        parser.error("specify an increasing UTC date window and at least one source root")
    try:
        snapshot = build_snapshot(args)
        if args.delegated_journal or args.launch_journal:
            validate_snapshot(snapshot)
        snapshot = write_private(args.snapshot, snapshot)
    except (ValueError, KeyError, OSError, TypeError, IndexError, AttributeError, RuntimeError, OverflowError,
            subprocess.CalledProcessError) as error:
        detail = "invalid delegated import or private destination" if args.delegated_journal or args.launch_journal else str(error)
        print(f"usage accounting: {detail}", file=sys.stderr)
        return 1
    sys.stdout.buffer.write(serialize(report(snapshot)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
