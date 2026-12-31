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
                {**os.environ, "DVT_PYTHON": selected.name},
                {key: val for key, val in os.environ.items() if key != "DVT_PYTHON"}):
        env["PATH"] = os.pathsep.join([str(tmp_path), str(Path(sys.executable).parent), env["PATH"]])
        result = run(LAUNCH, "-I", "-B", script, "one argument", "$literal", env=env)
        assert result.returncode == 7, result.stderr
        assert json.loads(result.stdout) == ["one argument", "$literal"]


@pytest.mark.parametrize("launcher", [LAUNCH, ROOT / "skills/commit-checks/hooks/dvt-python"])
def test_launcher_disables_bytecode_for_isolated_python_and_children(tmp_path, launcher):
    assert launcher.read_bytes() == LAUNCH.read_bytes()
    (tmp_path / "sibling.py").write_text("value = 42\n")
    # The selected interpreter ignores Python environment flags. Its ordinary
    # child inherits only the environment, not the parent's interpreter flags.
    child = "import sibling, sys; print(sibling.value, sys.dont_write_bytecode)"
    program = ("import subprocess, sys\n"
               "print(sys.dont_write_bytecode, flush=True)\n"
               f"subprocess.run([sys.executable, '-c', {child!r}], check=True)")
    result = run(launcher, "-I", "-S", "-c", program, env={"DVT_PYTHON": sys.executable, "PATH": os.defpath},
                 cwd=tmp_path)
    assert result.returncode == 0, result.stderr
    assert result.stdout == "True\n42 True\n"
    assert not (tmp_path / "__pycache__").exists()


def test_missing_selection_refuses_before_starting_script(tmp_path):
    script = tmp_path / "consumer.py"
    marker = tmp_path / "touched"
    script.write_text(f"from pathlib import Path\nPath({str(marker)!r}).touch()\n")
    impostor = tmp_path / "not-python"
    impostor.write_text("#!/bin/sh\nexit 0\n")
    impostor.chmod(0o755)
    for selected in (tmp_path / "absent python", impostor):
        result = run(LAUNCH, script, env={**os.environ, "DVT_PYTHON": str(selected)})
        assert result.returncode == 2
        assert "3.11" in result.stderr and selected.name in result.stderr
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
    wrapper.write_text("#!/bin/sh\nprintf 'gnd 0.7.4\\n'\n")
    wrapper.chmod(0o755)
    env = {**os.environ, "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}"}
    result = run(sys.executable, CHECK, "--root", tmp_path, "--doctor-gnd", env=env)
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["ok"] is True
    assert report["revision"]["state"] == "unknown"
    assert report["revision"]["observed"] is None
    assert len(report["revision"]["tested"]) == 40



def test_shipped_entry_inventory_smoke(tmp_path):
    root_entries = list((ROOT / "devtools").glob("*.py"))
    skill_entries = list((ROOT / "skills").glob("**/scripts/*.py"))
    plugin_entries = list((ROOT / "plugins").glob("**/scripts/*.py"))
    for side in ("dvtp", "dvtm"):
        plugin = ROOT / "plugins" / side
        expected = {"phase_tool.py", "local_review.py", "milestone_execution.py", "milestone_grants.py",
                    "milestone_intake.py", "milestone_permissions.py", "milestone_state.py",
                    "milestone_tests.py", "objective_witness.py", "codex_gate.py", "coder_pool.py",
                    "review_tool.py", "phase_verification.py"}
        scripts = plugin / "skills/process-phase/scripts"
        assert {path.name for path in scripts.glob("*.py")} == expected
        assert (plugin / "skills/process-phase/pytest/phase_selection.py").is_file()
        assert (plugin / "bin/dvt-python").read_bytes() == LAUNCH.read_bytes()
        assert (plugin / "skills/commit-checks/hooks/dvt-python").read_bytes() == LAUNCH.read_bytes()
    entries = [p for p in root_entries + skill_entries + plugin_entries
               if 'if __name__ == ' in p.read_text()]
    assert entries
    checked = []
    for entry in entries:
        if entry.name == "python_reach.py":
            result = run(sys.executable, "-B", entry, input=json.dumps({"root": str(tmp_path)}))
            assert result.returncode == 2, (entry, result.stderr)
            assert json.loads(result.stdout)["status"] == "incomplete"
        elif entry.parts[-3:] == ("workflow-routing", "scripts", "prompt.py"):
            # The hook reads an event on stdin and stays silent outside an opted-in worktree.
            event = {"hook_event_name": "UserPromptSubmit", "cwd": str(tmp_path), "prompt": "status"}
            for harness in ("codex", "claude"):
                result = run(sys.executable, "-B", entry, harness, input=json.dumps(event), cwd=tmp_path)
                assert result.returncode == 0, (entry, harness, result.stderr)
                assert result.stdout == "", (entry, harness, result.stdout)
        elif entry.name == "reach_probe.py":
            request = {"dirs": [], "entry": {"name": "", "path": "missing.py"}}
            result = run(sys.executable, "-B", entry, "--retired", input=json.dumps(request), cwd=tmp_path)
            assert result.returncode == 0, (entry, result.stderr)
            assert json.loads(result.stdout)["outcome"] == "missing script missing.py"
        else:
            result = run(sys.executable, "-B", entry, "--help")
            assert result.returncode == 0, (entry, result.stderr)
            assert result.stdout.strip(), entry
        checked.append(entry)
    assert checked == entries


@pytest.mark.parametrize(("same_pin", "url"), [
    (True, "https://github.com/vasiloglou/gnd-public"),
    (True, "git@github.com:Vasiloglou/gnd-public.git/"),
    (False, "https://github.com/vasiloglou/gnd-public"),
])
def test_doctor_uses_the_selected_console_scripts_installation(tmp_path, same_pin, url):
    import base64
    import hashlib
    import venv
    venv.EnvBuilder().create(tmp_path / "installed")
    bin_dir = tmp_path / "installed/bin"
    exe = bin_dir / "gnd"
    python = bin_dir / "python"
    exe.write_text(f"#!{python}\nprint('gnd 0.7.4')\n")
    exe.chmod(0o755)
    result = run(python, "-c", "import sysconfig; print(sysconfig.get_path('purelib'))")
    dist = Path(result.stdout.strip()) / "get_nick_done-0.7.4.dist-info"
    dist.mkdir()
    (dist / "METADATA").write_text("Name: get-nick-done\nVersion: 0.7.4\n")
    digest = base64.urlsafe_b64encode(hashlib.sha256(exe.read_bytes()).digest()).rstrip(b"=").decode()
    (dist / "RECORD").write_text(f"../../../bin/gnd,sha256={digest},{exe.stat().st_size}\n")
    selected = json.loads((ROOT / "devtools/toolchain.json").read_bytes())["gnd-revision"]
    observed = selected if same_pin else "e" * 40
    (dist / "direct_url.json").write_text(json.dumps({
        "url": url,
        "vcs_info": {"vcs": "git", "requested_revision": "v0.7.4", "commit_id": observed},
    }))
    subprocess.run(["git", "init", "-q", tmp_path], check=True)
    settings = tmp_path / ".devtools"
    settings.mkdir()
    (settings / "commit-checks.settings.json").write_text('{"project_rules": true}')
    env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"}
    result = run(sys.executable, CHECK, "--root", tmp_path, "--doctor-gnd", env=env)
    assert result.returncode == 0, result.stderr
    revision = json.loads(result.stdout)["revision"]
    assert revision["state"] == ("match" if same_pin else "mismatch")
    assert revision["observed"] == observed
