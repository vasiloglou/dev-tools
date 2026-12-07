"""The delivered pre-commit hook and installer in real Git clones."""
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
UNIT = ROOT / "skills/commit-checks"
DEST = Path(".devtools/commit-checks")


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-qb", "main")
    return root


def install(root, *args, script=None):
    return subprocess.run([sys.executable, script or UNIT / "scripts/install.py", "--root", root, *args],
                          cwd=root, capture_output=True, text=True)


def test_repeatable_install_fresh_clone_and_hook_dispatch(repo, tmp_path):
    result = install(repo)
    assert result.returncode == 0, result.stderr
    assert git(repo, "config", "--local", "--get", "core.hooksPath") == (DEST / "hooks").as_posix()
    hook = repo / DEST / "hooks/pre-commit"
    assert os.access(hook, os.X_OK)
    installer = repo / DEST / "scripts/install.py"
    assert install(repo, script=installer).returncode == 0
    # Dispatch through Git itself to establish that this clone uses the selected hook.
    checker = repo / DEST / "scripts/check.py"
    checker.write_text("import sys\nprint('checked staged fixture')\nsys.exit(9 if '--staged' in sys.argv else 0)\n")
    git(repo, "add", ".")
    command = ["git", "-c", "user.name=Fixture", "-c", "user.email=test@invalid", "commit", "-qm", "fixture"]
    refused = subprocess.run(command, cwd=repo, capture_output=True, text=True)
    assert refused.returncode and "checked staged fixture" in refused.stdout + refused.stderr
    shutil.copyfile(UNIT / "scripts/check.py", checker)
    git(repo, "add", ".")
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=test@invalid", "commit", "--no-verify", "-qm", "fixture")
    clone = tmp_path / "clone"
    git(tmp_path, "clone", "-q", "--local", str(repo), str(clone))
    rows = json.loads(install(clone, "--doctor", script=clone / DEST / "scripts/install.py").stdout)
    assert len(rows) == 1 and not rows[0]["ok"] and "install.py" in rows[0]["fix"]
    assert install(clone, script=clone / DEST / "scripts/install.py").returncode == 0
    assert json.loads(install(clone, "--doctor").stdout)[0]["ok"]


def test_a_project_that_owns_the_source_uses_its_tracked_hook(repo):
    source = repo / "skills/commit-checks"
    shutil.copytree(UNIT, source)
    result = install(repo, script=source / "scripts/install.py")
    assert result.returncode == 0, result.stderr
    assert git(repo, "config", "--local", "--get", "core.hooksPath") == "skills/commit-checks/hooks"
    assert not (repo / DEST).exists()


def test_nested_project_dispatches_to_its_synced_unit(repo):
    project = repo / "tools" / "nested project"
    unit = project / "automation" / "commit checks"
    shutil.copytree(UNIT, unit)
    (project / ".devtools.toml").write_text(
        '[[sync]]\nsource="skills/commit-checks"\ndest="automation/commit checks"\n')
    installer = unit / "scripts/install.py"
    rows = json.loads(install(project, "--doctor", script=installer).stdout)
    assert not rows[0]["ok"]
    argv = shlex.split(rows[0]["fix"])
    subprocess.run([sys.executable, *argv[1:]], cwd=repo, check=True)
    assert git(repo, "config", "--local", "--get", "core.hooksPath") == str(unit.relative_to(repo) / "hooks")
    (unit / "scripts/check.py").write_text(
        "import json, sys\nfrom pathlib import Path\n"
        "Path('dispatch.json').write_text(json.dumps(sys.argv[1:]))\n")
    git(repo, "hook", "run", "pre-commit")
    assert json.loads((repo / "dispatch.json").read_text()) == ["--root", str(project.resolve()), "--staged"]


@pytest.mark.parametrize("custom", [False, True])
def test_existing_hooks_are_left_in_place_with_a_manual_command(repo, custom):
    directory = repo / ".git/hooks"
    if custom:
        directory = repo / "hooks with spaces"
        directory.mkdir()
        git(repo, "config", "--local", "core.hooksPath", directory.name)
    hook = directory / "post-commit"
    hook.write_text("#!/bin/sh\nexit 0\n")
    hook.chmod(0o755)
    config = (repo / ".git/config").read_bytes()
    result = install(repo)
    assert result.returncode == 1, result.stderr
    assert "check.py" in result.stdout and "--staged" in result.stdout
    assert (repo / ".git/config").read_bytes() == config and not (repo / DEST).exists()
    assert hook.read_text() == "#!/bin/sh\nexit 0\n"


def test_sync_coexists_with_existing_hooks_and_doctor_recognises_the_manual_line(repo):
    unit = repo / DEST
    shutil.copytree(UNIT, unit)
    post = repo / ".git/hooks/post-checkout"
    post.write_text("#!/bin/sh\nexit 0\n")
    post.chmod(0o755)
    before = (repo / ".git/config").read_bytes()
    result = install(repo)
    assert result.returncode == 1
    line = result.stdout.splitlines()[-1]
    assert line.endswith("|| exit $?")
    assert install(repo, "--after-sync").returncode == 0
    doctor = json.loads(install(repo, "--doctor").stdout)[0]
    assert not doctor["ok"] and line in doctor["fix"]
    manual = post.with_name("pre-commit")
    manual.write_text("#!/bin/sh\n" + line + "\n")
    manual.chmod(0o755)
    doctor = json.loads(install(repo, "--doctor").stdout)[0]
    assert doctor["ok"] and "invocation" in doctor["detail"]
    assert install(repo, "--after-sync").returncode == install(repo).returncode == 0
    assert manual.read_text() == "#!/bin/sh\n" + line + "\n"
    assert (repo / ".git/config").read_bytes() == before
    (repo / ".devtools/commit-checks.settings.json").write_text(json.dumps(
        {"commands": {"manual dispatch": [sys.executable, "-c", "raise SystemExit(1)"]}}))
    git(repo, "add", ".")
    gate = subprocess.run(["git", "hook", "run", "pre-commit"], cwd=repo, capture_output=True, text=True)
    assert gate.returncode == 1 and "manual dispatch exited 1" in gate.stderr + gate.stdout


def test_plugin_install_delivers_the_component_and_phase_equipment(repo, tmp_path):
    plugin = tmp_path / "cache" / "dvtp"
    shutil.copytree(ROOT / "plugins/dvtp", plugin)
    shutil.copyfile(UNIT / "scripts/install.py", plugin / "skills/commit-checks/scripts/install.py")
    script = plugin / "skills/commit-checks/scripts/install.py"
    result = install(repo, script=script)
    assert result.returncode == 0, result.stderr
    package = repo / DEST / "plugin"
    for name in (".claude-plugin/plugin.json", "skills/components/scripts/components_index.py",
                 "skills/components/references/search-rules.json", "skills/process-phase/scripts/phase_tool.py"):
        assert (package / name).read_bytes() == (plugin / name).read_bytes()
    assert install(repo, script=script).returncode == 0

    custom = tmp_path / "existing"
    custom.mkdir()
    git(custom, "init", "-qb", "main")
    git(custom, "config", "--local", "core.hooksPath", "mine")
    result = install(custom, script=script)
    assert result.returncode == 1 and "--prepare-manual" in result.stdout and not (custom / DEST).exists()
    prepared = install(custom, "--prepare-manual", script=script)
    assert prepared.returncode == 0 and prepared.stdout.strip() == result.stdout.splitlines()[-1]
    assert (custom / DEST / "plugin/skills/components/scripts/components_index.py").is_file()
    assert git(custom, "config", "--get", "core.hooksPath") == "mine"

    owner = tmp_path / "owner"
    owner.mkdir()
    git(owner, "init", "-qb", "main")
    shutil.copytree(plugin / "skills/commit-checks", owner / "skills/commit-checks")
    assert install(owner, script=script).returncode == 0
    assert git(owner, "config", "--get", "core.hooksPath") == "skills/commit-checks/hooks"
    assert not (owner / "skills/commit-checks/plugin").exists()



def test_old_legacy_manual_invocation_is_replaced_not_appended(repo, tmp_path, monkeypatch):
    prepared = install(repo, "--prepare-manual")
    assert prepared.returncode == 0, prepared.stderr
    hook = repo / ".git/hooks/pre-commit"
    old = "python3 .devtools/commit-checks/scripts/check.py --root . --staged || exit $?"
    hook.write_text("#!/bin/sh\n" + old + "\n")
    hook.chmod(0o755)
    bin_dir = tmp_path / "old-bin"
    bin_dir.mkdir()
    old_python = bin_dir / "python3"
    old_python.write_text("#!/bin/sh\nexit 2\n")
    old_python.chmod(0o755)
    monkeypatch.setenv("PATH", os.pathsep.join([str(bin_dir), os.environ["PATH"]]))
    result = install(repo, "--doctor")
    row = json.loads(result.stdout)[0]
    assert not row["ok"] and "replace" in row["fix"].lower()
    assert "dvt-python" in row["fix"] and old in hook.read_text()


def test_phase_readiness_names_missing_and_managed_hooks(repo):
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "--allow-empty", "-qm", "baseline")
    args = ("--phase-readiness", "--target", "HEAD")
    config = repo / ".git/config"
    initial = config.read_bytes()
    missing = install(repo, *args)
    assert missing.returncode == 1, missing.stderr
    report = json.loads(missing.stdout)
    assert report["hook"]["state"] == "missing"
    assert "install.py" in report["hook"]["fix"]
    assert report["reachability"]["state"] == "not_enabled"
    assert config.read_bytes() == initial
    assert install(repo, "--phase-readiness", "--target", "not-a-target").returncode == 2
    assert install(repo).returncode == 0
    after_install = config.read_bytes()
    ready = install(repo, *args)
    assert ready.returncode == 0, ready.stdout + ready.stderr
    report = json.loads(ready.stdout)
    assert report["hook"]["state"] == "managed"
    assert report["checks"]["project_rules"]["configured"] is False
    assert config.read_bytes() == after_install


def test_phase_readiness_recognizes_decline_and_manual_hook(repo):
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "--allow-empty", "-qm", "baseline")
    hook = repo / ".git/hooks/pre-commit"
    hook.write_text("#!/bin/sh\n")
    hook.chmod(0o755)
    preparation = install(repo, "--prepare-manual")
    assert preparation.returncode == 0, preparation.stderr
    hook.write_text("#!/bin/sh\n" + preparation.stdout.splitlines()[-1] + "\n")
    pref = repo / ".devtools/reach-upgrade.json"
    pref.write_text('{"declined":true}')
    result = install(repo, "--phase-readiness", "--target", "HEAD")
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads(result.stdout)
    assert report["hook"]["state"] == "manual"
    assert report["reachability"]["state"] == "declined"



def test_phase_readiness_preserves_an_enabled_base_and_reports_a_broken_policy(repo):
    git(repo, "config", "user.name", "Fixture")
    git(repo, "config", "user.email", "fixture@example.invalid")
    git(repo, "commit", "--allow-empty", "-qm", "baseline")
    git(repo, "branch", "before-policy")
    assert install(repo).returncode == 0
    policy = repo / ".devtools/reachability.json"
    policy.write_text('{"version":1}')
    git(repo, "add", str(policy))
    git(repo, "commit", "--no-verify", "-qm", "enable")
    git(repo, "branch", "enabled")
    policy.unlink()
    git(repo, "commit", "--no-verify", "-qam", "remove at head")
    report = install(repo, "--phase-readiness", "--target", "enabled")
    assert report.returncode == 0 and json.loads(report.stdout)["reachability"]["state"] == "enabled"
    policy.write_text("{broken")
    report = install(repo, "--phase-readiness", "--target", "before-policy")
    assert report.returncode == 2 and "commit checks:" in report.stderr


def test_phase_readiness_preserves_a_working_older_managed_hook(repo, tmp_path, monkeypatch):
    plugin = ROOT / "plugins/dvtp/skills/commit-checks/scripts/install.py"
    assert install(repo, script=plugin).returncode == 0
    hook = repo / DEST / "hooks/pre-commit"
    hook.write_text('''#!/usr/bin/env python3
"""Run the delivered checker in the project whose hook Git selected."""
import os
from pathlib import Path
import sys

unit = Path(__file__).resolve().parents[1]
project = next((p for p in unit.parents if (p / ".devtools.toml").is_file() or (p / ".git").exists()), Path.cwd())
if unit.parent.name == ".devtools":
    project = unit.parent.parent
os.execv(sys.executable, [sys.executable, unit / "scripts/check.py", "--root", project, "--staged"])
''')
    python_bin = tmp_path / "fixture-bin"
    python_bin.mkdir()
    (python_bin / "python3").symlink_to(sys.executable)
    monkeypatch.setenv("PATH", os.pathsep.join([str(python_bin), os.environ["PATH"]]))
    result = install(repo, "--phase-readiness", "--target", "main", script=plugin)
    assert result.returncode == 0, result.stdout + result.stderr
    assert json.loads(result.stdout)["hook"]["state"] == "managed"
    assert git(repo, "hook", "run", "pre-commit") == ""
    (python_bin / "python3").unlink()
    old_python = python_bin / "python3"
    old_python.write_text("#!/bin/sh\nexit 2\n")
    old_python.chmod(0o755)
    result = install(repo, "--phase-readiness", "--target", "main", script=plugin)
    assert result.returncode == 1, result.stdout + result.stderr
    hook_report = json.loads(result.stdout)["hook"]
    assert hook_report["state"] == "outdated" and "reach_upgrade.py inspect" in hook_report["fix"]
