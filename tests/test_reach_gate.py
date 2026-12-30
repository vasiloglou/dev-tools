"""Run the shipped evidence gate in a separate adopting Git project."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/commit-checks/scripts"
POLICY = ".devtools/reachability.json"
EVIDENCE = ".devtools/reach-evidence.json"


def command(repo, *argv):
    return subprocess.run(argv,cwd=repo,text=True,capture_output=True)


def git(repo,*args):
    done = command(repo,"git",*args)
    assert done.returncode == 0, done.stderr
    return done.stdout.strip()


def commit(repo):
    git(repo,"add","-A")
    git(repo,"commit","-qm","fixture")
    return git(repo,"rev-parse","HEAD")


def gate(repo,mode,*args):
    return command(repo,sys.executable,str(SCRIPTS/"reach_gate.py"),mode,*args)


@pytest.fixture
def project(tmp_path):
    git(tmp_path,"init","-q","-b","main")
    git(tmp_path,"config","user.name","Fixture")
    git(tmp_path,"config","user.email","fixture@example.org")
    (tmp_path/".devtools").mkdir()
    unit = tmp_path/".devtools/commit-checks"
    plugin = SCRIPTS.parents[2]/"plugins/dvtm"
    command(tmp_path,sys.executable,str(plugin/"skills/commit-checks/scripts/install.py"),"--root",str(tmp_path)).check_returncode()
    (tmp_path/"app.py").write_text("def public(x):\n    return x\n")
    (tmp_path/POLICY).write_text(json.dumps({"version":1,"roots":{"cli":{"path":"app.py","name":"public"}},
        "source_dirs":["."],"include":["."],"exclude":[".devtools"],"threshold":1,"runtime":True}))
    commit(tmp_path)
    git(tmp_path,"switch","-qc","feature")
    return tmp_path


def use_when_present(repo, module, name):
    """Let the published root call a module that only the phase adds."""
    git(repo,"switch","-q","main")
    (repo/"app.py").write_text(f"def public(x):\n    try:\n        from {module} import {name}\n        {name}()\n"
                               "    except ImportError:\n        pass\n    return x\n")
    commit(repo)
    git(repo,"switch","-q","feature")
    git(repo,"merge","-q","--ff-only","main")


def test_cumulative_phase_pr(project):
    repo = project
    anchor = "phase-start.json"
    assert gate(repo,"begin","--target","main","--state",anchor).returncode == 0
    (repo/"app.py").write_text("def public(x):\n    y = x + 1\n    return y\n")
    commit(repo)
    missing = gate(repo,"pr","--target","main")
    assert missing.returncode == 1, missing.stderr
    report = json.loads(missing.stdout)
    local = gate(repo,"phase","--target","main","--state",anchor)
    assert local.returncode == 1
    assert json.loads(local.stdout)["cumulative"]["missing"] == report["cumulative"]["missing"]
    doc = {"version":1,"rows":{r["id"]:{"disposition":"Check new result","base":{"args":[1],"expect":1},
            "head":{"args":[1],"expect":2}} for r in report["cumulative"]["obligations"]}}
    (repo/EVIDENCE).write_text(json.dumps(doc))
    commit(repo)
    for mode,extra in [("pr",[]),("phase",["--state",anchor])]:
        result = gate(repo,mode,"--target","main",*extra)
        assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("side", ["dvtm", "dvtp"])
def test_phase_replays_partial_publication(project, side):
    repo = project
    script = SCRIPTS.parents[2] / "plugins" / side / "skills/commit-checks/scripts/reach_gate.py"
    index = repo / "index.json"
    use_when_present(repo, "earlier", "earlier")
    index.write_text("original\n")
    shared = commit(repo)
    index.write_text("phase\n")
    (repo / "earlier.py").write_text("def earlier(): pass\n")
    start = commit(repo)
    args = ("--target", "main", "--state", "anchor.json")
    command(repo, sys.executable, script, "begin", *args).check_returncode()
    commit(repo)
    git(repo, "switch", "-q", "main")
    git(repo, "merge", "--ff-only", shared)
    index.write_text("upstream\n")
    commit(repo)
    git(repo, "switch", "-q", "feature")
    git(repo, "merge", "--no-edit", "-Xtheirs", "main")
    clean = command(repo, sys.executable, script, "phase", *args)
    assert clean.returncode == 0, clean.stderr + clean.stdout
    report = json.loads(clean.stdout)
    assert report["phase_start"] == start and report["head_tree"] == git(repo, "write-tree")
    assert git(repo, "show", report["local_base"] + ":index.json") == "phase"
    assert index.read_text() == "upstream\n"
    (repo / "earlier.py").unlink()
    commit(repo)
    missing = command(repo, sys.executable, script, "phase", *args)
    assert missing.returncode == 1, missing.stderr + missing.stdout
    result = json.loads(missing.stdout)
    assert result["cumulative"]["ok"] and result["local"]["missing"]


def test_local_deletion_only(project):
    repo = project
    use_when_present(repo,"new","previous")
    (repo/"new.py").write_text("def previous(): return 1\n")
    start = commit(repo)
    anchor = "start.json"
    assert gate(repo,"begin","--target","main","--state",anchor).returncode == 0
    (repo/"new.py").unlink()
    commit(repo)
    git(repo,"branch","-m","renamed")
    original = (repo/anchor).read_bytes()
    (repo/anchor).unlink()
    rejected = gate(repo,"begin","--target","main","--state",anchor)
    assert rejected.returncode != 0, rejected.stdout
    (repo/anchor).write_bytes(original)
    assert gate(repo,"pr","--target","main").returncode == 0
    result = gate(repo,"phase","--target","main","--state",anchor)
    report = json.loads(result.stdout)
    assert result.returncode == 1 and report["phase_start"] == start and report["cumulative"]["ok"]
    rows = report["local"]["obligations"]
    assert {r["subject"]["kind"] for r in rows} == {"deleted_module","deleted_definition"}
    (repo/EVIDENCE).write_text(json.dumps({"version":1,"rows":{r["id"]:{
        "disposition":"Public result preserved","base":{"args":[2],"expect":2},"head":{"args":[2],"expect":2}}
        for r in rows}}))
    commit(repo)
    assert gate(repo,"phase","--target","main","--state",anchor).returncode == 0


def test_head_relaxation_and_pinned_verifier(project):
    repo = project
    (repo/"app.py").write_text("def public(x):\n    y = x + 1\n    return y\n")
    policy = json.loads((repo/POLICY).read_bytes())
    policy["threshold"] = 1000
    (repo/POLICY).write_text(json.dumps(policy))
    (repo/".devtools/commit-checks/scripts/reach_evidence.py").write_text("raise RuntimeError('head verifier ran')\n")
    commit(repo)
    result = gate(repo,"pr","--target","main")
    assert result.returncode == 1, result.stderr
    report = json.loads(result.stdout)
    assert report["policy_change"] and report["cumulative"]["missing"]


def test_normal_entry_points_refuse_then_accept(project):
    repo = project
    phase = repo/".planning/phases/01-reader"
    phase.mkdir(parents=True)
    state = repo/".planning/STATE.md"
    state.write_text("---\ncurrent_phase: 01\nphase_status: verified\nbase_branch: main\ncompleted_phases: []\n---\n")
    (repo/".planning/ROADMAP.md").write_text("## Phase 1: Reader\n- **Slug:** reader\n- **Status:** verified\n")
    anchor = phase/"01-REACH-START.json"
    assert gate(repo,"begin","--target","main","--state",str(anchor)).returncode == 0
    (repo/"app.py").write_text("def public(x):\n    y = x + 1\n    return y\n")
    commit(repo)
    checks = repo/".devtools/commit-checks/scripts/check.py"
    phase_tool = SCRIPTS.parents[2]/"plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
    def complete():
        return command(repo,sys.executable,str(phase_tool),"--root",str(repo),"complete","--phase","01")
    assert command(repo,sys.executable,str(checks),"--range","main..HEAD").returncode == 1
    failed = complete()
    assert failed.returncode and "REACH_EVIDENCE" in (failed.stdout+failed.stderr)
    assert "verified" in state.read_text()
    rows = json.loads(gate(repo,"pr","--target","main").stdout)["cumulative"]["obligations"]
    (repo/EVIDENCE).write_text(json.dumps({"version":1,"rows":{r["id"]:{
        "disposition":"Exercise new result","base":{"args":[5],"expect":5},"head":{"args":[5],"expect":6}}
        for r in rows}}))
    commit(repo)
    assert command(repo,sys.executable,str(checks),"--range","main..HEAD").returncode == 0
    result = complete()
    assert result.returncode == 0, result.stdout + result.stderr
    assert "phase_status: complete" in state.read_text()
    report = json.loads((phase/"01-REACH-REPORT.json").read_bytes())
    assert report["cumulative"]["ok"] and report["head"] == git(repo,"rev-parse","HEAD")


def test_adoption_without_preexisting_phase_anchor(project):
    repo = project
    settings = (repo/POLICY).read_bytes()
    (repo/POLICY).unlink()
    commit(repo)
    git(repo,"branch","prepolicy")
    (repo/POLICY).write_bytes(settings)
    (repo/"app.py").write_text("def public(x):\n    y = x + 1\n    return y\n")
    commit(repo)
    for mode,args in [("pr",[]),("phase",["--state","never-created.json"])]:
        result = gate(repo,mode,"--target","prepolicy",*args)
        assert result.returncode == 0,result.stderr
        trial = json.loads(result.stdout)
        assert trial["status"]=="adoption-trial" and not trial["evidence_ok"]
    result = command(repo,sys.executable,str(repo/".devtools/commit-checks/scripts/check.py"),"--range","prepolicy..HEAD")
    assert result.returncode == 0 and "adoption-trial" in result.stdout


def test_unstaged_runtime_data_and_unrelated_notes(project):
    repo = project
    policy = json.loads((repo/POLICY).read_bytes())
    policy["runtime_inputs"] = ["data"]
    (repo/POLICY).write_text(json.dumps(policy))
    (repo/"notes.md").write_text("one")
    commit(repo)
    git(repo,"branch","runtime-base")
    assert gate(repo,"begin","--target","runtime-base","--state","anchor.json").returncode == 0
    (repo/"data").mkdir()
    (repo/"data/input.json").write_text("{}")
    failed = gate(repo,"phase","--target","runtime-base","--state","anchor.json")
    assert failed.returncode and "data/input.json" in failed.stderr
    git(repo,"add","data/input.json")
    (repo/"notes.md").write_text("unrelated")
    completed = gate(repo,"phase","--target","runtime-base","--state","anchor.json","--output","report.json")
    assert completed.returncode == 0, completed.stderr
    report = json.loads((repo/"report.json").read_bytes())
    assert git(repo,"rev-parse",report["head_ref"]+"^{tree}") == report["head_tree"] == git(repo,"write-tree")


def test_automatic_begin_and_trusted_phase_coordinator(project):
    repo = project
    moved = repo/"tools/commit-checks"
    moved.parent.mkdir()
    (repo/".devtools/commit-checks").rename(moved)
    (repo/".devtools.toml").write_text('[[sync]]\nsource="skills/commit-checks"\ndest="tools/commit-checks/"\n')
    base = commit(repo)
    git(repo,"branch","-f","main",base)
    phase = repo/".planning/phases/01-reader"
    phase.mkdir(parents=True)
    state = repo/".planning/STATE.md"
    state.write_text("---\ncurrent_phase: 01\nphase_status: not_started\nbase_branch: main\ncompleted_phases: []\n---\n")
    (repo/".planning/ROADMAP.md").write_text("## Phase 1: Reader\n- **Slug:** reader\n- **Status:** not_started\n")
    (repo/".planning/DECISIONS.md").write_text(
        "| DEC-001 | Owner approves the missing fixture artifact |\n"
        "| DEC-002 | 2026-01-01 | hook-exception 01 | Fixture | Owner |\n"
    )
    # Reachability also runs in legacy synced projects that have no ontology policy.
    tool = SCRIPTS.parents[2]/"skills/phase/process-phase/scripts/phase_tool.py"
    args = [sys.executable,str(tool),"--root",str(repo)]
    initial = state.read_bytes()
    refused = command(repo,*args,"advance","--to","context_approved","--override","DEC-001")
    assert refused.returncode == 1 and "HOOK_REQUIRED" in refused.stdout, refused.stdout + refused.stderr
    assert state.read_bytes() == initial and not (phase/"01-REACH-START.json").exists()
    begin = command(repo,*args,"advance","--to","context_approved","--override","DEC-001",
                    "--allow-missing-hook","DEC-002")
    assert begin.returncode == 0, begin.stdout + begin.stderr
    assert "DEC-002" in begin.stdout
    anchor = json.loads((phase/"01-REACH-START.json").read_bytes())
    assert anchor["start"] == git(repo,"rev-parse","HEAD")
    state.write_text(state.read_text().replace("phase_status: context_approved","phase_status: verified"))
    (moved/"scripts/reach_gate.py").write_text('print("untrusted coordinator")\n')
    (repo/"app.py").write_text("def public(x):\n    y = x + 1\n    return y\n")
    commit(repo)
    result = command(repo,*args,"complete","--phase","01")
    assert result.returncode and "REACH_EVIDENCE" in result.stdout + result.stderr


def test_recorded_start_cannot_be_advanced(project):
    repo = project
    anchor = repo/"start.json"
    assert gate(repo,"begin","--target","main","--state",str(anchor)).returncode == 0
    (repo/"app.py").write_text("def public(x):\n    return x+1\n")
    git(repo,"add","app.py")
    git(repo,"commit","-qm","change before recording anchor")
    later = git(repo,"rev-parse","HEAD")
    state = json.loads(anchor.read_bytes())
    state["start"] = later
    anchor.write_text(json.dumps(state))
    result = gate(repo,"phase","--target","main","--state",str(anchor))
    assert result.returncode == 2 and "restore the original anchor" in result.stderr
    commit(repo)
    git(repo,"branch","-m","renamed")
    result = gate(repo,"phase","--target","main","--state",str(anchor))
    assert result.returncode == 2 and "restore the original anchor" in result.stderr
    anchor.unlink()
    assert gate(repo,"begin","--target","main","--state",str(anchor)).returncode != 0


@pytest.fixture
def safety_report_repo(tmp_path):
    git(tmp_path, "init", "-q", "-b", "main")
    git(tmp_path, "config", "user.name", "Fixture")
    git(tmp_path, "config", "user.email", "fixture@example.org")
    git(tmp_path, "commit", "--allow-empty", "-qm", "No reachability policy")
    return tmp_path


def test_safety_contract_report_directory(safety_report_repo):
    parent = safety_report_repo / "reports"
    destination = parent / "report.json"
    destination.mkdir(parents=True)
    sentinel = destination / "keep"
    sentinel.write_bytes(b"original")
    result = gate(safety_report_repo, "pr", "--target", "HEAD", "--output", destination)
    assert result.returncode == 2, result.stderr
    assert "reach gate refused" in result.stderr
    assert sentinel.read_bytes() == b"original"
    assert list(parent.iterdir()) == [destination]


@pytest.mark.parametrize("stage", ["serialize", "replace"])
def test_safety_contract_report_injected_failure(tmp_path, monkeypatch, stage, capsys):
    import importlib.util

    monkeypatch.syspath_prepend(str(SCRIPTS))
    spec = importlib.util.spec_from_file_location("isolated_reach_gate", SCRIPTS / "reach_gate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    destination = tmp_path / "report.json"
    destination.write_bytes(b"previous")
    monkeypatch.setattr(module, "run", lambda *args: {"ok": True})
    monkeypatch.setattr(sys, "argv", ["reach_gate", "pr", "--target", "HEAD", "--output", str(destination)])
    reached = []

    def fail(*args, **kwargs):
        reached.append(stage)
        raise OSError("injected report failure")

    if stage == "serialize":
        monkeypatch.setattr(module.json, "dump", fail)
    else:
        monkeypatch.setattr(module.os, "replace", fail)
    assert module.main() == 2
    assert reached == [stage]
    assert "injected report failure" in capsys.readouterr().err
    assert destination.read_bytes() == b"previous"
    assert list(tmp_path.iterdir()) == [destination]


@pytest.mark.parametrize("layout", ["source", "dvtm", "dvtp"])
def test_safety_contract_report_success_and_delivery(safety_report_repo, layout):
    import stat

    if layout == "source":
        script = SCRIPTS / "reach_gate.py"
    else:
        plugin = SCRIPTS.parents[2] / "plugins" / layout
        command(safety_report_repo, sys.executable,
                plugin / "skills/commit-checks/scripts/install.py",
                "--root", str(safety_report_repo)).check_returncode()
        script = safety_report_repo / ".devtools/commit-checks/scripts/reach_gate.py"
    out = safety_report_repo / "reports"
    out.mkdir()
    path = out / "report.json"
    for _ in range(2):
        result = command(safety_report_repo, sys.executable, script, "pr",
                         "--target", "HEAD", "--output", path)
        assert result.returncode == 0, result.stderr
        assert json.loads(path.read_text()) == {"ok": True, "status": "disabled"}
        assert stat.S_IMODE(path.stat().st_mode) == 0o600
        assert list(out.iterdir()) == [path]
    if layout != "source":
        folder = out / "blocked"
        folder.mkdir()
        result = command(safety_report_repo, sys.executable, script, "pr",
                         "--target", "HEAD", "--output", folder)
        assert result.returncode == 2
        assert set(out.iterdir()) == {path, folder}
