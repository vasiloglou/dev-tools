"""Measure full status with the built phase plugin in a disposable Git repository.

Run with the pinned GND on PATH and pytest installed (the project fixture is shared
with the public command tests). --timing-only skips printing the initial transition demo.
"""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile
import time

src = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(src / "tests"))
from test_phase_branches import Project, git

args = argparse.ArgumentParser()
args.add_argument("--tool", type=Path, default=src / "plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py")
args.add_argument("--timing-only", action="store_true")
options = args.parse_args()
with tempfile.TemporaryDirectory() as tmp:
    p = Project(Path(tmp), tool=options.tool.resolve())
    p.branch("topic/reader", "src/reader.py")
    def phase(*args, code=0):
        command = [sys.executable, p.tool, "--root", p.root, *args]
        print("$ phase_tool.py " + " ".join(args), flush=True)
        done = subprocess.run(command, cwd=p.root, capture_output=True, text=True)
        print(done.stdout, end="")
        print(done.stderr, end="", file=sys.stderr)
        print(f"[exit {done.returncode}]", flush=True)
        assert done.returncode == code
    if not options.timing_only:
        phase("status", "--phase", "01")
        phase("advance", "--to", "context_approved", code=1)
        phase("branch", "--register", "topic/reader", "--phase", "01")
        phase("advance", "--to", "context_approved")
    # Unique tips and unique unrelated file changes, all cut from the same real base.
    base = git(p.repo, "rev-parse", "main")
    chunks = []
    for i in range(200):
        chunks.append(f"commit refs/heads/extra/{i:03d}\ncommitter Fixture <fixture@invalid> 1000000000 +0000\n"
                      f"data 4\nwork\nfrom {base}\nM 100644 inline other/{i:03d}.txt\ndata 1\nx\n\n")
    subprocess.run(["git", "fast-import", "--quiet"], cwd=p.repo, input="".join(chunks), text=True, check=True)
    names = git(p.repo, "for-each-ref", "--format=%(objectname)", "refs/heads/").splitlines()
    start = time.monotonic()
    data = p.command("status", "--phase", "01")["data"]
    duration = time.monotonic() - start
    assert data["phase_branches"] == [{"branch": "topic/reader", "registered": not options.timing_only}]
    assert len(names) == len(set(names)) == 202
    print(f"status --phase 01: {len(names)} local heads at {len(set(names))} distinct tips, real GND, {duration:.3f} s, exit 0")
    if duration >= 5:
        raise SystemExit("P5.5 requires status to finish in under five seconds")
