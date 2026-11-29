"""Check the writer and receiving CLI on an ordinary file with a space and percent."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = next(parent for parent in HERE.parents if (parent / "devtools/build_plugins.py").is_file())
SCRIPT = ROOT / "skills/dev-handoff/scripts/handoff.py"


def run(root, *args):
    return subprocess.run(args, cwd=root, text=True, capture_output=True, check=True).stdout


def main():
    expected = json.loads((HERE / "inventory.json").read_bytes())
    cases = json.loads((HERE / "cases.json").read_bytes())
    with tempfile.TemporaryDirectory() as name:
        scratch = Path(name)
        source = scratch / "source"
        source.mkdir()
        run(source, "git", "init", "-qb", "main")
        run(source, "git", "config", "user.email", "fixture@example.invalid")
        run(source, "git", "config", "user.name", "Fixture")
        (source / ".gitignore").write_text("*.dat\n")
        run(source, "git", "add", ".gitignore")
        run(source, "git", "commit", "-qm", "base")
        run(source, "git", "switch", "-qc", "topic")
        (source / "report %.dat").write_bytes(b"four")
        run(source, sys.executable, SCRIPT, "write", "--machine", "same", "--base", "main")
        note = source / ".planning/handoffs/topic.md"
        note.write_text(note.read_text().replace("_TODO: fill before handing off._", "Check the report."))
        inventory = note.with_suffix(".inventory.json")
        assert inventory.is_file(), "write must create topic.inventory.json"
        assert json.loads(inventory.read_bytes()) == expected
        run(source, "git", "add", ".planning")
        run(source, "git", "commit", "-qm", "hand-off")
        receiver = scratch / "receiver"
        run(scratch, "git", "clone", "-q", str(source), str(receiver))
        for index in (0, 1, 3):
            if index == 1:
                (receiver / "report %.dat").write_bytes(b"four")
            if index == 3:
                (receiver / inventory.relative_to(source)).unlink()
            report = json.loads(run(receiver, sys.executable, SCRIPT, "takeover", "--json"))
            for key in ("missing_ignored", "missing_keys", "unlisted_ignored", "ready"):
                assert report[key] == cases[index][key], (cases[index]["case"], key, report[key])
    print("writer and receiver match the corpus")


if __name__ == "__main__":
    main()
