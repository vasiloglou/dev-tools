"""Tests for the Claude Code plugins in plugins/, which devtools/build_plugins.py writes from
the skills. Scripts that run from a plugin install read the project's settings in .devtools/;
each test copies a plugin out of the repository, as Claude Code's install cache does, and runs
its scripts in a new git project."""
import hashlib
import importlib.util
import json
import os
import re
import runpy
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from test_ontology_admission import install_empty_policy
from test_release_plugins import (
    BUILDER, COPIED, EXTRA, INVENTORY, MANIFEST, NOTES, ORIGINAL, PHASE, READER, RELEASE, SIDES,
    commit, drop_export, frozen_exports, frozen_inventory, git, install_checker, output_state, paired_addition,
)

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_plugins", ROOT / "devtools/build_plugins.py")
build_plugins = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build_plugins)
PLUGINS = sorted(build_plugins.PLUGINS)


def markdown(plugin: str):
    return sorted((ROOT / "plugins" / plugin).rglob("*.md"))


@pytest.fixture
def installed(tmp_path):
    """Copy a plugin out of the repository (a cache install) and make an empty git project."""
    def install(plugin: str, root=ROOT) -> tuple[Path, Path]:
        copy = tmp_path / "cache" / plugin
        shutil.copytree(root / "plugins" / plugin, copy)
        project = tmp_path / "project"
        project.mkdir(exist_ok=True)
        subprocess.run(["git", "init", "-q"], cwd=project, check=True)
        (project / ".devtools").mkdir(exist_ok=True)
        return copy, project
    return install


def run(project: Path, script: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(script), *args], cwd=project, capture_output=True, text=True)


def test_the_plugins_are_what_a_build_writes():
    assert build_plugins.main(["--check"]) == 0, "plugins/ is stale: run python3 devtools/build_plugins.py"


def test_the_marketplace_lists_each_plugin_folder():
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    assert market["name"] == "dvt"
    assert {p["name"] for p in market["plugins"]} == {"dvtm", "dvtp"}
    assert [p["source"] for p in market["plugins"]] == [f"./plugins/{name}" for name in build_plugins.PLUGINS]
    assert sorted(p.name for p in (ROOT / "plugins").iterdir() if p.is_dir()) == PLUGINS
    for entry in market["plugins"]:
        manifest = json.loads((ROOT / entry["source"] / ".claude-plugin/plugin.json").read_text())
        assert manifest["name"] == entry["name"]


@pytest.mark.parametrize("plugin", PLUGINS)
def test_installed_gnd_application_contains_shared_instructions(installed, plugin):
    copy, _ = installed(plugin)
    skill = Path("skills/gnd-application/SKILL.md")
    assert (copy / skill).is_file()
    assert (copy / skill).read_text().replace(build_plugins.note(plugin), "", 1) == (ROOT / skill).read_text()


@pytest.mark.parametrize("plugin", PLUGINS)
def test_each_skill_is_named_after_its_folder(plugin):
    skills = sorted((ROOT / "plugins" / plugin / "skills").glob("*/SKILL.md"))
    assert skills
    for path in skills:
        fields, _, _ = build_plugins.skill_parts(path.read_bytes(), plugin, str(path))
        assert fields["name"] == path.parent.name
        assert f"Installed from the `{plugin}` plugin" in path.read_text()
        # Codex installs the same plugin but leaves ${CLAUDE_PLUGIN_ROOT} empty: the note says what it is.
        assert "two levels above this file" in path.read_text() and "Codex leaves it empty" in path.read_text()


@pytest.mark.parametrize("plugin", PLUGINS)
def test_no_text_points_into_a_synced_copy(plugin):
    for path in markdown(plugin):
        text = path.read_text()
        assert "{{devtools:" not in text, path
        assert not re.search(r"\.claude/(skills|agents)/[\w-]+", text), path
        assert "references/project.md" not in text, path
        # A plugin reads each script's settings from the project's .devtools/, never beside the script.
        assert not re.search(r"settings\.json`\s+beside", text), path


def test_a_rewrite_that_matches_nothing_fails_the_build(monkeypatch):
    monkeypatch.setattr(build_plugins, "REWRITES", build_plugins.REWRITES + [("no such text anywhere", "x")])
    with pytest.raises(SystemExit, match="matched nothing"):
        build_plugins.build()


def test_scripts_are_copied_byte_for_byte_with_their_mode():
    for name, spec in build_plugins.PLUGINS.items():
        for skill, source in spec["skills"].items():
            for script in (ROOT / source).rglob("*.py"):
                copy = ROOT / "plugins" / name / "skills" / skill / script.relative_to(ROOT / source)
                assert copy.read_bytes() == script.read_bytes()
                assert copy.stat().st_mode & 0o777 == script.stat().st_mode & 0o777


def test_phase_tool_in_a_plugin_reads_the_projects_settings(installed, tmp_path):
    plugin, project = installed("dvtp")
    (project / ".devtools/phase_tool.settings.json").write_text('{"planning_dir": "plan"}')
    install_empty_policy(project)
    done = run(project, plugin / "skills/process-phase/scripts/phase_tool.py", "setup", "--name", "demo")
    assert done.returncode == 0, done.stdout + done.stderr
    assert (project / "plan/STATE.md").is_file() and not (project / ".planning").exists()
    readme = (project / "plan/README.md").read_text()
    assert "${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py status" in readme
    status = run(project, plugin / "skills/process-phase/scripts/phase_tool.py", "status", "--format", "json")
    assert json.loads(status.stdout)["ok"], status.stdout


def test_phase_plugin_resolves_pr_review_without_the_milestone_plugin(installed):
    plugin, project = installed("dvtp")
    skill = plugin / "skills/review-pr/SKILL.md"
    assert skill.is_file()
    paths = re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/(skills/[\w./-]+\.(?:md|py))", skill.read_text())
    helper, = [plugin / path for path in paths if path.endswith(".py")]
    assert any(path.endswith(".md") for path in paths)
    for path in paths:
        assert (plugin / path).is_file(), path
    done = run(project, helper, "brief", "--help")
    assert done.returncode == 0, done.stderr
    assert "--pr" in done.stdout


def test_a_synced_copy_still_reads_the_settings_beside_it(tmp_path):
    copy = tmp_path / "project/.claude/skills/process-phase"
    shutil.copytree(ROOT / "skills/phase/process-phase", copy)
    (copy / "scripts/phase_tool.settings.json").write_text('{"planning_dir": "beside"}')
    # A project that is itself a plugin still has a synced copy, not a plugin install.
    (tmp_path / "project/.claude-plugin").mkdir()
    (tmp_path / "project/.claude-plugin/plugin.json").write_text('{"name": "theirs"}')
    (tmp_path / "project/.devtools").mkdir()
    (tmp_path / "project/.devtools/phase_tool.settings.json").write_text('{"planning_dir": "devtools"}')
    done = run(tmp_path / "project", copy / "scripts/phase_tool.py", "setup")
    assert done.returncode == 0, done.stdout + done.stderr
    assert (tmp_path / "project/beside/STATE.md").is_file() and not (tmp_path / "project/devtools").exists()


def test_the_component_index_in_a_plugin_writes_into_the_project(installed):
    plugin, project = installed("dvtm")
    (project / "src/demo").mkdir(parents=True)
    (project / "src/demo/__init__.py").write_text("")
    (project / "src/demo/mod.py").write_text("def f():\n    pass\n")
    (project / ".devtools/components_index.settings.json").write_text('{"package_dir": "src/demo"}')
    done = run(project, plugin / "skills/components/scripts/components_index.py", "write")
    assert done.returncode == 0, done.stdout + done.stderr
    assert "${CLAUDE_PLUGIN_ROOT}/skills/components/scripts/components_index.py write" in done.stdout
    graph = (project / "docs/components/graph.md").read_text()
    assert "Generated by `${CLAUDE_PLUGIN_ROOT}/skills/components/scripts/components_index.py`" in graph
    assert not (plugin / "docs").exists()


def test_review_tool_in_a_plugin_reads_the_projects_settings(installed):
    plugin, project = installed("dvtm")
    settings = project / ".devtools/review_tool.settings.json"
    settings.write_text('{"reviewer": "neither"}')
    done = run(project, plugin / "skills/process-phase/scripts/review_tool.py", "status", ".")
    assert done.returncode != 0 and f"{settings.resolve()}: reviewer must be" in done.stderr


def test_rules_check_in_a_plugin_uses_the_plugins_own_scripts(installed):
    plugin, project = installed("dvtp")
    probe = ("import runpy, sys; sys.argv = ['rules_check']; "
             f"print(__import__('json').dumps(runpy.run_path({str(plugin / 'skills/components/scripts/rules_check.py')!r}, "
             "run_name='probe')['SETTINGS']))")
    found = json.loads(subprocess.run([sys.executable, "-c", probe], cwd=project, capture_output=True,
                                      text=True, check=True).stdout)
    assert Path(found["index_script"]) == (plugin / "skills/components/scripts/components_index.py").resolve()
    assert Path(found["phase_script"]) == (plugin / "skills/process-phase/scripts/phase_tool.py").resolve()
    (project / ".devtools/rules_check.settings.json").write_text('{"index_script": "tools/index.py"}')
    found = json.loads(subprocess.run([sys.executable, "-c", probe], cwd=project, capture_output=True,
                                      text=True, check=True).stdout)
    assert found["index_script"] == "tools/index.py"


@pytest.mark.skipif(not shutil.which("claude"), reason="needs the claude CLI")
@pytest.mark.parametrize("folder", [f"plugins/{name}" for name in PLUGINS] + ["."])
def test_claude_validates_the_plugins_and_the_marketplace(folder):
    done = subprocess.run(["claude", "plugin", "validate", folder], cwd=ROOT, capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr


def test_a_rule_change_in_a_plugin_project_needs_a_decision(installed, tmp_path):
    plugin, project = installed("dvtp")
    tool = plugin / "skills/process-phase/scripts/phase_tool.py"
    who = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
    subprocess.run(["git", "checkout", "-q", "-b", "main"], cwd=project, check=True)
    install_empty_policy(project)
    assert run(project, tool, "setup").returncode == 0
    subprocess.run(["git", "add", "-A"], cwd=project, check=True)
    subprocess.run(["git", *who, "commit", "-q", "-m", "setup"], cwd=project, check=True)
    subprocess.run(["git", "checkout", "-q", "-b", "feature"], cwd=project, check=True)
    (project / ".devtools/project.md").write_text("# Project rules\n\nA new rule.\n")
    done = run(project, tool, "check", "--all")
    assert done.returncode == 1 and "rule-dec" in done.stdout and ".devtools/project.md" in done.stdout


@pytest.mark.parametrize("example, plugin", [("examples/phase-project.devtools.toml", "dvtp"),
                                             ("examples/milestone-project.devtools.toml", "dvtm")])
def test_every_skill_a_project_syncs_is_in_its_workflows_plugin(example, plugin):
    import tomllib
    config = tomllib.loads((ROOT / example).read_text())
    synced = {entry["source"] for entry in config["sync"] if (ROOT / entry["source"] / "SKILL.md").is_file()}
    assert synced
    assert synced <= set(build_plugins.PLUGINS[plugin]["skills"].values()), synced - set(
        build_plugins.PLUGINS[plugin]["skills"].values())


@pytest.mark.skipif(not (shutil.which("gnd") or __import__("os").environ.get("GND_COMMAND")),
                    reason="GND is not installed (put gnd on PATH or set GND_COMMAND)")
@pytest.mark.parametrize("plugin", PLUGINS)
def test_starter_rules_pass_their_own_test_in_each_plugin(installed, plugin):
    copy, project = installed(plugin)
    (project / "src/app").mkdir(parents=True)
    (project / "src/app/__init__.py").write_text('"""App."""\n')
    gnd = __import__("os").environ.get("GND_COMMAND") or shutil.which("gnd")
    (project / ".devtools/rules_check.settings.json").write_text(json.dumps({"gnd_command": gnd}))
    scripts = copy / "skills/components/scripts"
    assert run(project, scripts / "components_index.py", "init").returncode == 0
    assert run(project, scripts / "rules_check.py", "init").returncode == 0
    done = run(project, scripts / "rules_check.py", "test")
    assert done.returncode == 0 and " 0 wrong" in done.stdout, done.stdout + done.stderr
    skipped = "skip: plan_names_the_components_it_touches: a rule about plans"
    assert (skipped in done.stdout) == (plugin == "dvtm"), done.stdout


@pytest.mark.parametrize(("workflow", "plugin_name"), [("phase", "dvtp"), ("milestone", "dvtm")])
@pytest.mark.parametrize("layout", ["plugin", "sync"])
def test_coder_commands_from_each_delivered_layout(tmp_path, monkeypatch, workflow, plugin_name, layout):
    project = tmp_path / "project"
    project.mkdir()
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "empty-config"))
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    fake = tmp_path / "codex"
    fake.write_text("#!/bin/sh\necho codex-cli 9.9.9\n")
    fake.chmod(0o755)
    import os
    monkeypatch.setenv("PATH", str(tmp_path) + os.pathsep + os.environ["PATH"])
    if layout == "plugin":
        skills = tmp_path / "cache" / "skills"
        shutil.copytree(ROOT / "plugins" / plugin_name, skills.parent)
        assert (skills / "commit-checks/SKILL.md").is_file()
        hook = skills / "commit-checks/hooks/pre-commit"
        assert hook.read_bytes() == (ROOT / "skills/commit-checks/hooks/pre-commit").read_bytes()
        assert hook.stat().st_mode & 0o111
        assert (skills / "coders/SKILL.md").is_file()
        assert (skills / "coders/scripts/coders_tool.py").read_bytes() == (ROOT / "skills/coders/scripts/coders_tool.py").read_bytes()
    else:
        skills = project / ".claude/skills"
        shutil.copyfile(ROOT / f"examples/{workflow}-project.devtools.toml", project / ".devtools.toml")
        sync = run(project, ROOT / "devtools/sync.py", "apply", "--project", str(project))
        assert sync.returncode == 0, sync.stderr
    (project / "fixture.py").write_text("answer = 42\n")
    subprocess.run(["git", "add", "fixture.py"], cwd=project, check=True)
    subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=f@example.invalid",
                    "commit", "-qm", "fixture\n\nCoded-By: human"], cwd=project, check=True)
    tool = skills / "coders/scripts/coders_tool.py"
    assert run(project, tool, "who", "--json").returncode == 0
    has_index = layout == "plugin" or workflow == "phase"
    if has_index:
        index = skills / "components/scripts/components_index.py" if layout == "plugin" else project / "scripts/components_index.py"
        init = run(project, index, "init")
        assert init.returncode == 0, init.stderr
        assert run(project, index, "write").returncode == 0
    result = run(project, tool, "who", "--by", "component", "--json")
    assert result.returncode == (0 if has_index else 2), result.stderr
    if not has_index:
        assert "index_script" in result.stderr
    stamp = run(project, tool, "stamp", "--from-pool", "codex", "--model", "m1")
    if workflow == "phase":
        assert stamp.stdout == "Coded-By: codex/m1; cli=9.9.9\n", stamp.stderr
    else:
        assert stamp.returncode == 2 and "pool_script" in stamp.stderr


def test_roadmap_auto_delegation_reaches_installed_specify_gate(installed):
    plugin, _ = installed("dvtp")
    skills = plugin / "skills"
    phase = (skills / "process-phase/SKILL.md").read_text()
    assert "[auto=true|auto=false]" in phase.split("argument-hint:", 1)[1].splitlines()[0]
    for path in ("phase-tests/SKILL.md", "phase-tests/references/checklist.md",
                 "process-phase/references/specify.md"):
        contract = (skills / path).read_text()
        assert "auto=true" in contract and "delegated" in contract, path
    assert "the user approves it at a human gate" in (skills / "phase-tests/SKILL.md").read_text()


@pytest.mark.parametrize("plugin", ["dvtp", "dvtm"])
def test_installed_issue_and_review_skills_support_local_evidence(plugin):
    skills = ROOT / "plugins" / plugin / "skills"
    issue = (skills / "handle-issue/SKILL.md").read_text()
    assert issue.index("## Local issue export") < issue.index("## 1. Reproduce")
    assert "read the export after opening this skill" in issue
    review = (skills / "review-pr/SKILL.md").read_text()
    assert review.index("## Offline PR review") < review.index("## 1. Write the brief")
    assert "read the supplied PR diff after opening this skill" in review


def test_pr135_plugin_skill_token():
    for suffix in ("", "/commit-checks/scripts/check.py", "/review-panel/SKILL.md"):
        rendered = build_plugins.rewrite("{{devtools:skill_root}}" + suffix, "dvtm", "test", {})
        assert rendered == "$" + "{CLAUDE_PLUGIN_ROOT}/skills" + suffix


POLICY = "skills/process-phase/agents/openai.yaml"


def test_parity_frozen_inventory():
    expected = frozen_inventory()
    assert (ROOT / INVENTORY).is_file(), INVENTORY
    actual = json.loads((ROOT / INVENTORY).read_text())
    assert actual["version"] == expected["version"]
    assert sorted(actual["shared"]) == expected["shared"]
    assert actual["transitional"] == expected["transitional"]


@pytest.fixture
def candidate(tmp_path, request):
    revision = getattr(request, "param", ORIGINAL)
    archive = subprocess.check_output(["git", "-c", "tar.umask=0022", "archive", revision, "--",
                                       *COPIED, "CONTRIBUTING.md"], cwd=ROOT)
    subprocess.run(["tar", "-xpf", "-"], cwd=tmp_path, input=archive, check=True)
    install_checker(tmp_path)
    answers = json.loads((NOTES / "phase-1-answers.json").read_text())
    expected = "0.2.0" if revision == RELEASE else answers["inventory_version"]
    assert (tmp_path / "devtools/PLUGIN_VERSION").read_text().strip() == expected
    done = run(tmp_path, BUILDER, "--check")
    assert done.returncode == 0, done.stdout + done.stderr
    return tmp_path


@pytest.mark.parametrize("candidate", [ORIGINAL, RELEASE], indirect=True, ids=["A01", "A02"])
def test_parity_baseline(candidate, installed):
    version = (candidate / "devtools/PLUGIN_VERSION").read_text().strip()
    expected = frozen_exports(RELEASE if version == "0.2.0" else ORIGINAL)
    assert len(set(expected["dvtp"]) | set(expected["dvtm"])) == 117
    assert expected["dvtp"][PHASE] != expected["dvtm"][PHASE]
    headers = {}
    for side, count in zip(SIDES, (111, 68)):
        package, project = installed(side, candidate)
        paths = {p.relative_to(package).as_posix(): (f"{p.lstat().st_mode:o}", hashlib.sha256(p.read_bytes()).hexdigest())
                 for p in package.rglob("*") if p.is_file()}
        assert paths == expected[side]
        assert len(paths) == count and sum(mode == "100755" for mode, _ in paths.values()) == 6
        assert len(list((package / "agents").glob("*.md"))) == (5 if side == "dvtp" else 0)
        assert json.loads((package / MANIFEST).read_text())["version"] == version
        names = set()
        for skill in (package / "skills").glob("*/SKILL.md"):
            text = skill.read_text()
            head = text.index("\n---\n") + 5
            note = build_plugins.note(side)
            assert text.startswith(note, head) and text.count(note) == 1
            name = re.search(r"^name: (\S+)$", text, re.M)[1]
            assert name == skill.parent.name
            names.add(name)
            if name != "process-phase":
                headers.setdefault(name, []).append(text.replace(note, "", 1))
        assert len(names) == 14
        done = subprocess.run([package / "bin/dvt-python", package / "skills/components/scripts/components_index.py",
                               "--help"], env=dict(os.environ, DVT_PYTHON=sys.executable), cwd=project,
                              text=True, capture_output=True)
        assert done.returncode == 0 and "usage:" in done.stdout, done.stderr
        shutil.rmtree(package)  # Neither install can satisfy the other's imports.
    pairs = [bodies for bodies in headers.values() if len(bodies) == 2]
    assert len(pairs) == 11 and all(left == right for left, right in pairs)


def test_parity_paired_addition(candidate):
    paired_addition(candidate)  # A03


def assert_refused(root, path, reason, *sides, setup=""):
    """Run the entire sequence before asserting, including after an unexpected write."""
    before = output_state(root)
    results = []
    for args in (("--check",), (), ("--check",)):
        if setup:
            code = "from devtools import build_plugins as b\n" + setup + "\nraise SystemExit(b.main())"
            done = run(root, "-c", code, *args)
        else:
            done = run(root, BUILDER, *args)
        after = output_state(root)
        changed = sorted(p for p in before.keys() | after.keys() if before.get(p) != after.get(p))
        results.append((done.returncode, done.stderr, changed))
    assert [status for status, _, _ in results] == [1, 1, 1], results
    for _, error, changed in results:
        assert not changed, changed
        assert "Traceback" not in error and path in error and re.search(reason, error.replace(path, ""), re.I), error
        for side in sides:
            assert any(side in line and path in line and re.search(reason, line, re.I)
                       for line in error.splitlines()), error
        if len(sides) > 1:
            assert [error.index(s) for s in sorted(sides)] == sorted(error.index(s) for s in sides), error


@pytest.mark.parametrize("case", ["B01", "B02", "B03", "B04", "B05", "B06", "C01"])
def test_parity_membership(candidate, case):
    researcher = candidate / "agents/phase-researcher.md"
    tests = candidate / "skills/phase/phase-tests"
    if case == "B01":
        path = "agents/phase-verifier.md"
        (candidate / path).unlink()
        assert_refused(candidate, "references/project", "rewrites that matched nothing")
        # Supply the lost rewrite example in shared prose without restoring the agent.
        with (candidate / READER).open("a") as f:
            f.write("\nSee `references/project.md`\nbeside the process-phase skill.\n")
        assert_refused(candidate, path, "missing|removed", "dvtp")
    elif case == "B02":
        (candidate / READER).unlink()
        assert_refused(candidate, READER, "missing|removed", *SIDES)
    elif case == "B03":
        path = "agents/phase-probe.md"
        shutil.copy2(researcher, candidate / path)
        assert_refused(candidate, path, "unexpected|unregistered|undeclared|extra", "dvtp")
    elif case == "B04":
        (tests / "references/examples.md").rename(tests / "references/examples-renamed.md")
        assert_refused(candidate, "skills/phase-tests/references/examples.md", "missing|removed", "dvtp")
    elif case == "B05":
        source = candidate / "skills/unregistered/SKILL.md"
        source.parent.mkdir()
        shutil.copy2(tests / "SKILL.md", source)
        assert_refused(candidate, "skills/unregistered", "unclassified|unmapped|unregistered|undeclared")
    elif case == "B06":
        researcher.unlink()
        assert_refused(candidate, "agents/phase-researcher.md", "missing|removed", "dvtp")
    else:
        with (tests / "references/checklist.md").open("a") as f:
            f.write("\nParity fixture.\n")
        assert_refused(candidate, "skills/phase-tests/references/checklist.md", "digest|changed|sha256", "dvtp")


def test_parity_unregistered_pair(candidate):
    (candidate / EXTRA).write_text("One shared reference.\n")
    assert_refused(candidate, EXTRA, "unexpected|unregistered|undeclared|extra", *SIDES)


def render_on(side, path, fault):
    """Inject a fault after one renderer returns, before the real build validates or writes."""
    return f"""
render = b.build_plugin
path = {path!r}
def altered(name, *args, **kwargs):
    files = render(name, *args, **kwargs)
    if name == {side!r}:
        {fault}
    return files
b.build_plugin = altered
"""


@pytest.mark.parametrize("side", SIDES)
@pytest.mark.parametrize("fault, path, reason", [
    ("add", EXTRA, "unexpected|unregistered|undeclared|extra"),
    ("remove", READER, "missing|removed"),
    ("redirect", READER, "source|origin"),
    ("collision", READER, "duplicate|collision"),
])
def test_parity_membership_one_side(candidate, side, fault, path, reason):
    if fault == "add":
        setup = f"b.PLUGINS[{side!r}]['files'][{path!r}] = {READER!r}"
    elif fault == "remove":
        setup = render_on(side, path, "del files[path]")
    elif fault == "collision":
        # Even identical bytes must not silently overwrite a destination.
        setup = f"b.PLUGINS[{side!r}]['files'][{path!r}] = {path!r}"
    else:
        # Only the source path differs. Preserve bytes, permissions and destination.
        shutil.copy2(candidate / READER, candidate / "shadow.md")
        setup = f"""
render, shipped = b.build_plugin, b.shipped
def altered(name, *args, **kwargs):
    def sources(folder):
        for source, relative in shipped(folder):
            if name == {side!r} and source == b.ROOT / {path!r}:
                source = b.ROOT / "shadow.md"
            yield source, relative
    b.shipped = sources
    return render(name, *args, **kwargs)
b.build_plugin = altered
"""
    assert_refused(candidate, path, reason, side, setup=setup)


@pytest.mark.parametrize("side", SIDES)
@pytest.mark.parametrize("fault, path, reason", [
    ("protocol", PHASE, "digest|sha256|protocol|changed"),
    ("mode", "bin/dvt-python", "mode|execut"),
    ("mode", "skills/components/scripts/rules_check.py", "mode|execut"),
    ("script", "skills/components/scripts/components_index.py", "differ|mismatch|bytes|payload"),
    ("prose", "skills/components/SKILL.md", "differ|mismatch|bytes|payload"),
    ("banner", "skills/components/SKILL.md", "banner|note|position"),
])
def test_parity_payload(candidate, side, fault, path, reason):
    # C02. A namespace outside the one generated banner is ordinary payload.
    other, = set(SIDES) - {side}
    if fault == "prose":
        with (candidate / path).open("a") as f:
            f.write(f"\nRun {other}:components.\n")
    change = {
        "protocol": f"files[path] = (b.OUT / {other!r} / path).read_bytes().replace("
                    f"b.note({other!r}).encode(), b.note(name).encode(), 1)",
        "mode": "b.MODES[b.OUT / name / path] &= ~0o100",
        "script": "files[path] += b'# unilateral change'",
        "prose": f"files[path] = files[path].replace(b'{other}:components', b'{side}:components')",
        "banner": "files[path] = files[path].replace(b.note(name).encode(), b'', 1) + b.note(name).encode()",
    }[fault]
    assert_refused(candidate, path, reason, side, setup=render_on(side, path, change))


def test_parity_payload_swap(candidate):
    roadmap, milestone = (candidate / f"skills/{workflow}/process-phase/SKILL.md"
                          for workflow in ("phase", "milestone"))
    left, right = roadmap.read_bytes(), milestone.read_bytes()
    roadmap.write_bytes(right)
    milestone.write_bytes(left)
    assert_refused(candidate, PHASE, "digest|sha256|protocol|changed", *SIDES)


@pytest.mark.parametrize("path", [POLICY, "skills/route-roadmap-phase/agents/openai.yaml",
                                  "agents/phase-implementer.md"])
def test_parity_payload_roadmap(candidate, path):
    if path.startswith("agents/"):
        change = "files[path] = files[path].replace(b'dvtp:', b'dvtm:')"
        reason = "digest|sha256|namespace|changed"
    else:
        change, reason = "del files[path]", "missing|removed"
    assert_refused(candidate, path, reason, "dvtp", setup=render_on("dvtp", path, change))


@pytest.mark.parametrize("fault, reason", [
    ("missing", "missing|not found|no such file|required"),
    ("malformed", "json|parse|expecting"), ("version", "version|schema"),
    ("duplicate-key", "duplicate|repeated"), ("unknown", "unknown|unexpected|field"),
    ("missing-group", "shared|required|missing"), ("missing-side", "dvtm|transitional"),
    ("type", "string|path|type"), ("traversal", "path|relative|traversal"),
    ("absolute", "path|relative|absolute"), ("wildcard", "path|literal|glob"),
    ("duplicate-path", "duplicate|repeated"), ("digest", "digest|sha256"),
])
def test_parity_invalid_inventory(candidate, fault, reason):
    path = candidate / INVENTORY
    data = json.loads(path.read_text())
    if fault == "missing":
        path.unlink()
    elif fault == "malformed":
        path.write_text("{")
    elif fault == "duplicate-key":
        path.write_text('{"version": 1,' + json.dumps(data)[1:])
    else:
        if fault == "version":
            data["version"] += 1
        elif fault == "unknown":
            data["exceptions"] = []
        elif fault == "missing-group":
            del data["shared"]
        elif fault == "missing-side":
            del data["transitional"]["dvtm"]
        elif fault == "digest":
            data["transitional"]["dvtp"][PHASE] = data["transitional"]["dvtp"][PHASE][:-1]
        else:
            item = {"type": 7, "traversal": "../escape", "absolute": "/tmp/escape",
                    "wildcard": "skills/*/SKILL.md", "duplicate-path": READER}[fault]
            data["shared"].append(item)
        path.write_text(json.dumps(data))
    assert_refused(candidate, "plugin_inventory.json", reason)
    if fault == "missing":
        main = runpy.run_path(str(candidate / BUILDER))["main"]
        with pytest.raises(SystemExit) as refusal:
            main(["--check"])
        assert refusal.value.code == f"{INVENTORY}: missing inventory"


@pytest.mark.parametrize("side", SIDES)
@pytest.mark.parametrize("field", ["name", "version", "repository", "source"])
def test_parity_invalid_metadata(candidate, side, field):
    # D02. Alter the serialized metadata, leaving the declarations intact.
    setup = f"""
encode = b.json.dumps
def corrupt(obj, *args, **kwargs):
    if isinstance(obj, dict) and obj.get("name") == {side!r} and {field!r} != "source":
        obj = dict(obj, {field}="wrong")
    if isinstance(obj, dict) and "plugins" in obj and {field!r} == "source":
        entry, = [p for p in obj["plugins"] if p["name"] == {side!r}]
        entry["source"] = "./plugins/wrong"
    return encode(obj, *args, **kwargs)
b.json.dumps = corrupt
"""
    assert_refused(candidate, "marketplace.json" if field == "source" else MANIFEST, field, side, setup=setup)


@pytest.mark.parametrize("side", SIDES)
@pytest.mark.parametrize("fault", ["stale", "symlink"])
def test_parity_no_writes(candidate, side, fault):
    path = Path("plugins") / side / READER
    copy = candidate / path
    if fault == "stale":
        copy.write_text("stale\n")
    else:
        target = candidate / "devtools/identical.md"
        copy.rename(target)
        copy.symlink_to(target)
    before = output_state(candidate)
    done = run(candidate, BUILDER, "--check")
    assert done.returncode == 1 and done.stdout.splitlines() == [f"stale: {path}"]
    assert output_state(candidate) == before


def parity_history(tmp_path, *, bootstrap=False, missing_runner=False):
    """G. Local full history, separate refs. Never create a worktree in the project."""
    root = tmp_path / "head"
    git(tmp_path, "clone", "-q", "--shared", "--no-checkout", "--no-tags", str(ROOT), str(root))
    git(root, "remote", "remove", "origin")
    git(root, "checkout", "-q", "--detach", RELEASE)
    assert git(root, "rev-parse", "--is-shallow-repository") == "false"
    install_checker(root)
    # Give the parent its own independent evidence, also editable in the proposed tree.
    evidence = root / NOTES.relative_to(ROOT)
    evidence.mkdir(parents=True)
    for name in ("file-inventory.csv", "phase-1-answers.json"):
        shutil.copy2(NOTES / name, evidence / name)
    for module in ("test_plugins.py", "test_release_plugins.py"):
        shutil.copy2(ROOT / "tests" / module, root / "tests" / module)
    if missing_runner:
        (root / BUILDER).unlink()
    if not bootstrap:
        commit(root, "Adopt the inventory")
    return root, git(root, "rev-parse", "HEAD")


def coordinated_deletion(root):
    drop_export(root, READER, amend_inventory=True)
    csv_file = root / NOTES.relative_to(ROOT) / "file-inventory.csv"
    rows = csv_file.read_text().splitlines(keepends=True)
    csv_file.write_text("".join(row for row in rows if f",{READER}," not in row))
    answers = csv_file.with_name("phase-1-answers.json")
    key = json.loads(answers.read_text())
    key["inputs_sha256"][csv_file.name] = hashlib.sha256(csv_file.read_bytes()).hexdigest()
    answers.write_text(json.dumps(key))
    git(root, "restore", "--source", RELEASE, "--", "tests/test_plugins.py", "tests/test_release_plugins.py")


CANONICAL = {"dvtp": "process-roadmap-phase", "dvtm": "process-milestone-phase"}


def migrate_packages(root):
    """G03. Keep each original body under its canonical name, with thin legacy aliases."""
    packages = {s: root / "plugins" / s for s in SIDES}
    protocols = {s: (p / PHASE).read_text() for s, p in packages.items()}
    policy = (packages["dvtp"] / POLICY).read_text()
    inventory = json.loads((root / INVENTORY).read_text())
    for side, package in packages.items():
        for origin, name in CANONICAL.items():
            for rel in inventory["transitional"][origin]:
                if rel in (PHASE, POLICY) or side == origin:
                    continue
                source, target = packages[origin] / rel, package / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                data = source.read_bytes().replace(build_plugins.note(origin).encode(), build_plugins.note(side).encode())
                target.write_bytes(data.replace(f"{origin}:phase-".encode(), f"{side}:phase-".encode()))
                shutil.copymode(source, target)
            canonical = package / "skills" / name / "SKILL.md"
            canonical.parent.mkdir()
            text = protocols[origin].replace(build_plugins.note(origin), build_plugins.note(side), 1)
            canonical.write_text(text.replace("name: process-phase\n", f"name: {name}\n", 1))
        roadmap = package / POLICY.replace("process-phase", CANONICAL["dvtp"])
        roadmap.parent.mkdir()
        roadmap.write_text(policy)
        (package / POLICY).parent.mkdir(exist_ok=True)
        (package / POLICY).write_text(policy if side == "dvtp" else policy.replace("false", "true"))
        controls = "disable-model-invocation: true\n" if side == "dvtp" else ""
        (package / PHASE).write_text(
            f"---\nname: process-phase\ndescription: Legacy phase entry.\n{controls}---\n"
            f"{build_plugins.note(side)}\nUse {side}:{CANONICAL[side]} with the original arguments. "
            f"For the other mode return {side}:{CANONICAL['dvtm' if side == 'dvtp' else 'dvtp']} without writing.\n")
    paths = [{p.relative_to(package).as_posix() for p in package.rglob("*") if p.is_file()}
             for package in packages.values()]
    assert paths[0] == paths[1]
    inventory.update(shared=sorted(paths[0] - {MANIFEST}), transitional={s: {} for s in SIDES})
    (root / INVENTORY).write_text(json.dumps(inventory))


@pytest.mark.parametrize("case, side", [
    ("clean", None), ("paired", None), ("deletion", None), ("unavailable", None),
    ("growth", "dvtp"), ("growth", "dvtm"), ("mode", "dvtp"), ("mode", "dvtm"),
    ("digest", "dvtp"), ("digest", "dvtm"), ("migration", None),
    ("lost-protocol", "dvtp"), ("lost-protocol", "dvtm"),
    ("alias-grant", "dvtm"), ("implicit-roadmap", "dvtp"),
])
def test_parity_merge_base(tmp_path, case, side):
    root, base = parity_history(tmp_path)
    trusted = tmp_path / "trusted"
    git(root, "worktree", "add", "-q", "--detach", str(trusted), base)
    reason = None
    if case == "paired":
        paired_addition(root)
    elif case == "deletion":
        coordinated_deletion(root)
        reason = READER
    elif case == "unavailable":
        reason = base = "missing-parity-base"
    elif case == "growth":
        (root / "plugins" / side / EXTRA).write_text("Unilateral addition\n")
        reason = EXTRA
    elif case == "mode":
        reason = "bin/dvt-python"
        (root / "plugins" / side / reason).chmod(0o644)
    elif case == "digest":
        # The proposed digest agrees with the rewritten protocol. The parent's does not.
        reason = PHASE
        path = root / "plugins" / side / PHASE
        path.write_bytes(path.read_bytes() + b"\nChanged.\n")
        inventory = json.loads((root / INVENTORY).read_text())
        inventory["transitional"][side][PHASE] = hashlib.sha256(path.read_bytes()).hexdigest()
        (root / INVENTORY).write_text(json.dumps(inventory))
    elif case != "clean":
        migrate_packages(root)
        if case == "lost-protocol":
            # Both packages agree and both names survive. Only the body is lost.
            reason = CANONICAL[side]
            for package in SIDES:
                path = root / "plugins" / package / "skills" / reason / "SKILL.md"
                path.write_text(path.read_text().split("\n---\n", 1)[0] + "\n---\n" + build_plugins.note(package))
        elif case == "alias-grant":
            reason = PHASE
            path = root / "plugins" / side / PHASE
            path.write_text(path.read_text().replace("description:", "allowed-tools: Bash\ndescription:", 1))
        elif case == "implicit-roadmap":
            reason = POLICY
            path = root / "plugins" / side / POLICY
            path.write_text(path.read_text().replace("false", "true"))
    # A parent comparison may read the candidate as data only.
    (root / BUILDER).write_text("raise SystemExit('candidate Python executed')\n")
    commit(root, "Propose candidate")
    before = output_state(root)
    done = run(root, trusted / BUILDER, "--check", "--parity-base", base)
    assert output_state(root) == before
    assert done.returncode == (1 if reason else 0), done.stdout + done.stderr
    assert "candidate Python executed" not in done.stderr and "Traceback" not in done.stderr
    if reason:
        assert reason in done.stderr, done.stderr


def migration_history(tmp_path, case="successor"):
    """The first PR can include both the migration and later paired edits."""
    root, base = parity_history(tmp_path)
    migrate_packages(root)
    protocol = f"skills/{CANONICAL['dvtm']}/SKILL.md"
    market = root / ".claude-plugin/marketplace.json"
    original = market.read_bytes()
    if case == "fake":
        for side in SIDES:
            path = root / "plugins" / side / protocol
            path.write_text(path.read_text() + "\nAlready changed.\n")
    if case == "bad-market":
        market.write_text("{}")
    if case == "lost-addition":
        inventory = json.loads((root / INVENTORY).read_text())
        inventory["shared"].append(EXTRA)
        (root / INVENTORY).write_text(json.dumps(inventory))
        for side in SIDES:
            (root / "plugins" / side / EXTRA).write_text("New at migration.\n")
    # Neither the intermediate checker nor the final one is a trusted runner.
    (root / BUILDER).write_text("raise SystemExit('archived checker executed')\n")
    commit(root, "Migrate both protocols")
    migration = git(root, "rev-parse", "HEAD")
    market.write_bytes(original)
    if case in {"lost-addition", "deletion"}:
        lost = EXTRA if case == "lost-addition" else READER
        inventory = json.loads((root / INVENTORY).read_text())
        inventory["shared"].remove(lost)
        (root / INVENTORY).write_text(json.dumps(inventory))
        for side in SIDES:
            (root / "plugins" / side / lost).unlink()
    for side in SIDES:
        for name in (protocol, "skills/phase-tests/SKILL.md"):
            path = root / "plugins" / side / name
            path.write_text(path.read_text() + "\nPaired edit.\n")
    shutil.copy2(ROOT / BUILDER, root / BUILDER)
    commit(root, "Edit paired payloads")
    if case == "squash":
        # The object still exists but is no longer an ancestor.
        squashed = git(root, "-c", "user.name=t", "-c", "user.email=t@example.com",
                       "commit-tree", "HEAD^{tree}", "-p", base, "-m", "Squash")
        git(root, "switch", "-q", "--detach", squashed)
    return root, base, migration


@pytest.mark.parametrize("case, reason", [
    ("successor", None), ("squash", "process-milestone-phase"), ("fake", "process-milestone-phase"),
    ("bad-market", "marketplace.json"), ("deletion", READER), ("lost-addition", EXTRA),
])
def test_parity_migration_history(tmp_path, case, reason):
    root, base, migration = migration_history(tmp_path, case)
    if not reason:
        control = run(root, ROOT / BUILDER, "--check", "--parity-base", migration)
        assert control.returncode == 0, control.stderr
    for split in (base, RELEASE):
        done = run(root, ROOT / BUILDER, "--check", "--parity-base", split)
        assert done.returncode == int(bool(reason)), done.stderr
        assert "archived checker executed" not in done.stderr
        if reason:
            assert reason in done.stderr, done.stderr


@pytest.mark.parametrize("target, changes", [
    ("manifest", {"hooks": {}, "mcpServers": {}, "skills": "./bin"}),
    ("entry", {"hooks": {}, "commands": [], "strict": False}),
    ("market", {"hooks": {}}), ("entry", {"keywords": [{}]}),
    ("manifest", {"description": {"hooks": {}}}),
    ("descriptive", {"description": "Updated prose.", "keywords": ["updated"]}),
])
def test_parity_metadata_schema(tmp_path, target, changes):
    root, base = parity_history(tmp_path)
    manifest = root / "plugins/dvtp" / MANIFEST
    market = root / ".claude-plugin/marketplace.json"
    if target in {"manifest", "descriptive"}:
        manifest.write_text(json.dumps({**json.loads(manifest.read_text()), **changes}))
    if target != "manifest":
        value = json.loads(market.read_text())
        (value if target == "market" else value["plugins"][0]).update(changes)
        market.write_text(json.dumps(value))
    done = run(root, ROOT / BUILDER, "--check", "--parity-base", base)
    assert done.returncode == int(target != "descriptive"), done.stderr
    if target != "descriptive":
        assert (MANIFEST if target == "manifest" else "marketplace.json") in done.stderr


@pytest.mark.parametrize("relative", ["skills/__pycache__/SKILL.md", "skills/.DS_Store"])
def test_parity_tracked_cache(tmp_path, relative):
    root, base = parity_history(tmp_path)
    extra = root / "plugins/dvtp" / relative
    extra.parent.mkdir(exist_ok=True)
    extra.write_text("Local cache.\n")
    checks = [("--check",), ("--check", "--parity-base", base)]
    for args in checks + [()]:
        assert run(root, BUILDER, *args).returncode == 0
    assert extra.read_text() == "Local cache.\n"
    git(root, "add", "-f", "--", str(extra.relative_to(root)))
    commit(root, "Track a hidden export")
    results = [run(root, BUILDER, *args) for args in checks + [()]]
    assert [r.returncode for r in results] == [1, 1, 1]
    assert all(relative in r.stdout + r.stderr for r in results)
    assert extra.read_text() == "Local cache.\n"


@pytest.mark.parametrize("header", [
    'name: "coders"  # name\ndescription: >-\n  First line\n  second line',
    "name:   'coders'\n# note\ndescription: |\n  A quoted # example\n  More text",
    "name:  coders  \nallowed-tools:  # tools\n  - Read\n  - 'Grep'\n",
])
def test_parity_skill_header(header):
    path = "skills/coders/SKILL.md"
    data = f"---\n{header}\n---\n{build_plugins.note('dvtp')}Body".encode()
    fields, raw, body = build_plugins.skill_parts(data, "dvtp", path)
    assert fields["name"] == "coders" and body == b"Body"
    assert raw == f"---\n{header}\n---\n".encode()


@pytest.mark.parametrize("policy, expected", [
    ("# explicit\npolicy:  # note\n    allow_implicit_invocation: false # stay explicit\n", False),
    ("policy: {allow_implicit_invocation: true} # default\n", True),
    ("policy:\n  allow_implicit_invocation: 'false'", None),
    ("policy:\n  allow_implicit_invocation: true\n  allow_implicit_invocation: false", None),
    ("policy: {allow_implicit_invocation: false, grants: [Bash]}", None),
    ("interface:\n  display_name: example\npolicy:\n  allow_implicit_invocation: false", None),
])
def test_parity_closed_policy(policy, expected):
    if expected is None:
        with pytest.raises(ValueError, match="allow_implicit_invocation"):
            build_plugins.implicit_invocation(policy.encode())
    else:
        assert build_plugins.implicit_invocation(policy.encode()) is expected


@pytest.fixture(scope="module")
def union_files(tmp_path_factory):
    root, _ = parity_history(tmp_path_factory.mktemp("permissions"))
    migrate_packages(root)
    files = build_plugins.disk_packages(root)["dvtp"]
    assert not build_plugins.union_controls("dvtp", files)
    return files


@pytest.mark.parametrize("fault", ["suffix", "prefix", "quoted-boolean", "duplicate", "list-grant",
                                    "roadmap-grant", "milestone-grant", "nested", "dedented"])
def test_parity_union_permissions(union_files, fault):
    files = union_files.copy()
    path = PHASE
    if fault in {"roadmap-grant", "milestone-grant"}:
        path = f"skills/process-{fault.split('-')[0]}-phase/SKILL.md"
    data = files[path].data.decode()
    token = "dvtp:process-roadmap-phase"
    if fault in {"suffix", "prefix"}:
        data = data.replace(token, token + "-v2" if fault == "suffix" else "other-" + token)
    elif fault == "roadmap-grant":
        data = data.replace("allowed-tools: ", "allowed-tools: Bash ")
    elif fault == "quoted-boolean":
        data = data.replace(": true\n", ": 'true'\n")
    elif fault == "dedented":
        data = data.replace("description: Legacy phase entry.", "description: >\n    Legacy\n  allowed-tools: Bash")
    else:
        grant = {"duplicate": "name: process-phase", "list-grant": "allowed-tools:\n  - Bash",
                 "milestone-grant": "allowed-tools: Bash", "nested": "  allowed-tools: Bash"}[fault]
        data = data.replace("\n---\n", f"\n{grant}\n---\n", 1)
    files[path] = files[path]._replace(data=data.encode())
    assert any(path in error for error in build_plugins.union_controls("dvtp", files))
