"""Capture a bounded Phase 1 dev-tools metadata sample and replay its safe report."""

import argparse
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess

START = datetime(2026, 12, 6, tzinfo=timezone.utc)
STOP = datetime(2026, 12, 7, tzinfo=timezone.utc)
HARNESS = ("codex", "claude")
VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+(?:-(?:alpha|beta|rc)\.[0-9]+)?")
HEX = re.compile(r"[0-9a-f]{64}")
ISSUES = ("unreadable_files", "malformed_rows", "out_of_scope_files", "out_of_scope_rows",
          "unidentified_rows", "unrecognized_version_rows")
SESSION_COUNTS = ("eligible", "sampled", "with_counters", "reported_model", "declared_model",
                  "request_identity", "paired_token_counts", "reasoning_inclusion_flag",
                  "native_usage_record")
REVIEW_COUNTS = ("completed", "failed", "other", "ephemeral")
REVIEWERS = (*HARNESS, "unknown")


def git(*args):
    return subprocess.check_output(["git", *args])


def worktrees():
    return [
        Path(os.fsdecode(item.removeprefix(b"worktree "))).resolve()
        for item in git("worktree", "list", "--porcelain", "-z").split(b"\0")
        if item.startswith(b"worktree ")
    ]


def matched(cwd, roots):
    if not isinstance(cwd, str) or not Path(cwd).is_absolute():
        return False
    return any(Path(cwd).resolve().is_relative_to(root) for root in roots)


def version(value):
    return value if isinstance(value, str) and VERSION.fullmatch(value) else None


def in_window(value):
    if not isinstance(value, str):
        return False
    try:
        time = datetime.fromisoformat(value)
    except ValueError:
        return False
    return time.tzinfo is not None and START <= time < STOP


def counters_present(usage, names):
    return isinstance(usage, dict) and any(
        type(usage.get(name)) is int and usage[name] > 0 for name in names
    )


def files_for(harness, roots):
    if harness == "codex":
        sessions = Path.home() / ".codex/sessions/2026/12"
        candidates = [path for day in ("05", "06", "07")
                      for path in (sessions / day).glob("rollout-*.jsonl")]
    else:
        projects = Path.home() / ".claude/projects"
        folders = {projects / re.sub(r"[^A-Za-z0-9-]", "-", str(tree)) for tree in roots}
        candidates = [path for folder in folders
                      for pattern in ("*.jsonl", "*/subagents/*.jsonl")
                      for path in folder.glob(pattern)]
    return sorted({path for path in candidates if path.is_file() and path.resolve() == path})


def read_trace(path, harness, roots, skipped):
    ids = {}
    source = sha256()
    declared = False
    codex_id = codex_version = None
    try:
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), "rb") as stream:
            for number, raw in enumerate(stream):
                source.update(raw)
                try:
                    row = json.loads(raw)
                except (ValueError, UnicodeError):
                    skipped["malformed_rows"] += 1
                    if harness == "codex" and number == 0:
                        break
                    continue
                if not isinstance(row, dict):
                    skipped["malformed_rows"] += 1
                    continue
                payload = row.get("payload")
                if not isinstance(payload, dict):
                    payload = {}
                if harness == "codex":
                    if number == 0:
                        if row.get("type") != "session_meta" or not matched(payload.get("cwd"), roots):
                            skipped["out_of_scope_files"] += 1
                            break
                        codex_id, codex_version = payload.get("id"), payload.get("cli_version")
                    if row.get("type") == "turn_context":
                        declared = bool(payload.get("model"))
                    if not in_window(row.get("timestamp")):
                        continue
                    event_id, writer = codex_id, codex_version
                    info = payload.get("info") if payload.get("type") == "token_count" else None
                    info = info if isinstance(info, dict) else {}
                    usage = info.get("total_token_usage")
                    counters = counters_present(usage, ("input_tokens", "output_tokens",
                                                        "cached_input_tokens", "cache_write_input_tokens"))
                    reported = False
                    request_identity = bool(info and (payload.get("request_id") or info.get("request_id")))
                    paired_counts = isinstance(usage, dict) and isinstance(info.get("last_token_usage"), dict)
                    reasoning_flag = type(info.get("last_usage_includes_reasoning")) is bool
                    native_record = row.get("type") == "token_usage_record"
                else:
                    if not in_window(row.get("timestamp")):
                        continue
                    if row.get("cwd") is not None and not matched(row["cwd"], roots):
                        skipped["out_of_scope_rows"] += 1
                        continue
                    event_id, writer = row.get("sessionId"), row.get("version")
                    message = row.get("message") if row.get("type") == "assistant" else {}
                    if not isinstance(message, dict):
                        skipped["malformed_rows"] += 1
                        message = {}
                    usage = message.get("usage")
                    counters = counters_present(usage, ("input_tokens", "output_tokens",
                                                        "cache_read_input_tokens",
                                                        "cache_creation_input_tokens"))
                    reported = message.get("model") not in (None, "", "<synthetic>")
                    request_identity = bool(counters and row.get("requestId") and message.get("id"))
                    paired_counts = reasoning_flag = native_record = False
                if not isinstance(event_id, str) or not event_id:
                    skipped["unidentified_rows"] += 1
                    continue
                identity = sha256(event_id.encode()).hexdigest()
                evidence = ids.setdefault(identity, {
                    "fingerprint": identity, "versions": set(), "with_counters": False,
                    **dict.fromkeys(SESSION_COUNTS[3:], False),
                })
                if version(writer):
                    evidence["versions"].add(writer)
                elif writer is not None:
                    skipped["unrecognized_version_rows"] += 1
                evidence["with_counters"] |= counters
                evidence["reported_model"] |= reported
                evidence["declared_model"] |= declared
                evidence["request_identity"] |= request_identity
                evidence["paired_token_counts"] |= paired_counts
                evidence["reasoning_inclusion_flag"] |= reasoning_flag
                evidence["native_usage_record"] |= native_record
    except OSError:
        skipped["unreadable_files"] += 1
        return []
    for evidence in ids.values():
        evidence["sources"] = {source.hexdigest()}
    return list(ids.values())


def review_inventory(base):
    reviews = {harness: dict.fromkeys(REVIEW_COUNTS, 0) for harness in REVIEWERS}
    for raw in git("ls-tree", "-r", "-z", "--name-only", base, "--", ".planning").split(b"\0"):
        path = os.fsdecode(raw)
        if not path.endswith("/run.json") or "/reviews/" not in path:
            continue
        item = json.loads(git("show", f"{base}:{path}"))
        row = reviews.get(item.get("reviewer"), reviews["unknown"])
        status = {"done": "completed", "failed": "failed"}.get(item.get("state"), "other")
        row[status] += 1
        row["ephemeral"] += "--ephemeral" in (item.get("argv") or [])
    return reviews


def capture(path, review_base):
    roots = worktrees()
    snapshot = {"review_inventory": review_inventory(review_base), "review_base": review_base,
                "harnesses": {}}
    for harness in HARNESS:
        paths = files_for(harness, roots)
        skipped = Counter(dict.fromkeys(ISSUES, 0))
        merged = {}
        for candidate in paths:
            for event in read_trace(candidate, harness, roots, skipped):
                prior = merged.setdefault(event["fingerprint"], event)
                for name in SESSION_COUNTS[2:]:
                    prior[name] |= event[name]
                for name in ("versions", "sources"):
                    prior[name].update(event[name])
        selected = [merged[key] for key in sorted(merged)[:64]]
        for event in selected:
            for name in ("versions", "sources"):
                event[name] = sorted(event[name])
        snapshot["harnesses"][harness] = {
            "eligible": len(merged), "sessions": selected, "candidate_files": len(paths),
            "excluded": dict(skipped),
        }
    os.umask(0o077)
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if path.parent.resolve() != path.parent or path.parent.stat().st_mode & 0o077:
        raise ValueError("snapshot directory must be private and use no symlink")
    with path.open("x", encoding="utf-8") as output:
        json.dump(snapshot, output, indent=2, sort_keys=True)
        output.write("\n")


def report(raw):
    snapshot = json.loads(raw)
    results = {}
    for harness, data in snapshot["harnesses"].items():
        sessions = data["sessions"]
        results[harness] = {
            "versions": sorted({version for event in sessions for version in event["versions"]}),
            "candidate_files": data["candidate_files"],
            "excluded": data["excluded"],
            "sessions": {"eligible": data["eligible"], "sampled": len(sessions), **{
                name: sum(event[name] for event in sessions) for name in SESSION_COUNTS[2:]
            }},
        }
    return {"start_utc": START.isoformat(), "stop_utc": STOP.isoformat(),
            "snapshot_sha256": sha256(raw).hexdigest(), "harnesses": results,
            "review_inventory": snapshot["review_inventory"],
            "phase_binding_status": "unsupported",
            "review_usage_join_status": "not_attempted"}


def require_keys(record, fields):
    if set(record) != set(fields):
        raise ValueError("report field outside the allowlist")


def check_counts(record, fields):
    require_keys(record, fields)
    if any(type(value) is not int or value < 0 for value in record.values()):
        raise ValueError("invalid aggregate count")


def check_report(result):
    require_keys(result, ("start_utc", "stop_utc", "snapshot_sha256", "harnesses",
                          "review_inventory", "phase_binding_status", "review_usage_join_status"))
    if result["phase_binding_status"] != "unsupported" or result["review_usage_join_status"] != "not_attempted":
        raise ValueError("invalid measurement status")
    if result["start_utc"] != START.isoformat() or result["stop_utc"] != STOP.isoformat():
        raise ValueError("unexpected dates")
    if not HEX.fullmatch(result["snapshot_sha256"]):
        raise ValueError("invalid snapshot digest")
    require_keys(result["harnesses"], HARNESS)
    require_keys(result["review_inventory"], REVIEWERS)
    for reviewer in REVIEWERS:
        check_counts(result["review_inventory"][reviewer], REVIEW_COUNTS)
    for harness in HARNESS:
        item = result["harnesses"][harness]
        require_keys(item, ("versions", "candidate_files", "excluded", "sessions"))
        check_counts({"candidate_files": item["candidate_files"]}, ("candidate_files",))
        check_counts(item["excluded"], ISSUES)
        check_counts(item["sessions"], SESSION_COUNTS)
        if any(not version(value) for value in item["versions"]):
            raise ValueError("version outside the allowlist")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("capture", "report", "check"):
        sub = commands.add_parser(command)
        sub.add_argument("--snapshot", type=Path, required=True)
        if command == "capture":
            sub.add_argument("--review-base", required=True)
    args = parser.parse_args(argv)
    if args.command == "capture":
        capture(args.snapshot, args.review_base)
        print("Pinned private pilot snapshot")
    else:
        result = report(args.snapshot.read_bytes())
        check_report(result)
        if args.command == "report":
            print(json.dumps(result, indent=2, sort_keys=True))
        else:
            result["harnesses"]["claude"]["private_content_sentinel"] = "fictional prompt"
            try:
                check_report(result)
            except ValueError:
                print("Pilot report meets the allowlist and rejects injected content")
                return 0
            raise ValueError("pilot allowlist accepted injected content")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
