"""Reproduce local adoption and timing controls on dev-tools and a small Python project."""

import argparse
import hashlib
import json
from pathlib import Path
import platform
import statistics
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
RUNNER = ROOT / "skills/commit-checks/scripts/python_contracts.py"
WORKLOAD = Path(__file__).with_name("workloads.py")
POLICY = Path(".devtools/python-safety.json")
ROUNDS = 5


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True, stderr=subprocess.PIPE).strip()


def configure(repo):
    git(repo, "config", "user.name", "Python safety example")
    git(repo, "config", "user.email", "python-safety@example.invalid")
    git(repo, "config", "core.hooksPath", str(repo / ".unused-hooks"))


def save(repo, *paths):
    git(repo, "add", "--", *paths)
    git(repo, "commit", "-qm", "Python safety trial input")
    return git(repo, "rev-parse", "HEAD")


def contract(identifier, node, watch):
    return {"id": identifier, "owner": "pilot maintainer", "promise": "Exercise the public failure behaviour",
            "nodeid": node, "inputs": [node.split("::", 1)[0]], "watch": [watch], "required": True}


def write_policy(repo, contracts):
    path = repo / POLICY
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps({"version": 1, "contracts": contracts}, indent=2) + "\n")


def independent(repo):
    repo.mkdir()
    git(repo, "init", "-qb", "main")
    configure(repo)
    (repo / "app.py").write_text("import json\n\n"
        "def read(text):\n    try:\n        return json.loads(text)\n"
        "    except json.JSONDecodeError:\n        return 2\n\n"
        "def publish(path):\n    try:\n        path.write_text('ready')\n"
        "    except OSError:\n        return 2\n    return 0\n")
    (repo / "tests").mkdir()
    (repo / "tests/test_boundary.py").write_text("from app import publish, read\n\n"
        "def test_receipt():\n    assert read('{') == 2\n\n"
        "def test_report(tmp_path):\n    assert publish(tmp_path) == 2\n")
    save(repo, "app.py", "tests/test_boundary.py")
    return [contract("sync.receipt-input", "tests/test_boundary.py::test_receipt", "app.py"),
            contract("reach.report-publication", "tests/test_boundary.py::test_report", "app.py")]


def product(repo, source):
    git(source, "clone", "-q", "--shared", str(source), str(repo))
    configure(repo)
    return [
        contract("sync.receipt-input", "tests/test_sync.py::test_safety_contract_bad_receipt_cli[truncated]", "devtools/sync.py"),
        contract("reach.report-publication", "tests/test_reach_gate.py::test_safety_contract_report_directory",
                 "skills/commit-checks/scripts/reach_gate.py"),
    ]


def change(repo, parent, paths):
    git(repo, "checkout", "--quiet", "--detach", parent)
    for path in paths:
        with (repo / path).open("a", encoding="utf-8") as stream:
            stream.write("\n# Seeded pilot change, same public behaviour.\n")
    return save(repo, *paths)


def compare(repo, python, base, head):
    started = time.monotonic()
    command = [python, "-I", str(RUNNER), "compare", "--repo", str(repo), "--target", base,
               "--head", head, "--python", python]
    done = subprocess.run(command, capture_output=True, text=True, timeout=90)
    elapsed = time.monotonic() - started
    report = json.loads(done.stdout)
    return {"exit": done.returncode, "seconds": round(elapsed, 6),
            "base": base, "head": head, "status": report["status"],
            "selected": report["selected"], "violations": report["violations"],
            "unverified": report["unverified"]}


def timing(repo, python, disabled, enabled, selected, ceiling):
    pairs = []
    for repetition in range(ROUNDS + 1):
        inputs = [("disabled", disabled), ("enabled", enabled)]
        if repetition % 2:
            inputs.reverse()
        pair = {name: compare(repo, python, *endpoints) for name, endpoints in inputs}
        assert pair["disabled"]["status"] == "disabled" and pair["disabled"]["exit"] == 0, pair
        assert pair["enabled"]["selected"] == selected and pair["enabled"]["exit"] == 0, pair
        assert pair["enabled"]["unverified"] == 0, pair
        pair["added_seconds"] = round(pair["enabled"]["seconds"] - pair["disabled"]["seconds"], 6)
        pairs.append(pair)
    median = statistics.median(row["added_seconds"] for row in pairs[1:])
    return {"initial_pair": pairs[0], "warm_pairs": pairs[1:], "median_added_seconds": median,
            "target_seconds": ceiling, "within_target": median <= ceiling}


def trial(repo, python, contracts, source_kind):
    original = git(repo, "rev-parse", "HEAD")
    paths = sorted({path for row in contracts for path in row["watch"]})
    disabled_unrelated = change(repo, original, ["pilot-unrelated.md"])
    disabled_selected = change(repo, original, paths)
    git(repo, "checkout", "--quiet", "--detach", original)
    write_policy(repo, contracts)
    enabled = save(repo, str(POLICY))
    enabled_unrelated = change(repo, enabled, ["pilot-unrelated.md"])
    enabled_selected = change(repo, enabled, paths)
    no_case = timing(repo, python, (original, disabled_unrelated), (enabled, enabled_unrelated), 0, 5)
    direct_cases = timing(repo, python, (original, disabled_selected), (enabled, enabled_selected), 2, 30)
    git(repo, "checkout", "--quiet", "--detach", enabled)
    path = repo / ("devtools/sync.py" if source_kind == "dev-tools" else "app.py")
    data = path.read_text()
    old = "invalid JSON in sync receipt" if source_kind == "dev-tools" else "except json.JSONDecodeError:\n        return 2"
    new = "seeded replacement diagnostic" if source_kind == "dev-tools" else "except json.JSONDecodeError:\n        return 1"
    assert data.count(old) == 1
    path.write_text(data.replace(old, new))
    faulty = save(repo, str(path.relative_to(repo)))
    adopted = compare(repo, python, original, faulty)
    protected = compare(repo, python, enabled, faulty)
    assert (adopted["exit"], adopted["status"], adopted["violations"]) == (0, "trial", 1), adopted
    assert (protected["exit"], protected["status"], protected["violations"]) == (1, "enforced", 1), protected
    return {"source_revision": original, "no_selection": no_case, "two_cases": direct_cases,
            "seeded_trial": adopted, "seeded_required": protected}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=ROOT)
    parser.add_argument("--python", default=sys.executable)
    args = parser.parse_args()
    python = args.python
    if "/" in python:
        python = str(Path(python).absolute())
    with tempfile.TemporaryDirectory(prefix="safety-pilot-") as temporary:
        parent = Path(temporary).resolve()
        devtools = parent / "dev-tools"
        adopter = parent / "independent"
        dev_contracts = product(devtools, args.repo.resolve())
        single_contracts = independent(adopter)
        runs = {"dev-tools": trial(devtools, python, dev_contracts, "dev-tools"),
                "independent": trial(adopter, python, single_contracts, "independent")}
    workloads = {}
    for name in ("deadline", "retention"):
        output = subprocess.check_output([python, str(WORKLOAD), name], text=True, timeout=10)
        workloads[name] = json.loads(output)
    print(json.dumps({"system": platform.platform(), "python": subprocess.check_output(
        [python, "-I", "--version"], text=True, timeout=10).strip(),
        "runner_sha256": hashlib.sha256(RUNNER.read_bytes()).hexdigest(),
        "pilot": runs, "workloads": workloads}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
