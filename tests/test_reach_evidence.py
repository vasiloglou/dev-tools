"""End-to-end static inference and behavioral replay in immutable Git views."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/commit-checks/scripts"
sys.path.insert(0, str(SCRIPTS))
import reach_evidence as ev


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args], text=True).strip()


@pytest.fixture
def comparison(tmp_path):
    git(tmp_path, "init", "-q")
    git(tmp_path, "config", "user.name", "Fixture")
    git(tmp_path, "config", "user.email", "fixture@example.org")
    p = tmp_path / "app.py"
    p.write_text("def helper(x): return x + 1\ndef root(x):\n    return x\n")
    git(tmp_path, "add", ".")
    git(tmp_path, "commit", "-qm", "base")
    base = git(tmp_path, "rev-parse", "HEAD")
    p.write_text(p.read_text().replace("    return x", "    if x:\n        return helper(x)\n    return x"))
    git(tmp_path, "commit", "-qam", "growth")
    policy = {"version":1,"roots":{"public":{"path":"app.py","name":"root"}},
              "source_dirs":["."],"threshold":1,"runtime":True}
    return tmp_path, base, git(tmp_path, "rev-parse", "HEAD"), policy


def test_growth_replay(comparison):
    required = ev.verify(*comparison, evidence=None)
    rows = required["obligations"]
    assert rows and not required["ok"]
    evidence = {"version":1, "rows":{r["id"]: {"disposition":"Exercise the positive branch",
                "head":{"args":[2],"expect":3}} for r in rows}}
    result = ev.verify(*comparison, evidence=evidence)
    assert result["ok"] and result["policy_proofs"]
    assert any(r["relationship"] == "dependency" for r in result["obligations"])
    for item in evidence["rows"].values():
        item["head"] = {"args":[0],"expect":0}
    # The condition itself is an added executable statement in this fixture.
    for item in evidence["rows"].values():
        item["head"]["expect"] = 17
    assert not ev.verify(*comparison, evidence=evidence)["ok"]


def commit_file(repo, path, content):
    (repo/path).write_text(content)
    git(repo,"add","-A")
    git(repo,"commit","-qm","fixture")
    return git(repo,"rev-parse","HEAD")


def receipts(rows, **scenarios):
    return {"version":1, "rows":{r["id"]:dict(disposition="Exercise the specified public outcome",**scenarios)
                                for r in rows}}


def test_old_span_and_controlled_nonhit(comparison):
    repo, _, _, policy = comparison
    base = commit_file(repo,"app.py","def helper(): return 1\ndef root(x):\n    if x:\n        return helper()\n    return 0\n")
    head = commit_file(repo,"app.py","def root(x):\n    return int(bool(x))\n")
    policy["threshold"] = 30
    missing = ev.verify(repo,base,head,policy)
    assert not missing["ok"] and {r["subject"]["kind"] for r in missing["obligations"]} == {"deleted_definition","removed_arm"}
    evidence = receipts(missing["obligations"],base={"args":[False],"expect":0},head={"args":[False],"expect":0})
    missed = ev.verify(repo,base,head,policy,evidence=evidence)
    assert all(r["base_span_observed"] is False for r in missed["obligations"])
    assert not missed["ok"] and {r["outcome"] for r in missed["obligations"]} == {"unexercised"}
    assert len(missed["missing"]) == len(missed["obligations"])
    assert all("never ran the removed code" in e["reason"] for e in missed["errors"])
    for reason, accepted in (("The branch needs a retired device", True), ("  ", False), (True, False)):
        for spec in evidence["rows"].values():
            spec["unexercised"] = reason
        report = ev.verify(repo,base,head,policy,evidence=evidence)
        assert report["ok"] is accepted
        assert {r["outcome"] for r in report["obligations"]} == {"acknowledged" if accepted else "unexercised"}
    for spec in evidence["rows"].values():
        spec.update(unexercised="A reason cannot replace the replay")
        del spec["head"]
    assert not ev.verify(repo,base,head,policy,evidence=evidence)["ok"]


def test_reachable_removal_runs_the_old_code(comparison):
    repo, _, _, policy = comparison
    base = commit_file(repo,"app.py","def helper(): return 1\ndef root(x):\n    if x:\n        return helper()\n    return 0\n")
    head = commit_file(repo,"app.py","def root(x):\n    return int(bool(x))\n")
    policy["threshold"] = 30
    rows = ev.verify(repo,base,head,policy)["obligations"]
    assert {r["static"]["code"] for r in rows} == {"proved"}
    evidence = receipts(rows,base={"args":[True],"expect":1},head={"args":[True],"expect":1})
    report = ev.verify(repo,base,head,policy,evidence=evidence)
    assert report["ok"], report["errors"]
    assert {r["outcome"] for r in report["obligations"]} == {"exercised"}
    for spec in evidence["rows"].values():
        spec["head"]["expect"] = 2
    assert not ev.verify(repo,base,head,policy,evidence=evidence)["ok"]


@pytest.mark.parametrize(("before","skipped","ran"), [
    ("def root(x):\n    if x: return 1\n    return 0\n", (0,0), (5,1)),
    ("def root(x):\n    if (x and\n        x): return 1\n    return 0\n", (0,0), (5,1)),
    ("def root(x):\n    n = 0\n    for i in range(x): n += i\n    return n\n", (0,0), (3,3)),
    ("def root(x):\n    match x:\n        case 5: return 1\n    return 0\n", (0,0), (5,1)),
    ("def root(x):\n    try:\n        return 1 // x\n    except KeyError: return 7\n    except ZeroDivisionError:\n        return 0\n",
     (0,0), None),
])
def test_header_line_does_not_exercise_its_arm(comparison, before, skipped, ran):
    """A line shared by a condition and its body cannot show that the body ran."""
    repo, _, _, policy = comparison
    base = commit_file(repo,"app.py",before)
    head = commit_file(repo,"app.py","def root(x):\n    return {0:0,3:3,5:1}[x]\n")
    policy["threshold"] = 30
    rows = ev.verify(repo,base,head,policy)["obligations"]
    for case in filter(None,(skipped,ran)):
        scenario = {"args":[case[0]],"expect":case[1]}
        evidence = receipts(rows,base=scenario,head=scenario)
        report = ev.verify(repo,base,head,policy,evidence=evidence)
        lines = [r["outcome"] for r in report["obligations"] if r["subject"]["span"][0] == r["subject"]["span"][1]]
        assert lines and not report["ok"] and "unexercised" in lines
        for spec in evidence["rows"].values():
            spec["unexercised"] = "The condition and body share a line"
        assert ev.verify(repo,base,head,policy,evidence=evidence)["ok"]


def test_body_on_its_own_line_and_one_line_function_count(comparison):
    repo, _, _, policy = comparison
    base = commit_file(repo,"app.py","def helper(): return 1\ndef root(x):\n    if x:\n        if x > 1: return 3\n        return helper()\n    return 0\n")
    head = commit_file(repo,"app.py","def root(x):\n    return x\n")
    policy["threshold"] = 30
    rows = ev.verify(repo,base,head,policy)["obligations"]
    scenario = {"args":[1],"expect":1}
    report = ev.verify(repo,base,head,policy,evidence=receipts(rows,base=scenario,head=scenario))
    outcomes = {(r["subject"]["kind"],*r["subject"]["span"]):r["outcome"] for r in report["obligations"]}
    assert outcomes[("deleted_definition",1,1)] == "exercised"
    assert outcomes[("removed_arm",4,5)] == "exercised"
    assert outcomes[("removed_arm",4,4)] == "unexercised"


@pytest.mark.parametrize(("before","after","case","outcomes"), [
    ("def root(x):\n    if x:\n        try: return 1\n        except KeyError:\n            return 2\n    return 0\n",
     "def root(x):\n    return 1 if x else 0\n", (1,1), {(3,3):"exercised",(3,5):"exercised",(5,5):"unexercised"}),
    ("def root(x):\n    try:\n        return 1 // x\n    except: return 0\n",
     "def root(x):\n    return 0 if x == 0 else 1 // x\n", (0,0), {(3,3):"exercised",(4,4):"exercised"}),
    ("def root(x):\n    match x:\n        case 5:\n            return 1\n        case _: return 0\n",
     "def root(x):\n    return int(x == 5)\n", (0,0), {(4,4):"unexercised",(5,5):"exercised"}),
    ("def root(x):\n    match x:\n        case y if y > 4: return 1\n    return 0\n",
     "def root(x):\n    return int(x > 4)\n", (0,0), {(3,3):"unexercised"}),
    ("def root(x):\n    if x:\n        if x > 1: return 3\n        if x > 2: return 4\n    return 0\n",
     "def root(x):\n    return 0\n", (1,0), {(3,3):"unexercised",(3,4):"exercised",(4,4):"unexercised"}),
    ("def root(x):\n    if x: return max(x,\n                      0)\n    return 0\n",
     "def root(x):\n    return x\n", (1,1), {(2,3):"exercised"}),
])
def test_shared_line_is_judged_for_its_own_arm(comparison, before, after, case, outcomes):
    """Only a header that can skip its body makes their shared line ambiguous, and only for that body."""
    repo, _, _, policy = comparison
    base, head = commit_file(repo,"app.py",before), commit_file(repo,"app.py",after)
    policy["threshold"] = 30
    rows = ev.verify(repo,base,head,policy)["obligations"]
    scenario = {"args":[case[0]],"expect":case[1]}
    report = ev.verify(repo,base,head,policy,evidence=receipts(rows,base=scenario,head=scenario))
    assert {tuple(r["subject"]["span"]):r["outcome"] for r in report["obligations"]} == outcomes
    assert report["ok"] == ("unexercised" not in outcomes.values())


@pytest.mark.parametrize("before", [
    "def root(x):\n    if x:\n        if x > 1: return 3\n    return 0\n",
    "def root(x):\n    if x > 1:\n        return 3\n    elif x > 0: return 0\n    return 0\n",
])
def test_arms_on_the_same_lines_are_one_obligation(comparison, before):
    """The line cannot show whether the inner arm ran, so their single obligation needs a reason."""
    repo, _, _, policy = comparison
    base = commit_file(repo,"app.py",before)
    head = commit_file(repo,"app.py","def root(x):\n    return 0\n")
    policy["threshold"] = 30
    rows = ev.verify(repo,base,head,policy)["obligations"]
    assert len({r["id"] for r in rows}) == len(rows)
    scenario = {"args":[1],"expect":0}
    evidence = receipts(rows,base=scenario,head=scenario)
    report = ev.verify(repo,base,head,policy,evidence=evidence)
    shared = [r for r in report["obligations"] if r["subject"]["span"][0] == before[:before.index(": return")].count("\n") + 1]
    assert not report["ok"] and [r["outcome"] for r in shared] == ["unexercised"]
    for spec in evidence["rows"].values():
        spec["unexercised"] = "The condition and body share a line"
    assert ev.verify(repo,base,head,policy,evidence=evidence)["ok"]


def test_missing_disposition_is_named(comparison):
    repo, _, _, policy = comparison
    base = commit_file(repo,"app.py","def helper(): return 1\ndef root(x): return helper()\n")
    head = commit_file(repo,"app.py","def root(x): return 1\n")
    policy["threshold"] = 30
    rows = ev.verify(repo,base,head,policy)["obligations"]
    evidence = receipts(rows,base={"args":[1],"expect":1},head={"args":[1],"expect":1})
    for spec in evidence["rows"].values():
        del spec["disposition"]
    report = ev.verify(repo,base,head,policy,evidence=evidence)
    assert not report["ok"] and {r["outcome"] for r in report["obligations"]} == {"exercised"}
    assert [e["reason"] for e in report["errors"]] == ["supply a disposition"] * len(rows)


@pytest.fixture
def probes(monkeypatch):
    """Record each replay the verifier launches."""
    launched, execute = [], ev.execute
    def record(python, script, request, cwd, *flags):
        if script.name == "reach_probe.py":
            launched.append(request)
        return execute(python,script,request,cwd,*flags)
    monkeypatch.setattr(ev,"execute",record)
    return launched


@pytest.mark.parametrize(("before","after","code"), [
    ("def unused(): return 1\ndef root(x): return x\n", "def root(x): return x\n", "unproved"),
    ("class C:\n    def m(self, x):\n        if x:\n            return 1\n        return 0\ndef root(x): return x\n",
     "class C:\n    def m(self, x):\n        return 0\ndef root(x): return x\n", "unsupported_target"),
])
def test_unreached_removal_is_reported_without_a_replay(comparison, probes, before, after, code):
    repo, _, _, policy = comparison
    base = commit_file(repo,"app.py",before)
    head = commit_file(repo,"app.py",after)
    policy["threshold"] = 30
    report = ev.verify(repo,base,head,policy)
    assert report["ok"], report["errors"]
    assert [(r["static"]["code"],r["outcome"]) for r in report["obligations"]] == [(code,"unexercised")]
    assert probes == []
    rows = report["obligations"]
    evidence = receipts(rows,base={"args":[2],"expect":2},head={"args":[2],"expect":3})
    failed = ev.verify(repo,base,head,policy,evidence=evidence)
    assert not failed["ok"] and failed["errors"]
    assert [m["id"] for m in failed["missing"]] == [r["id"] for r in rows] and not failed["policy_proofs"]
    for spec in evidence["rows"].values():
        spec["head"]["expect"] = 2
    supplied = ev.verify(repo,base,head,policy,evidence=evidence)
    assert supplied["ok"] and supplied["obligations"][0]["outcome"] == "unexercised"
    for spec in evidence["rows"].values():
        del spec["head"]
    assert not ev.verify(repo,base,head,policy,evidence=evidence)["ok"]


def test_obligations_share_one_identical_run(comparison, probes):
    rows = ev.verify(*comparison)["obligations"]
    assert len(rows) == 2 and probes == []
    evidence = receipts(rows,head={"args":[2],"expect":3})
    assert ev.verify(*comparison,evidence=evidence)["ok"] and len(probes) == 1
    probes.clear()
    wrong = receipts(rows,head={"args":[2],"expect":4})
    report = ev.verify(*comparison,evidence=wrong)
    assert not report["ok"] and len(probes) == 1
    assert {e["id"] for e in report["errors"]} == {r["id"] for r in rows}
    probes.clear()
    first, second = evidence["rows"].values()
    second["head"] = {"args":[3],"expect":4}
    assert ev.verify(*comparison,evidence=evidence)["ok"] and len(probes) == 2


def test_runs_are_separate_for_each_subject_and_side(comparison, probes):
    repo, _, _, policy = comparison
    base = commit_file(repo,"app.py","def a(x):\n    if x:\n        return 1\n    return 1\ndef b(x):\n    if x:\n        return 1\n    return 1\n"
                       "def root(x): return a(x) + b(x)\n")
    head = commit_file(repo,"app.py","def a(x): return 1\ndef b(x): return 1\ndef root(x): return a(x) + b(x)\n")
    policy["threshold"] = 30
    rows = ev.verify(repo,base,head,policy)["obligations"]
    assert {r["subject"]["name"] for r in rows} == {"a","b"}
    evidence = receipts(rows,base={"args":[1],"expect":2},head={"args":[1],"expect":2})
    report = ev.verify(repo,base,head,policy,evidence=evidence)
    assert report["ok"], report["errors"]
    assert sorted(p["subject_name"] for p in probes) == ["a","a","b","b"]


def test_runtime_misses_added_branch_and_stale_snapshot(comparison):
    repo, _, _, policy = comparison
    base = commit_file(repo,"app.py","def root(x):\n    if x:\n        return 4\n    return 0\n")
    head = commit_file(repo,"app.py","def root(x):\n    if x:\n        y = 4\n        return y\n    return 0\n")
    policy["threshold"] = 2
    report = ev.verify(repo,base,head,policy)
    evidence = receipts(report["obligations"],head={"args":[False],"expect":0})
    assert not ev.verify(repo,base,head,policy,evidence=evidence)["ok"]
    for spec in evidence["rows"].values():
        spec["head"] = {"args":[True],"expect":4}
    assert ev.verify(repo,base,head,policy,evidence=evidence)["ok"]
    later = commit_file(repo,"unrelated.py","value = 1\n")
    assert not ev.verify(repo,base,later,policy,evidence=evidence)["ok"]


def test_typed_snapshot_limit_and_root_validation(comparison):
    repo, base, _, policy = comparison
    head = commit_file(repo,"overloads.py","from typing import overload\n@overload\ndef f(x:int)->int: ...\ndef f(x): return x\n")
    report = ev.verify(repo,base,head,policy)
    assert all(row["static"]["code"] == "ambiguous_definitions" and row["new_head_limitation"] for row in report["obligations"])
    policy["roots"]["public"]["name"] = "absent"
    with pytest.raises(ValueError,match="missing mandatory base root"):
        ev.verify(repo,base,head,policy)


def test_wrong_logical_root_invalidates_receipt(comparison):
    repo,base,head,policy = comparison
    report = ev.verify(repo,base,head,policy)
    evidence = receipts(report["obligations"],head={"args":[2],"expect":3})
    policy["roots"] = {"different":{"path":"app.py","name":"helper"}}
    assert not ev.verify(repo,base,head,policy,evidence=evidence)["ok"]


def test_replacement_and_retirement(comparison):
    repo,_,_,policy = comparison
    base = commit_file(repo,"app.py","def root(x): return x\ndef control(x): return x\n")
    head = commit_file(repo,"app.py","def next_entry(x): return x\ndef control(x): return x\n")
    config = {"version":1,"rows":{},"transitions":{"public":{"replacement":{"path":"app.py","name":"next_entry"}}}}
    for retire in [False,True]:
        if retire:
            config["transitions"]["public"] = {"retired":{"control":{"path":"app.py","name":"control"},
                                                "expected":"missing callable root","reason":"retire public root"}}
        initial = ev.verify(repo,base,head,policy,evidence=config)
        assert any(row["subject"]["kind"] == "root_transition" for row in initial["obligations"])
        config["rows"] = receipts(initial["obligations"],base={"args":[2],"expect":2},head={"args":[2],"expect":2})["rows"]
        report = ev.verify(repo,base,head,policy,evidence=config)
        assert report["ok"], report["errors"]


def test_docstring_metadata_is_bound(comparison):
    repo,_,_,policy = comparison
    base = commit_file(repo,"app.py",'def root(x):\n    """old"""\n    return x\n')
    head = commit_file(repo,"app.py",'def root(x):\n    """new\ntext\nmore"""\n    return x\n')
    policy["threshold"] = 3
    report = ev.verify(repo,base,head,policy)
    evidence = receipts(report["obligations"],head={"args":[1],"expect":1,"metadata":{"docstring":"new\ntext\nmore"}})
    assert ev.verify(repo,base,head,policy,evidence=evidence)["ok"]
    for row in evidence["rows"].values():
        row["head"]["metadata"]["docstring"] = "wrong"
    assert not ev.verify(repo,base,head,policy,evidence=evidence)["ok"]


def test_unsupported_method_requires_behavior(comparison):
    repo,_,_,policy = comparison
    base = commit_file(repo,"app.py","class C:\n    def m(self): return 2\ndef root(x): return C().m()\n")
    head = commit_file(repo,"app.py","class C:\n    def m(self):\n        v = 3\n        return v\ndef root(x): return C().m()\n")
    report = ev.verify(repo,base,head,policy)
    assert any(row["static"]["code"] == "unsupported_target" and "enclosing" in row for row in report["obligations"])
    evidence = receipts(report["obligations"],base={"args":[1],"expect":2},head={"args":[1],"expect":3})
    assert ev.verify(repo,base,head,policy,evidence=evidence)["ok"]


def test_policy_certificate_rejects_tamper(tmp_path):
    fact = {"root":"r","id":"id"}
    facts = {name:[fact] for name in ("obligation","disposition","witness","observed","covered")}
    facts.update(fallback=[],bounded=[],removal=[],acknowledged=[],unsupplied=[])
    out = ev.execute(ev.python_for_gnd(),Path(ev.__file__),
                     {"worker":str(ev.worker_path()),"facts":facts},tmp_path,"--judge")
    cert = out["certificates"][0]
    pop = dict(format_version=2,instances={},facts=facts,population=dict(model_id="urn:dev-tools:evidence:1",
               model="reach_evidence.orm.json",source="tool-output",covers=list(facts)))
    model = ev.HERE / "reach_evidence.orm.json"
    population = tmp_path/"population.json"
    certificate = tmp_path/"certificate.json"
    population.write_text(json.dumps(pop))
    def replay():
        certificate.write_text(json.dumps(cert))
        return int(subprocess.check_output([ev.python_for_gnd(),"-I","-c",
            "from gnd import api; import sys; print(api.replay(*sys.argv[1:])['exit_code'])",
            str(model),str(population),str(certificate)]))
    assert replay() == 0
    root = next(n for n in cert["nodes"] if n["id"] == cert["results"][0]["root"])
    original = root["premises"].copy()
    root["premises"] = original[:-1]
    assert replay() == 1
    root["premises"] = original
    pop["facts"]["observed"] = []
    population.write_text(json.dumps(pop))
    assert replay() == 3


def test_two_calls_on_one_line(comparison):
    repo,base,_,policy = comparison
    head = commit_file(repo,"app.py","def helper(x): return x + 1\ndef root(x):\n    return helper(x) + helper(x)\n")
    rows = ev.verify(repo,base,head,policy)["obligations"]
    deps = [r["id"] for r in rows if r["relationship"] == "dependency"]
    assert len(set(deps)) == 2


def test_alias_is_still_a_public_entry(comparison):
    repo,_,_,policy = comparison
    base = commit_file(repo,"app.py","def root(x): return x\ndef control(x): return x\n")
    head = commit_file(repo,"app.py","def next_entry(x): return x\nroot = next_entry\ndef control(x): return x\n")
    doc = {"version":1,"rows":{},"transitions":{"public":{"retired":{
        "control":{"path":"app.py","name":"control"},"reason":"claimed removed","expected":"present"}}}}
    rows = ev.verify(repo,base,head,policy,evidence=doc)["obligations"]
    doc["rows"] = receipts(rows,base={"args":[1],"expect":1},head={"args":[1],"expect":1})["rows"]
    assert not ev.verify(repo,base,head,policy,evidence=doc)["ok"]


def test_unchanged_replacement_refuses(comparison):
    repo,_,_,policy = comparison
    base = commit_file(repo,"app.py","def root(x): return x\ndef other(x): return x\n")
    head = commit_file(repo,"app.py","def other(x): return x\n")
    doc = {"version":1,"rows":{},"transitions":{"public":{"replacement":{"path":"app.py","name":"other"}}}}
    rows = ev.verify(repo,base,head,policy,evidence=doc)["obligations"]
    doc["rows"] = receipts(rows,base={"args":[1],"expect":1},head={"args":[1],"expect":1})["rows"]
    assert not ev.verify(repo,base,head,policy,evidence=doc)["ok"]


def test_local_root_substitution_needs_history_receipt(comparison):
    repo,origin,_,policy = comparison
    base = commit_file(repo,"app.py","def new(x): return x\n")
    head = commit_file(repo,"app.py","def new(x):\n    y = x\n    return y\n")
    doc = {"version":1,"rows":{},"transitions":{"public":{"phase_base":{"path":"app.py","name":"new"}}}}
    result = ev.verify(repo,base,head,policy,evidence=doc,policy_base=origin)
    assert any(r["subject"]["kind"] == "root_transition" for r in result["obligations"])
    for _ in range(2):
        doc["rows"].update(receipts(result["obligations"],base={"args":[0],"expect":0},
                                     head={"args":[0],"expect":0})["rows"])
        result = ev.verify(repo,base,head,policy,evidence=doc,policy_base=origin)
    assert result["ok"], result["errors"]
    assert {r["subject"]["kind"] for r in result["obligations"]} >= {"root_transition","growth"}


def test_relative_dependency_label(comparison):
    repo,_,_,policy = comparison
    (repo/"pkg").mkdir()
    (repo/"pkg"/"helpers.py").write_text("def h(): return 2\n")
    base = commit_file(repo,"pkg/app.py","from .helpers import h\ndef root(x): return x\n")
    head = commit_file(repo,"pkg/app.py","from .helpers import h\ndef root(x):\n    return h()\n")
    policy["roots"] = {"public":{"path":"pkg/app.py","name":"root"}}
    deps = [r["target"] for r in ev.verify(repo,base,head,policy)["obligations"] if r["relationship"]=="dependency"]
    assert deps == ["pkg.helpers:h"]


def test_invalid_evidence_is_diagnostic(comparison):
    with pytest.raises(ValueError,match="rows must be objects"):
        ev.verify(*comparison,evidence={"version":1,"rows":{"bad":[]}})


@pytest.mark.parametrize("provider", ["dvtm"])
def test_probe_follows_calls_through_untracked_frames(tmp_path, provider):
    probe = ROOT / "plugins" / provider / "skills/commit-checks/scripts/reach_probe.py"
    (tmp_path / "app.py").write_text("from bridge import invoke\ndef start(): return invoke()\n")
    (tmp_path / "bridge.py").write_text(
        "import sys, subject\ndef invoke(): return sys._getframe().f_trace is None, subject.run()\n")
    (tmp_path / "subject.py").write_text("def run():\n    return 42\ndef unused():\n    return 0\n")
    request = dict(entry=dict(path="app.py", name="start"), module="app", case={}, dirs=["."],
                   paths=["subject.py"], subject_name="run")
    result = ev.execute(sys.executable, probe, request, tmp_path)
    assert result["entered"]
    assert result["observation"] == {"value": [True, 42], "stdout": ""}
    assert result["hits"] == {"app.py": [], "subject.py": [2]}


@pytest.mark.parametrize("provider", ["dvtm"])
def test_named_cli_probe(tmp_path, provider):
    probe = ROOT / "plugins" / provider / "skills/commit-checks/scripts/reach_probe.py"
    (tmp_path / "cli.py").write_text(
        "import sys\nargs = sys.argv[1:]\ndef main():\n    print(*args)\n    raise SystemExit(7)\n")
    case = {"argv": ["tool", "describe"]}
    request = dict(entry=dict(path="cli.py", name="main"), module="cli", case=case,
                   dirs=["."], paths=[], subject_name="main")
    result = ev.execute(sys.executable, probe, request, tmp_path)
    assert result["entered"] and result["hits"]["cli.py"] == [4, 5]
    assert result["observation"] == {"value": 7, "stdout": "tool describe\n"}
    for invalid in ({"argv": [1]}, {**case, "args": []}, {**case, "kwargs": {}}):
        with pytest.raises(ValueError, match="expected a string list"):
            ev.execute(sys.executable, probe, dict(request, case=invalid), tmp_path)
    with pytest.raises(ValueError, match="exited 7"):
        ev.execute(sys.executable, probe, dict(request, case={}), tmp_path)


def test_runtime_side_effect_is_private(tmp_path):
    class View:
        root = tmp_path
        dirs = ["."]
        links = {}
        runtime_copy = ev.Snapshot.runtime_copy
    (tmp_path/"app.py").write_text('from pathlib import Path\nPath("marker").touch()\n')
    assert ev.retired_outcome(View(),{"path":"app.py","name":"old"}) == "missing callable old"
    assert not (tmp_path/"marker").exists()


def test_unchanged_renamed_destination_refuses(comparison):
    repo,_,_,policy = comparison
    policy["threshold"] = 30
    base = commit_file(repo,"other.py","def unrelated(x): return x\n")
    (repo/"other.py").rename(repo/"renamed.py")
    head = commit_file(repo,"app.py","def helper(x): return x+1\n")
    doc = {"version":1,"rows":{},"transitions":{"public":{"replacement":{"path":"renamed.py","name":"unrelated"}}}}
    rows = ev.verify(repo,base,head,policy,evidence=doc)["obligations"]
    doc["rows"] = receipts(rows,base={"args":[0],"expect":0},head={"args":[0],"expect":0})["rows"]
    assert not ev.verify(repo,base,head,policy,evidence=doc)["ok"]


@pytest.mark.parametrize(("statement","call","expected"), [
    ("from .helpers import h","h()","pkg.helpers:h"),
    ("from pkg.helpers import Cls","Cls.m()","pkg.helpers:Cls.m"),
    ("import pkg.helpers","pkg.helpers.h()","pkg.helpers:h"),
])
def test_lexical_import_targets(tmp_path, statement, call, expected):
    import ast
    class View:
        dirs = ["."]
        sources = {"pkg/app.py":"ignored","pkg/helpers.py":"ignored"}
        def tree(self, path):
            return ast.parse(self.text)
    old, new = View(), View()
    old.text = "def f(): return 1"
    new.text = "def f():\n    " + statement + "\n    return " + call
    row = {"kind":"growth","path":"pkg/app.py","name":"f","anchors":[{"line":3}]}
    targets = ev.changed_calls(row,new,old)
    assert [target for target,_ in targets] == [expected]



CONSOLE_CORPUS = ROOT / ".planning/milestones/python-command-reachability/notes/command-corpus"


@pytest.fixture
def console_fixture(tmp_path):
    repo = tmp_path / "fixture"
    shutil.copytree(CONSOLE_CORPUS / "project", repo)
    git(repo, "init", "-q")
    git(repo, "config", "user.name", "Fixture")
    git(repo, "config", "user.email", "fixture@example.org")
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "console fixture")
    return repo, git(repo, "rev-parse", "HEAD")


def observe(repo, revision, scenario_path, *, base=None, python=sys.executable, script=None):
    return subprocess.run(
        [python, str(script or SCRIPTS / "reach_evidence.py"), "--observe-console",
         "--trusted-base", base or revision, "--revision", revision, "--scenario", str(scenario_path)],
        cwd=repo, capture_output=True,
    )


def scenario(tmp_path, name="render", **changes):
    case = json.loads((CONSOLE_CORPUS / "scenarios" / f"{name}.json").read_bytes())
    case.update(changes)
    path = tmp_path / "scenario.json"
    path.write_text(json.dumps(case))
    return path


@pytest.mark.parametrize("name", ["render", "scan", "refusal", "wrapped", "guarded-on", "guarded-off", "mixed"])
def test_console_corpus_matches_reference(console_fixture, name):
    repo, revision = console_fixture
    case_path = CONSOLE_CORPUS / "scenarios" / f"{name}.json"
    case = json.loads(case_path.read_bytes())
    answers = json.loads((CONSOLE_CORPUS / "answers.json").read_bytes())[name]
    wrapper = subprocess.run(
        [sys.executable, "-I", "reference.py", *case["argv"]],
        cwd=repo, capture_output=True, text=True,
    )
    assert wrapper.returncode == case["expect_exit"]
    assert wrapper.stdout == case["expect_stdout"]

    result = observe(repo, revision, case_path)
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["status"] == "complete"
    assert report["exit"] == wrapper.returncode
    assert report["stdout"] == wrapper.stdout
    assert [row["observation"] for row in report["targets"]] == answers


def test_console_uses_pinned_sources_and_runtime_inputs(console_fixture, tmp_path):
    repo, revision = console_fixture
    worker = ev.load_worker(ev.worker_path())
    expected_snapshot = worker.snapshot(worker.sources(repo, [Path("src")]))
    (repo / "src/paper/render.py").write_text("raise AssertionError('dirty source')\n")
    (repo / "inputs/sample.txt").write_text("dirty data\n")
    result = observe(repo, revision, scenario(tmp_path))
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["revision"] == report["trusted_base"] == revision
    assert report["snapshot"] == expected_snapshot
    assert report["scope"] == "main-process-main-thread"
    previous_binding = report["runtime_snapshot"]
    git(repo, "restore", "src/paper/render.py")
    updated = commit_file(repo, "inputs/sample.txt", "new data\n")
    result = observe(repo, updated, scenario(tmp_path, expect_stdout="rendered new data\n"), base=revision)
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["snapshot"] == expected_snapshot
    assert report["runtime_snapshot"] != previous_binding


@pytest.mark.parametrize("result_field, wrong", [("expect_exit", 42), ("expect_stdout", "wrong")])
def test_console_preserves_measurement_on_outcome_mismatch(console_fixture, tmp_path, result_field, wrong):
    repo, revision = console_fixture
    result = observe(repo, revision, scenario(tmp_path, **{result_field: wrong}))
    report = json.loads(result.stdout)
    assert result.returncode == 1 and report["status"] == "complete"
    assert report["targets"][0]["observation"] == "entered"


@pytest.mark.parametrize("kind", ["no-policy", "disabled", "redirected", "unknown", "duplicate", "ambiguous"])
def test_console_refusals_precede_project_code(console_fixture, tmp_path, kind):
    repo, base = console_fixture
    app = repo / "src/paper/cli.py"
    marker = tmp_path / "executed"
    app.write_text(app.read_text() + f"\nPath({str(marker)!r}).touch()\n")
    changed = {}
    policy_file = repo / ".devtools/reachability.json"
    if kind == "disabled":
        enabled_policy = policy_file.read_text()
        policy_file.write_text(enabled_policy.replace("true", "false"))
        git(repo, "commit", "-qam", "disable trusted policy")
        base = git(repo, "rev-parse", "HEAD")
        policy_file.write_text(enabled_policy)
    elif kind == "no-policy":
        enabled_policy = policy_file.read_text()
        git(repo, "rm", ".devtools/reachability.json")
        git(repo, "commit", "-qm", "remove trusted policy")
        base = git(repo, "rev-parse", "HEAD")
        policy_file.parent.mkdir(exist_ok=True)
        policy_file.write_text(enabled_policy)
    elif kind == "redirected":
        metadata = repo / "pyproject.toml"
        metadata.write_text(metadata.read_text().replace("paper.cli:main", "paper.render:run"))
    elif kind == "unknown":
        changed["targets"] = ["paper.missing:run"]
    elif kind == "duplicate":
        changed["targets"] = ["paper.render:run", "paper.render:run"]
    else:
        app.write_text(app.read_text() + "\ndef main():\n    raise AssertionError\n")
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "modified console snapshot")
    revision = git(repo, "rev-parse", "HEAD")
    result = observe(repo, revision, scenario(tmp_path, **changed), base=base)
    assert result.returncode == 2, result.stderr
    assert json.loads(result.stdout)["status"] == "incomplete"
    assert not marker.exists()


@pytest.mark.parametrize("operation", ["raise RuntimeError('broken')", "import os; os._exit(0)",
                                      "sys.settrace(None); return 0",
                                      "trace = sys.gettrace(); sys.settrace(None); sys.settrace(trace); return 0"])
def test_console_unfinished_probe_has_no_negative_observations(console_fixture, tmp_path, operation):
    repo, revision = console_fixture
    original = (repo / "src/paper/cli.py").read_text()
    updated = commit_file(repo, "src/paper/cli.py", original.replace(
        "    if sys.argv", f"    {operation}\n    if sys.argv", 1
    ))
    result = observe(repo, updated, scenario(tmp_path), base=revision)
    report = json.loads(result.stdout)
    assert result.returncode == 2 and report["status"] == "incomplete"
    assert {row["observation"] for row in report["targets"]} == {"unknown"}


def test_console_process_stdout_and_system_exit(console_fixture, tmp_path):
    repo, revision = console_fixture
    original = (repo / "src/paper/cli.py").read_text()
    updated = commit_file(repo, "src/paper/cli.py", original.replace(
        "def main():", "def main():\n    import os, subprocess\n    os.write(1, b'descriptor\\r\\n')\n"
        "    sys.stdout.buffer.write(b'buffer\\n')\n    sys.stdout.flush()\n"
        "    subprocess.run([sys.executable, '-c', \"print('child')\"], check=True)\n"
        "    raise SystemExit('refused')"
    ))
    case_path = scenario(tmp_path, expect_exit=1, expect_stdout="descriptor\r\nbuffer\nchild\n")
    wrapper = subprocess.run([sys.executable, "-I", "reference.py", "render", "inputs/sample.txt"],
                             cwd=repo, capture_output=True)
    result = observe(repo, updated, case_path, base=revision)
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["exit"] == wrapper.returncode == 1
    assert report["stdout"] == wrapper.stdout.decode("utf-8")


def test_console_project_interpreter_and_preloaded_shadow(console_fixture, tmp_path):
    repo, revision = console_fixture
    subprocess.run([sys.executable, "-m", "venv", "--without-pip", str(tmp_path / "env")], check=True)
    python = tmp_path / "env/bin/python"
    site = Path(subprocess.check_output(
        [python, "-I", "-c", "import sysconfig; print(sysconfig.get_path('purelib'))"], text=True).strip())
    (site / "console_only_dependency.py").write_text("PREFIX = 'project environment'\n")
    original = (repo / "src/paper/cli.py").read_text()
    updated = commit_file(repo, "src/paper/cli.py", "from console_only_dependency import PREFIX\n" + original.replace(
        "def main():", "def main():\n    print(PREFIX)"
    ))
    case_path = scenario(tmp_path, expect_stdout="project environment\nrendered one two\n")
    result = observe(repo, updated, case_path, base=revision, python=python)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["interpreter"]["executable"] == str(python)
    (site / "paper").mkdir()
    (site / "paper/__init__.py").write_text("")
    (site / "paper/cli.py").write_text("def main(): return 0\n")
    (site / "shadow.pth").write_text("import paper.cli\n")
    result = observe(repo, updated, case_path, base=revision, python=python)
    report = json.loads(result.stdout)
    assert result.returncode == 2 and report["status"] == "incomplete"
    assert all(row["observation"] == "unknown" for row in report["targets"])


def test_console_renamed_fixture_and_space_argument(console_fixture, tmp_path):
    repo, base = console_fixture
    for path in sorted(repo.glob("src/paper/*.py")):
        path.write_text(path.read_text().replace("paper", "folio").replace("def run(", "def process(")
                        .replace(".run(", ".process("))
    (repo / "src/paper").rename(repo / "src/folio")
    for relative in ("reference.py", "pyproject.toml", ".devtools/reachability.json"):
        path = repo / relative
        path.write_text(path.read_text().replace("paper", "folio"))
    (repo / "inputs/sample.txt").rename(repo / "inputs/spaced input.txt")
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "rename fixture")
    revision = git(repo, "rev-parse", "HEAD")
    case = scenario(tmp_path, console="folio", argv=["render", "inputs/spaced input.txt"],
                    targets=["folio.idle:process", "folio.render:process"])
    result = observe(repo, revision, case)
    assert result.returncode == 0, result.stderr
    assert [row["observation"] for row in json.loads(result.stdout)["targets"]] == ["unseen", "entered"]


@pytest.mark.parametrize("failure", ["timeout", "invalid-reply"])
def test_console_control_failures_are_incomplete(console_fixture, monkeypatch, failure):
    repo, revision = console_fixture
    case = json.loads((CONSOLE_CORPUS / "scenarios/render.json").read_bytes())
    run = subprocess.run

    def fail_probe(args, **kwargs):
        if "--console" not in args:
            return run(args, **kwargs)
        if failure == "timeout":
            raise subprocess.TimeoutExpired(args, kwargs["timeout"])
        Path(args[-1]).write_text("invalid")
        return subprocess.CompletedProcess(args, 0, b"", b"")

    monkeypatch.setattr(subprocess, "run", fail_probe)
    report, exit_code = ev.observe_console(repo, trusted_base=revision, revision=revision, scenario=case)
    assert exit_code == 2 and report["status"] == "incomplete"
    assert {row["observation"] for row in report["targets"]} == {"unknown"}


@pytest.mark.parametrize("layout", ["dvtm", "sync"])
def test_console_from_each_delivery(console_fixture, tmp_path, layout):
    repo, revision = console_fixture
    if layout == "sync":
        (repo / ".devtools.toml").write_text("""
[[sync]]
source = "skills/commit-checks"
dest = ".devtools/commit-checks"

[[sync]]
source = "skills/components/scripts/python_reach.py"
dest = "scripts/python_reach.py"

[[sync]]
source = "skills/components/scripts/python_reach.orm.json"
dest = "scripts/python_reach.orm.json"
""")
        subprocess.run([sys.executable, str(ROOT / "devtools/sync.py"), "apply",
                        "--project", str(repo), "--source", str(ROOT), "--as-is"],
                       check=True, capture_output=True)
        script = repo / ".devtools/commit-checks/scripts/reach_evidence.py"
    else:
        script = ROOT / "plugins" / layout / "skills/commit-checks/scripts/reach_evidence.py"
    result = observe(repo, revision, scenario(tmp_path), script=script)
    assert result.returncode == 0, result.stderr
    assert [row["observation"] for row in json.loads(result.stdout)["targets"]] == [
        "entered", "unseen", "unseen",
    ]


def test_console_runs_once_and_does_not_trace_children(console_fixture, tmp_path):
    repo, base = console_fixture
    marker = tmp_path / "invocations"
    original = (repo / "src/paper/cli.py").read_text()
    replacement = (
        "def main():\n"
        "    import subprocess\n"
        "    with Path(sys.argv[3]).open('a') as count:\n"
        "        count.write('entered\\n')\n"
        "    subprocess.run([sys.executable, '-I', '-c', "
        "'import sys; sys.path.insert(0, \"src\"); from paper.scan import run; "
        "from pathlib import Path; run(Path(\"inputs/sample.txt\"))'], check=True)"
    )
    updated = commit_file(repo, "src/paper/cli.py", original.replace("def main():", replacement))
    case = scenario(tmp_path, argv=["render", "inputs/sample.txt", str(marker)],
                    expect_stdout="scanned 2 words\nrendered one two\n")
    result = observe(repo, updated, case, base=base)
    assert result.returncode == 0, result.stderr
    assert marker.read_text() == "entered\n"
    report = json.loads(result.stdout)
    assert [row["observation"] for row in report["targets"]] == ["entered", "unseen", "unseen"]


def test_static_console_query_does_not_import_project(console_fixture, tmp_path):
    repo, _ = console_fixture
    marker = tmp_path / "imported"
    source = repo / "src/paper/cli.py"
    source.write_text(source.read_text() + f"\nPath({str(marker)!r}).touch()\n")
    result = ev.execute(ev.python_for_gnd(), ev.worker_path(), {
        "root": str(repo), "source_dir": ["src"], "mode": "forward", "profile": "selected",
        "context": None, "target": None, "console": ["paper"], "script": [], "entry": [],
    }, repo)
    assert result["status"] == "complete"
    assert not marker.exists()


@pytest.mark.parametrize("argument, expected", [(r"C:\0dir", 0), ("hidden\0token", 2)])
def test_console_rejects_only_actual_nul(console_fixture, tmp_path, argument, expected):
    repo, revision = console_fixture
    result = observe(repo, revision, scenario(tmp_path, argv=["render", "inputs/sample.txt", argument]))
    assert result.returncode == expected, result.stderr


def test_console_traces_project_shutdown_callbacks(console_fixture, tmp_path):
    repo, revision = console_fixture
    original = (repo / "src/paper/cli.py").read_text()
    updated = commit_file(repo, "src/paper/cli.py", original.replace(
        "def main():", "def main():\n    import atexit\n    from paper.scan import run\n"
        "    atexit.register(run, Path('inputs/sample.txt'))"
    ))
    result = observe(repo, updated, scenario(tmp_path, expect_stdout="rendered one two\nscanned 2 words\n"),
                     base=revision)
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert [row["observation"] for row in report["targets"]] == ["entered", "entered", "unseen"]


def test_console_uses_standard_library_before_project_paths(console_fixture, tmp_path):
    repo, revision = console_fixture
    (repo / "src/calendar.py").write_text("print('shadow calendar')\n")
    original = (repo / "src/paper/cli.py").read_text()
    updated = commit_file(repo, "src/paper/cli.py", "import calendar\n" + original)
    result = observe(repo, updated, scenario(tmp_path), base=revision)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["stdout"] == "rendered one two\n"


def test_console_rejects_preloaded_non_target_module(console_fixture, tmp_path):
    repo, revision = console_fixture
    subprocess.run([sys.executable, "-m", "venv", "--without-pip", str(tmp_path / "env")], check=True)
    python = tmp_path / "env/bin/python"
    site = Path(subprocess.check_output(
        [python, "-I", "-c", "import sysconfig; print(sysconfig.get_path('purelib'))"], text=True).strip())
    (site / "leaked_renderer.py").write_text(
        "import sys, types\n"
        "module = types.ModuleType('paper.render')\n"
        "module.__file__ = __file__\n"
        "def run(path):\n"
        "    from paper.scan import run as scan\n"
        "    return scan(path)\n"
        "module.run = run\n"
        "sys.modules['paper.render'] = module\n"
    )
    (site / "preload.pth").write_text("import leaked_renderer\n")
    result = observe(repo, revision, scenario(tmp_path, targets=["paper.scan:run", "paper.idle:run"],
                                              expect_stdout="scanned 2 words\n"), python=python)
    assert result.returncode == 2, result.stderr
    report = json.loads(result.stdout)
    assert report["status"] == "incomplete"
    assert "paper.render" in report["reason"]


def test_console_keeps_binary_stdout_as_observation(console_fixture, tmp_path):
    repo, revision = console_fixture
    original = (repo / "src/paper/cli.py").read_text()
    updated = commit_file(repo, "src/paper/cli.py", original.replace(
        "def main():", "def main():\n    import os\n    os.write(1, b'\\xe9')"
    ))
    case = scenario(tmp_path)
    data = json.loads(case.read_bytes())
    del data["expect_stdout"]
    case.write_text(json.dumps(data))
    result = observe(repo, updated, case, base=revision)
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["status"] == "complete"
    assert report["stdout"] is None and report["stdout_base64"] == "6XJlbmRlcmVkIG9uZSB0d28K"
    assert report["targets"][0]["observation"] == "entered"


def test_console_report_distinguishes_trace_window_from_process_stdout(console_fixture, tmp_path):
    repo, revision = console_fixture
    original = (repo / "src/paper/cli.py").read_text()
    updated = commit_file(repo, "src/paper/cli.py", original + (
        "\nfrom paper.scan import run as scan\n"
        "class Closer:\n"
        "    def __del__(self, run=scan, path=Path('inputs/sample.txt')):\n"
        "        run(path)\n"
        "KEEP = Closer()\n"
    ))
    case = scenario(tmp_path, expect_stdout="rendered one two\nscanned 2 words\n")
    result = observe(repo, updated, case, base=revision)
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["trace_window"] == "project-import-call-and-registered-shutdown-callbacks"
    assert report["targets"][1]["observation"] == "unseen"
    assert "scanned 2 words" in report["stdout"]


@pytest.mark.parametrize("code", ["context_limit", "output_limit"])
def test_gate_preserves_bounded_routing_for_typed_analysis_limits(comparison, monkeypatch, code):
    original = ev.execute
    expected = {"code": code, "reason": "controlled limit", "failure_scope": "subject"}
    seen = []

    def execute(python, script, request, cwd, *flags):
        if script.name == "python_reach.py":
            return {"version": 1, "status": "incomplete", "failure_version": 1,
                    "limit": {"ceiling": 1000}, **expected}
        if flags == ("--judge",):
            seen.append(request["facts"]["bounded"])
        return original(python, script, request, cwd, *flags)

    monkeypatch.setattr(ev, "execute", execute)
    monkeypatch.setattr(ev, "readiness", lambda worker, root: None)
    initial = ev.verify(*comparison)
    rows = initial["obligations"]
    assert rows and all(row["static"] == expected for row in rows)
    evidence = receipts(rows, head={"args": [2], "expect": 3})
    assert ev.verify(*comparison, evidence=evidence)["ok"]
    assert seen[-1] and {row["id"] for row in seen[-1]} == {row["id"] for row in rows}


@pytest.mark.parametrize("outcome,expected", [(None, 2), ("false", 2), (False, 1), (True, 0)])
def test_join_requires_a_measured_runtime_outcome(outcome, expected):
    identity = dict(revision="pinned", snapshot="source", console="paper", scenario_digest="case",
                    source_dirs=["src"], argv=[])
    target = dict(target="paper.render:run", path="src/paper/render.py", line=1)
    observed = dict(version=1, status="complete", exit=0, **identity,
                    targets=[dict(target, observation="entered")])
    if outcome is not None:
        observed["outcome_matches"] = outcome
    static = dict(version=1, status="complete", query_mode="forward", target_filter=None,
                  results=[], gaps=[], targets=[target], **identity)
    if expected == 2:
        with pytest.raises(ValueError, match="outcome_matches"):
            ev.join_console(observed, static)
    else:
        report, exit_code = ev.join_console(observed, static)
        assert exit_code == expected and report["runtime"]["outcome_matches"] is outcome


def test_join_retains_typed_failure_scope_and_version():
    identity = dict(revision="pinned", snapshot="source", console="paper", scenario_digest="case",
                    source_dirs=["src"], argv=[])
    target = dict(target="paper.render:run", path="src/paper/render.py", line=1)
    observed = dict(version=1, status="complete", outcome_matches=True, **identity,
                    targets=[dict(target, observation="entered")])
    static = dict(version=1, status="incomplete", query_mode="forward", target_filter=None, targets=[target],
                  code="context_limit", failure_version=1, failure_scope="subject", **identity)
    report, exit_code = ev.join_console(observed, static)
    assert exit_code == 2
    assert report["static"]["failure_version"] == 1
    assert report["static"]["failure_scope"] == "subject"
    assert report["targets"][0]["observation"] == "entered"


@pytest.mark.parametrize("lane", ["runtime", "static"])
def test_join_preserves_diagnostics_for_unbound_lanes(lane):
    identity = dict(revision="pinned", snapshot="source", console="paper", scenario_digest="case",
                    source_dirs=["src"], argv=[])
    target = dict(target="paper.render:run", path="src/paper/render.py", line=1)
    observed = dict(version=1, status="complete", outcome_matches=True, **identity,
                    targets=[dict(target, observation="entered")])
    static = dict(version=1, status="complete", query_mode="forward", target_filter=None,
                  results=[], gaps=[], targets=[target], **identity)
    incomplete = dict(version=1, status="incomplete", code="infrastructure", reason="pre-binding failure")
    if lane == "runtime":
        observed = incomplete
    else:
        static = incomplete
    report, exit_code = ev.join_console(observed, static)
    assert exit_code == 2
    assert report[lane]["reason"] == "pre-binding failure"
    assert report[lane]["code"] == "infrastructure"
    assert lane in report["reason"]
    if lane == "static":
        assert report["runtime"]["targets"][0]["observation"] == "entered"
    assert not report["targets"]
