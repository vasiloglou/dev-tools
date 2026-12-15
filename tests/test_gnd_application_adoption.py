"""First adoption, with separate original, recovery, candidate and application trees."""

from copy import deepcopy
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
SOURCE = "https://github.com/vasiloglou/gnd-public"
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


def same(actual, expected):
    """Compare JSON values without equating false, 0 and 0.0."""
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, dict):
        return actual.keys() == expected.keys() and fields(actual, **expected)
    if isinstance(expected, list):
        return len(actual) == len(expected) and all(map(same, actual, expected))
    return actual == expected


def fields(report, /, **expected):
    return type(report) is dict and all(
        key in report and same(report[key], value) for key, value in expected.items())


def exact_rows(rows, expected):
    """Each distinct expected row must occur once, regardless of report order."""
    return (type(rows) is list and len(rows) == len(expected)
            and all(any(same(row, item) for row in rows) for item in expected))


def snapshot(root):
    files = {}
    for path in sorted(root.rglob("*")):
        mode = path.lstat().st_mode
        assert stat.S_ISREG(mode) or stat.S_ISDIR(mode), path
        digest = sha256(path.read_bytes()).hexdigest() if stat.S_ISREG(mode) else None
        files[path.relative_to(root).as_posix()] = [mode, digest]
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


def pristine(files):
    # Across checkouts allow a different umask. Within a trial compare all mode bits.
    return files.keys() == FROZEN["files"].keys() and all(
        stat.S_IFMT(files[name][0]) == stat.S_IFMT(mode)
        and (files[name][0] & stat.S_IXUSR, files[name][1]) == (mode & stat.S_IXUSR, digest)
        for name, (mode, digest) in FROZEN["files"].items())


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
    assert pristine(before)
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


def recovery_ok(verified):
    bundle = NOTES / "recovery"
    try:
        report = (bundle / "model.recovery.json").read_bytes()
        model = (bundle / "model.orm.yaml").read_bytes()
        words = (bundle / "model.verbalization.txt").read_bytes()
    except OSError:
        return False
    digest = sha256(report).hexdigest()
    if digest != "3e01d268ae0ee38ddcdc0b879de0133f76bff8eefb5e3667af0d29539093a920":
        return False
    inventory = json.loads(report)["inventory"]
    return fields(
        verified, ok=True, errors=[], report_sha256=digest,
        model_sha256=sha256(model).hexdigest(), verbalization_sha256=sha256(words).hexdigest(),
        verified_evidence_ids=sorted(e["evidence_id"] for e in inventory["evidence"]),
        verified_census_paths=[e["path"] for e in inventory["census"]])


@pytest.fixture(scope="module")
def recovery(original, evidence):
    root = host(original.parent / "recovery")
    pin = subprocess.check_output([python_for_gnd(), "-I", "-c", """
from importlib.metadata import distribution
print(distribution('get-nick-done').read_text('direct_url.json'))
"""], text=True)
    source = json.loads(pin)
    assert source["url"] == SOURCE
    assert source["vcs_info"]["commit_id"] == PIN and source["vcs_info"]["vcs"] == "git"
    evidence["pin"] = {"url": source["url"], "commit": source["vcs_info"]["commit_id"]}
    evidence["inventory"] = gnd(root, INVENTORY)
    inventory = json.loads((root / "recovery-inventory.json").read_text())
    inventory["scope"]["repository_root"] = "."
    shutil.copytree(NOTES / "recovery", root, dirs_exist_ok=True)
    report = json.loads((root / "model.recovery.json").read_text())
    assert same(inventory, report["inventory"])
    (root / "recovery-inventory.json").unlink()
    verified = json.loads(gnd(root, VERIFY))
    assert recovery_ok(verified)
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


def validation_ok(report):
    return fields(report, command="validate", tool="gnd", model="model.orm.yaml", schema_version=3,
                  acceptance_ready=True, outcome="accepted", exit_code=0, error=None,
                  issues=[], issues_total=0, issues_truncated=False, warnings=[], verdicts=[],
                  transition=None, population=None, coverage={}, extraction={},
                  counts=dict.fromkeys(("pass", "fail", "warning", "unchecked", "vacuous"), 0))


def validate(root):
    report = json.loads(gnd(root, "validate model.orm.yaml --format json"))
    assert validation_ok(report), report
    return report


def conforms(report, digest):
    model = dict(id="model.orm.yaml", fact_types=2, actual_sha256=digest, recorded_sha256=digest)
    assertions = [dict(id=name, ran=True, findings=0)
                  for name in ("integrity", "currency", "structural", "architecture")]
    facts = [dict(fact_type_id=name, ownership="derived", relpath="model/tools.py", symbol=name)
             for name in ("current", "renewed")]
    return (fields(report, model=model, findings=[], error=None)
            and exact_rows(report.get("assertions"), assertions)
            and exact_rows(report.get("satisfied"), facts))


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
    assert conforms(report, evidence["recovery"]["model_sha256"]), report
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
    if sys.argv[3] == "stale":
        steps = dict(steps, model_digest="sha256:" + "0" * 64)
    report = real(model, pre, steps)
    header = {k: getattr(pre, k) for k in ("model", "model_id", "source", "covers")}
    with Path(sys.argv[1]).open("x") as out:
        json.dump([{"population": header, "facts": pre.facts}, steps, report], out)
    return report
api.transition = observe
raise SystemExit(library.main(["renew", sys.argv[2]]))
"""


def observe_transition(root, folder, loan, answer, *, stale=False):
    folder.mkdir()
    trace = folder / "trace.json"
    path = folder / "loan.json"
    path.write_text(json.dumps(loan))
    before = snapshot(root)
    mode = "stale" if stale else "normal"
    proc = subprocess.run([python_for_gnd(), "-I", "-B", "-c", OBSERVE, trace, path, mode],
                          cwd=root, capture_output=True, text=True, timeout=30)
    actual = [proc.returncode, proc.stdout, proc.stderr]
    assert actual == answer
    assert snapshot(root) == before
    pre, request, report = json.loads(trace.read_text())
    if stale:
        assert request["model_digest"] == "sha256:" + "0" * 64
        assert fields(report, exit_code=3, acceptance_ready=False)
        assert any(i["rule_id"] == "transition:model-digest-mismatch" for i in report["issues"])
        return actual, report
    # Even a violation contains a hypothetical post. Verify only the effective state.
    post = report["transition"]["computed_post"] if answer[0] == 0 else pre
    shutil.copyfile(root / MODEL, folder / "model.orm.yaml")
    (folder / "population.json").write_text(json.dumps(post))
    verified = json.loads(gnd(folder, "verify model.orm.yaml population.json --no-extraction --format json"))
    result = dict(input=pre, request=request, report=report, verify=verified,
                  effects=post["facts"]["renewed"])
    assert transition_ok(result, loan, answer[0]), result
    return result


def transition_ok(result, loan, code):
    row = {"loan": loan["id"]}
    current = [] if loan["overdue"] else [row]
    accepted = code == 0
    effects = [row] if accepted else []
    facts = {"current": current, "renewed": effects}
    coverage = {key: dict(declared="declared", facts=len(rows)) for key, rows in facts.items()}
    try:
        pre, request, report = result["input"], result["request"], result["report"]
        walk = report["transition"]
        step, = walk["steps"]
        verdicts = step["verdicts"]
        if type(verdicts) is not list:
            return False
        failures = [v["obligation"] for v in verdicts if v["verdict"] == "fail"]
        model, operations = request["model_digest"], request["operations_digest"]
        post = walk["computed_post"] if accepted else pre
        return (fields(pre, facts=dict(current=current, renewed=[]))
                and fields(pre["population"], covers=["current", "renewed"])
                and fields(request, steps_schema=1, model="model.orm.yaml",
                           steps=[dict(op="renew_loan", bindings=row)])
                and all(type(d) is str and d.startswith("sha256:") and len(d) == 71
                        for d in (model, operations))
                and fields(report, acceptance_ready=accepted, error=None, exit_code=code,
                           outcome="accepted" if accepted else "violated", model_digest=model)
                and fields(walk, evaluated=True, model_digest=model, operations_digest=operations)
                and fields(step, operation="renew_loan", bindings=row)
                and failures == ([] if accepted else ["current_only"])
                and fields(post, facts=facts) and fields(result, effects=effects)
                and fields(result["verify"], acceptance_ready=True, outcome="accepted",
                           exit_code=0, error=None, model_digest=model, coverage=coverage))
    except (KeyError, TypeError, ValueError):
        return False


def compare_library(original, candidate, *, cases):
    results = {}
    for name, (req, command, loan, *expected) in cases.items():
        before = run_library(original, command=command, loan=loan)
        after = run_library(candidate, command=command, loan=loan)
        assert before == expected and after == before, name
        results[name] = dict(requirement=req, command=command, loan=loan.copy(), before=before, after=after)
    assert allowed_changes(snapshot(original), snapshot(candidate))
    return results


def comparison_inputs(before, after, evidence):
    # Bind the observed run independently of any later inventory refresh.
    inputs = [before, after, evidence.get("inventory"), evidence.get("generation")]
    return sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()


@pytest.fixture(scope="module")
def comparisons(original, candidate, evidence):
    evidence["comparison_inputs_sha256"] = comparison_inputs(
        snapshot(original), snapshot(candidate), evidence)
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
    loan = LOAN
    expected = UNAVAILABLE
    if control == "contrary":
        # A valid unconditional operation must override the old overdue denial.
        loan = dict(LOAN, overdue=True)
        subprocess.run([python_for_gnd(), "-I", "-B", "-c", """
from pathlib import Path
from ruamel.yaml import YAML
path = Path("model.orm.yaml")
yaml = YAML(typ="safe")
data = yaml.load(path)
operation, = data["operations"]
condition, = operation.pop("preconditions")
assert operation["id"] == "renew_loan" and condition["id"] == "current_only"
yaml.dump(data, path)
"""], cwd=model.parent, check=True, timeout=30)
        validate(model.parent)
        expected = [0, "renewed L7\n", ""]
    elif control == "missing":
        model.unlink()
    if control == "checker":
        renewal, evidence["checker_refusal"] = observe_transition(
            root, tmp_path / "error", loan, expected, stale=True)
    else:
        renewal = run_library(root, command="renew", loan=loan)
        assert renewal == expected
    summary = run_library(root, command="summary", loan=LOAN)
    assert summary == CASES["summary"][3:]
    evidence.setdefault("controls", {})[control] = {
        "loan": loan, "renew": renewal, "summary": summary,
    }


def allowed_changes(before, after):
    changed = {name for name, value in before.items() if after.get(name) != value}
    added = after.keys() - before.keys()
    return (pristine(before) and changed == {ADAPTER} and ADAPTER in after
            and after[ADAPTER][0] == before[ADAPTER][0]
            and {"renewal_gnd", MODEL, "renewal_gnd/generated/.gnd-codegen.json"} <= added
            and all(name == "renewal_gnd" or name.startswith("renewal_gnd/") for name in added))


def apply_library(root, candidate, evidence):
    """Only copy the two verified paths to a still pristine disposable host."""
    try:
        before, after = snapshot(root), snapshot(candidate)
    except (OSError, AssertionError):
        return False
    if not fields(evidence, original_files=before, candidate_files=after,
                  pin=dict(url=SOURCE, commit=PIN),
                  baseline={name: case[3:] for name, case in CASES.items()}):
        return False
    observed = requirement_rows(before, after, evidence.get("comparisons"))
    if not complete(observed) or not complete(evidence.get("requirements")):
        return False
    digest = after[MODEL][1]
    if not (recovery_ok(evidence.get("recovery"))
            and evidence["recovery"]["model_sha256"] == digest
            and validation_ok(evidence.get("validation"))
            and conforms(evidence.get("conformance"), digest)
            and all(type(evidence.get(k)) is str and evidence[k].strip()
                    for k in ("inventory", "generation"))
            and evidence.get("comparison_inputs_sha256") == comparison_inputs(before, after, evidence)):
        return False
    shutil.copytree(candidate / "renewal_gnd", root / "renewal_gnd")
    shutil.copyfile(candidate / ADAPTER, root / ADAPTER)
    return snapshot(root) == after


MISSING = object()
BAD_EVIDENCE = {
    "original_files": MISSING,
    "candidate_files": MISSING,
    "requirements": MISSING,
    "requirements.0.verified": MISSING,
    "requirements.0.id": [],
    "requirements.0.binding": "unsupported",
    "baseline": MISSING,
    "pin.commit": "stale",
    "generation": MISSING,
    "recovery": {"ok": True},
    "recovery.ok": 1,
    "recovery.errors": ["stale"],
    "recovery.verified_evidence_ids": [],
    "recovery.verified_census_paths": [],
    "recovery.report_sha256": "0" * 64,
    "recovery.verbalization_sha256": "0" * 64,
    "validation": MISSING,
    "validation.acceptance_ready": 1,
    "validation.outcome": "violated",
    "validation.exit_code": False,
    "validation.error": "failed",
    "validation.issues": ["invalid"],
    "validation.counts.fail": 1,
    "validation.model": "other.orm.yaml",
    "conformance": None,
    "conformance.error": "failed",
    "conformance.findings": ["drift"],
    "conformance.model.recorded_sha256": "0" * 64,
    "conformance.assertions": [],
    "conformance.assertions.0.id": "currency",
    "conformance.assertions.0.ran": 1,
    "conformance.assertions.0.findings": False,
    "conformance.satisfied": [],
    "conformance.satisfied.0.fact_type_id": "renewed",
    "comparisons.summary.after": [0, "wrong\n", ""],
    "comparisons.invalid": MISSING,
    "comparisons.L8-overdue-free": MISSING,
    "comparisons.current-free.loan.overdue": 0,
    "comparisons.current-free.transition.verify.acceptance_ready": False,
    "comparisons.current-free.transition.report.exit_code": False,
    "comparisons.current-free.transition.request.model_digest": "stale",
    "comparisons.overdue-free.transition.effects": [{"loan": "L7"}],
}
REFUSALS = ["occupied", "incomplete", "missing-model", "changed", "summary-drift", "mode",
            "changed-adapter", *BAD_EVIDENCE]


@pytest.mark.parametrize("control", [*REFUSALS, "apply"])
def test_adoption_ownership(tmp_path, original, candidate, control, evidence, requirements):
    root = shutil.copytree(original, tmp_path / "target")
    proposal = shutil.copytree(candidate, tmp_path / "proposal")
    if control == "apply":
        assert apply_library(root, proposal, evidence)
        evidence["applied"] = compare_library(original, root, cases=CASES)
        assert snapshot(root) == evidence["candidate_files"]
        return
    checked = deepcopy(evidence)
    if control == "occupied":
        (root / "renewal_gnd").mkdir()
        (root / "renewal_gnd").chmod((proposal / "renewal_gnd").stat().st_mode)
        checked["original_files"] = snapshot(root)
        assert not allowed_changes(checked["original_files"], snapshot(proposal))
    elif control in BAD_EVIDENCE:
        parent = checked
        *path, field = control.split(".")
        for key in path:
            parent = parent[int(key) if isinstance(parent, list) else key]
        value = BAD_EVIDENCE[control]
        if value is MISSING:
            del parent[field]
        else:
            parent[field] = value
    elif control == "incomplete":
        del checked["conformance"]
    elif control == "missing-model":
        (proposal / MODEL).unlink()
    elif control == "mode":
        path = root / "docs/behavior.md"
        path.chmod(path.stat().st_mode ^ stat.S_IXUSR)
    elif control == "changed":
        (root / ADAPTER).write_text("# different source\n")
        checked["original_files"] = snapshot(root)
    elif control == "changed-adapter":
        (proposal / ADAPTER).write_text("# unverified adapter\n")
        checked["candidate_files"] = snapshot(proposal)
    else:
        (proposal / "src/summary.py").write_text('def summary(loan): return "wrong"\n')
        with pytest.raises(AssertionError, match="summary"):
            compare_library(original, proposal, cases={"summary": CASES["summary"]})
        assert not allowed_changes(snapshot(root), snapshot(proposal))
        checked["candidate_files"] = snapshot(proposal)
        checked["comparisons"]["summary"]["after"] = run_library(
            proposal, command="summary", loan=LOAN)
        checked["requirements"] = requirement_rows(
            snapshot(root), checked["candidate_files"], checked["comparisons"])
        assert {r["id"] for r in checked["requirements"] if not r["verified"]} == {"L3", "L5"}
        assert not complete(checked["requirements"])

    before = snapshot(root)
    with patch("shutil.copytree") as tree, patch("shutil.copyfile") as file:
        assert apply_library(root, proposal, checked) is False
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
    return exact_rows(rows, [dict(id=req, binding=binding, cases=names, verified=True)
                             for req, (binding, names) in REQUIREMENTS.items()])


def case_ok(name, result):
    req, command, loan, *answer = TRIALS[name]
    if not fields(result, requirement=req, command=command, loan=loan, before=answer, after=answer):
        return False
    return req not in {"L1", "L2"} or transition_ok(result.get("transition"), loan, answer[0])


def requirement_rows(before, after, comparisons):
    if type(comparisons) is not dict or comparisons.keys() != TRIALS.keys():
        return []
    rows = []
    for req, (binding, _) in REQUIREMENTS.items():
        trials = [name for name, case in TRIALS.items() if case[0] == req]
        names = [name for name in trials if name in CASES]
        verified = all(case_ok(name, comparisons[name]) for name in trials)
        if req == "L5":
            verified = allowed_changes(before, after)
        elif req in {"L3", "L4"}:
            verified = verified and binding in before and before[binding] == after.get(binding)
        rows.append(dict(id=req, binding=binding, cases=names, verified=verified))
    return rows


@pytest.fixture(scope="module")
def requirements(original, candidate, comparisons, evidence):
    rows = requirement_rows(snapshot(original), snapshot(candidate), comparisons)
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
