"""Phase 1 approved runtime and pin cases."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
LAUNCH = ROOT / "devtools/dvt-python"
CHECK = ROOT / "skills/commit-checks/scripts/check.py"


def run(*args, **kwargs):
    return subprocess.run(args, text=True, capture_output=True, **kwargs)


def test_runtime_selector_propagates_arguments_and_status(tmp_path):
    selected = tmp_path / "chosen python"
    selected.symlink_to(sys.executable)
    script = tmp_path / "consumer.py"
    script.write_text("import json, sys\nprint(json.dumps(sys.argv[1:]))\nraise SystemExit(7)\n")
    for env in ({**os.environ, "DVT_PYTHON": str(selected)},
                {key: val for key, val in os.environ.items() if key != "DVT_PYTHON"}):
        env["PATH"] = str(Path(sys.executable).parent) + os.pathsep + env["PATH"]
        result = run(LAUNCH, "-I", "-B", script, "one argument", "$literal", env=env)
        assert result.returncode == 7, result.stderr
        assert json.loads(result.stdout) == ["one argument", "$literal"]


def test_missing_selection_refuses_before_starting_script(tmp_path):
    script = tmp_path / "consumer.py"
    marker = tmp_path / "touched"
    script.write_text(f"from pathlib import Path\nPath({str(marker)!r}).touch()\n")
    result = run(LAUNCH, script, env={**os.environ, "DVT_PYTHON": str(tmp_path / "absent python")})
    assert result.returncode == 2
    assert "3.11" in result.stderr and "absent python" in result.stderr
    assert not marker.exists()


def test_direct_old_python_names_the_minimum():
    candidates = [os.environ.get("DVT_OLD_PYTHON"), "/usr/bin/python3", shutil.which("python3.10")]
    old = []
    for executable in filter(None, candidates):
        response = run(executable, "-c", "import sys; print(sys.version_info[:2])")
        if response.stdout.strip() in {"(3, 9)", "(3, 10)"}:
            old.append(executable)
    if not old:
        pytest.skip("no Python 3.9 or 3.10 available")
    for executable in old:
        for entry in (CHECK, CHECK.with_name("reach_gate.py"), CHECK.with_name("install.py")):
            result = run(executable, entry, "--help")
            assert result.returncode == 2 and "3.11" in result.stderr
            assert "Traceback" not in result.stderr


def test_doctor_reports_unknown_provenance_for_an_opaque_command(tmp_path):
    subprocess.run(["git", "init", "-q", tmp_path], check=True)
    project = tmp_path / ".devtools"
    project.mkdir()
    (project / "commit-checks.settings.json").write_text('{"project_rules": true}')
    wrapper = tmp_path / "gnd"
    wrapper.write_text("#!/bin/sh\nprintf 'gnd 0.7.1\\n'\n")
    wrapper.chmod(0o755)
    env = {**os.environ, "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}"}
    result = run(sys.executable, CHECK, "--root", tmp_path, "--doctor-gnd", env=env)
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["ok"] is True
    assert report["revision"]["state"] == "unknown"
    assert report["revision"]["observed"] is None
    assert len(report["revision"]["tested"]) == 40
