"""devtools/ci_local.sh runs the jobs of .github/workflows/gates.yml on this machine. These
tests keep the two in step: the same gate commands, the same GND, the same jobs."""
import hashlib
import json
import os
import re
import runpy
import shlex
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

from test_plugins import coordinated_deletion, migration_history, parity_history
from test_release_plugins import BUILDER, READER, RELEASE, commit, git, install_checker, output_state, repo, split_repo

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = (ROOT / ".github/workflows/gates.yml").read_bytes().decode()
SCRIPT = (ROOT / "devtools/ci_local.sh").read_text()


def workflow_gates() -> list[str]:
    """The workflow's gate commands, written as the script writes them."""
    runs = re.findall(r"^\s+run: (.+)$", WORKFLOW.split("\n  gates:\n", 1)[1], re.MULTILINE)
    gates = [run for run in runs if run.startswith(("python3 ", "uv run "))]
    return [gate.replace('"${{ matrix.platform.python }}"', '"$PY"').replace("origin/${{ github.base_ref }}", "origin/main")
            for gate in gates]


def test_the_script_runs_every_gate_of_the_workflow():
    gates = workflow_gates()
    assert "python3 plugins/dvtp/skills/components/scripts/rules_check.py test --handoff --require" in gates
    assert "python3 plugins/dvtp/skills/components/scripts/rules_check.py test --search --require" in gates
    assert "python3 plugins/dvtp/skills/components/scripts/rules_check.py test --trials --require" in gates
    assert "python3 plugins/dvtp/skills/components/scripts/rules_check.py test --branches --require" in gates
    assert len(gates) == 7, gates
    body = SCRIPT.split("GATES='", 1)[1].split("'", 1)[0]
    for gate in gates:
        # The script adds `-p no:cacheprovider` so a run leaves no .pytest_cache in the clone.
        assert gate in body or gate + " -p no:cacheprovider" in body, gate


def test_full_matrix_runs_on_main_for_a_milestone_close_or_workflow_change():
    triggers, jobs = WORKFLOW.split("jobs:\n", 1)
    phase, close = jobs.split("\n  gates:\n", 1)
    assert (
        "    branches: [main]\n"
        "    paths:\n"
        '      - ".planning/milestones/*/[0-9][0-9][0-9]-close.md"\n'
        '      - ".github/workflows/gates.yml"\n'
    ) in triggers
    assert "if: github.event_name == 'pull_request'" in phase
    assert "if: github.event_name == 'push'" in close
    assert "matrix:" not in phase and "pytest tests -q" not in phase
    assert "--python 3.11" in phase and "tests/test_toolchain.py -q -k shipped_entry_inventory" in phase
    assert 'runner="skills/commit-checks/scripts/check.py"' in phase
    assert 'runner="$RUNNER_TEMP/reach-base/$runner"' in phase
    assert 'python3 "$runner" --range "$BASE_SHA..$HEAD_SHA"' in phase
    assert (
        "run: python3 plugins/dvtm/skills/components/scripts/ontology_admission.py "
        "start --kind milestone --target ci-ownership-check"
    ) in phase
    assert "matrix:" in close and "pytest tests" in close
    assert "    timeout-minutes: 180\n" in close
    setup, tests = close.split("      - name: All tests in this group", 1)
    assert "sudo apt-get install -y zsh ripgrep libdigest-sha-perl" in setup
    assert "brew install ripgrep" in setup
    assert "test -x /bin/zsh" in setup
    assert "command -v shasum" in setup and "command -v rg" in setup
    assert "apt-get -qq install -y rsync zsh ripgrep libdigest-sha-perl" in SCRIPT
    assert 'pytest tests -v --tb=short -rfs --durations=10 -k "$SELECTION"' in tests
    assert 'SELECTION: ${{ matrix.suite.select }}' in tests
    local = SCRIPT.split("GATES='", 1)[1].split("'", 1)[0].splitlines()
    assert local[-2].partition("#")[0].strip() == 'SELECTION=""'
    assert 'python -m pytest tests ' in local[-1] and '-k "$SELECTION"' in local[-1]
    assert set(re.findall(r' select: "([^"]+)"', close)) == {
        "not test_tools and (test_plugin_parity or test_release_plugins or test_ci_local)",
        "not test_tools and not (test_plugin_parity or test_release_plugins or test_ci_local)",
        "test_tools and dvtp", "test_tools and not dvtp",
    }


def test_the_script_installs_the_gnd_the_workflow_installs():
    pins = re.findall(r'"(get-nick-done\[synth\] @ git\+https://github\.com/vasiloglou/gnd-public@[0-9a-f]{40})"', WORKFLOW)
    assert len(pins) == 2 and pins[0] == pins[1]
    pinned = pins[0]
    assert f"GND_PIN='{pinned}'" in SCRIPT
    for filename in ("rules-check.yml", "components-check.yml"):
        assert f'pip install "{pinned}"' in (ROOT / "examples" / filename).read_text()


def test_the_script_has_a_job_for_each_job_of_the_matrix():
    matrix = re.findall(r"- os: (\S+)\n\s+python: \"([0-9.]+)\"", WORKFLOW)
    names = {f"{'macos' if os.startswith('macos') else 'linux'}-{python}" for os, python in matrix}
    assert names == {"macos-3.14", "linux-3.11", "linux-3.14"}
    for name in names:
        assert name in SCRIPT, name


@pytest.mark.skipif(not shutil.which("bash"), reason="needs bash")
def test_the_script_parses():
    done = subprocess.run(["bash", "-n", str(ROOT / "devtools/ci_local.sh")], capture_output=True, text=True)
    assert done.returncode == 0, done.stderr


@pytest.mark.parametrize("base_kind, deleted", [
    ("bootstrap", False), ("bootstrap", True), ("adopted", False),
    ("adopted", True), ("missing-runner", False),
], ids=["bootstrap", "bootstrap-G01", "adopted", "adopted-G01", "missing-runner"])
def test_parity_job(tmp_path, base_kind, deleted):
    """G02/G04. Run the actual PR shell with a base tip distinct from the fork point."""
    phase = WORKFLOW.split("\n  phase:\n")[1].split("\n  gates:\n")[0]
    assert "BASE_SHA: ${{ github.event.pull_request.base.sha }}" in phase
    assert "HEAD_SHA: ${{ github.event.pull_request.head.sha" in phase
    assert "ref: ${{ env.HEAD_SHA }}" in phase and "fetch-depth: 0" in phase
    freshness, = re.findall(r"^        run: (python3 devtools/build_plugins.py --check)$", phase, re.M)
    root, fork = parity_history(tmp_path, bootstrap=base_kind == "bootstrap",
                                missing_runner=base_kind == "missing-runner")
    if base_kind == "missing-runner":
        install_checker(root)
    if deleted:
        coordinated_deletion(root)
    (root / "proposal.txt").write_text("proposal\n")
    commit(root, "Propose packages")
    head = git(root, "rev-parse", "HEAD")
    git(root, "switch", "-q", "--detach", fork)
    (root / "upstream.txt").write_text("unrelated change\n")
    commit(root, "Upstream advances")
    tip = git(root, "rev-parse", "HEAD")
    git(root, "switch", "-q", "--detach", head)
    assert git(root, "merge-base", tip, head) == fork
    event = tmp_path / "event.json"
    event.write_text(json.dumps({"pull_request": {"base": {"sha": tip}, "head": {"sha": head}}}))
    env = dict(os.environ, BASE_SHA=tip, HEAD_SHA=head, GITHUB_EVENT_NAME="pull_request",
               PATH=str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"],
               GITHUB_EVENT_PATH=str(event), RUNNER_TEMP=str(tmp_path), GITHUB_WORKSPACE=str(root))
    # Ordinary head freshness alone accepts the coordinated deletion.
    before = output_state(root)
    fresh = subprocess.run(["bash", "-e", "-c", freshness], cwd=root, env=env, capture_output=True, text=True)
    assert fresh.returncode == 0, fresh.stdout + fresh.stderr
    assert output_state(root) == before
    done = run_parity_job(root, phase, env)
    assert output_state(root) == before
    assert done.returncode == int(deleted or base_kind == "missing-runner"), done.stderr
    calls = [shlex.split(line[2:]) for line in done.stderr.splitlines()
             if line.startswith("+ ") and "--parity-base " in line]
    if base_kind == "missing-runner":
        diagnostics = "\n".join(line for line in done.stderr.splitlines() if not line.startswith("+"))
        assert not calls and re.search("build_plugins.py|comparator|runner", diagnostics, re.I), diagnostics
        return
    call, = calls
    assert call[-3:] == ["--check", "--parity-base", fork]
    runner = (root / call[-4]).resolve()
    if base_kind == "bootstrap":
        assert runner != root / BUILDER
        assert hashlib.sha256(runner.read_bytes()).hexdigest() in WORKFLOW
    else:
        assert runner != root / BUILDER and git(runner.parent, "rev-parse", "HEAD") == fork
    if deleted:
        assert READER in done.stderr


def run_parity_job(root, phase, env):
    blocks = re.findall(r"^        run: \|\n((?:          .*\n|\n)+)", phase, re.M)
    checks = [textwrap.dedent(block) for block in blocks if "--parity-base" in block]
    assert len(checks) == 1, "phase job lacks a separate trusted parity comparison"
    return subprocess.run(["bash", "-ex", "-c", checks[0]], cwd=root, env=env, capture_output=True, text=True)


@pytest.mark.parametrize("case", ["successor", "deletion", "fake", "squash"])
def test_parity_bootstrap_history(tmp_path, case):
    root, _, _ = migration_history(tmp_path, case)
    (root / BUILDER).write_text("raise SystemExit(0)\n")
    commit(root, "Try to skip comparison")
    head = git(root, "rev-parse", "HEAD")
    phase = WORKFLOW.split("\n  phase:\n")[1].split("\n  gates:\n")[0]
    env = dict(os.environ, BASE_SHA=RELEASE, HEAD_SHA=head, RUNNER_TEMP=str(tmp_path),
               PATH=str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"])
    done = run_parity_job(root, phase, env)
    assert done.returncode == int(case != "successor"), done.stderr
    assert f"--check --parity-base {RELEASE}" in done.stderr
    if case != "successor":
        assert (READER if case == "deletion" else "process-milestone-phase") in done.stderr


@pytest.mark.parametrize("fault", ["healthy", "route", "empty", "missing", "hollow",
                                  "forged", "incomplete", "skipped", "fixture", "disabled", "tolerated", "needs"])
def test_parity_behavior_callers(repo, fault):
    """Run the actual PR step and the command in the local clone's gate list."""
    from test_plugin_parity import check_summary
    from test_release_plugins import RUNNER, break_route, corrupt_behavior

    pr = parity_step(WORKFLOW)
    body = SCRIPT.split("GATES='", 1)[1].split("'", 1)[0]
    local = body.split("\npython3 plugins/dvtm/skills/components/scripts/components_index.py", 1)[0]
    assert local.splitlines() == ["set -e", "python3 devtools/build_plugins.py --check", pr]
    assert "python3 -I -S -B devtools/plugin_parity.py" in SCRIPT
    if fault == "route":
        break_route(repo)
    elif fault != "healthy":
        path = repo / RUNNER
        if fault == "empty":
            path.write_text("")
        elif fault == "missing":
            path.unlink()
        else:
            corrupt_behavior(repo, fault)
        commit(repo, "Break runner")
    env = dict(os.environ, PATH=str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"])
    before = output_state(repo), git(repo, "show-ref")
    for command in (pr, local):
        done = subprocess.run(["bash", "-e", "-c", command], cwd=repo, env=env, capture_output=True, text=True)
        if fault == "healthy":
            check_summary(done)
        else:
            assert done.returncode == 1 and "plugin parity" in done.stderr, done.stderr
            if fault == "route":
                assert "dvtm/phase/codex" in done.stderr and "single route disabled" in done.stderr
            elif fault in ("disabled", "tolerated"):
                assert "required PR step" in done.stderr
            elif fault == "needs":
                assert "unreviewed PR workflow" in done.stderr
            elif fault in ("fixture", "hollow", "forged"):
                assert "unreviewed" in done.stderr
        assert (output_state(repo), git(repo, "show-ref")) == before


def parity_step(workflow):
    runner = runpy.run_path(str(ROOT / "devtools/plugin_parity.py"))
    return runner["required_pr_step"](workflow)


@pytest.mark.parametrize("extra", ["continue-on-error: true", "if: ${{ false }}"])
def test_parity_wiring(extra):
    assert "tests/test_ci_local.py -q -k parity_wiring" in WORKFLOW
    assert parity_step(WORKFLOW) == "bash devtools/ci_local.sh parity"
    run = "        run: bash devtools/ci_local.sh parity"
    for replacement in (f"        {extra}\n{run}", f"{run}\n        {extra}"):
        with pytest.raises(ValueError, match="required PR step"):
            parity_step(WORKFLOW.replace(run, replacement))
    with pytest.raises(ValueError, match="required PR job"):
        parity_step(WORKFLOW.replace("  phase:\n", f"  phase:\n    {extra}\n"))


@pytest.mark.parametrize("before,addition", [
    pytest.param("    name: Phase checks", "    needs: [gates]", id="needs"),
    pytest.param("jobs:", "defaults:\n  run:\n    shell: 'true {0}'", id="workflow-shell"),
    pytest.param("    name: Phase checks", "    defaults:\n      run:\n        shell: 'true {0}'", id="job-shell"),
    pytest.param("      - name: Exercise both installed plugins offline",
                 "      - run: echo 'exit 0' > devtools/ci_local.sh", id="overwrite"),
])
def test_parity_wiring_reviewed_workflow(before, addition):
    assert WORKFLOW.count(before) == 1
    with pytest.raises(ValueError, match="unreviewed PR workflow"):
        parity_step(WORKFLOW.replace(before, addition + "\n" + before))
