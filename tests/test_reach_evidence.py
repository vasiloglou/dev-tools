"""End-to-end static inference and behavioral replay in immutable Git views."""
import json
from pathlib import Path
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
    yes = ev.verify(repo,base,head,policy,evidence=evidence)
    assert yes["ok"] and all(r["base_span_observed"] is False for r in yes["obligations"])
    for spec in evidence["rows"].values():
        del spec["head"]
    assert not ev.verify(repo,base,head,policy,evidence=evidence)["ok"]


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
    facts.update(fallback=[],bounded=[])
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


@pytest.mark.parametrize("name", ["render", "scan", "refusal"])
def test_console_corpus_matches_reference(tmp_path, name):
    import shutil

    repo = tmp_path / "fixture"
    shutil.copytree(CONSOLE_CORPUS / "project", repo)
    git(repo, "init", "-q")
    git(repo, "config", "user.name", "Fixture")
    git(repo, "config", "user.email", "fixture@example.org")
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "console fixture")
    revision = git(repo, "rev-parse", "HEAD")

    case_path = CONSOLE_CORPUS / "scenarios" / f"{name}.json"
    case = json.loads(case_path.read_bytes())
    answers = json.loads((CONSOLE_CORPUS / "answers.json").read_bytes())[name]
    wrapper = subprocess.run(
        [sys.executable, "-I", "reference.py", *case["argv"]],
        cwd=repo, capture_output=True, text=True,
    )
    assert wrapper.returncode == case["expect_exit"]
    assert wrapper.stdout == case["expect_stdout"]

    observation = subprocess.run(
        [sys.executable, str(SCRIPTS / "reach_evidence.py"), "--observe-console",
         "--trusted-base", revision, "--revision", revision, "--scenario", str(case_path)],
        cwd=repo, capture_output=True, text=True,
    )
    assert observation.returncode == 0, observation.stderr
    report = json.loads(observation.stdout)
    assert report["status"] == "complete"
    assert report["exit"] == wrapper.returncode
    assert report["stdout"] == wrapper.stdout
    assert [row["observation"] for row in report["targets"]] == answers
