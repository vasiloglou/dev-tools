"""Check the consistency of two public phase 4 reports against the trial card."""

import json
import re
import sys
from pathlib import Path


EDIT_UNITS = ("phase-1", "phase-2", "roadmap.01")
TURN_UNITS = ("qualification", "interruption", "recovery", *EDIT_UNITS)
REVIEW_UNITS = ("plan", "phase-1", "phase-2", "close")
FIXED = {
    "driver": "codex", "version": "0.177.4", "model": "gpt-6.2-astra",
    "producer": "controller", "reviewer": "gemini-4-neon-high",
    "origin": "A", "target": "B", "unchanged_a": True,
    "corrections": 1, "foreign_credits": 0, "owner_messages": 0,
    "owner_requests": 0, "successor_launches": 0,
    "milestone": "closed", "roadmap": "complete", "next": "02",
}


def require(condition):
    if not condition:
        raise ValueError("invalid report")


def unique_object(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs))
    return obj


def fields(obj, keys):
    require(isinstance(obj, dict) and obj.keys() == set(keys))


def hexadecimal(value, length):
    require(isinstance(value, str) and len(value) == length and re.fullmatch("[0-9a-f]+", value))


def zero(value):
    return type(value) is int and value == 0


def red_green(value):
    require(isinstance(value, list) and all(type(n) is int for n in value) and value == [1, 0])


def ordered_rows(rows, units, keys):
    require(isinstance(rows, list) and len(rows) == len(units))
    for unit, row in zip(units, rows):
        fields(row, keys)
        require(row["unit"] == unit)
        yield unit, row


def check_turns(rows):
    for unit, row in ordered_rows(rows, TURN_UNITS, ("unit", "root", "events", "observed", "shell")):
        require(row["root"] == "B")
        if unit in ("qualification", "interruption"):
            require(row["shell"] is None)
        else:
            require(zero(row["shell"]))

        events = row["events"]
        if unit == "interruption":
            require(events == ["reserved", "entry", "disconnected", "gap"])
            require(row["observed"] is None)
            continue

        require(type(row["observed"]) is int and row["observed"] > 0)
        require(isinstance(events, list) and events[:2] == ["reserved", "entry"])
        require(events[-2:] == ["stop", "completed"])
        edits = events[2:-2]
        require(bool(edits) == (unit in EDIT_UNITS) and all(event == "edit" for event in edits))


def read_report(path):
    report = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    fields(report, (*FIXED, "provider", "candidate", "package", "denials", "turns", "reviews",
                    "records", "checks", "transitions", "roadmap_commit", "attestation"))
    for key, expected in FIXED.items():
        value = report[key]
        require(type(value) is type(expected) and value == expected)
    require(report["provider"] in ("dvtm", "dvtp"))
    for name in ("candidate", "roadmap_commit"):
        hexadecimal(report[name], 40)
    for name in ("package", "attestation"):
        hexadecimal(report[name], 64)

    denials = report["denials"]
    fields(denials, ("provider", "route", "unresolved", "exhausted"))
    for pair in denials.values():
        red_green(pair)
    check_turns(report["turns"])

    for _, row in ordered_rows(report["reviews"], REVIEW_UNITS, ("unit", "verdict", "open", "exit", "sha256")):
        require(row["verdict"] in ("APPROVE", "CHANGES_REQUESTED"))
        require(zero(row["open"]) and zero(row["exit"]))
        hexadecimal(row["sha256"], 64)

    commits = set()
    digests = set()
    for _, row in ordered_rows(report["records"], REVIEW_UNITS, ("unit", "commit", "sha256")):
        hexadecimal(row["commit"], 40)
        hexadecimal(row["sha256"], 64)
        require(row["commit"] not in commits and row["sha256"] not in digests)
        commits.add(row["commit"])
        digests.add(row["sha256"])

    checks = report["checks"]
    fields(checks, (*EDIT_UNITS, "exit", "regression"))
    for unit in EDIT_UNITS:
        red_green(checks[unit])
    require(zero(checks["exit"]) and zero(checks["regression"]))
    require(report["transitions"] == [["phase-1", "phase-2"]])
    return report


def main(paths):
    try:
        require(len(paths) == 2)
        first, second = map(read_report, paths)
        require(first["provider"] != second["provider"])
        require(first["candidate"] == second["candidate"] and first["package"] != second["package"])
    except (ValueError, OSError, RecursionError):
        print("Check both redacted reports against the phase 4 trial card and retry.", file=sys.stderr)
        return 1
    print("Public reports are consistent. The supervisor must verify the private observations.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
