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
