"""Register one trial through the installed phase tool, without launching paid work."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def check(tool):
    with tempfile.TemporaryDirectory() as scratch:
        root = Path(scratch)
        def run(*args):
            return subprocess.run(args, cwd=root, capture_output=True, text=True)
        def git(*args):
            result = run("git", *args)
            result.check_returncode()
            return result.stdout
        git("init", "-qb", "main")
        git("config", "user.name", "Trial fixture")
        git("config", "user.email", "fixture@example.invalid")
        phase = root / ".planning/phases/04-local"
        phase.mkdir(parents=True)
        (phase / "04-CONTEXT.md").write_text("---\nphase: '04'\ntrial_home: .planning/phases/04-local/trials\n---\n")
        (root / ".planning/ROADMAP.md").write_text("## Phase 4: Local trial\n- **Slug:** local\n")
        git("add", ".")
        git("commit", "-qm", "Phase context")
        branches = git("branch", "--list")
        result = run(sys.executable, tool, "--root", root, "--format", "json", "trial", "--new",
                     "--phase", "04", "--question", "Does the local fixture open?", "--asset", "fixture.txt",
                     "--rerun", "python -V")
        assert result.returncode == 0, result.stderr or result.stdout
        trial = json.loads(result.stdout)["data"]["id"]
        home = phase / "trials"
        assert (home / trial).is_dir(), trial
        assert git("branch", "--list") == branches and git("branch", "--show-current").strip() == "main"
        if shutil.which("gnd"):
            validate = run("gnd", "exp", "validate", home / trial)
            assert validate.returncode == 0, validate.stderr or validate.stdout
        print("registered one local trial under its declared home; branch list and checkout preserved")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool", type=Path, default=Path.cwd() / "plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py")
    check(parser.parse_args().tool.resolve())
