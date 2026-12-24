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
MATRIX_CAPTURE = " -p devtools.ci_matrix --ci-matrix-revision \"${{ github.sha }}\" --ci-matrix-run \"${{ github.run_id }}-${{ github.run_attempt }}\" --ci-matrix-group \"${{ matrix.suite.name }}\" --ci-matrix-output \"ci-timing-${{ matrix.platform.os }}-${{ matrix.platform.python }}-${{ matrix.suite.name }}-${{ github.run_id }}-${{ github.run_attempt }}.json\""


def workflow_gates() -> list[str]:
    """The workflow's gate commands, written as the script writes them."""
    runs = re.findall(r"^\s+run: (.+)$", WORKFLOW.split("\n  gates:\n", 1)[1], re.MULTILINE)
    gates = [run for run in runs if run.startswith(("python3 ", "uv run "))]
    return [gate.removesuffix(MATRIX_CAPTURE).replace('"${{ matrix.platform.python }}"', '"$PY"').replace("origin/${{ github.base_ref }}", "origin/main")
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


def test_only_minimal_macos_checks_run_automatically():
    triggers, jobs = WORKFLOW.split("jobs:\n", 1)
    phase, close = jobs.split("\n  gates:\n", 1)
    manual, minimal = phase.split("\n  minimal:\n", 1)
    assert "  pull_request:\n" in triggers and "  push:" not in triggers
    assert "ubuntu" not in WORKFLOW
    assert "if: github.event_name == 'pull_request'" in minimal
    assert "runs-on: macos-latest" in minimal and "name: Phase checks" in minimal
    assert minimal.split("    steps:\n")[1].split() == [
        "-", "*checkout_pr", "-", "*setup_python", "-", "*compare_exports", "-", "*generated", "-", "*index",
    ]
    assert manual.count("github.event_name == 'workflow_dispatch' && inputs.pr_number") == 3
    assert "if: github.event_name == 'workflow_dispatch' && !inputs.pr_number" in close
    grants = (ROOT / ".github/workflows/macos-grants.yml").read_text()
    assert "  workflow_dispatch:" in grants and "pull_request:" not in grants
    assert "matrix:" not in phase and "pytest tests -q" not in phase
    assert "--python 3.11" in phase and "tests/test_toolchain.py -q -k shipped_entry_inventory" in phase
    assert 'runner="skills/commit-checks/scripts/check.py"' in phase
    assert 'runner="$RUNNER_TEMP/reach-base/$runner"' in phase
    assert 'python3 "$runner" --range "$BASE_SHA..$HEAD_SHA"' in phase
    # The step first records the owner's scope approval, then runs the admission check on its own line.
    admission = phase.split("- name: Verify the proposed revision admits a milestone\n", 1)[1].split("\n\n", 1)[0]
    assert "DEVTOOLS_COMPONENT_SCOPE_APPROVAL: ${{ vars.DEVTOOLS_COMPONENT_SCOPE_APPROVAL }}" in admission
    assert admission.splitlines()[-1].strip() == (
        "python3 plugins/dvtm/skills/components/scripts/ontology_admission.py "
        "start --kind milestone --target ci-ownership-check"
    )
    assert "matrix:" in close and "pytest tests" in close
    assert "    timeout-minutes: 180\n" in close
    setup, tests = close.split("      - name: All tests in this group", 1)
    assert "brew install ripgrep" in setup
    assert "test -x /bin/zsh" in setup
    assert "command -v shasum" in setup and "command -v rg" in setup
    assert "linux-" not in SCRIPT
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
    assert matrix == [("macos-latest", "3.11"), ("macos-latest", "3.14")]
    assert "runs-on: ${{ matrix.platform.os }}" in WORKFLOW
    assert 'macos-3.11|macos-3.14) PY="${1#macos-}"' in SCRIPT
    assert 'uv tool install -q --python "$PY"' in SCRIPT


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


@pytest.mark.parametrize("fault", ["healthy", "route", "empty", "missing", "hollow", "documents",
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
            elif fault == "documents":
                assert "wrong document digest paths" in done.stderr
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
    pytest.param("    name: Plugin checks", "    needs: [gates]", id="plugin-needs"),
    pytest.param("    name: Commit checks", "    continue-on-error: true", id="ignore-commits"),
    pytest.param("jobs:", "defaults:\n  run:\n    shell: 'true {0}'", id="workflow-shell"),
    pytest.param("    name: Phase checks", "    defaults:\n      run:\n        shell: 'true {0}'", id="job-shell"),
    pytest.param("      - name: Exercise both installed plugins offline",
                 "      - run: echo 'exit 0' > devtools/ci_local.sh", id="overwrite"),
])
def test_parity_wiring_reviewed_workflow(before, addition):
    assert WORKFLOW.count(before) == 1
    with pytest.raises(ValueError, match="unreviewed PR workflow"):
        parity_step(WORKFLOW.replace(before, addition + "\n" + before))



def matrix_sample(run="training"):
    """Seconds from beast-3 Python 3.11 JUnit; extra units are synthetic controls."""
    from devtools import ci_matrix as matrix
    measured = [
        ("test_feature_choices", 43.955), ("test_index_cache", 3.508),
        ("test_partition_forecast", 3.177), ("test_phase_trial_rules", 2.423),
        ("test_phase_branch_rules", 0.906), ("test_ci_local", 0.000),
        ("test_unseen", 2.0), ("test_tools", 4.0), ("test_tools", 5.0),
    ]
    nodes = [f"tests/{name}.py::test_sample" + ("[dvtp]" if i == 7 else "[dvtm]" if i == 8 else "")
             for i, (name, _) in enumerate(measured)]
    original_groups = dict(zip(nodes, ["core"] * 5 + ["plugins", "core", "tools-phase", "tools-other"]))
    paths = {node: node.partition("::")[0] for node in nodes}
    reports = []
    for group, selector in matrix.SELECTORS.items():
        indices = {"plugins": [5], "core": [0, 1, 2, 3, 4, 6],
                   "tools-phase": [7], "tools-other": [8]}[group]
        phases = [dict(node=nodes[i], path=nodes[i].split("::")[0], phase=phase,
                       outcome="passed", xfail=None, seconds=seconds)
                  for i in indices for phase, seconds in
                  (("setup", 0.0), ("call", measured[i][1]), ("teardown", 0.0))]
        reports.append(dict(platform="Darwin-arm64-sample", python="3.11-sample",
                            revision="sample-revision", run=run, group=group, selector=selector,
                            universe=nodes, paths=paths, original_groups=original_groups,
                            selected=[nodes[i] for i in indices], phases=phases,
                            collection=0.25, elapsed=1.0 + sum(p["seconds"] for p in phases),
                            exitcode=0))
    return reports


def test_matrix_replay_freezes_whole_units_and_counts_overhead():
    from devtools import ci_matrix as matrix
    training, validation = matrix_sample(), matrix_sample("validation")
    proposal = json.loads(json.dumps(matrix.freeze(training)))
    assert "tests/test_unseen.py" in proposal["assignment"]
    assert {"tests/test_tools.py::tools-phase", "tests/test_tools.py::tools-other"} <= proposal["assignment"].keys()
    result = matrix.evaluate(proposal, validation)
    assert result["after_peak"] < result["before_peak"]
    assert result["before_peak"] == pytest.approx(1 + 43.955 + 3.508 + 3.177 + 2.423 + 0.906 + 2)
    assert result["after_total"] == pytest.approx(result["before_total"])
    trace = matrix.read_trace(validation, original=True)
    original = {unit: group for unit, group in trace["original"].items()}
    proposal["assignment"] = original
    same = matrix.evaluate(proposal, validation)
    assert same["gain"] == 0
    assert same["before_peak"] == same["after_peak"]
    with pytest.raises(ValueError, match="independent"):
        matrix.evaluate(matrix.freeze(training), training)
    assert matrix.compare(training, validation) is None


@pytest.mark.parametrize("fault", [
    "missing-phase", "duplicate-phase", "negative", "nan", "infinity", "bool-cost",
    "equal-count-omission", "overlap", "missing-group", "duplicate-group",
    "platform", "python", "revision", "run", "path", "elapsed", "collection",
    "bool-exit", "huge-cost", "short-elapsed",
])
def test_matrix_refuses_incomplete_or_mismatched_reports(fault):
    from devtools import ci_matrix as matrix
    reports = matrix_sample()
    row = reports[1]["phases"][1]
    if fault == "missing-phase":
        reports[1]["phases"].pop(1)
    elif fault == "duplicate-phase":
        reports[1]["phases"].append(dict(row))
    elif fault in ("negative", "nan", "infinity", "bool-cost"):
        row["seconds"] = {"negative": -1, "nan": float("nan"),
                          "infinity": float("inf"), "bool-cost": True}[fault]
    elif fault == "bool-exit":
        reports[1]["exitcode"] = True
    elif fault == "huge-cost":
        row["seconds"] = 10 ** 1000
    elif fault == "short-elapsed":
        reports[1]["elapsed"] = sum(p["seconds"] for p in reports[1]["phases"])
    elif fault == "equal-count-omission":
        reports[1]["selected"][0] = reports[1]["selected"][1]
    elif fault == "overlap":
        reports[0]["selected"] = reports[1]["selected"][:1]
    elif fault == "missing-group":
        reports.pop()
    elif fault == "duplicate-group":
        reports[-1] = reports[0]
    elif fault in ("platform", "python", "revision", "run"):
        reports[1][fault] += "-changed"
    elif fault == "path":
        row["path"] = "tests/replacement.py"
    else:
        reports[1][fault] = -1
    with pytest.raises(ValueError):
        matrix.read_trace(reports)


def test_matrix_compares_phase_outcomes_by_identity():
    from devtools import ci_matrix as matrix
    before, after = matrix_sample(), matrix_sample("validation")
    # Equal outcome counts must not hide a swap between nodes.
    before[1]["phases"][1]["outcome"] = "failed"
    after[1]["phases"][4]["outcome"] = "failed"
    with pytest.raises(ValueError, match="outcomes"):
        matrix.compare(before, after)
    after = matrix_sample("validation")
    after[1]["phases"][1]["xfail"] = "unexpected pass"
    with pytest.raises(ValueError, match="outcomes"):
        matrix.compare(matrix_sample(), after)
    after = matrix_sample("validation")
    after[1]["universe"] = after[1]["universe"][:-1] + ["tests/replaced.py::test_sample"]
    with pytest.raises(ValueError):
        matrix.compare(matrix_sample(), after)


def test_matrix_capture_is_opt_in_and_records_pre_selection_and_all_phases(tmp_path):
    from devtools import ci_matrix as matrix
    tests = tmp_path / "tests"
    tests.mkdir()
    (tests / "test_sample.py").write_text(textwrap.dedent("""
        import subprocess
        import sys
        import pytest
        def test_ok():
            done = subprocess.run([sys.executable, "-m", "pytest", "-q", "tests/test_ci_local.py"],
                                  capture_output=True, text=True)
            assert done.returncode == 0, done.stderr
        @pytest.mark.skip(reason="sample skip")
        def test_skip(): pass
        @pytest.mark.xfail(reason="sample xfail")
        def test_xfail(): assert False
        @pytest.mark.xfail(reason="sample xpass")
        def test_xpass(): pass
        @pytest.fixture
        def broken(): raise ValueError("sample setup error")
        def test_error(broken): pass
    """))
    (tests / "test_ci_local.py").write_text("def test_nested(): pass\n")
    output = tmp_path / "capture.json"
    env = {k: v for k, v in os.environ.items()
           if k not in ("PYTEST_ADDOPTS", "PYTEST_PLUGINS", "PYTHONPATH")}
    env["PYTHONPATH"] = str(ROOT)
    done = subprocess.run([
        sys.executable, "-m", "pytest", "tests", "-q", "-p", "devtools.ci_matrix",
        "-k", matrix.SELECTORS["core"], "--ci-matrix-output", str(output),
        "--ci-matrix-group", "core", "--ci-matrix-run", "outer",
        "--ci-matrix-revision", "sample",
    ], cwd=tmp_path, env=env, capture_output=True, text=True, timeout=30)
    assert done.returncode == 1, (done.stdout, done.stderr)
    report = json.loads(output.read_text())
    assert report["run"] == "outer" and report["group"] == "core"
    assert report["python"] == sys.version and report["platform"]
    assert len(report["universe"]) == 6 and len(report["selected"]) == 5
    assert not any("test_ci_local.py" in node for node in report["selected"])
    phases = {(p["node"].split("::")[-1], p["phase"]): p for p in report["phases"]}
    assert phases["test_skip", "setup"]["outcome"] == "skipped"
    assert phases["test_error", "setup"]["outcome"] == "failed"
    assert phases["test_xfail", "call"]["xfail"] == "sample xfail"
    assert phases["test_xpass", "call"]["xfail"] == "sample xpass"
    assert all((name, "teardown") in phases for name in
               ("test_ok", "test_skip", "test_xfail", "test_xpass", "test_error"))


    (tests / "test_tools.py").write_text(
        "def test_dvtp(): pass\n"
        "def test_other(): pass\n"
    )
    reports = []
    for group, selector in matrix.SELECTORS.items():
        done = subprocess.run([
            sys.executable, "-m", "pytest", "tests", "-q", "-p", "devtools.ci_matrix",
            "-k", selector, "--ci-matrix-output", str(output), "--ci-matrix-group", group,
            "--ci-matrix-run", "four-groups", "--ci-matrix-revision", "sample",
        ], cwd=tmp_path, env=env, capture_output=True, text=True, timeout=30)
        assert done.returncode == (1 if group == "core" else 0), (done.stdout, done.stderr)
        reports.append(json.loads(output.read_text()))
    trace = matrix.read_trace(reports, original=True)
    assert len(trace["universe"]) == 8
    assert {trace["units"][n] for n in trace["universe"] if "test_tools.py" in n} == {
        "tests/test_tools.py::tools-phase", "tests/test_tools.py::tools-other",
    }
    matching = json.loads(json.dumps(reports))
    for report in matching:
        report["run"] = "repeat"
    assert matrix.compare(reports, matching) is None
    with pytest.raises(ValueError, match="failing"):
        matrix.freeze(reports)
    before = output.read_bytes()
    done = subprocess.run([
        sys.executable, "-m", "pytest", "tests/test_ci_local.py", "-q",
        "-p", "devtools.ci_matrix", "--maxfail=1",
    ], cwd=tmp_path, env=dict(env, PYTEST_ADDOPTS="-q", PYTEST_PLUGINS=""), capture_output=True,
       text=True, timeout=30)
    assert done.returncode == 0, (done.stdout, done.stderr)
    assert output.read_bytes() == before


def test_matrix_capture_wiring_and_selector_drift():
    from devtools import ci_matrix as matrix
    phase, close = WORKFLOW.split("\n  gates:\n", 1)
    assert dict(re.findall(r'- name: (\S+)\n\s+select: "([^"]+)"', close)) == matrix.SELECTORS
    command = close.split("      - name: All tests in this group", 1)[1].split("        run: ", 1)[1].splitlines()[0]
    assert command.endswith(MATRIX_CAPTURE)
    assert "--ci-matrix-" not in phase and "devtools.ci_matrix" not in SCRIPT
    upload = close.split("      - name: Upload group timing", 1)[1]
    assert "uses: actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02" in upload
    assert "if: always()" in upload and "if-no-files-found: error" in upload
    output = MATRIX_CAPTURE.split('--ci-matrix-output "', 1)[1][:-1]
    assert "path: " + output in upload
    assert "name: " + output.removesuffix(".json") in upload


@pytest.mark.parametrize("control", [
    "PYTEST_ADDOPTS", "PYTEST_PLUGINS", "ff", "nf", "stepwise_skip", "maxfail",
    "markexpr", "lf", "stepwise", "deselect", "ignore", "ignore_glob",
    "collectonly", "pyargs", "numprocesses", "addopts", "selector",
])
def test_matrix_capture_refuses_controls_only_when_enabled(monkeypatch, control):
    from types import SimpleNamespace
    from devtools import ci_matrix as matrix
    for key in ("PYTEST_ADDOPTS", "PYTEST_PLUGINS"):
        monkeypatch.delenv(key, raising=False)
    options = dict(ci_matrix_output="trace.json", ci_matrix_group="core", ci_matrix_run="run",
                   ci_matrix_revision="revision", keyword=matrix.SELECTORS["core"])
    registered = []
    config = SimpleNamespace(
        args=["tests"],
        getoption=lambda key, default=None: options.get(key, default),
        getini=lambda key: [],
        pluginmanager=SimpleNamespace(register=lambda *args: registered.append(args)),
    )
    matrix.pytest_configure(config)
    assert len(registered) == 1
    if control.startswith("PYTEST_"):
        monkeypatch.setenv(control, "-q" if control == "PYTEST_ADDOPTS" else "pytest")
    elif control == "addopts":
        config.getini = lambda key: ["-q"]
    elif control == "selector":
        options["keyword"] = matrix.SELECTORS["plugins"]
    else:
        options[control] = True
    with pytest.raises(pytest.UsageError):
        matrix.pytest_configure(config)
    options["ci_matrix_output"] = None
    matrix.pytest_configure(config)
    assert len(registered) == 1


def test_matrix_original_groups_and_intact_units():
    from copy import deepcopy
    from devtools import ci_matrix as matrix
    training, validation = matrix_sample(), matrix_sample("validation")
    swapped = deepcopy(training)
    for key in ("selected", "phases", "elapsed"):
        swapped[0][key], swapped[1][key] = swapped[1][key], swapped[0][key]
    with pytest.raises(ValueError, match="original group"):
        matrix.freeze(swapped)
    for report in swapped:
        report["run"] = "validation"
    with pytest.raises(ValueError, match="original group"):
        matrix.evaluate(matrix.freeze(training), swapped)
    # Both tools units can move together without merging their identities.
    after = deepcopy(validation)
    after[0]["selected"] += after[2]["selected"] + after[3]["selected"]
    after[0]["phases"] += after[2]["phases"] + after[3]["phases"]
    after[0]["elapsed"] += after[2]["elapsed"] + after[3]["elapsed"]
    for report in after[2:]:
        report.update(selected=[], phases=[], elapsed=1, exitcode=5)
    assert matrix.compare(training, after) is None
    source = after[0]["selected"][-1]
    extra = source + "_second"
    for report in training + after:
        report["universe"] = report["universe"] + [extra]
        report["paths"] = dict(report["paths"], **{extra: report["paths"][source]})
        report["original_groups"] = dict(report["original_groups"], **{extra: "tools-other"})
    for reports, group in ((training, 3), (after, 1)):
        reports[group]["selected"].append(extra)
        reports[group]["phases"] += [
            dict(row, node=extra) for row in reports[0 if reports is after else 3]["phases"]
            if row["node"] == source
        ]
        reports[group]["elapsed"] += 5
    with pytest.raises(ValueError, match="split unit"):
        matrix.compare(training, after)


def test_matrix_common_cost_model_is_invariant_to_group_permutations():
    from itertools import permutations
    from devtools import ci_matrix as matrix
    training, validation = matrix_sample(), matrix_sample("validation")
    # A second node in one module has a different independent validation cost.
    for reports, cost in ((training, 2), (validation, 9)):
        source = reports[1]["selected"][0]
        extra = source + "_second"
        for report in reports:
            report["universe"] = report["universe"] + [extra]
            report["paths"] = dict(report["paths"], **{extra: report["paths"][source]})
            report["original_groups"] = dict(report["original_groups"], **{extra: "core"})
        reports[1]["selected"].append(extra)
        reports[1]["phases"] += [dict(row, node=extra, seconds=cost if row["phase"] == "call" else 0)
                                 for row in reports[1]["phases"][:3]]
        reports[1]["elapsed"] += cost
        reports[1]["collection"] += 3
        reports[1]["elapsed"] += 13
    proposal = matrix.freeze(training)
    result = matrix.evaluate(proposal, validation)
    trace = matrix.read_trace(validation, original=True)
    assert result["actual_before_peak"] == max(r["elapsed"] for r in validation)
    assert result["before_total"] == pytest.approx(sum(r["elapsed"] for r in validation))
    for assignments in (trace["original"], proposal["assignment"]):
        expected = matrix.evaluate(dict(proposal, assignment=assignments), validation)
        for order in permutations(range(4)):
            renamed = {unit: order[group] for unit, group in assignments.items()}
            measured = matrix.evaluate(dict(proposal, assignment=renamed), validation)
            assert measured["gain"] == pytest.approx(expected["gain"])
            assert measured["after_peak"] == pytest.approx(expected["after_peak"])
            assert measured["after_total"] == pytest.approx(measured["before_total"])
        if assignments is trace["original"]:
            assert expected["gain"] == 0


def test_matrix_identity_failures_and_cli(tmp_path, capsys):
    from devtools import ci_matrix as matrix
    training, validation = matrix_sample(), matrix_sample("validation")
    proposal = matrix.freeze(training)
    for invalid in ("", " ", None, False, [], 123, "validation"):
        with pytest.raises(ValueError, match="independent|training"):
            matrix.evaluate(dict(proposal, training_run=invalid), validation)
    with pytest.raises(ValueError, match="independent"):
        matrix.compare(training, training)
    paths = []
    for report in training:
        path = tmp_path / (report["group"] + ".json")
        path.write_text(json.dumps(report))
        paths.append(str(path))
    assert matrix.main(["freeze", *paths]) == 0
    frozen = tmp_path / "proposal.json"
    frozen.write_text(capsys.readouterr().out)
    for path, report in zip(paths, validation):
        Path(path).write_text(json.dumps(report))
    assert matrix.main(["replay", str(frozen), *paths]) == 0
    assert json.loads(capsys.readouterr().out)["gain"] > 0
    with pytest.raises(SystemExit) as exc:
        matrix.main(["compare", *paths, *paths])
    assert exc.value.code == 1 and "independent" in capsys.readouterr().err
    # A session can fail after all individual phases have passed.
    validation[1]["exitcode"] = 1
    with pytest.raises(ValueError, match="session failure"):
        matrix.compare(training, validation)
    for reports in (training, validation):
        reports[1]["exitcode"] = 1
        reports[1]["phases"][1]["outcome"] = "failed"
    assert matrix.compare(training, validation) is None
    with pytest.raises(ValueError, match="failing"):
        matrix.freeze(training)
    with pytest.raises(ValueError, match="failing"):
        matrix.evaluate(proposal, validation)


@pytest.mark.parametrize("field", [
    "report", "universe", "paths", "original_groups", "selected", "phases",
    "assignment", "proposal",
])
def test_matrix_malformed_containers_fail_cleanly(tmp_path, capsys, field):
    from devtools import ci_matrix as matrix
    proposal = matrix.freeze(matrix_sample())
    reports = matrix_sample("validation")
    if field == "proposal":
        proposal = []
    elif field == "assignment":
        proposal["assignment"] = []
    elif field == "report":
        reports[0] = []
    else:
        for report in reports:
            report[field] = (dict.fromkeys(report[field]) if field == "universe"
                             else {} if field in ("selected", "phases") else [])
    with pytest.raises(ValueError):
        if field in ("assignment", "proposal"):
            matrix.evaluate(proposal, reports)
        else:
            matrix.freeze(reports)
    paths = []
    for index, report in enumerate(reports):
        path = tmp_path / f"{index}.json"
        path.write_text(json.dumps(report))
        paths.append(str(path))
    frozen = tmp_path / "proposal.json"
    frozen.write_text(json.dumps(proposal))
    command = (["replay", str(frozen)] if field in ("assignment", "proposal") else ["freeze"])
    with pytest.raises(SystemExit) as exc:
        matrix.main([*command, *paths])
    assert exc.value.code == 1
    error = capsys.readouterr().err
    assert error.startswith("ci matrix: ") and "Traceback" not in error


def test_matrix_nested_node_requires_module_path():
    from devtools import ci_matrix as matrix
    reports = matrix_sample()
    old = reports[1]["selected"][0]
    module, _, name = old.partition("::")
    node = module + "::TestGroup::" + name
    reports[0]["universe"][0] = node
    reports[0]["paths"][node] = reports[0]["paths"].pop(old)
    reports[0]["original_groups"][node] = reports[0]["original_groups"].pop(old)
    reports[1]["selected"][0] = node
    for row in reports[1]["phases"][:3]:
        row["node"] = node
    matrix.freeze(reports)
    reports[0]["paths"][node] = module + "::TestGroup"
    for row in reports[1]["phases"][:3]:
        row["path"] = module + "::TestGroup"
    with pytest.raises(ValueError, match="item paths"):
        matrix.freeze(reports)


@pytest.mark.parametrize("whole_modules", [False, True])
def test_matrix_frozen_original_membership_cannot_be_swapped(whole_modules):
    from copy import deepcopy
    from devtools import ci_matrix as matrix
    training = matrix_sample()
    if whole_modules:
        for report in training:
            for node in report["selected"]:
                if report["paths"][node] == "tests/test_tools.py":
                    module = f"tests/test_tools_{report['group']}.py"
                    replacement = node.replace("tests/test_tools.py", module)
                    for metadata in training:
                        metadata["universe"] = [replacement if n == node else n for n in metadata["universe"]]
                        metadata["paths"] = {replacement if n == node else n: module if n == node else p
                                             for n, p in metadata["paths"].items()}
                        metadata["original_groups"] = {replacement if n == node else n: g
                                                       for n, g in metadata["original_groups"].items()}
                    report["selected"] = [replacement if n == node else n for n in report["selected"]]
                    for row in report["phases"]:
                        if row["node"] == node:
                            row.update(node=replacement, path=module)
    proposal = matrix.freeze(training)
    validation = deepcopy(training)
    for report in validation:
        report["run"] = "validation"
        report["original_groups"] = {
            node: {"tools-phase": "tools-other", "tools-other": "tools-phase"}.get(group, group)
            for node, group in report["original_groups"].items()
        }
    for key in ("selected", "phases", "elapsed"):
        validation[2][key], validation[3][key] = validation[3][key], validation[2][key]
    matrix.read_trace(validation, original=True)
    with pytest.raises(ValueError, match="original units changed"):
        matrix.evaluate(proposal, validation)
    changed = dict(proposal, units={})
    with pytest.raises(ValueError, match="original units changed"):
        matrix.evaluate(changed, matrix_sample("validation") if not whole_modules else
                        [dict(report, run="validation") for report in training])


@pytest.mark.parametrize("option", ["output", "run", "revision"])
@pytest.mark.parametrize("blank", ["", " \t"])
def test_matrix_capture_rejects_blank_options(monkeypatch, option, blank):
    from types import SimpleNamespace
    from devtools import ci_matrix as matrix
    for key in ("PYTEST_ADDOPTS", "PYTEST_PLUGINS"):
        monkeypatch.delenv(key, raising=False)
    options = dict(ci_matrix_output="trace.json", ci_matrix_group="core",
                   ci_matrix_run="run", ci_matrix_revision="revision", keyword=matrix.SELECTORS["core"])
    options["ci_matrix_" + option] = blank
    registered = []
    config = SimpleNamespace(args=["tests"], getoption=lambda key, default=None: options.get(key, default),
                             getini=lambda key: [],
                             pluginmanager=SimpleNamespace(register=lambda *args: registered.append(args)))
    with pytest.raises(pytest.UsageError, match="blank"):
        matrix.pytest_configure(config)
    assert not registered


def test_matrix_capture_universe_matches_pytest_fixture_order(tmp_path):
    from devtools import ci_matrix as matrix
    tests = tmp_path / "tests"
    tests.mkdir()
    (tmp_path / "conftest.py").write_text(textwrap.dedent("""
        import json
        from pathlib import Path
        import pytest
        @pytest.fixture(scope="module", params=[0, 1])
        def value(request):
            return request.param
        def pytest_collection_finish(session):
            Path("actual.json").write_text(json.dumps([item.nodeid for item in session.items]))
    """))
    for module in ("test_ci_local", "test_sample", "test_tools"):
        (tests / (module + ".py")).write_text(
            "def test_dvtp(value): pass\ndef test_other(value): pass\n")
    env = {k: v for k, v in os.environ.items()
           if k not in ("PYTEST_ADDOPTS", "PYTEST_PLUGINS", "PYTHONPATH")}
    env["PYTHONPATH"] = str(ROOT)
    command = [sys.executable, "-m", "pytest", "tests", "-q", "-p", "devtools.ci_matrix"]
    done = subprocess.run(command, cwd=tmp_path, env=env, capture_output=True, text=True, timeout=30)
    assert done.returncode == 0, (done.stdout, done.stderr)
    universe = json.loads((tmp_path / "actual.json").read_text())
    assert [n for n in universe if "test_sample.py" in n] == [
        f"tests/test_sample.py::test_{name}[{value}]"
        for value in (0, 1) for name in ("dvtp", "other")
    ]
    reports = []
    for group, selector in matrix.SELECTORS.items():
        done = subprocess.run(command + [
            "-k", selector, "--ci-matrix-output", "capture.json", "--ci-matrix-group", group,
            "--ci-matrix-run", "ordered", "--ci-matrix-revision", "sample",
        ], cwd=tmp_path, env=env, capture_output=True, text=True, timeout=30)
        assert done.returncode == 0, (done.stdout, done.stderr)
        report = json.loads((tmp_path / "capture.json").read_text())
        assert report["universe"] == universe
        assert report["selected"] == json.loads((tmp_path / "actual.json").read_text())
        assert report["selected"] == [n for n in universe if report["original_groups"][n] == group]
        reports.append(report)
    matrix.read_trace(reports, original=True)


@pytest.mark.parametrize("job", ["phase", "commits"])
@pytest.mark.parametrize("state", ["success", "failure", "skipped", "cancelled", ""])
def test_parity_wiring_requires_both_jobs(job, state):
    assert "    needs: [phase, commits]" in WORKFLOW
    assert "    if: always() && (github.event_name == 'workflow_dispatch' && inputs.pr_number)" in WORKFLOW
    assert "          PLUGINS: ${{ needs.phase.result }}" in WORKFLOW
    assert "          HISTORY: ${{ needs.commits.result }}" in WORKFLOW
    command = 'test "$PLUGINS" = success && test "$HISTORY" = success'
    assert f'        run: {command}\n' in WORKFLOW
    results = {"phase": "success", "commits": "success", job: state}
    env = dict(os.environ, PLUGINS=results["phase"], HISTORY=results["commits"])
    done = subprocess.run(["bash", "-ec", command], env=env)
    assert (done.returncode == 0) == (state == "success")
