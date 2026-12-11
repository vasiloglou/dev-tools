"""devtools/ci_local.sh runs the jobs of .github/workflows/gates.yml on this machine. These
tests keep the two in step: the same gate commands, the same GND, the same jobs."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = (ROOT / ".github/workflows/gates.yml").read_text()
SCRIPT = (ROOT / "devtools/ci_local.sh").read_text()


def workflow_gates() -> list[str]:
    """The workflow's gate commands, written as the script writes them."""
    runs = re.findall(r"^\s+run: (.+)$", WORKFLOW.split("\n  gates:\n", 1)[1], re.MULTILINE)
    gates = [run for run in runs if run.startswith(("python3 ", "uv run "))]
    return [gate.replace('"${{ matrix.python }}"', '"$PY"').replace("origin/${{ github.base_ref }}", "origin/main")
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
    assert "    timeout-minutes: 60\n" in close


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
