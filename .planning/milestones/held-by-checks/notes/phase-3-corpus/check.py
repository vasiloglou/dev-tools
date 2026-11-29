"""Public CLI acceptance controls for the search receipt and the opt-out brief."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "devtools/build_plugins.py").is_file())
SCRIPT = ROOT / "plugins/dvt-milestone/skills/components/scripts/components_index.py"


def check():
    with tempfile.TemporaryDirectory() as temp:
        repo = Path(temp)
        def run(*cmd):
            return subprocess.run(cmd, cwd=repo, text=True, capture_output=True)

        def index(*args):
            return run(sys.executable, str(SCRIPT), *args)

        for args in (("init", "-qb", "main"), ("config", "user.name", "Fixture"),
                     ("config", "user.email", "fixture@example.invalid")):
            run("git", *args).check_returncode()
        (repo / "src").mkdir()
        (repo / "src/reader.py").write_text("def load_data():\n    return 1\n")
        index("init").check_returncode()
        run("git", "add", ".").check_returncode()
        run("git", "commit", "-qm", "base").check_returncode()
        home = repo / "docs/components/receipts"
        assert index("search", "reader").returncode == 0 and not home.exists()
        result = index("search", "--record", "reader")
        assert result.returncode == 0, f"search --record must write one receipt: {result.stderr}"
        receipts = list(home.glob("*.json"))
        assert len(receipts) == 1
        receipt = json.loads(receipts[0].read_bytes())
        assert receipts[0].stem in result.stdout and receipt["query"] == "reader"
        assert receipt["head"] == run("git", "rev-parse", "HEAD").stdout.strip()
        assert "src/reader.py" in receipt["modules"]
        opt_out = index("brief", "--check", "absent.md")
        assert opt_out.returncode == 0 and opt_out.stdout.strip().startswith("skip:")
        settings = repo / ".devtools/components_index.settings.json"
        settings.parent.mkdir(exist_ok=True)
        settings.write_text(json.dumps({"require_search": True}))
        brief = repo / "brief.md"
        brief.write_text("Use the assigned reader.\n")
        rejected = index("brief", "--check", str(brief))
        assert rejected.returncode == 1, (rejected.stdout, rejected.stderr)
        print("search recorded once; ordinary search remained read-only; unbound brief refused")


if __name__ == "__main__":
    check()
