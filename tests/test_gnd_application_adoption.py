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
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

import pytest

import test_gnd_existing_applications as extension
from test_gnd_existing_applications import run


REPO = Path(__file__).resolve().parents[1]
LIBRARY = REPO / "tests/fixtures/gnd-existing-applications/library"
NOTES = REPO / ".planning/milestones/gnd-application-adoption/notes/phase-1"
BASELINE = NOTES / "baseline.json"
FROZEN = json.loads(BASELINE.read_bytes())
PIN = json.loads((REPO / "devtools/toolchain.json").read_bytes())["gnd-revision"]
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


def baseline(root, log=None):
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
    if log is not None:
        log["tests"] = dict(argv=["python", *proc.args[1:]], exit=proc.returncode,
                            stdout=proc.stdout, verdict=proc.stderr.splitlines()[-1])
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
    if request.node.originalname.startswith(("test_adoption_", "test_required_baseline")):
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


def gnd(root, command, code=0, log=None):
    proc = subprocess.run(["gnd", *command.split()], cwd=root, capture_output=True,
                          text=True, timeout=60)
    assert proc.returncode == code, (command, proc.stdout[:1200], proc.stderr[:500])
    output = proc.stdout.replace(str(root.resolve()), ".")
    if log is not None:
        log.append(dict(cwd=root.name, argv=proc.args, exit=proc.returncode, stdout=output,
                        stderr=proc.stderr.replace(str(root.resolve()), ".")))
    return output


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
    return recover_library(original, evidence)


def recover_library(original, evidence):
    root = shutil.copytree(original, original.parent / "recovery")
    pin = subprocess.check_output([python_for_gnd(), "-I", "-c", """
from importlib.metadata import distribution
print(distribution('get-nick-done').read_text('direct_url.json'))
"""], text=True)
    source = json.loads(pin)
    assert source["url"] == SOURCE
    assert source["vcs_info"]["commit_id"] == PIN and source["vcs_info"]["vcs"] == "git"
    evidence["pin"] = {"url": source["url"], "commit": source["vcs_info"]["commit_id"]}
    evidence["inventory"] = gnd(root, INVENTORY, log=evidence.get("commands"))
    inventory = json.loads((root / "recovery-inventory.json").read_text())
    inventory["scope"]["repository_root"] = "."
    shutil.copytree(NOTES / "recovery", root, dirs_exist_ok=True)
    report = json.loads((root / "model.recovery.json").read_text())
    assert same(inventory, report["inventory"])
    (root / "recovery-inventory.json").unlink()
    verified = json.loads(gnd(root, VERIFY, log=evidence.get("commands")))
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


def validate(root, log=None):
    report = json.loads(gnd(root, "validate model.orm.yaml --format json", log=log))
    assert validation_ok(report), report
    return report


def conforms(report, digest, names=("current", "renewed")):
    model = dict(id="model.orm.yaml", fact_types=len(names), actual_sha256=digest, recorded_sha256=digest)
    assertions = [dict(id=name, ran=True, findings=0)
                  for name in ("integrity", "currency", "structural", "architecture")]
    facts = [dict(fact_type_id=name, ownership="derived", relpath="model/tools.py", symbol=name)
             for name in names]
    return (fields(report, model=model, findings=[], error=None)
            and exact_rows(report.get("assertions"), assertions)
            and exact_rows(report.get("satisfied"), facts))


@pytest.fixture(scope="module")
def candidate(original, recovery, evidence):
    return integrate_library(original, recovery, evidence)


def integrate_library(original, recovery, evidence):
    root = shutil.copytree(original, original.parent / "candidate")
    overlay = LIBRARY / "adoption"
    assert (overlay / MODEL).read_bytes() == (recovery / "model.orm.yaml").read_bytes()
    shutil.copyfile(overlay / ADAPTER, root / ADAPTER)
    dest = root / "renewal_gnd"
    dest.mkdir()
    shutil.copyfile(overlay / MODEL, root / MODEL)
    log = evidence.get("commands")
    evidence["validation"] = validate(dest, log)
    evidence["generation"] = gnd(dest, "codegen model.orm.yaml --out generated", log=log)
    report = json.loads(gnd(dest, "conformance model.orm.yaml generated --format json", log=log))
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
from gnd.model import load_model
from gnd.transition import model_digest, operations_digest
sys.path.insert(0, "src")
import library
expected = load_model(Path("renewal_gnd/model.orm.yaml"))
real = api.transition
def observe(model, pre, steps):
    assert steps["model_digest"] == model_digest(expected)
    assert steps["operations_digest"] == operations_digest(expected.operations)
    if sys.argv[3] == "stale":
        steps = dict(steps, model_digest="sha256:" + "0" * 64)
    report = real(model, pre, steps)
    if sys.argv[3] == "reverse":
        report["transition"]["steps"][0]["verdicts"].reverse()
    header = {k: getattr(pre, k) for k in ("model", "model_id", "source", "covers")}
    with Path(sys.argv[1]).open("x") as out:
        json.dump([{"population": header, "facts": pre.facts}, steps, report], out)
    return report
api.transition = observe
raise SystemExit(library.main(["renew", sys.argv[2]]))
"""


def observe_transition(root, folder, loan, answer, *, stale=False, policy=False, reverse=False):
    folder.mkdir()
    trace = folder / "trace.json"
    path = folder / "loan.json"
    path.write_text(json.dumps(loan))
    before = snapshot(root)
    mode = "stale" if stale else "reverse" if reverse else "normal"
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
    # The public command publishes via stdout. A denied hypothetical post stays private.
    published = actual == [0, f"renewed {loan['id']}\n", ""]
    post = report["transition"]["computed_post"] if published else pre
    shutil.copyfile(root / MODEL, folder / "model.orm.yaml")
    (folder / "population.json").write_text(json.dumps(post))
    verify = "verify model.orm.yaml population.json --no-extraction --format json"
    verified = json.loads(gnd(folder, verify))
    result = dict(input=pre, request=request, report=report, verify=verified,
                  observe=mode, result=actual, verify_argv=["gnd", *verify.split()],
                  effects=[{"loan": loan["id"]}] if published else [])
    assert transition_ok(result, loan, answer[0], policy=policy), result
    return result


def transition_ok(result, loan, code, *, policy=False):
    if type(code) is not int or code not in (0, 1):
        return False
    row = {"loan": loan["id"]}
    current = [] if loan["overdue"] else [row]
    accepted = code == 0
    effects = [row] if accepted else []
    facts = {"current": current, "renewed": effects}
    op = "renew_available" if policy else "renew_loan"
    expected = [] if current else [("requires_current" if policy else "current_only", "current")]
    if policy:
        facts["unreserved"] = [] if loan["reserved"] else [row]
        if loan["reserved"]:
            expected.append(("requires_unreserved", "unreserved"))
    coverage = {key: dict(declared="declared", facts=len(rows)) for key, rows in facts.items()}
    try:
        pre, request, report = result["input"], result["request"], result["report"]
        walk = report["transition"]
        step, = walk["steps"]
        verdicts = step["verdicts"]
        if type(walk["steps"]) is not list or type(verdicts) is not list:
            return False
        failures = [(v["obligation"], v["fact_type"]) for v in verdicts
                    if v["verdict"] == "fail" and v["kind"] == "precondition"]
        model, operations = request["model_digest"], request["operations_digest"]
        post = walk["computed_post"] if accepted else pre
        return (fields(pre, facts=dict(facts, renewed=[]))
                and fields(pre["population"], covers=list(facts))
                and fields(request, steps_schema=1, model="model.orm.yaml",
                           steps=[dict(op=op, bindings=row)])
                and all(type(d) is str and d.startswith("sha256:") and len(d) == 71
                        for d in (model, operations))
                and fields(report, acceptance_ready=accepted, error=None, exit_code=code,
                           outcome="accepted" if accepted else "violated", model_digest=model)
                and fields(walk, evaluated=True, model_digest=model, operations_digest=operations)
                and fields(step, operation=op, bindings=row)
                and accepted == (not expected) and len(verdicts) == len(expected)
                and sorted(failures) == expected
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
        argv = ["-B", "-E", "src/library.py", command, "loan.json"]
        results[name] = dict(requirement=req, command=command, loan=loan.copy(), before=before, after=after,
                             original_argv=["python", "-S", *argv], candidate_argv=["python", *argv])
    assert allowed_changes(snapshot(original), snapshot(candidate))
    return results


def comparison_inputs(before, after, evidence):
    # Bind the observed run independently of any later inventory refresh.
    inputs = [before, after, evidence.get("inventory"), evidence.get("generation")]
    return sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()


@pytest.fixture(scope="module")
def comparisons(original, candidate, evidence):
    return compare_recovery(original, candidate, evidence)


def compare_recovery(original, candidate, evidence):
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


@pytest.mark.parametrize("plugin", extension.PLUGINS)
def test_installed_adoption_policy(tmp_path, plugin):
    package, _ = extension.installed_skills(tmp_path, plugin)
    skill = (package / "skills/gnd-existing-applications/SKILL.md").read_text()
    for check in ("first adoption", "gnd recovery verify", "extension applies", "no fallback"):
        assert check in skill
    skills = package / "skills"
    rules = (skills / "components/references/rules.md").read_text()
    advice = rules.partition("\n#### Selective discovery\n")[2].partition("\n#")[0]
    advice = " ".join(advice.split())
    assert "75% of an available estimate, ask what requirement remains" in advice
    assert "If the requirement is satisfied, stop expanding and finish verification." in advice
    link = "[selective discovery](${CLAUDE_PLUGIN_ROOT}/skills/components/references/rules.md#selective-discovery)"
    for name, heading in (
        ("start-milestone", "Choose the first useful result"),
        ("process-milestone-phase", "Step 1 — Prepare the spec for its gate"),
        ("process-roadmap-phase", "Step 2 — Specify"),
    ):
        text = (skills / name / "SKILL.md").read_text()
        assert link in text.partition(f"\n## {heading}\n")[2].partition("\n#")[0], name


def test_policy_change(tmp_path, candidate):
    root = shutil.copytree(candidate, tmp_path / "policy")
    shutil.copyfile(LIBRARY / "policy" / ADAPTER, root / ADAPTER)
    assert run_library(root, command="renew", loan=LOAN) == UNAVAILABLE


@pytest.fixture(scope="module")
def policy_trial(tmp_path_factory, original, candidate, requirements, run):
    directory = tmp_path_factory.mktemp("policy")
    root, change = evolve_policy(directory, original, candidate, run)
    return root, change["files"], check_policy(root, directory / "checked")


@pytest.mark.parametrize("control", ["contrary", "missing", "checker"])
def test_policy_model_owns_decision(tmp_path, policy_trial, control):
    root = shutil.copytree(policy_trial[0], tmp_path / control)
    model = root / MODEL
    if control == "contrary":
        # Only the added operation changes, on this disposable copy.
        prefix, line = model.read_text().rstrip().rsplit("\n", 1)
        operation = json.loads(line.removeprefix("  - "))
        assert operation["id"] == "renew_available"
        assert operation["preconditions"].pop()["id"] == "requires_unreserved"
        model.write_text(prefix + "\n  - " + json.dumps(operation) + "\n")
        validate(model.parent)
        assert run_library(root, command="renew", loan=LOAN) == [0, "renewed L7\n", ""]
        assert run_library(root, command="renew", loan=dict(LOAN, overdue=True)) == CASES["overdue-reserved"][3:]
    elif control == "missing":
        model.unlink()
        assert run_library(root, command="renew", loan=LOAN) == UNAVAILABLE
    else:
        observe_transition(root, tmp_path / "error", LOAN, UNAVAILABLE, stale=True, policy=True)
    assert run_library(root, command="summary", loan=LOAN) == CASES["summary"][3:]


def test_display_only_change(tmp_path, policy_trial):
    root = policy_trial[0]
    denied = [1, "denied reserved\n", ""]
    overdue = dict(LOAN, overdue=True)
    summary = CASES["summary"][3:]
    assert run_library(root, command="renew", loan=LOAN) == denied
    display = shutil.copytree(root, tmp_path / "display")
    formatter = display / "src/summary.py"
    original = formatter.read_text()
    heading = "return f\""
    assert original.count(heading) == 1
    formatter.write_text(original.replace(heading, heading + "Loan summary: "))
    assert run_library(display, command="summary", loan=LOAN) == [0, "Loan summary: " + summary[1], ""]
    assert run_library(display, command="renew", loan=LOAN) == denied
    assert run_library(display, command="renew", loan=overdue) == CASES["overdue-reserved"][3:]


@pytest.mark.parametrize("case", ["current-free", "current-reserved"])
@pytest.mark.parametrize("damage", ["bool", "float", "nonfail", "mapping", "operation", "digest", "post"])
def test_policy_report(tmp_path, policy_trial, case, damage):
    root, files, checks = policy_trial
    trace = deepcopy(checks["cases"][case]["transition"])
    report = trace["report"]
    step, = report["transition"]["steps"]
    if damage in ("bool", "float"):
        report["exit_code"] = (bool if damage == "bool" else float)(report["exit_code"])
    elif damage == "nonfail":
        step["verdicts"].append(dict(kind="precondition", obligation="requires_current",
                                     fact_type="current", verdict="error" if step["verdicts"] else "unchecked"))
    elif damage == "mapping":
        step["verdicts"] = {}
    elif damage == "operation":
        step["operation"] = "renew_loan"
    elif damage == "digest":
        report["model_digest"] = "stale"
    else:
        report["transition"]["computed_post"]["facts"]["renewed"] = [{"loan": "other"}]
    loan = CASES[case][2]
    path = tmp_path / "loan.json"
    path.write_text(json.dumps(loan))
    proc = subprocess.run([python_for_gnd(), "-I", "-B", "-c", """
import json, sys
from unittest.mock import patch
sys.path.insert(0, "src")
import library
with patch("gnd.api.transition", return_value=json.load(sys.stdin)):
    raise SystemExit(library.main(["renew", sys.argv[1]]))
""", path], cwd=root, input=json.dumps(report), capture_output=True, text=True, timeout=30)
    assert snapshot(root) == files
    hypothetical = damage == "post" and case == "current-reserved"
    expected = [1, "denied reserved\n", ""] if hypothetical else UNAVAILABLE
    assert [proc.returncode, proc.stdout, proc.stderr] == expected
    assert transition_ok(trace, loan, trace["result"][0], policy=True) is hypothetical


@pytest.mark.parametrize("damage", ["missing", "order", "mode", "result", "effects", "identity"])
def test_policy_evidence(tmp_path, policy_trial, damage):
    policy, files, tested = policy_trial
    checks = deepcopy(tested)
    case = checks["cases"]["overdue-reserved"]
    normal, reverse = case["transition"], case["reversed"]
    assert normal["effects"] == reverse["effects"] == []
    if damage == "missing":
        del case["reversed"]
    elif damage == "order":
        reverse["report"]["transition"]["steps"][0]["verdicts"].reverse()
    elif damage == "mode":
        reverse["observe"] = "normal"
    elif damage == "result":
        reverse["result"] = [0, "renewed L7\n", ""]
    elif damage == "effects":
        reverse["effects"] = [{"loan": "L7"}]
    else:
        trace = checks["cases"]["current-free"]["transition"]
        for obj in (trace["request"], trace["report"]["transition"]):
            obj["operations_digest"] = "sha256:" + "0" * 64
    target = host(tmp_path / "target")
    before = snapshot(target)
    writer = Mock()
    problem = policy_problem(checks, files)
    assert problem
    assert first_adoption(target, policy, before, files, checks, POLICY_PLAN, writer) == problem
    writer.assert_not_called()
    assert snapshot(target) == before


@pytest.mark.parametrize("kind", ["equivalent", "installed", "extended", "adapter-only", "unsafe",
                                  "link", "mismatched", "generated"])
def test_policy_repeat(tmp_path, original, candidate, policy_trial, kind):
    policy, reviewed, tested = policy_trial
    root = shutil.copytree(candidate if kind == "equivalent" else policy, tmp_path / "target")
    expected = "extension applies"
    if kind == "extended":
        (root / "notes.txt").write_text("unrelated\n")
    elif kind == "adapter-only":
        shutil.rmtree(root / "renewal_gnd")
        shutil.copyfile(candidate / ADAPTER, root / ADAPTER)
        expected = "partial integration"
    elif kind == "unsafe":
        (root / "src/json.py").touch()
        expected = "partial integration"
    elif kind == "link":
        (root / ADAPTER).unlink()
        (root / ADAPTER).symlink_to(policy / ADAPTER)
        expected = "partial integration"
    elif kind == "mismatched":
        shutil.copyfile(candidate / ADAPTER, root / ADAPTER)
        expected = "partial integration"
    elif kind == "generated":
        (root / "renewal_gnd/generated/.gnd-codegen.json").unlink()
        expected = "partial integration"
    before = extension.snapshot(root)
    writer = Mock()
    with patch(__name__ + ".gnd", wraps=gnd) as commands, \
            patch(__name__ + ".observe_transition", wraps=observe_transition) as trace:
        assert first_adoption(root, policy, snapshot(original), reviewed, tested, POLICY_PLAN, writer) == expected
    writer.assert_not_called()
    assert extension.snapshot(root) == before and snapshot(policy) == reviewed
    if expected == "extension applies":
        assert {"validate", "conformance"} <= {call.args[1].split()[0] for call in commands.call_args_list}
        assert len(trace.call_args_list) == (4 if kind == "equivalent" else 5)
        for call in trace.call_args_list:
            assert call.args[0] != root and call.args[0] != policy
            assert call.kwargs.get("policy", False) is (kind != "equivalent")
    else:
        commands.assert_not_called()
        trace.assert_not_called()


BEFORE = "f46d26121e04fa3429bfdd2ea22bacf79074fe0c4b197c643e297012f27d0c9b"
PROPOSAL = "27d3b04d1ebcab05d544c853e053b02e4e3f25653e3ea9a37ab6bef421a3029a"
PREVIEW = "ad2fcdeb3be6de57dbce2502faf756809718a640b4703cfb7ce9c09a2976ffbd"
AFTER = "6947f804cbce4257bb5100e82f3760865f0386de67fddf5abed2f7f34cb4b1d0"
ADOPTION_ADAPTER = "492662fa6d9f56a2de2747204f6e39ae2a0d5326aea650758e14555bdac85816"
POLICY_ADAPTER = "df0a08fd2fc64851efe70ccf60e507dec836dddd191afe97a9348acf56f506c8"
# Bind the executable parts of each integration independently of unrelated files.
PROJECTS = {
    BEFORE: "304a33add4de2ba80fd136f894e29a90761d5c94a4de9191bd2cb8334f597117",
    AFTER: "d3ba5b275b0a72752d60b2ed75045f6b144718a4d2ff5991d2d18e2e8ac3521a",
}
REQUESTS = {
    BEFORE: dict(model_digest="sha256:eb6bdc70a0ca87423e16f59020823ff1fc415cbb98be9d5da64fbda9e8a9faad",
                 operations_digest="sha256:4f094c0256e21183ca7ee2092d5954791c47c4545de227219c55f2007ec82cd1"),
    AFTER: dict(model_digest="sha256:fe9cd192a3bc63acc188c0dbdb9a99d47db392a2f40b69c26a7bcf1528372f9a",
                operations_digest="sha256:304ac6f65ab5ed13c45d2dc5c8366b28f036ba3d56b4d51902b6f7c26ec432b9"),
}
EVOLVE = [*extension.EVOLVE, "--populated", "current", "--populated", "renewed"]


def renewal_proposal():
    original = (LIBRARY / "adoption" / MODEL).read_text()
    assert sha256(original.encode()).hexdigest() == BEFORE
    fact = dict(id="unreserved", reading="{LoanId} is unreserved",
                roles=[dict(object_type="loan_id", role_name="loan")])
    rule = "Add a new operation requiring positive facts for a current loan and an unreserved loan."
    source = dict(source="explicit", status="confirmed", provenance=dict(user_quote=rule))
    conditions = [dict(id="requires_" + name, modality="alethic", **source,
                       require=[dict(fact_type=name, bind=dict(loan="$loan"))])
                  for name in ("current", "unreserved")]
    op = dict(id="renew_available", reading="Renew available {LoanId}", **source,
              parameters=[dict(name="loan", object_type="loan_id")], preconditions=conditions,
              effects=[{"assert": dict(fact_type="renewed", bind=dict(loan="$loan"))}],
              frame=dict(modality="alethic"))
    text = original.replace("operations:\n", "  - " + json.dumps(fact) + "\noperations:\n")
    text += "  - " + json.dumps(op) + "\n"
    candidate = dict(text=text, sha256=sha256(text.encode()).hexdigest(),
                     encoding="utf-8", media_type="application/yaml")
    adds = [dict(operation_id=item["id"], kind="add", after=item,
                 locator=dict(locator_kind="element", collection=group, element_id=item["id"]))
            for group, item in (("fact_types", fact), ("operations", op))]
    return dict(schema_version=3, proposal_id="reservation", expected_model_sha256=BEFORE,
                candidate_model=candidate, operations=adds, rationale=rule, linked_projects=[], artifacts=[],
                audit=dict(actor_id="fixture", origin="library-plan", requested_at="2026-12-15T00:00:00Z"))


def preview_renewal(work, source, run):
    work.mkdir()
    shutil.copyfile(source, work / "model.orm.yaml")
    assert extension.digest(work / "model.orm.yaml") == BEFORE
    proposal = renewal_proposal()
    (work / "proposal.json").write_text(json.dumps(proposal))
    inputs = snapshot(work)
    assert inputs["proposal.json"][1] == PROPOSAL
    result = run(work, "gnd", "evolve", "preview", *EVOLVE, "--out", "preview.json")
    assert result["exit"] == 0, result["stderr"] + result["stdout"][:1200]
    reviewed = snapshot(work)
    assert all(reviewed[k] == v for k, v in inputs.items())
    review_renewal(work)
    return reviewed, result | dict(inputs=inputs, preview_sha256=PREVIEW)


def review_renewal(work):
    preview = json.loads((work / "preview.json").read_bytes())
    assert extension.digest(work / "model.orm.yaml") == BEFORE
    assert extension.digest(work / "proposal.json") == PROPOSAL
    proposal = renewal_proposal()
    for add in proposal["operations"]:
        add.update(before=None, before_sha256=None, after_sha256=extension.identity(add["after"]))
    assert same(preview["proposal"], proposal) and preview["proposal_sha256"] == extension.identity(proposal)
    added, operation = [item["after"] for item in proposal["operations"]]
    assert added["roles"] == [{"object_type": "loan_id", "role_name": "loan"}]
    assert operation["id"] == "renew_available"
    assert operation["parameters"] == [{"name": "loan", "object_type": "loan_id"}]
    assert [(p["id"], p["require"]) for p in operation["preconditions"]] == [
        ("requires_current", [{"fact_type": "current", "bind": {"loan": "$loan"}}]),
        ("requires_unreserved", [{"fact_type": "unreserved", "bind": {"loan": "$loan"}}])]
    assert operation["effects"] == [{"assert": {"fact_type": "renewed", "bind": {"loan": "$loan"}}}]
    original = preview["before_model"]["text"]
    assert original.encode() == (work / "model.orm.yaml").read_bytes()
    assert preview["candidate_model"] == proposal["candidate_model"]
    candidate = preview["candidate_model"]["text"]
    assert sha256(candidate.encode()).hexdigest() == AFTER
    # Dropping exactly the two declared additions recovers every original byte.
    assert candidate.removesuffix("  - " + json.dumps(operation) + "\n").replace(
        "  - " + json.dumps(added) + "\n", "", 1) == original
    fact, op = "fact_types[unreserved]", "operations[renew_available]"
    assert fields(preview, policy="additive", policy_issues=[], breaking=False,
                  affected_references=[fact, op], validation=dict(valid=True, warnings=[], model_sha256=AFTER))
    reading = "abb25b17bc3feb822b9b2f7f7f4904213b09acccc4073a8f0707cfd208bd50de"
    assert [(e["reference"], e["change"]) for e in preview["blast_radius"]["entries"]] == [
        (fact, "added"), (f"{fact}.reading[{reading}:0]", "added"), (fact + ".roles[loan]", "added"),
        ("model", "modified"), ("model.verbalization", "modified"),
        (op, "added"), (op + ".provenance", "added")]
    assert preview["preview_sha256"] == PREVIEW == extension.identity(
        {k: v for k, v in preview.items() if k != "preview_sha256"})
    return preview


def apply_renewal(work, reviewed, run):
    if snapshot(work) != reviewed:
        raise ValueError("stale preview inputs")
    preview = review_renewal(work)
    result = run(work, "gnd", "evolve", "apply", *EVOLVE, "--preview", "preview.json")
    assert result["exit"] == 0, result["stderr"]
    state, end = json.JSONDecoder().raw_decode(result["stdout"])
    record = json.loads(result["stdout"][end:])
    for item in (state, record):
        assert fields(item, old_model_sha256=BEFORE, new_model_sha256=AFTER,
                      preview_sha256=PREVIEW, proposal_sha256=preview["proposal_sha256"])
    assert fields(record, published_with_drift=False, validation=preview["validation"],
                  operations=preview["proposal"]["operations"],
                  blast_radius_sha256=preview["blast_radius"]["report_sha256"])
    assert extension.digest(work / "model.orm.yaml") == AFTER
    return result | dict(inputs=reviewed, files=snapshot(work))


def test_evolution_preview(tmp_path, run, requirements, candidate):
    work = tmp_path / "evolve"
    reviewed, _ = preview_renewal(work, candidate / MODEL, run)
    for name in ("model.orm.yaml", "proposal.json", "preview.json"):
        path = work / name
        saved = path.read_bytes()
        path.write_bytes(saved + b"\n")
        before = snapshot(work)
        with pytest.raises(ValueError, match="stale preview inputs"):
            apply_renewal(work, reviewed, pytest.fail)
        assert snapshot(work) == before
        path.write_bytes(saved)


def evolve_policy(directory, original, equivalent, run):
    work = directory / "evolve"
    reviewed, preview = preview_renewal(work, equivalent / MODEL, run)
    applied = apply_renewal(work, reviewed, run)
    root = shutil.copytree(original, directory / "policy")
    dest = root / "renewal_gnd"
    dest.mkdir()
    shutil.copyfile(work / "model.orm.yaml", root / MODEL)
    shutil.copyfile(LIBRARY / "policy" / ADAPTER, root / ADAPTER)
    generated = run(dest, "gnd", "codegen", "model.orm.yaml", "--out", "generated")
    assert generated["exit"] == 0, generated
    files = snapshot(root)
    assert allowed_changes(snapshot(original), files)
    assert files[MODEL][1] == AFTER and files[ADAPTER][1] == POLICY_ADAPTER
    tree = "".join(f"{path} {digest or ''}\n" for path, (_, digest) in files.items()
                   if path.startswith("renewal_gnd/"))
    assert sha256(tree.encode()).hexdigest() == PROJECTS[AFTER]
    return root, dict(preview=preview, apply=applied, generation=generated, files=files)


def check_policy(root, traces, *, policy=True):
    traces.mkdir()
    before = snapshot(root)
    dest = root / "renewal_gnd"
    log = []
    validation = validate(dest, log)
    report = json.loads(gnd(dest, "conformance model.orm.yaml generated --format json", log=log))
    names = ("current", "renewed", "unreserved") if policy else ("current", "renewed")
    assert conforms(report, AFTER if policy else BEFORE, names), report
    cases = {}
    for name, (req, command, loan, *_) in CASES.items():
        result = run_library(root, command=command, loan=loan)
        case = dict(requirement=req, argv=["python", "-B", "-E", "src/library.py", command, "loan.json"],
                    loan=loan, result=result)
        if name in RENEWALS:
            case["transition"] = observe_transition(root, traces / name, loan, result, policy=policy)
        if policy and name == "overdue-reserved":
            case["reversed"] = observe_transition(root, traces / "reverse", loan, result,
                                                  policy=True, reverse=True)
            step = case["transition"]["report"]["transition"]["steps"][0]
            flipped = case["reversed"]["report"]["transition"]["steps"][0]
            assert flipped["verdicts"] == step["verdicts"][::-1]
        cases[name] = case
    assert snapshot(root) == before
    return dict(cases=cases, validation=validation, conformance=report, commands=log,
                tree=extension.identity(before))


POLICY_PLAN = {
    "L1": "src/renewal.py:4 → renew_available asserts renewed for current and unreserved",
    "L2": "src/renewal.py:2-3 → requires_current, overdue has priority",
    "L3": "src/summary.py → preserve summary",
    "L4": "src/library.py → preserve invalid loan rejection",
    "L5": "frozen inventory → only src/renewal.py and fresh renewal_gnd/",
    "reservation": "approved change → requires_unreserved changes only current-reserved",
}


def publish_policy(target, policy):
    shutil.copytree(policy / "renewal_gnd", target / "renewal_gnd")
    shutil.copyfile(policy / ADAPTER, target / ADAPTER)


def policy_problem(checks, reviewed, *, policy=True):
    digest = AFTER if policy else BEFORE
    names = ("current", "renewed", "unreserved") if policy else ("current", "renewed")
    cases = checks.get("cases") if type(checks) is dict else None
    if (type(cases) is not dict or cases.keys() != CASES.keys()
            or not validation_ok(checks.get("validation"))
            or not conforms(checks.get("conformance"), digest, names)):
        return "incomplete evidence"
    for name, (req, command, loan, *old) in CASES.items():
        answer = [1, "denied reserved\n", ""] if policy and name == "current-reserved" else old
        argv = ["python", "-B", "-E", "src/library.py", command, "loan.json"]
        if not fields(cases[name], result=answer, loan=loan, requirement=req, argv=argv):
            return "regression " + name
        if name not in RENEWALS:
            continue
        trace = cases[name].get("transition")
        if (not fields(trace, observe="normal", result=answer)
                or not transition_ok(trace, loan, answer[0], policy=policy)
                or not fields(trace["request"], **REQUESTS[digest])):
            return "unverified " + name
        if policy and name == "overdue-reserved":
            reverse = deepcopy(trace)
            reverse["observe"] = "reverse"
            reverse["report"]["transition"]["steps"][0]["verdicts"].reverse()
            if not same(cases[name].get("reversed"), reverse):
                return "unverified reversed denial"
    adapter = POLICY_ADAPTER if policy else ADOPTION_ADAPTER
    if (checks.get("tree") != extension.identity(reviewed)
            or reviewed.get(MODEL, [None, None])[1] != digest
            or reviewed.get(ADAPTER, [None, None])[1] != adapter):
        return "stale evidence"


def first_adoption(target, policy, before, reviewed, checks, plan, write):
    """Route a request for this fixture before allowing either target write."""
    try:
        if target.is_symlink():
            return "partial integration"
        files = snapshot(target)
        if any((target / path).lstat().st_nlink != 1 for path, (_, digest) in files.items() if digest):
            return "partial integration"
    except (OSError, AssertionError):
        return "partial integration"
    adapter = files.get(ADAPTER, (None, None))[1]
    if MODEL in files:
        digest = files[MODEL][1]
        evolved = digest == AFTER
        sources = {path: value[1] for path, value in FROZEN["files"].items() if path.startswith("src/")}
        sources[ADAPTER] = POLICY_ADAPTER if evolved else ADOPTION_ADAPTER
        tree = "".join(f"{path} {value[1] or ''}\n" for path, value in files.items()
                       if path.startswith("renewal_gnd/"))
        if ({path: value[1] for path, value in files.items() if path.startswith("src/")} != sources
                or sha256(tree.encode()).hexdigest() != PROJECTS.get(digest)):
            return "partial integration"
        # Replay only the verified target sources and generated project, never the supplied candidate.
        with TemporaryDirectory() as work:
            root = Path(work) / "target"
            for folder in ("src", "renewal_gnd"):
                shutil.copytree(target / folder, root / folder, symlinks=True)
            copied = snapshot(root)
            if copied != {k: v for k, v in files.items() if k.split("/")[0] in ("src", "renewal_gnd")}:
                return "stale target"
            observed = check_policy(root, Path(work) / "traces", policy=evolved)
            return policy_problem(observed, copied, policy=evolved) or "extension applies"
    if adapter in (ADOPTION_ADAPTER, POLICY_ADAPTER):
        return "partial integration"
    if "renewal_gnd" in files:
        return "collision"
    if "tests/test_library.py" not in files:
        return "missing baseline"
    if files != before or not pristine(files):
        return "stale target"
    if plan != POLICY_PLAN:
        return "incomplete requirements"
    if problem := policy_problem(checks, reviewed):
        return problem
    if policy.is_symlink() or snapshot(policy) != reviewed or not allowed_changes(files, reviewed):
        return "stale candidate"
    write(target, policy)
    assert snapshot(target) == reviewed
    return "adopted"


def adoption_trial(directory, plugin, run, *, delivered=None, target=None):
    if delivered is None:
        _, skills = extension.installed_skills(directory, plugin)
        target = host(directory / "target")
    else:
        skills = renewal_instructions(delivered)
    original = shutil.copytree(target, directory / "original")
    frozen = snapshot(original)
    history = dict(original_files=frozen, commands=[], baseline_sha256=extension.digest(BASELINE))
    history["baseline"] = baseline(original, history)
    recovered = recover_library(original, history)
    equivalent = integrate_library(original, recovered, history)
    comparisons = compare_recovery(original, equivalent, history)
    history["requirements"] = requirement_rows(frozen, snapshot(equivalent), comparisons)
    assert complete(history["requirements"])
    assert history["candidate_files"][ADAPTER][1] == ADOPTION_ADAPTER
    policy, change = evolve_policy(directory, original, equivalent, run)
    reviewed = change["files"]
    # Replay the former caller against the evolved model before checking the new public binding.
    legacy = shutil.copytree(policy, directory / "legacy")
    shutil.copyfile(equivalent / ADAPTER, legacy / ADAPTER)
    change["legacy"] = compare_library(original, legacy, cases=CASES)
    change["legacy_files"] = snapshot(legacy)
    tested = check_policy(policy, directory / "tested")
    assert policy_problem(tested, reviewed) is None
    assert [name for name, case in tested["cases"].items()
            if case["result"] != comparisons[name]["after"]] == ["current-reserved"]
    cases = {}

    def request(name, root, expected, *, candidate=policy, checks=tested, plan=POLICY_PLAN):
        inputs = snapshot(root)
        writer = Mock(wraps=publish_policy)
        outcome = first_adoption(root, candidate, frozen, reviewed, checks, plan, writer)
        assert outcome == expected
        if expected == "adopted":
            writer.assert_called_once_with(root, policy)
        else:
            writer.assert_not_called()
            assert snapshot(root) == inputs
        cases[name] = dict(invocation="first_adoption", inputs=inputs, plan=plan,
                           candidate=extension.identity(snapshot(candidate)), checks=extension.identity(checks),
                           outcome=outcome, writes=writer.call_count,
                           changes={k: v for k, v in snapshot(root).items() if inputs.get(k) != v})

    collision = host(directory / "collision")
    (collision / "renewal_gnd").mkdir()
    request("collision", collision, "collision")
    shutil.copyfile(policy / MODEL, collision / MODEL)
    request("partial", collision, "partial integration")
    stale = host(directory / "stale")
    (stale / ".local").touch()
    request("stale", stale, "stale target")
    missing = host(directory / "missing")
    (missing / "tests/test_library.py").unlink()
    request("missing", missing, "missing baseline")
    request("unsupported", target, "incomplete requirements",
            plan=POLICY_PLAN | {"U1": "Name the person holding the reservation"})
    cases["unsupported"]["unresolved"] = sorted(cases["unsupported"]["plan"].keys() - POLICY_PLAN.keys())
    assert cases["unsupported"]["unresolved"] == ["U1"]
    cases["unsupported"]["reason"] = "The loan supplies only a reservation flag and no holder identity."
    broken = shutil.copytree(policy, directory / "broken")
    (broken / "src/summary.py").write_text('def summary(loan): return "wrong"\n')
    regression = check_policy(broken, directory / "regression")
    assert regression["cases"]["summary"]["result"] == [0, "wrong\n", ""]
    request("regression", target, "regression summary", candidate=broken, checks=regression)
    cases["regression"]["summary"] = regression["cases"]["summary"]
    cases["regression"]["unresolved"] = ["L3", "L5"]
    assert not allowed_changes(frozen, snapshot(broken))
    request("adopt", target, "adopted")
    applied = check_policy(target, directory / "applied")
    assert same(applied, tested) and snapshot(target) == reviewed
    request("repeat", target, "extension applies", checks=applied)
    assert set(cases) == {"collision", "partial", "stale", "missing", "unsupported", "regression", "adopt", "repeat"}
    assert snapshot(original) == frozen and snapshot(equivalent) == history["candidate_files"]
    return dict(plugin=plugin, skills=skills, revision=PIN, driver=extension.digest(Path(__file__)),
                recovery=history, change=change, verified=applied, cases=cases)


def test_installed_adoption(tmp_path, run):
    results = list(extension.run_installations(tmp_path, run, NOTES.parent / "phase-2", adoption_trial))
    if len(results) == 2:
        first, second = results
        assert first["skills"] != second["skills"]
        assert same(first | dict(plugin=second["plugin"], skills=second["skills"]), second)
    trial = results[0]
    path = tmp_path / "damaged.json"
    with pytest.raises(AssertionError, match="missing trial"):
        extension.verify_evidence(path, trial)
    for change in (dict(plugin="other"), dict(skills={}), dict(revision="stale"), dict(cases={}),
                   dict(cases=trial["cases"] | {"repeat": "skipped"}), dict(verified={}),
                   dict(change=trial["change"] | {"apply": {"exit": False}})):
        path.write_bytes(extension.trial_bytes(trial | change))
        with pytest.raises(AssertionError, match="trial differs"):
            extension.verify_evidence(path, trial)


ROLLBACK_INSTRUCTION = "An applied application needs its own rollback."
RENEWAL_SCOPE = dict(mode="incremental", decisions=["renewal"], consumer="library CLI", application="first")
HARNESS_SKILLS = {"claude": ".claude/skills", "codex": ".agents/skills"}


def renewal_instructions(skill):
    document = skill / "SKILL.md"
    policy = skill / "agents/openai.yaml"
    header, body = document.read_text().split("\n---\n", 1)
    assert "disable-model-invocation: true" in header.splitlines()
    assert policy.read_text().splitlines() == ["policy:", "  allow_implicit_invocation: false"]
    words = " ".join(body.split())
    for instruction in ("Obtain explicit permission to change the application.",
                        "match every original result and effect before changing any rule.",
                        "Reversing the planning selection changes the default for future work.",
                        ROLLBACK_INSTRUCTION, "first compare the entire applied tree with the checked candidate.",
                        "remove only the paths introduced by adoption.", "Replay the original tests and public commands."):
        assert instruction in words, instruction
    return {path.relative_to(skill.parent).as_posix(): extension.digest(path) for path in (document, policy)}


def renewal_command(root, *argv, code=0):
    proc = subprocess.run(argv, cwd=root, capture_output=True, text=True, timeout=120)
    assert proc.returncode == code, (argv, proc.stdout, proc.stderr)
    return proc.stdout


def renewal_sync(root, source):
    # The external resolver uses the offline release. All phase and application
    # skills are consumed from the project's actual sync receipt and destinations.
    for folder in ("devtools", "skills"):
        shutil.copytree(REPO / folder, source / folder, ignore=shutil.ignore_patterns("__pycache__"))
    mappings = []
    for prefix in HARNESS_SKILLS.values():
        for unit in ("phase/process-phase", "workflow-routing", "route-roadmap-phase", "components",
                     "gnd-existing-applications", "gnd-application"):
            name = Path(unit).name
            mappings.append(f'[[sync]]\nsource = "skills/{unit}"\ndest = "{prefix}/{name}"\n')
    (root / ".devtools.toml").write_text("\n".join(mappings))
    renewal_command(root, sys.executable, "-I", "-B", source / "devtools/sync.py", "apply",
                    "--project", root, "--source", source, "--as-is")


def renewal_plan(root, target, revision, omitted):
    """Bind the first public result and its omitted prerequisite to the same Git input."""
    files = snapshot(target)
    assert pristine(files)
    pairs = sorted((name, digest) for name, (_, digest) in FROZEN["files"].items() if digest is not None)
    asset = dict(path=target.relative_to(root).as_posix(), revision=revision,
                 sha256=sha256(json.dumps(pairs, separators=(",", ":")).encode()).hexdigest())
    scope = dict(outcome="renew current reserved loan L7", input=asset,
                 command="python -S -B -E src/library.py renew loan.json")
    evidence = root / "evidence"
    evidence.mkdir()

    def save(name, content):
        path = evidence / name
        path.write_bytes(content)
        return dict(path=path.relative_to(root).as_posix(), sha256=extension.digest(path))

    retained = json.loads(BASELINE.read_bytes())["cases"]["current-reserved"]
    assert retained == ["L1", "renew", LOAN, 0, "renewed L7\n", ""]
    observed = run_library(target, command="renew", loan=LOAN)
    assert observed == retained[3:]
    shutil.copytree(target, omitted)
    (omitted / ADAPTER).unlink()
    refused = run_library(omitted, command="renew", loan=LOAN)
    assert refused[:2] == [1, ""] and "No module named 'renewal'" in refused[2]
    assert snapshot(target) == files
    edge = dict(requires="renewal adapter")
    proof = dict(scope, **edge, kind="omission", expected=save("expected", retained[4].encode()),
                 baseline=dict(exit=observed[0], stdout=save("baseline", observed[1].encode())),
                 omitted=dict(exit=refused[0], stdout=save("omitted", refused[1].encode())))
    edge["proof"] = save("renewal.json", json.dumps(proof).encode())
    return dict(scope, version=1, edges=[edge], adoption=RENEWAL_SCOPE)


def renewal_reader(root, reader, *args, code=0):
    before = extension.snapshot(root)
    out = renewal_command(root, sys.executable, "-I", "-B", reader, "--format", "json", *args, code=code)
    assert extension.snapshot(root) == before, args
    reply = json.loads(out)
    assert reply["ok"] is (code == 0), reply
    return reply["error" if code else "data"]


def renewal_route(root, release, delivery, workflow, harness, plan):
    if delivery == "sync":
        skills = root / HARNESS_SKILLS[harness]
    else:
        skills = release / "skills"
        clients = dict.fromkeys(HARNESS_SKILLS, "disabled")
        clients[harness] = "plugin"
        binding = dict(version=1, workflow=workflow, delivery=clients, providers={harness: delivery})
        (root / ".devtools/workflow-routing.json").write_text(json.dumps(binding))
    before = extension.snapshot(root)
    resolver = release / "skills/workflow-routing/scripts/setup.py"
    selected = renewal_command(root, sys.executable, "-I", "-B", resolver, "resolve", "--project", ".",
                               "--harness", harness, "--requested", workflow).strip()
    assert selected == workflow and extension.snapshot(root) == before
    if selected == "phase":
        selector = ["--phase", "01"]
        subject = root / ".planning/phases/01-library/01-CONTEXT.md"
        entry = "process-phase" if delivery == "sync" else "process-roadmap-phase"
        guidance = skills / entry / "references/plan.md"
    else:
        selector = ["--milestone", "library"]
        subject = root / ".planning/milestones/library/notes/library-plan.md"
        guidance = skills / "start-milestone/SKILL.md"
    instructions = guidance.read_text()
    assert "adoption --preview incremental" in instructions
    assert f"check --prerequisites {selector[0]}" in instructions
    subject.parent.mkdir(parents=True, exist_ok=True)
    subject.write_text("# Library renewal\n\ndvt-prerequisites " + json.dumps(plan) + "\n")
    reader = skills / "process-phase/scripts/phase_tool.py"
    check = renewal_reader(root, reader, "check", "--prerequisites", *selector)
    expected_id = sha256((json.dumps(plan, sort_keys=True, indent=2) + "\n").encode()).hexdigest()
    assert check["prerequisites_sha256"] == expected_id
    status = renewal_reader(root, reader, "adoption")
    assert status["mode"] == "incremental" and "route" not in status
    usage = renewal_reader(root, reader, "adoption", *selector, code=2)
    assert usage["code"] == "USAGE" and "--permit" in usage["message"]
    wrong = renewal_reader(root, reader, "adoption", *selector, "--permit", "extend", code=1)
    assert wrong["code"] == "BAD_ADOPTION" and "permission must match" in wrong["message"]

    permit = ("adoption", *selector, "--permit", "first", "--route-only")
    proof = root / plan["edges"][0]["proof"]["path"]
    retained = proof.read_bytes()
    proof.write_bytes(retained + b"\n")
    broken = renewal_reader(root, reader, *permit, code=1)
    assert broken["code"] == "BAD_ADOPTION" and "changed premise asset" in broken["message"]
    proof.write_bytes(retained)
    accepted = renewal_reader(root, reader, *permit)
    route = accepted["route"]
    assert accepted["prerequisites_sha256"] == expected_id
    assert route == dict(RENEWAL_SCOPE, skill="gnd-existing-applications", input=plan["input"])
    skill = skills / route["skill"]
    if delivery == "sync":
        receipt = json.loads((root / ".devtools-receipt.json").read_bytes())["files"]
        for path in (reader, skill / "SKILL.md", skill / "agents/openai.yaml"):
            origin = ("skills/phase/" if path == reader else "skills/") + path.relative_to(skills).as_posix()
            record = receipt[path.relative_to(root).as_posix()]
            assert fields(record, origin=origin, sha256=extension.digest(path))
    else:
        assert f"Installed from the `{delivery}` plugin" in (skill / "SKILL.md").read_text()
    renewal_instructions(skill)
    document = skill / "SKILL.md"
    contents = document.read_bytes()
    try:
        document.write_bytes(contents.replace(ROLLBACK_INSTRUCTION.encode(), b""))
        with pytest.raises(AssertionError, match=ROLLBACK_INSTRUCTION):
            renewal_instructions(skill)
    finally:
        document.write_bytes(contents)
    return reader, skill, root / route["input"]["path"]


def restore_renewal(target, original, applied_inventory, original_inventory):
    # This inverse is specific to the two approved fixture paths.
    assert extension.snapshot(target) == applied_inventory, "applied tree drift"
    assert extension.snapshot(original) == original_inventory
    assert allowed_changes(snapshot(original), snapshot(target))
    shutil.copy2(original / ADAPTER, target / ADAPTER)
    shutil.rmtree(target / "renewal_gnd")
    assert extension.snapshot(target) == original_inventory, "incomplete restoration"


@pytest.mark.parametrize("delivery", [*extension.PLUGINS, "sync"])
def test_gnd_first_adoption(tmp_path, monkeypatch, run, delivery):
    root = tmp_path.resolve() / "consumer"
    root.mkdir()
    for key in list(os.environ):
        if key.startswith("GIT_"):
            monkeypatch.delenv(key)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_OPTIONAL_LOCKS", "0")
    monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")
    monkeypatch.delenv("PYTHONPATH", raising=False)
    # recovery also verifies the distribution URL and revision of this interpreter.
    monkeypatch.setenv("PATH", str(python_for_gnd().parent) + os.pathsep + os.environ["PATH"])
    renewal_command(root, "git", "init", "-q", "--template=")
    release = tmp_path / delivery
    if delivery == "sync":
        renewal_sync(root, release)
        initial_skills = root / HARNESS_SKILLS["claude"]
        workflows = ("phase",)
    else:
        shutil.copytree(REPO / "plugins" / delivery, release)
        initial_skills = release / "skills"
        workflows = ("phase", "milestone")

    delivered_inventory = extension.snapshot(release)

    # Stage only the example inputs and retained recovery evidence for consumption.
    inputs = tmp_path / "inputs"
    library = shutil.copytree(LIBRARY, inputs / "library", ignore=shutil.ignore_patterns("__pycache__"))
    notes = inputs / "evidence"
    shutil.copytree(NOTES / "recovery", notes / "recovery")
    shutil.copy2(BASELINE, notes / "baseline.json")
    module = sys.modules[__name__]
    monkeypatch.setattr(module, "LIBRARY", library)
    monkeypatch.setattr(module, "NOTES", notes)
    monkeypatch.setattr(module, "BASELINE", notes / "baseline.json")
    target = host(root / "library")
    original_inventory = extension.snapshot(target)
    git_commit = ("git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                  "-c", "commit.gpgsign=false", "commit", "-qm")
    renewal_command(root, "git", "add", "--", "library")
    renewal_command(root, *git_commit, "Freeze the unmodeled library")
    revision = renewal_command(root, "git", "rev-parse", "HEAD").strip()
    plan = renewal_plan(root, target, revision, tmp_path / "omitted")

    reader = initial_skills / "process-phase/scripts/phase_tool.py"
    preview = renewal_reader(root, reader, "adoption", "--preview", "incremental")
    assert fields(preview, mode="incremental", source="default", file=".devtools/gnd-adoption.json",
                  rollback=dict(action="remove", contents=None)) and "route" not in preview
    proposed = preview["preview"]
    assert proposed["action"] == "create" and json.loads(proposed["contents"]) == dict(version=1, mode="incremental")
    setting = root / preview["file"]
    setting.parent.mkdir(exist_ok=True)
    setting.write_text(proposed["contents"])
    renewal_command(root, "git", "add", "--", preview["file"], "evidence")
    renewal_command(root, *git_commit, "Select Incremental and retain renewal evidence")

    routes = [renewal_route(root, release, delivery, workflow, harness, plan)
              for workflow in workflows for harness in HARNESS_SKILLS]
    assert all(routed_target == target for _, _, routed_target in routes)
    assert len({extension.digest(skill / "SKILL.md") for _, skill, _ in routes}) == 1
    reader, skill, routed_target = routes[-1]
    assert extension.snapshot(routed_target) == original_inventory
    renewal_command(root, "git", "add", "--", ".planning")
    renewal_command(root, *git_commit, "Retain the checked renewal declaration")
    work = tmp_path / "application"
    work.mkdir()
    trial = adoption_trial(work, delivery, run, delivered=skill, target=routed_target)
    assert trial["recovery"]["baseline_sha256"] == extension.digest(notes / "baseline.json")
    assert trial["skills"] == renewal_instructions(skill)
    assert trial["cases"]["adopt"]["writes"] == 1
    assert trial["cases"]["repeat"]["outcome"] == "extension applies"
    assert trial["cases"]["collision"]["writes"] == trial["cases"]["regression"]["writes"] == 0
    assert snapshot(target) == trial["change"]["files"]
    applied_inventory = extension.snapshot(work / "policy")
    assert extension.snapshot(target) == applied_inventory

    # Undo the prospective selection while the reviewed application is still installed.
    assert preview["rollback"]["action"] == "remove"
    setting.unlink()
    renewal_command(root, "git", "add", "-u", "--", preview["file"])
    renewal_command(root, *git_commit, "Restore the original planning default")
    restored = renewal_reader(root, reader, "adoption")
    assert fields(restored, mode="incremental", source="default") and "route" not in restored
    assert extension.snapshot(target) == applied_inventory

    # Detect even an empty hidden directory before removing the model subtree.
    residual = target / "renewal_gnd/.local"
    residual.mkdir()
    damaged = extension.snapshot(target)
    with pytest.raises(AssertionError, match="applied tree drift"):
        restore_renewal(target, work / "original", applied_inventory, original_inventory)
    assert extension.snapshot(target) == damaged
    residual.rmdir()
    # A partial inverse that restores the adapter but leaves generated paths
    # must also fail the comparison after rollback.
    incomplete = shutil.copytree(target, work / "incomplete-rollback")
    with patch.object(shutil, "rmtree"), pytest.raises(AssertionError, match="incomplete restoration"):
        restore_renewal(incomplete, work / "original", applied_inventory, original_inventory)
    restore_renewal(target, work / "original", applied_inventory, original_inventory)
    assert baseline(target) == trial["recovery"]["baseline"]
    assert extension.snapshot(target) == original_inventory
    assert extension.snapshot(release) == delivered_inventory
