"""Verify the Python safety compatibility allowlist refuses altered prior bytes."""
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path.cwd()


def git(repo, *args):
    result = subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True)
    return result.stdout.strip()


with tempfile.TemporaryDirectory(prefix="python-safety-upgrade-refusal-") as directory:
    parent = Path(directory)
    previous = parent / "release"
    git(ROOT, "clone", "-q", "--shared", "--branch", "plugins-v0.1.53", str(ROOT), str(previous))
    repo = parent / "project"
    repo.mkdir()
    git(repo, "init", "-q")
    (repo / "src/demo").mkdir(parents=True)
    (repo / "src/demo/cli.py").write_text("def main(): pass\n")
    (repo / "pyproject.toml").write_text('[project.scripts]\ndemo = "demo.cli:main"\n')
    installer = previous / "plugins/dvt-milestone/skills/commit-checks/scripts/install.py"
    subprocess.run([sys.executable, installer, "--root", repo, "--prepare-manual"],
                   check=True, capture_output=True, timeout=30)
    installed = repo / ".devtools/commit-checks/scripts/check.py"
    altered = installed.read_bytes() + b"\n"
    installed.write_bytes(altered)
    git(repo, "add", ".")
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "fixture")
    base = git(repo, "rev-parse", "HEAD")
    upgrade = ROOT / "plugins/dvtm/skills/commit-checks/scripts/reach_upgrade.py"
    done = subprocess.run([sys.executable, "-I", upgrade, "enable", "--target", base, "--root",
                           "demo", "--project", repo], capture_output=True, text=True, timeout=60)
    expected = ".devtools/commit-checks/scripts/check.py differs from release"
    assert done.returncode == 2 and expected in done.stderr, (done.returncode, done.stdout, done.stderr)
    assert installed.read_bytes() == altered
    assert git(repo, "rev-parse", "HEAD") == base
    assert not (repo / ".devtools/reachability.json").exists()
    print("One-byte change to a supported installed checker: exit 2, local bytes and Git head preserved.")
