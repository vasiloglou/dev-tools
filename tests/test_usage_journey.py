"""Offline controls for the phase 4 public report and installed support guidance."""

import hashlib
import json
import re
import runpy
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
REPLAY = ROOT / ".planning/milestones/unattended-phase-progress/notes/phase-4-corpus/replay.py"
GUIDE = "skills/coders/SKILL.md"
SUCCESS = "Public reports are consistent. The supervisor must verify the private observations."
REFUSAL = "Check both redacted reports against the phase 4 trial card and retry."
SUPPORT = (
    "On first use the supervisor qualifies Codex automatically. Later sessions and branches can reuse that result for the same CLI version, user, workspace and model.",
    "Use a protocol-checked Codex CLI with a trusted supervisor in the target checkout. Require measured qualification before implementation.",
    "The owner chat can stay in its original checkout. Native Desktop hook delivery and unattended Claude Code remain unverified.",
    "If qualification fails, leave the gate pending. The owner can explicitly select manual capture.",
    "Recheck approval and remaining capacity before dispatch. A milestone can advance to its next eligible phase.",
    "Roadmap approval covers one selected phase. The next pointer grants no launch authority.",
    "After interruption, reconcile the stopped turn and charges, retain the gap and verify a fresh measured turn.",
)


def digest(label):
    return hashlib.sha256(label.encode()).hexdigest()


def report(provider):
    """Build trial-card inputs independently of the checker or either plugin."""
    units = ("qualification", "interruption", "recovery", "phase-1", "phase-2", "roadmap.01")
    turns = []
    for index, unit in enumerate(units):
        events = ["reserved", "entry"]
        if unit in ("phase-1", "phase-2", "roadmap.01"):
            events.extend(["edit"] * (2 if unit == "phase-2" else 1))
        events.extend(["disconnected", "gap"] if unit == "interruption" else ["stop", "completed"])
        turns.append(dict(unit=unit, root="B", events=events,
                          observed=None if unit == "interruption" else index + 1,
                          shell=None if index < 2 else 0))

    reviewed = ("plan", "phase-1", "phase-2", "close")
    return {
        "provider": provider, "candidate": "a" * 40, "package": digest(provider),
        "driver": "codex", "version": "0.177.4", "model": "gpt-6.2-astra",
        "producer": "controller", "reviewer": "gemini-4-neon-high", "origin": "A", "target": "B",
        "corrections": 1, "foreign_credits": 0, "owner_messages": 0, "owner_requests": 0,
        "successor_launches": 0, "unchanged_a": True,
        "denials": {name: [1, 0] for name in ("provider", "route", "unresolved", "exhausted")},
        "turns": turns,
        "reviews": [dict(unit=u, verdict="CHANGES_REQUESTED" if u == "phase-1" else "APPROVE",
                         open=0, exit=0, sha256=digest(f"{provider}/{u}/opinion")) for u in reviewed],
        "records": [dict(unit=u, commit=digest(f"{provider}/{u}/commit")[:40],
                         sha256=digest(f"{provider}/{u}/record")) for u in reviewed],
        "checks": {"phase-1": [1, 0], "phase-2": [1, 0], "roadmap.01": [1, 0],
                   "exit": 0, "regression": 0},
        "transitions": [["phase-1", "phase-2"]], "milestone": "closed",
        "roadmap": "complete", "next": "02",
        "roadmap_commit": digest(f"{provider}/roadmap/commit")[:40],
        "attestation": digest(f"{provider}/roadmap/attestation"),
    }


def replay(folder, first, second):
    paths = [folder / "DVTM.json", folder / "DVTP.json"]
    for path, data in zip(paths, (first, second)):
        path.write_text(json.dumps(data), encoding="utf-8")
    return run_checker(folder, *paths)


def run_checker(folder, first, second):
    return subprocess.run([sys.executable, "-I", "-B", REPLAY, first, second], cwd=folder,
                          capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)


def refused(result):
    assert result.returncode == 1, result.stderr
    assert result.stdout == ""
    assert result.stderr == REFUSAL + "\n"


def test_consistent_pair_requires_private_verification(tmp_path):
    done = replay(tmp_path, report("dvtm"), report("dvtp"))
    assert done.returncode == 0, done.stderr
    assert done.stdout == SUCCESS + "\n"
    assert done.stderr == ""


@pytest.mark.parametrize("affected", [("dvtm",), ("dvtp",), ("dvtm", "dvtp")],
                         ids=["first-false", "second-false", "both-false"])
def test_original_checkout_must_be_unchanged_for_each_provider(tmp_path, affected):
    reports = {p: report(p) for p in ("dvtm", "dvtp")}
    for provider in affected:
        reports[provider]["unchanged_a"] = False
    refused(replay(tmp_path, reports["dvtm"], reports["dvtp"]))


MISSING = object()
PRIVATE = "synthetic-private-marker"


@pytest.mark.parametrize("path,value", [
    ("candidate", "b" * 40), ("provider", "dvtm"), ("package", digest("dvtm")),
    ("provider", "unbound"), ("package", "A" * 64), ("driver", "claude"),
    ("version", "0.177.3"), ("model", "other"), ("producer", "hook"), ("reviewer", "other"),
    ("origin", "B"), ("target", "A"), ("session_id", PRIVATE), ("attestation", MISSING),
    ("corrections", 2), ("corrections", True), ("foreign_credits", 1),
    ("owner_messages", 1), ("owner_requests", 1), ("successor_launches", 1),
    ("unchanged_a", 1), ("owner_messages", False), ("foreign_credits", 0.0),
    ("denials/provider", MISSING), ("denials/route", MISSING),
    ("denials/unresolved", MISSING), ("denials/exhausted", MISSING),
    ("denials/route/0", 0), ("denials/unresolved/1", 1), ("denials/exhausted/1", False),
    ("denials/provider/0", True), ("denials/trace", PRIVATE), ("denials/route", [1, 0, 0]),
    ("turns/0/root", "A"), ("turns/0/shell", 0), ("turns/1/shell", 0),
    ("turns/1/events", ["reserved", "entry", "stop", "completed"]), ("turns/1/observed", 1),
    ("turns/1", MISSING), ("turns/2", MISSING), ("turns/2/shell", None),
    ("turns/1/observed", MISSING), ("turns/0/shell", MISSING),
    ("turns/2/unit", "interruption"), ("turns/2/observed", None),
    ("turns/2/events", ["reserved", "entry", "stop"]),
    ("turns/2/events", ["reserved", "entry", "completed", "stop"]),
    ("turns/0/events", ["reserved", "entry", "edit", "stop", "completed"]),
    ("turns/3/events", ["reserved", "edit", "entry", "stop", "completed"]),
    ("turns/4/events", ["reserved", "entry", "stop", "edit", "completed"]),
    ("turns/4/observed", 0), ("turns/3/observed", -1), ("turns/5/observed", True),
    ("turns/0/observed", 1.5), ("turns/3/observed", "1"),
    ("turns/4/shell", 1), ("turns/5/shell", False), ("turns/3/prompt", PRIVATE),
    ("turns/3/observed", MISSING), ("turns/5/unit", "roadmap.02"),
    ("reviews/2", MISSING), ("reviews/1/unit", "plan"), ("reviews/3/verdict", "PENDING"),
    ("reviews/3/verdict", MISSING), ("reviews/0/sha256", MISSING),
    ("reviews/2/open", 1), ("reviews/2/open", False), ("reviews/0/exit", 1),
    ("reviews/3/exit", False), ("reviews/3/sha256", "a" * 63), ("reviews/0/opinion", PRIVATE),
    ("records/3", MISSING), ("records/3/unit", "phase-2"), ("records/0/commit", "A" * 40),
    ("records/3/commit", digest("dvtp/plan/commit")[:40]),
    ("records/2/sha256", digest("dvtp/plan/record")),
    ("records/1/sha256", "bad"), ("records/2/message", PRIVATE),
    ("checks/phase-1/0", 0), ("checks/phase-2/1", 1), ("checks/roadmap.01", MISSING),
    ("checks/roadmap.01/0", True), ("checks/phase-1/1", False),
    ("checks/exit", 1), ("checks/regression", 1), ("checks/regression", False),
    ("checks/roadmap.02", [1, 0]), ("transitions", []),
    ("transitions", [["phase-1", "phase-2"], ["roadmap.01", "roadmap.02"]]),
    ("milestone", "open"), ("roadmap", "active"), ("next", 2), ("next", "03"),
    ("roadmap_commit", "0123456"), ("attestation", "g" * 64),
    *[(f"turns/{i}/events", ["reserved", "entry", "stop", "completed"]) for i in (3, 4, 5)],
], ids=lambda v: "missing" if v is MISSING else None)
def test_report_refusal(tmp_path, path, value):
    second = report("dvtp")
    parent = second
    parts = path.split("/")
    for part in parts[:-1]:
        parent = parent[int(part) if isinstance(parent, list) else part]
    key = int(parts[-1]) if isinstance(parent, list) else parts[-1]
    if value is MISSING:
        del parent[key]
    else:
        parent[key] = value
    refused(replay(tmp_path, report("dvtm"), second))


@pytest.mark.parametrize("candidate", ["A" * 40, "deadbee"])
def test_matching_invalid_revisions(tmp_path, candidate):
    reports = [report(p) for p in ("dvtm", "dvtp")]
    for data in reports:
        data["candidate"] = candidate
    refused(replay(tmp_path, *reports))


@pytest.mark.parametrize("section", ["turns", "reviews", "records"])
def test_chronology_even_with_all_units_present(tmp_path, section):
    first = report("dvtm")
    rows = first[section]
    rows[1], rows[2] = rows[2], rows[1]
    refused(replay(tmp_path, first, report("dvtp")))


@pytest.mark.parametrize("section", ["turns", "reviews", "records"])
def test_unapproved_continuation(tmp_path, section):
    second = report("dvtp")
    rows = second[section]
    rows.append(rows[-1] | {"unit": "roadmap.02"})
    refused(replay(tmp_path, report("dvtm"), second))


def test_non_object_report(tmp_path):
    refused(replay(tmp_path, [report("dvtm")], report("dvtp")))


def test_malformed_report_has_redacted_refusal(tmp_path):
    first, second = tmp_path / "DVTM.json", tmp_path / "DVTP.json"
    first.write_text(json.dumps(report("dvtm")), encoding="utf-8")
    second.write_text('{"prompt": "synthetic-private-marker"', encoding="utf-8")
    refused(run_checker(tmp_path, first, second))


class PageText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fragments = []

    def handle_data(self, data):
        self.fragments.append(data)


@pytest.mark.parametrize("page", ["coders", "token-accounting", "milestone", "phase"])
def test_page_explains_bounded_support(page):
    parser = PageText()
    parser.feed((ROOT / "docs" / f"{page}.html").read_text(encoding="utf-8"))
    body = " ".join("".join(parser.fragments).split())
    for sentence in SUPPORT:
        assert sentence in body


@pytest.mark.parametrize("provider", ["dvtm", "dvtp"])
def test_standalone_support_and_reviewed_deletion(provider):
    files = runpy.run_path(str(ROOT / "devtools/build_plugins.py"))["disk_packages"](ROOT)[provider]
    guide = files[GUIDE]
    body = " ".join(guide.data.decode().split())
    for sentence in SUPPORT:
        assert sentence in body

    runner = runpy.run_path(str(ROOT / "devtools/plugin_parity.py"))
    cases, owners, _ = runner["catalog"]()
    guidance = runner["guidance"]
    guidance(files, provider, owners, cases["documents"])
    # Remove just the recovery wording from the checked standalone bytes.
    changed = re.sub(rb"reconcile\s+the\s+stopped\s+turn\s+and\s+charges", b"proceed", guide.data)
    assert changed != guide.data
    with pytest.raises(ValueError, match="unreviewed content") as error:
        guidance(files | {GUIDE: guide._replace(data=changed)}, provider, owners, cases["documents"])
    assert GUIDE in str(error.value)
