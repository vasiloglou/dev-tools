"""The checked brief wrapper preserves a coder's output and follows the project's index install."""
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
PHASE = ROOT / "skills/phase/process-phase/scripts/phase_tool.py"


def plan_findings(root, searched):
    spec = importlib.util.spec_from_file_location("phase_receipt_lookup", PHASE)
    phase = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(phase)
    plan = f"## Reuse\n- searched: {searched}\n- external: none\n- new_component: reader\n"
    return [row["message"] for row in phase.check_plan_reuse(root, plan, "plan.md")]


@pytest.mark.parametrize(("destination", "has_sync_receipt"), [
    ("tools/catalog/components_index.py", True),
    (".claude/skills/components/scripts/components_index.py", False),
])
def test_synced_plan_finds_relocated_index_settings(tmp_path, destination, has_sync_receipt):
    config = tmp_path / Path(destination).with_suffix(".settings.json")
    config.parent.mkdir(parents=True)
    config.write_text(json.dumps({"require_search": True, "docs_dir": "catalog"}))
    if has_sync_receipt:
        (tmp_path / ".devtools-receipt.json").write_text(json.dumps({"files": {
            destination: {"origin": "skills/components/scripts/components_index.py"}
        }}))
    assert any("missing search receipt: example" in msg for msg in plan_findings(tmp_path, "example"))
    index = tmp_path / "catalog/receipts"
    index.mkdir(parents=True)
    (index / "example.json").write_text(json.dumps({"id": "example", "version": 1}))
    assert plan_findings(tmp_path, "example") == []


def test_a_separator_is_not_a_search_receipt(tmp_path):
    config = tmp_path / "scripts/components_index.settings.json"
    config.parent.mkdir()
    config.write_text(json.dumps({"require_search": True}))
    assert any("receipt" in msg for msg in plan_findings(tmp_path, ", ,"))


@pytest.mark.parametrize("command", ["decision", "brief"])
def test_writers_use_project_relative_file_names(tmp_path, command):
    cli = ROOT / "skills/components/scripts/components_index.py"
    index = tmp_path / "docs/components"
    (index / "receipts").mkdir(parents=True)
    (index / "receipts/example.json").write_text("{}")
    brief = tmp_path / "brief.md"
    args = (["decision", "--receipt", "example", "--action", "new", "--reason", "New reader"]
            if command == "decision" else ["brief", "--write", brief, "--decision", "reader"])
    def write(path):
        return subprocess.run([sys.executable, cli, "--root", tmp_path, *args, "--file", path],
                              capture_output=True, text=True)

    accepted = write("./src/read.py")
    assert accepted.returncode == 0, accepted.stderr
    if command == "decision":
        stored = json.loads(next((index / "decisions").glob("*.json")).read_bytes())
    else:
        stored = json.loads(brief.read_text().split(": ", 1)[1].split(" -->", 1)[0])
    assert stored["files"] == ["src/read.py"]
    for name in [tmp_path.parent / "other.py", "../other.py"]:
        refused = write(name)
        assert refused.returncode != 0 and "project-relative" in refused.stderr


@pytest.mark.parametrize("required", [False, True])
def test_checked_coder_stdout_is_one_json_document(tmp_path, required):
    if required and not shutil.which("gnd"):
        pytest.skip("requires GND")
    plugin = tmp_path / "installed"
    (plugin / ".claude-plugin").mkdir(parents=True)
    (plugin / ".claude-plugin/plugin.json").write_text("{}")
    shutil.copytree(ROOT / "skills/components", plugin / "skills/components")
    cli = plugin / "skills/components/scripts/components_index.py"
    repo = tmp_path / "repo"
    repo.mkdir()

    def run(*argv):
        return subprocess.run(argv, cwd=repo, text=True, capture_output=True, check=True)

    run("git", "init", "-qb", "main")
    run("git", "-c", "user.name=test", "-c", "user.email=test@example.invalid",
        "commit", "--allow-empty", "-qm", "base")
    (repo / ".devtools").mkdir()
    (repo / ".devtools/components_index.settings.json").write_text(json.dumps({"require_search": required}))
    run(sys.executable, cli, "init")
    brief = repo / "brief.md"
    brief.write_text("Read the fixture.\n")
    if required:
        receipt = run(sys.executable, cli, "search", "--record", "reader").stdout.split("receipt: ")[1].strip()
        decision = run(sys.executable, cli, "decision", "--receipt", receipt, "--action", "new",
                       "--reason", "The file is new.", "--file", "src/read.py").stdout.split("decision: ")[1].strip()
        run(sys.executable, cli, "brief", "--write", brief, "--decision", decision, "--file", "src/read.py")
        # An unrelated draft override belongs to the changed gate, outside this brief.
        override = repo / "docs/components/overrides/other.json"
        override.parent.mkdir(exist_ok=True)
        override.write_text(json.dumps({"version": 1, "files": ["src/other.py"], "reason": ""}))
    result = run(sys.executable, cli, "brief", "--check", brief, "--run",
                 sys.executable, "-c", "import json; print(json.dumps({'session_id': 'demo'}))")
    assert json.loads(result.stdout) == {"session_id": "demo"}
    assert ("brief sha256:" if required else "skip:") in result.stderr
