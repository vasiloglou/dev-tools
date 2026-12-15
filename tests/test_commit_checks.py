"""Real commit hooks and immutable pull-request comparisons."""
import json
import os
from pathlib import Path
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


@pytest.mark.parametrize("side", ["dvtp", "dvtm"])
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


@pytest.mark.parametrize("side", ["dvtp", "dvtm"])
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
