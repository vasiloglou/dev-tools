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


def codex_observation(payload, metadata, issues):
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
        issues["unavailable_usage"] += 1
        return None
    if cached > input_tokens or (reasoning is not None and reasoning > output):
        raise ValueError("invalid inclusive usage")
    return (response_id, payload.get("thread_id") or metadata.get("id"), payload.get("model"),
            "sampling_or_configured", "openai", (input_tokens - cached, cached, write, output, reasoning))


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


def read_file(harness, path, roots, mappings, start, end, issues, *, window_fingerprint=False):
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
                if not scope(metadata.get("cwd"), roots, mappings):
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
            observation = (codex_observation(payload, metadata, issues) if harness == "codex"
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
                turn = payload.get("root_turn_id") or payload.get("turn_id")
                if isinstance(turn, str) and turn:
                    item["turn"] = digest(harness + ":" + turn)
            observations.append(item)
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


def merge_capture(journal, repo, roots, observations, start, end, issues):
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
                                              window_fingerprint=window_fingerprints)
            if fingerprint:
                manifest.add(fingerprint)
            observations.extend(observed)
        sources[harness] = {"writer": WRITERS[harness], "fingerprints": sorted(manifest)}
        issues.update(source_issues)
    capture = None
    if args.journal:
        observations, capture = merge_capture(args.journal, repo, roots, observations, args.start, args.end, issues)
    selected = select_evidence(observations, issues)
    return {"schema_version": 1, **({"capture": capture} if capture is not None else {}), "start_utc": args.start.isoformat(), "end_utc": args.end.isoformat(),
            "capture_date": datetime.now(timezone.utc).date().isoformat(), "sources": sources,
            "observations": selected, "issues": dict(sorted(issues.items())), "reviews": review_inventory(repo)}


def report(snapshot):
    events = snapshot["observations"]
    grouped = defaultdict(list)
    for row in events:
        grouped[(row["harness"], row["provider"] or "unknown", row["model"] or "unknown",
                 row["model_basis"])].append(row)
    return {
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


def validate_observations(rows, start, end):
    required = ("id", "session", "harness", "source_version", "timestamp", "provider",
                "model", "model_basis", "phase", "role", "scope", "scope_basis", "usage_basis", "tokens")
    optional = ("milestone", "run", "turn", "tier", "cache_write_ttl")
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
        if reasoning is not None and (output is None or reasoning > output):
            raise ValueError("reasoning exceeds output")


def read_snapshot(path, expected):
    path = path.expanduser()
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as source:
        mode = os.fstat(source.fileno()).st_mode
        if not stat.S_ISREG(mode) or mode & 0o077:
            raise ValueError("snapshot must be a private regular file")
        raw = source.read()
    if expected is not None and (not SHA.fullmatch(expected) or digest(raw) != expected):
        raise ValueError("snapshot digest mismatch")
    snapshot = decode(raw)
    shape(snapshot, ("schema_version", "start_utc", "end_utc", "capture_date", "observations",
                     "sources", "issues", "reviews"), ("capture",))
    if type(snapshot["schema_version"]) is not int or snapshot["schema_version"] != 1 or raw != serialize(snapshot):
        raise ValueError("invalid snapshot version or encoding")
    start, end, captured = (date.fromisoformat(snapshot[key]) for key in
                            ("start_utc", "end_utc", "capture_date"))
    if (start >= end or (snapshot["start_utc"], snapshot["end_utc"], snapshot["capture_date"])
            != (start.isoformat(), end.isoformat(), captured.isoformat())):
        raise ValueError("invalid snapshot window")
    validate_observations(snapshot["observations"], start, end)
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
    helpers = set()
    driver_observations = 0
    for row in events:
        roles[(row["role"], row["harness"], row["provider"] or "unknown",
               row["model"] or "unknown", row["model_basis"])].append(row)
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


def rollup(events, rates):
    milestones, phases, unassigned = defaultdict(list), defaultdict(list), []
    for row in events:
        milestone, phase = row.get("milestone"), row["phase"]
        if milestone is None:
            unassigned.append(row)
            continue
        milestones[milestone].append(row)
        if phase is not None:
            phases[(milestone, phase)].append(row)
    return {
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
        result["rollups"] = rollup(snapshot["observations"], rates)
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
    if args.start >= args.end or not (args.codex_root or args.claude_root or args.journal):
        parser.error("specify an increasing UTC date window and at least one source root")
    try:
        snapshot = build_snapshot(args)
        snapshot = write_private(args.snapshot, snapshot)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        print(f"usage accounting: {error}", file=sys.stderr)
        return 1
    sys.stdout.buffer.write(serialize(report(snapshot)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
