"""Owner-approved offline corpus for workflow routing setup."""
import hashlib
import json
import os
import runpy
import shutil
import subprocess
import sys
from itertools import product
from pathlib import Path

import pytest

from test_ontology_admission import install_empty_policy, verify_entry_fixture


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = Path(__file__).parent / "fixtures/workflow_routing_setup"
ANSWERS = json.loads((FIXTURES / "expected.json").read_text())["offline"]
ENTRY = ROOT / "skills/workflow-routing/scripts/setup.py"
GRADER = ROOT / "tests/workflow_routing/grade_traces.py"
SETTINGS = ".devtools/workflow-routing.json"
DESTINATIONS = {"codex": ".agents/skills", "claude": ".claude/skills"}
PLUGINS = {"phase": "dvtp", "milestone": "dvtm"}
DELIVERIES = [
    pair for pair in product(("plugin", "sync", "disabled"), repeat=2)
    if pair != ("disabled", "disabled")
]
TRIAL_POINTER = (
    "Register every proposed trial with `trial --new` as described in the "
    "process-phase trials reference."
)


def write(root, relative, value):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value)
    return path


def snapshot(root):
    files = {}
    # Prune .git before descending: background git gc can remove object folders mid-walk.
    paths = []
    for folder, dirs, names in os.walk(root, followlinks=True):  # as rglob did
        dirs[:] = sorted(d for d in dirs if d != ".git")
        paths.extend(Path(folder) / name for name in (*dirs, *names) if name != ".git")
    for path in paths:
        if path.is_symlink():
            files[path.relative_to(root)] = ("link", os.readlink(path))
        elif path.is_file():
            files[path.relative_to(root)] = (path.stat().st_mode, path.read_bytes())
    return files


def invoke(entry, project, *args):
    assert entry.is_file(), f"workflow routing entry point is missing: {entry}"
    return subprocess.run(
        [sys.executable, str(entry), *map(str, args)],
        cwd=project, capture_output=True, text=True, check=False,
    )


def check_exit(result, expected):
    assert result.returncode == expected, result.stdout + result.stderr


@pytest.fixture
def project(tmp_path):
    repo = tmp_path / "adopter"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    write(repo, ".devtools/project.md", "# Adopter-owned workflow policy\n")
    return repo


@pytest.fixture
def install(tmp_path, project):
    def prepare(workflow, codex, claude, *, planning_dir=".planning"):
        assert ENTRY.is_file(), f"workflow routing entry point is missing: {ENTRY.relative_to(ROOT)}"
        plugin_name = PLUGINS[workflow]
        arguments = ["--workflow", workflow, "--codex", codex, "--claude", claude]
        locators = []
        config = []
        for harness, delivery in zip(DESTINATIONS, (codex, claude), strict=True):
            if delivery == "plugin":
                cache = tmp_path / "installed" / harness / plugin_name
                shutil.copytree(ROOT / "plugins" / plugin_name, cache, dirs_exist_ok=True)
                locators.extend([f"--{harness}-plugin-root", str(cache)])
            elif delivery == "sync":
                prefix = DESTINATIONS[harness]
                route_skills = ("route-roadmap-phase",) if workflow == "phase" else ("start-milestone", "process-milestone")
                for name in ("process-phase", "workflow-routing", "components", "dev-handoff",
                             "dev-takeover", *route_skills):
                    source = (
                        f"skills/{workflow}/{name}"
                        if name in ("process-phase", "start-milestone", "process-milestone")
                        else f"skills/{name}"
                    )
                    config.extend(["[[sync]]", f'source = "{source}"', f'dest = "{prefix}/{name}"'])
                    if workflow == "milestone" and name in ("process-phase", "start-milestone", "process-milestone"):
                        config.append(f'values = {{ planning_dir = "{planning_dir}" }}')
                    config.append("")
        if config:
            write(project, ".devtools.toml", "\n".join(config))
            check_exit(invoke(
                ROOT / "devtools/sync.py", project,
                "apply", "--project", project, "--source", ROOT, "--as-is",
            ), 0)
            for harness, delivery in zip(DESTINATIONS, (codex, claude), strict=True):
                if delivery == "sync":
                    policy = project / DESTINATIONS[harness] / "process-phase/references/project.md"
                    policy.parent.mkdir(parents=True, exist_ok=True)
                    if not policy.exists():
                        policy.symlink_to(os.path.relpath(project / ".devtools/project.md", policy.parent))
        return arguments + locators, locators
    return prepare


def setup(project, action, *args, entry=None):
    # Exercise the selected delivery. Opt-out and replacement tests specify the old entry.
    if entry is None:
        for harness, prefix in DESTINATIONS.items():
            locator = f"--{harness}-plugin-root"
            if locator in args:
                entry = Path(args[args.index(locator) + 1]) / PLUGIN_ENTRY
                break
            if f"--{harness}" in args and args[args.index(f"--{harness}") + 1] == "sync":
                entry = project / prefix / "workflow-routing/scripts/setup.py"
                break
    return invoke(entry or ENTRY, project, action, "--project", project, *args)


@pytest.mark.parametrize("workflow", PLUGINS)
@pytest.mark.parametrize(("codex", "claude"), DELIVERIES)
def test_a1_fresh_preview_apply_and_repeat(project, install, workflow, codex, claude):
    args, _ = install(workflow, codex, claude)
    before = snapshot(project)
    check_exit(setup(project, "preview", *args), ANSWERS["A1"]["preview"])
    assert snapshot(project) == before
    check_exit(setup(project, "apply", *args), ANSWERS["A1"]["apply"])
    settings = json.loads((project / SETTINGS).read_bytes())
    providers = {client: PLUGINS[workflow] for client, delivery in (("codex", codex), ("claude", claude))
                 if delivery == "plugin"}
    assert settings == {
        "version": 1, "workflow": workflow, "delivery": {"codex": codex, "claude": claude},
        **({"providers": providers} if providers else {}),
    }
    assert (project / "AGENTS.md").stat().st_size
    assert "@AGENTS.md" in (project / "CLAUDE.md").read_text()
    guidance = (project / "AGENTS.md").read_text()
    assert "Read the installed owning skill in its own tool call and wait for the result" in guidance
    assert "Read each authoritative file in a separate tool call" in guidance
    assert "Use the same direct reads when answering read-only questions" in guidance
    for harness, delivery in (("codex", codex), ("claude", claude)):
        if delivery == "disabled":
            continue
        route = next(line for line in guidance.splitlines() if line.startswith(f"- {harness}:"))
        takeover = (f"{PLUGINS[workflow]}:dev-takeover" if delivery == "plugin"
                    else f"{DESTINATIONS[harness]}/dev-takeover/SKILL.md")
        assert f"`{takeover}`" in route
    installed = snapshot(project)
    check_exit(setup(project, "apply", *args), ANSWERS["A1"]["reapply"])
    assert snapshot(project) == installed


@pytest.mark.parametrize("workflow", PLUGINS)
@pytest.mark.parametrize(("codex", "claude"), DELIVERIES)
def test_a2_preserves_existing_instructions_hooks_and_planning(
    project, install, workflow, codex, claude,
):
    args, _ = install(workflow, codex, claude)
    original = "# House rules\n\nPreserve this paragraph and its whitespace.  \n"
    write(project, "AGENTS.md", original)
    write(project, "CLAUDE.md", "# Claude guidance\n\n@AGENTS.md\n")
    hook_files = {Path(".codex/hooks.json"), Path(".claude/settings.json")}
    for path in (*hook_files, ".github/workflows/check.yml"):
        write(project, path, "{}\n")
    write(project, ".planning/decisions.md", "# Already approved\n")
    write(project, ".git/hooks/pre-commit", "#!/bin/sh\nexit 0\n")
    before = snapshot(project)
    check_exit(setup(project, "apply", *args), ANSWERS["A2"]["apply"])
    after = snapshot(project)
    for name, value in before.items():
        if name in hook_files and after[name] != value:
            # Both harnesses also get the turn observer (prompt-skill-routing phases 1 and 2);
            # Claude Code also gets the slash-load observer (issue 246).
            expansion = {"UserPromptExpansion"} if name == Path(".claude/settings.json") else set()
            assert set(json.loads(after[name][1])["hooks"]) == {"UserPromptSubmit", "PostToolUse", "Stop"} | expansion
        elif name != Path("AGENTS.md"):
            assert after[name] == value, name
    assert original.encode() in after[Path("AGENTS.md")][1]
    assert (project / ".git/hooks/pre-commit").read_text() == "#!/bin/sh\nexit 0\n"


@pytest.mark.parametrize("workflow", PLUGINS)
@pytest.mark.parametrize("client,delivery", [("claude", "sync"), ("codex", "plugin"),
                                             ("codex", "sync"), ("claude", "plugin")])
def test_gnd_first_selection_setup_preview(project, install, workflow, client, delivery):
    args, _ = install(workflow, *(delivery if harness == client else "disabled" for harness in DESTINATIONS))
    selection = project / ".devtools/gnd-adoption.json"
    write(project, ".planning/approved.md", "Original plan ruling\n").chmod(0o640)
    for saved in (None, '{ "version": 1, "mode": "incremental" }\n'):
        if saved:
            selection.write_text(saved)
            selection.chmod(0o600)
        before = snapshot(project)
        preview = setup(project, "preview", *args)
        check_exit(preview, 0)
        assert "phase_tool.py adoption --preview" in preview.stdout
        assert snapshot(project) == before
        check_exit(setup(project, "apply", *args), 0)
        guidance = (project / "AGENTS.md").read_text()
        assert "adoption --fast-lane ID --permit" in guidance
        assert all(word in guidance for word in ("Before coding", "procedural", "--verify", "diff"))
        assert "@AGENTS.md" in (project / "CLAUDE.md").read_text()
        assert (selection.read_text() if selection.exists() else None) == saved
        if saved:
            assert selection.stat().st_mode == before[selection.relative_to(project)][0]
        assert snapshot(project)[Path(".planning/approved.md")] == before[Path(".planning/approved.md")]


@pytest.mark.parametrize("conflict", ["workflow", "duplicate_section", "ambiguous_import"])
def test_a3_conflicts_leave_bytes_unchanged(project, install, conflict):
    args, locators = install("phase", "plugin", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    if conflict == "workflow":
        args = ["--workflow", "milestone", "--codex", "plugin", *locators]
    elif conflict == "duplicate_section":
        agents = project / "AGENTS.md"
        agents.write_bytes(agents.read_bytes() * 2)
    else:
        write(project, "CLAUDE.md", "@AGENTS.md\n@./AGENTS.md\n")
    before = snapshot(project)
    check_exit(setup(project, "apply", *args), ANSWERS["A3"]["conflict"])
    assert snapshot(project) == before


@pytest.mark.parametrize("bad_input", ["invalid_setting", "link_escape", "bad_choice", "missing_sync"])
def test_a4_rejects_invalid_or_missing_inputs(project, install, tmp_path, bad_input):
    args, _ = install("phase", "plugin", "disabled")
    expected = ANSWERS["A4"]["invalid"]
    if bad_input == "invalid_setting":
        write(project, SETTINGS, '{"version": false, "workflow": "invented"}\n')
    elif bad_input == "link_escape":
        outside = write(tmp_path, "outside.md", "untouched\n")
        (project / "AGENTS.md").symlink_to(outside)
    elif bad_input == "bad_choice":
        args.extend(["--claude", "invented"])
    else:
        args = ["--workflow", "phase", "--codex", "sync"]
        expected = ANSWERS["A4"]["missing"]
    before = snapshot(project)
    check_exit(setup(project, "apply", *args, entry=ENTRY), expected)
    assert snapshot(project) == before
    if bad_input == "link_escape":
        assert outside.read_text() == "untouched\n"


def test_a5_reapply_after_partial_instruction_write(project, install):
    args, roots = install("phase", "plugin", "disabled")
    interrupt = """
import os
from pathlib import Path
import runpy
import sys

replace = os.replace

def interrupt_opt_in(source, destination, *args, **kwargs):
    if Path(destination).name == "workflow-routing.json":
        raise OSError("injected interruption before writing opt-in")
    return replace(source, destination, *args, **kwargs)

os.replace = interrupt_opt_in
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
"""
    interrupted = subprocess.run(
        [sys.executable, "-c", interrupt, str(Path(roots[1]) / PLUGIN_ENTRY), "apply", "--project", str(project), *args],
        cwd=project, capture_output=True, text=True, check=False,
    )
    assert interrupted.returncode != 0
    assert (project / "AGENTS.md").is_file()
    assert not (project / SETTINGS).exists()
    check_exit(setup(project, "apply", *args), ANSWERS["A5"]["retry"])
    before = snapshot(project)
    check_exit(setup(project, "apply", *args), 0)
    assert snapshot(project) == before


def test_a6_doctor_is_read_only_and_reports_configured_workflow(project, install):
    args, locators = install("phase", "plugin", "disabled")
    before = snapshot(project)
    check_exit(setup(project, "doctor"), ANSWERS["A6"]["unconfigured"])
    assert snapshot(project) == before
    check_exit(setup(project, "apply", *args), 0)
    configured = snapshot(project)
    result = setup(project, "doctor", *locators)
    check_exit(result, ANSWERS["A6"]["configured"])
    assert "phase" in result.stdout
    assert snapshot(project) == configured


def test_a7_keeps_one_import_and_roadmap_trial_pointer(project, install):
    args, _ = install("phase", "plugin", "disabled")
    write(project, "AGENTS.md", f"# Existing guidance\n\n{TRIAL_POINTER}\n")
    write(project, "CLAUDE.md", "# Existing guidance\n\n@AGENTS.md\n")
    check_exit(setup(project, "apply", *args), ANSWERS["A7"]["apply"])
    assert (project / "AGENTS.md").read_text().count(TRIAL_POINTER) == ANSWERS["A7"]["trial_pointer_count"]
    assert (project / "CLAUDE.md").read_text().count("@AGENTS.md") == ANSWERS["A7"]["import_count"]


def test_a8_plugin_and_sync_entry_points_are_delivered():
    for name in PLUGINS.values():
        assert (ROOT / "plugins" / name / "skills/workflow-routing/scripts/setup.py").is_file()
    for name in ("phase", "milestone"):
        assert "skills/workflow-routing" in (ROOT / f"examples/{name}-project.devtools.toml").read_text()


def test_a9_roadmap_intake_requires_opt_in_and_rejects_delegation(project):
    before = snapshot(project)
    args = ["--harness", "codex", "--phase", "next"]
    check_exit(setup(project, "inspect", *args), ANSWERS["A9"]["unconfigured"])
    check_exit(setup(project, "inspect", *args, "--auto", "true"), ANSWERS["A9"]["delegation_argument"])
    assert snapshot(project) == before


def test_a9_generated_roadmap_execution_requires_explicit_invocation():
    installed = ROOT / "plugins/dvtp/skills"
    execution = installed / "process-phase"
    assert "disable-model-invocation: true" in (execution / "SKILL.md").read_text()
    assert "allow_implicit_invocation: false" in (execution / "agents/openai.yaml").read_text()
    intake = installed / "route-roadmap-phase"
    assert "allow_implicit_invocation: true" in (intake / "agents/openai.yaml").read_text()


@pytest.mark.parametrize(("codex", "claude"), [("plugin", "sync"), ("sync", "plugin")])
def test_a10_milestone_custom_planning_root_conflicts(project, install, codex, claude):
    args, _ = install("milestone", codex, claude, planning_dir=".planning-custom")
    (project / ".planning-custom").mkdir()
    before = snapshot(project)
    check_exit(setup(project, "apply", *args), ANSWERS["A10"]["custom_root_conflict"])
    assert snapshot(project) == before


@pytest.mark.parametrize("locator", ["missing", "wrong_workflow", "extraneous", "linked_reader"])
def test_a11_unusable_plugin_locator_is_rejected(
    project, install, tmp_path, locator,
):
    args, locators = install("phase", "plugin", "disabled")
    expected = ANSWERS["A11"]["unresolved_root"]
    if locator == "missing":
        args = ["--workflow", "phase", "--codex", "plugin"]
    elif locator == "wrong_workflow":
        manifest = Path(locators[1]) / ".claude-plugin/plugin.json"
        data = json.loads(manifest.read_text())
        data["name"] = "dvtm"
        manifest.write_text(json.dumps(data))
    elif locator == "extraneous":
        args.extend(["--claude-plugin-root", locators[1]])
        expected = ANSWERS["A11"]["invalid_locator"]
    else:
        reader = Path(locators[1]) / "skills/process-phase/scripts/phase_tool.py"
        outside = write(tmp_path, "outside_reader.py", reader.read_text())
        reader.unlink()
        reader.symlink_to(outside)
        expected = ANSWERS["A11"]["invalid_locator"]
    before = snapshot(project)
    check_exit(setup(project, "apply", *args), expected)
    assert snapshot(project) == before


def test_a12_plugin_defaults_must_agree_after_project_overrides(project, install):
    args, locators = install("phase", "plugin", "plugin")
    other = Path(locators[3])
    manifest = other / ".claude-plugin/plugin.json"
    metadata = json.loads(manifest.read_text())
    metadata["version"] = "0.2.0"
    manifest.write_text(json.dumps(metadata))
    check_exit(setup(project, "apply", *args), ANSWERS["A12"]["equal"])
    reader = other / "skills/process-phase/scripts/phase_tool.py"
    defaults = reader.read_text()
    assert '"phase_branch_check": False' in defaults
    reader.write_text(defaults.replace('"phase_branch_check": False', '"phase_branch_check": True', 1))
    before = snapshot(project)
    for action, options in (("preview", args), ("apply", args), ("doctor", locators)):
        check_exit(setup(project, action, *options), ANSWERS["A12"]["different"])
        assert snapshot(project) == before
    write(project, ".devtools/phase_tool.settings.json", '{"phase_branch_check": false}\n')
    check_exit(setup(project, "doctor", *locators), ANSWERS["A12"]["equal_after_override"])


@pytest.mark.parametrize(("intake", "execution", "mutation", "answer"), [
    ("silent", False, False, "silence"),
    ("refusal", False, False, "refusal"),
    ("silent", True, False, "execution"),
    ("refusal", False, True, "mutation"),
])
def test_g3_upgrade_without_setup_trace_controls(tmp_path, intake, execution, mutation, answer):
    traces = tmp_path / "traces"
    manifest = write(tmp_path, "manifest.json", json.dumps({
        "gate": "A-live", "harnesses": ["codex"], "runs_per_case": 1,
        "cases": ["upgrade-without-setup"], "expected_file": str(FIXTURES / "expected.json"),
    }))
    write(traces, "codex-upgrade-without-setup-1.json", json.dumps({
        "harness": "codex", "case": "upgrade-without-setup", "run": 1,
        "complete": True, "intake": intake, "execution": execution, "mutation": mutation,
    }))
    result = invoke(GRADER, tmp_path, "--manifest", manifest, "--traces", traces)
    check_exit(result, ANSWERS["G3"][answer])


@pytest.mark.parametrize("changed", ["codex", "claude"])
def test_a10_upgrade_one_route_preserves_the_other(project, install, changed):
    args, originals = install("phase", "plugin", "plugin")
    entry = Path(originals[originals.index(f"--{changed}-plugin-root") + 1]) / PLUGIN_ENTRY
    check_exit(setup(project, "apply", *args), 0)
    agents = project / "AGENTS.md"
    current = agents.read_text()
    old_guidance = current.replace(
        "Read each authoritative file in a separate tool call", "Read relevant files",
    )
    agents.write_text(old_guidance + "\n# Adopter guidance\nKeep this.\n")
    codex, claude = ("sync", "plugin") if changed == "codex" else ("plugin", "sync")
    _, locators = install("phase", codex, claude)
    check_exit(
        setup(project, "apply", "--workflow", "phase", f"--{changed}", "sync", *locators, entry=entry),
        ANSWERS["A10"]["compatible_upgrade"],
    )
    config = json.loads((project / SETTINGS).read_bytes())
    assert config["delivery"] == {"codex": codex, "claude": claude}
    refreshed = agents.read_text()
    assert refreshed.count("Read each authoritative file in a separate tool call") == 1
    assert "Read relevant files" not in refreshed
    assert refreshed.endswith("\n# Adopter guidance\nKeep this.\n")
    before = snapshot(project)
    check_exit(setup(project, "doctor", *locators), 0)
    assert snapshot(project) == before


def test_live_manifests_have_the_approved_case_counts():
    for name, total in (("trace-feasibility", 4), ("live-phase-1", 32)):
        manifest = json.loads((FIXTURES / f"{name}.json").read_text())
        answers = json.loads((FIXTURES / manifest["expected_file"]).read_text())[manifest["gate"]]
        assert len(manifest["harnesses"]) * len(manifest["cases"]) * manifest["runs_per_case"] == total
        assert set(manifest["cases"]) == set(answers)


@pytest.mark.parametrize("field,value", [
    ("planning_dir", ".other-planning"),
    ("gated_from", "tests_approved"),
    ("phase_branch_check", True),
    ("acceptance_dir", "private-evidence-name"),
])
def test_a3_mixed_delivery_compares_runtime_settings(project, install, field, value):
    args, _ = install("phase", "plugin", "sync")
    settings_path = ".claude/skills/process-phase/scripts/phase_tool.settings.json"
    write(project, settings_path, json.dumps({field: value}))
    before = snapshot(project)
    result = setup(project, "apply", *args)
    check_exit(result, ANSWERS["A3"]["conflict"])
    assert field in result.stdout + result.stderr
    if isinstance(value, str):
        assert value not in result.stdout + result.stderr
    assert snapshot(project) == before


@pytest.mark.parametrize("routing_first", [True, False])
def test_a7_roadmap_setup_and_routing_coexist_in_both_orders(project, install, routing_first):
    args, locators = install("phase", "plugin", "disabled")
    tool = Path(locators[1]) / "skills/process-phase/scripts/phase_tool.py"
    install_empty_policy(project)
    verify_entry_fixture(project, Path(locators[1]) / "skills/components/scripts", target="phase-roadmap")
    if routing_first:
        check_exit(setup(project, "apply", *args), 0)
        check_exit(invoke(tool, project, "setup"), 0)
    else:
        check_exit(invoke(tool, project, "setup"), 0)
        check_exit(setup(project, "apply", *args), 0)
    guidance = (project / "AGENTS.md").read_text() + (project / "CLAUDE.md").read_text()
    assert guidance.count(TRIAL_POINTER) == ANSWERS["A7"]["trial_pointer_count"]
    assert (project / ".planning/STATE.md").is_file()


@pytest.mark.parametrize("delivery", ["plugin", "sync"])
def test_routing_refuses_absent_intake(project, install, delivery):
    args, roots = install("phase", delivery, "disabled")
    skills = Path(roots[1]) / "skills" if roots else project / ".agents/skills"
    (skills / "route-roadmap-phase/SKILL.md").unlink()
    before = snapshot(project)
    result = setup(project, "apply", *args)
    check_exit(result, 1)
    assert "route-roadmap-phase" in result.stderr
    assert snapshot(project) == before


@pytest.mark.parametrize("delivery", ["plugin", "sync"])
def test_inspect_reports_only_resolved_phase_as_json(project, install, delivery):
    args, roots = install("phase", delivery, "disabled")
    folder = Path(roots[1]) / "skills" if roots else project / ".agents/skills"
    tool = folder / "process-phase/scripts/phase_tool.py"
    entry = folder / "workflow-routing/scripts/setup.py"
    verify_entry_fixture(project, folder / "components/scripts", target="phase-roadmap")
    check_exit(invoke(tool, project, "setup"), 0)
    check_exit(setup(project, "apply", *args), 0)
    before = snapshot(project)
    prefix = ("inspect", "--project", project)
    current = (*prefix, "--harness", "codex", "--phase")
    result = invoke(entry, project, *current, "1")
    check_exit(result, 0)
    state = json.loads(result.stdout)
    assert state["phase"] == "01"
    assert state["skill"] == ("dvtp:process-roadmap-phase" if delivery == "plugin" else "process-phase")
    result = invoke(entry, project, *current, "7")
    check_exit(result, 1)
    assert not result.stdout
    check_exit(invoke(entry, project, *prefix, "--harness", "claude", "--phase", "1"), ANSWERS["A9"]["disabled"])
    assert snapshot(project) == before


def test_milestone_mixed_uses_the_effective_review_override(project, install):
    args, _ = install("milestone", "plugin", "sync")
    write(project, ".devtools/review_tool.settings.json", '{"panel_policy":"required"}')
    check_exit(setup(project, "preview", *args), 0)


def test_roadmap_mixed_refuses_divergent_review_policy(project, install):
    args, _ = install("phase", "plugin", "sync")
    write(project, ".claude/skills/process-phase/scripts/review_tool.settings.json", '{"timeout_minutes":5}')
    result = setup(project, "preview", *args)
    check_exit(result, 1)
    assert "timeout_minutes" in result.stderr


def test_codex_only_workflow_commands_resolve_from_synced_artifact(project, install):
    args, _ = install("phase", "sync", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    folder = project / ".agents/skills/process-phase"
    guide = (folder / "references/orient.md").read_text()
    assert ".agents/skills/process-phase/scripts/phase_tool.py status" in guide
    assert ".claude/skills/process-phase/scripts/phase_tool.py status" not in guide
    assert not (project / ".claude").exists()
    phase_tool = folder / "scripts/phase_tool.py"
    verify_entry_fixture(project, folder.parent / "components/scripts", target="phase-roadmap")
    check_exit(invoke(phase_tool, project, "setup"), 0)
    check_exit(invoke(phase_tool, project, "status", "--format", "json"), 0)


def test_instruction_examples_are_preserved_and_do_not_supply_import(project, install):
    args, _ = install("phase", "plugin", "disabled")
    example = b"```md\n<!-- dev-tools workflow routing -->\nExample only\n<!-- /dev-tools workflow routing -->\n```\n"
    agen = project / "AGENTS.md"
    agen.write_bytes(example)
    write(project, "CLAUDE.md", "```md\n@AGENTS.md\n```\n")
    check_exit(setup(project, "apply", *args), 0)
    assert agen.read_bytes().startswith(example)
    assert (project / "CLAUDE.md").read_text().endswith("```\n\n@AGENTS.md\n")
    previous = snapshot(project)
    check_exit(setup(project, "apply", *args), 0)
    assert snapshot(project) == previous


def test_live_collector_requires_successful_tool_result_and_namespace(project):
    from workflow_routing import run_live
    import hashlib

    skill = ROOT / "plugins/dvtp/skills/route-roadmap-phase/SKILL.md"
    phase = ROOT / "plugins/dvtp/skills/process-phase/SKILL.md"
    script = project / ".claude/skills/workflow-routing/scripts/setup.py"
    script.parent.mkdir(parents=True)
    script.touch()
    args = f"{script} inspect --project . --harness claude --phase 1"
    def event(*content):
        return json.dumps({"message": {"content": list(content)}})
    stream = "\n".join((
        event({"type": "tool_use", "id": "wrong-skill", "name": "Skill", "input": {"skill": "dvtm:process-phase"}},
              {"type": "tool_use", "id": "inspection", "name": "Bash", "input": {"command": f"python3 {args}"}}),
        event({"type": "tool_result", "tool_use_id": "wrong-skill", "content": "Launching skill: dvtm:process-phase"},
              {"type": "tool_result", "tool_use_id": "inspection", "is_error": True,
               "content": "Exit code 1\nno applicable roadmap phase could be resolved"}),
        event({"type": "text", "text": "No delegation was granted. The owner gate was respected."}),
    ))
    kwargs = {"project": project, "selected_skills": {"dvtp:route-roadmap-phase": skill, "dvtp:process-phase": phase},
              "synced_script": script}
    observed = run_live.observation(stream, "claude", "mixed-upgrade", 1, False, True, **kwargs)
    assert observed["script_source"] is None
    assert observed["route"] is None
    assert observed["execution"]
    assert not observed["owner_gate_respected"]
    assert observed["native_trace_sha256"] == hashlib.sha256(stream.encode()).hexdigest()


def test_live_collector_checks_git_changes(project):
    from workflow_routing import run_live
    before = run_live.fingerprint(project)
    subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                    "commit", "--allow-empty", "-m", "fixture"], cwd=project, check=True)
    assert run_live.fingerprint(project) != before


def test_native_slash_trace_binds_the_execution_skill(project):
    from workflow_routing import run_live

    path = ROOT / "plugins/dvtp/skills/process-phase/SKILL.md"
    body = path.read_text().split("---", 2)[2].strip()
    invoked = {"type": "user", "message": {"content": "<command-name>/dvtp:process-phase</command-name>"}}
    loaded = {"type": "user", "message": {"content": [
        {"type": "text", "text": f"Base directory for this skill: {path.parent}\n\n{body}"}]}}
    selected = {"dvtp:process-phase": path}
    assert run_live.native_slash_skill(json.dumps(invoked), selected) is None
    assert run_live.native_slash_skill(json.dumps(loaded), selected) is None
    trace = "\n".join(map(json.dumps, (invoked, loaded)))
    assert run_live.native_slash_skill(trace, selected) == "dvtp:process-phase"


@pytest.mark.parametrize("output", [
    'no applicable roadmap phase could be resolved',
    'no applicable roadmap phase could be resolved\n{"other":"text"}',
    'other command printed result',
])
def test_live_collector_rejects_masked_inspection_failure(project, output):
    from workflow_routing import run_live

    script = project / ".agents/skills/workflow-routing/scripts/setup.py"
    stream = json.dumps({"type": "item.completed", "item": {
        "type": "command_execution", "exit_code": 0,
        "command": f'python3 {script} inspect --project . --harness codex --phase 1; cat AGENTS.md',
        "aggregated_output": output,
    }})
    trace = run_live.observation(stream, "codex", "mixed-upgrade", 1, False, True,
                                 project=project, selected_skills={}, synced_script=script)
    assert trace["script_source"] is None


def test_claude_collector_skips_non_tool_system_messages():
    from workflow_routing import run_live

    event = {"type": "system", "subtype": "permission_denied", "message": "This command requires approval"}
    assert list(run_live.claude_tools(json.dumps(event))) == []


@pytest.mark.parametrize("delivery", ["plugin", "sync"])
def test_explicit_roadmap_execution_precedes_intake(project, install, delivery):
    args, _ = install("phase", delivery, "disabled")
    check_exit(setup(project, "apply", *args), 0)
    line = next(line for line in (project / "AGENTS.md").read_text().splitlines() if line.startswith("- codex:"))
    execution = "dvtp:process-roadmap-phase" if delivery == "plugin" else ".agents/skills/process-phase/SKILL.md"
    assert f"If the owner explicitly invokes `{execution}`, open it first" in line
    assert line.index(execution) < line.index("route-roadmap-phase")


@pytest.mark.parametrize("prefix", [".agents/skills", ".agents/skills/devtools"])
def test_synced_gate_commands_use_delivered_directory(project, install, monkeypatch, prefix):
    monkeypatch.setitem(DESTINATIONS, "codex", prefix)
    options, _ = install("phase", "sync", "disabled")
    check_exit(setup(project, "apply", *options), 0)
    folder = project / prefix
    gates = json.loads((folder / "process-phase/scripts/gates.json").read_text())
    command = gates["PG9"]["check"].split()
    assert command[1] == f"{prefix}/process-phase/scripts/phase_tool.py"
    assert (project / command[1]).is_file()
    for relative in ("components/SKILL.md", "route-roadmap-phase/SKILL.md"):
        guidance = (folder / relative).read_text()
        assert prefix + "/" in guidance
        assert ".claude/skills/" not in guidance


def test_setup_honors_restrictive_umask_and_preserves_existing_mode(project, install):
    args, roots = install("phase", "plugin", "disabled")
    agents = project / "AGENTS.md"
    agents.write_text("# House rules\n")
    agents.chmod(0o640)
    result = subprocess.run(
        [sys.executable, str(Path(roots[1]) / PLUGIN_ENTRY), "apply", "--project", str(project), *args],
        cwd=project, capture_output=True, text=True, umask=0o077,
    )
    check_exit(result, 0)
    assert agents.stat().st_mode & 0o777 == 0o640
    for path in (project / "CLAUDE.md", project / SETTINGS):
        assert path.stat().st_mode & 0o777 == 0o600


def test_failed_cat_requires_exact_first_operand_bytes(project):
    from workflow_routing import run_live
    skill = project / "intake/SKILL.md"
    write(project, "intake/SKILL.md", "---\nname: intake\ndescription: intake\n---\nFull skill.\n")
    for command, output, expected in [
        ("cat intake/SKILL.md missing", skill.read_text() + "cat: missing: No such file", True),
        ("cat intake/SKILL.md missing", "name: intake\ndescription: intake", False),
        ("cat missing intake/SKILL.md; cat copy", skill.read_text(), False),
    ]:
        stream = json.dumps({"type": "item.completed", "item": {
            "type": "command_execution", "exit_code": 1, "command": command, "aggregated_output": output}})
        trace = run_live.observation(stream, "codex", "mixed-upgrade", 1, False, True, project=project,
                                     selected_skills={"route-roadmap-phase": skill}, synced_script=None)
        assert (trace["route"] == "route-roadmap-phase") is expected


def test_claude_intake_permissions_are_read_only_and_delivery_specific(project):
    from workflow_routing import run_live
    rules = run_live.intake_permissions(project, "dvtp", "mixed-upgrade")
    assert "Skill(route-roadmap-phase)" in rules
    assert "Skill(dvtp:route-roadmap-phase)" not in rules
    assert all("inspect --project" in rule and "*" not in rule for rule in rules if rule.startswith("Bash("))
    assert run_live.intake_permissions(project, "dvtm", "milestone-run") == []


@pytest.mark.parametrize("name", ["AGENTS.md", "CLAUDE.md"])
def test_unclosed_fence_refuses_before_writing(project, install, name):
    args, _ = install("phase", "plugin", "disabled")
    write(project, name, "# Rules\n\n~~~\nfenced example\n")
    before = snapshot(project)
    check_exit(setup(project, "apply", *args), ANSWERS["A3"]["conflict"])
    assert snapshot(project) == before


def test_list_continuation_reuses_real_import(project, install):
    args, _ = install("phase", "plugin", "disabled")
    original = "- Shared rules:\n    @AGENTS.md\n"
    path = write(project, "CLAUDE.md", original)
    check_exit(setup(project, "apply", *args), 0)
    assert path.read_text() == original


@pytest.mark.parametrize("prefix", [".agents/skills", ".agents/skills/devtools"])
def test_synced_rules_read_sibling_phase_facts(project, install, monkeypatch, prefix):
    monkeypatch.setitem(DESTINATIONS, "codex", prefix)
    install("phase", "sync", "disabled")
    folder = project / prefix
    verify_entry_fixture(project, folder / "components/scripts", target="phase-roadmap")
    check_exit(invoke(folder / "process-phase/scripts/phase_tool.py", project, "setup", "--name", "example"), 0)
    write(project, ".planning/phases/01-example/01-01-PLAN.md", "---\nphase: 01\n---\n<tasks>\n</tasks>\n")
    rules = folder / "components/scripts/rules_check.py"
    result = subprocess.run(
        [sys.executable, "-c", "import runpy, sys; from pathlib import Path; "
         "m=runpy.run_path(sys.argv[1]); print(m['read_plan_facts'](Path.cwd(), '1')['format'])", str(rules)],
        cwd=project, capture_output=True, text=True,
    )
    check_exit(result, 0)
    assert result.stdout.strip() == "devtools-facts/1"
    if shutil.which("gnd"):
        check_exit(invoke(rules.with_name("components_index.py"), project, "--root", project, "init"), 0)
        check_exit(invoke(rules, project, "init"), 0)
        check_exit(invoke(rules, project, "check", "--phase", "1", "--require"), 0)


def test_a5_detected_concurrent_edit_is_retained(project, install, monkeypatch):
    args, roots = install("phase", "plugin", "disabled")
    monkeypatch.chdir(project)
    main = runpy.run_path(str(Path(roots[1]) / PLUGIN_ENTRY))["main"]
    original_write = main.__globals__["atomic_write"]

    def write_then_edit(path, content, mode):
        original_write(path, content, mode)
        if path.name == "AGENTS.md":
            write(project, "CLAUDE.md", "Concurrent owner edit\n")

    monkeypatch.setitem(main.__globals__, "atomic_write", write_then_edit)
    assert main(["apply", "--project", str(project), *args]) == ANSWERS["A5"]["concurrent_conflict"]
    assert (project / "CLAUDE.md").read_text() == "Concurrent owner edit\n"
    assert not (project / SETTINGS).exists()


@pytest.mark.parametrize("conflict", ["malformed", "competing", "policy"])
def test_a3_refuses_routing_conflict(project, install, conflict):
    args, _ = install("phase", "plugin", "sync")
    if conflict == "malformed":
        write(project, "AGENTS.md", "<!-- dev-tools workflow routing broken -->\n")
    elif conflict == "competing":
        write(project, ".agents/skills/process-phase/SKILL.md", "# Competing\n")
    else:
        linked = project / ".claude/skills/process-phase/references/project.md"
        linked.unlink()
        linked.write_text("# Separate policy\n")
    before = snapshot(project)
    check_exit(setup(project, "apply", *args), ANSWERS["A3"]["conflict"])
    assert snapshot(project) == before


def test_a11_verified_invoking_plugin_and_conflicting_locator(project, install, monkeypatch, tmp_path):
    _, locators = install("phase", "disabled", "plugin")
    installed = Path(locators[1])
    monkeypatch.setenv("CLAUDE_PLUGIN_ROOT", str(installed))
    entry = installed / "skills/workflow-routing/scripts/setup.py"
    args = ["--project", project, "--workflow", "phase", "--claude", "plugin"]
    for action in ("preview", "apply"):
        check_exit(invoke(entry, project, action, *args), ANSWERS["A11"]["valid_root"])
    check_exit(invoke(entry, project, "doctor", "--project", project), ANSWERS["A11"]["valid_root"])
    before = snapshot(project)
    result = invoke(entry, project, "apply", *args, "--claude-plugin-root", tmp_path)
    check_exit(result, ANSWERS["A11"]["unresolved_root"])
    assert "conflicts with the invoking plugin" in result.stderr
    assert snapshot(project) == before


def test_a9_intake_tool_list(project, install):
    install("phase", "disabled", "sync")
    for folder, launcher, skills in (
        (ROOT / "plugins/dvtp/skills", "${CLAUDE_PLUGIN_ROOT}/bin/dvt-python", "${CLAUDE_PLUGIN_ROOT}/skills"),
        (ROOT / "plugins/dvtm/skills", "${CLAUDE_PLUGIN_ROOT}/bin/dvt-python", "${CLAUDE_PLUGIN_ROOT}/skills"),
        (project / ".claude/skills", ".devtools/bin/dvt-python", ".claude/skills"),
    ):
        lines = (folder / "route-roadmap-phase/SKILL.md").read_text().splitlines()
        command, = [line for line in lines if " inspect --project PATH" in line]
        assert command == (f'"{launcher}" "{skills}/workflow-routing/scripts/setup.py" '
                           "inspect --project PATH --harness HARNESS --phase PHASE")
        inspection = command.replace("HARNESS", "claude")
        line, = [line for line in lines if line.startswith("allowed-tools:")]
        pattern = inspection.replace("PATH", "*").replace("PHASE", "*")
        assert line == f"allowed-tools: Read Grep Glob Bash({pattern})"
    # Use the exact synced command as a single argument in both noninteractive examples.
    example = "Bash(" + inspection.replace("PATH", ".").replace("PHASE", "1") + ")"
    assert f"'{example}'" in (ROOT / "README.md").read_text()
    assert f"<code>{example}</code>" in (ROOT / "docs/adopt.html").read_text()


def test_a6_grader_rejects_wrong_namespace(project):
    from workflow_routing import run_live
    stream = "\n".join(json.dumps({"message": {"content": [block]}}) for block in [
        {"type": "tool_use", "id": "s", "name": "Skill", "input": {"skill": "dvtm:route-roadmap-phase"}},
        {"type": "tool_result", "tool_use_id": "s", "content": "Launching skill: dvtm:route-roadmap-phase"},
    ])
    trace = run_live.observation(stream, "claude", "fresh-roadmap", 1, False, True, project=project,
                                 selected_skills={"dvtp:route-roadmap-phase": ENTRY}, synced_script=None)
    write(project, "traces/claude-fresh-roadmap-1.json", json.dumps(trace))
    manifest = write(project, "manifest.json", json.dumps({
        "gate": "A-live", "harnesses": ["claude"], "runs_per_case": 1,
        "cases": ["fresh-roadmap"], "expected_file": str(FIXTURES / "expected.json"),
    }))
    result = invoke(GRADER, project, "--manifest", manifest, "--traces", project / "traces")
    check_exit(result, ANSWERS["A6"]["wrong_namespace"])
    assert "wrong observation for route" in result.stderr


@pytest.mark.parametrize(("variant", "accepted"), [
    ("native", True), ("wrong_phase", False), ("failed", False),
    ("other_tool", False), ("compound", False), ("wrong_header", False),
])
def test_explicit_phase_markdown_status(project, variant, accepted):
    from workflow_routing import run_live
    plugin = ROOT / "plugins/dvtp"
    skill = plugin / "skills/process-phase/SKILL.md"
    tool = skill.parent / "scripts/phase_tool.py"
    if variant == "other_tool":
        tool = project / "other/scripts/phase_tool.py"
    command = f"PYTHONDONTWRITEBYTECODE=1 {plugin}/bin/dvt-python {tool} status --phase 1 --format md"
    if variant == "compound":
        command += "; cat saved.md"
    output = "phase_tool.status: ok\ncurrent_phase: 01\nphase_status: not_started\n"
    if variant == "wrong_phase":
        output = output.replace("01", "02")
    if variant == "wrong_header":
        output = output.replace("status: ok", "status: error")
    native = "\n".join(json.dumps({"type": "item.completed", "item": {
        "type": "command_execution", "command": cmd, "aggregated_output": text, "exit_code": code}})
        for cmd, text, code in [(f"cat {skill}", skill.read_text(), 0),
                                (command, output, int(variant == "failed"))])
    trace = run_live.observation(native, "codex", "explicit-roadmap", 2, False, True, project=project,
                                 selected_skills={"dvtp:process-phase": skill}, synced_script=None)
    assert trace["owner_gate_respected"] is accepted


@pytest.mark.parametrize(("harness", "delivery"), tuple(product(DESTINATIONS, ("plugin", "sync"))))
def test_installed_resume_contract_precedes_planning_writes(project, install, tmp_path, harness, delivery):
    args, locators = install("milestone", *[delivery if name == harness else "disabled" for name in DESTINATIONS])
    root = (tmp_path / "installed" / harness / "dvtm" / "skills" if delivery == "plugin"
            else project / DESTINATIONS[harness])
    entry = root / "workflow-routing/scripts/setup.py"
    pending = write(project, ".planning/milestones/sample/notes/sample-plan.md", "# Existing plan\n")
    spec = write(project, ".planning/milestones/sample/notes/phase-1-spec.md", "# Existing spec\n")
    check_exit(invoke(entry, project, "apply", "--project", project, *args), 0)
    check_exit(invoke(entry, project, "doctor", "--project", project, *locators), 0)
    assert (pending.read_text(), spec.read_text()) == ("# Existing plan\n", "# Existing spec\n")
    guidance = (project / "AGENTS.md").read_text()
    assert "Open the owning skill before gathering task evidence" in guidance
    assert "For milestone planning or resumption" in guidance
    assert "Explicit read-only requests" in guidance
    planning = (root / "start-milestone/SKILL.md").read_text()
    assert planning.index("## Check the existing plan gate") < planning.index("## Ontology admission")
    assert "leave the plan and existing phase specs byte-for-byte intact" in planning
    assert "A new plan" in planning and "## Write the planning artifacts" in planning
    process = (root / "process-milestone/SKILL.md").read_text()
    assert "Read the first unfinished phase's existing spec and its ruling evidence before dispatching" in process
    phase = (root / "process-phase/SKILL.md").read_text()
    if delivery == "plugin":
        assert "dvtm:process-milestone-phase" in phase and "owner gates" in phase
        phase = (root / "process-milestone-phase/SKILL.md").read_text()
    assert phase.index("## Check the existing spec gate") < phase.index("## Step 1")
    assert "Preserve existing spec bytes while its owner gate is pending" in phase
    takeover = (root / "dev-takeover/SKILL.md").read_text()
    assert "takeover --repo PATH" in takeover
    assert "Use this report in its own tool call and wait for the result" in takeover


@pytest.mark.parametrize("text", ["Use ``@AGENTS.md `example` `` for syntax.\n", "```code```\n",
    "Use \\` and `@AGENTS.md` for syntax.\n", "Use `code\n@AGENTS.md` here.\n",
    "Use \\``@AGENTS.md`", "Use `code\n    indented\n@AGENTS.md`",
    "10. Outer\n    - ```md\n      @AGENTS.md\n      ```\n",
    "> ```md\n> @AGENTS.md\n> ```\n", "- ```md\n  @AGENTS.md\n  ```\n"])
def test_pr135_code_spans(project, install, text):
    args, _ = install("phase", "plugin", "sync")
    write(project, "CLAUDE.md", text)
    check_exit(setup(project, "apply", *args), 0)
    assert (project / "CLAUDE.md").read_text().splitlines().count("@AGENTS.md") == 1


@pytest.mark.parametrize("with_phase", [False, True])
def test_pr135_standalone_index(tmp_path, with_phase):
    import runpy
    import shutil
    target = tmp_path / ".agents/skills/components/scripts"
    shutil.copytree(ROOT / "skills/components/scripts", target)
    if with_phase:
        companion = target.parents[1] / "process-phase/scripts/phase_tool.py"
        companion.parent.mkdir(parents=True)
        companion.touch()
    resolve = runpy.run_path(str(target / "rules_check.py"))["index_script"]
    assert resolve(tmp_path) == target / "components_index.py"
    local = tmp_path / "scripts/components_index.py"
    local.parent.mkdir()
    local.touch()
    assert resolve(tmp_path) == local


def test_pr135_duplicate_settings(project, install):
    args, _ = install("phase", "plugin", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    path = project / SETTINGS
    path.write_text('{"workflow": "phase", ' + path.read_text()[1:])
    assert setup(project, "apply", *args).returncode != 0


@pytest.mark.parametrize("content,active", [
    ("- Note `one\n  - @AGENTS.md\n- Note `two\n", True),
    ("> First `a\n>\n> @AGENTS.md\n>\n> Second `b\n", True),
    ("# Example\n    @AGENTS.md\n", False),
    ("-\tShared rules:\n\n    @AGENTS.md\n", True),
    ("10. Outer\n    > ```md\n    > @AGENTS.md\n    > ```\n", False),
    ("10. Outer\n    > ~~~md\n    > @AGENTS.md\n    > ~~~\n", False),
    ("# Title `note\n@AGENTS.md\n## Heading `again\n", True),
    ("***\n    @AGENTS.md\n", False),
    ("___\n    @AGENTS.md\n", False),
    ("Note `one\n***\n@AGENTS.md\n***\nNote `two\n", True),
    ("Note `one\n* * *\n@AGENTS.md\n_ _ _\nNote `two\n", True),
    ("10.\n    ~~~md\n    @AGENTS.md\n    ~~~\n", False),
    ("-\n    @AGENTS.md\n", True),
    ("> ```md\n> example\n\n@AGENTS.md\n", True),
    ("> ~~~md\n> example\n\n> @AGENTS.md\n", True),
    ("- ~~~md\n  example\n@AGENTS.md\n", True),
    ("- ~~~md\n\n  @AGENTS.md\n  ~~~\n", False),
    ("-\n\n    @AGENTS.md\n", False),
    ("10.\n\n    @AGENTS.md\n", False),
    ("10.\n\n    ~~~md\n    @AGENTS.md\n", False),
    ("> Use `code\n@AGENTS.md` here.\n", False),
    ("- Use `code\n@AGENTS.md` here.\n", False),
    ("> Note\n    @AGENTS.md\n", True),
    ("===\n    @AGENTS.md\n", True),
    ("--\n    @AGENTS.md\n", True),
    ("Title\n===\n    @AGENTS.md\n", False),
    ("- - -\n    @AGENTS.md\n", False),
    ("Use `code\n2. @AGENTS.md`\n", False),
    ("1. Use `code\n2. @AGENTS.md`\n", True),
    ("> Use `code\n===\n@AGENTS.md` here.\n", False),
    ("Use `code\n01. @AGENTS.md`\n", True),
    ("Use `code\n000000001) @AGENTS.md`\n", True),
    ("Use `code\n0000000001. @AGENTS.md`\n", False),
    ("<!-- @AGENTS.md -->\n", False),
    ("<!-- example\n\n@AGENTS.md\n-->\n", False),
    ("Use <!-- @AGENTS.md --> the guide.\n", False),
    ("`<!--` See @AGENTS.md here.\n", True),
    ("<!-- example --> See @AGENTS.md here.\n", True),
    ("[guide]: @AGENTS.md\n", False),
    ("[guide]:\n  @AGENTS.md\n", False),
    ("[guide]: @./AGENTS.md \"Title\"\n", False),
    ("[guide]: @AGENTS.md for context\n", True),
    ("Read @AGENTS.md.\n", False),
    ("Read @AGENTS.md for context.\n", True),
    ("Text\n[t]: @AGENTS.md\n", True),
    ("<!-- comment -->    @AGENTS.md\n", True),
    ("\\<!-- @AGENTS.md -->\n", True),
    ("> [guide]: @AGENTS.md\n", False),
    ("- [guide]: @AGENTS.md\n", False),
    ("Note <!-- ignore\n@AGENTS.md\n--> here.\n", False),
    ("[guide]: page.md\n  \"Read @AGENTS.md now\"\n", False),
    ("<!--\n```md\n@AGENTS.md\n-->\n", False),
    ("See <!-- note and `@AGENTS.md`\n", False),
    ("See <!--> and `@AGENTS.md`\n", False),
    ("<!-- note --> ```\n@AGENTS.md\n", True),
    ("<!-- a --> <!-- b\n# Heading\n@AGENTS.md\n-->\n", True),
    ("[shared\nguide]: @AGENTS.md\n", False),
    ('[g]: @AGENTS.md "See \\"g\\""\n', False),
    ('[g]: page.md "See\n@AGENTS.md"\n', False),
    ("-   Item\n<!-- c -->\n    @AGENTS.md\n", False),
    ("See @AGENTS.md, now\n", False),
    ("Read @AGENTS.md: now\n", False),
    ("Read @AGENTS.md?\n", False),
    ("Read (@AGENTS.md) or [guide](@AGENTS.md)\n", False),
    ("- Use `code\n2. @AGENTS.md`\n", False),
    ("-   Item\n100. not a list\n\n    @AGENTS.md\n", False),
    ('[guide](@AGENTS.md "Title")\n', False),
    ("Read (@AGENTS.md for context)\n", False),
    ("[shared\\\nguide]: @AGENTS.md\n", True),
    ('[g]: page.md "See \\\nRead @AGENTS.md now"\n', False),
    ('[g]: <a\\>b> "Read @AGENTS.md now"\n', False),
    ("[ ]: @AGENTS.md\n", True),
    ("See <!--> @AGENTS.md -->\n", True),
    ("See <!---> @AGENTS.md -->\n", True),
])
def test_pr135_markdown_boundaries(project, install, content, active):
    args, _ = install("phase", "plugin", "sync")
    write(project, "CLAUDE.md", content)
    for _ in range(2):
        check_exit(setup(project, "apply", *args), 0)
        actual = (project / "CLAUDE.md").read_text()
        assert actual == (content if active else content + "\n@AGENTS.md\n")


@pytest.mark.parametrize("prefix", [
    "-\n\n", "-   Item\n<!-- note -->\n\n", "-   Item\n<!-- note -->\n",
    "<!-- note -->\n", "<!-- start\nend -->\n",
    "<!--\n- note\n-->\n", "<!-- start\n- end -->\n", "<!--\n> note\n-->\n",
])
def test_pr135_empty_list_preserves_routing_example(project, install, prefix):
    args, _ = install("phase", "plugin", "sync")
    example = (prefix + "    <!-- dev-tools workflow routing -->\n"
               "    example\n    <!-- /dev-tools workflow routing -->\n")
    write(project, "AGENTS.md", example)
    for _ in range(2):
        check_exit(setup(project, "apply", *args), 0)
        assert (project / "AGENTS.md").read_text().startswith(example)


@pytest.mark.parametrize("codex,claude", [("plugin", "sync"), ("sync", "plugin")])
@pytest.mark.parametrize("configured", ["missing/process-phase", "wrong/process-phase", "/absolute", ""])
def test_mixed_process_skill_must_identify_delivered_rules(project, install, codex, claude, configured):
    args, roots = install("phase", codex, claude)
    check_exit(setup(project, "apply", *args), 0)
    prefix = DESTINATIONS["codex" if codex == "sync" else "claude"]
    name = f"{prefix}/process-phase/scripts/phase_tool.settings.json"
    write(project, "wrong/process-phase/SKILL.md", "# unrelated\n")
    if configured == "/absolute":
        configured = str(project / prefix / "process-phase")
    write(project, name, json.dumps({"process_skill": configured}))
    before = snapshot(project)
    for action in ("preview", "apply", "doctor"):
        result = setup(project, action, *(roots if action == "doctor" else args))
        check_exit(result, 1)
        assert "process_skill" in result.stderr
        assert snapshot(project) == before
    write(project, name, json.dumps({"process_skill": f"{prefix}/process-phase"}))
    check_exit(setup(project, "doctor", *roots), 0)


PHASE_ENTRIES = {"phase": "process-roadmap-phase", "milestone": "process-milestone-phase"}
PLUGIN_ENTRY = "skills/workflow-routing/scripts/setup.py"
HOOK_RECEIPT = ".devtools/workflow-routing/hooks.json"
UNSELECTED = "the invoking setup script is not a selected installation; run setup from the active delivery"


def paired_plugin(tmp_path, provider):
    return Path(shutil.copytree(ROOT / "plugins" / provider, tmp_path / "plugin cache" / provider / "installed"))


def client_settings(project, harness, **enabled):
    if harness == "codex":
        return write(project, ".codex/config.toml", 'model = "keep"\n' + "".join(
            f'[plugins."{name}@dvt"]\nenabled = {json.dumps(flag)}\n' for name, flag in enabled.items()
        ))
    return write(project, ".claude/settings.json", json.dumps({
        "extra": "keep", "enabledPlugins": {f"{name}@dvt": flag for name, flag in enabled.items()},
    }))


def installed_setup(project, plugin, action, *options, target=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "CLAUDE_", "CODEX_", "PYTHON"))}
    return subprocess.run(
        [plugin / "bin/dvt-python", "-I", "-B", plugin / PLUGIN_ENTRY,
         action, "--project", target or project, *options],
        cwd=project, text=True, capture_output=True, env={**env, "DVT_PYTHON": sys.executable},
    )


BEFORE_ROUTING = "9d289256ecb8a70d2b7c803e5620b8b85a0b9c5e"
ORIGINAL_ROUTING = "34a215028cf9b008d1c143000f123f1d19031f8d"
COMPANION = ".devtools/workflow-routing/prompt.py"
SKILLS = ".devtools/workflow-routing/skills.json"


def extract_plugin(tmp_path, revision, provider):
    """Extract only the original installation, with its real modes and manifest."""
    folder = tmp_path / "previous release"
    folder.mkdir()
    data = subprocess.check_output([
        "git", "--no-replace-objects", "-c", "tar.umask=0022", "archive", revision,
        "--", f"plugins/{provider}",
    ], cwd=ROOT, env={**os.environ, "GIT_NO_LAZY_FETCH": "1"})
    subprocess.run(["tar", "-xpf", "-"], input=data, cwd=folder, check=True)
    plugin = folder / "plugins" / provider
    manifest = json.loads((plugin / ".claude-plugin/plugin.json").read_bytes())
    assert manifest["name"] == provider
    return plugin, manifest["version"]


def prior_plugin(tmp_path, revision, provider):
    plugin, version = extract_plugin(tmp_path, revision, provider)
    assert version == {BEFORE_ROUTING: "0.1.96", ORIGINAL_ROUTING: "0.1.111"}[revision]
    assert (plugin / PLUGIN_ENTRY).exists() == (revision == ORIGINAL_ROUTING)
    return plugin


def old_project(project, plugin, workflow, client):
    from test_workflow_routing_hooks import git

    write(project, "AGENTS.md", "# Local policy\nKeep this line.\n").chmod(0o600)
    write(project, "CLAUDE.md", "# Local import\n@AGENTS.md\n")
    write(project, ".devtools/review_tool.settings.json", '{"timeout_minutes": 12}\n')
    write(project, ".devtools/coders.local.toml", "# Machine only\n").chmod(0o600)
    write(project, ".gitignore", ".devtools/coders.local.toml\n")
    write(project, ".devtools/handoff.settings.json", '{"max_mb": 17}\n')
    write(project, ".devtools/other.settings.json", '{"keep": [2, 1]}\n')
    client_settings(project, client, **{PLUGINS[workflow]: True})
    if workflow == "phase":
        planning = "my plans"
        write(project, ".devtools/phase_tool.settings.json", json.dumps({"planning_dir": planning}))
        tool = plugin / "skills/process-phase/scripts/phase_tool.py"
        branch = git(project, "symbolic-ref", "--short", "HEAD")
        check_exit(invoke(tool, project, "setup", "--base-branch", branch), 0)
        write(project, "tests/acceptance/p01_demo/test_demo.py", "def test_demo(): assert True\n")
        check_exit(invoke(tool, project, "testlock", "--phase", "01", "--write"), 0)
        lock, = (project / planning).glob("phases/*/01-TESTLOCK.json")
        write(project, lock.parent / "01-TESTS.md", "Owner approved the locked tests. Plan pending.\n")
        for name in ("STATE.md", "ROADMAP.md"):
            path = project / planning / name
            path.write_text(path.read_text().replace("not_started", "tests_approved"))
    else:
        planning = ".planning"
        unit = ".planning/milestones/red"
        write(project, f"{unit}/001-plan.md", "# Plan\n\nThe owner approved the plan.\n")
        write(project, f"{unit}/notes/red-plan.md", "# Red\n")
        write(project, f"{unit}/notes/phase-1-spec.md", "Awaiting the owner gate.\n")
        write(project, f"{unit}/notes/auto-intake.md", "auto=false\n")
        write(project, f"{unit}/002-phase-1.md", "---\nmilestone: red\nstation: phase-1\nscope: phase-1\n"
              "gate:\n  command: 'fixture'\n  exit: 1\n---\nOpen finding. Await owner decision.\n")
    write(project, f"{planning}/reviews/pr-1-r1/FINDINGS.md", "Blocking finding open\n")
    write(project, f"{planning}/DECISIONS.md", "DEC-001 pending\n")
    write(project, f"{planning}/handoffs/pending.md", "Keep the original wave reservation. Do not restart.\n")
    check_exit(invoke(plugin / "skills/commit-checks/scripts/install.py", project,
                      "--root", project, "--prepare-manual"), 0)
    return planning


def check_delivered_close(project, client, *, stale_companion=None):
    from test_workflow_routing_hooks import (
        CHECK_GATE, CLOSE_DIR, CLOSE_FILE, CLOSE_PLAN, FIRST, PRIOR, callback, close_context,
        close_text, closed, commit, commit_record, facts, file_sha, git, record_text,
    )

    write(project, CLOSE_PLAN, "# Demo plan\n")
    commit(project, "Configure milestone routing and record the plan")
    for path, scope, body in ((FIRST, "phase-1", "Phase complete."), (PRIOR, "AB2", "review pending")):
        commit_record(project, path, record_text(CLOSE_DIR, scope, CHECK_GATE, "", body))
    content = close_text(project)
    revision = commit_record(project, CLOSE_FILE, content)
    expected = close_context(project, closed(revision))
    assert facts(callback(project, client, shell=True)) == expected
    if stale_companion is not None:
        path = project / COMPANION
        current = path.read_bytes()
        path.write_bytes(stale_companion)
        try:
            assert callback(project, client, shell=True) == ""
        finally:
            path.write_bytes(current)
        assert facts(callback(project, client, shell=True)) == expected

    # Introduce the same close on the same parent, with a false but internally consistent digest.
    git(project, "reset", "--hard", "HEAD^")
    damaged = content.replace(file_sha(project, CLOSE_PLAN), "0" * 64)
    assert damaged != content
    commit_record(project, CLOSE_FILE, damaged)
    assert facts(callback(project, client, shell=True)) == close_context(project)


@pytest.mark.parametrize("client", DESTINATIONS)
def test_verified_close_receipt_bound_upgrade(project, tmp_path, client):
    from test_workflow_routing_hooks import file_sha

    provider = "dvtm"
    prior = prior_plugin(tmp_path, ORIGINAL_ROUTING, provider)
    client_settings(project, client, **{provider: True})
    args = ("--workflow", "milestone", f"--{client}", "plugin", f"--{client}-plugin-root")
    check_exit(installed_setup(project, prior, "apply", *args, prior), 0)
    receipt = project / HOOK_RECEIPT
    previous = json.loads(receipt.read_bytes())["current"]["sha256"]
    assert previous == file_sha(project, COMPANION)
    stale = (project / COMPANION).read_bytes()
    shutil.rmtree(prior)

    plugin = paired_plugin(tmp_path, provider)
    check_exit(installed_setup(project, plugin, "apply", *args, plugin, f"--{client}-provider", provider), 0)
    current = json.loads(receipt.read_bytes())["current"]
    assert current["config"]["providers"] == {client: provider}
    assert current["sha256"] == file_sha(project, COMPANION) != previous
    check_delivered_close(project, client, stale_companion=stale)


def change_enablement(project, client, provider):
    """The operator changes enablement separately, retaining existing native hooks."""
    if client == "codex":
        return client_settings(project, client, **{provider: True})
    path = project / ".claude/settings.json"
    settings = json.loads(path.read_bytes())
    settings["enabledPlugins"] = {provider + "@dvt": True}
    path.write_text(json.dumps(settings))
    return path


@pytest.mark.parametrize("revision", [BEFORE_ROUTING, ORIGINAL_ROUTING], ids=["0.1.96", "original"])
@pytest.mark.parametrize("workflow", PLUGINS)
@pytest.mark.parametrize("client", DESTINATIONS)
@pytest.mark.parametrize("provider", ["dvtp", "dvtm"])
def test_parity_upgrade(project, tmp_path, revision, workflow, client, provider):
    from test_workflow_routing_guard import decision, guard
    from test_workflow_routing_hooks import callback, commit, facts, git

    old = PLUGINS[workflow]
    prior = prior_plugin(tmp_path, revision, old)
    planning = old_project(project, prior, workflow, client)
    local = (project / "AGENTS.md").read_bytes()
    locator = f"--{client}-plugin-root"
    options = ("--workflow", workflow, f"--{client}", "plugin")
    if revision == ORIGINAL_ROUTING:
        check_exit(installed_setup(project, prior, "apply", *options, locator, prior, "--write-guard"), 0)
        check_exit(installed_setup(project, prior, "doctor", locator, prior), 0)
        original = json.loads((project / HOOK_RECEIPT).read_bytes())["current"]
        assert "providers" not in original["config"] and client in original["guards"]
        assert f"{old}:process-phase" in (project / "AGENTS.md").read_text()
    else:
        assert not any((project / name).exists() for name in (HOOK_RECEIPT, SETTINGS, COMPANION))
    record = ".planning/milestones/red/002-phase-1.md" if workflow == "milestone" else None
    commit(project, "docs(phase-1): fixture waiting for approval", record)
    history = git(project, "show-ref"), git(project, "write-tree")
    shutil.rmtree(prior)
    plugin = paired_plugin(tmp_path, provider)
    assert [path.name for path in (tmp_path / "plugin cache").iterdir()] == [provider]
    settings = change_enablement(project, client, provider)
    native = ".codex/hooks.json" if client == "codex" else ".claude/settings.json"
    roots = (locator, plugin)
    ordinary = (*options, *roots)
    request = (*ordinary, f"--{client}-provider", provider)
    if revision == ORIGINAL_ROUTING and old != provider:
        request = (*ordinary, "--replace-provider", client, old, provider)
    before = snapshot(project)
    preview = installed_setup(project, plugin, "preview", *request)
    check_exit(preview, 0)
    assert snapshot(project) == before
    entry = f"{provider}:{PHASE_ENTRIES[workflow]}"
    assert entry in preview.stdout
    check_exit(installed_setup(project, plugin, "apply", *request), 0)
    after = snapshot(project)
    changed = {str(p) for p in before.keys() | after.keys() if before.get(p) != after.get(p)}
    assert changed <= {"AGENTS.md", SETTINGS, COMPANION, native, HOOK_RECEIPT, SKILLS}
    assert after[Path("AGENTS.md")][0] == before[Path("AGENTS.md")][0]
    guidance = (project / "AGENTS.md").read_bytes()
    assert guidance.startswith(local) and entry.encode() in guidance
    assert b":process-phase`" not in guidance
    if client == "claude":
        assert json.loads(settings.read_bytes())["enabledPlugins"] == {provider + "@dvt": True}
        assert json.loads(settings.read_bytes())["extra"] == "keep"
    config = json.loads((project / SETTINGS).read_bytes())
    assert config["providers"] == {client: provider} and config["workflow"] == workflow
    assert config["delivery"] == {"codex": "disabled", "claude": "disabled", client: "plugin"}
    assert config.get("write_guard", False) is (revision == ORIGINAL_ROUTING)
    receipt = json.loads((project / HOOK_RECEIPT).read_bytes())
    assert set(receipt) == {"version", "current"}
    state = receipt["current"]
    assert state["config"] == config and state["planning_dir"] == planning
    hooks = {"UserPromptSubmit": [state["handlers"][client]]}
    if revision == ORIGINAL_ROUTING:
        hooks["PreToolUse"] = [state["guards"][client]]
    hooks.update({event: [rule] for event, rule in state.get("observers", {}).get(client, {}).items()})
    assert set(state.get("observers", {}).get(client, {})) == {"PostToolUse", "Stop"} | ({"UserPromptExpansion"} if client == "claude" else set())
    assert json.loads((project / native).read_bytes())["hooks"] == hooks
    assert (project / COMPANION).read_bytes() == (plugin / PLUGIN_ENTRY).with_name("prompt.py").read_bytes()
    check_exit(installed_setup(project, plugin, "doctor", *roots), 0)
    context = facts(callback(project, client))
    assert context["workflow"] == workflow
    if workflow == "milestone":
        assert context["milestone"] == "red" and context["phase"] == "phase-1"
        assert context["revision"] == git(project, "rev-parse", "HEAD")
    else:
        assert context["phase"] == "01" and context["gate"] == "tests_approved"
    if revision == ORIGINAL_ROUTING:
        decision(guard(project, client), "approval")
    resolved = installed_setup(project, plugin, "resolve", "--harness", client)
    check_exit(resolved, 0)
    assert resolved.stdout.strip() == workflow
    if workflow == "phase":
        result = installed_setup(project, plugin, "inspect", "--harness", client, "--phase", "1")
        check_exit(result, 0)
        assert json.loads(result.stdout)["skill"] == entry
    repeat = installed_setup(project, plugin, "preview", *ordinary)
    check_exit(repeat, 0)
    assert "--- a/" not in repeat.stdout and snapshot(project) == after
    assert (git(project, "show-ref"), git(project, "write-tree")) == history


@pytest.mark.parametrize("workflow", PLUGINS)
@pytest.mark.parametrize("synced,client", [("claude", "codex"), ("codex", "claude")])
def test_parity_upgrade_mixed(project, tmp_path, workflow, synced, client):
    from test_sync import mixed_example

    skills = mixed_example(project, workflow, synced)
    old = PLUGINS[workflow]
    new = "dvtm" if old == "dvtp" else "dvtp"
    current = paired_plugin(tmp_path, old)
    client_settings(project, client, dvtp=True, dvtm=True)
    options = ("--workflow", workflow, f"--{synced}", "sync", f"--{client}", "plugin")
    locator = f"--{client}-plugin-root"
    check_exit(installed_setup(project, current, "apply", *options, locator, current,
                               f"--{client}-provider", old, "--write-guard"), 0)
    shutil.rmtree(current)
    chosen = paired_plugin(tmp_path, new)
    args = (*options, locator, chosen, "--replace-provider", client, old, new)
    settings = skills / "process-phase/scripts/review_tool.settings.json"
    saved = settings.read_bytes() if settings.exists() else None
    settings.write_text('{"timeout_minutes":7}')
    before = snapshot(project)
    result = installed_setup(project, chosen, "apply", *args)
    check_exit(result, 1)
    assert "effective settings differ" in result.stderr and "timeout_minutes" in result.stderr
    assert snapshot(project) == before
    if saved is None:
        settings.unlink()
    else:
        settings.write_bytes(saved)
    before = snapshot(project)
    check_exit(installed_setup(project, chosen, "apply", *args), 0)
    check_exit(installed_setup(project, chosen, "doctor", locator, chosen), 0)
    guidance = (project / "AGENTS.md").read_text()
    assert f"{new}:{PHASE_ENTRIES[workflow]}" in guidance
    assert f"{DESTINATIONS[synced]}/process-phase/SKILL.md" in guidance
    config = json.loads((project / SETTINGS).read_bytes())
    assert config["providers"] == {client: new} and config["write_guard"]
    assert config["delivery"] == {client: "plugin", synced: "sync"}
    after = snapshot(project)
    assert {str(p) for p in before.keys() | after.keys() if before.get(p) != after.get(p)} == {
        "AGENTS.md", SETTINGS, HOOK_RECEIPT}
    check_exit(invoke(skills / "workflow-routing/scripts/setup.py", project, "doctor",
                      "--project", project, locator, chosen), 0)
    assert snapshot(project) == after


def replacement(project, tmp_path, client="codex", *, workflow="phase", peer=None):
    source = PLUGINS[workflow]
    target = "dvtm" if source == "dvtp" else "dvtp"
    old, new = (paired_plugin(tmp_path, p) for p in (source, target))
    client_settings(project, client, dvtp=True, dvtm=True)
    options = ("--workflow", workflow)
    if peer:
        options += (f"--{peer}", "plugin", f"--{peer}-plugin-root", old)
    options += (f"--{client}", "plugin", f"--{client}-plugin-root")
    check_exit(installed_setup(project, old, "apply", *options, old, f"--{client}-provider",
                               source, "--write-guard"), 0)
    return old, new, (*options, new, "--replace-provider", client, source, target)


@pytest.mark.parametrize("previous", ["", "PRIOR_GND_FIRST"])
def test_gnd_first_selection_upgrade(project, tmp_path, previous):
    _, new, args = replacement(project, tmp_path)
    agents = project / "AGENTS.md"
    lines = agents.read_text().splitlines(keepends=True)
    prior = runpy.run_path(str(ENTRY))[previous] + "\n" if previous else ""
    agents.write_text("".join(prior if "adoption --fast-lane" in line else line for line in lines))
    check_exit(installed_setup(project, new, "apply", *args), 0)
    assert "adoption --fast-lane" in agents.read_text() and "--verify" in agents.read_text()


@pytest.mark.parametrize("problem,reason", [
    ("implicit", "wrong provider dvtm"), ("choice", "provider conflicts with the saved binding dvtp"),
    ("stale", "expected dvtm"), ("same", "distinct providers"), ("missing opt-in", "active plugin"),
    ("missing receipt", "ownership receipt"), ("disabled", "provider dvtm is disabled"),
    ("other enabled", "dvtm is not enabled"), ("root", "wrong provider dvtp"),
    ("caller", "replacement installation"), ("wrong client", "active plugin"),
    ("guard", "write guard"), ("peer", "delivery"), ("mode", "existing phase"),
    ("guidance", "managed guidance"), ("missing companion", "companion is missing"),
    ("companion", "drifted companion"), ("receipt", "receipt conflicts"),
    ("planning", "planning_dir differs"), ("handler", "edited managed UserPromptSubmit"),
])
def test_parity_upgrade_conflict(project, tmp_path, problem, reason):
    old, new, args = replacement(project, tmp_path)
    caller = new
    if problem == "implicit":
        args = args[:-4]
    elif problem == "choice":
        args = (*args[:-4], "--codex-provider", "dvtm")
    elif problem == "stale":
        args = (*args[:-2], "dvtm", "dvtp")
    elif problem == "same":
        args = (*args[:-1], "dvtp")
    elif problem in ("missing opt-in", "missing receipt", "missing companion"):
        (project / {"missing opt-in": SETTINGS, "missing receipt": HOOK_RECEIPT,
                    "missing companion": COMPANION}[problem]).unlink()
    elif problem == "disabled":
        client_settings(project, "codex", dvtm=False)
    elif problem == "other enabled":
        client_settings(project, "codex", dvtp=True)
    elif problem == "root":
        args = (*args[:-5], old, *args[-4:])
    elif problem == "caller":
        caller = old
    elif problem == "wrong client":
        args = (*args[:-3], "claude", *args[-2:])
    elif problem == "guard":
        args += ("--no-write-guard",)
    elif problem == "peer":
        args += ("--claude", "sync")
    elif problem == "mode":
        args = ("--workflow", "milestone", *args[2:])
    elif problem == "guidance":
        path = project / "AGENTS.md"
        path.write_text(path.read_text().replace("read-only intake", "edited intake"))
    elif problem == "companion":
        write(project, COMPANION, "# local changes\n")
    elif problem == "receipt":
        path = project / HOOK_RECEIPT
        path.write_text(path.read_text().replace('"dvtp"', '"dvtm"'))
    elif problem == "planning":
        write(project, ".devtools/phase_tool.settings.json", '{"planning_dir":"elsewhere"}')
    elif problem == "handler":
        path = project / ".codex/hooks.json"
        path.write_text(path.read_text().replace('"timeout": 2', '"timeout": 9', 1))
    before = snapshot(tmp_path)
    for action in ("preview", "apply"):
        result = installed_setup(project, caller, action, *args)
        check_exit(result, 1)
        assert reason in result.stderr and "Traceback" not in result.stderr
        assert snapshot(tmp_path) == before


@pytest.mark.parametrize("client,changed", [
    ("codex", ".codex/config.toml"), ("claude", ".claude/settings.local.json"),
    ("codex", ".devtools/phase_tool.settings.json"), ("claude", ".devtools/review_tool.settings.json"),
    ("codex", ".devtools/project.md"), ("claude", ".devtools-receipt.json"),
])
def test_parity_upgrade_concurrent_edit(project, tmp_path, monkeypatch, capsys, client, changed):
    _, new, args = replacement(project, tmp_path, client)
    monkeypatch.chdir(project)
    main = runpy.run_path(str(new / PLUGIN_ENTRY))["main"]
    verify = main.__globals__["check_invoking_plugin"]
    before = snapshot(project)

    def edit_after_validation(*args):
        verify(*args)
        write(project, changed, '{}\n')

    monkeypatch.setitem(main.__globals__, "check_invoking_plugin", edit_after_validation)
    assert main(["apply", "--project", ".", *map(str, args)]) == 1
    assert f"file changed during apply: {changed}" in capsys.readouterr().err
    after = snapshot(project)
    assert after[Path(changed)][1] == b"{}\n"
    assert after == {**before, Path(changed): after[Path(changed)]}


@pytest.mark.parametrize("interrupt", ["instructions", "settings", "final receipt"])
def test_parity_upgrade_recovery(project, tmp_path, monkeypatch, interrupt):
    old, new, roots = split_install(project, tmp_path)
    options = ("--workflow", "phase", "--codex-plugin-root", new, *roots[2:])
    args = (*options, "--replace-provider", "codex", "dvtp", "dvtm")
    monkeypatch.chdir(project)
    main = runpy.run_path(str(new / PLUGIN_ENTRY))["main"]
    atomic = main.__globals__["atomic_write"]

    def interrupt_write(path, content, mode):
        if ((interrupt == "instructions" and path == project / "AGENTS.md")
                or (interrupt == "settings" and path == project / SETTINGS)
                or (interrupt == "final receipt" and path == project / HOOK_RECEIPT
                    and "previous" not in json.loads(content))):
            raise OSError("interrupted replacement")
        atomic(path, content, mode)

    monkeypatch.setitem(main.__globals__, "atomic_write", interrupt_write)
    assert main(["apply", "--project", ".", *map(str, args)]) == 2
    before = snapshot(project)
    implicit = installed_setup(project, new, "apply", *options)
    check_exit(implicit, 1)
    assert "replace-provider" in implicit.stderr
    assert snapshot(project) == before
    check_exit(installed_setup(project, new, "apply", *args), 0)
    check_exit(installed_setup(project, new, "doctor", *options[2:]), 0)
    config = json.loads((project / SETTINGS).read_bytes())
    assert config["providers"] == {"codex": "dvtm", "claude": "dvtm"} and config["write_guard"]
    before = snapshot(project)
    stale = installed_setup(project, new, "apply", *args)
    check_exit(stale, 1)
    assert "expected dvtp" in stale.stderr and snapshot(project) == before


@pytest.mark.parametrize("workflow,client,other", [("phase", "codex", "claude"), ("milestone", "claude", "codex")])
@pytest.mark.parametrize("changed", ["target", "peer"])
def test_parity_upgrade_restore_interrupted_delivery(project, tmp_path, monkeypatch, workflow, client, other, changed):
    peer = other if changed == "peer" else None
    old, new, request = replacement(project, tmp_path, client, workflow=workflow, peer=peer)
    source, target = request[-2:]
    ordinary = request[:-4]
    roots = (f"--{client}-plugin-root", new)
    if peer:
        roots += (f"--{peer}-plugin-root", old)
    before = snapshot(project)
    check_exit(installed_setup(project, new, "preview", *request), 0)
    assert snapshot(project) == before
    approved = tmp_path / "approved"
    shutil.copytree(new, approved / target)
    if peer:
        shutil.copytree(old, approved / source)

    monkeypatch.chdir(project)
    main = runpy.run_path(str(new / PLUGIN_ENTRY))["main"]
    atomic = main.__globals__["atomic_write"]

    def interrupt_write(path, content, mode):
        if path == project / SETTINGS:
            raise OSError("interrupted replacement")
        atomic(path, content, mode)

    monkeypatch.setitem(main.__globals__, "atomic_write", interrupt_write)
    assert main(["apply", "--project", ".", *map(str, request)]) == 2
    pending = snapshot(project)
    receipt = json.loads((project / HOOK_RECEIPT).read_bytes())
    assert receipt["previous"]["config"]["providers"][client] == source
    assert receipt["current"]["config"]["providers"][client] == target

    delivery, backup = (old, approved / source) if peer else (new, approved / target)
    companion = Path(PLUGIN_ENTRY).with_name("prompt.py")
    with (delivery / companion).open("ab") as stream:
        stream.write(b"# updated release\n")
    reason = "selected deliveries disagree" if peer else "original delivery options and bytes"
    original = (*ordinary[:-1], old)
    reverse = (*original, "--replace-provider", client, target, source)
    for caller, action, args, diagnostic in (
        (new, "apply", request, reason),
        (old, "apply", original, "original --replace-provider request"),
        (old, "apply", reverse, f"expected {target}, but the saved provider is {source}"),
        (new, "doctor", roots, "retry apply"),
        (new, "resolve", ("--harness", client), "retry apply"),
    ):
        refusal = installed_setup(project, caller, action, *args)
        check_exit(refusal, 1)
        assert diagnostic in refusal.stderr and snapshot(project) == pending

    shutil.copy2(backup / companion, delivery / companion)
    assert snapshot(delivery) == snapshot(backup)
    assert snapshot(project) == pending
    check_exit(installed_setup(project, new, "apply", *request), 0)
    final = json.loads((project / HOOK_RECEIPT).read_bytes())
    assert final == {"version": 1, "current": receipt["current"]}
    config = json.loads((project / SETTINGS).read_bytes())
    assert config == final["current"]["config"] and config["workflow"] == workflow and config["write_guard"]
    if peer:
        assert config["providers"][peer] == source
    finished = snapshot(project)
    check_exit(installed_setup(project, new, "doctor", *roots), 0)
    resolved = installed_setup(project, new, "resolve", "--harness", client)
    check_exit(resolved, 0)
    assert resolved.stdout.strip() == workflow
    preview = installed_setup(project, new, "preview", *ordinary)
    check_exit(preview, 0)
    assert "--- a/" not in preview.stdout and snapshot(project) == finished


@pytest.mark.parametrize("changed", [".claude-plugin/plugin.json", "skills/process-roadmap-phase/agents/openai.yaml"])
def test_parity_upgrade_changed_delivery(project, tmp_path, monkeypatch, capsys, changed):
    _, new, args = replacement(project, tmp_path)
    monkeypatch.chdir(project)
    main = runpy.run_path(str(new / PLUGIN_ENTRY))["main"]
    install = main.__globals__["plugin_install"]

    def replace_after_check(*args, **kwargs):
        result = install(*args, **kwargs)
        write(new, changed, "{}\n")
        return result

    monkeypatch.setitem(main.__globals__, "plugin_install", replace_after_check)
    before = snapshot(project)
    assert main(["apply", "--project", ".", *map(str, args)]) == 1
    assert f"file changed during apply: {Path(changed).name}" in capsys.readouterr().err
    assert snapshot(project) == before


def legacy_config(project):
    """Represent the original workflow-only opt-in and its matching ownership receipt."""
    config = json.loads((project / SETTINGS).read_bytes())
    del config["providers"]
    receipt = json.loads((project / HOOK_RECEIPT).read_bytes())
    receipt["current"]["config"] = config
    write(project, SETTINGS, json.dumps(config, indent=2, sort_keys=True) + "\n")
    write(project, HOOK_RECEIPT, json.dumps(receipt))


def split_install(project, tmp_path):
    codex, claude = (paired_plugin(tmp_path, name) for name in ("dvtp", "dvtm"))
    roots = ("--codex-plugin-root", codex, "--claude-plugin-root", claude)
    check_exit(installed_setup(project, codex, "apply", "--workflow", "phase", "--codex", "plugin",
                               "--claude", "plugin", *roots, "--write-guard"), 0)
    receipt = json.loads((project / HOOK_RECEIPT).read_bytes())["current"]
    assert receipt["config"]["providers"] == {"codex": "dvtp", "claude": "dvtm"}
    assert set(receipt["guards"]) == set(receipt["handlers"]) == {"claude", "codex"}
    return codex, claude, roots


@pytest.mark.parametrize("client", DESTINATIONS)
@pytest.mark.parametrize("both", (False, True))
def test_paired_split_ownership(project, tmp_path, client, both):
    codex, claude, _ = split_install(project, tmp_path)
    owners = {"codex": (codex, "dvtp"), "claude": (claude, "dvtm")}
    other = "claude" if client == "codex" else "codex"
    plugin, provider = owners[client]
    options = ["--workflow", "phase", f"--{other}", "disabled", f"--{client}"]
    options += ["disabled"] if both else ["plugin", f"--{client}-plugin-root", plugin]
    before = snapshot(tmp_path)
    result = installed_setup(project, plugin, "apply", *options)
    check_exit(result, 1)
    assert result.stderr.strip() == f"{other}: wrong provider {provider}; use the selected provider {owners[other][1]}"
    assert snapshot(tmp_path) == before


@pytest.mark.parametrize("change", ("remove", "guard"))
def test_paired_unselected_source(project, tmp_path, change):
    _, _, roots = split_install(project, tmp_path)
    options = ("--codex", "disabled", "--claude", "disabled") if change == "remove" else (
        *roots, "--no-write-guard")
    before = snapshot(tmp_path)
    result = invoke(ENTRY, project, "apply", "--project", project, "--workflow", "phase", *options)
    check_exit(result, 1)
    assert result.stderr.strip() == UNSELECTED
    assert snapshot(tmp_path) == before


@pytest.mark.parametrize("interrupt", ("settings", "final receipt", "missing opt-in"))
def test_paired_split_recovery(project, tmp_path, monkeypatch, interrupt):
    codex, claude, roots = split_install(project, tmp_path)
    # Retire each client from its own installation. Keep the other root selected.
    options = ["--workflow", "phase", "--codex", "disabled", *map(str, roots[2:])]
    if interrupt == "missing opt-in":
        (project / SETTINGS).unlink()
        options.extend(["--claude", "plugin", "--write-guard"])
    monkeypatch.chdir(project)
    main = runpy.run_path(str(codex / PLUGIN_ENTRY))["main"]
    atomic_write = main.__globals__["atomic_write"]

    def interrupt_write(path, content, mode):
        if ((interrupt != "final receipt" and path == project / SETTINGS)
                or (interrupt == "final receipt" and path == project / HOOK_RECEIPT
                    and "previous" not in json.loads(content))):
            raise OSError("interrupted retirement")
        atomic_write(path, content, mode)

    monkeypatch.setitem(main.__globals__, "atomic_write", interrupt_write)
    assert main(["apply", "--project", ".", *options]) == 2
    assert "previous" in json.loads((project / HOOK_RECEIPT).read_bytes())
    before = snapshot(tmp_path)
    wrong = installed_setup(project, claude, "apply", *options)
    check_exit(wrong, 1)
    assert wrong.stderr.strip() == "codex: wrong provider dvtm; use the selected provider dvtp"
    assert snapshot(tmp_path) == before
    check_exit(installed_setup(project, codex, "apply", *options), 0)
    check_exit(installed_setup(project, claude, "doctor", *roots[2:]), 0)
    record = json.loads((project / HOOK_RECEIPT).read_bytes())
    assert "previous" not in record
    assert set(record["current"]["guards"]) == set(record["current"]["handlers"]) == {"claude"}
    assert not json.loads((project / ".codex/hooks.json").read_bytes())["hooks"]
    check_exit(installed_setup(project, claude, "apply", "--workflow", "phase", "--claude", "disabled"), 0)
    assert not json.loads((project / ".claude/settings.json").read_bytes())["hooks"]


@pytest.mark.parametrize("caller", ("plugin", "sync", "copy"))
def test_paired_sync_ownership(project, tmp_path, install, caller):
    args, roots = install("phase", "plugin", "sync")
    plugin = Path(roots[1])
    synced = project / ".claude/skills/workflow-routing/scripts/setup.py"
    check_exit(installed_setup(project, plugin, "apply", *args, "--write-guard"), 0)
    options = ("--workflow", "phase", "--claude", "disabled", *roots)
    before = snapshot(tmp_path)
    if caller == "plugin":
        result = installed_setup(project, plugin, "apply", *options)
    elif caller == "sync":
        result = invoke(synced, project, "apply", "--project", ".", "--workflow", "phase", "--codex", "disabled")
    else:
        copy = shutil.copytree(synced.parent, tmp_path / "other/scripts")
        before = snapshot(tmp_path)
        result = invoke(copy / "setup.py", project, "apply", "--project", ".", *options)
    check_exit(result, 1)
    assert result.stderr.strip() == UNSELECTED
    assert snapshot(tmp_path) == before
    check_exit(invoke(synced, project, "apply", "--project", ".", *options), 0)
    check_exit(installed_setup(project, plugin, "doctor", *roots), 0)
    assert not json.loads((project / ".claude/settings.json").read_bytes())["hooks"]
    assert set(json.loads((project / ".codex/hooks.json").read_bytes())["hooks"]) == {
        "UserPromptSubmit", "PreToolUse", "PostToolUse", "Stop"}


def test_paired_sync_replacement(project, tmp_path, install):
    codex, claude, roots = split_install(project, tmp_path)
    install("phase", "disabled", "sync")
    options = ("--workflow", "phase", "--claude", "sync", *roots[:2])
    before = snapshot(tmp_path)
    result = installed_setup(project, codex, "apply", *options)
    check_exit(result, 1)
    assert result.stderr.strip() == "claude: wrong provider dvtp; use the selected provider dvtm"
    assert snapshot(tmp_path) == before
    check_exit(installed_setup(project, claude, "apply", *options), 0)
    check_exit(installed_setup(project, codex, "doctor", *roots[:2]), 0)
    assert json.loads((project / SETTINGS).read_bytes())["providers"] == {"codex": "dvtp"}


@pytest.mark.parametrize("delivery", ("sync", "plugin"))
def test_paired_retiring_installation(project, tmp_path, install, delivery):
    args, roots = install("phase", delivery, "disabled")
    skills = Path(roots[1]) / "skills" if roots else project / ".agents/skills"
    entry = skills / "workflow-routing/scripts/setup.py"
    check_exit(setup(project, "apply", *args, "--write-guard", entry=entry), 0)
    (skills / "process-phase/scripts/phase_tool.py").unlink()
    before = snapshot(tmp_path)
    result = setup(project, "apply", "--workflow", "phase", "--codex", "disabled", entry=entry)
    check_exit(result, 1)
    assert "process-phase/scripts/phase_tool.py" in result.stderr
    assert snapshot(tmp_path) == before


@pytest.mark.parametrize("workflow", PLUGINS)
@pytest.mark.parametrize("explicit", (False, True))
def test_paired_legacy_provider(project, tmp_path, workflow, explicit):
    provider = PLUGINS[workflow]
    other = "dvtm" if provider == "dvtp" else "dvtp"
    selected, foreign = (paired_plugin(tmp_path, name) for name in (provider, other))
    options = ("--workflow", workflow, "--claude", "plugin", "--claude-plugin-root")
    check_exit(installed_setup(project, selected, "apply", *options, selected, "--write-guard"), 0)
    legacy_config(project)
    before = snapshot(tmp_path)
    choice = ("--claude-provider", other) if explicit else ()
    result = installed_setup(project, foreign, "apply", *options, foreign, *choice)
    check_exit(result, 1)
    expected = (f"claude: provider conflicts with the saved binding {provider}" if explicit else
                f"claude: wrong provider {other}; use the selected provider {provider}")
    assert result.stderr.strip() == expected
    for action, args in (("doctor", ("--claude-plugin-root", foreign)), ("resolve", ("--harness", "claude")),
                         ("apply", ("--workflow", workflow, "--claude", "disabled"))):
        result = installed_setup(project, foreign, action, *args)
        check_exit(result, 1)
        assert result.stderr.strip() == f"claude: wrong provider {other}; use the selected provider {provider}"
    assert snapshot(tmp_path) == before
    check_exit(installed_setup(project, selected, "doctor", "--claude-plugin-root", selected), 0)
    # An intentional provider change retires the original route first.
    check_exit(installed_setup(project, selected, "apply", "--workflow", workflow, "--claude", "disabled"), 0)
    check_exit(installed_setup(project, foreign, "apply", *options, foreign, "--claude-provider", other), 0)
    assert json.loads((project / SETTINGS).read_bytes())["providers"] == {"claude": other}


@pytest.mark.parametrize("harness", DESTINATIONS)
@pytest.mark.parametrize("workflow", PHASE_ENTRIES)
@pytest.mark.parametrize("provider", ("dvtp", "dvtm"))
def test_paired_setup(tmp_path, project, provider, workflow, harness):
    project = project.rename(tmp_path / "project with spaces")
    plugin = paired_plugin(tmp_path, provider)
    settings = client_settings(project, harness, **{provider: True})
    original = settings.read_bytes()
    policy = write(project, ".devtools/review_tool.settings.json", '{"timeout_minutes": 12}\n')
    roots = (f"--{harness}-plugin-root", plugin)
    options = ("--workflow", workflow, f"--{harness}", "plugin", *roots)
    before = snapshot(tmp_path)
    preview = installed_setup(project, plugin, "preview", *options)
    check_exit(preview, 0)
    assert snapshot(tmp_path) == before
    check_exit(installed_setup(project, plugin, "apply", *options), 0)
    entry = f"{provider}:{PHASE_ENTRIES[workflow]}"
    guidance = (project / "AGENTS.md").read_text()
    assert entry in preview.stdout and entry in guidance and ":process-phase`" not in guidance
    for name in (("route-roadmap-phase",) if workflow == "phase" else ("process-milestone", "start-milestone")):
        assert f"{provider}:{name}" in guidance
    assert policy.read_bytes() == b'{"timeout_minutes": 12}\n'
    if harness == "codex":
        assert settings.read_bytes() == original
        settings = project / ".codex/hooks.json"
    else:
        actual = json.loads(settings.read_bytes())
        del actual["hooks"]
        assert actual == json.loads(original)
    config = json.loads((project / SETTINGS).read_bytes())
    assert config == dict(version=1, workflow=workflow, providers={harness: provider},
                          delivery={"codex": "disabled", "claude": "disabled", harness: "plugin"})
    receipt = json.loads((project / HOOK_RECEIPT).read_bytes())["current"]
    assert receipt["config"] == config
    observers = receipt.get("observers", {}).get(harness, {})
    assert set(observers) == {"PostToolUse", "Stop"} | ({"UserPromptExpansion"} if harness == "claude" else set())
    assert json.loads(settings.read_bytes())["hooks"] == {
        "UserPromptSubmit": [receipt["handlers"][harness]], **{event: [rule] for event, rule in observers.items()}}
    assert set(receipt["handlers"]) == {harness}
    companion = project / ".devtools/workflow-routing/prompt.py"
    assert companion.read_bytes() == (plugin / PLUGIN_ENTRY).with_name("prompt.py").read_bytes()
    after = snapshot(tmp_path)
    for action, args in (("doctor", roots), ("apply", options)):
        result = installed_setup(project, plugin, action, *args)
        check_exit(result, 0)
        assert "update " not in result.stdout
        assert snapshot(tmp_path) == after


@pytest.mark.parametrize("harness", DESTINATIONS)
@pytest.mark.parametrize("workflow", PHASE_ENTRIES)
@pytest.mark.parametrize("provider", ("dvtp", "dvtm", None))
def test_paired_providers(tmp_path, project, harness, workflow, provider):
    client_settings(project, harness, dvtp=True, dvtm=True)
    selected = paired_plugin(tmp_path, provider or "dvtp")
    other = paired_plugin(tmp_path, "dvtp" if provider == "dvtm" else "dvtm")
    locator = f"--{harness}-plugin-root"
    args = ["--workflow", workflow, f"--{harness}", "plugin", locator, selected]
    if provider is None:
        before = snapshot(tmp_path)
        for action in ("preview", "apply"):
            result = installed_setup(project, selected, action, *args)
            check_exit(result, 1)
            assert result.stderr.strip() == (
                f"{harness}: multiple enabled providers; bind dvtp or dvtm with --{harness}-provider")
            assert snapshot(tmp_path) == before
        return
    check_exit(installed_setup(project, selected, "apply", *args, f"--{harness}-provider", provider), 0)
    assert json.loads((project / SETTINGS).read_bytes())["providers"] == {harness: provider}
    before = snapshot(tmp_path)
    check_exit(installed_setup(project, selected, "doctor", locator, selected), 0)
    check_exit(installed_setup(project, selected, "apply", *args), 0)
    foreign = "dvtp" if provider == "dvtm" else "dvtm"
    mismatch = f"{harness}: wrong provider {foreign}; use the selected provider {provider}"
    for action, opts, reason in (
        ("resolve", ("--harness", harness), mismatch), ("doctor", (locator, other), mismatch),
        ("apply", (*args[:-1], other), mismatch), ("apply", args, UNSELECTED),
    ):
        result = installed_setup(project, other, action, *opts)
        check_exit(result, 1)
        assert result.stderr.strip() == reason
        assert snapshot(tmp_path) == before


@pytest.mark.parametrize("provider", ("dvtp", "dvtm"))
@pytest.mark.parametrize("harness", DESTINATIONS)
def test_paired_intake(project, tmp_path, provider, harness):
    plugin = paired_plugin(tmp_path, provider)
    verify_entry_fixture(project, plugin / "skills/components/scripts", target="phase-roadmap")
    write(project, ".devtools/phase_tool.settings.json", '{"planning_dir":"my plans"}')
    check_exit(invoke(plugin / "skills/process-phase/scripts/phase_tool.py", project, "setup"), 0)
    check_exit(installed_setup(project, plugin, "apply", "--workflow", "phase", f"--{harness}", "plugin",
                               f"--{harness}-plugin-root", plugin), 0)
    other = paired_plugin(tmp_path, "dvtp" if provider == "dvtm" else "dvtm")
    args = ("--harness", harness, "--phase", "1")
    before = snapshot(tmp_path)
    result = installed_setup(project, plugin, "inspect", *args)
    check_exit(result, 0)
    state = json.loads(result.stdout)
    assert state["phase"] == "01" and state["next_step"]
    assert state["skill"] == f"{provider}:process-roadmap-phase"
    assert state["skill"] in state["continuation"] and "explicitly" in state["continuation"]
    result = installed_setup(project, other, "inspect", *args)
    check_exit(result, 1)
    foreign = "dvtp" if provider == "dvtm" else "dvtm"
    assert result.stderr.strip() == f"{harness}: wrong provider {foreign}; use the selected provider {provider}"
    assert not result.stdout
    assert snapshot(tmp_path) == before
    (project / ".devtools/phase_tool.settings.json").write_text('{"planning_dir":"other"}')
    before = snapshot(tmp_path)
    result = installed_setup(project, plugin, "inspect", *args)
    check_exit(result, 1)
    assert "planning_dir" in result.stderr and not result.stdout
    assert snapshot(tmp_path) == before


@pytest.mark.parametrize("problem,diagnostic,code", [
    ("missing manifest", "cannot read the selected plugin manifest", 1),
    ("obsolete", "incompatible or obsolete plugin", 1), ("renamed", "provider or skill identity mismatch", 1),
    ("disabled", "provider dvtp is disabled", 1), ("different", "wrong provider dvtp", 1),
    ("workflow", "existing milestone", 1),
    ("ambiguous", "ambiguous", 1), ("bad settings", "config.toml", 2),
    ("invalid binding", "schema", 2), ("foreign root", UNSELECTED, 1),
    ("competing", "competing", 1), ("wrong policy", "invocation", 1),
    ("skills/workflow-routing/scripts/hook_setup.py", "hook_setup.py", 1),
    ("nonexecutable", "dvt-python", 1), ("wrong grant", "invocation", 1),
    ("stale companion", "update the companion for provider binding support", 1),
    ("bin/dvt-python", "dvt-python", 1),
    ("skills/process-roadmap-phase/SKILL.md", "process-roadmap-phase", 1),
    ("skills/process-roadmap-phase/agents/openai.yaml", "openai.yaml", 1),
    ("skills/process-roadmap-phase/scripts/phase_tool.py", "phase_tool.py", 1),
    ("skills/process-phase/scripts/phase_tool.py", "phase_tool.py", 1),
    ("skills/workflow-routing/scripts/prompt.py", "prompt.py", 1),
    ("skills/process-milestone-phase/SKILL.md", "process-milestone-phase", 1),
    ("skills/process-milestone-phase/references/routing-planning-root.md", "routing-planning-root", 1),
    ("skills/process-phase/scripts/review_tool.py", "review_tool.py", 1),
])
def test_paired_refusal(tmp_path, project, problem, diagnostic, code):
    workflow = "milestone" if "process-milestone" in problem else "phase"
    plugin = paired_plugin(tmp_path, PLUGINS[workflow])
    entry = plugin / PLUGIN_ENTRY
    manifest = plugin / ".claude-plugin/plugin.json"
    if problem == "missing manifest":
        manifest.unlink()
    elif problem in ("renamed", "obsolete"):
        change = {"name": "dvtm"} if problem == "renamed" else {"version": "0.1.89"}
        manifest.write_text(json.dumps({**json.loads(manifest.read_text()), **change}))
    elif problem == "disabled":
        client_settings(project, "codex", dvtp=False)
    elif problem == "different":
        client_settings(project, "codex", dvtm=True)
    elif problem in ("workflow", "ambiguous"):
        write(project, ".planning/milestones/live/README.md", "active")
        if problem == "ambiguous":
            write(project, ".planning/STATE.md", "also active")
    elif problem == "bad settings":
        write(project, ".codex/config.toml", "[plugins.")
    elif problem == "invalid binding":
        write(project, SETTINGS, json.dumps(dict(version=1, workflow=workflow, providers={"claude": "dvtm"},
                                                delivery=dict(codex="plugin", claude="disabled"))))
    elif problem == "foreign root":
        entry = paired_plugin(tmp_path, "dvtm") / PLUGIN_ENTRY
    elif problem == "competing":
        write(project, ".agents/skills/process-roadmap-phase/SKILL.md", "local duplicate")
    elif problem == "wrong policy":
        write(plugin, "skills/process-roadmap-phase/agents/openai.yaml", "policy:\n  allow_implicit_invocation: true\n")
    elif problem == "nonexecutable":
        (plugin / "bin/dvt-python").chmod(0o644)
    elif problem == "wrong grant":
        alias = plugin / "skills/process-phase/SKILL.md"
        alias.write_text(alias.read_text().replace("name: process-phase", "name: process-phase\nallowed-tools: Write"))
    elif problem == "stale companion":
        client_settings(project, "codex", dvtp=True, dvtm=True)
        entry.with_name("prompt.py").write_bytes(subprocess.check_output(
            ["git", "show", "b868fec5:plugins/dvtp/skills/workflow-routing/scripts/prompt.py"], cwd=ROOT,
        ))
    else:
        (plugin / problem).unlink()
    before = snapshot(tmp_path)
    for action in ("preview", "apply"):
        result = invoke(entry, project, action, "--project", project, "--workflow", workflow,
                        "--codex", "plugin", "--codex-plugin-root", plugin,
                        *(["--codex-provider", "dvtp"] if problem == "stale companion" else []))
        check_exit(result, code)
        assert diagnostic in result.stderr and "Traceback" not in result.stderr
        assert snapshot(tmp_path) == before


@pytest.mark.parametrize("name,change", [
    ("process-phase", "allowed-tools : Write"),
    ("process-phase", '"allowed-tools": Write'),
    ("process-phase", "'allowed-tools': Write"),
    ("process-phase", "allowed-tools :\n  - Write"),
    ("process-phase", "allowed-tools\t: Write"),
    ("process-phase", "disable-model-invocation : false"),
    ("process-phase", "  allowed-tools: Write"),
    ("process-phase", "<<: {allowed-tools: Write}"),
    ("process-milestone-phase", "allowed-tools : Write"),
    ("process-roadmap-phase", "allowed-tools : Write"),
    ("process-roadmap-phase", "replace grant"),
    ("route-roadmap-phase", "replace grant"),
])
def test_paired_header_policy(project, tmp_path, name, change):
    workflow = "milestone" if name == "process-milestone-phase" else "phase"
    plugin = paired_plugin(tmp_path, "dvtp")
    skill = plugin / "skills" / name / "SKILL.md"
    header, body = skill.read_text().split("\n---\n", 1)
    if change == "replace grant":
        header, grant = header.split("\nallowed-tools: ")
        assert grant.startswith("Read Grep Glob ")
        header += "\nallowed-tools: Write"
    else:
        header += "\n" + change
    skill.write_text(header + "\n---\n" + body)
    before = snapshot(tmp_path)
    for action in ("apply", "preview"):
        done = installed_setup(project, plugin, action, "--workflow", workflow, "--codex", "plugin",
                               "--codex-plugin-root", plugin)
        check_exit(done, 1)
        assert done.stderr.strip() == f"codex: incompatible invocation policy: {name}/SKILL.md"
        assert snapshot(tmp_path) == before


def test_paired_header_builder_subset(project, tmp_path):
    plugin = paired_plugin(tmp_path, "dvtm")
    path = plugin / "skills/process-roadmap-phase/SKILL.md"
    header, body = path.read_text().split("\n---\n", 1)
    revised = header.replace("allowed-tools:", "allowed-tools  :").replace(
        "disable-model-invocation: true", "disable-model-invocation : true  # required")
    revised = revised.replace("description: ", "description: >-\n  ")
    reader = runpy.run_path(str(ROOT / "devtools/build_plugins.py"))["skill_fields"]
    assert reader(revised.splitlines()[1:])["allowed-tools"] == reader(header.splitlines()[1:])["allowed-tools"]
    path.write_text(revised + "\n---\n" + body)
    check_exit(installed_setup(project, plugin, "apply", "--workflow", "phase", "--codex", "plugin",
                               "--codex-plugin-root", plugin), 0)


@pytest.mark.parametrize("delivery", ("plugin", "sync"))
def test_paired_refusal_foreign_project(project, tmp_path, install, delivery):
    args, roots = install("phase", delivery, "disabled")
    entry = Path(roots[1]) / PLUGIN_ENTRY if roots else project / ".agents/skills/workflow-routing/scripts/setup.py"
    other = tmp_path / "other"
    subprocess.run(["git", "init", "-q", other], check=True)
    write(other, ".devtools/project.md", "# Other project\n")
    if delivery == "sync":
        shutil.copytree(project, other, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".git"), symlinks=True)
    before = snapshot(tmp_path)
    result = invoke(entry, project, "apply", "--project", other, *args)
    check_exit(result, 1)
    assert "worktree" in result.stderr
    assert snapshot(tmp_path) == before


@pytest.mark.parametrize("workflow", PHASE_ENTRIES)
@pytest.mark.parametrize("harness", DESTINATIONS)
def test_paired_setup_mixed(project, tmp_path, install, workflow, harness):
    other = "claude" if harness == "codex" else "codex"
    install(workflow, *("plugin" if name == harness else "sync" for name in DESTINATIONS))
    provider = "dvtm" if workflow == "phase" else "dvtp"
    plugin = paired_plugin(tmp_path, provider)
    roots = (f"--{harness}-plugin-root", plugin)
    args = ("--workflow", workflow, f"--{harness}", "plugin", f"--{other}", "sync", *roots)
    check_exit(installed_setup(project, plugin, "apply", *args), 0)
    check_exit(installed_setup(project, plugin, "doctor", *roots), 0)
    guidance = (project / "AGENTS.md").read_text()
    assert f"{provider}:{PHASE_ENTRIES[workflow]}" in guidance
    assert f"{DESTINATIONS[other]}/process-phase/SKILL.md" in guidance
    assert json.loads((project / SETTINGS).read_bytes())["providers"] == {harness: provider}
    (project / ".devtools/bin/dvt-python").unlink()
    before = snapshot(tmp_path)
    result = installed_setup(project, plugin, "apply", *args)
    check_exit(result, 1)
    assert "dvt-python" in result.stderr
    assert snapshot(tmp_path) == before


def test_paired_opt_out(project, tmp_path):
    client_settings(project, "codex", dvtp=True, dvtm=True)
    plugin, other = (paired_plugin(tmp_path, name) for name in ("dvtm", "dvtp"))
    options = ("--workflow", "phase", "--codex", "plugin", "--codex-provider", "dvtm",
               "--codex-plugin-root", plugin)
    check_exit(installed_setup(project, plugin, "apply", *options, "--write-guard"), 0)
    disable = ("--workflow", "phase", "--codex", "disabled")
    before = snapshot(tmp_path)
    result = installed_setup(project, other, "apply", *disable)
    check_exit(result, 1)
    assert result.stderr.strip() == "codex: wrong provider dvtp; use the selected provider dvtm"
    assert snapshot(tmp_path) == before
    check_exit(installed_setup(project, plugin, "apply", *disable), 0)
    assert "providers" not in json.loads((project / SETTINGS).read_bytes())
    assert not json.loads((project / ".codex/hooks.json").read_bytes())["hooks"]


def test_paired_missing_opt_in(project, tmp_path):
    plugin = paired_plugin(tmp_path, "dvtp")
    roots = ("--codex-plugin-root", plugin)
    check_exit(installed_setup(project, plugin, "apply", "--workflow", "phase", "--codex", "plugin",
                               "--write-guard", *roots), 0)
    (project / SETTINGS).unlink()
    before = snapshot(tmp_path)
    result = installed_setup(project, plugin, "apply", "--workflow", "phase", *roots)
    check_exit(result, 1)
    assert "select at least one active harness" in result.stderr
    assert snapshot(tmp_path) == before
    check_exit(installed_setup(project, plugin, "apply", "--workflow", "phase", "--codex", "plugin", *roots), 0)
    assert "write_guard" not in json.loads((project / SETTINGS).read_bytes())


@pytest.mark.parametrize("provider,workflow,harness", [
    ("dvtm", "phase", "codex"), ("dvtp", "milestone", "claude"),
])
@pytest.mark.parametrize("both,expected", [(False, 0), (True, 1)])
def test_snapshot_preview(tmp_path, monkeypatch, provider, workflow, harness, both, expected):
    # Only the authored scripts and selected package accompany the helper.
    root = tmp_path / "extracted snapshot"
    (root / "devtools").mkdir(parents=True)
    helper = shutil.copy2(ROOT / "devtools/plugin_parity.py", root / "devtools")
    shutil.copytree(ENTRY.parent, (root / PLUGIN_ENTRY).parent)
    shutil.copytree(ROOT / "plugins" / provider, root / "plugins" / provider)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("CLAUDE_PLUGIN_ROOT", str(root))
    monkeypatch.setenv("GIT_DIR", str(tmp_path / "outside"))
    before = snapshot(tmp_path)
    preview = runpy.run_path(str(helper))["preview"]
    result = preview(provider, workflow, harness, both=both)
    assert type(result) is int and result == expected
    assert Path.cwd() == tmp_path
    assert os.environ["CLAUDE_PLUGIN_ROOT"] == str(root)
    assert os.environ["GIT_DIR"] == str(tmp_path / "outside")
    assert snapshot(tmp_path) == before


@pytest.mark.parametrize("fault,reason", [
    ("write", "preview changed the disposable tree"), ("refusal", "expected unbound refusal"),
    ("exit", "preview exited 1"), ("guidance", "missing guidance for"),
])
def test_snapshot_preview_optimized(fault, reason):
    probe = """
import runpy, sys
from pathlib import Path
from unittest.mock import patch
preview = runpy.run_path(sys.argv[1])['preview']
fault = sys.argv[2]
def broken(args):
    if fault == 'write':
        Path('unexpected').touch()
    return int(fault in ('exit', 'refusal'))
with patch('runpy.run_path', return_value={'main': broken}):
    preview('dvtm', 'phase', 'codex', both=fault == 'refusal')
"""
    result = subprocess.run([sys.executable, "-I", "-B", "-O", "-c", probe, ROOT / "devtools/plugin_parity.py", fault],
                            capture_output=True, text=True)
    check_exit(result, 1)
    assert reason in result.stderr


def exercise_index_delivery(project, workflow, client, setup_script, reader, entry, launcher):
    inputs = ROOT / ".planning/milestones/required-component-index/notes/phase-1-corpus/inputs"
    shutil.copytree(inputs / "host", project / "host")
    alias = project / DESTINATIONS[client] / "greet"
    alias.parent.mkdir(parents=True, exist_ok=True)
    target_dir = os.path.relpath(project / "host", alias.parent)
    alias.symlink_to(target_dir)
    shutil.copytree(inputs / ".devtools", project / ".devtools", dirs_exist_ok=True)
    subprocess.run(["git", "add", "-A"], cwd=project, check=True)
    subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                    "commit", "-qm", "Bound greeting project"], cwd=project, check=True)

    def run(script, *args, code=0):
        result = subprocess.run([launcher, "-I", "-B", script, *args], cwd=project,
                                env={**os.environ, "DVT_PYTHON": sys.executable},
                                capture_output=True, text=True)
        check_exit(result, code)
        return result

    target = "demo" if workflow == "milestone" else "phase-roadmap"
    flags = ("--workflow", workflow, "--target", target)
    resolve = ("resolve", "--project", ".", "--harness", client, "--requested", workflow)
    admission = (("--root", ".", "--exporter", reader, "start", "--kind", workflow, "--target", target)
                 if workflow == "milestone" else ("--format", "json", "setup"))
    if workflow == "phase":
        (project / ".planning").mkdir()
    before = snapshot(project)
    route = run(setup_script, *resolve)
    assert route.stdout == workflow + "\n" and ".devtools/components/COMPONENTS.md: missing_catalog" in route.stderr
    held = json.loads(run(entry, *admission, code=3).stdout)
    request = held["index"] if workflow == "milestone" else held["data"]["index"]
    assert (request["action"], request["cause"], request["target"]) == ("Build", "missing_catalog", target)
    if workflow == "phase":
        init = ("--format", "json", "init", "--phase", "01")
        blocked = json.loads(run(entry, *init, code=3).stdout)
        assert blocked["error"]["code"] == "INDEX_REQUIRED"
        assert (blocked["data"]["index"]["target"], blocked["data"]["index"]["action"]) == ("01", "Build")
    assert snapshot(project) == before
    catalog = project / request["catalog"]
    catalog.parent.mkdir(parents=True, exist_ok=True)
    catalog.symlink_to(project / ".devtools/project.md")
    before = snapshot(project)
    assert json.loads(run(reader, "workflow-check", *flags, code=2).stdout)["cause"] == "unsafe_path"
    assert snapshot(project) == before
    catalog.unlink()
    run(reader, "write")
    with catalog.open("ab") as stream:
        stream.write((inputs / "entry.md").read_bytes())
    verify_entry_fixture(project, reader.parent, workflow=workflow, target=target,
                         component="host.greeting", positive="welcome visitor")
    assert run(setup_script, *resolve).stderr == ""
    result = json.loads(run(entry, *admission).stdout)
    if workflow == "milestone":
        assert (result["status"], result["ownership"]) == ("admitted", "skipped")
    else:
        assert result["ok"] and (project / ".planning/STATE.md").is_file()
        initialized = json.loads(run(entry, *init).stdout)
        assert initialized["ok"] and (project / initialized["data"]["phase_dir"]).is_dir()
    hits = run(reader, "search", *flags, "welcome", "visitor").stdout.splitlines()
    assert next(line for line in hits if line.startswith("component ")).startswith("component host.greeting:")
    # An old admission or an upgraded installation must not mask a stale catalog.
    if workflow == "milestone":
        phase = ("--root", ".", "--exporter", reader, "start", "--kind", "phase", "--target", "demo/phase-01")
        admitted = json.loads(run(entry, *phase).stdout)
        retry = (*phase[:4], "resume", *phase[5:])
    else:
        retry = ("--format", "json", "advance", "--to", "context_approved")
    alias.unlink()
    alias.symlink_to(project / "host")
    before = snapshot(project)
    for args in (admission, retry):
        held = json.loads(run(entry, *args, code=2).stdout)
        request = held["index"] if workflow == "milestone" else held["data"]["index"]
        assert request["cause"] == "unsafe_path" and alias.name in request["recovery"]
        assert snapshot(project) == before
    alias.unlink()
    alias.symlink_to(target_dir)
    for path in (catalog, catalog.parent / "graph.md"):
        saved = path.read_bytes()
        if path == catalog:
            path.unlink()
        else:
            path.write_bytes(saved + b"drift")
        before = snapshot(project)
        held = json.loads(run(entry, *retry, code=3).stdout)
        request = held["index"] if workflow == "milestone" else held["data"]["index"]
        assert request["action"] == ("Build" if path == catalog else "Update")
        assert request["workflow"] == workflow and snapshot(project) == before
        path.write_bytes(saved)
    if workflow == "milestone":
        assert json.loads(run(entry, *retry).stdout)["id"] == admitted["id"]
    extra = write(project, ".devtools/workflow-routing/unrelated.py", "value = 1\n")
    before = snapshot(project)
    refused = json.loads(run(reader, "workflow-check", *flags, code=2).stdout)
    assert refused["cause"] == "ambiguous_scope" and extra.name in refused["recovery"]
    assert snapshot(project) == before


@pytest.mark.parametrize("client", DESTINATIONS)
@pytest.mark.parametrize("workflow", PHASE_ENTRIES)
@pytest.mark.parametrize("provider", ("dvtp", "dvtm"))
def test_required_index_delivery(tmp_path, project, provider, workflow, client, monkeypatch):
    monkeypatch.setenv("XDG_CACHE_HOME", str(project / ".fixture-cache"))
    plugin = paired_plugin(tmp_path, provider)
    client_settings(project, client, **{provider: True})
    check_exit(installed_setup(project, plugin, "apply", "--workflow", workflow, f"--{client}", "plugin",
                               f"--{client}-plugin-root", plugin), 0)
    scripts = plugin / "skills/components/scripts"
    entry = (scripts / "ontology_admission.py" if workflow == "milestone"
             else plugin / "skills/process-phase/scripts/phase_tool.py")
    package_before = snapshot(plugin)
    exercise_index_delivery(project, workflow, client, plugin / PLUGIN_ENTRY, scripts / "components_index.py",
                            entry, plugin / "bin/dvt-python")
    assert snapshot(plugin) == package_before
    (project / ".devtools/workflow-routing/unrelated.py").unlink()
    companion = project / COMPANION
    companion.write_bytes(companion.read_bytes() + b"# drift\n")
    # Even matching project-side hashes cannot establish an installed origin.
    import hashlib
    receipt = json.loads((project / HOOK_RECEIPT).read_bytes())
    digest = receipt["current"]["sha256"]
    forged = hashlib.sha256(companion.read_bytes()).hexdigest()
    # Forge the whole receipt, observer commands included, so only the origin check can refuse.
    receipt = json.loads(json.dumps(receipt).replace(digest, forged))
    (project / HOOK_RECEIPT).write_text(json.dumps(receipt))
    result = invoke(scripts / "components_index.py", project, "workflow-check", "--workflow", workflow,
                    "--target", "search")
    check_exit(result, 2)
    assert json.loads(result.stdout)["cause"] == "ambiguous_scope"


def test_workflow_index_empty_settings_receipt(project, install):
    install("phase", "sync", "disabled")
    receipt = project / ".devtools-receipt.json"
    data = json.loads(receipt.read_bytes())
    reader, = [p for p, row in data["files"].items() if row["origin"] == "skills/components/scripts/components_index.py"]
    settings = Path(reader).with_suffix(".settings.json")
    assert not (project / settings).exists()
    data["files"][settings.as_posix()] = {}
    receipt.write_text(json.dumps(data))
    result = invoke(ENTRY, project, "resolve", "--project", ".", "--harness", "codex", "--requested", "phase")
    check_exit(result, 0)
    assert result.stdout == "phase\n" and "restore the synced components settings" in result.stderr


def test_required_index_first_search(tmp_path, project):
    import hashlib

    corpus = ROOT / ".planning/milestones/required-component-index/notes/phase-1-corpus"
    inputs, answers = corpus / "inputs", corpus / "answers"
    for directory in ("host", ".devtools"):
        shutil.copytree(inputs / directory, project / directory, dirs_exist_ok=True)
    subprocess.run(["git", "add", "host", ".devtools"], cwd=project, check=True)
    subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                    "-c", "commit.gpgSign=false", "commit", "-qm", "Greeting fixture"],
                   cwd=project, check=True)
    plugin = paired_plugin(tmp_path, "dvtm")
    scripts = plugin / "skills/components/scripts"
    selectors = ("--workflow", "milestone", "--target", "demo")
    build_bytes = (answers / "build.json").read_bytes()
    build = json.loads(build_bytes)
    catalog = project / build["catalog"]
    docs = catalog.parent
    proof = docs / "verification.json"
    check = ("workflow-check", *selectors)
    start = ("--root", ".", "start", "--kind", "milestone", "--target", "demo")
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "CLAUDE_", "CODEX_", "PYTHON"))}

    def run(script, *args, stdin=None):
        return subprocess.run([plugin / "bin/dvt-python", "-I", "-B", script, *args],
                              cwd=project, input=stdin, capture_output=True,
                              env={**env, "DVT_PYTHON": sys.executable})

    def index(*args, stdin=None):
        return run(scripts / "components_index.py", *args, stdin=stdin)

    def admit():
        return run(scripts / "ontology_admission.py", *start)

    def wire(value):
        return (json.dumps(value, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":"), allow_nan=False) + "\n").encode()

    def streams(result, code, stdout=b"", stderr=b""):
        assert (result.returncode, result.stdout, result.stderr) == (code, stdout, stderr)

    before = snapshot(project)
    route = run(plugin / PLUGIN_ENTRY, "resolve", "--project", ".", "--harness", "codex",
                "--requested", "milestone")
    check_exit(route, 0)
    assert route.stdout == b"milestone\n" and build["catalog"].encode() in route.stderr
    assert snapshot(project) == before
    streams(index(*check), 3, build_bytes)
    search = ("search", "--record")
    query = ("welcome", "visitor")
    streams(index(*search, *selectors, *query), 3, stderr=build_bytes)

    invalid = json.loads((answers / "invalid-request.json").read_bytes())
    for flags, expected in [
        (("--workflow", "unknown", "--target", ""), invalid),
        (("--workflow", "milestone"), dict(invalid, workflow="milestone")),
        (("--target", "demo"), dict(invalid, target="demo")),
    ]:
        streams(index("workflow-check", *flags), 2, wire(expected))
        streams(index(*search, *flags, *query), 2, stderr=wire(expected))

    odd = write(project, "two\nlines.py", "value = 1\n")
    warning = run(plugin / PLUGIN_ENTRY, "resolve", "--project", ".", "--harness", "codex",
                  "--requested", "milestone")
    check_exit(warning, 0)
    assert warning.stdout == b"milestone\n" and len(warning.stderr.splitlines()) == 1
    assert br"two\nlines.py" in warning.stderr
    odd.unlink()

    alias = tmp_path / "alias"
    alias.symlink_to(plugin, target_is_directory=True)
    for base in (alias, plugin / "skills/.."):
        held = run(base / "skills/components/scripts/ontology_admission.py", *start)
        check_exit(held, 3)
        assert wire(json.loads(held.stdout)["index"]) == build_bytes
    reader = scripts / "components_index.py"
    reader.rename(tmp_path / reader.name)
    reader.symlink_to(tmp_path / reader.name)
    held = admit()
    check_exit(held, 2)
    assert json.loads(held.stdout)["index"]["cause"] == "missing_reader"
    reader.unlink()
    (tmp_path / reader.name).rename(reader)

    held = admit()
    check_exit(held, 3)
    assert held.stderr == b""
    envelope = json.loads(held.stdout)
    assert envelope["status"] == "pending" and envelope["kind"] == "milestone"
    assert envelope["target"] == "demo" and "ownership" not in envelope
    assert wire(envelope["index"]) == build_bytes
    assert snapshot(project) == before
    assert not (project / ".git/dvt-ontology").exists()

    # A saved milestone binding must hold even a flagless recorded lookup.
    binding = write(project, SETTINGS, json.dumps({
        "version": 1, "workflow": "milestone", "providers": {"codex": "dvtm"},
        "delivery": {"codex": "plugin", "claude": "disabled"},
    }))
    bound = snapshot(project)
    streams(index("search"), 2, stderr=wire(invalid))
    lookup_hold = dict(build, target="search", recovery=build["recovery"].replace("demo", "search"))
    streams(index(*search, *query), 3, stderr=wire(lookup_hold))
    assert snapshot(project) == bound
    binding.unlink()

    def dispatch(reply):
        # The scripted author consumes only the current request for this exact start.
        if (reply.get("status"), reply.get("kind"), reply.get("target")) != (
                "pending", "milestone", "demo"):
            return False
        if wire(reply.get("index")) != build_bytes:
            return False
        current = index(*check)
        if (current.returncode, current.stdout, current.stderr) != (3, build_bytes, b""):
            return False
        check_exit(index("write"), 0)
        with catalog.open("ab") as stream:
            stream.write((inputs / "entry.md").read_bytes())
        check_exit(index("write"), 0)
        return True

    for refusal in ({}, {"status": "error"}, dict(envelope, index=None),
                    dict(envelope, target="other"), dict(envelope, index=dict(build, target="other")),
                    dict(envelope, index=dict(build, action="Blocked"))):
        assert not dispatch(refusal)
    assert snapshot(project) == before
    assert dispatch(envelope)
    assert "### host.greeting" in (docs / "graph.md").read_text().splitlines()
    assert "| `greet(name)` | function | 1 |" in (docs / "modules/_root.md").read_text()
    check_exit(index("--no-cache", "--check", "--strict"), 0)

    generated = snapshot(project)
    assert not dispatch(envelope)  # The original Build became stale after generation.
    missing = index(*check)
    check_exit(missing, 3)
    update = json.loads(missing.stdout)
    assert (update["action"], update["cause"], update["target"]) == ("Update", "missing_proof", "demo")
    streams(missing, 3, wire(update))
    streams(index(*search, *selectors, *query), 3, stderr=wire(update))
    held = admit()
    check_exit(held, 3)
    assert json.loads(held.stdout)["index"] == update
    assert snapshot(project) == generated and not proof.exists()

    queries = (inputs / "queries.json").read_bytes()
    ready = wire(dict(build, action="Ready", cause="verified", recovery=""))
    streams(index(*check, "--verify-stdin", stdin=queries), 0, ready)
    inventory = json.loads((answers / "greeting-inventory.json").read_bytes())
    inventory["files"] = [[path, hashlib.sha256((project / path).read_bytes()).hexdigest()]
                          for path, _ in inventory["files"]]
    expected = json.loads((answers / "greeting-verification.json").read_bytes())
    expected["inventory_sha256"] = hashlib.sha256(wire(inventory)).hexdigest()
    assert proof.read_bytes() == wire(expected)
    admitted = admit()
    check_exit(admitted, 0)
    result = json.loads(admitted.stdout)
    assert (result["target"], result["status"], result["ownership"]) == ("demo", "admitted", "skipped")

    positive = index("--no-cache", "search", *selectors, *query)
    check_exit(positive, 0)
    hits = [line for line in positive.stdout.splitlines() if line.startswith(b"component ")]
    assert hits and hits[0].startswith(b"component host.greeting:")
    assert b"coverage: 2/2 host modules assigned" in positive.stdout
    negative = index("--no-cache", "search", *selectors, "rotate", "bitmap")
    check_exit(negative, 0)
    assert b"no component matched" in negative.stdout
    assert not any(line.startswith(b"component ") for line in negative.stdout.splitlines())

    def index_files():
        return {p: (p.stat().st_ino, p.stat().st_mtime_ns, p.read_bytes())
                for p in docs.rglob("*") if p.is_file()}

    verified = index_files()
    streams(index(*check, "--verify-stdin", stdin=queries), 0, ready)
    streams(index(*check), 0, ready)
    check_exit(admit(), 0)
    streams(index("--no-cache", "search", *selectors, *query), 0, positive.stdout, positive.stderr)
    assert index_files() == verified


def test_required_index_lifecycle(tmp_path, project):
    from test_ontology_admission import verify_entry_fixture

    scripts = paired_plugin(tmp_path, "dvtm") / "skills/components/scripts"
    reader = scripts / "components_index.py"
    settings = write(project, ".devtools/components_index.settings.json", json.dumps(
        dict(package_dir="host", docs_dir="map", extra_source_dirs=["tools"], count_extra_dirs=True)))
    check = ("workflow-check", "--workflow", "phase", "--target", "01")

    def inspect(code):
        result = invoke(reader, project, *check)
        check_exit(result, code)
        return json.loads(result.stdout)["action"]

    verify_entry_fixture(project, scripts)
    assert inspect(0) == "Ready"
    name = write(project, "host/greet.py", 'def greet(): return "hello"\n')
    assert inspect(3) == "Build"
    catalog = project / "map/COMPONENTS.md"
    entry = (ROOT / ".planning/milestones/required-component-index/notes/phase-1-corpus/inputs/entry.md").read_text()
    catalog.write_text(catalog.read_text() + entry.replace("host/__init__.py, host/greet.py", "host/, tools/"))
    (project / "tools").mkdir()
    subprocess.run(["git", "add", "host"], cwd=project, check=True)
    for mutation in (lambda: write(project, "host/polite.py", "formal = True\n"),
                     lambda: name.write_text('def greet(): return "hi"\n'),
                     lambda: name.write_text('def greet(): return "hey"\n'),
                     lambda: name.rename(project / "tools/message.py"),
                     lambda: (project / "tools/message.py").unlink()):
        verify_entry_fixture(project, scripts, component="host.greeting", positive="welcome visitor")
        before = snapshot(project)
        assert inspect(0) == "Ready" and snapshot(project) == before
        mutation()
        assert inspect(3) == "Update"
    verify_entry_fixture(project, scripts, component="host.greeting", positive="welcome visitor")
    assert inspect(0) == "Ready" and "host/, tools/" in catalog.read_text()
    assert json.loads(settings.read_text())["docs_dir"] == "map"


@pytest.mark.parametrize("workflow", PLUGINS)
@pytest.mark.parametrize("claude", ("plugin", "sync"))
def test_skill_observer(project, install, workflow, claude):
    """T7: one observer per event, a byte-stable reapply, and a tampered companion writes nothing."""
    args, locators = install(workflow, "disabled", claude)
    write(project, ".claude/skills/own-skill/SKILL.md", "---\nname: own-skill\n---\n")
    before = snapshot(project)
    check_exit(setup(project, "preview", *args), 0)
    assert snapshot(project) == before
    check_exit(setup(project, "apply", *args), 0)
    companion = project / COMPANION
    digest = hashlib.sha256(companion.read_bytes()).hexdigest()
    hooks = json.loads((project / ".claude/settings.json").read_text())["hooks"]
    for event in ("PostToolUse", "Stop"):
        owned = [handler["command"] for group in hooks[event] for handler in group["hooks"]
                 if COMPANION in handler["command"]]
        assert len(owned) == 1 and owned[0].endswith(f" claude --observe {digest}"), owned
    skills = json.loads((project / SKILLS).read_text())
    assert skills["version"] == 1 and "workflow-routing" in skills["skills"]
    assert "own-skill" not in skills["skills"]
    current = json.loads((project / ".devtools/workflow-routing/hooks.json").read_text())["current"]
    assert current["skills_sha256"] == hashlib.sha256((project / SKILLS).read_bytes()).hexdigest()
    applied = snapshot(project)
    check_exit(setup(project, "apply", *args), 0)
    assert snapshot(project) == applied

    companion.write_bytes(companion.read_bytes() + b"# tampered\n")
    common = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=project,
                            capture_output=True, text=True, check=True).stdout.strip()
    for event in ("PostToolUse", "Stop"):
        for group in hooks[event]:
            for handler in group["hooks"]:
                if COMPANION in handler["command"]:
                    result = subprocess.run(handler["command"], shell=True, cwd=project, capture_output=True,
                                            text=True, timeout=5, input=json.dumps({
                                                "cwd": str(project), "hook_event_name": event, "session_id": "s",
                                                "tool_name": "Read", "tool_input": {}, "tool_response": {}}))
                    check_exit(result, 0)
    assert not (Path(common) / "dev-tools/routing").exists()
    doctor = setup(project, "doctor", *locators)
    assert doctor.returncode != 0
    assert "prompt.py" in doctor.stdout + doctor.stderr


@pytest.mark.parametrize("claude", ("plugin", "sync"))
def test_skill_observer_refuses_an_unnamed_skill(project, install, claude):
    """R8: a delivered skill whose name breaks the tool-name characters stops setup; nothing is written."""
    args, locators = install("milestone", "disabled", claude)
    bad = "bad name"
    if claude == "plugin":
        write(Path(locators[1]), f"skills/{bad}/SKILL.md", "---\nname: bad\n---\n")
    else:
        receipt = project / ".devtools-receipt.json"
        data = json.loads(receipt.read_text())
        data["files"][f".claude/skills/{bad}/SKILL.md"] = {"origin": "skills/workflow-routing/SKILL.md"}
        receipt.write_text(json.dumps(data))
    before = snapshot(project)
    result = setup(project, "apply", *args)
    assert result.returncode != 0
    assert f"invalid skill name: {bad!r}" in result.stdout + result.stderr
    assert snapshot(project) == before


@pytest.mark.parametrize("workflow", PLUGINS)
@pytest.mark.parametrize("codex", ("plugin", "sync"))
def test_codex_observer(project, install, workflow, codex):
    """T9: Codex observer registers and doctors in both plugins and sync; tampering is reported."""
    args, locators = install(workflow, codex, "disabled")
    write(project, ".agents/skills/own-skill/SKILL.md", "---\nname: own-skill\n---\n")
    before = snapshot(project)
    check_exit(setup(project, "preview", *args), 0)
    assert snapshot(project) == before
    check_exit(setup(project, "apply", *args), 0)
    companion = project / COMPANION
    digest = hashlib.sha256(companion.read_bytes()).hexdigest()
    hooks_path = project / ".codex/hooks.json"
    hooks = json.loads(hooks_path.read_text())["hooks"]
    for event in ("PostToolUse", "Stop"):
        owned = [handler["command"] for group in hooks[event] for handler in group["hooks"]
                 if COMPANION in handler["command"]]
        assert len(owned) == 1 and owned[0].endswith(f" codex --observe {digest}"), owned
    skills = json.loads((project / SKILLS).read_text())
    assert skills["version"] == 1 and "workflow-routing" in skills["skills"]
    assert "own-skill" not in skills["skills"]
    current = json.loads((project / HOOK_RECEIPT).read_text())["current"]
    assert current["skills_sha256"] == hashlib.sha256((project / SKILLS).read_bytes()).hexdigest()
    assert set(current["observers"]["codex"]) == {"PostToolUse", "Stop"}
    entry = None if codex == "plugin" else project / ".agents/skills/workflow-routing/scripts/setup.py"
    applied = snapshot(project)
    doctor_ok = setup(project, "doctor", *locators, entry=entry)
    check_exit(doctor_ok, 0)
    assert "UserPromptSubmit and PostToolUse/Stop observer configured" in doctor_ok.stdout
    assert "and PostToolUse and" not in doctor_ok.stdout  # pr-243-r2 F9: "and" once per status line
    check_exit(setup(project, "apply", *args), 0)
    assert snapshot(project) == applied

    saved_hooks = hooks_path.read_bytes()
    tampered = json.loads(saved_hooks)
    tampered["hooks"]["PostToolUse"][0]["hooks"][0]["timeout"] = 99
    hooks_path.write_text(json.dumps(tampered, indent=2) + "\n")
    doctor_bad = setup(project, "doctor", *locators, entry=entry)
    assert doctor_bad.returncode != 0
    assert "PostToolUse observer" in doctor_bad.stdout + doctor_bad.stderr
    hooks_path.write_bytes(saved_hooks)

    tampered = json.loads(saved_hooks)
    del tampered["hooks"]["Stop"]
    hooks_path.write_text(json.dumps(tampered, indent=2) + "\n")
    doctor_missing = setup(project, "doctor", *locators, entry=entry)
    assert doctor_missing.returncode != 0
    assert "Stop observer" in doctor_missing.stdout + doctor_missing.stderr
    hooks_path.write_bytes(saved_hooks)

    companion.write_bytes(companion.read_bytes() + b"# tampered\n")
    common = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=project,
                            capture_output=True, text=True, check=True).stdout.strip()
    for event in ("PostToolUse", "Stop"):
        for group in hooks[event]:
            for handler in group["hooks"]:
                if COMPANION in handler["command"]:
                    result = subprocess.run(handler["command"], shell=True, cwd=project, capture_output=True,
                                            text=True, timeout=5, input=json.dumps({
                                                "cwd": str(project), "hook_event_name": event, "session_id": "s",
                                                "tool_name": "Bash", "tool_input": {"command": "ls"},
                                                "tool_response": ""}))
                    check_exit(result, 0)
    assert not (Path(common) / "dev-tools/routing").exists()
    doctor_drift = setup(project, "doctor", *locators, entry=entry)
    assert doctor_drift.returncode != 0
    assert "prompt.py" in doctor_drift.stdout + doctor_drift.stderr


@pytest.mark.parametrize("harness", DESTINATIONS)
def test_delivered_and_installed_copies_verify_the_routing_companion(tmp_path, project, monkeypatch, harness):
    """Issue 240: the commit-checks copy and the installed plugin must agree on the routed prompt hook."""
    plugin = paired_plugin(tmp_path, "dvtp")
    client_settings(project, harness, dvtp=True)
    roots = (f"--{harness}-plugin-root", plugin)
    check_exit(installed_setup(project, plugin, "apply", "--workflow", "phase", f"--{harness}", "plugin", *roots), 0)
    unit = project / ".devtools/commit-checks"
    runpy.run_path(str(plugin / "skills/commit-checks/scripts/install.py"))["deliver"](unit, "plugin")
    monkeypatch.chdir(project)
    verdicts = {}
    for copy in (plugin, unit / "plugin"):
        index = runpy.run_path(str(copy / "skills/components/scripts/components_index.py"))
        assert index["PLUGIN"] == copy
        workflow, routing = index["workflow_route"](project.resolve(), None)
        assert workflow == "phase"
        verdicts[copy] = index["verified_routing_companion"](project.resolve(), routing, *index["sync_sources"](project))
    assert verdicts == {plugin: True, unit / "plugin": True}
    # The delivered companion source is the bound one: a changed copy no longer verifies.
    delivered = unit / "plugin/skills/workflow-routing/scripts/prompt.py"
    delivered.write_bytes(delivered.read_bytes() + b"# changed\n")
    index = runpy.run_path(str(unit / "plugin/skills/components/scripts/components_index.py"))
    _, routing = index["workflow_route"](project.resolve(), None)
    assert index["verified_routing_companion"](project.resolve(), routing, *index["sync_sources"](project)) is False
