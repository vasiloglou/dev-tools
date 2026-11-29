"""Register an already existing branch through the public phase command."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def check(tool):
    with tempfile.TemporaryDirectory() as scratch:
        root = Path(scratch)

        def git(*argv):
            return subprocess.check_output(["git", *argv], cwd=root, text=True).strip()

        git("init", "-qb", "main")
        phase = root / ".planning/phases/05-round"
        phase.mkdir(parents=True)
        state = root / ".planning/STATE.md"
        state.write_text("---\ncurrent_phase: 05\nphase_status: not_started\n"
                         "base_branch: main\nphase_branch: main\n---\n")
        git("add", ".")
        git("-c", "user.name=Phase fixture", "-c", "user.email=phase@example.invalid", "commit", "-qm", "Fixture")
        git("branch", "topic/round")
        command = [sys.executable, str(tool), "--root", str(root), "--format", "json",
                   "branch", "--register", "topic/round", "--phase", "05"]
        result = subprocess.run(command, cwd=root, capture_output=True, text=True)
        assert result.returncode == 0, result.stderr or result.stdout
        assert json.loads(result.stdout)["ok"]
        assert "topic/round" in state.read_text() and git("branch", "--show-current") == "main"
        persisted = state.read_bytes()
        result = subprocess.run(command, cwd=root, capture_output=True, text=True)
        assert result.returncode == 0 and state.read_bytes() == persisted
        print("registered an existing phase branch twice; registration was idempotent and the checkout stayed on main")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool", type=Path, default=Path("plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py"))
    check(parser.parse_args().tool.resolve())
