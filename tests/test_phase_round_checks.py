"""A real supervisor round reads the working tree and leaves the index alone."""
import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from test_tools import INDEX, ROOT, RULES, catalog, commit, entry, layered, new_project, phase, tool


GATE = ".claude/skills/process-phase/scripts/codex_gate.py"


def round_check(root, *options, gate=GATE):
    return tool(root, "--allow", "*", "--max-added", "10000", *options, script=gate)


def index_bytes(root):
    return (root / ".git/index").read_bytes()


def test_untracked_round_refuses_then_accepts_the_repaired_component_map(tmp_path):
    root = new_project(tmp_path)
    assert phase(root, "setup")[0] == 0
    assert phase(root, "init", "--phase", "1")[0] == 0
    commit(root)
    base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    source = root / "src/widget/new.py"
    source.write_text("def collect():\n    return 1\n")
    original = index_bytes(root)
    code, out = round_check(root, "--base", base)
    assert code == 1 and "no component: src/widget/new.py" in out, out
    assert index_bytes(root) == original and source.read_text() == "def collect():\n    return 1\n"
    log = next((root / ".planning/phases").glob("01-*/01-EVIDENCE/round-checks.log"))
    first = log.read_text().splitlines()
    assert len(first) == 1 and "exited 1" in first[0] and base in first[0]
    catalog(root, entry("sample.collect", "Collect data", "src/widget/new.py"))
    original = index_bytes(root)
    code, out = round_check(root, "--base", base)
    assert code == 0, out
    assert index_bytes(root) == original
    assert "exited 0" in log.read_text().splitlines()[1] and len(log.read_text().splitlines()) == 2


def test_private_scope_measurement_and_supervisor_acceptance_on_the_same_round(tmp_path):
    root = new_project(tmp_path)
    assert phase(root, "setup")[0] == 0
    assert phase(root, "init", "--phase", "1")[0] == 0
    commit(root)
    source = root / "src/widget/uncataloged.py"
    source.write_text("count = 1\n")
    evidence = next((root / ".planning/phases").glob("01-*/01-EVIDENCE"))
    log = evidence / "round-checks.log"
    args = ["--allow", "src/widget/uncataloged.py", "--max-added", "1",
            "--ignore", (evidence.relative_to(root) / "*").as_posix()]
    original = index_bytes(root)
    code, measured = tool(root, *args, "--json", script=GATE)
    assert code == 0 and json.loads(measured) == {"files": 1, "added": 1, "violations": []}
    assert not log.exists() and original == index_bytes(root)

    code, accepted = tool(root, *args, script=GATE)
    assert code == 1 and "no component: src/widget/uncataloged.py" in accepted
    recorded = log.read_bytes()
    assert b"components exited 1" in recorded and original == index_bytes(root)
    assert tool(root, *args, "--json", script=GATE) == (0, measured)
    assert log.read_bytes() == recorded and original == index_bytes(root)
    # Private attribution does not need a writable supervisor log or discover its destination.
    retained = log.rename(log.with_suffix(".saved"))
    log.symlink_to(retained.name)
    assert tool(root, *args, "--json", script=GATE) == (0, measured)
    assert retained.read_bytes() == recorded and original == index_bytes(root)


def test_plain_git_checkout_keeps_round_output_without_a_phase_or_catalog(tmp_path):
    subprocess.run(["git", "init", "-qb", "main"], cwd=tmp_path, check=True)
    (tmp_path / "package.py").write_text("count = 1\n")
    commit(tmp_path)
    (tmp_path / "new.py").write_text("count = 2\n")
    gate = ROOT / "skills/phase/process-phase/scripts/codex_gate.py"
    code, out = round_check(tmp_path, gate=gate)
    assert (code, out.strip()) == (0, "ok 1 files, 1 added")
    assert not (tmp_path / ".planning").exists()


def test_relocated_sync_rules_skip_and_required_search_unavailable(tmp_path):
    root = new_project(tmp_path)
    assert phase(root, "setup")[0] == 0
    assert phase(root, "init", "--phase", "1")[0] == 0
    dest = root / "tools/index/components_index.py"
    dest.parent.mkdir(parents=True)
    (root / INDEX).rename(dest)
    old_settings = root / Path(INDEX).with_suffix(".settings.json")
    settings = json.loads(old_settings.read_text())
    settings.update(docs_dir="maps/components", script_path="tools/index/components_index.py")
    old_settings.unlink()
    config = dest.with_suffix(".settings.json")
    config.write_text(json.dumps(settings))
    (root / "maps").mkdir()
    (root / "docs/components").rename(root / "maps/components")
    receipt = root / ".devtools-receipt.json"
    data = json.loads(receipt.read_text())
    data["files"]["tools/index/components_index.py"] = data["files"].pop(INDEX)
    receipt.write_text(json.dumps(data))
    assert tool(root, "write", script=str(dest))[0] == 0
    rules_settings = (root / RULES).with_suffix(".settings.json")
    rules_settings.write_text(json.dumps({"index_script": "tools/index/components_index.py",
                                         "gnd_command": "missing-round-fixture-gnd"}))
    assert tool(root, "init", script=RULES)[0] == 0
    commit(root)
    code, out = round_check(root)
    assert code == 0 and "project rules exited 0 (skip: gnd not found" in out, out
    settings["require_search"] = True
    config.write_text(json.dumps(settings))
    (root / "src/widget/new.py").write_text("result = 1\n")
    code, out = round_check(root)
    assert code == 2 and "components and required search exited 2" in out, out
    log = next((root / ".planning/phases").glob("01-*/01-EVIDENCE/round-checks.log"))
    assert "project rules exited 0 (skip:" in log.read_text().splitlines()[0]
    assert "required search exited 2" in log.read_text().splitlines()[1]


@pytest.mark.parametrize("missing", ["docs/components/COMPONENTS.md", INDEX])
def test_removing_a_committed_catalog_or_its_installed_tool_does_not_skip_the_check(tmp_path, missing):
    root = new_project(tmp_path)
    assert phase(root, "setup")[0] == 0
    assert phase(root, "init", "--phase", "1")[0] == 0
    commit(root)
    (root / missing).unlink()
    code, out = round_check(root)
    assert code and "components exited" in out and missing in out, out


def test_plugin_checks_custom_catalog_from_its_worktree_settings(tmp_path):
    root = new_project(tmp_path)
    assert phase(root, "setup")[0] == 0
    assert phase(root, "init", "--phase", "1")[0] == 0
    plugin = tmp_path / "plugin"
    (plugin / ".claude-plugin").mkdir(parents=True)
    (plugin / ".claude-plugin/plugin.json").write_text("{}")
    shutil.copytree(ROOT / "skills/phase/process-phase", plugin / "skills/process-phase")
    shutil.copytree(ROOT / "skills/components", plugin / "skills/components")
    (root / ".devtools").mkdir(exist_ok=True)
    (root / ".devtools/components_index.settings.json").write_text(json.dumps({"docs_dir": "inventory"}))
    (root / "docs/components").rename(root / "inventory")
    idx = plugin / "skills/components/scripts/components_index.py"
    assert tool(root, "write", script=str(idx))[0] == 0
    commit(root)
    source = root / "src/untracked.py"
    source.write_text("count = 1\n")
    code, out = round_check(root, gate=plugin / "skills/process-phase/scripts/codex_gate.py")
    assert code == 1 and "no component: src/untracked.py" in out and "inventory/COMPONENTS.md" in out, out
    log = next((root / ".planning/phases").glob("01-*/01-EVIDENCE/round-checks.log"))
    log.unlink()
    log.symlink_to(source)
    code, out = round_check(root, gate=plugin / "skills/process-phase/scripts/codex_gate.py")
    assert code == 2 and "round check log" in out and source.read_text() == "count = 1\n"


@pytest.mark.skipif(not shutil.which("gnd"), reason="exercises the installed project rule judge")
def test_round_reports_a_real_project_rule_on_an_unstaged_edit(tmp_path, monkeypatch):
    root = new_project(tmp_path)
    assert phase(root, "setup")[0] == 0
    assert phase(root, "init", "--phase", "1")[0] == 0
    layered(root, cli_imports_sizes=False)
    commit(root)
    module = root / "src/widget/cli.py"
    with module.open("a") as stream:
        stream.write("from widget import sizes\n")
    assert tool(root, "write", script=INDEX)[0] == 0
    # Every Git diff in the round sees a stat-only change alongside the real edit.
    # Its default automatic refresh would update the index even with optional locks off.
    unchanged = root / "src/widget/__init__.py"
    metadata = unchanged.stat()
    os.utime(unchanged, ns=(metadata.st_atime_ns, metadata.st_mtime_ns + 4_000_000_000))
    monkeypatch.setenv("GIT_CONFIG_COUNT", "1")
    monkeypatch.setenv("GIT_CONFIG_KEY_0", "diff.autoRefreshIndex")
    monkeypatch.setenv("GIT_CONFIG_VALUE_0", "true")
    original = index_bytes(root)
    code, out = round_check(root)
    assert code == 1 and "project rules exited 1" in out and "cli" in out, out
    assert index_bytes(root) == original


def test_synced_nested_phase_logs_in_project_and_checks_repo_relative_scope(tmp_path):
    template = new_project(tmp_path)
    assert phase(template, "setup")[0] == 0
    assert phase(template, "init", "--phase", "1")[0] == 0
    repo = tmp_path / "mono"
    project = repo / "module"
    shutil.copytree(template, project, ignore=shutil.ignore_patterns(".git"))
    subprocess.run(["git", "init", "-qb", "main"], cwd=repo, check=True)
    commit(repo)
    (project / "src/widget/local.py").write_text("value = 1\n")
    code, out = tool(project, "--allow", "module/src/widget/*", "--max-added", "1", script=GATE)
    assert code == 1 and "no component: src/widget/local.py" in out and "outside allowlist" not in out, out
    assert next((project / ".planning/phases").glob("01-*/01-EVIDENCE/round-checks.log")).is_file()
    assert not (repo / ".planning").exists()
