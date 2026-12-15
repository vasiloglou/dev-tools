"""First adoption, with separate original, recovery, candidate and application trees."""

from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
from unittest.mock import patch

import pytest


REPO = Path(__file__).resolve().parents[1]
LIBRARY = REPO / "tests/fixtures/gnd-existing-applications/library"
NOTES = REPO / ".planning/milestones/gnd-application-adoption/notes/phase-1"
BASELINE = NOTES / "baseline.json"
FROZEN = json.loads(BASELINE.read_bytes())
PIN = "391db8dea8f0fd488d1e07fce7fae34d3579bb52"
INVENTORY = "recovery inventory . --source src --tests tests --docs docs --out recovery-inventory.json"
VERIFY = "recovery verify . model.recovery.json --model model.orm.yaml --verbalization model.verbalization.txt"
MODEL = "renewal_gnd/model.orm.yaml"
ADAPTER = "src/renewal.py"
LOAN = {"id": "L7", "overdue": False, "reserved": True}
CASES = FROZEN["cases"]
RENEWALS = ["current-free", "current-reserved", "overdue-free", "overdue-reserved"]
TRIALS = dict(CASES)
for name in RENEWALS:
    req, command, loan, code, out, err = CASES[name]
    TRIALS["L8-" + name] = [req, command, dict(loan, id="L8"), code, out.replace("L7", "L8"), err]
UNAVAILABLE = [2, "", "renewal unavailable\n"]


def snapshot(root):
    files = {}
    for path in sorted(root.rglob("*")):
        mode = path.lstat().st_mode
        assert stat.S_ISREG(mode) or stat.S_ISDIR(mode), path
        digest = sha256(path.read_bytes()).hexdigest() if stat.S_ISREG(mode) else None
        files[str(path.relative_to(root))] = [mode, digest]
    return files


def host(folder):
    # Full-suite collection can leave interpreter caches in the source fixture.
    return shutil.copytree(LIBRARY / "original", folder, symlinks=True,
                           ignore=shutil.ignore_patterns("__pycache__"))


def python_for_gnd():
    executable = shutil.which("gnd")
    assert executable, "Install the GND pin from CONTRIBUTING.md on PATH"
    return Path(executable).resolve().with_name("python")


def run_library(root, *, command, loan):
    """Observe the public command with an identical input file in each tree."""
    python = [python_for_gnd()] if (root / "renewal_gnd").exists() else [sys.executable, "-S"]
    data = json.dumps(loan).encode()
    path = root / "loan.json"
    with path.open("xb") as out:
        out.write(data)
    before = snapshot(root)
    proc = subprocess.run(
        [*python, "-B", "-E", "src/library.py", command, "loan.json"],
        cwd=root, env={"PATH": ""}, capture_output=True, timeout=30,
    )
    assert snapshot(root) == before
    path.unlink()
    return [proc.returncode, proc.stdout.decode(), proc.stderr.decode()]


def baseline(root):
    assert sha256(BASELINE.read_bytes()).hexdigest() == (
        "8f5ef88b34c2eddeac80125b60669591ed082d759b62a45e1083bf571eab942a"
    )
    before = snapshot(root)
    proc = subprocess.run(
        [sys.executable, "-I", "-S", "-B", "tests/test_library.py"],
        env={"PATH": ""}, cwd=root, capture_output=True, text=True, timeout=30,
    )
    assert proc.returncode == 0, proc.stderr
    assert "Ran 3 tests" in proc.stderr and proc.stderr.endswith("OK\n")
    assert snapshot(root) == before
    # A checkout's umask may differ from the freeze. Compare every mode bit within a run.
    assert before.keys() == FROZEN["files"].keys()
    for name, (mode, digest) in before.items():
        old_mode, old_digest = FROZEN["files"][name]
        assert stat.S_IFMT(mode) == stat.S_IFMT(old_mode)
        assert (mode & stat.S_IXUSR, digest) == (old_mode & stat.S_IXUSR, old_digest)
    results = {}
    for name, (_, command, loan, *answer) in CASES.items():
        results[name] = run_library(root, command=command, loan=loan)
        assert results[name] == answer
    return results


@pytest.fixture(scope="module")
def evidence(request):
    results = {"driver_sha256": sha256(Path(__file__).read_bytes()).hexdigest()}
    yield results
    output = os.environ.get("DVT_ADOPTION_EXPORT")
    if output and not request.session.testsfailed:
        assert results["comparisons"].keys() == TRIALS.keys()
        expected = json.loads((NOTES / "case-results.json").read_text())["executed"]
        assert sorted(results["executed"]) == sorted(expected)
        assert results["controls"].keys() == {"contrary", "missing", "checker"}
        assert set(results["refusals"]) == set(REFUSALS)
        assert results["applied"].keys() == CASES.keys() and complete(results["requirements"])
        assert results["recovery_refusals"].keys() == {"missing", "stale"}
        path = Path(output)
        assert path.is_absolute() and not path.resolve().is_relative_to(REPO)
        with path.open("x") as out:
            json.dump(results, out, indent=2, sort_keys=True)
            out.write("\n")


@pytest.fixture(autouse=True)
def executed(request, evidence):
    evidence.setdefault("executed", []).append(request.node.name)


@pytest.fixture(scope="module")
def original(tmp_path_factory, evidence):
    root = host(tmp_path_factory.mktemp("library") / "original")
    evidence["baseline"] = baseline(root)
    evidence["original_files"] = snapshot(root)
    return root


@pytest.mark.parametrize("case", CASES)
def test_adoption_baseline(original, evidence, case):
    assert evidence["baseline"][case] == CASES[case][3:]


@pytest.mark.parametrize("failure", ["missing", "failing"])
def test_required_baseline(tmp_path, failure):
    root = host(tmp_path / "broken")
    if failure == "missing":
        (root / "tests/test_library.py").unlink()
    else:
        (root / ADAPTER).write_text('def renew(loan): return 0, "wrong"\n')
    with pytest.raises(AssertionError):
        baseline(root)


def gnd(root, command, code=0):
    proc = subprocess.run(["gnd", *command.split()], cwd=root, capture_output=True,
                          text=True, timeout=60)
    assert proc.returncode == code, (command, proc.stdout[:1200], proc.stderr[:500])
    return proc.stdout.replace(str(root.resolve()), ".")


@pytest.fixture(scope="module")
def recovery(original, evidence):
    root = host(original.parent / "recovery")
    pin = subprocess.check_output([python_for_gnd(), "-I", "-c", """
from importlib.metadata import distribution
print(distribution('get-nick-done').read_text('direct_url.json'))
"""], text=True)
    source = json.loads(pin)
    assert source["url"] == "https://github.com/vasiloglou/gnd-public"
    assert source["vcs_info"]["commit_id"] == PIN and source["vcs_info"]["vcs"] == "git"
    evidence["pin"] = {"url": source["url"], "commit": source["vcs_info"]["commit_id"]}
    evidence["inventory"] = gnd(root, INVENTORY)
    inventory = json.loads((root / "recovery-inventory.json").read_text())
    inventory["scope"]["repository_root"] = "."
    shutil.copytree(NOTES / "recovery", root, dirs_exist_ok=True)
    report = json.loads((root / "model.recovery.json").read_text())
    assert inventory == report["inventory"]
    (root / "recovery-inventory.json").unlink()
    verified = json.loads(gnd(root, VERIFY))
    assert verified["report_sha256"] == (
        "3e01d268ae0ee38ddcdc0b879de0133f76bff8eefb5e3667af0d29539093a920"
    )
    assert verified["ok"] is True and not verified["errors"]
    assert verified["verified_evidence_ids"] == sorted(e["evidence_id"] for e in inventory["evidence"])
    assert verified["verified_census_paths"] == [e["path"] for e in inventory["census"]]
    assert len(report["modeled_elements"]) == 5
    for claim in report["modeled_elements"] + report["proposals"]:
        assert {"ev-renew-function", "ev-library-test-test"} <= set(claim["evidence_ids"])
    evidence["recovery"] = verified
    return root


def test_adoption_recovery(tmp_path, recovery, evidence):
    stale = shutil.copytree(recovery, tmp_path / "stale")
    with (stale / ADAPTER).open("a") as out:
        out.write("# stale\n")
    refusal = json.loads(gnd(stale, VERIFY, 3))
    assert refusal["ok"] is False and "stale-digest" in refusal["errors"][0]
    missing = shutil.copytree(recovery, tmp_path / "missing")
    (missing / "model.recovery.json").unlink()
    absent = gnd(missing, VERIFY, 66)
    assert "model.recovery.json" in absent
    evidence["recovery_refusals"] = {"stale": refusal, "missing": absent}


def validate(root):
    report = json.loads(gnd(root, "validate model.orm.yaml --format json"))
    assert report["acceptance_ready"] is True and report["outcome"] == "accepted"
    return report


@pytest.fixture(scope="module")
def candidate(original, recovery, evidence):
    root = shutil.copytree(original, original.parent / "candidate")
    overlay = LIBRARY / "adoption"
    assert (overlay / MODEL).read_bytes() == (recovery / "model.orm.yaml").read_bytes()
    shutil.copyfile(overlay / ADAPTER, root / ADAPTER)
    dest = root / "renewal_gnd"
    dest.mkdir()
    shutil.copyfile(overlay / MODEL, root / MODEL)
    evidence["validation"] = validate(dest)
    evidence["generation"] = gnd(dest, "codegen model.orm.yaml --out generated")
    report = json.loads(gnd(dest, "conformance model.orm.yaml generated --format json"))
    assert report["error"] is None and not report["findings"]
    assert {a["id"] for a in report["assertions"]} == {
        "integrity", "currency", "structural", "architecture",
    }
    assert all(a["ran"] is True and a["findings"] == 0 for a in report["assertions"])
    assert {f["fact_type_id"] for f in report["satisfied"]} == {"current", "renewed"}
    assert report["model"]["actual_sha256"] == evidence["recovery"]["model_sha256"]
    evidence["conformance"] = report
    evidence["candidate_files"] = snapshot(root)
    return root


# Repeat the public call under observation. Delegate to the real checker and capture
# its arguments and return value outside the host, before the adapter can format them.
OBSERVE = """
import json, sys
from pathlib import Path
from gnd import api
sys.path.insert(0, "src")
import library
real = api.transition
def observe(model, pre, steps):
    report = real(model, pre, steps)
    header = {k: getattr(pre, k) for k in ("model", "model_id", "source", "covers")}
    with Path(sys.argv[1]).open("x") as out:
        json.dump([{"population": header, "facts": pre.facts}, steps, report], out)
    return report
api.transition = observe
raise SystemExit(library.main(["renew", sys.argv[2]]))
"""


def observe_transition(root, folder, loan, answer):
    folder.mkdir()
    trace = folder / "trace.json"
    path = folder / "loan.json"
    path.write_text(json.dumps(loan))
    before = snapshot(root)
    proc = subprocess.run([python_for_gnd(), "-I", "-B", "-c", OBSERVE, trace, path],
                          cwd=root, capture_output=True, text=True, timeout=30)
    assert [proc.returncode, proc.stdout, proc.stderr] == answer
    assert snapshot(root) == before
    pre, request, report = json.loads(trace.read_text())
    if answer == UNAVAILABLE:
        assert report["exit_code"] == 3 and report["acceptance_ready"] is False
        assert any(i["rule_id"] == "transition:model-digest-mismatch" for i in report["issues"])
        return report
    row = {"loan": loan["id"]}
    current = [] if loan["overdue"] else [row]
    assert pre["facts"] == {"current": current, "renewed": []}
    assert pre["population"]["covers"] == ["current", "renewed"]
    assert request["steps"] == [{"op": "renew_loan", "bindings": row}]
    accepted = answer[0] == 0
    assert report["acceptance_ready"] is accepted
    assert report["outcome"] == ("accepted" if accepted else "violated")
    assert report["exit_code"] == answer[0] and report["error"] is None
    walk = report["transition"]
    step, = walk["steps"]
    assert walk["evaluated"] is True
    assert step["operation"] == "renew_loan" and step["bindings"] == row
    assert walk["operations_digest"] == request["operations_digest"]
    assert walk["model_digest"] == request["model_digest"] == report["model_digest"]
    failures = [v["obligation"] for v in step["verdicts"] if v["verdict"] == "fail"]
    assert failures == ([] if accepted else ["current_only"])
    # Even a violation contains a hypothetical post. Verify only the effective state.
    post = walk["computed_post"] if accepted else pre
    assert post["facts"] == {"current": current, "renewed": [row] if accepted else []}
    shutil.copyfile(root / MODEL, folder / "model.orm.yaml")
    (folder / "population.json").write_text(json.dumps(post))
    verified = json.loads(gnd(folder, "verify model.orm.yaml population.json --no-extraction --format json"))
    assert verified["acceptance_ready"] is True and verified["model_digest"] == report["model_digest"]
    for fact, rows in post["facts"].items():
        assert verified["coverage"][fact] == {"declared": "declared", "facts": len(rows)}
    return {"input": pre, "request": request, "report": report, "verify": verified,
            "effects": post["facts"]["renewed"]}


def compare_library(original, candidate, *, cases):
    results = {}
    for name, (req, command, loan, *expected) in cases.items():
        before = run_library(original, command=command, loan=loan)
        after = run_library(candidate, command=command, loan=loan)
        assert before == expected and after == before, name
        results[name] = dict(requirement=req, command=command, loan=loan, before=before, after=after)
    assert allowed_changes(snapshot(original), snapshot(candidate))
    return results


@pytest.fixture(scope="module")
def comparisons(original, candidate, evidence):
    results = compare_library(original, candidate, cases=TRIALS)
    for name, result in results.items():
        if result["requirement"] in {"L1", "L2"}:
            result["transition"] = observe_transition(
                candidate, original.parent / name, result["loan"], result["after"])
    evidence["comparisons"] = results
    return results


@pytest.mark.parametrize("case", TRIALS)
def test_adoption_equivalence(comparisons, case):
    result = comparisons[case]
    assert result["before"] == result["after"] == TRIALS[case][3:]
    if result["requirement"] in {"L1", "L2"}:
        effects = [{"loan": result["loan"]["id"]}] if result["requirement"] == "L1" else []
        assert result["transition"]["effects"] == effects


@pytest.mark.parametrize("control", ["contrary", "missing", "checker"])
def test_adoption_model_owns_decision(tmp_path, candidate, control, evidence):
    root = shutil.copytree(candidate, tmp_path / control)
    model = root / MODEL
    loan = dict(LOAN, overdue=True)
    expected = UNAVAILABLE
    if control == "contrary":
        # A valid unconditional operation must override the old overdue denial.
        text = model.read_text()
        model.write_text(text[:text.index("    preconditions:")] + text[text.index("    effects:"):])
        validate(model.parent)
        expected = [0, "renewed L7\n", ""]
    elif control == "missing":
        model.unlink()
        loan = LOAN
    else:
        # Make the real checker reject the request by binding it to a stale digest.
        adapter = root / ADAPTER
        adapter.write_text(adapter.read_text().replace(
            '"model_digest": model_digest(model)', '"model_digest": "sha256:" + "0" * 64'))
        loan = LOAN
    renewal = run_library(root, command="renew", loan=loan)
    assert renewal == expected
    if control == "checker":
        evidence["checker_refusal"] = observe_transition(root, tmp_path / "error", loan, renewal)
    summary = run_library(root, command="summary", loan=LOAN)
    assert summary == CASES["summary"][3:]
    evidence.setdefault("controls", {})[control] = {
        "loan": loan, "renew": renewal, "summary": summary,
    }


def allowed_changes(before, after):
    changed = {name for name, value in before.items() if after.get(name) != value}
    added = after.keys() - before.keys()
    return (changed == {ADAPTER} and ADAPTER in after and after[ADAPTER][0] == before[ADAPTER][0]
            and {MODEL, "renewal_gnd/generated/.gnd-codegen.json"} <= added
            and all(name.split("/")[0] == "renewal_gnd" for name in added))


def apply_library(root, candidate, evidence):
    """Only copy the two verified paths to a still pristine disposable host."""
    before, after = snapshot(root), snapshot(candidate)
    if before != evidence["original_files"] or after != evidence["candidate_files"]:
        return False
    if not allowed_changes(before, after) or not complete(evidence["requirements"]):
        return False
    recovery = evidence.get("recovery", {})
    conformance = evidence.get("conformance", {})
    if (not recovery.get("ok") or recovery["model_sha256"] != after[MODEL][1]
            or conformance.get("model", {}).get("actual_sha256") != after[MODEL][1]):
        return False
    shutil.copytree(candidate / "renewal_gnd", root / "renewal_gnd")
    shutil.copyfile(candidate / ADAPTER, root / ADAPTER)
    return snapshot(root) == after


REFUSALS = ["occupied", "incomplete", "missing-model", "changed", "summary-drift", "mode"]


@pytest.mark.parametrize("control", [*REFUSALS, "apply"])
def test_adoption_ownership(tmp_path, original, candidate, control, evidence, requirements):
    root = shutil.copytree(original, tmp_path / "target")
    proposal = shutil.copytree(candidate, tmp_path / "proposal")
    if control == "apply":
        assert apply_library(root, proposal, evidence)
        evidence["applied"] = compare_library(original, root, cases=CASES)
        assert snapshot(root) == evidence["candidate_files"]
        return
    checked = evidence.copy()
    if control == "occupied":
        (root / "renewal_gnd").mkdir()
    elif control == "incomplete":
        del checked["conformance"]
    elif control == "missing-model":
        (proposal / MODEL).unlink()
    elif control == "mode":
        path = root / "docs/behavior.md"
        path.chmod(path.stat().st_mode ^ stat.S_IXUSR)
    elif control == "changed":
        (root / ADAPTER).write_text("# different source\n")
    else:
        (proposal / "src/summary.py").write_text('def summary(loan): return "wrong"\n')
        with pytest.raises(AssertionError, match="summary"):
            compare_library(original, proposal, cases={"summary": CASES["summary"]})
        assert not allowed_changes(snapshot(root), snapshot(proposal))

    before = snapshot(root)
    with patch("shutil.copytree") as tree, patch("shutil.copyfile") as file:
        assert not apply_library(root, proposal, checked)
        tree.assert_not_called()
        file.assert_not_called()
    assert snapshot(root) == before
    evidence.setdefault("refusals", []).append(control)


REQUIREMENTS = {
    "L1": ("renew_loan", RENEWALS[:2]),
    "L2": ("current_only", RENEWALS[2:]),
    "L3": ("src/summary.py", ["summary"]),
    "L4": ("src/library.py", ["invalid"]),
    "L5": ("inventory", []),
}


def complete(rows):
    return (len(rows) == len(REQUIREMENTS)
            and {row["id"] for row in rows} == REQUIREMENTS.keys()
            and all(row["verified"] is True
                    and (row["binding"], row["cases"]) == REQUIREMENTS[row["id"]]
                    for row in rows))


@pytest.fixture(scope="module")
def requirements(original, candidate, comparisons, evidence):
    rows = []
    for req, (binding, _) in REQUIREMENTS.items():
        names = [name for name in CASES if comparisons[name]["requirement"] == req]
        if req == "L5":
            verified = allowed_changes(snapshot(original), snapshot(candidate))
        elif req in {"L1", "L2"}:
            verified = all(comparisons[name]["transition"]["verify"]["acceptance_ready"] for name in names)
        else:
            verified = (candidate / binding).read_bytes() == (original / binding).read_bytes()
        rows.append(dict(id=req, binding=binding, cases=names, verified=verified))
    assert complete(rows)
    evidence["requirements"] = rows
    return rows


def test_adoption_coverage(requirements):
    rows = requirements
    assert complete(rows)
    assert not complete(rows[1:])
    assert not complete([*rows[:-1], rows[0]])
    assert not complete([*rows[:-1], dict(rows[-1], id="L6")])
    assert not complete([dict(rows[0], binding="external predicate"), *rows[1:]])
    assert not complete([dict(rows[0], verified=False), *rows[1:]])
