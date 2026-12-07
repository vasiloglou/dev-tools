"""Normalize the synthetic Phase 1 evidence cases and verify the independent key."""

import argparse
import json
import sys
from pathlib import Path


def issue(event, reason):
    fields = ("event_id", "run_id", "session_id", "segment", "request_id", "message_id")
    return {**{field: event[field] for field in fields if field in event}, "reason": reason}


def validate_tokens(tokens):
    if any(type(value) is not int or value < 0 for value in tokens.values() if value is not None):
        raise ValueError("invalid token counter")
    output, reasoning = tokens["output"], tokens["reasoning_output"]
    if output is not None and reasoning is not None and reasoning > output:
        raise ValueError("nested reasoning exceeds output")


def normal_row(case, event, usage, *, terminal=True):
    claude = case["harness"] == "claude"
    read = usage.get("cache_read_input_tokens" if claude else "cached_input_tokens")
    write = usage.get("cache_creation_input_tokens" if claude else "cache_write_input_tokens")
    fresh = usage.get("input_tokens")
    if not claude and fresh is not None:
        fresh = fresh - read - (write or 0) if read is not None else None
    tokens = {
        "fresh_input": fresh,
        "cache_read": read,
        "cache_write": write,
        "output": usage.get("output_tokens") if terminal else None,
        "reasoning_output": usage.get("reasoning_output_tokens") if terminal else None,
    }

    validate_tokens(tokens)
    phases = set(event.get("phases", []))
    phase = next(iter(phases)) if len(phases) == 1 else None
    model = event.get("model") or event.get("declared_model")
    model_basis = "reported" if event.get("model") else "declared" if model else "unknown"
    issues = []
    if len(phases) > 1:
        issues.append("phase_conflict")
    complete = terminal and tokens["fresh_input"] is not None and tokens["output"] is not None
    if not terminal:
        issues.append("nonterminal")
    elif not complete:
        issues.append("incomplete_usage")
    row = {
        "case": case["case"],
        "harness": case["harness"],
        "provider": "anthropic" if claude else "openai",
        "source_version": case["source_version"],
        "timestamp": event["timestamp"],
        "run_id": event["run_id"],
        "session_id": event["session_id"],
        "event_id": event["event_id"],
        "phase_id": phase,
        "evidence_grade": "verified_fixture",
        "issues": issues,
        "model": model,
        "model_basis": model_basis,
        "scope": "phase" if phase else "project" if event.get("project_scope") else "unknown",
        "scope_basis": "explicit" if phase else "corroborated" if event.get("project_scope") else "unknown",
        "usage_basis": "observed" if complete else "partial",
        "tokens": tokens,
    }
    if "rates" in event:
        row["pricing"] = pricing(row, event)
    return row


def pricing(row, event):
    rates = event["rates"]
    tokens = row["tokens"]
    result = {"basis": rates.get("basis"), "micro_usd": None, "status": "priced"}
    if not result["basis"]:
        return {**result, "status": "missing_basis"}
    if row["model_basis"] == "declared":
        return {**result, "status": "unmeasured_model"}
    for field, actual in (
        ("model", row["model"]),
        ("tier", event.get("tier")),
        ("cache_write_ttl", event.get("cache_write_ttl")),
        ("provider", row["provider"]),
    ):
        if field == "cache_write_ttl" and tokens["cache_write"] == 0:
            continue
        rate_field = rates.get(field)
        if actual is None or rate_field is None or actual != rate_field:
            missing = actual is None or rate_field is None
            result["status"] = f"{'missing' if missing else 'unmatched'}_{field}"
            return result
    if any(tokens[kind] is None for kind in ("fresh_input", "cache_read", "cache_write", "output")):
        result["status"] = "missing_usage"
        return result
    buckets = ("fresh_input", "cache_read", "cache_write", "output")
    if any(type(rates.get(kind)) is not int or rates[kind] < 0 for kind in buckets):
        return {**result, "status": "invalid_rate"}
    result["micro_usd"] = sum(tokens[kind] * rates[kind] for kind in buckets)
    return result


def claude_rows(case):
    requests, conflicted = {}, set()
    issues = []
    for event in case["events"]:
        if event.get("inherited"):
            issues.append(issue(event, "inherited"))
            continue
        identity = event["session_id"], event["request_id"], event["message_id"]
        prior = requests.get(identity)
        if prior and prior["terminal"] and event["terminal"]:
            storage_fields = {"event_id", "timestamp"}
            before = {key: value for key, value in prior.items() if key not in storage_fields}
            after = {key: value for key, value in event.items() if key not in storage_fields}
            if json.dumps(before, sort_keys=True) != json.dumps(after, sort_keys=True):
                conflicted.add(identity)
                issues.append(issue(event, "conflicting_copy"))
            elif (event["timestamp"], event["event_id"]) < (prior["timestamp"], prior["event_id"]):
                requests[identity] = event
        elif prior is None or event["terminal"] or not prior["terminal"]:
            requests[identity] = event
    rows = []
    for identity, event in requests.items():
        if identity in conflicted:
            continue
        usage = event.get("usage", {})
        measured_fields = ("input_tokens", "output_tokens", "cache_read_input_tokens",
                           "cache_creation_input_tokens")
        raw = {key: usage.get(key) for key in measured_fields}
        if event["terminal"] is False:
            raw["output_tokens"] = None
        if all(value is None for value in raw.values()):
            issues.append(issue(event, "unavailable"))
            continue
        validate_tokens({**raw, "output": None, "reasoning_output": None})
        rows.append(normal_row(case, event, usage, terminal=event["terminal"]))
    return rows, issues


def reconciles(total, previous, delta):
    if not delta or total.keys() != delta.keys() or (previous and previous.keys() != total.keys()):
        return False
    return all(
        type(value) is int and type(delta[key]) is int
        and delta[key] >= 0 and value - previous.get(key, 0) == delta[key]
        for key, value in total.items()
    )


def codex_rows(case):
    events, conflicts, totals = {}, set(), {}
    rows, issues = [], []
    for event in case["events"]:
        identity = event["session_id"], event["segment"], event["event_id"]
        if identity in events and event != events[identity]:
            conflicts.add(identity)
            issues.append(issue(event, "conflicting_copy"))
        events.setdefault(identity, event)
    invalid_segments = {identity[:2] for identity in conflicts}
    for identity, event in events.items():
        segment = identity[:2]
        if segment in invalid_segments:
            if identity not in conflicts:
                issues.append(issue(event, "conflicted_segment"))
            continue
        if "inherited_from" in event:
            origin = tuple(event["inherited_from"])
            source = events.get(origin)
            if (source is None or origin[:2] in invalid_segments or origin[:2] == segment
                    or "inherited_from" in source
                    or any(event.get(name) != source.get(name) for name in ("total", "delta"))):
                issues.append(issue(event, "unresolved_lineage"))
            else:
                issues.append(issue(event, "inherited"))
            continue
        if event.get("synthetic"):
            issues.append(issue(event, "synthetic"))
            continue
        total = event["total"]
        previous = totals.get(segment, {})
        if total == previous:
            issues.append(issue(event, "repeated_total"))
            continue
        delta = event.get("delta")
        if not reconciles(total, previous, delta):
            issues.append(issue(event, "unreconciled_delta"))
            continue
        totals[segment] = total
        rows.append(normal_row(case, event, delta))
    return rows, issues


def normalize(case):
    rows, issues = claude_rows(case) if case["harness"] == "claude" else codex_rows(case)
    return {
        "case": case["case"],
        "rows": sorted(rows, key=lambda row: (row["run_id"], row["session_id"], row["event_id"])),
        "issues": sorted(issues, key=lambda row: (row["event_id"], row["session_id"], row["reason"])),
    }


def index_cases(cases, label):
    indexed = {}
    for case in cases:
        identity = case["case"]
        if identity in indexed:
            raise ValueError(f"{label}: duplicate case {identity}")
        indexed[identity] = case
    return indexed


def main(argv: list[str] | None = None) -> int:
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=root / "inputs")
    parser.add_argument("--expected", type=Path, default=root / "expected.json")
    parser.add_argument("--mutate", choices=("usage", "scope", "codex", "pricing", "issue"))
    args = parser.parse_args(argv)
    cases = [json.loads(path.read_bytes()) for path in sorted(args.input_dir.glob("*.json"))]
    if args.mutate:
        by_name = {case["case"]: case["events"] for case in cases}
        if args.mutate == "usage":
            by_name["claude-buckets"][0]["usage"]["output_tokens"] += 1
        elif args.mutate == "scope":
            by_name["claude-buckets"][0]["phases"] = ["phase-mutated"]
        elif args.mutate == "codex":
            by_name["codex-buckets"][0]["delta"]["output_tokens"] += 1
        elif args.mutate == "pricing":
            by_name["claude-priced"][0]["rates"]["tier"] = None
        else:
            by_name["claude-interrupted"][1]["session_id"] = "session-mutated"
    try:
        actual = index_cases((normalize(case) for case in cases), "inputs")
        expected = index_cases(json.loads(args.expected.read_bytes()), "answer key")
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    failed = False
    for case_id in sorted(actual.keys() | expected.keys()):
        if actual.get(case_id) != expected.get(case_id):
            actual_rows = actual.get(case_id, {}).get("rows", [])
            expected_rows = expected.get(case_id, {}).get("rows", [])
            changed = [row["event_id"] for row in actual_rows if row not in expected_rows]
            print(f"{case_id}: mismatch ({', '.join(changed) or 'missing row or issue'})", file=sys.stderr)
            failed = True
    if failed:
        return 1
    print(f"{len(expected)} fixture cases match the independently keyed results")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
