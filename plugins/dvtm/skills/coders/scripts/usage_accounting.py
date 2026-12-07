#!/usr/bin/env python3
"""Recover bounded project token observations from authorized local traces."""

import argparse
from collections import Counter, defaultdict
from datetime import date, datetime, timezone
from functools import lru_cache
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile

HARNESSES = ("codex", "claude")
BUCKETS = ("fresh_input", "cache_read", "cache_write", "output", "reasoning_output")
WRITERS = {"codex": "0.174.0-alpha.17", "claude": "2.1.334"}
CODEX_WRITERS = {"0.173.0", WRITERS["codex"]}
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
    if metadata.get("cli_version") not in CODEX_WRITERS or metadata.get("model_provider") != "openai":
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
    if row.get("version") != WRITERS["claude"]:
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


def read_file(harness, path, roots, mappings, start, end, issues):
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
            if harness == "codex":
                item["source_version"] = metadata["cli_version"]
                turn = payload.get("root_turn_id") or payload.get("turn_id")
                if isinstance(turn, str) and turn:
                    item["turn"] = digest(harness + ":" + turn)
            observations.append(item)
    if had_snapshot and not had_native:
        issues["snapshot_only"] += 1
    return checksum if matched_activity else None, observations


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
    dated = [run for run in state["runs"] if wanted_time(run["started"], start, end)]
    runs = [run for run in dated if run.get("project") == project
            or (run.get("project") is None and run["worktree"] in authorized)]
    if len(dated) > len(runs):
        issues["excluded_capture_runs"] += len(dated) - len(runs)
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


def build_snapshot(args):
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
            checksum, observed = read_file(harness, path, roots, mappings, args.start, args.end, source_issues)
            if checksum:
                manifest.add(checksum)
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
    args = parser.parse_args(argv)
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
