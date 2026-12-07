"""Public phase, PR and takeover replay controls."""

import json
from pathlib import Path
import subprocess
import sys

from test_python_contracts import SCRIPT, POLICY, git, policy, project, save

ROOT = Path(__file__).resolve().parents[1]


def command(repo, args, expected=0):
    done = subprocess.run([sys.executable, *map(str, args)], cwd=repo,
                          capture_output=True, text=True, timeout=60)
    assert done.returncode == expected, done.stdout + done.stderr
    return done


def safety(repo, mode, *args, code=0, target="base"):
    return json.loads(command(repo, [
        SCRIPT, mode, "--repo", repo, "--target", target, "--python", sys.executable,
        *args,
    ], code).stdout)


def test_workflow_recovers_after_rename_without_believing_candidate_report(project):
    repo, _ = project
    state = repo / ".planning" / "SAFETY-START.json"
    report = repo / ".planning" / "SAFETY-REPORT.json"
    safety(repo, "begin", "--state", state)
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    failed = safety(repo, "phase", "--state", state, "--output", report, code=1)
    assert failed["cases"][0]["result"] == "violation"
    edited = dict(failed, cases=[dict(failed["cases"][0], result="satisfied")])
    report.write_text(json.dumps(edited))
    save(repo)
    git(repo, "branch", "-m", "renamed")
    fresh = repo.parent / "fresh"
    git(repo, "clone", "-q", str(repo), str(fresh))
    git(fresh, "branch", "base", "origin/base")
    fresh_state = fresh / ".planning" / state.name
    fresh_report = fresh / ".planning" / report.name
    absent = safety(fresh, "phase", "--state", fresh_state, "--inspect", code=2)
    assert "restore" in absent["reason"]
    git(fresh, "fetch", "-q", str(repo), "+refs/devtools/reach-start/*:refs/devtools/reach-start/*")
    restored = safety(fresh, "phase", "--state", fresh_state, "--prior", fresh_report, "--inspect", code=2)
    assert restored["phase_start"] == failed["phase_start"]
    assert restored["last_observed_head"] == edited["head"]
    assert restored["cases"][0]["result"] == "unverified"
    assert "released phase workflow" in restored["next_step"]
    replay = safety(fresh, "phase", "--state", fresh_state, "--prior", fresh_report, code=1)
    assert replay["cases"][0]["result"] == "violation"
    handoff = ROOT / "skills/dev-handoff/scripts/handoff.py"
    takeover = command(fresh, [handoff, "takeover", "--repo", fresh, "--json",
                               "--safety-target", "base", "--safety-state", fresh_state,
                               "--safety-checkpoint", fresh_report])
    view = json.loads(takeover.stdout)["python_safety"]
    assert view["last_observed_head"] == edited["head"]
    assert view["cases"][0]["result"] == "unverified"


def test_phase_local_regression_can_be_absent_from_cumulative_diff(project):
    repo, _ = project
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    (repo / "app/helper.py").write_text("VALUE = 3\n")
    save(repo)
    state = repo / ".planning" / "SAFETY-START.json"
    safety(repo, "begin", "--state", state)
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    assert safety(repo, "compare")["selected"] == 0
    phase = safety(repo, "phase", "--state", state, code=1)
    assert phase["cases"][0]["comparison"] == "phase-local"


def test_expired_protected_waiver_does_not_hide_regression(project):
    repo, contract = project
    data=json.loads((repo/POLICY).read_text())
    data["waivers"]=[{"id":contract["id"],"owner":"maintainer","reason":"fixture","expires":"2000-01-01"}]
    (repo/POLICY).write_text(json.dumps(data))
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    (repo/"app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    result=safety(repo, "compare", code=1)
    assert result["cases"][0]["waiver_status"]=="expired"


def test_installed_range_and_phase_tool_use_the_same_protected_case(project):
    repo, _ = project
    installer=ROOT/"plugins/dvtp/skills/commit-checks/scripts/install.py"
    command(repo,[installer,"--root",repo])
    state=repo/".planning/STATE.md"
    phase=repo/".planning/phases/01-reader"
    phase.mkdir(parents=True)
    state.write_text("---\ncurrent_phase: 01\nphase_status: verified\nbase_branch: base\ncompleted_phases: []\n---\n")
    (repo/".planning/ROADMAP.md").write_text("## Phase 1: Reader\n- **Slug:** reader\n- **Status:** verified\n")
    save(repo)
    git(repo,"branch","-f","base","HEAD")
    anchor=phase/"01-SAFETY-START.json"
    safety(repo,"begin","--state",anchor)
    (repo/"app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    check=repo/".devtools/commit-checks/scripts/check.py"
    failed=command(repo,[check,"--range","base..HEAD"],1)
    assert "cumulative Python safety exited 1" in failed.stdout
    tool=ROOT/"plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
    failed=command(repo,[tool,"--root",repo,"complete","--phase","01"],1)
    assert "PYTHON_SAFETY" in failed.stdout + failed.stderr
    assert "verified" in state.read_text()
    (repo/"app/helper.py").write_text("VALUE = 3  # valid change\n")
    save(repo)
    command(repo,[check,"--range","base..HEAD"])
    command(repo,[tool,"--root",repo,"complete","--phase","01"])
    assert "phase_status: complete" in state.read_text()
