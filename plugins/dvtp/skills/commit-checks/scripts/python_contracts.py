"""Select and replay project-owned Python safety contracts on immutable Git input."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from check import git
from reach_evidence import Snapshot, digest, safe
from reach_gate import blob, commit, merge_base

POLICY = ".devtools/python-safety.json"
PYTEST_CONFIG = ("pytest.toml", ".pytest.toml", "pytest.ini", ".pytest.ini", "pyproject.toml", "tox.ini", "setup.cfg")
GLOBAL_INPUTS = (*PYTEST_CONFIG, "uv.lock", "requirements.txt", "requirements.lock",
                 ".python-version")
CASE_FIELDS = {"id", "owner", "promise", "nodeid", "watch", "inputs", "required"}


def policy(raw):
    """Validate the entire policy before treating a missing case as a retirement."""
    if raw is None:
        return {}, []
    data = json.loads(raw)
    if (not isinstance(data, dict) or type(data.get("version")) is not int or data["version"] != 1
            or set(data) - {"version", "contracts", "amendments"}):
        raise ValueError("expected Python safety policy version 1")
    cases, grants = data.get("contracts"), data.get("amendments", [])
    if not isinstance(cases, list) or not isinstance(grants, list):
        raise ValueError("contracts and amendments must be arrays")
    accepted = {}
    for case in cases:
        if not isinstance(case, dict) or set(case) != CASE_FIELDS:
            raise ValueError("invalid contract fields")
        for field in ("id", "owner", "promise", "nodeid"):
            if not isinstance(case[field], str) or not case[field].strip():
                raise ValueError(f"missing contract {field}")
        if case["id"] in accepted or type(case["required"]) is not bool:
            raise ValueError(f"duplicate ID or invalid requirement: {case['id']}")
        file, _, test = case["nodeid"].partition("::")
        if not test or not safe(file).is_relative_to("tests") or Path(file).suffix != ".py":
            raise ValueError("nodeid must name an explicit pytest case under tests/")
        for field in ("watch", "inputs"):
            values = case[field]
            if (not isinstance(values, list) or not values or
                    any(str(safe(item)) != item for item in values) or len(set(values)) != len(values)):
                raise ValueError(f"{field} must list unique normalized repository-relative paths")
        if file not in case["inputs"]:
            raise ValueError("the pytest case file must be an accepted input")
        accepted[case["id"]] = case
    for grant in grants:
        if (not isinstance(grant, dict) or set(grant) != {"id", "prior", "replacement"}
                or grant["id"] not in accepted or any(
                    not isinstance(grant[field], str) or not re.fullmatch("[0-9a-f]{64}", grant[field])
                    for field in ("prior", "replacement"))):
            raise ValueError("invalid protected amendment")
    return accepted, grants


def tree_files(repo, rev):
    files = {}
    for entry in git(repo, "ls-tree", "-rz", rev).split(b"\0"):
        if entry:
            meta, raw = entry.split(b"\t", 1)
            mode, _, oid = meta.decode().split()
            files[os.fsdecode(raw)] = (mode, oid)
    return files


def within(name, roots):
    return any(Path(name).is_relative_to(root) for root in roots)


def controls(case):
    path = Path(case["nodeid"].partition("::")[0])
    return {*case["inputs"], *PYTEST_CONFIG,
            *(str(parent / "conftest.py") for parent in path.parents)}


def case_digest(case, tree):
    if case is None:
        return digest(None)
    return digest([case, {name: tree.get(name) for name in controls(case)}])


def optional_prior(path):
    if path is None:
        return {}
    data = json.loads(path.read_bytes())
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("cases"), list):
        raise ValueError("prior report is not a Python safety result")
    return {row["id"]: row.get("binding") for row in data["cases"] if isinstance(row, dict) and "id" in row}


def replay(repo, source, accepted_rev, case, controls_to_replace, product_files, python, area):
    """Use base-pinned test files and configuration with candidate product bytes."""
    started = time.monotonic()
    home, scratch = area / "home", area / "tmp"
    home.mkdir()
    scratch.mkdir()
    environment = {
        "PATH": os.defpath,
        "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1",
        "HOME": str(home),
        "TMPDIR": str(scratch),
    }
    args = []
    runtime = None
    try:
        runtime = subprocess.run([python, "-I", "--version"], capture_output=True, text=True,
                                 env=environment, timeout=10, check=True).stdout.strip()
        project = area / "project"
        shutil.copytree(source, project)
        for path in product_files:
            if Path(path).parts[0] == "tests":
                (project / safe(path)).unlink(missing_ok=True)
        for path in sorted(controls_to_replace):
            item = project / safe(path)
            item.unlink(missing_ok=True)
            if path not in controls(case):
                continue
            raw = blob(repo, accepted_rev, path, path in case["inputs"])
            if raw is not None:
                item.parent.mkdir(parents=True, exist_ok=True)
                item.write_bytes(raw)
        config = next((project / name for name in PYTEST_CONFIG if (project / name).is_file()), None)
        if config is None:
            config = project / "pytest.ini"
            config.write_text("[pytest]\n", encoding="utf-8")
        junit = area / "result.xml"
        args = [python, "-I", "-B", "-m", "pytest", "-q", "-c", str(config),
                "--confcutdir", str(project), "-o", f"pythonpath={project}",
                "--junitxml", str(junit), "--", case["nodeid"]]
        result = subprocess.run(args, cwd=project, env=environment, stdin=subprocess.DEVNULL,
                                capture_output=True, text=True, timeout=30)
        tests = ElementTree.parse(junit).findall(".//testcase")
        _, _, selector = case["nodeid"].partition("::")
        qualifier, parameters, suffix = selector.partition("[")
        expected_name = qualifier.rsplit("::", 1)[-1] + parameters + suffix
        if (len(tests) != 1 or tests[0].get("name") != expected_name
                or tests[0].find("skipped") is not None or tests[0].find("error") is not None):
            verdict = "unverified"
        elif result.returncode == 0 and tests[0].find("failure") is None:
            verdict = "satisfied"
        elif result.returncode == 1 and tests[0].find("failure") is not None:
            verdict = "violation"
        else:
            verdict = "unverified"
        return {"result": verdict, "exit": result.returncode, "runtime": runtime, "command": args,
                "collected": len(tests), "executed": int(verdict in ("satisfied", "violation")),
                "duration": round(time.monotonic() - started, 6)}
    except (OSError, ValueError, ElementTree.ParseError, subprocess.SubprocessError) as error:
        return {"result": "unverified", "exit": getattr(error, "returncode", None), "runtime": runtime,
                "command": args, "reason": type(error).__name__, "duration": round(time.monotonic() - started, 6)}


def compare(repo, target, head, python, prior=None, inspect=False):
    tip = commit(repo, head)
    target_rev = commit(repo, target)
    base = merge_base(repo, target_rev, tip)
    raw = blob(repo, base, POLICY)
    proposed = blob(repo, tip, POLICY)
    report = {"version": 1, "base": base, "target": target_rev, "head": tip, "selected": 0, "cases": [],
              "collected": 0, "executed": 0, "violations": 0, "unverified": 0}
    if blob(repo, target_rev, POLICY) != raw:
        return 2, report | {"status": "unverified", "reason": "target contract policy changed; reconcile with target and rerun"}
    if raw is None and proposed is None:
        return 0, report | {"status": "disabled"}
    trial = raw is None
    report["policy"] = digest((proposed if trial else raw).decode())
    before, grants = policy(proposed if trial else raw)
    after, _ = policy(proposed)
    old_tree, new_tree = tree_files(repo, base), tree_files(repo, tip)
    if raw is not None and target_rev != base:
        target_tree = tree_files(repo, target_rev)
        if any(case_digest(case, target_tree) != case_digest(case, old_tree) for case in before.values()):
            return 2, report | {"status": "unverified", "reason": "target contract inputs changed; reconcile with target and rerun"}
    accepted_tree = new_tree if trial else old_tree
    for case in before.values():
        for name in case["inputs"]:
            if name not in accepted_tree or accepted_tree[name][0] not in ("100644", "100755"):
                raise ValueError(f"{case['id']}: accepted input must be a tracked regular file: {name}")
    changed = {name for name in old_tree.keys() | new_tree.keys() if old_tree.get(name) != new_tree.get(name)}
    previous = optional_prior(prior)
    runner_digest = digest(Path(__file__).read_text())
    report["runner"] = runner_digest
    status = 0
    with tempfile.TemporaryDirectory(prefix="python-contracts-") as temporary:
        area = Path(temporary).resolve()
        snapshot = None
        for name, accepted in sorted(before.items()):
            candidate = after.get(name)
            old_fingerprint = case_digest(accepted, new_tree if trial else old_tree)
            new_fingerprint = case_digest(candidate, new_tree)
            updated = old_fingerprint != new_fingerprint
            authorized = updated and candidate is not None and {
                "id": name, "prior": old_fingerprint, "replacement": new_fingerprint,
            } in grants
            if not (trial or updated or within_changes(changed, accepted)):
                continue
            pinned = candidate if authorized else accepted
            accepted_rev = tip if trial or authorized else base
            binding = digest([pinned, report["policy"], runner_digest, old_fingerprint, new_fingerprint, python,
                              {p: oid for p, oid in new_tree.items() if within(p, pinned["watch"])
                               or p in GLOBAL_INPUTS or Path(p).name == Path(__file__).name}])
            inherited = previous.get(name)
            row = {"id": name, "owner": pinned["owner"], "required": accepted["required"],
                   "nodeid": pinned["nodeid"], "binding": binding, "accepted_inputs": old_fingerprint,
                   "candidate_inputs": new_fingerprint,
                   "evidence": "unavailable" if inherited is None else "matching hint" if inherited == binding else "stale",
                   "policy_change": "approved" if authorized else "unapproved" if updated else "unchanged"}
            if inspect:
                row.update(result="unverified", reason="current replay required")
            else:
                if snapshot is None:
                    snapshot = Snapshot(repo, tip, area / "candidate", [], [Path(".")])
                control_paths = controls(accepted) | (controls(candidate) if candidate is not None else set())
                directory = area / f"case-{len(report['cases'])}"
                directory.mkdir()
                row.update(replay(repo, snapshot.root, accepted_rev, pinned, control_paths, new_tree, python, directory))
            report["cases"].append(row)
            report["collected"] += row.get("collected", 0)
            report["executed"] += row.get("executed", 0)
            report["violations"] += int(row["result"] == "violation")
            report["unverified"] += int(row["result"] == "unverified")
            if trial and row["result"] == "unverified":
                status = 2
            elif row["required"]:
                outcome = 2 if row["result"] == "unverified" else int(
                    row["result"] == "violation" or row["policy_change"] == "unapproved")
                status = max(status, outcome)
    report["selected"] = len(report["cases"])
    return (0 if trial and status == 1 else status), report | {"status": "trial" if trial else "enforced"}


def within_changes(changed, case):
    return bool(changed.intersection((*GLOBAL_INPUTS, *controls(case)))) or any(
        within(path, case["watch"]) or Path(path).name == Path(__file__).name for path in changed
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    cmd = commands.add_parser("compare")
    cmd.add_argument("--repo", type=Path, default=Path.cwd())
    cmd.add_argument("--target", required=True)
    cmd.add_argument("--head", default="HEAD")
    cmd.add_argument("--python", default=sys.executable)
    cmd.add_argument("--prior", type=Path)
    cmd.add_argument("--inspect", action="store_true")
    args = parser.parse_args(argv)
    try:
        code, result = compare(args.repo.resolve(), args.target, args.head, args.python, args.prior, args.inspect)
    except (OSError, ValueError, TypeError, KeyError, AttributeError, subprocess.SubprocessError) as error:
        code, result = 2, {"version": 1, "status": "unverified", "reason": str(error)}
    print(json.dumps(result, sort_keys=True))
    return code


if __name__ == "__main__":
    sys.exit(main())
