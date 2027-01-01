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
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from test_ontology_admission import install_empty_policy, sync_fixture, verify_entry_fixture
from test_release_plugins import (
    BUILDER, COPIED, EXTRA, GUARDED, INVENTORY, MANIFEST, MIGRATION, NOTES, ORIGINAL, PHASE, READER, RELEASE, SIDES,
    commit, comparator, drop_export, frozen_exports, frozen_inventory, git, guarded_file, install_checker,
    output_state, paired_addition, provision_comparator,
)

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_plugins", ROOT / "devtools/build_plugins.py")
build_plugins = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build_plugins)
PLUGINS = sorted(build_plugins.PLUGINS)


def test_claude_scope_rules_match_standalone_reader(monkeypatch):
    monkeypatch.chdir(ROOT)
    monkeypatch.syspath_prepend(str(ROOT / "plugins/dvtm/skills/components/scripts"))
    expected = build_plugins.claude_scope_tables()
    for root in (ROOT, *(ROOT / "plugins" / name for name in PLUGINS)):
        reader = runpy.run_path(str(root / "skills/coders/scripts/usage_accounting.py"))
        assert {name: reader[name] for name in expected} == expected


@pytest.fixture
def claude_build(tmp_path):
    for folder in ("skills", "devtools", "agents", ".devtools/gnd-decisions", ".devtools/automatic-usage"):
        shutil.copytree(ROOT / folder, tmp_path / folder, symlinks=True)
    builder = tmp_path / "devtools/build_plugins.py"
    reader = tmp_path / "skills/coders/scripts/usage_accounting.py"
    assert run(tmp_path, builder).returncode == 0
    return builder, reader


def test_clean_claude_build_checks_without_gnd(tmp_path, claude_build, monkeypatch):
    builder, reader = claude_build
    tools = tmp_path / "bin"
    tools.mkdir()
    (tools / "git").symlink_to(shutil.which("git"))
    monkeypatch.setenv("PATH", str(tools))
    monkeypatch.delenv("GND_COMMAND", raising=False)
    assert shutil.which("gnd") is None
    clean = run(tmp_path, builder, "--check")
    assert clean.returncode == 0, clean.stderr
    original = reader.read_bytes()
    rule = tmp_path / ".devtools/gnd-decisions/claude_file_scope.json"
    model = json.loads(rule.read_text())
    clause = model["rule"]["consequent"]
    clause["absence"] = clause.pop("atom")
    rule.write_text(json.dumps(model))
    stale = run(tmp_path, builder, "--check")
    assert stale.returncode != 0 and "gnd" in stale.stderr.lower()
    assert reader.read_bytes() == original


def test_claude_build_tracks_evaluator(tmp_path, claude_build):
    builder, reader = claude_build
    original = reader.read_bytes()
    evaluator = tmp_path / "skills/components/scripts/rules_check.py"
    with evaluator.open("a") as stream:
        stream.write("\noriginal = decide\ndef decide(name, **inputs):\n"
                     "    return not original(name, **inputs)\n")
    stale = run(tmp_path, builder, "--check")
    assert stale.returncode == 1 and "stale: skills/coders/scripts/usage_accounting.py" in stale.stdout
    assert reader.read_bytes() == original
    assert run(tmp_path, builder).returncode == 0
    assert reader.read_bytes() != original
    assert run(tmp_path, builder, "--check").returncode == 0
    for root in [tmp_path, *(tmp_path / "plugins" / p for p in PLUGINS)]:
        copy = root / reader.relative_to(tmp_path)
        assert copy.read_bytes() == reader.read_bytes()
        tables = runpy.run_path(str(copy))
        for guard in ("CLAUDE_FILE_SCOPE", "CLAUDE_IMPORT_DIAGNOSTICS"):
            assert tables[guard] == {False: True, True: False}


def test_build_detects_claude_rule_and_table_drift(tmp_path, claude_build):
    builder, reader = claude_build
    original = reader.read_bytes()
    for name in ("claude_file_scope", "claude_import_diagnostics"):
        rule = tmp_path / ".devtools/gnd-decisions" / (name + ".json")
        saved = rule.read_bytes()
        model = json.loads(saved)
        clause = model["rule"]["consequent"]
        clause["absence"] = clause.pop("atom")
        rule.write_text(json.dumps(model))
        stale = run(tmp_path, builder, "--check")
        assert stale.returncode == 1 and reader.read_bytes() == original
        assert run(tmp_path, builder).returncode == 0
        for root in [tmp_path, *(tmp_path / "plugins" / p for p in PLUGINS)]:
            table = runpy.run_path(str(root / reader.relative_to(tmp_path)))[name.upper()]
            assert table == {False: True, True: False}
        assert run(tmp_path, builder, "--check").returncode == 0
        rule.write_bytes(saved)
        assert run(tmp_path, builder).returncode == 0
        assert reader.read_bytes() == original

    reader.write_bytes(original.replace(b"CLAUDE_FILE_SCOPE = {False: False", b"CLAUDE_FILE_SCOPE = {False: True"))
    for side in PLUGINS:
        shutil.copyfile(reader, tmp_path / "plugins" / side / reader.relative_to(tmp_path))
    assert run(tmp_path, builder, "--check").returncode == 1
    assert run(tmp_path, builder).returncode == 0
    assert reader.read_bytes() == original


DECISIONS = Path("skills/coders/references/gnd-decisions.json")


def tree(root):
    return {str(p.relative_to(root)): p.read_bytes() for p in root.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts}


def without_gnd(monkeypatch, folder):
    folder.mkdir()
    (folder / "git").symlink_to(shutil.which("git"))
    monkeypatch.setenv("PATH", str(folder))
    assert shutil.which("gnd") is None


def reader_answers(script, base):
    """Run one installed reader on literal transcripts. The answers below are written by hand."""
    here, other = base / "here", base / "other"
    for folder in (here, other):
        folder.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "init", "-q", str(folder)], check=True)
    when = "2026-12-06T12:00:00Z"

    def row(cwd, tokens, session="parent"):
        return json.dumps({"timestamp": when, "type": "assistant", "cwd": str(cwd), "version": "2.1.353",
                           "sessionId": session, "promptId": "shared", "requestId": "request-%d" % tokens,
                           "message": {"id": "message-%d" % tokens, "model": "claude-opus-5-5",
                                       "usage": {"input_tokens": tokens, "output_tokens": 3}}})

    module = runpy.run_path(str(script))
    trace = base / "trace.jsonl"

    def read(*lines, **options):
        trace.write_text("".join(line + "\n" for line in lines))
        issues = module["Counter"]()
        found = module["read_file"]("claude", trace, {here.resolve()}, {}, module["date"](2026, 12, 6),
                                    module["date"](2026, 12, 7), issues, **options)[1]
        return [item["tokens"]["fresh_input"] for item in found], issues["malformed_rows"], issues["unconfirmed_child"]

    return {"shared": read(row(other, 900), row(here, 40)),
            "delegated": read(row(other, 900, "child"), row(here, 40, "child"), native_session="child"),
            "foreign malformed": read(row(other, 900), "{broken", project_import=True),
            "project malformed": read(row(here, 40), "{broken", project_import=True)}


READER_ANSWERS = {"shared": ([40], 0, 0), "delegated": ([], 0, 1),
                  "foreign malformed": ([], 0, 0), "project malformed": ([40], 1, 0)}


def test_decision_manifest_parity(tmp_path, claude_build, monkeypatch):
    builder, reader = claude_build
    manifest = tmp_path / DECISIONS
    built = tree(tmp_path)
    record = json.loads(manifest.read_bytes())
    assert record["revision"] == json.loads((tmp_path / "devtools/toolchain.json").read_bytes())["gnd-revision"]
    assert {name: row["results"] for name, row in record["decisions"].items()} == {
        "claude_file_scope": {"false": False, "true": True},
        "claude_import_diagnostics": {"false": False, "true": True}}
    for side in PLUGINS:
        assert not (tmp_path / "plugins" / side / DECISIONS).exists(), "a build input is not packaged"
        assert record["sha256"] in (tmp_path / "plugins" / side / reader.relative_to(tmp_path)).read_text()

    # A repeated build and a regeneration from an empty file give the same bytes. A missing one is refused.
    assert run(tmp_path, builder).returncode == 0 and tree(tmp_path) == built
    manifest.unlink()
    refused = run(tmp_path, builder)
    assert refused.returncode == 1 and "Restore it from Git" in refused.stderr
    assert tree(tmp_path) == {name: data for name, data in built.items() if name != str(DECISIONS)}
    manifest.write_bytes(b"")
    assert run(tmp_path, builder).returncode == 0 and tree(tmp_path) == built

    # Installed readers against literal answers, then a reader that ignores its table.
    for side in PLUGINS:
        installed_reader = tmp_path / "plugins" / side / reader.relative_to(tmp_path)
        assert reader_answers(installed_reader, tmp_path / "answers" / side) == READER_ANSWERS
        broken = tmp_path / "answers" / side / "usage_accounting.py"
        for table, ignored in (("CLAUDE_FILE_SCOPE[native_session is not None]", {"shared", "foreign malformed"}),
                               ("CLAUDE_IMPORT_DIAGNOSTICS[project_file]", {"foreign malformed"})):
            text = installed_reader.read_text()
            assert text.count(table) == 1
            broken.write_text(text.replace(table, "True"))
            wrong = reader_answers(broken, tmp_path / "answers" / side)
            assert {name for name in wrong if wrong[name] != READER_ANSWERS[name]} == ignored
    shutil.rmtree(tmp_path / "answers")

    # A pin the installed GND does not match, and a GND whose revision cannot be known.
    declaration = tmp_path / "devtools/toolchain.json"
    saved = declaration.read_bytes()
    declaration.write_text(saved.decode().replace(record["revision"], "a" * 40))
    before = tree(tmp_path)
    for args in ((), ("--check",)):
        refused = run(tmp_path, builder, *args)
        assert refused.returncode == 1 and "GND revision" in refused.stderr, refused.stderr
        assert "a" * 40 in refused.stderr and record["revision"] in refused.stderr
        assert tree(tmp_path) == before
    declaration.write_bytes(saved)
    path = os.environ["PATH"]
    unknown = tmp_path.parent / (tmp_path.name + "-unknown")
    unknown.mkdir()
    (unknown / "gnd").write_text("#!/bin/sh\nexec %s \"$@\"\n" % shlex.quote(shutil.which("gnd")))
    (unknown / "gnd").chmod(0o755)
    evaluator = tmp_path / "skills/components/scripts/rules_check.py"
    source = evaluator.read_bytes()
    evaluator.write_bytes(source + b"# changed\n")
    before = tree(tmp_path)
    monkeypatch.setenv("PATH", "%s%s%s" % (unknown, os.pathsep, path))
    for args in ((), ("--check",)):
        refused = run(tmp_path, builder, *args)
        assert refused.returncode == 1 and "GND revision" in refused.stderr and tree(tmp_path) == before
    evaluator.write_bytes(source)

    # A valid manifest never starts GND, even one that is present and would fail.
    called = unknown / "called"
    (unknown / "gnd").write_text("#!/bin/sh\n: > %s\nexit 9\n" % shlex.quote(str(called)))
    assert run(tmp_path, builder).returncode == 0 and run(tmp_path, builder, "--check").returncode == 0
    assert tree(tmp_path) == built and not called.exists()

    # Without GND a valid manifest builds, in the checkout and in a source-only export.
    without_gnd(monkeypatch, tmp_path.parent / (tmp_path.name + "-bin"))
    assert run(tmp_path, builder).returncode == 0 and tree(tmp_path) == built
    export = tmp_path.parent / (tmp_path.name + "-export")
    shutil.copytree(tmp_path, export, ignore=shutil.ignore_patterns(".devtools", "__pycache__"))
    offline = export / builder.relative_to(tmp_path)
    clean = tree(export)
    assert run(export, offline, "--check").returncode == 0
    copies = [export / reader.relative_to(tmp_path),
              *(export / "plugins" / side / reader.relative_to(tmp_path) for side in PLUGINS)]
    for copy in copies:
        text = copy.read_text()
        assert text.count("CLAUDE_FILE_SCOPE = {False: False") == 1
        copy.write_text(text.replace("CLAUDE_FILE_SCOPE = {False: False", "CLAUDE_FILE_SCOPE = {False: True"))
    edited = run(export, offline, "--check")
    assert edited.returncode == 1 and "stale: skills/coders/scripts/usage_accounting.py" in edited.stdout
    assert run(export, offline).returncode == 0 and tree(export) == clean
    (export / DECISIONS).write_bytes(b"")
    before = tree(export)
    for args in ((), ("--check",)):
        refused = run(export, offline, *args)
        assert refused.returncode == 1 and "source-only" in refused.stderr and tree(export) == before


def test_decision_manifest_controls(tmp_path, claude_build, monkeypatch):
    builder, _ = claude_build
    model = json.loads((ROOT / ".planning/milestones/reliable-delivery/notes/phase-3-model/model.orm.yaml").read_bytes())
    operation, = model["operations"]
    assert operation["id"] == "decision_manifest_valid"
    required = {group["id"]: {atom["bind"]["signal"]: atom["bind"]["reading"] for atom in group["require"]}
                for group in operation["preconditions"]}
    spec = importlib.util.spec_from_file_location("manifest_builder", builder)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.MANIFEST_RULE == required
    without_gnd(monkeypatch, tmp_path.parent / (tmp_path.name + "-bin"))
    manifest = tmp_path / DECISIONS
    original = manifest.read_bytes()

    def signed(change):
        record = json.loads(original)
        change(record)
        record["sha256"] = module.fingerprint({k: v for k, v in record.items() if k != "sha256"})
        return json.dumps(record).encode()

    first = "claude_file_scope"
    damaged = {
        "format": signed(lambda r: r.update(version=2)),
        "results": signed(lambda r: r["decisions"][first]["results"].pop("true")),
        "digest": original.replace(b'"false": false', b'"false": true', 1),
        "model": signed(lambda r: r["decisions"][first].update(model="0" * 64)),
        "evaluator": signed(lambda r: r.update(evaluator="0" * 64)),
        "revision": signed(lambda r: r.update(revision="b" * 40)),
    }
    assert set(damaged) == {fact for group in required.values() for fact in group}
    accepted = module.build()
    for fact, data in damaged.items():
        assert data != original
        manifest.write_bytes(data)
        with pytest.raises(SystemExit, match=r"\(%s\)" % fact):
            module.build()
        # Bypass only this requirement: the same bytes are now admitted.
        group = next(name for name in required if fact in required[name])
        relaxed = {**required, group: {k: v for k, v in required[group].items() if k != fact}}
        with monkeypatch.context() as patch:
            patch.setattr(module, "MANIFEST_RULE", relaxed)
            if fact == "results":  # Admitted, although an incomplete table cannot be rendered.
                checksum = json.loads(original)["evaluator"]
                assert module.manifest_problem(data, models=module.decision_models(), evaluator=checksum,
                                               revision=json.loads(original)["revision"]) == ""
            else:
                module.build()
    row = lambda **change: signed(lambda r: r["decisions"][first].update(change))
    for fact, data in (("format", signed(lambda r: r.update(version=True))),
                       ("format", signed(lambda r: r.update(extra=1))),
                       ("results", row(results={"false": 0, "true": 1})),
                       ("results", row(table="CLAUDE_IMPORT_DIAGNOSTICS")),
                       *(("results", row(model=value)) for value in (None, "", 123, False, {}, "0" * 63, "A" * 64))):
        manifest.write_bytes(data)
        with pytest.raises(SystemExit, match=r"damaged \(%s\)" % fact):
            module.build()
    for junk in (b"", b"[]", b"{", b'{"version": 1, "version": 1}', b"\xff"):
        manifest.write_bytes(junk)
        with pytest.raises(SystemExit, match="damaged"):
            module.build()
    manifest.write_bytes(original)
    changed = {**required, "current": {**required["current"], "model": "different"}}
    with monkeypatch.context() as patch:
        patch.setattr(module, "MANIFEST_RULE", changed)
        with pytest.raises(SystemExit, match=r"\(model\)"):
            module.build()
    assert module.build() == accepted

    # Irregular inputs are refused. None is read as a source-only export.
    policy, model_file = tmp_path / ".devtools", tmp_path / ".devtools/gnd-decisions" / (first + ".json")
    away = tmp_path.parent / (tmp_path.name + "-away")
    for path, kinds in ((manifest, ("link", "folder")), (model_file, ("missing", "link", "folder", "pipe")),
                        (policy, ("broken link",))):
        for kind in kinds:
            path.rename(away)
            if kind == "link":
                path.symlink_to(away)
            elif kind == "broken link":
                path.symlink_to(tmp_path / "nowhere")
            elif kind == "folder":
                path.mkdir()
            elif kind == "pipe":
                os.mkfifo(path)
            refused = subprocess.run([sys.executable, str(builder), "--check"], cwd=tmp_path, capture_output=True,
                                     text=True, timeout=30)
            assert refused.returncode == 1 and "plugin build:" in refused.stderr, (path, kind, refused.stderr)
            assert "Traceback" not in refused.stderr
            path.rmdir() if kind == "folder" else path.unlink(missing_ok=True)
            away.rename(path)
    assert module.build() == accepted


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


@pytest.mark.parametrize("plugin", PLUGINS)
def test_issue_closure_instructions(installed, plugin):
    release, _ = installed(plugin)
    skills = release / "skills"
    guide = (skills / "handle-issue/SKILL.md").read_text()
    section = guide.split("## Close completed issues", 1)[1].split("\n## ", 1)[0]
    text = " ".join(section.split())
    assert "Closes #<N>" in text and "default branch" in text
    assert "Refs #<N>" in text and "partial" in text
    assert "explicit approval for each issue" in text
    assert "gh pr view <PR> --json baseRefName,closingIssuesReferences" in text
    assert "gh issue view <N> --json state,stateReason" in text
    assert "gh issue close <N> --reason completed" in text
    assert "reopened" in text
    for name in ("process-milestone", "process-milestone-phase", "process-roadmap", "process-roadmap-phase"):
        body = (skills / name / "SKILL.md").read_text()
        assert "handle-issue" in body and "Close completed issues" in body


@pytest.mark.parametrize("plugin", PLUGINS)
def test_governed_instructions(installed, plugin):
    release, project = installed(plugin)
    unit = release / "skills/commit-checks"
    section = (unit / "SKILL.md").read_text().split("## Governed completion")[1]
    for word in ("DVT_CURRENT_TURN", "DVT_GOVERNANCE_RELEASE", "procedural-phase/1",
                 "governed-completion/1", "--usage-stdin", "NN-DVT-COMPLETION.json"):
        assert word in section
    for name in ("process-milestone-phase", "process-roadmap-phase", "dev-takeover", "coders"):
        assert "governed.py enter" in (release / f"skills/{name}/SKILL.md").read_text()
    runner = unit / "scripts/governed.py"
    assert runner.read_bytes() == (ROOT / "skills/commit-checks/scripts/governed.py").read_bytes()
    done = run(project, runner, "--help")
    assert done.returncode == 0 and "enter,confirm,attest,verify,pr" in done.stdout
    assert "governed.py" in (unit / "references/components-check.yml").read_text()


@pytest.mark.parametrize("plugin", PLUGINS)
def test_choice_instructions_and_feature_inventory(installed, plugin):
    from test_feature_choices import COMMAND, FEATURES, INVENTORY as FEATURES_FILE, UPGRADE

    release, project = installed(plugin)
    skill = Path("skills/commit-checks/SKILL.md")
    text = (release / skill).read_text().split("## Reconcile feature choices\n")[1].split("## Reachability")[0]
    assert text in (ROOT / skill).read_text()
    examples = [shlex.split(line) for line in text.splitlines() if "/bin/dvt-python" in line]
    assert len(examples) == 4
    for argv, prefix, script, mode in zip(examples, ("${CLAUDE_PLUGIN_ROOT}", "RELEASE", "RELEASE", "RELEASE"),
                                          (COMMAND, COMMAND, COMMAND, UPGRADE),
                                          ("preview", "preview", "apply", "inspect"), strict=True):
        assert argv[:5] == [prefix + "/bin/dvt-python", "-I", "-B", prefix + "/" + str(script), mode]
        assert argv[5:8] == ["--project", ".", "--workflow"] and "--target" in argv
        if script == COMMAND:
            assert argv[argv.index("--release-root") + 1] == prefix
            assert argv[argv.index("--client") + 1] == ("claude" if prefix.startswith("$") else "codex")
    assert examples[2][-4:] == ["--proposal", "proposal.json", "--approve", "REVIEWED_SHA256"]
    assert examples[3][-5:] == ["--codex-root", "RELEASE", "--claude-root", "SOURCE", "--json"]
    assert "preview_sha256" in text and "unverified" in text and "owner approves" in text
    for phrase in ("canonical paths", "/private/tmp", "requirement 1", "integration target",
                   "workflow-routing", "committed", "--allow-missing-hook DEC-002"):
        assert phrase in text
    assert (release / FEATURES_FILE).read_bytes() == (ROOT / FEATURES_FILE).read_bytes()
    inventory = json.loads((release / FEATURES_FILE).read_bytes())
    assert inventory["version"] == 1 and tuple(inventory["features"]) == FEATURES
    assert inventory["features"]["capture"]["workflows"]["milestone"] == "required"
    assert set(inventory["features"]["comparison"]["workflows"].values()) == {"optional"}
    assert 'id="feature-choices"' in (ROOT / "docs/adopt.html").read_text()
    assert 'href="adopt.html#feature-choices"' in (ROOT / "docs/ontology.html").read_text()
    help_text = run(project, release / COMMAND, "--help")
    assert help_text.returncode == 0 and "--approve" in help_text.stdout and "--proposal" in help_text.stdout


@pytest.mark.parametrize("plugin", PLUGINS)
def test_audit_instructions(installed, plugin):
    release, project = installed(plugin)
    skill = Path("skills/commit-checks/SKILL.md")
    section = (release / skill).read_text().split("## Audit selected checkouts\n")[1].split("## Check the GND pin")[0]
    assert section in (ROOT / skill).read_text()
    runner = "skills/commit-checks/scripts/audit.py"
    examples = [shlex.split(line) for line in section.splitlines() if runner in line]
    assert len(examples) == 3
    for argv, prefix in zip(examples, ("${CLAUDE_PLUGIN_ROOT}", "RELEASE", "RELEASE"), strict=True):
        assert argv[:4] == [prefix + "/bin/dvt-python", "-I", "-B", prefix + "/" + runner]
    assert examples[0][4:] == ["--root", ".", "--harness", "claude", "--target", "HEAD"]
    assert examples[1][4:] == ["--root", ".", "--harness", "codex", "--target", "origin/main", "--public"]
    assert examples[2][4:] == ["--roster", "/private/roster.json", "--target", "HEAD",
                               "--inspector", "/trusted/package", "--public"]
    assert "doctor_exit" in section and "unassessed" in section and "bypass_possible" in section
    assert "Reasoning tokens are part of `output`" in section
    assert "`pull_request` trigger" in section and "cannot establish execution" in section
    assert "only tracked Python modules" in section
    assert runner in (ROOT / "docs/adopt.html").read_text()
    assert 'href="adopt.html#consumer-audit"' in (ROOT / "docs/token-accounting.html").read_text()
    done = run(project, release / runner, "--help")
    assert done.returncode == 0 and "--public" in done.stdout and "--roster" in done.stdout


@pytest.mark.parametrize("plugin", PLUGINS)
def test_roadmap_preview_invocations(installed, plugin):
    release, project = installed(plugin)
    subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                    "commit", "--allow-empty", "-qm", "Established project"], cwd=project, check=True)
    skill = release / "skills/process-roadmap"
    instructions = (skill / "SKILL.md").read_text()
    assert f"/{plugin}:process-roadmap NAME [preview]" in instructions
    assert "](references/preview.md)" in instructions and "](examples/derivation-backends.json)" in instructions
    assert f"/{plugin}:process-roadmap NAME run workers=N" in instructions
    assert "](references/dispatch.md)" in instructions
    assert "advance_worker" in (skill / "references/dispatch.md").read_text()
    preview = (skill / "references/preview.md").read_text()
    assert "](../examples/derivation-backends.json)" in preview
    sync = preview.split("For sync, map", 1)[1].split("Read committed", 1)[0]
    assert "`phase_tool.settings.json` in the synced `process-phase/scripts/`" in sync
    assert "Python 3.11+" in sync and "CLAUDE_PLUGIN_ROOT" not in sync
    assert shlex.split(sync.split("```sh\n", 1)[1].split("```", 1)[0]) == [
        "python3", "-I", "-B", ".agents/skills/process-roadmap/scripts/roadmap.py",
        "--phases", "17.2,17.3", "status", "--harness", "codex"]
    examples = [shlex.split(line) for line in instructions.splitlines()
                if "roadmap.py" in line and "--select" in line]
    for argv, client, prefix in zip(examples, ("claude", "codex"), ("${CLAUDE_PLUGIN_ROOT}", "RELEASE"), strict=True):
        assert argv == [prefix + "/bin/dvt-python", "-I", "-B", prefix + "/skills/process-roadmap/scripts/roadmap.py",
                        "derivation-backends", "preview", "--select", "rule-backends", "--harness", client]
        # In an established project the manifest is optional until someone requests its preview.
        command = [arg.replace(prefix, str(release)) for arg in argv]
        done = subprocess.run(command, cwd=project, env=dict(os.environ, DVT_PYTHON=sys.executable),
                              capture_output=True, text=True)
        assert (done.returncode, done.stdout, done.stderr) == (2, "", "error missing-manifest\n")
        denied = subprocess.run([*command[:5], "run", "--workers", "1", *command[6:]], cwd=project,
                                env=dict(os.environ, DVT_PYTHON=sys.executable), capture_output=True, text=True)
        assert (denied.returncode, denied.stdout, denied.stderr) == (
            2, "", "error supply a trusted roadmap supervisor\n")

    from test_commit_install import feature_snapshot
    cases = ROOT / ".planning/milestones/parallel-roadmap-phases/notes/phase-1-cases"
    planning = project / ".planning"
    planning.mkdir()
    for name in ("ROADMAP.md", "STATE.md"):
        shutil.copyfile(cases / name, planning / name)
    commit(project, "Numbered phases")
    expected = (cases / "ordinary.txt").read_bytes().replace(b"{HEAD}", git(project, "rev-parse", "HEAD").encode())
    selection = "17.1,17.2,17.3,17.4,17.5,17.6"
    assert f"/{plugin}:process-roadmap phases={selection}" in instructions
    examples = [shlex.split(line) for line in instructions.splitlines()
                if "roadmap.py" in line and "--phases" in line and " preview " in line]
    for argv, client, prefix in zip(examples, ("claude", "codex"), ("${CLAUDE_PLUGIN_ROOT}", "RELEASE"), strict=True):
        assert argv == [prefix + "/bin/dvt-python", "-I", "-B", prefix + "/skills/process-roadmap/scripts/roadmap.py",
                        "--phases", selection, "preview", "--harness", client]
        command = [arg.replace(prefix, str(release)) for arg in argv]
        for saved, provider, error in (("phase", plugin, None), ("milestone", plugin, "workflow-conflict"),
                                       ("phase", next(p for p in PLUGINS if p != plugin), "workflow-conflict")):
            route = dict(version=1, workflow=saved, providers={client: provider},
                         delivery={"claude": "plugin", "codex": "plugin"})
            (project / ".devtools/workflow-routing.json").write_text(json.dumps(route))
            before = feature_snapshot(project)
            done = subprocess.run(command, cwd=project, env=dict(os.environ, DVT_PYTHON=sys.executable),
                                  capture_output=True, timeout=30)
            answer = (2, b"", f"error {error}\n".encode()) if error else (0, expected, b"")
            assert (done.returncode, done.stdout, done.stderr) == answer
            assert feature_snapshot(project) == before


@pytest.mark.parametrize("plugin", PLUGINS)
def test_feature_instructions(installed, plugin):
    release, project = installed(plugin)
    manifest = json.loads((release / MANIFEST).read_bytes())
    assert manifest["name"] == plugin
    assert manifest["version"] == (ROOT / "devtools/PLUGIN_VERSION").read_text().strip()
    skill = Path("skills/commit-checks/SKILL.md")
    body = (release / skill).read_text()
    assert f"Installed from the `{plugin}` plugin" in body
    section = body.split("## Diagnose one checkout\n")[1].split("## Check the GND pin")[0]
    assert section in (ROOT / skill).read_text()
    assert "resolved absolute installation directory" in section and "SYNC=.devtools" in section
    assert "--inspect-local" in section and "--delivery-root DIR" in section and "unverified" in section
    commands = [line for line in section.splitlines() if " --doctor --features " in line]
    guide = (ROOT / "docs/adopt.html").read_text()
    coders = (ROOT / "docs/coders.html").read_text()
    assert 'href="adopt.html#feature-doctor"' in coders and 'id="feature-doctor"' in guide
    assert 'href="coders.html#capture-usage-by-phase"' in guide and 'id="capture-usage-by-phase"' in coders
    examples = re.findall(r'<pre class="code">([^<]+)</pre>', guide.split('id="feature-doctor"')[1].split("</section>")[0])
    assert len(commands) == 3 and len(examples) == 2

    # Render the two example sync destinations without running an adoption or configuring a client.
    mapping = {"sync": [dict(source="devtools/dvt-python", dest=".devtools/bin/dvt-python"),
                        dict(source="skills/commit-checks", dest=".devtools/commit-checks")]}
    render = runpy.run_path(str(ROOT / "devtools/sync.py"))["desired_files"]
    for dest, item in render(ROOT, mapping, project).items():
        path = project / dest
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(item["data"])
        path.chmod(item["mode"])
    env = dict(os.environ, DVT_PYTHON=sys.executable, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    expected = [("${CLAUDE_PLUGIN_ROOT}", "claude"), ("RELEASE", "codex"), ("$SYNC", "codex"),
                ("$RELEASE", "codex"), (".devtools", "claude")]
    for line, (prefix, harness) in zip(commands + examples, expected, strict=True):
        synced = prefix in ("$SYNC", ".devtools")
        unit = "commit-checks" if synced else "skills/commit-checks"
        args = shlex.split(line)
        assert args == [f"{prefix}/bin/dvt-python", "-I", "-B", f"{prefix}/{unit}/scripts/install.py",
                        "--doctor", "--features", "--root", ".", "--target", "HEAD", "--harness", harness,
                        *(["--json"] if prefix == "RELEASE" else [])]
        argv = [word.replace(prefix, ".devtools" if synced else str(release)) for word in args]
        result = subprocess.run(argv, cwd=project, env=env, capture_output=True, text=True)
        assert result.returncode == 1 and not result.stderr, result.stderr
        if "--json" in args:
            report = json.loads(result.stdout)
            assert report["harness"] == harness and report["inspector_version"] == manifest["version"]
            assert len(report["features"]) == 9 and report["features"][6]["setup"] == "unknown"
        else:
            assert f"harness={harness}" in result.stdout
            assert re.search(r"^capture\s+undecided\s+unknown\s+unverified\s+unread", result.stdout, re.M)


@pytest.mark.parametrize("plugin", PLUGINS)
def test_gnd_first_selection_installed_planning(installed, plugin):
    from test_workflow_routing_setup import snapshot

    release, project = installed(plugin)
    units = release / "skills"
    tool = units / "process-phase/scripts/phase_tool.py"
    for guide in ("start-milestone/SKILL.md", "process-roadmap-phase/references/plan.md"):
        assert "phase_tool.py adoption" in (units / guide).read_text()
    for action, skill in (("first", "gnd-existing-applications"), ("extend", "gnd-existing-applications"),
                          ("new", "gnd-application")):
        body = (units / skill / "SKILL.md").read_text()
        assert "disable-model-invocation: true" in body.split("---")[1].splitlines()
        assert f"--permit {action}" in body and "--verify" in body
    for guide in ("process-milestone-phase", "process-roadmap-phase", "handle-issue"):
        assert "GND-first" in (units / guide / "SKILL.md").read_text()
    rules = (units / "components/references/rules.md").read_text().split("### GND-first", 1)[1]
    evidence, fast = rules.split("**Fast lane.**", 1)
    assert "**Evidence lane.**" in evidence and "Never fall back to `--fast-lane`" in evidence
    assert "adoption --milestone NAME" in evidence and "--phase NN" in evidence
    assert "adoption --fast-lane" in fast and "--verify" in fast
    selection = project / ".devtools/gnd-adoption.json"
    before = snapshot(release)
    done = run(project, tool, "adoption", "--preview", "native", "--format", "json")
    assert done.returncode == 0, done.stdout + done.stderr
    data = json.loads(done.stdout)["data"]
    assert data["mode"] == "native" and data["source"] == "default" and "route" not in data
    assert json.loads(data["preview"]["contents"]) == {"version": 1, "mode": "native"}
    assert not selection.exists() and snapshot(release) == before


@pytest.mark.parametrize("plugin", PLUGINS)
def test_remote_runners_leave_development_on_the_driver(installed, plugin):
    release, _ = installed(plugin)
    skills = release / "skills"
    for name in ("process-roadmap-phase", "process-milestone-phase", "process-milestone", "process-roadmap"):
        guide = (skills / name / "SKILL.md").read_text()
        assert "${CLAUDE_PLUGIN_ROOT}/skills/components/references/rules.md#remote-runners" in guide, name
    rules = (skills / "components/references/rules.md").read_text()
    remote = " ".join(rules.split("## Remote runners\n", 1)[1].split("\n## ", 1)[0].split())
    for phrase in ("development machine", "source of truth", "tests, CI and experiments",
                   "uncommitted changes", "Never sync a runner checkout back",
                   "Keep the gate pending", "before cleanup"):
        assert phrase in remote
    for name in ("dev-handoff", "dev-takeover"):
        assert "execution alone" in (skills / name / "SKILL.md").read_text(), name
    cleanup = (skills / "disk-cleanup/SKILL.md").read_text()
    assert "Never remove the development checkout" in cleanup


@pytest.mark.parametrize("plugin", PLUGINS)
def test_gnd_first_fast_lane(installed, plugin):
    release, project = installed(plugin)
    units = release / "skills"
    tool = units / "process-phase/scripts/phase_tool.py"
    setting = project / ".devtools/gnd-adoption.json"
    judge = os.environ.get("GND_COMMAND") or shutil.which("gnd")
    assert judge
    (setting.parent / "rules_check.settings.json").write_text(json.dumps({"gnd_command": judge}))

    def adoption(*args, code=0):
        done = run(project, tool, "adoption", "--format", "json", *args)
        assert done.returncode == code, done.stdout + done.stderr
        return json.loads(done.stdout)["error" if code else "data"]

    decision = ("--fast-lane", "renew")
    binding = (*decision, "--permit", "new", "--rule", "renew", "library.py:renew", "reserved=false")
    bad_id = ("--fast-lane", "bad-id", "--permit", "new", "--rule", "bad-id", "library.py:renew", "reserved=false")
    assert "GND rule ID" in adoption(*bad_id, code=1)["message"]
    assert "missing rule" in adoption(*binding, "--verify", code=1)["message"]
    assert not (setting.parent / "gnd-decisions").exists()
    adoption(*decision, "--permit", "new", "--route-only", "--verify", code=2)
    assert adoption(*decision, "--permit", "new", "--rule", "renew", "library.py:renew", "reserved=false")["route"]["skill"] == "gnd-application"
    (project / "library.py").write_text("limit = 3\n")
    subprocess.run(["git", "add", "library.py"], cwd=project, check=True)
    subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.com",
                    "commit", "-qm", "Existing library"], cwd=project, check=True)
    assert adoption()["mode"] == "incremental"
    assert "decision_has_application" in adoption(*decision, code=1)["message"]
    assert adoption("--fast-lane", "  ", "--permit", "first", code=1)["code"] == "BAD_ADOPTION"
    adoption(*decision, "--phase", "01", "--permit", "first", code=2)
    for action in ("first", "extend"):
        route = adoption(*decision, "--permit", action, "--rule", "renew", "library.py:renew", "reserved=false")["route"]
        assert route == dict(decisions=["renew"], application=action, skill="gnd-existing-applications")
    verify = (*decision, "--permit", "extend", "--rule", "renew", "library.py:renew", "reserved=false", "--verify")
    consumer = project / "library.py"
    rule = setting.parent / "gnd-decisions/renew.json"
    original = rule.read_bytes()
    # This behavior is outside the frozen syntax inventory. Check the named consumer directly.
    source = ("from rules_check import decide\npairs = [(True, False), (False, True)]\n"
              "def renew(reserved):\n    allowed = decide('renew', reserved=reserved)\n    return ")
    consumer.write_text(source + "dict(pairs)[reserved]\n")
    assert "changed model" in adoption(*verify, code=1)["message"]
    consumer.write_text(source + "allowed\n")
    assert adoption(*verify)["verified"] == ["renew"]
    assert rule.read_bytes() == original
    assert not setting.exists() and not (project / ".planning").exists()
    setting.write_text('{"version":1,"mode":"legacy"}')
    assert adoption()["mode"] == "legacy"
    assert "route" not in adoption(*decision)
    setting.write_text('{"version":1,"mode":"native"}')
    assert adoption()["mode"] == "native"
    pack = units / "components/references/phase-prerequisite-rules.json"
    model = json.loads(pack.read_bytes())
    guard = next(r for r in model["rules"] if r["id"] == "decision_has_application")
    guard["consequent"] = {"absence": guard["antecedent"][0]}
    pack.write_text(json.dumps(model))
    assert "decision_has_application" in adoption(*decision, "--permit", "extend", code=1)["message"]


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
    reviewer = ROOT / "skills/milestone/process-phase/scripts/review_tool.py"
    roadmap = ROOT / "skills/phase/process-phase/scripts/review_tool.py"
    assert not roadmap.is_symlink() and roadmap.read_bytes() == reviewer.read_bytes()
    assert roadmap.stat().st_mode & 0o777 == reviewer.stat().st_mode & 0o777
    for name in PLUGINS:
        for skill, source in build_plugins.SKILLS.items():
            for script in (ROOT / source).rglob("*.py"):
                folder = "process-phase" if script == roadmap else skill
                copy = ROOT / "plugins" / name / "skills" / folder / script.relative_to(ROOT / source)
                assert copy.read_bytes() == script.read_bytes()
                assert copy.stat().st_mode & 0o777 == script.stat().st_mode & 0o777


def test_paired_reviewer_generation(tmp_path):
    for folder in ("skills", "devtools", "agents"):
        shutil.copytree(ROOT / folder, tmp_path / folder, symlinks=True)
    builder = tmp_path / "devtools/build_plugins.py"
    source = tmp_path / "skills/milestone/process-phase/scripts/review_tool.py"
    copy = tmp_path / "skills/phase/process-phase/scripts/review_tool.py"
    source.write_bytes(source.read_bytes() + b"\n# canonical update\n")
    assert run(tmp_path, builder).returncode == 0
    assert copy.read_bytes() == source.read_bytes()
    for side in PLUGINS:
        skills = tmp_path / "plugins" / side / "skills"
        for skill in ("process-phase", "process-milestone-phase"):
            assert (skills / skill / "scripts/review_tool.py").read_bytes() == source.read_bytes()
        assert not (skills / "process-roadmap-phase/scripts/review_tool.py").exists()
    for change in ("missing", "edited", "mode"):
        if change == "missing":
            copy.unlink()
        elif change == "edited":
            copy.write_text("stale")
        else:
            copy.chmod(0o644)
        check = run(tmp_path, builder, "--check")
        assert check.returncode == 1 and str(copy.relative_to(tmp_path)) in check.stdout
        assert run(tmp_path, builder).returncode == 0
        assert copy.read_bytes() == source.read_bytes()
        assert copy.stat().st_mode & 0o777 == source.stat().st_mode & 0o777
    assert run(tmp_path, builder, "--check").returncode == 0
    assert "up to date" in run(tmp_path, builder).stdout
    for path in (copy, source, copy.parent, source.parent):
        saved = path.with_name("saved")
        path.rename(saved)
        path.symlink_to(saved)
        refused = run(tmp_path, builder)
        assert refused.returncode != 0 and "review_tool.py" in refused.stderr
        assert path.is_symlink()
        path.unlink()
        saved.rename(path)
    conflict = copy.with_name("local_review.py")
    conflict.write_text("duplicate")
    assert "duplicate destination" in run(tmp_path, builder).stderr


def test_phase_tool_in_a_plugin_reads_the_projects_settings(installed, tmp_path):
    plugin, project = installed("dvtp")
    (project / ".devtools/phase_tool.settings.json").write_text('{"planning_dir": "plan"}')
    install_empty_policy(project)
    verify_entry_fixture(project, plugin / "skills/components/scripts", target="phase-roadmap")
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
    sync_fixture(tmp_path / "project", ("skills/phase/process-phase", ".claude/skills/process-phase"),
                 ("skills/components/scripts", "scripts"),
                 ("skills/workflow-routing", ".claude/skills/workflow-routing"))
    subprocess.run(["git", "init", "-q"], cwd=tmp_path / "project", check=True)
    (copy / "scripts/phase_tool.settings.json").write_text('{"planning_dir": "beside"}')
    # A project that is itself a plugin still has a synced copy, not a plugin install.
    (tmp_path / "project/.claude-plugin").mkdir()
    (tmp_path / "project/.claude-plugin/plugin.json").write_text('{"name": "theirs"}')
    (tmp_path / "project/.devtools").mkdir()
    (tmp_path / "project/.devtools/phase_tool.settings.json").write_text('{"planning_dir": "devtools"}')
    verify_entry_fixture(tmp_path / "project", tmp_path / "project/scripts", target="phase-roadmap")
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


@pytest.mark.parametrize("side", PLUGINS)
def test_review_tool_in_a_plugin_reads_the_projects_settings(installed, side):
    plugin, project = installed(side)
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
    verify_entry_fixture(project, plugin / "skills/components/scripts", target="phase-roadmap")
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
    for source in synced:
        skill, = [name for name, folder in build_plugins.SKILLS.items() if folder == source]
        assert (ROOT / "plugins" / plugin / "skills" / skill / "SKILL.md").is_file()


@pytest.mark.skipif(not (shutil.which("gnd") or __import__("os").environ.get("GND_COMMAND")),
                    reason="GND is not installed (put gnd on PATH or set GND_COMMAND)")
@pytest.mark.parametrize("plugin", PLUGINS)
@pytest.mark.parametrize("workflow", ["phase", "milestone"])
def test_starter_rules_pass_their_own_test_in_each_plugin(installed, plugin, workflow):
    copy, project = installed(plugin)
    (project / ".devtools/workflow-routing.json").write_text(json.dumps(dict(
        version=1, workflow=workflow, providers={"codex": plugin},
        delivery={"codex": "plugin", "claude": "disabled"})))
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
    assert (skipped in done.stdout) == (workflow == "milestone"), done.stdout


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
    if layout == "plugin" or workflow == "phase":
        assert stamp.stdout == "Coded-By: codex/m1; cli=9.9.9\n", stamp.stderr
    else:
        assert stamp.returncode == 2 and "pool_script" in stamp.stderr


def test_pr135_plugin_skill_token():
    for suffix in ("", "/commit-checks/scripts/check.py", "/review-panel/SKILL.md"):
        rendered = build_plugins.rewrite("{{devtools:skill_root}}" + suffix, "dvtm", "test", {})
        assert rendered == "$" + "{CLAUDE_PLUGIN_ROOT}/skills" + suffix


POLICY = "skills/process-phase/agents/openai.yaml"


def test_parity_frozen_inventory(candidate):
    expected = frozen_inventory()
    assert (candidate / INVENTORY).is_file(), INVENTORY
    actual = json.loads((candidate / INVENTORY).read_text())
    assert actual["version"] == expected["version"]
    assert sorted(actual["shared"]) == expected["shared"]
    assert actual["transitional"] == expected["transitional"]


@pytest.fixture
def candidate(tmp_path, request):
    revision = getattr(request, "param", GUARDED)
    archive = subprocess.check_output(["git", "-c", "tar.umask=0022", "archive", revision, "--",
                                       *COPIED, "CONTRIBUTING.md"], cwd=ROOT)
    subprocess.run(["tar", "-xpf", "-"], cwd=tmp_path, input=archive, check=True)
    install_checker(tmp_path)
    answers = json.loads((NOTES / "phase-1-answers.json").read_text())
    expected = "0.2.0" if revision in (GUARDED, RELEASE) else answers["inventory_version"]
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
    provision_comparator(root)
    git(root, "checkout", "-q", "--detach", RELEASE)
    assert git(root, "rev-parse", "--is-shallow-repository") == "false"
    install_checker(root)
    # Give the parent its own independent evidence, also editable in the proposed tree.
    evidence = root / NOTES.relative_to(ROOT)
    evidence.mkdir(parents=True)
    for name in ("file-inventory.csv", "phase-1-answers.json"):
        shutil.copy2(NOTES / name, evidence / name)
    for module in ("test_plugins.py", "test_release_plugins.py"):
        (root / "tests" / module).write_bytes(guarded_file(f"tests/{module}"))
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
    (root / BUILDER).write_bytes(comparator())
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


@pytest.mark.parametrize("side", SIDES)
@pytest.mark.parametrize("entry", ["dependency-exposure", "gnd-existing-applications", "process-roadmap"])
@pytest.mark.parametrize("file,old,new", [
    ("SKILL.md", None, None),
    ("agents/openai.yaml", None, None),
    ("SKILL.md", b"disable-model-invocation: true", b"disable-model-invocation: false"),
    ("SKILL.md", b"description:", b"allowed-tools: Bash\ndescription:"),
    ("agents/openai.yaml", b"allow_implicit_invocation: false", b"allow_implicit_invocation: true"),
])
def test_paired_explicit_permissions(side, entry, file, old, new):
    files = build_plugins.disk_packages(ROOT)[side]
    path = f"skills/{entry}/{file}"
    before = files.pop(path)
    if old:
        assert old in before.data
        files[path] = before._replace(data=before.data.replace(old, new))
    assert any(entry in error for error in build_plugins.union_controls(side, files))


@pytest.mark.parametrize("side", SIDES)
@pytest.mark.parametrize("file", ["references/forecast.md", "scripts/partition_forecast.py"])
def test_paired_forecast_delivery(side, file):
    files = build_plugins.disk_packages(ROOT)[side]
    del files["skills/dependency-exposure/" + file]
    assert any("incomplete forecast" in error for error in build_plugins.union_controls(side, files))


@pytest.mark.parametrize("side", SIDES)
@pytest.mark.parametrize("replacement", [
    b"shadow experiment <!-- references/forecast.md -->",
    b"<!--\nLINK\n-->",
    b"`LINK`",
    b"\n\n```md\nLINK\n```\n",
    b"\n\n~~~markdown\nLINK\n~~~\n",
    b"\n\n> ~~~\n> LINK\n> ~~~\n",
    b"\n\n    LINK\n",
    b"<code>LINK</code>",
    b'<div title="LINK">Example</div>',
    b"[ ](references/forecast.md)",
    b"!LINK",
    b"\\LINK",
    b"[guide](references/forecast.md.old)",
])
def test_paired_forecast_link(side, replacement):
    files = build_plugins.disk_packages(ROOT)[side]
    assert not build_plugins.union_controls(side, files)
    path = "skills/dependency-exposure/SKILL.md"
    link = b"[shadow experiment](references/forecast.md)"
    before = files[path]
    assert before.data.count(link) == 1
    files[path] = before._replace(data=before.data.replace(link, replacement.replace(b"LINK", link)))
    assert any("incomplete forecast" in error for error in build_plugins.union_controls(side, files))


def mode_install(directory, side, layout):
    """Run today's shared readers with either the original or combined payload."""
    tree = directory / "delivery"
    tree.mkdir()
    archive = subprocess.check_output(["git", "-c", "tar.umask=0022", "archive", GUARDED, "--",
                                       "plugins", INVENTORY], cwd=ROOT)
    subprocess.run(["tar", "-xpf", "-"], cwd=tree, input=archive, check=True)
    if layout == "union":
        migrate_packages(tree)
    package = tree / "plugins" / side
    shutil.rmtree(package.with_name("dvtm" if side == "dvtp" else "dvtp"))
    for skill in ("workflow-routing", "coders", "components", "commit-checks"):
        for script in (ROOT / "skills" / skill / "scripts").glob("*.py"):
            shutil.copy2(script, package / script.relative_to(ROOT))
    return package


@pytest.mark.parametrize("side", SIDES)
@pytest.mark.parametrize("layout", ["split", "union"])
def test_paired_mode(tmp_path, side, layout):
    plugin = mode_install(tmp_path, side, layout)
    project = tmp_path / "project"
    project.mkdir()
    setup = plugin / "skills/workflow-routing/scripts/setup.py"
    resolve = runpy.run_path(str(setup))["resolve_workflow"]
    default = "phase" if side == "dvtp" else "milestone"
    other = "milestone" if side == "dvtp" else "phase"
    assert resolve(project, plugin=plugin) == default
    assert resolve(project, plugin=plugin, requested=other) == other
    config = project / ".devtools/workflow-routing.json"
    config.parent.mkdir()
    rules = plugin / "skills/components/scripts/rules_check.py"
    probe = ("import runpy,sys; print(runpy.run_path(sys.argv[1])['SETTINGS']['phase_script'])")
    for workflow in (default, other):
        config.write_text(json.dumps(dict(version=1, workflow=workflow, providers={"codex": side},
                                          delivery={"codex": "plugin", "claude": "disabled"})))
        assert resolve(project, plugin=plugin, harness="codex") == workflow
        with pytest.raises(ValueError, match="conflict"):
            resolve(project, plugin=plugin, requested="phase" if workflow == "milestone" else "milestone")
        with pytest.raises(ValueError, match="disabled"):
            resolve(project, plugin=plugin, harness="claude")
        result = run(project, "-c", probe, str(rules))
        assert result.returncode == 0, result.stderr
        expected = plugin / "skills/process-phase/scripts/phase_tool.py"
        assert result.stdout.strip() == (str(expected.resolve()) if workflow == "phase" else "")
    config.unlink()
    receipt = project / ".devtools-receipt.json"
    receipt.write_text(json.dumps({"files": {"custom/SKILL.md": {
        "origin": f"skills/{other}/process-phase/SKILL.md"}}}))
    assert resolve(project, plugin=plugin) == other
    receipt.unlink()
    planning = project / ".planning"
    (planning / "milestones/demo").mkdir(parents=True)
    assert resolve(project, plugin=plugin) == "milestone"
    (planning / "STATE.md").write_text("phase 1")
    before = sorted(project.rglob("*"))
    with pytest.raises(ValueError, match="ambiguous"):
        resolve(project, plugin=plugin, requested=default)
    assert sorted(project.rglob("*")) == before


@pytest.mark.parametrize("harness", ["claude", "codex"])
@pytest.mark.parametrize("side", SIDES)
def test_paired_mode_binding(installed, side, harness):
    plugin, project = installed(side)
    resolve = runpy.run_path(str(ROOT / "skills/workflow-routing/scripts/setup.py"))["resolve_workflow"]
    settings = project / (".claude/settings.json" if harness == "claude" else ".codex/config.toml")
    settings.parent.mkdir()
    settings.write_text('{"enabledPlugins":{"dvtp@dvt":true,"dvtm@dvt":true}}' if harness == "claude"
                        else '[plugins."dvtp@dvt"]\nenabled=true\n[plugins."dvtm@dvt"]\nenabled=true\n')
    config = project / ".devtools/workflow-routing.json"
    delivery = {"codex": "disabled", "claude": "disabled", harness: "plugin"}
    data = dict(version=1, workflow="milestone", delivery=delivery)
    config.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="multiple enabled"):
        resolve(project, plugin=plugin, harness=harness)
    for provider in SIDES:
        config.write_text(json.dumps(dict(data, providers={harness: provider})))
        if provider == side:
            assert resolve(project, plugin=plugin, harness=harness) == "milestone"
        else:
            with pytest.raises(ValueError, match="provider"):
                resolve(project, plugin=plugin, harness=harness)
    for providers in ({"other": side}, {harness: "unknown"}, {"claude": side, "codex": side}, []):
        config.write_text(json.dumps(dict(data, providers=providers)))
        with pytest.raises(ValueError, match="schema"):
            resolve(project, plugin=plugin, harness=harness)
    config.write_text('{"workflow":"phase",' + json.dumps(data)[1:])
    with pytest.raises(ValueError, match="cannot read"):
        resolve(project, plugin=plugin, harness=harness)


@pytest.mark.parametrize("side", SIDES)
def test_paired_catalog(installed, side):
    package, project = installed(side)
    baseline = frozen_exports(ORIGINAL)
    paths = {path: mode for files in baseline.values() for path, (mode, _) in files.items()}
    assert len(paths) == 117
    expected = {Path(p).parent.name for p in paths if p.endswith("/SKILL.md")} | set(CANONICAL.values())
    expected.update({"dependency-exposure", "gnd-existing-applications", "process-roadmap"})
    assert len(expected) == 21
    paths["skills/gnd-existing-applications/SKILL.md"] = "100644"
    paths["skills/gnd-existing-applications/agents/openai.yaml"] = "100644"
    paths["skills/dependency-exposure/SKILL.md"] = "100644"
    paths["skills/dependency-exposure/agents/openai.yaml"] = "100644"
    paths["skills/dependency-exposure/references/forecast.md"] = "100644"
    paths["skills/dependency-exposure/scripts/partition_forecast.py"] = "100644"
    for suffix in ("SKILL.md", "agents/openai.yaml", "references/preview.md", "scripts/roadmap.py",
                   "examples/derivation-backends.json", "references/dispatch.md", "scripts/dispatch.py", "scripts/worker.py"):
        paths[f"skills/process-roadmap/{suffix}"] = "100644"
    assert {p.parent.name for p in (package / "skills").glob("*/SKILL.md")} == expected
    shared = set(baseline["dvtp"]) & set(baseline["dvtm"])
    for origin, canonical in CANONICAL.items():
        # Each protocol still reads its own relative references from its folder.
        for path in baseline[origin]:
            if not path.startswith("skills/process-phase/"):
                continue
            if origin == "dvtp" and (path in shared - {PHASE} or "/pytest/" in path):
                continue
            paths[path.replace("process-phase", canonical)] = paths[path]
    for entry in ("process-phase", "process-roadmap-phase"):
        paths[f"skills/{entry}/scripts/milestone_execution.py"] = "100644"
        paths[f"skills/{entry}/scripts/milestone_state.py"] = "100644"
        paths[f"skills/{entry}/scripts/milestone_tests.py"] = "100644"
        paths[f"skills/{entry}/scripts/objective_witness.py"] = "100644"
        paths[f"skills/{entry}/scripts/phase_verification.py"] = "100644"
    paths["skills/commit-checks/scripts/audit.py"] = "100644"
    paths["skills/coders/scripts/trial_comparison.py"] = "100644"
    paths["skills/commit-checks/scripts/governed.py"] = "100644"
    paths["skills/commit-checks/scripts/feature_choices.py"] = "100644"
    paths["skills/commit-checks/scripts/regex_review.py"] = "100644"
    paths["skills/commit-checks/references/feature-inventory.json"] = "100644"
    paths["skills/components/references/phase-prerequisite-rules.json"] = "100644"

    for entry in ("process-phase", "process-milestone-phase"):
        paths[f"skills/{entry}/scripts/local_review.py"] = "100644"
        paths[f"skills/{entry}/scripts/milestone_grants.py"] = "100644"
        paths[f"skills/{entry}/scripts/milestone_intake.py"] = "100644"
        paths[f"skills/{entry}/scripts/milestone_permissions.py"] = "100644"
    paths["skills/coders/scripts/usage_controller.py"] = "100644"
    paths["skills/coders/scripts/codex_hooks.py"] = "100644"
    paths["skills/process-roadmap/phase-preview/model.orm.json"] = "100644"
    assets = {str(path.relative_to(package)): f"{path.stat().st_mode:o}" for path in package.rglob("*")
              if path.is_file() and "__pycache__" not in path.parts}
    assert assets == paths
    inventory = json.loads((ROOT / INVENTORY).read_bytes())
    assert inventory["transitional"] == {"dvtp": {}, "dvtm": {}}
    assert sorted(inventory["shared"]) == sorted(paths.keys() - {MANIFEST})
    assert sorted(inventory["executable"]) == sorted(p for p, mode in paths.items() if mode == "100755")
    assert len(list((package / "agents").glob("*.md"))) == 5
    templates = package / "skills/process-phase/templates"
    assert sum(p.is_file() for p in templates.rglob("*")) == 23
    for path in package.rglob("*.md"):
        for ref in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+\.(?:md|py|json))\b", path.read_text()):
            assert (package / ref).is_file(), (path, ref)
    for name in ("phase_tool", "coder_pool", "review_tool"):
        done = subprocess.run([package / "bin/dvt-python", package / f"skills/process-phase/scripts/{name}.py",
                               "--help"], cwd=project, env=dict(os.environ, DVT_PYTHON=sys.executable),
                              text=True, capture_output=True)
        assert done.returncode == 0 and "usage:" in done.stdout, done.stderr


@pytest.mark.parametrize("side", SIDES)
def test_paired_first_transition(side):
    for origin, entry in CANONICAL.items():
        path = PHASE.replace("process-phase", entry)
        data = subprocess.check_output(["git", "--no-replace-objects", "cat-file", "blob",
                                        f"{MIGRATION}:plugins/{side}/{path}"], cwd=ROOT)
        original = guarded_file(f"plugins/{origin}/{PHASE}")
        expected = original.replace(b"name: process-phase\n", f"name: {entry}\n".encode(), 1)
        assert data == expected.replace(build_plugins.note(origin).encode(), build_plugins.note(side).encode(), 1)


@pytest.mark.parametrize("side", SIDES)
def test_paired_invocation(installed, side):
    plugin, project = installed(side)
    fields, _, alias = build_plugins.skill_parts((plugin / PHASE).read_bytes(), side, PHASE)
    assert "allowed-tools" not in fields
    assert (fields.get("disable-model-invocation") == "true") == (side == "dvtp")
    assert build_plugins.implicit_invocation((plugin / POLICY).read_bytes()) == (side == "dvtm")
    alias = alias.decode()
    assert "verbatim" in alias and "stop" in alias and "without writing" in alias
    assert "resolve --project" in alias and "--harness" in alias
    for origin, entry in CANONICAL.items():
        assert f"{side}:{entry}" in alias
        path = PHASE.replace("process-phase", entry)
        data = (plugin / path).read_bytes()
        original = guarded_file(f"plugins/{origin}/{PHASE}")
        _, original_header, _ = build_plugins.skill_parts(original, origin, PHASE)
        if origin == "dvtp":
            # Commit 2e4f69e8 moved the regression run to integration.
            old = b"Verify with one final full regression run"
            assert original_header.count(old) == 1
            original_header = original_header.replace(old, b"Verify with one regression at integration")
        fields, header, body = build_plugins.skill_parts(data, side, path)
        assert header == original_header.replace(b"name: process-phase\n", f"name: {entry}\n".encode(), 1)
        assert b"dvt-premises" in body and b"dvt-observations" in body
        assert b"Never run commands" in body
        assert b"dvt-obligation" in body and b"dvt-estimate" in body
        assert b"--base BASE --candidate TIP" in body
        if origin == "dvtm":
            assert b"phase_tool.py check --prerequisites --milestone NAME" in body
            # Check each permission addition independently of the full protocol.
            start = b"## Required phase token recording\n"
            driver = b"### Driver evidence for a private action\n"
            end = b"## Reachability evidence for enabled projects\n"
            capture = body[body.index(start):body.index(driver)]
            evidence = body[body.index(driver):body.index(end)]
            assert capture.index(b"Check existing permission") < capture.index(b"offer one bounded capture choice")
            assert b"shared budget across covered phases, resumes and repairs" in capture
            assert b"Re-arm for each phase and verify each turn" in capture
            assert b"Do not ask again for a replacement ledger" in capture
            assert b"Stop on expiry, revocation or exhaustion of an explicit limit" in capture
            coders = (plugin / "skills/coders/SKILL.md").read_text()
            assert "Continue without asking when only the supervisor’s batch is full" in coders
            assert "Never rotate state to bypass a limit or an unresolved attempt" in coders
            ordinary = b"For a fresh scope, take intake once."
            intake = body[body.index(b"\n**Installed milestone permission."):body.index(ordinary)]
            assert intake.index(b"**Limits on reuse.**") < intake.index(b"**Ordinary intake.**")
            # Retain the canonical call and the plan review boundary in the migrated suffix.
            boundary = b"\n# Process Phase\n\n"
            assert body.count(boundary) == 1
            suffix = body[body.index(boundary):]
            assert suffix.count(capture + evidence) == 1
            assert suffix.count(intake + ordinary) == 1
            assert b"process-milestone-phase PHASE MILESTONE" in suffix
            assert b"status --planning --milestone NAME --phase phase-N" in suffix
            assert b"plan-rK" in suffix and b"cannot discharge a blocker" in suffix
            assert b"fresh submit after arming for manual native capture" in suffix
            assert b"use the selected capture path above" in suffix
            assert b"For manual native capture, begin the fresh turn in the armed checkout." in suffix
            assert b"For supervised progress, return control to the authorized supervisor." in suffix
        else:
            progress = (
                b"For one explicitly requested unattended roadmap, the ongoing trusted supervisor calls the "
                b"installed coders `advance(route, selection, supervisor)` with roadmap scope. Restore the saved "
                b"verification choices and the full padded phase ID. Without capture run ordinary implementation. "
                b"Complete the final regression and local close, then return to the supervisor.\n\n"
            )
            assert body.count(progress + b"# process-phase\n") == 1
            # Keep the historical first transition above intact. Specify now binds
            # measurements before the test lock, alongside the earlier plan checks.
            boundary = b"\n# process-phase\n\n"
            assert body.count(boundary) == 1
            suffix = body[body.index(boundary):]
            assert b"mvp_case" in suffix and b"wave-accept NN 1 --candidate FULL_SHA --run-pytest" in suffix
            assert b"only with permission to execute project tests" in suffix
            assert b"Keep `dvt-plan-review` and evidence for any selected or required review through gaps." in suffix
            assert (b"Delegated approval and migration of an approved legacy set require independent "
                    b"plan review.") in suffix
            assert (b"Only a manual gate with no required, selected or prior review and no structured delegation "
                    b"for this phase may use the owner's explicit confirmation.") in suffix
            assert b"status --planning --phase NN" in suffix
            assert b"phase_tool.py check --prerequisites --phase NN" in suffix
            assert b"uses workflow `phase` and target `phase-roadmap`" in suffix
            assert b"On `INDEX_REQUIRED`, read `data.index`" in suffix
            assert b"On `CLEAN_REQUIRED`, report\n`data.clean.paths`" in suffix
            assert b"with `--workflow phase --target NN` for every capability" in suffix
            assert b"and record\nthe result in each plan's `## Reuse` section" in suffix
        assert ("allowed-tools" in fields) == (origin == "dvtp")
        policy = plugin / POLICY.replace("process-phase", entry)
        assert (not policy.exists() or build_plugins.implicit_invocation(policy.read_bytes())) == (origin == "dvtm")
        for relative in re.findall(r"(?<![\w./>-])((?:references|templates|scripts)/[\w./-]+\.(?:md|json))", body.decode()):
            assert ((plugin / path).parent / relative).is_file(), relative
    helpers = set()
    for path in plugin.rglob("*.md"):
        helpers.update(re.findall(r"`(dvt[pm]):(phase-[\w-]+)`", path.read_text()))
    assert helpers == {(side, p.stem) for p in (plugin / "agents").glob("*.md")}
    route = project / ".devtools/workflow-routing.json"
    selection = plugin / "skills/workflow-routing/scripts/setup.py"
    for mode in ("phase", "milestone"):
        route.write_text(json.dumps(dict(version=1, workflow=mode, providers={"codex": side},
                                         delivery={"claude": "disabled", "codex": "plugin"})))
        before = {p: p.read_bytes() for p in project.rglob("*") if p.is_file()}
        args = ("resolve", "--project", ".", "--harness", "codex")
        done = run(project, selection, *args)
        assert done.returncode == 0 and done.stdout.strip() == mode
        opposite = "phase" if mode == "milestone" else "milestone"
        refused = run(project, selection, *args, "--requested", opposite)
        assert refused.returncode == 1 and "conflicts" in refused.stderr
        assert {p: p.read_bytes() for p in project.rglob("*") if p.is_file()} == before


def test_paired_catalog_comparator(tmp_path):
    # Execute the pinned Git blob directly, with today's proposed disk tree as data.
    runner = tmp_path / BUILDER
    runner.parent.mkdir()
    runner.write_bytes(comparator())
    for checker in (runner, ROOT / BUILDER):
        for base in (GUARDED, RELEASE):
            result = run(ROOT, checker, "--check", "--parity-base", base)
            assert result.returncode == 0, result.stderr


@pytest.mark.parametrize("side", SIDES)
def test_paired_catalog_missing_resource(monkeypatch, side):
    original = build_plugins.build_plugin
    path = "skills/process-roadmap-phase/references/verify.md"

    def omit(name, *args, **kwargs):
        files = original(name, *args, **kwargs)
        if name == side:
            del files[path]
        return files

    monkeypatch.setattr(build_plugins, "build_plugin", omit)
    with pytest.raises(SystemExit, match=f"{side}/{path}: missing export"):
        build_plugins.build()


def test_paired_mode_legacy_receipt_and_planning_root(installed):
    plugin, root = installed("dvtp")
    owner, _ = installed("dvtm")
    resolve = runpy.run_path(str(ROOT / "skills/workflow-routing/scripts/setup.py"))["resolve_workflow"]
    settings = root / ".devtools"
    (settings / "phase_tool.settings.json").write_text('{"planning_dir":"plan"}')
    (root / "plan/milestones/first").mkdir(parents=True)
    assert resolve(root, plugin=plugin) == "milestone"
    (root / "plan/ROADMAP.md").write_text("## Phase 1: First\n")
    with pytest.raises(ValueError, match="ambiguous"):
        resolve(root, plugin=plugin)
    receipt = settings / "workflow-routing/hooks.json"
    receipt.parent.mkdir()
    delivery = {"codex": "plugin", "claude": "sync"}
    config = dict(version=1, workflow="milestone", delivery=delivery)
    receipt.write_text(json.dumps(dict(version=1, current=dict(
        config=config, handlers={}, planning_dir="plan", sha256="0" * 64))))
    with pytest.raises(ValueError, match="wrong provider dvtp; use the selected provider dvtm"):
        resolve(root, plugin=plugin, harness="codex")
    assert resolve(root, plugin=owner, harness="codex") == "milestone"
    assert resolve(root, plugin=None, harness="claude") == "milestone"
    with pytest.raises(ValueError, match="sync"):
        resolve(root, plugin=plugin, harness="claude")
    (settings / "workflow-routing.json").write_text(json.dumps(dict(config, workflow="phase")))
    with pytest.raises(ValueError, match="receipt conflicts"):
        resolve(root, plugin=plugin)


def test_paired_mode_per_client(installed):
    p, root = installed("dvtp")
    m, _ = installed("dvtm")
    resolve = runpy.run_path(str(ROOT / "skills/workflow-routing/scripts/setup.py"))["resolve_workflow"]
    route = root / ".devtools/workflow-routing.json"
    config = dict(version=1, workflow="phase", delivery={"codex": "plugin", "claude": "plugin"})
    route.write_text(json.dumps(dict(config, providers={"codex": "dvtp", "claude": "dvtm"})))
    for client, selected, wrong in (("codex", p, m), ("claude", m, p)):
        assert resolve(root, plugin=selected, harness=client) == "phase"
        with pytest.raises(ValueError, match="wrong provider"):
            resolve(root, plugin=wrong, harness=client)
    route.write_text(json.dumps(config))
    flags = root / ".claude/settings.json"
    flags.parent.mkdir()
    flags.write_text('{"enabledPlugins":{"dvtm@dvt":true}}')
    # A pre-binding phase route still belongs to dvtp. A project flag cannot move it.
    assert resolve(root, plugin=p, harness="claude") == "phase"
    with pytest.raises(ValueError, match="wrong provider dvtm; use the selected provider dvtp"):
        resolve(root, plugin=m, harness="claude")
    # Fresh selection still uses the sole enabled plugin and the project's history.
    route.unlink()
    (root / ".planning").mkdir()
    (root / ".planning/STATE.md").write_text("phase 1")
    assert resolve(root, plugin=m, harness="claude") == "phase"
    with pytest.raises(ValueError, match="wrong provider"):
        resolve(root, plugin=p, harness="claude")
    flags.write_text('{"enabledPlugins":{"dvtm@dvt":false}}')
    with pytest.raises(ValueError, match="disabled"):
        resolve(root, plugin=m, harness="claude")


@pytest.mark.parametrize("side", SIDES)
def test_paired_gsd_archive(installed, side, monkeypatch):
    plugin, root = installed(side)
    monkeypatch.chdir(root)
    planning = root / ".planning"
    history = planning / "milestones"
    history.mkdir(parents=True)
    (planning / "STATE.md").write_text("current_phase: 02\n")
    (planning / "archive/gsd").mkdir(parents=True)
    (planning / "archive/gsd/CONVERSION.md").write_text("# Moving from GSD to dev-tools\n")
    scripts = plugin / "skills"
    resolve = runpy.run_path(str(scripts / "workflow-routing/scripts/setup.py"))["resolve_workflow"]
    # A conversion record alone cannot explain an empty or mixed milestone root.
    with pytest.raises(ValueError, match="ambiguous"):
        resolve(root, plugin=plugin)
    (history / "v1.12-ROADMAP.md").write_text("# Shipped\n")
    (history / "v1.12-REQUIREMENTS.md").write_text("# Requirements\n")
    assert resolve(root, plugin=plugin) == "phase"
    archived = history / "v1.12-phases"
    (archived / "01-first").mkdir(parents=True)
    (archived / "01-first/01-01-SUMMARY.md").write_text("# First\n")
    assert resolve(root, plugin=plugin) == "phase"
    checks = runpy.run_path(str(scripts / "commit-checks/scripts/check.py"))
    checks["locations"](root)
    coders = runpy.run_path(str(scripts / "coders/scripts/coders_tool.py"))
    assert coders["load_settings"](root)["pool_script"].is_file()
    rules = runpy.run_path(str(scripts / "components/scripts/rules_check.py"))
    assert Path(rules["SETTINGS"]["phase_script"]).is_file()
    with pytest.raises(ValueError, match="existing phase workflow"):
        resolve(root, plugin=plugin, requested="milestone")
    # A real milestone may even have a name that resembles a GSD archive.
    for milestone in (history / "active", archived):
        notes = milestone / "notes"
        notes.mkdir(parents=True)
        (notes / f"{milestone.name}-plan.md").write_text("# Live plan\n")
        with pytest.raises(ValueError, match="ambiguous"):
            resolve(root, plugin=plugin, requested="phase")
        shutil.rmtree(notes)
        if milestone != archived:
            milestone.rmdir()


@pytest.mark.parametrize("harness", ["claude", "codex"])
@pytest.mark.parametrize("side,legacy", [("dvtp", "dvt-phase"), ("dvtm", "dvt-milestone")])
def test_paired_legacy_spelling(installed, side, legacy, harness):
    plugin, root = installed(side)
    routing = runpy.run_path(str(plugin / "skills/workflow-routing/scripts/setup.py"))
    settings = root / (".claude/settings.json" if harness == "claude" else ".codex/config.toml")
    settings.parent.mkdir()
    flags = [(legacy, False), (side, True)]
    other = "dvtm" if side == "dvtp" else "dvtp"
    for rows in (flags, flags[::-1], flags + [(other, True)], [(legacy, False), (side, False)]):
        values = {name + "@dvt": flag for name, flag in rows}
        settings.write_text(json.dumps({"enabledPlugins": values}) if harness == "claude" else
                            "".join(f'[plugins."{key}"]\nenabled={json.dumps(v)}\n' for key, v in values.items()))
        before = settings.read_bytes()
        if len(rows) > 2:
            with pytest.raises(ValueError, match="multiple enabled providers"):
                routing["resolve_workflow"](root, plugin=plugin, harness=harness)
        elif not values[side + "@dvt"]:
            with pytest.raises(ValueError, match="disabled"):
                routing["resolve_workflow"](root, plugin=plugin, harness=harness)
        else:
            assert routing["provider_settings"](root, harness) == {side: True}
            expected = "phase" if side == "dvtp" else "milestone"
            assert routing["resolve_workflow"](root, plugin=plugin, harness=harness) == expected
        assert settings.read_bytes() == before


@pytest.mark.parametrize("heading", [
    "## Phase 2 - cleanup notes", "##  Phase 3", "## Phase 1:", "## Phase 1.2.3: Test",
    "## Phase 01: First", "### Phase 4: GSD", "## Phase 3.2: Example\r\n",
])
def test_paired_roadmap_grammar(installed, heading, monkeypatch):
    plugin, root = installed("dvtp")
    monkeypatch.chdir(root)
    planning = root / ".planning"
    (planning / "milestones/live").mkdir(parents=True)
    roadmap = planning / "ROADMAP.md"
    roadmap.write_text("# Roadmap\n" + heading + "\n")
    tool = runpy.run_path(str(plugin / "skills/process-phase/scripts/phase_tool.py"))
    resolve = runpy.run_path(str(plugin / "skills/workflow-routing/scripts/setup.py"))["resolve_workflow"]
    if tool["PHASE_HEADING"].search(roadmap.read_text()):
        with pytest.raises(ValueError, match="ambiguous"):
            resolve(root, plugin=plugin)
    else:
        assert resolve(root, plugin=plugin) == "milestone"


def test_paired_hint_from_header_only(tmp_path, monkeypatch):
    shutil.copytree(ROOT / "skills", tmp_path / "skills", symlinks=True)
    path = tmp_path / "skills/phase/process-phase/SKILL.md"
    path.write_text(path.read_text() + "\nargument-hint: body example\n")
    monkeypatch.setattr(build_plugins, "ROOT", tmp_path)
    monkeypatch.setattr(build_plugins, "MODES", {})
    files = build_plugins.build_plugin("dvtp", build_plugins.PLUGINS["dvtp"], {}, {}, {}, "0.1.0")
    alias, _, _ = build_plugins.skill_parts(files[PHASE], "dvtp", PHASE)
    canonical = "skills/process-roadmap-phase/SKILL.md"
    original, _, body = build_plugins.skill_parts(files[canonical], "dvtp", canonical)
    assert b"argument-hint: body example" in body
    assert alias["argument-hint"] == original["argument-hint"]


@pytest.mark.parametrize("side", SIDES)
@pytest.mark.parametrize("entry,mode", [
    ("process-roadmap-phase", "phase"), ("process-milestone-phase", "milestone"),
    ("dependency-exposure", "phase"),
    ("start-milestone", "milestone"), ("process-milestone", "milestone"),
    ("process-roadmap", "phase"), ("process-roadmap", "milestone"),
])
def test_paired_workflow_guard(installed, side, entry, mode):
    plugin, root = installed(side)
    path = f"skills/{entry}/SKILL.md"
    fields, _, body = build_plugins.skill_parts((plugin / path).read_bytes(), side, path)
    guard, heading, _ = body.decode().partition("\n# ")
    assert heading and "read-only" in guard and "before" in guard
    assert "stop" in guard and "without writing" in guard and "verbatim" in guard
    assert ("allowed-tools" in fields) == (entry == "process-roadmap-phase")
    assert (fields.get("disable-model-invocation") == "true") == (mode == "phase" or entry == "process-roadmap")
    commands = re.findall(r"^(.+setup\.py.* resolve .+)$", guard, re.M)
    if entry == "process-roadmap":
        choice = guard.split(commands[0])[0]
        assert "phases=LIST" in choice and "Reject mixed forms" in choice and "Never run both" in choice
        assert [shlex.split(line)[-1] for line in commands] == ["phase", "milestone"]
        command, = [line for line in commands if shlex.split(line)[-1] == mode]
    else:
        command, = commands
    args = shlex.split(command)
    assert args == ["${CLAUDE_PLUGIN_ROOT}/bin/dvt-python",
                    "${CLAUDE_PLUGIN_ROOT}/skills/workflow-routing/scripts/setup.py",
                    "resolve", "--project", ".", "--harness", "HARNESS", "--requested", mode]
    harness = "claude" if side == "dvtp" else "codex"
    argv = [arg.replace("${CLAUDE_PLUGIN_ROOT}", str(plugin)).replace("HARNESS", harness) for arg in args]
    route = root / ".devtools/workflow-routing.json"
    for saved in ("phase", "milestone"):
        route.write_text(json.dumps(dict(version=1, workflow=saved, providers={harness: side},
                                         delivery={"claude": "plugin", "codex": "plugin"})))
        before = {p: p.read_bytes() if p.is_file() else None for p in root.rglob("*")}
        done = subprocess.run(argv, cwd=root, env=dict(os.environ, DVT_PYTHON=sys.executable),
                              capture_output=True, text=True)
        if saved == mode:
            assert done.returncode == 0 and done.stdout.strip() == mode, done.stderr
        else:
            assert done.returncode == 1 and f"conflicts with the existing {saved} workflow" in done.stderr
        assert {p: p.read_bytes() if p.is_file() else None for p in root.rglob("*")} == before


@pytest.mark.parametrize("side", SIDES)
def test_paired_milestone_links(installed, side):
    plugin, _ = installed(side)
    for base, target in ((plugin / "skills", "process-milestone-phase"), (ROOT / "skills/milestone", "process-phase")):
        phase = (base / target / "SKILL.md").read_text()
        for name in ("start-milestone", "process-milestone"):
            text = (base / name / "SKILL.md").read_text()
            assert f"[{target}](../{target}/SKILL.md)" in text
            resolve = "resolve --project . --harness HARNESS --requested milestone"
            assert f"`{resolve}`" in text
            installed_guard = f'"${{CLAUDE_PLUGIN_ROOT}}/skills/workflow-routing/scripts/setup.py" {resolve}'
            assert (installed_guard in text) == (target == "process-milestone-phase")
            if name == "process-milestone":
                assert f"`{target} PHASE MILESTONE`" in text
                # Switching to auto after a phase-only grant must surface the
                # remaining reviews before work starts, even without a host.
                intake = phase.split("## Auto intake\n", 1)[1]
                shared, routes = intake.split("**Installed milestone permission.", 1)
                shared = " ".join(shared.split())
                assert "switching to auto mid-milestone" in shared
                assert "plan review, each remaining phase review and independent close review" in shared
                assert "failed launches" in shared and "spend" in shared
                assert "one question" in shared and "local-only" in shared
                assert "Do not repeat" in routes.split("## Invocation and delegated approval", 1)[0]
                assert "continue through close" in " ".join(text.split())
                for title in ("Auto intake", "Required phase token recording"):
                    anchor = title.lower().replace(" ", "-")
                    assert f"(../{target}/SKILL.md#{anchor})" in text
                    assert f"## {title}" in phase.splitlines()
        assert f"`{target} PHASE MILESTONE [auto=true|auto=false]`" in phase


@pytest.mark.parametrize("provider", ["dvtm", "dvtp"])
def test_prove_lending(installed, provider):
    assert shutil.which("gnd"), "preinstall the pinned GND synth extra"
    plugin, project = installed(provider)
    example = project.parent / "public example"
    shutil.copytree(ROOT / "examples/prove-lending", example)
    tool = plugin / "skills/process-phase/scripts/phase_tool.py"
    work = project / "walkthrough"
    command = [sys.executable, "-B", example / "walkthrough.py", tool, work]

    def invoke(*args, code=0):
        result = subprocess.run([*command, *args], cwd=project, capture_output=True, text=True,
                                env=dict(os.environ, UV_OFFLINE="1", PYTHONPATH=""))
        assert result.returncode == code, (result.stdout, result.stderr)
        return result.stdout

    prepared = invoke()
    assert "expected deny, observed allow" in prepared and "7/7 detected" in prepared
    assert "withheld 6/7" in prepared and "ignore-branch survived" in prepared
    assert not list(work.rglob("*TESTLOCK.json"))
    invoke(code=1)
    raw = invoke("--approve-demo")
    assert "reference exit 0" in raw and "edited fixture exit 1" in raw
    assert "checkout=untested" in raw and "inadequate_measurement" in raw
    assert "empty" in raw and "unsupported" in raw
    locks = list(work.rglob("*TESTLOCK.json"))
    assert len(locks) == 1
    original = locks[0].read_bytes()
    invoke("--approve-demo", code=1)
    assert locks[0].read_bytes() == original
    trials = sorted((work / "trials/04").glob("EXP-*"))
    assert [json.loads((t / "manifest.json").read_bytes())["seed"] for t in trials] == [17, 29]
    for trial in trials:
        run_data = json.loads((trial / "execution.json").read_bytes())
        assert not run_data["truncated"] and run_data["seconds"] <= 30
        assert {x["class"] for x in json.loads((trial / "manifest.json").read_bytes())["cases"]
                if x["origin"] == "generated"} == {"conforming", "violating"}
        assert (trial / "controls.json").is_file()


@pytest.mark.parametrize("plugin", PLUGINS)
def test_startup_instructions(installed, plugin):
    package, _ = installed(plugin)
    text = (package / "skills/workflow-routing/SKILL.md").read_text()
    section = text.split("## Readiness setup and upgrade troubleshooting\n")[1].split("For a guard change")[0]
    for phrase in ("SessionStart", "DVT_READINESS_ROOT", "--sync-root", "DVT_EFFECTIVE_HANDLERS",
                   "DVT_READINESS_SESSION", "--decision decline", "--decision revoke", "unqualified"):
        assert phrase in section
    examples = [shlex.split(line) for line in section.splitlines() if line.startswith('"$P/bin/')]
    preview, apply, permission, resolve = examples
    assert [args[4] for args in examples] == ["preview", "apply", "permission", "resolve"]
    assert preview[5:] == apply[5:-2] and apply[-2:] == ["--approve", "TOKEN"]
    assert "--readiness" in preview and "--target" in preview
    for example in examples:
        assert example[:4] == ["$P/bin/dvt-python", "-I", "-B", "$P/skills/workflow-routing/scripts/setup.py"]
    for name in ("start-milestone", "process-milestone", "process-milestone-phase", "process-roadmap-phase"):
        guide = (package / "skills" / name / "SKILL.md").read_text()
        assert "SessionStart is disabled" in guide
        assert "Silence grants no authority or exemption from fresh evidence." in guide


def test_automatic_attribution_guidance():
    paths = [ROOT / "plugins" / plugin / "skills/coders/SKILL.md" for plugin in ("dvtp", "dvtm")]
    paths.extend(ROOT / "docs" / name for name in ("coders.html", "token-accounting.html"))
    for path in paths:
        guidance = re.sub(r"</?code>|`", "", path.read_text())
        for instruction in (
            "A marked workflow command anywhere in an inexact prompt earns project only, "
            "including a slash, at-sign, dollar sign or namespace form.",
            "A bare shipped command at the start also reserves the turn, "
            "even after list markers or decoration and even with bad arguments.",
            "Sentences opening with phase-tests or review-pr therefore earn project only.",
            "For branch credit, rephrase as Explain why phase-tests fail.",
            "Bare coders and components followed by prose are ordinary nouns.",
            "A namespace and skill separated by whitespace reserve a leading request. "
            "An unmarked mid-sentence mention such as the dvtm review-pr skill is ordinary prose.",
            "With the owner's approval and an existing hook pair",
            "usage_capture.py arm --auto --repo DIR --journal FILE",
            "Ordinary prompts use current approvals on the checked-out branch.",
            "Multiple eligible phases in one milestone, or a named phase awaiting its spec, earn milestone only.",
            "Unsupported workflow requests and missing or conflicting milestone evidence earn project only.",
            "cannot supply implementation evidence",
            "Branch credit requires the approval, plan, spec and any progress checkpoint to match the current commit.",
            "Review measurement changed even for manual-only checkouts.",
            "review_tool.py run ROUND --usage-journal REVIEW_FILE",
            "--abandon-open RUN_ID",
            "This records an interruption and leaves the assignment in place.",
            "including the pair used by a fallback launcher",
            "A stale 0.3.10 hook skips the separate automatic marker and can omit turns.",
            "Its reader cannot safely replay a turn it recorded from the legacy null binding.",
            "Before rollback, re-arm each such checkout with arm --auto using the supporting pair",
            "Valid measured history remains replayable.",
            "Migration neither repairs historical rows nor recovers omitted usage.",
            "an optional unscoped review runs without measurement and reports setup_unavailable.",
            "A review requiring capture refuses to launch.",
            "Journal replay does not establish native hook delivery.",
            "Optional --usage-journal capture needs a separate arm --role review assignment "
            "for the matching project and review worktree with an explicit milestone.",
            "Include a phase for phase credit.",
            "An implementation assignment also yields setup_unavailable and preserves the optional reviewer’s answer.",
            "native or governed attestation and record acceptance",
            "let the worker consume it first. Then run usage_capture.py restore",
            "Never call restore on a controller journal.",
        ):
            assert instruction in guidance, (path, instruction)

    for plugin in ("dvtp", "dvtm"):
        skills = ROOT / "plugins" / plugin / "skills"
        for path, evidence in (
            (skills / "process-roadmap-phase/references/verify.md", "NN-EVIDENCE/attestation.json"),
            (skills / "process-milestone-phase/SKILL.md", "evidence/phase-N/attestation.json"),
        ):
            guide = path.read_text().replace("`", "")
            order = [guide.index(phrase) for phrase in (
                evidence, "wait for all final checks, native or governed attestation and record acceptance",
                "let the worker consume it first", "Then run usage_capture.py restore --repo DIR --journal FILE "
                "--milestone NAME --phase phase-N --harness HARNESS --session SESSION_ID --completed RUN_ID",
                "Never call restore on a controller journal.",
                "Finalize from a terminal outside hooked prompts",
                "--abandon-open RUN_ID",
            )]
            assert order == sorted(order), path


@pytest.mark.parametrize("name", ["model.orm.yaml", "context.orm.yaml"])
def test_automatic_attribution_build(tmp_path, claude_build, name):
    builder, _ = claude_build
    model = tmp_path / ".devtools/automatic-usage" / name
    original = model.read_bytes()
    candidate = json.loads(original)
    atom = candidate["operations"][0]["preconditions"][0]["require"][0]
    atom["bind"]["reading"] = "fixture_reversal"
    model.write_text(json.dumps(candidate))
    path = Path("skills/coders/scripts/usage_capture.py")
    outputs = [tmp_path / path, *(tmp_path / "plugins" / side / path for side in PLUGINS)]
    frozen = outputs[0].read_bytes()
    assert run(tmp_path, builder, "--check").returncode == 1
    assert all(p.read_bytes() == frozen for p in outputs)
    assert run(tmp_path, builder).returncode == 0
    assert all(b"fixture_reversal" in p.read_bytes() for p in outputs)
    assert run(tmp_path, builder, "--check").returncode == 0
    model.write_bytes(original)
    assert run(tmp_path, builder).returncode == 0
    assert all(p.read_bytes() == frozen for p in outputs)


@pytest.mark.parametrize("side", SIDES)
def test_installed_repair_selection(side):
    skills = ROOT / "plugins" / side / "skills"
    for entry in ("process-milestone-phase", "process-phase"):
        folder = skills / entry
        guide = (folder / "references/verification-selection.md").read_text()
        repair = guide.split("## Verification during repairs\n", 1)[1].split("\n## ", 1)[0]
        text = " ".join(repair.split())
        assert "On each edit, run the direct tests" not in " ".join(guide.split())
        for rule in (
            "Even with `auto=true`, only the owner can authorize extra diagnostics at the limit.",
            "If the log is missing or incomplete, hold optional work",
            "Stop discretionary review when more than half the findings concern the previous repair",
            "status ROUND --finding-ids",
        ):
            assert rule in text, (side, entry, rule)
        assert "status ROUND --finding-ids" in (folder / "references/review-tool.md").read_text()
    assert "status ROUND --finding-ids" in (skills / "process-milestone/SKILL.md").read_text()
    for entry in ("process-milestone-phase", "process-roadmap-phase"):
        assert "verification-selection.md#verification-during-repairs" in (skills / entry / "SKILL.md").read_text()


def test_repair_schedule_replay(tmp_path):
    """Replay the installed worked example. The guide drives selection, never shell input."""
    from time import monotonic
    guide = (ROOT / "plugins/dvtm/skills/process-phase/references/verification-selection.md").read_text()
    schedules = re.findall(r"^\| (Base|Repair|Notes|Shared|Fixed) \| ([DM ]+) \| ([DM ]+) \|", guide, re.M)
    assert [row[0] for row in schedules] == ["Base", "Repair", "Notes", "Shared", "Fixed"]
    git(tmp_path, "init", "-q")
    (tmp_path / "test_read.py").write_text(
        "import unittest\nfrom reader import parse\nfrom shared import value\n"
        "def label(): return 'key=' + value\n"
        "class Contract(unittest.TestCase):\n"
        "    def test_reader(self): self.assertEqual(parse(value), 42)\n"
        "    def test_label(self): self.assertEqual(label(), 'key=42')\n")
    (tmp_path / "reader.py").write_text("def parse(v): return v\n")
    changes = [("shared.py", "value='42'"), ("reader.py", "def parse(v): return int(v)"),
               ("notes.md", "repair recorded"), ("shared.py", "value='042'"), ("shared.py", "value='42'")]
    heads = {}
    for (stage, _, _), (file, data) in zip(schedules, changes, strict=True):
        (tmp_path / file).write_text(data + "\n")
        commit(tmp_path, stage)
        heads[stage] = git(tmp_path, "rev-parse", "HEAD")
    assert git(tmp_path, "diff", "--name-only", heads["Repair"], heads["Notes"]) == "notes.md"
    commands = {"D": "test_read.Contract.test_reader", "M": "test_read"}
    for column, count in ((1, 7), (2, 5)):
        launches, failures = [], []
        elapsed = 0
        for row in schedules:
            stage = row[0]
            git(tmp_path, "checkout", "-q", "--detach", heads[stage])
            for action in row[column].split():
                start = monotonic()
                result = subprocess.run([sys.executable, "-B", "-m", "unittest", commands[action]],
                                        cwd=tmp_path, capture_output=True, text=True)
                elapsed += monotonic() - start
                launches.append((stage, action))
                if result.returncode:
                    failures.append((stage, re.findall(r"^FAIL: (\w+)", result.stderr, re.M)))
        assert failures == [("Base", ["test_reader"]), ("Shared", ["test_label"])]
        assert len(launches) == count
        assert ("Notes", "M") in launches and launches[-1] == ("Fixed", "M")
        if column == 2:
            assert ("Notes", "D") not in launches and ("Repair", "M") not in launches
        print(f"{count} serial launches, {elapsed:.3f}s in checks, no review wait")


def test_repair_resume_examples(tmp_path):
    """Restore the documented intervals and seat counts and verify each decision."""
    guide = (ROOT / "plugins/dvtm/skills/process-phase/references/verification-selection.md").read_text()
    rows = re.findall(r"^\| (default|\d+) \| (\d+)-(\d+) \| (\d+)-(\d+) \| (\d+)/(\d+) "
                      r"\| (\d+) \| (hold|continue) \| (stop|continue) \|", guide, re.M)
    assert len(rows) == 3
    log = tmp_path / "attempts"
    for limit, a, b, c, d, n, total, used, diagnostics, review in rows:
        log.write_text(json.dumps([limit, *map(int, (a, b, c, d, n, total))]))
        budget, start, end, left, right, repaired, findings = json.loads(log.read_text())
        charged = set(range(start, end)) | set(range(left, right))
        if budget == "default":
            budget = end - start
            charged = {minute for minute in charged if minute >= end}
        assert len(charged) == int(used)
        assert (len(charged) >= int(budget)) == (diagnostics == "hold")
        assert (2 * repaired > findings) == (review == "stop")
