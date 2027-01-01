"""Real commit hooks and immutable pull-request comparisons."""
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
GND_REVISION = json.loads((ROOT / "devtools/toolchain.json").read_bytes())["gnd-revision"]
CHECK = ROOT / "skills/commit-checks/scripts/check.py"
INSTALL = CHECK.with_name("install.py")
SETTINGS = ".devtools/commit-checks.settings.json"


def run(root, *args, code=0, env=None):
    done = subprocess.run(args, cwd=root, env=env, capture_output=True, text=True)
    assert done.returncode == code, (args, done.stdout, done.stderr)
    return (done.stdout + done.stderr).strip()


def git(root, *args, **kwargs):
    return run(root, "git", *args, **kwargs)


def put(root, name, value):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value if isinstance(value, str) else json.dumps(value))
    return path


@pytest.fixture
def repo(tmp_path):
    git(tmp_path, "init", "-qb", "main")
    git(tmp_path, "config", "user.name", "Commit Fixture")
    git(tmp_path, "config", "user.email", "commit@example.invalid")
    return tmp_path


def commit(root, label, bypass=False):
    git(root, "add", ".")
    git(root, "commit", *(["--no-verify"] if bypass else []), "-qm", label)
    return git(root, "rev-parse", "HEAD")


def check(root, *view, **kwargs):
    return run(root, sys.executable, CHECK, "--root", root, *view, **kwargs)


def seed_index(repo, search=False):
    path = repo / "scripts/components_index.py"
    path.parent.mkdir(parents=True)
    shutil.copyfile(ROOT / "skills/components/scripts/components_index.py", path)
    put(repo, "scripts/components_index.settings.json",
        {"package_dir": "src/app", "docs_dir": "catalog", "script_path": "scripts/components_index.py",
         "require_search": search})
    (repo / "src/app").mkdir(parents=True)
    run(repo, sys.executable, path, "write")
    return path


def assign(repo, index, name):
    with (repo / "catalog/COMPONENTS.md").open("a") as f:
        f.write(f"\n### app.reader\n- does: Read a file.\n- verbs: read file\n- status: canonical\n- modules: {name}\n")
    run(repo, sys.executable, index, "write")


INVENTORY_TEST = """import ast
from pathlib import Path

def test_patterns():
    tree = ast.parse(Path("src/parser.py").read_bytes())
    actual = [(call.func.attr, call.args[0].value) for call in ast.walk(tree)
              if isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute)
              and isinstance(call.func.value, ast.Name) and call.func.value.id == "re"]
    assert actual == expected
"""


def test_regex_review_staged_inventory(repo, tmp_path_factory):
    import hashlib

    corpus = ROOT / ".planning/milestones/python-regex-review/notes/phase-1-corpus"
    policy = json.loads((corpus / "policy.json").read_bytes())
    put(repo, ".devtools/regex-review.json", dict(policy, decisions=[]))
    source, inventory = "src/parser.py", "tests/test_patterns.py"
    header = "import re\ndef parse(s):\n    return "
    put(repo, source, header + "s\n")
    # The project test accepts whatever signatures its own inventory lists.
    test = INVENTORY_TEST
    put(repo, inventory, test + "expected = []\n")
    commit(repo, "protect parser and inventory")
    linked = tmp_path_factory.mktemp("linked")
    git(repo, "worktree", "add", "-qb", "feature", str(linked), "main")
    run(linked, sys.executable, INSTALL, "--root", linked, "--prepare-manual")
    checker = linked / ".devtools/commit-checks/scripts/check.py"
    put(linked, source, header + r're.compile(r"\bexample\b")' + "\n")
    put(linked, inventory, test + r'expected = [("compile", r"\bexample\b")]' + "\n")
    git(linked, "add", source, inventory)
    print(run(linked, sys.executable, "-m", "pytest", inventory, "-q"))
    run(linked, sys.executable, INSTALL, "--root", linked, "--bind-regex-target", "refs/heads/main")
    for path in (Path(sys.executable), checker, checker.with_name("regex_review.py")):
        resolved = path.resolve(strict=True)
        print(resolved.name, hashlib.sha256(resolved.read_bytes()).hexdigest())
        if path != Path(sys.executable):
            assert resolved == path and path.read_bytes() == CHECK.with_name(path.name).read_bytes()

    command = (sys.executable, "-I", checker, "--root", linked, "--staged")
    out = run(linked, *command, code=1)
    print(out)
    assert "src/parser.py:3:12 parse compile occurrence 1 of 1" in out
    assert out.count(inventory) == 1
    git(linked, "restore", "--staged", source, inventory)
    restored = run(linked, *command)
    assert source not in restored and inventory not in restored


def test_real_hook_and_each_range_commit_checks_staged_modules(repo):
    index = seed_index(repo)
    run(repo, sys.executable, INSTALL, "--root", repo)
    base = commit(repo, "equipment")
    name = "src/app/reader.py"
    put(repo, name, '"""Read a file."""\n')
    git(repo, "add", name)
    assign(repo, index, name)  # still unstaged
    before = (repo / ".git/index").read_bytes()
    out = check(repo, "--staged", code=1)
    assert "no component: " + name in out and before == (repo / ".git/index").read_bytes()
    out = git(repo, "commit", "-qm", "unassigned", code=1)
    assert "no component: " + name in out and git(repo, "rev-parse", "HEAD") == base
    git(repo, "commit", "--no-verify", "-qm", "unassigned")
    bad = git(repo, "rev-parse", "HEAD")
    good = commit(repo, "assign the reader")
    out = check(repo, "--range", base + ".." + good, code=1)
    assert bad in out and good in out and "no component: " + name in out
    check(repo, "--range", bad + ".." + good)


def test_scoped_override_with_valid_decision_is_printed_by_hook_and_replay(repo):
    put(repo, SETTINGS, {"commands": {"read input": [sys.executable, "verify.py"]}})
    put(repo, "verify.py", "from pathlib import Path\np=Path('input.txt')\n"
        "print('input needs a value' if p.exists() else 'ready')\nraise SystemExit(int(p.exists()))\n")
    put(repo, ".planning/DECISIONS.md", "| DEC-007 | owner accepted |\n")
    run(repo, sys.executable, INSTALL, "--root", repo)
    base = commit(repo, "equipment")
    put(repo, "input.txt", "")
    record = {"command": "read input", "files": ["input.txt"], "reason": "approved fixture", "decision": "DEC-008"}
    path = put(repo, ".devtools/commit-overrides/input.json", record)
    git(repo, "add", ".")
    out = check(repo, "--staged", code=2)
    assert "existing decision" in out
    path.write_text(json.dumps(dict(record, decision="DEC-007")))
    git(repo, "add", ".")
    for out in (git(repo, "commit", "-qm", "reviewed input"), check(repo, "--range", base + "..HEAD")):
        assert "read input exited 1" in out and "input needs a value" in out
        assert "override .devtools/commit-overrides/input.json" in out and "DEC-007" in out
    put(repo, "later.txt", "different change\n")
    git(repo, "add", "later.txt")
    assert "read input exited 1" in check(repo, "--staged", code=1)


def test_nested_project_honors_alternate_index_and_real_range_commit(repo):
    project = repo / "nested"
    put(project, "value", "old")
    argv = [sys.executable, "inspect_tree.py"]
    put(project, SETTINGS, {"commands": {"read value": argv}})
    put(project, "inspect_tree.py", "from pathlib import Path\nimport subprocess\n"
        "print('actual revision', subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip())\n"
        "print('value',Path('value').read_text())\n")
    base = commit(repo, "seed")
    put(project, "value", "new")
    alternate = repo / ".git/fixture-index"
    shutil.copyfile(repo / ".git/index", alternate)
    env = dict(os.environ, GIT_INDEX_FILE=str(alternate))
    git(project, "add", "value", env=env)
    put(project, "value", "unstaged")
    before = ((repo / ".git/index").read_bytes(), alternate.read_bytes())
    out = check(project, "--staged", env=env)
    assert "value new" in out and "value unstaged" not in out
    assert before == ((repo / ".git/index").read_bytes(), alternate.read_bytes())
    git(repo, "commit", "-qm", "selected change", env=env)
    tip = git(repo, "rev-parse", "HEAD")
    out = check(project, "--range", base + ".." + tip)
    assert "actual revision " + tip in out and "value new" in out


@pytest.mark.parametrize("mode", ["missing", "old", "failed-judge"])
def test_required_gnd_unavailable_refuses_unrelated_changes_and_range(repo, mode):
    seed_index(repo, search=True)
    dest = repo / ".claude/skills/components"
    shutil.copytree(ROOT / "skills/components", dest, ignore=shutil.ignore_patterns("__pycache__"))
    command = "nonexistent-fixture-gnd"
    if mode != "missing":
        put(repo, "judge.py", "import sys\n"
            f"if sys.argv[1:] == ['--version']:\n print('gnd {'0.5.2' if mode == 'old' else '0.6.0'}')\n sys.exit(0)\n"
            "sys.exit(2)\n")
        command = shlex.join([sys.executable, "judge.py"])
    put(repo, ".claude/skills/components/scripts/rules_check.settings.json", {"gnd_command": command})
    run(repo, sys.executable, INSTALL, "--root", repo)
    base = commit(repo, "equipment", bypass=True)
    put(repo, "notice", "unrelated change")
    git(repo, "add", "notice")
    before = (repo / ".git/index").read_bytes()
    out = check(repo, "--staged", code=2)
    assert GND_REVISION[:8] in out and (repo / ".git/index").read_bytes() == before
    git(repo, "commit", "-qm", "must be refused", code=1)
    assert git(repo, "rev-parse", "HEAD") == base
    git(repo, "commit", "--no-verify", "-qm", "test replay")
    assert GND_REVISION[:8] in check(repo, "--range", base + "..HEAD", code=2)
    assert json.loads(check(repo, "--doctor-gnd"))["ok"] == (mode == "failed-judge")


def test_equipment_absent_and_no_requirements_allows_commit(repo):
    put(repo, "readme.txt", "new")
    git(repo, "add", ".")
    out = check(repo, "--staged")
    assert "skip: component index not installed" in out and "skip: project rule checker not installed" in out
    assert json.loads(check(repo, "--doctor-gnd")) == {"required": False}
    put(repo, "scripts/components_index.settings.json", {"require_search": True})
    git(repo, "add", ".")
    out = check(repo, "--staged", code=2)
    assert "required component index could not run" in out and "required rule checker could not run" in out


@pytest.mark.skipif(not shutil.which("gnd"), reason="requires the pinned GND judge")
def test_local_phase_branch_changes_do_not_change_pr_result(repo, tmp_path_factory):
    phase = ".claude/skills/process-phase"
    shutil.copytree(ROOT / "skills/phase/process-phase", repo / phase, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(ROOT / "skills/components", repo / ".claude/skills/components",
                    ignore=shutil.ignore_patterns("__pycache__"))
    (repo / ".claude/skills/components/scripts/components_index.py").unlink()
    put(repo, phase + "/scripts/phase_tool.settings.json", {"phase_branch_check": True})
    put(repo, ".planning/STATE.md", "---\ncurrent_phase: 01\nphase_status: not_started\nbase_branch: main\n---\n")
    put(repo, ".planning/ROADMAP.md", "## Phase 1: Reader\n- **Slug:** reader\n")
    put(repo, ".planning/phases/01-reader/01-CONTEXT.md", "Fixture phase\n")
    base = commit(repo, "equipment")
    put(repo, "notice", "record")
    tip = commit(repo, "notice")
    other = tmp_path_factory.mktemp("second-clone")
    git(repo, "clone", "-q", str(repo), str(other))
    git(repo, "switch", "-qc", "unpublished")
    put(repo, ".planning/phases/01-reader/local.md", "local work")
    commit(repo, "local phase work")
    git(repo, "switch", "-q", "main")
    def branch_report(clone):
        tool = clone / phase / "scripts/phase_tool.py"
        return json.loads(run(clone, sys.executable, tool, "--format", "json", "status"))["data"]["phase_branches"]
    assert branch_report(repo) == [{"branch": "unpublished", "registered": False}]
    assert branch_report(other) == []
    assert "unpublished" in check(repo, "--staged", code=1)
    check(other, "--staged")
    for clone in (repo, other):
        check(clone, "--range", base + ".." + tip)


@pytest.mark.skipif(not shutil.which("gnd"), reason="requires the pinned GND judge")
def test_ancestral_search_and_new_assignment_satisfy_both_checks(repo):
    index = seed_index(repo, search=True)
    shutil.copytree(ROOT / "skills/components", repo / ".claude/skills/components",
                    ignore=shutil.ignore_patterns("__pycache__"))
    run(repo, sys.executable, INSTALL, "--root", repo)
    base = commit(repo, "take the search requirement")
    result = run(repo, sys.executable, index, "search", "--record", "read file")
    receipt = result.split("receipt: ")[-1].strip()
    commit(repo, "record the search before the module exists")
    name = "src/app/reader.py"
    put(repo, name, "def read():\n    return 1\n")
    assign(repo, index, name)
    git(repo, "add", ".")
    out = check(repo, "--staged", code=1)
    assert "module_search" in out and "component index exited 0" in out
    run(repo, sys.executable, index, "decision", "--action", "new", "--reason", "A new reader is needed",
        "--file", name, "--receipt", receipt)
    tip = commit(repo, "assign the reader with search evidence")
    out = check(repo, "--range", base + ".." + tip)
    assert out.count("component search exited 0") == 2


@pytest.mark.parametrize("delivery", ("plugin", "sync"))
def test_gate_c_commit_evidence_with_local_hook_disabled(repo, delivery):
    units = ("components", "commit-checks")
    settings = {"package_dir": "src/app", "docs_dir": "catalog", "require_search": True}
    if delivery == "plugin":
        plugin = ROOT / "plugins/dvtm"
        put(repo, ".devtools/components_index.settings.json", settings)
        run(repo, sys.executable, plugin / "skills/commit-checks/scripts/install.py", "--root", repo)
        checker = repo / ".devtools/commit-checks/scripts/check.py"
        index = repo / ".devtools/commit-checks/plugin/skills/components/scripts/components_index.py"
    else:
        put(repo, ".devtools.toml", "\n".join(
            f'[[sync]]\nsource = "skills/{unit}"\ndest = ".claude/skills/{unit}"\n' for unit in units
        ))
        run(repo, sys.executable, ROOT / "devtools/sync.py", "apply", "--project", ".",
            "--source", ROOT, "--as-is")
        checker = repo / ".claude/skills/commit-checks/scripts/check.py"
        index = repo / ".claude/skills/components/scripts/components_index.py"
        settings["script_path"] = index.relative_to(repo).as_posix()
        index.with_suffix(".settings.json").write_text(json.dumps(settings))
    (repo / "src/app").mkdir(parents=True)
    run(repo, sys.executable, index, "write")
    git(repo, "config", "core.hooksPath", ".empty-hooks")
    base = commit(repo, "equip independent evidence check")
    receipt = run(repo, sys.executable, index, "search", "--record", "read file").split("receipt: ")[-1].strip()
    commit(repo, "search before implementation")
    name = "src/app/reader.py"
    put(repo, name, "def read():\n    return 1\n")
    assign(repo, index, name)
    bad = commit(repo, "add reader without required search decision")
    refusal = run(repo, sys.executable, checker, "--range", base + ".." + bad, code=1)
    assert "module_search" in refusal and "component index exited 0" in refusal

    git(repo, "switch", "-qc", "with-evidence", bad + "^")
    git(repo, "checkout", bad, "--", name, "catalog")
    run(repo, sys.executable, index, "decision", "--action", "new", "--reason", "A new reader is needed",
        "--file", name, "--receipt", receipt)
    good = commit(repo, "add same reader with required search decision")
    assert git(repo, "rev-parse", bad + ":" + name) == git(repo, "rev-parse", good + ":" + name)
    acceptance = run(repo, sys.executable, checker, "--range", base + ".." + good)
    assert acceptance.count("component search exited 0") == 2
    checker_path = checker.relative_to(repo)
    for tip, code, outcome in ((bad, 1, refusal), (good, 0, acceptance)):
        # Output contains only fixture diagnostics and sanitized snapshot paths.
        sanitized = outcome.replace(str(repo), "<fixture>")
        sanitized = "\n".join(line for line in sanitized.splitlines() if "/checkout" not in line)
        print(f"{delivery} (local hooks disabled): python {checker_path} --range {base}..{tip}\n"
              f"exit {code}\n{sanitized}")


def test_judged_settings_symlink_cannot_read_the_working_tree(repo):
    outside = put(repo.parent, "other-settings.json", {"commands": {}})
    settings = repo / SETTINGS
    settings.parent.mkdir()
    settings.symlink_to(outside)
    git(repo, "add", ".")
    assert "path leaves checkout" in check(repo, "--staged", code=2)


def test_one_commit_merge_comparison_keeps_second_parent_search_ancestry(repo):
    # A project command that reads Git observes the actual merge, including both parents.
    put(repo, SETTINGS, {"commands": {"inspect": [sys.executable, "parents.py"]}})
    put(repo, "parents.py", "import subprocess\nprint(subprocess.check_output("
        "['git','show','-s','--format=%P','HEAD'],text=True).strip())\n")
    base = commit(repo, "equipment")
    git(repo, "switch", "-qc", "side")
    put(repo, "side.txt", "side")
    side = commit(repo, "side")
    git(repo, "switch", "-q", "main")
    put(repo, "main.txt", "main")
    main = commit(repo, "main")
    git(repo, "merge", "--no-ff", "-qm", "merge", "side")
    out = check(repo, "--range", base + "..HEAD")
    assert out.count("checking ") == 3 and main + " " + side in out


@pytest.mark.parametrize("label", ["default", "token", "absolute"])
def test_portable_plugin_index_in_staged_and_fresh_clone_range(repo, tmp_path_factory, label):
    plugin = tmp_path_factory.mktemp("external-plugin")
    put(plugin, ".claude-plugin/plugin.json", "{}")
    for unit in ("components", "commit-checks"):
        shutil.copytree(ROOT / "skills" / unit, plugin / "skills" / unit, ignore=shutil.ignore_patterns("__pycache__"))
    external = plugin / "skills/components/scripts/components_index.py"
    config = {"package_dir": "src/app"}
    if label == "token":
        config["script_path"] = "${CLAUDE_PLUGIN_ROOT}/skills/components/scripts/components_index.py"
    if label == "absolute":
        config["script_path"] = str(external)
    put(repo, ".devtools/components_index.settings.json", config)
    put(repo, "src/app/old.py", "old = 1\n")
    run(repo, sys.executable, external, "--root", repo, "write")
    run(repo, sys.executable, plugin / "skills/commit-checks/scripts/install.py", "--root", repo)
    runner = Path(".devtools/commit-checks/scripts/check.py")
    assert (repo / runner.with_name("reach_changes.py")).read_bytes() == CHECK.with_name("reach_changes.py").read_bytes()
    base = commit(repo, "plugin equipment", bypass=True)
    # The original cache disappears before the next real commit or PR checkout.
    plugin.rename(plugin.with_name(plugin.name + "-moved"))
    put(repo, "readme", "documentation")
    git(repo, "add", "readme")
    run(repo, sys.executable, repo / runner, "--staged")
    tip = commit(repo, "documentation")
    other = tmp_path_factory.mktemp("new-plugin-clone")
    git(repo, "clone", "-q", str(repo), str(other))
    run(other, sys.executable, other / runner, "--range", base + ".." + tip)
    put(other, "src/app/fresh.py", "fresh = 2\n")
    git(other, "add", "src/app/fresh.py")
    out = run(other, sys.executable, other / runner, "--staged", code=1)
    assert "no component: src/app/fresh.py" in out


@pytest.mark.parametrize("change,expected", [("undocumented", "reread:"), ("caller", "new caller of app.retired")])
def test_strict_incremental_findings_in_each_view(repo, change, expected):
    index = seed_index(repo)
    put(repo, "src/app/retired.py", "value = 1\n")
    name = "src/app/reader.py"
    put(repo, name, "value = 2\n")
    with (repo / "catalog/COMPONENTS.md").open("a") as f:
        f.write("\n### app.retired\n- does: Read the old data.\n- verbs: read old data\n"
                "- status: deprecated\n- modules: src/app/retired.py\n")
    assign(repo, index, name)
    base = commit(repo, "base components")
    put(repo, name, "from app.retired import value\n" if change == "caller" else "value = 3\n")
    if change == "caller":
        catalog = repo / "catalog/COMPONENTS.md"
        catalog.write_text(catalog.read_text().replace("- does: Read a file.", "- does: Read an old file."))
    run(repo, sys.executable, index, "write")
    git(repo, "add", ".")
    assert expected in run(repo, sys.executable, index, "changed", "--base", base, "--strict", code=1)
    tip = commit(repo, "changed code")
    assert expected in check(repo, "--range", base + ".." + tip, code=1)
    git(repo, "checkout", "-q", base)
    git(repo, "checkout", tip, "--", ".")
    assert expected in check(repo, "--staged", code=1)


def test_incremental_view_accepts_unrelated_legacy_debt(repo):
    index = seed_index(repo)
    put(repo, "src/app/legacy.py", "legacy = 1\n")
    run(repo, sys.executable, index, "write")
    base = commit(repo, "legacy component inventory")
    put(repo, "README", "document the project")
    git(repo, "add", "README")
    run(repo, sys.executable, index, "changed", "--base", base, "--strict")
    check(repo, "--staged")
    tip = commit(repo, "documentation")
    check(repo, "--range", base + ".." + tip)


@pytest.mark.parametrize("reported,ok", [
    ("0.6.0", True), ("0.7.0rc1", True), ("0.6.1.dev2+g1a2b3c4", True),
    ("0.6.0rc1", False), ("0.6.0.dev1", False), ("0.6.0+local", True), ("unreadable", False),
])
def test_gnd_version_uses_stdout_and_orders_prereleases(repo, reported, ok):
    put(repo, ".devtools/components_index.settings.json", {"require_search": True})
    put(repo, "wrapper.py", "import sys\nprint('Installed 3 packages in 12ms', file=sys.stderr)\n"
        + f"print('gnd {reported}')\n")
    put(repo, ".devtools/rules_check.settings.json", {"gnd_command": shlex.join([sys.executable, "wrapper.py"])})
    assert json.loads(check(repo, "--doctor-gnd"))["ok"] == ok



def test_range_reports_disabled_and_declined_reachability(repo):
    put(repo, "notice", "base")
    base = commit(repo, "base")
    put(repo, "notice", "change")
    commit(repo, "change")
    assert "reachability: not enabled" in check(repo, "--range", base + "..HEAD")
    put(repo, ".devtools/reach-upgrade.json", {"declined": True})
    commit(repo, "decline reachability")
    assert "reachability: declined" in check(repo, "--range", base + "..HEAD")


def test_capability_lead_matches_staged_and_committed_counterpart(repo):
    index = seed_index(repo)
    ledger = "src/app/ledger.py"
    previous = (
        '"""Ledger serialization."""\n\n'
        'def serialize_entries(journal):\n'
        '    """Serialize journal allocation entries."""\n'
        '    return list(journal)\n\n'
        'def marshal_pending(journal):\n'
        '    """Return a pending batch."""\n'
        '    return journal\n\n'
        'class Display:\n'
        '    def color(self):\n'
        '        """Choose a foreground color as a default when the caller asks; return it."""\n'
        '        return "red"\n'
    )
    put(repo, ledger, previous)
    assign(repo, index, ledger)
    put(repo, "src/app/page.py",
        'def render_page(rows):\n'
        '    """Render rows as a page when the caller asks, so that each one is kept; return them."""\n'
        '    return rows\n')
    put(repo, "src/app/settings.py",
        'def load_settings(path):\n'
        '    """Load the settings as a dictionary when the caller asks; return it."""\n'
        '    return {}\n')
    catalog = repo / "catalog/COMPONENTS.md"
    with catalog.open("a") as stream:
        stream.write("\n### app.output\n- does: Render pages and load settings.\n- verbs: render load\n"
                     "- status: canonical\n- modules: src/app/page.py, src/app/settings.py\n")
    run(repo, sys.executable, index, "write")
    base = commit(repo, "existing ledger operations")
    put(repo, ledger, previous
        .replace("Return a pending batch.", "Serialize journal allocation entries when the caller asks, "
                 "so that each one is kept; return them.")
        .replace('return "red"', 'return "blue"'))
    catalog = repo / "catalog/COMPONENTS.md"
    catalog.write_text(catalog.read_text().replace("Read a file.", "Read a file and serialize ledger entries."))
    run(repo, sys.executable, index, "write")
    git(repo, "add", ".")
    # Select the same Git bytes even when the working copy has a different docstring.
    put(repo, ledger, previous)
    staged = check(repo, "--staged")
    git(repo, "commit", "-qm", "staged capability edit")
    committed = check(repo, "--range", base + "..HEAD")
    leads = [line for line in staged.splitlines() if line.startswith("capability: ")]
    assert leads == [line for line in committed.splitlines() if line.startswith("capability: ")]
    lead, = leads
    assert "marshal_pending" in lead and "app.reader" in lead and "serialize_entries" in lead
    assert all(term in lead for term in ("allocation", "entry", "journal", "serialize", "reuse/adapt/reject"))
    assert "Display.color" not in lead


@pytest.mark.skipif(not shutil.which("gnd"), reason="requires the pinned GND judge")
@pytest.mark.parametrize("location", ["ledger", "adapter", "loose"])
def test_gnd_ledger_ownership_rule_judges_direct_attribute_stores(repo, location):
    index = seed_index(repo)
    owner, other = "src/app/ledger.py", "src/app/adapter.py"
    put(repo, owner, '"""Own the ledger counter."""\n')
    put(repo, other, '"""Adapt ledger output."""\n')
    put(repo, "src/app/loose.py", '"""Existing unassigned source."""\n')
    catalog = repo / "catalog/COMPONENTS.md"
    with catalog.open("a") as stream:
        stream.write(
            f"\n### app.ledger\n- does: Own allocation counter.\n- verbs: allocate\n- status: canonical\n- modules: {owner}\n"
            f"\n### app.adapter\n- does: Adapt ledger output.\n- verbs: adapt\n- status: canonical\n- modules: {other}\n"
        )
    put(repo, "catalog/rules.json", (ROOT / "examples/ledger-ownership.rules.json").read_text())
    run(repo, sys.executable, index, "write")
    base = commit(repo, "ledger rule and ownership")
    writer = f"src/app/{location}.py"
    unexpected_writer = writer != owner
    (repo / writer).write_text((repo / writer).read_text() +
                               "\ndef allocate(ledger):\n    ledger.allocation_counter += 1\n")
    run(repo, sys.executable, index, "write")
    rules = ROOT / "skills/components/scripts/rules_check.py"
    result = json.loads(run(repo, sys.executable, rules, "--root", repo, "check", "--base", base,
                            "--format", "json", code=int(unexpected_writer)))
    rows = result["rows"]
    if unexpected_writer:
        row, = rows
        assert row["rule"] == "ledger_allocation_owned"
        assert row["binding"] == {"$writer": writer}
    else:
        assert rows == []


@pytest.mark.parametrize("side", ["dvtm"])
@pytest.mark.parametrize("layout", ["split", "union"])
def test_paired_mode_commit_sources(repo, tmp_path_factory, side, layout):
    import runpy
    from test_plugins import mode_install

    plugin = mode_install(tmp_path_factory.mktemp("checks"), side, layout)
    scripts = plugin / "skills/commit-checks/scripts"
    unit = repo / ".devtools/commit-checks"
    runpy.run_path(str(scripts / "install.py"))["deliver"](unit, "plugin")
    checks = runpy.run_path(str(unit / "scripts/check.py"))
    phase, rules = checks["PHASE"], checks["RULES"]
    config = {"version": 1, "delivery": {"claude": "plugin", "codex": "disabled"},
              "providers": {"claude": side}}
    route = ".devtools/workflow-routing.json"
    put(repo, ".devtools/phase_tool.settings.json", {"phase_branch_check": True})
    put(repo, route, dict(config, workflow="milestone"))
    paths, _, settings, _, required, _ = checks["requirements"](repo)
    assert not required and not settings[phase] and paths[phase] is None
    override = ".devtools/commit-overrides/input.json"
    put(repo, override, dict(command="fixture", files=["input"], reason="fixture"))
    assert checks["check_view"](repo, os.environ, "", ["input", override], True, "", False) == 0
    put(repo, route, dict(config, workflow="phase"))
    paths, _, settings, _, required, _ = checks["requirements"](repo)
    assert required and settings[phase]["phase_branch_check"]
    if layout == "union" or side == "dvtp":
        assert paths[phase] == unit / "plugin/skills/process-phase/scripts/phase_tool.py"
        with pytest.raises(ValueError, match="existing decision"):
            checks["check_view"](repo, os.environ, "", ["input", override], True, "", False)
    put(repo, ".devtools.toml", '[[sync]]\nsource="skills/phase/process-phase"\ndest="roadmap"\n'
        '[[sync]]\nsource="skills/components/scripts/rules_check.py"\ndest="tools/rules.py"\n')
    put(repo, ".devtools/components_index.settings.json", {})
    native = put(repo, "roadmap/scripts/phase_tool.py", "# synced")
    put(repo, "roadmap/scripts/phase_tool.settings.json", {"planning_dir": "plan"})
    paths, _, settings = checks["locations"](repo)
    assert paths[phase] == native and settings[phase] == {"planning_dir": "plan"}
    assert paths[rules] == repo / "tools/rules.py"


@pytest.mark.parametrize("side", ["dvtm"])
def test_paired_custom_override(repo, side):
    import runpy
    plugin = ROOT / "plugins" / side
    unit = repo / ".devtools/commit-checks"
    runpy.run_path(str(plugin / "skills/commit-checks/scripts/install.py"))["deliver"](unit, "plugin")
    checks = runpy.run_path(str(unit / "scripts/check.py"))
    put(repo, ".devtools/workflow-routing.json", {
        "version": 1, "workflow": "milestone", "delivery": {"claude": "plugin", "codex": "disabled"},
        "providers": {"claude": side}})
    put(repo, ".devtools/phase_tool.settings.json", {
        "planning_dir": "plan", "phase_branch_check": True, "paid_entry_points": {"unused": {}}})
    put(repo, "plan/DECISIONS.md", "| DEC-007 | owner accepted |\n")
    override = ".devtools/commit-overrides/input.json"
    record = dict(command="fixture", files=["input"], reason="fixture")
    put(repo, override, record)
    args = (repo, os.environ, "", ["input", override], True, "", False)
    with pytest.raises(ValueError, match="existing decision id in plan/DECISIONS.md"):
        checks["check_view"](*args)
    paths, _, settings, _, required, _ = checks["requirements"](repo)
    assert not required and paths[checks["PHASE"]] is None
    assert settings[checks["PHASE"]] == {"planning_dir": "plan"}
    put(repo, override, dict(record, decision="DEC-007"))
    assert checks["check_view"](*args) == 0
    (repo / "plan/DECISIONS.md").unlink()
    put(repo, "plan/STATE.md", "Existing state\n")
    with pytest.raises(ValueError, match="existing decision id in plan/DECISIONS.md"):
        checks["check_view"](*args)
    if side == "dvtp":
        put(repo, ".devtools/workflow-routing.json", {
            "version": 1, "workflow": "milestone", "delivery": {"claude": "plugin", "codex": "disabled"}})
        with pytest.raises(ValueError, match="wrong provider dvtp; use dvtm"):
            checks["locations"](repo)


def test_paired_mode_bound_bundle_beats_old_label(repo):
    import runpy
    installed = ROOT / "plugins/dvtm/skills/commit-checks/scripts/install.py"
    unit = repo / ".devtools/commit-checks"
    runpy.run_path(str(installed))["deliver"](unit, "plugin")
    checker = runpy.run_path(str(unit / "scripts/check.py"))
    index = checker["INDEX"]
    old = "previous/" + index
    put(repo, "previous/.claude-plugin/plugin.json", {"name": "dvtp"})
    put(repo, old, "raise AssertionError('unselected')\n")
    put(repo, ".devtools/components_index.settings.json", {"script_path": old})
    put(repo, ".devtools/workflow-routing.json", {
        "version": 1, "workflow": "phase", "delivery": {"claude": "plugin", "codex": "disabled"},
        "providers": {"claude": "dvtm"}})
    paths, _, _ = checker["locations"](repo)
    assert paths[index] == unit / "plugin" / index
    assert paths[checker["PHASE"]] == unit / "plugin/skills/process-phase/scripts/phase_tool.py"
    (unit / "plugin/skills/workflow-routing/scripts/setup.py").unlink()
    with pytest.raises(ValueError, match="missing bundled workflow resolver"):
        checker["locations"](repo)


def test_feature_effective_checks(repo):
    command = [sys.executable, "-I", "-B", INSTALL, "--root", repo]
    flags = ["--doctor", "--features", "--harness", "codex", "--target", "main", "--json"]
    initial = json.loads(run(repo, *command, *flags, code=1))
    assert initial["head"] is initial["target"] is None
    assert initial["action"] == "select_workflow" and initial["provider"] is None
    assert initial["features"][3]["setup"] == "missing"
    assert json.loads(run(repo, *command, "--doctor", "--passive")) == []

    line = run(repo, *command, "--prepare-manual")
    hook = put(repo, ".git/hooks/pre-commit", "#!/bin/sh\n" + line + "\n")
    hook.chmod(0o755)
    commit(repo, "manual dispatch", bypass=True)
    # The feature doctor cannot establish an implicit path without global Git settings.
    implicit = json.loads(run(repo, *command, *flags, code=1))["features"][3]
    assert (implicit["setup"], implicit["evidence"]) == ("unknown", "unsupported")
    git(repo, "config", "--local", "core.hooksPath", ".git/hooks")
    put(repo, ".devtools/reachability.json", {"version": 1})
    put(repo, ".devtools/ontology-policy.json", {"format": "devtools-ontology-policy/2", "mode": "disabled"})
    readiness = json.loads(run(repo, *command, "--phase-readiness", "--target", "main"))
    report = json.loads(run(repo, *command, *flags, "--passive", code=1))
    rows = {row["feature"]: row for row in report["features"]}
    assert rows["hook"]["evidence"] == readiness["hook"]["state"] == "manual"
    assert rows["ownership"]["setup"] == "missing"  # An untracked file cannot supply a decline.
    assert rows["reachability"]["evidence"] == "checkout"
    assert readiness["reachability"]["state"] == "enabled"
    (repo / ".devtools/commit-checks/hooks/dvt-python").chmod(0o644)
    broken = json.loads(run(repo, *command, *flags, code=1))
    assert broken["features"][3]["setup"] == "broken"
    git(repo, "config", "core.hooksPath", str(repo.parent / "external-hooks"))
    external = json.loads(run(repo, *command, *flags, code=1))
    assert external["features"][3]["setup"] == "unknown"


def test_feature_isolation(repo):
    flags = ["--doctor", "--features", "--target", "HEAD", "--harness", "claude"]

    def refuse(*args):
        result = subprocess.run([sys.executable, "-I", "-B", INSTALL, *args],
                                cwd=repo, text=True, capture_output=True)
        assert result.returncode == 2 and not result.stdout
        assert result.stderr.startswith("commit checks:") and "private-marker" not in result.stderr
        assert "Traceback" not in result.stderr
        assert not (repo / ".devtools/commit-checks").exists()

    for option in ("--json", "--inspect-local", "--effective-hooks-stdin"):
        refuse(option)
    refuse("--feat", "--h", "private-marker")
    refuse(*flags, "--harness", "codex")
    refuse(*flags, "--phase-readiness")
    refuse(*flags, "--effective-hooks-stdin")
    refuse(*flags, "--delivery-root", str(repo))
    refuse(*flags, "--inspect-local", "--delivery-root", "private-marker")
    refuse(*flags[:-1], "private-marker")
    refuse(*flags, "--root", str(repo / "private-marker"))
    alias = repo / "private-marker"
    alias.symlink_to(ROOT / "plugins/dvtp", target_is_directory=True)
    refuse(*flags, "--inspect-local", "--delivery-root", str(alias))
    put(repo, ".devtools/workflow-routing.json", {
        "version": 1, "workflow": "phase", "delivery": {"claude": "plugin", "codex": "disabled"}})
    put(repo, ".claude/settings.json", {"enabledPlugins": {"dvtp@dvt": "private-marker"}})
    refuse(*flags, "--inspect-local")
    put(repo, ".devtools.toml", "[private-marker")
    refuse(*flags)


def test_feature_capture_home_literals(repo, tmp_path_factory):
    from test_commit_install import FEATURE_BOOTSTRAP, feature_snapshot

    home = tmp_path_factory.mktemp("private home").resolve()
    cache = home / ".codex/plugins/cache/dvt/dvtm"
    manifest = ".claude-plugin/plugin.json"
    info = json.loads((ROOT / "plugins/dvtm" / manifest).read_bytes())
    delivery = cache / info["version"]
    put(delivery, manifest, info)
    put(delivery, "skills/coders/scripts/usage_capture.py", "raise AssertionError\n")
    put(repo, ".devtools/workflow-routing.json", {
        "version": 1, "workflow": "milestone", "providers": {"codex": "dvtm"},
        "delivery": {"codex": "plugin", "claude": "disabled"}})
    put(repo, ".codex/config.toml", '[plugins."dvtm@dvt"]\nenabled=true\n')
    denied = [cache / "0.1.87", home / ".local", home / ".codex/sessions"]
    env = dict(os.environ, HOME=str(home), FIXTURE_GIT=shutil.which("git"),
               FIXTURE_DENIED=json.dumps(list(map(str, denied))), GIT_OPTIONAL_LOCKS="0")
    old = ('/opt/homebrew/bin/python3.12 -B '
           '"$HOME/.codex/plugins/cache/dvt/dvtm/0.1.87/skills/coders/scripts/usage_capture.py" hook '
           '--journal "$HOME/.local/state/dev-tools-usage/journal.json" --harness codex '
           '--trace-root "$HOME/.codex/sessions"')
    repaired = old.replace("0.1.87", info["version"])
    args = [sys.executable, "-I", "-B", "-c", FEATURE_BOOTSTRAP, INSTALL, "--doctor", "--features",
            "--target", "main", "--harness", "codex", "--inspect-local", "--delivery-root", delivery]

    def observe(start, stop, evidence, setup="broken", enabled=True):
        hooks = {event: [{"hooks": [{"type": "command", "command": command, "enabled": enabled}]}]
                 for event, command in (("UserPromptSubmit", start), ("Stop", stop))}
        put(repo, ".codex/hooks.json", {"hooks": hooks})
        before = feature_snapshot(repo), feature_snapshot(home)
        for options in ([], ["--json"]):
            done = subprocess.run([*args, *options], cwd=repo, env=env, text=True, capture_output=True)
            assert done.returncode == 1 and not done.stderr
            assert str(home) not in done.stdout and "0.1.87" not in done.stdout and "$HOME" not in done.stdout
            action = None if setup == "configured" else "review_capture"
            if options:
                assert json.loads(done.stdout)["features"][6] == dict(
                    feature="capture", intent="selected", setup=setup, verification="unverified",
                    evidence=evidence, action=action)
            else:
                row, = [line.split() for line in done.stdout.splitlines() if line.startswith("capture ")]
                assert row == ["capture", "selected", setup, "unverified", evidence, action or "-"]
            assert before == (feature_snapshot(repo), feature_snapshot(home))

    observe(old, old, "stale_reference", "unknown")
    observe(old, old, "handlers_disabled", enabled=False)
    observe(repaired, old, "partial")
    observe(repaired, repaired, "handlers", "configured")
    split = repaired.replace(" hook --journal", " hook\n--journal")
    observe(split, split, "unsupported", "unknown")
    for invalid in (old.replace('"', "'"), old.replace('"', ''), old.replace('$HOME', r'\$HOME'),
                    old.replace("$HOME", "$OTHER"), old.replace("/.local", "/../.local"),
                    old.replace("/opt/homebrew/bin/python3.12", '"$HOME/bin/python3.12"'),
                    old.replace('"$HOME/.codex/sessions"', "'$HOME/.codex/sessions'"),
                    old.replace("/.codex/sessions", "/$OTHER")):
        observe(invalid, invalid, "partial")
    env["HOME"] = str(repo)
    observe(old, old, "partial")


REGEX_POLICY = ".devtools/regex-review.json"
REGEX_SOURCE = "src/parser.py"
REGEX_INVENTORY = "tests/test_patterns.py"
REGEX_SAMPLE = json.loads((ROOT / ".planning/milestones/python-regex-review/notes/"
                          "phase-1-corpus/policy.json").read_bytes())
REGEX_EMPTY = dict(REGEX_SAMPLE, decisions=[])
REGEX_HEADER = "import re\ndef parse(s):\n    return "
REGEX_A = REGEX_HEADER + r're.compile(r"\bexample\b")' + "\n"
REGEX_MAIN = "refs/heads/main"


def enroll(root, ref=REGEX_MAIN, code=0):
    return run(root, sys.executable, INSTALL, "--root", root, "--bind-regex-target", ref, code=code)


@pytest.fixture
def regex_project(repo, tmp_path_factory):
    def create(*, policy=REGEX_EMPTY, source=REGEX_HEADER + "s\n", inventory="expected = []\n",
               nested=".", bind=True, runtime=False):
        base = repo / nested
        if policy is not None:
            put(base, REGEX_POLICY, policy)
        if inventory is not None:
            put(base, REGEX_INVENTORY, inventory)
        put(base, REGEX_SOURCE, source)
        if runtime:
            run(base, sys.executable, INSTALL, "--root", base, "--prepare-manual")
        commit(repo, "protected")
        linked = tmp_path_factory.mktemp("feature")
        git(repo, "worktree", "add", "-qb", "feature", str(linked), "main")
        root = linked / nested
        if bind:
            enroll(root)
        return root
    return create


def index_commit(root, *parents, env=None):
    tree = git(root, "write-tree", env=env)
    args = [arg for parent in parents for arg in ("-p", parent)]
    return git(root, "commit-tree", tree, *args, "-m", "candidate", env=env)


def regex_views(root, code, *, env=None, stage=True, checker=CHECK, parents=()):
    if stage:
        git(root, "add", "-A", env=env)
    tip = index_commit(root, "HEAD", *parents, env=env)
    command = [sys.executable, "-I", checker, "--root", root]
    staged = run(root, *command, "--staged", code=code, env=env)
    replay = run(root, *command, "--range", "main.." + tip, code=code)
    for output in (staged, replay):
        assert output.count("regex review exited") == 1, output
    return staged, replay


def uncertain_sites(output, *expected):
    rows = [line for line in output.splitlines() if " occurrence " in line]
    assert [line.split(" occurrence ")[0] for line in rows] == [
        f"{REGEX_SOURCE}:{site}" for site in expected]
    for line in rows:
        assert " occurrence 1 of 1 uncertain" in line
        assert "may " in line and "dedicated import alias" in line


def test_regex_review_hook_refusal(regex_project):
    root = regex_project()
    run(root, sys.executable, INSTALL, "--root", root)
    before = git(root, "rev-parse", "HEAD")
    put(root, REGEX_SOURCE, REGEX_A)
    put(root, REGEX_INVENTORY, r'expected = [("compile", r"\bexample\b")]')
    git(root, "add", REGEX_SOURCE, REGEX_INVENTORY)
    checker = root / ".devtools/commit-checks/scripts/check.py"
    refused = git(root, "commit", "-qm", "try", code=1, env=dict(os.environ, DVT_PYTHON=sys.executable))
    assert git(root, "rev-parse", "HEAD") == before
    for output in (refused, *regex_views(root, 1, checker=checker, stage=False)):
        assert "src/parser.py:3:12 parse compile occurrence 1 of 1" in output
        assert output.count(REGEX_INVENTORY) == 1
    git(root, "restore", "--staged", REGEX_SOURCE, REGEX_INVENTORY)
    run(root, sys.executable, checker, "--staged")


def test_regex_review_scopes(regex_project):
    root = regex_project(source=REGEX_A)
    regex_views(root, 0)
    put(root, REGEX_SOURCE, "\n# moved\n" + REGEX_A)
    put(root, "src2/out.py", REGEX_A)
    put(root, "src/shadow.py", """import re as rx
import regex as other
from re import *
from .re import search
other.compile('a')
search('a', '')
wrapper(rx)
compile('a')
def parameter(rx): rx.compile('a')
def local():
    rx.compile('a')
    rx = other
def nested():
    rx = other
    def child(): rx.compile('a')
class Shadow:
    rx = other
    rx.compile('a')
[rx.compile('a') for rx in others]
lambda rx: rx.compile('a')
def loop():
    for rx in others: rx.compile('a')
with thing as rx: rx.compile('a')
import re as rx
try: f()
except Exception as rx: rx.compile('a')
import re as rx
match obj:
    case {'key': rx}: rx.compile('a')
def rx(): ...
rx.compile('a')
""")
    regex_views(root, 0)
    (root / REGEX_SOURCE).unlink()
    regex_views(root, 0)
    put(root, "src/genuine.py", """import re as rx
class Scope:
    rx = other
    def method(self): rx.search('s', '')
def outer():
    from re import compile as c
    rx = other
    def inner():
        nonlocal c
        global rx
        c('a')
        rx.match('x', '')
@rx.compile('d')
def f(x=rx.compile('b')): ...
lambda: rx.compile('a')
[rx.compile('a') for x in xs]
""")
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 7
        for site in ("4:23 Scope.method search", "11:9 outer.inner compile", "12:9 outer.inner match",
                     "13:2 <module> compile", "14:9 <module> compile", "15:9 <lambda> compile",
                     "16:2 <comp> compile"):
            assert "src/genuine.py:" + site in out


@pytest.mark.parametrize(("source", "site"), [
    (r'''def parse(xs):
    import re
    return [re.compile(r"\bexample\b") if x else (re := None) for x in xs]
''', "3:13 parse.<comp>"),
    (r'''import re
[(re.compile(r"\bexample\b"), (re := None)) for _ in [1]]
''', "2:3 <comp>"),
])
def test_regex_review_comprehension_walrus(regex_project, source, site):
    root = regex_project()
    put(root, REGEX_SOURCE, source)
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 1
        assert f"{REGEX_SOURCE}:{site} compile occurrence 1 of 1 uncertain" in out


def test_regex_review_walrus_enclosing_bindings(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """from re import search as find
def parse(xs):
    global find
    {(find := None) if x else find('branch', x) for x in xs}
    find('after', '')
def outer(xs):
    import re as rx
    def inner():
        nonlocal rx
        [({rx.compile('key'): (rx := None) for y in x}, rx.compile('row')) for x in xs]
        rx.compile('after')
    def filtered():
        nonlocal rx
        [rx.compile('maybe') for x in xs if x or (rx := other)]
        rx.compile('after')
import re
[(x and (re := other), re.match('maybe', x)) for x in xs]
re.compile('after')
from re import split as cut
gen = (cut('sep', x) for x in xs if cut('filter', x) or (cut := other))
cut('later', '')
""")
    for out in regex_views(root, 1):
        assert out.count("occurrence") == out.count("uncertain") == 12
        for site in ("parse.<comp> search", "outer.inner.<comp>.<comp> compile",
                     "<comp> split"):
            assert site in out
        for site in ("parse search", "outer.inner.<comp> compile", "outer.inner compile",
                     "outer.filtered.<comp> compile", "outer.filtered compile",
                     "<comp> match", "<module> compile", "<module> split"):
            assert f"{site} occurrence 1 of 1 uncertain" in out


def test_regex_review_walrus_shadowing(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """import re
def local(xs):
    re.compile('before')
    [[(re := x) for x in row] for row in xs]
    re.compile('after')
lambda xs: (re.compile('local'), [(re := x) for x in xs])
[(re.compile('target'), (seen := x)) for re, x in xs]
[re.compile('later target') for x in xs for re in x]
def replaced(xs):
    import re
    [((re := other), re.compile('later')) for x in xs]
    import re
    [re.compile('filtered') for x in xs if (re := other)]
    import re
    [((re := a) if x else (re := b), re.compile('both')) for x in xs]
""")
    for out in regex_views(root, 1):
        uncertain_sites(out, "15:38 replaced.<comp> compile")
    put(root, REGEX_SOURCE, """import re
[(lambda: (re.compile('local'), (re := None)), re.compile('outer')) for x in xs]
re.compile('still imported')
[(lambda arg=(re := None): arg) for x in xs]
re.compile('default')
""")
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 3
        assert out.count("uncertain") == 1
        assert "<lambda>" not in out
        assert "5:1 <module> compile occurrence 1 of 1 uncertain" in out


@pytest.mark.parametrize(("source", "site", "label"), [
    (r'''import re

def parse(xs):
    out = {}
    return [1 for out[re.compile(r"\bexample\b")] in xs]
''', "5:23 parse.<comp>", ""),
    (r'''def parse(x):
    import re
    0 < x < (re := None)
    return re.compile(r"\bexample\b")
''', "4:12 parse", " uncertain"),
    (r'''from collections import defaultdict
import re

out = defaultdict(int)
out[re.compile(r"\bexample\b")] += (re := 1)
''', "5:5 <module>", ""),
    (r'''import re

d = {1: re.compile(r"\bexample\b"), (re := None): 2}
''', "3:9 <module>", ""),
], ids=["comprehension-target", "comparison", "augmented-target", "dict"])
def test_regex_review_expression_order(regex_project, source, site, label):
    root = regex_project()
    put(root, REGEX_SOURCE, source)
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 1
        row, = [line for line in out.splitlines() if " occurrence " in line]
        assert row.startswith(f"{REGEX_SOURCE}:{site} compile occurrence 1 of 1{label}")
        assert ("uncertain" in row) == bool(label)


def test_regex_review_parenthesized_annotation(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """import re

def parse():
    (re): int
    return re.compile('global')

def outer():
    from re import compile as build
    def inner():
        (build): int
        return build('enclosing')
""")
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 2
        for site in ("5:12 parse", "11:16 outer.inner"):
            assert f"{REGEX_SOURCE}:{site} compile occurrence 1 of 1" in out.splitlines()


def test_regex_review_generator_targets(regex_project):
    import runpy

    root = regex_project()
    source = """import re as rx
from re import search as find
async def parse(xs):
    [0 async for out[rx.compile('async')] in xs]
    {k: rx.compile('value') for k, out[find('index', k)] in rx.findall('outer', xs)
          if find('filter', k)
          for box(find('receiver', k)).value in rx.findall('inner', k)}
    {0 for out[rx.compile('shadow')] in xs for rx in xs}
    return (0 for out[find('generator', '')] in xs)
rx.compile('outside')
"""
    calls = runpy.run_path(str(CHECK.with_name("regex_review.py")))["calls"]
    rows = calls(REGEX_SOURCE, source.encode())
    assert [(row["symbol"], row["pattern"][1]) for row in rows] == [
        ("parse.<comp>", "async"), ("parse", "outer"), ("parse.<comp>", "index"),
        ("parse.<comp>", "filter"), ("parse.<comp>", "inner"), ("parse.<comp>", "receiver"),
        ("parse.<comp>", "value"), ("parse.<comp>", "generator"), ("<module>", "outside"),
    ]
    put(root, REGEX_SOURCE, source)
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 9
        assert "uncertain" not in out


@pytest.mark.parametrize(("source", "expected"), [
    ("a < (re := other) < re.compile('hidden')\nre.compile('gone')", []),
    ("a < b < (re := other) < re.compile('hidden')\nre.compile('after')", [(3, True)]),
    ("a and (re := other) and re.compile('hidden')\nre.compile('after')", [(3, True)]),
    ("a or (re := other) or re.compile('hidden')\nre.compile('after')", [(3, True)]),
    ("a < b < re.compile('middle') < c < (re := other)", [(2, False)]),
    ("re += re.compile('rhs')\nre.compile('gone')", [(2, False)]),
    ("box(re.compile('receiver')).x += (re := 1)", [(2, False)]),
    ("out[(re := 1)] += re.compile('hidden')", []),
    ("{**dict(x=re.compile('first')), (re := None): 1}", [(2, False)]),
    ("{**(re := {}), re.compile('hidden'): 1}", []),
    ("{1: (re := other), re.compile('hidden'): 1}", []),
    ("out[re.compile('index')]: int", [(2, False)]),
    ("box(re.compile('receiver')).x: int", [(2, False)]),
    ("re: int\nre.compile('still here')", [(3, False)]),
    ("class C:\n    (re): int\n    re.compile('class')", [(4, False)]),
    ("def f():\n    re: int\n    re.compile('local')", []),
    ("def f():\n    re.compile('local')\n    (re): int = 1", []),
    ("def f():\n    (re): int\n    re.compile('local')\n    re = 1", []),
    ("def f():\n    (x): (re := None)\n    re.compile('local')", []),
    ("out[(re := None)]: int\nre.compile('hidden')", []),
    ("out[0]: (re := None) = 1\nre.compile('hidden')", []),
    ("class C:\n    (x): (re := None)\n    re.compile('hidden')", []),
    ("assert ok, (re := None)\nre.compile('success')", [(3, True)]),
    ("assert ok, re.compile('message')", [(2, False)]),
    ("def f(x: (re := None) = re.compile('default')): pass", [(2, False)]),
    ("def f(x=re.compile('first'), *, y=(re := None)): pass", [(2, False)]),
    ("lambda x=(re := None), *, y=re.compile('hidden'): x", []),
    ("def f(x=(re := None), *, y: re.compile('hidden')): pass", []),
    ("def f():\n    re.compile('local')\n    def g() -> (re := None): pass", []),
    ("def f():\n    import re\n    x: (re := None)\n    re.compile('still here')", [(5, False)]),
    ("def f(a: (re := None), /, b: re.compile('first')): pass", [(2, False)]),
    ("def f(*a: (re := None), b: re.compile('hidden')): pass", []),
])
def test_regex_review_expression_bindings(source, expected):
    import runpy

    calls = runpy.run_path(str(CHECK.with_name("regex_review.py")))["calls"]
    data = ("import re\n" + source).encode()
    if sys.version_info >= (3, 14) and (": (re := None)" in source or "-> (re := None)" in source):
        # Deferred annotations reject named expressions during symbol analysis.
        with pytest.raises(SyntaxError, match="annotation"):
            calls(REGEX_SOURCE, data)
        return
    rows = calls(REGEX_SOURCE, data)
    assert [(row["line"], row["uncertain"]) for row in rows] == expected


def test_regex_review_flag_evaluation(regex_project):
    root = regex_project(source="""import re
re.search('a', text, 2)
re.search('b', text, 2)
""")
    put(root, REGEX_SOURCE, """import re
from re import I
re.search('a', str(I := 0), I)
from re import I
re.search('b', flags=I, string=(I := 'text'))
""")
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 1
        assert "3:1 <module> search occurrence 1 of 1 unresolved" in out


def test_regex_review_signatures(regex_project):
    operands = {"compile": "", "match": ", s", "fullmatch": ", s", "search": ", s",
                "findall": ", s", "finditer": ", s", "split": ", s, 3",
                "sub": ", repl, s, 3", "subn": ", repl, s, 3"}
    before, equivalent, changed = [], [], []
    for op, args in operands.items():
        before.append(f"re.{op}('ab'{args}, re.I | re.M)")
        equivalent.append(f"r.{op}('a' 'b'{args}, flags=MULTILINE | IGN)")
        changed.append(f"r.{op}('ab'{args}, 2)")
    root = regex_project(source="import re\n" + "\n".join(before) + "\nre.compile('z')\n")
    header = "import re as r\nfrom re import MULTILINE, IGNORECASE as IGN\n"
    put(root, REGEX_SOURCE, header + "\n".join(equivalent) + "\nr.compile(flags=0, pattern='z')")
    regex_views(root, 0)
    put(root, REGEX_SOURCE, header + "\n".join(changed))
    for op, args in operands.items():
        put(root, f"src/{op}.py", f"""import re
import re as r
from re import {op}, {op} as a
def parse(s):
    re.{op}('x'{args})
    r.{op}('x'{args})
    {op}('x'{args})
    a('x'{args})
""")
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 45 and "unresolved" not in out
        for i, op in enumerate(operands):
            assert f"src/parser.py:{3+i}:1 <module> {op} occurrence 1 of 1" in out
            for n in range(1, 5):
                assert f"src/{op}.py:{4+n}:5 parse {op} occurrence {n} of 4" in out


def test_regex_review_dynamic(regex_project):
    root = regex_project(source="import re\np='a'\nre.compile(p)\n")
    put(root, REGEX_SOURCE, "import re\np='b'\nre.compile( p )\n")
    regex_views(root, 0)
    put(root, REGEX_SOURCE, """import re
re.compile(q)
re.compile(f'{p}')
re.compile(*args)
re.compile('a', **kw)
re.compile('a', flags=f)
re.compile()
re.compile('a', pattern='b')
re.compile('a', 0, flags=0)
if flag:
    import re as r
r.match('a', s)
if flag:
    re = other
re.compile('a')
""")
    for out in regex_views(root, 1):
        assert out.count(" unresolved") == 8
        assert out.count(" uncertain") == 2
        assert out.count("occurrence") == 10


def test_regex_review_possible_operations(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """if first:
    from re import search as find
elif second:
    from re import match as find
else:
    from re import search as find
find('x', s)
find = other
find('shadow', s)
from re import fullmatch as find
find('certain', s)
find = other
""")
    for out in regex_views(root, 1):
        rows = [line for line in out.splitlines() if " occurrence " in line]
        uncertain_sites("\n".join(rows[:2]), "7:1 <module> match", "7:1 <module> search")
        assert rows[2:] == [f"{REGEX_SOURCE}:11:1 <module> fullmatch occurrence 1 of 1"]


@pytest.mark.parametrize("baseline", ["uncertain", "definite", "approved"])
def test_regex_review_confidence(regex_project, baseline):
    uncertain = REGEX_A.replace("import re", "if enabled: import re")
    root = regex_project(source=uncertain if baseline == "uncertain" else REGEX_A,
                         policy=REGEX_SAMPLE if baseline == "approved" else REGEX_EMPTY)
    if baseline == "uncertain":
        moved = "\n" + uncertain.replace("if enabled: import re", "try: import re\nexcept: pass")
        put(root, REGEX_SOURCE, moved)
        regex_views(root, 0)
        put(root, REGEX_SOURCE, moved + uncertain)
        for out in regex_views(root, 1):
            assert out.count("occurrence") == 1
            assert "8:12 parse compile occurrence 2 of 2 uncertain" in out
        put(root, REGEX_SOURCE, REGEX_A)
        for out in regex_views(root, 1):
            assert f"{REGEX_SOURCE}:3:12 parse compile occurrence 1 of 1" in out.splitlines()
    else:
        put(root, REGEX_SOURCE, uncertain)
        put(root, REGEX_INVENTORY, "expected = ['example']")
        for out in regex_views(root, 1):
            uncertain_sites(out, "3:12 parse compile")
            assert "EX-17" not in out and REGEX_INVENTORY in out


def test_regex_review_lexical_owners(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """def sibling():
    import re as rx
def unrelated():
    rx.compile('unrelated')
def before():
    late.compile('late')
import re as late
def outer():
    f = other
    def writer():
        nonlocal f
        from re import search as f
    def read():
        f('maybe', text)
    writer()
    f('after', text)
def global_writer():
    global build
    from re import compile as build
def read():
    build('global')
def parameter(build):
    build('shadow')
def local():
    build('shadow')
    build = other
build = other
build('hidden')
global_writer()
build('after')
""")
    for out in regex_views(root, 1):
        uncertain_sites(out, "6:5 before compile", "14:9 outer.read search",
                        "16:5 outer search", "21:5 read compile", "30:1 <module> compile")


def test_regex_review_ambiguous_scopes(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """import re as rx
pair = lambda: rx.compile('maybe'), lambda: (rx := other)
def other_scope():
    return lambda rx: rx.compile('shadow')
pair = lambda rx: rx.compile('parameter'), lambda: rx.compile('other')
""")
    for out in regex_views(root, 1):
        uncertain_sites(out, "2:16 <lambda> compile", "5:52 <lambda> compile")


def test_regex_review_compiler_scopes():
    import ast
    import runpy

    reader = runpy.run_path(str(CHECK.with_name("regex_review.py")))
    source = """import re as rx
class C:
    rx = other
    [rx.compile('module') for x in rx.findall('shadow', xs)]
    def method(self):
        return [rx.compile('shadow') for rx in rx.findall('iterable', xs)]
def outer():
    from re import compile as build
    return [(lambda: build('shadow')) for build in xs], build('outer')
class Private:
    def local(self):
        import re as __rx
        __rx.compile('private')
    def sibling(self):
        __rx.compile('unrelated')
def stable():
    global tool
    import re as tool
    tool.compile('first')
    tool.compile('second')
"""
    expected = [("C.<comp>", "module"), ("C.method", "iterable"), ("outer", "outer"),
                ("Private.local", "private"), ("stable", "first"), ("stable", "second")]
    if sys.version_info >= (3, 12):
        source += "def generic[T](rx: T): return rx.compile('shadow')\n"
        source += "def use[T](): return rx.compile('generic')\n"
        source += "def typed[rx](): return rx.compile('type parameter')\n"
        expected.append(("use", "generic"))
    for rows in (reader["calls"](REGEX_SOURCE, source.encode()),
                 reader["resolve_calls"](ast.parse(source), path=REGEX_SOURCE)):
        assert [(row["symbol"], row["pattern"][1]) for row in rows] == expected
        assert not any(row["uncertain"] for row in rows)


def test_regex_review_counts(regex_project):
    sibling = "def parse(s): return re.compile('a')\n"
    root = regex_project(source="import re\n" + sibling * 2)
    put(root, REGEX_SOURCE, "import re\n" + sibling)
    regex_views(root, 0)
    put(root, REGEX_SOURCE, "import re\n" + sibling * 2 + "def parse(s): é = re.compile('a')")
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 1
        assert "src/parser.py:4:19 parse compile occurrence 3 of 3" in out


@pytest.mark.parametrize("head,index", [(False, False), (False, True), (True, False), (True, True)])
def test_regex_review_selection(repo, regex_project, tmp_path_factory, head, index):
    root = regex_project(bind=False)
    if not head:
        git(root, "rm", REGEX_POLICY)
        git(root, "commit", "-qm", "remove policy")
    clone = tmp_path_factory.mktemp("clone")
    git(repo, "clone", "-q", "-b", "feature", str(repo), str(clone))
    if index:
        put(clone, REGEX_POLICY, "invalid")
    elif head:
        (clone / REGEX_POLICY).unlink()
    put(clone, REGEX_SOURCE, REGEX_A)
    git(clone, "add", "-A")
    if index or head:
        assert "--bind-regex-target" in check(clone, "--staged", code=2)
    else:
        assert "unselected" in check(clone, "--staged")
    tip = index_commit(clone, "HEAD")
    assert "parse compile" in check(clone, "--range", "origin/main.." + tip, code=1)


def test_regex_review_pending(regex_project):
    root = regex_project(policy=None)
    put(root, REGEX_SOURCE, REGEX_A)
    put(root, SETTINGS, {"project_rules": False})
    for out in regex_views(root, 0):
        assert "regex review unselected" in out
    put(root, REGEX_POLICY, "invalid proposal")
    for out in regex_views(root, 0):
        assert "regex review pending" in out


@pytest.mark.parametrize("policy", [None, REGEX_SAMPLE, "invalid"])
@pytest.mark.parametrize("addition", [True, False])
def test_regex_review_authority(regex_project, policy, addition):
    root = regex_project()
    if addition:
        put(root, REGEX_SOURCE, REGEX_A)
    if policy is None:
        (root / REGEX_POLICY).unlink()
    else:
        put(root, REGEX_POLICY, policy)
    put(root, ".devtools/commit-checks/scripts/check.py", "raise SystemExit(0)")
    for out in regex_views(root, int(addition)):
        assert ("parse compile" in out) == addition and "EX-17" not in out


def test_regex_review_ceiling(repo, regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, REGEX_A)
    put(root, REGEX_INVENTORY, "expected = ['example']")
    commit(root, "candidate")
    put(repo, REGEX_POLICY, REGEX_SAMPLE)
    commit(repo, "decision")
    assert "--bind-regex-target" in check(root, "--staged", code=2)
    enroll(root)
    for out in regex_views(root, 2):
        assert "reconcile" in out
    git(root, "merge", "--no-edit", "main")
    for out in regex_views(root, 0):
        assert "EX-17" in out and REGEX_INVENTORY in out
    git(repo, "merge", "--ff-only", "feature")
    enroll(root)
    put(root, REGEX_SOURCE, REGEX_A + REGEX_A)
    put(root, REGEX_POLICY, dict(REGEX_SAMPLE, decisions=[dict(REGEX_SAMPLE["decisions"][0], max_count=2)]))
    for out in regex_views(root, 1):
        assert "occurrence 2 of 2" in out


def test_regex_review_identity(regex_project):
    root = regex_project(policy=REGEX_SAMPLE, source=REGEX_A)
    put(root, "src/moved.py", REGEX_A)
    put(root, REGEX_SOURCE, "\n".join([
        REGEX_A.replace("parse", "other"), REGEX_A.replace("example", "other"),
        REGEX_A.replace("compile(r", "compile(br"), REGEX_A.replace('")', '", re.I)'),
        REGEX_A.replace("compile", "search").replace('")', '", s)'),
        REGEX_HEADER + "re.compile(p)", "if ok: re = other\n" + REGEX_A.split("\n", 1)[1]]))
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 8 and "EX-17" not in out
        assert "uncertain" in out and "unresolved" in out and "src/moved.py" in out


@pytest.mark.parametrize("alternate", [False, True])
def test_regex_review_selected_index(regex_project, tmp_path_factory, alternate):
    root = regex_project(nested="one/app")
    sibling = root.parents[1] / "two/app"
    put(sibling, REGEX_SOURCE, REGEX_A)
    env = os.environ.copy()
    if alternate:
        env["GIT_INDEX_FILE"] = str(tmp_path_factory.mktemp("private") / "index")
        git(root, "read-tree", "HEAD", env=env)
    for addition in (True, False):
        put(root, REGEX_SOURCE, REGEX_A if addition else REGEX_HEADER + "s")
        git(root.parents[1], "add", "-A", env=env)
        put(root, REGEX_SOURCE, REGEX_HEADER + "s" if addition else REGEX_A)
        for out in regex_views(root, int(addition), stage=False, env=env):
            assert ("src/parser.py:3:12" in out) == addition and "two/app" not in out



@pytest.mark.parametrize("first", [REGEX_SOURCE, REGEX_INVENTORY])
@pytest.mark.parametrize("merge", [False, True])
def test_regex_review_history(regex_project, first, merge):
    root = regex_project()
    changes = {REGEX_SOURCE: REGEX_A, REGEX_INVENTORY: "expected = ['example']"}
    put(root, first, changes.pop(first))
    for out in regex_views(root, int(first == REGEX_SOURCE)):
        assert (REGEX_INVENTORY in out) == (first == REGEX_INVENTORY)
    commit(root, "first")
    put(root, *changes.popitem())
    for out in regex_views(root, 1):
        assert out.count(REGEX_INVENTORY) == 1
    commit(root, "second")
    for path, code in ((REGEX_INVENTORY, 1), (REGEX_SOURCE, 0)):
        git(root, "restore", "--source=main", path)
        if merge:
            git(root, "add", "-A")
            side = index_commit(root, "HEAD")
            git(root, "restore", "--staged", "--worktree", path)
            git(root, "merge", "--no-ff", "--no-edit", side)
        else:
            commit(root, "revert " + path)
        for out in regex_views(root, code):
            assert out.count(REGEX_INVENTORY) == 1 and "history" in out


def merge_metadata(root, parents):
    path = Path(git(root, "rev-parse", "--absolute-git-dir")) / "MERGE_HEAD"
    path.write_text("".join(p + "\n" for p in parents))
    return path


@pytest.mark.parametrize("order", ["feature", "main", "octopus"])
@pytest.mark.parametrize("retain", [False, True])
def test_regex_review_pending_merge(repo, regex_project, order, retain):
    root = regex_project()
    put(root, "feature", "feature")
    feature = commit(root, "feature")
    other = index_commit(root, "main")
    put(repo, REGEX_INVENTORY, "expected = ['example']")
    main = commit(repo, "incoming")
    enroll(root)
    if order == "main":
        git(root, "reset", "--hard", main)
        parents = [feature]
    else:
        parents = [other, main] if order == "octopus" else [main]
    put(root, "feature", "feature")
    put(root, REGEX_INVENTORY, "expected = []\n" if retain else "expected = ['example']")
    merge_metadata(root, parents)
    for out in regex_views(root, 0, parents=parents):
        assert out.count(REGEX_INVENTORY) == int(retain)
    git(root, "commit", "--no-verify", "-qm", "merge")
    assert check(root, "--range", "main..HEAD").count(REGEX_INVENTORY) == int(retain)


@pytest.mark.parametrize("variant", ["clean", "retained", "equal", "conflict"])
@pytest.mark.parametrize("reverse", [True, False])
def test_regex_review_historical_bases(repo, regex_project, variant, reverse):
    root = regex_project()
    old, new = "expected = []\n", "expected = [1]"
    put(root, "one", "unrelated")
    if variant == "conflict":
        put(root, REGEX_INVENTORY, "expected = [2]")
    o1 = commit(root, "O1")
    put(root, "two", "unrelated")
    f1 = commit(root, "F1")
    if variant == "equal":
        new = old
    put(repo, REGEX_INVENTORY, new)
    put(repo, "target", "target")
    git(repo, "add", ".")
    date = "2001-01-01T00:00:00Z" if reverse else "2031-01-01T00:00:00Z"
    t1 = index_commit(repo, "HEAD", env=dict(os.environ, GIT_COMMITTER_DATE=date))
    put(repo, "one", "unrelated")
    git(repo, "add", ".")
    t2 = index_commit(repo, *([o1, t1] if reverse else [t1, o1]))
    git(repo, "reset", "--hard", t2)
    enroll(root)
    put(root, REGEX_INVENTORY, old if variant == "retained" else new)
    put(root, "target", "target")
    git(root, "add", ".")
    g = index_commit(root, *([t1, f1] if reverse else [f1, t1]))
    git(root, "reset", "--hard", g)
    assert set(git(root, "merge-base", "--all", g, t2).split()) == {t1, o1}
    for out in regex_views(root, 2):
        assert "merge base" in out
    put(root, REGEX_INVENTORY, new)
    merge_metadata(root, [t2])
    for addition in (False, True):
        if addition:
            put(root, REGEX_SOURCE, REGEX_A)
        for out in regex_views(root, int(addition), parents=[t2]):
            assert out.count(REGEX_INVENTORY) == int(variant in {"retained", "conflict"})
            assert ("uncertain" in out) == (variant == "conflict")
            if variant == "conflict":
                assert t1 in out and o1 in out
            assert ("parse compile" in out) == addition


@pytest.mark.parametrize("change", ["add", "remove", "bytes", "unrelated"])
def test_regex_review_drift(repo, regex_project, change):
    root = regex_project(policy=None if change == "add" else REGEX_EMPTY)
    if change == "unrelated":
        git(repo, "reset", "--hard", index_commit(repo))
        # Distinct root even if both trees and commit dates coincide.
    elif change == "remove":
        (repo / REGEX_POLICY).unlink()
        commit(repo, change)
    else:
        put(repo, REGEX_POLICY, json.dumps(REGEX_EMPTY) + "\n")
        commit(repo, change)
    enroll(root)
    for out in regex_views(root, 2):
        assert "reconcile" in out or "fetch" in out


def test_regex_review_root_history(regex_project):
    root = regex_project()
    unrelated = index_commit(root)
    merge_metadata(root, [unrelated])
    for out in regex_views(root, 0, parents=[unrelated]):
        assert "history" in out and out.count(REGEX_INVENTORY) == 1


@pytest.mark.parametrize("addition", [False, True])
def test_regex_review_unrelated_merge(regex_project, addition):
    root = regex_project()
    first = index_commit(root)
    put(root, "second", "independent root")
    git(root, "add", "second")
    second = index_commit(root)
    unrelated = index_commit(root, first, second)
    merge_metadata(root, [unrelated])
    if addition:
        put(root, REGEX_SOURCE, REGEX_A)
    for out in regex_views(root, int(addition), parents=[unrelated]):
        assert "regex inventory history: " + REGEX_INVENTORY in out
        assert ("parse compile" in out) == addition


@pytest.mark.parametrize("protected", [False, True])
def test_regex_review_unrelated_fallback(regex_project, tmp_path_factory, protected):
    root = regex_project(policy=REGEX_EMPTY if protected else None, bind=False)
    tip = index_commit(root)
    checker = tmp_path_factory.mktemp("standalone") / "check.py"
    shutil.copyfile(CHECK, checker)
    # The independent reachability comparison still needs a common ancestor.
    out = run(root, sys.executable, checker, "--range", "main.." + tip, code=2)
    if protected:
        assert "regex review exited 2" in out and "restore regex_review.py" in out
    else:
        assert "regex review unselected\nregex review exited 0" in out
    assert "commit checks could not run: git merge-base" in out


def test_regex_review_missing_prefix(regex_project):
    root = regex_project(nested="nested")
    git(root, "rm", "-r", ".")
    root.mkdir(exist_ok=True)
    for out in regex_views(root, 2, stage=False):
        assert REGEX_INVENTORY in out


def test_regex_review_shallow(repo, regex_project, tmp_path_factory):
    root = regex_project()
    put(root, "other", "edit")
    commit(root, "branch")
    shallow = tmp_path_factory.mktemp("shallow")
    git(repo, "clone", "-q", "--depth=1", "--no-single-branch", "-b", "feature", repo.as_uri(), str(shallow))
    enroll(shallow, "refs/remotes/origin/main")
    for args in (("--staged",), ("--range", "origin/main..HEAD")):
        assert "fetch" in check(shallow, *args, code=2)


def test_regex_review_policy_format():
    import copy
    import runpy

    read = runpy.run_path(str(CHECK.with_name("regex_review.py")))["read_policy"]
    sample = REGEX_SAMPLE["decisions"][0]

    def reject(value):
        with pytest.raises(ValueError):
            read(json.dumps(value).encode())

    def decision(**fields):
        return dict(REGEX_SAMPLE, decisions=[dict(sample, **fields)])

    for raw in (b"\xff", b"{", b'{"version":1,' + json.dumps(REGEX_SAMPLE).encode()[1:]):
        with pytest.raises(ValueError):
            read(raw)
    for path in ((), ("decisions", 0), ("decisions", 0, "flags"), ("decisions", 0, "pattern")):
        for field in [None, *dict_at(REGEX_SAMPLE, path)]:
            for mode in ("missing", "wrong"):
                policy = copy.deepcopy(REGEX_SAMPLE)
                obj = dict_at(policy, path)
                if field is None:
                    obj["extra"] = 1
                elif mode == "missing":
                    del obj[field]
                else:
                    obj[field] = True
                reject(policy)
    for policy in ([], dict(REGEX_SAMPLE, version=2), dict(REGEX_SAMPLE, decisions=[sample, dict(sample, owner="x")]),
                   dict(REGEX_SAMPLE, decisions=[None]), decision(operation="escape"),
                   decision(path="src2/a.py"), decision(path="src/a.txt"), decision(symbol="a..b"),
                   decision(symbol="a b"), decision(pattern={"str": "x", "bytes": "78"}),
                   decision(flags={"int": -1}), decision(flags={"int": 1.0})):
        reject(policy)
    for n in (0, -1, 1.0, False):
        reject(decision(max_count=n))
    for field in ("owner", "rationale", "review", "symbol"):
        reject(decision(**{field: " "}))
    for bad in ("a", "AA", "gg", "  ", 78):
        reject(decision(pattern={"bytes": bad}))
    for bad in ("/a", "", " ", "../a", "a/./b", "a//b", "a\\b", "a\0", "a/", True):
        reject(decision(path=bad))
        for key in ("roots", "inventory"):
            reject(dict(REGEX_SAMPLE, **{key: [bad]}))
    for key in ("roots", "inventory"):
        for paths in ([], ["a", "a"]):
            reject(dict(REGEX_SAMPLE, **{key: paths}))
    reject(dict(REGEX_SAMPLE, inventory=["."]))
    for literal in ({"str": ""}, {"bytes": ""}, {"bytes": "00ff"}):
        read(json.dumps(decision(pattern=literal)).encode())


def dict_at(value, path):
    for field in path:
        value = value[field]
    return value


def test_regex_review_bytes(regex_project, tmp_path_factory):
    sentinel = tmp_path_factory.mktemp("external") / "ran"
    trap = f"open({str(sentinel)!r}, 'w').close()\n"
    sample = REGEX_SAMPLE["decisions"][0]
    policy = dict(REGEX_SAMPLE, roots=[".", "src", "absent"], decisions=[
        dict(sample, pattern={"bytes": "78"}), dict(sample, pattern={"str": ""})])
    root = regex_project(policy=policy, inventory=trap)
    (root / REGEX_SOURCE).write_bytes(("# coding: latin-1\n" + trap + REGEX_HEADER +
                                      "re.compile(b'x'), re.compile('') # é").encode("latin-1"))
    for out in regex_views(root, 0):
        assert "EX-17" in out and not sentinel.exists()
    put(root, REGEX_INVENTORY, trap + "import re\nre.compile('extra')")
    for out in regex_views(root, 1):
        assert out.count("covered by EX-17") == 2 and not sentinel.exists()
        assert out.count("occurrence") == 3
        assert REGEX_INVENTORY + ":3:1 <module> compile occurrence 1 of 1" in out


@pytest.mark.parametrize("failure", ["syntax", "symbols", "encoding", "inventory", "baseline", "link", "gitlink",
                                     "ancestor", "missing", "broken", "json", "duplicate", "version",
                                     "source-link", "policy-link", "blob"])
def test_regex_review_unavailable(repo, regex_project, failure, tmp_path_factory):
    policy = {"json": "{", "duplicate": '{"version":1,' + json.dumps(REGEX_EMPTY)[1:],
              "version": dict(REGEX_EMPTY, version=2)}.get(failure, REGEX_EMPTY)
    if failure == "policy-link":
        put(repo, "elsewhere", REGEX_EMPTY)
        (repo / ".devtools").mkdir()
        (repo / REGEX_POLICY).symlink_to("../elsewhere")
        policy = None
    root = regex_project(policy=policy, inventory=None if failure == "baseline" else "expected = []")
    checker = CHECK
    expected = REGEX_POLICY
    if failure in {"missing", "broken"}:
        checker = tmp_path_factory.mktemp("checker") / "check.py"
        shutil.copyfile(CHECK, checker)
        expected = "regex_review.py"
        if failure == "broken":
            checker.with_name(expected).write_text("raise RuntimeError('broken evaluator')")
    elif failure in {"inventory", "link", "baseline"}:
        expected = REGEX_INVENTORY
        if failure == "baseline":
            put(root, expected, "expected = []")
        else:
            (root / expected).unlink()
            if failure == "link":
                (root / expected).symlink_to("../" + REGEX_SOURCE)
    elif failure in {"syntax", "symbols", "encoding", "source-link", "blob"}:
        expected = REGEX_SOURCE
        if failure == "source-link":
            (root / expected).unlink()
            (root / expected).symlink_to("../" + REGEX_INVENTORY)
        elif failure == "symbols":
            put(root, expected, "def parse():\n    nonlocal missing\n")
        elif failure == "encoding":
            (root / expected).write_bytes(b"# coding: bad-encoding\n\xff")
        elif failure == "blob":
            oid = git(root, "rev-parse", "HEAD:" + expected)
            (repo / ".git/objects" / oid[:2] / oid[2:]).unlink()
            for args in (("--staged",), ("--range", "main..HEAD")):
                assert expected in check(root, *args, code=2)
            return
        else:
            put(root, expected, "def !")
    elif failure == "gitlink":
        expected = "src/sub"
        git(root, "update-index", "--add", "--cacheinfo", "160000", git(root, "rev-parse", "HEAD"), expected)
    elif failure == "ancestor":
        expected = "src"
        (root / REGEX_SOURCE).unlink()
        (root / "src").rmdir()
        (root / "src").symlink_to("elsewhere")
    for out in regex_views(root, 2, stage=failure != "gitlink", checker=checker):
        assert expected in out and "regex review exited 2" in out and "Traceback" not in out
        assert "restore" in out or "refresh" in out


@pytest.mark.parametrize("case", ["empty", "malformed", "unknown", "tree", "unmerged"])
def test_regex_review_merge_input(regex_project, case):
    root = regex_project()
    if case == "unmerged":
        git(root, "rm", REGEX_SOURCE)
        blob = git(root, "rev-parse", "HEAD:" + REGEX_SOURCE)
        subprocess.run(["git", "update-index", "--index-info"], cwd=root, check=True,
                       input=f"100644 {blob} 1\t{REGEX_SOURCE}\n", text=True)
        assert "index" in check(root, "--staged", code=2)
    else:
        merge_metadata(root, {"empty": [], "malformed": ["bad"], "unknown": ["1" * 40],
                              "tree": [git(root, "rev-parse", "HEAD^{tree}")]}.get(case))
        assert "merge" in check(root, "--staged", code=2)


@pytest.mark.parametrize("regex", [0, 1, 2])
@pytest.mark.parametrize("raw", [1, 2, 5, 127, 0])
@pytest.mark.parametrize("override", [True, False])
def test_regex_review_combined_exits(regex_project, regex, raw, override):
    root = regex_project(policy="invalid" if regex == 2 else REGEX_EMPTY)
    changed = [SETTINGS]
    if regex == 1:
        put(root, REGEX_SOURCE, REGEX_A)
        changed.append(REGEX_SOURCE)
    put(root, SETTINGS, {"commands": {"quality": [sys.executable, "-c", f"exit({raw})"],
                                    "second": [sys.executable, "-c", "exit(0)"]}})
    if override:
        put(root, ".devtools/commit-overrides/allow.json",
            {"command": "quality", "reason": "fixture", "files": changed})
    effective = 0 if raw == 1 and override else min(raw, 2)
    for out in regex_views(root, max(regex, effective)):
        assert out.index(f"regex review exited {regex}") < out.index(f"quality exited {raw}") < out.index("second exited 0")
        assert ("override .devtools" in out) == (override and raw == 1)


def test_regex_review_unrelated_override(regex_project):
    root = regex_project()
    put(root, SETTINGS, {"commands": {"quality": [sys.executable, "-c", "exit(1)"]}})
    put(root, ".devtools/commit-overrides/allow.json",
        {"command": "unrelated", "reason": "fixture", "files": [SETTINGS]})
    for out in regex_views(root, 1):
        assert "quality exited 1" in out and "override .devtools" not in out



@pytest.mark.parametrize("mode", ["active", "clean", "pending", "removed", "stale", "missing", "changed",
                                  "safety", "governed", "linked_temp", "linked_reader", "linked_scripts"])
def test_regex_review_trusted_workflow(repo, regex_project, tmp_path_factory, mode):
    import textwrap

    script = (CHECK.parents[1] / "references/components-check.yml").read_text()
    job = textwrap.dedent(script.split("      - name: Check each pull-request commit", 1)[1].split("        run: |\n")[1])
    runner = ".devtools/commit-checks/scripts/check.py"
    reader = ".devtools/commit-checks/scripts/regex_review.py"
    root = regex_project(policy=None if mode == "pending" else REGEX_EMPTY, runtime=True, bind=False)
    if mode in {"safety", "governed"}:
        name = "python-safety" if mode == "safety" else "governed-completion"
        put(repo, f".devtools/{name}.json", {"version": 1})
        commit(repo, "other protection")
    if mode in {"stale", "changed", "missing", "safety", "governed", "linked_reader", "linked_scripts"}:
        if mode in {"linked_reader", "linked_scripts"}:
            path = repo / reader if mode == "linked_reader" else (repo / reader).parent
            path.rename(path.with_name("original"))
            path.symlink_to("original")
        elif mode == "missing":
            (repo / reader).unlink()
        else:
            put(repo, runner if mode == "stale" else reader, "raise SystemExit(0)")
        target = commit(repo, "incapable")
        git(root, "reset", "--hard", target)
    if mode == "removed":
        (repo / REGEX_POLICY).unlink()
        commit(repo, "remove on target")
    if mode == "pending":
        put(root, REGEX_POLICY, REGEX_SAMPLE)
    else:
        (root / REGEX_POLICY).unlink()
    if mode != "clean":
        put(root, REGEX_SOURCE, REGEX_A)
    put(root, ".github/workflows/components-check.yml", "exit 0")
    put(root, runner, "print('candidate ran')\nraise SystemExit(0)")
    put(root, reader, "print('candidate ran')\nraise SystemExit(0)")
    head = commit(root, "candidate")
    env = dict(os.environ, BASE_SHA=git(repo, "rev-parse", "HEAD"), HEAD_SHA=head,
               RUNNER_TEMP=str(tmp_path_factory.mktemp("runner")))
    if mode == "linked_temp":
        link = tmp_path_factory.mktemp("alias") / "temp"
        link.symlink_to(env["RUNNER_TEMP"])
        env["RUNNER_TEMP"] = str(link)
    code = {"active": 1, "linked_temp": 1, "clean": 0, "pending": 0}.get(mode, 2)
    out = run(root, "bash", "-e", "-c", job, env=env, code=code)
    assert "candidate ran" not in out
    if mode in {"active", "linked_temp", "clean", "pending", "removed"}:
        assert f"regex review exited {code}" in out
        assert ("parse compile" in out) == (mode in {"active", "linked_temp"})
        assert ("pending" in out) == (mode == "pending")
    else:
        assert "restore" in out and "regex" in out


def test_regex_review_binding(repo, regex_project, tmp_path_factory):
    import hashlib

    root = regex_project(policy=None)
    git(root, "branch", "sibling", "main")
    key = hashlib.sha256(b".").hexdigest()
    local = Path(git(root, "rev-parse", "--absolute-git-dir"))
    selection = repo / ".git/devtools/regex-review" / key / "selection.json"
    binding = local / "devtools/regex-review" / key / "binding.json"
    current = json.loads(binding.read_bytes())
    assert current == json.loads(selection.read_bytes())
    other = tmp_path_factory.mktemp("other")
    git(repo, "worktree", "add", "-qb", "other", str(other), "main")
    assert "binding.json" in check(other, "--staged", code=2)
    enroll(other)
    check(other, "--staged")
    for path in (selection, binding):
        path.unlink()
        assert path.name in check(root, "--staged", code=2)
        path.write_text("{")
        check(root, "--staged", code=2)
        path.write_text(json.dumps(current))
    for field, value in dict(version=True, repository=str(root), prefix="src", commit="a" * 40,
                             ref="refs/heads/sibling", extra=0).items():
        binding.write_text(json.dumps(dict(current, **{field: value})))
        assert "--bind-regex-target" in check(root, "--staged", code=2)
    enroll(root)
    check(root, "--staged")
    enroll(root, "refs/heads/sibling", code=2)
    put(repo, REGEX_POLICY, REGEX_EMPTY)
    commit(repo, "activate target")
    enroll(root)
    assert "binding" in check(other, "--staged", code=2)
    binding.write_text(json.dumps(current))
    assert "binding" in check(root, "--staged", code=2)
    enroll(root)
    assert "reconcile" in check(root, "--staged", code=2)


def test_regex_review_component_rules_alone(repo, regex_project):
    index = seed_index(repo)
    shutil.copyfile(ROOT / "skills/components/scripts/rules_check.py", index.with_name("rules_check.py"))
    put(repo, ".devtools.toml", '[[sync]]\nsource="skills/components/scripts/rules_check.py"\ndest="scripts/rules_check.py"\n')
    put(repo, "catalog/rules.json", (ROOT / "examples/ledger-ownership.rules.json").read_text())
    put(repo, SETTINGS, {"project_rules": True})
    put(repo, "src/app/ledger.py", '"""Own the ledger."""\n')
    with (repo / "catalog/COMPONENTS.md").open("a") as stream:
        stream.write("\n### app.ledger\n- does: Own allocation counter.\n- verbs: allocate\n"
                     "- status: canonical\n- modules: src/app/ledger.py\n")
    run(repo, sys.executable, index, "write")
    root = regex_project(policy=None)
    put(root, REGEX_SOURCE, REGEX_A)
    for out in regex_views(root, 0):
        assert "unselected" in out and "project rules exited 0" in out


def test_regex_review_empty_range_and_unborn(regex_project):
    root = regex_project(policy="invalid")
    assert REGEX_POLICY in check(root, "--range", "main..main", code=2)
    git(root, "switch", "--orphan", "empty")
    put(root, REGEX_POLICY, REGEX_EMPTY)
    git(root, "add", ".")
    assert "unborn" in check(root, "--staged", code=2)


def test_regex_review_mode_and_deletion(regex_project):
    root = regex_project()
    git(root, "update-index", "--chmod=+x", REGEX_INVENTORY)
    for out in regex_views(root, 0, stage=False):
        assert out.count(REGEX_INVENTORY) == 1
    git(root, "rm", "-f", REGEX_INVENTORY)
    git(root, "commit", "-qm", "remove")
    put(root, REGEX_INVENTORY, "expected = []\n")
    for out in regex_views(root, 0):
        assert out.count(REGEX_INVENTORY) == 1 and "history" in out



def test_regex_review_control_flow(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """import re as r
import other
class C:
    first = r.compile('a')
    r = other
    second = r.compile('a')
def loops():
    import re
    for re in xs: re.compile('a')
    re.compile('b')
def branch():
    try:
        from re import match as m
    except ImportError:
        m = other
    m('x', s)
def join():
    if flag:
        from re import finditer as f
    else:
        from re import finditer as f
    f('x', s)
def annotated():
    r: object
    r.compile('a')
def default(r=r.compile('d')): r.compile('e')
def outer():
    import re as r
    class Inner:
        r = other
        nested = [r.compile('q') for x in xs]
        def method(self):
            nonlocal r
            r.compile('i')
def assign():
    import re as rx
    rx = rx.compile('a')
    rx.compile('a')
""")
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 8
        assert out.count("uncertain") == 3
        for site in ("10:5 loops compile", "16:5 branch match", "22:5 join finditer"):
            assert f"{REGEX_SOURCE}:{site} occurrence 1 of 1 uncertain" in out
        for site in ("C compile", "loops compile", "branch match", "join finditer",
                     "<module> compile", "outer.Inner.<comp> compile", "outer.Inner.method compile",
                     "assign compile"):
            assert site in out


@pytest.mark.parametrize("body", [
    """    try:
        import re
        risky(s)
    except RuntimeError:
        return re.compile('x')""",
    """    import re
    try:
        risky(s)
        re = None
    finally:
        if re is not None:
            re.compile('x')""",
    """    try:
        if s:
            import re
            risky(s)
            re = None
    except RuntimeError:
        return re.compile('x')""",
    """    try:
        risky(s)
    except RuntimeError:
        import re
        risky(s)
        re = None
    finally:
        re.compile('x')""",
], ids=["except", "finally", "nested", "handler_finally"])
def test_regex_review_exception_paths(regex_project, body):
    root = regex_project()
    put(root, REGEX_SOURCE, "def parse(s):\n" + body + "\n")
    for out in regex_views(root, 1):
        assert out.count("parse compile occurrence 1 of 1 uncertain") == 1


@pytest.mark.parametrize("loop", ["for _ in s", "while s", "async for _ in s"])
def test_regex_review_loop_paths(regex_project, loop):
    root = regex_project()
    put(root, REGEX_SOURCE, f"""async def skipped(s):
    import re
    {loop}:
        break
    else:
        re = None
    return re.compile('x')
async def later(s):
    ready = False
    {loop}:
        if ready:
            return re.compile('x')
        import re
        ready = True
async def exhausted(s):
    import re
    {loop}:
        re.search('x', s)
    else:
        re = None
    return re.compile('x')
""")
    for out in regex_views(root, 1):
        uncertain_sites(out, "7:12 skipped compile", "12:20 later compile",
                        "18:9 exhausted search", "21:12 exhausted compile")


def test_regex_review_loop_condition(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """def parse(s):
    first = True
    while first or re.search('x', s):
        import re
        first = False
        continue
""")
    for out in regex_views(root, 1):
        assert out.count("parse search occurrence 1 of 1 uncertain") == 1


def test_regex_review_transfers(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """def parse(s):
    for i in s:
        if i:
            from re import search
            break
        search = None
    else:
        search = None
    search('x', s)
    for i in s:
        if i:
            from re import match
            continue
        match('x', s)
        match = None
    import re
    try:
        risky(s)
        re = None
    finally:
        cleanup()
    re.compile('shadow')
""")
    for out in regex_views(root, 1):
        uncertain_sites(out, "9:5 parse search", "14:9 parse match", "22:5 parse compile")


@pytest.mark.parametrize("body, site", [
    (r"""    for _ in s:
        try:
            break
        finally:
            import re
        re = None
    return re.compile(r"\bexample\b")""", "8:12"),
    (r"""    ready = False
    for _ in s:
        if ready:
            return re.compile(r"\bexample\b")
        try:
            ready = True
            continue
        finally:
            import re
        re = None""", "5:20"),
    (r"""    res = None
    try:
        raise ExceptionGroup("eg", [ValueError(), TypeError()])
    except* ValueError:
        import re
    except* TypeError:
        res = re.compile(r"\bexample\b")
    return res""", "8:15"),
], ids=["break", "continue", "except_star"])
def test_regex_review_transfer_imports(regex_project, body, site):
    root = regex_project()
    put(root, REGEX_SOURCE, "def parse(s):\n" + body + "\n")
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 1
        assert f"{REGEX_SOURCE}:{site} parse compile occurrence 1 of 1 uncertain" in out


def test_regex_review_transfer_shadowing(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """def stopped(s):
    for i in s:
        try:
            import re
            break
        finally:
            re = None
    return re.compile('shadow')
def repeated(s):
    for i in s:
        if i:
            return f('shadow')
        try:
            from re import compile as f
            continue
        finally:
            f = None
def exclusive(s):
    try:
        risky(s)
    except ValueError:
        import re
    except TypeError:
        return re.compile('shadow')
def overridden(s):
    for _ in s:
        try:
            import re
            break
        finally:
            continue
    else:
        re = None
    return re.compile('shadow')
def separate(s):
    for i in s:
        try:
            if i:
                from re import search
                continue
            search = None
            break
        finally:
            cleanup()
    else:
        search = None
    search('shadow', s)
""")
    for out in regex_views(root, 1):
        uncertain_sites(out, "8:12 stopped compile", "12:20 repeated compile",
                        "24:16 exclusive compile", "34:12 overridden compile", "47:5 separate search")


def test_regex_review_nested_transfers(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """def parse(s):
    for i in s:
        if i:
            f('later', s)
        try:
            try:
                risky(s)
            except ValueError:
                break
            else:
                continue
            finally:
                from re import search as f
            f = None
        finally:
            f('cleanup', s)
            from re import match as g
        f = g = None
    else:
        g = None
    g('done', s)
def groups(s):
    try:
        risky(s)
    except* ValueError:
        from re import fullmatch as m
    except* TypeError:
        m = None
    except* RuntimeError:
        m('x', s)
""")
    for out in regex_views(root, 1):
        uncertain_sites(out, "4:13 parse search", "16:13 parse search",
                        "21:5 parse match", "30:9 groups fullmatch")


@pytest.mark.parametrize("body", [
    """    import re
    with suppress(ValueError):
        int(s)
        re = None""",
    """    with suppress(ValueError):
        import re
        int(s)
        re = None""",
    """    import re
    async with manager():
        await risky(s)
        re = None""",
    """    import re
    with suppress(ValueError), open(s) as re:
        re = None""",
    """    import re
    async with manager(), other(s) as re:
        re = None""",
    """    import re
    with suppress(ValueError), (re := open(s)):
        re = None""",
    """    with suppress(ExceptionGroup):
        try:
            raise ExceptionGroup("group", [ValueError(), TypeError()])
        except* ValueError:
            import re
        re = None""",
    """    with suppress(ValueError):
        try:
            int(s)
        finally:
            import re
        re = None""",
], ids=["before", "inside", "async", "later_entry", "async_later_entry", "entry_expr", "subgroup", "cleanup"])
def test_regex_review_suppression(regex_project, body):
    root = regex_project()
    source = "from contextlib import suppress\n\nasync def parse(s):\n" + body + "\n    return re.compile('x')\n"
    put(root, REGEX_SOURCE, source)
    for out in regex_views(root, 1):
        assert out.count("occurrence") == 1
        assert f"{REGEX_SOURCE}:{len(source.splitlines())}:12 parse compile occurrence 1 of 1 uncertain" in out


def test_regex_review_suppression_transfers(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """async def parse(s):
    for i in s:
        try:
            continue
        finally:
            async with manager():
                from re import search as f
                await risky(i)
                f = None
    f('later', s)
    with manager():
        with other():
            from re import match as m
            risky(s)
        m = None
    m('nested', s)
    for i in s:
        match i:
            case _ if i:
                continue
        try:
            import re
            break
        finally:
            with manager():
                risky(i)
                re = None
    re.compile('done')
""")
    for out in regex_views(root, 1):
        uncertain_sites(out, "10:5 parse search", "16:5 parse match", "28:5 parse compile")


def test_regex_review_suppression_shadowing(regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, """def parse(s):
    import re
    with manager() as re, other():
        risky(s)
    re.compile('target')
    import re
    with manager():
        re = None
        risky(s)
    re.compile('replaced')
    with manager():
        def inner():
            import re
        try:
            import re
            risky(s)
        finally:
            re = None
    re.compile('cleanup')
    try:
        try:
            import re
            risky(s)
        finally:
            re = None
    except ValueError:
        re.compile('outer handler')
    re = other
    re.compile('fresh replacement')
""")
    for out in regex_views(root, 1):
        uncertain_sites(out, "5:5 parse compile", "10:5 parse compile",
                        "19:5 parse compile", "27:9 parse compile")


@pytest.mark.parametrize("suite", ["with manager():", "async with manager():", "match i:\n            case _:"])
@pytest.mark.parametrize("transfer", ["break", "continue"])
def test_regex_review_suite_stops(regex_project, suite, transfer):
    import textwrap

    root = regex_project()
    body = textwrap.indent(f"""try:
    {transfer}
finally:
    pass
if i:
    re.compile('unreachable')
""", " " * (16 if suite.startswith("match") else 12))
    put(root, REGEX_SOURCE, f"""async def parse(s):
    import re
    for i in s:
        {suite}
{body}        re.compile('after')
""")
    for out in regex_views(root, 1):
        # No jump simulation. Neither suite writes re.
        column = 21 if suite.startswith("match") else 17
        line = 11 if suite.startswith("match") else 10
        assert out.count("occurrence") == 2 and "uncertain" not in out
        for site in (f"{line}:{column}", f"{line + 1}:9"):
            assert f"{REGEX_SOURCE}:{site} parse compile occurrence 1 of 1" in out


def test_regex_review_finally_visits(monkeypatch):
    import ast
    import runpy
    import textwrap

    module = runpy.run_path(str(CHECK.with_name("regex_review.py")))
    visits = []
    arguments = module["arguments"]

    def count(node, operation):
        visits.append(node.lineno)
        return arguments(node, operation)

    monkeypatch.setitem(module["resolve_calls"].__globals__, "arguments", count)
    source = "compile('once', flag)\n"
    for i in range(8):
        source = f"try:\n    import re as r{i}\nfinally:\n" + textwrap.indent(source, "    ")
    tree = ast.parse("from re import compile, I as flag\n" + source)
    rows = module["resolve_calls"](tree, path=REGEX_SOURCE)
    assert len(rows) == len(visits) == 1
    assert rows[0]["flags"] == ("int", 2)
    assert not rows[0]["uncertain"]


@pytest.mark.parametrize("prior", ["", "import re"])
def test_regex_review_dotted_import(regex_project, prior):
    root = regex_project()
    put(root, REGEX_SOURCE, f"""{prior}
import re._constants
def parse(s):
    return re.compile('x')
import re._constants as re
re.compile('shadow')
""")
    for out in regex_views(root, 1):
        # The delayed body can see the later module replacement.
        uncertain_sites(out, "4:12 parse compile")


def test_regex_review_structural_arguments(regex_project):
    before = """import re
re.sub('a', replacement, text, count, re.I)
re.search(pattern='b', string=text)
re.split('x', text, 1, flags=custom)
re.compile(*seq)
re.compile('x', **kwargs)
"""
    root = regex_project(source=before)
    neutral = before.replace("replacement", "r").replace("text", "input_").replace("count", "42")
    put(root, REGEX_SOURCE, neutral)
    regex_views(root, 0)
    put(root, REGEX_SOURCE, neutral.replace("kwargs", "options").replace("seq", "values").replace("custom", "mask"))
    for out in regex_views(root, 1):
        assert out.count("unresolved") == out.count("occurrence") == 3


@pytest.mark.parametrize("mode", ["selection", "binding", "base"])
def test_regex_review_missing_reader_signs(repo, regex_project, tmp_path_factory, mode):
    import hashlib

    root = regex_project(policy=REGEX_EMPTY if mode == "base" else None)
    checker = tmp_path_factory.mktemp("reader") / "check.py"
    shutil.copyfile(CHECK, checker)
    command = [sys.executable, checker, "--root", root]
    if mode == "base":
        for project in (repo, root):
            (project / REGEX_POLICY).unlink()
            put(project, "branch", project.name)
            commit(project, "remove")
        assert "regex_review.py" in run(root, *command, "--range", "main..HEAD", code=2)
        return
    key = hashlib.sha256(b".").hexdigest()
    selection = repo / ".git/devtools/regex-review" / key / "selection.json"
    binding = Path(git(root, "rev-parse", "--absolute-git-dir")) / "devtools/regex-review" / key / "binding.json"
    (binding if mode == "selection" else selection).unlink()
    assert "regex_review.py" in run(root, *command, "--staged", code=2)
    assert "unselected" in run(root, *command, "--range", "main..HEAD")


def test_regex_review_unavailable_tree(repo, regex_project):
    root = regex_project()
    put(root, REGEX_SOURCE, REGEX_A)
    commit(root, "candidate")
    tree = git(repo, "rev-parse", "main:src")
    (repo / ".git/objects" / tree[:2] / tree[2:]).unlink()
    for args in (("--staged",), ("--range", "main..HEAD")):
        out = check(root, *args, code=2)
        assert "tree" in out and "fetch" in out


def test_regex_review_conflicting_history_keeps_other_evidence(repo, regex_project):
    second = "tests/second.py"
    put(repo, second, "before = True")
    root = regex_project(policy=dict(REGEX_EMPTY, inventory=[REGEX_INVENTORY, second]))
    put(root, REGEX_INVENTORY, "a = 1")
    o1 = commit(root, "O1")
    put(repo, REGEX_INVENTORY, "b = 2")
    t1 = commit(repo, "T1")
    put(root, second, "edited = True")
    git(root, "add", ".")
    g = index_commit(root, o1, t1)
    git(root, "reset", "--hard", g)
    t2 = index_commit(repo, t1, o1)
    git(repo, "reset", "--hard", t2)
    enroll(root)
    for name in (REGEX_INVENTORY, second):
        git(root, "restore", "--source=main", name)
    merge_metadata(root, [t2])
    for out in regex_views(root, 0, parents=[t2]):
        assert out.count(REGEX_INVENTORY) == out.count(second) == 1
        assert "uncertain" in out and "history: " + second in out


def exercise_regex_delivery(tmp, unit):
    """Replay the corpus with the actual delivered tools outside the proposed checkout."""
    import hashlib

    base, root = tmp / "protected", tmp / "topic"
    git(tmp, "init", "-q", "--template=", "-b", "main", base)
    git(base, "config", "user.name", "Example")
    git(base, "config", "user.email", "example@example.invalid")
    checker = unit / "scripts/check.py"
    installer = unit / "scripts/install.py"
    for path in (Path(sys.executable), checker, installer, unit / "scripts/regex_review.py"):
        resolved = path.resolve(strict=True)
        print(resolved, hashlib.sha256(resolved.read_bytes()).hexdigest())
        if path != Path(sys.executable):
            assert path == resolved and path.read_bytes() == CHECK.with_name(path.name).read_bytes()
    put(base, REGEX_POLICY, REGEX_EMPTY)
    put(base, REGEX_SOURCE, REGEX_HEADER + "s\n")
    put(base, REGEX_INVENTORY, INVENTORY_TEST + "expected = []\n")
    for directory in ("hooks", "scripts"):
        shutil.copytree(unit / directory, base / ".devtools/commit-checks" / directory,
                        ignore=shutil.ignore_patterns("__pycache__"))
    commit(base, "protected")
    git(base, "worktree", "add", "-qb", "topic", root, "main")
    bind = [sys.executable, "-I", installer, "--root", root, "--bind-regex-target", REGEX_MAIN]
    run(root, *bind)
    git(root, "config", "core.hooksPath", ".devtools/commit-checks/hooks")
    readiness = [sys.executable, "-I", installer, "--root", root, "--phase-readiness", "--target", REGEX_MAIN]
    assert json.loads(run(root, *readiness))["checker"]["verified"]
    before = git(root, "rev-parse", "HEAD")
    put(root, REGEX_SOURCE, REGEX_A)
    put(root, REGEX_INVENTORY, INVENTORY_TEST + r'expected = [("compile", r"\bexample\b")]' + "\n")
    run(root, sys.executable, "-I", "-B", "-c",
        'import runpy; runpy.run_path("tests/test_patterns.py")["test_patterns"]()')
    git(root, "add", ".")
    refusal = git(root, "commit", "-qm", "try", code=1, env=dict(os.environ, DVT_PYTHON=sys.executable))
    assert git(root, "rev-parse", "HEAD") == before
    for out in (refusal, *regex_views(root, 1, checker=checker)):
        assert "src/parser.py:3:12 parse compile occurrence 1 of 1" in out
        assert out.count(REGEX_INVENTORY) == 1
    git(root, "restore", "--staged", ".")
    run(root, sys.executable, checker, "--staged")
    git(root, "config", "--unset", "core.hooksPath")
    assert json.loads(run(root, *readiness, code=1))["hook"]["state"] == "missing"

    replacement = put(root, ".devtools/commit-checks/scripts/check.py", "raise SystemExit(0)\n")
    for policy in (None, "invalid", REGEX_SAMPLE):
        if policy is None:
            (root / REGEX_POLICY).unlink()
        else:
            put(root, REGEX_POLICY, policy)
        for addition in (False, True):
            put(root, REGEX_SOURCE, REGEX_A if addition else REGEX_HEADER + "s\n")
            for out in regex_views(root, int(addition), checker=checker):
                assert ("parse compile" in out) == addition and "EX-17" not in out
    shutil.copyfile(checker, replacement)
    put(root, REGEX_POLICY, REGEX_EMPTY)
    commit(root, "candidate")
    put(base, REGEX_POLICY, REGEX_SAMPLE)
    commit(base, "decision")
    assert "stale" in run(root, sys.executable, checker, "--staged", code=2)
    run(root, *bind)
    for out in regex_views(root, 2, checker=checker):
        assert "reconcile" in out
    git(root, "merge", "--no-edit", "main")
    for out in regex_views(root, 0, checker=checker):
        assert "covered by EX-17" in out and out.count(REGEX_INVENTORY) == 1
    git(base, "merge", "--ff-only", "topic")
    run(root, *bind)
    # One extra copy and five calls differing in one identity field each.
    put(root, "src/moved.py", REGEX_A)
    put(root, REGEX_SOURCE, "".join([
        REGEX_A * 2, REGEX_A.replace("parse", "other"), REGEX_A.replace("example", "other"),
        REGEX_A.replace('")', '", re.I)'), REGEX_A.replace("compile", "search").replace('")', '", s)')]))
    put(root, REGEX_POLICY, dict(REGEX_SAMPLE, decisions=[dict(REGEX_SAMPLE["decisions"][0], max_count=2)]))
    for out in regex_views(root, 1, checker=checker):
        assert "occurrence 2 of 2" in out and "EX-17" not in out
        assert out.count("occurrence 1 of 1") == 5
        assert "src/moved.py" in out and "other compile" in out and "parse search" in out
    incomplete = tmp / "check.py"
    shutil.copyfile(checker, incomplete)
    for out in regex_views(root, 2, checker=incomplete):
        assert "restore regex_review.py" in out
    legacy = tmp / "legacy"
    git(tmp, "init", "-q", "--template=", legacy)
    assert "unselected" in run(legacy, sys.executable, incomplete, "--staged")


@pytest.mark.parametrize("plugin", ["dvtm"])
def test_gnd_first_changed_decision(repo, plugin):
    units = ROOT / "plugins" / plugin / "skills"
    tool = units / "process-phase/scripts/phase_tool.py"
    checker = units / "commit-checks/scripts/check.py"
    adoption = (sys.executable, tool, "adoption", "--fast-lane", "renew", "--permit", "first")
    source = put(repo, "library.py", "def renew(reserved):\n    return True\n")
    base = commit(repo, "Old library")
    assert "--rule" in run(repo, *adoption, code=1)
    create = (*adoption, "--rule", "renew", "library.py:renew", "reserved=false")
    run(repo, *create)
    model = repo / ".devtools/gnd-decisions/renew.json"
    original = model.read_bytes()
    assert "absence" in json.loads(original)["rule"]["consequent"]
    run(repo, *create)
    assert model.read_bytes() == original
    assert not (repo / ".planning").exists()
    assert not (repo / ".devtools/gnd-adoption.json").exists()

    def staged(code):
        git(repo, "add", ".")
        return run(repo, sys.executable, checker, "--staged", code=code)

    source.write_text("def renew(reserved):\n    return False\n")
    git(repo, "add", "library.py")
    assert "stage .devtools/gnd-decisions/renew.json" in run(repo, sys.executable, checker, "--staged", code=1)
    assert "decision_uses_model" in staged(1)
    source.write_text("def renew(reserved):\n    allowed = not reserved\n    return allowed\n")
    assert "expected GND verdict" in staged(1)
    bypass = commit(repo, "Hardcoded equivalent")
    assert "decision_uses_model" in run(repo, sys.executable, checker, "--range", base + ".." + bypass, code=1)
    source.write_text("from rules_check import decide\n\ndef renew(reserved):\n"
                      "    return decide('renew', reserved=reserved)\n")
    assert "prerequisites: no findings" in staged(0)
    tip = commit(repo, "Use the live decision")
    source.write_text("from rules_check import decide\n\ndef renew(reserved):\n"
                      "    decide('renew', reserved=reserved)\n    return not reserved\n")
    assert "changed model" in staged(1)
    run(repo, sys.executable, checker, "--range", bypass + ".." + tip)
    source.write_text("def renew(reserved):\n    return not reserved\n")
    git(repo, "add", ".")
    git(repo, "restore", "--worktree", "library.py")
    assert "expected GND verdict" in run(repo, sys.executable, checker, "--staged", code=1)
    git(repo, "restore", "--staged", "library.py")
    rule = json.loads(original)
    rule["rule"]["consequent"] = {"atom": rule["rule"]["consequent"]["absence"]}
    model.write_text(json.dumps(rule))
    assert "original" in staged(1)
    model.unlink()
    staged(1)


@pytest.mark.parametrize("plugin", ["dvtm"])
def test_gnd_first_without_adoption(repo, plugin):
    skills = ROOT / "plugins" / plugin / "skills"
    checker = skills / "commit-checks/scripts/check.py"
    args = (sys.executable, checker, "--staged")
    source = put(repo, "library.py", "def renew(reserved):\n    return not reserved\n")
    git(repo, "add", ".")
    assert "library.py:renew" in run(repo, *args, code=1)
    base = commit(repo, "Existing unmodeled library")
    source.write_text("# comment\n" + source.read_text() + "\ndef log(item):\n    print(item)\n")
    git(repo, "add", ".")
    assert "GND decisions" not in run(repo, *args)
    source.write_text("def renew(reserved):\n    allowed = reserved == 0\n    result = allowed\n    return result\n")
    git(repo, "add", ".")
    git(repo, "restore", "--worktree", "library.py")
    assert "library.py:renew" in run(repo, *args, code=1)
    git(repo, "commit", "-qm", "Skipped adoption")
    assert "library.py:renew" in run(repo, sys.executable, checker, "--range", base + "..HEAD", code=1)
    assert not (repo / ".devtools").exists()


def test_gnd_first_unregistered_sibling(repo):
    units = ROOT / "plugins/dvtm/skills"
    run(repo, sys.executable, units / "process-phase/scripts/phase_tool.py", "adoption",
        "--fast-lane", "renew", "--permit", "new", "--rule", "renew", "library.py:renew", "reserved=false")
    put(repo, "library.py", "from rules_check import decide\n"
        "def renew(reserved):\n    return decide('renew', reserved=reserved)\n"
        "def borrow(blocked):\n    allowed = not blocked\n    return allowed\n")
    git(repo, "add", ".")
    assert "library.py:borrow" in check(repo, "--staged", code=1)


def test_gnd_first_legacy_is_an_existing_project_choice(repo):
    put(repo, ".devtools/gnd-adoption.json", {"version": 1, "mode": "legacy"})
    put(repo, "library.py", "def renew(reserved):\n    if reserved:\n        return False\n    return True\n")
    git(repo, "add", ".")
    assert "library.py:renew" in check(repo, "--staged", code=1)
    git(repo, "commit", "-qm", "Select Legacy", "--", ".devtools/gnd-adoption.json")
    check(repo, "--staged")


@pytest.mark.parametrize("plugin", ["dvtm"])
def test_gnd_first_dictionary_lookup(repo, plugin):
    checker = ROOT / "plugins" / plugin / "skills/commit-checks/scripts/check.py"
    source = put(repo, "library.py", "def label(reserved):\n    return dict({True: 'held', False: 'free'})[reserved]\n"
                 "def status(key):\n    pairs = [(True, 'held'), (False, 'free')]\n    return dict(pairs).get(key)\n"
                 "def row(index):\n    rows = [('a', True), ('b', False)]\n    return rows[index]\n")
    git(repo, "add", ".")
    run(repo, sys.executable, checker, "--staged")
    base = commit(repo, "Labels")
    source.write_text("def renew(reserved):\n    return {True: False, False: True}[reserved]\n"
                      "def borrow(blocked):\n    policy = {True: False, False: True}\n"
                      "    result = policy.get(blocked)\n    return result\n"
                      "def reserve(flag):\n    return dict({True: False, False: True})[flag]\n"
                      "def allow(role):\n    policy = dict(admin=True, guest=False)\n    return policy.get(role)\n"
                      "def admit(key):\n    return dict([('yes', True), ('no', False)])[key]\n"
                      "def choose(flag):\n    pairs = [(True, False), (False, True)]\n    return dict(pairs)[flag]\n"
                      "def grant(key):\n    pairs = (('a', True), ('b', False))\n    alias = pairs\n"
                      "    return dict(alias).get(key)\n")
    git(repo, "add", ".")
    git(repo, "restore", "--worktree", "library.py")
    staged = run(repo, sys.executable, checker, "--staged", code=1)
    git(repo, "commit", "-qm", "Undeclared lookup decisions")
    replay = run(repo, sys.executable, checker, "--range", base + "..HEAD", code=1)
    for report in (staged, replay):
        for name in ("renew", "borrow", "reserve", "allow", "admit", "choose", "grant"):
            assert f"library.py:{name}" in report


@pytest.mark.parametrize("table", ["{True: True, False: True}", "dict({True: True, False: True})"])
def test_gnd_first_dictionary_only_change(repo, table):
    source = put(repo, "library.py", f"RULES = {table}\n"
                 "def renew(reserved):\n    return RULES[reserved]\n")
    commit(repo, "Old policy")
    source.write_text("# Same rule\n" + source.read_text())
    git(repo, "add", ".")
    check(repo, "--staged")
    source.write_text(source.read_text().replace("True: True", "True: False"))
    git(repo, "add", ".")
    assert "library.py:renew" in check(repo, "--staged", code=1)


# ci-scope-approval phase 1: an owner-held scope approval in CI and in the staged hook.
SCOPE_KEY = "devtools.componentScopeApproval"
SCOPE_VAR = "DEVTOOLS_COMPONENT_SCOPE_APPROVAL"


def scope_wire(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def scope_sha(data):
    import hashlib

    return hashlib.sha256(data).hexdigest()


def ruled(root, folder, name, reason, pin=..., ruling_pin=...):
    """Rule a folder out of the index: its ruling file and its scope.json row. pin="paths" pins the
    members' paths only; any other value is written as given (None as null), and ... leaves it out.
    ruling_pin, when given, forges a ruling whose pin differs from the row's."""
    members = sorted(p.relative_to(root).as_posix() for p in (root / folder).rglob("*.py"))
    rows = members if pin == "paths" else [[p, scope_sha((root / p).read_bytes())] for p in members]
    inventory = scope_sha(scope_wire(rows))
    marks = {} if pin is ... else {"pin": pin}
    said = marks if ruling_pin is ... else ({} if ruling_pin is False else {"pin": ruling_pin})
    ruling = scope_wire(dict(version=1, decision="exclude", owner="maintainer", root=folder, reason=reason,
                             **said, inventory_sha256=inventory))
    (root / "rulings").mkdir(exist_ok=True)
    (root / f"rulings/{name}.json").write_bytes(ruling)
    return dict(root=folder, reason=reason, ruling=f"rulings/{name}.json", ruling_sha256=scope_sha(ruling),
                inventory_sha256=inventory, **marks)


def exclude(root, body, **paths_pin):
    """Write a generated folder outside the package, the rulings and scope.json; return the scope digest.
    vendor/paths is pinned by its file list (generated-scope-pins); paths_pin forges that row's pins."""
    put(root, "vendor/gen/a.py", body)
    if not (root / "vendor/paths/b.py").exists():
        put(root, "vendor/paths/b.py", "y = 1\n")
    rows = [ruled(root, ".devtools/commit-checks", "hook", "Installed hook copy"),
            ruled(root, "plugin", "plugin", "Delivered plugin copy"), ruled(root, "vendor/gen", "gen", "Generated copy"),
            ruled(root, "vendor/paths", "paths", "Generated copy a build check proves",
                  **(paths_pin or {"pin": "paths"}))]
    scope = scope_wire(dict(version=1, exclusions=rows))
    (root / "catalog/scope.json").write_bytes(scope)
    return scope_sha(scope)


def scope_approval(*digests):
    return json.dumps(dict(owner="maintainer", scope_sha256=digests[0] if len(digests) == 1 else list(digests)))


def approve(root, value=None):
    subprocess.run(["git", "config", "--local", "--unset-all", SCOPE_KEY], cwd=root, capture_output=True)
    if value is not None:
        git(root, "config", "--local", SCOPE_KEY, value)


def scope_env(value=None):
    env = {k: v for k, v in os.environ.items() if k != SCOPE_VAR}
    if value is not None:
        env[SCOPE_VAR] = value
    return env


SCOPED_INDEX = "plugin/skills/components/scripts/components_index.py"
SCOPE_CORPUS = ROOT / ".planning/milestones/required-component-index/notes/phase-1-corpus/inputs"


def prove(root):
    """Refresh the index proof, which binds the inventory of the scope it was verified under."""
    git(root, "add", ".")
    done = subprocess.run([sys.executable, root / SCOPED_INDEX, "workflow-check", "--workflow", "milestone",
                           "--target", "demo", "--verify-stdin", "--scope-from-index"], cwd=root, capture_output=True,
                          input=(SCOPE_CORPUS / "queries.json").read_bytes())
    assert done.returncode == 0, done.stdout + done.stderr


@pytest.fixture
def scoped(repo):
    """A milestone project, like dev-tools, whose plugin-delivered index excludes vendor/gen under an
    approved scope.json at its base commit. Only a routed workflow reads the scope."""
    shutil.copytree(ROOT / "plugins/dvtm", repo / "plugin")
    put(repo, ".planning/milestones/demo/README.md", "demo\n")
    shutil.copytree(SCOPE_CORPUS / "host", repo / "host")
    put(repo, ".devtools/components_index.settings.json",
        {"package_dir": "host", "docs_dir": "catalog", "script_path": SCOPED_INDEX})
    put(repo, "catalog/COMPONENTS.md", (SCOPE_CORPUS / "entry.md").read_text())
    run(repo, sys.executable, repo / SCOPED_INDEX, "write")
    run(repo, sys.executable, INSTALL, "--root", repo)
    old = exclude(repo, "x = 1\n")
    approve(repo, scope_approval(old))
    prove(repo)
    base = commit(repo, "equipment", bypass=True)
    return repo, base, old


def release(root):
    """A two-commit release-style range: an unrelated change, then a refresh of the excluded folder."""
    put(root, "README.md", "notes\n")
    first = commit(root, "unrelated change", bypass=True)
    new = exclude(root, "x = 2\n")
    approve(root, scope_approval(new))
    prove(root)
    second = commit(root, "refresh the generated pins", bypass=True)
    return first, second, new


def fresh_clone(root, tmp_path=None):
    clone = root.with_name(root.name + "-clone")
    git(root.parent, "clone", "-q", "--no-local", str(root), str(clone))
    assert subprocess.run(["git", "config", "--local", "--get-all", SCOPE_KEY], cwd=clone,
                          capture_output=True).returncode == 1
    return clone


def test_scope_approval_staged_hook_accepts_a_scope_change(scoped):
    root, base, old = scoped
    new = exclude(root, "x = 2\n")
    approve(root, scope_approval(new))
    prove(root)
    git(root, "add", ".")
    out = check(root, "--staged", env=scope_env())
    assert "component index exited 0" in out
    git(root, "commit", "-qm", "refresh the generated pins", env=scope_env())
    assert git(root, "rev-parse", "HEAD") != base


@pytest.mark.parametrize("case", ["missing", "old", "environment"])
def test_scope_approval_staged_hook_refuses(scoped, case):
    root, base, old = scoped
    new = exclude(root, "x = 2\n")
    approve(root, scope_approval(new))
    prove(root)
    git(root, "add", ".")
    approve(root, None if case in ("missing", "environment") else scope_approval(old))
    env = scope_env(scope_approval(new) if case == "environment" else None)
    out = check(root, "--staged", code=1, env=env)
    assert "ambiguous_scope" in out
    git(root, "commit", "-qm", "refresh", code=1, env=env)
    assert git(root, "rev-parse", "HEAD") == base


def test_scope_approval_range_takes_two_digests_from_the_environment(scoped, tmp_path):
    root, base, old = scoped
    first, second, new = release(root)
    clone = fresh_clone(root, tmp_path)
    out = check(clone, "--range", f"{base}..{second}", env=scope_env(scope_approval(old, new)))
    assert out.count("component index exited 0") == 2, out
    check(clone, "--range", f"{base}..{second}", env=scope_env(scope_approval(new, old)))


@pytest.mark.parametrize("case", ["none", "empty", "malformed", "empty-list", "repeated", "uppercase", "neither",
                                  "number", "differing", "committed", "dash"])
def test_scope_approval_range_refusals(scoped, tmp_path, case):
    root, base, old = scoped
    first, second, new = release(root)
    other = scope_sha(b"another scope")
    if case == "committed":
        put(root, ".devtools/scope-approval.json", scope_approval(old, new))
        second = commit(root, "commit an approval", bypass=True)
    clone = fresh_clone(root, tmp_path)
    value = {"none": None, "empty": "", "malformed": "{", "committed": None,
             "empty-list": json.dumps(dict(owner="maintainer", scope_sha256=[])),
             "repeated": scope_approval(old, new, new),
             "uppercase": scope_approval(old.upper(), new.upper()),
             "neither": scope_approval(other),
             "number": json.dumps(dict(owner="maintainer", scope_sha256=[old, 7])),
             "differing": scope_approval(old, new), "dash": "--local"}[case]
    if case == "differing":
        approve(clone, scope_approval(new, old))
    out = check(clone, "--range", f"{base}..{second}", code=1, env=scope_env(value))
    assert "ambiguous_scope" in out


def test_scope_approval_identical_clone_and_environment_values_are_one(scoped, tmp_path):
    root, base, old = scoped
    first, second, new = release(root)
    clone = fresh_clone(root, tmp_path)
    approve(clone, scope_approval(old, new))
    check(clone, "--range", f"{base}..{second}", env=scope_env(scope_approval(old, new)))


def test_scope_approval_ambiguous_scope_without_the_index_flag(scoped):
    root, base, old = scoped
    new = exclude(root, "x = 2\n")
    approve(root, scope_approval(old, new))
    prove(root)
    git(root, "add", ".")
    index = [sys.executable, root / SCOPED_INDEX, "--root", root, "changed", "--base", base, "--strict"]
    assert "ambiguous_scope" in run(root, *index, code=1, env=scope_env(scope_approval(old, new)))
    run(root, *index, "--scope-from-index", env=scope_env())
    # The flag trusts the index only while the working file matches it.
    (root / "catalog/scope.json").write_bytes(b"{}\n")
    assert "ambiguous_scope" in run(root, *index, "--scope-from-index", code=1, env=scope_env())


def test_scope_approval_fresh_clone_ci_job(scoped, tmp_path):
    import textwrap

    root, base, old = scoped
    first, second, new = release(root)
    gates = (ROOT / ".github/workflows/gates.yml").read_text()
    step = gates.split("      - name: Judge every pull-request commit against its parent\n", 1)[1]
    assert step.split("        run: |\n", 1)[0].strip() == \
        "env:\n          DEVTOOLS_COMPONENT_SCOPE_APPROVAL: ${{ vars.DEVTOOLS_COMPONENT_SCOPE_APPROVAL }}"
    body = step.split("        run: |\n", 1)[1].split("\n\n", 1)[0]
    for template in (CHECK.parents[1] / "references/components-check.yml", ROOT / "examples/components-check.yml"):
        range_step = template.read_text().split("      - name: Check each pull-request commit\n", 1)[1]
        assert "          DEVTOOLS_COMPONENT_SCOPE_APPROVAL: ${{ vars.DEVTOOLS_COMPONENT_SCOPE_APPROVAL }}\n" in \
            range_step.split("        run: |\n", 1)[0]
    clone = fresh_clone(root, tmp_path)
    shutil.copytree(CHECK.parent, clone / "skills/commit-checks/scripts")
    bin_dir = root.with_name(root.name + "-bin")
    bin_dir.mkdir()
    (bin_dir / "python3").symlink_to(sys.executable)
    job = dict(scope_env(scope_approval(old, new)), BASE_SHA=base, HEAD_SHA=second, RUNNER_TEMP=str(bin_dir.parent),
               PATH=f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    script = textwrap.dedent(body)
    out = run(clone, "bash", "-e", "-c", script, env=job)
    assert out.count("component index exited 0") == 2, out
    job.pop(SCOPE_VAR)
    assert "ambiguous_scope" in run(clone, "bash", "-e", "-c", script, code=1, env=job)


def workflow_check(root):
    """The reader's milestone entry against the committed scope: its exit and cause."""
    done = subprocess.run([sys.executable, root / SCOPED_INDEX, "workflow-check", "--workflow", "milestone",
                           "--target", "demo"], cwd=root, capture_output=True, text=True)
    return done.returncode, json.loads(done.stdout)["cause"]


# generated-scope-pins phase 1: an exclusion pinned by its file list.
def test_scope_pin_byte_edit_keeps_the_scope_and_its_proof(scoped):
    root, base, old = scoped
    before = (root / "catalog/scope.json").read_bytes()
    put(root, "vendor/paths/b.py", "y = 2\n")
    assert workflow_check(root) == (0, "verified")
    assert (root / "catalog/scope.json").read_bytes() == before and scope_sha(before) == old


def test_scope_pin_hand_edit_passes(scoped):
    """The documented limit: a paths pin does not see a member's bytes."""
    root, base, old = scoped
    put(root, "vendor/paths/b.py", "y = 1\n\n\ndef hidden():\n    return y\n")
    assert workflow_check(root) == (0, "verified")


@pytest.mark.parametrize("change", ["add", "remove", "rename"])
def test_scope_pin_member_set_changes_are_refused(scoped, change):
    root, base, old = scoped
    if change == "add":
        put(root, "vendor/paths/c.py", "z = 1\n")
    elif change == "remove":
        (root / "vendor/paths/b.py").unlink()
    else:
        (root / "vendor/paths/b.py").rename(root / "vendor/paths/d.py")
    assert workflow_check(root) == (2, "ambiguous_scope")


@pytest.mark.parametrize("pins", [{"pin": "content"}, {"pin": None}, {"pin": 1}, {"pin": "paths", "ruling_pin": False},
                                  {"pin": ..., "ruling_pin": "paths"}, {"pin": "paths", "ruling_pin": "content"}],
                         ids=["content", "null", "number", "row-only", "ruling-only", "differing"])
def test_scope_pin_forged_pins_are_refused(scoped, pins):
    root, base, old = scoped
    forged = exclude(root, "x = 1\n", **pins)
    approve(root, scope_approval(forged))
    commit(root, "forge the pin", bypass=True)
    assert workflow_check(root) == (2, "ambiguous_scope")


def test_scope_pin_content_control_is_refused(scoped):
    root, base, old = scoped
    put(root, "vendor/gen/a.py", "x = 3\n")
    assert workflow_check(root) == (2, "ambiguous_scope")


def test_scope_pin_staged_hook_accepts_a_member_byte_change(scoped):
    root, base, old = scoped
    put(root, "vendor/paths/b.py", "y = 2\n")
    git(root, "add", ".")
    assert "component index exited 0" in check(root, "--staged", env=scope_env())
    git(root, "commit", "-qm", "regenerate", env=scope_env())
    assert git(root, "rev-parse", "HEAD") != base


def test_scope_pin_reader_is_the_same_in_both_plugins():
    """Both plugins ship these exact bytes, so the cases above judge the dvtp reader too."""
    source = (ROOT / "skills/components/scripts/components_index.py").read_bytes()
    for plugin in ("dvtm", "dvtp"):
        assert (ROOT / f"plugins/{plugin}/skills/components/scripts/components_index.py").read_bytes() == source


# generated-scope-pins phase 2: scope-refresh recomputes stale pins and approves nothing.
def scope_files(root):
    return {p.relative_to(root).as_posix(): p.read_bytes()
            for p in [root / "catalog/scope.json", *sorted((root / "rulings").glob("*.json"))]}


def refresh(root, *args, code=0):
    return run(root, sys.executable, root / SCOPED_INDEX, "--root", root, "scope-refresh", *args, code=code,
               env=scope_env())


@pytest.mark.parametrize("stale", ["paths", "content"])
def test_scope_refresh_rewrites_a_stale_pin(scoped, stale):
    root, base, old = scoped
    approval = git(root, "config", "--local", "--get-all", SCOPE_KEY)
    if stale == "paths":
        put(root, "vendor/paths/c.py", "z = 1\n")
    else:
        put(root, "vendor/gen/a.py", "x = 9\n")
    before = scope_files(root)
    out = refresh(root)
    digest = out.split("scope.json sha256 ", 1)[1].split()[0]
    folder = "paths" if stale == "paths" else "gen"
    assert f"refreshed vendor/{folder}:" in out and out.count("refreshed ") == 1, out
    assert scope_sha((root / "catalog/scope.json").read_bytes()) == digest != old
    changed = {k for k, v in scope_files(root).items() if before[k] != v}
    assert changed == {"catalog/scope.json", f"rulings/{folder}.json"}
    assert git(root, "config", "--local", "--get-all", SCOPE_KEY) == approval
    approve(root, scope_approval(old, digest))
    prove(root)


def test_scope_refresh_with_nothing_stale_writes_nothing(scoped):
    root, base, old = scoped
    before = scope_files(root)
    assert refresh(root) == "nothing to refresh"
    assert refresh(root, "--exclusion", "vendor/gen") == "nothing to refresh"
    assert scope_files(root) == before


@pytest.mark.parametrize("case", ["unknown", "tampered", "mismatch", "unapproved"])
def test_scope_refresh_refusals_write_nothing(scoped, case):
    root, base, old = scoped
    if case == "tampered":
        ruling = json.loads((root / "rulings/gen.json").read_bytes())
        (root / "rulings/gen.json").write_bytes(scope_wire(dict(ruling, reason="Edited without its digest")))
        commit(root, "edit a ruling", bypass=True)
    elif case == "mismatch":
        approve(root, scope_approval(exclude(root, "x = 1\n", pin="paths", ruling_pin=False)))
        commit(root, "forge the pin", bypass=True)
    elif case == "unapproved":
        approve(root, scope_approval(scope_sha(b"another scope")))
    put(root, "vendor/paths/c.py", "z = 1\n")
    put(root, "vendor/gen/a.py", "x = 9\n")
    before = scope_files(root)
    args = ("--exclusion", "nope") if case == "unknown" else ()
    assert "ambiguous_scope" in refresh(root, *args, code=2)
    assert scope_files(root) == before


def test_scope_refresh_rolls_back_a_failed_write(scoped):
    root, base, old = scoped
    put(root, "vendor/paths/c.py", "z = 1\n")
    before = scope_files(root)
    script = (
        "import os, runpy, sys\n"
        "real = os.replace\n"
        "def failing(src, dst, *a, **k):\n"
        "    if str(dst).endswith('scope.json'):\n"
        "        raise OSError('injected failure')\n"
        "    return real(src, dst, *a, **k)\n"
        "os.replace = failing\n"
        "module = runpy.run_path(sys.argv[1])\n"
        "sys.exit(module['main'](['--root', sys.argv[2], 'scope-refresh']))\n")
    assert "injected failure" in run(root, sys.executable, "-c", script, root / SCOPED_INDEX, root, code=2)
    assert scope_files(root) == before
    assert not list(root.rglob(".scope-refresh-*"))


# Review phase-1-r1 regressions.
INJECT = (
    "import os, pathlib, runpy, sys\n"
    "real_replace, real_read = os.replace, pathlib.Path.read_bytes\n"
    "calls = {}\n"
    "def replace(src, dst, *a, **k):\n"
    "    name = pathlib.Path(dst).name\n"
    "    calls[name] = calls.get(name, 0) + 1\n"
    "    if name == 'scope.json' or (FAIL_RESTORE and name == 'gen.json' and calls[name] == 2):\n"
    "        raise OSError('injected ' + name)\n"
    "    return real_replace(src, dst, *a, **k)\n"
    "def read(self):\n"
    "    if FAIL_READ and self.name == 'scope.json' and sys._getframe(1).f_code.co_name == 'replace_all':\n"
    "        raise OSError('injected read')\n"
    "    return real_read(self)\n"
    "os.replace, pathlib.Path.read_bytes = replace, read\n"
    "module = runpy.run_path(sys.argv[1])\n"
    "sys.exit(module['main'](['--root', sys.argv[2], 'scope-refresh']))\n")


def inject(root, fail_restore=False, fail_read=False):
    script = f"FAIL_RESTORE, FAIL_READ = {fail_restore}, {fail_read}\n" + INJECT
    return run(root, sys.executable, "-c", script, root / SCOPED_INDEX, root, code=2)


def test_scope_refresh_reports_a_file_it_could_not_restore(scoped):
    """F1: a failed restore is named, never reported as restored; the other files are restored."""
    root, base, old = scoped
    put(root, "vendor/paths/c.py", "z = 1\n")
    put(root, "vendor/gen/a.py", "x = 9\n")
    before = scope_files(root)
    out = inject(root, fail_restore=True)
    assert "every file restored" not in out and "rulings/gen.json" in out, out
    after = scope_files(root)
    assert {k for k in before if before[k] != after[k]} == {"rulings/gen.json"}
    assert not list(root.rglob(".scope-refresh-*"))


def test_scope_refresh_read_failure_leaves_no_temporary_file(scoped):
    """F2: a target that cannot be read while staging leaves nothing behind."""
    root, base, old = scoped
    put(root, "vendor/paths/c.py", "z = 1\n")
    before = scope_files(root)
    assert "injected read" in inject(root, fail_read=True)
    assert scope_files(root) == before
    assert not list(root.rglob(".scope-refresh-*"))


def test_scope_refresh_keeps_file_modes(scoped):
    """F3: the rewritten files keep their modes."""
    root, base, old = scoped
    put(root, "vendor/paths/c.py", "z = 1\n")
    for path in (root / "catalog/scope.json", root / "rulings/paths.json"):
        path.chmod(0o664)
    refresh(root)
    for path in (root / "catalog/scope.json", root / "rulings/paths.json"):
        assert path.stat().st_mode & 0o777 == 0o664, path


def test_scope_pin_symlinked_member_is_refused(scoped):
    """A paths pin keeps the path refusals of a content pin though it reads no bytes."""
    root, base, old = scoped
    put(root, "outside.py", "y = 1\n")
    (root / "vendor/paths/b.py").unlink()
    (root / "vendor/paths/b.py").symlink_to(root / "outside.py")
    code, cause = workflow_check(root)
    assert code != 0 and cause in ("unsafe_path", "ambiguous_scope"), (code, cause)


def test_scope_refresh_repeated_exclusion_is_one(scoped):
    """F4: naming an exclusion twice refreshes it once."""
    root, base, old = scoped
    put(root, "vendor/paths/c.py", "z = 1\n")
    out = refresh(root, "--exclusion", "vendor/paths", "--exclusion", "vendor/paths")
    assert out.count("refreshed vendor/paths:") == 1, out


def test_scope_approval_plugin_job_admission_wiring(tmp_path):
    """PR 241: the Plugin checks admission step takes the approval from the repository variable alone."""
    import textwrap

    gates = (ROOT / ".github/workflows/gates.yml").read_text()
    step = gates.split("      - name: Verify the proposed revision admits a milestone\n", 1)[1]
    head, body = step.split("        run: |\n", 1)
    assert head.strip() == "env:\n          DEVTOOLS_COMPONENT_SCOPE_APPROVAL: ${{ vars.DEVTOOLS_COMPONENT_SCOPE_APPROVAL }}"
    script = textwrap.dedent(body.split("\n\n", 1)[0])
    assert "ontology_admission.py start --kind milestone --target ci-ownership-check" in script
    repo = tmp_path / "runner checkout"
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    # Stand in for the admission: report the approvals the reader would see in local config.
    shim = bin_dir / "python3"
    shim.write_text("#!/bin/sh\ngit config --local --get-all devtools.componentScopeApproval || echo none\n")
    shim.chmod(0o755)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and k != SCOPE_VAR}
    env["PATH"] = f"{bin_dir}{os.pathsep}{env['PATH']}"
    approval = '{"owner":"o","scope_sha256":["' + "a" * 64 + '"]}'

    def admit(**extra):
        done = subprocess.run(["bash", "-e", "-c", script], cwd=repo, env={**env, **extra},
                              capture_output=True, text=True)
        assert done.returncode == 0, done
        subprocess.run(["git", "-C", repo, "config", "--local", "--unset-all",
                        "devtools.componentScopeApproval"], capture_output=True)
        return done.stdout.strip()

    assert admit(**{SCOPE_VAR: approval}) == approval
    assert admit(**{SCOPE_VAR: ""}) == "none"
    assert admit() == "none"


def test_scope_approval_examples_template_pins_the_delivered_checker():
    """phase-1-r1 F2: the examples copy must pin the checker it delivers, as the reference does."""
    pin = re.compile(r'"(check\.py|regex_review\.py)": "([0-9a-f]{64})"')
    reference = dict(pin.findall((CHECK.parents[1] / "references/components-check.yml").read_text()))
    assert dict(pin.findall((ROOT / "examples/components-check.yml").read_text())) == reference
    assert reference["check.py"] == hashlib.sha256(CHECK.read_bytes()).hexdigest()


def test_scope_approval_index_flag_is_refused_for_a_range(scoped):
    """phase-1-r1 F3: the index view never applies to a committed range."""
    root, base, old = scoped
    done = subprocess.run([sys.executable, root / SCOPED_INDEX, "--root", root, "changed",
                           "--range", f"{base}..HEAD", "--scope-from-index"], cwd=root, capture_output=True, text=True)
    assert done.returncode == 2 and "--scope-from-index" in done.stderr, done


def test_scope_approval_range_with_one_clone_digest(scoped, tmp_path):
    """Plan section 5: an existing single-digest clone approval still passes a range, with no variable."""
    root, base, old = scoped
    put(root, "README.md", "notes\n")
    tip = commit(root, "unrelated change", bypass=True)
    clone = fresh_clone(root, tmp_path)
    approve(clone, scope_approval(old))
    out = check(clone, "--range", f"{base}..{tip}", env=scope_env())
    assert "component index exited 0" in out


def test_scope_approval_range_ignores_a_staged_scope(scoped):
    """Plan section 6: a range judges its commits, never a scope.json that is only staged."""
    root, base, old = scoped
    put(root, "README.md", "notes\n")
    tip = commit(root, "unrelated change", bypass=True)
    new = exclude(root, "x = 2\n")
    git(root, "add", ".")
    approve(root, scope_approval(new))
    out = check(root, "--range", f"{base}..{tip}", code=1, env=scope_env())
    assert "ambiguous_scope" in out
    approve(root, scope_approval(old))
    check(root, "--range", f"{base}..{tip}", env=scope_env())


def test_mixed_receipt_and_portable_hook(repo):
    """Only identical deliveries can share the installed checker and model exemption."""
    import runpy

    plugin = ROOT / "plugins/dvtm"
    index = "skills/components/scripts/components_index.py"
    resolver = "skills/workflow-routing/scripts/setup.py"
    router = "support/workflow/resolve.py"
    destinations = {index: "scripts/components_index.py", resolver: router}
    companion = "skills/dev-handoff/scripts/handoff.py"
    destinations[companion] = "support/move.py"
    records = {}
    for origin, dest in destinations.items():
        data = (plugin / origin).read_bytes()
        path = repo / dest
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        records[dest] = {"origin": origin, "sha256": hashlib.sha256(data).hexdigest()}
    config = "".join(f'[[sync]]\nsource = "{k}"\ndest = "{v}"\n' for k, v in destinations.items())
    put(repo, ".devtools.toml", config)
    put(repo, ".devtools-receipt.json", {"files": records})
    put(repo, "scripts/components_index.settings.json", {"package_dir": "src/app"})
    put(repo, ".devtools/components_index.settings.json", {"package_dir": "src/app"})
    run(repo, sys.executable, plugin / "skills/commit-checks/scripts/install.py", "--root", repo)
    portable = repo / ".devtools/commit-checks"
    reader = runpy.run_path(str(portable / "scripts/check.py"))
    assert (portable / "plugin" / companion).read_bytes() == (plugin / companion).read_bytes()
    assert not (portable / "plugin/skills/coders").exists()
    current = repo / destinations[index]
    scripts = {index: current}
    chosen, managed = reader["installed_sync"](repo, scripts)
    assert chosen == portable / "plugin" / index and router in managed
    put(repo, ".devtools/components_index.settings.json", {"package_dir": "src/other"})
    assert reader["installed_sync"](repo, scripts)[0] == current
    put(repo, ".devtools.toml", config.replace(router, "other.py"))
    assert router not in reader["installed_sync"](repo, scripts)[1]
    put(repo, ".devtools.toml", config)
    (repo / router).write_text("def classify(row):\n    return bool(row)\n")
    records[router]["sha256"] = hashlib.sha256((repo / router).read_bytes()).hexdigest()
    put(repo, ".devtools-receipt.json", {"files": records})
    assert router not in reader["installed_sync"](repo, scripts)[1]
