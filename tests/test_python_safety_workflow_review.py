"""Regression controls from independent review of workflow integration."""

import json
from pathlib import Path
import sys

import pytest

from test_python_safety_workflow import ROOT, SCRIPT, command, git, project, safety, save
from test_python_contracts import POLICY, policy


def installed_phase(repo):
    installer = ROOT / "plugins/dvtp/skills/commit-checks/scripts/install.py"
    command(repo, [installer, "--root", repo])
    state = repo / ".planning/STATE.md"
    phase = repo / ".planning/phases/01-reader"
    phase.mkdir(parents=True)
    state.write_text("---\ncurrent_phase: 01\nphase_status: verified\nbase_branch: base\ncompleted_phases: []\n---\n")
    (repo / ".planning/ROADMAP.md").write_text("## Phase 1: Reader\n- **Slug:** reader\n- **Status:** verified\n")
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    return state, phase


def complete(repo, exit):
    tool = ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
    return command(repo, [tool, "--root", repo, "complete", "--phase", "01",
                          "--safety-python", sys.executable], exit)


def test_modified_candidate_wrapper_cannot_complete_phase(project):
    repo, _ = project
    state, phase = installed_phase(repo)
    safety(repo, "begin", "--state", phase / "01-SAFETY-START.json")
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    installed = repo / ".devtools/commit-checks/scripts/python_contracts.py"
    installed.write_text("print('{}')\n")
    save(repo)
    refused = complete(repo, 1)
    assert "PYTHON_SAFETY" in refused.stdout + refused.stderr
    assert "verified" in state.read_text()
    assert '"violations": 1' in refused.stdout + refused.stderr
    report = json.loads((phase / "01-SAFETY-REPORT.json").read_text())
    assert "next_command" not in report
    assert "released phase workflow" in report["next_step"]


def test_policy_first_adoption_has_a_cumulative_trial_without_prior_anchor(project):
    repo, contract = project
    git(repo, "rm", str(POLICY))
    save(repo)
    state, phase = installed_phase(repo)
    policy(repo, [contract])
    save(repo)
    complete(repo, 0)
    report = json.loads((phase / "01-SAFETY-REPORT.json").read_text())
    assert report["status"] == "trial" and report["phase_start"] is None
    assert "phase_status: complete" in state.read_text()


def test_missing_checkpoint_is_unverified_in_plain_takeover(project):
    repo, _ = project
    state = repo / ".planning" / "SAFETY-START.json"
    safety(repo, "begin", "--state", state)
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    handoff = ROOT / "skills/dev-handoff/scripts/handoff.py"
    result = command(repo, [handoff, "takeover", "--repo", repo, "--safety-target", "base",
                            "--safety-state", state, "--safety-checkpoint", "missing.json"])
    assert "Python safety: the previous Python safety report is missing" in result.stdout


def test_trusted_flag_abbreviation_cannot_recurse(project):
    repo, _ = project
    result = command(repo, [SCRIPT, "compare", "--target", "base", "--trust"], 2)
    assert "unrecognized arguments" in result.stderr


def test_takeover_next_command_uses_released_runner(project):
    import shlex
    repo, _ = project
    _, phase = installed_phase(repo)
    anchor = phase / "01-SAFETY-START.json"
    safety(repo, "begin", "--state", anchor)
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    (repo / ".devtools/commit-checks/scripts/python_contracts.py").write_text("print('{}')\n")
    save(repo)
    handoff = ROOT / "skills/dev-handoff/scripts/handoff.py"
    marker = repo.parent / "interpreter-called"
    wrapper = repo.parent / "alternate-python"
    wrapper.write_text("#!/bin/sh\n: > " + shlex.quote(str(marker)) +
                       "\nexec " + shlex.quote(sys.executable) + ' "$@"\n')
    wrapper.chmod(0o755)
    acquired = command(repo, [handoff, "takeover", "--repo", repo, "--json",
                             "--safety-target", "base", "--safety-state", anchor,
                             "--safety-python", wrapper])
    next_command = shlex.split(json.loads(acquired.stdout)["python_safety"]["next_command"])
    assert Path(next_command[2]).resolve() == SCRIPT
    result = command(repo, next_command[1:], 1)
    assert json.loads(result.stdout)["cases"][0]["result"] == "violation"
    assert str(wrapper) in next_command and marker.is_file()


def test_phase_completion_uses_a_nondefault_test_interpreter(project):
    import shlex
    repo, _ = project
    _, phase = installed_phase(repo)
    anchor = phase / "01-SAFETY-START.json"
    safety(repo, "begin", "--state", anchor)
    (repo / "app/helper.py").write_text("VALUE = 3  # verify an affected case\n")
    save(repo)
    wrapper = repo.parent / "alternate-python"
    wrapper.write_text("#!/bin/sh\nexec " + shlex.quote(sys.executable) + ' "$@"\n')
    wrapper.chmod(0o755)
    tool = ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
    command(repo, [tool, "--root", repo, "complete", "--phase", "01", "--safety-python", wrapper])
    result = json.loads((phase / "01-SAFETY-REPORT.json").read_text())
    assert result["cases"][0]["command"][0] == str(wrapper)


@pytest.mark.parametrize("legacy", [True, False])
def test_phase_started_before_target_adopts_policy_can_finish(project, legacy):
    import runpy

    repo, contract = project
    git(repo, "rm", str(POLICY))
    save(repo)
    _, phase = installed_phase(repo)
    (repo / ".devtools/commit-checks").rename(repo / "custom-checks")
    (repo / ".devtools.toml").write_text('[[sync]]\nsource="./skills/commit-checks/"\ndest="custom-checks/"\n')
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    tool = ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
    driver = runpy.run_path(str(tool))
    start = git(repo, "rev-parse", "HEAD")
    if not legacy:
        driver["phase_safety_contracts"](driver["Planning"](repo), "01", "base", "begin", sys.executable)
    (repo / "app/helper.py").write_text("VALUE = 3  # phase edit\n")
    save(repo)
    git(repo, "checkout", "base")
    policy(repo, [contract])
    save(repo)
    git(repo, "checkout", "-")
    git(repo, "merge", "--no-edit", "base")
    if legacy:
        refused = complete(repo, 1)
        assert "ORIGINAL_ENTRY_COMMIT" in refused.stdout + refused.stderr
        safety(repo, "begin", "--state", phase / "01-SAFETY-START.json", "--head", start)
    complete(repo, 0)
    assert json.loads((phase / "01-SAFETY-REPORT.json").read_text())["phase_start"] == start


def test_plugin_without_project_runner_leaves_unconfigured_phase_alone(project):
    import runpy

    repo, _ = project
    git(repo, "rm", str(POLICY))
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    driver = runpy.run_path(str(ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"))
    driver["phase_safety_contracts"](driver["Planning"](repo), "01", "base", "begin", sys.executable)
    assert not list(repo.rglob("*-SAFETY-START.json"))
    assert not git(repo, "for-each-ref", "refs/devtools/reach-start")


def test_phase_refuses_unstaged_watched_data_and_policy(project):
    repo, _ = project
    _, phase = installed_phase(repo)
    state = phase / "01-SAFETY-START.json"
    safety(repo, "begin", "--state", state)
    for path in [repo / "app/data.txt", repo / POLICY]:
        old = path.read_bytes() if path.exists() else None
        path.write_bytes((old or b"") + b" ")
        refused = safety(repo, "phase", "--state", state, code=2)
        assert path.relative_to(repo).as_posix() in refused["reason"]
        if old is None:
            path.unlink()
        else:
            path.write_bytes(old)


def test_deleted_start_with_retained_ref_does_not_suggest_legacy_recovery(project):
    repo, _ = project
    _, phase = installed_phase(repo)
    state = phase / "01-SAFETY-START.json"
    safety(repo, "begin", "--state", state)
    state.unlink()
    refused = safety(repo, "phase", "--state", state, code=2)
    assert "restore" in refused["reason"] and "ORIGINAL_ENTRY_COMMIT" not in refused["reason"]


def test_legacy_hint_through_symlinked_checkout(project):
    repo, _ = project
    alias = repo.parent / "aliased"
    alias.symlink_to(repo, target_is_directory=True)
    refused = safety(repo, "phase", "--state", alias / ".planning/absent.json", code=2)
    assert "ORIGINAL_ENTRY_COMMIT" in refused["reason"]
