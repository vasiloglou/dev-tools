"""Isolation of search observations and settings in Git's staged and historical trees."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]


def git(repo, *args):
    return subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True).stdout.strip()


@pytest.fixture
def checkout(tmp_path):
    # Run the authored script at a plugin installation path. The program and the
    # project under test live separately, as they do on a contributor's machine.
    install = tmp_path / "install"
    marker = install / ".claude-plugin/plugin.json"
    marker.parent.mkdir(parents=True)
    marker.write_text("{}")
    script = install / "skills/components/scripts/components_index.py"
    script.parent.mkdir(parents=True)
    shutil.copyfile(ROOT / "skills/components/scripts/components_index.py", script)
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-qb", "main")
    git(repo, "config", "user.name", "Fixture")
    git(repo, "config", "user.email", "fixture@example.invalid")
    config = repo / ".devtools/components_index.settings.json"
    config.parent.mkdir()
    config.write_text(json.dumps({"require_search": True, "growth_lines": 0, "package_dir": "app", "docs_dir": "catalog"}))
    (repo / "app").mkdir()
    (repo / "app/old.py").write_text("a = 0\n")
    (repo / "catalog").mkdir()
    (repo / "catalog/COMPONENTS.md").write_text("### app.tools\n- modules: app/\n- status: canonical\n")
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "base")

    def facts(*view):
        done = subprocess.run([sys.executable, script, "facts", "--search", *view],
                              cwd=repo, capture_output=True, text=True)
        assert done.returncode == 0, done.stderr
        return json.loads(done.stdout)
    return repo, config, facts


@pytest.mark.parametrize("working_settings", [
    '{}', '{"require_search":true,"package_dir":"other","docs_dir":"elsewhere","growth_lines":500}',
    '{"incomplete":',
])
def test_staged_view_uses_only_its_own_settings(checkout, working_settings):
    repo, config, facts = checkout
    (repo / "app/old.py").write_text("a = 0\nb = 1\n")
    git(repo, "add", "app")
    config.write_text(working_settings)
    packet = facts("--staged")
    assert packet["enabled"]
    head = packet["comparisons"][0]["head"]
    assert head["grown"] == head["assigned"] == [{"path": "app/old.py"}]


def test_range_judges_commits_that_enabled_the_requirement(checkout):
    repo, config, facts = checkout
    base = git(repo, "rev-parse", "HEAD")
    (repo / "app/new.py").write_text("value = 0\n")
    git(repo, "add", "app")
    git(repo, "commit", "-qm", "added while enabled")
    watched = git(repo, "rev-parse", "--short=12", "HEAD")
    config.write_text("{}")
    git(repo, "add", str(config))
    git(repo, "commit", "-qm", "later opt-out")
    packet = facts("--range", base + "..HEAD")
    assert packet["enabled"]
    assert [(c["label"], c["head"]["added"]) for c in packet["comparisons"]] == [
        (watched, [{"path": "app/new.py"}])
    ]


def test_a_module_with_no_readable_names_does_not_fail_the_lead_scan(checkout):
    repo, _, facts = checkout
    (repo / "app/unready.py").write_text("a =\n")
    git(repo, "add", "app")
    git(repo, "commit", "-qm", "incomplete fixture")
    (repo / "app/new.py").write_text("def use():\n    pass\n")
    git(repo, "add", "app")
    assert facts("--staged")["comparisons"][0]["head"]["added"] == [{"path": "app/new.py"}]


@pytest.mark.parametrize("enabled", [False, True])
def test_staged_view_before_first_commit(checkout, enabled):
    repo, config, facts = checkout
    git(repo, "checkout", "--orphan", "first")
    config.write_text(json.dumps({"require_search": enabled, "package_dir": "app"}))
    git(repo, "add", str(config))
    packet = facts("--staged")
    assert packet["enabled"] is enabled
    if enabled:
        assert packet["comparisons"][0]["head"]["added"] == [{"path": "app/old.py"}]


def test_staged_growth_with_a_project_root_below_the_checkout(checkout):
    repo, _, _ = checkout
    project = repo / "nested"
    for directory in [".devtools", "app", "catalog"]:
        (project / directory).mkdir(parents=True)
    (project / ".devtools/components_index.settings.json").write_text(
        json.dumps({"package_dir": "app", "growth_lines": 0, "require_search": True})
    )
    module = project / "app/old.py"
    module.write_text("a = 1\n")
    git(repo, "add", "nested")
    git(repo, "commit", "-qm", "nested project")
    module.write_text("a = 1\nb = 2\n")
    git(repo, "add", "nested")
    script = repo.parent / "install/skills/components/scripts/components_index.py"
    packet = subprocess.run([sys.executable, script, "--root", project, "facts", "--search", "--staged"],
                            cwd=repo, capture_output=True, check=True, text=True)
    assert json.loads(packet.stdout)["comparisons"][0]["head"]["grown"] == [{"path": "app/old.py"}]


def test_range_compares_a_merge_with_its_first_parent(checkout):
    repo, _, facts = checkout
    git(repo, "switch", "-qc", "side")
    (repo / "app/side.py").write_text("x = 1\n")
    git(repo, "add", "app")
    git(repo, "commit", "-qm", "side")
    side = git(repo, "rev-parse", "--short=12", "HEAD")
    git(repo, "switch", "-q", "main")
    (repo / "app/main.py").write_text("x = 2\n")
    git(repo, "add", "app")
    git(repo, "commit", "-qm", "main")
    base = git(repo, "rev-parse", "HEAD")
    git(repo, "merge", "-q", "--no-ff", "-m", "join", "side")
    tip = git(repo, "rev-parse", "--short=12", "HEAD")
    assert [(c["label"], c["head"]["added"]) for c in facts("--range", base + "..HEAD")["comparisons"]] == [
        (side, [{"path": "app/side.py"}]), (tip, [{"path": "app/side.py"}])
    ]


@pytest.mark.parametrize("layout,decision", [("plugin", None), ("sync", "DEC-09"), ("plugin", "DEC-0123")])
def test_override_requires_a_real_row_in_the_configured_phase_register(checkout, layout, decision):
    repo, config, _ = checkout
    script = repo.parent / "install/skills/components/scripts/components_index.py"
    if layout == "plugin":
        settings = repo / ".devtools/phase_tool.settings.json"
    else:
        source = repo / "scripts/components_index.py"
        source.parent.mkdir()
        shutil.copyfile(script, source)
        shutil.copyfile(config, source.with_suffix(".settings.json"))
        script = source
        destination = "tools/milestone/phase_tool.py"
        (repo / ".devtools-receipt.json").write_text(json.dumps({"files": {
            destination: {"origin": "skills/phase/process-phase/scripts/phase_tool.py"}
        }}))
        settings = (repo / destination).with_suffix(".settings.json")
    settings.parent.mkdir(parents=True, exist_ok=True)
    settings.write_text(json.dumps({"planning_dir": "planning"}))
    register = repo / "planning/DECISIONS.md"
    register.parent.mkdir()
    register.write_text("| DEC-001 | Accepted |\n| DEC-09 | Two digits |\n| DEC-0123 | Noncanonical |\n| DEC-1234 | Four digits |\n")
    record = repo / "catalog/overrides/temporary.json"
    record.parent.mkdir()
    fields = {"version": 1, "reason": "temporary fixture", "files": ["app/old.py"], "decision": decision}
    record.write_text(json.dumps(fields))
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "relocated register")
    # The worktree can change its settings and repair the record independently.
    settings.write_text("{}")
    record.write_text(json.dumps(dict(fields, decision="DEC-1234")))
    for args in [("--staged",), ("--range", "HEAD~1..HEAD")]:
        done = subprocess.run([sys.executable, script, "facts", "--search", *args], cwd=repo, capture_output=True, text=True)
        assert done.returncode == 1 and "decision id in planning/DECISIONS.md" in done.stderr, done
    # A genuine row is accepted in the working view, with the configured register restored.
    settings.write_text(json.dumps({"planning_dir": "planning"}))
    git(repo, "add", ".")
    # Use the valid comparison base so the invalid previous commit is not judged again.
    done = subprocess.run([sys.executable, script, "facts", "--search", "--base", "HEAD~1"],
                          cwd=repo, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr


@pytest.mark.parametrize("package,extra", [(".", []), ("./app", []), ("unused", ["app/"]), ("unused", ["./app"]),
                                            ("unused", ["absolute"])])
def test_counted_directories_accept_the_same_spellings_as_the_inventory(checkout, package, extra):
    repo, config, facts = checkout
    config.write_text(json.dumps({"package_dir": package, "count_extra_dirs": True, "require_search": True,
                                  "extra_source_dirs": [str(repo / "app") if d == "absolute" else d for d in extra]}))
    (repo / "app/fixtures").mkdir()
    (repo / "app/fixtures/skipped.py").write_text("blank = 0\n")
    (repo / "app/new.py").write_text("value = 42\n")
    git(repo, "add", ".")
    head = facts("--staged")["comparisons"][0]["head"]
    assert head["module"] == [{"path": "app/new.py"}, {"path": "app/old.py"}]
    assert head["added"] == [{"path": "app/new.py"}]


@pytest.mark.parametrize("kind,broken", [
    ("receipts", b"{"), ("receipts", b'{"version":1,"query":"q"}'),
    ("decisions", b'{"version":1,"reason":"r","action":"new","receipts":[],"files":7}'),
    ("overrides", b'{"version":1,"reason":" ","files":["app/old.py"]}'),
    ("overrides", b'{"version":1,"decision":"DEC-404","reason":"r","files":["app/old.py"]}'),
])
def test_repair_skips_only_the_invalid_parent_record(checkout, kind, broken):
    repo, _, facts = checkout
    base = git(repo, "rev-parse", "HEAD")
    evidence = repo / "catalog"
    register = repo / ".planning/DECISIONS.md"
    register.parent.mkdir()
    register.write_text("| DEC-001 | Accepted |\n")
    receipt = {"version": 1, "id": "valid", "query": "q", "head": base, "time": "now", "hits": [], "modules": []}
    decision = {"version": 1, "action": "new", "reason": "r", "receipts": ["valid"], "files": ["app/old.py"]}
    override = {"version": 1, "decision": "DEC-001", "reason": "r", "files": ["app/old.py"]}
    for folder, record in [("receipts", receipt), ("decisions", decision), ("overrides", override)]:
        (evidence / folder).mkdir()
        (evidence / folder / "valid.json").write_text(json.dumps(record))
    bad = evidence / kind / "broken.json"
    bad.write_bytes(broken)
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "broken record")
    bad.unlink()
    git(repo, "add", "-u")
    comparison = facts("--staged")["comparisons"][0]
    for side in ("base", "head"):
        assert comparison[side]["eligible"] == [{"receipt": "valid"}]
        assert comparison[side]["known_decision"] == [{"decision": "valid"}]
        assert comparison[side]["overridden"] == [{"path": "app/old.py"}]
    git(repo, "commit", "-qm", "repair")
    assert facts("--range", "HEAD~1..HEAD")["comparisons"][0]["base"] == comparison["base"]


def test_receipt_ancestry_is_shared_within_each_revision(checkout, monkeypatch):
    import runpy

    repo, _, _ = checkout
    runner = runpy.run_path(str(ROOT / "skills/components/scripts/components_index.py"))
    facts = runner["search_facts"]
    base = git(repo, "rev-parse", "HEAD")
    git(repo, "commit", "--allow-empty", "-qm", "second")
    second = git(repo, "rev-parse", "HEAD")
    git(repo, "switch", "-qc", "other", base)
    git(repo, "commit", "--allow-empty", "-qm", "unrelated")
    other = git(repo, "rev-parse", "HEAD")
    rows = {"base": base, "second": second, "other": other, "absent": "0" * len(base)}
    files = {"catalog/receipts/" + key + ".json": json.dumps(dict(
        version=1, id=key, query="q", head=head, time="now", hits=[], modules=[])).encode()
        for key, head in rows.items()}
    calls = []

    def counted(root, command, *args, **kwargs):
        calls.append(command)
        return runner["git"](root, command, *args, **kwargs)

    monkeypatch.setitem(facts.__globals__, "git", counted)
    for revision, expected in [(second, {"base", "second"}), (other, {"base", "other"})]:
        calls.clear()
        result, _, _ = facts(repo, files, revision, "catalog/")
        assert {row["receipt"] for row in result["eligible"]} == expected
        assert len(calls) == 1
    assert runner["receipt_ancestors"](repo, second, set(rows.values()), limit=1) == {base, second}
