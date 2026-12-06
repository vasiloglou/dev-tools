"""Emit the complete first-adoption witness from a deterministic, disposable Git project."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[4]
program = root/"plugins/dvt-milestone/skills/commit-checks/scripts/reach_upgrade.py"
env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
           GIT_AUTHOR_DATE="2026-12-06T00:00:00Z", GIT_COMMITTER_DATE="2026-12-06T00:00:00Z",
           GIT_AUTHOR_NAME="Fixture", GIT_AUTHOR_EMAIL="fixture@example.invalid",
           GIT_COMMITTER_NAME="Fixture", GIT_COMMITTER_EMAIL="fixture@example.invalid")

with tempfile.TemporaryDirectory() as tmp:
    project = Path(tmp)
    def git(*args):
        return subprocess.check_output(["git", "-C", project, *args], text=True, env=env).strip()

    git("init", "-q", "-b", "main", "--object-format=sha1")
    source = project/"src/demo/cli.py"
    source.parent.mkdir(parents=True)
    source.write_text("def main():\n    return 0\n")
    (project/"pyproject.toml").write_text('[project.scripts]\ndemo = "demo.cli:main"\n')
    git("add", ".")
    git("commit", "-qm", "base")
    base = git("rev-parse", "HEAD")
    source.write_text("def main():\n    total = 0\n" + "    total += 1\n"*30 + "    return total\n")
    subprocess.run([sys.executable,"-I",program,"enable","--project",project,"--target",base,
                    "--root","demo","--include-path","src/demo/cli.py"], env=env, check=True)
