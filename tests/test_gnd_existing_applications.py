"""Phase 1 of gnd-application-extension. Only disposable trial copies are staged."""
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
from typing import NamedTuple
from unittest.mock import Mock

import pytest

from test_gnd_application import GND_COMMIT, GND_REPO, find_pinned_python


ROOT = Path(__file__).resolve().parents[1]
TRIAL = ROOT / ".planning/milestones/gnd-application-skill/notes/phase-2/trial"
PROVIDER = ROOT / "tests/fixtures/gnd-existing-applications/extension/roster.py"
ADAPTER = "app/service/roster.py"
MANIFEST = "app/service/.gnd-codegen.json"
ENROLLMENT = "requires_enrollment"
MEMBERSHIP = "requires_current_membership"
INVALID = "provider_exception"


class Case(NamedTuple):
    roster: str | None
    exit: int
    reason: str = ""
    person: str = "Ada"


ON = '{"members":["Ada"]}'
CASES = {
    "array-on": Case('["Ada"]', 0),
    "array-off": Case("[]", 1, MEMBERSHIP),
    "array-restored": Case('["Ada"]', 0),
    "array-unenrolled": Case('["Ada"]', 1, ENROLLMENT),
    "absent": Case(None, 2, "missing_source"),
    "unreadable": Case(None, 2, INVALID),
    "missing-provider": Case('["Ada"]', 2, "missing_provider"),
    "missing-person": Case('["Ada"]', 2, "missing_or_invalid_role_binding", ""),
    "exception": Case('["Ada"]', 2, INVALID),
    "integer": Case('["Ada"]', 2, "non_boolean"),
    "on": Case(ON, 0),
    "off": Case('{"members":[]}', 1, MEMBERSHIP),
    "restored": Case(ON, 0),
    "unenrolled": Case(ON, 1, ENROLLMENT),
    "unicode": Case(r'{"members":["Ada","Zo\u00eb"]}', 0, person="Zoë"),
    "other": Case(r'{"members":["Zo\u00eb"]}', 1, MEMBERSHIP),
    "wrong": Case('{"person":"Ada"}', 2, INVALID),
    "extra": Case('{"members":["Ada"],"other":[]}', 2, INVALID),
    "duplicate": Case('{"members":[],"members":["Ada"]}', 2, INVALID),
    "non-list": Case('{"members":"Ada"}', 2, INVALID),
    "mixed": Case('{"members":["Ada",1]}', 2, INVALID),
    "malformed": Case('{"members":[', 2, INVALID),
}
# Independent of the cases actually collected. A case can discharge several IDs.
PLAN = {
    "B1": "array-on array-unenrolled array-off",
    "B2": "array-on array-off integer",
    "B3": "array-on array-off array-restored array-unenrolled",
    "B4": "absent unreadable missing-provider missing-person exception integer",
    "B5": "array-on",
    "R1": "on off restored unenrolled unicode other",
    "R2": "wrong extra duplicate non-list mixed malformed",
}
ORIGINAL = {name: Case(c.roster, 2, INVALID, c.person) if name in PLAN["R1"].split() else c
            for name, c in CASES.items()}
SPY = """\
import sys
from pathlib import Path
from unittest.mock import Mock
from service.badge import main
from service.roster import fixture_provider

lookup = Mock(wraps=fixture_provider(Path(sys.argv[sys.argv.index("--roster") + 1])))
code = main(provider_factory=lambda path: lookup)
lookup.assert_called_once_with(person=sys.argv[sys.argv.index("--person") + 1])
raise SystemExit(code)
"""


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def snapshot(root):
    # lstat includes both file type and mode. Never follow a link for its content.
    tree = {}
    for path in (root, *root.rglob("*")):
        content = os.readlink(path) if path.is_symlink() else digest(path) if path.is_file() else None
        tree[path.relative_to(root).as_posix()] = (path.lstat().st_mode, content)
    return tree


@pytest.fixture(scope="module")
def run():
    python = Path(find_pinned_python())
    env = dict(os.environ, PATH=str(python.parent) + os.pathsep + os.environ["PATH"],
               PYTHONDONTWRITEBYTECODE="1")
    env.pop("PYTHONPATH", None)
    env.pop("PYTHONOPTIMIZE", None)

    def execute(cwd, *argv):
        result = subprocess.run(argv, env=env, cwd=cwd, capture_output=True, text=True, timeout=120)
        return dict(cwd=cwd.name, argv=argv, exit=result.returncode,
                    stdout=result.stdout, stderr=result.stderr)
    return execute


def replay(root, run):
    output = root.parent / "replay"
    assert not output.exists()
    replayed = run(root, "python", "evidence/replay.py", "../replay")
    assert replayed["exit"] == 0, replayed
    logs = {}
    for path in output.glob("*.command.json"):
        name = path.name.removesuffix(".command.json")
        logs[name] = json.loads(path.read_text()) | {
            stream: (output / f"{name}.{stream}").read_text() for stream in ("stdout", "stderr")
        }
    assert (output / "manifest.json").read_bytes() == (root / MANIFEST).read_bytes()
    assert all(logs[k]["exit"] == 0 for k in ("pin", "validate", "generate", "population"))
    population = json.loads(logs["population"]["stdout"])
    assert population["outcome"] == "accepted" and population["verdicts"] == []
    assert population["coverage"]["entry"] == {"declared": "declared", "facts": 0}
    return dict(command=replayed, logs=logs)


def run_badge(root, run, name, case, *, spy=False):
    app = root / "app"
    native = "fixtures/unenrolled.json" if name.endswith("unenrolled") else "fixtures/native.json"
    if case.person and case.person != "Ada":
        data = json.loads((app / native).read_text())
        data["facts"]["enrolled"] = [{"person": case.person}]
        native = "../../unicode.json"
        (app / native).write_text(json.dumps(data))
    flags = ["--native", native]
    inputs = {native: digest(app / native)}
    if case.roster is not None:
        active = "../../active.json"
        (app / active).write_text(case.roster, encoding="utf-8")
        inputs[active] = digest(app / active)
        flags += ["--roster", active]
    elif name == "unreadable":
        flags += ["--roster", "../../missing.json"]
    if case.person:
        flags += ["--person", case.person]
    factories = {
        "missing-provider": "None",
        "integer": "lambda path: lambda *, person: 1",
        "exception": "lambda path: Mock(side_effect=RuntimeError('offline'))",
    }
    command = ["python", "-c", SPY] if spy else ["python", "-m", "service.badge"]
    if name in factories:
        command = ["python", "-c", "from unittest.mock import Mock\nfrom service.badge import main\n"
                   f"raise SystemExit(main(provider_factory={factories[name]}))"]
    result = run(app, *command, *flags)
    assert all(digest(app / path) == value for path, value in inputs.items())
    return result | {"inputs": inputs}


def check_case(name, case, result):
    assert result["exit"] == case.exit
    argv = result["argv"]
    assert result["cwd"] == "app" and argv[0] == "python"
    assert result["inputs"][argv[argv.index("--native") + 1]]
    if case.roster is not None:
        assert result["inputs"]["../../active.json"] == sha256(case.roster.encode()).hexdigest()
    row = {"person": case.person} if case.person else {}
    assert result["stdout"] == (json.dumps({"entry": row}) + "\n" if case.exit == 0 else "")
    audit = json.loads(result["stderr"])
    call, = audit["lookups"]
    assert call["fact_type"] == "rostered" and call["role_types"] == {"person": "person"}
    assert call["bindings"] == row
    report = audit["transition_report"]
    if case.exit == 2:
        assert audit["status"] == "unavailable" and audit["diagnostic"] == case.reason
        assert report is None and "result" not in call
        if case.reason == "non_boolean":
            assert (call["result_type"], call["invalid_result_repr"]) == ("int", "1")
        if case.reason == INVALID:
            errors = {"malformed": "JSONDecodeError", "unreadable": "FileNotFoundError", "exception": "RuntimeError"}
            assert call["error_type"] == errors.get(name, "ValueError")
        return
    member = case.reason != MEMBERSHIP
    assert call["result_type"] == "bool" and call["result"] is member
    facts = {"entry": [], "rostered": [row] if member else [],
             "enrolled": [] if case.reason == ENROLLMENT else [row]}
    assert audit["pre"]["facts"] == facts
    assert audit["pre"]["population"]["covers"] == ["enrolled", "entry"]
    assert audit["status"] == ("accepted" if not case.exit else "denied")
    assert report["outcome"] == ("accepted" if not case.exit else "violated")
    assert report["exit_code"] == case.exit and report["acceptance_ready"] is (case.exit == 0)
    walk = report["transition"]
    assert walk["evaluated"] is True and report["error"] is None
    coverage = walk["pre_snapshot"]["coverage"]
    assert coverage["entry"] == {"declared": "declared", "facts": 0}
    assert coverage["rostered"] == {"declared": "undeclared", "facts": int(member)}
    step, = walk["steps"]
    assert step["operation"] == "record_entry" and step["bindings"] == row
    # GND computes a hypothetical post even for a refusal. Only stdout publishes it.
    assert walk["computed_post"]["facts"] == facts | {"entry": [row]}
    assert step["verdicts"] == audit.get("failed_preconditions", [])
    if case.exit:
        failure, = step["verdicts"]
        assert (failure["kind"], failure["verdict"]) == ("precondition", "fail")
        assert failure["obligation"] == case.reason
        assert failure["fact_type"] == ("enrolled" if member else "rostered")
    else:
        assert step["verdicts"] == []


def observe(root, run, expected):
    before = snapshot(root)
    conformance = run(root / "app", "gnd", "conformance", "model.orm.yaml", "service", "--format", "json")
    assert conformance["exit"] == 0, conformance["stderr"]
    report = json.loads(conformance["stdout"])
    assert report["findings"] == [] and report["error"] is None
    assert len(report["assertions"]) == 4 and all(a["ran"] is True for a in report["assertions"])
    assert {a["id"] for a in report["assertions"]} == {"integrity", "currency", "structural", "architecture"}
    cases = {}
    for name, case in expected.items():
        cases[name] = run_badge(root, run, name, case)
        assert snapshot(root) == before, name
    return dict(tree=before, conformance=conformance, cases=cases)


def discrepancies(expected, cases):
    issues = []
    if cases.keys() != expected.keys():
        issues.append("case set")
    for name in expected.keys() & cases.keys():
        try:
            check_case(name, expected[name], cases[name])
        except (AssertionError, KeyError, ValueError, TypeError):
            issues.append(name)
    return sorted(issues)


def compare_cases(ids, cases, *, before, after, replacement_digest, unresolved=()):
    issues = discrepancies(CASES, cases)
    if Counter(ids) != Counter(PLAN.keys()):
        issues.append("requirement IDs")
    if after != before | {ADAPTER: (before[ADAPTER][0], replacement_digest)}:
        issues.append("unexpected tree")
    issues.extend(unresolved)
    return {"status": "incomplete" if issues else "complete", "reasons": issues}


def stage_candidate(root, *, baseline, replacement, write):
    logs = baseline["replay"]["logs"]
    pin = json.loads(logs["pin"]["stdout"])
    vcs = pin["vcs_info"]
    if (pin["url"], vcs["vcs"], vcs["commit_id"]) != (GND_REPO, "git", GND_COMMIT):
        raise ValueError("pin")
    if (baseline["replay"]["command"]["exit"] or baseline["conformance"]["exit"]
            or discrepancies(ORIGINAL, baseline["cases"])):
        raise ValueError("baseline")
    # Inspect every parent first. A manifest conflict can predate the preview.
    if any((root / p).is_symlink() for p in (".", "app", "app/service", ADAPTER, MANIFEST)):
        raise ValueError("link")
    if (root / ADAPTER).stat().st_nlink != 1:
        raise ValueError("hardlink")
    tree = snapshot(root)
    owners = json.loads((root / MANIFEST).read_text(encoding="utf-8"))["files"]
    # Match literal snapshot keys. Normalizing a claim could hide an escape or alias.
    claimed = {ADAPTER.casefold()}
    for item in owners:
        relpath = item.get("relpath")
        key = f"app/service/{relpath}"
        if (not isinstance(relpath, str) or "\\" in relpath or ":" in relpath
                or key.casefold() in claimed or key not in tree or not stat.S_ISREG(tree[key][0])):
            raise ValueError("ownership")
        claimed.add(key.casefold())
    if tree != baseline["tree"]:
        raise ValueError("stale")
    write(root / ADAPTER, replacement)


@pytest.fixture(scope="module")
def evidence():
    results = {"plan": PLAN, "expected": {k: v._asdict() for k, v in CASES.items()}, "controls": {}}
    yield results
    if destination := os.getenv("GND_EXTENSION_EVIDENCE"):
        path = Path(destination).resolve()
        assert not path.is_relative_to(ROOT), "export outside the repository"
        with path.open("x") as stream:
            json.dump(results, stream, indent=2, sort_keys=True)
            stream.write("\n")


@pytest.fixture(scope="module")
def original(tmp_path_factory, run, evidence):
    source = snapshot(TRIAL)
    root = shutil.copytree(TRIAL, tmp_path_factory.mktemp("original") / "trial", symlinks=True)
    assert snapshot(root) == source
    (root / "app/.local").write_text("hidden\n")
    sentinel = root / "app/notes.txt"
    sentinel.write_text("unrelated\n")
    sentinel.chmod(0o640)
    frozen = snapshot(root)
    history = replay(root, run)
    data = observe(root, run, ORIGINAL) | {"replay": history}
    assert data["tree"] == frozen
    assert not discrepancies(ORIGINAL, data["cases"])
    evidence["original"] = data
    yield root, data
    assert snapshot(root) == frozen and snapshot(TRIAL) == source


@pytest.fixture(scope="module")
def candidate(tmp_path_factory, original, run, evidence):
    root, baseline = original
    copy = shutil.copytree(root, tmp_path_factory.mktemp("candidate") / "trial", symlinks=True)
    stage_candidate(copy, baseline=baseline, replacement=PROVIDER.read_bytes(), write=Path.write_bytes)
    data = observe(copy, run, CASES)
    data["calls"] = {}
    for name in ("array-on", "array-off", "on", "off"):
        spy = run_badge(copy, run, name, CASES[name], spy=True)
        assert all(spy[k] == data["cases"][name][k] for k in ("exit", "stdout", "stderr", "inputs"))
        data["calls"][name] = spy
    data["replay"] = replay(copy, run)
    assert snapshot(copy) == data["tree"]
    evidence["candidate"] = data
    return data


def refused(root, baseline, reason, evidence, *, control=None):
    before = snapshot(root)
    writer = Mock(wraps=Path.write_bytes)
    with pytest.raises(ValueError, match=f"^{reason}$") as error:
        stage_candidate(root, baseline=baseline, replacement=PROVIDER.read_bytes(), write=writer)
    writer.assert_not_called()
    assert snapshot(root) == before
    evidence["controls"][control or reason] = dict(reason=str(error.value), writes=writer.call_count)


def test_extension_baseline(original, run, evidence):
    root, baseline = original
    for name in ("on", "off"):
        check_case(name, ORIGINAL[name], baseline["cases"][name])
    logs = baseline["replay"]["logs"]
    pin = json.loads(logs["pin"]["stdout"])
    pin["vcs_info"]["commit_id"] = "0" * 40
    broken = logs | {"pin": logs["pin"] | {"stdout": json.dumps(pin)}}
    refused(root, baseline | {"replay": baseline["replay"] | {"logs": broken}}, "pin", evidence)
    failure = run_badge(root, run, "array-on", CASES["array-off"])
    assert failure["exit"] == 1
    evidence["failed_admission"] = failure
    refused(root, baseline | {"cases": baseline["cases"] | {"array-on": failure}}, "baseline", evidence)


@pytest.mark.parametrize("name", "array-on array-off array-restored on off restored unicode other".split())
def test_extension_membership(candidate, name):
    check_case(name, CASES[name], candidate["cases"][name])


def test_extension_literal_utf8(tmp_path, run, evidence):
    roster = tmp_path / "roster.json"
    roster.write_bytes(b'{"members":["Ada","Zo\xc3\xab"]}')
    probe = r"""
import codecs, locale, sys
from pathlib import Path
from roster import fixture_provider

locale.setlocale(locale.LC_CTYPE, "C")
path = Path(sys.argv[1])
with path.open() as stream:
    assert codecs.lookup(stream.encoding).name == "ascii", stream.encoding
assert fixture_provider(path)(person="Zo\u00eb") is True
"""
    result = run(PROVIDER.parent, "python", "-X", "utf8=0", "-c", probe, str(roster))
    assert result["exit"] == 0, result["stderr"]
    evidence["literal_utf8"] = result | {"sha256": digest(roster)}


@pytest.mark.parametrize("name", ["array-unenrolled", "unenrolled", *PLAN["B4"].split(), *PLAN["R2"].split()])
def test_extension_boundaries(candidate, name):
    check_case(name, CASES[name], candidate["cases"][name])


def test_extension_scope(original, candidate):
    before = original[1]["tree"]
    assert before[ADAPTER][1] != digest(PROVIDER)
    assert candidate["tree"] == before | {ADAPTER: (before[ADAPTER][0], digest(PROVIDER))}
    assert candidate["conformance"] == original[1]["conformance"]
    assert candidate["replay"] == original[1]["replay"]
    for name in CASES.keys() - set(PLAN["R1"].split()):
        assert candidate["cases"][name] == original[1]["cases"][name]


def test_extension_replacement(tmp_path, original, run):
    root, baseline = original
    copy = shutil.copytree(root, tmp_path / "trial", symlinks=True)
    replacement = PROVIDER.read_bytes() + b"\n"
    stage_candidate(copy, baseline=baseline, replacement=replacement, write=Path.write_bytes)
    data = observe(copy, run, CASES)
    scope = dict(before=baseline["tree"], after=data["tree"])
    result = compare_cases(list(PLAN), data["cases"], **scope, replacement_digest=sha256(replacement).hexdigest())
    assert result == {"status": "complete", "reasons": []}
    mismatch = compare_cases(list(PLAN), data["cases"], **scope, replacement_digest=digest(PROVIDER))
    assert mismatch == {"status": "incomplete", "reasons": ["unexpected tree"]}


@pytest.mark.parametrize("mutation", ["arrays", "sentinel"])
def test_extension_regression(tmp_path, original, run, evidence, mutation):
    root, baseline = original
    copy = shutil.copytree(root, tmp_path / "trial", symlinks=True)
    provider = PROVIDER.read_text(encoding="utf-8")
    if mutation == "arrays":
        provider = provider.replace("if isinstance(members, dict):", "if isinstance(members, list):\n"
                                    "            raise ValueError('arrays disabled')\n"
                                    "        if isinstance(members, dict):")
    replacement = provider.encode()
    stage_candidate(copy, baseline=baseline, replacement=replacement, write=Path.write_bytes)
    if mutation == "sentinel":
        (copy / "app/notes.txt").write_text("changed\n")
    data = observe(copy, run, CASES)
    for name in PLAN["R1"].split():
        check_case(name, CASES[name], data["cases"][name])
    result = compare_cases(list(PLAN), data["cases"], before=baseline["tree"], after=data["tree"],
                           replacement_digest=sha256(replacement).hexdigest())
    assert result["status"] == "incomplete"
    if mutation == "arrays":
        assert result["reasons"] == ["array-off", "array-on", "array-restored", "array-unenrolled"]
    else:
        assert result["reasons"] == ["unexpected tree"]
    evidence[mutation] = data | {"comparison": result}


@pytest.mark.parametrize("alias", [
    "sub/../roster.py", "absolute", "../notes.txt", "ROSTER.py", r"sub\..\roster.py",
    "artifacts//model.applicable.json", "./SKILL.md", "SKILL.md", "alias.py",
])
def test_extension_manifest_conflict(tmp_path, original, evidence, alias):
    root, baseline = original
    copy = shutil.copytree(root, tmp_path / "trial", symlinks=True)
    if alias == "alias.py":
        (copy / ADAPTER).with_name(alias).symlink_to("roster.py")
    relpath = str(copy / ADAPTER) if alias == "absolute" else alias
    manifest = json.loads((copy / MANIFEST).read_text())
    manifest["files"].append(dict(relpath=relpath, ownership="derived", sha256=digest(copy / ADAPTER)))
    (copy / MANIFEST).write_text(json.dumps(manifest))
    refused(copy, baseline | {"tree": snapshot(copy)}, "ownership", evidence, control=f"manifest-{alias}")


@pytest.mark.parametrize("reason", ["ownership", "link", "hardlink", "stale"])
def test_extension_refusal(tmp_path, original, evidence, reason):
    root, baseline = original
    copy = shutil.copytree(root, tmp_path / "trial", symlinks=True)
    if reason == "ownership":
        manifest = json.loads((copy / MANIFEST).read_text())
        manifest["files"].append(dict(relpath="roster.py", ownership="derived", sha256=digest(copy / ADAPTER)))
        (copy / MANIFEST).write_text(json.dumps(manifest))
    elif reason == "link":
        service = copy / "app/service"
        service.rename(tmp_path / "outside")
        service.symlink_to("../../outside", target_is_directory=True)
    elif reason == "hardlink":
        (tmp_path / "outside").hardlink_to(copy / ADAPTER)
    else:
        (copy / ADAPTER).write_text("# local edit\n")
    refused(copy, baseline, reason, evidence)


def test_extension_coverage(original, candidate, evidence):
    scope = dict(before=original[1]["tree"], after=candidate["tree"], replacement_digest=digest(PROVIDER))
    ids = [line.split()[1].rstrip(".") for line in (TRIAL / "badge-plan.md").read_text().splitlines()
           if line.startswith("- B")] + ["R1", "R2"]
    cases = candidate["cases"]
    assert set(ids) == {"B1", "B2", "B3", "B4", "B5", "R1", "R2"}
    assert {name for names in PLAN.values() for name in names.split()} == CASES.keys()
    evidence["comparison"] = compare_cases(ids, cases, **scope)
    assert evidence["comparison"] == {"status": "complete", "reasons": []}
    for name, invalid in [("omit", ids[1:]), ("duplicate", ids + ["R1"]), ("invent", ids + ["R3"])]:
        result = compare_cases(invalid, cases, **scope)
        assert result == {"status": "incomplete", "reasons": ["requirement IDs"]}
        evidence["controls"][name] = result
    partial = dict(cases)
    del partial["restored"]
    missing = compare_cases(ids, partial, **scope)
    assert missing == {"status": "incomplete", "reasons": ["case set"]}
    evidence["controls"]["missing_case"] = missing
    for name, field in [("missing_effect", "stdout"), ("missing_report", "stderr")]:
        damaged = cases | {"on": cases["on"] | {field: ""}}
        result = compare_cases(ids, damaged, **scope)
        assert result == {"status": "incomplete", "reasons": ["on"]}
        evidence["controls"][name] = result
    request = candidate["replay"]["logs"]["U1"]
    report = json.loads(request["stdout"])
    assert request["exit"] == 1 and report["verdict"] == "incomplete" and report["unresolved"] == ["U1"]
    control = compare_cases(ids, cases, **scope, unresolved=report["unresolved"])
    assert control == {"status": "incomplete", "reasons": ["U1"]}
    evidence["controls"]["U1"] = control
