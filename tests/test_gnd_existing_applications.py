"""Badge extension and per-installation replay on disposable copies."""
import ast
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
MODEL = "model.orm.yaml"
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
               PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0")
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
    if list(root.rglob("*.orm.yaml")) != [root / "app" / MODEL]:
        raise ValueError("model")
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


# The archived trial records its original toolchain. Only rebase the disposable
# copy, and bind both versioned outputs independently of the live replay.
BASE_METADATA = {
    MANIFEST: "6209163b2897193930e6db51f2262794ff289645c085b536ab7c3c05b16f012b",
    "app/service/artifacts/model.artifacts.json": "483c60130b7293310216f3ddc70d0cd0ed0a7574174166637f3d2f8f8d9070a3",
}


def prepare_current_trial(root, run):
    archived = json.loads((root / "evidence/results/pin.stdout").read_bytes())
    revision = archived["vcs_info"]["commit_id"]
    script = root / "evidence/replay.py"
    tree = ast.parse(script.read_text())
    pin, = (node for node in ast.walk(tree) if isinstance(node, ast.Constant) and node.value == revision)
    pin.value = GND_COMMIT
    script.write_text(ast.unparse(tree) + "\n")

    before = snapshot(root)
    generated = run(root / "app", "gnd", "codegen", MODEL, "--out", "service")
    assert generated["exit"] == 0, generated
    assert snapshot(root) == before | {key: (before[key][0], value) for key, value in BASE_METADATA.items()}


def baseline_trial(directory, run):
    source = snapshot(TRIAL)
    root = shutil.copytree(TRIAL, directory / "trial", symlinks=True)
    assert snapshot(root) == source
    prepare_current_trial(root, run)
    (root / "app/.local").write_text("hidden\n")
    sentinel = root / "app/notes.txt"
    sentinel.write_text("unrelated\n")
    sentinel.chmod(0o640)
    frozen = snapshot(root)
    history = replay(root, run)
    data = observe(root, run, ORIGINAL) | {"replay": history}
    assert data["tree"] == frozen and snapshot(TRIAL) == source
    assert not discrepancies(ORIGINAL, data["cases"])
    return root, data


@pytest.fixture(scope="module")
def original(tmp_path_factory, run, evidence):
    root, data = baseline_trial(tmp_path_factory.mktemp("original"), run)
    frozen, source = data["tree"], snapshot(TRIAL)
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
    evidence["controls"][control or reason] = dict(invocation="stage_candidate", input=identity(before),
                                                  reason=str(error.value), writes=writer.call_count, changes={})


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
    evidence[mutation] = regression(tmp_path, original, run, mutation)


def regression(tmp_path, original, run, mutation):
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
    return data | {"comparison": result}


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
    conflict(tmp_path, original, evidence, reason)


def conflict(tmp_path, original, evidence, reason):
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
    elif reason == "missing":
        (copy / "app" / MODEL).unlink()
    elif reason == "conflicting":
        shutil.copy2(copy / "app" / MODEL, copy / "other.orm.yaml")
    else:
        (copy / ADAPTER).write_text("# local edit\n")
    refused(copy, baseline, "model" if reason in ("missing", "conflicting") else reason, evidence, control=reason)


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


BEFORE = "1ff3649bc46306b3d8f44f46c361561c5b59afa338c01c61b5ba358070ca8eeb"
EVOLVE = [MODEL, "proposal.json", "--workspace", ".", "--records", "records", "--policy", "additive",
          "--format", "json"]


def checkout_proposal():
    operation = json.loads(PROVIDER.with_name("check_out.json").read_bytes())
    text = (TRIAL / "app" / MODEL).read_text() + "  - " + json.dumps(operation) + "\n"
    candidate = dict(text=text, sha256=sha256(text.encode()).hexdigest(), encoding="utf-8", media_type="application/yaml")
    add = dict(operation_id="checkout", kind="add", after=operation,
               locator=dict(locator_kind="element", collection="operations", element_id="check_out"))
    return dict(schema_version=3, proposal_id="checkout", expected_model_sha256=BEFORE,
                candidate_model=candidate, operations=[add], rationale="Remove the bound person's existing entry.",
                audit=dict(actor_id="fixture", origin="badge-plan", requested_at="2026-12-14T00:00:00Z"),
                linked_projects=[], artifacts=[])


def preview_checkout(work, run):
    assert digest(work / MODEL) == BEFORE
    proposal = checkout_proposal()
    (work / "proposal.json").write_text(json.dumps(proposal))
    before = snapshot(work)
    result = run(work, "gnd", "evolve", "preview", *EVOLVE, "--out", "preview.json")
    assert result["exit"] == 0, result["stderr"] + result["stdout"][:500]
    reviewed = snapshot(work)
    assert all(reviewed[key] == value for key, value in before.items())
    preview = json.loads((work / "preview.json").read_bytes())
    review_checkout(work, preview)
    return reviewed, result | {"inputs": before, "preview_sha256": PREVIEW}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def identity(value):
    return sha256(canonical(value).encode()).hexdigest()


# Reviewed pinned preview. Bind the entire report, including the verbalization and provenance.
AFTER = "d62fca9d4c28730f311d72b956cf353e9a36c12033d18631357ea0800833891f"
PREVIEW = "0e900f50642e57e7f98093842d41da7dd96b26e630fc8e6ec87e353a86b612fd"


def review_checkout(work, preview):
    proposal = checkout_proposal()
    assert digest(work / MODEL) == BEFORE and (work / "proposal.json").read_text() == json.dumps(proposal)
    add, = proposal["operations"]
    op = add["after"]
    atom = {"fact_type": "entry", "bind": {"person": "$person"}}
    assert op["parameters"] == [{"name": "person", "object_type": "person"}]
    condition, = op["preconditions"]
    assert condition["id"] == "requires_entry" and condition["require"] == [atom]
    assert op["effects"] == [{"retract": atom}]
    add.update(before=None, before_sha256=None, after_sha256=identity(op))
    assert preview["proposal"] == proposal and preview["proposal_sha256"] == identity(proposal)
    assert preview["before_model"]["text"].encode() == (work / MODEL).read_bytes()
    assert preview["candidate_model"] == proposal["candidate_model"]
    assert preview["affected_references"] == ["operations[check_out]"]
    assert preview["validation"] == {"valid": True, "warnings": [], "model_sha256": AFTER}
    assert not preview["breaking"] and preview["policy"] == "additive" and not preview["policy_issues"]
    assert [(e["reference"], e["change"]) for e in preview["blast_radius"]["entries"]] == [
        ("model", "modified"), ("model.verbalization", "modified"),
        ("operations[check_out]", "added"), ("operations[check_out].provenance", "added")]
    assert preview["preview_sha256"] == PREVIEW == identity({k: v for k, v in preview.items() if k != "preview_sha256"})


def apply_checkout(work, reviewed, run):
    if snapshot(work) != reviewed:
        raise ValueError("stale")
    preview = json.loads((work / "preview.json").read_bytes())
    review_checkout(work, preview)
    applied = run(work, "gnd", "evolve", "apply", *EVOLVE, "--preview", "preview.json")
    assert applied["exit"] == 0, applied["stderr"]
    state, end = json.JSONDecoder().raw_decode(applied["stdout"])
    record = json.loads(applied["stdout"][end:])
    for item in (state, record):
        assert (item["old_model_sha256"], item["new_model_sha256"], item["preview_sha256"]) == (BEFORE, AFTER, PREVIEW)
        assert item["proposal_sha256"] == preview["proposal_sha256"]
    assert record["published_with_drift"] is False and record["validation"] == preview["validation"]
    assert record["operations"] == preview["proposal"]["operations"]
    assert record["blast_radius_sha256"] == preview["blast_radius"]["report_sha256"]
    assert digest(work / MODEL) == AFTER
    return applied | {"inputs": reviewed}


def stale_checkout(work, reviewed, run, name):
    path = work / name
    saved = path.read_bytes()
    path.write_bytes(saved + b"\n")
    before = snapshot(work)
    command = Mock(wraps=run)
    with pytest.raises(ValueError, match="stale") as exc:
        apply_checkout(work, reviewed, command)
    command.assert_not_called()
    assert snapshot(work) == before
    path.write_bytes(saved)
    return dict(invocation="apply_checkout", input=before[name], refusal=str(exc.value), calls=command.call_count, changes={})


CHECKOUT_CASES = {"present": 0, "absent": 1, "missing": 2, "corrupt": 2, "reordered": 0, "duplicate": 0, "yaml": 0}


def checkout_input(app, name):
    source = f"../../checkout-{name}.json"
    if name == "missing":
        return source, None
    if name == "corrupt":
        return source, b"{"

    data = json.loads((app / "fixtures/native.json").read_bytes())
    ada, eve = {"person": "Ada"}, {"person": "Eve"}
    people = [eve, ada] if name == "reordered" else [ada, eve]
    entries = {"absent": [eve], "duplicate": [ada, eve, ada]}.get(name, people)
    data["facts"] = {"enrolled": people, "entry": entries}
    if name == "yaml":
        document = f"population: {canonical(data['population'])}\nfacts: {canonical(data['facts'])}\n"
        return "../../checkout.yaml", document.encode()
    return source, canonical(data).encode()


def checkout_case(root, run, name):
    app = root / "app"
    source, content = checkout_input(app, name)
    path = app / source
    if content is None:
        assert not path.exists()
        expected = None
    else:
        path.write_bytes(content)
        expected = sha256(content).hexdigest()
    before = snapshot(root)
    result = run(app, "python", "-m", "service.checkout", "--native", source, "--person", "Ada")
    assert snapshot(root) == before
    assert (digest(path) if path.exists() else None) == expected
    result["inputs"] = {source: expected}
    code = CHECKOUT_CASES[name]
    assert result["exit"] == code, result["stderr"]
    if code == 2:
        assert result["stdout"] == "" and "Traceback" not in result["stderr"]
        error = json.loads(result["stderr"])
        assert error["status"] == "unavailable" and error["diagnostic"]
        return result

    ada, eve = {"person": "Ada"}, {"person": "Eve"}
    post = {"enrolled": [eve, ada] if name == "reordered" else [ada, eve], "entry": [eve]}
    assert result["stdout"] == ("" if code else json.dumps(post, sort_keys=True) + "\n")
    report = json.loads(result["stderr"])
    assert report["error"] is None and report["exit_code"] == code
    assert report["outcome"] == ("violated" if code else "accepted")
    assert report["acceptance_ready"] is (code == 0)
    walk = report["transition"]
    assert walk["evaluated"] is True and not walk["pre_snapshot_verdicts"]
    assert walk["computed_post"]["facts"] == post
    step, = walk["steps"]
    assert step["operation"] == "check_out" and step["bindings"] == ada
    assert [(v["kind"], v["obligation"], v["verdict"]) for v in step["verdicts"]] == (
        [("precondition", "requires_entry", "fail"), ("retract-target", None, "fail")] if code else [])
    return result


@pytest.mark.parametrize("name", CHECKOUT_CASES)
def test_checkout_population(tmp_path, run, name):
    root = shutil.copytree(TRIAL, tmp_path / "trial")
    model = root / "app" / MODEL
    model.write_text(checkout_proposal()["candidate_model"]["text"])
    assert digest(model) == AFTER
    shutil.copy2(PROVIDER.with_name("checkout.py"), root / CALLER)
    checkout_case(root, run, name)


CONTRACT = "app/service/architecture.contract.yaml"
CALLER = "app/service/checkout.py"
GENERATED = {
    MANIFEST: "dd33799498cb81e48ca2dd1366bdbd0db1035fb2d19fd23d98c2bf02710c7554",
    "app/service/artifacts/model.verbalization.txt": "b4ae5ad57ba0d60600177bcc208f63840afe2b12e540b9c10f43553357a82f75",
    "app/service/artifacts/model.artifacts.json": "f37a990717eb5166f2c1c47c134f72d24670013ce94fb083f54143c9352a2c85",
}


def checkout_contract():
    old = (TRIAL / CONTRACT).read_text()
    return old.replace("modules:\n", """modules:
  - path: checkout.py
    symbols: [{name: main, parameters: []}]
""").replace("entry_points:\n", """entry_points:
  - module: checkout
    subcommands: []
    flags: [--person, --native]
    consumes: [entry]
    produces: [entry]
    exits: [{code: 0, meaning: accepted}, {code: 1, meaning: denied}, {code: 2, meaning: unavailable}]
""").encode()


def check_application(root, run):
    validated = run(root / "app", "gnd", "validate", MODEL)
    assert validated["exit"] == 0, validated
    calls = {name: checkout_case(root, run, name) for name in CHECKOUT_CASES}
    data = observe(root, run, CASES)
    contract = json.loads(data["conformance"]["stdout"])["architecture"]
    assert contract["declared"]["entry_points"] == 2 and "checkout.py" in contract["scanned"]
    assert not discrepancies(CASES, data["cases"])
    return data | {"checkout": calls, "validate": validated}


def copy_checkout_caller(caller, candidate):
    mode = caller.lstat().st_mode
    assert stat.S_ISREG(mode)
    expected = (mode, digest(caller))
    shutil.copy2(caller, candidate / CALLER)
    return expected


def test_model_change_caller_mode(tmp_path):
    caller = tmp_path / "checkout.py"
    shutil.copy2(PROVIDER.with_name("checkout.py"), caller)
    caller.chmod(0o664)
    candidate = tmp_path / "trial"
    (candidate / CALLER).parent.mkdir(parents=True)
    expected = copy_checkout_caller(caller, candidate)
    assert snapshot(candidate)[CALLER] == expected == (stat.S_IFREG | 0o664, digest(caller))


def model_change(directory, target, baseline, run):
    assert snapshot(target) == baseline and CALLER not in baseline
    owners = json.loads((target / MANIFEST).read_bytes())["files"]
    derived = {"app/service/" + f["relpath"] for f in owners if f["ownership"] == "derived"}
    assert GENERATED.keys() - {MANIFEST} <= derived
    assert CONTRACT in {"app/service/" + f["relpath"] for f in owners if f["ownership"] == "extension"}
    work = directory / "evolve"
    work.mkdir()
    shutil.copy2(target / "app" / MODEL, work)
    reviewed, command = preview_checkout(work, run)
    controls = {name: stale_checkout(work, reviewed, run, name) for name in (MODEL, "proposal.json", "preview.json")}
    applied = apply_checkout(work, reviewed, run)
    candidate = shutil.copytree(target, directory / "trial", symlinks=True)
    assert snapshot(candidate) == baseline
    shutil.copyfile(work / MODEL, candidate / "app" / MODEL)
    generated = run(candidate / "app", "gnd", "codegen", MODEL, "--out", "service")
    assert generated["exit"] == 0, generated
    outputs = GENERATED | {"app/" + MODEL: AFTER}
    changes = {key: (baseline[key][0], value) for key, value in outputs.items()}
    assert snapshot(candidate) == baseline | changes
    contract = checkout_contract()
    (candidate / CONTRACT).write_bytes(contract)
    changes[CONTRACT] = (baseline[CONTRACT][0], sha256(contract).hexdigest())
    changes[CALLER] = copy_checkout_caller(PROVIDER.with_name("checkout.py"), candidate)
    expected = baseline | changes
    assert snapshot(candidate) == expected
    tested = check_application(candidate, run)
    assert snapshot(candidate) == expected and tested["tree"] == expected
    assert snapshot(target) == baseline
    assert all((target / path).lstat().st_nlink == 1 for path in changes if path in baseline)
    for path in changes:
        shutil.copy2(candidate / path, target / path)
    assert snapshot(target) == expected
    checked = check_application(target, run)
    assert checked == tested and snapshot(target) == expected
    return dict(preview=command, controls=controls, apply=applied, generate=generated, changes=changes,
                verified=checked, candidate_sha256=identity(tested))


PLUGINS = ("dvtp", "dvtm")
NOTES = ROOT / ".planning/milestones/gnd-application-adoption/notes/phase-2/extension"


def installed_skills(directory, plugin):
    package = shutil.copytree(ROOT / "plugins" / plugin, directory / plugin)
    reviewed = json.loads((ROOT / "tests/fixtures/plugin-parity/cells.json").read_bytes())["documents"]
    files = {}
    for name in ("gnd-existing-applications/SKILL.md", "gnd-existing-applications/agents/openai.yaml",
                 "gnd-application/SKILL.md"):
        path = package / "skills" / name
        expected = reviewed["skills/" + name]
        files[name] = digest(path)
        assert files[name] == (expected[plugin] if isinstance(expected, dict) else expected)
    skill = package / "skills/gnd-existing-applications"
    instructions = (skill / "SKILL.md").read_text()
    assert "disable-model-invocation: true" in instructions.split("---")[1]
    assert "allow_implicit_invocation: false" in (skill / "agents/openai.yaml").read_text()
    assert "Review the preview" in instructions and "Stop on drift" in instructions
    return package, files


def new_app_guard(directory, package, run):
    instructions = (package / "skills/gnd-application/SKILL.md").read_text()
    assert "Inspect the destination including hidden\nfiles before writing. Stop if it contains anything." in instructions
    target = directory / "new-app"
    target.mkdir()
    (target / ".keep").touch()
    before = snapshot(target)
    # Execute the installed prose's directory check. The skill has no executable entry point.
    inspect = run(target, "python", "-I", "-c",
                  "import os, sys; names = os.listdir('.'); print(names); sys.exit(bool(names))")
    assert inspect["exit"] == 1 and inspect["stdout"] == "['.keep']\n"
    assert snapshot(target) == before
    return inspect | {"inputs": before, "changes": {}}


def installed_trial(directory, plugin, run):
    package, skills = installed_skills(directory, plugin)
    cases = {"new-app": new_app_guard(directory, package, run)}
    original = baseline_trial(directory / "source", run)
    root, baseline = original
    cases["baseline"] = baseline
    controls = {"controls": {}}
    for reason in ("ownership", "link", "missing", "conflicting", "stale"):
        conflict(directory / reason, original, controls, reason)
    cases.update(controls["controls"])
    cases["regression"] = regression(directory / "regression", original, run, "arrays")
    target = shutil.copytree(root, directory / "provider/trial", symlinks=True)
    stage_candidate(target, baseline=baseline, replacement=PROVIDER.read_bytes(), write=Path.write_bytes)
    provider = observe(target, run, CASES)
    scope = dict(before=baseline["tree"], after=provider["tree"], replacement_digest=digest(PROVIDER))
    result = compare_cases(list(PLAN), provider["cases"], **scope)
    assert result == {"status": "complete", "reasons": []}
    assert provider["conformance"] == baseline["conformance"]
    for name in CASES.keys() - set(PLAN["R1"].split()):
        assert provider["cases"][name] == baseline["cases"][name]
    cases["provider"] = provider | {"comparison": result, "changes": {ADAPTER: provider["tree"][ADAPTER]}}
    control = target / "evidence/control"
    request = run(control, "python", "-IS", "evaluate.py", "capabilities.json", "extension.json")
    report = json.loads(request["stdout"])
    unresolved = report["unresolved"]
    assert request["exit"] == 1 and report["verdict"] == "incomplete" and unresolved == ["U1"]
    incomplete = compare_cases(list(PLAN), provider["cases"], **scope, unresolved=unresolved)
    assert incomplete == {"status": "incomplete", "reasons": ["U1"]}
    assert snapshot(target) == provider["tree"]
    cases["U1"] = request | {"inputs": snapshot(control), "comparison": incomplete, "changes": {}}
    cases["model"] = model_change(directory, target, provider["tree"], run)
    assert snapshot(root) == baseline["tree"]
    return dict(plugin=plugin, skills=skills, revision=GND_COMMIT, driver=digest(Path(__file__)),
                plan=PLAN, cases=cases)


def trial_bytes(actual):
    return (json.dumps(actual, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def verify_evidence(path, actual):
    # Exact canonical bytes also reject duplicate JSON keys and bool/int substitutions.
    assert path.is_file() and not path.is_symlink(), f"missing trial {path}"
    assert digest(path) == sha256(trial_bytes(actual)).hexdigest(), f"trial differs: {path}"


def run_installations(tmp_path, run, notes, trial):
    """Capture one real installation or independently replay both against the retained files."""
    capture = os.getenv("DVT_GND_CAPTURE")
    required = os.getenv("DVT_GND_REPLAY") == "required"
    plugins = PLUGINS
    if capture:
        folder = Path(capture).resolve()
        assert not required and not folder.is_relative_to(ROOT)
        selected = os.environ["DVT_GND_PLUGIN"]
        assert selected in PLUGINS
        plugins = (selected,)
        folder.mkdir(parents=True, exist_ok=True)
    else:
        folder = notes if required else tmp_path
    for plugin in plugins:
        actual = trial(tmp_path / plugin, plugin, run)
        assert actual["plugin"] == plugin
        path = folder / f"{plugin}.json"
        if not required:
            with path.open("xb") as stream:
                stream.write(trial_bytes(actual))
        verify_evidence(path, actual)
        yield actual


def test_installed_extension(tmp_path, run):
    results = list(run_installations(tmp_path, run, NOTES, installed_trial))
    if len(results) == 2:
        first, second = results
        assert first["skills"] != second["skills"]
        assert identity(first["cases"]) == identity(second["cases"])
    actual = results[0]
    path = tmp_path / "damaged.json"
    with pytest.raises(AssertionError, match="missing trial"):
        verify_evidence(path, actual)
    cases = actual["cases"]
    for change in ({"plugin": "other"}, {"skills": {}}, {"revision": "stale"}, {"cases": {}},
                   {"cases": cases | {"provider": "skipped"}}, {"cases": cases | {"U1": cases["U1"] | {"exit": 0}}},
                   {"cases": cases | {"model": cases["model"] | {"changes": {}}}}):
        path.write_bytes(trial_bytes(actual | change))
        with pytest.raises(AssertionError, match="trial differs"):
            verify_evidence(path, actual)
