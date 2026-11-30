"""Apply the shipped config in a new project, then attempt a real unassigned module commit."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile


def check(source, example):
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        def run(*args, check=True):
            return subprocess.run(args, cwd=root, capture_output=True, text=True, check=check)
        run("git", "init", "-qb", "main")
        run("git", "config", "user.name", "Hook Fixture")
        run("git", "config", "user.email", "fixture@example.invalid")
        (root / "src/myapp").mkdir(parents=True)
        (root / ".devtools.toml").write_bytes((source / "examples" / example).read_bytes())
        run("git", "add", ".devtools.toml")
        run("git", "commit", "-qm", "seed fixture")
        run(sys.executable, str(source / "devtools/sync.py"), "apply", "--project", str(root))
        run("git", "add", "-A")
        run("git", "commit", "-qm", "install the delivered equipment")
        name = "src/myapp/unassigned.py"
        (root / name).write_text("def read():\n    return 1\n")
        run("git", "add", name)
        before = run("git", "rev-parse", "HEAD").stdout
        attempted = run("git", "commit", "-m", "attempt unassigned module", check=False)
        output = attempted.stdout + attempted.stderr
        assert attempted.returncode == 1 and f"no component: {name}" in output, (
            f"{example}: git commit exited {attempted.returncode}\n{output}")
        assert run("git", "rev-parse", "HEAD").stdout == before
        with (root / "docs/components/COMPONENTS.md").open("a") as catalog:
            catalog.write(f"\n### sample.reader\n- does: Read input.\n- verbs: read input\n"
                          f"- status: canonical\n- modules: {name}\n")
        run(sys.executable, "scripts/components_index.py", "write")
        run("git", "add", "docs/components")
        run("git", "commit", "-qm", "assign the reader")
        assert run("git", "rev-parse", "HEAD").stdout != before
        print(f"{example}: hook reported no component for {name}, preserved HEAD, then accepted the assignment")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path.cwd())
    opts = parser.parse_args()
    for example in ("phase-project.devtools.toml", "milestone-project.devtools.toml"):
        check(opts.source.resolve(), example)
