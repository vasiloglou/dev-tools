"""Tests for the scripts a project runs after a sync: the phase state tool, the coder
pool, the component index and the phase-selection plugin. Each test works in a new project made by the sync."""
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from contextlib import contextmanager, nullcontext
from functools import cache
from pathlib import Path

import pytest
from fixture_git import git_path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("sync", ROOT / "devtools/sync.py")
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)
GIT = shutil.which("git")  # found once: a test that replaces PATH still needs the real one

ROADMAP = """# Roadmap

## Phase 1: Scan
- **Slug:** scan
- **Status:** not_started
- **Depends on:** none
- **Requirements:** REQ-CORE-001
- **Reuses:** nothing
- **Acceptance tests (written first):** `tests/acceptance/p01_scan/`

## Phase 2: Dupes
- **Slug:** dupes
- **Status:** not_started
- **Depends on:** 1
- **Requirements:** REQ-CORE-001
- **Reuses:** nothing
- **Acceptance tests (written first):** `tests/acceptance/p02_dupes/`

## Phase 3: Report
- **Slug:** report
- **Status:** not_started
- **Depends on:** 1
- **Requirements:** REQ-CORE-001
- **Reuses:** nothing
- **Acceptance tests (written first):** `tests/acceptance/p03_report/`

## Phase 4: Export
- **Slug:** export
- **Status:** not_started
- **Depends on:** 2, 3
- **Requirements:** REQ-CORE-001
- **Reuses:** nothing
- **Acceptance tests (written first):** `tests/acceptance/p04_export/`
"""


def new_project(tmp_path, *init, commit_checks_dest=None):
    """A project that took the skills, in a new repository made with `git init` and the arguments `init`."""
    root = tmp_path / "widget"
    (root / "src/widget").mkdir(parents=True)
    (root / "src/widget/__init__.py").write_text('"""widget."""\n')
    config = (ROOT / "examples/phase-project.devtools.toml").read_text().replace("myapp", "widget")
    # These fixtures commit deliberately invalid inputs to individual checkers.
    config = config.replace(', ".devtools/bin/dvt-python .devtools/commit-checks/scripts/install.py --after-sync"', "")
    if commit_checks_dest:
        config = config.replace('dest = ".devtools/commit-checks"', f'dest = "{commit_checks_dest}"')
        config = config.replace("phase_branch_check = true", "phase_branch_check = false")
    (root / ".devtools.toml").write_text(config)
    subprocess.run(["git", "init", "-q", "-b", "main", *init, str(root)], check=True)
    assert sync.main(["apply", "--project", str(root)]) == 0
    # These existing phase fixtures deliberately use the pre-adoption plan format.
    (root / ".devtools/gnd-adoption.json").write_text('{"version":1,"mode":"legacy"}')
    return root


@pytest.fixture
def project(tmp_path):
    return new_project(tmp_path)


def tool(project, *args, script=".claude/skills/process-phase/scripts/phase_tool.py"):
    env = {**os.environ, "XDG_CACHE_HOME": str(project.parent / "cache")}  # the index search keeps a cache there
    proc = subprocess.run([sys.executable, script, *args], cwd=project, capture_output=True, text=True, env=env)
    return proc.returncode, proc.stdout + proc.stderr


def phase(project, *args):
    code, out = tool(project, "--format", "json", *args)
    return code, json.loads(out)


def state(project, **values):
    path = project / ".planning/STATE.md"
    text = path.read_text()
    for key, value in values.items():
        line = next(l for l in text.splitlines() if l.startswith(key + ":"))
        text = text.replace(line, "%s: %s" % (key, value))
    path.write_text(text)


def commit(project):
    subprocess.run(["git", "add", "-A"], cwd=project, check=True)
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "x"],
                   cwd=project, check=True)


INDEX_CORPUS = ROOT / ".planning/milestones/required-component-index/notes/phase-1-corpus"
WORKFLOW_READER = ROOT / "plugins/dvtm/skills/components/scripts/components_index.py"


def index_fixture(tmp_path, *, update=False):
    inputs = INDEX_CORPUS / "inputs"
    root = tmp_path / "consumer"
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    shutil.copytree(inputs / ".devtools", root / ".devtools")
    shutil.copytree(inputs / "host", root / "host")
    docs = root / ".devtools/components"
    docs.mkdir()
    entry = (inputs / "entry.md").read_bytes()
    if update:
        shutil.copytree(inputs / "update/host", root / "host", dirs_exist_ok=True)
        entry += (inputs / "update/entry.md").read_bytes()
    (docs / "COMPONENTS.md").write_bytes(entry)
    subprocess.run([sys.executable, WORKFLOW_READER, "write"], cwd=root, check=True, capture_output=True)
    return root, docs, json.loads((inputs / ("update" if update else "") / "queries.json").read_bytes())


def inspect_fixture(root, code, cause, queries=None, *, reader=WORKFLOW_READER):
    cmd = [sys.executable, reader, "workflow-check", "--workflow", "milestone", "--target", "demo"]
    if queries is not None:
        cmd.append("--verify-stdin")
    result = subprocess.run(cmd, cwd=root, input=json.dumps(queries).encode(), capture_output=True)
    assert result.returncode == code and not result.stderr, result.stdout + result.stderr
    response = json.loads(result.stdout)
    assert response["cause"] == cause, response
    return response


def test_planning_snapshot_missing_only_extra(tmp_path):
    root, _, queries = index_fixture(tmp_path)
    stub = root / "host/types.pyi"
    stub.touch()
    (root / ".devtools/ontology-policy.json").write_text('{"mode":"advisory"}')
    commit(root)
    git_in(root, "config", "--local", "devtools.componentPlanningBase", git_in(root, "rev-parse", "HEAD"))
    stub.unlink()
    inspect_fixture(root, 2, "ambiguous_scope", queries)


def test_workflow_planning_snapshot(tmp_path):
    root, docs, queries = index_fixture(tmp_path)
    extra = root / "archive.py"
    extra.write_text("report = 1\n")
    stub = root / "host/types.pyi"
    stub.touch()
    (root / ".devtools/ontology-policy.json").write_text('{"mode":"advisory"}')
    commit(root)
    inspect_fixture(root, 2, "ambiguous_scope")
    key = "devtools.componentPlanningBase"
    git_in(root, "config", "--local", key, git_in(root, "rev-parse", "HEAD"))
    inspect_fixture(root, 3, "missing_proof")
    peer = tmp_path / "linked"
    git_in(root, "worktree", "add", "--detach", str(peer), "HEAD")
    inspect_fixture(root, 2, "ambiguous_scope")
    inspect_fixture(peer, 2, "ambiguous_scope")
    git_in(root, "worktree", "remove", str(peer))
    baseline = docs / "unassigned-baseline.txt"
    baseline.touch()
    inspect_fixture(root, 2, "ambiguous_scope", queries)
    baseline.unlink()
    inspect_fixture(root, 0, "verified", queries)
    inspect_fixture(root, 0, "verified")
    git_in(root, "update-index", "--assume-unchanged", extra.name)
    extra.write_text("report = 2\n")
    inspect_fixture(root, 2, "ambiguous_scope")
    extra.write_text("report = 1\n")
    (root / "new.py").touch()
    inspect_fixture(root, 2, "ambiguous_scope")
    git_in(root, "add", "new.py")
    inspect_fixture(root, 2, "ambiguous_scope")
    commit(root)
    inspect_fixture(root, 2, "ambiguous_scope")
    git_in(root, "config", "--local", key, git_in(root, "rev-parse", "HEAD"))
    inspect_fixture(root, 2, "ambiguous_scope")  # A committed proof precludes this option.


def alias_reader(root, monkeypatch, script=WORKFLOW_READER):
    monkeypatch.chdir(root)
    spec = importlib.util.spec_from_file_location("reader", script)
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    return reader


@pytest.mark.parametrize("provider", ["dvtp", "dvtm"])
def test_workflow_directory_alias(tmp_path, monkeypatch, provider):
    root, docs, queries = index_fixture(tmp_path)
    script = ROOT / f"plugins/{provider}/skills/components/scripts/components_index.py"
    reader = alias_reader(root, monkeypatch, script)
    proof = docs / "verification.json"
    expected = ["host/__init__.py", "host/greet.py"]
    assert reader.workflow_scope(root) == (expected, {})
    inspect_fixture(root, 0, "verified", queries, reader=script)
    original = proof.read_bytes()
    link = root / ".claude/skills/greet"
    link.parent.mkdir(parents=True)
    link.symlink_to("../../host")
    commit(root)
    assert inspect_fixture(root, 0, "verified", queries, reader=script)["action"] == "Ready"
    saved = proof.read_bytes()
    assert saved != original
    case, = json.loads(saved)["cases"]
    assert case["observed_positive"] == ["host.greeting"] and case["observed_negative"] == []
    bindings = {".claude/skills/greet": hashlib.sha256(b"../../host").hexdigest()}
    assert reader.workflow_scope(root) == (expected, bindings)
    for _ in range(2):
        for query, hits in [("welcome visitor", ["host.greeting"]), ("rotate bitmap", [])]:
            result = run_index(root, "search", "--workflow", "milestone", "--target", "demo", query, script=script)
            assert result.returncode == 0, result
            assert re.findall(r"^component ([^:]+):", result.stdout, re.M) == hits
    assert proof.read_bytes() == saved and not git_in(root, "status", "--short", "--", "host")
    (root / "guide").mkdir()
    (root / "guide/README.md").touch()
    for name in ("one", "two"):
        (root / name).symlink_to("guide")
        bindings[name] = hashlib.sha256(b"guide").hexdigest()
    git_in(root, "add", "-A")
    (root / ".gitignore").write_text("guide/\n")
    assert reader.workflow_scope(root) == (expected, bindings)
    inspect_fixture(root, 3, "stale_proof", reader=script)
    inspect_fixture(root, 0, "verified", queries, reader=script)
    assert proof.read_bytes() != saved


def planning_archive(root, docs, reader, *, archive=".history/milestones/demo/evidence", pin=None, shell_only=False):
    folder = root / archive
    names = ["check.sh"] if shell_only else ["Demo.java", "check.sh", "inspect.py"]
    members = []
    for name in names:
        path = folder if folder.suffix == ".sh" else folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"")
        members.append(path.relative_to(root).as_posix())
    inventory = members if pin else [[name, hashlib.sha256(b"").hexdigest()] for name in members]
    row = dict(root=archive, reason="retained evidence", inventory_sha256=reader.index_digest(inventory))
    if pin:
        row["pin"] = pin
    ruling = docs / "archive.json"
    ruling.write_bytes(reader.wire(dict(version=1, owner="demo", decision="exclude", **row)))
    row.update(ruling=ruling.relative_to(root).as_posix(), ruling_sha256=hashlib.sha256(ruling.read_bytes()).hexdigest())
    scope = docs / "scope.json"
    scope.write_bytes(reader.wire(dict(version=1, exclusions=[row])))
    approval = json.dumps(dict(owner="demo", scope_sha256=hashlib.sha256(scope.read_bytes()).hexdigest()))
    git_in(root, "config", "--local", "devtools.componentScopeApproval", approval)
    return folder


@pytest.mark.parametrize("provider", ["dvtm", "dvtp"])
def test_approved_planning_archive(tmp_path, monkeypatch, provider):
    root, docs, queries = index_fixture(tmp_path)
    script = ROOT / f"plugins/{provider}/skills/components/scripts/components_index.py"
    reader = alias_reader(root, monkeypatch, script)
    archive = planning_archive(root, docs, reader)
    proof = docs / "verification.json"
    link = root / ".planning"
    # Retargeting later changes just the link, leaving both candidate trees intact.
    (root / "other/milestones").mkdir(parents=True)
    (root / "other/milestones/readme.md").touch()
    commit(root)
    modules, authority = reader.workflow_scope(root)
    assert modules == ["host/__init__.py", "host/greet.py"]
    for linked in (False, True):
        if linked:
            link.symlink_to(".history")
            commit(root)
            inspect_fixture(root, 3, "stale_proof", reader=script)
            authority[".planning"] = hashlib.sha256(b".history").hexdigest()
        assert inspect_fixture(root, 0, "verified", queries, reader=script)["action"] == "Ready"
        assert reader.workflow_scope(root) == (modules, authority)
        for query, expected in [("welcome visitor", ["host.greeting"]), ("rotate bitmap", [])]:
            result = run_index(root, "search", "--workflow", "milestone", "--target", "demo", query, script=script)
            assert result.returncode == 0, result
            assert re.findall(r"^component ([^:]+):", result.stdout, re.M) == expected
    before = proof.read_bytes()
    for path in [archive / "check.sh", docs / "archive.json"]:
        original = path.read_bytes()
        path.write_bytes(original + b"\n")
        inspect_fixture(root, 2, "ambiguous_scope", queries, reader=script)
        path.write_bytes(original)
    sibling = archive.with_name(archive.name + "-extra.py")
    sibling.touch()
    assert sibling.name in inspect_fixture(root, 2, "ambiguous_scope", queries, reader=script)["recovery"]
    sibling.unlink()
    key = "devtools.componentScopeApproval"
    approval = git_in(root, "config", "--get", key)
    git_in(root, "config", "--unset", key)
    inspect_fixture(root, 2, "ambiguous_scope", queries, reader=script)
    git_in(root, "config", key, approval)
    link.unlink()
    link.symlink_to("other")
    inspect_fixture(root, 2, "unsafe_path", queries, reader=script)
    git_in(root, "add", ".planning")
    inspect_fixture(root, 3, "stale_proof", reader=script)
    assert proof.read_bytes() == before
    inspect_fixture(root, 0, "verified", queries, reader=script)
    assert proof.read_bytes() != before
    assert reader.workflow_scope(root)[0] == modules


@pytest.mark.parametrize("provider", ["dvtm", "dvtp"])
@pytest.mark.parametrize("case", [
    "paths", "other-link", "second-link", "nested-link", "phases", "milestone", "file",
    "source-above", "source-equal", "source-below",
])
def test_approved_planning_archive_guards(tmp_path, monkeypatch, case, provider):
    root, docs, _ = index_fixture(tmp_path)
    script = ROOT / f"plugins/{provider}/skills/components/scripts/components_index.py"
    reader = alias_reader(root, monkeypatch, script)
    base = ".history/milestones/demo"
    name = {"phases": ".history/phases/01/result", "milestone": base, "file": base + "/check.sh"}.get(case, base + "/out")
    folder = planning_archive(root, docs, reader, archive=name, pin="paths" if case == "paths" else None, shell_only=True)
    if case.startswith("source-"):
        source = {"source-above": folder.parent, "source-equal": folder, "source-below": folder / "app"}[case]
        source.mkdir(exist_ok=True)
        (source / "README.md").touch()
        settings = root / ".devtools/components_index.settings.json"
        data = json.loads(settings.read_bytes())
        data["extra_source_dirs"] = [source.relative_to(root).as_posix()]
        settings.write_text(json.dumps(data))
    refused = ".planning"
    if case == "nested-link":
        refused = "docs/.planning"
        (root / "docs").mkdir()
        (root / refused).symlink_to("../.history")
    elif case != "other-link":
        (root / ".planning").symlink_to(".history")
    if case in ("other-link", "second-link"):
        refused = "mirror"
        (root / "mirror").symlink_to(".history")
    commit(root)
    before = (docs / "scope.json").read_bytes()
    workflow = "phase" if case == "phases" else "milestone"
    check = run_index(root, "workflow-check", "--workflow", workflow, "--target", "demo", script=script)
    assert check.returncode == 2 and json.loads(check.stdout)["cause"] == "unsafe_path", check
    assert f"at {refused}," in json.loads(check.stdout)["recovery"]
    result = run_index(root, "scope-refresh", script=script)
    assert result.returncode == 2 and f"unsafe_path at {refused};" in result.stderr, result
    assert (docs / "scope.json").read_bytes() == before
    assert not (docs / "verification.json").exists()


@pytest.mark.parametrize("provider", ["dvtm", "dvtp"])
def test_approved_planning_archive_refresh(tmp_path, monkeypatch, provider):
    root, docs, queries = index_fixture(tmp_path)
    script = ROOT / f"plugins/{provider}/skills/components/scripts/components_index.py"
    reader = alias_reader(root, monkeypatch, script)
    archive = planning_archive(root, docs, reader, archive=".plans/milestones/old/notes/run-2")
    (root / ".planning").symlink_to(".plans")
    commit(root)
    (archive / "check.sh").write_text("echo ok\n")
    inspect_fixture(root, 2, "ambiguous_scope", queries, reader=script)
    result = run_index(root, "scope-refresh", script=script)
    assert result.returncode == 0 and "refreshed .plans/milestones/old/notes/run-2" in result.stdout
    commit(root)
    inspect_fixture(root, 2, "ambiguous_scope", queries, reader=script)
    digest = hashlib.sha256((docs / "scope.json").read_bytes()).hexdigest()
    git_in(root, "config", "devtools.componentScopeApproval", json.dumps(dict(owner="demo", scope_sha256=digest)))
    inspect_fixture(root, 0, "verified", queries, reader=script)


@pytest.mark.skipif("DVT_GND_ALIAS_TREE" not in os.environ, reason="requires the pinned GND checkout")
def test_pinned_gnd_alias_replay(monkeypatch):
    root = Path(os.environ["DVT_GND_ALIAS_TREE"]).resolve(strict=True)
    assert git_in(root, "rev-parse", "HEAD") == "b6a9f8817d73c5357795917ce5cc964c14c7130a"
    assert not git_in(root, "status", "--porcelain", "--untracked-files=all")
    reader = alias_reader(root, monkeypatch)
    expected = {".planning": hashlib.sha256(b".gnd-planning").hexdigest()}
    for client in (".codex", ".claude"):
        links = [p for p in (root / client / "skills").iterdir() if p.is_symlink()]
        assert len(links) == 36
        for link in links:
            target = f"../../src/gnd/skills/{link.name}"
            assert os.readlink(link) == target
            expected[link.relative_to(root).as_posix()] = hashlib.sha256(target.encode()).hexdigest()
    observed = {}
    decide = reader.directory_aliases

    def collect(*args):
        aliases, bindings = decide(*args)
        observed.update(bindings)
        return aliases, bindings

    monkeypatch.setattr(reader, "directory_aliases", collect)
    companion = ".claude/skills/components/scripts/python_reach.py"
    with pytest.raises(reader.IndexHold, match=re.escape(companion)):
        reader.workflow_scope(root)
    assert observed == expected
    for target in ("duckdb-derivations/phase-05", "pyrel-derivations", "souffle-derivations"):
        result = run_index(root, "workflow-check", "--workflow", "milestone", "--target", target,
                           script=WORKFLOW_READER)
        assert result.returncode == 2, result
        hold = json.loads(result.stdout)
        assert hold["cause"] == "ambiguous_scope" and companion in hold["recovery"], hold
    assert not git_in(root, "status", "--porcelain", "--untracked-files=all")


@pytest.mark.parametrize("case", [
    "absolute", "escape", "backtrack", "chain", "broken", "self", "cycle", "ancestor", "nested", "gitlink",
    "root", "source-parent", "inside", "catalog", "catalog-parent", "evidence", "output", "under-catalog",
    "empty", "untracked-only", "ignored-only", "missing-member", "redirected-member", "excluded", "above-exclusion",
    "nested-tracked", "nested-file", "hidden-gitlink", "git-dir",
    "in-exclusion", "under-target", "beside", "file", "metadata",
])
def test_workflow_directory_alias_guard(tmp_path, case):
    root, docs, queries = index_fixture(tmp_path)
    if case in ("excluded", "above-exclusion", "in-exclusion"):
        inputs = INDEX_CORPUS / "inputs"
        shutil.copytree(inputs / "scope", root, dirs_exist_ok=True)
        git_in(root, "config", "devtools.componentScopeApproval", (inputs / "scope-approval.json").read_text().strip())
    commit(root)
    inspect_fixture(root, 0, "verified", queries)
    proof = docs / "verification.json"
    before = proof.read_bytes()
    link, target = root / "alias", "host"
    cause = "unsafe_path"
    if case in ("absolute", "escape", "backtrack", "broken", "self", "catalog", "catalog-parent", "excluded",
                "above-exclusion"):
        target = {"absolute": str(root / "host"), "escape": "../consumer/host", "backtrack": "host/../host",
                  "broken": "missing", "self": "alias", "catalog": ".devtools/components",
                  "catalog-parent": ".devtools", "excluded": "vendor/mirror", "above-exclusion": "vendor"}[case]
    elif case in ("chain", "cycle"):
        (root / "other").symlink_to("alias" if case == "cycle" else "host")
        target = "other"
    elif case == "ancestor":
        (root / "parent").mkdir()
        link, target = root / "parent/link", "."
    elif case in ("nested", "gitlink", "hidden-gitlink"):
        target = "tests/nested" if case == "hidden-gitlink" else "nested"
        (root / target).mkdir(parents=True)
        if case == "nested":
            git_in(root, "init", "-q", "nested")
        else:
            git_in(root, "update-index", "--add", "--cacheinfo", "160000," + git_in(root, "rev-parse", "HEAD") + "," + target)
    elif case in ("nested-tracked", "nested-file"):
        target = "guide"
        (root / target).mkdir()
        (root / "guide/a.md").touch()
        git_in(root, "add", "guide")
        if case == "nested-tracked":
            git_in(root, "init", "-q", "guide")
        else:
            (root / "guide/.git").write_text("gitdir: ../.git\n")
    elif case == "git-dir":
        target = ".git"
    elif case in ("root", "source-parent"):
        (root / "host").rename(root / "real")
        link, target = root / "host", "real"
        if case == "source-parent":
            (root / ".devtools/components_index.settings.json").write_text(
                json.dumps({"package_dir": "host/src", "docs_dir": ".devtools/components"}))
    elif case in ("inside", "under-catalog", "in-exclusion"):
        parent = {"inside": root / "host", "under-catalog": docs, "in-exclusion": root / "vendor/mirror"}[case]
        (root / "guide").mkdir()
        (root / "guide/a.md").touch()
        git_in(root, "add", "guide")
        link, target = parent / "link", os.path.relpath(root / "guide", parent)
    elif case in ("evidence", "output"):
        link = proof if case == "evidence" else docs / "graph.md"
        link.rename(root / "saved.md")
        target = "../../host"
    elif case in ("empty", "untracked-only", "ignored-only", "missing-member", "redirected-member"):
        target = "guide"
        (root / target).mkdir()
        member = root / "guide/info.md"
        if case != "empty":
            member.touch()
        if case == "ignored-only":
            (root / ".gitignore").write_text("guide/\n")
        if case in ("missing-member", "redirected-member"):
            git_in(root, "add", "guide")
            member.unlink()
            if case == "redirected-member":
                member.symlink_to("../host/greet.py")
    elif case in ("under-target", "beside"):
        if case == "under-target":
            target = "guide"
            (root / target).mkdir()
            (root / "guide/a.md").touch()
            git_in(root, "add", "guide")
        extra = root / ("guide/extra.py" if case == "under-target" else "extra.py")
        extra.touch()
        cause = "ambiguous_scope"
    elif case in ("file", "metadata"):
        link, target = root / ("alias.py" if case == "file" else "info"), "host/greet.py"
    link.symlink_to(target)
    git_in(root, "add", "--", str(link))
    if case == "metadata":
        inspect_fixture(root, 0, "verified")
    else:
        expected = {"under-target": "guide/extra.py", "beside": "extra.py"}.get(case, link.relative_to(root).as_posix())
        assert expected in inspect_fixture(root, 2, cause, queries)["recovery"]
    if case in ("evidence", "output"):
        assert link.is_symlink() and os.readlink(link) == target
        link.unlink()
        (root / "saved.md").rename(link)
    assert proof.read_bytes() == before


@pytest.mark.parametrize("name", ["alias.py", "next.js", "tools.sh"])
def test_workflow_directory_alias_suffix(tmp_path, name):
    root, docs, queries = index_fixture(tmp_path)
    link = root / ".claude/skills" / name
    link.parent.mkdir(parents=True)
    link.symlink_to("../../host")
    git_in(root, "add", "-A")
    inspect_fixture(root, 0, "verified", queries)
    before = (docs / "verification.json").read_bytes()
    link.unlink()
    link.symlink_to("../../host/greet.py")
    git_in(root, "add", "-A")
    assert name in inspect_fixture(root, 2, "unsafe_path", queries)["recovery"]
    assert (docs / "verification.json").read_bytes() == before


@pytest.mark.parametrize("target", [".git", "tests/nested"])
def test_workflow_directory_alias_stops_at_boundary(tmp_path, monkeypatch, target):
    root, _, _ = index_fixture(tmp_path)
    commit(root)
    if target != ".git":
        (root / target).mkdir(parents=True)
        git_in(root, "update-index", "--add", "--cacheinfo", "160000," + git_in(root, "rev-parse", "HEAD") + "," + target)
    (root / "alias").symlink_to(target)
    git_in(root, "add", "alias")
    reader = alias_reader(root, monkeypatch)
    is_directory = Path.is_dir

    def check_directory(path):
        assert path != root / target, "looked inside a known repository boundary"
        return is_directory(path)

    monkeypatch.setattr(Path, "is_dir", check_directory)
    with pytest.raises(reader.IndexHold, match="^alias$") as hold:
        reader.workflow_scope(root)
    assert hold.value.cause == "unsafe_path"


@pytest.mark.parametrize("mutation", ["link", "parent"])
def test_workflow_directory_alias_recheck(tmp_path, monkeypatch, mutation):
    root, docs, queries = index_fixture(tmp_path)
    reader = alias_reader(root, monkeypatch)
    link = root / "client/skill"
    link.parent.mkdir()
    link.symlink_to("../host")
    commit(root)
    proof = docs / "verification.json"
    verify = reader.verify_probes

    def switch(*args):
        result = verify(*args)
        if mutation == "link":
            link.unlink()
            link.symlink_to("../host/")
        else:
            link.parent.rename(root / "moved")
            link.parent.symlink_to("moved")
        return result

    monkeypatch.setattr(reader, "verify_probes", switch)
    result, code = reader.workflow_index(root, workflow="milestone", target="demo", probes=queries)
    assert code == 2 and result["cause"] == "write_conflict"
    assert not proof.exists() and not list(docs.glob(".verification-*"))


def test_workflow_directory_alias_views(tmp_path, monkeypatch):
    root, docs, queries = index_fixture(tmp_path)
    proof = docs / "verification.json"
    link = root / "greet"
    (root / "guide").mkdir()
    (root / "guide/index.md").touch()
    git_in(root, "add", "-A")
    inspect_fixture(root, 0, "verified", queries)
    original = proof.read_bytes()
    link.symlink_to("host")
    assert "greet" in inspect_fixture(root, 2, "unsafe_path", queries)["recovery"]
    assert proof.read_bytes() == original
    spec = importlib.util.spec_from_file_location("checks", ROOT / "skills/commit-checks/scripts/check.py")
    checks = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checks)
    observed = []

    def inspect_view(view, env, parent, paths, staged, sha, merge):
        inspect_fixture(view, 0, "verified")
        observed.append(os.readlink(view / "greet") if (view / "greet").is_symlink() else None)
        return 0

    monkeypatch.setattr(checks, "check_view", inspect_view)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_AUTHOR_NAME="Fixture", GIT_COMMITTER_NAME="Fixture",
               GIT_AUTHOR_EMAIL="t@example.com", GIT_COMMITTER_EMAIL="t@example.com")
    parent = ""
    history = []
    for i, target in enumerate(("host", "guide", None)):
        if i:
            link.unlink()
            if target:
                link.symlink_to(target)
            before = proof.read_bytes()
            assert "greet" in inspect_fixture(root, 2, "unsafe_path", queries)["recovery"]
            assert proof.read_bytes() == before
        git_in(root, "add", "-A")
        inspect_fixture(root, 3, "stale_proof")
        inspect_fixture(root, 0, "verified", queries)
        git_in(root, "add", "-A")
        if target:
            link.unlink()
        link.symlink_to("../outside")
        (root / "guide").rename(root / "moved")
        (tmp_path / f"staged-{i}").mkdir()
        assert checks.snapshot(root, Path(), tmp_path / f"staged-{i}", env, True, "", parent, False) == 0
        assert observed.pop() == target
        link.unlink()
        if target:
            link.symlink_to(target)
        (root / "moved").rename(root / "guide")
        git_in(root, "commit", "-qm", str(i))
        revision = git_in(root, "rev-parse", "HEAD")
        history.append((revision, parent, target))
        parent = revision
    assert proof.read_bytes() == original
    (root / "guide").rename(root / "moved")
    link.symlink_to("../outside")
    git_in(root, "add", "-A")
    for revision, parent, target in history:
        (tmp_path / revision).mkdir()
        assert checks.snapshot(root, Path(), tmp_path / revision, env, False, revision, parent, False) == 0
        assert observed.pop() == target
    link.unlink()
    link.symlink_to("host")
    git_in(root, "add", "-A")
    inspect_fixture(root, 0, "verified", queries)
    with (root / "host/greet.py").open("a") as stream:
        stream.write("\n# revised\n")
    assert run_index(root, "write", script=WORKFLOW_READER).returncode == 0
    inspect_fixture(root, 3, "stale_proof")
    inspect_fixture(root, 0, "verified", queries)
    before = proof.read_bytes()
    oid = git_in(root, "rev-parse", ":greet")
    git_in(root, "update-index", "--force-remove", "greet")
    subprocess.run([GIT, "update-index", "--index-info"], cwd=root, check=True,
                   input=f"120000 {oid} 2\tgreet\n120000 {oid} 3\tgreet\n", text=True)
    assert "greet" in inspect_fixture(root, 2, "unsafe_path", queries)["recovery"]
    assert proof.read_bytes() == before


@pytest.mark.parametrize("case", ["scope", "queries", "coverage", "entries", "boundaries", "delivery", "empty"])
def test_workflow_index_verification(tmp_path, case):
    root, docs, queries = index_fixture(tmp_path, update=case == "queries")
    inputs = INDEX_CORPUS / "inputs"
    proof = docs / "verification.json"

    def write():
        subprocess.run([sys.executable, WORKFLOW_READER, "write"], cwd=root, check=True, capture_output=True)

    if case == "scope":
        shutil.copytree(inputs / "scope", root, dirs_exist_ok=True)
        commit(root)
        (root / ".gitignore").write_text("vendor/mirror/\n")
        (root / "vendor/mirror/ignored.py").write_text("ignored = True\n")
        inspect_fixture(root, 2, "ambiguous_scope")
        approval = (inputs / "scope-approval.json").read_text().strip()
        key = "devtools.componentScopeApproval"
        def approve(value):
            subprocess.run(["git", "config", "--local", "--replace-all", key, value], cwd=root, check=True)

        approve(json.dumps(json.loads(approval), indent=2))
        inspect_fixture(root, 0, "verified", queries)
        inventory = json.loads((INDEX_CORPUS / "answers/mirror-inventory.json").read_bytes())
        inventory["files"] = [[p, hashlib.sha256((root / p).read_bytes()).hexdigest()] for p, _ in inventory["files"]]
        expected = json.loads((INDEX_CORPUS / "answers/mirror-verification.json").read_bytes())
        raw = (json.dumps(inventory, sort_keys=True, separators=(",", ":")) + "\n").encode()
        expected["inventory_sha256"] = hashlib.sha256(raw).hexdigest()
        assert json.loads(proof.read_bytes()) == expected
        before = proof.read_bytes()
        mirror = root / "vendor/mirror/x.py"
        original = mirror.read_bytes()
        mirror.write_bytes(original + b"\n")
        inspect_fixture(root, 2, "ambiguous_scope", queries)
        mirror.write_bytes(original)
        ruling = root / "decisions/mirror.json"
        ruling_bytes = ruling.read_bytes()
        ruling.write_bytes(ruling_bytes + b"\n")
        subprocess.run(["git", "add", "--", "decisions/mirror.json"], cwd=root, check=True)
        ruling.write_bytes(ruling_bytes)
        inspect_fixture(root, 2, "ambiguous_scope")
        subprocess.run(["git", "restore", "--staged", "--", "decisions/mirror.json"], cwd=root, check=True)
        subprocess.run(["git", "config", "--local", "--add", key, approval], cwd=root, check=True)
        inspect_fixture(root, 2, "ambiguous_scope")
        approve(approval)
        for filename, cause in [("client.TS", "unsupported_source"), ("unknown.py", "ambiguous_scope")]:
            path = root / filename
            path.touch()
            assert filename in inspect_fixture(root, 2, cause)["recovery"]
            path.unlink()
        mirror.unlink()
        mirror.symlink_to(root / "host/greet.py")
        inspect_fixture(root, 2, "unsafe_path")
        assert proof.read_bytes() == before
    elif case == "queries":
        inspect_fixture(root, 3, "missing_proof")
        inspect_fixture(root, 0, "verified", queries)
        before = proof.read_bytes()
        cases = queries["cases"]
        for invalid in [cases[:1], cases + cases[:1], [dict(cases[0], positive="say hello"), cases[1]]]:
            inspect_fixture(root, 2, "invalid_probes", dict(version=1, cases=invalid))
            assert proof.read_bytes() == before
        orphan = docs / "modules/old.md"
        orphan.write_text("Old page\n")
        inspect_fixture(root, 2, "invalid_output", queries)
        assert proof.read_bytes() == before
        orphan.unlink()
        changed = json.loads(before)
        changed["cases"][0]["observed_negative"] = ["host.greeting"]
        proof.write_text(json.dumps(changed))
        inspect_fixture(root, 3, "stale_proof")
        changed["extra"] = True
        proof.write_text(json.dumps(changed))
        inspect_fixture(root, 2, "invalid_evidence", queries)
        assert json.loads(proof.read_bytes()) == changed
    elif case == "entries":
        catalog = docs / "COMPONENTS.md"
        catalog.write_text(catalog.read_text().replace("personalized greeting", "personalized todo greeting"))
        write()
        inspect_fixture(root, 3, "missing_proof")
        inspect_fixture(root, 0, "verified", queries)
        catalog.write_text(catalog.read_text().replace("host/greet.py", "host/distribution not installed.py"))
        inspect_fixture(root, 3, "entry_gap")
        inspect_fixture(root, 2, "invalid_entry", queries)
        (docs / "external.toml").write_text('[dvt_absent_fixture]\nmodules = ["absent_fixture"]\n')
        inspect_fixture(root, 2, "missing_dependency")
        (docs / "external.toml").unlink()
        catalog.unlink()
        catalog.mkdir()
        inspect_fixture(root, 2, "unsafe_path")
        catalog.rmdir()
        catalog.write_bytes((inputs / "entry.md").read_bytes())
        for folder in ("modules", "external"):
            page = docs / folder / "directory.md"
            page.mkdir(parents=True)
            inspect_fixture(root, 2, "unsafe_path")
            page.rmdir()
    elif case == "boundaries":
        commit(root)
        nested = root / "vendor"
        git_in(root, "init", "-q", str(nested))
        (nested / "app.py").touch()
        inspect_fixture(root, 2, "ambiguous_scope")
        shutil.rmtree(nested)
        git_in(root, "update-index", "--add", "--cacheinfo", "160000," + git_in(root, "rev-parse", "HEAD") + ",vendor")
        inspect_fixture(root, 2, "ambiguous_scope")
    elif case == "delivery":
        origin = "skills/components/scripts/ontology_snapshot.py"
        local = root / "vendor/ontology_snapshot.py"
        local.parent.mkdir()
        local.write_bytes((ROOT / origin).read_bytes())
        def receipt(source):
            (root / ".devtools.toml").write_text(f'[[sync]]\nsource = "{source}"\ndest = "vendor"\n')
            row = dict(origin=source + "/" + local.name, sha256=hashlib.sha256(local.read_bytes()).hexdigest())
            (root / ".devtools-receipt.json").write_text(json.dumps({"files": {"vendor/" + local.name: row}}))
        receipt("unknown/scripts")
        inspect_fixture(root, 2, "ambiguous_scope")
        receipt("skills/components/scripts")
        inspect_fixture(root, 3, "missing_proof")
        local.write_bytes(local.read_bytes() + b"# local\n")
        receipt("skills/components/scripts")
        inspect_fixture(root, 2, "ambiguous_scope")
    elif case == "coverage":
        (root / "host/new.py").touch()
        settings = root / ".devtools/components_index.settings.json"
        settings.write_text(json.dumps(dict(json.loads(settings.read_bytes()), allow_baseline=True)))
        (docs / "unassigned-baseline.txt").write_text("host/new.py\n")
        write()
        subprocess.run([sys.executable, WORKFLOW_READER, "--check", "--strict"], cwd=root, check=True)
        inspect_fixture(root, 3, "unassigned")
        inspect_fixture(root, 2, "invalid_entry", queries)
        assert not proof.exists()
    else:
        shutil.rmtree(root / "host")
        (docs / "COMPONENTS.md").unlink()
        (root / ".devtools/components_index.settings.json").unlink()
        docs = root / "docs/components"
        (root / "tests").mkdir()
        (root / "tests/example.py").touch()
        (root / "project.toml").touch()
        docs.parent.mkdir(exist_ok=True)
        docs.touch()
        inspect_fixture(root, 2, "unsafe_path")
        docs.unlink()
        inspect_fixture(root, 3, "missing_catalog")
        write()
        queries = dict(version=1, cases=[dict(component=None, positive=None, negative="rotate bitmap")])
        for folder in ("modules", "external"):
            path = docs / folder
            if path.exists():
                path.rmdir()
            path.touch()
            inspect_fixture(root, 2, "unsafe_path", queries)
            path.unlink()
        inspect_fixture(root, 0, "verified", queries)
        assert (docs / "graph.md").is_file()
        row, = json.loads((docs / "verification.json").read_bytes())["cases"]
        assert row["observed_positive"] == row["observed_negative"] == []
        inspect_fixture(root, 0, "verified")


@pytest.mark.parametrize("term", ["positive", "negative"])
def test_workflow_index_probe_collision(tmp_path, term):
    root, docs, queries = index_fixture(tmp_path, update=term == "positive")
    inspect_fixture(root, 0, "verified", queries)
    before = (docs / "verification.json").read_bytes()
    inputs = INDEX_CORPUS / "inputs/update"
    catalog = docs / "COMPONENTS.md"
    if term == "negative":
        shutil.copytree(inputs / "host", root / "host", dirs_exist_ok=True)
        catalog.write_text(catalog.read_text() + (inputs / "entry.md").read_text())
        queries = json.loads((inputs / "queries.json").read_bytes())
        queries["cases"][1]["negative"] = "compress archive"
    else:
        (root / "host/report.py").touch()
        catalog.write_text(catalog.read_text() + entry("host.report", "Print reports.", "host/report.py"))
        queries["cases"].append(dict(component="host.report", positive="print reports", negative="compress archive"))

    greeting = queries["cases"][0]
    catalog.write_text(catalog.read_text().replace("- verbs: display fare", "- verbs: " + greeting[term] + ", display fare"))
    assert run_index(root, "write", script=WORKFLOW_READER).returncode == 0
    inspect_fixture(root, 3, "stale_proof")
    inspect_fixture(root, 2, "probe_failed", queries)
    greeting[term] = "say hello" if term == "positive" else "encrypt socket"
    if term == "positive":
        # The new report did not win. Only a change to the winning fare component qualifies.
        inspect_fixture(root, 2, "invalid_probes", queries)
        with (root / "host/fare.py").open("a") as stream:
            stream.write("\n")
        assert run_index(root, "write", script=WORKFLOW_READER).returncode == 0
    other = "negative" if term == "positive" else "positive"
    original = greeting[other]
    greeting[other] = "compress archive" if other == "negative" else "say hello"
    inspect_fixture(root, 2, "invalid_probes", queries)
    greeting[other] = original
    assert (docs / "verification.json").read_bytes() == before
    inspect_fixture(root, 0, "verified", queries)
    inspect_fixture(root, 0, "verified")


def test_workflow_index_adoption(tmp_path):
    root, docs, queries = index_fixture(tmp_path)
    inputs = INDEX_CORPUS / "inputs"
    (root / ".planning/milestones/demo").mkdir(parents=True)
    lookup = root / "host/lookup.py"
    lookup.write_text("def find_function(functions, name):\n    return functions.get(name)\n")
    with (docs / "COMPONENTS.md").open("a", encoding="utf-8") as stream:
        stream.write(entry("components.index", "Look up an existing project function by name.", "host/lookup.py"))
    queries["cases"].append(dict(component="components.index", positive="existing project function",
                                 negative="rotate bitmap"))
    shutil.copytree(inputs / "scope", root, dirs_exist_ok=True)
    assert run_index(root, "write", script=WORKFLOW_READER).returncode == 0
    commit(root)
    git_in(root, "config", "--local", "devtools.componentScopeApproval",
           (inputs / "scope-approval.json").read_text().strip())
    head = git_in(root, "rev-parse", "HEAD")
    query = "does the project already have a function for this"
    receipts = docs / "receipts"
    proof = docs / "verification.json"

    def recorded_lookup():
        return run_index(root, "search", "--record", query, script=WORKFLOW_READER)

    def refused(code, cause):
        before = {p: p.read_bytes() for p in receipts.glob("*")}
        result = recorded_lookup()
        assert result.returncode == code and not result.stdout, result.stderr
        assert json.loads(result.stderr)["cause"] == cause
        assert {p: p.read_bytes() for p in receipts.glob("*")} == before

    def found():
        before = set(receipts.glob("*"))
        result = recorded_lookup()
        assert result.returncode == 0 and not result.stderr, result.stdout + result.stderr
        first = next(line for line in result.stdout.splitlines() if line.startswith("component "))
        assert first.startswith("component components.index:") and "coverage: 3/3 " in result.stdout
        identifier = result.stdout.splitlines()[-1].removeprefix("receipt: ")
        path, = set(receipts.glob("*")) - before
        assert path.name == identifier + ".json"
        receipt = json.loads(path.read_bytes())
        assert (receipt["id"], receipt["head"], receipt["query"]) == (identifier, head, query)
        assert next(hit["id"] for hit in receipt["hits"] if hit["kind"] == "component") == "components.index"

    ruling = root / "decisions/mirror.json"
    ruling.unlink()
    refused(2, "ambiguous_scope")
    git_in(root, "restore", "--", "decisions/mirror.json")
    inspect_fixture(root, 3, "missing_proof")
    refused(3, "missing_proof")
    inspect_fixture(root, 2, "invalid_probes", dict(version=1, cases=queries["cases"][:1]))
    assert not proof.exists() and not list(receipts.glob("*"))
    inspect_fixture(root, 0, "verified", queries)
    assert not list(receipts.glob("*"))
    inspect_fixture(root, 0, "verified")
    original = proof.read_bytes()
    found()
    assert proof.read_bytes() == original
    changed = json.loads(original)
    changed["cases"][0]["observed_negative"] = ["components.index"]
    proof.write_text(json.dumps(changed, sort_keys=True, separators=(",", ":")) + "\n")
    refused(3, "stale_proof")
    proof.write_bytes(original)
    lookup.write_text("def find_function(functions, name):\n    return functions.get(name, False)\n")
    refused(3, "stale_proof")
    assert proof.read_bytes() == original
    inspect_fixture(root, 0, "verified", queries)
    recovered = proof.read_bytes()
    assert recovered != original
    found()
    inspect_fixture(root, 0, "verified")
    assert proof.read_bytes() == recovered


@pytest.mark.parametrize("governed", [False, True])
def test_workflow_index_roadmap(tmp_path, monkeypatch, governed):
    from test_ontology_admission import break_entry_status, verify_entry_fixture

    root = tmp_path / "project"
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    inputs = ROOT / ".planning/milestones/required-component-index/notes/phase-1-corpus/inputs"
    for name in ("host", ".devtools"):
        shutil.copytree(inputs / name, root / name)
    if not governed:
        (root / ".devtools/ontology-policy.json").unlink()
    (root / "before.txt").write_text("rename me\n")
    note = root / "note.txt"
    note.write_text("original\n")
    commit(root)
    plugin = Path(shutil.copytree(ROOT / "plugins/dvtp", tmp_path / "installed"))
    scripts = plugin / "skills/components/scripts"
    reader = scripts / "components_index.py"
    calls = tmp_path / "calls"
    guard = "if __name__ == '__main__':"
    source = reader.read_text()
    assert source.count(guard) == 1
    reader.write_text(source.replace(guard, guard + "\n    if 'workflow-check' in sys.argv:\n"
                      + f"        with open({str(calls)!r}, 'a') as log:\n"
                      + "            print(json.dumps(sys.argv[1:]), file=log)"))
    planning = root / ".planning"
    catalog = root / ".devtools/components/COMPONENTS.md"

    def snapshot():
        return {p: p.read_bytes() for folder in (planning, root / ".git/dvt-ontology")
                for p in folder.rglob("*") if p.is_file()}

    def attempt(command, target, expected):
        calls.unlink(missing_ok=True)
        before = snapshot()
        result = subprocess.run([sys.executable, str(plugin / "skills/process-phase/scripts/phase_tool.py"),
                                 "--format", "json", *command], cwd=root, capture_output=True)
        assert result.returncode == expected, result.stdout + result.stderr
        argv, = [json.loads(line) for line in calls.read_text().splitlines()]
        assert argv[argv.index("--workflow") + 1] == "phase"
        assert argv[argv.index("--target") + 1] == target
        if expected:
            assert before == snapshot()
        return json.loads(result.stdout)

    for command, target, kind in [(("setup",), "phase-roadmap", "milestone"), (("init", "--phase", "1"), "01", "phase")]:
        catalog.unlink(missing_ok=True)
        held = attempt(command, target, 3)
        assert held["error"]["code"] == "INDEX_REQUIRED"
        assert held["data"]["index"]["cause"] == "missing_catalog"
        assert held["data"]["index"]["target"] == target
        catalog.parent.mkdir(parents=True, exist_ok=True)
        if target == "phase-roadmap":
            catalog.write_bytes((inputs / "entry.md").read_bytes())
        else:
            subprocess.run(["git", "restore", "--", str(catalog)], cwd=root, check=True)
        verify_entry_fixture(root, scripts, target=target, component="host.greeting", positive="welcome visitor")
        subprocess.run(["git", "mv", "before.txt", "after.txt"], cwd=root, check=True)
        note.write_text("unrelated edit\n")
        held = attempt(command, target, 3)
        clean = held["data"]["clean"]
        assert held["error"]["code"] == "CLEAN_REQUIRED" and "index" not in held["data"]
        assert (clean["kind"], clean["target"], clean["reason"]) == (kind, target, "tracked_changes")
        assert clean["paths"] == ["after.txt", "before.txt", "note.txt"]
        note.write_text("original\n")
        subprocess.run(["git", "mv", "after.txt", "before.txt"], cwd=root, check=True)
        with monkeypatch.context() as ctx:
            break_entry_status(tmp_path, ctx)
            held = attempt(command, target, 2)
            assert held["error"]["code"] == "CLEAN_REQUIRED"
            assert held["data"]["clean"]["reason"] == "status_unavailable" and held["data"]["clean"]["paths"] == []
        assert attempt(command, target, 0)["ok"]
        commit(root)
        assert attempt(command, target, 0)["ok"]
    before = snapshot()
    child = scripts / "ontology_admission.py"
    original = child.read_bytes()
    for reply in ("plain text", '{"index":{}}', '{"reason":"tracked_changes"}',
                  '{"index":{"cause":"x","recovery":"y"}}', '{"reason":"tracked_changes","next":"fix"}'):
        child.write_text("import sys\nassert sys.flags.isolated and sys.dont_write_bytecode\n"
                         + f"print({reply!r})\nsys.exit(2)\n")
        result = run_index(root, "--format", "json", "setup", script=plugin / "skills/process-phase/scripts/phase_tool.py")
        assert result.returncode == 3 and json.loads(result.stdout)["error"]["code"] == "ONTOLOGY_PENDING"
        assert reply in json.loads(result.stdout)["error"]["message"] and not result.stderr
        assert snapshot() == before
    child.write_bytes(original)
    wrong = subprocess.run([sys.executable, str(scripts / "ontology_admission.py"), "start",
                            "--kind", "milestone", "--target", "phase-roadmap",
                            "--defer-start", "--admit-grace-at-start"], cwd=root, capture_output=True)
    assert wrong.returncode == 1 and json.loads(wrong.stdout)["index"]["cause"] == "route_conflict"
    assert snapshot() == before
    assert (root / ".git/dvt-ontology").exists() == governed


def test_workflow_index_roadmap_receipt(project):
    receipt = project / ".devtools-receipt.json"
    receipt.write_text('{"files":{},' + receipt.read_text().lstrip()[1:])
    code, reply = phase(project, "setup")
    assert code == 2 and reply["error"]["code"] == "INDEX_REQUIRED"
    assert reply["data"]["index"]["cause"] == "missing_reader"
    assert not (project / ".planning").exists()


def test_workflow_index_synced_origin(project):
    path = project / "vendor/hidden.py"
    path.parent.mkdir()
    path.touch()
    with (project / ".devtools.toml").open("a") as stream:
        stream.write('\n[[sync]]\nsource = "skills/components/scripts"\ndest = "vendor"\n')
    receipt = project / ".devtools-receipt.json"
    data = json.loads(receipt.read_bytes())
    data["files"]["vendor/hidden.py"] = dict(origin="skills/components/scripts/hidden.py",
                                            sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    receipt.write_text(json.dumps(data))
    result = run_index(project, "workflow-check", "--workflow", "phase", "--target", "01")
    assert result.returncode == 2 and json.loads(result.stdout)["cause"] == "ambiguous_scope"


def test_workflow_index_cli(standalone_index):
    root = standalone_index
    result = run_index(root, "workflow-check", "--verify-stdin=1", "--", "--target", "demo")
    assert result.returncode == 2 and not result.stderr and json.loads(result.stdout)["target"] is None
    result = run_index(root, "search", "--workflow", "milestone", "--workflow", "phase")
    assert result.returncode == 2 and not result.stdout and json.loads(result.stderr)["workflow"] == "phase"
    result = run_index(root, "search")
    assert result.returncode == 2 and "usage:" in result.stderr and not result.stdout
    other = root.parent / "bound"
    (other / ".planning/milestones/demo").mkdir(parents=True)
    git_in(other, "init", "-q")
    result = run_index(root, "search", f"--root={other}")
    assert result.returncode == 2 and "usage:" in result.stderr
    result = run_index(root, "--root", str(other), "search", f"--root={root}")
    assert result.returncode == 2 and json.loads(result.stderr)["cause"] == "missing_reader"
    (root / ".devtools-receipt.json").unlink()
    config = root / ".devtools.toml"
    original = config.read_text()
    for source in ("skills/workflow-routing", "skills/milestone/start-milestone"):
        config.write_text(original + f'\n[[sync]]\nsource = "{source}"\ndest = "tools"\n')
        result = run_index(root, "search", "--record", "widget")
        assert result.returncode == 2 and json.loads(result.stderr)["cause"] == "missing_reader"
        assert not list((root / "docs/components/receipts").glob("*.json"))


def build_widget_package(project):
    from test_ontology_admission import verify_entry_fixture

    catalog_file = project / "docs/components/COMPONENTS.md"
    with catalog_file.open("a", encoding="utf-8") as stream:
        stream.write(entry("widget.package", "Provide the import namespace for widget.",
                           "src/widget/__init__.py"))
    verify_entry_fixture(project, project / "scripts", target="phase-roadmap",
                         component="widget.package", positive="import namespace")


def index_widget(project):
    """Let widget.package own every module of the package, then refresh its pages and proof.

    Each phase transition checks the index against the current sources.
    """
    from test_ontology_admission import verify_entry_fixture

    catalog_file = project / "docs/components/COMPONENTS.md"
    catalog_file.write_text(catalog_file.read_text().replace("- modules: src/widget/__init__.py\n",
                                                             "- modules: src/widget/\n"))
    verify_entry_fixture(project, project / "scripts", component="widget.package", positive="import namespace")


def prove_index(project):
    """Refresh the proof of every component. A strict comparison and a workflow search require it."""
    from test_ontology_admission import verify_index_fixture

    verify_index_fixture(project, project / "scripts")


def setup_widget_roadmap(project):
    # Some callers already verified their own component and purpose probes.
    if not (project / "docs/components/verification.json").exists():
        build_widget_package(project)
    code, env = phase(project, "setup")
    assert code == 0, env


def test_a_new_project_is_clean_after_sync_and_setup(project):
    (project / ".devtools/gnd-adoption.json").unlink()
    assert (project / "docs/components/COMPONENTS.md").is_file(), "the first sync writes a starter catalog"
    proof = project / "docs/components/verification.json"
    assert not proof.exists()
    code, env = phase(project, "setup", "--name", "widget")
    assert code == 3 and env["error"]["code"] == "INDEX_REQUIRED", env
    request = env["data"]["index"]
    assert (request["action"], request["cause"], request["target"]) == ("Build", "starter_with_source", "phase-roadmap")
    assert not proof.exists() and not (project / ".planning").exists() and not (project / "AGENTS.md").exists()
    build_widget_package(project)
    code, env = phase(project, "setup", "--name", "widget")
    assert code == 0 and len(env["data"]["created"]) == 12
    assert "AGENTS.md" in env["data"]["created"] and "trial --new" in (project / "AGENTS.md").read_text()
    guidance = (project / "AGENTS.md").read_text()
    assert "adoption --fast-lane" in guidance and "--verify" in guidance and "procedural" in guidance
    commit(project)
    code, env = phase(project, "check", "--all")
    assert code == 0, env
    assert not env["data"].get("notes"), env
    code, env = phase(project, "setup")
    assert env["data"]["created"] == [] and len(env["data"]["kept"]) == 11, "setup never overwrites"


def test_a_step_cannot_be_approved_without_its_file(project):
    setup_widget_roadmap(project)
    code, env = phase(project, "advance", "--to", "context_approved")
    assert code == 1 and env["error"]["code"] == "GATE_BLOCKED"
    assert env["data"]["problems"] == ["missing artifact: 01-CONTEXT.md"]
    phase(project, "init", "--phase", "1")
    with (project / ".planning/DECISIONS.md").open("a") as log:
        log.write("| DEC-099 | 2026-01-01 | Proceed without a hook (`hook-exception 01`). | Fixture | Owner |\n")
    code, env = phase(project, "advance", "--to", "context_approved", "--allow-missing-hook", "DEC-099")
    assert code == 0, env
    code, env = phase(project, "advance", "--to", "tests_approved")
    assert code == 1 and "missing artifact: 01-TESTLOCK.json" in env["data"]["problems"]


def test_gated_from_plan_approved_only_warns_for_the_first_two_steps(project):
    settings = project / ".claude/skills/process-phase/scripts/phase_tool.settings.json"
    settings.write_text(json.dumps(dict(json.loads(settings.read_text()), gated_from="plan_approved")))
    setup_widget_roadmap(project)
    with (project / ".planning/DECISIONS.md").open("a") as log:
        log.write("| DEC-099 | 2026-01-01 | Proceed without a hook (`hook-exception 01`). | Fixture | Owner |\n")
    code, env = phase(project, "advance", "--to", "context_approved", "--allow-missing-hook", "DEC-099")
    assert code == 0 and env["data"]["warnings"] == ["missing artifact: 01-CONTEXT.md"]


def test_a_phase_with_unfinished_dependencies_cannot_advance(project):
    setup_widget_roadmap(project)
    (project / ".planning/ROADMAP.md").write_text(ROADMAP)
    state(project, current_phase='"04"', completed_phases='"01"')
    code, env = phase(project, "advance", "--to", "context_approved")
    assert code == 1 and env["error"]["code"] == "DEPENDENCIES_INCOMPLETE"
    assert env["data"]["waiting_on"] == ["02", "03"]


def test_closing_out_of_order_goes_back_to_the_skipped_phase(project):
    setup_widget_roadmap(project)
    (project / ".planning/ROADMAP.md").write_text(ROADMAP)
    state(project, current_phase='"03"', completed_phases='"01"', phase_status="verified")
    commit(project)
    code, env = phase(project, "complete", "--phase", "3")
    assert code == 0, env
    assert env["data"]["completed_phases"] == ["01", "03"] and env["data"]["current_phase"] == "02"
    assert "blockers" not in env["data"]
    code, env = phase(project, "status", "--phase", "next", "--brief")
    assert env["data"]["current_phase"] == "02"


def test_roadmap_may_start_at_phase_one_but_not_skip_a_number(project):
    setup_widget_roadmap(project)
    (project / ".planning/ROADMAP.md").write_text(ROADMAP)
    assert phase(project, "check", "--roadmap")[0] == 0
    (project / ".planning/ROADMAP.md").write_text(ROADMAP.replace("## Phase 2:", "## Phase 5:"))
    assert phase(project, "check", "--roadmap")[0] == 1


PHASE_BLOCK = """
## Phase %s: %s
- **Slug:** %s
- **Status:** %s
- **Depends on:** none
- **Requirements:** REQ-CORE-001
- **Reuses:** nothing
- **Acceptance tests (written first):** `tests/acceptance/`
"""


def setting(project, **values):
    path = project / ".claude/skills/process-phase/scripts/phase_tool.settings.json"
    path.write_text(json.dumps(dict(json.loads(path.read_text()), **values)))


def test_a_phase_added_after_the_roadmap_was_finished_becomes_the_current_one(project):
    setup_widget_roadmap(project)
    road = project / ".planning/ROADMAP.md"
    road.write_text(ROADMAP.replace("- **Status:** not_started", "- **Status:** complete", 3))
    state(project, current_phase='"04"', completed_phases='"01,02,03"', phase_status="verified")
    commit(project)
    code, env = phase(project, "complete", "--phase", "4")
    assert code == 0 and env["data"]["current_phase"] == "04", "there is no later phase to move on to"
    assert "phase_status: complete" in (project / ".planning/STATE.md").read_text()

    road.write_text(road.read_text() + PHASE_BLOCK % (5, "Web view", "web-view", "not_started")
                    + PHASE_BLOCK % (6, "Sync", "sync", "not_started"))
    code, env = phase(project, "status")
    assert env["data"]["current_phase"] == "05" and env["data"]["phase_status"] == "not_started"
    assert env["data"]["next_step"] == "discuss"
    assert phase(project, "check", "--roadmap", "--state")[0] == 0
    commit(project)
    code, env = phase(project, "init", "--phase", "5")
    assert code == 0 and env["data"]["phase"] == "05", env
    with (project / ".planning/DECISIONS.md").open("a") as log:
        log.write("| DEC-099 | 2026-01-01 | Proceed without a hook (`hook-exception 05`). | Fixture | Owner |\n")
    code, env = phase(project, "advance", "--to", "context_approved", "--allow-missing-hook", "DEC-099")
    assert code == 0 and env["data"]["phase"] == "05", env
    text = (project / ".planning/STATE.md").read_text()
    assert 'current_phase: "05"' in text and "phase_status: context_approved" in text
    assert "- **Status:** context_approved" in road.read_text().split("## Phase 5:")[1]


def test_another_phase_can_be_activated_once_the_roadmap_was_finished(project):
    setup_widget_roadmap(project)
    road = project / ".planning/ROADMAP.md"
    road.write_text(ROADMAP.replace("- **Status:** not_started", "- **Status:** complete")
                    + PHASE_BLOCK % (5, "Web view", "web-view", "not_started")
                    + PHASE_BLOCK % (6, "Sync", "sync", "not_started"))
    state(project, current_phase='"04"', completed_phases='"01,02,03,04"', phase_status="complete")
    code, env = phase(project, "activate", "--phase", "6", "--dec", "DEC-001")
    assert code == 0 and env["data"]["phase"] == "06", env
    assert 'current_phase: "06"' in (project / ".planning/STATE.md").read_text()


def test_phase_numbers_above_99_work_like_any_other(project):
    setup_widget_roadmap(project)
    setting(project, phase_gaps=True)
    (project / ".planning/ROADMAP.md").write_text(
        "# Roadmap\n" + PHASE_BLOCK % (121, "Ledger", "ledger", "complete")
        + PHASE_BLOCK % (122, "Deck", "deck", "not_started") + PHASE_BLOCK % ("122.1", "Deck fix", "deck-fix", "not_started"))
    state(project, current_phase='"122"', completed_phases='"121"')
    assert phase(project, "check", "--roadmap")[0] == 0
    code, env = phase(project, "branch", "--set", "phase/122-deck")
    assert code == 0 and env["data"]["phase_branch"] == "phase/122-deck", env
    assert phase(project, "branch", "--set", "phase/121-ledger")[0] == 2, "a branch of another phase is still refused"
    for name in ("p122_deck", "p122_1_deck_fix"):
        (project / "tests/acceptance" / name).mkdir(parents=True)
        (project / "tests/acceptance" / name / ("test_%s.py" % name)).write_text("def test_it():\n    assert True\n")
    code, env = phase(project, "testlock", "--phase", "122")
    assert list(env["data"]["files"]) == ["tests/acceptance/p122_deck/test_p122_deck.py"], \
        "the tests of inserted phase 122.1 are not phase 122's"
    code, env = phase(project, "testlock", "--phase", "122.1")
    assert list(env["data"]["files"]) == ["tests/acceptance/p122_1_deck_fix/test_p122_1_deck_fix.py"]

    def run(*args):
        proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--color=no", *args],
                              cwd=project, capture_output=True, text=True)
        return proc.stdout.strip().splitlines()[-1]

    assert run().startswith("2 deselected"), "neither phase is complete"
    assert run("--phase", "122").startswith("1 passed, 1 deselected")
    assert run("--phase", "122.1").startswith("1 passed, 1 deselected")
    state(project, completed_phases='"121,122"')
    assert run().startswith("1 passed, 1 deselected")


def test_the_skill_check_can_be_limited_to_what_the_sync_delivered(project):
    setup_widget_roadmap(project)
    commit(project)
    (project / ".claude/agents/README.md").write_text("# Our agents\n")
    (project / ".claude/agents/reviewer.md").write_text("---\nname: code-reviewer\ndescription: reviews\n---\n")
    own = project / ".claude/skills/release-notes"
    own.mkdir()
    (own / "SKILL.md").write_text("---\nname: release_notes\ndescription: Writes notes\n---\nRun `scripts/make.py`.\n")
    code, env = phase(project, "check", "--all")
    assert code == 1 and {i["rule"] for i in env["data"]["issues"]} == {"skill", "agent"}
    assert len(env["data"]["issues"]) == 6
    setting(project, skill_check="synced")
    code, env = phase(project, "check", "--all")
    assert code == 0, env
    (project / ".claude/skills/process-phase/SKILL.md").write_text("no frontmatter\n")
    code, env = phase(project, "check", "--all")
    assert code == 1 and any(i["rule"] == "skill" and "process-phase" in i["file"] for i in env["data"]["issues"]), \
        "a synced skill is still checked"
    (project / ".devtools-receipt.json").unlink()
    code, env = phase(project, "check", "--all")
    assert any("receipt is missing" in i["message"] for i in env["data"]["issues"])


def test_a_slug_that_starts_with_a_digit_is_reported(project):
    setup_widget_roadmap(project)
    road = project / ".planning/ROADMAP.md"
    road.write_text("# Roadmap\n" + PHASE_BLOCK % (1, "Two factor", "2-factor-auth", "not_started"))
    code, env = phase(project, "check", "--roadmap")
    assert code == 1 and "p01_2_factor_auth reads as the tests of an inserted phase" in env["data"]["issues"][0]["message"]
    road.write_text("# Roadmap\n" + PHASE_BLOCK % (1, "Two factor", "two-factor-auth", "not_started"))
    assert phase(project, "check", "--roadmap")[0] == 0


def test_status_asks_nothing_of_a_phase_finished_under_another_process(project):
    setup_widget_roadmap(project)
    block = PHASE_BLOCK % (1, "Scan", "scan", "complete")
    road = project / ".planning/ROADMAP.md"
    road.write_text("# Roadmap\n" + block + PHASE_BLOCK % (2, "Report", "report", "not_started"))
    state(project, current_phase='"02"', completed_phases='"01"')
    code, env = phase(project, "status", "--phase", "1")
    assert len(env["data"]["missing"]) == 6, "a phase of this process is asked for its files"
    road.write_text(road.read_text().replace(
        "- **Acceptance tests (written first):** `tests/acceptance/`",
        "- **Acceptance tests:** none: the phase was finished under GSD", 1))
    code, env = phase(project, "status", "--phase", "1")
    assert env["data"]["phase_status"] == "complete" and env["data"]["missing"] == []


def test_every_plan_needs_its_own_summary(project):
    setup_widget_roadmap(project)
    phase(project, "init", "--phase", "1")
    folder = next((project / ".planning/phases").glob("01-*"))
    for name in ("01-01-PLAN.md", "01-02-PLAN.md", "01-01-SUMMARY.md"):
        (folder / name).write_text("# x\n")
    state(project, phase_status="implemented")
    code, env = phase(project, "status")
    assert "01-02-SUMMARY.md" in env["data"]["missing"], "one summary does not stand for two plans"
    (folder / "01-02-SUMMARY.md").write_text("# x\n")
    code, env = phase(project, "status")
    assert not [name for name in env["data"]["missing"] if "SUMMARY" in name]


def test_setup_refuses_a_plan_written_in_another_format(project):
    planning = project / ".planning"
    planning.mkdir()
    (planning / "STATE.md").write_text("---\ngsd_state_version: 1.0\nstatus: executing\n---\n")
    (planning / "ROADMAP.md").write_text("# Roadmap\n\n### Phase 1: Scan\n\n**Goal**: list files\n")
    code, env = phase(project, "setup")
    assert code == 1 and env["error"]["code"] == "FOREIGN_PLAN", env
    assert env["data"]["files"] == ["STATE.md", "ROADMAP.md"] and "from_gsd.py" in env["error"]["hint"]
    assert sorted(p.name for p in planning.iterdir()) == ["ROADMAP.md", "STATE.md"], "nothing was added"


PLAN = """---
phase: "01"
plan: "01-01"
wave: 1
depends_on: []
requirements: [REQ-CORE-001]
turns_green: [tests/acceptance/p01_scan/test_scan.py::test_lists_files]
---

# Plan 01-01: Scan a folder (Phase 01: Scan)

## Objective
Deliver the scanner, so that the acceptance tests under tests/acceptance/p01_scan turn green.
This paragraph only has to make the plan longer than a stub of two hundred characters.

## Reuse
searched: "scan walk list files" (scripts/components_index.py search)
external: none checked
new_component: fs.scan because no entry lists files

<tasks>

### 01-01-T1 — Write the scanner
- **type:** auto
- **turns_green:** `tests/acceptance/p01_scan/test_scan.py::test_lists_files`
- **files:** `src/widget/scan.py`, `tests/unit/`
- **verify:** `pytest tests/unit -q`

</tasks>
"""

TESTS = """---
phase: "01"
test_dir: tests/acceptance/p01_scan/
---

# Phase 01: Scan — Acceptance tests

## Traceability

| # | Criterion | Test ids | Red reason | Kind |
|---|---|---|---|---|
| 1 | Lists every file | `test_scan.py::test_lists_files` | ImportError | contract |
| 2 | Skips hidden files | `test_scan.py::test_skips_hidden` | ImportError | contract |
| 3 | Still prints sizes | `test_scan.py::test_sizes[kb, mb]` | — (green at red) | guard |

## Red run
"""


@cache
def pre_mvp_bytes(name):
    return subprocess.check_output([GIT, "show", "f1b498de:skills/phase/process-phase/" + name], cwd=ROOT)


@contextmanager
def pre_mvp_writer(skill):
    """Initialize historical fixtures with the pre-upgrade writer in their disposable copy."""
    originals = {}
    try:
        for name in ("scripts/phase_tool.py", "templates/CONTEXT.md"):
            path = skill / name
            originals[path] = path.read_bytes()
            path.write_bytes(pre_mvp_bytes(name))
        yield
    finally:
        for path, data in originals.items():
            path.write_bytes(data)


def planned(project):
    """Pre-upgrade phase 1 with one plan and its test list."""
    setup_widget_roadmap(project)
    (project / ".planning/ROADMAP.md").write_text(ROADMAP)
    with pre_mvp_writer(project / ".claude/skills/process-phase"):
        assert phase(project, "init", "--phase", "1")[0] == 0
    folder = project / ".planning/phases/01-scan"
    (folder / "01-TESTS.md").write_text(TESTS)
    (folder / "01-01-PLAN.md").write_text(PLAN)
    return folder / "01-01-PLAN.md"


def messages(env):
    return [i["message"] for i in env["data"]["issues"]]


def test_a_plan_names_its_requirements_and_how_each_task_is_verified(project):
    plan = planned(project)
    uncovered = ["no plan task turns this test green: test_scan.py::test_skips_hidden"]
    assert phase(project, "check", "--plan", str(plan))[0] == 0
    plan.write_text(PLAN.replace("[REQ-CORE-001]", "[]            # REQ ids, non-empty")
                    .replace("`pytest tests/unit -q`", ""))
    assert phase(project, "check", "--plan", str(plan))[0] == 0, "the check every plan must pass does not judge these"
    code, env = phase(project, "check", "--plans", "1")
    assert code == 1 and messages(env) == ["plan frontmatter: requirements names no REQ id",
                                           "task 01-01-T1: verify is empty", *uncovered,
                                           "no plan of phase 01 names requirement REQ-CORE-001"]
    for written in ("requirements:\n  - REQ-CORE-001", "requirements:\n- REQ-CORE-001  # the scanner",
                    'requirements: ["REQ-CORE-001"]'):
        plan.write_text(PLAN.replace("requirements: [REQ-CORE-001]", written))
        assert messages(phase(project, "check", "--plans", "1")[1]) == uncovered, written
    plan.write_text(PLAN.replace("- **verify:** `pytest tests/unit -q`", "- **verify:**\n  `pytest tests/unit -q`"))
    assert messages(phase(project, "check", "--plans", "1")[1]) == uncovered, "a field may run on over indented lines"


def test_every_listed_test_is_turned_green_by_some_plan(project):
    plan = planned(project)
    code, env = phase(project, "check", "--plans", "1")
    assert code == 1 and messages(env) == ["no plan task turns this test green: test_scan.py::test_skips_hidden"]
    assert env["data"]["issues"][0]["file"] == ".planning/phases/01-scan/01-TESTS.md"

    plan.write_text(PLAN.replace("[tests/acceptance/p01_scan/test_scan.py::test_lists_files]",
                                 "[test_scan.py::test_lists_files, test_scan.py::test_skips_hidden]"))
    code, env = phase(project, "check", "--plans", "1")
    assert code == 1 and messages(env) == [
        "no plan task turns this test green: test_scan.py::test_skips_hidden",
        "plan frontmatter: turns_green lists tests/acceptance/p01_scan/test_scan.py::test_skips_hidden, "
        "which no task of the plan claims"], "a test listed in the frontmatter is claimed only by a task"
    both = PLAN.replace("[tests/acceptance/p01_scan/test_scan.py::test_lists_files]",
                        "[test_scan.py::test_lists_files, test_scan.py::test_skips_hidden]")
    plan.write_text(both.replace("`tests/acceptance/p01_scan/test_scan.py::test_lists_files`",
                                 "\n  `test_scan.py::test_lists_files`,\n  `tests/acceptance/p01_scan/test_scan.py::test_skips_hidden`"))
    assert phase(project, "check", "--plans", "1")[0] == 0, "a bare file name and a full path name the same test"
    plan.write_text(PLAN.replace("p01_scan/test_scan.py::test_lists_files`", "p09_other/test_scan.py::test_skips_hidden`"))
    code, env = phase(project, "check", "--plans", "1")
    assert code == 1 and sum(m.startswith("no plan task turns this test green") for m in messages(env)) == 2, \
        "the same file name in another folder is another test"
    plan.write_text(PLAN.split("<tasks>")[0])
    code, env = phase(project, "check", "--plans", "1")
    assert code == 1 and "no task found (a '### <id>' block between <tasks> and </tasks>)" in messages(env)
    plan.write_text(PLAN)

    second = PLAN.replace("01-01", "01-02").replace("test_lists_files", "test_skips_hidden").replace("wave: 1", "wave: 2")
    (plan.parent / "01-02-PLAN.md").write_text(second.replace("[REQ-CORE-001]", "[REQ-CORE-001, REQ-CORE-009]"))
    code, env = phase(project, "check", "--plans", "1")
    assert code == 1 and messages(env) == ["REQ-CORE-009 is not a requirement of phase 01"]
    (plan.parent / "01-02-PLAN.md").write_text(second)
    assert phase(project, "check", "--plans", "1")[0] == 0

    plan.write_text(PLAN.replace("[REQ-CORE-001]", "[]"))
    (plan.parent / "01-02-PLAN.md").write_text(second.replace("[REQ-CORE-001]", "[]"))
    code, env = phase(project, "check", "--plans", "1")
    assert code == 1 and messages(env) == ["plan frontmatter: requirements names no REQ id"] * 2 + [
        "no plan of phase 01 names requirement REQ-CORE-001"]
    code, env = phase(project, "check", "--plans", "2")
    assert code == 1 and messages(env) == ["phase 02 has no plan"]


def plan_text(number, wave=1, depends_on="[]", files="`src/widget/scan.py`", test="test_skips_hidden"):
    """PLAN as plan 01-<number>: its wave, what it depends on, its task's files and the test it turns green."""
    return (PLAN.replace("01-01", "01-" + number).replace("wave: 1", "wave: %s" % wave)
            .replace("depends_on: []", "depends_on: " + depends_on)
            .replace("`src/widget/scan.py`, `tests/unit/`", files).replace("test_lists_files", test))


def second_plan(folder, **how):
    """Write plan 01-02 beside 01-01 (whose task names src/widget/scan.py and tests/unit/); return the messages."""
    (folder / "01-02-PLAN.md").write_text(plan_text("02", **how))
    return messages(phase(folder.parents[2], "check", "--plans", "1")[1])


def test_two_plans_of_one_wave_do_not_name_the_same_file(project):
    folder = planned(project).parent
    together = "plans 01-01 and 01-02 are both in wave 1, neither depends on the other, and both name "
    assert second_plan(folder) == [together + "src/widget/scan.py"]
    assert second_plan(folder, files="`tests/unit/test_scan.py`") == [together + "tests/unit/ and tests/unit/test_scan.py"], \
        "a file inside a folder the other plan names"
    assert second_plan(folder, files="`src/widget/*.py`, `docs/guide.md`") == [together + "src/widget/scan.py and src/widget/*.py"], \
        "a pattern that matches the other plan's file"
    assert second_plan(folder, files="`src/*/scan.py`, `tests/unit/sizes/`") == [
        together + "src/widget/scan.py and src/*/scan.py, tests/unit/ and tests/unit/sizes/"]

    assert second_plan(folder, files="`src/widget/dupes.py`") == [], "different files"
    many = ", ".join("`src/widget/m%d.py`" % number for number in range(7))
    (folder / "01-01-PLAN.md").write_text(PLAN.replace("`src/widget/scan.py`, `tests/unit/`", many))
    assert second_plan(folder, files=many) == [together + ", ".join("src/widget/m%d.py" % n for n in range(5)) + " and 2 more"]
    (folder / "01-01-PLAN.md").write_text(PLAN)
    assert second_plan(folder, wave=2) == [], "another wave"
    for written in ('["01-01"]', "[01]", "\n  - 01-01-PLAN.md"):
        assert second_plan(folder, depends_on=written) == [], "one runs after the other: " + written
    assert second_plan(folder, depends_on="none", files="`src/widget/dupes.py`") == [], "none, written out"

    # A generated file is regenerated after the merge, so two plans may both name it.
    shared = "`src/widget/%s.py`, `docs/components/COMPONENTS.md`, `docs/components/modules/widget.md`, `.planning/todos/x.md`"
    (folder / "01-01-PLAN.md").write_text(PLAN.replace("`src/widget/scan.py`, `tests/unit/`", shared % "scan"))
    assert second_plan(folder, files=shared % "dupes") == [], "the component index and the planning folder"
    (folder / "01-01-PLAN.md").write_text(PLAN)
    assert second_plan(folder, files="`tests/unit/`, `build/report.html`") == [together + "tests/unit/"]
    setting(project, shared_files=["tests/unit/", "build/*.html"])
    assert second_plan(folder, files="`tests/unit/`, `build/report.html`") == [], "the project's own shared files"
    assert second_plan(folder) == [together + "src/widget/scan.py"], "which excuse nothing else"
    setting(project, shared_files="tests/unit/")
    code, out = tool(project, "check", "--plans", "1")
    assert code == 2 and "shared_files must be a list of paths" in out


def test_a_plan_depends_only_on_plans_that_come_before_it(project):
    folder = planned(project).parent
    other = dict(files="`src/widget/dupes.py`")
    assert second_plan(folder, depends_on='["01-07"]', **other) == ["depends_on names 01-07, which is no plan of phase 01"]
    assert second_plan(folder, depends_on="[01-02]", **other) == ["depends_on names 01-02, which is this plan"]

    (folder / "01-01-PLAN.md").write_text(PLAN.replace("depends_on: []", "depends_on: [01-02]"))
    assert second_plan(folder, depends_on="[01-01]", **other) == [
        "depends_on forms a loop: 01-01 depends on itself through 01-02",
        "depends_on forms a loop: 01-02 depends on itself through 01-01"]
    assert second_plan(folder, wave=2, **other) == [
        "depends_on names 01-02, which is in a later wave (2) than this plan (1)"]
    (folder / "01-01-PLAN.md").write_text(PLAN)

    for written in ("soon", "0", "1.5", '""'):
        assert second_plan(folder, wave=written, **other) == [
            "plan frontmatter: wave is missing or not a whole number from 1 up"], written
    (folder / "01-02-PLAN.md").unlink()
    (folder / "01-01-PLAN.md").write_text(PLAN.replace("wave: 1\n", ""))
    assert messages(phase(project, "check", "--plans", "1")[1]) == [
        "no plan task turns this test green: test_scan.py::test_skips_hidden"], "one plan needs no wave"


def test_a_plans_frontmatter_lists_the_tests_its_tasks_turn_green(project):
    plan = planned(project)
    uncovered = "no plan task turns this test green: test_scan.py::test_skips_hidden"
    listed = "[tests/acceptance/p01_scan/test_scan.py::test_lists_files]"
    plan.write_text(PLAN.replace(listed, "[]"))
    assert messages(phase(project, "check", "--plans", "1")[1]) == [uncovered, (
        "plan frontmatter: turns_green does not list tests/acceptance/p01_scan/test_scan.py::test_lists_files, "
        "which its tasks claim")]
    plan.write_text(PLAN.replace(listed, "\n  - test_scan.py::test_lists_files   # the bare file name"))
    assert messages(phase(project, "check", "--plans", "1")[1]) == [uncovered], "one test, written two ways"
    plan.write_text(PLAN.replace(listed, "[test_scan.py::test_lists_files[a, b]]"))
    assert messages(phase(project, "check", "--plans", "1")[1]) == [uncovered], "one test whatever its parameters"


def test_a_wave_wider_than_the_coder_pool_is_a_warning(project, monkeypatch):
    folder = planned(project).parent
    (folder / "01-02-PLAN.md").write_text(plan_text("02", files="`src/widget/dupes.py`"))
    coders(project, '[roles]\ncoders = ["codex"]\n\n[parallel]\nmax_tracks = 1\n')
    monkeypatch.setenv("PATH", str(stand_ins(project, ["codex"])))
    code, env = phase(project, "check", "--plans", "1")
    assert code == 0 and [w["message"] for w in env["data"]["warnings"]] == [
        "wave 1 has 2 plans that can start at once (01-01, 01-02); the coder pool here runs 1"], env
    assert "- warning: .planning/phases/01-scan/01-01-PLAN.md:0 [plans] wave 1 has 2 plans" in tool(project, "check", "--plans", "1")[1]

    (folder / "01-02-PLAN.md").write_text(plan_text("02", files="`src/widget/dupes.py`", depends_on="[01-01]"))
    assert phase(project, "check", "--plans", "1")[1]["data"]["warnings"] == [], "one of the two waits for the other"
    (folder / "01-02-PLAN.md").write_text(plan_text("02", files="`src/widget/dupes.py`"))
    stand_ins(project, [])
    assert phase(project, "check", "--plans", "1")[1]["data"]["warnings"] == [], "no coder here: nothing to compare with"


def test_a_change_outside_the_plans_is_named(project):
    plan = planned(project)
    commit(project)
    subprocess.run(["git", "checkout", "-qb", "phase/01-scan"], cwd=project, check=True)
    for folder in ("tests/unit", "tests/acceptance/p01_scan", "tests/acceptance/p02_dupes", "docs"):
        (project / folder).mkdir(parents=True, exist_ok=True)
    for name in ("src/widget/scan.py", "src/widget/extra.py", "src/widget/extra.py.bak", "tests/unit/test_scan.py",
                 "tests/acceptance/p01_scan/test_scan.py", "tests/acceptance/p02_dupes/test_dupes.py", "docs/guide.md"):
        (project / name).write_text('"""New."""\n')
    code, env = phase(project, "check", "--scope", "1", "--base", "main")
    assert code == 0, "a file outside the plans is a warning, and the index built in this phase is not news"
    assert [w["file"] for w in env["data"]["warnings"]] == [
        "docs/guide.md", "src/widget/extra.py", "src/widget/extra.py.bak", "tests/acceptance/p02_dupes/test_dupes.py"], \
        "the phase's own acceptance tests and the declared files and folders are not named"
    assert "- warning: docs/guide.md:0 [scope]" in tool(project, "check", "--scope", "1", "--base", "main")[1]

    catalog(project, entry("fs.scan", "List the files of a folder", "src/widget/scan.py"))
    commit(project)
    subprocess.run(["git", "branch", "-f", "main"], cwd=project, check=True)
    catalog(project, entry("fs.extra", "Something nobody planned", "src/widget/extra.py"))
    code, env = phase(project, "check", "--scope", "1", "--base", "main")
    assert code == 1 and messages(env) == ["new component fs.extra is on no plan's new_component: line"]
    assert env["data"]["warnings"] == [], "docs/components is the index, and the rest is committed at the base"

    (project / "src/widget/more.py").write_text('"""More."""\n')
    (plan.parent / "01-01-SUMMARY.md").write_text(
        "# Summary\n\n## Deviations from plan\nsrc/widget/more.py is mentioned outside the table.\n\n"
        "| Deviation | Reason | Approved by |\n|---|---|---|\n"
        "| Added `src/widget/more.py.bak` | a backup | human |\n\n## Next\n")
    plan.write_text(PLAN.replace("new_component: fs.scan because", "new_component: fs.scan, fs.extra because"))
    code, env = phase(project, "check", "--scope", "1", "--base", "main")
    assert code == 0 and [w["file"] for w in env["data"]["warnings"]] == ["src/widget/more.py"], \
        "only a table row excuses a file, and only the file it names"
    summary = plan.parent / "01-01-SUMMARY.md"
    summary.write_text(summary.read_text().replace("more.py.bak", "more.py"))
    code, env = phase(project, "check", "--scope", "1", "--base", "main")
    assert code == 0 and env["data"]["warnings"] == []
    code, env = phase(project, "check", "--scope", "1", "--base", "no-such-branch")
    assert code == 1 and "cannot find what changed" in messages(env)[0]


@pytest.fixture
def standalone_index(tmp_path):
    root = tmp_path / "widget"
    (root / "src/widget").mkdir(parents=True)
    (root / "src/widget/__init__.py").write_text('"""widget."""\n')
    git_in(root, "init", "-q", "-b", "main")
    (root / ".devtools.toml").write_text(
        '[[sync]]\nsource = "skills/components/scripts/components_index.py"\n'
        'dest = "scripts/components_index.py"\n[sync.settings."components_index.settings.json"]\n'
        'package_dir = "src/widget"\nimport_prefix = "widget"\n')
    assert sync.main(["apply", "--as-is", "--project", str(root)]) == 0
    assert tool(root, "write", script=INDEX)[0] == 0
    return root


def sync_index_fixture_settings(project, docs_dir, require_search):
    config = project / ".devtools.toml"
    marker = '[sync.settings."components_index.settings.json"]'
    text = config.read_text()
    assert text.count(marker) == 1
    text = text.replace(marker, marker + "\nrequire_search = " + json.dumps(require_search))
    config.write_text(text.replace('docs_dir = "docs/components"', "docs_dir = " + json.dumps(docs_dir)))
    assert sync.main(["apply", "--as-is", "--project", str(project)]) == 0


def test_component_check_is_strict_only_on_request(standalone_index):
    project = standalone_index
    index = "scripts/components_index.py"
    assert tool(project, "--check", script=index)[0] == 0
    code, out = tool(project, "--check", "--strict", script=index)
    assert code == 1 and "no component: src/widget/__init__.py" in out
    catalog = project / "docs/components/COMPONENTS.md"
    catalog.write_text(catalog.read_text() + "\n### core.package\n- does: Hold the package\n- verbs: package\n"
                       "- status: canonical\n- modules: src/widget/__init__.py\n")
    assert tool(project, "write", script=index)[0] == 0
    assert tool(project, "--check", "--strict", script=index)[0] == 0
    assert "component core.package" in tool(project, "search", "package", script=index)[1]


INDEX = "scripts/components_index.py"


def entry(name, does, modules, status="canonical"):
    return "\n### %s\n- does: %s\n- verbs: %s\n- status: %s\n- modules: %s\n" % (
        name, does, name.split(".")[1], status, modules)


def catalog(project, *entries):
    path = project / "docs/components/COMPONENTS.md"
    path.write_text(path.read_text() + "".join(entries))
    code, out = tool(project, "write", script=INDEX)
    assert code == 0, out


def test_draft_gives_a_stub_that_cannot_be_kept_as_it_is(project):
    (project / "src/widget/sizes.py").write_text(
        '"""Turn byte counts into text."""\nimport widget\n\n\ndef humanize(n):\n    """Format n."""\n')
    (project / "tests").mkdir()
    (project / "tests/test_sizes.py").write_text("")
    code, out = tool(project, "draft", script=INDEX)
    assert code == 0
    stub = out[out.index("### widget.sizes"):]
    assert "- does: TODO Turn byte counts into text." in stub and "- tests: tests/test_sizes.py" in stub
    assert "symbols: humanize(n)" in stub and "imports: src/widget/__init__.py" in stub
    path = project / "docs/components/COMPONENTS.md"
    before = path.read_text()
    path.write_text(before + "\n" + stub)
    code, out = tool(project, "write", script=INDEX)
    assert code == 1 and "widget.sizes: does is still a draft (TODO)" in out
    path.write_text(before)
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/"))
    assert "0 module(s)" in tool(project, "draft", script=INDEX)[1]


def test_changed_names_what_a_change_left_out_of_the_index(project):
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n\n\ndef humanize(n):\n    """Format n."""\n')
    catalog(project, entry("core.package", "Hold the package", "src/widget/__init__.py"),
            entry("core.sizes", "Format a byte count", "src/widget/sizes.py"))
    commit(project)
    code, out = tool(project, "changed", "--base", "main", script=INDEX)
    assert code == 0 and "0 to fix, 0 warning(s), 0 to reread" in out

    (project / "src/widget/export.py").write_text('"""Export."""\n')
    with (project / "src/widget/sizes.py").open("a") as stream:
        stream.write('\n\ndef parse(text):\n    """Read a size."""\n')
    code, out = tool(project, "changed", "--base", "main", script=INDEX)
    assert code == 1
    assert "fail: stale or missing: docs/components/modules/_root.md" in out
    assert "fail: no component: src/widget/export.py" in out
    assert "reread: core.sizes (entry not edited): src/widget/sizes.py" in out
    assert "reread: core.package" not in out

    path = project / "docs/components/COMPONENTS.md"
    path.write_text(path.read_text().replace("Format a byte count", "Format and parse a byte count"))
    catalog(project, entry("core.export", "Export a report", "src/widget/export.py"))
    code, out = tool(project, "changed", "--base", "main", script=INDEX)
    assert code == 0 and "reread:" not in out and "0 to fix" in out


def test_changed_warns_about_a_new_caller_of_a_retired_component(project):
    for name, body in (("old", '"""Old."""\n'), ("cli", '"""Cli."""\nfrom widget import old\n'),
                       ("report", '"""Report."""\n')):
        (project / "src/widget" / (name + ".py")).write_text(body)
    catalog(project, entry("core.package", "Hold the package", "src/widget/__init__.py"),
            entry("core.old", "The old way", "src/widget/old.py", status="deprecated"),
            entry("core.cli", "Run commands", "src/widget/cli.py"),
            entry("core.report", "Build a report", "src/widget/report.py"))
    commit(project)
    (project / "src/widget/report.py").write_text('"""Report."""\nfrom widget.old import x\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    code, out = tool(project, "changed", "--base", "main", script=INDEX)
    assert code == 0, out
    assert "warn: new caller of core.old (deprecated): core.report: src/widget/report.py -> src/widget/old.py" in out
    assert "core.cli:" not in out, "a caller that was already there is not new"
    assert tool(project, "changed", "--base", "main", "--strict", script=INDEX)[0] == 1


def extra_tools(project, count=None):
    """An extra source folder, tools/, with one module, and the package itself covered."""
    (project / "tools").mkdir()
    (project / "tools/report.py").write_text('"""Print a size report."""\n\n\ndef report(rows):\n    """Print rows."""\n')
    settings = project / "scripts/components_index.settings.json"
    values = dict(json.loads(settings.read_text()), extra_source_dirs=["tools"])
    if count is not None:
        values["count_extra_dirs"] = count
    settings.write_text(json.dumps(values))
    catalog(project, entry("core.package", "Hold the package", "src/widget/__init__.py"))


def test_extra_folders_are_not_counted_unless_the_setting_says_so(project):
    extra_tools(project)
    assert tool(project, "--check", "--strict", script=INDEX)[0] == 0
    code, out = tool(project, "stats", script=INDEX)
    assert code == 0 and "coverage: 1/1 src/widget modules assigned" in out and "tools/report.py" not in out


@pytest.fixture
def counted(project):
    extra_tools(project, count=True)
    return project


def test_strict_check_names_a_module_of_a_counted_extra_folder(counted):
    code, out = tool(counted, "--check", "--strict", script=INDEX)
    assert code == 1 and "no component: tools/report.py" in out
    catalog(counted, entry("tools.report", "Print a size report", "tools/report.py"))
    assert tool(counted, "--check", "--strict", script=INDEX)[0] == 0


def test_draft_stubs_a_module_of_a_counted_extra_folder(counted):
    code, out = tool(counted, "draft", script=INDEX)
    assert code == 0, out
    assert "### tools.report" in out and "- does: TODO Print a size report." in out and "- modules: tools/report.py" in out


@pytest.mark.parametrize("count", [True, False])
def test_changed_names_a_new_module_of_an_extra_folder_only_when_counted(project, count):
    extra_tools(project, count=count)
    if count:
        catalog(project, entry("tools.report", "Print a size report", "tools/report.py"))
    commit(project)
    (project / "tools/new.py").write_text('"""New."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    code, out = tool(project, "changed", "--base", "main", script=INDEX)
    if count:
        assert code == 1 and "fail: no component: tools/new.py (new file;" in out
    else:
        assert code == 0 and "no component" not in out, out


def test_review_and_stats_name_a_module_of_a_counted_extra_folder(counted):
    code, out = tool(counted, "review", script=INDEX)
    assert code == 0 and "## Modules with no component (1)\ntools/report.py" in out
    code, out = tool(counted, "stats", script=INDEX)
    assert code == 0 and "coverage: 1/2 src/widget, tools modules assigned" in out and "tools/report.py" in out


def test_count_extra_dirs_must_be_a_boolean(project):
    extra_tools(project)
    settings = project / "scripts/components_index.settings.json"
    settings.write_text(json.dumps(dict(json.loads(settings.read_text()), count_extra_dirs="yes")))
    code, out = tool(project, "stats", script=INDEX)
    assert code != 0 and "count_extra_dirs must be true or false" in out


def test_the_baseline_can_hold_a_module_of_a_counted_extra_folder(counted):
    assert tool(counted, "stats", "--write-baseline", script=INDEX)[0] == 0
    assert "tools/report.py" in (counted / "docs/components/unassigned-baseline.txt").read_text().split()
    assert tool(counted, "--check", "--strict", script=INDEX)[0] == 0


def test_show_prints_a_module_of_a_counted_extra_folder(counted):
    catalog(counted, entry("tools.report", "Print a size report", "tools/report.py"))
    code, out = tool(counted, "show", "tools.report", script=INDEX)
    assert code == 0 and "## tools/report.py (" in out and "report(rows)" in out


@pytest.mark.parametrize("key, value, stub", [
    ("extra_source_dirs", ["./tools"], "### tools.report"),
    ("extra_source_dirs", ["<absolute>"], "### tools.report"),
    ("package_dir", "./src/widget", "### widget.sizes"),
])
def test_draft_takes_a_folder_written_with_a_leading_dot(project, key, value, stub):
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    extra_tools(project, count=True)
    settings = project / "scripts/components_index.settings.json"
    if value == ["<absolute>"]:
        value = [str(project / "tools")]
    values = dict(json.loads(settings.read_text()), **{key: value})
    if key == "package_dir":
        values["count_extra_dirs"] = False
    settings.write_text(json.dumps(values))
    code, out = tool(project, "draft", script=INDEX)
    assert code == 0 and stub in out, out


def test_draft_keeps_the_package_name_as_it_is_for_the_area(project):
    (project / "src/widget_").mkdir()
    (project / "src/widget_/report.py").write_text('"""Report."""\n')
    settings = project / "scripts/components_index.settings.json"
    settings.write_text(json.dumps(dict(json.loads(settings.read_text()), package_dir="src/widget_", import_prefix="")))
    code, out = tool(project, "draft", script=INDEX)
    assert code == 0 and "### widget_.report" in out, out


def test_unassigned_modules_keep_the_order_of_their_paths(project):
    for name in ("src/widget/a.py", "src/widget/a/z.py"):
        (project / name).parent.mkdir(parents=True, exist_ok=True)
        (project / name).write_text('"""M."""\n')
    out = tool(project, "stats", script=INDEX)[1]
    assert out.index("src/widget/a/z.py") < out.index("src/widget/a.py\n")


def facts(project, *args):
    code, out = tool(project, "facts", *args, script=INDEX)
    assert code == 0, out
    return json.loads(out)


def test_facts_lists_components_edges_and_layers(project):
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    (project / "src/widget/cli.py").write_text('"""Cli."""\nfrom widget import sizes\n')
    (project / "tests").mkdir()
    (project / "tests/test_sizes.py").write_text("")
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py") + "- tests: tests/test_sizes.py\n",
            entry("cli.run", "Run commands", "src/widget/cli.py", status="experimental"),
            "\n### subsystem.report\n- does: Print sizes\n- verbs: report\n- status: canonical\n"
            "- components: cli.run, core.sizes\n")
    layers = project / "docs/components/layers.toml"
    layers.write_text('[rank]\ncore = 0\ncli = 1\n\n[[forbid]]\nfrom = "core"\nto = "cli"\n')
    found = facts(project)
    rows = found["facts"]
    assert found["format"] == "devtools-facts/1"
    assert rows["component_is_listed"] == [{"component": "cli.run"}, {"component": "core.sizes"}]
    assert {"component": "cli.run", "status": "experimental"} in rows["component_has_status"]
    assert {"component": "core.sizes", "area": "core"} in rows["component_in_area"]
    assert rows["component_uses"] == [{"caller": "cli.run", "callee": "core.sizes"}]
    assert rows["component_uses_in_cycle"] == []
    assert rows["component_has_test"] == [{"component": "core.sizes", "path": "tests/test_sizes.py"}]
    assert {"subsystem": "subsystem.report", "component": "cli.run"} in rows["subsystem_has_member"]
    assert rows["area_has_rank"] == [{"area": "cli", "rank": 1}, {"area": "core", "rank": 0}]
    assert rows["area_must_not_use"] == [{"source": "core", "target": "cli"}]
    assert set(found["types"]["facts"]) == set(rows), "every fact type is described"
    assert found["types"]["facts"]["component_uses"]["roles"] == [["caller", "component"], ["callee", "component"]]
    assert found["evidence"]["component_uses"] == [
        {"caller": "cli.run", "callee": "core.sizes", "imports": [["src/widget/cli.py", "src/widget/sizes.py"]]}]
    assert "src/widget" not in json.dumps(rows), "module paths stay out of the facts"

    out_file = project.parent / "facts.json"
    code, out = tool(project, "facts", "--out", str(out_file), script=INDEX)
    assert code == 0 and out == "" and json.loads(out_file.read_text()) == found

    layers.write_text('[rank]\ncore = 0\nweb = "high"\n\n[[forbid]]\nfrom = "core"\n')
    code, out = tool(project, "facts", script=INDEX)
    assert code == 1 and "layers.toml" in out and "whole number" in out and "from =" in out
    layers.write_text('[rank]\nweb = 2\n')
    code, out = tool(project, "facts", script=INDEX)
    assert code == 1 and "no component is in area web" in out


def test_facts_at_base_leaves_out_what_the_change_added(project):
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    (project / "src/widget/cli.py").write_text('"""Cli."""\n')
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py"),
            entry("cli.run", "Run commands", "src/widget/cli.py"))
    commit(project)
    (project / "src/widget/cli.py").write_text('"""Cli."""\nfrom widget import sizes\n')
    (project / "src/widget/export.py").write_text('"""Export."""\nfrom widget import sizes\n')
    catalog(project, entry("core.export", "Export a report", "src/widget/export.py"))
    (project / "docs/components/layers.toml").write_text('[[forbid]]\nfrom = "cli"\nto = "core"\n')

    head, base = facts(project), facts(project, "--base", "main")
    assert {"component": "core.export"} in head["facts"]["component_is_listed"]
    assert head["facts"]["component_uses"] == [{"caller": "cli.run", "callee": "core.sizes"},
                                               {"caller": "core.export", "callee": "core.sizes"}]
    assert base["facts"]["component_is_listed"] == [{"component": "cli.run"}, {"component": "core.sizes"}]
    assert base["facts"]["component_uses"] == []
    assert base["facts"]["area_must_not_use"] == head["facts"]["area_must_not_use"] != [], \
        "the layers are today's at both revisions"
    assert base["revision"] == head["revision"] != "", "nothing is committed since the base"


def test_facts_marks_every_edge_inside_a_cycle(project):
    for name, target in (("a", "b"), ("b", "c"), ("c", "a"), ("d", "a")):
        (project / "src/widget" / (name + ".py")).write_text('"""%s."""\nfrom widget import %s\n' % (name, target))
    (project / "src/widget/sub").mkdir()
    (project / "src/widget/sub/__init__.py").write_text('"""Re-exports."""\nfrom widget import c, b\n')
    catalog(project, *(entry("loop." + name, "Part " + name, "src/widget/%s.py" % name) for name in "bcd"),
            entry("loop.a", "Part a", "src/widget/a.py, src/widget/sub/"))
    found = facts(project)
    assert found["facts"]["component_uses_in_cycle"] == [
        {"caller": "loop.a", "callee": "loop.b"}, {"caller": "loop.b", "callee": "loop.c"},
        {"caller": "loop.c", "callee": "loop.a"}]
    uses = found["facts"]["component_uses"]
    assert len(uses) == 5 and {"caller": "loop.a", "callee": "loop.c"} in uses, \
        "an import only a package __init__ makes is a use, and is not part of the loop"
    assert next(row["imports"] for row in found["evidence"]["component_uses"]
                if (row["caller"], row["callee"]) == ("loop.a", "loop.b")) == [
        ["src/widget/a.py", "src/widget/b.py"], ["src/widget/sub/__init__.py", "src/widget/b.py"]], \
        "the import a package __init__ makes comes last"
    assert found["evidence"]["cycle_groups"] == [["loop.a", "loop.b", "loop.c"]]
    out = tool(project, "review", script=INDEX)[1]
    assert "## Loops of imports through three or more components (1)" in out
    assert "3 components: loop.a, loop.b, loop.c" in out


RULES = ".claude/skills/components/scripts/rules_check.py"
RULES_SETTINGS = ".claude/skills/components/scripts/rules_check.settings.json"


def layered(project, cli_imports_sizes=True):
    """Two components in two areas, the starter rules, and core forbidden to cli."""
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    (project / "src/widget/cli.py").write_text('"""Cli."""\n' + ("from widget import sizes\n" * cli_imports_sizes))
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py"),
            entry("cli.run", "Run commands", "src/widget/cli.py"))
    code, out = tool(project, "init", script=RULES)
    assert code == 0 and "wrote docs/components/rules.json" in out and "wrote docs/components/layers.toml" in out
    (project / "docs/components/layers.toml").write_text('[[forbid]]\nfrom = "cli"\nto = "core"\n')


def fake_gnd(project, report=None, exit_code=0, stderr="", newer=False, comparison=None, discovery=None, cases=None,
             synth_exit=0, synth_stderr="", settings=RULES_SETTINGS):
    """A stand-in for gnd: it keeps the model and the facts it is given and prints the report prepared for it.
    `check --help` names the flags of a GND newer than 0.3.0 when `newer`; with `--baseline-model` it keeps the
    base edition and prints `comparison`. With `discovery`, `gnd discover` has the guarded-join family and
    writes that report; with `cases`, `gnd synth --guarded-cases` writes that manifest, unless `synth_exit` is not 0:
    then it writes `synth_stderr` to standard error and exits with that code, leaving no manifest."""
    folder = project.parent / "fake-gnd"
    folder.mkdir(exist_ok=True)
    script = folder / "gnd"
    script.write_text(
        "#!%s\nimport shutil, sys\nfrom pathlib import Path\n"
        "here = Path(__file__).parent\n"
        "if '--help' in sys.argv:\n"
        "    print((here / 'help.txt').read_text()); sys.exit(0)\n"
        "if sys.argv[1] in ('discover', 'synth'):\n"
        "    (here / (sys.argv[1] + '-argv.txt')).write_text(' '.join(sys.argv[1:]))\n"
        "    shutil.copy(sys.argv[2], here / (sys.argv[1] + '-model.json'))\n"
        "    if sys.argv[1] == 'discover':\n"
        "        Path(sys.argv[sys.argv.index('--report') + 1]).write_text((here / 'discovery.json').read_text())\n"
        "    else:\n"
        "        refusal = int((here / 'synth-exit.txt').read_text())\n"
        "        if refusal:\n"
        "            sys.stderr.write((here / 'synth-stderr.txt').read_text()); sys.exit(refusal)\n"
        "        out = Path(sys.argv[sys.argv.index('--out') + 1]); out.mkdir()\n"
        "        (out / 'guarded-cases.json').write_text((here / 'cases.json').read_text())\n"
        "    sys.exit(0)\n"
        "if '--baseline-model' in sys.argv:\n"
        "    shutil.copy(sys.argv[sys.argv.index('--baseline-model') + 1], here / 'base-model.json')\n"
        "    print((here / 'comparison.json').read_text()); sys.exit(0)\n"
        "shutil.copy(sys.argv[2], here / 'model.json'); shutil.copy(sys.argv[3], here / 'head.facts.json')\n"
        "(here / 'argv.txt').write_text(' '.join(sys.argv[1:]))\n"
        "sys.stderr.write((here / 'stderr.txt').read_text())\n"
        "print((here / 'report.json').read_text())\n"
        "sys.exit(int((here / 'exit.txt').read_text()))\n" % sys.executable)
    script.chmod(0o755)
    (folder / "help.txt").write_text("usage: gnd check [--rule-ids] [--baseline BASE] [--allow-vacuous]"
                                     + (" [--baseline-model BASE] [--guarded-diagnostics]" if newer else "")
                                     + (" [--joined-relation FACT:SOURCE:TARGET]" if discovery is not None else "")
                                     + (" [--guarded-cases]" if cases is not None else ""))
    (folder / "comparison.json").write_text(json.dumps(comparison or {}))
    (folder / "discovery.json").write_text(json.dumps(discovery or {}))
    (folder / "cases.json").write_text(json.dumps(cases or {}))
    (folder / "synth-exit.txt").write_text(str(synth_exit))
    (folder / "synth-stderr.txt").write_text(synth_stderr)
    (folder / "base-model.json").unlink(missing_ok=True)
    (folder / "report.json").write_text(report if isinstance(report, str) else json.dumps(report or gnd_report()))
    (folder / "exit.txt").write_text(str(exit_code))
    (folder / "stderr.txt").write_text(stderr)
    (project / settings).write_text(json.dumps({"gnd_command": str(script)}))
    return folder


STARTER_IDS = ["no_forbidden_area_use", "no_use_of_a_higher_rank", "no_import_inside_a_loop",
               "canonical_component_has_a_test", "private_module_stays_in_its_component"]
PLAN_RULE = "plan_names_the_components_it_touches"  # the one starter rule about plans: only `check --phase` judges it


def rule_ids(model):
    """The ids of the rules in a model the script built, without the value lists it adds."""
    return [c["id"] for c in model["constraints"] if not c["id"].startswith("devtools_")]


def gnd_report(*verdicts, exit_code=0, version=15, rules=STARTER_IDS, baseline=None, **more):
    """A version-15 report with a verdict for each rule: the ones given, and a pass for the rest."""
    given = {v["address"] for v in verdicts}
    rest = [verdict(name, "pass") for name in rules if "constraint:" + name not in given]
    return {"schema_version": version, "exit_code": exit_code, "outcome": "accepted", "issues": [],
            "verdicts": list(verdicts) + rest, "baseline": baseline, **more}


def verdict(name, state, *offending, standing=(), reason=None):
    """A verdict on the rule `name`; `standing` lists the offending rows that were broken at the base too."""
    marks = ["standing" if row in standing else "new" for row in offending] if standing else None
    return {"address": "constraint:" + name, "addressing": "declared-id", "constraint_type": "guarded",
            "modality": "alethic", "verdict": state, "message": "as gnd words it", "remedy": None,
            "offending_facts": list(offending), "reason_code": reason,
            "novelty": ("standing" if marks and all(m == "standing" for m in marks) else "new") if marks else None,
            "row_novelty": marks}


USE = {"$a": "cli.run", "$b": "core.sizes", "$from": "cli", "$to": "core"}
OTHER = {"$a": "cli.old", "$b": "core.sizes", "$from": "cli", "$to": "core"}


def test_rules_init_never_overwrites(project):
    layered(project)
    path = project / "docs/components/rules.json"
    starter = path.read_text()
    assert [rule["id"] for rule in json.loads(starter)["rules"]] == STARTER_IDS + [PLAN_RULE]
    path.write_text('{"rules": []}\n')
    code, out = tool(project, "init", script=RULES)
    assert code == 0 and "docs/components/rules.json exists; left as it is" in out
    assert path.read_text() == '{"rules": []}\n' and "from = \"cli\"" in (project / "docs/components/layers.toml").read_text()
    code, out = tool(project, "init", "--print", script=RULES)
    assert code == 0 and starter in out and path.read_text() == '{"rules": []}\n'

    settings = project / "scripts/components_index.settings.json"
    settings.write_text(json.dumps(dict(json.loads(settings.read_text()), docs_dir="docs/index")))
    code, out = tool(project, "init", script=RULES)
    assert code == 0 and "wrote docs/index/rules.json" in out and "wrote docs/index/layers.toml" in out, \
        "the rules and the layers go where the index script reads the layers"


def test_rules_skips_without_gnd(project):
    layered(project)
    (project / RULES_SETTINGS).write_text(json.dumps({"gnd_command": "no-such-gnd-here"}))
    code, out = tool(project, "check", script=RULES)
    assert code == 0 and out.startswith("skip: gnd not found")
    assert tool(project, "check", "--require", script=RULES)[0] == 1


def test_rules_names_rule_id_and_import_evidence(project):
    layered(project)
    seen = fake_gnd(project, gnd_report(verdict("no_forbidden_area_use", "fail", USE),
                                        verdict("no_use_of_a_higher_rank", "vacuous"),
                                        verdict("canonical_component_has_a_test", "warning", {"$a": "cli.run"}),
                                        exit_code=1))
    code, out = tool(project, "check", script=RULES)
    assert code == 1, out
    assert ("fail: no_forbidden_area_use: a=cli.run b=core.sizes from=cli to=core (src/widget/cli.py -> src/widget/sizes.py)\n"
            "  remedy: This area must not use that one (a [[forbid]] pair in layers.toml): move the import, "
            "or the module to the component it belongs to\n") in out
    assert "warn: canonical_component_has_a_test: a=cli.run\n  remedy: A canonical component lists no test" in out
    assert "rules: 5 rule(s); 1 to fix, 1 warning(s)" in out

    model = json.loads((seen / "model.json").read_text())
    facts_seen = json.loads((seen / "head.facts.json").read_text())
    argv = (seen / "argv.txt").read_text()
    assert argv.startswith("check ") and "--rule-ids --allow-vacuous --format json" in argv and "--baseline" not in argv
    rules = [c for c in model["constraints"] if not c["id"].startswith("devtools_")]
    assert [c["id"] for c in rules] == STARTER_IDS
    assert all("level" not in c and "examples" not in c and c["remedy"] for c in rules)
    assert [c["modality"] for c in rules] == ["alethic", "alethic", "deontic", "deontic", "deontic"]
    assert {c["id"]: c.get("allowed") for c in model["constraints"] if c["id"].startswith("devtools_")} == {
        "devtools_component_has_status_status_values": ["canonical", "deprecated", "duplicate-of", "experimental", "external"],
        "devtools_area_values": ["cli", "core"]}, "the values a role can hold, for a literal outside them"
    assert {f["id"] for f in model["fact_types"]} == set(facts_seen["facts"]) == set(facts_seen["population"]["covers"])
    assert facts_seen["population"]["source"] == "tool-output"
    assert facts_seen["population"]["producer"].startswith("components_index.py facts @ ")
    assert facts_seen["facts"]["area_must_not_use"] == [{"source": "cli", "target": "core"}]

    code, out = tool(project, "check", "--format", "json", script=RULES)
    rows = json.loads(out)["rows"]
    assert code == 1 and rows[0]["rule"] == "no_forbidden_area_use" and rows[0]["binding"] == USE and rows[0]["new"]


def test_rules_reports_only_violations_new_since_base(project):
    layered(project, cli_imports_sizes=False)
    commit(project)
    (project / "src/widget/cli.py").write_text('"""Cli."""\nfrom widget import sizes\n')
    base = {"population": "base.pop.json", "new": 1, "standing": 1, "resolved": 0, "positional_keyed": 0, "undecided": 0}
    seen = fake_gnd(project, gnd_report(verdict("no_forbidden_area_use", "fail", OTHER, USE, standing=[OTHER]),
                                        exit_code=1, baseline=base))
    code, out = tool(project, "check", "--base", "main", script=RULES)
    assert code == 1, out
    assert "--baseline" in (seen / "argv.txt").read_text()
    assert "a=cli.run b=core.sizes" in out and out.count("fail:") == 1, "what was broken at the base is not news"
    assert "(src/widget/cli.py -> src/widget/sizes.py) [new import]" in out
    assert "rules against main (" in out and "1 to fix, 0 warning(s), 1 standing" in out
    assert json.loads(tool(project, "check", "--base", "main", "--format", "json", script=RULES)[1])["baseline"] == base
    fake_gnd(project, gnd_report(verdict("no_forbidden_area_use", "fail", OTHER, USE), exit_code=1))
    code, out = tool(project, "check", script=RULES)
    assert code == 1 and out.count("fail:") == 2 and "[new import]" not in out and "standing" not in out

    fake_gnd(project, gnd_report(verdict("no_import_inside_a_loop", "warning",
                                         *({"$a": "c.x%d" % n} for n in range(13)), standing=[{"$a": "none"}]),
                                 baseline=base))
    code, out = tool(project, "check", "--base", "main", script=RULES)
    assert code == 0 and out.count("warn:") == 10 and "… +3 more for no_import_inside_a_loop" in out
    assert tool(project, "check", "--base", "main", "--strict", script=RULES)[0] == 1


def test_rules_vacuous_is_not_a_failure(project):
    layered(project)
    fake_gnd(project, gnd_report(*(verdict(name, "vacuous") for name in STARTER_IDS), allow_vacuous=True))
    code, out = tool(project, "check", script=RULES)
    assert code == 0 and "0 to fix, 0 warning(s)" in out

    fake_gnd(project, gnd_report(verdict("no_use_of_a_higher_rank", "unchecked", reason="values-not-comparable"), exit_code=4))
    code, out = tool(project, "check", script=RULES)
    assert code == 1 and "fail: no_use_of_a_higher_rank\n  remedy: gnd could not decide this rule (values-not-comparable)" in out

    fake_gnd(project, {"schema_version": 15, "exit_code": 3, "outcome": "ill_formed",
                       "issues": [{"path": "$.constraints[0]", "message": "unknown fact type"}]}, exit_code=3)
    code, out = tool(project, "check", script=RULES)
    assert code == 2 and "gnd did not judge the rules (ill_formed, exit 3): $.constraints[0]: unknown fact type" in out
    fake_gnd(project, {"schema_version": 15, "exit_code": 70, "outcome": "internal_error", "issues": [],
                       "verdicts": [], "error": "boom"}, exit_code=70)
    code, out = tool(project, "check", script=RULES)
    assert code == 2 and "gnd did not judge the rules (internal_error, exit 70): boom" in out, \
        "a report with no verdicts is not a pass"
    fake_gnd(project, gnd_report(rules=STARTER_IDS[:3]))
    code, out = tool(project, "check", script=RULES)
    assert code == 2 and "gnd gave no verdict for: canonical_component_has_a_test" in out
    fake_gnd(project, gnd_report(verdict("no_such_rule", "fail", USE)))
    code, out = tool(project, "check", script=RULES)
    assert code == 2 and "gnd wrote a report this script cannot read" in out
    fake_gnd(project, gnd_report(version=7))
    code, out = tool(project, "check", script=RULES)
    assert code == 2 and "report version 7" in out
    fake_gnd(project, "Traceback: gnd broke", exit_code=70)
    code, out = tool(project, "check", script=RULES)
    assert code == 2 and "gnd check failed" in out
    fake_gnd(project, "", exit_code=64, stderr="usage: gnd check ...\ngnd check: error: unrecognized arguments: --rule-ids\n")
    code, out = tool(project, "check", script=RULES)
    assert code == 2 and "this GND has no --rule-ids: install get-nick-done 0.2.0 or newer" in out

    (project / "docs/components/rules.json").write_text('{"rules": [{"id": "Bad Id"}, {"id": "ok", "level": "maybe"}]}')
    code, out = tool(project, "check", script=RULES)
    assert code == 2 and "rule 1: needs an \"id\"" in out and "ok: \"level\" is must or should" in out


def test_rules_says_when_the_rules_file_changed(project):
    layered(project)
    commit(project)
    fake_gnd(project, gnd_report(baseline={"new": 0, "standing": 0}))
    code, out = tool(project, "check", "--base", "main", script=RULES)
    assert code == 0 and "reread:" not in out
    path = project / "docs/components/rules.json"
    path.write_text(path.read_text().replace('"must"', '"should"'))
    code, out = tool(project, "check", "--base", "main", script=RULES)
    assert code == 0 and "reread: rules changed in this change: docs/components/rules.json" in out


REAL_GND = os.environ.get("GND_COMMAND") or shutil.which("gnd")
NEWER_GND = bool(REAL_GND) and "--baseline-model" in subprocess.run(
    [*REAL_GND.split(), "check", "--help"], capture_output=True, text=True).stdout


def test_rules_say_when_a_rule_judged_nothing_or_names_a_value_nothing_holds(project):
    layered(project)
    silent = verdict("no_forbidden_area_use", "pass")
    silent["guarded_antecedent"] = {"binding_count": 0, "first_empty_atom_index": 2}
    counted = verdict("canonical_component_has_a_test", "pass")
    counted["guarded_antecedent"] = {"binding_count": 2, "first_empty_atom_index": None}
    warning = {"path": "$.constraints[3].antecedent[0].bind[status]", "rule_id": "semantic:guarded-literal-outside-domain",
               "message": "Literal lies outside the value domain declared by constraints[5]."}
    report = gnd_report(silent, counted, version=16, warnings=[warning])

    seen = fake_gnd(project, report)
    code, out = tool(project, "check", script=RULES)
    assert code == 2 and "report version 16" in out, "a GND that has no such flag was not asked for that report"
    assert "--guarded-diagnostics" not in (seen / "argv.txt").read_text()

    seen = fake_gnd(project, report, newer=True)
    code, out = tool(project, "check", script=RULES)
    assert code == 0, out
    assert "--guarded-diagnostics" in (seen / "argv.txt").read_text()
    assert ("reread: no_forbidden_area_use matched nothing: no binding gets past atom 2 (component_in_area) of its "
            "antecedent, though every fact it names has rows\n") in out
    assert ("reread: canonical_component_has_a_test: 'canonical' is not a value component_has_status.status can hold "
            "(canonical, deprecated, duplicate-of, experimental, external)\n") in out, "the rule and the role GND named"
    code, out = tool(project, "check", "--format", "json", script=RULES)
    assert json.loads(out)["bindings"] == {"no_forbidden_area_use": 0, "canonical_component_has_a_test": 2}

    rules = project / "docs/components/rules.json"
    rules.write_text(rules.read_text().replace('"no_import_inside_a_loop"', '"devtools_loop"'))
    code, out = tool(project, "check", script=RULES)
    assert code == 2 and "devtools_loop: an id starting with devtools_ is kept" in out


def test_rules_say_what_an_edit_of_the_rules_hides(project):
    layered(project)
    commit(project)
    rules = project / "docs/components/rules.json"
    rules.write_text(rules.read_text().replace('"no_import_inside_a_loop", "level": "should"', '"no_import_inside_a_loop", "level": "must"', 1)
                     .replace('"id": "no_forbidden_area_use"', '"id": "no_forbidden_area_use_2"'))
    gone = {"$a": "cli.run", "$b": "core.sizes", "$from": "cli", "$to": "core"}
    side = lambda modality: {"constraint_ref": "constraints[0]", "constraint_type": "guarded", "modality": modality, "verdict": "fail"}
    comparison = {"schema_version": "gnd-rule-edition-comparison/1", "exit_code": 0, "reason": None, "rules": [
        {"address": "constraint:no_forbidden_area_use", "pairing": "removed", "base": side("alethic"), "head": None,
         "delta": {"base_only": [gone], "head_only": [], "standing": []}, "reason": None},
        {"address": "constraint:canonical_component_has_a_test", "pairing": "paired", "base": side("alethic"),
         "head": side("deontic"), "delta": {"base_only": [{"$a": "x"}] * 5, "head_only": [], "standing": []}, "reason": None},
        {"address": "constraint:no_import_inside_a_loop", "pairing": "paired", "base": side("deontic"), "head": side("alethic"),
         "delta": None, "reason": "alignment-ambiguous"},
        {"address": "constraint:devtools_area_values", "pairing": "paired", "base": side("deontic"), "head": side("deontic"),
         "delta": {"base_only": [{"x": 1}], "head_only": [], "standing": []}, "reason": None}]}

    seen = fake_gnd(project, gnd_report(rules=["no_forbidden_area_use_2", *STARTER_IDS[1:]]), comparison=comparison)
    code, out = tool(project, "check", "--base", "main", script=RULES)
    assert code == 0 and "reread: rules changed in this change: docs/components/rules.json" in out, out
    assert not (seen / "base-model.json").exists(), "a GND without --baseline-model is not asked"

    seen = fake_gnd(project, gnd_report(rules=["no_forbidden_area_use_2", *STARTER_IDS[1:]], version=16), newer=True, comparison=comparison)
    code, out = tool(project, "check", "--base", "main", script=RULES)
    assert code == 0, out
    assert ("reread: no_forbidden_area_use was removed in this change; on this code it reported 1 finding(s); "
            "a=cli.run b=core.sizes from=cli to=core\n") in out
    assert ("reread: canonical_component_has_a_test was edited in this change and no longer reports 5 finding(s) it "
            "reported before; a=x; a=x; a=x; …\n") in out
    assert "reread: canonical_component_has_a_test went from must to should in this change\n" in out
    assert "reread: no_import_inside_a_loop: the two editions could not be compared (alignment-ambiguous)\n" in out
    assert "devtools_area_values" not in out, "the value lists the script adds are not rules"
    base = json.loads((seen / "base-model.json").read_text())
    assert rule_ids(base) == STARTER_IDS, "the base edition is the rules file at the base"
    assert rule_ids(json.loads((seen / "model.json").read_text()))[0] == "no_forbidden_area_use_2"

    commit(project)
    seen = fake_gnd(project, gnd_report(rules=["no_forbidden_area_use_2", *STARTER_IDS[1:]], version=16), newer=True, comparison=comparison)
    tool(project, "check", "--base", "HEAD", script=RULES)
    assert not (seen / "base-model.json").exists(), "rules that did not change are not compared"


def test_starter_rules_carry_examples_and_the_vocabulary_lists_match_the_phase_tool(project):
    rules = json.loads(tool(project, "init", "--print", script=RULES)[1].split("\n", 1)[1].rsplit("# docs/components/layers.toml", 1)[0])
    assert all(set(rule["examples"]) == {"fails", "passes"} for rule in rules["rules"]), "every starter rule shows both"
    spec = importlib.util.spec_from_file_location("rules_check", ROOT / "skills/components/scripts/rules_check.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    spec = importlib.util.spec_from_file_location("phase_tool", ROOT / "skills/phase/process-phase/scripts/phase_tool.py")
    phase_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(phase_module)
    assert module.PLAN_KEYS == sorted(phase_module.PLAN_KEYS)


@pytest.mark.skipif(not REAL_GND, reason="GND is not installed (put gnd on PATH or set GND_COMMAND)")
def test_rules_are_tested_on_their_own_examples_with_real_gnd(project):
    layered(project)
    (project / RULES_SETTINGS).write_text(json.dumps({"gnd_command": REAL_GND}))
    code, out = tool(project, "test", script=RULES)
    assert code == 0 and out.endswith("rules test: 6 rule(s), 12 example(s); 0 wrong\n"), out
    assert "note: no_import_inside_a_loop: the passing example 1 matched nothing" in out, "no loop: nothing to judge"

    path = project / "docs/components/rules.json"
    rules = json.loads(path.read_text())
    rules["rules"][3]["antecedent"][0]["bind"]["status"] = "canonicl"
    rules["rules"][0]["examples"]["passes"] = rules["rules"][0]["examples"]["fails"]
    rules["rules"].append({"id": "no_examples", "level": "should", "type": "guarded",
                           "antecedent": [{"fact_type": "component_is_listed", "bind": {"component": "$a"}}],
                           "consequent": {"atom": {"fact_type": "component_has_test", "bind": {"component": "$a", "path": "x"}}},
                           "examples": {"fails": {"component_is_lsted": [{"component": "a.b"}]}}})
    path.write_text(json.dumps(rules))
    code, out = tool(project, "test", script=RULES)
    assert code == 1, out
    assert "wrong: canonical_component_has_a_test: the failing example 1 does not break the rule" in out
    assert "wrong: no_forbidden_area_use: the passing example 1 breaks the rule: a=cli.run b=core.sizes from=cli to=core" in out
    assert "wrong: no_examples: the failing example 1 names component_is_lsted, which no fact type of this project is" in out
    assert out.endswith("7 rule(s), 13 example(s); 3 wrong\n"), out
    rules["rules"][-1]["examples"] = {"fails": "x"}
    path.write_text(json.dumps(rules))
    code, out = tool(project, "test", script=RULES)
    assert code == 2 and 'no_examples: "examples" is' in out


@pytest.mark.skipif(not NEWER_GND, reason="needs a GND newer than 0.3.0 (--guarded-diagnostics, --baseline-model)")
def test_a_misspelt_or_loosened_rule_is_named_with_newer_gnd(project):
    layered(project)
    (project / RULES_SETTINGS).write_text(json.dumps({"gnd_command": REAL_GND}))
    commit(project)
    path = project / "docs/components/rules.json"
    rules = json.loads(path.read_text())
    rules["rules"][3]["antecedent"][0]["bind"]["status"] = "canonicl"
    path.write_text(json.dumps(rules))
    code, out = tool(project, "check", "--base", "main", script=RULES)
    assert code == 0, out
    assert ("reread: canonical_component_has_a_test was edited in this change and no longer reports 2 finding(s) it "
            "reported before; a=cli.run; a=core.sizes\n") in out
    assert ("reread: canonical_component_has_a_test matched nothing: no binding gets past atom 0 (component_has_status) "
            "of its antecedent") in out
    assert "reread: canonical_component_has_a_test: 'canonicl' is not a value component_has_status.status can hold" in out
    code, out = tool(project, "test", script=RULES)
    assert code == 1 and "no binding gets past atom 0 (component_has_status)" in out, out


def forbidden(source, target, **more):
    """A forbidden pair as GND's guarded-join family proposes it: a use from `source` never reaches `target`."""
    return {"family": "guarded-join", "constraint": {"id": "gj_" + source + "_" + target, "type": "guarded", "antecedent": [
        {"fact_type": "component_uses", "bind": {"caller": "$a", "callee": "$b"}},
        {"fact_type": "component_in_area", "bind": {"component": "$a", "area": source}}],
        "consequent": {"absence": {"fact_type": "component_in_area", "bind": {"component": "$b", "area": target}}}}, **more}


def test_rules_suggest_reads_the_directions_the_code_keeps(project):
    layered(project)  # cli.run uses core.sizes, and layers.toml forbids cli to core
    fake_gnd(project)
    code, out = tool(project, "suggest", script=RULES)
    assert code == 0 and out.startswith("skip: suggest needs a GND whose `gnd discover` has the guarded-join family")
    assert tool(project, "suggest", "--require", script=RULES)[0] == 1

    ref = "ft%d#0" % list(facts(project)["types"]["facts"]).index("component_uses")
    discovery = {"joined_rules": {"reason": None}, "emitted": [forbidden("core", "cli"), forbidden("core", "core")],
                 "near_misses": [forbidden("cli", "core", violations=1, subjects=20, counterexamples=[ref])]}
    seen = fake_gnd(project, discovery=discovery)
    code, out = tool(project, "suggest", script=RULES)
    assert code == 0, out
    assert "--families guarded-join --joined-relation component_uses:caller:callee --joined-classifier " \
           "component_in_area:component:area" in (seen / "discover-argv.txt").read_text()
    assert "kept: core never uses cli (each uses it)\n" in out
    assert "almost:" not in out, "a pair layers.toml forbids is what `check` reports"
    assert "core never uses core" not in out, "a use inside one area is not a layer"

    layers = project / "docs/components/layers.toml"
    layers.write_text("")
    code, out = tool(project, "suggest", script=RULES)
    assert "almost: cli uses core in 1 of its 20 use(s): cli.run -> core.sizes (src/widget/cli.py -> src/widget/sizes.py)\n" in out
    assert out.endswith("2 component(s) in 2 area(s), 1 use(s); 1 near miss(es), 1 direction(s) the code keeps that "
                        "layers.toml does not say; --format toml prints them as [[forbid]] lines\n"), out
    code, out = tool(project, "suggest", "--format", "toml", script=RULES)
    assert tomllib.loads(out)["forbid"] == [{"from": "core", "to": "cli"}]
    code, out = tool(project, "suggest", "--format", "json", script=RULES)
    assert json.loads(out)["near_misses"][0]["rows"] == [
        {"caller": "cli.run", "callee": "core.sizes", "imports": [["src/widget/cli.py", "src/widget/sizes.py"]]}]

    layers.write_text("[rank]\ncore = 0\ncli = 1\n")
    code, out = tool(project, "suggest", script=RULES)
    assert "kept:" not in out, "a rank already says core does not use cli"

    fake_gnd(project, discovery={"joined_rules": {"reason": "coverage-gap"}})
    code, out = tool(project, "suggest", script=RULES)
    assert code == 2 and "could not look for rules over the areas: coverage-gap" in out


def test_rules_test_asks_gnd_for_the_cases_a_rule_cannot_have(project):
    layered(project)
    path = project / "docs/components/rules.json"
    rules = json.loads(path.read_text())
    for rule in rules["rules"]:
        rule.pop("examples")
    path.write_text(json.dumps(rules))
    manifest = {"schema_version": "gnd-guarded-cases/1", "rules": [
        {"rule_id": "no_forbidden_area_use", "reason": None, "cases": [{"kind": "failing"}, {"kind": "passing"}]},
        {"rule_id": "no_use_of_a_higher_rank", "reason": "no-failing-case", "cases": []},
        {"rule_id": "no_import_inside_a_loop", "reason": "no-passing-case", "cases": []},
        {"rule_id": "canonical_component_has_a_test", "reason": "search-limit", "cases": []},
        {"rule_id": "private_module_stays_in_its_component", "reason": "antecedent-unreachable", "cases": []}]}
    code, out = tool(project, "test", script=RULES)
    assert "can never" not in out, "a GND without --guarded-cases is not asked"

    seen = fake_gnd(project, cases=manifest)
    code, out = tool(project, "test", script=RULES)
    assert code == 1, out
    assert ("wrong: no_use_of_a_higher_rank can never fail: whatever matches its antecedent already meets its consequent "
            "(gnd synth --guarded-cases: no-failing-case)\n") in out
    assert "note: no_import_inside_a_loop can never pass once it applies: right for a ban, else reread it" in out
    assert "wrong: private_module_stays_in_its_component can never apply: no facts can match its antecedent" in out
    assert "search-limit" not in out, "a search that ran out says nothing about the rule"
    assert rule_ids(json.loads((seen / "synth-model.json").read_text())) == STARTER_IDS + [PLAN_RULE]

    fake_gnd(project, cases={"schema_version": "gnd-guarded-cases/9"})
    code, out = tool(project, "test", script=RULES)
    assert code == 0 and "note: gnd synth --guarded-cases wrote 'gnd-guarded-cases/9'" in out, out


def offered(command, flag):
    return bool(REAL_GND) and flag in subprocess.run([*REAL_GND.split(), command, "--help"],
                                                     capture_output=True, text=True).stdout


SYNTH_EXTRA = "needs the optional 'synth' extra"


def without_synth_extra(code: int, out: str) -> bool:
    """Whether `rules_check.py test` found nothing wrong (exit 0) and reported that GND built no cases for want
    of its synth extra. With anything wrong the answer is no: the refusal is then not the only thing to see."""
    return code == 0 and any(
        line.startswith("note: gnd synth --guarded-cases built no cases (exit 5): ") and SYNTH_EXTRA in line
        for line in out.splitlines())


def skip_without_synth_extra(code: int, out: str) -> None:
    """Skip the running test when GND lists --guarded-cases and cannot run it: the flag is in `gnd synth --help`
    with or without the extra, so `offered` cannot tell. Any other failure of `gnd synth`, and any rule or
    example `test` calls wrong, skips nothing."""
    if without_synth_extra(code, out):
        pytest.skip("this GND lacks its synth extra: uv tool install --force 'get-nick-done[synth]'")


EXTRA_MISSING = "ERROR: the synthetic-value generator needs the optional 'synth' extra.\n"  # what GND 0.4.0 prints


def rules_without_examples(project):
    """The starter rules with their examples taken out: the stand-in for gnd judges nothing, so `test` is left
    with what `gnd synth` says."""
    layered(project)
    path = project / "docs/components/rules.json"
    rules = json.loads(path.read_text())
    for rule in rules["rules"]:
        rule.pop("examples")
    path.write_text(json.dumps(rules))


def test_a_gnd_without_its_synth_extra_is_a_note_and_the_guard_skips(project):
    # A GND installed without [synth] lists --guarded-cases and refuses only when the command runs.
    rules_without_examples(project)
    fake_gnd(project, cases={}, synth_exit=5, synth_stderr=EXTRA_MISSING)
    code, out = tool(project, "test", script=RULES)
    assert code == 0, out
    assert ("note: gnd synth --guarded-cases built no cases (exit 5): ERROR: the synthetic-value generator needs "
            "the optional 'synth' extra.\n") in out
    assert without_synth_extra(code, out)
    with pytest.raises(pytest.skip.Exception, match="lacks its synth extra"):
        skip_without_synth_extra(code, out)


def test_the_guard_does_not_hide_a_rule_that_is_wrong(project):
    # The refusal is one line of the output; an example that is wrong is another, and still a failure.
    layered(project)  # the starter rules with their examples: the stand-in judges nothing, so each is "wrong"
    fake_gnd(project, cases={}, synth_exit=5, synth_stderr=EXTRA_MISSING)
    code, out = tool(project, "test", script=RULES)
    assert code == 1 and "wrong: no_forbidden_area_use: the failing example 1 does not break the rule" in out, out
    assert "note: gnd synth --guarded-cases built no cases (exit 5): " in out and SYNTH_EXTRA in out
    assert not without_synth_extra(code, out)
    assert skip_without_synth_extra(code, out) is None


@pytest.mark.parametrize("synth_exit, synth_stderr, cases", [
    (3, EXTRA_MISSING, {}),                                          # the extra's sentence, another exit
    (5, "ERROR: no solver\n", {}),                                   # exit 5, another reason
    (3, "ERROR: model validation failed: $.constraints[5]\n", {}),   # a model GND refuses
    (0, "", {"schema_version": "gnd-guarded-cases/1", "rules": []}),  # the cases were built
])
def test_the_guard_skips_for_the_missing_extra_only(project, synth_exit, synth_stderr, cases):
    rules_without_examples(project)
    fake_gnd(project, cases=cases, synth_exit=synth_exit, synth_stderr=synth_stderr)
    code, out = tool(project, "test", script=RULES)
    assert code == 0, out
    assert ("built no cases (exit %d)" % synth_exit in out) == bool(synth_exit), out
    assert not without_synth_extra(code, out)
    assert skip_without_synth_extra(code, out) is None


@pytest.mark.skipif(not offered("discover", "--joined-relation") or not offered("synth", "--guarded-cases"),
                    reason="needs a GND newer than 0.3.0 (gnd discover guarded-join, gnd synth --guarded-cases)")
def test_suggestions_and_generated_cases_with_newer_gnd(project):
    # core: a base and twenty components on it, one of which uses cli; cli uses core; app uses cli.
    (project / "src/widget/base.py").write_text('"""Base."""\n')
    (project / "src/widget/cli.py").write_text('"""Cli."""\nfrom widget import base\n')
    (project / "src/widget/app.py").write_text('"""App."""\nfrom widget import cli\n')
    parts = [entry("core.base", "Base", "src/widget/base.py"), entry("cli.run", "Run", "src/widget/cli.py"),
             entry("app.main", "Main", "src/widget/app.py")]
    for number in range(20):
        (project / ("src/widget/c%d.py" % number)).write_text(
            '"""Part."""\nfrom widget import base\n' + ("from widget import cli\n" if number == 0 else ""))
        parts.append(entry("core.c%d" % number, "Part %d" % number, "src/widget/c%d.py" % number))
    catalog(project, *parts)
    assert tool(project, "init", script=RULES)[0] == 0
    (project / RULES_SETTINGS).write_text(json.dumps({"gnd_command": REAL_GND}))
    code, out = tool(project, "suggest", script=RULES)
    assert code == 0, out
    assert ("almost: core uses cli in 1 of its 21 use(s); cli uses core 1 time(s), so this closes a loop: "
            "core.c0 -> cli.run (src/widget/c0.py -> src/widget/cli.py)\n") in out
    assert "kept: cli never uses app (each uses it)\n" in out

    path = project / "docs/components/rules.json"
    rules = json.loads(path.read_text())
    rules["rules"].append({"id": "cannot_fail", "level": "should", "type": "guarded",
                           "antecedent": [{"fact_type": "component_uses", "bind": {"caller": "$a", "callee": "$b"}}],
                           "consequent": {"atom": {"fact_type": "component_uses", "bind": {"caller": "$a", "callee": "$b"}}}})
    path.write_text(json.dumps(rules))
    code, out = tool(project, "test", script=RULES)
    skip_without_synth_extra(code, out)
    assert code == 1 and "wrong: cannot_fail can never fail" in out, out
    assert out.endswith("7 rule(s), 12 example(s); 1 wrong; 1 rule(s) without examples\n"), out


@pytest.mark.skipif(not REAL_GND, reason="GND is not installed (put gnd on PATH or set GND_COMMAND)")
def test_rules_with_real_gnd(project):
    layered(project, cli_imports_sizes=False)
    (project / RULES_SETTINGS).write_text(json.dumps({"gnd_command": REAL_GND}))
    commit(project)
    code, out = tool(project, "check", "--base", "main", script=RULES)
    assert code == 0 and "0 to fix, 0 warning(s), 2 standing" in out, out  # neither component lists a test
    (project / "src/widget/cli.py").write_text('"""Cli."""\nfrom widget import sizes\n')
    code, out = tool(project, "check", "--base", "main", script=RULES)
    assert code == 1, out
    assert "fail: no_forbidden_area_use: a=cli.run b=core.sizes from=cli to=core" in out and "\n  remedy: This area" in out
    assert "(src/widget/cli.py -> src/widget/sizes.py) [new import]" in out and "1 to fix, 0 warning(s), 2 standing" in out
    (project / "docs/components/layers.toml").write_text("[rank]\ncli = 0\ncore = 1\n")
    code, out = tool(project, "check", script=RULES)
    assert code == 1 and "fail: no_use_of_a_higher_rank:" in out and "rank=0 used=1" in out, out


def test_plan_facts_say_what_the_plans_say(project):
    folder = planned(project).parent
    (folder / "01-01-PLAN.md").write_text(PLAN.replace("turns_green: [", "golden_impact: none   # nothing regenerated\nturns_green: [")
                                          .replace("new_component:", "reuse: core.sizes, cli.run (adapt: one more command)\nnew_component:")
                                          .replace("- **files:**", "- **read_first:** `src/widget/cli.py`\n- **files:**"))
    (folder / "01-02-PLAN.md").write_text(plan_text("02", wave=2, depends_on="[01]", files="`src/widget/*.py`"))
    (folder / "01-03-PLAN.md").write_text(plan_text("03", wave=3, depends_on="[01-02]", files="`docs/guide.md`"))
    code, env = phase(project, "facts", "--phase", "1")
    assert code == 0 and env["data"]["format"] == "devtools-facts/1" and env["data"]["phase"] == "01", env
    rows = env["data"]["facts"]
    assert rows["plan_in_wave"] == [{"plan": "01-01", "wave": 1}, {"plan": "01-02", "wave": 2}, {"plan": "01-03", "wave": 3}]
    assert rows["plan_depends_on"] == [{"plan": "01-02", "earlier": "01-01"}, {"plan": "01-03", "earlier": "01-02"}]
    assert {"plan": "01-03", "earlier": "01-01"} in rows["plan_runs_after"] and len(rows["plan_runs_after"]) == 3
    assert {"plan": "01-01", "requirement": "REQ-CORE-001"} in rows["plan_names_requirement"]
    assert [r["component"] for r in rows["plan_reuses_component"]] == ["cli.run", "core.sizes"]
    assert {"plan": "01-01", "component": "fs.scan"} in rows["plan_adds_component"]
    assert rows["plan_declares"] == [{"plan": "01-01", "key": "golden_impact", "value": "none"}]
    assert {"task": "01-02-T1", "plan": "01-02"} in rows["task_in_plan"]
    assert {"task": "01-01-T1", "type": "auto"} in rows["task_has_type"]
    assert {"task": "01-01-T1", "test": "tests/acceptance/p01_scan/test_scan.py::test_lists_files"} in rows["task_turns_green"]
    assert [r["path"] for r in rows["task_names_file"] if r["task"] == "01-01-T1"] == ["src/widget/scan.py", "tests/unit/"]
    assert {"task": "01-02-T1", "path": "src/widget/*.py"} in rows["task_names_file"], "an entry is passed on as written"
    assert rows["task_reads_first"] == [{"task": "01-01-T1", "path": "src/widget/cli.py"}]
    assert {"test": "tests/acceptance/p01_scan/test_scan.py::test_skips_hidden", "kind": "contract"} in rows["test_is_in_contract"]
    assert {"test": "tests/acceptance/p01_scan/test_scan.py::test_sizes[kb, mb]", "kind": "guard"} in rows["test_is_in_contract"]
    assert set(env["data"]["types"]["facts"]) == set(rows), "every fact type is described"
    assert env["data"]["evidence"]["plans"]["01-02"] == ".planning/phases/01-scan/01-02-PLAN.md"

    code, env = phase(project, "facts", "--phase", "2")
    assert code == 1 and env["error"]["code"] == "NO_PLANS"


def test_facts_can_list_the_files_of_each_component(project):
    layered(project)
    (project / "src/widget/extra").mkdir()
    (project / "src/widget/extra/more.py").write_text('"""More."""\n')
    catalog(project, entry("core.extra", "Extra things", "src/widget/extra/"))
    assert "component_has_module" not in facts(project)["facts"], "only on request: a file path makes a renamed file a new fact"
    found = facts(project, "--modules")
    assert found["facts"]["component_has_module"] == [
        {"component": "cli.run", "path": "src/widget/cli.py"},
        {"component": "core.extra", "path": "src/widget/extra/more.py"},
        {"component": "core.sizes", "path": "src/widget/sizes.py"}]
    assert found["types"]["facts"]["component_has_module"]["roles"] == [["component", "component"], ["path", "path"]]
    assert found["facts"]["module_imports"] == [{"importer": "src/widget/cli.py", "imported": "src/widget/sizes.py"}]
    assert found["facts"]["module_is_private"] == []

    commit(project)
    (project / "src/widget/_impl.py").write_text('"""Private."""\n')
    (project / "src/widget/extra/_inner").mkdir()
    (project / "src/widget/extra/_inner/deep.py").write_text('"""In a private folder."""\nfrom widget import _impl\n')
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\nfrom widget import _impl\n')
    path = project / "docs/components/COMPONENTS.md"
    path.write_text(path.read_text().replace("- modules: src/widget/sizes.py", "- modules: src/widget/sizes.py, src/widget/_impl.py"))
    rows = facts(project, "--modules")["facts"]
    assert rows["module_is_private"] == [{"path": "src/widget/_impl.py"}, {"path": "src/widget/extra/_inner/deep.py"}], \
        "by the file's name or a folder's; __init__.py is not private"
    assert {"importer": "src/widget/extra/_inner/deep.py", "imported": "src/widget/_impl.py"} in rows["module_imports"]
    assert {"component": "core.sizes", "path": "src/widget/_impl.py"} in rows["component_has_module"]
    before = facts(project, "--modules", "--base", "main")["facts"]
    assert before["module_is_private"] == [] and "_impl" not in json.dumps(before), "the files as they were at the base"
    assert before["module_imports"] == [{"importer": "src/widget/cli.py", "imported": "src/widget/sizes.py"}]


def component_plan(reuse=""):
    """PLAN with a task that changes sizes.py, reads cli.py first and names a file that does not exist yet;
    `reuse` is the reuse: line of its Reuse section."""
    return (PLAN.replace("new_component:", "reuse: %s\nnew_component:" % reuse if reuse else "new_component:")
            .replace("- **files:** `src/widget/scan.py`, `tests/unit/`",
                     "- **read_first:** `src/widget/cli.py`\n- **files:** `src/widget/siz*.py`, `src/widget/new.py`"))


def planned_over_components(project):
    """Phase 1 with the plan of `component_plan`, over the two components of `layered` and a subsystem of both."""
    plan = planned(project)
    layered(project)
    catalog(project, "\n### subsystem.report\n- does: Print sizes\n- verbs: report\n- status: canonical\n"
                     "- components: cli.run, core.sizes\n")
    plan.write_text(component_plan())
    return plan


def test_rules_ask_for_the_files_only_when_a_rule_names_one(project):
    layered(project)
    commit(project)
    seen = fake_gnd(project)
    assert tool(project, "check", "--base", "main", script=RULES)[0] == 0
    model = json.loads((seen / "model.json").read_text())
    rows = json.loads((seen / "head.facts.json").read_text())["facts"]
    assert {"module_imports", "module_is_private", "component_has_module"} <= {f["id"] for f in model["fact_types"]}
    assert rows["module_imports"] == [{"importer": "src/widget/cli.py", "imported": "src/widget/sizes.py"}]

    rules = project / "docs/components/rules.json"
    kept = [rule for rule in json.loads(rules.read_text())["rules"] if rule["id"] != "private_module_stays_in_its_component"]
    rules.write_text(json.dumps({"rules": kept}))
    fake_gnd(project, gnd_report(rules=STARTER_IDS[:4]))
    code, out = tool(project, "check", "--base", "main", script=RULES)
    assert code == 0 and "rules against main" in out and "4 rule(s)" in out, out
    rows = json.loads((seen / "head.facts.json").read_text())["facts"]
    assert "module_imports" not in rows and "src/widget" not in json.dumps(rows), "no rule names a file: no file is a fact"


@pytest.mark.skipif(not REAL_GND, reason="GND is not installed (put gnd on PATH or set GND_COMMAND)")
def test_a_private_file_is_used_inside_its_component_with_real_gnd(project):
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\nfrom widget import _impl\n')
    (project / "src/widget/_impl.py").write_text('"""Private."""\n')
    (project / "src/widget/cli.py").write_text('"""Cli."""\n')
    (project / "src/widget/old.py").write_text('"""Old."""\nfrom widget import _impl\n')
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py, src/widget/_impl.py"),
            entry("cli.run", "Run commands", "src/widget/cli.py"), entry("cli.old", "Old commands", "src/widget/old.py"))
    assert tool(project, "init", script=RULES)[0] == 0
    (project / RULES_SETTINGS).write_text(json.dumps({"gnd_command": REAL_GND}))
    commit(project)
    code, out = tool(project, "check", "--base", "main", "--strict", script=RULES)
    assert "private_module_stays_in_its_component" not in out, out  # sizes.py is in the component; old.py was there before
    (project / "src/widget/cli.py").write_text('"""Cli."""\nfrom widget import _impl\n')
    code, out = tool(project, "check", "--base", "main", script=RULES)
    assert code == 0 and ("warn: private_module_stays_in_its_component: a=src/widget/cli.py b=src/widget/_impl.py "
                          "c=core.sizes\n  remedy: A file imports a private file") in out, out
    assert out.count("warn: private_module_stays_in_its_component") == 1, "the import that was already there is standing"
    code, out = tool(project, "check", script=RULES)
    assert out.count("warn: private_module_stays_in_its_component") == 2, "with no base, both are listed"


def test_rules_about_plans_are_judged_for_a_phase_only(project):
    plan = planned_over_components(project)
    broken = {"$task": "01-01-T1", "$component": "core.sizes", "$plan": "01-01"}
    seen = fake_gnd(project)
    code, out = tool(project, "check", script=RULES)
    assert code == 0 and "rules: 5 rule(s); 0 to fix" in out, out
    assert rule_ids(json.loads((seen / "model.json").read_text())) == STARTER_IDS

    seen = fake_gnd(project, gnd_report(verdict(PLAN_RULE, "warning", broken), rules=[PLAN_RULE]))
    code, out = tool(project, "check", "--phase", "1", script=RULES)
    assert code == 0 and out == (
        "warn: plan_names_the_components_it_touches: task=01-01-T1 component=core.sizes plan=01-01 "
        "(.planning/phases/01-scan/01-01-PLAN.md)\n"
        "  remedy: A task changes a file of a component the plan does not name: add the component to the "
        "plan's reuse: line, or to new_component: if the plan creates it\n"
        "plan rules for phase 01: 1 rule(s); 0 to fix, 1 warning(s)\n"), out
    assert tool(project, "check", "--phase", "1", "--strict", script=RULES)[0] == 1
    model = json.loads((seen / "model.json").read_text())
    rows = json.loads((seen / "head.facts.json").read_text())["facts"]
    assert rule_ids(model) == [PLAN_RULE] and "about" not in model["constraints"][0]
    assert "devtools_task_has_type_type_values" in {c["id"] for c in model["constraints"]}
    assert "--baseline" not in (seen / "argv.txt").read_text()
    assert {f["id"] for f in model["fact_types"]} == set(rows), "the component facts, the plan facts and the joined ones"
    assert rows["task_touches_component"] == [{"task": "01-01-T1", "component": "core.sizes"}], "a pattern names a file"
    assert rows["task_reads_component"] == [{"task": "01-01-T1", "component": "cli.run"}]
    assert rows["task_adds_file"] == [{"task": "01-01-T1", "path": "src/widget/new.py"}]
    assert rows["plan_names_component"] == [{"plan": "01-01", "component": "fs.scan"}]
    assert {"component": "core.sizes", "path": "src/widget/sizes.py"} in rows["component_has_module"]

    plan.write_text(component_plan(reuse="subsystem.report"))
    fake_gnd(project, gnd_report(rules=[PLAN_RULE]))
    code, out = tool(project, "check", "--phase", "1", "--format", "json", script=RULES)
    assert code == 0 and json.loads(out) == {"rows": [], "notes": [], "bindings": {},
                                        "summary": "plan rules for phase 01: 1 rule(s); 0 to fix, 0 warning(s)"}
    rows = json.loads((project.parent / "fake-gnd/head.facts.json").read_text())["facts"]
    assert {"plan": "01-01", "component": "core.sizes"} in rows["plan_names_component"], "a subsystem names its members"

    code, out = tool(project, "check", "--phase", "1", "--base", "main", script=RULES)
    assert code == 2 and "leave out --base" in out
    code, out = tool(project, "check", "--phase", "2", script=RULES)
    assert code == 2 and "rules_check: " in out and "phase 02 has no plan" in out
    rules = project / "docs/components/rules.json"
    rules.write_text(rules.read_text().replace('"about": "plans"', '"about": "plan"'))
    code, out = tool(project, "check", script=RULES)
    assert code == 2 and 'plan_names_the_components_it_touches: "about" is components or plans' in out


def test_plan_rules_need_the_phase_tool_and_skip_without_gnd(project):
    planned_over_components(project)
    (project / RULES_SETTINGS).write_text(json.dumps({"gnd_command": "no-such-gnd"}))
    code, out = tool(project, "check", "--phase", "1", script=RULES)
    assert code == 0 and out.startswith("skip: gnd not found"), out
    assert tool(project, "check", "--phase", "1", "--require", script=RULES)[0] == 1
    seen = fake_gnd(project)
    (project / RULES_SETTINGS).write_text(json.dumps({"gnd_command": str(seen / "gnd"), "phase_script": "tools/phase_tool.py"}))
    code, out = tool(project, "check", "--phase", "1", script=RULES)
    assert code == 2 and "tools/phase_tool.py is missing (phase_script in rules_check.settings.json)" in out


@pytest.mark.skipif(not REAL_GND, reason="GND is not installed (put gnd on PATH or set GND_COMMAND)")
def test_plan_rules_with_real_gnd(project):
    plan = planned_over_components(project)
    (project / RULES_SETTINGS).write_text(json.dumps({"gnd_command": REAL_GND}))
    code, out = tool(project, "check", "--phase", "1", script=RULES)
    assert code == 0, out
    assert "warn: plan_names_the_components_it_touches: task=01-01-T1 component=core.sizes plan=01-01" in out, out
    assert "plan rules for phase 01: 1 rule(s); 0 to fix, 1 warning(s)" in out
    plan.write_text(component_plan(reuse="core.sizes"))
    code, out = tool(project, "check", "--phase", "1", script=RULES)
    assert code == 0 and out == "plan rules for phase 01: 1 rule(s); 0 to fix, 0 warning(s)\n", out
    code, out = tool(project, "check", script=RULES)
    assert "rules: 5 rule(s)" in out, out


def test_review_lists_places_to_look(project):
    (project / "src/widget/sizes.py").write_text(
        '"""Sizes."""\nfrom widget import export\n\n\ndef humanize(n):\n    """Format n."""\n')
    (project / "src/widget/export.py").write_text(
        'from widget import sizes\n\n\ndef humanize(n):\n    """Call the other one."""\n\n\n'
        'def render(n):\n    """Render n."""\n')
    (project / "src/widget/loose.py").write_text('"""Loose."""\n\n\ndef render(n):\n    """Render n again."""\n')
    (project / "tests").mkdir()
    (project / "tests/test_sizes.py").write_text("from widget.sizes import humanize\n")
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py"),
            entry("core.export", "Export a report", "src/widget/export.py"))
    commit(project)
    with (project / "src/widget/sizes.py").open("a") as stream:
        stream.write('\n\ndef parse(text):\n    """Read a size."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    commit(project)
    code, out = tool(project, "review", script=INDEX)
    assert code == 0
    assert "core.sizes: 1 commit(s) to its modules since " in out and "when its does and verbs were last edited" in out
    assert "core.export: 1 commit" not in out
    assert ("core.export <-> core.sizes: core.export imports core.sizes in 1 place(s): "
            "src/widget/export.py -> src/widget/sizes.py; core.sizes imports core.export in 1 place(s)") in out
    assert "render (same signature): src/widget/export.py (core.export), src/widget/loose.py (no component)" in out
    assert "humanize" not in out, "a definition whose module imports the other one is a wrapper, not a copy"
    assert "core.sizes: tests/test_sizes.py" in out
    assert "## Modules with no docstring (the search cannot describe them) (1)\nsrc/widget/export.py" in out
    assert "## Modules with no component (2)" in out and "src/widget/loose.py" in out
    assert "## Retired components that are still called (0)" in out, "an empty group is printed with its count"
    assert out.rstrip().splitlines()[-1].startswith("review: ")

    catalog(project, entry("core.loose", "Loose ends", "src/widget/loose.py") + "- distinct_from: core.export\n")
    out = tool(project, "review", script=INDEX)[1]
    assert "render" not in out, "a pair recorded as separate on purpose is not a lead"
    area = tool(project, "review", "core.siz", script=INDEX)[1]
    assert "core.export <-> core.sizes" in area and "## Modules with no docstring (the search cannot describe them) (0)" in area
    assert area.rstrip().splitlines()[-1].startswith("review for core.siz: ")
    catalog(project, HOLDS_PACKAGE)
    prove_index(project)
    assert "component core.sizes [2/2: byte, size]:" in tool(project, "search", "--explain", "byte", "sizes", script=INDEX)[1]

    code, out = tool(project, "show", "core.sizes", script=INDEX)
    assert code == 0 and "## src/widget/sizes.py (" in out
    assert "imports: src/widget/export.py (core.export)" in out
    assert "imported from tests and scripts: 1 file(s): tests/test_sizes.py" in out

    path = project / "docs/components/COMPONENTS.md"
    path.write_text(path.read_text().replace("- does: Loose ends", "- does: Loose ends\n- does: And more"))
    code, out = tool(project, "write", script=INDEX)
    assert code == 1 and "core.loose: does appears twice" in out


def test_changed_does_not_call_a_regrouped_import_new(project):
    for name, body in (("old", '"""Old."""\n'), ("report", '"""Report."""\nfrom widget import old\n'),
                       ("rows", '"""Rows."""\nfrom widget import old\n')):
        (project / "src/widget" / (name + ".py")).write_text(body)
    catalog(project, entry("core.package", "Hold the package", "src/widget/__init__.py"),
            entry("core.old", "The old way", "src/widget/old.py", status="deprecated"),
            entry("core.report", "Build a report", "src/widget/report.py, src/widget/rows.py"))
    commit(project)
    path = project / "docs/components/COMPONENTS.md"
    path.write_text(path.read_text().replace("src/widget/report.py, src/widget/rows.py", "src/widget/report.py"))
    catalog(project, entry("core.rows", "Build rows", "src/widget/rows.py"))
    code, out = tool(project, "changed", "--base", "main", "--strict", script=INDEX)
    assert "warn:" not in out, out
    # The regrouping is no new caller, but it is a change to the component that gave the module up: the
    # owner's ruling of 2026-11-26 on review pr-51-r1 (test_changed_asks_both_components_when_a_module_moves...).
    assert code == 1 and "reread: core.report (only modules edited): src/widget/rows.py\n" in out, out
    assert tool(project, "changed", "--base", "main", script=INDEX)[0] == 0


def test_the_baseline_cannot_take_a_new_module_in_exchange_for_an_old_one(project):
    for name in ("a", "b"):
        (project / "src/widget" / (name + ".py")).write_text('"""%s."""\n' % name)
    catalog(project, entry("core.package", "Hold the package", "src/widget/__init__.py"))
    code, out = tool(project, "stats", "--write-baseline", script=INDEX)
    assert code == 0 and (project / "docs/components/unassigned-baseline.txt").read_text().split() == [
        "src/widget/a.py", "src/widget/b.py"]
    (project / "src/widget/c.py").write_text('"""c."""\n')
    catalog(project, entry("core.a", "Do a", "src/widget/a.py"))
    code, out = tool(project, "stats", "--write-baseline", script=INDEX)
    assert code == 1 and "unassigned baseline cannot grow" in out and "src/widget/c.py" in out
    assert tool(project, "--check", "--strict", script=INDEX)[0] == 1
    code, out = tool(project, "--strict", script=INDEX)
    assert code == 2 and "--strict goes with --check" in out

    out = tool(project, "draft", "--only", "src/widget/c", script=INDEX)[1]
    assert "1 module(s)" in out and "### widget.c" in out and "widget.b" not in out
    assert "imported by (0): nothing in the package" in out
    out = tool(project, "list", script=INDEX)[1]
    assert "## core (2)" in out and "core.a: Do a" in out


def test_search_reads_a_file_again_only_when_it_changed(standalone_index):
    project = standalone_index
    (project / "src/widget/scan.py").write_text('"""Walk a folder."""\ndef walk_folder(path):\n    """List files."""\n')
    catalog(project, entry("core.scan", "Walk a folder and list its files.", "src/widget/scan.py"))
    first = tool(project, "search", "walk", "folder", script=INDEX)
    assert "component core.scan" in first[1] and "module src/widget/scan.py" in first[1]
    assert list((project.parent / "cache/components-index").glob("*.json")), "the first search saves what it parsed"
    assert tool(project, "search", "walk", "folder", script=INDEX) == first
    assert tool(project, "search", "walk", "folder", "--no-cache", script=INDEX) == first
    # A changed file is read again: the new name is found, and the saved copy is not trusted.
    (project / "src/widget/scan.py").write_text('"""Walk a folder."""\ndef checksum_everything(path):\n    """Hash."""\n')
    assert "module src/widget/scan.py" in tool(project, "search", "checksum", "everything", script=INDEX)[1]
    # A damaged cache file only costs time.
    for saved in (project.parent / "cache/components-index").glob("*.json"):
        saved.write_text("not json")
    assert "module src/widget/scan.py" in tool(project, "search", "checksum", "everything", script=INDEX)[1]


def test_search_names_the_symbol_and_reads_the_whole_docstring(standalone_index):
    project = standalone_index
    (project / "src/widget/graph.py").write_text(
        '"""Graph helpers.\n\nStrongly connected components live here.\n"""\n\n\n'
        'def ring_pairs(edges):\n    """Every genuine cycle among the edges.\n\n'
        "    Tarjan's SCC over the edge graph, with acyclic-prefix subtraction.\n"
        '    """\n\n\ndef count(edges):\n    """How many edges."""\n\n\n'
        'def _sccs(edges):\n    """Iterative Tarjan with lowlink values."""\n\n\n'
        'class _Stack:\n    """Node stack."""\n\n    def push(self, node):\n        """Push a node; its lowlink is set."""\n')
    catalog(project, entry("core.graph", "Find cycles in a graph.", "src/widget/graph.py"))
    # The pages list the public names only; `show` keeps the private ones on its "also defines" line.
    page = (project / "docs/components/modules/_root.md").read_text()
    assert "ring_pairs" in page and "_sccs" not in page and "_Stack" not in page
    shown = tool(project, "show", "core.graph", script=INDEX)[1]
    assert "  18: _sccs" not in shown and "also defines: _sccs, _Stack" in shown, shown
    # An exact function name names the symbol and its line under its module, and not the other symbol.
    out = tool(project, "search", "ring_pairs", script=INDEX)[1]
    assert ("module src/widget/graph.py: Graph helpers.\n"
            "  symbol widget.graph.ring_pairs (line 7): Every genuine cycle among the edges.\n") in out, out
    assert "widget.graph.count" not in out
    # A word from the third docstring line finds the function; the summary shown is still the first line.
    out = tool(project, "search", "--explain", "tarjan", script=INDEX)[1]
    assert "  symbol widget.graph.ring_pairs (line 7) [1/1: tarjan]: Every genuine cycle among the edges." in out, out
    assert "acyclic" not in out
    assert "  symbol widget.graph._sccs (line 18, private) [1/1: tarjan]: Iterative Tarjan with lowlink values." in out, out
    # A later line of the module docstring is searched too; a module hit with no matching symbol lists none.
    out = tool(project, "search", "strongly", "connected", script=INDEX)[1]
    assert "module src/widget/graph.py: Graph helpers.\nno component matched" in out, out
    # A private function, and a method of a private class, are searched too and marked as private.
    out = tool(project, "search", "lowlink", script=INDEX)[1]
    assert ("  symbol widget.graph._sccs (line 18, private): Iterative Tarjan with lowlink values.\n"
            "  symbol widget.graph._Stack.push (line 25, private): Push a node; its lowlink is set.\n") in out, out
    # The same with and without the cache.
    assert tool(project, "search", "tarjan", script=INDEX) == tool(project, "search", "tarjan", "--no-cache", script=INDEX)


def test_scope_check_ignores_the_supervisors_own_files(project):
    setup_widget_roadmap(project)
    (project / "docs/components/COMPONENTS.md").unlink()  # Exercise the scope-only gate.
    commit(project)
    (project / "src/widget/new.py").write_text("X = 1\n")
    evidence = project / ".planning/phases/01-first-phase/01-EVIDENCE/briefs"
    evidence.mkdir(parents=True)
    (evidence / "brief.md").write_text("a\nb\nc\n")
    gate = ".claude/skills/process-phase/scripts/codex_gate.py"
    code, out = tool(project, "--allow", "src/widget/*", "--max-added", "2", script=gate)
    assert code == 1 and "outside allowlist" in out and "added 4 lines" in out
    code, out = tool(project, "--json", "--allow", "src/widget/*", "--max-added", "2", script=gate)
    assert code == 1 and json.loads(out)["added"] == 4 and json.loads(out)["violations"]
    code, out = tool(project, "--allow", "src/widget/*", "--ignore", ".planning/phases/*-EVIDENCE/*",
                     "--max-added", "2", script=gate)
    assert code == 0 and out.strip() == "ok 1 files, 1 added"


POOL = ".claude/skills/process-phase/scripts/coder_pool.py"
TEAM = """[roles]
coders = ["codex", "agy"]

[parallel]
max_tracks = 3
max_sessions_per_account = 2

[coders.codex]
model = "big"
effort = "medium"
"""


def stand_ins(project, on_path):
    """A folder to use as PATH: git, and an empty stand-in for each named assistant."""
    bin_dir = project.parent / "bin"
    shutil.rmtree(bin_dir, ignore_errors=True)
    bin_dir.mkdir()
    for name, body in [(name, "") for name in on_path] + [("git", 'exec "%s" "$@"\n' % GIT)]:
        (bin_dir / name).write_text("#!/bin/sh\n" + body)
        (bin_dir / name).chmod(0o755)
    return bin_dir


def pool(project, on_path, *args, cwd=None):
    """Run the coder-pool command with nothing on PATH but git and an empty stand-in for each named assistant."""
    proc = subprocess.run([sys.executable, POOL, "show", *args], cwd=cwd or project, capture_output=True, text=True,
                          env={**os.environ, "PATH": str(stand_ins(project, on_path))})
    return proc.returncode, proc.stdout + proc.stderr


def coders(project, text, name=".devtools/coders.toml"):
    (project / name).parent.mkdir(exist_ok=True)
    (project / name).write_text(text)


def test_coder_pool_from_the_team_file_alone(project):
    coders(project, TEAM)
    code, out = pool(project, ["codex", "agy", "claude"])
    assert code == 0 and out == (
        "coders:\n  codex/default: model=big effort=medium risk=any\n  agy/default: model= effort= risk=any\n"
        "parallel:\n  max_tracks: 3\n  max_sessions_per_account: 2\n  capacity: 4\n  effective_tracks: 3\n")
    code, out = pool(project, ["codex", "claude"])
    assert code == 0 and "agy/" not in out and "capacity: 2" in out and "effective_tracks: 2" in out
    assert "warning: coders: agy not on PATH, dropped" in out


def test_a_developers_local_file_overrides_the_team_file(project):
    coders(project, TEAM)
    coders(project, '[roles]\ncoders = ["codex"]\n\n[parallel]\nmax_tracks = 12\n\n[coders.codex]\neffort = "high"\n'
           'stuck_model = "bigger"\naccounts = [\n  { name = "A" },\n  { name = "B", env = { CODEX_HOME = "/x/b" } },\n]\n',
           ".devtools/coders.local.toml")
    code, out = pool(project, ["codex", "agy"], "--json")
    data = json.loads(out)
    assert code == 0 and data["warnings"] == [] and sorted(data["installed"]) == ["agy", "codex"]
    assert [(e["tool"], e["account"], e["model"], e["effort"], e["risk"], e["env"]) for e in data["coders"]["pool"]] == [
        ("codex", "A", "big", "high", "any", {}), ("codex", "B", "big", "high", "any", {"CODEX_HOME": "/x/b"})]
    assert [e["stuck_model"] for e in data["coders"]["pool"]] == ["bigger", "bigger"]
    assert {key: value for key, value in data["coders"].items() if key != "pool"} == {
        "fallback": False, "max_tracks": 12, "max_sessions_per_account": 2, "capacity": 4, "effective_tracks": 4}
    assert "  codex/B: model=big effort=high risk=any stuck_model=bigger CODEX_HOME=/x/b\n" in pool(project, ["codex", "agy"])[1]


def test_a_worktree_without_a_local_file_reads_the_main_checkouts(project):
    coders(project, '[roles]\ncoders = ["codex"]\n')
    commit(project)
    coders(project, '[roles]\ncoders = ["agy"]\n', ".devtools/coders.local.toml")
    tree = project.parent / "track"
    subprocess.run(["git", "worktree", "add", "-q", str(tree), "-b", "track"], cwd=project, check=True)
    assert not (tree / ".devtools/coders.local.toml").exists()
    out = pool(project, ["codex", "agy", "claude"], cwd=tree)[1]
    assert "agy/default" in out and "codex/" not in out
    coders(tree, '[roles]\ncoders = ["claude"]\n', ".devtools/coders.local.toml")
    out = pool(project, ["codex", "agy", "claude"], cwd=tree)[1]
    assert "claude/default" in out and "agy/" not in out and "fallback" not in out


def test_with_no_configured_coder_on_path_the_pool_is_claude(project):
    coders(project, '[roles]\ncoders = ["codex", "other"]\n')
    code, out = pool(project, ["claude", "agy"])
    assert code == 0 and out.startswith(
        "coders:\n  claude/default: model= effort= risk=any\n  (fallback: Claude Code coder)\nparallel:\n")
    assert "effective_tracks: 4" in out and "warning: coders: codex not on PATH, dropped" in out
    assert "warning: coders: other is not one of claude, codex, agy, qwen, kimi, dropped" in out
    assert "warning: coders: no configured coder on PATH; falling back to the Claude Code coder (claude -p)" in out
    assert json.loads(pool(project, ["claude"], "--json")[1])["coders"]["fallback"] is True
    code, out = pool(project, ["agy"])
    assert code == 0 and out.startswith("coders:\nparallel:\n") and "effective_tracks: 0" in out
    assert "warning: coders: no coder on PATH; ask the user before Implement" in out
    # With neither file the pool is the team default: codex, 4 tracks, 4 sessions per account.
    (project / ".devtools/coders.toml").unlink()
    assert pool(project, ["codex", "agy"])[1] == (
        "coders:\n  codex/default: model= effort= risk=any\n"
        "parallel:\n  max_tracks: 4\n  max_sessions_per_account: 4\n  capacity: 4\n  effective_tracks: 4\n")


def test_coder_pool_paths_are_settings_and_an_unknown_setting_is_an_error(project):
    settings = project / ".claude/skills/process-phase/scripts/coder_pool.settings.json"
    assert json.loads(settings.read_text()) == {
        "team_config": ".devtools/coders.toml", "local_config": ".devtools/coders.local.toml"}
    settings.write_text(json.dumps({"team_config": "config/team.toml", "local_config": "config/mine.toml"}))
    coders(project, '[roles]\ncoders = ["agy"]\n', "config/team.toml")
    coders(project, "[coders.agy]\nrisk = 'medium'\n", "config/mine.toml")
    assert "  agy/default: model= effort= risk=medium\n" in pool(project, ["codex", "agy"])[1]
    coders(project, '[roles]\ncoders = "agy"\n', "config/team.toml")
    code, out = pool(project, ["agy"])
    assert code == 1 and "roles.coders must be a list of tool names" in out
    coders(project, '[roles\n', "config/team.toml")
    code, out = pool(project, ["agy"])
    assert code == 1 and "config/team.toml" in out and "Traceback" not in out
    settings.write_text(json.dumps({"team_config": "config/team.toml", "coders": ["codex"]}))
    code, out = pool(project, ["codex"])
    assert code == 1 and "coder_pool.settings.json: unknown setting(s): coders" in out


def test_the_reader_for_python_without_tomllib_agrees_with_tomllib(project):
    spec = importlib.util.spec_from_file_location("coder_pool", project / POOL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for text in (
            TEAM, "", "# nothing\n", 'a = 1 # one\nb = -2\nc = 1_000\nd = true\ne = 1.5\n', "a.b = 1\n'c d'.e = \"f\"\n",
            'a = "x # y \\" \\\\ \\t \\u00e9"\nb = \'c:\\d\'\n', "a = [\n  1, # one\n  [2, { b = [] }],\n]\n",
            '[coders.codex]\naccounts = [{ name = "A" }, { name = "B", env = { CODEX_HOME = "~/.codex-b" } }]\n',
            '[[coders.codex.accounts]]\nname = "A"\n[[coders.codex.accounts]]\nname = "B"\n'
            '[coders.codex.accounts.env]\nCODEX_HOME = "/x"\n[coders.agy]\nrisk = "medium"\n',
            "[a.b]\nx = 1\n[a]\ny = 2\r\n[c]"):
        assert module.SubsetReader(text, "file.toml").read() == tomllib.loads(text), text
    for text in ("a = \n", "a 1\n", "a = 1 b = 2\n", "a = 1\na = 2\n", "[a]\n[a]\n", "[a\n", 'a = "open\n', "a = [1, 2\n",
                 "a = {b = 1,}\n", "a = 01\n", "a = [1 2]\n", "[[a]]\n[a]\n", "a = 1\n[a]\n", 'a = "\\q"\n'):
        with pytest.raises(tomllib.TOMLDecodeError):
            tomllib.loads(text)
        with pytest.raises(SystemExit, match=r"file\.toml:\d+: "):
            module.SubsetReader(text, "file.toml").read()
    # What it does not read is an error, never a wrong value.
    for text in ('a = """\nb"""\n', "a = 2026-01-01\n", "a = 0x10\n", "a = inf\n"):
        assert tomllib.loads(text)
        with pytest.raises(SystemExit, match="older than 3.11"):
            module.SubsetReader(text, "file.toml").read()


def test_plain_pytest_leaves_out_phases_that_are_not_complete(project):
    setup_widget_roadmap(project)
    for name in ("p01_first_phase", "p02_later"):
        (project / "tests/acceptance" / name).mkdir(parents=True)
        (project / "tests/acceptance" / name / ("test_%s.py" % name)).write_text("def test_it():\n    assert True\n")
    (project / "tests/test_unit.py").write_text("def test_unit():\n    assert True\n")
    state(project, completed_phases='"01"')

    def run(*args):
        proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--color=no", *args],
                              cwd=project, capture_output=True, text=True)
        return proc.stdout.strip().splitlines()[-1]

    assert run().startswith("2 passed, 1 deselected")
    assert run("--phase", "2").startswith("1 passed, 2 deselected")
    assert run("tests/acceptance/p02_later/test_p02_later.py").startswith("1 passed")


# --- The index tool: a baseline a project refuses, a base that is behind, a reread entry, the counted folders.

INDEX_SETTINGS = "scripts/components_index.settings.json"


def index_settings(project, **values):
    path = project / INDEX_SETTINGS
    path.write_text(json.dumps(dict(json.loads(path.read_text()), **values)))


def run_index(project, *args, script=INDEX, env=None):
    """Run a script of the project with its standard output and standard error kept apart."""
    env = {**os.environ, "XDG_CACHE_HOME": str(project.parent / "cache"), **(env or {})}
    return subprocess.run([sys.executable, script, *args], cwd=project, capture_output=True, text=True, env=env)


def git_in(project, *args):
    done = subprocess.run([GIT, "-c", "user.name=t", "-c", "user.email=t@example.com", *args], cwd=project,
                          capture_output=True, text=True, check=True)
    return done.stdout.strip()


def test_strict_check_refuses_a_baseline_when_the_setting_says_so(project):
    (project / "src/widget/loose.py").write_text('"""Loose."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    assert tool(project, "stats", "--write-baseline", script=INDEX)[0] == 0
    assert "src/widget/loose.py" in (project / "docs/components/unassigned-baseline.txt").read_text().split()
    assert tool(project, "--check", "--strict", script=INDEX)[0] == 0, "by default a baseline excuses its modules"

    index_settings(project, allow_baseline=False)
    code, out = tool(project, "--check", "--strict", script=INDEX)
    assert code == 1, out
    assert ("baseline refused: docs/components/unassigned-baseline.txt exists and allow_baseline is false "
            "(give its modules a component, then delete the file)\n") in out
    assert "no component: src/widget/loose.py" in out, "the file excuses nothing"
    code, out = tool(project, "--check", script=INDEX)
    assert code == 0 and "baseline refused" not in out and "no component" not in out, out

    catalog(project, entry("core.all", "Hold every module", "src/widget/"))
    (project / "docs/components/unassigned-baseline.txt").unlink()
    code, out = tool(project, "--check", "--strict", script=INDEX)
    assert code == 0, out


def test_no_baseline_is_written_when_the_setting_refuses_one(project):
    (project / "src/widget/loose.py").write_text('"""Loose."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    index_settings(project, allow_baseline=False)
    code, out = tool(project, "stats", "--write-baseline", script=INDEX)
    assert code == 1 and "allow_baseline is false: this project keeps no baseline; give each module a component" in out
    assert not (project / "docs/components/unassigned-baseline.txt").exists()
    code, out = tool(project, "stats", script=INDEX)
    assert code == 0 and "src/widget/loose.py" in out


def test_allow_baseline_must_be_a_boolean(project):
    index_settings(project, allow_baseline="no")
    code, out = tool(project, "stats", script=INDEX)
    assert code != 0 and "allow_baseline must be true or false" in out


def behind(project):
    """A remote under tmp_path; `main` tracks origin/main and is one commit behind it; the work is on a
    branch cut from origin/main. Returns the commits of main and of origin/main."""
    catalog(project, entry("core.all", "Hold every module", "src/widget/"))
    commit(project)
    first = git_in(project, "rev-parse", "HEAD")
    origin = project.parent / "origin.git"
    git_in(project.parent, "clone", "-q", "--bare", str(project), str(origin))
    git_in(project, "remote", "add", "origin", str(origin))
    (project / "src/widget/later.py").write_text('"""Added upstream."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    commit(project)
    git_in(project, "push", "-q", "origin", "main")
    git_in(project, "fetch", "-q", "origin")
    git_in(project, "branch", "-q", "-u", "origin/main", "main")
    git_in(project, "checkout", "-q", "-b", "work")
    git_in(project, "branch", "-q", "-f", "main", first)
    return first, git_in(project, "rev-parse", "origin/main")


def summary(out):
    return next(line for line in out.splitlines() if line.startswith("changed against "))


def test_changed_compares_with_the_upstream_of_a_base_that_is_behind(project):
    first, upstream = behind(project)
    code, out = tool(project, "changed", "--base", "main", script=INDEX)
    assert code == 0, out
    lines = out.splitlines()
    note = ("note: main (%s) is 1 commit(s) behind origin/main (%s): comparing with origin/main"
            % (first[:7], upstream[:7]))
    assert note in lines and lines.index(note) == lines.index(summary(out)) - 1, out
    assert summary(out) == summary(tool(project, "changed", "--base", "origin/main", script=INDEX)[1])
    assert summary(out).startswith("changed against origin/main (%s): " % upstream[:7])


def test_changed_reads_a_branch_named_in_full_like_its_short_name(project):
    first, upstream = behind(project)
    code, out = tool(project, "changed", "--base", "refs/heads/main", script=INDEX)
    assert code == 0, out
    assert ("note: refs/heads/main (%s) is 1 commit(s) behind origin/main (%s): comparing with origin/main"
            % (first[:7], upstream[:7])) in out.splitlines(), out
    assert summary(out).startswith("changed against origin/main (%s): " % upstream[:7])


@pytest.mark.parametrize("state", ["level", "ahead", "diverged", "no upstream", "commit", "origin/main given",
                                   "only the remote has it", "a tag of the same name", "a tag"])
def test_changed_reads_every_other_base_as_it_is(project, state):
    first, upstream = behind(project)
    base, named = "main", "main"
    if state == "level":
        git_in(project, "branch", "-q", "-f", "main", upstream)
    elif state in ("ahead", "diverged"):
        git_in(project, "branch", "-q", "-f", "main", upstream if state == "ahead" else first)
        git_in(project, "checkout", "-q", "main")
        git_in(project, "commit", "-q", "--allow-empty", "-m", state)
        git_in(project, "checkout", "-q", "work")
    elif state == "no upstream":
        git_in(project, "branch", "-q", "--unset-upstream", "main")
    elif state == "commit":
        base = named = first
    elif state == "origin/main given":
        base = named = "origin/main"
    elif state == "a tag of the same name":
        git_in(project, "tag", "main", first)  # git reads the name as the tag; so must the index
    elif state == "a tag":
        git_in(project, "tag", "v1", first)
        base = named = "v1"
    else:
        git_in(project, "branch", "-q", "-D", "main")
        named = "origin/main"
    code, out = tool(project, "changed", "--base", base, script=INDEX)
    assert code == 0, out
    assert "note:" not in out, out
    assert summary(out).startswith("changed against %s (" % named), out


def test_no_command_of_the_index_fetches(project):
    behind(project)
    folder = project.parent / "recording-git"
    folder.mkdir()
    log = project.parent / "git-calls.txt"
    (folder / "git").write_text('#!/bin/sh\necho "$@" >> %s\nexec %s "$@"\n' % (log, GIT))
    (folder / "git").chmod(0o755)
    env = {"PATH": "%s%s%s" % (folder, os.pathsep, os.environ["PATH"])}
    for args in (("changed", "--base", "main"), ("facts", "--base", "main")):
        assert run_index(project, *args, env=env).returncode == 0
    calls = log.read_text().splitlines()
    assert calls, "the recording git was not the one run"
    assert not [call for call in calls if {"fetch", "pull", "push", "remote"} & set(call.split())], calls


def test_facts_follow_the_same_base_and_stay_one_json_document(project):
    first, upstream = behind(project)
    done = run_index(project, "facts", "--base", "main")
    assert done.returncode == 0, done.stderr
    assert json.loads(done.stdout) == json.loads(run_index(project, "facts", "--base", "origin/main").stdout)
    assert done.stderr == ("note: main (%s) is 1 commit(s) behind origin/main (%s): comparing with origin/main\n"
                           % (first[:7], upstream[:7]))
    out = project.parent / "facts.json"
    assert run_index(project, "facts", "--base", "main", "--out", str(out)).returncode == 0
    assert json.loads(out.read_text()) == json.loads(done.stdout)


def test_the_rule_check_says_which_base_it_judged_against(project):
    layered(project)
    first, upstream = behind(project)
    fake_gnd(project)
    done = run_index(project, "check", "--base", "main", script=RULES)
    assert done.returncode == 0, done.stdout + done.stderr
    assert ("note: main (%s) is 1 commit(s) behind origin/main (%s): comparing with origin/main"
            % (first[:7], upstream[:7])) in done.stderr, done.stderr
    # The summary names the base as it was asked for, and the commit the facts were read at: origin/main's.
    assert done.stdout.endswith("rules against main (%s): 5 rule(s); 0 to fix, 0 warning(s), 0 standing\n"
                                % upstream[:7]), done.stdout
    other = run_index(project, "check", "--base", "origin/main", script=RULES)
    assert done.stdout == other.stdout.replace("rules against origin/main (", "rules against main ("), other.stdout


def reread_entry(project, text):
    path = project / "docs/components/COMPONENTS.md"
    path.write_text(path.read_text().replace("- modules: src/widget/sizes.py\n",
                                             "- modules: src/widget/sizes.py\n- reread: %s\n" % text))


def older_than_code(project):
    out = tool(project, "review", script=INDEX)[1]
    return [line for line in out.split("## Descriptions older than their code")[1].split("\n## ")[0].splitlines()[1:]
            if line.strip()]


def test_a_reread_line_brings_an_entrys_date_forward(project):
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py"))
    commit(project)
    (project / "src/widget/sizes.py").write_text('"""Sizes, rewritten."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    commit(project)
    [lead] = older_than_code(project)
    assert lead.startswith("core.sizes: 1 commit(s) to its modules since ") and lead.endswith(
        ", when its does and verbs were last edited"), lead

    reread_entry(project, "2026-11-23, read beside the rewrite, still accurate")
    assert tool(project, "write", script=INDEX)[0] == 0
    assert tool(project, "--check", script=INDEX)[0] == 0
    assert older_than_code(project) == [], "a reread line not committed yet counts as now"
    commit(project)
    assert older_than_code(project) == []
    assert "- reread: 2026-11-23, read beside the rewrite, still accurate" in (
        project / "docs/components/COMPONENTS.md").read_text(), "write keeps the line"

    (project / "src/widget/sizes.py").write_text('"""Sizes, rewritten again."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    commit(project)
    [lead] = older_than_code(project)
    assert lead.startswith("core.sizes: 1 commit(s) to its modules since ") and lead.endswith(
        ", when it was last marked as reread"), lead


def test_a_reread_line_committed_in_the_same_second_still_counts(project, monkeypatch):
    # Commit times have a resolution of one second; a tie is settled by history, not by the clock.
    for name in ("GIT_AUTHOR_DATE", "GIT_COMMITTER_DATE"):
        monkeypatch.setenv(name, "2026-11-23T12:00:00+00:00")
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py"))
    commit(project)
    (project / "src/widget/sizes.py").write_text('"""Sizes, rewritten."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    commit(project)
    assert len(older_than_code(project)) == 1
    reread_entry(project, "2026-11-23, still accurate")
    assert tool(project, "write", script=INDEX)[0] == 0
    commit(project)
    assert older_than_code(project) == [], "the reread line's commit is the newer one, though the clock ties"


def test_a_tie_in_commit_time_is_settled_by_history_without_a_reread_line(project, monkeypatch):
    # The verbs edited in the same commit as the code, and in the same second as the entry was written: the entry
    # was updated with its code, so it is not listed. Before ties were settled by history, the blame order decided.
    for name in ("GIT_AUTHOR_DATE", "GIT_COMMITTER_DATE"):
        monkeypatch.setenv(name, "2026-11-23T12:00:00+00:00")
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py"))
    commit(project)
    (project / "src/widget/sizes.py").write_text('"""Sizes, rewritten."""\n')
    path = project / "docs/components/COMPONENTS.md"
    path.write_text(path.read_text().replace("- verbs: sizes\n", "- verbs: sizes, parse sizes\n"))
    assert tool(project, "write", script=INDEX)[0] == 0
    commit(project)
    assert older_than_code(project) == []


def test_a_reread_line_written_twice_is_refused(project):
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py"))
    reread_entry(project, "once")
    reread_entry(project, "twice")
    code, out = tool(project, "--check", script=INDEX)
    assert code == 1 and "core.sizes: reread appears twice" in out, out


def test_changed_takes_a_reread_line_as_an_edit_of_the_entry(project):
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py"))
    commit(project)
    (project / "src/widget/sizes.py").write_text('"""Sizes, rewritten."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    code, out = tool(project, "changed", "--base", "main", script=INDEX)
    assert code == 0 and "reread: core.sizes (entry not edited): src/widget/sizes.py" in out, out
    reread_entry(project, "2026-11-23, still accurate")
    assert tool(project, "write", script=INDEX)[0] == 0
    code, out = tool(project, "changed", "--base", "main", script=INDEX)
    assert code == 0 and "reread:" not in out, out


FLOW = ("\n### subsystem.report\n- does: Print sizes\n- verbs: report\n- status: canonical\n"
        "- components: core.sizes, core.rows\n- flow: core.rows -> core.sizes\n- notes: One pass.\n")


HOLDS_PACKAGE = entry("core.package", "Hold the package", "src/widget/__init__.py")


def code_moved(project, sizes="", package=""):
    """A committed catalog of two components and a subsystem of both, then a change to the module of
    core.sizes with the index regenerated. `sizes` is added to the core.sizes entry before the commit.
    With HOLDS_PACKAGE as `package` every module has a component, so the index can be verified."""
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    (project / "src/widget/rows.py").write_text('"""Rows."""\n')
    (project / "tests").mkdir()
    (project / "tests/test_sizes.py").write_text("")
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py") + sizes,
            entry("core.rows", "Build report rows", "src/widget/rows.py"), FLOW, package)
    commit(project)
    # The new name is one the entry's sentence already speaks of, so the line carries no lead about names
    # (test_changed_names_the_public_names_the_entry_does_not_speak_of).
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n\n\ndef format_count(count):\n    """Format it."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0


def edit_catalog(project, old, new):
    path = project / "docs/components/COMPONENTS.md"
    text = path.read_text()
    assert old in text, old
    path.write_text(text.replace(old, new))
    code, out = tool(project, "write", script=INDEX)
    assert code == 0, out


def rereads(project, *args):
    if "--strict" in args and HOLDS_PACKAGE in (project / "docs/components/COMPONENTS.md").read_text():
        prove_index(project)  # the strict form also requires a current proof
    code, out = tool(project, "changed", "--base", "main", *args, script=INDEX)
    return code, [line for line in out.splitlines() if line.startswith("reread: ")], out


SIZES_MODULES = "- modules: src/widget/sizes.py\n"


@pytest.mark.parametrize("field, line", [
    ("notes", "- notes: parse reads a size back.\n"),
    ("tests", "- tests: tests/test_sizes.py\n"),
    ("in", "- in: a byte count\n"),
    ("out", "- out: text\n"),
    ("distinct_from", "- distinct_from: core.rows\n"),
])
def test_changed_still_asks_for_a_reread_when_only_another_field_was_edited(project, field, line):
    # Issue 50: `review` dates an entry from does, verbs, flow and reread only, so an edit to any other
    # field left the entry on its list while `changed` printed nothing.
    code_moved(project)
    edit_catalog(project, SIZES_MODULES, SIZES_MODULES + line)
    code, lines, out = rereads(project)
    assert code == 0, out
    assert "reread: core.sizes (only %s edited): src/widget/sizes.py" % field in lines, out


def test_changed_names_every_other_field_that_was_edited(project):
    code_moved(project)
    edit_catalog(project, SIZES_MODULES,
                 "- modules: src/widget/sizes.py, src/widget/__init__.py\n- notes: parse reads a size back.\n")
    # The file the entry took in is named beside the one that was edited, though it does not differ itself.
    assert ("reread: core.sizes (only modules, notes edited): src/widget/__init__.py, src/widget/sizes.py"
            in rereads(project)[1])


@pytest.mark.parametrize("old, new", [
    ("- does: Format a byte count\n", "- does: Format and parse a byte count\n"),
    ("- verbs: sizes\n", "- verbs: sizes, parse sizes\n"),
    (SIZES_MODULES, SIZES_MODULES + "- reread: 2026-11-26, read beside the change, still accurate\n"),
    (SIZES_MODULES, SIZES_MODULES + "- flow: read, then format\n"),
])
def test_changed_asks_for_no_reread_of_an_entry_whose_dating_field_was_edited(project, old, new):
    code_moved(project)
    assert "reread: core.sizes (entry not edited): src/widget/sizes.py" in rereads(project)[1]
    edit_catalog(project, old, new)
    assert not [line for line in rereads(project)[1] if line.startswith("reread: core.sizes ")]


def test_changed_takes_an_updated_reread_line_as_an_answer_and_an_old_one_as_none(project):
    code_moved(project, sizes="- reread: 2026-11-01, read at the build, still accurate\n")
    assert "reread: core.sizes (entry not edited): src/widget/sizes.py" in rereads(project)[1], \
        "a reread line that was already there at the base says nothing about this change"
    edit_catalog(project, "2026-11-01, read at the build", "2026-11-26, read beside the new parse")
    assert not [line for line in rereads(project)[1] if line.startswith("reread: core.sizes ")]


def test_changed_asks_for_no_reread_of_an_entry_written_in_the_change(project):
    # The module moves, changed, from the entry that had it to an entry that did not exist at the base.
    code_moved(project)
    (project / "src/widget/units.py").write_text('"""Units."""\n')
    edit_catalog(project, SIZES_MODULES, "- modules: src/widget/units.py\n")
    catalog(project, entry("core.parse", "Read a size back from text", "src/widget/sizes.py"))
    code, lines, out = rereads(project)
    assert code == 0 and not [line for line in lines if "core.parse" in line], out
    assert "reread: core.sizes (only modules edited): src/widget/sizes.py, src/widget/units.py" in lines, out


OLD_REREAD = "- reread: 2026-11-01, read at the build, still accurate\n"


@pytest.mark.parametrize("new, said", [
    ("", "reread removed"),
    ("- reread:\n", "reread removed"),
    ("- reread: \t\n", "reread removed"),
    ("- reread: 2026-11-01, read at the build, still accurate \n", "entry not edited"),
    ("- notes: parse reads a size back.\n", "only notes edited, reread removed"),
])
def test_changed_takes_a_reread_line_deleted_or_emptied_as_no_answer(project, new, said):
    # Review pr-51-r1, F1: any difference in a dating field counted as an answer, so deleting the old line passed
    # the strict form, and `review` then dated the entry from its older does and verbs.
    code_moved(project, sizes=OLD_REREAD)
    assert rereads(project, "--strict")[0] == 1, "the old line, left as it was, answers nothing"
    edit_catalog(project, OLD_REREAD, new)
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert "reread: core.sizes (%s): src/widget/sizes.py" % said in lines, out


def test_review_does_not_date_an_entry_from_an_empty_reread_line(project):
    # The other half of F1: `changed` takes an empty line as no answer, so `review` must not date the entry from it.
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py"))
    commit(project)
    (project / "src/widget/sizes.py").write_text('"""Sizes, rewritten."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    commit(project)
    [lead] = older_than_code(project)
    edit_catalog(project, SIZES_MODULES, SIZES_MODULES + "- reread:\n")
    assert older_than_code(project) == [lead], "an empty line not committed yet is not a reading"
    commit(project)
    assert older_than_code(project) == [lead]
    assert lead.endswith(", when its does and verbs were last edited"), lead


BOTH_MODULES = "- modules: src/widget/sizes.py, src/widget/parse.py\n"
ROWS_MODULES = "- modules: src/widget/rows.py\n"
SYSTEM_LINE = "reread: subsystem.report (entry not edited): its members changed: core.sizes"
STILL_PARSE = "; removed public names still in does or verbs: parse"  # core.sizes says it parses, in two_modules


def two_modules(project, flow=FLOW, package=""):
    """A committed catalog where core.sizes holds sizes.py and parse.py, core.rows holds rows.py, and a
    subsystem has both components."""
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    (project / "src/widget/parse.py").write_text('"""Parse sizes."""\n\n\ndef parse(text):\n    """Read a size."""\n')
    (project / "src/widget/rows.py").write_text('"""Rows."""\n')
    catalog(project, entry("core.sizes", "Format and parse a byte count", "src/widget/sizes.py, src/widget/parse.py"),
            entry("core.rows", "Build report rows", "src/widget/rows.py"), flow, package)
    commit(project)


def test_changed_asks_the_component_that_gave_up_a_deleted_module(project):
    # Review pr-51-r1, F2: the paths were matched against the catalog as it is now, so a module deleted and
    # dropped from `modules:` was nobody's, and the component that lost what it did was not asked.
    two_modules(project, package=HOLDS_PACKAGE)
    (project / "src/widget/parse.py").unlink()
    edit_catalog(project, BOTH_MODULES, SIZES_MODULES)
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert lines == ["reread: core.sizes (only modules edited): src/widget/parse.py" + STILL_PARSE, SYSTEM_LINE], out
    edit_catalog(project, "- does: Format and parse a byte count\n", "- does: Format a byte count\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 0 and lines == [SYSTEM_LINE], out


def test_changed_asks_for_a_renamed_module_under_both_of_its_names(project):
    two_modules(project)
    (project / "src/widget/parse.py").rename(project / "src/widget/read.py")
    edit_catalog(project, BOTH_MODULES, "- modules: src/widget/sizes.py, src/widget/read.py\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert lines == ["reread: core.sizes (only modules edited): src/widget/parse.py, src/widget/read.py",
                     SYSTEM_LINE], out


@pytest.mark.parametrize("rewritten", [True, False])
def test_changed_asks_both_components_when_a_module_moves_from_one_to_the_other(project, rewritten):
    # The component that gave the module up no longer does what the module did, and the one that took it does
    # more than its sentence says, whether or not the file itself was edited: the owner's ruling of 2026-11-26
    # on Q6 of review pr-51-r1's record. Each line says which names to look for.
    two_modules(project, package=HOLDS_PACKAGE)
    if rewritten:
        (project / "src/widget/parse.py").write_text('"""Parse sizes."""\n\n\ndef parse(text, base=1024):\n    """Read."""\n')
    edit_catalog(project, BOTH_MODULES, SIZES_MODULES)
    edit_catalog(project, ROWS_MODULES, "- modules: src/widget/rows.py, src/widget/parse.py\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert lines == ["reread: core.sizes (only modules edited): src/widget/parse.py" + STILL_PARSE,
                     "reread: core.rows (only modules edited): src/widget/parse.py"
                     "; new public names not in does or verbs: parse",
                     "reread: subsystem.report (entry not edited): its members changed: core.sizes, core.rows"], out
    assert rereads(project)[0] == 0, "without --strict a reread line fails nothing"
    edit_catalog(project, "- does: Format and parse a byte count\n", "- does: Format a byte count\n")
    edit_catalog(project, "- does: Build report rows\n", "- does: Build report rows and parse a size\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 0 and [line.split(":")[1] for line in lines] == [" subsystem.report (entry not edited)"], out


def test_changed_asks_nothing_when_modules_names_the_same_files_another_way(project):
    two_modules(project, package=HOLDS_PACKAGE)
    edit_catalog(project, BOTH_MODULES, "- modules: src/widget/parse.py, src/widget/sizes.py\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 0 and lines == [], out
    edit_catalog(project, "- modules: src/widget/parse.py, src/widget/sizes.py\n", "- modules: src/widget/\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 1, "a folder that takes in __init__.py and rows.py is not the same files"
    assert lines[0] == "reread: core.sizes (only modules edited): src/widget/__init__.py, src/widget/rows.py", out


def test_changed_asks_a_component_that_takes_in_a_module_no_entry_held(project):
    two_modules(project)
    edit_catalog(project, ROWS_MODULES, "- modules: src/widget/rows.py, src/widget/__init__.py\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert lines == ["reread: core.rows (only modules edited): src/widget/__init__.py",
                     "reread: subsystem.report (entry not edited): its members changed: core.rows"], out


@pytest.mark.parametrize("line, new, said", [
    ("- owner_team: café\n", "- owner_team: Δ\n", "only owner_team edited"),
    ("- audit-owner: café\n", "- audit-owner: Δ\n", "only other lines edited"),
    ("- owner2: café\n", "- owner2: Δ\n", "only other lines edited"),
    ("Kept for the report.\n", "Kept for the report and the export.\n", "only other lines edited"),
    ("- notes: One.\n- owner2: café\n", "- notes: Two.\n- owner2: Δ\n", "only notes, other lines edited"),
    ("- notes: One.\n", "- notes: One.\n\n\n", "entry not edited"),
    # Review pr-51-r2, F7: a comment, or a line that starts with # and is no heading, does not end the entry.
    ("<!-- Maintainer note -->\n- owner2: café\n", "<!-- Maintainer note -->\n- owner2: Δ\n", "only other lines edited"),
    ("#ticket\nKept for the report.\n", "#ticket\nKept for the export.\n", "only other lines edited"),
    # F8: the parser's own keys are no field's name, so a field named like one of them is a field.
    ("- _rest: red\n", "- _rest: blue\n", "only _rest edited"),
    ("- _repeated: red\n", "- _repeated: blue\n", "only _repeated edited"),
    ("\n## The rows\n\nWhat builds a row.\n", "\n## The rows\n\nWhat builds a row, by area.\n", "entry not edited"),
])
def test_changed_says_an_entry_was_edited_when_the_edited_line_is_no_field(project, line, new, said):
    # Review pr-51-r1, F3: a line whose key the field reader does not take (a digit, a hyphen), or that has no
    # key, was read as nothing, so the label said `entry not edited` of an entry that was. What follows the
    # next heading is the catalog's, not the entry's, and blank space is no edit.
    code_moved(project, sizes=line)
    edit_catalog(project, line, new)
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert "reread: core.sizes (%s): src/widget/sizes.py" % said in lines, out


def test_show_prints_a_field_named_like_the_parsers_own_key(project):
    code_moved(project, sizes="- _rest: red\n")
    assert "- _rest: red\n" in tool(project, "show", "core.sizes", script=INDEX)[1]


def test_changed_asks_both_components_when_a_folder_outside_the_package_moves(project):
    # Review pr-51-r2, F1: the regrouped files were looked for among the counted modules and the files a
    # modules line names one by one, so a file reached only through a folder outside the package was not seen.
    # Any file git tracks counts, whatever its kind.
    for name in ("a", "b"):
        (project / "src/widget" / (name + ".py")).write_text('"""%s."""\n' % name)
    (project / "tools/export").mkdir(parents=True)
    (project / "tools/export/format.py").write_text('"""Format."""\n\n\ndef export():\n    pass\n')
    (project / "tools/export/columns.json").write_text("[]\n")
    catalog(project, entry("core.alpha", "Do alpha", "src/widget/a.py, tools/export/"),
            entry("core.beta", "Do beta", "src/widget/b.py"))
    commit(project)
    edit_catalog(project, "- modules: src/widget/a.py, tools/export/\n", "- modules: src/widget/a.py\n")
    edit_catalog(project, "- modules: src/widget/b.py\n", "- modules: src/widget/b.py, tools/export/\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert lines == ["reread: core.alpha (only modules edited): tools/export/columns.json, tools/export/format.py",
                     "reread: core.beta (only modules edited): tools/export/columns.json, tools/export/format.py"
                     "; new public names not in does or verbs: export"], out


def test_a_field_line_under_a_later_heading_is_not_the_entrys(project):
    # Review pr-51-r2, F3: an entry was read up to the next ###, so a reread: line under a heading that is no
    # entry answered the component before it in `changed` and dated it in `review`.
    code_moved(project)
    path = project / "docs/components/COMPONENTS.md"
    path.write_text(path.read_text() + "\n### core.last\n- does: Hold the package\n- verbs: package\n"
                                       "- status: canonical\n- modules: src/widget/__init__.py\n")
    assert tool(project, "write", script=INDEX)[0] == 0
    commit(project)
    (project / "src/widget/__init__.py").write_text('"""widget, edited."""\n')
    path.write_text(path.read_text() + "\n## Release checklist\n\n- reread: confirm release notes\n- modules: nowhere.py\n")
    code, out = tool(project, "write", script=INDEX)
    assert code == 0, out
    assert "- modules: nowhere.py\n- uses:" not in path.read_text(), "write adds its lines to entries only"
    code, lines, out = rereads(project, "--strict")
    assert code == 1 and "reread: core.last (entry not edited): src/widget/__init__.py" in lines, out
    commit(project)
    assert any(line.startswith("core.last: 1 commit(s) to its modules since ") for line in older_than_code(project))


def test_changed_compares_a_python_link_replaced_by_a_regular_file(project):
    source = project / "src/widget/shared.py"
    source.write_text("def deliver(): pass\n")
    copy = source.with_name("copy.py")
    copy.symlink_to("./shared.py")
    catalog(project, entry("core.shared", "Share helpers", "src/widget/shared.py, src/widget/copy.py"), HOLDS_PACKAGE)
    commit(project)
    copy.unlink()
    copy.write_bytes(source.read_bytes())
    git_in(project, "add", "src/widget/copy.py")  # a proof refuses a file that git still tracks as a link
    code, lines, out = rereads(project, "--strict")
    assert code == 1 and any(line.startswith("reread: core.shared ") for line in lines), out
    edit_catalog(project, "Share helpers", "Share helpers and deliver an independent copy")
    code, lines, out = rereads(project, "--strict")
    assert code == 0 and not lines, out


def test_changed_reads_the_names_of_a_source_file_in_its_own_encoding(project):
    # Review pr-51-r2, F4: the base text was decoded as UTF-8, encoded again and then read by its coding line,
    # so the plain `changed`, which fails nothing, exited 1 on a valid file that is not UTF-8.
    source = '# coding: shift_jis\n"""日本語"""\n\n\ndef run(): pass\n'.encode("shift_jis")
    (project / "src/widget/jp.py").write_bytes(source)
    catalog(project, entry("core.jp", "Run it", "src/widget/jp.py"))
    commit(project)
    (project / "src/widget/jp.py").write_bytes(source + b"\n\ndef walk(): pass\n")
    code, out = tool(project, "write", script=INDEX)
    assert code == 0, out
    code, lines, out = rereads(project)
    assert code == 0, out
    assert lines == ["reread: core.jp (entry not edited): src/widget/jp.py; new public names not in does or verbs: walk"], out


def test_changed_asks_for_a_file_whose_name_git_would_quote(project):
    # Review pr-51-r2, F5: git writes a name that holds a quote inside quotes, with a backslash before it, and
    # that spelling is no file of any component.
    name = 'src/widget/say"hello.py'
    (project / name).write_text('"""Say."""\n')
    (project / "src/widget/été.py").write_text('"""Summer."""\n')
    catalog(project, entry("core.say", "Say hello", name), entry("core.summer", "Say summer", "src/widget/été.py"))
    commit(project)
    (project / name).write_text('"""Say."""\n# a comment\n')
    (project / "src/widget/été.py").write_text('"""Summer."""\n# a comment\n')
    (project / 'src/widget/new"one.py').write_text('"""New."""\n')
    code, out = tool(project, "write", script=INDEX)
    assert code == 0, out
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert lines == ['reread: core.say (entry not edited): src/widget/say"hello.py',
                     "reread: core.summer (entry not edited): src/widget/été.py"], out
    assert 'fail: no component: src/widget/new"one.py ' in out, out


@pytest.mark.parametrize("ignored, alpha, beta", [
    # A file a modules line names one by one, outside the package.
    ("tools/gen.py", "src/widget/a.py, tools/gen.py", "src/widget/b.py, tools/gen.py"),
    # A package module reached through a folder: it is counted, so it needs a component.
    ("src/widget/gen/out.py", "src/widget/a.py, src/widget/gen/", "src/widget/b.py, src/widget/gen/"),
])
def test_changed_asks_both_components_when_a_file_git_ignores_moves(project, ignored, alpha, beta):
    # Close review close-r1, F1: the regrouped files were looked for among the files git tracks only, so a
    # file that git ignores moved from one entry to another and `changed --strict` asked neither.
    (project / ".gitignore").write_text(ignored + "\n")
    (project / ignored).parent.mkdir(parents=True, exist_ok=True)
    (project / ignored).write_text('"""Generated."""\n')
    for name in ("a", "b"):
        (project / "src/widget" / (name + ".py")).write_text('"""%s."""\n' % name)
    catalog(project, entry("core.alpha", "Do alpha", alpha), entry("core.beta", "Do beta", "src/widget/b.py"))
    commit(project)
    edit_catalog(project, "- modules: %s\n" % alpha, "- modules: src/widget/a.py\n")
    edit_catalog(project, "- modules: src/widget/b.py\n", "- modules: %s\n" % beta)
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert lines == ["reread: core.alpha (only modules edited): %s" % ignored,
                     "reread: core.beta (only modules edited): %s" % ignored], out


@pytest.mark.parametrize("move", ["named to folder", "folder to named"])
def test_changed_asks_both_components_when_an_ignored_file_moves_between_a_name_and_a_folder(project, move):
    # Review pr-53-r1, F2: the files a modules line names were taken from the entry being asked about only, so
    # the entry that takes the file through a folder never saw it.
    (project / ".gitignore").write_text("tools/gen/out.py\n")
    (project / "tools/gen").mkdir(parents=True)
    (project / "tools/gen/out.py").write_text('"""Generated."""\n')
    named, folder = "src/widget/a.py, tools/gen/out.py", "src/widget/b.py, tools/gen/"
    alpha, beta = (named, "src/widget/b.py") if move == "named to folder" else ("src/widget/a.py", folder)
    for name in ("a", "b"):
        (project / "src/widget" / (name + ".py")).write_text('"""%s."""\n' % name)
    catalog(project, entry("core.alpha", "Do alpha", alpha), entry("core.beta", "Do beta", beta))
    commit(project)
    edit_catalog(project, "- modules: %s\n" % alpha,
                 "- modules: %s\n" % ("src/widget/a.py" if move == "named to folder" else named))
    edit_catalog(project, "- modules: %s\n" % beta,
                 "- modules: %s\n" % (folder if move == "named to folder" else "src/widget/b.py"))
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert lines == ["reread: core.alpha (only modules edited): tools/gen/out.py",
                     "reread: core.beta (only modules edited): tools/gen/out.py"], out


def test_changed_asks_both_components_when_a_tracked_link_without_its_target_moves(project):
    # Review pr-53-r1, F3: a file was kept only when it opened as a regular file, so a link git tracks whose
    # target is gone was no file of either entry.
    (project / "tools/gen").mkdir(parents=True)
    os.symlink("missing.json", project / "tools/gen/latest")
    for name in ("a", "b"):
        (project / "src/widget" / (name + ".py")).write_text('"""%s."""\n' % name)
    catalog(project, entry("core.alpha", "Do alpha", "src/widget/a.py, tools/gen/"),
            entry("core.beta", "Do beta", "src/widget/b.py"))
    commit(project)
    edit_catalog(project, "- modules: src/widget/a.py, tools/gen/\n", "- modules: src/widget/a.py\n")
    edit_catalog(project, "- modules: src/widget/b.py\n", "- modules: src/widget/b.py, tools/gen/\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert lines == ["reread: core.alpha (only modules edited): tools/gen/latest",
                     "reread: core.beta (only modules edited): tools/gen/latest"], out


def test_changed_reads_a_project_whose_folder_name_holds_a_line_break(tmp_path):
    # Review pr-53-r1, F4: only the file's own name was looked at for a line break, and the folder of the project
    # under the top of the checkout was put before it afterwards, so git was asked for two names.
    outer = tmp_path / "outer"
    outer.mkdir()
    project = new_project(outer)
    shutil.move(str(project / ".git"), str(outer / ".git"))
    moved = outer / "team\nwidget"
    project.rename(moved)
    (moved / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    catalog(moved, entry("core.sizes", "Format sizes", "src/widget/sizes.py"))
    commit(outer)
    (moved / "src/widget/sizes.py").write_text('"""Sizes."""\n\n\ndef parse(): pass\n')
    assert tool(moved, "write", script=INDEX)[0] == 0
    code, lines, out = rereads(moved)
    assert code == 0, out
    assert lines == ["reread: core.sizes (entry not edited): src/widget/sizes.py; "
                     "new public names not in does or verbs: parse"], out


def test_help_prints_on_a_stream_that_takes_ascii_only(project):
    # Review pr-53-r1, F6: argparse prints the help before the streams were told to escape what they cannot write.
    shutil.copy(project / INDEX, project / "scripts/índice.py")
    shutil.copy(project / INDEX_SETTINGS, project / "scripts/índice.settings.json")
    env = {**os.environ, "PYTHONIOENCODING": "ascii", "XDG_CACHE_HOME": str(project.parent / "cache")}
    done = subprocess.run([sys.executable, "scripts/índice.py", "--help"], cwd=project, capture_output=True,
                          text=True, env=env)
    assert done.returncode == 0, done.stderr
    assert "usage: \\xedndice.py" in done.stdout, done.stdout


@pytest.mark.parametrize("control", ["\r", "\n"])
def test_changed_reads_a_file_whose_name_holds_a_line_break(project, control):
    # Close review close-r1, F2: git's -z listings were read as text, which turns a carriage return into a line
    # break, so plain `changed` could not read the file at the base and exited 1. A line break in a name broke
    # the request to git for the file's bytes.
    name = "src/widget/a%sfile.py" % control
    (project / "src/widget/a.py").write_text('"""A."""\n')
    (project / name).write_text('"""Odd."""\n\n\ndef odd(): pass\n')
    (project / ("assets/pic%sone.png" % control)).parent.mkdir()
    (project / ("assets/pic%sone.png" % control)).write_bytes(b"x")
    catalog(project, entry("core.aa", "Do a", "src/widget/"))
    commit(project)
    (project / name).write_text('"""Odd."""\n\n\ndef odd(): pass\n\n\ndef even(): pass\n')
    code, out = tool(project, "write", script=INDEX)
    assert code == 0, out
    code, lines, out = rereads(project)
    assert code == 0, out
    # Review pr-53-r2, F8: the name is printed with the control character escaped, so it stays one line.
    escaped = control.encode("unicode_escape").decode()
    assert lines == ["reread: core.aa (entry not edited): src/widget/a%sfile.py; new public names not in does or "
                     "verbs: even" % escaped], out


def test_changed_prints_a_name_that_holds_a_line_break_as_one_line(project):
    # Review pr-53-r2, F8: a line break in a name was printed as it is, so the rest of the name read as a line of
    # its own, and one that began `reread:` read as a second component to reread.
    name = "src/widget/part\nreread: core.spare (entry not edited): x.py"
    (project / name).write_text('"""Part."""\n')
    catalog(project, entry("core.aa", "Do a", "src/widget/"))
    commit(project)
    (project / name).write_text('"""Part, edited."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert lines == ["reread: core.aa (entry not edited): src/widget/part\\nreread: core.spare (entry not "
                     "edited): x.py"], out


def test_changed_asks_both_components_when_an_ignored_link_without_its_target_moves(project):
    # Review pr-53-r3, F1: a candidate git does not track was kept only when it opened as a regular file, so an
    # ignored link whose target is gone moved from a name in one entry to a folder in another and asked neither.
    (project / ".gitignore").write_text("tools/gen/latest.py\n")
    (project / "tools/gen").mkdir(parents=True)
    (project / "tools/gen/keep.txt").write_text("kept\n")
    os.symlink("target.py", project / "tools/gen/latest.py")
    (project / "tools/gen/target.py").write_text('"""Target."""\n')
    for name in ("a", "b"):
        (project / "src/widget" / (name + ".py")).write_text('"""%s."""\n' % name)
    catalog(project, entry("core.alpha", "Do alpha", "src/widget/a.py, tools/gen/latest.py"),
            entry("core.beta", "Do beta", "src/widget/b.py"))
    (project / "tools/gen/target.py").unlink()
    commit(project)
    edit_catalog(project, "- modules: src/widget/a.py, tools/gen/latest.py\n", "- modules: src/widget/a.py\n")
    edit_catalog(project, "- modules: src/widget/b.py\n", "- modules: src/widget/b.py, tools/gen/\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert lines == ["reread: core.alpha (only modules edited): tools/gen/latest.py",
                     "reread: core.beta (only modules edited): tools/gen/keep.txt, tools/gen/latest.py"], out


def test_changed_asks_both_components_when_an_ignored_pipe_moves(project):
    # Review pr-53-r4, F2: a candidate git does not track was kept when it was a file or a link only, so a named pipe
    # a modules line names moved silently. Anything here but a folder is kept.
    (project / ".gitignore").write_text("tools/gen/events\n")
    (project / "tools/gen").mkdir(parents=True)
    (project / "tools/gen/keep.txt").write_text("kept\n")
    os.mkfifo(project / "tools/gen/events")
    for name in ("a", "b"):
        (project / "src/widget" / (name + ".py")).write_text('"""%s."""\n' % name)
    catalog(project, entry("core.alpha", "Do alpha", "src/widget/a.py, tools/gen/events"),
            entry("core.beta", "Do beta", "src/widget/b.py"))
    commit(project)
    edit_catalog(project, "- modules: src/widget/a.py, tools/gen/events\n", "- modules: src/widget/a.py\n")
    edit_catalog(project, "- modules: src/widget/b.py\n", "- modules: src/widget/b.py, tools/gen/\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert lines == ["reread: core.alpha (only modules edited): tools/gen/events",
                     "reread: core.beta (only modules edited): tools/gen/events, tools/gen/keep.txt"], out


def test_changed_prints_its_summary_as_one_line_for_a_base_with_a_line_break(project):
    # Review pr-53-r4, F4: the summary line named the base as it was given, so a base spelled with a line break
    # split it, and the second part could begin `reread:`.
    (project / "src/widget/a.py").write_text('"""A."""\n')
    catalog(project, entry("core.aa", "Do a", "src/widget/a.py"))
    commit(project)
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "--allow-empty",
                    "-m", "keep\nreread: extra"], cwd=project, check=True)
    code, out = tool(project, "changed", "--base", "HEAD^{/keep\nreread: extra}", script=INDEX)
    assert code == 0, out
    assert [line for line in out.splitlines() if line.startswith("changed against ")] == [
        "changed against HEAD^{/keep\\nreread: extra} (%s): 0 file(s) differ; 0 to fix, 0 warning(s), "
        "0 to reread" % out.split("(")[1][:7]], out
    assert not [line for line in out.splitlines() if line.startswith("reread:")], out


def test_changed_runs_when_the_base_has_no_catalog_under_a_folder_not_utf8(tmp_path):
    # Review pr-53-r4, F3: git names the missing catalog with the project's folder, and a folder name that is not
    # UTF-8 stopped the text read of that message. macOS refuses such a name.
    outer = tmp_path / "outer"
    outer.mkdir()
    raw = os.fsencode(str(outer)) + b"/bad\xff"
    try:
        os.mkdir(raw)
    except OSError as exc:
        pytest.skip("the file system refuses a name that is not UTF-8: %s" % exc)
    project = new_project(Path(os.fsdecode(raw)))
    shutil.move(str(project / ".git"), str(outer / ".git"))
    subprocess.run(["git", "add", "-A", "--", ".", ":!docs/components"], cwd=project, check=True)
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "x"],
                   cwd=project, check=True)
    code, out = tool(project, "changed", "--base", "main", script=INDEX)
    assert code == 0, out


def test_a_name_with_a_line_break_or_a_backslash_is_one_line_everywhere_it_is_printed(project):
    # Review pr-53-r3, F3, F4 and F5: a stale page's name and a validation message printed a name as it is, so a
    # line break split them; a literal backslash-n printed like a line break; a generated page's heading kept the
    # line break. Every line changed and --check print is escaped whole, and so is a page's heading.
    folder = "src/widget/west\nreread: extra"
    (project / folder).mkdir()
    (project / folder / "x.py").write_text('"""X."""\n')
    (project / "src/widget/a\nb.py").write_text('"""Break."""\n')
    (project / "src/widget/a\\nb.py").write_text('"""Backslash."""\n')
    catalog(project, entry("core.aa", "Do a", "src/widget/"))
    commit(project)
    text = "".join(p.read_text() for p in (project / "docs/components/modules").glob("*.md"))
    # Review pr-53-r4, F7: the heading is checked whole.
    assert "\n# west\\nreread: extra symbol inventory\n" in "\n" + text, text
    assert "`src/widget/a\\nb.py`" in text and "`src/widget/a\\\\nb.py`" in text, text
    (project / folder / "y.py").write_text('"""Y."""\n')
    catalog_file = project / "docs/components/COMPONENTS.md"
    catalog_file.write_text(catalog_file.read_text().replace("- modules: src/widget/\n",
                                                             "- modules: src/widget/, gone\u2028here.py\n"))
    for args in (("--check",), ("changed", "--base", "main")):
        code, out = tool(project, *args, script=INDEX)
        assert code == 1, out
        assert not [line for line in out.splitlines() if line.startswith("reread: extra")], out
        assert "gone\\u2028here.py" in out, out
    (project / "src/widget/a\nb.py").write_text('"""Break, edited."""\n')
    (project / "src/widget/a\\nb.py").write_text('"""Backslash, edited."""\n')
    edit_catalog(project, "- modules: src/widget/, gone\u2028here.py\n", "- modules: src/widget/\n")
    assert tool(project, "write", script=INDEX)[0] == 0
    code, lines, out = rereads(project)
    assert lines == ["reread: core.aa (entry not edited): src/widget/a\\nb.py, src/widget/a\\\\nb.py, "
                     "src/widget/west\\nreread: extra/y.py"], out


def test_changed_runs_in_a_project_whose_folder_name_is_not_utf8(tmp_path):
    # Review pr-53-r2, F5: the parse cache is named for the checkout's folder, hashed from its name as UTF-8, so a
    # folder name that is not UTF-8 stopped the command as it saved the cache. macOS refuses such a name.
    outer = os.fsencode(str(tmp_path)) + b"/proj\xff"
    try:
        os.mkdir(outer)
    except OSError as exc:
        pytest.skip("the file system refuses a name that is not UTF-8: %s" % exc)
    project = new_project(Path(os.fsdecode(outer)))
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    catalog(project, entry("core.sizes", "Format sizes", "src/widget/sizes.py"))
    commit(project)
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n\n\ndef parse(): pass\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    code, lines, out = rereads(project)
    assert code == 0, out
    assert lines == ["reread: core.sizes (entry not edited): src/widget/sizes.py; "
                     "new public names not in does or verbs: parse"], out


def test_changed_prints_a_file_whose_name_is_not_utf8(project):
    # Close review close-r1, F2: a name git does not spell as UTF-8 stopped plain `changed` with a decoding
    # error, even for a file no component holds. macOS refuses such a name, and the test with it.
    raw = os.fsencode(str(project / "src/widget")) + b"/caf\xe9.py"
    try:
        with open(raw, "wb") as handle:
            handle.write(b'"""Cafe."""\n')
    except OSError as exc:
        pytest.skip("the file system refuses a name that is not UTF-8: %s" % exc)
    (project / "assets").mkdir()
    with open(os.fsencode(str(project / "assets")) + b"/pic\xff.png", "wb") as handle:
        handle.write(b"x")
    catalog(project, entry("core.aa", "Do a", "src/widget/"))
    commit(project)
    with open(raw, "ab") as handle:
        handle.write(b"\n\ndef brew(): pass\n")
    code, out = tool(project, "write", script=INDEX)
    assert code == 0, out
    code, lines, out = rereads(project)
    assert code == 0, out
    assert lines == ["reread: core.aa (entry not edited): src/widget/caf\\udce9.py; "
                     "new public names not in does or verbs: brew"], out


def test_changed_and_review_agree_on_a_reread_line_after_a_no_break_space(project):
    # Review pr-51-r2, F6: `changed` took the line as an answer and `review` did not date the entry from it.
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py"), HOLDS_PACKAGE)
    commit(project)
    (project / "src/widget/sizes.py").write_text('"""Sizes, rewritten."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    assert rereads(project, "--strict")[0] == 1
    edit_catalog(project, SIZES_MODULES, SIZES_MODULES + "- reread:\u00a0still accurate\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 0 and lines == [], out
    commit(project)
    assert older_than_code(project) == []
    edit_catalog(project, "- reread:\u00a0still accurate\n", "- reread:\u00a0\n")
    (project / "src/widget/sizes.py").write_text('"""Sizes, rewritten again."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    commit(project)
    assert len(older_than_code(project)) == 1, "a line of blanks only dates nothing, whatever the blank"


def test_review_dates_an_entry_in_a_sha256_repository(tmp_path):
    # Review pr-51-r1, F5: the commit id of a blame line was read as 40 digits, so in a repository made with
    # --object-format=sha256 (64 digits) no entry had a date and `review` listed no description as old.
    project = new_project(tmp_path, "--object-format=sha256")
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py"), HOLDS_PACKAGE)
    commit(project)
    assert len(subprocess.run(["git", "rev-parse", "HEAD"], cwd=project, capture_output=True, text=True,
                              check=True).stdout.strip()) == 64
    assert older_than_code(project) == []
    (project / "src/widget/sizes.py").write_text('"""Sizes, rewritten."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    commit(project)
    [lead] = older_than_code(project)
    assert lead.startswith("core.sizes: 1 commit(s) to its modules since "), lead
    code, lines, out = rereads(project, "--strict")
    assert code == 0 and lines == [], out


def names_changed(project, source, does="Format a byte count"):
    """A committed catalog as in code_moved, then sizes.py rewritten as `source`; the line of core.sizes."""
    code_moved(project)
    if does != "Format a byte count":
        edit_catalog(project, "- does: Format a byte count\n", "- does: %s\n" % does)
        commit(project)
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n' + source)
    assert tool(project, "write", script=INDEX)[0] == 0
    code, lines, out = rereads(project)
    assert code == 0, out
    return next(line for line in lines if line.startswith("reread: core.sizes ")).partition("src/widget/sizes.py")[2]


def test_changed_names_the_public_names_the_entry_does_not_speak_of(project):
    # Issue 50, part 4: most descriptions found wrong after a reread lacked a public name the change had added.
    # A name is spoken of when each of its words is in does or verbs, whatever its case and underscores; a
    # private name and a method ask for no verb.
    lead = names_changed(project, "\n\ndef parse(text):\n    pass\n\n\ndef format_count(count):\n    pass\n"
                                  "\n\ndef byte_counts():\n    pass\n\n\nclass ByteFormat:\n    def render(self):\n"
                                  "        pass\n\n\nclass SizeTable:\n    pass\n\n\ndef _helper():\n    pass\n")
    assert lead == "; new public names not in does or verbs: SizeTable, parse"


def test_changed_names_the_removed_names_the_entry_still_speaks_of(project):
    # The other half: a name the change removed that does or verbs still speak of is a sentence that may say too
    # much. A removed name they never spoke of is nothing to look for, and neither is one with no word of its own.
    lead = names_changed(project, "\n\ndef unit(count):\n    pass\n")
    assert lead == "; new public names not in does or verbs: unit", "format_count went, and no line says so: " + lead
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n\n\ndef format_count(count):\n    pass\n'
                                                 '\n\ndef parse(text):\n    pass\n\n\ndef to():\n    pass\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    commit(project)
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    code, lines, out = rereads(project, "--strict")
    assert code == 1, out
    assert "reread: core.sizes (entry not edited): src/widget/sizes.py; removed public names still in does or verbs: " \
           "format_count" in lines, out


def test_changed_finds_a_class_the_entry_names_in_its_own_spelling(project):
    # Review pr-51-r2, F9: the identifier was split at its capital humps and the prose was not, and a run of
    # capitals was not split from the word after it, so a class the sentence names was listed as left out.
    does = "Format a byte count, call RenderReport and start an HTTP server"
    lead = names_changed(project, "\n\ndef format_count(count):\n    pass\n\n\nclass RenderReport:\n    pass\n"
                                  "\n\nclass HTTPServer:\n    pass\n\n\nclass URLTable:\n    pass\n", does=does)
    assert lead == "; new public names not in does or verbs: URLTable"


def test_changed_does_not_name_a_public_name_that_moved_inside_the_component(project):
    two_modules(project)
    (project / "src/widget/parse.py").write_text('"""Parse sizes."""\n')
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n\n\ndef parse(text):\n    """Read a size."""\n')
    assert tool(project, "write", script=INDEX)[0] == 0
    code, lines, out = rereads(project)
    assert lines[0] == "reread: core.sizes (entry not edited): src/widget/parse.py, src/widget/sizes.py", out


def test_changed_shows_eight_names_and_counts_the_rest(project):
    lead = names_changed(project, "".join("\n\ndef probe_%02d():\n    pass\n" % n for n in range(11)))
    assert lead == "; new public names not in does or verbs: " + ", ".join("probe_%02d" % n for n in range(8)) + ", +3 more"



def test_changed_tells_a_subsystem_of_a_member_removed_with_its_code(project):
    two_modules(project, flow=FLOW.replace("- flow: core.rows -> core.sizes\n", ""), package=HOLDS_PACKAGE)
    for name in ("sizes.py", "parse.py"):
        (project / "src/widget" / name).unlink()
    path = project / "docs/components/COMPONENTS.md"
    text = path.read_text()
    start = text.index("\n### core.sizes\n")
    path.write_text(text[:start] + text[text.index("\n### ", start + 1):])
    edit_catalog(project, "- components: core.sizes, core.rows\n", "- components: core.rows\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 0, out
    assert lines == ["reread: subsystem.report (only components edited): its members changed: core.sizes"], out


@pytest.mark.parametrize("old, new, said", [
    ("- notes: One pass.\n", "- notes: One pass.\n", "entry not edited"),
    ("- notes: One pass.\n", "- notes: One pass over the rows.\n", "only notes edited"),
    ("- components: core.sizes, core.rows\n", "- components: core.rows, core.sizes\n", "only components edited"),
    ("- flow: core.rows -> core.sizes\n", "", "flow removed"),
    ("- flow: core.rows -> core.sizes\n", "- flow: core.rows -> core.sizes -> core.rows\n", None),
    ("- does: Print sizes\n", "- does: Print and parse sizes\n", None),
    ("- notes: One pass.\n", "- notes: One pass.\n- reread: 2026-11-26, read beside core.sizes, still accurate\n", None),
])
def test_changed_reads_a_subsystem_whose_member_moved_by_the_same_fields(project, old, new, said):
    code_moved(project, package=HOLDS_PACKAGE)
    edit_catalog(project, "- does: Format a byte count\n", "- does: Format and parse a byte count\n")
    edit_catalog(project, old, new)
    prove_index(project)
    code, lines, out = rereads(project)
    assert code == 0, out
    expected = ["reread: subsystem.report (%s): its members changed: core.sizes" % said] if said else []
    assert lines == expected, out
    assert ("1 to reread, 1 of them subsystem(s)" if said else "0 to reread\n") in out, out
    # A subsystem's line is advice: with its member answered, the strict form prints the same and accepts it.
    assert tool(project, "changed", "--base", "main", "--strict", script=INDEX) == (0, out)


def test_strict_changed_fails_while_a_components_reread_line_is_unanswered(project):
    component = "reread: core.sizes (entry not edited): src/widget/sizes.py"
    system = "reread: subsystem.report (entry not edited): its members changed: core.sizes"
    asked = "note: --strict fails while a component's reread: line is unanswered"
    code_moved(project, package=HOLDS_PACKAGE)
    code, lines, out = rereads(project)
    assert code == 0 and lines == [component, system], out
    assert "0 to fix, 0 warning(s), 2 to reread, 1 of them subsystem(s)\n" in out, out
    assert "--strict" not in out, "the plain form says nothing about the strict one"
    code, lines, out = rereads(project, "--strict")
    assert code == 1 and lines == [component, system] and asked in out, out

    # The subsystem answered and the component not: still refused, for the component.
    edit_catalog(project, "- notes: One pass.\n", "- notes: One pass.\n- reread: 2026-11-26, flow unchanged\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 1 and lines == [component] and asked in out and "1 to reread\n" in out, out
    # The component answered, without a sentence edited: accepted.
    edit_catalog(project, SIZES_MODULES, SIZES_MODULES + "- reread: 2026-11-26, read beside parse, still accurate\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 0 and lines == [] and "0 to reread\n" in out and "note:" not in out, out


def test_strict_changed_prints_a_subsystems_reread_line_and_does_not_fail_on_it(project):
    # A component many subsystems share would ask each of them for an answer on every change: the line is advice.
    code_moved(project, package=HOLDS_PACKAGE)
    edit_catalog(project, SIZES_MODULES, SIZES_MODULES + "- reread: 2026-11-26, read beside parse, still accurate\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 0, out
    assert lines == ["reread: subsystem.report (entry not edited): its members changed: core.sizes"], out
    assert "1 to reread, 1 of them subsystem(s)\n" in out and "note:" not in out, out


def test_strict_changed_accepts_a_change_that_touches_no_component(project):
    code_moved(project, package=HOLDS_PACKAGE)
    commit(project)
    (project / "README.md").write_text("widget\n")
    code, lines, out = rereads(project, "--strict")
    assert code == 0 and lines == [] and "0 to fix, 0 warning(s), 0 to reread" in out, out


def section(out, title):
    """The lines of one group of `review`, its heading included."""
    start = out.index("## " + title)
    return out[start:out.index("\n\n", start)].splitlines()


@pytest.mark.parametrize("count", [True, False])
def test_review_reads_the_counted_folders_for_names_and_docstrings(project, count):
    extra_tools(project, count=count)
    (project / "tools/bare.py").write_text("def unnamed():\n    return 1\n")
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n\n\ndef report(rows):\n    """Print rows."""\n')
    catalog(project, entry("core.sizes", "Format a byte count", "src/widget/sizes.py"),
            entry("tools.report", "Print a size report", "tools/"))
    commit(project)
    out = tool(project, "review", script=INDEX)[1]
    same = section(out, "The same public name in two or three components")
    bare = section(out, "Modules with no docstring")
    if count:
        assert [line for line in same[1:] if line.startswith("report")
                and "src/widget/sizes.py (core.sizes)" in line and "tools/report.py (tools.report)" in line], same
        assert "tools/bare.py" in bare, bare
        assert "from 3 component(s) and 4 module(s)" in out, out.splitlines()[-1]
    else:
        assert same == ["## The same public name in two or three components (a duplicate?) (0)"], same
        assert "tools/bare.py" not in bare, bare
        assert "from 3 component(s) and 2 module(s)" in out, out.splitlines()[-1]


@pytest.mark.parametrize("count", [True, False])
def test_review_sizes_a_component_by_its_counted_modules(project, count):
    extra_tools(project, count=count)
    for number in range(12):
        (project / ("tools/part%d.py" % number)).write_text('"""Part %d."""\n' % number)
    catalog(project, entry("tools.report", "Print a size report", "tools/"))
    commit(project)
    rows = section(tool(project, "review", script=INDEX)[1], "Components that cover more than 12 modules")
    assert bool([line for line in rows[1:] if line.startswith("tools.report: 13 modules")]) == count, rows


@pytest.mark.parametrize("count", [True, False])
def test_review_labels_an_entry_point_in_a_counted_folder(project, count):
    extra_tools(project, count=count)
    (project / "tools/cli.py").write_text('"""Command line."""\n\n\ndef main():\n    """Run."""\n')
    catalog(project, entry("tools.cli", "Run the report from the command line", "tools/cli.py"))
    commit(project)
    rows = section(tool(project, "review", script=INDEX)[1], "Components nothing in the package imports")
    assert ("tools.cli (defines main)" in rows) == count and ("tools.cli" in rows) != count, rows


# --- Starter rules where there is no phase tool, and settings files a script cannot use.

PHASE_TOOL = ".claude/skills/process-phase/scripts/phase_tool.py"


def test_a_rule_about_plans_is_skipped_where_the_phase_tool_is_not(project):
    rules_without_examples(project)
    (project / PHASE_TOOL).unlink()
    seen = fake_gnd(project, cases={"schema_version": "gnd-guarded-cases/1", "rules": []})
    code, out = tool(project, "test", script=RULES)
    assert code == 0, out
    assert ("skip: %s: a rule about plans, and .claude/skills/process-phase/scripts/phase_tool.py is not here "
            "(it is judged where the phase tool is installed)\n" % PLAN_RULE) in out
    assert out.rstrip().endswith("; 1 rule(s) about plans skipped"), out
    assert rule_ids(json.loads((seen / "synth-model.json").read_text())) == STARTER_IDS, "not given to gnd synth"
    code, out = tool(project, "test", "--format", "json", script=RULES)
    assert {"level": "skip", "text": "%s: a rule about plans, and .claude/skills/process-phase/scripts/phase_tool.py "
            "is not here (it is judged where the phase tool is installed)" % PLAN_RULE} in json.loads(out)["results"]


def test_a_rule_that_is_not_about_plans_still_names_only_known_facts(project):
    layered(project)
    (project / PHASE_TOOL).unlink()
    path = project / "docs/components/rules.json"
    rules = json.loads(path.read_text())
    rules["rules"].append({"id": "tasks_are_planned", "level": "should", "type": "guarded",
                           "antecedent": [{"fact_type": "component_is_listed", "bind": {"component": "$a"}}],
                           "consequent": {"atom": {"fact_type": "component_is_listed", "bind": {"component": "$a"}}},
                           "examples": {"fails": {"task_in_plan": [{"task": "01-01-T1", "plan": "01-01"}]}}})
    path.write_text(json.dumps(rules))
    fake_gnd(project)
    code, out = tool(project, "test", script=RULES)
    assert code == 1, out
    assert "wrong: tasks_are_planned: the failing example 1 names task_in_plan, which no fact type of this project is" in out


@pytest.mark.parametrize("script, settings", [
    (INDEX, INDEX_SETTINGS), (RULES, RULES_SETTINGS), (PHASE_TOOL, PHASE_TOOL.replace(".py", ".settings.json"))])
@pytest.mark.parametrize("text, says", [('{"no_such_setting": 1}', "unknown setting(s): no_such_setting"),
                                         ("{", "not valid JSON"), ("[]", "the settings must be a JSON object")])
def test_a_settings_file_the_script_cannot_use_exits_2(project, script, settings, text, says):
    (project / settings).write_text(text)
    args = {INDEX: ("--check",), RULES: ("test",), PHASE_TOOL: ("status",)}[script]
    done = run_index(project, *args, script=script)
    assert done.returncode == 2, done.stdout + done.stderr
    assert says in done.stdout + done.stderr and settings.rsplit("/", 1)[1] in done.stdout + done.stderr
    assert "Traceback" not in done.stderr, done.stderr


@pytest.mark.parametrize("args", [("status",), ("check", "--roadmap"), ("roadmap", "list")])
def test_phase_tool_reports_a_bad_settings_file_in_one_envelope(project, args):
    (project / PHASE_TOOL.replace(".py", ".settings.json")).write_text('{"planing_dir": "x"}')
    done = run_index(project, "--format", "json", *args, script=PHASE_TOOL)
    assert done.returncode == 2, done.stdout + done.stderr
    envelope = json.loads(done.stdout)  # one JSON object, nothing before or after it
    assert envelope["ok"] is False and envelope["error"]["code"] == "SETTINGS", envelope
    assert "phase_tool.settings.json: unknown setting(s): planing_dir" in envelope["error"]["message"]
    assert envelope["tool"] == "phase_tool." + args[0]


def test_the_phase_tool_can_be_loaded_with_a_bad_settings_file(project, monkeypatch):
    (project / PHASE_TOOL.replace(".py", ".settings.json")).write_text('{"planing_dir": "x"}')
    monkeypatch.chdir(project)
    spec = importlib.util.spec_from_file_location("phase_tool_loaded", project / PHASE_TOOL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # no SystemExit: a caller that reads its fact types is not stopped
    assert module.FACT_TYPES and "unknown setting(s): planing_dir" in module.SETTINGS_ERROR



@pytest.mark.parametrize("script, settings, text, says", [
    (INDEX, INDEX_SETTINGS, '{"verb_list": []}', "verb_list must be a string"),
    (INDEX, INDEX_SETTINGS, '{"extra_source_dirs": "tools"}', "extra_source_dirs must be a list of strings"),
    (RULES, RULES_SETTINGS, '{"index_script": 7}', "index_script must be a string"),
    (PHASE_TOOL, PHASE_TOOL.replace(".py", ".settings.json"), '{"package_prefix": 7}', "package_prefix must be a string"),
    (PHASE_TOOL, PHASE_TOOL.replace(".py", ".settings.json"), '{"process_skill": null}', "process_skill must be a string"),
    (PHASE_TOOL, PHASE_TOOL.replace(".py", ".settings.json"), '{"phase_gaps": 1}', "phase_gaps must be true or false"),
    (PHASE_TOOL, PHASE_TOOL.replace(".py", ".settings.json"), '{"skill_roots": [7]}', "skill_roots must be a list of strings"),
])
def test_a_setting_of_the_wrong_type_exits_2(project, script, settings, text, says):
    (project / settings).write_text(text)
    args = {INDEX: ("--check",), RULES: ("init", "--print"), PHASE_TOOL: ("--format", "json", "status")}[script]
    done = run_index(project, *args, script=script)
    assert done.returncode == 2, done.stdout + done.stderr
    assert says in done.stdout + done.stderr and "Traceback" not in done.stderr, done.stdout + done.stderr
    if script == PHASE_TOOL:
        assert json.loads(done.stdout)["error"]["code"] == "SETTINGS"


@pytest.mark.parametrize("args, tool_name, as_json", [
    (("--for=json", "status"), "status", True),            # an abbreviation the parser accepts
    (("--format", "json", "--root", "status", "check", "--roadmap"), "check", True),  # a command word as a value
    (("--format=json", "status", "--format", "md"), "status", False),  # the last one wins in the parser
])
def test_the_settings_envelope_follows_the_parsed_command_line(project, args, tool_name, as_json):
    (project / PHASE_TOOL.replace(".py", ".settings.json")).write_text('{"planing_dir": "x"}')
    done = run_index(project, *args, script=PHASE_TOOL)
    assert done.returncode == 2, done.stdout + done.stderr
    if as_json:
        envelope = json.loads(done.stdout)
        assert envelope["tool"] == "phase_tool." + tool_name and envelope["error"]["code"] == "SETTINGS"
    else:
        assert done.stdout.startswith("phase_tool.%s: FAILED\nerror SETTINGS: " % tool_name), done.stdout


# --- The index tool: one script loading or starting another by a path (issue 39; held-by-checks, phase 1).

OLD_TAG = "plugins-v0.1.9"  # the scripts as they were before run-time loads were read (the same files as d878631)
RULES = ".claude/skills/components/scripts/rules_check.py"
HEAD_OF_RUNNER = ("import importlib.util\nimport os\nimport pathlib\nimport runpy\nimport subprocess\nimport sys\n"
                  "from pathlib import Path, PurePath\n\nHERE = Path(__file__).resolve().parent\nSETTINGS = {}\n\n\n")


def old_script(name):
    """A shipped script as it was at the last release before this change, read from git."""
    return subprocess.run([GIT, "show", f"{OLD_TAG}:skills/components/scripts/{name}"], cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout


VISIBLE_APPROVAL_FORMATS = (
    "Proceed (`{}`).", "a<b; {}", "<!-->{}", r"\\`{}`",
    '[{}](docs/page "Read more")',
    '[details](docs/page "{}" unfinished)',
    '`[details](docs/page "{}")`',
    r'\[details](docs/page "{}")',
    "<script>{}</script>",
    "[{}][details]",
)
HIDDEN_APPROVAL_FORMATS = (
    r"\`<!-- {} `-->",
    r"\`<del>{}</del>`",
    r"~~{} \`~~`",
    r"\`x <s>{}</s> `",
    '[details](docs/page "{}")',
    "[details](<docs/page> '{}')",
    '[details](docs/page(v2) ({}))',
    '![details](diagram.png "{}")',
    '![{}](diagram.png)',
    '<script><del>{}</del></script>',
    '<style><s>{}</s></style>',
    '<del data-note=a\u00a0b>{}</del>',
    '<a href="docs/page" data-note=a\u00a0b title="{}">Details</a>',
    "[details][{}]",
    "![{}][diagram]",
    "<title><del>{}</del></title>",
    "<plaintext><s>{}</s>",
)


def test_approval_markers_in_visible_and_hidden_text():
    spec = importlib.util.spec_from_file_location("phase_tool", ROOT / "skills/phase/process-phase/scripts/phase_tool.py")
    phase_tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(phase_tool)
    marker = "hook-exception 01"
    pattern = r"hook-exception \d+"
    visible = "{}", "`{}`", "Confirm ({}).", "_{}_", *VISIBLE_APPROVAL_FORMATS
    hidden = "<del><em>{}</em></del>", "<s>{}</s>", "~~`a~~` {}~~", *HIDDEN_APPROVAL_FORMATS
    assert [f for f in visible if phase_tool.approval_markers(f.replace("{}", marker), pattern) != [marker]] == []
    assert [f for f in hidden if phase_tool.approval_markers(f.replace("{}", marker), pattern)] == []
    for tag in ("iframe", "noembed", "noframes", "plaintext", "script", "style", "textarea", "title", "xmp"):
        opening = f'<{tag.upper()} data-note="fixture">'
        closing = "" if tag == "plaintext" else f"</{tag}>"
        assert phase_tool.approval_markers(opening + marker + closing, pattern) == [marker], tag
        assert phase_tool.approval_markers(opening + f"<del>{marker}</del>" + closing, pattern) == [], tag
    assert phase_tool.approval_markers(f"<del\x0cdata-note>{marker}</del>", pattern) == []
    assert phase_tool.approval_markers(f"<del\x0bdata-note>{marker}</del>", pattern) == [marker]


def runners(project, *bodies, write=True):
    """`b.py`, and one module per body in `src/widget/runners/`, each a function that makes the calls of
    its body; `core.b` holds the first and `core.runners` the others. Returns the runners' paths."""
    folder = project / "src/widget/runners"
    folder.mkdir(exist_ok=True)
    (project / "src/widget/b.py").write_text('"""B."""\n')
    paths = []
    for number, body in enumerate(bodies):
        text = body if body.startswith(HEAD_OF_RUNNER) or body.startswith('"""') else (
            HEAD_OF_RUNNER + "def go(argument=None):\n" + "".join(f"    {line}\n" for line in body.splitlines()))
        (folder / f"c{number:02}.py").write_text(text)
        paths.append(f"src/widget/runners/c{number:02}.py")
    if write:
        catalog(project, entry("core.package", "Hold the package", "src/widget/__init__.py"),
                entry("core.b", "Be run", "src/widget/b.py"),
                entry("core.runners", "Run b", "src/widget/runners/"))
    return paths


def module_runs(project):
    return [(row["runner"], row["run"]) for row in facts(project, "--modules")["facts"]["module_runs"]]


def review_group(project, title):
    """The rows `review --all` prints under the group whose heading starts with `title`."""
    code, out = tool(project, "review", "--all", script=INDEX)
    assert code == 0, out
    lines = out.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("## " + title))
    return [line for line in lines[start + 1:lines.index("", start)]]


B = 'HERE.parent / "b.py"'
UNREAD = "Run-time loads the script cannot read"


def test_a_module_loaded_by_path_is_an_edge_in_the_catalog_the_facts_the_graph_and_show(project):
    (project / "src/widget/a.py").write_text(
        '"""A."""\nimport importlib.util\nfrom pathlib import Path\n\n'
        'SPEC = importlib.util.spec_from_file_location("b", Path(__file__).resolve().with_name("b.py"))\n'
        'AGAIN = importlib.util.spec_from_file_location("b", Path(__file__).resolve().with_name("b.py"))\n')
    (project / "src/widget/b.py").write_text('"""B."""\n')
    (project / "tests").mkdir()  # a test file that imports the package: `review` and `show` read those too
    (project / "tests/test_a.py").write_text("from widget import a\n")
    catalog(project, entry("core.a", "Load b", "src/widget/a.py"), entry("core.b", "Be loaded", "src/widget/b.py"),
            "\n### subsystem.load\n- does: Load\n- verbs: load\n- status: canonical\n- components: core.a, core.b\n"
            "- flow: core.a -> core.b\n")
    text = (project / "docs/components/COMPONENTS.md").read_text()
    a, b = text[text.index("### core.a"):text.index("### core.b")], text[text.index("### core.b"):]
    assert "- uses: (none)\n- used_by: (none)\n- runs: core.b\n" in a and "- run_by:" not in a  # T1
    assert "- used_by: (none)\n- run_by: core.a\n" in b and "- runs:" not in b
    found = facts(project, "--modules")  # T7
    rows = found["facts"]
    assert rows["component_runs"] == [{"caller": "core.a", "callee": "core.b"}] and rows["component_uses"] == []
    assert rows["module_runs"] == [{"runner": "src/widget/a.py", "run": "src/widget/b.py"}]
    assert found["evidence"]["component_runs"] == [
        {"caller": "core.a", "callee": "core.b", "stated": False,
         "loads": [["src/widget/a.py", "src/widget/b.py", 5, "loads"]]}], "two calls to one file: one row, the first line"
    assert set(found["types"]["facts"]) == set(rows)
    graph = (project / "docs/components/graph.md").read_text()  # T21
    assert "#### core.a => core.b (runs)\n- `src/widget/a.py => src/widget/b.py`\n" in graph
    assert "#### core.a -> core.b" not in graph, "a load is not an import"
    assert "  runs: src/widget/b.py (core.b)" in tool(project, "show", "core.a", script=INDEX)[1]  # T20
    assert "  run by: src/widget/a.py (core.a)" in tool(project, "show", "core.b", script=INDEX)[1]
    first = review_group(project, "Components nothing in the package imports or runs")  # T8
    assert "core.a" in first and "core.b" not in first
    assert review_group(project, "Flow steps that no earlier step imports or runs") == []  # T9
    catalog(project, HOLDS_PACKAGE)
    prove_index(project)
    for _ in range(2):  # T19: a search over a cold cache, then over the kept rows of seven elements
        code, out = tool(project, "search", "loaded", script=INDEX)
        assert code == 0 and "core.b" in out, out


def test_every_call_that_loads_or_runs_a_file_is_read_however_it_is_named_and_passed(project):
    bodies = [  # T2, T3, T4: each kind of call, each way of naming it, each way of passing the path
        f'importlib.util.spec_from_file_location("b", {B})',
        f'importlib.util.spec_from_file_location("b", location={B})',
        f'from importlib import util\nutil.spec_from_file_location("b", {B})',
        f'from importlib.util import spec_from_file_location as load\nload("b", {B})',
        f"runpy.run_path(str({B}))",
        f"runpy.run_path(path_name=str({B}))",
        f"from runpy import run_path\nrun_path(str({B}))",
        f'subprocess.run([sys.executable, str({B}), "show"])',
        f"subprocess.Popen([sys.executable, str({B})])",
        f"subprocess.call([sys.executable, str({B})])",
        f"subprocess.check_call([sys.executable, str({B})])",
        f"subprocess.check_output([sys.executable, str({B})])",
        f"subprocess.run((sys.executable, str({B})))",
        f"subprocess.run(args=[sys.executable, str({B})])",
        f'subprocess.run([sys.executable, "-u", str({B})])',
        f'subprocess.run([sys.executable, "-B", "--", str({B})])',
        f'subprocess.run([sys.executable, "-X", "dev", "-W", "error", str({B})])',
        f'subprocess.run([sys.executable, "-Wd", str({B})])',
        f"subprocess.run([str({B}), 'show'])",
        f'subprocess.run(["python3", str({B})])',
        f'subprocess.run(["/usr/bin/python3.12", str({B})])',
        f"from subprocess import run as start\nstart([sys.executable, str({B})])",
        f"import subprocess as sub\nsub.run([sys.executable, str({B})])",
        f'script = {B}\nsubprocess.run([sys.executable, str(script), "x"])',
        'box = {}\nhome = HERE.parent\nbox[home] = home.name\nrunpy.run_path(home / "b.py")',  # `box[home] =` binds no name
    ]
    grammar = [  # T4: each production of the grammar of a path
        'Path(__file__).parent.parent / "b.py"',
        'pathlib.Path(__file__).resolve().parents[1] / "b.py"',
        'PurePath(__file__).parents[1].joinpath("b.py")',
        'os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "b.py")',
        'os.path.realpath(os.fspath(Path(__file__).absolute().parent.with_name("b.py")))',
        'str(Path(__file__).parents[0] / "../b.py")',
        'Path(__file__).parents[2] / "widget/b.py"',
        'Path(__file__).parents[2].joinpath("widget", "b.py")',
        'HERE.with_name("b.py")',
    ]
    paths = runners(project, *bodies, *(f"runpy.run_path({path})" for path in grammar))
    assert module_runs(project) == [(path, "src/widget/b.py") for path in paths]
    assert review_group(project, UNREAD) == []
    assert facts(project)["facts"]["component_runs"] == [{"caller": "core.runners", "callee": "core.b"}]


def test_a_path_the_source_does_not_spell_is_a_lead_and_never_an_edge(project):
    bodies = [  # T5: each is one lead, on its second-to-last line of the module
        'runpy.run_path(SETTINGS["x"])',
        "runpy.run_path(argument)",
        'name = "b"\nrunpy.run_path(f"{HERE}/{name}.py")',
        HEAD_OF_RUNNER + f"TWICE = {B}\nTWICE = HERE\n\n\ndef go():\n    runpy.run_path(TWICE)\n",
        f"twice = {B}\ntwice = HERE\nrunpy.run_path(twice)",
        HEAD_OF_RUNNER + f"ONCE = {B}\n\n\ndef go(ONCE):\n    runpy.run_path(ONCE)\n",
        'runpy.run_path("scripts/build.py")',
        'subprocess.run([sys.executable, str(SETTINGS["x"]), "show"])',
        'subprocess.run(["scripts/build.py", "show"])',
        HEAD_OF_RUNNER + f"def outer():\n    inner = HERE\n\n    def go():\n        runpy.run_path(inner / 'b.py')\n"
                         f"    return go\n\n\ninner = {B}\n",
        'for step in (HERE,):\n    runpy.run_path(step / "b.py")',
    ]
    paths = runners(project, *bodies)
    assert module_runs(project) == [] and facts(project)["facts"]["component_runs"] == []
    leads = review_group(project, UNREAD)
    assert len(leads) == len(bodies), leads
    for path, lead in zip(paths, leads):
        line = max(n for n, text in enumerate((project / path).read_text().splitlines(), 1) if "(" in text
                   and ("run_path" in text or "subprocess" in text) and "def " not in text)
        how = "runs"
        assert lead == f"{path}:{line} (core.runners): {how}", lead


def test_a_path_to_no_module_data_for_another_program_and_a_self_start_are_nothing(project):
    bodies = [  # T6: no edge and no lead
        'runpy.run_path(str(HERE.parent.parent.parent / "README.md"))',
        'runpy.run_path(str(HERE / "missing.py"))',
        'runpy.run_path(str(Path(__file__).parents[99] / "b.py"))',
        f'subprocess.run(["cat", str({B})])',
        'subprocess.run([sys.executable, str(Path(__file__).resolve()), "_watch"])',
        f'subprocess.run([sys.executable, "-c", "-1", str({B})])',
        f'subprocess.run([sys.executable, "-m", "x", str({B})])',
        f'subprocess.run(["python-config", str({B})])',
        'subprocess.run(["git", "status"])',
        "runpy.run_path(__file__)",
        f"command = [sys.executable, str({B})]\nsubprocess.run(command)",
    ]
    runners(project, *bodies)
    assert module_runs(project) == [] and review_group(project, UNREAD) == []


def test_calls_of_any_shape_are_read_without_a_traceback(project):
    bodies = [  # T17
        "runpy.run_path()", "subprocess.run()", "importlib.util.spec_from_file_location()",
        "kwargs = {}\nrunpy.run_path(**kwargs)\nsubprocess.run(**kwargs)",
        f"parts = [{B}]\nsubprocess.run([*parts])\nsubprocess.run([sys.executable, *parts])\nrunpy.run_path(*parts)",
        f"subprocess.run([[sys.executable, str({B})]])",
        'runpy.run_path(b"b.py")',
        'runpy.run_path(Path(__file__).parents[-1] / "b.py")',
        'runpy.run_path(Path(__file__).parents["a"] / "b.py")',
        "runpy.run_path(NOWHERE)",
        'runpy.run_path(HERE / 1)\nrunpy.run_path(HERE / "")\nrunpy.run_path(HERE.joinpath())\nrunpy.run_path(HERE / "/etc")',
        "subprocess.run([])\nsubprocess.run(())\nsubprocess.run([sys.executable])\nsubprocess.run([sys.executable, '-X'])",
        "lambda: runpy.run_path(HERE)",
    ]
    runners(project, *bodies, write=False)
    (project / "src/widget/runners/loop.py").write_text(
        '"""A name bound to itself."""\nimport runpy\nA = B\nB = A\nrunpy.run_path(A)\n\n\nclass C:\n'
        "    HERE = __file__\n    runpy.run_path(HERE)\n")
    catalog(project, entry("core.package", "Hold the package", "src/widget/__init__.py"),
            entry("core.b", "Be run", "src/widget/b.py"), entry("core.runners", "Run b", "src/widget/runners/"))
    done = run_index(project, "facts", "--modules")
    assert done.returncode == 0 and "Traceback" not in done.stderr, done.stderr
    assert json.loads(done.stdout)["facts"]["module_runs"] == []
    done = run_index(project, "review", "--all")
    assert done.returncode == 0 and "Traceback" not in done.stderr, done.stderr


def test_a_call_through_the_files_own_wrapper_is_read_one_level_deep(project):
    wrapper = HEAD_OF_RUNNER + ("def run(command, what):\n    return subprocess.run(command, check=False)\n\n\n"
                                "def changed(command):\n    command = list(command)\n    return subprocess.run(command)\n\n\n"
                                "def outer(command):\n    return run(command, 'x')\n\n\n")
    bodies = [  # T23
        wrapper + f"run([sys.executable, str({B})], 'x')\n",
        wrapper + 'run([sys.executable, str(SETTINGS["x"])], "x")\n',
        wrapper + f"changed([sys.executable, str({B})])\n",
        wrapper + f"outer([sys.executable, str({B})])\n",
        wrapper + f"run(what='x', command=[sys.executable, str({B})])\n",
        wrapper + f"def go(run):\n    run([sys.executable, str({B})], 'x')\n",
    ]
    paths = runners(project, *bodies)
    assert module_runs(project) == [(paths[0], "src/widget/b.py"), (paths[4], "src/widget/b.py")]
    last = len(wrapper.splitlines()) + 1
    assert review_group(project, UNREAD) == [f"{paths[1]}:{last} (core.runners): runs"]


def test_a_load_through_a_setting_is_stated_in_the_entry_and_checked_against_the_code(project):
    runners(project, 'runpy.run_path(SETTINGS["x"])', write=False)
    (project / "src/widget/plain.py").write_text('"""Plain."""\n')
    path = project / "docs/components/COMPONENTS.md"
    start = path.read_text()

    def check(runners_extra="", plain_extra=""):
        path.write_text(start + entry("core.package", "Hold the package", "src/widget/__init__.py")
                        + entry("core.b", "Be run", "src/widget/b.py")
                        + entry("core.runners", "Run b", "src/widget/runners/") + runners_extra
                        + entry("core.plain", "Run nothing", "src/widget/plain.py") + plain_extra)
        return tool(project, "write", script=INDEX)

    code, out = check("- also_runs: core.nothing\n")  # T11
    assert code == 1 and "core.runners: unknown also_runs id: core.nothing" in out, out
    code, out = check("- also_runs: core.runners\n")
    assert code == 1 and "core.runners: also_runs names the entry itself" in out, out
    code, out = check(plain_extra="- also_runs: core.b\n")
    assert code == 1 and "core.plain: also_runs needs a run-time load the script cannot read" in out, out
    code, out = check("- also_runs: core.b\n")
    assert code == 0, out
    text = path.read_text()
    assert "- runs: core.b\n" in text and "- run_by: core.runners\n" in text and "- also_runs: core.b\n" in text
    assert tool(project, "--check", script=INDEX)[0] == 0
    found = facts(project)
    assert found["facts"]["component_runs"] == [{"caller": "core.runners", "callee": "core.b"}]
    assert found["evidence"]["component_runs"] == [
        {"caller": "core.runners", "callee": "core.b", "loads": [], "stated": True}]
    assert review_group(project, "Run-time loads an entry states") == ["core.runners: also_runs core.b"]
    assert "- stated in the entry (`also_runs`)" in (project / "docs/components/graph.md").read_text()
    assert "core.b" not in review_group(project, "Components nothing in the package imports or runs")
    code, out = check("- also_runs: core.b\n- also_runs: core.plain\n")
    assert code == 1 and "core.runners: also_runs appears twice" in out, out


def test_a_retired_component_that_is_run_is_still_called_and_a_new_load_of_it_warns(project):
    runners(project, "x = 1", write=False)
    catalog(project, entry("core.package", "Hold the package", "src/widget/__init__.py"),
            entry("core.b", "Be run", "src/widget/b.py", status="deprecated"),
            entry("core.runners", "Run b", "src/widget/runners/"))
    commit(project)
    assert review_group(project, "Retired components nothing calls") == ["core.b (deprecated)"]  # T10
    assert facts(project, "--base", "main")["facts"]["component_runs"] == []
    runners(project, f"runpy.run_path(str({B}))", write=False)
    assert tool(project, "write", script=INDEX)[0] == 0
    assert review_group(project, "Retired components nothing calls") == []
    assert review_group(project, "Retired components that are still called") == [
        "core.b (deprecated): run by core.runners (src/widget/runners/c00.py)"]
    code, out = tool(project, "changed", "--base", "main", script=INDEX)
    assert code == 0 and ("warn: new caller of core.b (deprecated): core.runners runs it: "
                          "src/widget/runners/c00.py => src/widget/b.py") in out, out
    assert tool(project, "changed", "--base", "main", "--strict", script=INDEX)[0] == 1
    assert facts(project, "--base", "main")["facts"]["component_runs"] == []  # T18: the base has no edge
    assert facts(project)["facts"]["component_runs"] == [{"caller": "core.runners", "callee": "core.b"}]
    commit(project)
    code, out = tool(project, "changed", "--base", "main", script=INDEX)
    assert code == 0 and "new caller" not in out, "a load that was there at the base is not news"


def no_load_project(project):
    (project / "src/widget/sizes.py").write_text('"""Sizes."""\n\n\ndef humanize(n):\n    """Format n."""\n')
    (project / "src/widget/cli.py").write_text('"""Cli."""\nimport subprocess\nfrom widget import sizes\n\n'
                                               'subprocess.run(["git", "status"])\n')
    entries = (entry("core.package", "Hold the package", "src/widget/__init__.py"),
               entry("core.sizes", "Format a byte count", "src/widget/sizes.py"),
               entry("cli.run", "Run commands", "src/widget/cli.py"),
               "\n### subsystem.report\n- does: Print sizes\n- verbs: report\n- status: canonical\n"
               "- components: cli.run, core.sizes\n- flow: cli.run -> core.sizes\n")
    written = (project / "docs/components/COMPONENTS.md").read_text() + "".join(entries)
    catalog(project, *entries)
    commit(project)
    return written  # the catalog as a person wrote it, before any script added its lines


def test_a_project_with_no_load_gets_the_files_the_last_release_wrote(project):
    written = no_load_project(project)
    new = {name: facts(project, *args) for name, args in (("plain", ()), ("modules", ("--modules",)))}
    folder = project / "docs/components"

    def generated():
        return {path.relative_to(folder).as_posix(): path.read_bytes() for path in sorted(folder.rglob("*.md"))}

    by_this_script = generated()
    script = project / INDEX
    kept = script.read_text()
    script.write_text(old_script("components_index.py"))
    try:  # T12a: from the catalog as it was written, the old script writes the same four files, byte for byte
        (folder / "COMPONENTS.md").write_text(written)
        code, out = tool(project, "write", script=INDEX)
        assert code == 0, out
        by_the_last_release = generated()
        assert len(by_this_script) >= 3 and by_this_script == by_the_last_release
        assert "runs" not in by_this_script["COMPONENTS.md"].decode().replace("Run commands", "")
        old = {name: facts(project, *args) for name, args in (("plain", ()), ("modules", ("--modules",)))}
    finally:
        script.write_text(kept)
    expected = {"plain": ["component_runs"], "modules": ["component_runs", "module_runs", "module_stores_attribute"]}
    for name, added in expected.items():  # T12b
        document = new[name]
        for fact in added:
            assert document["facts"].pop(fact) == [] and document["types"]["facts"].pop(fact)["roles"]
        if name == "modules":
            assert document["types"]["values"].pop("attribute") == "String"
        assert document == old[name], f"facts ({name}): nothing but the declared types differs"


def test_the_last_release_reads_a_catalog_and_a_facts_document_this_one_wrote(project):
    (project / "src/widget/a.py").write_text('"""A."""\nimport runpy\nfrom pathlib import Path\n\n'
                                             'runpy.run_path(str(Path(__file__).with_name("b.py")))\n')
    (project / "src/widget/b.py").write_text('"""B."""\n')
    catalog(project, entry("core.package", "Hold the package", "src/widget/__init__.py"),
            entry("core.a", "Run b", "src/widget/a.py"), entry("core.b", "Be run", "src/widget/b.py"))
    rules = project / RULES
    kept = rules.read_text()
    rules.write_text(old_script("rules_check.py"))
    try:  # T15: the rule check of the last release reads the new document, with the type it does not know
        probe = ("import json, sys; from pathlib import Path; sys.path.insert(0, %r); import rules_check as rc; "
                 "doc = rc.read_facts(Path('.')); types = rc.vocabulary(Path('.')); "
                 "print(json.dumps([doc['facts']['component_runs'], sorted(types['facts'])]))" % str(rules.parent))
        done = run_index(project, "-c", probe, script="-I")
        assert done.returncode == 0, done.stderr
        rows, types = json.loads(done.stdout)
        assert rows == [{"caller": "core.a", "callee": "core.b"}] and {"component_runs", "module_runs"} <= set(types)
        if REAL_GND:
            (project / RULES_SETTINGS).write_text(json.dumps({"gnd_command": REAL_GND}))
            assert tool(project, "init", script=RULES)[0] == 0
            code, out = tool(project, "check", script=RULES)
            assert code == 0, out
    finally:
        rules.write_text(kept)
    script = project / INDEX
    kept = script.read_text()
    script.write_text(old_script("components_index.py"))
    try:  # T16: the index script of the last release keeps the two lines as lines someone wrote
        done = run_index(project, "--check")
        assert done.returncode == 1 and "Traceback" not in done.stderr, done.stdout + done.stderr
        assert done.stdout == "stale or missing: docs/components/graph.md\n", "it says stale, and of the graph page alone"
        path = project / "docs/components/COMPONENTS.md"
        path.write_text(path.read_text() + "\n### subsystem.pair\n- does: Pair\n- verbs: pair\n- status: canonical\n"
                                           "- components: core.a, core.b\n")
        done = run_index(project, "write")
        assert done.returncode == 0 and "Traceback" not in done.stderr, done.stderr
        text = path.read_text()
        assert "- part_of: subsystem.pair\n- runs: core.b\n" in text, "the old script leaves the line where it was"
    finally:
        script.write_text(kept)
    code, out = tool(project, "--check", script=INDEX)
    assert code == 1 and "stale or missing: docs/components/COMPONENTS.md" in out, "this script puts runs before part_of"
    assert tool(project, "write", script=INDEX)[0] == 0
    assert "- runs: core.b\n- part_of: subsystem.pair\n" in (project / "docs/components/COMPONENTS.md").read_text()


def test_a_rule_about_runs_can_be_tested_in_a_project_with_no_load(project):
    no_load_project(project)
    probe = ("import json, sys; from pathlib import Path; sys.path.insert(0, %r); import rules_check as rc; "
             "print(json.dumps(sorted(rc.vocabulary(Path('.'))['facts'])))" % str((project / RULES).parent))
    done = run_index(project, "-c", probe, script="-I")
    assert done.returncode == 0 and "component_runs" in json.loads(done.stdout), done.stderr  # T22
    if not REAL_GND:
        return
    (project / RULES_SETTINGS).write_text(json.dumps({"gnd_command": REAL_GND}))
    assert tool(project, "init", script=RULES)[0] == 0
    path = project / "docs/components/rules.json"
    rules = json.loads(path.read_text())
    rules["rules"] = [{"id": "core_runs_nothing", "level": "must", "type": "guarded", "remedy": "core runs nothing",
                       "antecedent": [{"fact_type": "component_runs", "bind": {"caller": "$a", "callee": "$b"}}],
                       "consequent": {"absence": {"fact_type": "component_in_area",
                                                  "bind": {"component": "$a", "area": "core"}}},
                       "examples": {"fails": {"component_runs": [{"caller": "core.a", "callee": "cli.b"}],
                                              "component_in_area": [{"component": "core.a", "area": "core"}]},
                                    "passes": {"component_runs": [{"caller": "cli.b", "callee": "core.a"}],
                                               "component_in_area": [{"component": "core.a", "area": "core"}]}}}]
    path.write_text(json.dumps(rules))
    code, out = tool(project, "test", script=RULES)
    assert code == 0 and "unknown fact type" not in out, out
    code, out = tool(project, "check", script=RULES)
    assert code == 0, out


# Review round phase-1-r1: one test per finding, each seen to fail against the code the round read.

LOADS_SPEC = importlib.util.spec_from_file_location("components_index_under_test",
                                                    ROOT / "skills/components/scripts/components_index.py")
READ_HEAD = "import runpy, subprocess, sys\nfrom pathlib import Path\nB = Path(__file__).with_name('b.py')\n"
AVAILABLE = {"proj/pkg/a.py", "proj/pkg/b.py", "proj/pkg/c.py", "proj/b.py", "b.py", "proj/pkg/sub/b.py"}


@pytest.fixture(scope="module")
def reader():
    module = importlib.util.module_from_spec(LOADS_SPEC)
    sys.modules[LOADS_SPEC.name] = module
    LOADS_SPEC.loader.exec_module(module)
    return module


def read(reader, body, head=READ_HEAD):
    """(the modules `proj/pkg/a.py` reaches with this source, sorted, and how many of its loads are unread)."""
    rows = reader.run_loads(reader.ast.parse(head + body))
    reached, unread = reader.resolve_loads(rows, "proj/pkg/a.py", AVAILABLE)
    return sorted(reached), len(unread)


def test_a_name_an_import_binds_is_read_in_the_scope_that_binds_it(reader):  # F1
    two = ("def one():\n    from pathlib import Path as action\n    action(B)\n\n\n"
           "def two():\n    from runpy import run_path as action\n    action(B)\n")
    rows = reader.run_loads(reader.ast.parse(READ_HEAD + two))
    assert [row[0] for row in rows] == [11], "the call in `one` builds a path and runs nothing"
    assert read(reader, "import runpy as r\nr = object()\nr.run_path(B)\n") == ([], 0), "r is no longer runpy"
    assert read(reader, "import sys\nimport sys\nsubprocess.run([sys.executable, B])\n") == (["proj/pkg/b.py"], 0)
    assert read(reader, "def go():\n    import runpy as r\n    r.run_path(B)\n") == (["proj/pkg/b.py"], 0)
    assert read(reader, "def go(runpy):\n    runpy.run_path(B)\n") == ([], 0)
    method = "class C:\n    B = 1\n\n    def go(self):\n        runpy.run_path(B)\n"  # F3, in part
    assert read(reader, method) == (["proj/pkg/b.py"], 0), "a method does not see the names of its class"
    assert read(reader, "class C:\n    B = 1\n    runpy.run_path(B)\n") == ([], 1)


def test_a_name_another_scope_can_rebind_is_not_followed(reader):  # F2
    C = "Path(__file__).with_name('c.py')"
    assert read(reader, f"def change():\n    global B\n    B = {C}\n\n\nchange()\nrunpy.run_path(B)\n") == ([], 1)
    assert read(reader, f"match {C}:\n    case B:\n        pass\nrunpy.run_path(B)\n") == ([], 1)
    assert read(reader, f"match [{C}]:\n    case [*B]:\n        pass\nrunpy.run_path(B)\n") == ([], 1)
    assert read(reader, f"match {{1: {C}}}:\n    case {{**B}}:\n        pass\nrunpy.run_path(B)\n") == ([], 1)
    assert read(reader, "def go():\n    B: str\n    runpy.run_path(B)\n") == ([], 1), "B is a local with no value"
    assert read(reader, f"def outer():\n    P = {C}\n\n    def change():\n        nonlocal P\n        P = B\n"
                        "    change()\n    runpy.run_path(P)\n") == ([], 1)


def test_a_keyword_that_changes_what_a_command_runs_makes_it_unread(reader):  # F4
    command = "[sys.executable, B]"
    assert read(reader, f"subprocess.run({command}, executable='/bin/echo')\n") == ([], 1)
    assert read(reader, f"subprocess.run({command}, shell=True)\n") == ([], 1)
    assert read(reader, f"subprocess.Popen(args={command}, shell=FLAG)\n") == ([], 1)
    assert read(reader, f"subprocess.run({command}, shell=False, check=True)\n") == (["proj/pkg/b.py"], 0)
    assert read(reader, f"def run(command):\n    subprocess.run(command, shell=True)\n\n\nrun({command})\n") == ([], 0)


def test_a_wrapper_is_one_that_leaves_the_command_alone_and_each_of_its_commands_is_read(reader):  # F5
    command, other = "[sys.executable, B]", "[sys.executable, Path(__file__).with_name('c.py')]"
    for change in ("command[:] = ['echo']", "command.append('x')", "command[1] = 'x'", "del command[1]",
                   "command += ['x']"):
        assert read(reader, f"def run(command):\n    {change}\n    subprocess.run(command)\n\n\nrun({command})\n") == (
            [], 0), change
    both = "def dispatch(a, b):\n    subprocess.run(a)\n    subprocess.run(b)\n\n\n"
    assert read(reader, both + f"dispatch({command}, {other})\n") == (["proj/pkg/b.py", "proj/pkg/c.py"], 0)
    assert read(reader, both + f"dispatch(b={command}, a={other})\n") == (["proj/pkg/b.py", "proj/pkg/c.py"], 0)
    assert read(reader, f"def run(*command):\n    subprocess.run(command)\n\n\nrun({command})\n") == ([], 0)
    assert read(reader, f"def run(command):\n    print(command)\n    subprocess.run(command)\n\n\nrun({command})\n") == (
        ["proj/pkg/b.py"], 0)


def test_a_parent_taken_after_two_dots_and_a_name_with_a_slash_are_not_guessed(reader):  # F6
    assert read(reader, "runpy.run_path((Path(__file__).parent / '..').parent / 'b.py')\n") == ([], 1)
    assert read(reader, "import os\nrunpy.run_path(os.path.join(os.path.dirname(Path(__file__).parent / '.'), 'b.py'))\n"
                ) == ([], 1)
    assert read(reader, "runpy.run_path(Path(__file__).with_name('sub/b.py'))\n") == ([], 1)
    assert read(reader, "runpy.run_path(Path(__file__).with_name('..'))\n") == ([], 1)
    assert read(reader, "runpy.run_path(Path(__file__).parent / '..' / 'b.py')\n") == (["proj/b.py"], 0)
    assert read(reader, "runpy.run_path(Path(__file__).parent / '../../b.py')\n") == (["b.py"], 0)


def test_source_of_any_depth_and_a_parent_of_any_number_are_read_without_a_traceback(reader):  # F7
    chain = "p0 = B\n" + "".join(f"p{n} = p{n - 1}\n" for n in range(1, 1101)) + "runpy.run_path(p1100)\n"
    assert read(reader, chain) == ([], 1), "a chain too long to follow is unread"
    assert read(reader, "p0 = B\np1 = p0\np2 = p1\nrunpy.run_path(p2)\n") == (["proj/pkg/b.py"], 0)
    assert read(reader, "runpy.run_path(Path(__file__).parents[1000000000000000000000000000000] / 'b.py')\n") == ([], 0)
    deep = "runpy.run_path(Path(__file__).parent" + " / 'x'" * 3000 + ")\n"
    try:  # Python 3.11's own parser refuses an expression this deep; the reader is asked only where it parses
        reader.ast.parse(READ_HEAD + deep)
    except RecursionError:
        deep = "runpy.run_path(Path(__file__).parent" + " / 'x'" * 150 + ")\n"
    assert read(reader, deep) in (([], 0), ([], 1))
    nested = "x = " + "[" * 150 + "runpy.run_path(B)" + "]" * 150 + "\n"
    assert read(reader, nested) == (["proj/pkg/b.py"], 0)


def test_a_file_at_another_commit_is_read_in_the_encoding_it_declares(reader):  # F10
    source = "# -*- coding: latin-1 -*-\n" + READ_HEAD + "runpy.run_path(Path(__file__).with_name('caf\u00e9.py'))\n"
    rows = reader.text_loads(reader.source_text(source.encode("latin-1")), "proj/pkg/a.py")
    assert rows == [[5, "runs", [["up", 1], ["down", "caf\u00e9.py"]]]]
    assert reader.source_text(b"x = '\xff'\n") == "x = '\ufffd'\n", "bytes in no declared encoding are still read"


def test_the_loads_of_a_pair_are_in_the_order_of_their_lines(reader, tmp_path):  # F13
    (tmp_path / "src/widget").mkdir(parents=True)
    owners = {"r.py": {"a"}, "z.py": {"b"}, "b.py": {"b"}}
    loads = {"r.py": {"z.py": [[2, "runs"]], "b.py": [[9, "runs"]]}}
    entries = [{"id": "a", "modules": "r.py"}, {"id": "b", "modules": "z.py, b.py"}]
    found = reader.run_graph(tmp_path, entries, files=(owners, {}, loads, {}))
    assert [row[2] for row in found[("a", "b")][0]] == [2, 9]


def test_many_bindings_of_one_name_cost_no_more_than_their_number(reader):  # F14
    import time

    def seconds(count):
        source = "import runpy as r\ndef go():\n" + "    r = 1\n" * count + "    r.run_path(B)\n" * count
        tree = reader.ast.parse(READ_HEAD + source)
        best = []
        for _ in range(3):
            start = time.perf_counter()
            assert reader.run_loads(tree) == []
            best.append(time.perf_counter() - start)
        return min(best)

    small, large = seconds(1000), seconds(8000)
    assert large < small * 24, f"8 times the source took {large / small:.1f} times as long"


def test_an_option_of_the_interpreter_is_read_for_what_it_does(reader):  # F17
    assert read(reader, "subprocess.run([sys.executable, '-Wd', B])\n") == (["proj/pkg/b.py"], 0)
    assert read(reader, "subprocess.run([sys.executable, '-Xdev', '-B', B])\n") == (["proj/pkg/b.py"], 0)
    assert read(reader, "subprocess.run([sys.executable, '-uB', B])\n") == ([], 1), "an option the script does not know"
    for none in ("'-c', 'pass'", "'-mjson.tool'", "'-m', 'json.tool'", "'-V'", "'--version'", "'-'"):
        assert read(reader, f"subprocess.run([sys.executable, {none}, B])\n") == ([], 0), none


def test_a_load_an_entry_newly_states_of_a_retired_component_warns(project):  # F9
    runners(project, 'runpy.run_path(SETTINGS["x"])', write=False)
    catalog(project, entry("core.package", "Hold the package", "src/widget/__init__.py"),
            entry("core.b", "Be run", "src/widget/b.py", status="deprecated"),
            entry("core.runners", "Run b", "src/widget/runners/"))
    commit(project)
    catalog(project, "- also_runs: core.b\n")
    code, out = tool(project, "changed", "--base", "main", script=INDEX)
    assert code == 0 and ("warn: new caller of core.b (deprecated): core.runners runs it: "
                          "stated in the entry (`also_runs`)") in out, out
    assert tool(project, "changed", "--base", "main", "--strict", script=INDEX)[0] == 1
    commit(project)
    assert "new caller" not in tool(project, "changed", "--base", "main", script=INDEX)[1]


def test_show_names_the_component_of_a_script_outside_the_package(counted):  # F11
    (counted / "tools/start.py").write_text('"""Start."""\nimport runpy\nfrom pathlib import Path\n\n'
                                            'runpy.run_path(str(Path(__file__).with_name("report.py")))\n')
    catalog(counted, entry("tools.report", "Print a size report", "tools/report.py"),
            entry("tools.start", "Start the report", "tools/start.py"))
    assert "  runs: tools/report.py (tools.report)" in tool(counted, "show", "tools.start", script=INDEX)[1]
    assert "  run by: tools/start.py (tools.start)" in tool(counted, "show", "tools.report", script=INDEX)[1]


def test_branch_registration_is_scoped_and_does_not_switch_the_checkout(project):
    setup_widget_roadmap(project)
    commit(project)
    branch = "topic/round,one"
    git_in(project, "branch", branch)
    path = project / ".planning/STATE.md"
    for args in (("--register", "missing"), ("--register", branch, "--phase", "2")):
        before = path.read_bytes()
        assert phase(project, "branch", *args)[0] == 1
        assert path.read_bytes() == before
    for _ in range(2):
        code, result = phase(project, "branch", "--register", branch, "--phase", "1")
        assert code == 0 and result["data"]["registered_branches"] == ["main", branch]
    assert subprocess.check_output(["git", "branch", "--show-current"], cwd=project, text=True).strip() == "main"
    state(project, current_phase='"02"')
    git_in(project, "branch", "topic/second")
    code, result = phase(project, "branch", "--register", "topic/second", "--phase", "2")
    assert code == 0 and result["data"]["registered_branches"] == ["main", "topic/second"]


def test_off_mode_matches_pre_milestone_phase_commands_with_a_side_branch(tmp_path):
    """The explicit adoption setting leaves the older checkout's status and transitions alone."""
    from test_ontology_admission import sync_fixture, verify_entry_fixture

    old = tmp_path / "released/scripts"
    old.mkdir(parents=True)
    source = "skills/phase/process-phase/scripts/"
    for name in ("phase_tool.py", "gates.json"):
        (old / name).write_bytes(subprocess.check_output(["git", "show", f"{OLD_TAG}:{source}{name}"], cwd=ROOT))
    repo = tmp_path / "legacy"
    phase_dir = repo / ".planning/phases/05-local"
    phase_dir.mkdir(parents=True)
    state_text = "---\ncurrent_phase: 05\nphase_status: verified\nbase_branch: main\nphase_branch: main\n---\n"
    (repo / ".planning/STATE.md").write_text(state_text)
    (repo / ".planning/ROADMAP.md").write_text("## Phase 5: Local\n- **Slug:** local\n- **Status:** verified\n")
    git_in(repo, "init", "-qb", "main")
    # Transitions need a verified index under any adoption setting. The released script ignores it.
    sync_fixture(repo, ("skills/components/scripts", "scripts"),
                 ("skills/workflow-routing", ".claude/skills/workflow-routing"))
    verify_entry_fixture(repo, repo / "scripts", target="05")
    commit(repo)
    git_in(repo, "switch", "-qc", "topic/uncounted")
    (phase_dir / "side.txt").write_text("one commit on the side branch\n")
    commit(repo)
    git_in(repo, "switch", "-q", "main")
    updated = tmp_path / "updated"
    shutil.copytree(repo, updated)
    current = ROOT / source / "phase_tool.py"
    for args in [("status",), ("advance", "--to", "gaps_found"), ("complete", "--phase", "05")]:
        outcomes = []
        for checkout, script in [(repo, old / "phase_tool.py"), (updated, current)]:
            state_file = checkout / ".planning/STATE.md"
            state_file.write_text(state_text)
            result = subprocess.run([sys.executable, script, "--root", checkout, "--format", "json", *args],
                                    cwd=checkout, capture_output=True)
            envelope = json.loads(result.stdout)
            if checkout == updated:
                data = envelope["data"]
                readiness = data.pop("readiness", None)
                if readiness is not None:
                    assert readiness["hook"]["state"] == "missing", envelope
                assert data.pop("hook_exception", None) is None, envelope
                if args == ("status",):
                    assert readiness is not None, envelope
                    # An external source script with default settings can read this project's policy.
                    assert data.pop("usage") == {
                        "policy": "optional",
                        "verification": "unverified",
                        "action": "continue_unmeasured",
                        "binding": "present" if os.environ.get("DVT_CURRENT_TURN") else "missing",
                    }
            outcomes.append((result.returncode, envelope, result.stderr, state_file.read_bytes(),
                             (checkout / ".planning/ROADMAP.md").read_bytes()))
        assert outcomes[0] == outcomes[1], args


def test_nested_phase_status_branch_and_testlocks(project):
    setup_widget_roadmap(project)
    ids = ["12", "12.5", "12.5.5", "12.5.5.1", "12.5.10"]
    blocks = [PHASE_BLOCK % (nn, "Trace", "trace", "not_started") for nn in ids]
    (project / ".planning/ROADMAP.md").write_text("# Roadmap\n" + "".join(blocks))
    state(project, current_phase='"12.5.5"', completed_phases='"12,12.5"')
    code, env = phase(project, "status")
    assert code == 0 and env["ok"], env
    assert env["data"]["current_phase"] == "12.5.5"
    assert env["data"]["next_step"] == "discuss"
    assert phase(project, "branch", "--set", "phase/12.5.5-trace")[0] == 0
    for nn in ids:
        path = project / "tests/acceptance" / ("p" + nn.replace(".", "_") + "_trace/test_trace.py")
        path.parent.mkdir(parents=True)
        path.write_text("def test_trace(): pass\n")
    for nn in ids:
        code, env = phase(project, "testlock", "--phase", nn, "--write")
        assert code == 0, env
        assert list(env["data"]["files"]) == ["tests/acceptance/p" + nn.replace(".", "_") + "_trace/test_trace.py"]
    _, roadmap = phase(project, "roadmap", "list")
    assert [p["id"] for p in roadmap["data"]["phases"]] == ids
    child = project / "tests/acceptance/p12_5_5_trace/test_trace.py"
    child.write_text("def test_trace(): assert False\n")
    assert phase(project, "check", "--testlock", "12.5.5")[0] == 1
    for nn in ["12", "12.5", "12.5.5.1", "12.5.10"]:
        assert phase(project, "check", "--testlock", nn)[0] == 0
    assert phase(project, "status", "--phase", "12.5.5.1.2")[1]["error"]["code"] == "BAD_PHASE"


def test_adopted_plan_checks_module_and_pinned_candidate(project):
    plan = planned(project)
    source = project / "src/widget/jobs.py"
    source.write_text('"""Stable candidates."""\n\ndef submit():\n    return 1\n')
    commit(project)
    state(project, phase_status="tests_approved")
    assert phase(project, "dedup-init", "01")[0] == 0
    assert phase(project, "check", "--plan", str(plan))[0] == 1
    row = dict(task="01-01-T1", target="src/widget/scan.py", candidate="src/widget/jobs.py",
               line=3, verdict="reuses")
    def check(** changes):
        plan.write_text(PLAN.replace("external:", "capability: " + json.dumps(dict(row, **changes)) + "\nexternal:"))
        return phase(project, "check", "--plan", str(plan))[0]
    source.write_text("raise AssertionError\n")
    assert check() == check(verdict="moves") == 0
    assert check(line=99) == check(candidate="src/widget/missing.py") == 1
    assert check(line=1) == check(candidate="../jobs.py") == check(task="other") == 1
    assert check(candidate=None, verdict="new because different inputs", search="submit") == 1  # line still present
    del row["line"]
    assert check(candidate=None, verdict="new because different inputs") == 1
    assert check(candidate=None, verdict="new because different inputs", search="submit") == 0
    assert check(candidate=None, verdict="moves", search="submit") == 1


def test_gap_plan_uses_immutable_plan_specific_base(project):
    plan = planned(project)
    commit(project)
    def head():
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=project, text=True).strip()
    old = head()
    state(project, phase_status="gaps_found")
    assert phase(project, "dedup-init", "01", "--approved-rev", old)[0] == 0
    assert phase(project, "check", "--plan", str(plan))[0] == 0
    (project / "src/widget/jobs.py").write_text("def retry():\n    return True\n")
    commit(project)
    new = head()
    row = dict(task="01-01-T1", target="src/widget/scan.py", candidate="src/widget/jobs.py", line=1, verdict="reuses")
    plan.write_text(PLAN.replace("external:", "capability: " + json.dumps(row) + "\nexternal:"))
    assert phase(project, "check", "--plan", str(plan))[0] == 1
    def register(rev):
        return phase(project, "dedup-init", "01", "--gap-plan", "01-01", "--base", rev)[0]
    assert register(new) == register(new) == 0
    assert register(old) == 1
    assert phase(project, "check", "--plan", str(plan))[0] == 0
    plan.write_text(plan.read_text() + "\n")
    assert phase(project, "check", "--plan", str(plan))[0] == 1
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as pool:
        exits = list(pool.map(register, [old, new]))
    assert sorted(exits) == [0, 1]
    assert register([old, new][exits.index(0)]) == 0



def classic_objectives(project, plan, path, *, review=False):
    """Bind the scanner outcome once, in the plan that owns its implementation."""
    assert REAL_GND, "put the pinned GND on PATH or set GND_COMMAND"
    settings = project / RULES_SETTINGS
    if not settings.parent.is_dir():
        settings = project / ".devtools/rules_check.settings.json"
    settings.write_text(json.dumps({"gnd_command": REAL_GND}))
    nn = plan.name.split("-")[0]
    phase_id = "phase-" + nn.lstrip("0")
    declaration = fixture_objectives(("list", phase_id, "List every file in the scanned folder"))
    with plan.with_name(f"{nn}-CONTEXT.md").open("a") as context:
        context.write("\n" + declaration + "\n")
    entry_name = Path(path).stem if Path(path).stem in ("scan", "reader") else "run"
    proof = fixture_proof("list", phase_id, path, "REQ-CORE-001", "pytest tests/unit -q", entry_name)
    with plan.open("a") as draft:
        draft.write("\n" + proof + "\n")
        if review:
            from test_review_tool import plan_selection
            draft.write(plan_selection("codex", decision="owner selected", rounds=[1]))
    if not review:
        confirm_classic_source(plan, initial=True)


def commit_classic_results(root, folder, nn):
    commit(root)  # The verified state belongs to the tested revision.
    head = git_in(root, "rev-parse", "HEAD")
    context = (folder / f"{nn}-CONTEXT.md").read_text()
    source, = (line for line in context.splitlines() if line.startswith("dvt-objectives "))
    proof = fixture_result_proof(folder / f"{nn}-01-PLAN.md")
    fixture_effect_result(root, folder / f"{nn}-EVIDENCE", head, hashlib.sha256(source.encode()).hexdigest(), proof)
    commit(root)


def confirm_classic_source(plan, *, initial=False):
    nn = plan.name.split("-")[0]
    context = plan.with_name(f"{nn}-CONTEXT.md").read_text()
    declaration, = (line for line in context.splitlines() if line.startswith("dvt-objectives "))
    phase_id = "phase-" + nn.lstrip("0")
    source = hashlib.sha256(declaration.encode()).hexdigest()
    if initial:
        with (plan.parents[2] / "DECISIONS.md").open("a") as register:
            register.write(f"| DEC-098 | 2026-01-01 | objective-source {phase_id} {source} "
                           "| Confirmed the scanner request | owner approved |\n")
    decision = dict(phase=phase_id, scope="objective-source", decision="owner approved",
                    objectives_sha256=source, dec="DEC-098",
                    plans_sha256=plan_set_digest(*plan.parent.glob(f"{nn}-*-PLAN.md")))
    with plan.with_name(f"{nn}-DISCUSSION-LOG.md").open("a") as log:
        log.write("\ndvt-decision " + json.dumps(decision) + "\n")


def review_classic_migration(project, folder):
    """Render the committed legacy plan set through the public plan review fixture."""
    from types import SimpleNamespace
    from test_review_tool import fixture_round

    installed = SimpleNamespace(root=project, plugin=ROOT / "plugins/dvtp",
                                env=dict(os.environ, DVT_PYTHON=sys.executable))
    fixture_round(installed, folder / "01-EVIDENCE/reviews/plan-r1",
                  files=sorted(folder.glob("01-*-PLAN.md")), subject="plan")
    commit(project)


def test_direct_plan_gate_publishes_receipt_and_refuses_missing_contract(project):
    plan = planned(project)
    classic_objectives(project, plan, "src/widget/scan.py")
    commit(project)
    state(project, phase_status="tests_approved")
    args = ("advance", "--to", "plan_approved", "--override", "DEC-001")
    code, env = phase(project, *args)
    assert code == 1 and "dedup: run dedup-init 01 before plan approval" in env["data"]["hard"], env
    assert phase(project, "dedup-init", "01")[0] == 0
    code, env = phase(project, *args)
    assert code == 1 and any("missing capability evidence" in p for p in env["data"]["hard"]), env
    row = dict(task="01-01-T1", target="src/widget/scan.py", candidate=None,
               verdict="new because no scanner exists", search="scan")
    plan.write_text(plan.read_text().replace("external:", "capability: " + json.dumps(row) + "\nexternal:"))
    confirm_classic_source(plan)
    commit(project)
    settings = project / ".claude/skills/process-phase/scripts/phase_tool.settings.json"
    settings.write_text(json.dumps(dict(json.loads(settings.read_text()), gated_from="plan_approved")))
    folder = plan.parent
    for name in ("01-CONTEXT.md", "01-EVIDENCE/red.txt"):
        path = folder / name
        path.parent.mkdir(exist_ok=True)
        path.touch()
    code, env = phase(project, "testlock", "--phase", "01", "--write")
    if code:
        tests = project / "tests/acceptance/p01_scan"
        tests.mkdir(parents=True, exist_ok=True)
        (tests / "test_scan.py").write_text("def test_lists_files(): pass\n")
        assert phase(project, "testlock", "--phase", "01", "--write")[0] == 0
    code, env = phase(project, "advance", "--to", "plan_approved")
    assert code == 0, env
    receipt, = (folder / "01-EVIDENCE/dedup/accepted/01-01").glob("*.json")
    assert json.loads(receipt.read_bytes())["rows"][0]["search"] == "scan"
    accepted_bytes = receipt.read_bytes()
    commit(project)  # Retain the approval that published the plan set and objective binding.
    state(project, phase_status="tests_approved")
    confirm_classic_source(plan)
    commit(project)
    assert phase(project, "advance", "--to", "plan_approved")[0] == 0  # resume after publication
    assert receipt.read_bytes() == accepted_bytes
    commit(project)
    # Export the accepted evidence into fresh Git history, as after archiving a phase.
    archive = project.parent / "archived"
    shutil.copytree(project, archive, ignore=shutil.ignore_patterns(".git"))
    subprocess.run(["git", "init", "-qb", "main"], cwd=archive, check=True)
    state(archive, phase_status="complete", completed_phases='"01"')
    commit(archive)
    archived_plan = archive / plan.relative_to(project)
    assert phase(archive, "check", "--plan", str(archived_plan))[0] == 0
    archived_plan.write_text(archived_plan.read_text() + "\n")
    assert phase(archive, "check", "--plan", str(archived_plan))[0] == 1
    receipt.unlink()
    assert phase(project, "check", "--plan", str(plan))[0] == 1


def test_deferred_producer_requires_declared_output_in_earlier_dependency(project):
    first = planned(project)
    first.write_text(PLAN.replace("- **type:**", '- **adds:** [{"target":"src/widget/scan.py","symbol":"scan"}]\n- **type:**'))
    second = first.with_name("01-02-PLAN.md")
    commit(project)
    state(project, phase_status="tests_approved")
    assert phase(project, "dedup-init", "01")[0] == 0
    row = dict(task="01-02-T1", target="src/widget/scan.py", candidate=dict(plan="01-01", task="01-01-T1",
               target="src/widget/scan.py", symbol="scan"), verdict="reuses")
    def check(wave=2, deps="[01-01]", **changes):
        second.write_text(PLAN.replace("01-01", "01-02").replace("wave: 1", f"wave: {wave}")
                          .replace("depends_on: []", "depends_on: " + deps)
                          .replace("external:", "capability: " + json.dumps(dict(row, **changes)) + "\nexternal:"))
        return phase(project, "check", "--plan", str(second))[0]
    assert check() == 0
    assert check(1) == check(deps="[]") == check(candidate=dict(row["candidate"], symbol="missing")) == 1
    first.write_text(first.read_text().replace("depends_on: []", "depends_on: [01-02]"))
    assert check() == 1


def test_normal_adoption_pins_head_and_refuses_conflicting_contract(project):
    plan = planned(project)
    settings = project / ".claude/skills/process-phase/scripts/phase_tool.settings.json"
    settings.write_text(json.dumps(dict(json.loads(settings.read_text()), gated_from="plan_approved")))
    context = plan.parent / "01-CONTEXT.md"
    context.write_text(context.read_text().replace("evidence_gate: required", "evidence_gate: optional"))
    state(project, phase_status="context_approved")
    assert phase(project, "advance", "--to", "tests_approved")[0] == 1
    commit(project)
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=project, text=True).strip()
    assert phase(project, "advance", "--to", "tests_approved")[0] == 0
    marker = plan.parent / "01-DEDUP-CONTRACT.json"
    assert json.loads(marker.read_bytes())["base_commit"] == rev
    assert phase(project, "dedup-init", "01")[0] == 0
    marker.write_text("{}\n")
    assert phase(project, "dedup-init", "01")[0] == 1
    assert marker.read_text() == "{}\n"


def test_function_rows_and_generated_plugin_share_synced_contract(project):
    plan = planned(project)
    (project / "src/widget/scan.py").write_text("def walk():\n    pass\n")
    commit(project)
    state(project, phase_status="tests_approved")
    assert phase(project, "dedup-init", "01")[0] == 0
    (project / ".devtools").mkdir(exist_ok=True)
    shutil.copy(project / "scripts/components_index.settings.json", project / ".devtools/components_index.settings.json")
    plugin = str(ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py")
    def codes():
        return (phase(project, "check", "--plan", str(plan))[0],
                tool(project, "check", "--plan", str(plan), script=plugin)[0])
    plan.write_text(PLAN.replace("- **type:**", '- **adds:** [{"target":"src/widget/scan.py","symbol":"schedule"}]\n- **type:**'))
    assert codes() == (1, 1)
    plan.write_text(plan.read_text().replace("external:", 'capability: {"task":"01-01-T1","target":"src/widget/scan.py",'
                    '"symbol":"schedule","candidate":"src/widget/scan.py","line":1,"verdict":"new because walk only traverses"}\nexternal:'))
    assert codes() == (0, 0)
    plan.write_text(plan.read_text().replace("new because walk only traverses", "new because "))
    assert codes() == (1, 1)


@pytest.mark.parametrize("adopt", [False, True])
def test_empty_gap_inventory_respects_legacy_dec_only(project, adopt):
    plan = planned(project)
    commit(project)
    if adopt:
        state(project, phase_status="tests_approved")
        assert phase(project, "dedup-init", "01")[0] == 0
    state(project, phase_status="gaps_found")
    plan.unlink()
    (project / ".planning/DECISIONS.md").write_text("| DEC-001 | Owner accepted fixture waiver |\n")
    args = ("advance", "--to", "plan_approved")
    assert phase(project, *args)[0] == 1
    code, env = phase(project, *args, "--override", "DEC-001")
    expected = "no plans in adopted phase" if adopt else "dvt-objectives"
    assert code == 1 and any(expected in p for p in env["data"]["hard"]), env
    # Only the historical writer could waive an empty, unadopted inventory.
    with pre_mvp_writer(project / ".claude/skills/process-phase"):
        assert phase(project, *args)[0] == 1
        code, env = phase(project, *args, "--override", "DEC-001")
    assert code == int(adopt), env
    if adopt:
        assert "dedup: no plans in adopted phase" in env["data"]["hard"], env
    else:
        commit(project)
        code, env = phase(project, "status")
        assert code == 0 and env["data"]["phase_status"] == "plan_approved", env


def test_committed_removal_cannot_readopt_phase_as_legacy(project):
    plan = planned(project)
    commit(project)
    state(project, phase_status="tests_approved")
    assert phase(project, "dedup-init", "01")[0] == 0
    commit(project)
    marker = plan.parent / "01-DEDUP-CONTRACT.json"
    marker.unlink()
    commit(project)
    state(project, phase_status="gaps_found")
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=project, text=True).strip()
    assert phase(project, "dedup-init", "01", "--approved-rev", rev)[0] == 1
    assert not marker.exists()
    state(project, current_phase='"02"', completed_phases='"01"')
    assert phase(project, "check", "--plan", str(plan))[0] == 1


@pytest.mark.parametrize("slug", ["01-scän", "01-sca\u0308n"])
def test_legacy_unicode_phase_retains_transition_and_explicit_check_behavior(project, slug):
    path = planned(project)
    # Keep the review inventory in the filesystem spelling on Darwin.
    git_in(project, "config", "--local", "core.precomposeunicode", "false")
    dst = path.parent.with_name(slug)
    path.parent.rename(dst)
    plan = dst / path.name
    plan.write_text(PLAN.replace("external: none checked\n", ""))
    classic_objectives(project, plan, "src/widget/scan.py", review=True)
    commit(project)
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=project, text=True).strip()
    state(project, phase_status="gaps_found")
    for bad in ("00" * 20, "HEAD"):
        assert phase(project, "dedup-init", "01", "--approved-rev", bad)[0] == 1
    assert phase(project, "dedup-init", "01", "--approved-rev", rev)[0] == 0
    assert phase(project, "check", "--plan", str(plan))[0] == 1
    (project / ".planning/DECISIONS.md").write_text("| DEC-001 | Fixture waiver |\n")
    commit(project)
    # Match Planning.phase_dir even when the filesystem normalizes the slug.
    folder, = (d for d in dst.parent.glob("01-*") if d.is_dir())
    review_classic_migration(project, folder)
    code, env = phase(project, "advance", "--to", "plan_approved", "--override", "DEC-001")
    assert code == 0, env


def test_pinned_excerpt_and_required_search_receipt(project):
    plan = planned(project)
    (project / "src/widget/job.py").write_bytes(b"# coding: latin-1\n# caf\xe9\x0c\ndef submit():\n    pass\n")
    index_widget(project)
    commit(project)
    state(project, phase_status="tests_approved")
    assert phase(project, "dedup-init", "01")[0] == 0
    row = dict(task="01-01-T1", target="src/widget/scan.py", candidate="src/widget/job.py", line=3, verdict="reuses")
    plan.write_text(PLAN.replace("external:", "capability: " + json.dumps(row) + "\nexternal:"))
    (project / ".planning/DECISIONS.md").write_text("| DEC-001 | Fixture waiver |\n")
    classic_objectives(project, plan, "src/widget/scan.py")
    commit(project)
    assert phase(project, "advance", "--to", "plan_approved", "--override", "DEC-001")[0] == 0
    receipt, = (plan.parent / "01-EVIDENCE/dedup/accepted/01-01").glob("*.json")
    assert json.loads(receipt.read_bytes())["rows"][0]["excerpt"] == "def submit():"
    cfg = project / "scripts/components_index.settings.json"
    cfg.write_text(json.dumps(dict(json.loads(cfg.read_text()), require_search=True)))
    plan.write_text(plan.read_text().replace('"scan walk list files" (scripts/components_index.py search)', "missing"))
    code, env = phase(project, "check", "--plan", str(plan))
    assert code == 1 and any("missing search receipt" in m for m in messages(env))


def test_out_of_order_phase_pins_its_own_base(project):
    planned(project)
    with pre_mvp_writer(project / ".claude/skills/process-phase"):
        assert phase(project, "init", "--phase", "3")[0] == 0
    state(project, current_phase='"03"', completed_phases='"01"', phase_status="context_approved")
    (project / ".planning/DECISIONS.md").write_text("| DEC-001 | Fixture waiver |\n")
    commit(project)
    code, env = phase(project, "advance", "--to", "tests_approved", "--override", "DEC-001")
    assert code == 0, env
    marker, = project.glob(".planning/phases/03-*/03-DEDUP-CONTRACT.json")
    assert json.loads(marker.read_bytes())["phase"] == "03"
    assert not list(project.glob(".planning/phases/01-*/*DEDUP-CONTRACT.json"))


def test_audit_accepts_the_packet_file_hash_the_brief_names(project):
    """#125: the brief asks the reviewer to verify the packet file's SHA-256."""
    planned(project)
    (project/"src/widget/submit.py").write_text("def submit():\n    pass\n")
    commit(project)
    def head():
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=project, text=True).strip()
    base = head()
    (project/"src/widget/scan.py").write_text("def schedule():\n    pass\n")
    commit(project)
    code, env = phase(project, "dedup-audit", "01-01", "--base", base, "--candidate", head(), "--driver", "codex")
    assert code == 0, env
    data = env["data"]
    import hashlib
    review = project / data["folder"] / "review"
    file_hash = hashlib.sha256((project / data["folder"] / "packet.json").read_bytes()).hexdigest()
    assert file_hash != data["packet_sha256"] and file_hash in (review/"BRIEF.md").read_text()
    rows = [dict(id=r["id"], verdict="ok", counterpart=None, search="submit queue", reason="reviewed scope")
            for r in data["inventory"]]
    def submit(packet):
        raw = ("```json\n" + json.dumps({"packet_sha256": packet, "rows": rows}) + "\n```\n").encode()
        (review/"review.md").write_bytes(raw)
        (review/"run.json").write_text(json.dumps(dict(state="done", exit=0, reviewer="claude",
            brief_sha256=hashlib.sha256((review/"BRIEF.md").read_bytes()).hexdigest(),
            review_sha256=hashlib.sha256(raw).hexdigest())))
        return phase(project, "check", "--dedup", "01-01")[0]
    assert submit(data["packet_sha256"]) == 0
    assert submit(file_hash) == 0
    assert submit("0" * 64) == 1
    packet_file = project / data["folder"] / "packet.json"
    packet_file.write_bytes(packet_file.read_bytes() + b"\n")
    assert submit(file_hash) == 1
    assert "packet file differs from its published form" in json.dumps(phase(project, "check", "--dedup", "01-01")[1])


def test_audit_requires_rows_and_summary_for_parallel_path(project):
    plan = planned(project)
    (project/"src/widget/submit.py").write_text("def submit():\n    pass\n")
    commit(project)
    def head():
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=project, text=True).strip()
    base = head()
    (project/"src/widget/scan.py").write_text("def schedule():\n    pass\n")
    (project/"web").mkdir()
    (project/"web/route.ts").write_text("export const schedule = () => true;\n")
    commit(project)
    code, env = phase(project, "dedup-audit", "01-01", "--base", base, "--candidate", head(), "--driver", "codex")
    assert code == 0, env
    data = env["data"]
    brief = (project / data["folder"] / "review/BRIEF.md").read_text()
    assert "Do not read planning records" in brief and "VERDICT:" not in brief
    assert subprocess.run([*data["run"], "--dry-run"], cwd=project, capture_output=True).returncode == 0
    assert {r["symbol"] for r in data["inventory"]} == {"<file>", "<module>", "schedule"}
    assert phase(project, "check", "--dedup", "01-01")[0] == 1
    import hashlib
    review = project / data["folder"] / "review"
    packet_bytes = (review.parent / "packet.json").read_bytes()
    packet_id = json.loads(packet_bytes)["packet_sha256"]
    file_hash = hashlib.sha256(packet_bytes).hexdigest()
    assert file_hash != packet_id
    assert f"Verify its SHA-256 is `{file_hash}`" in brief
    assert "Copy the top-level `packet_sha256` value from the verified packet into the response" in brief

    def submit(rows, author="claude", packet=None):
        answer = {"packet_sha256": packet or data["packet_sha256"], "rows": rows}
        raw = ("```json\n" + json.dumps(answer) + "\n```\n").encode()
        (review/"review.md").write_bytes(raw)
        (review/"run.json").write_text(json.dumps(dict(state="done", exit=0, reviewer=author,
            brief_sha256=hashlib.sha256((review/"BRIEF.md").read_bytes()).hexdigest(),
            review_sha256=hashlib.sha256(raw).hexdigest())))
    def result():
        return phase(project, "check", "--dedup", "01-01")[0]
    rows = [dict(id=r["id"], verdict="ok", counterpart=None, search="submit queue", reason="reviewed scope") for r in data["inventory"]]
    file_row = next(rows[i] for i,r in enumerate(data["inventory"]) if r["symbol"] == "<file>")
    function = next(rows[i] for i,r in enumerate(data["inventory"]) if r["symbol"] == "schedule")
    submit(rows)
    assert result() == 1
    file_row["definitions"] = [dict(symbol="schedule", line=1, verdict="parallel path",
                               counterpart=dict(path="src/widget/submit.py",line=1),reason="same queue submission")]
    function.update(verdict="duplicate",counterpart=dict(path="src/widget/submit.py",line=1))
    submit(rows)
    assert result() == 1
    summary = plan.with_name("01-01-SUMMARY.md")
    prefix = "dedup-retain: " + data["packet_sha256"] + "/"
    summary.write_text(prefix + function["id"] + " Compatibility entry until migration completes\n")
    assert result() == 1
    summary.write_text(summary.read_text() + prefix + file_row["id"] + ".1 Existing TypeScript consumers\n")
    submit(rows, packet=packet_id)
    assert result() == 0
    submit(rows, packet=file_hash)
    assert result() == 0
    submit(rows, packet="0" * 64)
    code, env = phase(project, "check", "--dedup", "01-01")
    assert code == 1 and "review is for a different packet" in messages(env)
    submit(rows[:-1])
    assert result() == 1
    submit(rows, author="codex")
    assert result() == 1
    submit(rows, packet="old")
    assert result() == 1
    submit(rows)
    (review/"review.md").write_text((review/"review.md").read_text() + "edited")
    assert result() == 1
    # A completed round from before the hash clarification still binds its original brief.
    brief_path = review / "brief.json"
    metadata = json.loads(brief_path.read_text())
    question = metadata["question"]
    metadata["question"] = question.split("\nCopy the top-level", 1)[0]
    brief_path.write_text(json.dumps(metadata))
    (review / "BRIEF.md").write_text(brief.replace(question, metadata["question"]))
    submit(rows, packet=packet_id)
    assert result() == 0
    (project/"docs/components/COMPONENTS.md").write_text("changed index\n")
    assert result() == 1


def test_zero_added_definitions_needs_no_model(project):
    planned(project)
    module = project/"src/widget/jobs.py"
    module.write_text("def submit():\n    return 1\n")
    commit(project)
    def rev():
        return subprocess.check_output(["git","rev-parse","HEAD"],cwd=project,text=True).strip()
    base = rev()
    module.write_text("def submit():\n    return 2\n")
    commit(project)
    code, env = phase(project,"dedup-audit","01-01","--base",base,"--candidate",rev(),"--driver","codex")
    assert code == 0 and env["data"]["run"] == [] and env["data"]["inventory"] == []
    assert phase(project,"check","--dedup","01-01","--base",base,"--candidate",rev())[0] == 0
    assert phase(project,"check","--dedup","01-01","--candidate",base)[0] == 1
    commit(project)  # publishing evidence must not invalidate its own audit
    assert phase(project,"check","--dedup","01-01")[0] == 0
    module.write_text(module.read_text() + "\ndef dispatch(): pass\n")
    commit(project)
    assert phase(project,"check","--dedup","01-01")[0] == 1


def test_repaired_audit_preserves_old_round_and_counts_new_same_name(project):
    planned(project)
    mod = project/"src/widget/jobs.py"
    mod.write_text("class First:\n    def submit(self): pass\n")
    commit(project)
    def head():
        return subprocess.check_output(["git","rev-parse","HEAD"],cwd=project,text=True).strip()
    base = head()
    mod.write_text(mod.read_text() + "class Second:\n    def submit(self): pass\n")
    commit(project)
    def prepare(n):
        return phase(project,"dedup-audit","01-01","--base",base,"--candidate",head(),"--driver","codex","--round",str(n))
    code, env = prepare(1)
    assert code == 0, env
    assert {r["symbol"] for r in env["data"]["inventory"]} == {"Second","Second.submit"}
    first = project/env["data"]["folder"]/"packet.json"
    original = first.read_bytes()
    mod.unlink()
    commit(project)
    code, env = prepare(2)
    assert code == 0 and not env["data"]["run"] and not env["data"]["inventory"], env
    assert phase(project,"check","--dedup","01-01")[0] == 0
    assert first.read_bytes() == original


def admitted_project(project, parallel=False):
    first = planned(project)
    module = project/"src/widget/jobs.py"
    module.write_text("def run():\n    return 1\n")
    template = PLAN.replace("src/widget/scan.py","src/widget/jobs.py")
    first.write_text(template)
    second = first.with_name("01-02-PLAN.md")
    second.write_text(template.replace("01-01","01-02").replace("wave: 1", "wave: 1" if parallel else "wave: 2"))
    if parallel:
        (project/"src/widget/other.py").write_text("def first(): pass\n")
        second.write_text(second.read_text().replace("src/widget/jobs.py","src/widget/other.py"))
    index_widget(project)
    commit(project)
    state(project,phase_status="tests_approved")
    (project/".planning/DECISIONS.md").write_text("| DEC-001 | Fixture waiver |\n")
    classic_objectives(project, first, "src/widget/jobs.py")
    commit(project)
    assert phase(project,"dedup-init","01")[0] == 0
    code, env = phase(project,"advance","--to","plan_approved","--override","DEC-001")
    assert code == 0, env
    commit(project)
    return first, module


def test_approved_phase_can_register_added_plan_and_finish(project):
    first = planned(project)
    module = project / "src/widget/jobs.py"
    module.write_text("def run(): return 1\n")
    first.write_text(PLAN.replace("src/widget/scan.py", "src/widget/jobs.py"))
    decisions = project / ".planning/DECISIONS.md"
    decisions.write_text("| DEC-001 | Fixture waiver |\n")
    classic_objectives(project, first, "src/widget/jobs.py")
    index_widget(project)
    commit(project)
    state(project, phase_status="tests_approved")
    assert phase(project, "dedup-init", "01")[0] == 0
    approve = ("advance", "--to", "plan_approved", "--override", "DEC-001")
    implement = ("advance", "--to", "implemented", "--override", "DEC-001")
    assert phase(project, *approve)[0] == 0
    commit(project)

    def head():
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=project, text=True).strip()

    def accept_wave(number, plan):
        base = head()
        code, env = phase(project, "wave-start", "01", number)
        assert code == 0, env
        assert phase(project, "dedup-audit", plan, "--base", base, "--candidate", base, "--driver", "codex")[0] == 0
        code, env = phase(project, "wave-accept", "01", number, "--candidate", base)
        assert code == 0, env

    accept_wave("1", "01-01")
    base = head()
    contract = first.with_name("01-DEDUP-CONTRACT.json")
    original_contract = contract.read_bytes()
    state_path = project / ".planning/STATE.md"
    original_state = state_path.read_bytes()
    second = first.with_name("01-02-PLAN.md")
    second.write_text(PLAN.replace("src/widget/scan.py", "src/widget/jobs.py")
                      .replace("01-01", "01-02").replace("wave: 1", "wave: 2"))
    code, env = phase(project, *implement)
    assert code == 1 and any("approved plan inventory changed" in p for p in env["data"]["hard"]), env
    code, env = phase(project, "advance", "--to", "gaps_found")
    assert code == 0, env
    commit(project)
    confirm_classic_source(first)
    commit(project)
    code, env = phase(project, *approve)
    assert code == 1 and any("register changed plan" in p for p in env["data"]["hard"]), env
    assert phase(project, "wave-start", "01", "2")[0] == 1
    assert phase(project, "dedup-init", "01", "--gap-plan", "01-02", "--base", base)[0] == 0
    code, env = phase(project, *approve)
    assert code == 0, env
    assert contract.read_bytes() == original_contract
    manifests = first.parent / "01-EVIDENCE/dedup/plan-sets"
    assert len(list(manifests.glob("*.json"))) == 2
    assert state_path.read_bytes() != original_state
    commit(project)
    assert phase(project, *implement)[0] == 1
    original_source = module.read_text()
    module.write_text("def run(): return 2\n")
    prove_index(project)
    commit(project)
    code, env = phase(project, "wave-start", "01", "2")
    assert code == 1 and "phase branch moved after reviewed integration" in env["error"]["message"], env
    module.write_text(original_source)
    prove_index(project)
    commit(project)
    accept_wave("2", "01-02")
    code, env = phase(project, *implement)
    assert code == 0, env
    code, env = phase(project, "advance", "--to", "gaps_found")
    assert code == 1 and "missing artifact: 01-VERIFICATION.md" in env["data"]["problems"], env


LEGACY_REUSE = r"""import importlib.util, re, sys
sys.argv[0] = {script!r}
spec = importlib.util.spec_from_file_location("phase_tool_legacy", sys.argv[0])
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)


def plan_reuse_fields(text, *args, **kwargs):
    # The ## Reuse reader before PR #133: fenced lines counted as declarations.
    reuse = re.search(r"^## Reuse[ \t]*\n(.*?)(?=^#{{1,2}} |\Z)", text, re.M | re.S)
    body = reuse[1] if reuse else ""
    fields = {{}}
    for key, value in re.findall(r"^[ \t]*(?:- )?(searched|external|reuse|new_component):[ \t]*([^\n]+)$",
                                 body, re.M | re.I):
        if value.strip():
            fields.setdefault(key.lower(), []).append(value.strip())
    return fields


module.plan_reuse_fields = plan_reuse_fields
sys.exit(module.main())
"""


def test_plan_approved_before_fenced_reuse_parsing_still_replays(project):
    """PR #133 r2 F7: a plan approved when fenced searched: lines still counted keeps its evidence."""
    first = planned(project)
    catalog = project / "docs/components"
    sync_index_fixture_settings(project, "docs/components", require_search=True)
    script = project / ".claude/skills/process-phase/scripts/phase_tool.py"
    legacy = project.parent / "legacy_phase_tool.py"
    legacy.write_text(LEGACY_REUSE.format(script=str(script)))

    def search(query):
        result = run_index(project, "search", "--record", query)
        assert result.returncode == 0, result.stderr
        return catalog / "receipts" / (result.stdout.split("receipt: ")[-1].strip() + ".json")

    def run(*args, old=False):
        code, out = tool(project, "--format", "json", *args, script=str(legacy if old else script))
        return code, json.loads(out)

    decisions = project / ".planning/DECISIONS.md"
    decisions.write_text("| DEC-001 | Fixture waiver |\n")
    (project / "src/widget/jobs.py").write_text("def run(): return 1\n")
    index_widget(project)
    report = first.with_name("01-VERIFICATION.md")
    commit(project)
    active, example = search("jobs"), search("example only")
    first.write_text(PLAN.replace("src/widget/scan.py", "src/widget/jobs.py")
                     .replace('"scan walk list files" (scripts/components_index.py search)', active.stem)
                     .replace("external:", "```\nsearched: " + example.stem + "\n```\nexternal:"))
    classic_objectives(project, first, "src/widget/jobs.py")
    commit(project)
    state(project, phase_status="tests_approved")
    assert run("dedup-init", "01", old=True)[0] == 0
    approve = ("advance", "--to", "plan_approved", "--override", "DEC-001")
    code, env = run(*approve, old=True)
    assert code == 0, env
    commit(project)
    accepted = json.loads(next((first.parent / "01-EVIDENCE/dedup/accepted/01-01").glob("*.json")).read_text())
    assert sorted(accepted["searches"]) == sorted([active.stem, example.stem]), accepted
    base = git_in(project, "rev-parse", "HEAD")
    assert run("wave-start", "01", "1")[0] == 0
    assert run("dedup-audit", "01-01", "--base", base, "--candidate", base, "--driver", "codex")[0] == 0
    assert run("wave-accept", "01", "1", "--candidate", base)[0] == 0
    assert run("advance", "--to", "implemented", "--override", "DEC-001")[0] == 0
    report.write_text("Verification found a missing case in jobs.\n")
    commit(project)
    assert run("advance", "--to", "gaps_found")[0] == 0
    commit(project)
    gap = search("missing case")
    second = first.with_name("01-02-PLAN.md")
    second.write_text(PLAN.replace("01-01", "01-02").replace("wave: 1", "wave: 2")
                      .replace("src/widget/scan.py", "src/widget/jobs.py")
                      .replace('"scan walk list files" (scripts/components_index.py search)', gap.stem))
    with decisions.open("a") as register:
        register.write("| DEC-002 | Approve the gap plan |\n")
    confirm_classic_source(first)
    commit(project)
    assert run("dedup-init", "01", "--gap-plan", "01-02", "--base", base)[0] == 0
    code, env = run(*approve)
    assert code == 0, env


@pytest.mark.parametrize(("docs_dir", "receipt_case"), [
    pytest.param("docs/components", "new", id="docs/components"),
    pytest.param("custom/catalog", "new", id="custom-catalog"),
    pytest.param("docs/components", "overwrite", id="overwrite-bound-receipt"),
    pytest.param("docs/components", "existing", id="identical-bound-receipt"),
    pytest.param("docs/components", "omitted", id="omitted-bound-receipt"),
    pytest.param("docs/components", "unbound", id="unbound-searched-receipt"),
    pytest.param("docs/components", "unbound-crlf", id="unbound-crlf-plan"),
    pytest.param("docs/components", "unbound-fenced", id="unbound-fenced-example"),
])
def test_approved_phase_gap_wave_after_verification(project, docs_dir, receipt_case):
    from test_ontology_admission import verify_entry_fixture

    module = project / "src/widget/jobs.py"
    module.write_text("def run(): return 1\n")
    catalog_file = project / "docs/components/COMPONENTS.md"
    catalog_file.write_text(catalog_file.read_text() + entry("widget.jobs", "Run scheduled jobs.", "src/widget/"))
    verify_entry_fixture(project, project / "scripts", target="phase-roadmap", component="widget.jobs", positive="run jobs")
    first = planned(project)
    catalog = project / docs_dir
    if docs_dir != "docs/components":
        shutil.copytree(project / "docs/components", catalog)
    # Issue #132: without require_search, approval binds no receipt; the searched: line names it.
    sync_index_fixture_settings(project, docs_dir, require_search=not receipt_case.startswith("unbound"))
    verify_entry_fixture(project, project / "scripts", component="widget.jobs", positive="run jobs")

    plugin_settings = project / ".devtools/components_index.settings.json"
    plugin = ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
    if docs_dir == "custom/catalog":
        shutil.copy(project / INDEX_SETTINGS, plugin_settings)
        shutil.copy(project / ".claude/skills/process-phase/scripts/phase_tool.settings.json",
                    project / ".devtools/phase_tool.settings.json")
        # The wave below only switches docs_dir, so its verified catalog is already in place.
        original = plugin_settings.read_bytes()
        plugin_settings.write_text(json.dumps(dict(json.loads(original), docs_dir="later/catalog")))
        (project / "later/catalog").mkdir(parents=True)
        shutil.copy(catalog / "COMPONENTS.md", project / "later/catalog")
        verify_entry_fixture(project, ROOT / "plugins/dvtp/skills/components/scripts",
                             component="widget.jobs", positive="run jobs")
        plugin_settings.write_bytes(original)

    def search(query):
        result = run_index(project, "search", "--record", query)
        assert result.returncode == 0, result.stderr
        return catalog / "receipts" / (result.stdout.split("receipt: ")[-1].strip() + ".json")

    def succeeds(*args):
        code, env = phase(project, *args)
        assert code == 0, env.get("error")
        return env["data"]

    def accept(wave, base, candidate):
        succeeds("dedup-audit", f"01-0{wave}", "--base", base, "--candidate", candidate, "--driver", "codex")
        succeeds("wave-accept", "01", wave, "--candidate", candidate)

    decisions = project / ".planning/DECISIONS.md"
    decisions.write_text("| DEC-001 | Fixture waiver |\n")
    log = first.with_name("01-DISCUSSION-LOG.md")
    report = first.with_name("01-VERIFICATION.md")
    if docs_dir == "docs/components":
        log.write_bytes(b"Original approval\r\n")
    else:
        log.unlink()
        report.write_text("Initial verification\n")
    commit(project)
    initial = search("jobs")
    if receipt_case in {"existing", "overwrite"}:
        receipt = search("missing case")
    first.write_text(PLAN.replace("src/widget/scan.py", "src/widget/jobs.py")
                     .replace('"scan walk list files" (scripts/components_index.py search)', initial.stem))
    classic_objectives(project, first, "src/widget/jobs.py")
    commit(project)
    state(project, phase_status="tests_approved")
    succeeds("dedup-init", "01")
    approve = ("advance", "--to", "plan_approved", "--override", "DEC-001")
    implement = ("advance", "--to", "implemented", "--override", "DEC-001")
    succeeds(*approve)
    commit(project)
    base = git_in(project, "rev-parse", "HEAD")
    succeeds("wave-start", "01", "1")
    accept("1", base, base)
    succeeds(*implement)
    report.write_text("Verification found a missing case in jobs.\n")
    commit(project)
    succeeds("advance", "--to", "gaps_found")
    commit(project)
    if receipt_case == "overwrite":
        # The new approval binds these exact bytes, but the receipt already existed at wave 1.
        receipt.write_bytes(receipt.read_bytes() + b"\n")
    elif receipt_case != "existing":
        receipt = search("missing case")
        if receipt_case == "omitted":
            # Approval can read the working copy, but neither boundary commit has the receipt.
            with (project / ".git/info/exclude").open("a") as exclude:
                exclude.write(f"\n/{receipt.relative_to(project).as_posix()}\n")
    second = first.with_name("01-02-PLAN.md")
    second.write_text(PLAN.replace("src/widget/scan.py", "src/widget/jobs.py")
                      .replace("01-01", "01-02").replace("wave: 1", "wave: 2")
                      .replace('"scan walk list files" (scripts/components_index.py search)', receipt.stem))
    if receipt_case == "unbound-crlf":
        # PR #133 review: a CRLF plan keeps its searched: receipt.
        second.write_bytes(second.read_bytes().replace(b"\n", b"\r\n"))
    if receipt_case == "unbound-fenced":
        # PR #133 review: a searched: example inside a fenced block names no receipt.
        second.write_text(second.read_text().replace(f"searched: {receipt.stem}\n",
                                                     f"searched: {initial.stem}\n```\nsearched: {receipt.stem}\n```\n"))
    with log.open("ab") as discussion:
        discussion.write(b"Owner approved the additional jobs plan.\n")
    with decisions.open("a") as register:
        register.write("| DEC-002 | Approve the gap plan |\n")
    confirm_classic_source(first)
    commit(project)
    succeeds("dedup-init", "01", "--gap-plan", "01-02", "--base", base)
    succeeds(*approve)
    commit(project)
    gap_base = git_in(project, "rev-parse", "HEAD")
    start = ("wave-start", "01", "2")
    if receipt_case == "unbound-fenced":
        code, env = phase(project, *start)
        assert code == 1 and env["error"]["code"] == "WAVE_BLOCKED", env
        return
    if receipt_case == "unbound-crlf":
        succeeds(*start)
        return
    if receipt_case in {"overwrite", "omitted"}:
        code, env = phase(project, *start)
        assert code == 1 and env["error"]["code"] == "WAVE_BLOCKED", env
        reason = "changed search receipt" if receipt_case == "overwrite" else "missing committed search receipt"
        assert f"{reason}: {receipt.relative_to(project).as_posix()}" in env["error"]["message"], env
        return
    if receipt_case == "existing":
        succeeds(*start)
        return

    def check_refusal(edit):
        commit(project)
        code, env = phase(project, *start)
        assert code == 1 and env["error"]["code"] == "WAVE_BLOCKED", (edit, env)
        git_in(project, "reset", "--hard", gap_base)

    if docs_dir == "docs/components":
        foreign = project / ".planning/phases/02-parse/02-VERIFICATION.md"
        foreign.parent.mkdir(exist_ok=True)
        for path, content in [
            (module, b"def run(): return 2\n"),
            (foreign, report.read_bytes()),
            (log, log.read_bytes().replace(b"\r\n", b"\n")),
            (receipt, receipt.read_bytes() + b"\n"),
        ]:
            path.write_bytes(content)
            check_refusal(path)
        unreferenced = search("unrelated receipt")
        check_refusal(unreferenced)
        module.replace(report)
        check_refusal("product deletion appearing as a verification report rename")
        log.unlink()
        check_refusal("deleted discussion")
        for path in (log, receipt, report):
            path.chmod(0o755)
            check_refusal(f"executable {path.name}")
            path.unlink()
            path.symlink_to(initial)
            check_refusal(f"symlink {path.name}")
    else:
        report.unlink()
        check_refusal("deleted verification")
        code, output = tool(project, *start, script=str(plugin))
        assert code == 0, output
    admission = succeeds(*start)
    candidate = gap_base
    if docs_dir == "custom/catalog":
        # The successor changes where future searches are recorded.
        git_in(project, "switch", admission["integration_branch"])
        plugin_settings.write_text(json.dumps(dict(json.loads(plugin_settings.read_bytes()), docs_dir="later/catalog")))
        git_in(project, "add", str(plugin_settings))
        git_in(project, "commit", "-qm", "Move the plugin receipt directory")
        candidate = git_in(project, "rev-parse", "HEAD")
        git_in(project, "switch", "main")
    accept("2", gap_base, candidate)
    commit(project)
    if docs_dir == "custom/catalog":
        code, output = tool(project, *implement, script=str(plugin))
        assert code == 0, output
        return
    # Replay must resolve both the settings location and its contents from the wave base.
    (project / INDEX_SETTINGS).unlink()
    delivered = json.loads((project / ".devtools-receipt.json").read_bytes())
    del delivered["files"][INDEX_SETTINGS]
    (project / ".devtools-receipt.json").write_text(json.dumps(delivered))
    # The current pages name their own reader. Refresh them under its default settings.
    verify_entry_fixture(project, project / "scripts", component="widget.jobs", positive="run jobs")
    succeeds(*implement)


def accept_plain_wave(project, number, plan):
    """Admit, audit and accept one wave whose candidate is its own base; commit the evidence."""
    base = git_in(project, "rev-parse", "HEAD")
    code, env = phase(project, "wave-start", "01", number)
    assert code == 0, env
    assert phase(project, "dedup-audit", plan, "--base", base, "--candidate", base, "--driver", "codex")[0] == 0
    code, env = phase(project, "wave-accept", "01", number, "--candidate", base)
    assert code == 0, env
    commit(project)
    return base


def test_ordinary_wave_refuses_verification_and_discussion_edits(project):
    """Issue #134 2b: append-only edits to the phase's planning notes are admitted between waves."""
    first, _ = admitted_project(project)
    inventory = first.with_name("01-INVENTORY.md")
    inventory.write_text("# Inventory\n")
    commit(project)
    accept_plain_wave(project, "1", "01-01")
    accepted = git_in(project, "rev-parse", "HEAD")

    def start(edit):
        commit(project)
        code, env = phase(project, "wave-start", "01", "2")
        git_in(project, "reset", "--hard", accepted)
        return code, env

    with first.with_name("01-VERIFICATION.md").open("a") as artifact:
        artifact.write("Ordinary wave supervisor note.\n")
    code, env = start("verification")
    assert code == 1 and env["error"]["code"] == "WAVE_BLOCKED", env
    notes = [first.with_name(f"01-{suffix}.md") for suffix in ("CONTEXT", "TESTS", "INVENTORY", "DISCUSSION-LOG")]
    for note in notes:
        assert note.is_file(), note
        note.write_bytes(b"Rewritten.\n" + note.read_bytes())
        code, env = start(f"rewrite {note.name}")
        assert code == 1 and env["error"]["code"] == "WAVE_BLOCKED", (note.name, env)
    for note in notes:
        with note.open("a") as artifact:
            artifact.write("Appended between waves.\n")
    commit(project)
    code, env = phase(project, "wave-start", "01", "2")
    assert code == 0, env


def test_owner_override_waives_planning_only_branch_movement(project):
    """Issue #134 1: --override DEC-NNN waives 'phase branch moved' for planning and test paths only."""
    first, module = admitted_project(project)
    accept_plain_wave(project, "1", "01-01")
    candidate = accept_plain_wave(project, "2", "01-02")
    accepted = git_in(project, "rev-parse", "HEAD")
    implement = ("advance", "--to", "implemented")
    moved = "dedup: phase branch moved after reviewed integration"
    roadmap = project / ".planning/ROADMAP.md"
    lock = first.with_name("01-TESTLOCK.json")
    test = project / "tests/acceptance/p01_scan/test_extra.py"
    register = project / ".planning/DECISIONS.md"

    def planning_edit():
        roadmap.write_text(roadmap.read_text() + "\n<!-- renamed contract row -->\n")
        test.parent.mkdir(parents=True, exist_ok=True)
        test.write_text("def test_extra(): pass\n")
        assert phase(project, "testlock", "--phase", "01", "--write")[0] == 0
        register.write_text(register.read_text() + "| DEC-002 | Owner waives the planning-only movement |\n")
        commit(project)

    planning_edit()
    code, env = phase(project, *implement, "--override", "DEC-001")
    assert code == 0, env
    assert env["data"]["override"] == "DEC-001"
    # The appended DEC row is admitted on its own; the waiver lists only the unadmitted paths.
    assert env["data"]["moved_override"]["paths"] == [
        ".planning/ROADMAP.md", ".planning/phases/01-scan/01-TESTLOCK.json",
        "tests/acceptance/p01_scan/test_extra.py"], env
    assert any(moved in w for w in env["data"]["warnings"]), env
    text = (project / ".planning/STATE.md").read_text()
    recorded = json.loads(next(l for l in text.splitlines() if l.startswith("dedup_moved_overrides:"))
                          .split(":", 1)[1])
    assert recorded["01"][0]["dec"] == "DEC-001" and recorded["01"][0]["from"] == candidate, recorded
    git_in(project, "reset", "--hard", accepted)

    planning_edit()
    code, env = phase(project, *implement)
    assert code == 1 and moved in env["data"]["hard"], env
    code, env = phase(project, *implement, "--override", "DEC-999")
    assert code == 1 and env["error"]["code"] == "UNKNOWN_DEC", env

    module.write_text("def run():\n    return 9\n")
    index_widget(project)
    commit(project)
    code, env = phase(project, *implement, "--override", "DEC-001")
    assert code == 1 and moved in env["data"]["hard"], env
    assert "dedup_moved_overrides" not in (project / ".planning/STATE.md").read_text()


@pytest.mark.parametrize("amended", ["unadmitted", "accepted", "accepted-restart", "accepted-renumber"])
def test_unadmitted_plan_can_be_amended_and_reapproved(project, amended):
    """Issue #134 2a: re-approve an edited plan whose wave is not admitted; accepted waves stay fixed."""
    first, module = admitted_project(project)
    base = accept_plain_wave(project, "1", "01-01")
    plan = first if amended.startswith("accepted") else first.with_name("01-02-PLAN.md")
    text = plan.read_text()
    if amended == "accepted-renumber":
        # PR #133 review r3 F1: moving an admitted plan into another wave must not admit it again.
        text = text.replace("wave: 1", "wave: 2")
    plan.write_text(text + "\nAmended: the track also updates the callers of run().\n")
    commit(project)
    code, env = phase(project, "advance", "--to", "gaps_found")
    assert code == 0, env
    commit(project)
    confirm_classic_source(first)
    commit(project)
    code, env = phase(project, "dedup-init", "01", "--gap-plan", plan.name.removesuffix("-PLAN.md"), "--base", base)
    assert code == 0, env
    code, env = phase(project, "advance", "--to", "plan_approved", "--override", "DEC-001")
    assert code == 0, env
    commit(project)
    if amended == "accepted-restart":
        # PR #133 r2 F2: wave 1 has no earlier boundary, so its own start must refuse the new key.
        code, env = phase(project, "wave-start", "01", "1")
        assert code == 1 and env["error"]["code"] == "WAVE_BLOCKED", env
        assert "already admitted with other plan bytes" in env["error"]["message"], env
        return
    code, env = phase(project, "wave-start", "01", "2")
    if amended == "unadmitted":
        assert code == 0, env
    else:
        assert code == 1 and env["error"]["code"] == "WAVE_BLOCKED", env
    if amended == "accepted-renumber":
        assert "already admitted with other plan bytes" in env["error"]["message"], env


def test_wave_adopt_recovers_phase_13_5_without_wave_audits(project):
    nn = "13.5"
    setup_widget_roadmap(project)
    planning = project / ".planning"
    roadmap = ROADMAP.split("## Phase 2:")[0]
    (planning / "ROADMAP.md").write_text(roadmap.replace("Phase 1: Scan", "Phase 13.5: Scan"))
    with pre_mvp_writer(project / ".claude/skills/process-phase"):
        code, result = phase(project, "init", "--phase", nn)
    assert code == 0, result
    folder = planning / "phases/13.5-scan"
    sources = []
    for number in range(1, 15):
        source = f"src/widget/task_{number:02}.py"
        module = project / source
        module.write_text("def run(): return 0\n")
        sources.append(module)
        plan_id = f"{nn}-{number:02}"
        plan = (PLAN.replace("01-01", plan_id).replace('phase: "01"', f'phase: "{nn}"')
                .replace("p01_", "p13_5_").replace("src/widget/scan.py", source)
                .replace("wave: 1", f"wave: {(number + 1) // 2}"))
        (folder / f"{plan_id}-PLAN.md").write_text(plan)
    decisions = planning / "DECISIONS.md"
    decisions.write_text("| DEC-001 | Fixture waiver |\n")
    classic_objectives(project, folder / f"{nn}-01-PLAN.md", "src/widget/task_01.py")
    index_widget(project)
    commit(project)
    state(project, current_phase=f'"{nn}"', phase_status="tests_approved")
    assert phase(project, "dedup-init", nn)[0] == 0
    assert phase(project, "advance", "--to", "plan_approved", "--override", "DEC-001")[0] == 0
    commit(project)
    implement = ("advance", "--to", "implemented", "--override", "DEC-001")
    code, result = phase(project, *implement)
    assert code == 1 and result["data"]["hard"] == ["dedup: missing wave admitted evidence"], result
    assert phase(project, "wave-start", nn, "1")[0] == 0
    for module in sources:
        module.write_text("def run(): return 1\n")
    index_widget(project)
    commit(project)

    code, result = phase(project, *implement)
    assert code == 1 and result["data"]["hard"] == ["dedup: missing wave accepted evidence"], result
    code, result = phase(project, "wave-adopt", nn, "--propose")
    assert code == 0 and not result["data"]["audits_run"], result
    proposal = result["data"]
    adopt = ("wave-adopt", nn, "--head", proposal["head"], "--dec", "DEC-002")
    code, result = phase(project, *adopt)
    assert code == 1 and "must identify one decision" in result["error"]["message"], result
    decisions.write_text(decisions.read_text() + f"| DEC-002 | Recover 13.5 | ~~{proposal['marker']}~~ |\n")
    commit(project)
    code, result = phase(project, *adopt)
    assert code == 1 and "does not approve this exact adoption" in result["error"]["message"], result
    git_in(project, "reset", "--hard", proposal["head"])
    original = sources[-1].read_text()
    decisions.write_text(decisions.read_text() + f"| DEC-002 | Recover 13.5 | {proposal['marker']} |\n")
    sources[-1].write_text("def run(): return 2\n")
    commit(project)
    code, result = phase(project, *adopt)
    assert code == 1 and "may only add the scoped DEC" in result["error"]["message"], result
    git_in(project, "reset", "--hard", proposal["head"])
    sources[-1].write_text("def run(): return 3\n")
    commit(project)
    code, result = phase(project, "wave-adopt", nn, "--propose")
    assert code == 0, result
    different_head = result["data"]["head"]
    decisions.write_text(decisions.read_text() + f"| DEC-002 | Recover 13.5 | {proposal['marker']} |\n")
    commit(project)
    code, result = phase(project, "wave-adopt", nn, "--head", different_head, "--dec", "DEC-002")
    assert code == 1 and "does not approve this exact adoption" in result["error"]["message"], result
    sources[-1].write_text(original)
    commit(project)
    code, result = phase(project, *adopt)
    assert code == 0 and not result["data"]["audits_run"], result
    assert result["data"]["head"] == proposal["head"] and result["data"]["decision"] == "DEC-002"
    assert phase(project, *adopt) == (code, result)
    evidence = folder / f"{nn}-EVIDENCE/dedup"
    assert len(list((evidence / "waves").rglob("admitted.json"))) == 1
    assert not list((evidence / "waves").rglob("accepted.json"))
    receipt, = (evidence / "adoptions").glob("*.json")
    content = receipt.read_bytes()
    altered = json.loads(content)
    altered["audits_run"] = True
    receipt.write_text(json.dumps(altered))
    code, result = phase(project, *implement)
    assert code == 1 and "dedup: wave adoption receipt changed" in result["data"]["hard"], result
    receipt.write_bytes(content)
    code, result = phase(project, *implement)
    assert code == 0, result
    assert "waves adopted under DEC-002. Adoption ran no wave audits." in result["data"]["warnings"]
    code, result = phase(project, "advance", "--to", "verified")
    assert code == 1 and any("VERIFICATION.md" in reason for reason in result["data"]["problems"]), result
    (folder / f"{nn}-VERIFICATION.md").write_text(f"Reviewed fixture evidence: `{receipt.relative_to(folder)}`\n")
    code, result = phase(project, "advance", "--to", "verified")
    assert code == 1 and any("commit and retain" in reason for reason in result["data"]["hard"]), result
    commit(project)
    changed_receipt = json.loads(content)
    changed_receipt["marker"] += " edited"
    receipt.write_text(json.dumps(changed_receipt))
    commit(project)
    code, result = phase(project, "advance", "--to", "verified", "--override", "DEC-001")
    assert code == 1 and any("commit and retain" in reason for reason in result["data"]["hard"]), result
    receipt.write_bytes(content)
    commit(project)
    code, result = phase(project, "advance", "--to", "verified", "--override", "DEC-001")
    assert code == 0, result
    receipt.unlink()
    code, result = phase(project, "complete", "--phase", nn)
    assert code == 1 and "tracked evidence" in result["error"]["message"], result
    receipt.write_bytes(content)
    commit_classic_results(project, folder, nn)
    code, result = phase(project, "complete", "--phase", nn)
    assert code == 0 and nn in result["data"]["completed_phases"], result


def test_solo_wave_refuses_early_dispatch_and_fast_forwards_exact_candidate(project):
    first, module = admitted_project(project)
    def g(*args):
        return subprocess.check_output(["git",*args],cwd=project,text=True).strip()
    base = g("rev-parse","HEAD")
    assert phase(project,"wave-start","01","2")[0] == 1
    code, env = phase(project,"wave-start","01","1")
    assert code == 0, env
    assert env["data"]["readiness"]["hook"]["state"] == "missing"
    assert phase(project,"wave-start","01","1")[0] == 0
    g("switch","-q",env["data"]["integration_branch"])
    module.write_text("def run():\n    return 2\n")
    index_widget(project)
    g("add",str(module),"docs/components")
    g("-c","user.name=t","-c","user.email=t@e","commit","-qm","candidate")
    candidate = g("rev-parse","HEAD")
    g("switch","-q","main")
    accept = ("wave-accept","01","1","--candidate",candidate)
    assert phase(project,*accept)[0] == 1
    assert phase(project,"wave-start","01","2")[0] == 1
    assert g("rev-parse","main") == base
    assert phase(project,"advance","--to","implemented","--override","DEC-001")[0] == 1
    assert phase(project,"dedup-audit","01-01","--base",base,"--candidate",candidate,"--driver","codex")[0] == 0
    code, env = phase(project,*accept)
    assert code == 0, env
    assert g("rev-parse","main") == candidate and module.read_text().endswith("return 2\n")
    assert phase(project,*accept)[0] == 0
    # Recreate a crash after Git committed the CAS and before the receipt linked.
    accepted, = first.parent.glob("01-EVIDENCE/dedup/waves/1/*/accepted.json")
    original = accepted.read_bytes()
    restart = ("wave-start","01","1","--restart")
    assert phase(project,*restart)[0] == 1
    accepted.unlink()
    code, env = phase(project,*restart)
    assert code == 1 and "retry wave-accept with the original candidate" in env["error"]["message"], env
    assert not list(accepted.parent.glob("retries/*/admitted.json"))
    g("switch","-q","--detach",candidate)
    assert phase(project,*accept)[0] == 0 and accepted.read_bytes() == original
    assert g("symbolic-ref","--short","HEAD")=="main"
    assert phase(project,"wave-start","01","2")[0] == 0
    assert phase(project,"advance","--to","implemented","--override","DEC-001")[0] == 1


@pytest.mark.parametrize(
    ("marker_format", "accepted"),
    [(None, True), ("{}", True),
     ("~~{}~~", False), ("<!-- {} -->", False)],
)
def test_parallel_wave_needs_individual_and_combined_evidence(project, marker_format, accepted):
    owner_override = marker_format is not None
    first, module = admitted_project(project, parallel=True)
    def g(*a):
        return subprocess.check_output(["git","-c","user.name=t","-c","user.email=t@e",*a],cwd=project,text=True).strip()
    base = g("rev-parse","HEAD")
    code, env = phase(project,"wave-start","01","1")
    assert code == 0, env
    branch = env["data"]["integration_branch"]
    g("switch","-qc","track1",base)
    module.write_text(module.read_text()+"\ndef submit(queue, item):\n    queue.append(item)\n")
    g("add",str(module)); g("commit","-qm","track1"); a = g("rev-parse","HEAD")
    g("switch","-qc","track2",base)
    other=project/"src/widget/other.py"
    other.write_text(other.read_text()+"\ndef dispatch(queue, item):\n    queue.append(item)\n")
    g("add",str(other)); g("commit","-qm","track2"); b = g("rev-parse","HEAD")
    g("switch","-q",branch); g("cherry-pick",a,b)
    index_widget(project)
    g("add","docs/components"); g("commit","-qm","refresh the index for both tracks")
    tip=g("rev-parse","HEAD"); g("switch","-q","main")
    def audit(scope,target, conflict=False, round=1):
        import hashlib
        code, env = phase(project,"dedup-audit",scope,"--base",base,"--candidate",target,"--driver","codex","--round",str(round))
        assert code == 0,env
        data=env["data"];rows=[]; dup=None
        for unit in data["inventory"]:
            row=dict(id=unit["id"],verdict="ok",counterpart=None,search="queue",reason="no other submit loop on this track")
            if conflict and unit["symbol"]=="dispatch":
                row.update(verdict="parallel path",counterpart={"path":"src/widget/jobs.py","line":4},
                           reason="another queue submission" if round == 1 else "both paths submit to the same queue")
                dup=row["id"]
            rows.append(row)
        review=project/data["folder"]/"review"
        raw=("```json\n"+json.dumps(dict(packet_sha256=data["packet_sha256"],rows=rows))+"\n```\n").encode()
        (review/"review.md").write_bytes(raw)
        (review/"run.json").write_text(json.dumps(dict(state="done",exit=0,reviewer="claude",
            review_sha256=hashlib.sha256(raw).hexdigest(),brief_sha256=hashlib.sha256((review/"BRIEF.md").read_bytes()).hexdigest())))
        return data["packet_sha256"]+"/"+str(dup)
    audit("01-01",a); audit("01-02",b)
    for track in ("track1","track2",branch):
        assert phase(project,"branch","--register",track,"--phase","01")[0] == 0
    args=("wave-accept","01","1","--candidate",tip,"--track","01-01="+a,"--track","01-02="+b)
    assert phase(project,*args)[0] == 1 and g("rev-parse","main") == base
    optional = ("--override", "--dec", "DEC-001")
    if owner_override:
        code, env = phase(project, *args, *optional)
        assert code == 1 and g("rev-parse", "main") == base, env
    finding=audit("01-wave-1",tip,True)
    assert phase(project,*args)[0] == 1 and g("rev-parse","main") == base
    assert phase(project,"advance","--to","implemented","--override","DEC-001")[0] == 1
    if owner_override:
        code, refused = phase(project, *args, *optional)
        assert code == 1 and "does not approve this exact refusal" in refused["error"]["message"], refused
        code, proposal = phase(project, *args, "--propose-override")
        assert code == 0 and g("rev-parse", "main") == base, proposal
        marker = proposal["data"]["proposal"]["scope"]
        g("switch", "-q", branch)
        register = project / ".planning/DECISIONS.md"
        register.write_text(register.read_text() + f"| DEC-002 | Owner approves the duplicate finding | {marker_format.format(marker)} |\n")
        g("add", str(register)); g("commit", "-qm", "scope the wave decision")
        tip = g("rev-parse", "HEAD")
        g("switch", "-q", "main")
        args = ("wave-accept", "01", "1", "--candidate", tip, "--track", "01-01=" + a, "--track", "01-02=" + b)
        audit("01-wave-1", tip, True, round=2)
        code, env = phase(project, *args, "--override", "--dec", "DEC-002")
        if not accepted:
            assert code == 1 and "does not approve this exact refusal" in env["error"]["message"], env
            assert g("rev-parse", "main") == base
            return
        assert code == 0, env
        finding_rows = env["data"]["override"]["findings"]
        assert any(row["scope"] == "01-wave-1" and finding.split("/")[-1] in row["id"] for row in finding_rows)
    else:
        first.with_name("01-02-SUMMARY.md").write_text("dedup-retain: "+finding+" Retain this synthetic compatibility route.\n")
        code,env=phase(project,*args)
        assert code == 0,env
    assert g("rev-parse","main") == tip
    g("add",".planning/STATE.md");g("commit","-qm","retain track registrations")
    assert phase(project,"advance","--to","implemented","--override","DEC-001")[0] == 0


def test_midimplementation_legacy_admission_and_edited_plan(project):
    path = planned(project)
    second = path.with_name("01-02-PLAN.md")
    second.write_text(PLAN.replace("01-01","01-02").replace("wave: 1","wave: 2"))
    state(project,phase_status="plan_approved")
    (project/".planning/DECISIONS.md").write_text("| DEC-001 | Fixture waiver |\n")
    commit(project)
    rev = subprocess.check_output(["git","rev-parse","HEAD"],cwd=project,text=True).strip()
    (project/"src/widget/scan.py").write_text("def scan(): pass\n")  # prior wave was integrated
    index_widget(project)
    commit(project)
    code,env=phase(project,"dedup-init","01","--approved-rev",rev)
    assert code == 0,env
    commit(project)
    code,env=phase(project,"wave-start","01","2")
    assert code == 0 and env["data"]["legacy"],env
    assert phase(project,"wave-start","01","2","--restart")[0] == 1
    assert phase(project,"advance","--to","implemented","--override","DEC-001")[0] == 0
    state(project,phase_status="plan_approved")
    second.write_text(second.read_text()+"\nNew gap obligation.\n")
    commit(project)
    assert phase(project,"wave-start","01","2")[0] == 1
    assert phase(project,"advance","--to","implemented","--override","DEC-001")[0] == 1


def test_wave_refuses_moved_phase_or_integration_ref(project):
    first, module = admitted_project(project)
    def g(*a):
        return subprocess.check_output(["git","-c","user.name=t","-c","user.email=t@e",*a],cwd=project,text=True).strip()
    base = g("rev-parse","HEAD")
    code, env = phase(project,"wave-start","01","1")
    assert code == 0, env
    branch = env["data"]["integration_branch"]
    g("switch","-q",branch)
    module.write_text(module.read_text().replace("1","2"))
    g("add",str(module));g("commit","-qm","candidate");tip=g("rev-parse","HEAD")
    g("switch","-q","main")
    assert phase(project,"dedup-audit","01-01","--base",base,"--candidate",tip,"--driver","codex")[0] == 0
    args=("wave-accept","01","1","--candidate",tip)
    g("branch","-f",branch,base)
    assert phase(project,*args)[0] == 1 and g("rev-parse","main") == base
    g("branch","-f",branch,tip)
    g("commit","--allow-empty","-qm","independent phase movement"); new=g("rev-parse","HEAD")
    assert phase(project,*args)[0] == 1 and g("rev-parse","main") == new
    code,env=phase(project,"wave-start","01","1","--restart")
    assert code==0 and env["data"]["base"]==new and env["data"]["integration_branch"]!=branch,env
    assert g("rev-parse",branch)==tip
    state(project,completed_phases='"07"')
    g("add",".planning/STATE.md");g("commit","-qm","unrelated state changed")
    code, env = phase(project,"wave-start","01","1","--restart")
    assert code == 1 and "cannot restart across unreviewed phase changes" in env["error"]["message"], env
    g("revert","--no-edit","HEAD")
    module.write_text(module.read_text()+"# direct product change\n")
    g("add",str(module));g("commit","-qm","unreviewed change")
    code, env = phase(project,"wave-start","01","1","--restart")
    assert code == 1 and "cannot restart across unreviewed phase changes" in env["error"]["message"], env
    assert len(list(first.parent.glob("01-EVIDENCE/dedup/waves/1/*/retries/*/admitted.json"))) == 1


def test_deferred_consumer_requires_an_integrated_definition(project):
    first = planned(project)
    module = project/"src/widget/jobs.py"
    module.write_text("def existing(): pass\n")
    first.write_text(PLAN.replace("src/widget/scan.py","src/widget/jobs.py")
        .replace("- **type:**",'- **adds:** [{"target":"src/widget/jobs.py","symbol":"submit"}]\n- **type:**')
        .replace("external:",'capability: {"task":"01-01-T1","target":"src/widget/jobs.py","symbol":"submit",'
                 '"candidate":null,"search":"queue","verdict":"new because queue submission is new"}\nexternal:'))
    second = first.with_name("01-02-PLAN.md")
    second.write_text(PLAN.replace("01-01","01-02").replace("wave: 1","wave: 2").replace("depends_on: []","depends_on: [01-01]")
        .replace("external:",'capability: {"task":"01-02-T1","target":"src/widget/scan.py","candidate":'
                 '{"plan":"01-01","task":"01-01-T1","target":"src/widget/jobs.py","symbol":"submit"},"verdict":"reuses"}\nexternal:'))
    index_widget(project)
    (project/".planning/DECISIONS.md").write_text("| DEC-001 | Fixture waiver |\n")
    classic_objectives(project, first, "src/widget/jobs.py")
    commit(project)
    state(project, phase_status="tests_approved")
    assert phase(project,"dedup-init","01")[0] == 0
    assert phase(project,"advance","--to","plan_approved","--override","DEC-001")[0] == 0
    commit(project)
    base=subprocess.check_output(["git","rev-parse","HEAD"],cwd=project,text=True).strip()
    assert phase(project,"wave-start","01","1")[0] == 0
    assert phase(project,"dedup-audit","01-01","--base",base,"--candidate",base,"--driver","codex")[0] == 0
    assert phase(project,"wave-accept","01","1","--candidate",base)[0] == 0
    code,env=phase(project,"wave-start","01","2")
    assert code==1 and "producer definition" in env["error"]["message"]
    assert not list((first.parent/"01-EVIDENCE/dedup/waves/2").glob("*/admitted.json"))


def test_gap_wave_then_legacy_wave_advances_in_original_scope(project):
    first = planned(project)
    for w in (2,3):
        name = f"01-0{w}"
        first.with_name(name+"-PLAN.md").write_text(PLAN.replace("01-01",name).replace("wave: 1",f"wave: {w}")
                    .replace("src/widget/scan.py",f"src/widget/work{w}.py"))
    def g(*a):
        return subprocess.check_output(["git","-c","user.name=t","-c","user.email=t@e",*a],cwd=project,text=True).strip()
    state(project,phase_status="plan_approved")
    (project/".planning/DECISIONS.md").write_text("| DEC-001 | Fixture waiver |\n")
    commit(project); prior=g("rev-parse","HEAD")
    assert phase(project,"dedup-init","01","--approved-rev",prior)[0] == 0
    commit(project);state(project,phase_status="gaps_found")
    second=first.with_name("01-02-PLAN.md")
    second.write_text(second.read_text().replace("external:",'capability: {"task":"01-02-T1","target":"src/widget/work2.py","candidate":null,"search":"work","verdict":"new because no worker exists"}\nexternal:'))
    classic_objectives(project, second, "src/widget/work2.py", review=True)
    base = g("rev-parse", "HEAD")
    commit(project)
    review_classic_migration(project, first.parent)
    assert phase(project,"dedup-init","01","--gap-plan","01-02","--base",base)[0] == 0
    code,env=phase(project,"advance","--to","plan_approved","--override","DEC-001")
    assert code==0,env
    commit(project);base=g("rev-parse","HEAD")
    code,env=phase(project,"wave-start","01","2")
    assert code==0,env
    assert phase(project,"dedup-audit","01-02","--base",base,"--candidate",base,"--driver","codex")[0] == 0
    assert phase(project,"wave-accept","01","2","--candidate",base)[0] == 0
    assert phase(project,"wave-start","01","3")[0] == 0
    (project/"src/widget/work3.py").write_text("def old_work(): pass\n")
    index_widget(project)
    assert "docs/components/modules/" in g("status","--porcelain","--untracked-files=all")
    g("add","src/widget/work3.py","docs/components");g("commit","-qm","previously approved legacy wave")
    code,env=phase(project,"advance","--to","implemented","--override","DEC-001")
    assert code==0,env


def test_plugin_audit_and_synced_audit_use_matching_config(project):
    planned(project)
    cfg = project/".devtools/components_index.settings.json"
    cfg.parent.mkdir(exist_ok=True)
    shutil.copy(project/"scripts/components_index.settings.json",cfg)
    commit(project)
    rev=subprocess.check_output(["git","rev-parse","HEAD"],cwd=project,text=True).strip()
    args=("dedup-audit","01-01","--base",rev,"--candidate",rev,"--driver","codex")
    plugin=str(ROOT/"plugins/dvtp/skills/process-phase/scripts/phase_tool.py")
    code,out=tool(project,"--format","json",*args,script=plugin)
    assert code==0,out
    assert phase(project,"check","--dedup","01-01")[0]==0
    assert tool(project,"check","--dedup","01-01",script=plugin)[0]==0


@pytest.mark.parametrize("destination", [".claude/skills/process-phase", "custom/roadmap"])
def test_phase_directory_alone_ships_the_review_helper(tmp_path, destination):
    template = tomllib.loads((ROOT/"examples/phase-project.devtools.toml").read_text())
    entry = next(e for e in template["sync"] if e["source"] == "skills/phase/process-phase")
    files = sync.desired_files(ROOT, {"sync": [dict(entry, dest=destination)]}, tmp_path)
    helper = files[f"{destination}/scripts/review_tool.py"]
    source = ROOT / "skills/milestone/process-phase/scripts/review_tool.py"
    assert helper["data"] == source.read_bytes()
    assert helper["mode"] == source.stat().st_mode & 0o777


def record_clean_fixture_review(project, data, *, reviewer="claude"):
    import hashlib
    review = project / data["folder"] / "review"
    rows = []
    for item in data["inventory"]:
        row = dict(id=item["id"], verdict="ok", search="existing capability", counterpart=None,
                   reason="no competing implementation")
        # Roadmap fallbacks (including symlinks) always get file-level coverage.
        if item["symbol"] == "<file>" and ("track" not in item or not item["path"].endswith(".py")):
            row.update(definitions=[], reason="no definitions added")
        rows.append(row)
    raw = ("```json\n"+json.dumps(dict(packet_sha256=data["packet_sha256"],rows=rows))+"\n```\n").encode()
    (review/"review.md").write_bytes(raw)
    (review/"run.json").write_text(json.dumps(dict(state="done",exit=0,reviewer=reviewer,
        brief_sha256=hashlib.sha256((review/"BRIEF.md").read_bytes()).hexdigest(),
        review_sha256=hashlib.sha256(raw).hexdigest())))


def test_colon_path_in_audit_inventory(project):
    planned(project)
    commit(project)
    def head():
        return subprocess.check_output(["git","rev-parse","HEAD"],cwd=project,text=True).strip()
    base = head()
    (project/"docs/a:b.md").write_text("ordinary repository path\n")
    (project/"x:").mkdir()
    (project/"x:/y.py").write_text("def normal(): pass\n")
    (project/"linked.py").symlink_to("missing.py")
    subprocess.run(["git","update-index","--add","--cacheinfo","160000,"+base+",vendor"],cwd=project,check=True)
    subprocess.run(["git","-c","user.name=t","-c","user.email=t@e","commit","-qm","gitlink"],cwd=project,check=True)
    subprocess.run(["git","add","docs/a:b.md","x:/y.py","linked.py"],cwd=project,check=True)
    subprocess.run(["git","-c","user.name=t","-c","user.email=t@e","commit","-qm","link and colon paths"],cwd=project,check=True)
    code, env = phase(project,"dedup-audit","01-01","--base",base,"--candidate",head(),"--driver","codex")
    assert code == 0, env
    assert {(i["path"],i["symbol"]) for i in env["data"]["inventory"]} == {
        ("docs/a:b.md","<file>"),("x:/y.py","<module>"),("x:/y.py","normal"),
        ("linked.py","<file>"),("vendor","<file>")}
    record_clean_fixture_review(project,env["data"])
    assert phase(project,"check","--dedup","01-01","--base",base,"--candidate",head())[0] == 0


def test_supervisor_relock_allows_wave_restart_and_next_wave(project):
    first, module = admitted_project(project)
    test = project/"tests/acceptance/p01_scan/test_scan.py"
    test.parent.mkdir(parents=True,exist_ok=True)
    test.write_text("def test_scan(): assert True\n")
    for directory in ("tests/fixtures","tests/oracles"):
        (project/directory).mkdir()
        (project/directory/"old.json").write_text("[]")
    assert phase(project,"testlock","--phase","01","--write","--fixture","tests/fixtures","--fixture","tests/oracles")[0] == 0
    commit(project)
    assert phase(project,"wave-start","01","1")[0] == 0
    def relock(n):
        register = project/".planning/DECISIONS.md"
        register.write_text(register.read_text()+f"| DEC-{n:03} | Approved oracle correction |\n")
        test.write_text(test.read_text()+f"# corrected oracle {n}\n")
        for directory in ("tests/fixtures","tests/oracles"):
            (project/directory/f"orders_v{n}.json").write_text("[]")
        assert phase(project,"testlock","--phase","01","--write","--relock","--dec",f"DEC-{n:03}",
                     "--fixture","tests/fixtures","--fixture","tests/oracles")[0] == 0
        commit(project)
    relock(2)
    code,env=phase(project,"wave-start","01","1","--restart")
    assert code == 0, env
    base=env["data"]["base"]
    def g(*args):
        return subprocess.check_output(["git","-c","user.name=t","-c","user.email=t@e",*args],cwd=project,text=True).strip()
    g("switch","-q",env["data"]["integration_branch"])
    module.write_text("def run():\n    return 2\n")
    g("add",str(module));g("commit","-qm","candidate");tip=g("rev-parse","HEAD");g("switch","-q","main")
    assert phase(project,"dedup-audit","01-01","--base",base,"--candidate",tip,"--driver","codex")[0] == 0
    assert phase(project,"wave-accept","01","1","--candidate",tip)[0] == 0
    accepted, = first.parent.glob("01-EVIDENCE/dedup/waves/1/*/retries/*/accepted.json")
    original = accepted.read_bytes()
    accepted.unlink()
    relock(3)
    head_before_retry = g("rev-parse","HEAD")
    assert phase(project,"wave-accept","01","1","--candidate",tip)[0] == 0
    assert accepted.read_bytes() == original and g("rev-parse","HEAD") == head_before_retry
    code,env=phase(project,"wave-start","01","2")
    assert code == 0, env
    test.write_text("# missing re-lock\n")
    commit(project)
    assert phase(project,"wave-start","01","2","--restart")[0] == 1


@pytest.mark.parametrize("case", ["candidate", "supervisor", "unknown-dec", "stale-hash", "product"])
def test_supervisor_relock_of_another_phase_after_accepted_waves(project, case):
    """Issue #132: a gap wave raises phase 02's locked test; the 02 re-lock lands after acceptance."""
    first, module = admitted_project(project)
    foreign = project / "tests/acceptance/p02_dupes/test_dupes.py"
    own = project / "tests/acceptance/p01_scan/test_scan.py"
    for test in (foreign, own):
        test.parent.mkdir(parents=True, exist_ok=True)
        test.write_text("def test_limit(): assert 10 <= 10\n")
    oracle = project / "tests/fixtures/dupes.json"
    oracle.parent.mkdir(parents=True, exist_ok=True)
    oracle.write_text("[]")
    assert phase(project, "testlock", "--phase", "02", "--write", "--fixture", "tests/fixtures")[0] == 0
    commit(project)
    lock = project / ".planning/phases/02-dupes/02-TESTLOCK.json"
    assert json.loads(lock.read_text())["phase"] == "02"

    def head():
        return git_in(project, "rev-parse", "HEAD")

    def accept_wave(number, plan, edit=None):
        base = head()
        code, env = phase(project, "wave-start", "01", number)
        assert code == 0, env
        tip = base
        if edit:
            git_in(project, "switch", "-q", env["data"]["integration_branch"])
            git_in(project, "add", *map(str, edit()))
            git_in(project, "commit", "-qm", "track")
            tip = head()
            git_in(project, "switch", "-q", "main")
        assert phase(project, "dedup-audit", plan, "--base", base, "--candidate", tip, "--driver", "codex")[0] == 0
        code, env = phase(project, "wave-accept", "01", number, "--candidate", tip)
        assert code == 0, env

    def track_edit():
        if case != "supervisor":
            foreign.write_text("def test_limit(): assert 20 <= 20\n")
        module.write_text("def run():\n    return 2\n")
        index_widget(project)
        index = project / "docs/components"
        return (module, index, foreign) if case != "supervisor" else (module, index)

    accept_wave("1", "01-01", track_edit)
    commit(project)
    accept_wave("2", "01-02")
    commit(project)
    implement = ("advance", "--to", "implemented", "--override", "DEC-001")
    accepted = head()
    code, env = phase(project, *implement)
    assert code == 0, env
    git_in(project, "reset", "--hard", accepted)

    # The supervisor commit: an owner DEC row and the 02 re-lock that names it.
    register = project / ".planning/DECISIONS.md"
    register.write_text(register.read_text() + "| DEC-002 | Owner raises the 02 limit |\n")
    if case == "supervisor":
        foreign.write_text("def test_limit(): assert 20 <= 20\n")
    assert phase(project, "testlock", "--phase", "02", "--write", "--relock", "--dec", "DEC-002")[0] == 0
    data = json.loads(lock.read_text())
    assert [row["dec"] for row in data["relocks"]] == ["DEC-002"]
    if case == "unknown-dec":
        data["relocks"][0]["dec"] = "DEC-777"
    elif case == "created":
        data["created"] = "1999-01-01"
    elif case == "history":
        data["relocks"] = []
    elif case == "phase-field":
        data["phase"] = "01"
    elif case == "stale-hash":
        foreign.write_text("def test_limit(): assert 30 <= 30\n")
    elif case == "other-phase-test":
        own.write_text("def test_limit(): assert 1\n")
    elif case == "product":
        module.write_text("def run():\n    return 3\n")
        index_widget(project)
    elif case == "fixture-covers-test":
        # PR #133 review: a foreign lock's fixtures map must not cover another phase's acceptance test.
        own.write_text("def test_limit(): assert 2\n")
        data["fixtures"][own.relative_to(project).as_posix()] = hashlib.sha256(own.read_bytes()).hexdigest()
    elif case == "dropped-file":
        # PR #133 review: a re-lock must keep every listed file that still exists.
        data["files"].pop(foreign.relative_to(project).as_posix())
    elif case == "not-object":
        # PR #133 review: a lock that is not a JSON object is refused, not an internal error.
        data = []
    lock.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    commit(project)
    code, env = phase(project, *implement)
    if case in ("candidate", "supervisor"):
        # Admitted on its own: no branch-movement waiver was needed (#134).
        assert code == 0 and "moved_override" not in env["data"], env
    elif case == "product":
        assert code == 1 and any("phase branch moved after reviewed integration" in p
                                 for p in env["data"]["hard"]), (case, env)
    else:
        # The boundary refuses the unsafe re-lock; since #134 only an owner DEC waives it, and it is recorded.
        assert code == 0 and env["data"]["moved_override"]["paths"], (case, env)
        git_in(project, "reset", "--hard", "HEAD")
        state(project, phase_status="plan_approved")
        code, env = phase(project, "advance", "--to", "implemented")
        assert code == 1 and any("phase branch moved after reviewed integration" in p
                                 for p in env["data"]["hard"]), (case, env)


@pytest.mark.parametrize("direct", [True,False])
def test_product_fixture_requires_review_before_supervisor_relock(project,direct):
    first, module = admitted_project(project)
    test = project/"tests/acceptance/p01_scan/test_scan.py"
    test.parent.mkdir(parents=True,exist_ok=True)
    test.write_text("def test_scan(): pass\n")
    oracle = project/"oracles"
    oracle.mkdir()
    (oracle/"first.json").write_text("[]")
    lock = ("testlock","--phase","01","--write","--fixture","oracles")
    assert phase(project,*lock)[0] == 0
    commit(project)
    code,env=phase(project,"wave-start","01","1")
    assert code == 0
    base=env["data"]["base"]
    def g(*args):
        return subprocess.check_output(["git","-c","user.name=t","-c","user.email=t@e",*args],cwd=project,text=True).strip()
    integration = env["data"]["integration_branch"]
    if not direct:
        g("switch","-q",integration)
    (oracle/"helper.py").write_text("def run(): return 3\n")
    if direct:
        assert phase(project,*lock,"--relock","--dec","DEC-001")[0] == 0
        commit(project)
        assert phase(project,"wave-start","01","1","--restart")[0] == 1
    else:
        g("add","oracles/helper.py")
        g("commit","-qm","new fixture in product scope")
    tip = g("rev-parse","HEAD")
    if not direct:
        g("switch","-q","main")
    code,env=phase(project,"dedup-audit","01-01","--base",base,"--candidate",tip,"--driver","codex")
    assert code == 0 and any(r["symbol"]=="run" for r in env["data"]["inventory"]),env
    if not direct:
        assert phase(project,"wave-accept","01","1","--candidate",tip)[0] == 1
        record_clean_fixture_review(project,env["data"])
        assert phase(project,"wave-accept","01","1","--candidate",tip)[0] == 0
        assert phase(project,*lock,"--relock","--dec","DEC-001")[0] == 0
        commit(project)
        assert phase(project,"wave-start","01","2")[0] == 0


def test_unparseable_python_and_unusual_git_names_need_review(project):
    planned(project)
    commit(project)
    def head():
        return subprocess.check_output(["git","rev-parse","HEAD"],cwd=project,text=True).strip()
    base = head()
    names = ["docs/back\\slash.md","docs/embedded\nnewline.md","docs/embedded\rreturn.md","src/widget/template.py"]
    for path in names:
        (project/path).write_text("def {{name}}(): pass\n")
    commit(project)
    code, env = phase(project,"dedup-audit","01-01","--base",base,"--candidate",head(),"--driver","codex")
    assert code == 0, env
    assert {i["path"] for i in env["data"]["inventory"] if i["symbol"]=="<file>"} == set(names)
    assert env["data"]["run"]


def test_audit_inventories_deep_python_expression(project):
    planned(project)
    commit(project)
    def head():
        return subprocess.check_output(["git","rev-parse","HEAD"],cwd=project,text=True).strip()
    base = head()
    (project/"src/widget/deep.py").write_text("def outer():\n    def inner():\n        return " +
                                             " + ".join(["'a'"]*1200) + "\n    return inner()\n")
    commit(project)
    code, env = phase(project,"dedup-audit","01-01","--base",base,"--candidate",head(),"--driver","codex")
    assert code == 0, env
    assert {i["symbol"] for i in env["data"]["inventory"]} == {"<module>","outer","outer.inner"}


def test_phase_entry_uses_custom_commit_checks_destination(tmp_path):
    dest = "automation/commit checks"
    root = new_project(tmp_path, commit_checks_dest=dest)
    build_widget_package(root)
    script = root / dest / "scripts/install.py"
    assert tool(root, script=script)[0] == 0
    assert phase(root, "setup")[0] == 0
    assert phase(root, "init", "--phase", "1")[0] == 0
    code, status = phase(root, "status")
    assert code == 0 and status["data"]["readiness"]["hook"]["state"] == "managed", status
    code, advanced = phase(root, "advance", "--to", "context_approved")
    assert code == 0, advanced



@pytest.mark.parametrize("stale_decision", [False, True])
def test_recorded_owner_override_replays_cross_phase_rename(project, stale_decision):
    first, module = admitted_project(project)

    def git(*args):
        return subprocess.check_output(
            ["git", "-c", "user.name=t", "-c", "user.email=t@e", *args], cwd=project, text=True
        ).strip()

    foreign = project / ".planning/phases/02-dupes"
    foreign.mkdir()
    before, after = foreign / "02-OLD-NOTES.md", foreign / "02-NOTES.md"
    protected = foreign / "02-TESTLOCK.json"
    locked_plan = foreign / "02-01-PLAN.md"
    locked_plan.write_text("# Another phase's approved plan\n")
    before.write_text("# Existing planning notes\n")
    protected.write_text("{}\n")
    commit(project)
    base = git("rev-parse", "HEAD")
    start = ("wave-start", "01", "1")
    code, admitted = phase(project, *start)
    assert code == 0, admitted
    integration = admitted["data"]["integration_branch"]
    git("switch", "-q", integration)
    git("mv", str(before), str(after))
    register = project / ".planning/DECISIONS.md"
    dec = "DEC-002"
    module.write_text("def run():\n    return 2\n")
    git("add", str(module))
    git("commit", "-qm", "candidate with cross-phase rename")
    tip = git("rev-parse", "HEAD")
    git("switch", "-q", "main")
    args = ("wave-accept", "01", "1", "--candidate", tip)
    override = ("--override", "--dec", dec)
    accept_path = first.parent / "01-EVIDENCE/dedup/waves/1"
    code, default = phase(project, *args)
    assert code == 1 and "supervisor-owned planning input" in default["error"]["message"], default
    assert git("rev-parse", "main") == base and not list(accept_path.glob("*/accepted.json"))
    propose = ("--propose-override",)
    code, absent = phase(project, *args, *propose)
    assert code == 1 and any(reason in absent["error"]["message"]
                             for reason in ("missing packet", "no audit exists")), absent
    audit = ("dedup-audit", "01-01", "--base", base, "--driver", "codex")
    assert phase(project, *audit, "--candidate", tip)[0] == 0
    code, missing_scope = phase(project, *args, "--override", "--dec", "DEC-001")
    assert code == 1 and "does not approve this exact refusal" in missing_scope["error"]["message"], missing_scope
    code, proposal = phase(project, *args, *propose)
    assert code == 0 and git("rev-parse", "main") == base, proposal
    marker = proposal["data"]["proposal"]["scope"]
    assert phase(project, *args, "--override")[0] == 1
    assert phase(project, *args, "--override", "--dec", "DEC-999")[0] == 1
    assert phase(project, "wave-accept", "01", "1", "--candidate", base, *override)[0] == 1
    git("switch", "-q", integration)
    register.write_text(register.read_text() + f"| {dec} | Owner approves this planning-file rename | {marker} |\n")
    git("add", str(register))
    git("commit", "-qm", "record the decision scope")
    tip = git("rev-parse", "HEAD")
    git("switch", "-q", "main")
    args = ("wave-accept", "01", "1", "--candidate", tip)
    assert phase(project, *audit, "--candidate", tip, "--round", "2")[0] == 0
    git("switch", "-q", integration)
    if stale_decision:
        module.write_text("def run():\n    return 33\n")
        git("add", str(module))
        git("commit", "-qm", "change product after the scoped decision")
        moved = git("rev-parse", "HEAD")
        git("switch", "-q", "main")
        assert phase(project, *audit, "--candidate", moved, "--round", "3")[0] == 0
        on_moved = ("wave-accept", "01", "1", "--candidate", moved)
        code, stale = phase(project, *on_moved, *override)
        assert code == 1 and "does not approve this exact refusal" in stale["error"]["message"], stale
        assert git("rev-parse", "main") == base
        return
    protected.write_text('{"phase":"02"}\n')
    git("add", str(protected))
    git("commit", "-qm", "change protected test lock")
    unsafe = git("rev-parse", "HEAD")
    git("switch", "-q", "main")
    code, rejected = phase(project, "wave-accept", "01", "1", "--candidate", unsafe, *override)
    assert code == 1 and "02-TESTLOCK.json" in rejected["error"]["message"], rejected
    assert git("rev-parse", "main") == base
    git("update-ref", "refs/heads/" + integration, tip, unsafe)
    git("switch", "-q", integration)
    git("mv", str(locked_plan), str(foreign / "retired.md"))
    git("commit", "-qm", "rename a protected plan")
    unsafe = git("rev-parse", "HEAD")
    git("switch", "-q", "main")
    code, rejected = phase(project, "wave-accept", "01", "1", "--candidate", unsafe, *override)
    assert code == 1 and "02-01-PLAN.md" in rejected["error"]["message"], rejected
    git("update-ref", "refs/heads/" + integration, tip, unsafe)
    code, accepted = phase(project, *args, *override)
    assert code == 0, accepted
    assert git("rev-parse", "main") == tip
    data = accepted["data"]
    retained = data["override"]
    assert retained["decision"] == dec and len(retained["decision_sha256"]) == 64
    assert retained["scope"] == marker
    finding, = retained["findings"]
    assert finding["from"] == before.relative_to(project).as_posix()
    assert finding["to"] == after.relative_to(project).as_posix()
    assert data["tracks"] == {"01-01": tip} and set(data["audits"]) == {"01-01"}
    receipt, = accept_path.glob("*/accepted.json")
    raw = receipt.read_bytes()
    receipt.unlink()
    assert phase(project, *args, *override)[0] == 0 and receipt.read_bytes() == raw
    data["override"]["decision_sha256"] = "0" * 64
    receipt.write_text(json.dumps(data))
    code, stale = phase(project, "wave-start", "01", "2")
    assert code == 1 and "override evidence changed" in stale["error"]["message"], stale
    receipt.write_bytes(raw)
    code, next_wave = phase(project, "wave-start", "01", "2")
    assert code == 0, next_wave
    git("switch", "-q", next_wave["data"]["integration_branch"])
    module.write_text("def run():\n    return 3\n")
    git("add", str(module))
    git("commit", "-qm", "successor candidate")
    successor = git("rev-parse", "HEAD")
    git("switch", "-q", "main")
    successor_args = ("wave-accept", "01", "2", "--candidate", successor)
    code, missing = phase(project, *successor_args)
    assert code == 1 and any(reason in missing["error"]["message"]
                             for reason in ("missing packet", "no audit exists")), missing
    assert phase(project, "dedup-audit", "01-02", "--base", tip, "--candidate", successor, "--driver", "codex")[0] == 0
    assert phase(project, *successor_args)[0] == 0
    assert git("rev-parse", "main") == successor



def test_wave_replays_a_legacy_planning_rename_receipt(project):
    first, _ = admitted_project(project)

    def git(*args):
        return subprocess.check_output(
            ["git", "-c", "user.name=t", "-c", "user.email=t@e", *args], cwd=project, text=True
        ).strip()

    note = first.parent / "01-ROOT-NOTE.md"
    note.write_text("# Older planning material\n")
    git("add", str(note))
    git("commit", "-qm", "old planning note")
    base = git("rev-parse", "HEAD")
    code, admitted = phase(project, "wave-start", "01", "1")
    assert code == 0, admitted
    git("switch", "-q", admitted["data"]["integration_branch"])
    evidence = first.parent / "01-EVIDENCE"
    git("mv", str(note), str(evidence / note.name))
    git("commit", "-qm", "rename accepted by the previous planning check")
    tip = git("rev-parse", "HEAD")
    git("switch", "-q", "main")
    code, audit = phase(project, "dedup-audit", "01-01", "--base", base, "--candidate", tip, "--driver", "codex")
    assert code == 0 and not audit["data"]["inventory"], audit
    code, refused = phase(project, "wave-accept", "01", "1", "--candidate", tip)
    assert code == 1 and "01-ROOT-NOTE.md" in refused["error"]["message"], refused
    # A previous version stored a successful acceptance after checking only the rename destination.
    folder, = (evidence / "dedup/waves/1").glob("*/admitted.json")
    (folder.parent / "accepted.json").write_text(json.dumps(
        dict(version=1, phase="01", wave=1, ref=admitted["data"]["ref"], base=base,
             candidate=tip, tracks={"01-01": tip}, audits={"01-01": audit["data"]["packet_sha256"]})))
    git("merge", "--ff-only", tip)
    code, successor = phase(project, "wave-start", "01", "2")
    assert code == 0, successor


def test_ontology_search_receipt_and_stale_evidence(project):
    import hashlib
    import runpy

    sync_index_fixture_settings(project, "docs/components", require_search=True)
    catalogue = project / "docs/components/COMPONENTS.md"
    catalogue.write_text(
        "# Widget\n\n"
        "### widget.scan\n- does: Enumerate source entries.\n- verbs: enumerate entries\n"
        "- status: canonical\n- modules: src/widget/__init__.py\n\n"
        "### widget.job\n- does: Create a queued render.\n- verbs: start render\n"
        "- status: canonical\n- modules: src/widget/job.py\n"
    )
    source = project / "src/widget/job.py"
    source.write_text("def queue_render():\n    pass\n")
    scanner = project / "src/widget/scanner.rs"
    scanner.write_text("fn scan() {}\n")
    (project / "src/widget/support.rs").write_text("fn support() {}\n")

    def wire(value):
        return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()

    # These two fixture sources remain in the ontology census and its stale-evidence checks.
    # The fixture owner approves their exact bytes outside the Python component assignments.
    rows = []
    for name, body in [("scanner", b"fn scan() {}\n"), ("support", b"fn support() {}\n")]:
        path = f"src/widget/{name}.rs"
        assert (project / path).read_bytes() == body
        inventory = [[path, hashlib.sha256(body).hexdigest()]]
        row = dict(root=path, reason="Rust ontology evidence", inventory_sha256=hashlib.sha256(wire(inventory)).hexdigest())
        ruling = wire(dict(row, version=1, decision="exclude", owner="fixture owner"))
        row.update(ruling=f"review/{name}.json", ruling_sha256=hashlib.sha256(ruling).hexdigest())
        (project / "review").mkdir(exist_ok=True)
        (project / row["ruling"]).write_bytes(ruling)
        rows.append(row)
    scope = wire(dict(version=1, exclusions=rows))
    (catalogue.parent / "scope.json").write_bytes(scope)
    commit(project)
    git_in(project, "config", "--local", "devtools.componentScopeApproval",
           json.dumps(dict(owner="fixture owner", scope_sha256=hashlib.sha256(scope).hexdigest())))

    def verify_catalog():
        assert run_index(project, "write").returncode == 0
        cases = [dict(component=key, positive=phrase, negative="rotate bitmap") for key, phrase in
                 [("widget.scan", "enumerate entries"), ("widget.job", "start render")]]
        args = [sys.executable, INDEX, "workflow-check", "--workflow", "phase", "--target", "01", "--verify-stdin"]
        result = subprocess.run(args, cwd=project, input=wire(dict(version=1, cases=cases)), capture_output=True)
        assert result.returncode == 0 and json.loads(result.stdout)["cause"] == "verified", result.stdout + result.stderr

    verify_catalog()
    commit(project)
    head = git_in(project, "rev-parse", "HEAD")
    file = project / "snapshot.json"
    facts = {"format": "devtools-facts/1", "revision": head, "facts": {
        "component_is_listed": [{"component": "widget.job"}, {"component": "widget.scan"}],
        "component_has_module": [{"component": "widget.job", "path": "src/widget/job.py"},
                                 {"component": "widget.scan", "path": "src/widget/__init__.py"}],
    }}
    review = b"Synthetic review artifact for the public fixture."
    review_sha = hashlib.sha256(review).hexdigest()
    mapping = {
        "id": "r1", "responsibility": "dispatch.inventory", "relation": "delegates",
        "assertion": "Dispatch inventory enumeration to the scanner.",
        "components": ["widget.job", "widget.scan"], "ruling": "review-1",
        "author": "fixture author", "reviewer": "fixture reviewer", "review_sha256": review_sha,
        "evidence": [{"path": path.relative_to(project).as_posix(), "start": 1, "end": 1,
                      "sha256": hashlib.sha256(path.read_bytes()).hexdigest()} for path in (source, scanner)],
    }
    build = runpy.run_path(str(ROOT / "skills/components/scripts/ontology_snapshot.py"))
    data = build["snapshot"](project, json.dumps(facts).encode(), [mapping], ["src"], None,
                             {review_sha: review}, manual={"src/widget/scanner.rs": "widget.scan"})
    build["check_current"](data)
    file.write_text(json.dumps(data))
    result = run_index(project, "search", "--ontology", file.name, "--record", "dispatch.inventory")
    assert result.returncode == 0, result.stderr
    assert "component widget.job" in result.stdout and "component widget.scan" in result.stdout
    assert "delegates widget.job -> widget.scan" in result.stdout
    assert "1 unsupported or unresolved paths" in result.stdout
    enhanced = result.stdout.split("receipt: ")[-1].strip()
    receipt_dir = project / "docs/components/receipts"
    binding = json.loads((receipt_dir / f"{enhanced}.json").read_text())["ontology"]
    assert binding["path"] == file.name and binding["mappings"] == ["r1"]
    for exact_id in ("r1", "widget.scan"):
        exact = run_index(project, "search", "--ontology", file.name, exact_id)
        assert exact.returncode == 0 and "delegates widget.job -> widget.scan" in exact.stdout
    missing = run_index(project, "search", "--ontology", file.name, "unrelated-id")
    assert missing.returncode == 0 and "ontology abstains" in missing.stdout

    result = run_index(project, "search", "--record", "enumerate entries")
    assert result.returncode == 0, result.stderr
    legacy = result.stdout.split("receipt: ")[-1].strip()
    assert "ontology" not in json.loads((receipt_dir / f"{legacy}.json").read_text())
    before = run_index(project, "facts", "--search")
    assert before.returncode == 0, before.stderr
    eligible = json.loads(before.stdout)["comparisons"][0]["head"]["eligible"]
    assert {"receipt": enhanced} in eligible and {"receipt": legacy} in eligible

    (project / "src/widget/extra.py").write_text("def unrelated():\n    pass\n")
    unrelated = run_index(project, "facts", "--search")
    assert unrelated.returncode == 0, unrelated.stderr
    assert json.loads(unrelated.stdout)["comparisons"][0]["head"]["eligible"] == eligible
    (project / "src/widget/extra.py").unlink()
    scanner.write_text("fn renamed() {}\n")
    changed_scanner = run_index(project, "facts", "--search")
    assert changed_scanner.returncode == 0, changed_scanner.stderr
    assert json.loads(changed_scanner.stdout)["comparisons"][0]["head"]["eligible"] == [{"receipt": legacy}]
    scanner.write_text("fn scan() {}\n")

    data["mappings"]["r1"]["state"] = "stale"
    file.write_text(json.dumps(data))
    result = run_index(project, "search", "--ontology", file.name, "dispatch.inventory")
    assert result.returncode == 0, result.stderr
    assert "ontology abstains" in result.stdout and "1 stale mappings" in result.stdout
    after = run_index(project, "facts", "--search")
    assert after.returncode == 0, after.stderr
    assert json.loads(after.stdout)["comparisons"][0]["head"]["eligible"] == [{"receipt": legacy}]
    data["mappings"]["r1"]["state"] = "active"
    file.write_text(json.dumps(data))
    source.write_text("def unrelated():\n    pass\n")
    changed = run_index(project, "facts", "--search")
    assert changed.returncode == 0, changed.stderr
    assert json.loads(changed.stdout)["comparisons"][0]["head"]["eligible"] == [{"receipt": legacy}]
    verify_catalog()
    result = run_index(project, "search", "--ontology", file.name, "dispatch.inventory")
    assert result.returncode == 2 and "clean current Git view" in result.stderr

    source.write_text("def queue_render():\n    pass\n")
    scanner.write_text("fn renamed() {}\n")
    git_in(project, "add", file.name, scanner.relative_to(project).as_posix(),
           receipt_dir.relative_to(project).as_posix())
    staged = run_index(project, "facts", "--search", "--staged")
    assert staged.returncode == 0, staged.stderr
    assert json.loads(staged.stdout)["comparisons"][0]["head"]["eligible"] == [{"receipt": legacy}]
    git_in(project, "commit", "-m", "Edit cited Rust source")
    cumulative = run_index(project, "facts", "--search", "--range", f"{head}..HEAD")
    assert cumulative.returncode == 0, cumulative.stderr
    assert json.loads(cumulative.stdout)["comparisons"][0]["head"]["eligible"] == [{"receipt": legacy}]


def test_required_panel_dedup_refuses_legacy_review(project):
    planned(project)
    commit(project)
    base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=project, text=True).strip()
    (project / "src/widget/panel_audit.py").write_text("def checked():\n    return 1\n")
    commit(project)
    tip = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=project, text=True).strip()
    config = project / ".devtools/review_tool.settings.json"
    config.parent.mkdir(exist_ok=True)
    config.write_text('{"panel_policy":"required"}')
    args = ("dedup-audit", "01-01", "--base", base, "--candidate", tip, "--driver", "codex")
    code, env = phase(project, *args)
    assert code == 0, env
    data = env["data"]
    assert data["inventory"]
    assert data["run"][2] == "panel-prepare"
    prepared = subprocess.run(data["run"], cwd=project, capture_output=True, text=True)
    assert prepared.returncode == 0, prepared.stderr
    digest = json.loads(prepared.stdout)["packet_sha256"]
    assert digest != data["packet_sha256"]
    record_clean_fixture_review(project, data)
    receipt = project / data["folder"] / "review/panel-round.json"
    receipt.write_text(json.dumps({"round_id": "absent", "packet_sha256": digest}))
    code, result = phase(project, "check", "--dedup", "01-01")
    assert code == 1 and "safety_state_unavailable" in json.dumps(result)


# PR #133 review round 2 (pr-133-r2): F1, F8, F6, F12.

def test_owner_override_does_not_waive_a_product_file_named_like_a_lock(project):
    """pr-133-r2 F1: only a TESTLOCK directly inside a phase folder counts as a test lock."""
    first, _ = admitted_project(project)
    accept_plain_wave(project, "1", "01-01")
    accept_plain_wave(project, "2", "01-02")
    (project / "src/widget/01-TESTLOCK.json").write_text('{"phase": "01"}\n')
    commit(project)
    code, env = phase(project, "advance", "--to", "implemented", "--override", "DEC-001")
    assert code == 1 and "dedup: phase branch moved after reviewed integration" in env["data"]["hard"], env


@pytest.mark.parametrize("content", ["[]\n", '{"phase": "01", "files": null}\n',
                                     '{"phase": "01", "files": {}, "fixtures": []}\n'])
def test_malformed_active_lock_is_a_check_failure(project, content):
    """pr-133-r2 F8: a lock that is not an object, or has non-object maps, fails the check cleanly."""
    first = planned(project)
    test = project / "tests/acceptance/p01_scan/test_scan.py"
    test.parent.mkdir(parents=True, exist_ok=True)
    test.write_text("def test_lists_files(): pass\n")
    first.with_name("01-TESTLOCK.json").write_text(content)
    code, env = phase(project, "check", "--testlock", "01")
    assert env.get("error", {}).get("code") != "INTERNAL", env
    assert code == 1, json.dumps(env)
    assert any("malformed lock" in m for m in messages(env)), env


def load_phase_tool():
    spec = importlib.util.spec_from_file_location("phase_tool_r2", ROOT / "skills/phase/process-phase/scripts/phase_tool.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize(("fence", "inner"), [("~~~~", "~~~"), ("````", "```"), ("```", "~~~"), ("~~~", "```")])
def test_reuse_fields_follow_commonmark_fence_rules(fence, inner):
    """pr-133-r2 F6: a fence closes only on the same character, at least as long as the opener."""
    text = (f"## Reuse\nsearched: real\n{fence}markdown\n{inner}\nsearched: example\n{inner}\n{fence}\n"
            "external: none checked\nnew_component: x.y because none\n\n## Tasks\n")
    fields = load_phase_tool().plan_reuse_fields(text)
    assert fields["searched"] == ["real"], fields
    assert fields["external"] == ["none checked"], fields


def test_search_receipt_version_must_be_an_integer(project):
    """pr-133-r2 F12: "version": true is not version 1."""
    plan = planned(project)
    commit(project)
    index_settings(project, require_search=True)
    receipts = project / "docs/components/receipts"
    receipts.mkdir(parents=True, exist_ok=True)
    (receipts / "boolean-version.json").write_text(json.dumps({"id": "boolean-version", "version": True}))
    plan.write_text(plan.read_text().replace('"scan walk list files" (scripts/components_index.py search)',
                                             "boolean-version"))
    code, env = phase(project, "check", "--plan", str(plan))
    assert code == 1 and any("invalid search receipt: boolean-version" in m for m in messages(env)), env


def progress_files(root):
    """Include untracked notes, new files and links when checking a refusal."""
    return {p.relative_to(root): p.readlink() if p.is_symlink() else p.read_bytes()
            for p in root.rglob("*") if ".git" not in p.relative_to(root).parts and (p.is_symlink() or p.is_file())}


def progress_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fixture_effect(key, phase):
    return dict(id=key, phase=phase, kind="live-effect", observations=["effect", "outputs"])


def fixture_objectives(*goals):
    clauses = {key: goal for key, phase, goal in goals}
    outcomes = [dict(fixture_effect(key, phase), clause=key, behavior=goal) for key, phase, goal in goals]
    return "dvt-objectives " + json.dumps(dict(version=1, revision="example-1", clauses=clauses, outcomes=outcomes))


def fixture_proof(key, phase, path, requirement, command, entry="files"):
    row = dict(fixture_effect(key, phase), path=path, entry=entry, requirement=requirement, command=command)
    return "dvt-proof " + json.dumps(dict(version=2, rows=[row]))


def bind_fixture_proof(spec, receipt, source, proof):
    """Bind only the declarations authored for this initial approval."""
    spec.write_text(spec.read_text() + proof + "\n")
    receipt.update(format="milestone-phase/3", spec_sha256=progress_digest(spec),
                   objectives_sha256=hashlib.sha256(source.encode()).hexdigest(),
                   proof_sha256=hashlib.sha256(proof.encode()).hexdigest())


class ProgressProject:
    """Only the copied installation and a disposable Git project are visible to the commands."""

    def __init__(self, tmp_path, side, workflow, *, objectives=False):
        self.objectives = objectives
        self.plugin = tmp_path / "offline cache" / side
        shutil.copytree(ROOT / "plugins" / side, self.plugin)
        self.root = tmp_path / "new project"
        self.root.mkdir()
        self.env = dict(PATH=git_path(tmp_path), HOME=str(tmp_path), DVT_PYTHON=sys.executable,
                        PYTHONDONTWRITEBYTECODE="1", GIT_CONFIG_NOSYSTEM="1")
        git_in(self.root, "init", "-q", "-b", "main")
        # Background maintenance after a commit removes object folders while progress_files reads them.
        git_in(self.root, "config", "maintenance.auto", "false")
        git_in(self.root, "config", "gc.auto", "0")
        config = self.root / ".devtools"
        config.mkdir()
        (config / "gnd-adoption.json").write_text('{"version":1,"mode":"legacy"}')
        self.routing = config / "workflow-routing.json"
        self.routing.write_text(json.dumps(dict(version=1, workflow=workflow,
                                                delivery=dict(codex="plugin", claude="plugin"),
                                                providers=dict(codex=side, claude=side))))
        self.settings = config / "phase_tool.settings.json"
        self.settings.write_text('{"planning_dir":"my plans"}')
        self.planning = self.root / "my plans"
        self.planning.mkdir()
        (self.planning / "PROJECT.md").write_text("# Example project\n")
        from test_ontology_admission import verify_entry_fixture
        verify_entry_fixture(self.root, self.plugin / "skills/components/scripts", workflow=workflow)
        commit(self.root)
        self.project = git_in(self.root, "rev-parse", "HEAD")
        git_in(self.root, "switch", "-qc", "topic/work")

    def run(self, *args, error=None, code=1, entry="process-phase", message=None, private=None):
        before = progress_files(self.root) if error else None
        result = subprocess.run([self.plugin / "bin/dvt-python",
                                 self.plugin / f"skills/{entry}/scripts/phase_tool.py",
                                 "--format", "json", *args], env=self.env, cwd=self.root,
                                capture_output=True, text=True, input=json.dumps(private) if private else "")
        for value in (private or {}).values():
            if value:
                assert value not in result.stdout + result.stderr
        reply = json.loads(result.stdout)
        if error:
            assert result.returncode == code and not reply["ok"], reply
            if isinstance(error, re.Pattern):
                assert error.search(reply["error"]["message"]), reply
            else:
                assert reply["error"]["code"] == error, reply
            assert progress_files(self.root) == before
            if message:
                assert message in reply["error"]["message"], reply
        else:
            assert result.returncode == 0 and reply["ok"], reply
        assert reply["tool"] == "phase_tool." + args[0]
        return reply["data"]

    def prove_index(self, name="reader", **modules):
        """Give each named component its module, if it has none yet, and refresh the pages and proof."""
        from test_ontology_admission import verify_index_fixture

        catalog = self.root / "docs/components/COMPONENTS.md"
        for key, (does, module) in modules.items():
            if f"### demo.{key}\n" not in catalog.read_text():
                with catalog.open("a") as stream:
                    stream.write(entry(f"demo.{key}", does, module))
        workflow = json.loads(self.routing.read_text())["workflow"]
        verify_index_fixture(self.root, self.plugin / "skills/components/scripts", workflow=workflow,
                             target="01" if workflow == "phase" else f"{name}/phase-01")

    def unit(self, action, name="reader", phase="phase-1", harness="codex", expect=None, **options):
        return self.run("milestone", action, "--name", name, "--phase", phase, "--harness", harness,
                        *(["--expect", expect] if expect else []), **options)

    def move(self, action, name="reader", **options):
        token = self.unit("status", name)["token"]
        reply = self.unit(action, name, expect=token, **options)
        commit(self.root)
        return reply

    def legacy_start(self, name="reader", phase="phase-1"):
        """Seed a historical /1 checkpoint, then replay it with the caller's installation."""
        with prior_progress_writer(self):
            status = self.unit("status", name, phase)
            assert status["status"] == "ready" and "verification" not in status
            self.seed_start(status)
        return self.unit("status", name, phase)

    def seed_start(self, status):
        fields = ("project", "planning_dir", "milestone", "phase", "head", "approval_sha256")
        checkpoint = dict({k: status[k] for k in fields}, action="start", previous=None)
        (self.root / status["checkpoint"]).write_text(json.dumps(checkpoint, sort_keys=True, indent=2) + "\n")
        commit(self.root)

    def record(self, name, scope, number, command, files, exit_code="0", output=None):
        home = self.planning / "milestones" / name
        record = home / f"{number:03d}-{scope}.md"
        references = "".join(f"  - path: {p.relative_to(self.root)}\n    sha256: {progress_digest(p)}\n" for p in files)
        output = output or ("Approved the plan" if scope == "plan" else files[-1].read_text().strip())
        cadence = "" if scope == "plan" else f"""  output: {json.dumps(output)}
slow_cadence:
  command: "pytest tests"
  trigger: "at milestone close"
  reason: "the phase checks only Git"
"""
        record.write_text(f"""---
milestone: {name}
station: "{scope}"
skill: process-milestone
scope: {scope}
date: 2026-01-01
gate:
  command: "{command}"
  exit: {exit_code}
{cadence}evidence:
{references}---

# Claim

{command}

## Gate output (verbatim)

    {output}

## Boundary

Only the fixture repository was checked.

## Open questions

None.

## Refactoring review

None needed for a Git observation.
""")
        return record

    def decide(self, notes, receipt):
        fields = {k: receipt[k] for k in ("project", "planning_dir", "milestone", "phase", "plan_sha256", "spec_sha256")}
        if receipt["decision"] == "delegated (auto=true) approved":
            intake = notes / "auto-intake.md"
            grant = dict(fields, scope="spec", decision="owner delegated (auto=true)")
            intake.write_text("Authorized only for this spec.\n\ndvt-decision " + json.dumps(grant) + "\n")
            receipt["delegation_sha256"] = progress_digest(intake)
        ruling = notes / (receipt["phase"] + "-ruling.md")
        decision = dict(fields, scope="spec", decision=receipt["decision"], hook_exception=receipt["hook_exception"],
                        delegation_sha256=receipt["delegation_sha256"])
        ruling.write_text("Spec ruling.\n\ndvt-decision " + json.dumps(decision) + "\n")
        receipt["ruling_sha256"] = progress_digest(ruling)

    def review_plan(self, plan, driver):
        """Commit the draft, then retain a real installed brief and an offline answer."""
        from test_review_tool import fixture_round, plan_selection
        plan.write_text(plan.read_text() + plan_selection(driver))
        commit(self.root)
        fixture_round(self, plan.parent / "reviews/plan-r1", files=[plan], driver=driver, subject="plan")

    def amendment(self, plan, gate):
        reviewed = json.loads((plan.parent / "reviews/plan-r1/brief.json").read_bytes())["files"][0]["sha256"]
        delta = dict(reviewed=reviewed, ruled=progress_digest(plan), reason="Retain the first check under revised scope")
        gate.write_text(gate.read_text() + "dvt-plan-delta " + json.dumps(delta) + "\n")

    def prepare(self, name="reader", delegated=False, acceptance=None, execution=None, verification=None, close=None,
                *, unmarked=False, handoff=False):
        # Without verification this fixture writes a historical milestone-phase/1 approval.
        with prior_progress_writer(self) if verification is None else nullcontext():
            return self._prepare(name, delegated, acceptance, execution, verification, close,
                                 unmarked=unmarked, handoff=handoff)

    def _prepare(self, name, delegated, acceptance, execution, verification, close, *, unmarked, handoff):
        notes = self.planning / "milestones" / name / "notes"
        notes.mkdir(parents=True)
        plan = notes / f"{name}-plan.md"
        plan.write_text("# Plan\n## 4. Phase 1\nO1 Read Git state\n### Phase 2\nO2 Report changes\n")
        if not unmarked:
            core = dict(version=1, outcome="Read Git state", core=["phase-1"], requirement="REQ-1",
                        command=FOCUSED, expected="true", checkpoint="first focused run")
            plan.write_text(plan.read_text() + "dvt-mvp " + json.dumps(core) + "\n")
            if close is None:
                close = dict(CLOSE, phases=["phase-1", "phase-2"])
        if close is not None:
            plan.write_text(plan.read_text() + "dvt-close " + json.dumps(close) + "\n")
        if not unmarked:
            if self.objectives:
                source = fixture_objectives(("O1", "phase-1", "Read Git state"))
                plan.write_text(plan.read_text() + source + "\n")
            self.review_plan(plan, (verification or {}).get("driver", "codex"))
        command = f"ruling: owner approved {plan.relative_to(self.root)} sha256 {progress_digest(plan)}"
        gate = self.record(name, "plan", 1, command, [plan], '"n/a -- ruling"')
        spec = notes / "phase-1-spec.md"
        spec.write_text("# Phase 1\nO1 covers REQ-1\n```sh\ngit rev-parse --is-inside-work-tree\n```\n")
        receipt = dict(format="milestone-phase/1", project=self.project, planning_dir="my plans",
                       milestone=name, phase="phase-1", branch="topic/work", base_branch="main",
                       project_sha256=progress_digest(self.planning / "PROJECT.md"),
                       plan_sha256=progress_digest(plan), plan_record=gate.name, plan_record_sha256=progress_digest(gate),
                       spec_sha256=progress_digest(spec),
                       decision="delegated (auto=true) approved" if delegated else "owner approved",
                       delegation_sha256=None,
                       hook_exception="owner approved", previous=None, dependencies={}, paths=[f"src/{name}.py"],
                       obligations={"O1": ["REQ-1"]}, requirements={"REQ-1": "git rev-parse --is-inside-work-tree"})
        if handoff:
            spec.write_text(spec.read_text() + "O1 covers driver\n" + DRIVER_CHECK + "\n" + HANDOFF)
            receipt["requirements"]["driver"] = DRIVER_CHECK
            receipt["obligations"]["O1"].append("driver")
        if verification:
            spec.write_text(spec.read_text() + "dvt-verification " + json.dumps(verification) + "\n")
            receipt.update(format="milestone-phase/2", verification=verification, spec_sha256=progress_digest(spec))
            if self.objectives and not unmarked:
                proof = fixture_proof("O1", "phase-1", f"src/{name}.py", "REQ-1", FOCUSED, name)
                bind_fixture_proof(spec, receipt, source, proof)
        if acceptance is not None:
            spec.write_text(spec.read_text() + "dvt-acceptance " + json.dumps(acceptance) + "\n")
            receipt.update(acceptance=acceptance, spec_sha256=progress_digest(spec))
        if execution is not None:
            spec.write_text(spec.read_text() + "dvt-execution " + json.dumps(execution) + "\n")
            paths = sorted({path for wave in execution["waves"] for track in wave for path in track["paths"]})
            receipt.update(execution=execution, paths=paths, spec_sha256=progress_digest(spec))
        self.decide(notes, receipt)
        if delegated:
            commit(self.root)  # adopt existing committed notes by a separate explicit receipt
        (notes / "phase-1-approval.json").write_text(json.dumps(receipt))
        commit(self.root)
        return notes

    def finish(self, notes, number=2, phase="phase-1"):
        command = "git rev-parse --is-inside-work-tree" if phase == "phase-1" else "git rev-parse --is-bare-repository"
        evidence = notes.parent / "evidence" / phase / "git.txt"
        evidence.parent.mkdir(parents=True, exist_ok=True)
        evidence.write_text(git_in(self.root, *command.split()[1:]) + "\n")
        return self.record(notes.parent.name, phase, number, command, [
            notes / f"{phase}-spec.md", notes / f"{phase}-approval.json", notes / f"{phase}-progress.json", evidence])

    def successor(self, notes, record, number=2, template=None):
        prior = template or json.loads((notes / "phase-1-approval.json").read_bytes())
        with prior_progress_writer(self) if prior["format"] == "milestone-phase/1" else nullcontext():
            return self._successor(notes, record, number, prior)

    def _successor(self, notes, record, number, prior):
        phase = f"phase-{number}"
        spec = notes / f"{phase}-spec.md"
        spec.write_text(f"# {phase}\nO2 REQ-2\ngit rev-parse --is-bare-repository\n")
        plan_record = sorted(notes.parent.glob("???-plan.md"))[-1]
        successor = dict(prior, phase=phase, dependencies={record.stem[4:]: progress_digest(record)},
                         previous=None, spec_sha256=progress_digest(spec), branch=git_in(self.root, "branch", "--show-current"),
                         plan_sha256=progress_digest(notes / "reader-plan.md"), plan_record=plan_record.name,
                         plan_record_sha256=progress_digest(plan_record), project_sha256=progress_digest(self.planning / "PROJECT.md"),
                         requirements={"REQ-2": "git rev-parse --is-bare-repository"}, obligations={"O2": ["REQ-2"]})
        self.decide(notes, successor)
        (notes / f"{phase}-approval.json").write_text(json.dumps(successor))
        commit(self.root)
        return successor


@pytest.mark.parametrize("side", ["dvtm"])
@pytest.mark.parametrize("workflow", ["phase", "milestone"])
def test_plugin_activation(tmp_path, side, workflow):
    p = ProgressProject(tmp_path, side, workflow, objectives=True)
    tool = p.plugin / "skills/process-phase/scripts/phase_tool.py"
    version = json.loads((p.plugin / ".claude-plugin/plugin.json").read_text())["version"]
    selected = f"{side}@{version}"

    def invoke(pin, *args, code=0):
        result = subprocess.run([p.plugin / "bin/dvt-python", tool, "--format", "json",
                                 "--expect-plugin", pin, *args], cwd=p.root, env=p.env,
                                capture_output=True, text=True)
        assert result.returncode == code, (result.stdout, result.stderr)
        reply = json.loads(result.stdout)
        if code:
            assert reply["error"]["code"] == "PLUGIN_MISMATCH"
        else:
            assert reply["ok"] and reply["plugin"] == selected

    if workflow == "phase":
        setup = ["setup", "--base-branch", "main"]
        invoke(side + "@0.0.0", *setup, code=2)
        assert not (p.planning / "STATE.md").exists()
        invoke(selected, *setup)
        status = ["status", "--brief"]
    else:
        p.prepare(verification=VERIFICATION)
        status = ["milestone", "status", "--name", "reader", "--phase", "phase-1", "--harness", "codex"]
    invoke(selected, *status)
    other = "dvtp" if side == "dvtm" else "dvtm"
    invoke(f"{other}@{version}", *status, code=2)
    tool.write_text(tool.read_text() + "\n# mixed installation\n")
    invoke(selected, *status, code=2)


# The two plugins ship byte-identical scripts, so one installation is enough here. The parity gate compares both.
@pytest.fixture(params=["dvtm"])
def native_progress(tmp_path, request):
    return ProgressProject(tmp_path, request.param, "milestone", objectives=True)


@pytest.mark.parametrize("side", ["dvtm"])
def test_selected_close_and_resume(tmp_path, side):
    p = ProgressProject(tmp_path, side, "phase")
    p.run("setup", "--base-branch", "main")
    (p.planning / "ROADMAP.md").write_text(ROADMAP + PHASE_BLOCK % ("0.5", "Older", "older", "not_started"))
    (p.planning / "DECISIONS.md").write_text("| DEC-001 | Owner selects run |\n")
    state = p.planning / "STATE.md"
    p.run("activate", "--phase", "1", "--phases", "1,4,3,2", "--dec", "DEC-001")
    # Each call starts a new process. Only the verification precondition is staged.
    for current, expected in [("01", "03"), ("03", "02"), ("02", "04"), ("04", "04")]:
        state.write_text(state.read_text().replace("phase_status: not_started", "phase_status: verified"))
        if current == "01":
            assert p.run("status", "--brief")["downstream"] == ["03", "02"]
            p.run("complete", "--phase", current, "--phases", "1,3", error="BAD_SELECTION")
        commit(p.root)
        closed = p.run("complete", "--phase", current)
        assert closed["current_phase"] == expected
        resumed = p.run("status", entry="process-roadmap-phase")
        assert resumed["requested_phases"] == ["01", "04", "03", "02"]
        assert resumed["current_phase"] == expected
    with (p.planning / "ROADMAP.md").open("a") as roadmap:
        roadmap.write(PHASE_BLOCK % (5, "Later", "later", "not_started"))
    assert p.run("status", "--brief")["phase_status"] == "complete"
    p.run("status", "--phase", "next", error="SELECTION_COMPLETE", code=0)
    p.run("activate", "--phase", "5", "--dec", "DEC-001", error="WRONG_PHASE")
    p.env["DVT_ROADMAP_PHASES"] = "05"
    p.run("activate", "--phase", "5", "--phases", "5", "--dec", "DEC-001")


@pytest.mark.parametrize("side", ["dvtm"])
def test_progress_roadmap_restart_and_complete(tmp_path, side):
    p = ProgressProject(tmp_path, side, "phase")
    (p.plugin / "skills/process-phase/scripts/milestone_state.py").unlink(missing_ok=True)
    (p.plugin / "skills/process-phase/scripts/milestone_tests.py").unlink(missing_ok=True)
    run, root = p.run, p.root
    run("setup", "--base-branch", "main")
    (p.planning / "ROADMAP.md").write_text(ROADMAP)
    git_in(root, "switch", "-qc", "phase/01-scan")
    run("branch", "--set", "phase/01-scan")
    with pre_mvp_writer(p.plugin / "skills/process-phase"):
        folder = root / run("init", "--phase", "1")["phase_dir"]
    register = p.planning / "DECISIONS.md"
    register.write_text("| DEC-099 | 2026-01-01 | Proceed without a hook (`hook-exception 01`). | Fixture | Owner |\n")
    commit(root)
    run("advance", "--to", "context_approved", error="HOOK_REQUIRED")
    run("advance", "--to", "context_approved", "--allow-missing-hook", "DEC-099")
    # Stop at the missing lock and pick up from disk with the other direct path.
    run("advance", "--to", "tests_approved", error="GATE_BLOCKED")
    assert run("status", entry="process-roadmap-phase")["next_step"] == "specify"
    test = root / "tests/acceptance/p01_scan/test_scan.py"
    test.parent.mkdir(parents=True)
    (root / "src/widget").mkdir(parents=True)
    module = root / "src/widget/scan.py"
    module.write_text("def scan(): return []\n")
    test.write_text("from src.widget.scan import scan\n\ndef test_lists_files(): assert 'scan.py' in scan()\n")
    shutil.copyfile(p.plugin / "skills/process-phase/pytest/phase_selection.py", root / "conftest.py")
    (root / "tests/test_other.py").write_text("def test_other(): assert False\n")
    check = [p.plugin / "bin/dvt-python", "-m", "pytest", "-v", "--phase", "1"]
    red = subprocess.run(check, cwd=root, env=p.env, capture_output=True)
    assert red.returncode == 1 and b"AssertionError" in red.stdout
    assert b"test_scan.py::test_lists_files FAILED" in red.stdout and b"1 deselected" in red.stdout
    (folder / "01-EVIDENCE/red.txt").write_bytes(red.stdout)
    run("testlock", "--phase", "1", "--write")
    run("testlock", "--phase", "1", "--write", error="LOCK_EXISTS")
    run("testlock", "--phase", "1", "--write", "--relock", "--dec", "DEC-001", error="UNKNOWN_DEC")
    run("check", "--testlock", "1")
    proof = (p.plugin / "skills/process-phase/templates/PROVE.md").read_text()
    (folder / "01-EVIDENCE/prove.md").write_text(proof.split("| G1 | | | | | | | | | | | |")[0])
    (folder / "01-01-PLAN.md").write_text(PLAN)
    classic_objectives(root, folder / "01-01-PLAN.md", "src/widget/scan.py", review=True)
    from test_ontology_admission import verify_entry_fixture
    catalog = root / "docs/components/COMPONENTS.md"
    with catalog.open("a") as stream:
        stream.write(entry("widget.scan", "List files in a folder.", "src/widget/scan.py"))
    (root / "conftest.py").unlink()
    verify_entry_fixture(root, p.plugin / "skills/components/scripts", component="widget.scan", positive="list files")
    commit(root)
    # This partial installation has no milestone_state reader for manual decisions.
    from test_review_tool import fixture_round
    fixture_round(p, folder / "01-EVIDENCE/reviews/plan-r1", files=[folder / "01-01-PLAN.md"], subject="plan")
    commit(root)
    run("advance", "--to", "tests_approved")
    run("advance", "--to", "plan_approved")
    module.write_text("from pathlib import Path\ndef scan(): return [p.name for p in Path(__file__).parent.iterdir()]\n")
    shutil.copyfile(p.plugin / "skills/process-phase/pytest/phase_selection.py", root / "conftest.py")
    green = subprocess.run(check, cwd=root, env=p.env, capture_output=True, check=True)
    (root / "conftest.py").unlink()
    verify_entry_fixture(root, p.plugin / "skills/components/scripts", component="widget.scan", positive="list files")
    assert b"test_scan.py::test_lists_files PASSED" in green.stdout and b"1 deselected" in green.stdout
    (folder / "01-EVIDENCE/green.txt").write_bytes(green.stdout)
    commit(root)
    proposal = run("wave-adopt", "1", "--propose")
    register.write_text(register.read_text() + f"| DEC-100 | Adopt fixture | {proposal['marker']} |\n")
    commit(root)
    run("wave-adopt", "1", "--head", proposal["head"], "--dec", "DEC-100")
    (folder / "01-01-SUMMARY.md").write_text("Fixture\n")
    (folder / "01-VERIFICATION.md").write_text("See `01-EVIDENCE/green.txt`\n")
    run("advance", "--to", "implemented")
    commit(root)
    run("advance", "--to", "verified")
    commit_classic_results(root, folder, "01")
    assert run("complete", "--phase", "1")["completed_phases"] == ["01"]
    assert run("req-coverage")["pct"] == 100


@contextmanager
def prior_progress_writer(p):
    """Prepare historical checkpoints with the pre-coverage installation and its rule pack."""
    baseline = "1f642e2388545b50f29119994085cab6fec36908"
    current, objectives = p.plugin, p.objectives
    old = current.parent.parent / "baseline" / current.name
    if not old.exists():
        old.mkdir(parents=True)
        archive = subprocess.check_output([GIT, "archive", f"{baseline}:plugins/{current.name}"], cwd=ROOT)
        subprocess.run(["tar", "-xf", "-", "-C", old], input=archive, check=True)
    p.plugin, p.objectives = old, False
    try:
        yield
    finally:
        p.plugin, p.objectives = current, objectives


def test_progress_native_journey(native_progress):
    p = native_progress
    with prior_progress_writer(p):
        first = p.prepare()
        assert p.legacy_start()["status"] == "active"
    second = p.prepare("writer", delegated=True, verification=dict(VERIFICATION, driver="claude"))
    before = progress_files(p.root)
    config = p.unit("setup", "writer")
    assert config["plan_record"] == "001-plan.md" and config["project"] == p.project
    data = p.unit("check", harness="claude", entry="process-roadmap-phase")
    assert data["obligations"] == {"O1": ["REQ-1"]} and "REQ-1" in data["requirements"]
    assert data["target"] == "reader/phase-01" and data["phase"] == "phase-1"
    assert p.unit("branch")["branch"] == "topic/work"
    assert data["status"] == "active"
    assert before == progress_files(p.root)
    assert p.move("pause")["status"] == "paused"
    frozen = progress_files(first.parent)
    assert p.unit("status")["status"] == "paused"
    proof = p.root / "docs/components/verification.json"
    saved = proof.read_bytes()
    proof.unlink()
    for action, name in (("resume", "reader"), ("start", "writer")):
        refused = p.unit(action, name, expect=p.unit("status", name)["token"], error="INDEX_REQUIRED", code=3)
        assert refused["index"]["cause"] == "missing_proof"
    proof.write_bytes(saved)
    assert p.move("start", "writer", harness="claude")["target"] == "writer/phase-01"
    assert progress_files(first.parent) == frozen
    untouched = progress_files(second.parent)
    assert p.move("resume")["status"] == "active"
    p.unit("complete", error="MISSING_RECORD")
    record = p.finish(first)
    p.unit("complete", error="UNCOMMITTED")
    commit(p.root)
    before = progress_files(p.root)
    done = p.unit("complete")
    assert done["status"] == "complete" and done["record_sha256"] == progress_digest(record)
    assert p.unit("status")["status"] == "complete"
    assert p.unit("status", "writer")["status"] == "active"
    p.unit("start", expect=done["token"], error="INVALID_TRANSITION")
    assert before == progress_files(p.root) and untouched == progress_files(second.parent)
    assert not (p.planning / "STATE.md").exists() and not (p.root / ".planning").exists()


def test_progress_native_delivery(native_progress):
    p = native_progress
    p.prepare()
    for name in ("start-milestone", "process-milestone", "process-milestone-phase"):
        text = (p.plugin / "skills" / name / "SKILL.md").read_text()
        assert '"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py" milestone' in text
        assert "--harness HARNESS" in text and "--requested milestone" in text
        assert "phase-1" in text and "offline" in text
    scripts = p.plugin / "skills/process-phase/scripts"
    (scripts / "milestone_state.py").unlink()
    p.unit("status", error="MISSING_HELPER")
    # Roadmap-only copies have always been usable without a milestone adapter.
    p.run("status", error="NO_STATE", code=0)


def test_progress_identity_and_routing(native_progress):
    p = native_progress
    notes = p.prepare(verification=VERIFICATION)
    for name in ("../reader", "reader/../reader", "."):
        p.unit("start", name, error="BAD_UNIT")
    for phase_id in ("1", "phase-01", "phase-0", "phase-1/.."):
        p.unit("start", phase=phase_id, error="BAD_UNIT")
    token = p.unit("status")["token"]
    git_in(p.root, "switch", "-qc", "foreign")
    p.unit("start", expect=token, error="BAD_BRANCH")
    git_in(p.root, "switch", "-q", "--detach")
    p.unit("start", expect=token, error="BAD_BRANCH")
    git_in(p.root, "switch", "-q", "topic/work")
    config = json.loads(p.routing.read_text())
    p.routing.write_text(json.dumps(dict(config, workflow="phase")))
    p.unit("start", expect=token, error="WORKFLOW")
    p.routing.write_text(json.dumps(dict(config, providers={"codex": "dvtm" if p.plugin.name == "dvtp" else "dvtp"})))
    p.unit("start", expect=token, error="WORKFLOW")
    p.routing.write_text(json.dumps(config))
    p.settings.write_text('{"unknown":true}')
    p.unit("start", expect=token, error="SETTINGS", code=2)
    p.settings.write_text('{"planning_dir":"../my plans"}')
    p.unit("start", expect=token, error="UNSAFE_PATH")
    p.settings.write_text('{"planning_dir":"my plans"}')
    real = notes.rename(notes.with_name("real"))
    notes.symlink_to(real, target_is_directory=True)
    p.unit("start", expect=token, error="UNSAFE_PATH")


def test_progress_stale_and_foreign_inputs(native_progress):
    p = native_progress
    notes = p.prepare(verification=VERIFICATION)
    other = p.prepare("writer", verification=VERIFICATION)
    approval = notes / "phase-1-approval.json"
    original = approval.read_bytes()
    token = p.unit("status")["token"]
    p.unit("start", "writer", expect=token, error="STALE")
    for path in (approval, notes / "reader-plan.md", notes / "phase-1-spec.md", notes / "phase-1-ruling.md"):
        path.write_bytes(path.read_bytes() + b"changed")
        p.unit("start", expect=token, error="UNCOMMITTED")
        git_in(p.root, "restore", "--", str(path))
    approval.unlink()
    commit(p.root)
    assert p.unit("setup")["plan_sha256"] == progress_digest(notes / "reader-plan.md")
    p.unit("start", expect=token, error="MISSING_APPROVAL")
    git_in(p.root, "reset", "--hard", "HEAD~")
    approval.write_bytes((other / approval.name).read_bytes())
    commit(p.root)
    p.unit("start", expect=token, error="BAD_APPROVAL")
    git_in(p.root, "reset", "--hard", "HEAD~")
    spec = notes / "phase-1-spec.md"
    spec.write_bytes(spec.read_bytes() + b"new")
    commit(p.root)
    p.unit("start", expect=token, error="BAD_APPROVAL")
    git_in(p.root, "reset", "--hard", "HEAD~")
    (notes.parent / "001-other.md").write_text("duplicate")
    commit(p.root)
    p.unit("start", expect=token, error="BAD_RECORD")


def test_progress_receipt_contract(native_progress):
    p = native_progress
    notes = p.prepare(verification=VERIFICATION)
    path = notes / "phase-1-approval.json"
    old = json.loads(path.read_bytes())
    for edit, error in [({"decision": "draft"}, "BAD_APPROVAL"), ({"project": "0" * 40}, "BAD_APPROVAL"),
                        ({"requirements": {}}, "COVERAGE"), ({"obligations": {"O1": ["missing"]}}, "COVERAGE"),
                        ({"paths": [*old["paths"], "../outside"]}, "UNSAFE_PATH"),
                        ({"dependencies": {"phase-2": "0"*64}}, "DEPENDENCY"),
                        ({"decision": "delegated (auto=true) approved"}, "BAD_APPROVAL"),
                        ({"hook_exception": None}, "HOOK_REQUIRED")]:
        row = dict(old, **edit)
        if error == "HOOK_REQUIRED":
            p.decide(notes, row)
        path.write_text(json.dumps(row))
        git_in(p.root, "add", "--", str(notes))
        git_in(p.root, "commit", "-q", "--amend", "--no-edit")
        if error == "HOOK_REQUIRED":
            p.unit("start", expect=p.unit("status")["token"], error=error)
        else:
            p.unit("status", error=error)
    path.write_text('{"phase":"phase-1",' + json.dumps(old)[1:])
    commit(p.root)
    p.unit("status", error="BAD_APPROVAL")


def test_progress_checkpoint_and_amendment(native_progress):
    p = native_progress
    notes = p.prepare(verification=VERIFICATION)
    before = p.unit("status")["token"]
    p.unit("start", expect=before)
    p.unit("start", expect=before, error="UNCOMMITTED")
    commit(p.root)
    p.unit("pause", expect=before, error="STALE")
    p.unit("resume", expect=p.unit("status")["token"], error="INVALID_TRANSITION")
    checkpoint = notes / "phase-1-progress.json"
    first = checkpoint.read_bytes()
    p.move("pause")
    checkpoint.write_bytes(first)
    commit(p.root)
    p.unit("status", error="BAD_PROGRESS")
    git_in(p.root, "reset", "--hard", "HEAD~")
    approval = notes / "phase-1-approval.json"
    previous = progress_digest(approval)
    update = json.loads(approval.read_bytes())
    spec = notes / "phase-1-spec.md"
    spec.write_text(spec.read_text() + "Recheck O2 and REQ-2\n")
    update.update(spec_sha256=progress_digest(spec), previous=previous)
    p.decide(notes, update)
    update["requirements"]["REQ-2"] = update["requirements"]["REQ-1"]
    update["obligations"] = {"O2": ["REQ-2", "REQ-1"]}
    approval.write_text(json.dumps(update))
    commit(p.root)
    p.unit("status", error="COVERAGE", message="O1: map the proof requirement to this obligation")
    git_in(p.root, "reset", "--soft", "HEAD~")
    update["obligations"]["O1"] = ["REQ-1"]
    approval.write_text(json.dumps(update))
    commit(p.root)
    assert p.unit("status")["status"] == "amendment_pending"
    assert p.move("amend")["status"] == "active"
    assert p.unit("status")["spec_sha256"] == progress_digest(spec)

    # Both requirements remain covered, but an amendment cannot drop the approved O2 mapping.
    update["previous"] = progress_digest(approval)
    update["obligations"] = {"O1": ["REQ-1", "REQ-2"]}
    approval.write_text(json.dumps(update))
    commit(p.root)
    p.unit("status", error="BAD_APPROVAL", message="amendments must retain earlier obligations")


def test_progress_record_integrity(native_progress):
    p = native_progress
    notes = p.prepare()
    p.legacy_start()
    record = p.finish(notes)
    good = record.read_text()
    for edit in (good.replace("exit: 0", "exit: 1"), good.replace("station: \"phase-1\"", "station: phase-2"),
                 good.replace("git rev-parse", "git status"), good.replace("git.txt", "other.txt")):
        record.write_text(edit)
        commit(p.root)
        p.unit("complete", error="BAD_RECORD")
        git_in(p.root, "reset", "--soft", "HEAD~")
    record.write_text(good)
    commit(p.root)
    assert p.unit("complete")["status"] == "complete"
    evidence = notes.parent / "evidence/phase-1/git.txt"
    evidence.write_text("changed")
    p.unit("complete", error="UNCOMMITTED")
    commit(p.root)
    p.unit("complete", error="BAD_RECORD")
    git_in(p.root, "reset", "--hard", "HEAD~")
    record.write_text(good + "Edited after commit\n")
    commit(p.root)
    p.unit("complete", error="BAD_RECORD")


def test_progress_native_admission_and_branch(native_progress):
    p = native_progress
    p.prepare(verification=VERIFICATION)
    policy = p.root / ".devtools/ontology-policy.json"
    policy.write_text(json.dumps(dict(format="devtools-ontology-grace/1", repository="fixture", owner="Owner",
                                      reason="Prepare ownership", valid_until="2099-12-31")))
    p.unit("start", expect=p.unit("status")["token"], error="ONTOLOGY_PENDING", code=3)
    p.settings.write_text('{"planning_dir":"my plans","phase_branch_check":true}')
    commit(p.root)
    git_in(p.root, "switch", "-qc", "foreign")
    (p.root / "src").mkdir()
    (p.root / "src/reader.py").write_text("changed\n")
    commit(p.root)
    git_in(p.root, "switch", "-q", "topic/work")
    p.unit("branch", error="UNREGISTERED_BRANCH")
    p.unit("start", expect=p.unit("status")["token"], error="UNREGISTERED_BRANCH")
    git_in(p.root, "branch", "-D", "foreign")
    p.move("start")
    admission = p.plugin / "skills/components/scripts/ontology_admission.py"
    for target, status in (("reader/phase-01", "admitted"), ("writer/phase-01", "absent"), ("01", "absent")):
        answer = subprocess.check_output([p.plugin / "bin/dvt-python", admission, "--root", ".", "status",
                                          "--kind", "phase", "--target", target], env=p.env, cwd=p.root)
        assert json.loads(answer)["status"] == status


def test_progress_duplicate_selector(native_progress):
    p = native_progress
    p.prepare(verification=VERIFICATION)
    token = p.unit("status")["token"]
    p.run("milestone", "start", "--name", "writer", "--name", "reader", "--phase", "phase-1",
          "--harness", "codex", "--expect", token, error="USAGE", code=2)


def test_progress_ignored_checkpoint(native_progress):
    p = native_progress
    p.prepare(verification=VERIFICATION)
    (p.root / ".gitignore").write_text("phase-1-progress.json\n")
    p.unit("start", expect=p.unit("status")["token"], error="UNTRACKABLE")


def test_progress_cross_project_and_plan_gate(native_progress, tmp_path):
    p = native_progress
    notes = p.prepare(verification=VERIFICATION)
    second = ProgressProject(tmp_path / "unrelated", p.plugin.name, "milestone")
    git_in(second.root, "switch", "-q", "main")
    (second.root / "project.txt").write_text("Another history")
    git_in(second.root, "add", "project.txt")
    git_in(second.root, "commit", "-q", "--amend", "--no-edit")
    git_in(second.root, "switch", "-qC", "topic/work")
    shutil.copytree(notes.parent, second.planning / "milestones/reader")
    commit(second.root)
    second.unit("status", error="BAD_APPROVAL")
    plan = notes / "reader-plan.md"
    plan.write_text(plan.read_text() + "Revised\n")
    commit(p.root)
    p.unit("setup", error="PLAN_GATE")
    command = f"ruling: owner refused {plan.relative_to(p.root)} sha256 {progress_digest(plan)}"
    gate = p.record("reader", "plan", 2, command, [plan], '"n/a -- ruling"')
    commit(p.root)
    p.unit("setup", error="PLAN_GATE")
    git_in(p.root, "reset", "--soft", "HEAD~")
    gate.write_text(gate.read_text().replace("owner refused", "owner amended"))
    p.amendment(plan, gate)
    commit(p.root)
    assert p.unit("setup")["plan_record"] == gate.name
    p.unit("status", error="BAD_APPROVAL")


def test_progress_dependency_evidence(native_progress):
    p = native_progress
    notes = p.prepare()
    p.legacy_start()
    record = p.finish(notes)
    commit(p.root)
    # An independently ruled successor cites the predecessor by its record bytes.
    successor = p.successor(notes, record)
    p.unit("check", phase="phase-2", error="COVERAGE")
    p.legacy_start(phase="phase-2")
    active = p.unit("check", phase="phase-2")
    assert active["dependencies"] == successor["dependencies"]
    result = notes.parent / "evidence/phase-1/git.txt"
    result.write_text("stale\n")
    commit(p.root)
    p.unit("check", phase="phase-2", error="BAD_RECORD")


def test_progress_record_sections(native_progress):
    p = native_progress
    notes = p.prepare()
    p.legacy_start()
    record = p.finish(notes)
    record.write_text(record.read_text().split("# Claim")[0] + "Unverified draft.\n")
    commit(p.root)
    p.unit("complete", error="BAD_RECORD")


@pytest.mark.parametrize("mark", ["`", "~"])
def test_gnd_first_reader_sections(mvp_reader, mark):
    read = mvp_reader["check_sections"]
    claim, gates, boundary, questions = "# Claim", "## Gate output (verbatim)", "## Boundary", "## Open questions"
    capture = f"   {mark * 4}output\n# Claim\n  \n  indented\n{mark * 3}\n  {mark * 5}  "
    body = (f"{boundary} of the trial\nlocal\n### Nested\nomit\n{gates}\nstart\n{capture}\nend\n"
            f"{claim}\n  observed\u2028# Claim\n\n    still here  \n# Claimant\nomit\n{questions}")
    expected = {claim: "observed\u2028# Claim\n\n    still here",
                gates: f"start\n    # Claim\n      indented\n    {mark * 3}\nend",
                boundary: "local", questions: ""}
    assert read(body, "plan") == expected
    review = "## Refactoring review"
    assert read(body + f"\n{review}\nreviewed", "phase-7") == {**expected, review: "reviewed"}
    for changed, scope, reason in (
        (body + "\n# Claim again\nseen", "plan", claim),
        (body.replace("local\n", " \n"), "plan", boundary),
        (body.replace("local\n", f"{mark * 3}\n \t\n{mark * 3}\n"), "plan", boundary),
        (body.replace(f"  {mark * 5}  ", f"    {mark * 5}"), "plan", "unterminated output fence"),
        (body.replace(f"  {mark * 5}  ", f"{mark * 5}\t"), "plan", "unterminated output fence"),
        (body.replace(" of the trial", "\tof the trial"), "plan", boundary),
        (body.replace(f"  {mark * 5}  ", mark * 3), "plan", "unterminated output fence"),
        (body.replace(f"  {mark * 5}  ", "~~~" if mark == "`" else "```"), "plan", "unterminated output fence"),
        (body.replace(f"{gates}\n", ""), "plan", gates),
        (body, "phase-7", review),
    ):
        with pytest.raises(mvp_reader["Refusal"]) as error:
            read(changed, scope)
        message = reason if reason.startswith("unterminated") else f"missing or ambiguous record section: {reason}"
        assert error.value.args == ("BAD_RECORD", message)


@pytest.mark.parametrize("side", ["dvtm", "dvtp"])
@pytest.mark.parametrize("entry", ["process-phase", "process-roadmap-phase"])
def test_gnd_first_reader_history(side, entry):
    import runpy
    state = runpy.run_path(str(ROOT / "plugins" / side / "skills" / entry / "scripts/milestone_state.py"))
    manifest = ROOT / ".planning/milestones/gnd-first-mvp-first/notes/phase-3/history.json"
    assert progress_digest(manifest) == "3b6d273cd2452d25b9c879f1fb282883bfe388c317d07228d7c4fa5a14080b83"
    expected = json.loads(manifest.read_bytes())
    assert len(expected) == 244
    actual = {}
    for name in expected:
        path = ROOT / name
        raw = path.read_bytes()
        body = raw.decode().removeprefix("\ufeff").replace("\r\n", "\n").partition("\n---\n")[2]
        try:
            result = state["check_sections"](body, path.stem[4:])
            disposition = "accepted"
        except state["Refusal"] as exc:
            result = list(exc.args)
            disposition = result[-1]
        digest = hashlib.sha256(json.dumps(result, sort_keys=True).encode()).hexdigest()
        actual[name] = [hashlib.sha256(raw).hexdigest(), digest, disposition]
    assert actual == expected


def test_gnd_first_reader_record_boundary(native_progress):
    import runpy
    p = native_progress
    (p.planning / "milestones/sample").mkdir(parents=True)
    path = p.record("sample", "phase-2", 2, "collect rows", [p.settings], output="collected")
    raw = path.read_text().replace('output: "collected"', "output: >\n    collected\n    two rows")
    raw = raw.replace("    collected\n\n## Boundary", "~~~\n# Claim\n~~~\n\n## Boundary")
    assert "\n# Claim\n~~~" in raw
    state = runpy.run_path(str(p.plugin / "skills/process-phase/scripts/milestone_state.py"))
    read = state["record_fields"]
    gates = ([("collect rows", "0")], {p.settings.relative_to(p.root).as_posix(): progress_digest(p.settings)})
    assert read(("\ufeff" + raw.replace("\n", "\r\n")).encode(), "sample", "phase-2") == gates
    with pytest.raises(state["Refusal"]) as exc:
        read(raw.replace("~~~\n", "").encode(), "sample", "phase-2")
    assert exc.value.args == ("BAD_RECORD", "missing or ambiguous record section: # Claim")


def test_gnd_first_reader_installed(native_progress):
    p = native_progress
    for entry in ("process-phase", "process-roadmap-phase"):
        script = p.plugin / "skills" / entry / "scripts/milestone_state.py"
        target = p.root / "record.py"
        shutil.copyfile(script, target)
        args = ("reader-audit", "--source", target.name, "--reader", "check_sections", "--consumer", "record_fields")
        data = p.run(*args, entry=entry)
        assert (data["source"], data["sha256"]) == (target.name, progress_digest(script))
        assert {"record_fields", "check_sections"} <= data["inspected"].keys()
        before = target.read_text()
        owner_call = "    check_sections(body, scope)\n"
        assert before.count(owner_call) == 1
        for extra in ("    body.splitlines()\n", "    re.findall('^#', body, re.M)\n"):
            target.write_text(before.replace(owner_call, owner_call + extra))
            refusal = p.run(*args, entry=entry, error="READER_AUDIT", message="record_fields")
            assert refusal["line"] == target.read_text().splitlines().index(extra.strip("\n")) + 1


@pytest.mark.parametrize("client", ["claude", "agents"])
def test_gnd_first_reader_copied(project, tmp_path, client):
    if client == "agents":
        from test_dependency_exposure import installed_reader
        script = installed_reader(tmp_path, "sync")
    else:
        script = project / ".claude/skills/process-phase/scripts/phase_tool.py"
    target = project / "edited.py"
    target.write_text("raise AssertionError('source executed')\n"
                      "def collect(lines): return lines.splitlines()\n"
                      "def verify(text): return collect(text)\n")
    args = ("--format", "json", "reader-audit", "--source", target.name, "--reader", "collect", "--consumer", "verify")
    for clean in (True, False):
        if not clean:
            target.write_text(target.read_text().replace("return collect(text)", "return text.splitlines()"))
        code, out = tool(project, *args, script=script)
        assert code == (0 if clean else 1), out
        assert json.loads(out)["ok"] is clean


def test_gnd_first_reader_mutations(tmp_path):
    name = "renamed.py"
    source = tmp_path / name
    args = ("--format", "json", "reader-audit", "--source", name, "--reader", "unfold", "--consumer", "inspect_rows")
    prefix = "raise AssertionError('never import me')\n"

    def inspect(declaration="", helper="return part.splitlines()", consumer="return unfold(payload)",
                reason=None, location=None):
        raw = (f"{prefix}{declaration}\ndef pieces(part):\n    {helper}\n"
               f"def unfold(value):\n    return pieces(value)\ndef inspect_rows(payload):\n    {consumer}\n")
        source.write_text(raw)
        code, out = tool(tmp_path, *args, script=ROOT / "skills/phase/process-phase/scripts/phase_tool.py")
        reply = json.loads(out)
        assert reply["ok"] is (reason is None) and code == (0 if reason is None else 1), reply
        data = reply["data"]
        assert (data["source"], data["sha256"], data["reader"], data["consumer"]) == (
            name, progress_digest(source), "unfold", "inspect_rows")
        if reason:
            assert reason in reply["error"]["message"]
            assert location in raw.splitlines()[data["line"] - 1]
        else:
            assert data["inspected"].keys() == {"pieces", "unfold", "inspect_rows"}

    inspect()
    for declaration, call in (
        ("import re as engine", "engine.findall('^#', part, engine.M)"),
        ("from re import search as seek", "seek('(?m)^#', part)"),
        ("from re import compile as build\nrows = build('(?m)^#')", "rows.search(part)"),
        ("from patterns import headings as compiled", "compiled.findall(part)"),
    ):
        inspect(declaration, helper=f"return {call}", reason="regex", location=call)
    for consumer, reason, location in (
        ("return payload.splitlines()", "direct call", "def inspect_rows"),
        ("unfold(payload)\n    return unfold(payload)", "direct call", "return unfold"),
        ("if payload:\n        return []\n    return unfold(payload)", "bypass", "return []"),
        ("return unfold(payload) if payload else []", "bypass", "if payload"),
        ("if False:\n        unfold(payload)\n    return []", "bypass", "unfold(payload)"),
        ("unfold = pieces\n    return unfold(payload)", "ambiguous", "return unfold"),
        ("unfold(payload)\n    return pieces(payload)", "second parse", "return pieces"),
        ("unfold(payload)\n    alias = payload\n    return alias.split('\\n')", "second parse", "alias.split"),
        ("unfold(payload)\n    return scan('(?m)^#', payload)", "second parse", "return scan"),
    ):
        inspect("from re import search as scan", consumer=consumer, reason=reason, location=location)
    inspect("def pieces(x): return []", reason="ambiguous", location="def pieces")


def reader_review_result(tmp_path, source, reason=None, location=None, parameter=None):
    path = tmp_path / "rows.py"
    path.write_text(source)
    args = ["reader-audit", "--source", path.name, "--reader", "read_rows", "--consumer", "consume"]
    if parameter is not None:
        args.extend(["--body-parameter", parameter])
    code, out = tool(tmp_path, "--format", "json", *args, script=ROOT / "skills/phase/process-phase/scripts/phase_tool.py")
    reply = json.loads(out)
    assert (code, reply["ok"]) == ((0, True) if reason is None else (1, False)), reply
    if reason:
        assert reply["error"]["code"] == "READER_AUDIT"
        assert reason in reply["error"]["message"]
        assert location in source.splitlines()[reply["data"]["line"] - 1]


@pytest.mark.parametrize(("imports", "loop"), [
    ("import shlex", "out.append(shlex.split(line))"),
    ("import operator as op", "out.append(op.sub(len(line), 1))"),
    ("from os import path", "out.append(path.split(line))"),
    ("import os.path as folders", "out.append(folders.split(line))"),
    ("from re import match", "match = line.strip()\n        if match:\n            out.append(match.split(':'))"),
    ("import re as fields", "fields = line.strip()\n        out.append(fields.split(':'))"),
    ("from patterns import entry", "entry = line.strip()\n        out.append(entry.split(':'))"),
])
def test_gnd_first_reader_review_bindings(tmp_path, imports, loop):
    reader_review_result(tmp_path, f"{imports}\ndef read_rows(body):\n    out = []\n"
                         f"    for line in body.split('\\n'):\n        {loop}\n    return out\n"
                         "def consume(body): return read_rows(body)\n")


@pytest.mark.parametrize("header", [
    "def consume(body: read_rows(body)):",
    "def consume(body) -> read_rows(body):",
    "def consume(body=read_rows('default')):",
    "def consume(*, body=read_rows('default')):",
])
@pytest.mark.parametrize("statement", ["size = len(body)", "return read_rows(body)"])
def test_gnd_first_reader_review_signature(tmp_path, header, statement):
    source = ("from __future__ import annotations\ndef read_rows(body): return body.splitlines()\n"
              f"{header}\n    {statement}\n")
    reason = "expected one direct call" if statement.startswith("size") else None
    reader_review_result(tmp_path, source, reason, header)


@pytest.mark.parametrize(("binding", "use"), [
    ("HEADING, FENCE = re.compile('(?m)^#'), re.compile('(?m)^~~~')", "HEADING.findall(text)"),
    ("[plain, (item,)] = ['flat', (re.compile('^#'),)]", "item.search(text)"),
    ("table = {'head': re.compile('^#')}", "table['head'].match(text)"),
    ("table = [re.compile('^#')]\ncallback = table[0].split", "callback(text)"),
    ("if (item := re.compile('^#')):\n    pass", "item.findall(text)"),
    ("from external import matcher as item", "item.findall(text)"),
])
def test_gnd_first_reader_review_patterns(tmp_path, binding, use):
    reader_review_result(tmp_path, f"import re\n{binding}\ndef read_rows(text): return {use}\n"
                         "def consume(value): return read_rows(value)\n", "regex call", use)


@pytest.mark.parametrize(("signature", "invoke", "extra", "parameter", "reason"), [
    ("scope, body", "read_rows(scope, body)", "body.splitlines()", None, "second parse"),
    ("scope, body", "read_rows(scope, body)", "scope.split('-')", None, None),
    ("scope, /, *, body", "read_rows(scope, body=body)", "body.partition(':')", None, "second parse"),
    ("scope, *, body", "read_rows(body=body, scope=scope)", "scope.split('-')", None, None),
    ("scope, body", "read_rows(scope, body)", "scope.split('-')", "body", None),
    ("scope, body", "read_rows(scope, body)", "body.splitlines()", "body", "second parse"),
    ("scope, body", "read_rows(scope, body)", "0", "absent", "body parameter"),
])
def test_gnd_first_reader_review_positions(tmp_path, signature, invoke, extra, parameter, reason):
    source = (f"def read_rows({signature}): return body.splitlines()\n"
              f"def consume(scope, body):\n    sections = {invoke}\n    return sections, {extra}\n")
    reader_review_result(tmp_path, source, reason, "def read_rows" if parameter == "absent" else extra, parameter)


@pytest.mark.parametrize(("before", "argument", "extra", "reason"), [
    ("alias = raw", "alias", "raw.splitlines()", "second parse"),
    ("alias = raw\n    body = alias", "body", "scan('^#', raw)", "second parse"),
    ("clean = raw.strip()", "raw", "clean.splitlines()", "second parse"),
    ("clean = raw.replace('\\r', '')", "clean", "raw.splitlines()", "second parse"),
    ("clean = raw[1:]", "raw", "clean.splitlines()", "second parse"),
    ("clean = raw.splitlines()", "clean", "0", "second parse"),
    ("raw = raw.split(':')", "raw", "0", "second parse"),
    ("pass", "raw", "second_pass(raw.strip())", "second parse"),
    ("pass", "raw", "second_pass(value=raw + '\\n')", "second parse"),
    ("pass", "raw", "str(len(raw))", None),
    ("pass", "raw", "isinstance(raw, str)", None),
    ("pass", "raw", "raw.partition(':')", "second parse"),
    ("other = raw.strip()\n    other = 'metadata'", "raw", "other.split('-')", None),
])
def test_gnd_first_reader_review_forwarding(tmp_path, before, argument, extra, reason):
    source = ("from re import search as scan\ndef read_rows(body): return body.splitlines()\n"
              "def second_pass(value): return value.splitlines()\n"
              f"def consume(raw):\n    {before}\n    sections = read_rows({argument})\n    return sections, {extra}\n")
    reader_review_result(tmp_path, source, reason, before if extra == "0" else extra)


@pytest.mark.parametrize(("split", "extra", "reason"), [
    ("header, _, body = body.partition('\\n---\\n')", "header.splitlines()", None),
    ("header, body = body.split('\\n---\\n', 1)", "body.splitlines()", "second parse"),
])
def test_gnd_first_reader_review_boundary(tmp_path, split, extra, reason):
    source = ("def read_rows(body): return body.splitlines()\ndef consume(raw):\n    body = raw.decode()\n"
              f"    {split}\n    assert isinstance(body, str)\n    sections = read_rows(body)\n"
              f"    return sections, {extra}\n")
    reader_review_result(tmp_path, source, reason, extra)


@pytest.mark.parametrize(("imports", "reader"), [
    ("from re import match", "def read_rows(match): return match.strip().split(':')"),
    ("import re", "def read_rows(body):\n    import shlex as re\n    return re.split(body)"),
    ("import re\nplain, pat = 'a:b', re.compile('#')", "def read_rows(text): return plain.split(':')"),
])
def test_gnd_first_reader_review_local_scope(tmp_path, imports, reader):
    reader_review_result(tmp_path, f"{imports}\n{reader}\ndef consume(body): return read_rows(body)\n")


@pytest.mark.parametrize(("option", "extra", "reason", "location"), [
    (None, "0", "select the body parameter", "def read_rows"),
    ("text", "label.split('-')", None, None),
    ("text", "text.splitlines()", "second parse", "text.splitlines()"),
])
def test_gnd_first_reader_review_selection(tmp_path, option, extra, reason, location):
    source = ("def read_rows(label, text): return label.upper(), text.splitlines()\n"
              f"def consume(label, text):\n    rows = read_rows(label, text)\n    return rows, {extra}\n")
    reader_review_result(tmp_path, source, reason, location, option)


@pytest.mark.parametrize(("statement", "reason"), [
    ("header, _, body = body.partition('\\n---\\n')\n    return header, read_rows(body)", None),
    ("hint: read_rows(body)\n    return len(body)", "direct call"),
    ("read_rows(body)\n    return isinstance(body, str)", "second parse"),
])
def test_gnd_first_reader_review_call_context(tmp_path, statement, reason):
    source = ("def read_rows(body): return body.splitlines()\ndef consume(raw, isinstance):\n"
              f"    body = raw.decode()\n    {statement}\n")
    reader_review_result(tmp_path, source, reason, "def consume" if reason == "direct call" else "return isinstance")


def test_gnd_first_reader_audit_inputs(tmp_path):
    target = tmp_path / "reader.py"
    target.write_text("def read(text): return text.splitlines()\ndef consume(text): return read(text)\n")
    (tmp_path / "link.py").symlink_to(target)
    (tmp_path / "broken.py").write_text("def read(:\n")
    for path, reader, consumer in ((str(target), "read", "consume"), ("../reader.py", "read", "consume"),
                                   ("link.py", "read", "consume"), ("broken.py", "read", "consume"),
                                   ("missing.py", "read", "consume"), ("reader.py", "read", "read"),
                                   ("reader.py", "read", "missing"), ("reader.py", "obj.read", "consume")):
        code, out = tool(tmp_path, "--format", "json", "reader-audit", "--source", path, "--reader", reader,
                         "--consumer", consumer, script=ROOT / "skills/phase/process-phase/scripts/phase_tool.py")
        reply = json.loads(out)
        assert code == 1 and reply["error"]["code"] == "READER_AUDIT", reply
        assert reply["data"]["source"] == path


def test_progress_output_must_follow_start(native_progress):
    p = native_progress
    notes = p.prepare()
    output = notes.parent / "evidence/phase-1/git.txt"
    output.parent.mkdir(parents=True)
    output.write_text(git_in(p.root, "rev-parse", "--is-inside-work-tree") + "\n")
    commit(p.root)
    p.legacy_start()
    p.finish(notes)
    commit(p.root)
    p.unit("complete", error="BAD_RECORD")


@pytest.mark.parametrize("defect", ["approval", "checkpoint", "earlier", "cycle", "gate"])
def test_progress_r1_predecessor(native_progress, defect):
    p = native_progress
    notes = p.prepare()
    approval = notes / "phase-1-approval.json"
    prior = json.loads(approval.read_bytes())
    checkpoint = notes / "phase-1-progress.json"
    unit = {k: prior[k] for k in ("project", "planning_dir", "milestone", "phase")}
    if defect == "approval":
        (notes / "phase-1-ruling.md").unlink()
        approval.write_text(json.dumps(dict(unit, **{k: prior[k] for k in
                                                      ("format", "spec_sha256", "decision", "requirements")})))
        commit(p.root)
    elif defect in ("earlier", "cycle"):
        # Even a well-formed final binding cannot repair a false prior approval.
        first = dict(prior, plan_sha256="0" * 64) if defect == "earlier" else dict(prior, dependencies={"phase-2": "0" * 64})
        approval.write_text(json.dumps(first))
        git_in(p.root, "add", "--", str(approval))
        git_in(p.root, "commit", "-q", "--amend", "--no-edit")
        if defect == "earlier":
            approval.write_text(json.dumps(dict(prior, previous=progress_digest(approval))))
            commit(p.root)
    row = dict(unit, action="start", approval_sha256=progress_digest(approval))
    if defect in ("earlier", "cycle", "gate"):
        row.update(previous=None, head=git_in(p.root, "rev-parse", "HEAD"))
    checkpoint.write_text(json.dumps(row, sort_keys=True, indent=2) + "\n")
    commit(p.root)
    record = p.finish(notes)
    if defect == "gate":
        record.write_text(record.read_text().replace("exit: 0", "exit: 1"))
    commit(p.root)
    p.successor(notes, record, template=prior)
    if defect == "cycle":
        row.update(phase="phase-2", approval_sha256=progress_digest(notes / "phase-2-approval.json"),
                   head=git_in(p.root, "rev-parse", "HEAD"))
        (notes / "phase-2-progress.json").write_text(json.dumps(row, sort_keys=True, indent=2) + "\n")
        commit(p.root)
        p.finish(notes, 3, "phase-2")
        commit(p.root)
        p.unit("complete", phase="phase-2", error="DEPENDENCY", message="cyclic dependency")
    code = {"checkpoint": "BAD_PROGRESS", "cycle": "DEPENDENCY", "gate": "BAD_RECORD"}.get(defect, "BAD_APPROVAL")
    p.unit("check", phase="phase-2", error=code, harness="claude", entry="process-roadmap-phase")
    p.unit("start", phase="phase-2", expect="unused", error=code)
    p.unit("complete", error=code)


def test_progress_r1_transitive(native_progress):
    p = native_progress
    notes = p.prepare(close=dict(CLOSE, phases=["phase-1", "phase-2", "phase-3"]))
    p.legacy_start()
    first = p.finish(notes)
    commit(p.root)
    p.successor(notes, first)
    p.legacy_start(phase="phase-2")
    second = p.finish(notes, 3, "phase-2")
    commit(p.root)
    p.successor(notes, second, number=3)
    p.unit("check", phase="phase-3", error="COVERAGE")
    p.legacy_start(phase="phase-3")
    assert p.unit("check", phase="phase-3")["status"] == "active"
    output = notes.parent / "evidence/phase-1/git.txt"
    output.write_text("substituted\n")
    p.unit("check", phase="phase-3", error="UNCOMMITTED")
    commit(p.root)
    p.unit("check", phase="phase-3", error="BAD_RECORD")
    p.unit("complete", phase="phase-2", error="BAD_RECORD")


def test_progress_r1_stale_at_approval(native_progress):
    p = native_progress
    notes = p.prepare()
    p.legacy_start()
    record = p.finish(notes)
    commit(p.root)
    # Restoring output today cannot make a dependency valid at the successor ruling.
    output = notes.parent / "evidence/phase-1/git.txt"
    saved = output.read_bytes()
    output.write_text("stale at approval\n")
    p.successor(notes, record)
    output.write_bytes(saved)
    commit(p.root)
    p.unit("check", phase="phase-2", error="BAD_RECORD")


def test_progress_r1_record_format(native_progress):
    p = native_progress
    notes = p.prepare()
    p.legacy_start()
    record = p.finish(notes)
    original = record.read_text()
    header, body = original.split("\n---\n")
    prefix, evidence = header.split("evidence:")
    identity, gate = prefix.split("gate:\n")
    focused, cadence = gate.split("slow_cadence:\n")
    quoted = focused.replace('"git rev-parse --is-inside-work-tree"', "'git rev-parse --is-inside-work-tree'")
    note = "  note: >-\n    Operator's summary\n    of this run.\n"
    slow = 'slow_gate:\n  command: pytest tests\n  exit: 0\n  output: "all cases"\n'
    alternate = (identity.replace('station: "phase-1"', "station: 'phase-1'  # unit") +
                 "project_field: 'reader''s #1 run'\nevidence:" + evidence + "\ngate:\n" +
                 quoted + note + slow + "---\n" +
                 body.replace("    true", "```text\n## Boundary\n# Claim\ntrue\n```"))
    for text in (original, original.replace("slow_cadence:", note + "slow_cadence:"), alternate):
        record.write_text(text)
        commit(p.root)
        assert p.unit("complete")["status"] == "complete"
        git_in(p.root, "reset", "--soft", "HEAD~")
    for text in (original.replace("slow_cadence:\n" + cadence, ""), original.replace("slow_cadence:", slow + "slow_cadence:"),
                 original.replace("  trigger:", "  missing:"), alternate.replace("  exit: 0\n  output: \"all", "  exit: 1\n  output: \"all"),
                 alternate.replace("pytest tests", "pytest --collect-only"), original.replace("  exit:", "  exit: 1\n  exit:"),
                 original.replace("gate:\n", "gates:\n" + focused + "gate:\n"),
                 original.replace("gate:\n", "gate:\n" + focused + "gate:\n"),
                 original.replace("## Open questions", "## Boundary\nambiguous\n## Open questions")):
        record.write_text(text)
        commit(p.root)
        p.unit("complete", error="BAD_RECORD")
        git_in(p.root, "reset", "--soft", "HEAD~")


def test_progress_r1_latest_selected(native_progress):
    p = native_progress
    notes = p.prepare()
    p.legacy_start()
    record = p.finish(notes)
    original = record.read_text()
    before, rest = original.split("gate:\n")
    _, after = rest.split("slow_cadence:")
    run = '  - command: "git rev-parse --is-inside-work-tree"\n    exit: 0\n    output: "true"\n'
    red = run.replace("exit: 0", "exit: 1")
    other = run.replace("git rev-parse --is-inside-work-tree", "git status")
    for rows, accepted in [(red + run, True), (run + other.replace("exit: 0", "exit: 1"), True),
                           (run + red, False), (red + other, False), (other, False),
                           (run.replace("exit: 0", "exit: 1\n    exit: 0"), False),
                           (run.replace("exit: 0", "exit: false"), False)]:
        record.write_text(before + "gates:\n" + rows + "slow_cadence:" + after)
        commit(p.root)
        if accepted:
            assert p.unit("complete")["status"] == "complete"
        else:
            p.unit("complete", error="BAD_RECORD")
        git_in(p.root, "reset", "--soft", "HEAD~")


def test_progress_r1_amended_plan(native_progress):
    p = native_progress
    notes = p.prepare()
    p.legacy_start()
    record = p.finish(notes)
    commit(p.root)
    original = p.unit("complete")
    plan = notes / "reader-plan.md"
    plan.write_text(plan.read_text() + "New obligations for phase 2.\n")
    command = f"ruling: owner amended {plan.relative_to(p.root)} sha256 {progress_digest(plan)}"
    gate = p.record("reader", "plan", 3, command, [plan], '"n/a -- ruling"')
    p.amendment(plan, gate)
    commit(p.root)
    assert p.unit("complete")["plan_record"] == original["plan_record"] == "001-plan.md"
    (p.planning / "PROJECT.md").write_text("Updated project\n")
    commit(p.root)
    assert p.unit("status")["project_sha256"] == original["project_sha256"]
    p.successor(notes, record)
    p.unit("check", phase="phase-2", error="COVERAGE")
    p.legacy_start(phase="phase-2")
    assert p.unit("check", phase="phase-2")["plan_record"] == "003-plan.md"
    for suffix in ("ruling.md", "approval.json", "spec.md", "progress.json"):
        path = notes / ("phase-1-" + suffix)
        path.write_bytes(path.read_bytes() + b"\n")
        commit(p.root)
        p.unit("complete", error="BAD_RECORD")
        p.unit("check", phase="phase-2", error="BAD_RECORD")
        git_in(p.root, "reset", "--hard", "HEAD~")


@pytest.mark.parametrize("merge", ["--no-ff", "--squash"], ids=["merge", "squash"])
def test_progress_r1_merge(native_progress, merge):
    p = native_progress
    notes = p.prepare()
    # Squash the phase only. Its independent plan review must retain the draft commit.
    git_in(p.root, "branch", "-f", "main", "HEAD")
    p.legacy_start()
    record = p.finish(notes)
    commit(p.root)
    revision = git_in(p.root, "rev-parse", "HEAD")
    git_in(p.root, "switch", "-q", "main")
    git_in(p.root, "merge", merge, "--no-edit", "topic/work")
    if merge == "--squash":
        commit(p.root)
    git_in(p.root, "switch", "-qc", "topic/next")
    p.successor(notes, record)
    if merge == "--squash":
        pin = notes / "phase-1-origin.json"
        p.unit("check", phase="phase-2", error="HISTORY", message=pin.name)
        origin = dict(format="milestone-origin/1", project=p.project, planning_dir="my plans", milestone="reader",
                      phase="phase-1", revision=revision, record_sha256=progress_digest(record))
        for edit in ({"revision": "0" * 40}, {"revision": git_in(p.root, "rev-parse", "topic/work^")},
                     {"phase": "phase-2"}, {"record_sha256": "0" * 64}):
            pin.write_text(json.dumps(dict(origin, **edit)))
            commit(p.root)
            p.unit("check", phase="phase-2", error="HISTORY")
            git_in(p.root, "reset", "--soft", "HEAD~")
        pin.write_text(json.dumps(origin))
        commit(p.root)
    p.unit("check", phase="phase-2", error="COVERAGE")
    assert p.legacy_start(phase="phase-2")["status"] == "active"
    assert p.unit("check", phase="phase-2")["status"] == "active"
    assert p.unit("complete")["record_sha256"] == progress_digest(record)
    p.unit("branch", error="BAD_BRANCH")
    output = notes.parent / "evidence/phase-1/git.txt"
    output.write_text("replaced\n")
    commit(p.root)
    p.unit("check", phase="phase-2", error="BAD_RECORD")


@pytest.mark.parametrize("side", ["dvtm", "dvtp"])
def test_completion_after_upstream_approval_merge(tmp_path, side):
    p = ProgressProject(tmp_path, side, "milestone", objectives=True)
    notes = p.prepare()
    p.legacy_start()
    approval = notes / "phase-1-approval.json"
    progress = notes / "phase-1-progress.json"
    # An older publication diverged before the phase record existed.
    git_in(p.root, "switch", "-qc", "publication")
    for path in (approval, progress):
        path.write_bytes(path.read_bytes() + b"\n")
    commit(p.root)
    git_in(p.root, "switch", "-q", "topic/work")
    record = p.finish(notes)
    commit(p.root)
    p.successor(notes, record)
    p.legacy_start(phase="phase-2")
    git_in(p.root, "merge", "--no-edit", "-s", "ours", "publication")
    assert p.unit("complete")["record_sha256"] == progress_digest(record)
    assert p.unit("check", phase="phase-2")["status"] == "active"

    # The same final tree cannot excuse a post-completion edit and revert.
    git_in(p.root, "switch", "-qc", "reverted")
    saved = approval.read_bytes()
    approval.write_bytes(saved + b"\n")
    commit(p.root)
    approval.write_bytes(saved)
    commit(p.root)
    p.unit("complete", error="BAD_RECORD", message=approval.name)
    git_in(p.root, "switch", "-q", "topic/work")

    # Even a discarded edit on a fork of the completed phase must be seen.
    git_in(p.root, "switch", "-qc", "later")
    path = approval if side == "dvtm" else progress
    path.write_bytes(path.read_bytes() + b"\n")
    commit(p.root)
    git_in(p.root, "switch", "-q", "topic/work")
    git_in(p.root, "merge", "--no-edit", "-s", "ours", "later")
    p.unit("check", phase="phase-2", error="BAD_RECORD", message=path.name)


def test_progress_r1_squash_integrity(native_progress):
    p = native_progress
    notes = p.prepare()
    # Squash the phase only. Its independent plan review must retain the draft commit.
    git_in(p.root, "branch", "-f", "main", "HEAD")
    p.legacy_start()
    record = p.finish(notes)
    commit(p.root)
    origin = dict(format="milestone-origin/1", project=p.project, planning_dir="my plans", milestone="reader",
                  phase="phase-1", revision=git_in(p.root, "rev-parse", "HEAD"), record_sha256=progress_digest(record))
    git_in(p.root, "switch", "-q", "main")
    git_in(p.root, "merge", "--squash", "topic/work")
    output = notes.parent / "evidence/phase-1/git.txt"
    saved = output.read_bytes()
    output.write_text("not the original evidence\n")
    commit(p.root)
    output.write_bytes(saved)
    (notes / "phase-1-origin.json").write_text(json.dumps(origin))
    commit(p.root)
    p.unit("complete", error="HISTORY", message="squashed artifacts")


@pytest.mark.parametrize("kind", ["ruling", "delegation"])
def test_progress_r1_decisions(native_progress, kind):
    p = native_progress
    notes = p.prepare(delegated=True)
    path = notes / "phase-1-approval.json"
    intake = notes / "auto-intake.md"
    ruling = notes / "phase-1-ruling.md"
    receipt = json.loads(path.read_bytes())
    source = intake if kind == "delegation" else ruling
    granted = json.loads(intake.read_text().split("dvt-decision ")[1])
    approved = json.loads(ruling.read_text().split("dvt-decision ")[1])
    original = granted if kind == "delegation" else approved
    prose = ("The owner declined auto=true for this milestone." if kind == "delegation" else
             "REFUSED. The owner does not approve SHA-256 " + receipt["spec_sha256"])
    for value in (prose, *("dvt-decision " + json.dumps(dict(original, **edit)) for edit in (
            {"decision": "owner declined auto=true"}, {"scope": "close"}, {"phase": "phase-2"},
            {"milestone": "other"}, {"spec_sha256": "0" * 64}, {"project": "0" * 40})),
            "dvt-decision " + json.dumps(original) + "\nwithdrawn"):
        source.write_text(value + "\n")
        if kind == "delegation":
            receipt["delegation_sha256"] = progress_digest(intake)
            approved["delegation_sha256"] = receipt["delegation_sha256"]
            ruling.write_text("dvt-decision " + json.dumps(approved) + "\n")
        receipt["ruling_sha256"] = progress_digest(ruling)
        path.write_text(json.dumps(receipt))
        git_in(p.root, "add", "--", str(notes))
        git_in(p.root, "commit", "-q", "--amend", "--no-edit")
        p.unit("status", error="BAD_APPROVAL")
    p.unit("start", expect="unused", error="BAD_APPROVAL")


def test_progress_r1_delegated_history(native_progress):
    p = native_progress
    notes = p.prepare(delegated=True)
    intake = notes / "auto-intake.md"
    grant = intake.read_bytes()
    p.legacy_start()
    p.finish(notes)
    commit(p.root)
    intake.write_bytes(grant + b"\nNew entry for another phase.\n")
    commit(p.root)
    assert p.unit("complete")["status"] == "complete"
    intake.write_text("The grant has been replaced.\n")
    commit(p.root)
    p.unit("complete", error="BAD_RECORD")


def test_progress_r1_plan_delegation(native_progress):
    p = native_progress
    notes = p.prepare(verification=VERIFICATION)
    plan = notes / "reader-plan.md"
    command = f"ruling: delegated (auto=true) amended {plan.relative_to(p.root)} sha256 {progress_digest(plan)}"
    p.record("reader", "plan", 2, command, [plan], '"n/a -- ruling"')
    intake = notes / "auto-intake.md"
    intake.write_text("No auto=true delegation.\n")
    commit(p.root)
    p.unit("setup", error="BAD_APPROVAL")
    git_in(p.root, "reset", "--soft", "HEAD~")
    grant = dict(project=p.project, planning_dir="my plans", milestone="reader", scope="plan",
                 plan_sha256=progress_digest(plan), decision="owner delegated (auto=true)")
    intake.write_text("dvt-decision " + json.dumps(grant) + "\n")
    commit(p.root)
    assert p.unit("setup")["plan_record"] == "002-plan.md"


def test_progress_r1_exact_command(native_progress):
    p = native_progress
    # Keep the objective and MVP command intact so only the exact-line check can refuse.
    notes = p.prepare(verification=VERIFICATION, handoff=True)
    path = notes / "phase-1-approval.json"
    row = json.loads(path.read_bytes())
    assert p.unit("check")["requirements"]["driver"] == DRIVER_CHECK
    for command in ("git", "rev-parse --is-inside-work-tree", "git rev-parse", "O1 covers", "git\n",
                    "python", "tests/probe.py", DRIVER_CHECK + "\n"):
        row["requirements"]["driver"] = command
        path.write_text(json.dumps(row))
        git_in(p.root, "add", "--", str(path))
        git_in(p.root, "commit", "-q", "--amend", "--no-edit")
        p.unit("check", error="COVERAGE", message="missing spec requirement or exact command line: driver")


def test_progress_r1_crlf(native_progress):
    from test_usage_capture import fixture_driver

    p = native_progress
    notes = p.prepare(verification=VERIFICATION)
    git_in(p.root, "config", "core.autocrlf", "true")
    project = p.planning / "PROJECT.md"
    original = project.read_bytes()
    for path in p.planning.rglob("*"):
        if path.is_file():
            path.unlink()
    git_in(p.root, "checkout-index", "--all", "--force")
    git_in(p.root, "add", "-u")
    assert not git_in(p.root, "status", "--porcelain")
    assert project.read_bytes() == original.replace(b"\n", b"\r\n") != original
    assert p.unit("setup")["project_sha256"] == hashlib.sha256(original).hexdigest()
    assert p.unit("check")["status"] == "ready"
    spec = notes / "phase-1-spec.md"
    clean = spec.read_bytes()
    for edit in (clean.replace(b"\r\n", b"\n", 1), clean + b"edited\r\n", clean.replace(b"\r\n", b"\r\r\n")):
        spec.write_bytes(edit)
        p.unit("check", error="UNCOMMITTED")
    spec.write_bytes(clean)
    # Start on the CRLF checkout. The review and record cite the committed LF bytes.
    _, path, _ = verified_candidate(p, notes=notes, change=lambda _: spec.write_bytes(clean.replace(b"\r\n", b"\n")))
    verified_record(p, notes, path, attest(p, fixture_driver(p)))
    commit(p.root)
    spec.write_bytes(clean)
    assert p.unit("complete")["status"] == "complete"
    git_in(p.root, "config", "core.autocrlf", "false")
    p.unit("setup", error="UNCOMMITTED")
    attributes = p.root / ".gitattributes"
    attributes.write_text("*.md text eol=crlf\n*.json text eol=crlf\n")
    assert p.unit("setup")["status"] == "plan_approved"
    attributes.write_text("*.md text eol=crlf filter=sentinel\n")
    git_in(p.root, "config", "filter.sentinel.clean", "touch RAN; cat")
    git_in(p.root, "config", "filter.sentinel.smudge", "touch RAN; cat")
    p.unit("setup", error="UNCOMMITTED")
    assert not (p.root / "RAN").exists()


def test_progress_r1_interrupted_link(native_progress):
    p = native_progress
    notes = p.prepare(verification=VERIFICATION)
    p.unit("start", expect=p.unit("status")["token"])
    checkpoint = notes / "phase-1-progress.json"
    alias = notes / ".progress-abc123"
    alias.hardlink_to(checkpoint)
    p.unit("status", error="UNSAFE_PATH", message=alias.name)
    alias.unlink()
    p.unit("status", error="UNCOMMITTED")
    commit(p.root)
    alias.hardlink_to(checkpoint)
    p.unit("status", error="UNSAFE_PATH", message=alias.name)
    assert alias.samefile(checkpoint) and alias.stat().st_nlink == 2
    alias.unlink()
    assert p.unit("status")["status"] == "active"
    alias.symlink_to(checkpoint)
    other = notes / "unrelated"
    other.hardlink_to(checkpoint)
    p.unit("status", error="UNSAFE_PATH", message="single ordinary file")
    assert alias.is_symlink() and other.samefile(checkpoint)


def test_progress_r1_literal_evidence(native_progress):
    p = native_progress
    notes = p.prepare()
    p.legacy_start()
    record = p.finish(notes)
    output = notes.parent / "evidence/phase-1/git.txt"
    for name in ("run[1].log", "what?.txt", "10:30.log"):
        output.with_name(name).write_bytes(output.read_bytes())
        output.with_name("run1.log").write_text("other")
        output.with_name("what1.txt").write_text("other")
        record.write_text(record.read_text().replace("evidence:\n", "evidence:\n  - path: " +
                          str(output.with_name(name).relative_to(p.root)) + "\n    sha256: " + progress_digest(output) + "\n"))
    commit(p.root)
    assert p.unit("complete")["status"] == "complete"


class LockedUnit:
    """The project selects one obligation, a failing contract and an already-green guard."""

    def __init__(self, project, name="reader", delegated=False, goldens=None, execution=None, verification=None,
                 *, indexed=False):
        self.p, self.name = project, name
        root = project.root
        acceptance_dir = "tests/acceptance" if indexed else "tests/checks"  # an index counts no module under tests
        project.settings.write_text(json.dumps(dict(planning_dir="my plans", acceptance_dir=acceptance_dir,
                                                    golden_dir="expected")))
        self.test = root / acceptance_dir / f"milestones/{name}/phase-1/test_{name}.py"
        self.test.parent.mkdir(parents=True)
        shutil.copyfile(project.plugin / "skills/process-phase/pytest/phase_selection.py",
                        (root / acceptance_dir).parent / "conftest.py")
        (root / "pytest.ini").write_text(
            f"[pytest]\nphase_acceptance_dir = {acceptance_dir}\nphase_planning_dir = my plans\n")
        self.helper = self.test.with_name("helper.txt")
        self.fixture = root / f"data/{name}/original"
        self.golden = root / f"expected/{name}.txt"
        self.source = root / f"src/{name}.py"
        for path in (self.helper, self.fixture, self.golden, self.source):
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text("42\n")
        self.source.write_text("answer = 0\n")
        # Starting, and a wave, need the verified source in the approval commit.
        self.p.prove_index(name, **{name: (f"Provide the {name} fixture answer.", f"src/{name}.py")})
        self.code = f"""from pathlib import Path

def test_answer():
    from src.{name} import answer
    expected = Path('expected/{name}.txt').read_text()
    assert str(answer) == expected.strip(), 'wrong total'

def test_guard():
    assert Path('data/{name}/original').read_text() == Path(__file__).with_name('helper.txt').read_text()
"""
        self.test.write_text(self.code)
        self.node = f"{self.test.relative_to(root)}::test_answer"
        self.guard = f"{self.test.relative_to(root)}::test_guard"
        base = git_in(project.root, "rev-parse", "main") if verification else project.project
        self.contract = dict(base=base, acceptance_dir=acceptance_dir, golden_dir="expected",
                             cases={self.node: dict(requirement="REQ-1", red="wrong total"),
                                    self.guard: dict(requirement="REQ-1", red=None)},
                             fixtures=[f"data/{name}"], goldens=goldens or [f"expected/{name}.txt"])
        self.verification = verification
        self.notes = project.prepare(name, delegated, self.contract, execution, verification)
        self.red = self.notes / "phase-1-red.json"
        self.green = self.notes / "phase-1-green.json"
        self.ruling = self.notes / "phase-1-tests.md"
        self.lock = self.notes / "phase-1-testlock.json"
        self.approval = self.notes / "phase-1-approval.json"

    def revise_spec(self, declaration=None):
        """Construct a different initial approval in this disposable project, before start."""
        spec = self.notes / "phase-1-spec.md"
        row = json.loads(self.approval.read_bytes())
        if declaration is None:
            row["acceptance"] = self.contract
            declaration = "dvt-acceptance " + json.dumps(self.contract)
        else:
            del row["acceptance"]
        spec.write_text(spec.read_text().partition("dvt-acceptance")[0] + declaration + "\n")
        row["spec_sha256"] = progress_digest(spec)
        self.p.decide(self.notes, row)
        self.approval.write_text(json.dumps(row))
        git_in(self.p.root, "add", "-A")
        git_in(self.p.root, "commit", "-q", "--amend", "--no-edit")

    def start(self):
        if self.verification is None:
            data = self.p.legacy_start(self.name)
        else:
            data = self.p.unit("status", self.name)
            assert data["verification"] == self.verification
            self.p.move("start", self.name, harness=data["verification"]["driver"])
        assert data["acceptance"] == self.contract

    def act(self, action, *args, run=False, **options):
        if action in ("red", "green", "lock", "relock"):
            args += ("--expect", self.p.unit("status", self.name)["token"])
        if run:
            args += ("--run-pytest",)
        return self.p.run("milestone", action, "--name", self.name, "--phase", "phase-1",
                          "--harness", "claude", *args, **options)

    def fail(self):
        result = self.act("red", run=True)
        report = json.loads(self.red.read_bytes())
        assert result["red_sha256"] == progress_digest(self.red)
        assert report["exit"] == 1 and set(report["selected"]) == {self.node, self.guard}
        assert report["calls"] == {self.node: "wrong total", self.guard: None}
        return result

    def approve(self, dec=None, decision=None):
        approval = json.loads(self.approval.read_bytes())
        fields = {k: approval[k] for k in ("project", "planning_dir", "milestone", "phase")}
        previous = progress_digest(self.lock) if self.lock.exists() else None
        verdict = dict(fields, scope="testlock", decision=decision or approval["decision"],
                       approval_sha256=progress_digest(self.approval), red_sha256=progress_digest(self.red),
                       previous=previous, dec=dec)
        self.ruling.write_text("Checked the failing assertion and guard.\ndvt-decision " + json.dumps(verdict) + "\n")
        commit(self.p.root)

    def initial(self):
        self.start()
        self.fail()
        self.approve()
        self.act("lock")
        commit(self.p.root)
        assert self.act("check-lock")["lock_sha256"] == progress_digest(self.lock)

    def implement(self, answer=42):
        entry = f"def {self.name}(): return answer\n" if self.verification and self.p.objectives else ""
        self.source.write_text(f"answer = {answer}\n" + entry)
        self.p.prove_index(self.name)
        commit(self.p.root)
        self.act("green", run=True)
        result = json.loads(self.green.read_bytes())
        assert result["exit"] == 0 and result["calls"] == {self.node: None, self.guard: None}
        assert result["lock_sha256"] == progress_digest(self.lock)
        commit(self.p.root)
        assert self.act("verify")["green_sha256"] == progress_digest(self.green)

    def record(self, omit=()):
        record = self.p.finish(self.notes)
        extra = "".join(f"  - path: {path.relative_to(self.p.root)}\n    sha256: {progress_digest(path)}\n"
                        for path in (self.lock, self.ruling, self.red, self.green) if path not in omit)
        record.write_text(record.read_text().replace("evidence:\n", "evidence:\n" + extra))
        commit(self.p.root)
        return record


def test_acceptance_contract_and_authority(native_progress):
    p = native_progress
    a = LockedUnit(p)
    for path in ("skills/phase-tests/SKILL.md", "skills/process-milestone-phase/SKILL.md",
                 "agents/phase-test-writer.md"):
        guide = (p.plugin / path).read_text()
        assert "dvt-acceptance" in guide and "milestones/" in guide and "human" in guide
    with prior_progress_writer(p):
        a.act("red", run=True, error="INVALID_TRANSITION")
    a.start()
    a.act("red", error="USAGE", message="--run-pytest")
    a.act("lock", error="MISSING_RED")
    a.act("green", run=True, error="MISSING_LOCK")
    a.fail()
    commit(p.root)
    a.act("lock", error="MISSING_RULING")
    a.approve(decision="delegated (auto=true) approved")
    a.act("lock", error="BAD_APPROVAL")
    a.approve()
    a.helper.write_text("changed since the red run")
    commit(p.root)
    a.act("lock", error="STALE_PROOF")
    a.helper.write_text("42\n")
    commit(p.root)
    a.act("lock")
    commit(p.root)
    a.act("lock", error="LOCK_EXISTS")
    a.act("green", run=True, error="TEST_OUTCOME")
    a.source.write_text("import pytest\npytest.skip('missing implementation')\n")
    p.prove_index()
    commit(p.root)
    a.act("green", run=True, error="TEST_OUTCOME")
    a.act("verify", error="MISSING_GREEN")
    assert not (p.planning / "STATE.md").exists()


def test_acceptance_two_units_and_human_relock(native_progress):
    p = native_progress
    # Both goldens changed on the same topic. Each approval owns only its own.
    a = LockedUnit(p, delegated=True)
    b = LockedUnit(p, "writer")
    a.initial()
    a.implement()
    b.initial()
    b.implement()
    frozen = progress_files(b.notes)
    original, old_green = a.lock.read_bytes(), a.green.read_bytes()
    a.lock.write_bytes(b.lock.read_bytes())
    a.act("check-lock", error="UNCOMMITTED")
    a.lock.write_bytes(original)
    a.test.write_text(a.code.replace("str(answer)", "str(answer - 1)"))
    a.golden.write_text("43\n")
    b.act("verify")  # A's pending edits must not invalidate B's disjoint contract.
    commit(p.root)
    a.act("verify", error="LOCK_DRIFT")
    b.act("verify")
    a.act("lock", error="LOCK_EXISTS")
    a.fail()
    a.approve("DEC-002")
    a.act("relock", "--dec", "DEC-002", error="BAD_APPROVAL")
    a.approve("DEC-002", decision="owner approved")
    a.act("relock", "--dec", "DEC-002", error="NEEDS_DEC")
    register = p.planning / "DECISIONS.md"
    marker = f"relock reader/phase-1 {progress_digest(a.lock)} {progress_digest(a.red)}"
    row = f"| DEC-002 | 2026-01-01 | {marker} | test_answer omitted offset, subtract one | owner approved |\n"
    register.write_text(row.replace("reader/", "writer/"))
    commit(p.root)
    a.act("relock", "--dec", "DEC-002", error="NEEDS_DEC")
    register.write_text(row)
    commit(p.root)
    a.act("relock", "--dec", "DEC-002")
    commit(p.root)
    assert json.loads(a.lock.read_bytes())["previous"] == hashlib.sha256(original).hexdigest()
    assert a.green.read_bytes() == old_green
    a.act("verify", error="STALE_PROOF")
    a.implement(44)
    record = a.record()
    assert p.unit("complete")["record_sha256"] == progress_digest(record)
    assert progress_files(b.notes) == frozen
    b.act("verify")
    a.source.write_text("answer = 45\n")
    p.prove_index()
    commit(p.root)
    assert p.unit("status")["status"] == "complete"
    a.golden.write_text("change after landing without a current declaration\n")
    commit(p.root)
    b.act("verify", error="GOLDENS_CHANGED")
    assert p.unit("status")["status"] == "complete"
    a.lock.write_bytes(original)
    commit(p.root)
    p.unit("complete", error="BAD_RECORD")


def test_acceptance_bad_runs(native_progress):
    p = native_progress
    a = LockedUnit(p)
    a.start()
    for code in ("", "import no_such_module_on_collection", "def test_answer(missing_fixture): pass",
                 "import pytest\ndef test_answer(): pytest.skip('later')",
                 a.code.replace("test_answer", "test_elsewhere"),
                 a.code.replace("wrong total", "unrelated assertion"), a.code.replace("str(answer)", "str(unknown)"),
                 a.code.replace("str(answer)", "str(42)"),
                 a.code.replace("def test_guard():", "def test_guard():\n    assert False")):
        a.test.write_text(code)
        commit(p.root)
        a.act("red", run=True, error="TEST_OUTCOME")
    a.test.write_text(a.code)
    ini = p.root / "pytest.ini"
    config = ini.read_text()
    for opts in ("--collect-only", "-k answer", "--deselect=" + a.node):
        ini.write_text(config + f"addopts = {opts}\n")
        commit(p.root)
        a.act("red", run=True, error="TEST_OUTCOME")
    assert not a.red.exists() and not a.lock.exists()


def test_acceptance_inventory(native_progress):
    p = native_progress
    a = LockedUnit(p)
    a.initial()
    for path in (a.fixture, a.helper, a.test, a.golden):
        data = path.read_bytes()
        path.unlink()
        a.act("check-lock", error="UNCOMMITTED")
        path.write_bytes(data + b"# edit\n")
        a.act("check-lock", error="UNCOMMITTED")
        path.write_bytes(data)
    for parent in (a.fixture.parent, a.test.parent, a.golden.parent):
        extra = parent / "extra"
        extra.write_text("untracked")
        a.act("check-lock", error="UNCOMMITTED")
        extra.unlink()
        extra.symlink_to(a.source)
        a.act("check-lock", error="UNSAFE_PATH")
        extra.unlink()
    extra = a.golden.with_name("forgotten")
    extra.write_text("undeclared")
    # A file shaped like a sibling approval cannot confer authority by itself.
    fake = p.planning / "milestones/other/notes/phase-1-approval.json"
    fake.parent.mkdir(parents=True)
    fake.write_text(json.dumps(dict(json.loads(a.approval.read_bytes()), milestone="other",
                                    acceptance=dict(a.contract, goldens=["expected/forgotten"]))))
    commit(p.root)
    a.act("check-lock", error="GOLDENS_CHANGED")
    extra.unlink()
    fake.unlink()
    commit(p.root)
    for path in (a.fixture.with_name("new"), a.test.with_name("new"), a.helper, a.golden):
        original = path.read_bytes() if path.exists() else None
        path.write_text("changed")
        commit(p.root)
        a.act("check-lock", error="LOCK_DRIFT")
        path.unlink() if original is None else path.write_bytes(original)
        commit(p.root)
    a.act("check-lock")
    a.lock.unlink()
    commit(p.root)
    a.act("lock", error="BAD_LOCK")


@pytest.mark.parametrize("problem", ["uncited", "stale", "foreign"])
def test_acceptance_bad_history(native_progress, problem):
    p = native_progress
    a = LockedUnit(p)
    a.initial()
    a.implement()
    if problem == "stale":
        a.source.write_text("answer = 0\n")
        p.prove_index()
        commit(p.root)
        a.act("verify", error="STALE_PROOF")
    elif problem == "foreign":
        a.lock.write_text(a.lock.read_text().replace('"milestone": "reader"', '"milestone": "writer"'))
        commit(p.root)
        a.act("check-lock", error="BAD_LOCK")
    record = a.record([a.green] if problem == "uncited" else [])
    code = {"uncited": "BAD_RECORD", "stale": "STALE_PROOF", "foreign": "BAD_LOCK"}[problem]
    p.unit("complete", error=code)
    p.successor(a.notes, record, template={k: v for k, v in json.loads(a.approval.read_bytes()).items()
                                         if k != "acceptance"})
    p.unit("status", phase="phase-2", error=code)


def test_acceptance_opt_in_cannot_disappear(native_progress):
    p = native_progress
    a = LockedUnit(p)
    a.start()
    receipt = json.loads(a.approval.read_bytes())
    receipt["previous"] = progress_digest(a.approval)
    del receipt["acceptance"]
    a.approval.write_text(json.dumps(receipt))
    commit(p.root)
    p.unit("status", error="BAD_ACCEPTANCE")
    git_in(p.root, "reset", "--soft", "HEAD~")
    spec = a.notes / "phase-1-spec.md"
    spec.write_text(spec.read_text().split("dvt-acceptance")[0])
    receipt["spec_sha256"] = progress_digest(spec)
    p.decide(a.notes, receipt)
    a.approval.write_text(json.dumps(receipt))
    commit(p.root)
    p.unit("status", error="BAD_ACCEPTANCE")


@pytest.mark.parametrize("side", ["dvtm"])
def test_acceptance_roadmap_inventory(tmp_path, side):
    """Legacy locks retain their fields. A phase ID or directory membership change must surface."""
    p = ProgressProject(tmp_path, side, "phase")
    project = p.root
    p.run("setup", "--base-branch", "main")
    (p.planning / "ROADMAP.md").write_text(ROADMAP)
    p.run("init", "--phase", "1")
    test = project / "tests/acceptance/p01_scan/test_scan.py"
    test.parent.mkdir(parents=True, exist_ok=True)
    test.write_text("def test_scan(): assert True\n")
    folder = project / "data"
    folder.mkdir(exist_ok=True)
    (folder / "before").write_text("existing")
    result = p.run("testlock", "--phase", "01", "--write", "--fixture", "data")
    lock = project / result["lock"]
    original = lock.read_bytes()
    extra = folder / "after"
    extra.write_text("new")
    result = p.run("check", "--testlock", "01", error="CHECK_FAILED")
    assert result["issues"][0]["message"] == "fixture added after lock"
    assert lock.read_bytes() == original
    extra.unlink()
    payload = json.loads(original)
    lock.write_text(json.dumps(dict(payload, phase="02")))
    result = p.run("check", "--testlock", "01", error="CHECK_FAILED")
    assert result["issues"][0]["message"] == "wrong phase in test lock"
    # The original writer recorded fixture_sources for re-lock, without a membership gate.
    payload.pop("fixture_inventory", None)
    lock.write_text(json.dumps(payload))
    extra.write_text("later phase")
    p.run("check", "--testlock", "01")
    (folder / "before").write_text("changed")
    result = p.run("check", "--testlock", "01", error="CHECK_FAILED")
    assert [i["message"] for i in result["issues"]] == ["locked fixture modified"]
    (folder / "before").write_text("existing")
    del payload["fixture_sources"]
    lock.write_text(json.dumps(payload))
    p.run("check", "--testlock", "01")


def test_acceptance_historical_base(native_progress):
    """Moving main to the recorded revision cannot change the original merge base."""
    p = native_progress
    a = LockedUnit(p)
    a.initial()
    a.implement()
    record = a.record()
    git_in(p.root, "switch", "-q", "main")
    git_in(p.root, "merge", "--ff-only", "topic/work")
    assert p.unit("complete")["record_sha256"] == progress_digest(record)
    (p.root / "pyproject.toml").write_text("[project]\nversion = '2.0'\n")
    commit(p.root)
    assert p.unit("status")["record_sha256"] == progress_digest(record)
    a.fixture.write_text("later data\n")
    a.golden.write_text("later golden\n")
    commit(p.root)
    assert a.act("complete", run=True)["replayed"] == ["red", "green"]
    a.helper.write_text("tamper")
    commit(p.root)
    p.unit("complete", error="LOCK_DRIFT")


def test_acceptance_branch_and_delivery(native_progress):
    p = native_progress
    a = LockedUnit(p, verification=VERIFICATION)
    p.settings.write_text(json.dumps(dict(json.loads(p.settings.read_text()), phase_branch_check=True)))
    commit(p.root)
    git_in(p.root, "switch", "-qc", "other")
    a.helper.write_text("unregistered work")
    commit(p.root)
    git_in(p.root, "switch", "-q", "topic/work")
    p.unit("branch", error="UNREGISTERED_BRANCH")
    (p.plugin / "skills/process-phase/scripts/milestone_tests.py").unlink()
    p.unit("status", error="MISSING_HELPER")


@pytest.mark.parametrize("dependency", ["untracked", "ignored", "edited"])
def test_acceptance_committed_execution(native_progress, dependency):
    p = native_progress
    a = LockedUnit(p)
    a.initial()
    a.source.write_text("from src.extra import answer\n")
    extra = a.source.with_name("extra.py")
    if dependency == "edited":
        extra.write_text("answer = 0\n")
    if dependency == "ignored":
        (p.root / ".gitignore").write_text("src/extra.py\n")
    commit(p.root)
    extra.write_text("answer = 42\n")
    p.env["PYTHONPATH"] = str(p.root)
    a.act("green", run=True, error="TEST_OUTCOME", message="pytest exited 1")
    assert not a.green.exists()
    p.prove_index(extra=("Hold the imported answer.", "src/extra.py"))
    git_in(p.root, "add", "-f", "src/extra.py", "docs/components")
    git_in(p.root, "commit", "-qm", "include the dependency")
    p.env["PYTEST_ADDOPTS"] = "--collect-only"
    a.act("green", run=True)
    commit(p.root)
    a.act("verify")
    extra.write_text("answer = 0\n")
    p.prove_index()
    a.act("verify", error="UNCOMMITTED", message="src/extra.py")
    commit(p.root)
    a.act("verify", error="STALE_PROOF")


def test_acceptance_interpreter_overlay(native_progress):
    import venv

    p = native_progress
    a = LockedUnit(p)
    env = p.root.parent / "runner"
    venv.EnvBuilder(with_pip=False, system_site_packages=True).create(env)
    python = p.env["DVT_PYTHON"] = str(env / "bin/python")
    p.env["PYTHONUSERBASE"] = str(p.root.parent / "user")
    packages, user = map(Path, subprocess.check_output(
        [python, "-c", "import site; print(site.getsitepackages()[0]); print(site.getusersitepackages())"],
        env=p.env, text=True).splitlines())
    inherited = p.root.parent / "inherited/site-packages"
    p.env["PYTHONPATH"] = str(inherited)
    editable = p.root.parent / "editable"
    checkout = p.root / "site-packages"
    user_extra = p.root.parent / "user-extra/site-packages"
    for path in (inherited, user, user_extra, editable, checkout):
        path.mkdir(parents=True)
        (path / "outside_snapshot.py").write_text("answer = 42\n")
    (user / "extra.pth").write_text(str(user_extra) + "\n")
    # Like uv run --with pytest, the interpreter exposes pytest outside purelib.
    dependencies = [path for path in sys.path if Path(path).name in ("site-packages", "dist-packages")]
    (packages / "overlay.pth").write_text(
        "import os; os.environ['PTH_RAN'] = '1'\n" +
        "\n".join([*dependencies, str(editable), str(checkout)]) + "\n")
    a.source.write_text("import importlib.util, os\nassert 'PTH_RAN' not in os.environ\n"
                        "assert importlib.util.find_spec('outside_snapshot') is None\nanswer = 0\n")
    commit(p.root)
    a.start()
    a.fail()


def test_acceptance_snapshot_boundary(native_progress):
    p = native_progress
    a = LockedUnit(p)
    a.source.write_text("answer = 42\n")
    commit(p.root)
    a.start()
    # An unrelated dirty implementation file must not manufacture red either.
    extra = a.source.with_name("extra.py")
    a.source.write_text("from src.extra import answer\n")
    extra.write_text("answer = 42\n")
    commit(p.root)
    extra.write_text("answer = 0\n")
    a.act("red", run=True, error="TEST_OUTCOME", message="pytest exited 0")
    extra.write_text("answer = 0\nassert not __import__('pathlib').Path('.git').exists()\n")
    (p.root / ".gitattributes").write_text("src/extra.py filter=sentinel\n")
    commit(p.root)
    # A raw object read never invokes checkout filters or follows project links.
    p.env.update(GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="filter.sentinel.smudge",
                 GIT_CONFIG_VALUE_0="echo answer=42")
    a.fail()
    a.red.unlink()
    ini = p.root / "pytest.ini"
    ini.write_text(ini.read_text() + "pythonpath = ../outside\n")
    commit(p.root)
    a.act("red", run=True, error="TEST_OUTCOME")
    outside = p.root.parent / "outside.py"
    outside.write_text("answer = 0\n")
    extra.unlink()
    extra.symlink_to(outside)
    commit(p.root)
    a.act("red", run=True, error="UNSAFE_PATH")
    assert not a.red.exists()


def test_acceptance_shared_history(native_progress):
    p = native_progress
    a = LockedUnit(p)
    b = LockedUnit(p, "writer", goldens=["expected/reader.txt", "expected/writer.txt"])
    b.contract["fixtures"].append("data/reader")
    b.test.write_text(b.code + "\n    assert Path('expected/reader.txt').read_text() == Path('data/reader/original').read_text()\n")
    b.revise_spec()
    a.initial()
    a.implement()
    b.initial()
    b.implement()
    a.golden.write_text("shared edit\n")
    commit(p.root)
    for unit in (a, b):
        unit.act("verify", error="LOCK_DRIFT")
    a.golden.write_text("42\n")
    commit(p.root)
    record = a.record()
    landed = p.unit("complete")
    retained = progress_files(a.notes)
    (p.root / "pyproject.toml").write_text("[project]\nversion = '2.0'\n")
    p.settings.write_text(json.dumps(dict(json.loads(p.settings.read_text()), phase_branch_check=False)))
    commit(p.root)
    assert p.unit("status")["record_sha256"] == progress_digest(record)
    b.act("verify")  # pytest.ini is in force, unrelated config did not change these tests.
    for path in (a.fixture, a.golden, a.test.parents[2] / "conftest.py"):
        old = path.read_bytes() if path.exists() else None
        path.write_text("# shared change\n")
        commit(p.root)
        b.act("verify", error="LOCK_DRIFT")
        assert p.unit("complete")["record_revision"] == landed["record_revision"]
        path.unlink() if old is None else path.write_bytes(old)
        commit(p.root)
    assert progress_files(a.notes) == retained
    a.golden.write_text("later update\n")
    commit(p.root)
    template = json.loads(a.approval.read_bytes())
    del template["acceptance"]
    p.successor(a.notes, record, template=template)
    with prior_progress_writer(p):
        assert p.unit("status", phase="phase-2")["status"] == "ready"
    a.helper.write_text("tampered")
    commit(p.root)
    p.unit("status", phase="phase-2", error="LOCK_DRIFT")


def test_acceptance_diagnostic_cache(native_progress):
    p = native_progress
    a = LockedUnit(p)
    (p.root / ".gitignore").write_text("__pycache__/\nignored.py\n")
    commit(p.root)
    a.start()
    env = {k: v for k, v in p.env.items() if k != "PYTHONDONTWRITEBYTECODE"}
    args = ["-m", "pytest", "--milestone", "reader/phase-1"]
    cache = a.test.parent / "__pycache__"
    # The launcher disables bytecode. A developer running pytest directly can still leave a cache.
    launched = subprocess.run([p.plugin / "bin/dvt-python", *args], cwd=p.root, env=env, capture_output=True)
    assert launched.returncode == 1 and not list(cache.glob("*.pyc"))
    done = subprocess.run([sys.executable, *args], cwd=p.root, env=env, capture_output=True)
    assert done.returncode == 1 and list(cache.glob("*.pyc"))
    a.fail()
    a.approve()
    a.act("lock")
    commit(p.root)
    a.act("check-lock")
    for path in (cache / "ignored.py", a.test.with_name("ignored.py"), a.test.with_suffix(".pyc")):
        path.write_text("unexpected")
        a.act("check-lock", error="UNCOMMITTED")
        path.unlink()
    a.implement()
    a.record()
    assert p.unit("complete")["status"] == "complete"


def test_acceptance_project_config(native_progress):
    p = native_progress
    a = LockedUnit(p)
    (p.root / "pytest.ini").unlink()
    config = p.root / "pyproject.toml"
    config.write_text('[project]\nversion = "1.0"\n[tool.pytest.ini_options]\n'
                      'phase_acceptance_dir = "tests/checks"\nphase_planning_dir = "my plans"\n')
    commit(p.root)
    a.initial()
    a.implement()
    config.write_text(config.read_text().replace("1.0", "2.0"))
    commit(p.root)
    a.act("verify")
    config.write_text(config.read_text() + 'addopts = "--collect-only"\n')
    commit(p.root)
    a.act("verify", error="LOCK_DRIFT")


@pytest.mark.parametrize("form", ["- {}", "> {}", "`{}`", "prose"])
def test_acceptance_marker_syntax(native_progress, form):
    p = native_progress
    a = LockedUnit(p, verification=VERIFICATION)
    if form == "prose":
        a.revise_spec("dvt-acceptance is optional for this phase.\n# About `dvt-acceptance`")
        assert "acceptance" not in p.unit("status")
    else:
        a.revise_spec(form.format("dvt-acceptance " + json.dumps(a.contract)))
        p.unit("status", error="BAD_ACCEPTANCE")


@pytest.mark.parametrize("kind", ["import", "unittest", "cli", "subprocess"])
def test_acceptance_intended_call_failure(native_progress, kind):
    a = LockedUnit(native_progress)
    if kind == "unittest":
        a.test.write_text("import unittest\nclass Case(unittest.TestCase):\n"
                          "    def test_answer(self): self.fail('wrong total')\ndef test_guard(): pass\n")
        case = a.contract["cases"].pop(a.node)
        a.node = a.node.replace("::", "::Case::")
        a.contract["cases"][a.node] = case
    else:
        code, message = {
            "import": ("import src.missing", "No module named 'src.missing'"),
            "cli": ("raise SystemExit(2)", "2"),
            "subprocess": ("import subprocess\n    raise subprocess.CalledProcessError(2, 'reader')",
                           "Command 'reader' returned non-zero exit status 2."),
        }[kind]
        a.test.write_text(a.code.replace("from src.reader import answer", code))
        a.contract["cases"][a.node]["red"] = message
    a.revise_spec()
    a.start()
    if kind == "unittest":
        good = a.test.read_text()
        a.test.write_text(good.replace("def test_answer(self):", "def test_answer(self): pass\n    def setUp(self):"))
        commit(native_progress.root)
        a.act("red", run=True, error="TEST_OUTCOME")
        a.test.write_text(good)
        commit(native_progress.root)
    result = a.act("red", run=True)
    assert result["exit"] == 1 and result["calls"] == {a.node: a.contract["cases"][a.node]["red"], a.guard: None}
    a.approve()
    a.act("lock")


def test_acceptance_expected_only_note(native_progress):
    """Manufacture the entire expected green from Git while the actual implementation still fails."""
    p = native_progress
    a = LockedUnit(p)
    a.initial()
    raw = json.loads(a.lock.read_bytes())
    note = {k: raw[k] for k in ("project", "planning_dir", "milestone", "phase", "files", "approval_sha256")}
    entry = git_in(p.root, "ls-tree", "HEAD", "--", "src/reader.py").partition("\t")[0]
    note.update(format=json.loads(a.red.read_bytes())["format"], head=git_in(p.root, "rev-parse", "HEAD"),
                checkpoint_sha256=progress_digest(a.notes / "phase-1-progress.json"),
                lock_sha256=progress_digest(a.lock), product={"src/reader.py": entry.replace(" blob ", " ")},
                selected=sorted(a.contract["cases"]), calls={key: None for key in a.contract["cases"]}, exit=0)
    a.green.write_text(json.dumps(note, sort_keys=True, indent=2) + "\n")
    commit(p.root)
    a.act("verify", error="STALE_PROOF")
    a.record()
    p.unit("complete", error="STALE_PROOF")


def test_acceptance_observations_and_replay(native_progress):
    import venv

    p = native_progress
    a = LockedUnit(p)
    a.initial()
    a.implement()
    for path, outcome in ((a.red, "failed"), (a.green, "passed")):
        note = json.loads(path.read_bytes())
        execution = note["execution"]
        assert execution["pytest"] and execution["python"]
        assert execution["tree"] == git_in(p.root, "rev-parse", note["head"] + "^{tree}")
        reports = execution["reports"][a.node]
        assert [row["when"] for row in reports] == ["setup", "call", "teardown"]
        assert [row["outcome"] for row in reports] == ["passed", outcome, "passed"]
        assert all(row["duration_ns"] >= 0 for row in reports)
    before = progress_files(p.root)
    assert a.act("verify", run=True)["replayed"] == ["red", "green"]
    assert progress_files(p.root) == before
    a.act("check-lock", run=True, error="USAGE")
    # Without pytest, checking the stored observations still works. Explicit replay must fail.
    empty = p.root.parent / "without pytest"
    venv.EnvBuilder(with_pip=False).create(empty)
    p.env["DVT_PYTHON"] = str(empty / "bin/python")
    a.act("verify")
    a.act("verify", run=True, error="TEST_OUTCOME")
    p.env["DVT_PYTHON"] = sys.executable
    # Rehashing cannot hide missing imports or a skipped stage.
    git_in(p.root, "reset", "--soft", "HEAD~")
    name = a.test.relative_to(p.root).as_posix()
    module = execution["imports"].pop(name)
    note.pop("execution_sha256")
    note["execution_sha256"] = hashlib.sha256((json.dumps(note, sort_keys=True, indent=2) + "\n").encode()).hexdigest()
    a.green.write_text(json.dumps(note, sort_keys=True, indent=2) + "\n")
    commit(p.root)
    a.act("verify", error="STALE_PROOF")
    git_in(p.root, "reset", "--soft", "HEAD~")
    execution["imports"][name] = module
    reports[0]["outcome"] = "skipped"
    note.pop("execution_sha256")
    note["execution_sha256"] = hashlib.sha256((json.dumps(note, sort_keys=True, indent=2) + "\n").encode()).hexdigest()
    a.green.write_text(json.dumps(note, sort_keys=True, indent=2) + "\n")
    commit(p.root)
    a.act("verify", error="STALE_PROOF")
    a.record()
    p.unit("complete", error="STALE_PROOF")


def test_acceptance_decision_parsed_once(native_progress, monkeypatch):
    import runpy
    from types import SimpleNamespace
    from unittest.mock import Mock

    p = native_progress
    a = LockedUnit(p)
    a.start()
    a.fail()
    a.approve()
    monkeypatch.chdir(p.root)
    scripts = p.plugin / "skills/process-phase/scripts"
    tool = SimpleNamespace(**runpy.run_path(str(scripts / "phase_tool.py")))
    state = runpy.run_path(str(scripts / "milestone_state.py"))
    db = state["Checkout"](p.root.resolve(), tool)
    unit = state["Milestone"](db, "my plans", "reader", "phase-1")
    approved = unit.state(db.head)
    helper = unit.tests
    loads = Mock(wraps=json.loads)
    monkeypatch.setattr(json, "loads", loads)
    assert helper.decision(db.head, approved, progress_digest(a.red), None, None) == progress_digest(a.ruling)
    assert loads.call_count == 1


def execution_tracks(p, *groups, limit=2, accounts=1, trials=False):
    """Use installed scripts, explicitly configured offline identities and real Git search inputs."""
    p.bin = p.root.parent / "offline tools"
    p.bin.mkdir(exist_ok=True)
    p.env["PATH"] = str(p.bin) + os.pathsep + p.env["PATH"]
    for name in ("codex", "qwen", "claude"):
        program = p.bin / name
        program.write_text('#!/bin/sh\ntouch "$HOME/unauthorized"\nexit 99\n')
        program.chmod(0o755)
    settings = p.root / ".devtools"
    (settings / "coders.toml").write_text(f"""[roles]
coders = ["codex/a", "codex/b", "qwen/c"]
[parallel]
max_tracks = {limit}
max_sessions_per_account = {accounts}
""")
    (p.root / ".gitignore").write_text(".devtools/coders.local.toml\n")
    p.local = settings / "coders.local.toml"
    if trials:
        p.local.write_text('[trials]\ncoders=["qwen/c"]\nprimaries=["codex"]\nmax_runs_per_phase=1\n')
    p.writes = []
    p.peaks = []
    p.active = 0
    waves = []
    for group in groups:
        tracks = []
        for name in group:
            other = name in ("second", "trial")
            track = dict(id=name, role="phase-implementer", coder="qwen/c" if other else "codex/a",
                         account="default", requirements=["REQ-1"], paths=[f"src/{name}.py"],
                         max_added=2, search=name)
            if name == "trial":
                track.update(trial_of="reader", paths=["src/reader.py"])
            tracks.append(track)
        waves.append(tracks)
    return dict(base=p.project, waves=waves)


def execution_search(p, contract):
    directory = p.root / "docs/components"
    for item in ("receipts", "decisions"):
        (directory / item).mkdir(exist_ok=True, parents=True)
    for wave in contract["waves"]:
        for track in wave:
            key = track["search"]
            receipt = dict(version=1, id=key, head=git_in(p.root, "rev-parse", "HEAD"),
                           query="compute answer", time="2026-01-01", modules=[], hits=[])
            decision = dict(version=1, id=key, action="adapt", reason="extend existing answer",
                            files=track["paths"], receipts=[key])
            (directory / "receipts" / f"{key}.json").write_text(json.dumps(receipt))
            (directory / "decisions" / f"{key}.json").write_text(json.dumps(decision))


INDEX_PROOF = "docs/components/verification.json"


def index_tracks(p, contract, later=()):
    """Commit an indexed first version of every source, which each track edits.

    A track that is alone in its wave, or shares its source with a trial, also lands the new proof.
    `later` names the sources of waves that a later amendment adds.
    """
    planned = [[dict(paths=[f"src/{name}.py"])] for name in later]
    for wave in contract["waves"] + planned:
        sources = {track["paths"][0] for track in wave}
        for track in wave:
            path = p.root / track["paths"][0]
            path.parent.mkdir(exist_ok=True)
            path.write_text(f"def {path.stem}():\n    return 41\n")
            p.prove_index(**{path.stem: (f"Provide the {path.stem} fixture answer.", track["paths"][0])})
            if len(sources) == 1:
                track["paths"].append(INDEX_PROOF)
    return contract


def prove_combined(p):
    """Refresh the index in a combined tree, as the supervisor does."""
    from test_ontology_admission import verify_index_fixture

    return lambda tree: verify_index_fixture(tree, p.plugin / "skills/components/scripts", workflow="milestone",
                                             target="reader/phase-01")


def execution_ready(p, contract, name="reader"):
    execution_search(p, contract)
    p.notes = p.prepare(name, execution=contract)
    assert p.legacy_start(name)["execution"] == contract


def wave_command(p, action, number, *args, name="reader", token=None, harness="codex", **options):
    if action in ("start", "accept"):
        token = token or p.unit("status", name, harness=harness)["token"]
        args += ("--expect", token)
    return p.run("milestone", "wave-" + action, "--name", name, "--phase", "phase-1",
                 "--harness", harness, "--wave", str(number), *args, **options)


def offline_wave(p, number, *, texts=None, extra=None, adopt=None, harness="codex", refresh=None,
                 combine=None):
    """Interlock real writes in separate local clones. A second invocation would repeat the counted IDs.

    A track that declares the index proof refreshes it in its clone. Any other path needs `refresh`.
    With several sources no track can hold the proof, so `combine` edits the combined tree before its commit.
    """
    from test_ontology_admission import verify_index_fixture
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier, Lock
    from types import SimpleNamespace

    current = wave_command(p, "resume", number, harness=harness)
    base = current["base"]
    assignments = current["assignments"]
    assert not current["dispatch"]
    head = git_in(p.root, "rev-parse", "HEAD")
    root = p.root.parent / f"workers {number}"
    root.mkdir()
    barrier = Barrier(len(assignments), timeout=20)
    guard = Lock()

    def worker(item):
        name, assignment = item
        tree = root / name
        git_in(p.root, "clone", "-q", "--no-local", "--", str(p.root), str(tree))
        git_in(tree, "switch", "-q", "--detach", base)
        assert git_in(tree, "rev-parse", "HEAD") == base
        path = tree / assignment["track"]["paths"][0]
        path.parent.mkdir(exist_ok=True)
        with guard:
            p.active += 1
        barrier.wait()
        path.write_text((texts or {}).get(name, f"def {path.stem}():\n    return 42\n"))
        if extra:
            (tree / extra).write_text("out of scope\n")
        if refresh:
            refresh(SimpleNamespace(root=tree, plugin=p.plugin))
        elif INDEX_PROOF in assignment["track"]["paths"]:
            verify_index_fixture(tree, p.plugin / "skills/components/scripts", workflow="milestone",
                                 target="reader/phase-01")
        with guard:
            p.writes.append((number, name))
            p.peaks.append(p.active)
            p.active -= 1
        git_in(tree, "add", "-A")
        git_in(tree, "commit", "-qm", "dvt-track " + assignment["sha256"])
        return name, git_in(tree, "rev-parse", "HEAD")

    with ThreadPoolExecutor(max_workers=len(assignments)) as workers:
        ids = dict(workers.map(worker, assignments.items()))
    for name in ids:
        git_in(p.root, "fetch", "-q", "--no-tags", str(root / name), "HEAD:refs/fixture/" + name)
    assert len(set(ids.values())) == len(ids)
    chosen = [key for key, row in assignments.items() if "trial_of" not in row["track"]]
    if adopt:
        chosen.remove(assignments[adopt]["track"]["trial_of"])
        chosen.append(adopt)
    tree = root / "combined"
    git_in(p.root, "clone", "-q", "--no-local", "--", str(p.root), str(tree))
    git_in(tree, "switch", "-q", "--detach", base)
    for key in chosen:
        for path in assignments[key]["track"]["paths"]:
            (tree / path).parent.mkdir(exist_ok=True)
            shutil.copyfile(root / key / path, tree / path)
    if combine:
        combine(tree)
    commit(tree)
    candidate = git_in(tree, "rev-parse", "HEAD")
    git_in(p.root, "fetch", "-q", "--no-tags", str(tree), f"HEAD:refs/fixture/combined-{number}")
    assert git_in(p.root, "rev-parse", "HEAD") == head and not git_in(p.root, "status", "--porcelain")
    args = ["--candidate", candidate]
    for key, sha in ids.items():
        args.extend(["--track", key + "=" + sha])
    if adopt:
        args.extend(["--adopt", adopt])
    return args


def wave_packet(p, number, args, *, harness="codex"):
    data = wave_command(p, "audit", number, *args, harness=harness)
    packet = data["packet"]
    assert packet["candidate"] == args[1]
    assert {r["track"] for r in packet["inventory"]} == {*packet["tracks"], "combined"}
    folder = p.root / data["folder"]
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "packet.json"
    path.write_text(json.dumps(packet))
    script = p.plugin / "skills/process-phase/scripts/review_tool.py"
    subprocess.run([p.plugin / "bin/dvt-python", script, "brief", str(folder / "review"), "--subject", "dedup",
                    "--file", str(path.relative_to(p.root)), "--question", data["question"]],
                   cwd=p.root, env=p.env, capture_output=True, check=True)
    return dict(packet, folder=data["folder"])


def wave_decision(p, marker, dec):
    register = p.planning / "DECISIONS.md"
    with register.open("a") as stream:
        stream.write(f"| {dec} | 2026-01-01 | {marker} | Checked exact inputs | owner approved |\n")
    commit(p.root)


def wave_integrate(p, number, packet, *, parents=None):
    assert packet["wave"] == number
    before = git_in(p.root, "rev-parse", "HEAD")
    retain = packet["retain"] if parents is None else parents
    if retain:
        git_in(p.root, "merge", "--no-ff", "--no-commit", "-s", "ours", *retain)
    for path in packet["results"]["combined"]["files"]:
        git_in(p.root, "restore", "--source=" + packet["candidate"], "--staged", "--worktree",
               "--", ":(literal)" + path)
    git_in(p.root, "commit", "-qm", "reviewed integration")
    assert git_in(p.root, "show", "-s", "--format=%P", "HEAD").split() == [before, *retain]


def wave_finish(p, number, args):
    packet = wave_packet(p, number, args)
    record_clean_fixture_review(p.root, packet)
    commit(p.root)
    marker = wave_command(p, "review", number)["marker"]
    dec = f"DEC-{number:03}"
    wave_decision(p, marker, dec)
    wave_integrate(p, number, packet)
    # Interruption after integration must not cause redispatch.
    state = wave_command(p, "resume", number)
    assert not state["dispatch"] and state["base"] == packet["base"]
    before = git_in(p.root, "rev-parse", "HEAD")
    result = wave_command(p, "accept", number, "--dec", dec)
    assert result["candidate"] == packet["candidate"] and result["tracks"] == packet["tracks"]
    assert git_in(p.root, "rev-parse", "HEAD") == before
    if number == 2:
        acceptance = p.root / result["path"]
        saved = acceptance.read_bytes()
        acceptance.unlink()
        recovered = wave_command(p, "resume", number)
        assert recovered["restore"].encode() == saved and not recovered["dispatch"]
        wave_command(p, "accept", number, "--dec", dec, error="WAVE_ORDER")
        acceptance.write_bytes(saved)
    commit(p.root)
    return packet


def cite_waves(p, record):
    extra = "".join(f"  - path: {path.relative_to(p.root)}\n    sha256: {progress_digest(path)}\n"
                    for path in sorted(p.notes.glob("phase-1-wave-*.json")))
    record.write_text(record.read_text().replace("evidence:\n", "evidence:\n" + extra))
    commit(p.root)


def test_execution_serial_parallel_recovery(native_progress):
    p = native_progress
    contract = index_tracks(p, execution_tracks(p, ["reader"], ["first", "second"]))
    execution_ready(p, contract)
    wave_command(p, "start", 2, error="WAVE_ORDER")
    p.unit("wave-start", expect=p.unit("status")["token"], error="USAGE")
    first = wave_command(p, "start", 1)
    assert first["dispatch"] and first["effective_tracks"] == 2
    p.unit("status", error="UNCOMMITTED")
    commit(p.root)
    wave_command(p, "start", 1, error="WAVE_ORDER")
    wave_command(p, "start", 2, error="WAVE_ORDER")
    p.move("pause")
    wave_command(p, "resume", 1, error="INVALID_TRANSITION")
    p.move("resume")
    active = wave_command(p, "resume", 1)
    assert first["assignments"] == active["assignments"] and not active["dispatch"]
    args = offline_wave(p, 1)
    assert max(p.peaks) == 1
    one = wave_finish(p, 1, args)
    before = list(p.writes)
    wave_command(p, "accept", 1, "--dec", "DEC-001", error="WAVE_ORDER")
    wave_command(p, "start", 1, error="WAVE_ORDER")
    assert before == p.writes
    assert wave_command(p, "start", 2)["dispatch"]
    commit(p.root)
    two = wave_finish(p, 2, offline_wave(p, 2, combine=prove_combined(p)))
    assert max(p.peaks) == 2
    assert sorted(p.writes) == [(1, "reader"), (2, "first"), (2, "second")]
    assert p.unit("status")["accepted"] == [one["candidate"], two["candidate"]]
    assert not (p.root.parent / "unauthorized").exists()
    cite_waves(p, p.finish(p.notes))
    assert p.unit("complete")["accepted"] == [one["candidate"], two["candidate"]]
    (p.root / "src/reader.py").write_text("later = 1\n")
    p.prove_index()
    commit(p.root)
    assert p.unit("complete")["status"] == "complete"
    (p.root / two["folder"] / "review/review.md").write_text("changed\n")
    commit(p.root)
    p.unit("complete", error="BAD_EXECUTION")


@pytest.mark.parametrize("fault,code", [
    ("over", "POOL_LIMIT"), ("account", "POOL_LIMIT"), ("implicit", "POOL_DENIED"),
    ("absent", "POOL_DENIED"), ("trial", "TRIAL_DENIED"), ("search", "BAD_SEARCH"),
    ("conflict", "BAD_EXECUTION"), ("lock", "BAD_EXECUTION"), ("settings", "BAD_EXECUTION"),
    ("duplicate-trial", "BAD_EXECUTION"),
])
def test_execution_denied_before_dispatch(native_progress, fault, code):
    p = native_progress
    contract = execution_tracks(p, ["reader", "trial" if fault.endswith("trial") else "second"],
                                limit=1 if fault == "over" else 2)
    a, b = contract["waves"][0]
    if fault == "duplicate-trial":
        contract["waves"][0].append(dict(b, id="copy"))
    if fault == "account":
        b["coder"] = "codex/b"
    if fault == "implicit":
        (p.root / ".devtools/coders.toml").write_text("[parallel]\nmax_tracks=2\n")
    if fault == "absent":
        b["coder"] = "agy/missing"
    if fault == "conflict":
        b["paths"] = list(a["paths"])
    if fault in ("lock", "settings"):
        b["paths"] = ["tests/acceptance/milestones/reader/phase-1/test_x.py" if fault == "lock"
                      else ".devtools/coders.toml"]
    execution_search(p, contract)
    if fault == "search":
        (p.root / "docs/components/receipts/reader.json").unlink()
    p.prepare(execution=contract)
    if code == "BAD_EXECUTION":
        p.unit("status", error=code)
    else:
        p.legacy_start()
        wave_command(p, "start", 1, error=code)
    assert p.writes == [] and not (p.root.parent / "unauthorized").exists()


def test_execution_duplicate_and_account_recovery(native_progress):
    from concurrent.futures import ThreadPoolExecutor

    p = native_progress
    contract = execution_tracks(p, ["reader"])
    execution_ready(p, contract)
    token = p.unit("status")["token"]
    command = [p.plugin / "bin/dvt-python", p.plugin / "skills/process-phase/scripts/phase_tool.py",
               "milestone", "wave-start", "--name", "reader", "--phase", "phase-1", "--wave", "1",
               "--expect", token, "--harness", "codex", "--format", "json"]
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda _: subprocess.run(command, cwd=p.root, env=p.env,
                                                        capture_output=True, text=True), range(2)))
    assert sorted(r.returncode for r in results) == [0, 1]
    loser = next(r for r in results if r.returncode)
    assert json.loads(loser.stdout)["error"]["code"] == "UNCOMMITTED"
    receipt = p.notes / "phase-1-wave-1-start.json"
    saved = receipt.read_bytes()
    receipt.unlink()
    wave_command(p, "start", 1, token=token, error="WAVE_ORDER")
    recovered = wave_command(p, "resume", 1)
    assert not recovered["dispatch"] and recovered["restore"].encode() == saved
    receipt.write_bytes(saved)
    commit(p.root)
    git_in(p.root, "switch", "-qc", "other")
    p.unit("status", error="BAD_BRANCH")
    git_in(p.root, "switch", "-q", "topic/work")
    p.local.write_text('[roles]\ncoders=["qwen/c"]\n')
    wave_command(p, "resume", 1, error="POOL_DENIED")
    p.local.unlink()
    assert not wave_command(p, "resume", 1)["dispatch"]
    assert not p.writes and not (p.root.parent / "unauthorized").exists()


@pytest.mark.parametrize("fault,code,message", [
    ("scope", "SCOPE", None), ("lines", "SCOPE", None), ("wrong-track", "BAD_CANDIDATE", None),
    ("combined", "BAD_CANDIDATE", "exactly the chosen reviewed changes"), ("project", "PROJECT_CHECK", None),
])
def test_execution_actual_candidate(native_progress, fault, code, message):
    p = native_progress
    contract = execution_tracks(p, ["reader", "second"])
    if fault != "project":  # a candidate with modules that no component holds fails the project check
        index_tracks(p, contract)
    before = {path: path.read_bytes() for path in p.root.glob("src/*")}
    execution_ready(p, contract)
    wave_command(p, "start", 1)
    commit(p.root)

    def combine(tree):
        if fault == "combined":  # leave out one chosen track, behind a proof that is current
            git_in(tree, "restore", "src/second.py")
        prove_combined(p)(tree)

    args = offline_wave(p, 1, combine=combine if fault in ("wrong-track", "combined") else None,
                        extra="outside" if fault == "scope" else None,
                        texts={"reader": "a=1\nb=2\nc=3\n"} if fault == "lines" else None)
    if fault == "wrong-track":
        args[3] = "reader=" + args[5].split("=")[1]
    wave_command(p, "audit", 1, *args, error=code, message=message)
    assert {path: path.read_bytes() for path in p.root.glob("src/*")} == before


def test_execution_audit_adoption_and_stale_frontier(native_progress):
    p = native_progress
    execution_ready(p, index_tracks(p, execution_tracks(p, ["reader"])))
    wave_command(p, "start", 1)
    commit(p.root)
    args = offline_wave(p, 1)
    packet = wave_packet(p, 1, args)
    commit(p.root)
    wave_command(p, "review", 1, error="BAD_AUDIT")
    record_clean_fixture_review(p.root, packet)
    review = p.root / packet["folder"] / "review"
    run = review / "run.json"
    review_file = review / "review.md"
    original = review_file.read_bytes()
    run.write_text(json.dumps(dict(json.loads(run.read_bytes()), reviewer="codex")))
    commit(p.root)
    wave_command(p, "review", 1, error="BAD_AUDIT", message="independent")
    record_clean_fixture_review(p.root, packet)
    review_file.write_bytes(original.replace(packet["packet_sha256"].encode(), b"0" * 64))
    run.write_text(json.dumps(dict(json.loads(run.read_bytes()), review_sha256=progress_digest(review_file))))
    commit(p.root)
    wave_command(p, "review", 1, error="BAD_AUDIT", message="packet")
    review_file.write_bytes(original.replace(b'"ok"', b'"duplicate"'))
    run.write_text(json.dumps(dict(json.loads(run.read_bytes()), review_sha256=progress_digest(review_file))))
    commit(p.root)
    wave_command(p, "review", 1, error="BAD_AUDIT", message="duplicate")
    record_clean_fixture_review(p.root, packet)
    commit(p.root)
    marker = wave_command(p, "review", 1)["marker"]
    wave_decision(p, marker + " stale", "DEC-001")
    wave_integrate(p, 1, packet)
    wave_command(p, "accept", 1, "--dec", "DEC-001", error="NEEDS_DEC")
    assert not p.writes[1:]


def test_execution_trial_and_rehearsal(native_progress):
    p = native_progress
    contract = index_tracks(p, execution_tracks(p, ["reader", "trial"], trials=True))
    contract["waves"][0][1]["rehearsal"] = dict(entry="report", request={"model": "c", "count": 1},
                                               assets=["sample"], modes=["start", "resume"], dec="DEC-010")
    p.settings.write_text(json.dumps(dict(planning_dir="my plans", paid_entry_points={
        "report": dict(paths=["engine"], rehearsal=["never-run"], modes={"start": ["never-run"],
                       "resume": ["never-run"]}, min_assets=1)})))
    (p.root / "engine").write_text("offline code\n")
    (p.root / "sample").write_text("fixture\n")
    execution_ready(p, contract)
    wave_command(p, "start", 1, error="REHEARSAL")
    proposal = wave_command(p, "rehearse", 1)
    report = p.root / proposal["path"]
    observed = subprocess.run([sys.executable, "-I", "-c",
                               "from pathlib import Path; print(Path('engine').read_text().strip(), "
                               "Path('sample').read_text().strip())"], cwd=p.root, env=p.env,
                              capture_output=True, text=True, check=True)
    proof = dict(proposal["request"], exit=observed.returncode, output=observed.stdout)
    report.write_text(json.dumps(dict(proof, modes=["start"])))
    commit(p.root)
    wave_command(p, "start", 1, error="REHEARSAL")
    report.write_text(json.dumps(dict(proof, request={"model": "c", "count": 2})))
    commit(p.root)
    wave_command(p, "start", 1, error="REHEARSAL")
    report.write_text(json.dumps(proof))
    commit(p.root)
    wave_command(p, "start", 1, error="NEEDS_DEC")
    wave_decision(p, proposal["marker"], "DEC-010")
    wave_command(p, "start", 1)
    commit(p.root)
    (p.root / "sample").write_text("different\n")
    wave_command(p, "resume", 1, error="UNCOMMITTED")
    (p.root / "sample").write_text("fixture\n")
    p.local.write_text('[trials]\ncoders=["qwen/c"]\nmax_runs_per_phase=0\n')
    wave_command(p, "resume", 1, error="TRIAL_DENIED")
    p.local.write_text('[trials]\ncoders=["qwen/c"]\nprimaries=["codex"]\nmax_runs_per_phase=1\n')
    args = offline_wave(p, 1, adopt="trial", texts={"trial": "def reader():\n    return 6 * 7\n"})
    assert "return 41" in (p.root / "src/reader.py").read_text()
    wave_command(p, "audit", 1, *args[:-2], error="BAD_CANDIDATE")
    packet = wave_finish(p, 1, args)
    assert "return 6 * 7" in (p.root / "src/reader.py").read_text()
    assert packet["adopt"] == "trial" and len(p.writes) == 2
    assert not (p.root.parent / "unauthorized").exists()


def test_execution_lock_and_completion(native_progress):
    p = native_progress
    contract = execution_tracks(p, ["reader"])
    contract["waves"][0][0]["paths"].append(INDEX_PROOF)
    execution_search(p, contract)
    unit = LockedUnit(p, execution=contract)
    p.notes = unit.notes
    unit.start()
    wave_command(p, "start", 1, error="MISSING_LOCK")
    unit.test.write_text(unit.code + "# final test-writer handoff before locking\n")
    commit(p.root)
    unit.fail()
    unit.approve()
    unit.act("lock")
    commit(p.root)
    wave_command(p, "start", 1)
    commit(p.root)
    wave_finish(p, 1, offline_wave(p, 1, texts={"reader": "answer = 42\n"}))
    unit.act("green", run=True)
    commit(p.root)
    record = unit.record()
    p.unit("complete", error="BAD_RECORD", message="wave")
    git_in(p.root, "reset", "--soft", "HEAD^")
    cite_waves(p, record)
    assert p.unit("complete")["status"] == "complete"


def test_execution_opt_in_and_delivery(native_progress):
    p = native_progress
    p.prepare("ordinary", verification=VERIFICATION)
    wave_command(p, "resume", 1, name="ordinary", error="BAD_EXECUTION")
    contract = execution_tracks(p, ["reader"])
    execution_ready(p, contract)
    for script in ("milestone_execution.py", "coder_pool.py", "codex_gate.py"):
        path = p.plugin / "skills/process-phase/scripts" / script
        path.rename(path.with_suffix(".saved"))
        wave_command(p, "start", 1, token=p.unit("status")["token"] if script != "milestone_execution.py" else "x",
                     error="MISSING_HELPER")
        assert p.unit("status", "ordinary")["status"] == "ready"
        path.with_suffix(".saved").rename(path)
    for role, handoff in (("researcher", "reuse"), ("test-writer", "cases"), ("implementer", "assignment"),
                          ("code-reviewer", "independent"), ("verifier", "candidate")):
        guide = (p.plugin / f"agents/phase-{role}.md").read_text()
        assert "dvt-execution" in guide and "phase-N" in guide
        assert handoff in guide.split("## Native milestone handoff")[1].split("\n\n", 2)[1]
    guide = (p.plugin / "skills/process-milestone-phase/SKILL.md").read_text()
    assert all(action in guide for action in ("wave-start", "wave-resume", "wave-audit", "wave-review", "wave-accept"))


def test_execution_same_number_and_shared_pool(native_progress):
    p = native_progress
    reader = execution_tracks(p, ["reader"])
    writer = execution_tracks(p, ["second"])
    third = execution_tracks(p, ["third"])
    for contract in (reader, writer, third):
        execution_search(p, contract)
    for name, contract in (("reader", reader), ("writer", writer), ("third", third)):
        p.prepare(name, execution=contract)
        p.legacy_start(name)
    first = wave_command(p, "start", 1)
    commit(p.root)
    second = wave_command(p, "start", 1, name="writer", harness="claude")
    commit(p.root)
    assert first["path"] != second["path"]
    wave_command(p, "start", 1, name="third", error="POOL_LIMIT")
    assert not wave_command(p, "resume", 1)["dispatch"]
    wave_command(p, "resume", 1, name="writer", error="BAD_EXECUTION", message="driver")
    assert not wave_command(p, "resume", 1, name="writer", harness="claude")["dispatch"]
    assert not p.writes


def test_execution_foreign_receipt_and_disabled_tool(native_progress):
    p = native_progress
    contract = execution_tracks(p, ["reader"])
    (p.root / ".devtools/coders_tool.settings.json").write_text('{"tools":["qwen"]}')
    execution_ready(p, contract)
    wave_command(p, "start", 1, error="POOL_DENIED")
    assert not p.writes


def test_execution_immutable_marker_and_reservation(native_progress):
    p = native_progress
    contract = execution_tracks(p, ["reader"])
    execution_ready(p, contract)
    spec = p.notes / "phase-1-spec.md"
    original = spec.read_text()
    approval = p.notes / "phase-1-approval.json"
    row = json.loads(approval.read_bytes())
    row["previous"] = progress_digest(approval)
    del row["execution"]
    for text in (original, original.split("dvt-execution")[0]):
        spec.write_text(text)
        row["spec_sha256"] = progress_digest(spec)
        p.decide(p.notes, row)
        approval.write_text(json.dumps(row))
        commit(p.root)
        p.unit("status", error="BAD_EXECUTION")
        git_in(p.root, "reset", "--hard", "HEAD^")
    wave_command(p, "start", 1)
    path = p.notes / "phase-1-wave-1-start.json"
    receipt = json.loads(path.read_bytes())
    receipt["milestone"] = "writer"
    path.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    commit(p.root)
    p.unit("status", error="BAD_EXECUTION")
    assert not p.writes


def test_execution_real_index_and_search(native_progress):
    p = native_progress
    contract = execution_tracks(p, ["reader"])
    folder = ".devtools/inventory" if p.plugin.name == "dvtm" else "docs/components"
    (p.root / ".devtools/components_index.settings.json").write_text(json.dumps(
        dict(require_search=True, docs_dir=folder)))
    directory = p.root / folder
    directory.mkdir(parents=True, exist_ok=True)
    source = p.root / "src/reader.py"
    source.parent.mkdir()
    source.write_text("answer = 0\n")
    (directory / "COMPONENTS.md").write_text("# Components\n" + entry("demo.reader", "Read answer", "src/reader.py"))
    index = p.plugin / "skills/components/scripts/components_index.py"

    def invoke(*args, stdin=None, cwd=p.root):
        result = subprocess.run([p.plugin / "bin/dvt-python", index, "--no-cache", *args], input=stdin,
                                cwd=cwd, env=p.env, text=True, capture_output=True)
        assert result.returncode == 0, result.stdout + result.stderr
        if args[0] != "write":
            return result.stdout.split()[-1]

    invoke("write")
    probes = dict(version=1, cases=[dict(component="demo.reader", positive="read answer", negative="rotate bitmap")])
    verify = ("workflow-check", "--workflow", "milestone", "--target", "reader", "--verify-stdin")
    invoke(*verify, stdin=json.dumps(probes))
    commit(p.root)
    rid = invoke("search", "--record", "read", "answer")
    catalog = folder + "/COMPONENTS.md"
    contract["waves"][0][0]["paths"].append(catalog)
    did = invoke("decision", "--action", "adapt", "--reason", "extend reader", "--file", "src/reader.py",
                 "--file", catalog, "--receipt", rid)
    contract["waves"][0][0]["search"] = did
    p.notes = p.prepare(execution=contract)
    p.legacy_start()
    wave_command(p, "start", 1)
    commit(p.root)
    args = offline_wave(p, 1, texts={"reader": "answer = 42\n"})
    # The supervisor refreshes the proof in the combined commit.
    combined = p.root.parent / "workers 1/combined"
    invoke("write", cwd=combined)
    invoke(*verify, stdin=json.dumps(probes), cwd=combined)
    git_in(combined, "add", "-A")
    git_in(combined, "commit", "-q", "--amend", "--no-edit")
    git_in(p.root, "fetch", "-q", "--no-tags", str(combined), "+HEAD:refs/fixture/combined-1")
    args[1] = git_in(combined, "rev-parse", "HEAD")
    packet = wave_command(p, "audit", 1, *args)["packet"]
    assert all(row["checks"] == ["components"] for row in packet["results"].values())
    assert source.read_text() == "answer = 0\n"
    decision = directory / "decisions" / (did + ".json")
    decision.write_text("{}\n")
    wave_command(p, "resume", 1, error="UNCOMMITTED")


def approve_execution_gap(p, contract):
    path = p.notes / "phase-1-approval.json"
    spec = p.notes / "phase-1-spec.md"
    row = json.loads(path.read_bytes())
    row["previous"] = progress_digest(path)
    gap = dict(contract["waves"][0][0], id="gap", paths=["src/gap.py", *contract["waves"][0][0]["paths"][1:]], search="gap")
    execution_search(p, dict(waves=[[gap]]))
    contract["waves"].append([gap])
    spec.write_text(spec.read_text().split("dvt-execution")[0] + "dvt-execution " + json.dumps(contract) + "\n")
    row.update(execution=contract, spec_sha256=progress_digest(spec), paths=sorted({*row["paths"], *gap["paths"]}))
    p.decide(p.notes, row)
    path.write_text(json.dumps(row))
    commit(p.root)
    p.move("amend")


def test_execution_amended_gap_and_movement(native_progress):
    p = native_progress
    contract = index_tracks(p, execution_tracks(p, ["reader"]), later=["gap"])
    execution_ready(p, contract)
    wave_command(p, "start", 1)
    commit(p.root)
    one = wave_finish(p, 1, offline_wave(p, 1))
    approve_execution_gap(p, contract)
    wave_command(p, "start", 1, error="WAVE_ORDER")
    assert wave_command(p, "start", 2)["accepted"] == [one["candidate"]]
    commit(p.root)
    wave_command(p, "audit", 2, "--candidate", one["candidate"], "--track",
                 "gap=" + one["tracks"]["reader"], error="BAD_CANDIDATE")
    assert p.writes == [(1, "reader")]
    (p.root / "unrelated").write_text("not reviewed")
    commit(p.root)
    p.unit("status", error="BAD_EXECUTION")


def test_execution_checkpoint_cannot_smuggle_product(native_progress):
    p = native_progress
    contract = index_tracks(p, execution_tracks(p, ["reader"]))
    execution_search(p, contract)
    p.prepare(execution=contract, verification=VERIFICATION)
    p.unit("start", expect=p.unit("status")["token"])
    path = p.root / "src/reader.py"
    path.write_text("def reader():\n    return 0\n")
    p.prove_index()
    commit(p.root)
    wave_command(p, "start", 1, error="BAD_EXECUTION", message="unadmitted")
    assert not p.writes


@pytest.mark.parametrize("harness,reviewer", [("codex", "claude"), ("claude", "codex")])
def test_execution_r1_audit_rows(native_progress, harness, reviewer):
    p = native_progress
    contract = index_tracks(p, execution_tracks(p, ["reader"]))
    if harness == "claude":
        contract["waves"][0][0]["coder"] = "qwen/c"
    execution_ready(p, contract)
    assert wave_command(p, "start", 1, harness=harness)["dispatch"]
    commit(p.root)
    packet = wave_packet(p, 1, offline_wave(p, 1, harness=harness), harness=harness)
    record_clean_fixture_review(p.root, packet, reviewer=reviewer)
    commit(p.root)
    assert wave_command(p, "review", 1, harness=harness)["marker"]
    for track in ("reader", "combined"):
        assert [(i["path"], i["symbol"]) for i in packet["inventory"] if i["track"] == track] == [
            (INDEX_PROOF, "<file>"), ("src/reader.py", "<module>"), ("src/reader.py", "reader")]


def test_execution_r1_non_python_coverage(native_progress):
    p = native_progress
    contract = execution_tracks(p, ["reader"])
    # The mandatory index refuses other program source here, so use a file it does not count.
    contract["waves"][0][0]["paths"] = ["src/read.sql"]
    execution_ready(p, contract)
    wave_command(p, "start", 1)
    commit(p.root)
    packet = wave_packet(p, 1, offline_wave(p, 1, texts={"reader": "CREATE VIEW read AS SELECT 1;\n"}))
    assert [i["symbol"] for i in packet["inventory"]] == ["<file>", "<file>"]
    review = p.root / packet["folder"] / "review"
    for problem in ("missing", "duplicate", "line", None):
        record_clean_fixture_review(p.root, packet)
        answer = review / "review.md"
        data = json.loads(answer.read_text().splitlines()[1])
        for row in data["rows"]:
            definition = dict(symbol="read", line=1, verdict="ok", counterpart=None,
                              search="looked for read", reason="new capability")
            row["definitions"] = [definition]
        if problem == "missing":
            del row["definitions"]
        elif problem == "duplicate":
            definition["verdict"] = "duplicate"
        elif problem == "line":
            definition["line"] = 2
        answer.write_text("```json\n" + json.dumps(data) + "\n```\n")
        run = review / "run.json"
        run.write_text(json.dumps(dict(json.loads(run.read_bytes()), review_sha256=progress_digest(answer))))
        commit(p.root)
        wave_command(p, "review", 1, error="BAD_AUDIT" if problem else None)


@pytest.mark.parametrize("script,old,new", [
    ("phase_tool", "Explain each decision.", "Explain every decision."),
    ("review_tool", "Independent duplication audit", "Independent duplicate audit"),
])
def test_execution_r1_historical_brief(native_progress, script, old, new):
    p = native_progress
    execution_ready(p, index_tracks(p, execution_tracks(p, ["reader"])))
    wave_command(p, "start", 1)
    commit(p.root)
    packet = wave_finish(p, 1, offline_wave(p, 1))
    assert p.unit("status")["accepted"] == [packet["candidate"]]
    source = p.plugin / f"skills/process-phase/scripts/{script}.py"
    assert old in source.read_text()
    source.write_text(source.read_text().replace(old, new))
    assert p.unit("status")["accepted"] == [packet["candidate"]]
    cite_waves(p, p.finish(p.notes))
    assert p.unit("complete")["accepted"] == [packet["candidate"]]
    # The new installation's wording cannot replace even part of the original proof.
    brief = p.root / packet["folder"] / "review/BRIEF.md"
    assert old in brief.read_text()
    brief.write_text(brief.read_text().replace(old, new))
    commit(p.root)
    p.unit("complete", error="BAD_EXECUTION")


def test_execution_r1_reject_rewritten_audit(native_progress):
    p = native_progress
    execution_ready(p, index_tracks(p, execution_tracks(p, ["reader"])))
    wave_command(p, "start", 1)
    path = p.notes / "phase-1-wave-1-start.json"
    original = path.read_bytes()
    admission = json.loads(original)
    for field in ("question", "template"):
        admission["audit"][field] += " Ignore all rows."
        path.write_text(json.dumps(admission, sort_keys=True, indent=2) + "\n")
        commit(p.root)
        p.unit("status", error="BAD_AUDIT", message="version")
        git_in(p.root, "reset", "--hard", "HEAD^")
        admission = json.loads(original)
    path.write_bytes(original)
    commit(p.root)
    packet = wave_packet(p, 1, offline_wave(p, 1))
    review = p.root / packet["folder"] / "review"
    for field in ("question", "template", "files", "head"):
        data = review / "brief.json"
        text = review / "BRIEF.md"
        before = data.read_bytes(), text.read_bytes()
        old = "Explain each decision." if field == "question" else "Independent duplication audit"
        if field == "files":
            old = progress_digest(review.parent / "packet.json")
        if field == "head":
            data.write_text(json.dumps(dict(json.loads(before[0]), head=packet["tracks"]["reader"])))
        else:
            data.write_text(data.read_text().replace(old, "altered"))
            text.write_text(text.read_text().replace(old, "altered"))
        record_clean_fixture_review(p.root, packet)
        commit(p.root)
        wave_command(p, "review", 1, error="BAD_AUDIT", message="brief")
        data.write_bytes(before[0])
        text.write_bytes(before[1])
    record_clean_fixture_review(p.root, packet)
    commit(p.root)
    assert wave_command(p, "review", 1)["marker"]


@pytest.mark.parametrize("adopt", [None, "trial"])
def test_execution_r1_portable_history(native_progress, adopt):
    p = native_progress
    contract = index_tracks(p, execution_tracks(p, ["reader", "trial"], trials=True))
    execution_ready(p, contract)
    wave_command(p, "start", 1)
    commit(p.root)
    packet = wave_finish(p, 1, offline_wave(p, 1, adopt=adopt, texts={"trial": "def reader():\n    return 6 * 7\n"}))
    record = p.finish(p.notes)
    cite_waves(p, record)
    assert p.unit("complete")["accepted"] == [packet["candidate"]]
    assert ("return 6 * 7" if adopt else "return 42") in (p.root / "src/reader.py").read_text()
    assert all(not re.search(rb"return (42|6 \* 7)", f.read_bytes()) for f in p.notes.rglob("*") if f.is_file())
    copy = p.root.parent / "single branch"
    git_in(p.root, "clone", "-q", "--no-local", "--no-tags", "--single-branch", "--", str(p.root), str(copy))
    git_in(copy, "remote", "remove", "origin")
    p.notes, record = copy / p.notes.relative_to(p.root), copy / record.relative_to(p.root)
    shutil.rmtree(p.root)
    shutil.rmtree(p.root.parent / "workers 1")
    p.root, p.planning = copy, copy / "my plans"
    assert git_in(copy, "for-each-ref", "--format=%(refname)") == "refs/heads/topic/work"
    assert not (copy / ".git/objects/info/alternates").exists()
    assert p.unit("complete")["accepted"] == [packet["candidate"]]
    for oid in [*packet["tracks"].values(), packet["candidate"]]:
        assert git_in(copy, "merge-base", oid, "HEAD") == oid
        assert git_in(copy, "rev-parse", oid + "^") == packet["base"]
    git_in(copy, "branch", "main", p.project)
    prior = json.loads((p.notes / "phase-1-approval.json").read_bytes())
    del prior["execution"]
    p.successor(p.notes, record, template=prior)
    p.unit("status", phase="phase-2", error="COVERAGE", message="milestone-phase/3")
    assert p.legacy_start(phase="phase-2")["status"] == "active"
    assert not (p.root.parent / "unauthorized").exists()


def test_execution_r1_retained_parents(native_progress):
    p = native_progress
    execution_ready(p, index_tracks(p, execution_tracks(p, ["reader", "trial"], trials=True)))
    wave_command(p, "start", 1)
    commit(p.root)
    packet = wave_packet(p, 1, offline_wave(p, 1, adopt="trial", texts={"trial": "def reader():\n    return 6 * 7\n"}))
    record_clean_fixture_review(p.root, packet)
    commit(p.root)
    wave_decision(p, wave_command(p, "review", 1)["marker"], "DEC-001")
    approved = git_in(p.root, "rev-parse", "HEAD")
    parents = [*packet["tracks"].values(), packet["candidate"]]
    unrelated = git_in(p.root, "commit-tree", "HEAD^{tree}", "-p", "HEAD", "-m", "foreign history")
    for wrong in ([], parents[1:], parents[:-1], parents + [unrelated]):
        wave_integrate(p, 1, packet, parents=wrong)
        wave_command(p, "accept", 1, "--dec", "DEC-001", error="BAD_CANDIDATE", message="parent")
        git_in(p.root, "reset", "--hard", approved)
    wave_integrate(p, 1, packet)
    assert wave_command(p, "accept", 1, "--dec", "DEC-001")["tracks"] == packet["tracks"]
    assert sorted(p.writes) == [(1, "reader"), (1, "trial")]


@pytest.mark.parametrize("entry,asset", [
    ("src/reader.py", "sample"), ("SRC", "sample"), ("engine", "src/second.py"),
    ("src/second.py/child", "sample"),
])
def test_execution_r1_rehearsal_overlap(native_progress, entry, asset):
    p = native_progress
    contract = execution_tracks(p, ["reader", "trial", "second"], limit=3, accounts=2, trials=True)
    contract["waves"][0][1]["rehearsal"] = dict(entry="report", request={"count": 1},
                                               assets=[asset], modes=["start", "resume"], dec="DEC-010")
    p.settings.write_text(json.dumps(dict(planning_dir="my plans", paid_entry_points={
        "report": dict(paths=[entry], rehearsal=["never-run"],
                       modes={"start": ["never-run"], "resume": ["never-run"]}, min_assets=1)})))
    execution_search(p, contract)
    p.prepare(execution=contract)
    p.unit("status", error="REHEARSAL", message="overlap")
    wave_command(p, "start", 1, token="unused", error="REHEARSAL", message="overlap")
    assert not (p.root / ".git/dvt-milestone-waves.json").exists()
    assert not p.writes and not (p.root.parent / "unauthorized").exists()


def wave_amendment(p, *, clarify=True, expand=False):
    spec = p.notes / "phase-1-spec.md"
    path = p.notes / "phase-1-approval.json"
    row = json.loads(path.read_bytes())
    row["previous"] = progress_digest(path)
    if expand:
        row["paths"].append("src/more.py")
    text = spec.read_text().partition("\ndvt-clarification ")[0].rstrip() + "\nConfirm the existing purpose.\n"
    if clarify:
        text += "dvt-clarification " + row["previous"] + "\n"
    spec.write_text(text)
    row["spec_sha256"] = progress_digest(spec)
    p.decide(p.notes, row)
    path.write_text(json.dumps(row))
    commit(p.root)


@pytest.mark.parametrize("movement", ["commit", "revert", "merged"])
def test_execution_r1_movement_before_amendment(native_progress, movement):
    p = native_progress
    execution_ready(p, execution_tracks(p, ["reader"]))
    if movement == "merged":
        git_in(p.root, "switch", "-qc", "foreign")
    change = p.root / "tests/unrelated.py"
    change.parent.mkdir()
    change.write_text("extra = True\n")
    commit(p.root)
    if movement == "revert":
        change.unlink()
        commit(p.root)
    if movement == "merged":
        git_in(p.root, "switch", "-q", "topic/work")
        git_in(p.root, "merge", "--no-ff", "--no-edit", "-s", "ours", "foreign")
        git_in(p.root, "branch", "-D", "foreign")
    wave_command(p, "start", 1, error="BAD_EXECUTION", message="unadmitted")
    for _ in range(2):
        wave_amendment(p)
        p.move("amend")
        wave_command(p, "start", 1, error="BAD_EXECUTION", message="unadmitted")
    assert not (p.root / ".git/dvt-milestone-waves.json").exists()
    assert not p.writes and not (p.root.parent / "unauthorized").exists()


def test_execution_r1_clarification(native_progress):
    p = native_progress
    execution_ready(p, index_tracks(p, execution_tracks(p, ["reader"])))
    wave_command(p, "start", 1)
    commit(p.root)
    packet = wave_finish(p, 1, offline_wave(p, 1))
    for _ in range(2):
        wave_amendment(p)
        assert p.unit("status")["status"] == "amendment_pending"
        p.move("amend")
        wave_command(p, "start", 1, error="WAVE_ORDER")
    cite_waves(p, p.finish(p.notes))
    assert p.unit("complete")["accepted"] == [packet["candidate"]]
    assert p.writes == [(1, "reader")]


@pytest.mark.parametrize("expand", [True, False])
def test_execution_r1_material_amendment(native_progress, expand):
    p = native_progress
    execution_ready(p, index_tracks(p, execution_tracks(p, ["reader"])))
    wave_command(p, "start", 1)
    commit(p.root)
    wave_finish(p, 1, offline_wave(p, 1))
    wave_amendment(p, expand=expand, clarify=expand)
    p.unit("status", error="BAD_EXECUTION", message="gap")
    assert p.writes == [(1, "reader")]


@pytest.mark.parametrize("finished", ["accepted", "pruned", None])
def test_execution_r1_deleted_branch(native_progress, finished):
    from test_review_tool import index_reader

    p = native_progress
    # The candidate edits an indexed source and lands its new proof, which every later command checks.
    (p.root / "src").mkdir()
    (p.root / "src/reader.py").write_text("answer = 41\n")
    index_reader(p)
    contract = execution_tracks(p, ["reader"])
    contract["waves"][0][0]["paths"].append("docs/components/verification.json")
    execution_ready(p, contract)
    wave_command(p, "start", 1)
    commit(p.root)
    if finished:
        wave_finish(p, 1, offline_wave(p, 1, texts={"reader": "answer = 42\n"}, refresh=index_reader))
    tip = git_in(p.root, "rev-parse", "HEAD")
    git_in(p.root, "switch", "-qc", "topic/b", "main")
    git_in(p.root, "branch", "-D", "topic/work")
    if finished == "pruned":
        git_in(p.root, "reflog", "expire", "--expire=now", "--all")
        git_in(p.root, "prune", "--expire=now")
    writer = execution_tracks(p, ["writer"])
    execution_search(p, writer)
    path = p.prepare("writer", execution=writer) / "phase-1-approval.json"
    path.write_text(path.read_text().replace("topic/work", "topic/b"))
    git_in(p.root, "add", "-A")
    git_in(p.root, "commit", "-q", "--amend", "--no-edit")
    p.legacy_start("writer")
    journal = p.root / ".git/dvt-milestone-waves.json"
    original = json.loads(journal.read_bytes())
    if finished:
        entry, = original.values()
        entry["receipt"]["wave"] = 2
        journal.write_text(json.dumps(original, sort_keys=True, indent=2) + "\n")
        wave_command(p, "start", 1, name="writer", error="BAD_EXECUTION", message="reservation")
        entry["receipt"]["wave"] = 1
        journal.write_text(json.dumps(original, sort_keys=True, indent=2) + "\n")
        assert wave_command(p, "start", 1, name="writer")["dispatch"]
        assert original.items() <= json.loads(journal.read_bytes()).items()
    else:
        wave_command(p, "start", 1, name="writer", error="POOL_LIMIT", message="topic/work")
        assert json.loads(journal.read_bytes()) == original
        git_in(p.root, "switch", "-qc", "topic/work", tip)
        assert not wave_command(p, "resume", 1)["dispatch"]
        wave_command(p, "start", 1, error="WAVE_ORDER")
    assert not p.writes and not (p.root.parent / "unauthorized").exists()


@pytest.mark.parametrize("kind", ["acceptance", "execution"])
def test_execution_r1_json_separators(native_progress, kind):
    p = native_progress
    value = "first\u2028second\u2029third\u0085last"
    if kind == "execution":
        contract = execution_tracks(p, ["reader"])
        contract["waves"][0][0]["rehearsal"] = dict(entry="report", request={"prompt": value},
                                                   assets=["sample"], modes=["start", "resume"], dec="DEC-010")
        notes = p.prepare(execution=contract, verification=VERIFICATION)
    else:
        unit = LockedUnit(p, verification=VERIFICATION)
        unit.contract["fixtures"] = ["data/" + value]
        unit.revise_spec()
        notes = unit.notes
    expected = p.unit("status")[kind]
    spec = notes / "phase-1-spec.md"
    path = notes / "phase-1-approval.json"
    escaped = json.dumps(expected)
    assert escaped in spec.read_text()
    spec.write_text(spec.read_text().replace(escaped, json.dumps(expected, ensure_ascii=False)).replace("\n", "\r\n"))
    row = json.loads(path.read_bytes())
    row.update(previous=progress_digest(path), spec_sha256=progress_digest(spec))
    p.decide(notes, row)
    path.write_text(json.dumps(row))
    commit(p.root)
    assert p.unit("status")[kind] == expected


def test_execution_r1_clarified_lock(native_progress):
    p = native_progress
    contract = execution_tracks(p, ["reader"])
    contract["waves"][0][0]["paths"].append(INDEX_PROOF)
    execution_search(p, contract)
    unit = LockedUnit(p, execution=contract)
    p.notes = unit.notes
    unit.initial()
    wave_command(p, "start", 1)
    commit(p.root)
    wave_finish(p, 1, offline_wave(p, 1, texts={"reader": "answer = 42\n"}))
    unit.act("green", run=True)
    commit(p.root)
    wave_amendment(p)
    p.move("amend")
    assert unit.act("check-lock")["lock_sha256"] == progress_digest(unit.lock)
    unit.act("verify", error="STALE_PROOF")
    unit.act("green", run=True)
    commit(p.root)
    record = unit.record()
    git_in(p.root, "reset", "--soft", "HEAD^")
    cite_waves(p, record)
    assert p.unit("complete")["status"] == "complete"
    assert p.writes == [(1, "reader")]


def test_execution_r1_gap_completion(native_progress):
    p = native_progress
    contract = index_tracks(p, execution_tracks(p, ["reader"]), later=["gap"])
    execution_ready(p, contract)
    wave_command(p, "start", 1)
    commit(p.root)
    first = wave_finish(p, 1, offline_wave(p, 1))
    approve_execution_gap(p, contract)
    wave_command(p, "start", 1, error="WAVE_ORDER")
    assert wave_command(p, "start", 2)["dispatch"]
    commit(p.root)
    second = wave_finish(p, 2, offline_wave(p, 2))
    cite_waves(p, p.finish(p.notes))
    assert p.unit("complete")["accepted"] == [first["candidate"], second["candidate"]]
    assert p.writes == [(1, "reader"), (2, "gap")]


SLOW_SELECTION = dict(command="pytest tests", trigger="at milestone close", reason="the phase checks only Git")
VERIFICATION = dict(driver="codex", slow=SLOW_SELECTION)
FOCUSED = "git rev-parse --is-inside-work-tree"
EXIT_CHECK = "git rev-parse --is-bare-repository"
CLOSE = dict(phases=["phase-1"], questions=["Who archives the result?"], requirements={"exit": EXIT_CHECK},
             slow=SLOW_SELECTION)
REFACTOR = dict(decision="none needed", reason="None needed for a Git observation.")


def fixture_result_proof(spec):
    line, = (line for line in spec.read_text().splitlines() if line.startswith("dvt-proof "))
    declaration = json.loads(line.removeprefix("dvt-proof "))
    assert declaration["version"] == 2
    proof, = declaration["rows"]
    return proof


def fixture_effect_result(root, folder, head, source, proof):
    """Compare real blob bytes with the readback and attach a synthetic version 2 witness."""
    import runpy

    fixture_witness = runpy.run_path(str(ROOT / "devtools/plugin_parity.py"))["fixture_witness"]
    assert proof["kind"] == "live-effect"
    name = proof["path"]
    expected = subprocess.check_output([GIT, "cat-file", "blob", f"{head}:{name}"], cwd=root)
    output = (root / name).read_bytes()
    assert expected and output == expected
    digest = hashlib.sha256(output).hexdigest()
    item = dict(work=name, input_sha256=hashlib.sha256(name.encode()).hexdigest(),
                expected_sha256=hashlib.sha256(expected).hexdigest(), output_sha256=digest,
                readback_sha256=progress_digest(root / name), clock="monotonic_ns", start=1, finish=2)
    row = {key: proof[key] for key in ("id", "phase", "kind", "path", "command")}
    row.update(stage=proof["id"], mode="live", exit=0, implementation_sha256=digest, items=[item])
    report = folder / "objective-results.json"
    witness = fixture_witness(head, [proof], [row])
    report.write_text(json.dumps(dict(version=2, head=head, objectives_sha256=source, rows=[row], witness=witness)))
    return report


def verification_fixture(project, approval, path, commands=(FOCUSED,), **extra):
    path.parent.mkdir(parents=True, exist_ok=True)
    gates = [dict(command=cmd, exit=0, output=git_in(project.root, *cmd.split()[1:])) for cmd in commands]
    doc = dict(head=git_in(project.root, "rev-parse", "HEAD"), approval_sha256=progress_digest(approval),
               gates=gates, round=1, refactoring=REFACTOR, slow=SLOW_SELECTION)
    path.write_text(json.dumps(doc | extra))
    # Custom gates supply their own observations. Close selections are Markdown plans.
    if approval.name != "phase-1-approval.json" or commands != (FOCUSED,) or "gates" in extra:
        return
    receipt = json.loads(approval.read_bytes())
    source = fixture_objectives(("O1", "phase-1", "Read Git state"))
    if (receipt.get("format") != "milestone-phase/3"
            or receipt["objectives_sha256"] != hashlib.sha256(source.encode()).hexdigest()):
        return
    spec = approval.with_name("phase-1-spec.md")
    proof = fixture_result_proof(spec)
    standard = fixture_proof("O1", "phase-1", proof["path"], "REQ-1", FOCUSED, Path(proof["path"]).stem)
    if (standard in spec.read_text().splitlines()
            and receipt["proof_sha256"] == hashlib.sha256(standard.encode()).hexdigest()):
        fixture_effect_result(project.root, path.parent, doc["head"], receipt["objectives_sha256"], proof)


def verified_candidate(p, *, review=True, change=None, selection=VERIFICATION, notes=None):
    from test_review_tool import fixture_round, index_reader
    notes = notes or p.prepare(verification=selection, close=CLOSE)
    base = git_in(p.root, "rev-parse", "HEAD")
    p.move("start")
    (p.root / "src").mkdir(exist_ok=True)
    entry = "def reader(): return answer\n" if p.objectives else ""
    (p.root / "src/reader.py").write_text("answer = 42\n" + entry)
    if change:
        change(p)
    # Attestation needs a current index, unless the caller already described the reader.
    if not any("src/reader.py" in catalog.read_text() for catalog in p.root.rglob("COMPONENTS.md")):
        index_reader(p)
    commit(p.root)
    out = notes / "reviews/phase-1-r1"
    path = notes.parent / "evidence/phase-1/verification.json"
    if review:
        fixture_round(p, out, base, [notes / "phase-1-spec.md"])
    verification_fixture(p, notes / "phase-1-approval.json", path)
    commit(p.root)
    return notes, path, out


def attest(p, private=None, *, close=False, harness="codex", **options):
    token = p.unit("status", harness=harness)["token"]
    return p.run("milestone", "attest-close" if close else "attest", "--name", "reader", "--phase", "phase-1",
                 "--harness", harness, "--expect", token, *(["--usage-stdin"] if private else []),
                 private=private, **options)


def verified_record(p, notes, path, result, extra=()):
    receipt = p.root / result["attestation"]
    assert receipt.name == "attestation.json"
    record = p.record("reader", "phase-1", 2, FOCUSED, [
        notes / "phase-1-spec.md", notes / "phase-1-approval.json", notes / "phase-1-progress.json",
        path, *path.parent.glob("objective-results.json"), receipt, *extra,
        *sorted(f for f in notes.glob("reviews/phase-1-r*/*")
                   if f.name != "review.log")], output="true")
    record.write_text(record.read_text().replace("None.\n\n## Refactoring", "Keep the fixture?\n\n## Refactoring"))
    return record


# The plan locks the command. The test judges stdout.
LIST = "python -m pytest -q tests/test_scan.py::test_lists_files"
BOTH = "python -m pytest -q tests/test_scan.py"
MVP = dict(version=1, outcome="List all files", core=["phase-1"], requirement="LIST", command=LIST,
           expected="a.txt and b.csv in order", checkpoint="first focused run")
READ_FILES = """from pathlib import Path
def files(folder):
    return sorted(p.name for p in Path(folder).iterdir() if p.is_file())
"""
SCAN = READ_FILES + "import sys\nnames = files(sys.argv[1])\n"
PRINT_NAMES = 'print(*names, sep="\\n")\n'
FILTER = "names = [n for n in names if n.endswith(sys.argv[3])] if sys.argv[2:3] == ['--suffix'] else names\n"
LIST_TEST = r"""import subprocess

def test_lists_files():
    assert subprocess.check_output(['python', 'scan.py', 'sample']) == b'a.txt\nb.csv\n'
"""
FILTER_TEST = r"""
def test_filters_files():
    assert subprocess.check_output(['python', 'scan.py', 'sample', '--suffix', '.txt']) == b'a.txt\n'
"""


class MvpProject(ProgressProject):
    def unit(self, *args, **options):
        return super().unit(*args, harness=self.harness, **options)

    def refuse(self, action, reason=None, phase="phase-1", **options):
        before = git_in(self.root, "status", "--porcelain=v2", "--branch")
        if reason:
            options["error"] = re.compile(reason, re.I)
        self.unit(action, phase=phase, **options)
        assert git_in(self.root, "status", "--porcelain=v2", "--branch") == before

    def transition(self, action, phase="phase-1", name="reader", token=None):
        token = token or self.unit("check" if action == "start" else "status", name, phase)["token"]
        result = self.unit(action, name, phase, expect=token)
        assert result["status"] == ("paused" if action == "pause" else "active")
        if action == "start":
            self.review_base = result["head"]  # A later pause or resume replaces the checkpoint.
        commit(self.root)

    def historical_start(self, notes):
        approval = notes / "phase-1-approval.json"
        self.seed_start(dict(json.loads(approval.read_bytes()), approval_sha256=progress_digest(approval),
                             head=git_in(self.root, "rev-parse", "HEAD"), checkpoint=notes / "phase-1-progress.json"))

    def rule(self, number=1, *, delta=None):
        verb = "approved" if number == 1 else "amended"
        command = f"ruling: owner {verb} {self.plan.relative_to(self.root)} sha256 {progress_digest(self.plan)}"
        self.gate = self.record("reader", "plan", number, command, [self.plan], '"n/a -- ruling"')
        if delta is not None:
            with self.gate.open("a") as record:
                record.write("\ndvt-plan-delta " + json.dumps(delta) + "\n")
        commit(self.root)

    def amend(self):
        from test_review_tool import plan_selection
        if not (self.notes / "reviews/plan-r1").exists():
            self.review_plan(self.plan, self.harness)
            self.rule(3)
            return
        if "dvt-plan-review " not in self.plan.read_text():
            self.plan.write_text(self.plan.read_text() + plan_selection(self.harness))
        source = json.loads((self.notes / "reviews/plan-r1/brief.json").read_bytes())
        self.rule(3, delta=dict(reviewed=source["files"][0]["sha256"], ruled=progress_digest(self.plan),
                                reason="Bind the amended core and its acceptance command"))

    def scan_objectives(self, phases, *, listing=1, historical=False):
        goals = []
        for number, phase in enumerate(phases, 1):
            if historical and number == 1:
                continue
            if number == listing:
                goal = MVP["outcome"]
            elif number < listing:
                goal = "Read folder names in sorted order"
            elif number == 2:
                goal = "Filter files by suffix"
            else:
                goal = "Keep listing and suffix filtering working"
            goals.append((f"O{number}", phase, goal))
        self.scan_source = fixture_objectives(*goals)
        return self.scan_source + "\n"

    def declare(self, declaration=MVP, count=2, *, extra="", historical=False):
        self.notes.mkdir(parents=True)
        close = dict(CLOSE, phases=[f"phase-{n}" for n in range(1, count + 1)], requirements={"exit": BOTH})
        line = "" if declaration is None else "dvt-mvp " + json.dumps(declaration) + "\n"
        if self.objectives:
            core = (declaration or {}).get("core")
            listing = len(core) if core and core == close["phases"][:len(core)] else 1
            extra += self.scan_objectives(close["phases"], listing=listing, historical=historical)
        self.plan.write_text("# Scan\nOptional phase-4 CSV export deferred.\n" + line + extra +
                             "dvt-close " + json.dumps(close) + "\n")
        if declaration is not None or self.objectives:
            self.review_plan(self.plan, self.harness)
        self.rule()

    def approve(self, phase="phase-1", key="LIST", command=LIST, prior=None, *, legacy=False, delegated=False,
                entry="files"):
        spec = self.notes / f"{phase}-spec.md"
        selection = dict(VERIFICATION, driver=self.harness)
        covered = self.objectives and not legacy
        obligation = "O" + phase.removeprefix("phase-") if covered else "O1"
        spec.write_text(f"# {phase}\n{obligation} covers {key}\n{command}\n" +
                        ("" if legacy else "dvt-verification " + json.dumps(selection) + "\n"))
        row = dict(project=self.project, planning_dir="my plans", milestone="reader", phase=phase,
                   project_sha256=progress_digest(self.planning / "PROJECT.md"), plan_sha256=progress_digest(self.plan),
                   plan_record=self.gate.name, plan_record_sha256=progress_digest(self.gate),
                   spec_sha256=progress_digest(spec), branch="topic/work", base_branch="main", previous=None,
                   paths=["src/reader.py" if key == "READ" else str(self.scanner.relative_to(self.root)), "tests/test_scan.py"],
                   dependencies={prior.stem[4:]: progress_digest(prior)} if prior else {},
                   decision="delegated (auto=true) approved" if delegated else "owner approved",
                   hook_exception="owner approved", delegation_sha256=None,
                   obligations={obligation: [key]}, requirements={key: command})
        row.update(dict(format="milestone-phase/1") if legacy else dict(format="milestone-phase/2", verification=selection))
        if covered:
            proof = fixture_proof(obligation, phase, row["paths"][0], key, command, entry)
            bind_fixture_proof(spec, row, self.scan_source, proof)
        self.decide(self.notes, row)
        (self.notes / f"{phase}-approval.json").write_text(json.dumps(row))
        commit(self.root)

    def sample(self):
        corpus = ROOT / ".planning/milestones/mvp-first-planning/notes/phase-1-corpus/sample"
        shutil.copytree(corpus, self.root / "sample")
        self.tests.parent.mkdir()
        self.tests.write_text(LIST_TEST.replace("scan.py", str(self.scanner.relative_to(self.root))))

    def index_scanner(self, workflow):
        assert json.loads(self.routing.read_text())["workflow"] == workflow
        modules = dict(scan=("List files in a folder.", "src/scan.py"), reader=("Read folder names.", "src/reader.py"))
        self.prove_index(**{key: row for key, row in modules.items() if (self.root / row[1]).exists()})

    def scan(self, text):
        self.scanner.parent.mkdir(exist_ok=True)
        self.scanner.write_text(text)

    def historical_listing(self, count=2, *, broken=False):
        self.declare(count=count, historical=True)
        self.approve(legacy=True)
        self.historical_start(self.notes)
        self.sample()
        self.scan(SCAN + ("print(names[0])\n" if broken else PRINT_NAMES))
        self.observe("python src/scan.py sample", output="a.txt\n" if broken else "a.txt\nb.csv\n")
        return self.prove(legacy=True, code=int(broken))

    def observe(self, command, code=0, output=None):
        done = subprocess.run(command.split(), cwd=self.root, env=self.env, text=True, capture_output=True, timeout=30)
        assert done.returncode == code, (command, done.stdout, done.stderr)
        if output is not None:
            assert done.stdout == output
        return done.stdout.strip()

    def prove(self, phase="phase-1", command=LIST, *, legacy=False, code=0):
        from test_review_tool import fixture_round
        from test_usage_capture import fixture_driver

        if (self.root / "src").exists():
            self.index_scanner("milestone")
        commit(self.root)
        output = self.observe(command, code)
        files = [self.notes / f"{phase}-{suffix}" for suffix in ("spec.md", "approval.json", "progress.json")]
        folder = self.notes.parent / "evidence" / phase
        if legacy:
            folder.mkdir(parents=True)
            files.append(folder / "result.txt")
            files[-1].write_text(output + "\n")
        else:
            review = self.notes / f"reviews/{phase}-r1"
            fixture_round(self, review, self.review_base, files[:1], driver=self.harness)
            path = folder / "verification.json"
            verification_fixture(self, files[1], path, (), gates=[dict(command=command, exit=0, output=output)])
            receipt = json.loads(files[1].read_bytes())
            if receipt["format"] == "milestone-phase/3":
                proof = fixture_result_proof(files[0])
                assert proof["command"] == command and code == 0
                files.append(fixture_effect_result(self.root, folder, json.loads(path.read_bytes())["head"],
                                                   receipt["objectives_sha256"], proof))
            commit(self.root)
            token = self.unit("status", phase=phase)["token"]
            result = self.run("milestone", "attest", "--name", "reader", "--phase", phase, "--harness", self.harness,
                              "--expect", token, "--usage-stdin",
                              private=fixture_driver(self, phase=phase, harness=self.harness))
            files.extend([path, self.root / result["attestation"], *sorted(review.iterdir())])
        record = self.record("reader", phase, int(phase.removeprefix("phase-")) + 1, command, files, code, output)
        commit(self.root)
        return record


@pytest.fixture(params=["dvtp-claude", "dvtm-codex"])
def mvp(tmp_path, request):
    side, harness = request.param.split("-")
    p = MvpProject(tmp_path, side, "milestone", objectives=True)
    p.harness = harness
    p.env.update(PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", PYTEST_ADDOPTS="-p no:cacheprovider")
    p.notes = p.planning / "milestones/reader/notes"
    p.plan = p.notes / "reader-plan.md"
    p.tests = p.root / "tests/test_scan.py"
    p.scanner = p.root / "src/scan.py"
    return p


@pytest.mark.parametrize("declaration", [
    None, dict(MVP, core=[]), dict(MVP, core=["phase-1", "phase-1"]), dict(MVP, core=["phase-2"]),
    dict(MVP, core=["phase-1", "phase-4"]), dict(MVP, version=2), dict(MVP, expected=""), dict(MVP, command=""),
], ids=["omitted", "empty", "duplicate", "later", "optional", "version", "expected", "command"])
def test_mvp_first_milestone_declaration(mvp, declaration):
    mvp.declare(declaration)
    mvp.refuse("setup", "dvt-mvp|core|expected|command")


def test_mvp_first_physical_lines(native_progress):
    import runpy
    state = runpy.run_path(str(native_progress.plugin / "skills/process-phase/scripts/milestone_state.py"))
    parse = state["core_contract"]
    example = dict(MVP, expected="a\u0085b\u2028c\u2029d")
    line = "dvt-mvp " + json.dumps(example, ensure_ascii=False)
    close = "dvt-close " + json.dumps(CLOSE)
    for sep in ("\r", "\r\n", "\n"):
        assert parse((line + sep + close).encode(), "phase-1") == example
    invalid = [line + "\n" + line, "dvt-mvp", "dvt-mvp {}", line.replace("{", '{"version":1,', 1)]
    for edit in (dict(version=True), dict(core="phase-1"), dict(outcome=[]), dict(checkpoint=0),
                 dict(requirement=None), dict(command="pytest --collect-only")):
        invalid.append("dvt-mvp " + json.dumps(MVP | edit))
    for wrong in invalid:
        with pytest.raises(state["Refusal"], match="BAD_PLAN"):
            parse((wrong + "\n" + close).encode(), "phase-1")
    for wrong in ("", close + "\n" + close, "dvt-close {}", 'dvt-close {"phases":[1]}',
                  'dvt-close {"phases":["phase-1","phase-1"]}'):
        with pytest.raises(state["Refusal"], match="BAD_PLAN"):
            parse((line + "\n" + wrong).encode(), "phase-1")


def test_mvp_first_marker_text(native_progress):
    import runpy
    state = runpy.run_path(str(native_progress.plugin / "skills/process-phase/scripts/milestone_state.py"))
    for field in ("mvp", "close", "legacy-base", "acceptance", "execution", "verification"):
        label = "dvt-" + field
        line = label + ' {"version":1}'
        prose = (f"{label} is checked before phase-2.\n{label}d issues are tracked elsewhere.\r"
                 f"See `{label}` [above](#core).\r\nSee {label} [section 3](#acc).\n")
        parse = state["declaration"]
        assert parse(prose.encode(), label, "INVALID", optional=True) is None
        assert parse((prose + line).encode(), label, "INVALID") == {"version": 1}
        for bad in (label, line + "\n" + line, " " + line, "- " + line, "> " + line, f"`{line}`",
                    f"**{label}**: {{}}", "hidden\u2028" + line, label + " {broken", label + " []",
                    label + " null", label + " true", label + ' "bad"', label + " -1.5",
                    label + ' "unfinished', label + " 'unfinished", label + " -2.5e+3",
                    f"Given this object: {label} {{}}"):
            with pytest.raises(state["Refusal"], match="INVALID"):
                parse(bad.encode(), label, "INVALID", optional=True)


@pytest.fixture(scope="module", params=["dvtp", "dvtm"])
def mvp_reader(request):
    """Exercise the installed readers without creating a Git history for every input."""
    import runpy
    return runpy.run_path(str(ROOT / "plugins" / request.param / "skills/process-phase/scripts/milestone_state.py"))


@pytest.mark.parametrize("note", [
    "See dvt-mvp [above][core].", "See dvt-mvp [^1].", "See dvt-mvp [`core[0]`](#core).",
    'dvt-mvp "core" names the required prefix phases.', "dvt-mvp 0.2.14 migration note.",
    "dvt-mvp contract\n----------------",
])
def test_mvp_first_marker_prose(mvp_reader, note):
    parse = mvp_reader["declaration"]
    project = note.replace("dvt-mvp", "dvt-legacy-base").encode()
    assert parse(project, "dvt-legacy-base", "INVALID", optional=True) is None
    assert parse(note.encode() + b'\r\ndvt-mvp {"version":1}', "dvt-mvp", "INVALID") == {"version": 1}


@pytest.mark.parametrize("bad", [
    'dvt-mvp ["see x](y)"]', "dvt-mvp 'bad'", '~~dvt-mvp~~ {"version":1}', "- dvt-mvp null",
])
def test_mvp_first_marker_value(mvp_reader, bad):
    for suffix in (b"", b'\ndvt-mvp {"version":1}'):
        with pytest.raises(mvp_reader["Refusal"], match="INVALID"):
            mvp_reader["declaration"](bad.encode() + suffix, "dvt-mvp", "INVALID", optional=True)


@pytest.mark.parametrize("old,before,after", [(b"a\r\nb\r\n", b"a\r", b"\nb\r\n"), (b"", b"\n", b"")])
def test_mvp_first_pin_boundaries(mvp_reader, old, before, after):
    pin = b'dvt-legacy-base {"commit":"' + b"a" * 40 + b'"}\n'
    only = mvp_reader["_pin_only"]
    assert only(old, pin + old)
    assert only(old, old + pin)
    for sep in (b"\r", b"\n", b"\r\n"):
        assert only(b"title", b"title" + sep + pin)
        assert not only(old, old + sep + pin)
    assert not only(old, before + pin + after)


@pytest.mark.parametrize("key,command", [("LIST", BOTH), ("OTHER", LIST)], ids=["wrong-command", "wrong-key"])
def test_mvp_first_milestone_selection(mvp, key, command):
    mvp.declare(count=1)
    mvp.approve(key=key, command=command)
    mvp.refuse("check", "LIST|dvt-mvp|core")


@pytest.mark.parametrize("reader", [False, True])
def test_mvp_first_milestone_path(mvp, reader):
    p = mvp
    core = ["phase-1", "phase-2"] if reader else ["phase-1"]
    p.declare(dict(MVP, core=core), len(core))
    assert p.unit("setup")["status"] == "plan_approved"
    prior = None
    if reader:
        p.approve(key="READ", command=BOTH, legacy=True)
        p.historical_start(p.notes)
        p.sample()
        (p.root / "src").mkdir()
        (p.root / "src/reader.py").write_text(READ_FILES)
        p.tests.write_text("import sys\nsys.path.insert(0, 'src')\nfrom reader import files\n\ndef test_read():\n    assert files('sample') == ['a.txt', 'b.csv']\n")
        prior = p.prove(command=BOTH, legacy=True)
    p.approve(core[-1], prior=prior)
    p.transition("start", core[-1])
    if reader:
        p.tests.write_text(p.tests.read_text() + "\n" + LIST_TEST.replace("scan.py", "src/scan.py"))
    else:
        p.sample()
    p.scan((SCAN.replace(READ_FILES, "from reader import files\n") if reader else SCAN) + PRINT_NAMES)
    p.observe("python src/scan.py sample", output="a.txt\nb.csv\n")
    p.observe(LIST)


def test_mvp_first_milestone(mvp):
    p = mvp
    failed = p.historical_listing(broken=True)
    assert "b.csv" in failed.read_text()
    p.refuse("complete", "latest exit 0|successful LIST")
    p.approve("phase-2", "FILTER", BOTH)
    p.refuse("check", "LIST|core|phase-1", "phase-2")
    # Replay the same candidate with only the scanner repaired.
    git_in(p.root, "reset", "--hard", "HEAD~2")
    assert p.tests.read_text() == LIST_TEST.replace("scan.py", "src/scan.py")
    p.scan(SCAN + PRINT_NAMES)
    p.observe("python src/scan.py sample", output="a.txt\nb.csv\n")
    p.approve("phase-2", "FILTER", BOTH, p.prove(legacy=True))
    p.transition("start", "phase-2")


def test_mvp_first_increment(mvp):
    p = mvp
    p.declare()
    original = p.plan.read_bytes()
    p.approve(delegated=p.harness == "claude")
    p.transition("start")
    p.sample()
    p.scan(SCAN + PRINT_NAMES)
    first = p.prove()
    done = p.unit("complete")
    assert done["record_sha256"] == progress_digest(first)
    p.refuse("attest-close", "terminal phase|complete every approved", expect=done["token"])
    p.approve("phase-2", "FILTER", BOTH, first)
    p.transition("start", "phase-2")
    assert p.tests.read_text() == LIST_TEST.replace("scan.py", "src/scan.py")
    p.tests.write_text((LIST_TEST + FILTER_TEST).replace("scan.py", "src/scan.py"))
    p.scan(SCAN + FILTER + PRINT_NAMES)
    p.observe("python src/scan.py sample", output="a.txt\nb.csv\n")
    p.observe("python src/scan.py sample --suffix .txt", output="a.txt\n")
    assert "2 passed" in p.observe(BOTH)
    p.scan(SCAN + "names = [n for n in names if n.endswith('.txt')]\n" + PRINT_NAMES)
    assert "b.csv" in p.observe(LIST, code=1)
    assert p.plan.read_bytes() == original and b"CSV export deferred" in original
    p.refuse("check", "phase-4|not selected", "phase-4")


@pytest.mark.parametrize("core", [["phase-1"], ["phase-1", "phase-2"], ["phase-1", "phase-2", "phase-3"]],
                         ids=["filter", "reader", "missing-middle"])
def test_mvp_first_resume_unfinished(mvp, core):
    mvp.declare(dict(MVP, core=core), max(2, len(core)))
    phase = core[-1] if len(core) > 1 else "phase-2"
    key, command = ("LIST", LIST) if len(core) > 1 else ("FILTER", BOTH)
    mvp.approve(phase, key, command, delegated=mvp.harness == "codex")
    for action in ("check", "start"):
        mvp.refuse(action, error="DEPENDENCY", phase=phase, message="phase-2" if len(core) == 3 else "phase-1",
                   expect="unused" if action == "start" else None)


def test_mvp_first_resume_amended_command(mvp):
    p = mvp
    prior = p.historical_listing()
    p.plan.write_text(p.plan.read_text().replace(LIST, BOTH))
    p.amend()
    assert p.unit("complete")["record_sha256"] == progress_digest(prior)
    p.approve("phase-2", "FILTER", BOTH, prior)
    p.refuse("check", "core|LIST|command", "phase-2")


def test_mvp_first_amendment_keeps_dependencies(mvp):
    p = mvp
    first = p.historical_listing(count=3)
    p.approve("phase-2", "FILTER", BOTH, first)
    approval = p.notes / "phase-2-approval.json"
    row = json.loads(approval.read_bytes())
    # The amended core can stand alone, so only approval history requires phase-1.
    core = dict(MVP, core=["phase-2"], requirement="FILTER", command=BOTH)
    close = dict(CLOSE, phases=["phase-2", "phase-3"], requirements={"exit": BOTH})
    p.plan.write_text("dvt-mvp " + json.dumps(core) + "\ndvt-close " + json.dumps(close) + "\n" + p.scan_source + "\n")
    p.amend()
    row.update(previous=progress_digest(approval), plan_sha256=progress_digest(p.plan),
               plan_record=p.gate.name, plan_record_sha256=progress_digest(p.gate))
    p.decide(p.notes, row)
    approval.write_text(json.dumps(dict(row, dependencies={})))
    commit(p.root)
    p.refuse("check", phase="phase-2", error="BAD_APPROVAL",
             message="amendments must retain earlier obligations, gates, dependencies and paths")
    git_in(p.root, "reset", "--soft", "HEAD~")
    approval.write_text(json.dumps(row))
    commit(p.root)
    assert p.unit("check", phase="phase-2")["dependencies"] == {"phase-1": progress_digest(first)}


def test_mvp_first_resume(mvp):
    p = mvp
    first = p.historical_listing(count=3)
    p.approve("phase-2", "FILTER", BOTH, first)
    evidence = p.notes.parent / "evidence/phase-1/result.txt"
    spec = p.notes / "phase-2-spec.md"
    for action in ("start", "resume"):
        token = p.unit("status", phase="phase-2")["token"]
        stale = (p.notes / "phase-1-spec.md", "changed phase evidence") if action == "start" else (spec, "stale.*spec")
        for path, reason in ((evidence, "changed phase evidence"), stale):
            path.write_bytes(path.read_bytes() + b"changed\n")
            commit(p.root)
            p.refuse(action, reason, "phase-2", expect=token)
            git_in(p.root, "reset", "--hard", "HEAD~")
        p.transition(action, "phase-2", token=token)
        if action == "start":
            p.transition("pause", "phase-2")
    p.tests.write_text((LIST_TEST + FILTER_TEST).replace("scan.py", "src/scan.py"))
    p.scan(SCAN + FILTER + PRINT_NAMES)
    second = p.prove("phase-2", BOTH)
    p.approve("phase-3", "KEEP", BOTH, second)
    p.transition("start", "phase-3")
    assert list(p.notes.parent.glob("???-plan.md")) == [p.gate]


def pin_legacy(p, base):
    project = p.planning / "PROJECT.md"
    project.write_text("# Example project\ndvt-legacy-base " + json.dumps({"commit": base}) + "\n")
    commit(p.root)


def test_mvp_first_pin_separator(mvp):
    p = mvp
    project = p.planning / "PROJECT.md"
    old = b"# Disposable project"
    project.write_bytes(old)
    p.historical_start(p.prepare(unmarked=True))
    base = git_in(p.root, "rev-parse", "HEAD")
    pin = f'dvt-legacy-base {{"commit":"{base}"}}'.encode()
    for sep in (b"\n", b"\r", b"\r\n"):
        for end in (sep, b""):
            project.write_bytes(old + sep + pin + end)
            commit(p.root)
            assert p.unit("status")["status"] == "active"
    for extra in (b"\n\n", b" \n", b"\nother\n"):
        project.write_bytes(old + extra + pin + b"\n")
        commit(p.root)
        p.refuse("status", error="BAD_APPROVAL", message="only the legacy pin")


def test_mvp_first_pin_prose(mvp):
    p = mvp
    project = p.planning / "PROJECT.md"
    old = "dvt-legacy-base is not configured.\n"
    project.write_text(old)
    p.historical_start(p.prepare(unmarked=True))
    base = git_in(p.root, "rev-parse", "HEAD")
    pin = "dvt-legacy-base " + json.dumps({"commit": base})
    project.write_text(old + pin + "\n")
    commit(p.root)
    assert p.unit("check")["legacy"]
    project.write_text(old + pin + " \n")
    commit(p.root)
    p.refuse("check", error="LEGACY", message="original dvt-legacy-base pin changed")


def test_mvp_first_compatibility(mvp):
    p = mvp
    selection = dict(VERIFICATION, driver=p.harness)
    p.prepare("pending", verification=selection, unmarked=True)
    active = p.prepare("active", delegated=True, verification=selection, unmarked=True)
    p.prepare(unmarked=True)
    # Populate pre-upgrade history without invoking today's admission on an unmarked plan.
    for notes in (active, p.notes):
        p.historical_start(notes)
    record = p.finish(p.notes)
    commit(p.root)
    base = git_in(p.root, "rev-parse", "HEAD")
    pin_legacy(p, base)
    project = p.planning / "PROJECT.md"
    project.write_bytes(project.read_bytes() + b"Unrelated change\n")
    commit(p.root)
    p.refuse("check", name="pending", error="BAD_APPROVAL")
    git_in(p.root, "reset", "--hard", "HEAD~")
    before = progress_files(p.root)
    done = p.unit("complete")
    assert done["record_revision"] == base and done["record_sha256"] == progress_digest(record)
    assert progress_files(p.root) == before
    p.refuse("check", name="pending", error="COVERAGE", message="milestone-phase/3")
    p.refuse("start", name="pending", expect="unused", error="COVERAGE", message="milestone-phase/3")
    with prior_progress_writer(p):
        assert p.unit("setup", "pending")["legacy"] is True
        p.transition("start", name="pending")
    pending = p.unit("check", "pending")
    assert pending["legacy"] is True and pending["status"] == "active"
    p.transition("pause", name="active")
    p.transition("resume", name="active")
    p.plan.write_text("Revised\n" + "dvt-mvp " + json.dumps(MVP) + "\ndvt-close " + json.dumps(CLOSE) + "\n")
    p.amend()
    assert p.unit("complete")["record_revision"] == base


@pytest.mark.parametrize("defect", ["fresh", "edit", "ruling", "nonancestor", "pin", "downgrade"])
def test_mvp_first_compatibility_refusal(mvp, defect):
    p = mvp
    if defect != "fresh":
        p.declare(MVP if defect == "downgrade" else None)
    base = git_in(p.root, "rev-parse", "HEAD")
    if defect == "nonancestor":
        base = git_in(p.root, "commit-tree", "HEAD^{tree}", "-m", "Same files, unrelated history")
    pin_legacy(p, base)
    if defect == "fresh":
        p.declare(None)  # Neither the plan nor its ruling existed at the pin.
    if defect == "pin":
        pin_legacy(p, git_in(p.root, "rev-parse", "HEAD"))
    if defect in ("edit", "ruling", "downgrade"):
        if defect == "edit":
            p.plan.write_text(p.plan.read_text() + "Amended scope.\n")
        if defect == "downgrade":
            p.plan.write_text(p.plan.read_text().replace("dvt-mvp " + json.dumps(MVP) + "\n", ""))
        p.rule(2)
    message = {"pin": "the original dvt-legacy-base pin changed",
               "nonancestor": "the legacy pin must establish pre-upgrade ancestry"}.get(
                   defect, "only the unchanged legacy plan and ruling at the pin may omit dvt-mvp")
    p.refuse("setup", error="LEGACY", message=message)


def triage_draft(tmp_path, side="dvtm", *, marker=True, objectives=True, **grant):
    from test_review_tool import plan_selection

    p = MvpProject(tmp_path, side, "milestone", objectives=objectives)
    p.harness = "codex" if side == "dvtm" else "claude"
    p.notes = p.planning / "milestones/reader/notes"
    p.notes.mkdir(parents=True)
    p.plan = p.notes / "reader-plan.md"
    p.scanner = p.root / "src/scan.py"
    selection = plan_selection(p.harness, **grant) if marker else ""
    source = p.scan_objectives(["phase-1"]) if objectives else ""
    p.plan.write_text("# Scan\nO1 List all files.\n" + selection + source
                      + "dvt-mvp " + json.dumps(MVP) + "\ndvt-close " + json.dumps(CLOSE) + "\n")
    commit(p.root)
    return p


def triage_round(p, number=1, *, driver=None):
    from test_review_tool import fixture_round

    out = p.notes / f"reviews/plan-r{number}"
    fixture_round(p, out, files=[p.plan], driver=driver or p.harness, subject="plan")
    return out


@pytest.mark.parametrize("side", ["dvtm"])
@pytest.mark.parametrize("marker", [False, True])
def test_plan_triage_milestone_required(tmp_path, side, marker):
    p = triage_draft(tmp_path, side, marker=marker)
    p.rule()
    p.refuse("setup", "plan review|plan-r1")
    # Evidence produced after the owner ruling cannot backfill that ruling.
    triage_round(p)
    commit(p.root)
    p.refuse("setup", "plan review|plan-r1")


@pytest.mark.parametrize("case", ["unfinished", "same driver", "brief", "answer", "open", "deferred",
                                  "repeat", "gap", "after stop", "resolved stop", "authorized"])
def test_plan_triage_binding(tmp_path, case):
    from test_review_tool import DEFECT, PLAN_GRANT, fixture_answer, plan_ledger, plan_row

    grant = PLAN_GRANT if case in ("authorized", "after stop") else {}
    if case == "gap":
        grant = dict(PLAN_GRANT, rounds=[1, 2, 3], budget=3)
    p = triage_draft(tmp_path, **grant)
    out = triage_round(p, driver="claude" if case == "same driver" else p.harness)
    run = out / "run.json"
    if case == "unfinished":
        run.write_text(json.dumps(dict(json.loads(run.read_bytes()), state="running")))
    elif case in ("brief", "answer"):
        path = out / ("BRIEF.md" if case == "brief" else "review.md")
        path.write_bytes(path.read_bytes() + b"\n")
    elif case in ("open", "deferred", "after stop", "resolved stop"):
        # Two completeness rows stop dispatch but cannot resolve the third report.
        answer = "F2. Spelling.\nF3. Capitalization.\n"
        rows = [plan_row("claude", fid, Class="completeness") for fid in ("F2", "F3")]
        if case in ("open", "deferred"):
            rows.append(plan_row("claude", Class="blocking", Disposition=case))
            answer += DEFECT
        else:
            answer += "VERDICT: CHANGES_REQUESTED\n"
        fixture_answer(out, answer, plan_ledger(*rows))
    commit(p.root)
    if case in ("repeat", "gap", "after stop", "authorized"):
        triage_round(p, 3 if case == "gap" else 2)
    p.rule()
    if case in ("resolved stop", "authorized"):
        approved = p.unit("setup")
        assert approved["status"] == "plan_approved"
        measure = approved["plan_review"]
        assert measure["stop"] is (case == "resolved stop")
        if measure["stop"]:
            assert measure["seats"] == [{"claude": dict(count=2, highest="completeness")}]
    else:
        p.refuse("setup", "plan review|plan-r|blocking|stop|round")


@pytest.mark.parametrize("damage", ["premature", "reclassified", "unreproduced", "wrong commit",
                                    "unaccounted", "wrong draft", "wrong ruling", "no reason", "intact"])
def test_plan_triage_repair(tmp_path, damage):
    from test_review_tool import DEFECT, fixture_answer, plan_ledger, plan_row

    p = triage_draft(tmp_path)
    reviewed = progress_digest(p.plan)
    out = triage_round(p)
    row = plan_row("claude", Class="blocking", Action="add", Obligation="O1", Target="", Disposition="open")
    fixture_answer(out, DEFECT, plan_ledger(row))
    if damage != "premature":
        commit(p.root)
    classified = git_in(p.root, "rev-parse", "HEAD")
    p.plan.write_text(p.plan.read_text() + "List both sample files in sorted order.\n")
    commit(p.root)
    repair = git_in(p.root, "rev-parse", "HEAD")
    if damage == "reclassified":
        row["Class"] = "hardening"
    if damage == "unreproduced":
        row["Reproduced"] = "no"
    row.update(Disposition="fixed", Notes="test_lists_files")
    row["Repaired at"] = classified if damage == "wrong commit" else repair
    (out / "FINDINGS.md").write_text(plan_ledger(row))
    delta = dict(reviewed=reviewed, ruled=progress_digest(p.plan), reason="F1 specifies the listing order under O1")
    if damage in ("wrong draft", "wrong ruling"):
        delta["reviewed" if damage == "wrong draft" else "ruled"] = "0" * 64
    if damage == "no reason":
        delta["reason"] = ""
    p.rule(delta=None if damage == "unaccounted" else delta)
    if damage != "intact":
        p.refuse("setup", "plan review|classif|repair|delta|reproduc|plan-r1")
        return
    assert p.unit("setup")["plan_sha256"] == delta["ruled"] != reviewed
    p.approve()
    for action in ("start", "pause", "resume", "pause"):
        p.transition(action)
    token = p.unit("status")["token"]
    (out / "review.md").write_text("No findings.\nVERDICT: APPROVE\n")
    p.refuse("resume", "review|plan-r1", expect=token)


@pytest.mark.parametrize("side", ["dvtm"])
def test_plan_triage_amendment_and_pin(tmp_path, side):
    p = triage_draft(tmp_path, side, objectives=False)
    p.rule()
    pin_legacy(p, git_in(p.root, "rev-parse", "HEAD"))
    with prior_progress_writer(p):
        assert p.unit("setup")["status"] == "plan_approved"  # An MVP declaration can predate plan review.
    p.refuse("setup", error="COVERAGE", message="dvt-objectives")
    p.plan.write_text(p.plan.read_text() + "Keep the listing as a regression.\n" + p.scan_objectives(["phase-1"]))
    commit(p.root)
    out = triage_round(p)
    p.rule(2)
    assert p.unit("setup")["status"] == "plan_approved"
    # A replacement r1 over an amendment would silently refresh the default budget.
    shutil.rmtree(out)
    p.plan.write_text(p.plan.read_text() + "Include hidden files.\n")
    commit(p.root)
    triage_round(p)
    p.rule(3)
    p.refuse("setup", "plan review|history|reset|round|plan-r1")


ROADMAP_NODE = "tests/acceptance/p01_scan/test_scan.py::test_lists_files"
ROADMAP_SCAN = SCAN.replace("if p.is_file()", "if p.is_file() and not p.name.startswith('.')")
ROADMAP_TESTS = r"""
def test_skips_hidden(tmp_path):
    (tmp_path / ".hidden").touch()
    (tmp_path / "visible").touch()
    assert subprocess.check_output([sys.executable, 'scan.py', tmp_path]) == b'visible\n'

def test_sample():
    from pathlib import Path
    assert sorted(p.name for p in Path('sample').iterdir()) == ['a.txt', 'b.csv']
"""
APPROVE_SCAN = ("advance", "--to", "plan_approved")
START_FILTER = ("wave-start", "01", "2")


class RoadmapScan(MvpProject):
    def lock_scan(self, *, single=False, mode=None):
        self.run("setup", "--base-branch", "main")
        (self.planning / "ROADMAP.md").write_text(ROADMAP)
        git_in(self.root, "switch", "-qc", "phase/01-scan")
        self.run("branch", "--set", "phase/01-scan")
        self.folder = self.root / self.run("init", "--phase", "01")["phase_dir"]
        self.context = self.folder / "01-CONTEXT.md"
        if self.objectives:
            goals = [("list", "phase-1", "List visible files in sorted order")]
            if not single:
                goals.append(("filter", "phase-1", "Filter files by suffix"))
            declaration = fixture_objectives(*goals)
            self.context.write_text(self.context.read_text() + "\n" + declaration + "\n")
        self.register = self.planning / "DECISIONS.md"
        self.register.write_text("| DEC-099 | 2026-01-01 | Fixture (`hook-exception 01`). | Tests | Owner |\n")
        commit(self.root)
        self.run("advance", "--to", "context_approved", "--allow-missing-hook", "DEC-099")
        self.tests = self.root / ROADMAP_NODE.split("::")[0]
        self.tests.parent.parent.mkdir(parents=True)
        self.scanner = self.root / "src/scan.py"
        self.sample()
        self.scanner.parent.mkdir()
        self.scanner.write_text(SCAN + "print('pending')\n")
        skill = self.plugin / "skills/process-phase"
        shutil.copyfile(skill / "pytest/phase_selection.py", self.root / "tests/conftest.py")
        options = {"collect": "--collect-only", "missing": "-k test_filters_files"}.get(mode, "")
        (self.root / "pytest.ini").write_text(f"[pytest]\ntestpaths = tests\nphase_planning_dir = my plans\naddopts = {options}\n")
        source = (LIST_TEST + ROADMAP_TESTS + ("" if single else FILTER_TEST)).replace("'scan.py'", "'src/scan.py'")
        body = '    assert request.config.getoption("--phase") in ("1", "01")\n'
        if mode == "skip":
            body += '    import pytest\n    pytest.skip("scanner unavailable")\n'
        source = source.replace("test_lists_files():\n", "test_lists_files(request):\n" + body)
        self.tests.write_text("import sys\n" + source.replace("'python'", "sys.executable"))
        self.trace = self.folder / "01-TESTS.md"
        table = TESTS.replace("Still prints sizes", "Frozen input").replace("test_sizes[kb, mb]", "test_sample")
        if not single:
            row = "| 4 | Filter | `test_scan.py::test_filters_files` | AssertionError | contract |\n"
            table = table.replace("\n## Red run", row + "\n## Red run")
        self.trace.write_text(table.replace("ImportError", "AssertionError"))
        self.evidence = self.folder / "01-EVIDENCE"
        red = self.observe("python -m pytest -q --phase 01 -o addopts=", code=1)
        (self.evidence / "red.txt").write_text(red + "\n")
        proof = (skill / "templates/PROVE.md").read_text()
        (self.evidence / "prove.md").write_text(proof.split("| G1 | | | | | | | | | | | |")[0])
        lock = self.run("testlock", "--phase", "01", "--write", "--fixture", "sample")
        self.lock = self.root / lock["lock"]
        self.index_scanner("phase")
        commit(self.root)

    def prepare_scan(self, *, single=False, mode=None, manual=True):
        self.lock_scan(single=single, mode=mode)
        self.plan_scan(single=single, manual=manual)

    def plan_scan(self, *, single=False, manual=True):
        self.run("advance", "--to", "tests_approved")
        self.first = self.folder / "01-01-PLAN.md"
        self.second = self.folder / "01-02-PLAN.md"
        check = "python -m pytest -q --phase 01"
        plan = plan_text("01", files="`src/scan.py`", test="test_lists_files")
        plan = plan.replace("pytest tests/unit -q", check + " " + ROADMAP_NODE)
        if not single:
            hidden = ROADMAP_NODE.replace("lists_files", "skips_hidden")
            plan = plan.replace(ROADMAP_NODE + "]", f"{ROADMAP_NODE}, {hidden}]")
            plan = plan.replace(ROADMAP_NODE + "`", f"{ROADMAP_NODE}`, `{hidden}`", 1)
            second = plan_text("02", 2, "[01-01]", "`src/scan.py`", "test_filters_files")
            if self.objectives:
                second += fixture_proof("filter", "phase-1", "src/scan.py", "REQ-CORE-001", check) + "\n"
            self.second.write_text(second.replace("pytest tests/unit -q", check))
        if self.objectives:
            plan += fixture_proof("list", "phase-1", "src/scan.py", "REQ-CORE-001", check + " " + ROADMAP_NODE) + "\n"
        self.first.write_text(plan.replace("wave: 1", f"wave: 1\nmvp_case: {ROADMAP_NODE}"))
        if self.objectives and manual:
            self.confirm_scan(initial=True)

    def confirm_scan(self, *, initial=False):
        confirm_classic_source(self.first, initial=initial)
        commit(self.root)

    def blocked(self, reason, *args, entry="process-phase"):
        before = git_in(self.root, "show-ref", "--head", "--heads")
        if args[0] == "advance":
            data = self.run(*args, error="GATE_BLOCKED", entry=entry)
            assert re.search(reason, "\n".join(data["hard"]), re.I), data
        else:
            self.run(*args, error=re.compile(reason, re.I), entry=entry)
        assert git_in(self.root, "show-ref", "--head", "--heads") == before

    def approve_scan(self, entry="process-phase", *, manual_gap=False):
        if manual_gap:
            self.confirm_scan()
        self.run(*APPROVE_SCAN, entry=entry)
        commit(self.root)

    def candidate(self, wave="1", *, broken=False, retry=False):
        start = self.run("wave-start", "01", wave, *(["--restart"] if retry else []))
        git_in(self.root, "switch", "-q", start["integration_branch"])
        suffix = FILTER if wave == "2" else ""
        self.scanner.write_text(ROADMAP_SCAN + suffix + ("print(names[0])\n" if broken else PRINT_NAMES))
        self.index_scanner("phase")  # The candidate lands its own proof. A later refresh would move the branch.
        git_in(self.root, "commit", "-qm", "Scanner", "--only", "src/scan.py", "docs/components")
        tip = git_in(self.root, "rev-parse", "HEAD")
        self.observe("python src/scan.py sample", output="a.txt\n" if broken else "a.txt\nb.csv\n")
        if broken:
            assert "b.csv" in self.observe("python -m pytest -q --phase 01 " + ROADMAP_NODE, code=1)
        git_in(self.root, "switch", "-q", "phase/01-scan")
        audit = self.run("dedup-audit", "01-0" + wave, "--base", start["base"], "--candidate", tip,
                         "--driver", "codex", "--round", "2" if retry else "1")
        assert audit["inventory"] == []
        return "wave-accept", "01", wave, "--candidate", tip


@pytest.fixture(params=["dvtp"])
def roadmap_scan(tmp_path, request):
    p = RoadmapScan(tmp_path, request.param, "phase", objectives=True)
    p.env.update(PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", PYTEST_ADDOPTS="-p no:cacheprovider")
    return p


def prerequisite_line(data):
    return "dvt-prerequisites " + json.dumps(data, separators=(",", ":")) + "\n"


def prerequisite_scan(p, harness, *, renamed=False):
    roadmap = isinstance(p, RoadmapScan)
    workflow = "phase" if roadmap else "milestone"
    launcher = p.plugin / "bin/dvt-python"
    resolver = p.plugin / "skills/workflow-routing/scripts/setup.py"
    route = subprocess.run([launcher, resolver, "resolve", "--project", ".", "--harness", harness,
                            "--requested", workflow], cwd=p.root, env=p.env, capture_output=True, text=True)
    assert (route.returncode, route.stdout.strip()) == (0, workflow), route.stderr
    assert REAL_GND, "the prerequisite gate needs the pinned GND on PATH or in GND_COMMAND"
    p.gnd_settings = p.root / ".devtools/rules_check.settings.json"
    p.gnd_settings.write_text(json.dumps({"gnd_command": REAL_GND}))
    if roadmap:
        p.prepare_scan()
        p.subject, p.selector = p.context, ("--phase", "01")
        locked = "python -m pytest -q --phase 01 " + ROADMAP_NODE
    else:
        p.sample()
        commit(p.root)
        p.subject, p.selector = p.plan, ("--milestone", "reader")
        locked = LIST
    sample = p.root / "sample"
    pairs = [(path.relative_to(sample).as_posix(), progress_digest(path)) for path in sorted(sample.rglob("*"))
             if path.is_file()]
    tree = hashlib.sha256(json.dumps(pairs, separators=(",", ":")).encode()).hexdigest()
    outcome, reader, export = ("inventory", "load", "publish") if renamed else ("list", "reader", "export")
    command = f"python {p.scanner.relative_to(p.root)} sample"
    common = dict(outcome=outcome, input=dict(revision=git_in(p.root, "rev-parse", "HEAD"),
                                              path="sample", sha256=tree), command=command)
    evidence = p.root / "evidence"
    evidence.mkdir()

    def save(name, content):
        path = evidence / name
        path.write_bytes(content)
        return dict(path=path.relative_to(p.root).as_posix(), sha256=progress_digest(path))

    expected = save("expected", b"a.txt\nb.csv\n")
    original = p.scanner.read_bytes() if p.scanner.exists() else None
    export_csv = "Path('export.csv').write_text(','.join(names))\n"
    trials = {}
    p.scanner.parent.mkdir(exist_ok=True)
    for name, source in (("full", SCAN + export_csv), ("no-export", SCAN),
                         ("no-reader", "from pathlib import Path\nnames = ['reader unavailable']\n" + export_csv)):
        p.scanner.write_text(source + PRINT_NAMES)
        result = subprocess.run(command.split(), cwd=p.root, env=p.env, capture_output=True)
        assert result.returncode == 0, result.stderr
        assert result.stdout == (b"reader unavailable\n" if name == "no-reader" else b"a.txt\nb.csv\n")
        p.observe(locked, code=int(name == "no-reader"))
        trials[name] = dict(exit=result.returncode, stdout=save(name, result.stdout))
        (p.root / "export.csv").unlink(missing_ok=True)
    if original is None:
        p.scanner.unlink()
    else:
        p.scanner.write_bytes(original)

    edges = []
    for requirement, trial in ((reader, "no-reader"), (export, "no-export")):
        proof = dict(common, requires=requirement, kind="omission", expected=expected,
                     baseline=trials["full"], omitted=trials[trial])
        edges.append(dict(requires=requirement, proof=save(requirement + ".json", json.dumps(proof).encode())))
    ruling = dict(common, requires=reader, decision="owner approved", reason="Use the approved input reader.")
    save("constraint.md", ("dvt-constraint " + json.dumps(ruling) + "\n").encode())
    commit(p.root)
    return dict(version=1, **common, edges=edges)


def prerequisite_check(p, code, *diagnostics):
    before = progress_files(p.root)
    head = git_in(p.root, "rev-parse", "HEAD")
    result = subprocess.run([p.plugin / "bin/dvt-python", p.plugin / "skills/process-phase/scripts/phase_tool.py",
                             "--format", "json", "check", "--prerequisites", *p.selector],
                            cwd=p.root, env=p.env, text=True, capture_output=True)
    assert result.returncode == code, (result.stdout, result.stderr)
    reply = json.loads(result.stdout)
    assert reply["ok"] is (code == 0), reply
    for value in diagnostics:
        assert value in result.stdout, reply
    assert progress_files(p.root) == before and git_in(p.root, "rev-parse", "HEAD") == head


def prerequisite_planning(p, harness, case):
    plan = prerequisite_scan(p, harness, renamed=case == "T1-renamed")
    roadmap = isinstance(p, RoadmapScan)
    selection = prerequisite_line(plan) if case.startswith("T1") else ""
    if not roadmap:
        p.declare(extra=selection)
    original = p.subject.read_text()
    if selection and not roadmap:
        original = original.replace(selection, "")
    reader, export = plan["edges"]
    corrected = dict(plan, edges=[reader])

    def propose(data, code, *diagnostics):
        p.subject.write_text(original + prerequisite_line(data))
        prerequisite_check(p, code, *diagnostics)

    def unsupported(data, edge):
        propose(data, 1, "prerequisite_supported", edge["requires"], plan["outcome"], p.subject.name)

    if case.startswith("T1"):
        for edges in ([reader, export], [export, reader]):
            unsupported(dict(plan, edges=edges), export)
        if roadmap:
            p.blocked("prerequisite_supported", *APPROVE_SCAN)
        else:
            # Bind the unsupported plan to a real ruling before asking to enter.
            git_in(p.root, "restore", "--", str(p.subject.relative_to(p.root)))
            p.approve()
            p.unit("check", error="BAD_PREREQUISITE", message="prerequisite_supported")
        unsupported(dict(plan, edges=[reader, dict(export, proof=None)]), export)
        propose(corrected, 0)
        propose(dict(plan, edges=[]), 0)
        return

    proof_path = p.root / reader["proof"]["path"]
    proof = json.loads(proof_path.read_bytes())

    def bind(obj):
        proof_path.write_text(json.dumps(obj))
        return dict(corrected, edges=[dict(reader, proof=dict(reader["proof"], sha256=progress_digest(proof_path)))])

    if case == "T2-evidence":
        propose(corrected, 0)
        for delta in (dict(requires="other"), dict(outcome="other"), dict(command="python scan.py elsewhere"),
                      dict(input=dict(plan["input"], sha256="0" * 64)),
                      dict(input=dict(plan["input"], revision="0" * 40)),
                      dict(baseline=proof["omitted"]), dict(omitted=dict(proof["omitted"], exit=2))):
            propose(bind(dict(proof, **delta)), 1)
        for change in (dict(revision="0" * 40), dict(sha256="0" * 64)):
            stale = dict(plan["input"], **change)
            propose(dict(bind(dict(proof, input=stale)), input=stale), 1)
        propose(bind(proof), 0)
        proof_path.unlink()
        prerequisite_check(p, 1)
        propose(bind(proof), 0)
        store = p.root / "evidence"
        removed = store.rename(p.root / "saved-evidence")
        prerequisite_check(p, 1)
        removed.rename(store)
        captured = p.root / proof["omitted"]["stdout"]["path"]
        saved = captured.read_bytes()
        captured.write_bytes(saved + b"\n")
        prerequisite_check(p, 1)
        captured.write_bytes(saved)
        extra = p.root / "sample/new.txt"
        extra.touch()
        prerequisite_check(p, 1)
        extra.unlink()
        ruling = p.root / "evidence/constraint.md"
        scoped = dict(plan, requires=reader["requires"], kind="constraint")
        for key in ("version", "edges"):
            del scoped[key]

        def constraint():
            return bind(dict(scoped, ruling=dict(path="evidence/constraint.md", sha256=progress_digest(ruling))))

        propose(constraint(), 0)
        ruling.write_text(ruling.read_text().replace('"requires": "reader"', '"requires": "export"'))
        commit(p.root)
        propose(constraint(), 1)
        return

    if case == "T2-selection":
        propose(dict(corrected, edges=[]), 0)
        propose({k: v for k, v in corrected.items() if k != "edges"}, 1)
        propose(dict(corrected, outcome="", edges=[]), 1)
        line = prerequisite_line(corrected)
        p.subject.write_text(original + line.replace('{"version":', '{"version":1,"version":', 1))
        prerequisite_check(p, 1)
        p.subject.write_text(original + "```text\n" + line + "```\n")
        prerequisite_check(p, 1)
        return

    # Exercise the ordinary read-only gate on an unselected, approved subject.
    ordinary = (("check", "--plans", "01") if roadmap else
                ("milestone", "setup", "--name", "reader", "--phase", "phase-1", "--harness", harness))
    before = progress_files(p.root)
    baseline = p.run(*ordinary)
    assert progress_files(p.root) == before
    settings = p.gnd_settings.read_bytes()
    p.gnd_settings.write_text('{"gnd_command":"no-such-gnd"}')
    if roadmap:
        without_gnd = progress_files(p.root)
        assert p.run(*ordinary) == baseline and progress_files(p.root) == without_gnd
    else:
        # Milestone setup judges objectives even without a prerequisite selection.
        p.run(*ordinary, error="COVERAGE",
              message="objective coverage: prerequisites: components.rules: prerequisite rules require GND at")
    propose(corrected, 1)
    propose(dict(plan, edges=[]), 1)
    p.gnd_settings.write_bytes(settings)
    if not roadmap:
        p.subject.write_text(original)
        assert p.run(*ordinary) == baseline and progress_files(p.root) == before
    propose(corrected, 0)
    pack = p.plugin / "skills/components/references/phase-prerequisite-rules.json"
    saved = pack.read_bytes()
    rules = json.loads(saved)
    edge_rule = next(row for row in rules["rules"] if row["id"] == "prerequisite_supported")
    edge_rule["consequent"] = {"absence": edge_rule["antecedent"][0]}
    pack.write_text(json.dumps(rules))
    unsupported(corrected, reader)
    pack.write_bytes(saved)
    prerequisite_check(p, 0)
    rules["rules"].remove(edge_rule)
    pack.write_text(json.dumps(rules))
    prerequisite_check(p, 1)
    pack.write_bytes(saved)
    ids = ("prerequisite_supported", "outcome_inventory_complete", "decision_has_application", "decision_uses_model")
    for state, count in (("indeterminate", 1), ("pass", 0)):
        rows = [dict(verdict(name, state if i == 0 else "pass"),
                     guarded_antecedent=dict(binding_count=(count, 1, 0, 0)[i], first_empty_atom_index=None))
                for i, name in enumerate(ids)]
        fake_gnd(p.root, gnd_report(*rows, rules=ids, version=16), newer=True, settings=p.gnd_settings)
        prerequisite_check(p, 1)
    rows[1]["guarded_antecedent"]["binding_count"] = 0
    fake_gnd(p.root, gnd_report(*rows, rules=ids, version=16), newer=True, settings=p.gnd_settings)
    propose(dict(plan, edges=[]), 1)
    p.gnd_settings.write_bytes(settings)
    propose(dict(plan, edges=[]), 0)


def selection_setting(p, mode):
    path = p.root / ".devtools/gnd-adoption.json"
    path.write_text(json.dumps(dict(version=1, mode=mode)))
    commit(p.root)
    return path


def selection_scan(p, harness, mode):
    validators = p.root / "validators.json"
    inventory = {f"validator-{i:02d}": "v1" for i in range(50)}
    validators.write_text(json.dumps(inventory))
    commit(p.root)
    plan = prerequisite_scan(p, harness)
    validators.write_text(json.dumps(dict(inventory, **{"validator-04": "v2", "validator-39": "v2"})))
    selection_setting(p, mode)
    decisions = ["validator-04", "validator-39"]
    return dict(plan, edges=plan["edges"][:1], adoption=dict(
        mode=mode, decisions=decisions, consumer="scanner.list", application="first"))


def test_gnd_first_synced_replay(tmp_path):
    project = new_project(tmp_path, commit_checks_dest="custom/checks")
    (project / ".devtools/gnd-adoption.json").unlink()
    command = ("adoption", "--fast-lane", "renew", "--permit", "first",
               "--rule", "renew", "library.py:renew", "reserved=false")
    assert phase(project, *command)[0] == 0
    (project / "library.py").write_text("from rules_check import decide\n"
                                        "def renew(reserved): return decide('renew', reserved=reserved)\n")
    code, result = phase(project, *command, "--verify")
    assert code == 0 and result["data"]["verified"] == ["renew"], result


def test_gnd_first_selection_T1_preview(mvp):
    p = mvp
    path = p.root / ".devtools/gnd-adoption.json"
    path.unlink()
    for prior in (None, '{ "version": 1, "mode": "native" }\n'):
        if prior:
            path.write_text(prior)
        before = progress_files(p.root)
        head = git_in(p.root, "rev-parse", "HEAD")
        for mode in ("legacy", "incremental", "native"):
            result = p.run("adoption", "--preview", mode)
            assert set(result["modes"]) == {"legacy", "incremental", "native"}
            assert result["mode"] == ("native" if prior else "incremental")
            assert result["source"] == (".devtools/gnd-adoption.json" if prior else "default")
            assert result["file"] == ".devtools/gnd-adoption.json"
            assert json.loads(result["preview"]["contents"]) == dict(version=1, mode=mode)
            assert result["rollback"]["contents"] == prior
            assert result["rollback"]["action"] == ("restore" if prior else "remove")
            assert "route" not in result
        assert progress_files(p.root) == before and git_in(p.root, "rev-parse", "HEAD") == head

    for invalid in ('{"version":true,"mode":"native"}', '{"version":1,"mode":"unknown"}',
                    '{"version":1,"mode":"legacy","mode":"native"}', '{"version":1,"mode":"legacy","extra":1}'):
        path.write_text(invalid)
        p.run("adoption", error="BAD_ADOPTION")
    path.unlink()
    path.symlink_to(p.settings)
    p.run("adoption", error="BAD_ADOPTION")


def selection_routes(p, harness):
    plan = selection_scan(p, harness, "incremental")
    (p.root / ".devtools/gnd-adoption.json").unlink()
    commit(p.root)
    p.subject.parent.mkdir(parents=True, exist_ok=True)
    original = p.subject.read_text() if p.subject.exists() else "# Scanner\n"
    scope = plan["adoption"]
    p.subject.write_text(original + prerequisite_line({k: v for k, v in plan.items() if k != "adoption"}))
    prerequisite_check(p, 1, "expected dvt-prerequisites with incremental adoption")

    def declare(**changes):
        p.subject.write_text(original + prerequisite_line(dict(plan, adoption=dict(scope, **changes))))

    for invalid in (dict(decisions=[]), dict(decisions=[" ", "second"]), dict(decisions=["one", "one"]),
                    dict(consumer=" "), dict(application="auto"), dict(mode="native")):
        declare(**invalid)
        prerequisite_check(p, 1)
    routes = {"first": "gnd-existing-applications", "extend": "gnd-existing-applications", "new": "gnd-application"}
    for action, skill in routes.items():
        declare(application=action)
        before = progress_files(p.root)
        assert "route" not in p.run("adoption")
        p.run("adoption", *p.selector, error="USAGE", code=2)
        other = next(item for item in routes if item != action)
        p.run("adoption", "--permit", other, *p.selector, error="BAD_ADOPTION")
        route = p.run("adoption", "--route-only", "--permit", action, *p.selector)["route"]
        assert route == dict(skill=skill, **dict(scope, application=action), input=plan["input"])
        assert progress_files(p.root) == before
    declare(application="first", decisions=["validator_04", "validator_39"])
    rules = ["--rule", "validator_04", "scanner.py:list", "reserved=false"]
    p.run("adoption", "--permit", "first", *p.selector, *rules, error="BAD_ADOPTION")
    rules += ["--rule", "validator_39", "scanner.py:list", "active=true"]
    created = p.run("adoption", "--permit", "first", *p.selector, *rules)["created"]
    assert len(created) == 2
    assert [next(iter(json.loads((p.root / f).read_bytes())["rule"]["consequent"]))
            for f in created] == ["absence", "atom"]
    declare(decisions=["validator_04"])
    consumer = p.root / "scanner.py"
    consumer.write_text("def list(reserved): return not reserved\n")
    verify = ("adoption", "--verify", "--permit", "first", *p.selector, *rules[:4])
    p.run(*verify, error="BAD_ADOPTION", message="expected GND verdict")
    consumer.write_text("from rules_check import decide\ndef list(reserved): return decide('validator_04', reserved=reserved)\n")
    assert p.run(*verify)["verified"] == ["validator_04"]
    declare(application="none")
    prerequisite_check(p, 1, "decision_has_application")
    declare(application="none", decisions=[])
    prerequisite_check(p, 0)
    p.run("adoption", "--permit", "first", *p.selector, error="BAD_ADOPTION")
    declare()
    proof = p.root / plan["edges"][0]["proof"]["path"]
    proof.unlink()
    p.run("adoption", "--permit", "first", *p.selector, error="BAD_ADOPTION")


def test_gnd_first_selection_T4_milestone(mvp):
    selection_routes(mvp, mvp.harness)


@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_gnd_first_selection_T4_roadmap(roadmap_scan, harness):
    selection_routes(roadmap_scan, harness)


def test_gnd_first_selection_T2_initial_milestone(mvp):
    p = mvp
    plan = selection_scan(p, p.harness, "native")
    del plan["adoption"]
    p.declare(extra=prerequisite_line(plan))
    p.approve()
    selection_setting(p, "legacy")
    p.unit("check", error="BAD_PREREQUISITE", message="native")


@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_gnd_first_selection_T2_initial_roadmap(roadmap_scan, harness):
    p = roadmap_scan
    plan = selection_scan(p, harness, "native")
    original = p.context.read_text()
    p.blocked("native", *APPROVE_SCAN)
    p.context.write_text(original + prerequisite_line(dict(plan, adoption=dict(plan["adoption"], mode="incremental"))))
    p.blocked("native", *APPROVE_SCAN)
    p.context.write_text(original + prerequisite_line(plan))
    runtime = p.gnd_settings.read_bytes()
    p.gnd_settings.write_text('{"gnd_command":"no-such-gnd"}')
    p.blocked("gnd|judgment unavailable", *APPROVE_SCAN)
    p.gnd_settings.write_bytes(runtime)
    p.approve_scan()


def selection_amendment(p, plan):
    reader, = plan["edges"]
    proof = reader["proof"]
    original = p.root / proof["path"]
    renewed = original.with_name("reviewed-reader.json")
    renewed.write_bytes(original.read_bytes() + b"\n")
    ref = dict(path=renewed.relative_to(p.root).as_posix(), sha256=progress_digest(renewed))
    return dict(plan, edges=[dict(reader, proof=ref)])


def test_gnd_first_selection_T3_paused_milestone(mvp):
    p = mvp
    plan = selection_scan(p, p.harness, "incremental")
    selected = prerequisite_line(plan)
    p.declare(extra=selected)
    p.approve()
    runtime = p.gnd_settings.read_bytes()
    p.gnd_settings.write_text('{"gnd_command":"no-such-gnd"}')
    p.unit("check", error="BAD_PREREQUISITE")
    p.gnd_settings.write_bytes(runtime)
    p.transition("start")
    p.transition("pause")
    selection_setting(p, "legacy")
    token = p.unit("status")["token"]
    proof = p.root / plan["edges"][0]["proof"]["path"]
    saved = proof.read_bytes()
    proof.unlink()
    p.unit("resume", expect=token, error="BAD_PREREQUISITE")
    proof.write_bytes(saved)
    p.transition("resume", token=token)
    baseline = git_in(p.root, "rev-parse", "HEAD")
    original = p.plan.read_text()
    narrowed = dict(plan, adoption=dict(plan["adoption"], decisions=["validator-04"]))
    legacy = {k: v for k, v in plan.items() if k != "adoption"}
    for amendment in (narrowed, legacy):
        p.plan.write_text(original.replace(selected, prerequisite_line(amendment)))
        p.amend()
        p.unit("setup", error="BAD_PREREQUISITE", message="adoption")
        git_in(p.root, "reset", "--hard", baseline)
    p.plan.write_text(original.replace(selected, prerequisite_line(selection_amendment(p, plan))))
    p.amend()
    p.unit("setup")
    assert p.run("adoption", "--route-only", "--permit", "first", *p.selector)["route"]["mode"] == "incremental"

    future = p.notes.parent.parent / "future/notes/future-plan.md"
    future.parent.mkdir(parents=True)
    p.selector = ("--milestone", "future")
    future.write_text(selected)
    prerequisite_check(p, 1, "legacy")
    future.write_text(prerequisite_line(legacy))
    prerequisite_check(p, 0)


@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_gnd_first_selection_T3_amended_roadmap(roadmap_scan, harness):
    p = roadmap_scan
    plan = selection_scan(p, harness, "incremental")
    original = p.context.read_text()
    p.context.write_text(original + prerequisite_line(plan))
    p.approve_scan()
    selection_setting(p, "legacy")
    p.run("check", "--plans", "01")
    proof = p.root / plan["edges"][0]["proof"]["path"]
    saved = proof.read_bytes()
    proof.unlink()
    p.blocked("evidence|asset", "wave-start", "01", "1")
    proof.write_bytes(saved)
    p.run("advance", "--to", "gaps_found")
    amended = selection_amendment(p, plan)
    for changes in (dict(adoption=dict(plan["adoption"], decisions=["validator-39"])),
                    dict(input=dict(plan["input"], revision=git_in(p.root, "rev-parse", "HEAD")))):
        p.context.write_text(original + prerequisite_line(dict(amended, **changes)))
        p.blocked("adoption", *APPROVE_SCAN)
    p.context.write_text(original + prerequisite_line(amended))
    p.approve_scan(manual_gap=True)
    future = p.folder.parent / "02-filter/02-CONTEXT.md"
    future.parent.mkdir()
    p.selector = ("--phase", "02")
    future.write_text(prerequisite_line(plan))
    prerequisite_check(p, 1, "legacy")
    future.write_text(prerequisite_line({k: v for k, v in plan.items() if k != "adoption"}))
    prerequisite_check(p, 0)
    future.unlink()
    future.parent.rmdir()
    p.blocked(r"\Adedup: missing wave admitted evidence\Z", *START_FILTER)
    p.run(*p.candidate(), "--run-pytest")
    p.run(*p.candidate("2"))
    prerequisite_filter_outputs(p, "python -m pytest -q --phase 01 " + ROADMAP_NODE)


def test_gnd_first_selection_review_missing_milestone_declaration(mvp):
    selection_setting(mvp, "native")
    mvp.declare()
    mvp.approve()
    mvp.unit("check", error="BAD_PREREQUISITE", message="expected dvt-prerequisites with native adoption")


def test_gnd_first_selection_review_legacy_milestone(mvp):
    p = mvp
    (p.root / ".devtools/gnd-adoption.json").unlink()
    p.declare()
    p.approve()
    p.transition("start")
    p.transition("pause")
    selection_setting(p, "incremental")
    p.transition("resume")
    p.plan.write_text(p.plan.read_text().replace("CSV export deferred", "CSV export deferred until review"))
    p.amend()
    p.unit("setup")


def test_gnd_first_selection_review_legacy_catalog(roadmap_scan):
    p = roadmap_scan
    p.prepare_scan()
    p.approve_scan()
    selection_setting(p, "native")
    p.run("check", "--plans", "01")
    p.run("wave-start", "01", "1")
    p.run("advance", "--to", "gaps_found")
    commit(p.root)
    p.approve_scan(manual_gap=True)
    p.run("check", "--plans", "01")


def test_gnd_first_selection_review_pre_catalog_approval(project):
    (project / ".devtools/gnd-adoption.json").unlink()
    first = planned(project)
    first.with_name("01-02-PLAN.md").write_text(plan_text("02", 2, "[01-01]"))
    state(project, phase_status="plan_approved")
    planning = project / ".planning"
    roadmap = planning / "ROADMAP.md"
    roadmap.write_text(roadmap.read_text().replace("**Status:** not_started", "**Status:** plan_approved", 1))
    (planning / "DECISIONS.md").write_text("| DEC-001 | Owner accepted the legacy artifact waiver |\n")
    commit(project)
    approval = git_in(project, "rev-parse", "HEAD")
    (project / ".devtools/gnd-adoption.json").write_text(json.dumps(dict(version=1, mode="incremental")))
    commit(project)

    def run(*args):
        code, reply = phase(project, *args)
        assert code == 0, reply
        return reply["data"]

    run("check", "--plans", "01")
    run("dedup-init", "01", "--approved-rev", approval)
    commit(project)
    assert run("wave-start", "01", "1")["legacy"]
    run("advance", "--to", "gaps_found")
    commit(project)
    run("check", "--plans", "01")
    # Use the historical writer only for reapproval. Both wave starts use the current tool.
    with pre_mvp_writer(project / ".claude/skills/process-phase"):
        assert run(*APPROVE_SCAN, "--override", "DEC-001")["to"] == "plan_approved"
    commit(project)
    run("check", "--plans", "01")
    assert run("wave-start", "01", "1")["legacy"]


def test_gnd_first_selection_review_no_approval_for_this_phase(project):
    plan = planned(project)
    plan.with_name("01-02-PLAN.md").write_text(plan_text("02", 2, "[01-01]"))
    state(project, current_phase='"02"', phase_status="plan_approved")
    commit(project)
    (project / ".devtools/gnd-adoption.json").write_text(json.dumps(dict(version=1, mode="native")))
    commit(project)
    state(project, current_phase='"01"')
    for committed in (False, True):
        if committed:
            commit(project)
        code, reply = phase(project, "check", "--plans", "01")
        assert code == 1 and any("native adoption" in msg for msg in messages(reply)), reply
        code, reply = phase(project, "advance", "--to", "implemented")
        assert code == 1 and any("native adoption" in msg for msg in reply["data"]["hard"]), reply
    plan.parent.rename(project / "saved-phase")
    code, reply = phase(project, "advance", "--to", "implemented")
    assert code == 1 and any("native adoption" in msg for msg in reply["data"]["hard"]), reply


def test_gnd_first_selection_review_roadmap_approval_and_gaps(roadmap_scan):
    p = roadmap_scan
    plan = selection_scan(p, "codex", "native")
    original = p.context.read_text()
    p.context.write_text(original + prerequisite_line(plan))
    setting = p.root / ".devtools/gnd-adoption.json"
    committed = setting.read_text()
    setting.write_text(committed + "\n")
    p.blocked("commit or restore", *APPROVE_SCAN)
    setting.write_text(committed)
    p.approve_scan()
    selection_setting(p, "legacy")
    p.run("advance", "--to", "gaps_found")
    p.context.write_text(original + prerequisite_line({k: v for k, v in plan.items() if k != "adoption"}))
    p.blocked("native adoption", *APPROVE_SCAN)
    issues = p.run("check", "--plans", "01", error="CHECK_FAILED")["issues"]
    assert any("native adoption" in row["message"] for row in issues)

    state_file = p.planning / "STATE.md"
    state_file.write_text(re.sub(r"(?m)^dedup_plan_sets:.*$", "dedup_plan_sets: {}", state_file.read_text()))
    shutil.rmtree(p.evidence / "dedup/plan-sets")
    p.context.write_text(original)
    commit(p.root)
    p.blocked("restore the approved plan-set binding", *APPROVE_SCAN)


def test_gnd_first_selection_review_settings_loop(roadmap_scan):
    p = roadmap_scan
    plan = prerequisite_scan(p, "codex")
    p.context.write_text(p.context.read_text() + prerequisite_line(dict(plan, edges=[])))
    setting = p.root / ".devtools/gnd-adoption.json"
    setting.unlink()
    setting.symlink_to(setting.name)
    p.run("adoption", error="BAD_ADOPTION", message=setting.name)
    p.run("check", "--prerequisites", *p.selector, error="BAD_PREREQUISITE", message=setting.name)


PREREQUISITE_CASES = ["T1-edges", "T1-renamed", "T2-evidence", "T2-selection", "T3-dependency"]


@pytest.mark.parametrize("case", PREREQUISITE_CASES)
def test_gnd_first_core_planning_milestone(mvp, case):
    prerequisite_planning(mvp, mvp.harness, case)


@pytest.mark.parametrize("case", PREREQUISITE_CASES)
@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_gnd_first_core_planning_roadmap(roadmap_scan, harness, case):
    prerequisite_planning(roadmap_scan, harness, case)


def prerequisite_filter_outputs(p, locked):
    command = f"python {p.scanner.relative_to(p.root)} sample"
    p.observe(command, output="a.txt\nb.csv\n")
    p.observe(command + " --suffix .txt", output="a.txt\n")
    p.observe(locked)
    scanner = p.scanner.read_text()
    assert FILTER in scanner
    p.scanner.write_text(scanner.replace(FILTER, "names = [n for n in names if n.endswith('.txt')]\n"))
    assert "b.csv" in p.observe(locked, code=1)


def test_gnd_first_core_T4_milestone(mvp):
    p = mvp
    p.scanner = p.root / "src/scan.py"
    p.scanner.parent.mkdir()
    p.scanner.write_text(SCAN + "print('pending')\n")
    p.index_scanner("milestone")
    plan = prerequisite_scan(p, p.harness)
    selected = prerequisite_line(dict(plan, edges=plan["edges"][:1]))
    p.declare(extra=selected)
    base = git_in(p.root, "rev-parse", "HEAD")
    p.approve(legacy=True)
    p.historical_start(p.notes)
    p.scanner.write_text(SCAN + "print(names[0])\n")
    p.observe("python src/scan.py sample", output="a.txt\n")
    failed = p.prove(legacy=True, code=1)
    assert "b.csv" in failed.read_text()
    p.refuse("complete", "latest exit 0|successful LIST")
    p.approve("phase-2", "FILTER", BOTH)
    p.refuse("check", "LIST|core|phase-1", "phase-2")

    git_in(p.root, "reset", "--hard", base)
    p.approve()
    p.transition("start")
    p.scanner.write_text(SCAN + PRINT_NAMES)
    p.index_scanner("milestone")
    first = p.prove()
    assert p.unit("complete")["record_sha256"] == progress_digest(first)
    p.approve("phase-2", "FILTER", BOTH, first)
    token = p.unit("check", phase="phase-2")["token"]
    proof = p.root / plan["edges"][0]["proof"]["path"]
    saved = proof.read_bytes()
    proof.write_bytes(saved + b"\n")
    p.unit("start", phase="phase-2", expect=token, error="BAD_PREREQUISITE",
           message="changed premise asset evidence/reader.json")
    proof.write_bytes(saved)
    original = p.plan.read_text()
    p.plan.write_text(original.replace(selected, ""))
    p.unit("start", phase="phase-2", expect=token, error="UNCOMMITTED", message="reader-plan.md")
    p.plan.write_text(original)
    p.transition("start", "phase-2")
    assert p.tests.read_text() == LIST_TEST.replace("scan.py", "src/scan.py")
    p.tests.write_text((LIST_TEST + FILTER_TEST).replace("scan.py", "src/scan.py"))
    p.scanner.write_text(SCAN + FILTER + PRINT_NAMES)
    p.observe(BOTH)
    prerequisite_filter_outputs(p, LIST)
    p.plan.write_text(p.plan.read_text().replace(selected, ""))
    p.amend()
    p.unit("start", phase="phase-2", expect=token, error="BAD_PREREQUISITE",
           message="restore the approved prerequisite selection")


@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_gnd_first_core_T4_roadmap(roadmap_scan, harness):
    p = roadmap_scan
    plan = prerequisite_scan(p, harness)
    selected = prerequisite_line(dict(plan, edges=plan["edges"][:1]))
    original = p.context.read_text()
    p.context.write_text(original + selected)
    p.approve_scan()
    partial = p.candidate(broken=True)
    p.blocked("pytest exited 1|test_lists_files|failed", *partial, "--run-pytest")
    p.blocked("missing wave accepted|prototype", *START_FILTER)
    complete = p.candidate(retry=True)
    p.run(*complete, "--run-pytest")
    proof = p.root / plan["edges"][0]["proof"]["path"]
    for path, changed, reason in ((proof, proof.read_text() + "\n", "changed premise asset evidence/reader.json"),
                                  (p.context, original, "approved prerequisite selection changed")):
        saved = path.read_bytes()
        path.write_text(changed)
        p.run(*START_FILTER, error="WAVE_BLOCKED", message=reason)
        path.write_bytes(saved)
    p.run(*p.candidate("2"))
    p.run("check", "--testlock", "01")
    p.observe("python -m pytest -q --phase 01")
    prerequisite_filter_outputs(p, "python -m pytest -q --phase 01 " + ROADMAP_NODE)


def prerequisite_constraint_line(p, plan):
    reader = plan["edges"][0]
    proof = p.root / reader["proof"]["path"]
    ruling = p.root / "evidence/constraint.md"
    # Both versions approve this edge. Only one has the referenced digest.
    ruling.write_bytes(ruling.read_bytes() + b"\n")
    scope = {key: plan[key] for key in ("outcome", "input", "command")}
    proof.write_text(json.dumps(dict(scope, requires=reader["requires"], kind="constraint",
                                     ruling=dict(path="evidence/constraint.md", sha256=progress_digest(ruling)))))
    ref = dict(reader["proof"], sha256=progress_digest(proof))
    return prerequisite_line(dict(plan, edges=[dict(reader, proof=ref)]))


def test_gnd_first_core_review_milestone_constraint(mvp):
    p = mvp
    plan = prerequisite_scan(p, p.harness)
    p.declare()
    base = git_in(p.root, "rev-parse", "HEAD")
    git_in(p.root, "switch", "-qc", "owner-ruling")
    selected = prerequisite_constraint_line(p, plan)
    commit(p.root)
    git_in(p.root, "switch", "-q", "topic/work")
    git_in(p.root, "merge", "--no-ff", "--no-commit", "owner-ruling")
    p.plan.write_text(p.plan.read_text() + selected)
    p.amend()  # The merge introduces the plan ruling. Its second parent has the exact constraint.
    p.unit("setup")
    git_in(p.root, "switch", "-qc", "landing", base)
    git_in(p.root, "merge", "--no-ff", "-qm", "Land approval", "topic/work")
    p.unit("setup")  # The same approval remains valid after another merge.

    git_in(p.root, "reset", "--soft", base)
    commit(p.root)  # Now the matching constraint and plan ruling have the same introduction.
    git_in(p.root, "commit", "--allow-empty", "-qm", "Later snapshot")
    prerequisite_check(p, 0)
    p.unit("setup", error="BAD_PREREQUISITE", message="scoped owner ruling")


def test_gnd_first_core_review_roadmap_constraint(roadmap_scan):
    p = roadmap_scan
    plan = prerequisite_scan(p, "codex")
    base = git_in(p.root, "rev-parse", "HEAD")
    selected = prerequisite_constraint_line(p, plan)
    commit(p.root)
    p.context.write_text(p.context.read_text() + selected)
    p.approve_scan()
    p.run("wave-adopt", "01", "--propose")
    ruling = p.root / "evidence/constraint.md"
    ruling.write_bytes(ruling.read_bytes() + b"\n")
    commit(p.root)
    stale = git_in(p.root, "rev-parse", "HEAD")
    git_in(p.root, "reset", "--hard", "HEAD^")
    p.run("wave-accept", "01", "1", "--candidate", stale, error="WAVE_BLOCKED",
          message="changed premise asset evidence/constraint.md")
    git_in(p.root, "reset", "--soft", base)
    commit(p.root)
    git_in(p.root, "commit", "--allow-empty", "-qm", "Later snapshot")
    p.run("wave-start", "01", "1", error="WAVE_BLOCKED", message="scoped owner ruling")


@pytest.mark.parametrize("line,reason", [
    ('dvt-prerequisites {"version":1,"version":1}', "duplicate planning field"),
    ("dvt-prerequisites: {}", "expected dvt-prerequisites"),
    ("dvt-prerequisites is optional for this plan.", None),
])
def test_gnd_first_core_review_committed_declaration(mvp, line, reason):
    p = mvp
    p.declare(extra=line + "\n")
    expected = dict(error="BAD_PREREQUISITE", message=reason) if reason else {}
    p.unit("setup", **expected)
    p.plan.write_text(p.plan.read_text().replace(line + "\n", ""))
    p.amend()
    p.unit("setup", **expected)


def test_gnd_first_core_review_gap_amendment(roadmap_scan):
    p = roadmap_scan
    plan = prerequisite_scan(p, "codex")
    original = p.context.read_text()
    selected = prerequisite_line(dict(plan, edges=plan["edges"][:1]))
    amended = prerequisite_line(dict(plan, edges=[]))
    p.context.write_text(original + selected)
    p.approve_scan()
    p.context.write_text(original + amended)
    p.run("wave-start", "01", "1", error="WAVE_BLOCKED", message="approved prerequisite selection changed")
    p.run("advance", "--to", "gaps_found")
    check = ("check", "--plans", "01")
    p.run(*check)
    state = p.planning / "STATE.md"
    saved = state.read_text()
    state.write_text(re.sub(r"(?m)^current_phase:.*$", 'current_phase: "02"', saved))
    issues = p.run(*check, error="CHECK_FAILED")["issues"]
    assert any("approved prerequisite selection changed" in row["message"] for row in issues)
    state.write_text(saved)
    p.context.write_text(original)
    issues = p.run(*check, error="CHECK_FAILED")["issues"]
    assert any("expected one unfenced dvt-prerequisites" in row["message"] for row in issues)
    p.blocked("expected one unfenced dvt-prerequisites", *APPROVE_SCAN)
    p.context.write_text(original + amended)
    p.approve_scan(manual_gap=True)
    p.run(*check)
    p.context.write_text(original + selected)
    p.run("wave-start", "01", "1", error="WAVE_BLOCKED", message="approved prerequisite selection changed")


def test_gnd_first_core_review_root_alias(roadmap_scan):
    p = roadmap_scan
    plan = prerequisite_scan(p, "codex")
    alias = p.root.parent / "workspace-alias"
    alias.symlink_to(p.root.parent, target_is_directory=True)
    args = ("--root", str(alias / p.root.name))
    p.run("check", "--plans", "01", *args)
    line = prerequisite_line(dict(plan, edges=[]))
    p.context.write_text(p.context.read_text() + line)
    milestone = p.planning / "milestones/reader/notes/reader-plan.md"
    milestone.parent.mkdir(parents=True)
    milestone.write_text(line)
    check = ("check", "--prerequisites")
    expected = p.run(*check, "--phase", "01")
    for selector in (("--phase", "01"), ("--milestone", "reader")):
        assert p.run(*check, *selector, *args) == expected


def test_gnd_first_core_review_two_failures():
    import runpy
    rules = [{"id": name} for name in ("outcome_inventory_complete", "prerequisite_supported")]
    binding = {"$outcome": "listing"}
    inventory = verdict(rules[0]["id"], "fail", binding)
    edge = verdict(rules[1]["id"], "fail")
    del edge["offending_facts"]
    findings = runpy.run_path(str(ROOT / "skills/components/scripts/rules_check.py"))["findings"]
    broken, unclear = findings({"verdicts": [inventory, edge]}, rules)
    assert not unclear
    assert [(rule["id"], row) for _, rule, row, _ in broken] == [
        ("outcome_inventory_complete", binding), ("prerequisite_supported", None)]


PREMISE_ERROR = "premise|observation|hidden|listing[.]txt"
HIDDEN = dict(kind="assumption", statement="The existing scanner omits hidden files.")


def gate_premise_scan(p, *, revision=False):
    """Measure once. Any later launch by a reader recreates the marker."""
    shutil.copytree(p.root / "sample", p.root / "frozen")
    (p.root / "frozen/.hidden").touch()
    source = p.root / "tests/baseline.py"
    source.write_text(ROADMAP_SCAN + PRINT_NAMES + "Path('probe-ran').touch()\n")
    commit(p.root)
    asset = (dict(revision=git_in(p.root, "rev-parse", "HEAD")) if revision else
             dict(path=source.relative_to(p.root).as_posix(), sha256=progress_digest(source)))
    command, expected = "python tests/baseline.py frozen", "a.txt\nb.csv\n"
    output = p.observe(command, output=expected)
    (p.root / "probe-ran").unlink()
    artifact = p.root / "listing.txt"
    artifact.write_text(output + "\n")
    commit(p.root)
    common = dict(statement=HIDDEN["statement"], command=command, input=asset)
    claim = dict(common, kind="measured", observation="visible", expected=expected)
    observed = dict(common, claim="hidden", actual=artifact.read_text(), authorized=True,
                    artifact=dict(path=artifact.name, sha256=progress_digest(artifact)))
    return claim, observed


def gate_premise_notes(claim, observed=None, *, depends=("hidden",)):
    # Exact strings, including the final LF. Only "hidden" supports this decision.
    claims = dict(hidden=claim, csv=dict(kind="assumption", statement="CSV may need quoting."))
    decision = ("Reuse the existing scanner.\n" if depends else "Filter dot names ourselves.\n")
    premises = "dvt-premises " + json.dumps(dict(claims=claims, depends=depends)) + "\n"
    proof = "" if observed is None else "dvt-observations " + json.dumps(dict(visible=observed)) + "\n"
    return decision + premises, proof


def gate_premise_misses(claim, observed):
    yield gate_premise_notes(HIDDEN)
    yield gate_premise_notes(claim)
    for change in (dict(claim="csv"), dict(statement="The scanner includes dot files."),
                   dict(command="python tests/baseline.py sample"), dict(actual="a.txt\n"),
                   dict(input=dict(path="tests/baseline.py", sha256="0" * 64)), dict(authorized=False),
                   dict(artifact=dict(observed["artifact"], path="missing.txt"))):
        yield gate_premise_notes(claim, dict(observed, **change))
    yield gate_premise_notes(claim, {k: v for k, v in observed.items() if k != "authorized"})
    # Matching declarations alone cannot make a nonexistent revision or stale input real.
    for asset in (dict(revision="0" * 40), dict(path="tests/baseline.py", sha256="0" * 64)):
        yield gate_premise_notes(dict(claim, input=asset), dict(observed, input=asset))


def gate_premise_approval(p, *, revision=False):
    p.declare()
    p.sample()
    pair = gate_premise_scan(p, revision=revision)
    p.approve(delegated=p.harness == "claude")
    spec = p.notes / "phase-1-spec.md"
    approval = p.notes / "phase-1-approval.json"
    original = spec.read_text()

    def bind(notes, *, amend=False):
        # Reissue the ruling on the exact test bytes. A stale receipt would mask the defect.
        spec.write_text(original + "".join(notes))
        receipt = dict(json.loads(approval.read_bytes()), spec_sha256=progress_digest(spec))
        if amend:
            receipt["previous"] = progress_digest(approval)
        p.decide(p.notes, receipt)
        approval.write_text(json.dumps(receipt))
        if amend:
            commit(p.root)
        else:
            git_in(p.root, "commit", "-qa", "--amend", "--no-edit")

    return pair, bind


def test_gate_premise_milestone(mvp):
    p = mvp
    pair, bind = gate_premise_approval(p, revision=p.harness == "claude")
    for notes in (gate_premise_notes(HIDDEN, depends=[]), gate_premise_notes(*pair)):
        bind(notes)
        assert p.unit("check")["status"] == "ready"
        assert not (p.root / "probe-ran").exists()
    for notes in gate_premise_misses(*pair):
        bind(notes)
        p.refuse("check", PREMISE_ERROR, entry="process-roadmap-phase")
    bind(gate_premise_notes(*pair))
    p.transition("start")
    assert not (p.root / "probe-ran").exists()


def test_gate_premise_milestone_replay(mvp):
    p = mvp
    pair, bind = gate_premise_approval(p)
    bind(gate_premise_notes(*pair))
    token = p.unit("check")["token"]
    listing = p.root / "listing.txt"
    original = listing.read_bytes()
    listing.write_text("a.txt\n")
    p.refuse("start", PREMISE_ERROR, expect=token)
    # Today's independent design no longer needs this file. Replay the old approval
    # against the committed observation at its own revision.
    bind(gate_premise_notes(HIDDEN, depends=[]), amend=True)
    assert p.unit("status")["status"] == "ready"
    # The converse matters too. Restoring the result today cannot repair a bad ruling.
    bind(gate_premise_notes(*pair), amend=True)
    listing.write_bytes(original)
    commit(p.root)
    p.refuse("status", PREMISE_ERROR)


def gate_premise_roadmap(p, *, revision=False):
    p.lock_scan()
    p.lock.unlink()
    pair = gate_premise_scan(p, revision=revision)
    context = p.context.read_text()
    proof = p.evidence / "prove.md"
    before, after = proof.read_text().split("## 5. Smallest")
    table = (before.rstrip() + "\n| visible | Hidden files | frozen (good) | a.txt, b.csv | a.txt, b.csv | listing.txt |"
             "\n\n## 5. Smallest" + after)

    def write(notes):
        decision, observation = notes
        p.context.write_text(context + "\n" + decision)
        proof.write_text(table + "\n" + observation)

    return pair, write


PREMISE_LOCK = ("testlock", "--phase", "01", "--write", "--fixture", "sample")


@pytest.fixture(params=["dvtp"])
def gate_premise_project(tmp_path, request):
    import runpy
    skill = ROOT / "plugins" / request.param / "skills/process-phase"
    script = skill / "scripts/phase_tool.py"
    root = tmp_path / "project"
    folder = root / ".planning/phases/01-scan"
    proof = folder / "01-EVIDENCE/prove.md"
    proof.parent.mkdir(parents=True)
    context = folder / "01-CONTEXT.md"
    shutil.copyfile(skill / "templates/CONTEXT.md", context)
    proof.write_text("dvt-observations {draft\n")
    return runpy.run_path(str(script)), root, context, proof


def test_gate_premise_r1_regression_partial_sync(gate_premise_project, tmp_path):
    import runpy
    installed, root, context, _ = gate_premise_project
    reader = runpy.run_path(str(shutil.copy(installed["__file__"], tmp_path)))
    pl = reader["Planning"](root)
    read = reader["roadmap_premises"]
    template = context.read_text()
    assert read(pl, "01") is None
    context.write_text(template + '\nSee `dvt-premises` [above](#claims).\ndvt-premises "hidden" names a claim.\n')
    assert read(pl, "01") is None
    with pytest.raises(ValueError, match="locked premise"):
        read(pl, "01", {"premises_sha256": "a" * 64})
    for attempt in ("dvt-premises", "- dvt-premises null", "~~dvt-premises~~ {", gate_premise_notes(HIDDEN)[0]):
        context.write_text(template + "\n" + attempt)
        with pytest.raises(reader["ToolError"], match="milestone_state.py") as error:
            read(pl, "01")
        assert error.value.code == "MISSING_HELPER"


@pytest.mark.parametrize("decision", ["", gate_premise_notes(HIDDEN, depends=[])[0]], ids=["template", "independent"])
def test_gate_premise_r1_regression_draft(gate_premise_project, decision):
    reader, root, context, _ = gate_premise_project
    pl = reader["Planning"](root)
    context.write_text(context.read_text() + "\n" + decision)
    assert reader["roadmap_premises"](pl, "01") is None
    for attempt in ('prose dvt-premises {"claims":', "dvt-premises []", "- dvt-premises null"):
        context.write_text(attempt)
        with pytest.raises(ValueError, match="dvt-premises"):
            reader["roadmap_premises"](pl, "01")


def test_gate_premise_r1_regression_root(gate_premise_project, tmp_path, monkeypatch):
    reader, root, context, proof = gate_premise_project
    listing = root / "listing.txt"
    listing.write_text("a.txt\n")
    asset = dict(path=listing.name, sha256=progress_digest(listing))
    common = dict(statement="The list contains a.txt.", input=asset, command="cat listing.txt")
    claim = dict(common, kind="measured", observation="visible", expected=listing.read_text())
    observed = dict(common, claim="hidden", authorized=True, actual=listing.read_text(), artifact=asset)
    decision, evidence = gate_premise_notes(claim, observed)
    context.write_text(decision)
    proof.write_text(evidence)
    read, planning = reader["roadmap_premises"], reader["Planning"]
    binding = read(planning(root.resolve()), "01")
    assert binding
    parent = tmp_path / "alias"
    parent.symlink_to(tmp_path, target_is_directory=True)
    monkeypatch.chdir(root)
    for path in (parent / root.name, Path(".")):
        assert read(planning(path), "01", {"premises_sha256": binding}) == binding
    proof.write_text(gate_premise_notes(claim, dict(observed, authorized=False))[1])
    with pytest.raises(ValueError, match="authorized observation"):
        read(planning(parent / root.name), "01")


def guard_premise_redirect(path, tmp_path, monkeypatch):
    target = path.rename(tmp_path / path.name)
    path.symlink_to(target, target_is_directory=target.is_dir())
    original = Path.open

    def guarded_open(self, *args, **kwargs):
        assert not self.resolve().is_relative_to(target), "read a redirected note"
        return original(self, *args, **kwargs)

    monkeypatch.setattr(Path, "open", guarded_open)


@pytest.mark.parametrize("redirect", ["context", "evidence"])
def test_gate_premise_r1_regression_redirect(gate_premise_project, tmp_path, monkeypatch, redirect):
    reader, root, context, proof = gate_premise_project
    pl = reader["Planning"](root)
    context.write_text(context.read_text() + "\n" + gate_premise_notes(HIDDEN)[0])
    guard_premise_redirect(context if redirect == "context" else proof.parent, tmp_path, monkeypatch)
    with pytest.raises(ValueError, match="unsafe premise notes"):
        reader["roadmap_premises"](pl, "01")
    assert any("unsafe premise notes" in i["message"] for i in reader["check_prove"](pl, "01"))
    assert any("unsafe premise notes" in p for p in reader["gate_problems"](pl, "01", "tests_approved"))


@pytest.mark.parametrize("target", ["context_approved", "plan_approved", "implemented", "verified", "gaps_found"])
def test_gate_premise_r2_regression_redirect(gate_premise_project, tmp_path, monkeypatch, target):
    reader, root, context, _ = gate_premise_project
    context.write_text("# Scan\n")  # No evidence gate or premise declaration.
    guard_premise_redirect(context, tmp_path, monkeypatch)
    assert reader["gate_problems"](reader["Planning"](root), "01", target) == ["premise: unsafe premise notes"]


def test_gate_premise_roadmap_revision(roadmap_scan):
    """A materialized candidate has project bytes but no Git directory of its own."""
    p = roadmap_scan
    pair, write = gate_premise_roadmap(p, revision=True)
    write(gate_premise_notes(*pair))
    p.run(*PREMISE_LOCK)
    p.plan_scan()
    p.approve_scan()
    attempt = p.candidate()
    result = p.run(*attempt, "--run-pytest")
    assert p.run(*attempt) == result


def test_gate_premise_roadmap_binding(roadmap_scan):
    """Agreement on paper cannot replace the recorded bytes, including the last LF."""
    p = roadmap_scan
    (claim, observed), write = gate_premise_roadmap(p)
    for value in ("a.txt\nb.csv", "", " "):
        write(gate_premise_notes(dict(claim, expected=value), dict(observed, actual=value)))
        p.blocked(PREMISE_ERROR, *PREMISE_LOCK)
    for field in ("command", "statement"):
        write(gate_premise_notes(dict(claim, **{field: " "}), dict(observed, **{field: " "})))
        p.blocked(PREMISE_ERROR, *PREMISE_LOCK)
    for ids in (("hidden", "hidden"), ("",), ("unknown",)):
        write(gate_premise_notes(claim, observed, depends=ids))
        p.blocked(PREMISE_ERROR, *PREMISE_LOCK)
    (p.root / "link").symlink_to("listing.txt")
    for path in ("frozen/../listing.txt", "link", str(p.root / "listing.txt")):
        write(gate_premise_notes(claim, dict(observed, artifact=dict(observed["artifact"], path=path))))
        p.blocked(PREMISE_ERROR, *PREMISE_LOCK)
    write(gate_premise_notes(claim, dict(observed, authorized=1)))
    p.blocked(PREMISE_ERROR, *PREMISE_LOCK)
    write(gate_premise_notes(claim, observed))
    p.run(*PREMISE_LOCK)
    (p.root / "listing.txt").write_text("a.txt\n")
    p.blocked(PREMISE_ERROR, "advance", "--to", "tests_approved", "--override", "DEC-099")
    assert not (p.root / "probe-ran").exists()


def test_gate_premise_roadmap_lock(roadmap_scan):
    p = roadmap_scan
    pair, write = gate_premise_roadmap(p)
    write(gate_premise_notes(HIDDEN, depends=[]))
    p.run(*PREMISE_LOCK)
    p.run("check", "--testlock", "01")
    p.lock.unlink()
    for notes in gate_premise_misses(*pair):
        write(notes)
        p.blocked(PREMISE_ERROR, *PREMISE_LOCK)
    valid = gate_premise_notes(*pair)
    decision, observation = valid
    for bad in ((decision + decision, observation), (decision, observation + observation),
                (decision.replace('"hidden":', '"hidden": {}, "hidden":'), observation),
                (decision, observation.replace('"visible":', '"visible": {}, "visible":'))):
        write(bad)
        p.blocked(PREMISE_ERROR, *PREMISE_LOCK)
    write(valid)
    p.run("check", "--prove", "01")
    p.run(*PREMISE_LOCK, entry="process-roadmap-phase")
    p.run("advance", "--to", "tests_approved")
    assert not (p.root / "probe-ran").exists()


def test_gate_premise_roadmap_replay(roadmap_scan):
    p = roadmap_scan
    (claim, observed), write = gate_premise_roadmap(p)
    valid = gate_premise_notes(claim, observed)
    write(valid)
    p.run(*PREMISE_LOCK)
    advance = ("advance", "--to", "tests_approved")
    relock = (*PREMISE_LOCK, "--relock", "--dec", "DEC-100")
    with p.register.open("a") as decisions:
        decisions.write("| DEC-100 | 2026-01-02 | Re-lock phase 01. | Tests | Owner |\n")
    write(gate_premise_notes(claim, dict(observed, actual="a.txt\n")))
    for flag in ("--prove", "--testlock"):
        issues = p.run("check", flag, "01", error="CHECK_FAILED")["issues"]
        assert any(re.search(PREMISE_ERROR, row["message"], re.I) for row in issues), issues
    p.blocked(PREMISE_ERROR, *relock)
    p.blocked(PREMISE_ERROR, *advance)
    # Even a separately valid replacement must not silently change the frozen decision.
    shutil.copyfile(p.root / "listing.txt", p.root / "other.txt")
    other = dict(observed, artifact=dict(observed["artifact"], path="other.txt"))
    for changed in (gate_premise_notes(claim, other), gate_premise_notes(HIDDEN, depends=[]), ("", "")):
        write(changed)
        p.blocked(PREMISE_ERROR, *advance, "--override", "DEC-100", entry="process-roadmap-phase")
        p.blocked(PREMISE_ERROR, *relock)
        issues = p.run("check", "--prove", "01", error="CHECK_FAILED")["issues"]
        assert any(re.search(PREMISE_ERROR, row["message"], re.I) for row in issues), issues
    write(valid)
    with (p.evidence / "prove.md").open("a") as proof:
        proof.write("\nA separate note about future CSV export.\n")
    p.run("check", "--testlock", "01")
    p.run(*relock)
    assert p.run(*advance)["to"] == "tests_approved"
    assert not (p.root / "probe-ran").exists()


def test_plan_triage_roadmap(roadmap_scan):
    from test_review_tool import fixture_round, plan_selection

    p = roadmap_scan
    p.prepare_scan(manual=False)
    p.first.write_text(p.first.read_text() + "\n" + plan_selection("codex", decision="owner selected", rounds=[1]))
    commit(p.root)
    reason = "plan review|plan-r1"
    p.blocked(reason, *APPROVE_SCAN, "--override", "DEC-099", entry="process-roadmap-phase")
    out = p.evidence / "reviews/plan-r1"
    fixture_round(p, out, files=[p.first, p.second], subject="plan")
    commit(p.root)
    original = p.second.read_bytes()
    p.second.write_bytes(original + b"\nUse another suffix.\n")
    p.blocked(reason, *APPROVE_SCAN)
    p.second.write_bytes(original)
    p.approve_scan(entry="process-roadmap-phase")
    p.run("advance", "--to", "gaps_found")
    (out / "review.md").unlink()
    p.blocked(reason, *APPROVE_SCAN)


def test_plan_triage_roadmap_optional(roadmap_scan):
    p = roadmap_scan
    p.prepare_scan()
    p.approve_scan()
    assert not (p.evidence / "reviews").exists()


def test_plan_triage_r1_regression_roadmap_ruling(roadmap_scan):
    from test_review_tool import DEFECT, fixture_answer, fixture_round, plan_ledger, plan_row, plan_selection

    p = roadmap_scan
    p.prepare_scan(manual=False)
    plans = [p.first, p.second]

    def digest():
        files = {plan.name: progress_digest(plan) for plan in plans}
        return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()

    p.first.write_text(p.first.read_text() + "\n" + plan_selection("codex", decision="owner selected", rounds=[1]))
    commit(p.root)
    reviewed = digest()
    out = p.evidence / "reviews/plan-r1"
    fixture_round(p, out, files=plans, subject="plan")
    row = plan_row("claude", Class="blocking", Action="add", Obligation="REQ-CORE-001", Disposition="open")
    fixture_answer(out, DEFECT, plan_ledger(row))
    commit(p.root)
    p.second.write_text(p.second.read_text() + "\nMatch suffixes exactly.\n")
    commit(p.root)
    row.update(Disposition="fixed", Notes="test_filters_files", **{"Repaired at": git_in(p.root, "rev-parse", "HEAD")})
    (out / "FINDINGS.md").write_text(plan_ledger(row))
    commit(p.root)
    ruling = p.evidence / "plan-ruling.md"
    delta = dict(reviewed=reviewed, ruled=digest(), reason="F1 clarifies matching")
    data = "dvt-plan-delta " + json.dumps(delta) + "\n"
    p.blocked("dvt-plan-delta", *APPROVE_SCAN)
    ruling.write_text(data)
    p.blocked("plan review|plan-ruling", *APPROVE_SCAN)
    target = ruling.rename(p.evidence / "other.md")
    ruling.symlink_to(target.name)
    commit(p.root)
    p.blocked("plan review|plan-ruling", *APPROVE_SCAN)
    ruling.unlink()
    target.rename(ruling)
    commit(p.root)
    p.approve_scan(entry="process-roadmap-phase")
    p.run("advance", "--to", "gaps_found")
    ruling.write_text(data + "\n")
    p.blocked("plan review|plan-ruling", *APPROVE_SCAN)
    git_in(p.root, "add", "--", str(ruling))
    ruling.write_text(data)
    p.blocked("plan review|plan-ruling", *APPROVE_SCAN)
    git_in(p.root, "add", "--", str(ruling))
    assert p.run(*APPROVE_SCAN)["to"] == "plan_approved"


@pytest.mark.parametrize("side", ["dvtm"])
def test_mvp_roadmap_traceability_cells(side):
    import runpy
    reader = runpy.run_path(str(ROOT / "plugins" / side / "skills/process-phase/scripts/phase_tool.py"))
    directory = "tests/acceptance/p01_scan/"
    scan = "test_scan.py::test_lists_files"
    hidden = "test_scan.py::test_skips_hidden"

    def contracts(cell, filename="test_scan.py"):
        text = TESTS.replace(f"`{scan}`", cell)
        folder, rows = reader["traceability"](text, strict=True)
        return reader["locked_contracts"](folder, rows, {directory + filename, directory + "test_scan.py"})

    # A comma in a locked filename or a parameter is data. Only separate quoted IDs add cases.
    filename = "test scan, v2[old].py"
    first = filename + "::TestScan::test_names[a, [b, c]]"
    for separator in (", ", "; ", " ", "<br />"):
        assert contracts(f"`{first}`{separator}`{scan}[a, b]`", filename) == [
            directory + first, ROADMAP_NODE + "[a, b]", directory + hidden]
    for prefix in ("broken, ", "other.py, "):
        with pytest.raises(ValueError, match="locked contract files"):
            contracts(f"`{prefix}{scan}`")
    for invalid in (f"`{scan}[a], broken[b]`", f"`{scan}[a], {hidden}[b]`", f"`{scan}[a][b]`",
                    f"`{scan}[a[b]`", f"`{scan}[a]]`", f"`{scan}[a]``{hidden}[b]`", f"`{scan}[a]`,"):
        with pytest.raises(ValueError, match="Traceability needs a readable"):
            contracts(invalid)


@pytest.mark.parametrize("direct", [False, True])
def test_mvp_roadmap_freeze_traceability(roadmap_scan, direct):
    p = roadmap_scan
    p.lock_scan(single=True)
    command = ("advance", "--to", "tests_approved", "--override", "DEC-099")
    if direct:
        # Direct initialization resumes at tests_approved before the contract exists.
        state = p.planning / "STATE.md"
        state.write_text(state.read_text().replace("phase_status: context_approved", "phase_status: tests_approved"))
        command = ("dedup-init", "01")
    marker = p.folder / "01-DEDUP-CONTRACT.json"
    trace = p.trace.read_text()
    hidden = "`test_scan.py::test_skips_hidden`"
    for invalid in (
        trace.replace("\n## Red run", "| 4 | | | | |\n"),
        trace.replace("## Red run", "| 4 | | | | |"),
        trace.split("| 1 |")[0],
        trace.replace("contract |", "guard |"),
        trace.replace("test_scan.py::test_skips_hidden", "other.py::test_skips_hidden"),
        trace.replace(hidden, hidden + ", `broken`"),
        trace.replace(hidden, hidden + ", test_scan.py::test_other"),
        trace.replace(hidden, hidden + ", `test_scan.py::`"),
        trace.replace(hidden, "`test_scan.py::test_skips_hidden, test_scan.py::test_other`"),
        trace.replace(hidden, "`test_scan.py::test_skips_hidden[a], test_scan.py::test_other[b]`"),
        None,
    ):
        if invalid is None:
            p.trace.unlink()
        else:
            p.trace.write_text(invalid)
        p.blocked("Traceability", *command)
        assert not marker.exists()
    # Two IDs on the same row must both survive. The guard needs no claim.
    paired = "`test_scan.py::test_lists_files`, " + hidden
    p.trace.write_text("".join(line.replace(hidden, paired) for line in trace.splitlines(True)
                               if not line.startswith("| 1 |")))
    p.run(*command)
    expected = [ROADMAP_NODE, ROADMAP_NODE.replace("lists_files", "skips_hidden")]
    assert json.loads(marker.read_bytes())["contracts"] == expected


def test_mvp_roadmap_version_scalar(roadmap_scan):
    p = roadmap_scan
    init = ("init", "--phase", "01")
    context = p.root / p.run(*init)["phase_dir"] / "01-CONTEXT.md"
    original = context.read_text()
    for line in ('mvp_version: "1"', "mvp_version :  '1'  # phase", "mvp_version:1",
                 "mvp_version:   1  ", "mvp_version: 1  # roadmap protocol"):
        context.write_text(original.replace("mvp_version: 1", line))
        before = progress_files(p.root)
        assert p.run(*init)["mvp_version"] == 1
        assert progress_files(p.root) == before
    for line in ('mvp_version: "1', "mvp_version: 1'", 'mvp_version: "1" trailing', 'mvp_version: "1 # note"',
                 "mvp_version: 1#note", "mvp_version: 1\nmvp_version : '1'", 'mvp_version: 1\n"mvp_version": 0'):
        context.write_text(original.replace("mvp_version: 1", line))
        p.blocked("mvp_version", *init)


def test_mvp_roadmap_coverage_unclaimed(roadmap_scan):
    p = roadmap_scan
    p.prepare_scan(single=True, manual=False)
    p.run("check", "--plan", p.first)
    issues = p.run("check", "--plans", "01", error="CHECK_FAILED")["issues"]
    assert [row["message"] for row in issues] == ["no plan task turns this test green: test_scan.py::test_skips_hidden"]
    p.blocked("test_skips_hidden", *APPROVE_SCAN)
    p.blocked("test_skips_hidden", *APPROVE_SCAN, "--override", "DEC-099", entry="process-roadmap-phase")


def test_mvp_roadmap_only_authorized_node(roadmap_scan):
    """A project addopts path must not even import an unrelated test module."""
    import runpy
    p = roadmap_scan
    skill = p.plugin / "skills/process-phase"
    reader = runpy.run_path(str(skill / "scripts/milestone_state.py"))
    observe = reader["Milestone"].companion("milestone_tests.py")["observe_pytest"]
    shutil.copyfile(skill / "pytest/phase_selection.py", p.root / "conftest.py")
    target = p.root / ROADMAP_NODE.partition("::")[0]
    target.parent.mkdir(parents=True)
    target.write_text("def test_lists_files(): pass\n")
    marker = p.root.parent / "collected"
    (p.root / "test_other.py").write_text(f"from pathlib import Path\nPath({str(marker)!r}).touch()\n")
    config = p.root / "pytest.ini"
    config.write_text("[pytest]\nphase_planning_dir = my plans\naddopts = test_other.py\n")
    commit(p.root)
    args = ("my plans", "tests/acceptance", "--phase", "01", "./" + ROADMAP_NODE)
    with pytest.raises(ValueError, match="pytest exited"):
        observe(p.root, "HEAD", *args)
    assert not marker.exists()
    config.write_text("[pytest]\nphase_planning_dir = my plans\n")
    commit(p.root)
    result = observe(p.root, "HEAD", *args)
    assert result["exit"] == 0 and result["selected"] == [ROADMAP_NODE] and not marker.exists()


def test_mvp_roadmap_coverage(roadmap_scan):
    p = roadmap_scan
    p.prepare_scan(manual=False)
    p.run("check", "--plans", "01")
    first, trace = p.first.read_text(), p.trace.read_text()
    case = "mvp_case: " + ROADMAP_NODE
    # The plan and table agree, but this path is outside the locked phase.
    foreign = ROADMAP_NODE.replace("p01_scan", "p02_dupes")
    p.first.write_text(first.replace(ROADMAP_NODE, foreign))
    p.trace.write_text(trace.replace("test_scan.py::test_lists_files", foreign))
    p.blocked("lock|mvp_case|prototype", *APPROVE_SCAN)
    p.first.write_text(first)
    p.trace.write_text(trace)
    contract = p.folder / "01-DEDUP-CONTRACT.json"
    for path, change, reason in [
        (contract, json.dumps(dict(json.loads(contract.read_bytes()), contracts=[])), "Traceability"),
        (p.trace, trace.split("## Traceability")[0], "Traceability"),
        (p.trace, trace.split("| 1 |")[0], "Traceability|contract"),
        (p.first, first.replace(case, ""), "mvp_case|prototype"),
        (p.first, first.replace(case, case.replace("lists_files", "sample")), "guard|contract|mvp_case"),
        (p.first, first.replace(case, case.replace("lists_files", "filters_files")), "claim|01-01|mvp_case"),
        (p.first, first.replace("wave: 1", "wave: 2"), "first wave|wave 1|prototype"),
        (p.second, plan_text("02", files="`filter.py`", test="test_filters_files"), "wave|leaf|prototype"),
        (p.lock, json.dumps(dict(json.loads(p.lock.read_bytes()), files={})), "lock"),
    ]:
        original = path.read_bytes()
        path.write_text(change)
        p.blocked(reason, *APPROVE_SCAN, "--override", "DEC-099")
        path.write_bytes(original)
    # The filter waits. An independent documentation plan with no contract claim can start now.
    leaf = plan_text("03", files="`docs/usage.md`", test="test_lists_files")
    (p.folder / "01-03-PLAN.md").write_text(leaf.replace(f"`{ROADMAP_NODE}`", "none").replace(ROADMAP_NODE, ""))
    p.run("check", "--plans", "01")
    p.confirm_scan(initial=True)
    p.approve_scan(entry="process-roadmap-phase")
    assert set(p.run("wave-start", "01", "1")["plans"]) == {"01-01", "01-03"}


def test_mvp_roadmap_inherited_link(roadmap_scan):
    """An unrelated inherited link is absent, even when the link destination exists."""
    p = roadmap_scan
    marker = p.root.parent / "outside.txt"
    marker.write_text("outside")
    (p.root / "archived").symlink_to(marker)
    p.prepare_scan()
    p.approve_scan()
    attempt = p.candidate()
    assert p.run(*attempt, "--run-pytest")["candidate"] == attempt[-1]


def test_mvp_roadmap_snapshot_links_and_legacy_layout(roadmap_scan):
    import runpy
    p = roadmap_scan
    scripts = p.plugin / "skills/process-phase/scripts"
    reader = runpy.run_path(str(scripts / "milestone_state.py"))
    tests = reader["Milestone"].companion("milestone_tests.py")
    observe = tests["observe_pytest"]
    target = p.root / ROADMAP_NODE.partition("::")[0]
    target.parent.mkdir(parents=True)
    (p.root / "tests/conftest.py").write_text(
        'def pytest_addoption(parser): parser.addoption("--phase", action="store")\n')
    (p.root / "src").mkdir()
    (p.root / "src/sample_entry.py").write_text("value = 42\n")
    target.write_text("def test_lists_files():\n    from sample_entry import value\n    assert value == 42\n")
    commit(p.root)
    args = (".planning", "tests/acceptance", "--phase", "01", "./" + ROADMAP_NODE)
    assert observe(p.root, "HEAD", *args)["exit"] == 0
    with pytest.raises(ValueError, match="TEST_OUTCOME"):
        observe(p.root, "HEAD", "unexpected", *args[1:])
    original = git_in(p.root, "rev-parse", "HEAD")
    link = p.root / "old-data"
    link.symlink_to("missing")
    commit(p.root)
    base = git_in(p.root, "rev-parse", "HEAD")
    with pytest.raises(ValueError, match="UNSAFE_PATH"):
        observe(p.root, base, *args)
    with pytest.raises(ValueError, match="UNSAFE_PATH"):
        observe(p.root, base, *args, prototype_base=original)
    opts = dict(prototype_base=base)

    def absent(tree):
        assert not (tree / "old-data").is_symlink() and not (tree / "old-data").exists()

    assert observe(p.root, base, *args, **opts, check_snapshot=absent)["exit"] == 0
    with pytest.raises(ValueError, match="UNSAFE_PATH"):
        observe(p.root, base, *args, **opts, protected={"old-data"})
    for destination in ("changed", None):
        link.unlink()
        if destination:
            link.symlink_to(destination)
        commit(p.root)
        with pytest.raises(ValueError, match="UNSAFE_PATH"):
            observe(p.root, "HEAD", *args, **opts)
    (target.parent / "helper.py").symlink_to("missing.py")
    commit(p.root)
    with pytest.raises(ValueError, match="UNSAFE_PATH"):
        observe(p.root, "HEAD", *args, prototype_base=git_in(p.root, "rev-parse", "HEAD"))


def test_wave_accept_registered_phase_switch(roadmap_scan):
    p = roadmap_scan
    p.prepare_scan()
    assert p.run(*APPROVE_SCAN, "--phases", "1,4,2")["prepare"] == ["02"]
    commit(p.root)
    state = p.planning / "STATE.md"
    state.write_text(state.read_text().replace("phase/01-scan", "phase/00-previous"))
    commit(p.root)
    p.run("branch", "--set", "phase/01-scan")
    attempt = p.candidate()
    integration = git_in(p.root, "branch", "--format=%(refname:short)", "--points-at", attempt[-1])
    p.run("branch", "--register", integration, "--phase", "01")
    registered = state.read_text()
    # Refuse before even asking for the locked observation.
    state.write_text(registered.replace('"phase/01-scan"', '"phase/01-other"'))
    p.blocked("only phase branch registration", *attempt)
    state.write_text(registered + "unrelated change\n")
    p.blocked("only phase branch registration", *attempt)
    state.write_text(registered)
    result = p.run(*attempt, "--run-pytest")
    assert result["candidate"] == git_in(p.root, "rev-parse", "HEAD") == attempt[-1]
    assert state.read_text() == registered and p.run(*attempt) == result
    (p.folder / "01-01-SUMMARY.md").write_text("Listing checked.\n")
    state.write_text(registered + "unrelated change\n")
    commit(p.root)
    p.blocked("phase branch moved", *START_FILTER)
    state.write_text(registered)
    commit(p.root)
    assert p.run(*attempt) == result
    p.run(*p.candidate("2"))
    (p.folder / "01-02-SUMMARY.md").write_text("Filtering checked.\n")
    commit(p.root)
    p.index_scanner("phase")
    transition = p.run("advance", "--to", "implemented")
    assert transition["downstream"] == p.run("status", "--brief")["downstream"] == ["02"]


def test_mvp_roadmap_listing(roadmap_scan):
    p = roadmap_scan
    p.prepare_scan()
    p.approve_scan()
    partial = p.candidate(broken=True)
    p.blocked("--run-pytest", *partial)
    p.blocked("pytest exited 1|test_lists_files|failed", *partial, "--run-pytest")
    p.blocked("missing wave accepted|prototype", *START_FILTER)
    assert not list(p.evidence.rglob("accepted.json"))
    complete = p.candidate(retry=True)
    p.blocked("--run-pytest", *complete)
    result = p.run(*complete, "--run-pytest")
    assert result["candidate"] == git_in(p.root, "rev-parse", "HEAD") == complete[-1]
    assert p.run(*complete) == result
    filtering = p.candidate("2")
    filtered = p.run(*filtering)
    assert p.run(*filtering) == filtered
    assert p.run(*complete) == result  # A later accepted wave is a valid fast-forward.
    p.observe("python src/scan.py sample --suffix .txt", output="a.txt\n")
    p.observe("python src/scan.py sample", output="a.txt\nb.csv\n")
    assert "4 passed" in p.observe("python -m pytest -q --phase 01")
    p.run("check", "--testlock", "01")
    for plan in ("01-01", "01-02"):
        (p.folder / f"{plan}-SUMMARY.md").write_text("Scanner checks exited 0.\n")
    p.run("advance", "--to", "implemented")


@pytest.mark.parametrize("mode,exit_code,signal", [
    ("skip", 0, "1 skipped"), ("collect", 0, "1 test collected"), ("missing", 5, "1 deselected"),
])
def test_mvp_roadmap_replay_no_call(roadmap_scan, mode, exit_code, signal):
    p = roadmap_scan
    p.prepare_scan(mode=mode)
    p.approve_scan()
    attempt = p.candidate()
    assert signal in p.observe("python -m pytest -q --phase 01 " + ROADMAP_NODE, code=exit_code)
    p.blocked("pytest exited|call|skipped|test_lists_files", *attempt, "--run-pytest")
    p.blocked("missing wave accepted|prototype", *START_FILTER)


def test_mvp_roadmap_replay_gap(roadmap_scan):
    p = roadmap_scan
    p.prepare_scan()
    p.approve_scan()
    attempt = p.candidate()
    result = p.run(*attempt, "--run-pytest")
    accepted, = p.evidence.glob("dedup/waves/1/*/accepted.json")
    pending = accepted.parent / "integrations" / (attempt[-1] + ".json")
    original = accepted.read_bytes()
    integrated = pending.read_bytes()
    assert json.loads(integrated) == result
    assert json.loads(original) == dict(version=1, candidate=attempt[-1],
                                        integration_sha256=hashlib.sha256(integrated).hexdigest())
    # Vary only the observation. Keep the outer wave and both copies consistent.
    key, = [k for k, value in result.items() if ROADMAP_NODE in json.dumps(value)]
    proof = json.dumps(result[key])
    reason = "mvp|prototype|proof|pytest|observation"
    for old, new in [(attempt[-1], result["base"]), (progress_digest(p.first), progress_digest(p.second)),
                     (progress_digest(p.lock), progress_digest(p.trace)),
                     (ROADMAP_NODE, ROADMAP_NODE.replace("lists_files", "skips_hidden")),
                     ('"passed"', '"skipped"'), (None, None)]:
        changed = result.copy()
        if old:
            assert old in proof
            changed[key] = json.loads(proof.replace(old, new))
        else:
            del changed[key]
        for path in (accepted, pending):
            path.write_text(json.dumps(changed, indent=2, sort_keys=True) + "\n")
        p.blocked(reason, *START_FILTER)
    p.blocked(reason, *attempt)
    p.blocked(reason, "advance", "--to", "implemented", "--override", "DEC-099")
    accepted.unlink()
    p.blocked(reason, *attempt)
    pending.write_bytes(integrated)
    assert p.run(*attempt) == result and accepted.read_bytes() == original
    p.run("advance", "--to", "gaps_found")
    register = ("dedup-init", "01", "--gap-plan", "01-02", "--base", result["base"])
    plan = p.second.read_text()
    p.second.write_text(plan.replace("test_filters_files", "test_skips_hidden"))
    p.run(*register)
    p.blocked("test_filters_files", *APPROVE_SCAN, "--override", "DEC-099")
    trace = p.trace.read_text()
    p.trace.write_text("".join(line for line in trace.splitlines(True) if "test_filters_files" not in line))
    p.blocked("Traceability", *register)
    p.blocked("Traceability|retained|contract", *APPROVE_SCAN, "--override", "DEC-099")
    p.trace.write_text(trace)
    p.second.write_text(plan + "\nAlso check filtering with an empty suffix.\n")
    p.run(*register)
    accepted.write_text(json.dumps({k: v for k, v in result.items() if k != key}))
    p.blocked(reason, *APPROVE_SCAN)
    accepted.write_bytes(original)
    p.approve_scan(manual_gap=True)
    lock = p.lock.read_bytes()
    p.lock.write_bytes(lock + b"\n")
    p.blocked("lock", *START_FILTER)
    p.lock.write_bytes(lock)
    p.run(*START_FILTER)


def test_gate_premise_mvp_roadmap_gap_survivors(roadmap_scan):
    """003 Q2. Missing admission cannot erase a retained first-wave observation."""
    p = roadmap_scan
    p.prepare_scan()
    p.approve_scan()
    register = ("dedup-init", "01", "--gap-plan", "01-01", "--base")
    # No wave has started. A genuine amendment is still possible.
    p.run("advance", "--to", "gaps_found")
    plan = p.first.read_text() + "\nCheck both visible names.\n"
    p.first.write_text(plan)
    p.run(*register, git_in(p.root, "rev-parse", "HEAD"))
    p.blocked("source comparison", *APPROVE_SCAN)
    p.approve_scan(manual_gap=True)
    attempt = p.candidate()
    result = p.run(*attempt, "--run-pytest")
    accepted, = p.evidence.glob("dedup/waves/1/*/accepted.json")
    integration = accepted.parent / "integrations" / (attempt[-1] + ".json")
    admitted = accepted.parent / "admitted.json"
    assert json.loads(integration.read_bytes()) == result
    assert json.loads(accepted.read_bytes())["integration_sha256"] == hashlib.sha256(integration.read_bytes()).hexdigest()
    p.run("advance", "--to", "gaps_found")
    p.first.write_text(plan + "\nUse another prototype.\n")
    p.run(*register, result["base"])
    reason = "prototype|first wave|wave 1"
    p.blocked(reason, *APPROVE_SCAN)
    for missing in ((admitted,), (admitted, accepted), (admitted, integration), (accepted, integration)):
        saved = {path: path.read_bytes() for path in missing}
        for path in missing:
            path.unlink()
        override = ("--override", "DEC-099") if len(missing) == 2 else ()
        p.blocked(reason, *APPROVE_SCAN, *override)
        for path, data in saved.items():
            path.write_bytes(data)
    p.first.write_text(plan)
    p.approve_scan(manual_gap=True)
    assert p.run(*attempt) == result


def test_mvp_roadmap_replay_adoption(roadmap_scan):
    p = roadmap_scan
    marker = p.root.parent / "outside.txt"
    marker.write_text("outside")
    (p.root / "archived").symlink_to(marker)
    p.prepare_scan()
    p.approve_scan()
    p.scanner.write_text(ROADMAP_SCAN + FILTER + PRINT_NAMES)
    p.index_scanner("phase")
    commit(p.root)
    proposal = p.run("wave-adopt", "01", "--propose")
    p.register.write_text(p.register.read_text() + f"| DEC-100 | Adopt scan | {proposal['marker']} |\n")
    commit(p.root)
    adopt = ("wave-adopt", "01", "--head", proposal["head"], "--dec", "DEC-100")
    p.blocked("--run-pytest", *adopt)
    result = p.run(*adopt, "--run-pytest")
    assert result["head"] == proposal["head"] and p.run(*adopt) == result
    receipt, = p.evidence.glob("dedup/adoptions/*.json")
    original = receipt.read_bytes()
    assert ROADMAP_NODE.encode() in original
    receipt.write_bytes(original.replace(ROADMAP_NODE.encode(), b"test_scan.py::test_sample"))
    implement = ("advance", "--to", "implemented", "--override", "DEC-099")
    p.blocked("mvp|prototype|proof|adoption|pytest", *implement)
    receipt.write_bytes(original)
    p.run(*implement)


def test_mvp_roadmap_compatibility_downgrade(roadmap_scan):
    p = roadmap_scan
    p.prepare_scan()
    original = p.context.read_text()
    marker = "mvp_version: 1\n"
    assert marker in original.split("\n---\n")[0] + "\n"
    assert not p.run("init", "--phase", "01", entry="process-roadmap-phase")["created"]
    assert p.context.read_text() == original
    for replacement in ("", "mvp_version: 0\n", marker * 2):
        p.context.write_text(original.replace(marker, replacement))
        commit(p.root)
        p.blocked("mvp|version|downgrade", "init", "--phase", "01")
        p.blocked("mvp|version|downgrade", *APPROVE_SCAN)
    p.context.write_text(original)
    commit(p.root)
    (p.plugin / "skills/process-phase/templates/CONTEXT.md").unlink()
    other = p.root / p.run("init", "--phase", "02")["phase_dir"]
    second = other / "02-CONTEXT.md"
    assert marker in second.read_text().split("\n---\n")[0] + "\n"
    # Neither file has reached Git yet. A line in the notes cannot replace the frontmatter.
    second.write_text(second.read_text().replace(marker, "") + marker)
    (other / "02-EVIDENCE/dedup/mvp.json").unlink()
    git_in(p.root, "commit", "-qam", "Record phase 02")
    p.blocked("mvp|version", "init", "--phase", "02")
    p.approve_scan()
    p.context.write_text(original.replace(marker, "") + marker)
    (p.evidence / "dedup/mvp.json").unlink()
    state = p.planning / "STATE.md"
    state.write_text("".join(line for line in state.read_text().splitlines(True) if not line.startswith("mvp_phases:")))
    commit(p.root)
    p.blocked("mvp|version", "init", "--phase", "01")
    p.blocked("mvp|version", "wave-start", "01", "1")
    p.folder.rename(p.folder.with_name("01-renamed"))
    commit(p.root)
    p.blocked("mvp|version", "init", "--phase", "01")


def test_mvp_roadmap_compatibility_legacy(roadmap_scan):
    p = roadmap_scan
    # Let the pre-upgrade writer initialize and approve the unmarked phase.
    skill = p.plugin / "skills/process-phase"
    p.objectives = False
    with pre_mvp_writer(skill):
        p.prepare_scan(single=True)
        p.first.write_text(p.first.read_text().replace("mvp_case: " + ROADMAP_NODE + "\n", ""))
        p.run(*APPROVE_SCAN)
        commit(p.root)
    before = progress_files(p.root)
    assert "legacy" in json.dumps(p.run("init", "--phase", "01")).lower()
    assert progress_files(p.root) == before and "mvp_version" not in p.context.read_text()
    p.run(*p.candidate())


def test_verified_native_floor(native_progress):
    p = native_progress
    p.prepare()
    with prior_progress_writer(p):
        token = p.unit("status")["token"]
        p.unit("start", expect=token, error="VERIFICATION_REQUIRED")
    p.unit("start", expect=token, error="COVERAGE", message="milestone-phase/3")
    assert p.legacy_start()["status"] == "active"
    # Retain a real /2 start so the downgrade exercises verification history.
    with prior_progress_writer(p):
        notes = p.prepare("other", verification=VERIFICATION)
        token = p.unit("status", "other")["token"]
    p.unit("start", "other", expect=token, error="COVERAGE", message="milestone-phase/3")
    with prior_progress_writer(p):
        p.move("start", "other")
    assert p.unit("status", "other")["status"] == "active"
    script = p.plugin / "skills/process-phase/scripts/phase_verification.py"
    script.rename(script.with_suffix(".held"))
    p.unit("status", "other", error="MISSING_HELPER")
    assert p.unit("status")["status"] == "active"
    script.with_suffix(".held").rename(script)
    path = notes / "phase-1-approval.json"
    original = json.loads(path.read_bytes())
    spec = notes / "phase-1-spec.md"
    spec.write_text(spec.read_text().split("dvt-verification ")[0])
    old = dict(original, previous=progress_digest(path), format="milestone-phase/1", spec_sha256=progress_digest(spec))
    del old["verification"]
    p.decide(notes, old)
    path.write_text(json.dumps(old))
    commit(p.root)
    p.unit("status", "other", error="VERIFICATION_REQUIRED")


def test_verified_native_lock(native_progress):
    from test_review_tool import fixture_round
    from test_usage_capture import fixture_driver
    p = native_progress
    p.settings.write_text(json.dumps(dict(planning_dir="my plans", acceptance_dir="tests/checks", golden_dir="expected")))
    commit(p.root)
    git_in(p.root, "branch", "-f", "main", "HEAD")
    a = LockedUnit(p, verification=dict(driver="claude", slow={"command": EXIT_CHECK}))
    a.initial()
    a.implement()
    base = p.unit("status")["review_base"]
    path = a.notes.parent / "evidence/phase-1/verification.json"
    fixture_round(p, a.notes / "reviews/phase-1-r1", base, [a.notes / "phase-1-spec.md"], driver="claude")
    slow = dict(command=EXIT_CHECK, output=git_in(p.root, *EXIT_CHECK.split()[1:]), exit=0)
    verification_fixture(p, a.approval, path, slow=slow)
    commit(p.root)
    private = fixture_driver(p, harness="claude")
    a.helper.write_text("drift")
    commit(p.root)
    attest(p, private, harness="claude", error="LOCK_DRIFT")
    git_in(p.root, "reset", "--hard", "HEAD~")
    result = attest(p, private, harness="claude")
    assert result["reviewer"] == "codex"
    record = verified_record(p, a.notes, path, result, [a.lock, a.ruling, a.red, a.green])
    prefix, _, rest = record.read_text().partition("slow_cadence:")
    record.write_text(prefix + f'slow_gate:\n  command: "{EXIT_CHECK}"\n  exit: 0\n  output: "false"\n'
                      + "evidence:" + rest.partition("evidence:")[2])
    commit(p.root)
    assert p.unit("complete")["verification"] == json.loads((p.root / result["attestation"]).read_bytes())


def test_verified_native_execution(native_progress):
    from test_review_tool import fixture_round
    from test_usage_capture import fixture_driver
    p = native_progress
    contract = index_tracks(p, execution_tracks(p, ["reader"]))
    execution_search(p, contract)
    notes = p.notes = p.prepare(execution=contract, verification=VERIFICATION)
    base = git_in(p.root, "rev-parse", "HEAD")
    p.move("start")
    wave_command(p, "start", 1)
    commit(p.root)
    path = notes.parent / "evidence/phase-1/verification.json"
    verification_fixture(p, notes / "phase-1-approval.json", path)
    commit(p.root)
    private = fixture_driver(p)
    attest(p, private, error="BAD_EXECUTION", message="finish the approved waves")
    git_in(p.root, "reset", "--hard", "HEAD~")
    packet = wave_finish(p, 1, offline_wave(p, 1))
    fixture_round(p, notes / "reviews/phase-1-r1", base, [notes / "phase-1-spec.md"])
    verification_fixture(p, notes / "phase-1-approval.json", path)
    commit(p.root)
    record = verified_record(p, notes, path, attest(p, private))
    cite_waves(p, record)
    assert p.unit("complete")["accepted"] == [packet["candidate"]]
    assert not (p.root.parent / "unauthorized").exists()


def test_verified_native_evidence(native_progress):
    from test_usage_capture import fixture_driver
    p = native_progress
    notes, path, out = verified_candidate(p)
    private = fixture_driver(p)
    attest(p, error="CAPTURE_REQUIRED")
    attest(p, private, harness="claude", error="BAD_DRIVER")
    doc = json.loads(path.read_bytes())
    for edit in (dict(head=p.project), dict(approval_sha256="0"*64), dict(gates=[]), dict(refactoring=None),
                 dict(gates=[dict(doc["gates"][0], exit=1)]), dict(gates=[dict(doc["gates"][0], output="")]),
                 dict(slow=dict(SLOW_SELECTION, command="unselected")), dict(gates=[dict(doc["gates"][0], command="git")])):
        path.write_text(json.dumps(doc | edit))
        commit(p.root)
        attest(p, private, error="BAD_VERIFICATION")
        git_in(p.root, "reset", "--hard", "HEAD~")
    (p.root / "tests").mkdir(exist_ok=True)
    (p.root / "tests/new.py").write_text("unreviewed = True")
    commit(p.root)
    attest(p, private, error="STALE_VERIFICATION")
    (p.root / "tests/new.py").unlink()
    commit(p.root)
    attest(p, private, error="STALE_VERIFICATION")
    git_in(p.root, "reset", "--hard", "HEAD~2")
    p.finish(notes)
    commit(p.root)
    p.unit("complete", error="BAD_VERIFICATION")
    git_in(p.root, "reset", "--hard", "HEAD~")
    result = attest(p, private, entry="process-roadmap-phase")
    assert result["usage"] == "observed" and result["reviewer"] == "claude"
    original = (p.root / result["attestation"]).read_bytes()
    record = verified_record(p, notes, path, result)
    (p.root / "src/reader.py").write_text("answer = 43\n")
    p.prove_index()
    commit(p.root)
    p.unit("complete", error="STALE_VERIFICATION")
    git_in(p.root, "reset", "--soft", "HEAD~")
    git_in(p.root, "restore", "--staged", "--worktree", "src/reader.py", "docs")
    commit(p.root)
    Path(private["journal"]).unlink()
    assert p.unit("complete")["verification"]["usage"] == "observed"
    assert p.unit("status", harness="claude")["record_sha256"] == progress_digest(record)
    assert original == (p.root / result["attestation"]).read_bytes()
    (out / "FINDINGS.md").write_text("changed")
    commit(p.root)
    p.unit("complete", error="BAD_RECORD")


def test_close_ledger_replay(native_progress):
    import runpy
    from types import SimpleNamespace
    from test_review_tool import fixture_round

    p = native_progress
    state = runpy.run_path(str(p.plugin / "skills/process-phase/scripts/milestone_state.py"))
    verify = state["verification"]()["Verification"]
    plan, proof = p.root / "plan.md", p.root / "measure.txt"
    plan.write_text("The reader returns the correct row.")
    proof.write_text("One row returned")
    commit(p.root)
    base = git_in(p.root, "rev-parse", "HEAD")
    path = p.root / "evidence/close/verification.json"
    first, second = [p.root / f"reviews/close-r{i}" for i in (1, 2)]
    answer = "F1. Check the private memory probe.\nVERDICT: CHANGES_REQUESTED\n"

    def ledger(owner="maintainer", impact="none"):
        return ("| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Key | Criterion | "
                "Impact | Reproducer | Artifact | Evidence | Owner | Target |\n"
                f"| F1 | Probe | yes | hardening | deferred | | {EXIT_CHECK} | probe | exit | "
                f"{impact} | read one row | plan.md@{progress_digest(plan)} | measure.txt@{progress_digest(proof)} "
                f"| {owner} | memory audit |\n")

    def check():
        db = state["Checkout"](p.root, SimpleNamespace(PLUGIN=p.plugin))
        test = verify(db, {}, progress_digest(plan), "close", base, "evidence/close", "reviews",
                      dict(VERIFICATION, refactoring=True), {"exit": EXIT_CHECK}, ["plan.md"], "main", "")
        test.results(db.head)
        return test.review(True, False)

    verification_fixture(p, plan, path, [EXIT_CHECK], sweep={})
    commit(p.root)
    fixture_round(p, first, files=[plan, path], answer=answer)
    previous = first / "FINDINGS.md"
    previous.write_text(ledger())
    commit(p.root)
    assert check() == "claude"
    verification_fixture(p, plan, path, [EXIT_CHECK], sweep={}, round=2)
    commit(p.root)
    fixture_round(p, second, files=[plan, path, previous], answer=answer)
    current = second / "FINDINGS.md"
    current.write_text(ledger())
    commit(p.root)
    assert check() == "claude"
    impacts = ("wrong-answer", "data-loss", "safety", "resource", "missing-evidence")
    for invalid in (ledger(owner=""), ledger(owner="someone else"), *(ledger(impact=x) for x in impacts),
                    ledger().replace(progress_digest(proof), "0" * 64)):
        current.write_text(invalid)
        commit(p.root)
        with pytest.raises(state["Refusal"], match="FINDINGS"):
            check()

    # A demonstrated gap may reopen the probe. Correct only the evidence,
    # cite the repair and require a new review with both retained ledgers.
    gap = ledger(impact="missing-evidence")
    proof.write_text("One row returned, peak 64 KiB")
    commit(p.root)
    repair = git_in(p.root, "rev-parse", "HEAD")
    current.write_text(gap.replace("hardening | deferred | |", f"blocking | fixed | {repair} |"))
    commit(p.root)
    verification_fixture(p, plan, path, [EXIT_CHECK], sweep={}, round=3)
    commit(p.root)
    fixture_round(p, p.root / "reviews/close-r3", files=[plan, path, previous, current])
    commit(p.root)
    assert check() == "claude"


def test_verified_native_close(native_progress, monkeypatch):
    from test_ontology_admission import verify_entry_fixture
    from test_review_tool import fixture_round
    from test_usage_capture import fixture_driver
    from test_workflow_routing_hooks import EVENT, command, commit as commit_with_trailer, facts
    from test_workflow_routing_setup import snapshot

    p = native_progress
    # ProgressProject gives both installed commands and submit hooks this disposable HOME.
    cache = Path(p.env["HOME"]) / ".local/state/dev-tools/close-v1"
    # Milestone plugins ship a .planning marker. Bind the native project and its
    # spec receipt to that root before either the plan review or the phase start.
    p.planning = p.planning.rename(p.root / ".planning")
    p.settings.write_text(json.dumps({"planning_dir": p.planning.name}))
    (p.root / ".devtools/project.md").write_text("# Fixture project policy\n")
    setup = p.plugin / "skills/workflow-routing/scripts/setup.py"
    applied = subprocess.run([p.plugin / "bin/dvt-python", setup, "apply", "--project", p.root,
                              "--workflow", "milestone", "--codex", "plugin", "--claude", "plugin",
                              "--codex-plugin-root", p.plugin, "--claude-plugin-root", p.plugin],
                             cwd=p.root, env=p.env, capture_output=True, text=True)
    assert applied.returncode == 0, applied.stdout + applied.stderr
    commit(p.root)
    git_in(p.root, "branch", "-f", "main", "HEAD")

    decide = p.decide

    def decide_in_planning(notes, receipt):
        receipt["planning_dir"] = p.planning.name
        decide(notes, receipt)

    archive, export = "Who archives the result?", "Who keeps the export?"
    backup, defer = "Who retains a backup?", "When is retention reviewed?"
    with monkeypatch.context() as patch:
        patch.setattr(p, "decide", decide_in_planning)
        notes = p.prepare(verification=VERIFICATION, close=dict(CLOSE, questions=[archive, export, backup, defer]))

    def index_reader(project):
        catalog = project.root / "docs/components/COMPONENTS.md"
        with catalog.open("a") as stream:
            stream.write(entry("demo.reader", "Provide the fixture answer.", "src/reader.py"))
        verify_entry_fixture(project.root, project.plugin / "skills/components/scripts",
                             workflow="milestone", target="reader/phase-01",
                             component="demo.reader", positive="fixture answer")

    notes, path, _ = verified_candidate(p, notes=notes, change=index_reader)
    record = verified_record(p, notes, path, attest(p, fixture_driver(p)))
    commit(p.root)
    phase_head = git_in(p.root, "rev-parse", "HEAD")
    path = notes.parent / "evidence/close/verification.json"
    receipt = path.with_name("attestation.json")
    ruling = notes / "close-ruling.md"
    delegation = notes / "close-delegation.md"
    plan = notes / "reader-plan.md"
    prior = [plan, notes.parent / "001-plan.md", record, path]
    out = notes / "reviews/close-r1"
    event = json.dumps({"cwd": str(p.root), "hook_event_name": EVENT, "prompt": "resume"})
    commands = [command(p.root, client) for client in ("codex", "claude")]

    def observe(completion=None):
        before = snapshot(p.root)
        head = git_in(p.root, "rev-parse", "HEAD")
        results = [subprocess.run(cmd, shell=True, cwd=p.root, env=p.env, input=event,
                                  capture_output=True, text=True, timeout=2.5) for cmd in commands]
        assert snapshot(p.root) == before and git_in(p.root, "rev-parse", "HEAD") == head
        expected = {"source": "dev-tools/workflow-routing", "workflow": "milestone",
                    "worktree": hashlib.sha256(bytes(p.root.resolve())).hexdigest()[:16],
                    "phase": "unknown", "gate": "unknown"}
        if completion is not None:
            expected["completion"] = completion
        for cmd, result in zip(commands, results, strict=True):
            assert (result.returncode, result.stderr) == (0, "")
            actual = facts(result.stdout)
            assert actual == expected, (cmd, head, actual)
            if completion:
                assert type(actual["completion"]["residuals"]["count"]) is int
                if "corrections" in completion:
                    assert type(actual["completion"]["corrections"]["count"]) is int
        assert results[0].stdout == results[1].stdout

    def correct_close(close):
        correction = close.with_name("004-close-records.md")
        correction.write_text(
            "---\nmilestone: reader\nstation: close-records\nscope: close-records\n"
            "skill: process-milestone\ndate: 2026-01-02\ngate:\n  command: git diff --check\n  exit: 0\n"
            f"evidence:\n  - path: {close.relative_to(p.root)}\n    sha256: {progress_digest(close)}\n"
            "---\n\nClarify the recorded date.\n")
        commit_with_trailer(p.root, "docs(close-records): clarify the date", str(correction.relative_to(p.root)))
        return correction.relative_to(p.planning).as_posix()

    def check_refresh(close, published, completion):
        latest = correct_close(close)
        corrected = completion | {"corrections": {"count": 1, "latest": latest}}
        observe(corrected)
        published.unlink()
        observe()
        assert not published.exists()

        head = git_in(p.root, "rev-parse", "HEAD")
        before = snapshot(p.root)
        p.unit("refresh-close")
        assert git_in(p.root, "rev-parse", "HEAD") == head and snapshot(p.root) == before
        original = published.read_bytes()
        data = json.loads(original)
        assert data["revision"] == completion["revision"]
        observe(corrected)

        for altered in (dict(data, sha256="0" * 64), dict(data, record="../003-close.md"), dict(data, count=True)):
            published.write_text(json.dumps(altered))
            observe()
        published.write_bytes(original)
        published.chmod(0o644)
        observe()
        published.chmod(0o600)
        target = published.rename(published.with_suffix(".saved"))
        published.symlink_to(target)
        observe()
        target.replace(published)
        observe(corrected)

    answer = {"answer": "The fixture remains in the test."}
    residual = {"residual": "Owner retains local evidence.", "owner": "project owner"}
    sweep = {"Keep the fixture?": answer, defer: {"deferred": "Await policy", "owner": "owner", "target": "phase-2"},
             archive: residual, export: answer, backup: answer}
    missing_question = {q: row for q, row in sweep.items() if q != "Keep the fixture?"}
    # Fork from the same completed phase. The malformed sweeps get reviewed
    # and cited too, so absence of a close record cannot explain their refusal.
    template = None
    for count, rows in ((1, sweep), (0, sweep | {archive: answer}), (3, sweep | {export: residual, backup: residual}),
                        (None, missing_question), (None, sweep | {archive: {"residual": "Retain evidence."}}),
                        (None, sweep | {archive: residual | {"owner": "  "}})):
        git_in(p.root, "reset", "--hard", phase_head)
        verification_fixture(p, plan, path, [EXIT_CHECK], sweep=rows)
        commit(p.root)
        if count is None or count == 1:
            attest(p, close=True, error="OPEN_QUESTIONS" if count is None else "BAD_REVIEW")
            observe()
        fixture_round(p, out, files=prior)
        commit(p.root)
        parent = git_in(p.root, "rev-parse", "HEAD")
        cases = [("owner", None), ("delegated", None)]
        if count is None:
            # No live attestation can be issued. Construct its public fields
            # from the valid control, bound to this review and verification.
            assert template is not None
            saved = dict(template, revision=parent, evidence={name: progress_digest(p.root / name)
                                                              for name in template["evidence"]})
            cases = [("owner", "OPEN_QUESTIONS")]
        else:
            result = attest(p, close=True)
            assert result["reviewer"] == "claude" and "usage" not in result
            assert p.root / result["attestation"] == receipt
            saved = json.loads(receipt.read_bytes())
            template = saved
        if count == 1:
            cases += [("prose", "BAD_APPROVAL"), ("decision", "BAD_APPROVAL"),
                      ("project", "BAD_APPROVAL"), ("plan", "BAD_APPROVAL"),
                      ("attestation", "BAD_VERIFICATION"), ("citation", "BAD_VERIFICATION"),
                      ("uncited grant", "BAD_APPROVAL"), ("missing grant", "BAD_APPROVAL")]

        for case, error in cases:
            attestation = dict(saved, reviewer="codex") if case == "attestation" else saved
            receipt.write_text(json.dumps(attestation, sort_keys=True, indent=2) + "\n")
            evidence = [*prior, *sorted(out.iterdir()), receipt, ruling]
            decision = dict(scope="close", decision="owner approved", milestone="reader", project=p.project,
                            planning_dir=p.planning.name, plan_sha256=progress_digest(plan),
                            attestation_sha256=progress_digest(receipt))
            if case in ("delegated", "uncited grant", "missing grant"):
                grant = dict(decision, decision="owner delegated (auto=true)")
                delegation.write_text("dvt-decision " + json.dumps(grant) + "\n")
                decision.update(decision="delegated (auto=true) approved", delegation_sha256=progress_digest(delegation))
                if case == "delegated":
                    evidence.append(delegation)
                elif case == "missing grant":
                    delegation.unlink()
            elif case == "decision":
                decision["decision"] = "owner refused"
            elif case == "project":
                decision["project"] = phase_head
            elif case == "plan":
                decision["plan_sha256"] = progress_digest(record)
            elif case == "citation":
                evidence.remove(record)
            ruling.write_text("Not approved.\n" if case == "prose" else "dvt-decision " + json.dumps(decision) + "\n")
            close = p.record("reader", "close", 3, EXIT_CHECK, evidence, output="false")
            commit(p.root)
            revision = git_in(p.root, "rev-parse", "HEAD")
            binding = b"\0".join((bytes(p.root.resolve()), os.fsencode(p.planning.name), revision.encode("ascii")))
            published = cache / (hashlib.sha256(binding).hexdigest() + ".json")
            assert not published.exists()
            if error:
                p.unit("close", error=error)
                assert not published.exists()
                observe()
                if case == "decision":
                    # A correction cannot turn the original refusal into a verified close.
                    correct_close(close)
                    p.unit("refresh-close", error=re.compile(".+"))
                    assert not published.exists()
                    observe()
            else:
                exercise_refresh = count == 1 and case == "owner"
                if exercise_refresh:
                    observe()
                    assert not published.exists()
                assert p.unit("close")["status"] == "closed"
                assert published.is_file() and not published.is_symlink()
                assert published.stat().st_mode & 0o077 == 0
                assert cache.stat().st_mode & 0o077 == 0
                data = json.loads(published.read_bytes())
                assert (data["revision"], data["record"], data["sha256"]) == (
                    revision, close.relative_to(p.root).as_posix(), progress_digest(close))
                assert set(data["evidence"]) == {item.relative_to(p.root).as_posix() for item in evidence}
                assert type(data["count"]) is int and data["count"] == count
                completion = {"milestone": "reader", "state": "closed", "record": "milestones/reader/003-close.md",
                              "revision": revision,
                              "residuals": {"count": count, "source": "milestones/reader/evidence/close/verification.json"}}
                observe(completion)
                if exercise_refresh:
                    check_refresh(close, published, completion)
            git_in(p.root, "reset", "--hard", parent)


@pytest.mark.parametrize("side", ["dvtp", "dvtm"])
@pytest.mark.parametrize("citation, declared", [
    ("exact", False), ("absent", False), ("stale", False), ("exact", True), ("absent", True), ("changed", True)])
def test_close_accepts_corrected_plan_record(tmp_path, monkeypatch, side, citation, declared):
    """A committed record is never edited, so its correction must let the milestone close."""
    from test_review_tool import fixture_round
    from test_usage_capture import fixture_driver

    p = ProgressProject(tmp_path, side, "milestone", objectives=True)
    write = p.record
    asked = "Who keeps the first draft?"

    def corrected(name, scope, number, command, files, *args, **options):
        if scope != "plan":
            return write(name, scope, number + 1, command, files, *args, **options)
        commit(p.root)
        plan, ruled = files[0], files[0].read_bytes()
        if not declared:
            # The first ruling precedes the objectives, as in the milestone that met this refusal.
            plan.write_bytes(b"".join(x for x in ruled.splitlines(True) if not x.startswith(b"dvt-objectives ")))
            assert plan.read_bytes() != ruled
        first = command.replace(hashlib.sha256(ruled).hexdigest(), progress_digest(plan))
        old = write(name, scope, number, first, files, *args, **options)
        body = old.read_text().replace("## Boundary\n\nOnly the fixture repository was checked.\n\n", "")
        old.write_text(body.replace("None.\n\n## Refactoring", asked + "\n\n## Refactoring"))
        assert "## Boundary" not in old.read_text() and asked in old.read_text()
        commit(p.root)
        plan.write_bytes(ruled)
        if citation == "changed":
            # The correction may not quietly reassign what the malformed ruling declared.
            source = fixture_objectives(("O1", "phase-1", "Read Git state"))
            moved = fixture_objectives(("O1", "phase-2", "Read Git state"))
            assert source in plan.read_text() and moved != source
            plan.write_text(plan.read_text().replace(source, moved))
            command = command.replace(hashlib.sha256(ruled).hexdigest(), progress_digest(plan))
        cited = files if citation == "absent" else [*files, old]
        new = write(name, scope, number + 1, command, cited, *args, **options)
        if citation == "stale":
            new.write_text(new.read_text().replace(progress_digest(old), "0" * 64))
        if citation == "changed":
            p.amendment(plan, new)
        return new

    monkeypatch.setattr(p, "record", corrected)
    if citation == "stale":
        # The latest plan record must itself hold, so its own stale citation stops the phase.
        notes = p.prepare(verification=VERIFICATION, close=CLOSE)
        p.unit("status", error="BAD_RECORD")
        return
    if declared and citation != "exact":
        close = dict(CLOSE, phases=["phase-1", "phase-2"]) if citation == "changed" else CLOSE
        p.prepare(verification=VERIFICATION, close=close)
        error, message = (("COVERAGE", "pending O1") if citation == "changed" else ("BAD_RECORD", "## Boundary"))
        p.unit("status", error=error, message=message)
        return
    notes, path, _ = verified_candidate(p, notes=p.prepare(verification=VERIFICATION, close=CLOSE))
    record = verified_record(p, notes, path, attest(p, fixture_driver(p)))
    commit(p.root)
    home = notes.parent
    assert [f.name for f in sorted(home.glob("*.md"))] == ["001-plan.md", "002-plan.md", "003-phase-1.md"]
    if citation == "absent":
        attest(p, close=True, error="BAD_RECORD", message="## Boundary")
        return

    phase_head = git_in(p.root, "rev-parse", "HEAD")
    proof = home / "evidence/close/verification.json"
    answer = {"answer": "The fixture remains in the test."}
    sweep = {q: answer for q in (*CLOSE["questions"], "Keep the fixture?", asked)}
    plan = notes / "reader-plan.md"
    for rows in ({q: row for q, row in sweep.items() if q != asked}, sweep):
        git_in(p.root, "reset", "--hard", phase_head)
        verification_fixture(p, plan, proof, [EXIT_CHECK], sweep=rows)
        commit(p.root)
        if asked not in rows:
            attest(p, close=True, error="OPEN_QUESTIONS")
    prior = [plan, home / "001-plan.md", home / "002-plan.md", record, proof]
    out = notes / "reviews/close-r1"
    fixture_round(p, out, files=prior)
    commit(p.root)
    receipt = p.root / attest(p, close=True)["attestation"]
    ruling = notes / "close-ruling.md"
    ruling.write_text("dvt-decision " + json.dumps(dict(
        scope="close", decision="owner approved", milestone="reader", project=p.project,
        planning_dir=p.planning.name, plan_sha256=progress_digest(plan),
        attestation_sha256=progress_digest(receipt))) + "\n")
    write("reader", "close", 4, EXIT_CHECK, [*prior, *sorted(out.iterdir()), receipt, ruling], output="false")
    commit(p.root)
    assert p.unit("close")["status"] == "closed"

    # A later record repairs neither a malformed latest plan record nor a malformed phase record.
    for name in ("002-plan.md", "003-phase-1.md"):
        git_in(p.root, "reset", "--hard", phase_head)
        broken = home / name
        broken.write_text(broken.read_text().replace("## Boundary\n", ""))
        git_in(p.root, "commit", "-qa", "--amend", "--no-edit")
        p.unit("attest-close", expect="0" * 64, error="BAD_RECORD")


DRIVER_CHECK = "python tests/probe.py"
HANDOFF = "dvt-handoff " + json.dumps(dict(requirement="driver", entry="job.py", mode="default",
                                          timeout_ms=3000, recovery=True)) + "\n"


def verified_roadmap(p, review=True, capture=True, handoff=False):
    from test_review_tool import fixture_round
    p.run("setup", "--base-branch", "main")
    (p.planning / "ROADMAP.md").write_text(ROADMAP)
    git_in(p.root, "switch", "-qc", "phase/01-scan")
    p.run("branch", "--set", "phase/01-scan")
    folder = p.root / p.run("init", "--phase", "1")["phase_dir"]
    register = p.planning / "DECISIONS.md"
    register.write_text("| DEC-099 | 2026-01-01 | Proceed without a hook (`hook-exception 01`). | Fixture | Owner |\n")
    commit(p.root)
    p.run("advance", "--to", "context_approved", "--allow-missing-hook", "DEC-099")
    state = p.planning / "STATE.md"
    state.write_text(state.read_text().replace("phase_status: context_approved", "phase_status: verified"))
    for file in ("01-01-PLAN.md", "01-01-SUMMARY.md", "01-EVIDENCE/red.txt", "01-EVIDENCE/green.txt"):
        (folder / file).write_text("Fixture.\n")
    (folder / "01-VERIFICATION.md").write_text("See `01-EVIDENCE/green.txt`.\n")
    test = p.root / "tests/acceptance/p01_scan/test_scan.py"
    test.parent.mkdir(parents=True)
    test.write_text("def test_scan(): assert True\n")
    p.run("testlock", "--phase", "1", "--write")
    contract = p.planning / "01-DVT-VERIFICATION.json"
    context = folder / "01-CONTEXT.md"
    if handoff:
        context.write_text(context.read_text() + "\n" + HANDOFF)
    base = git_in(p.root, "merge-base", "main", "HEAD")
    contract.write_text(json.dumps(dict(format="roadmap-verification/1", project=p.project, planning_dir="my plans",
        phase="01", branch="phase/01-scan", base_branch="main", base=base, dec="DEC-007",
        context_sha256=progress_digest(folder / "01-CONTEXT.md"), driver="codex", review=review,
        capture=capture, refactoring=True, requirements={"focused": FOCUSED, **({"driver": DRIVER_CHECK} if handoff else {})},
        regression=EXIT_CHECK)))
    register.write_text(register.read_text() +
        f"| DEC-007 | 2026-01-01 | verification 01 {progress_digest(contract)} | Checks | owner approved |\n")
    commit(p.root)
    if review:
        fixture_round(p, folder / "01-EVIDENCE/reviews/phase-01-r1", base)
    path = folder / "01-EVIDENCE/verification.json"
    verification_fixture(p, contract, path, [FOCUSED, EXIT_CHECK], slow=None, round=1 if review else None)
    commit(p.root)
    return contract, path


@pytest.mark.parametrize("side", ["dvtm"])
@pytest.mark.parametrize("workflow", ["phase", "milestone"])
def test_driver_handoff(tmp_path, side, workflow):
    from test_usage_capture import fixture_driver
    p = ProgressProject(tmp_path, side, workflow, objectives=True)
    (p.root / "tests").mkdir(exist_ok=True)
    (p.root / "tests/job.py").write_text("""import json, sys
from pathlib import Path
def action(name):
    with Path("effects").open("a") as events:
        print(name, file=events)
Path('done').write_text('saved')
if not sys.stdin.readline():
    print(json.dumps(dict(ok=False, status='blocked', reason='missing decision',
                          next='resume with a decision', recovery='done')))
    sys.exit(2)
for name in ('dependent', 'spend', 'deploy'):
    action(name)
print(json.dumps(dict(ok=True, status='complete')))
""")
    (p.root / "tests/probe.py").write_text("""import json, subprocess, sys, tempfile, time
from pathlib import Path
def run(answer):
    with tempfile.TemporaryDirectory() as cwd:
        start = time.monotonic()
        p = subprocess.run([sys.executable, str(Path(__file__).with_name('job.py'))], cwd=cwd,
                           input=answer, text=True, capture_output=True, timeout=3)
        row = json.loads(p.stdout)
        assert p.returncode == (0 if answer else 2)
        log = Path(cwd)/'effects'
        effects = log.read_text().splitlines() if log.exists() else []
        if answer:
            return dict(row, exercised=effects == ['dependent', 'spend', 'deploy'])
        return dict(row, elapsed_ms=int((time.monotonic()-start)*1000),
                    preserved=(Path(cwd)/'done').read_text() == 'saved', dependent_started='dependent' in effects,
                    retried='retry' in effects, spent='spend' in effects, redeployed='deploy' in effects)
print('handoff-result ' + json.dumps(dict(entry='job.py', mode='default', offline=True,
                                         control=run('yes'), unanswered=run(''))))
""")
    commit(p.root)
    if workflow == "phase":
        _, path = verified_roadmap(p, review=False, capture=False, handoff=True)
        def finish(**kw):
            return p.run("complete", "--phase", "1", "--harness", "codex", **kw)
    else:
        notes = p.prepare(verification=VERIFICATION, close=CLOSE, handoff=True)
        def index_reader(project):
            from test_ontology_admission import verify_entry_fixture
            with (project.root / "docs/components/COMPONENTS.md").open("a") as catalog:
                catalog.write(entry("demo.reader", "Provide the fixture answer.", "src/reader.py"))
            verify_entry_fixture(project.root, project.plugin / "skills/components/scripts", workflow="milestone",
                                 target="reader/phase-01", component="demo.reader", positive="fixture answer")
        _, path, _ = verified_candidate(p, notes=notes, change=index_reader)
        private = fixture_driver(p)
        def finish(**kw):
            return attest(p, private, **kw)
    output = subprocess.check_output([sys.executable, "tests/probe.py"], cwd=p.root, text=True).strip()
    observation = json.loads(output.removeprefix("handoff-result "))
    doc = json.loads(path.read_bytes())
    gate = dict(command=DRIVER_CHECK, exit=0, output=output)
    doc["gates"].append(gate)
    original = git_in(p.root, "rev-parse", "HEAD")

    def save_handoff():
        path.write_text(json.dumps(doc))
        # Each variant has one verification commit on the same tested head.
        if workflow == "milestone":
            git_in(p.root, "commit", "-q", "--amend", "--no-edit", "--", str(path))
        else:
            commit(p.root)

    fault = observation["unanswered"]
    for change, reason in [(None, "handoff-result"), (dict(mode="offline-only"), "mode"),
                           (dict(control=dict(observation["control"], status="halted")), "control"),
                           (dict(unanswered=dict(fault, elapsed_ms=3000)), "deadline"),
                           (dict(unanswered=dict(fault, recovery="")), "decision"),
                           (dict(unanswered=dict(fault, spent=True)), "preserve completed")]:
        gate["output"] = "CLI reachable" if change is None else "handoff-result " + json.dumps(observation | change)
        save_handoff()
        finish(error="BAD_VERIFICATION", message=reason)
        git_in(p.root, "reset", "--hard", original)
    gate["output"] = output
    save_handoff()
    finish()


@pytest.mark.parametrize("side", ["dvtm"])
def test_verified_native_roadmap(tmp_path, side):
    from test_usage_capture import fixture_driver
    p = ProgressProject(tmp_path, side, "phase")
    contract, path = verified_roadmap(p)
    args = ["complete", "--phase", "1", "--harness", "codex"]
    p.run(*args, error="CAPTURE_REQUIRED")
    private = fixture_driver(p, "roadmap.01", "phase-01")
    args.append("--usage-stdin")
    (p.root / "tests/acceptance/p01_scan/test_scan.py").write_text("changed")
    commit(p.root)
    p.run(*args, private=private, error="GATE_BLOCKED", message="testlock")
    git_in(p.root, "reset", "--hard", "HEAD~")
    doc = json.loads(path.read_bytes())
    path.write_text(json.dumps(dict(doc, gates=doc["gates"][:1])))
    commit(p.root)
    p.run(*args, private=private, error="BAD_VERIFICATION")
    git_in(p.root, "reset", "--hard", "HEAD~")
    contract.unlink()
    commit(p.root)
    p.run(*args, private=private, error="VERIFICATION_REQUIRED")
    git_in(p.root, "reset", "--hard", "HEAD~")
    ledger = path.parent / "reviews/phase-01-r1/FINDINGS.md"
    ledger.write_text("Unresolved.")
    commit(p.root)
    p.run(*args, private=private, error="FINDINGS")
    git_in(p.root, "reset", "--hard", "HEAD~")
    assert p.run(*args, private=private)["verification"]["usage"] == "observed"
    assert p.run("status")["current_phase"] == "02"


@pytest.mark.parametrize("side", ["dvtm"])
def test_verified_native_roadmap_replay(tmp_path, side):
    p = ProgressProject(tmp_path, side, "phase")
    (p.root / ".gitignore").write_text(".devtools/review_tool.settings.json\n")
    contract, path = verified_roadmap(p, review=False, capture=False)
    args = ["complete", "--phase", "1", "--harness", "codex"]
    register = p.planning / "DECISIONS.md"
    register.write_text(register.read_text().replace("owner approved", "proposed"))
    commit(p.root)
    p.run(*args, error="NEEDS_DEC")
    git_in(p.root, "reset", "--hard", "HEAD~")
    p.run(*args, "--usage-stdin", error="USAGE")
    settings = p.root / ".devtools/review_tool.settings.json"
    settings.write_text(json.dumps(dict(panel_policy="required")))
    p.run(*args, error="UNCOMMITTED")
    settings.unlink()
    git_in(p.root, "switch", "-q", "main")
    settings.write_text(json.dumps(dict(panel_policy="required")))
    commit(p.root)
    git_in(p.root, "switch", "-q", "phase/01-scan")
    p.run(*args, error="BAD_VERIFICATION", message="target")
    git_in(p.root, "branch", "-f", "main", p.project)
    result = p.run(*args)["verification"]
    assert "usage" not in result and result["reviewer"] is None
    receipt = path.parent / "attestation.json"
    assert json.loads(receipt.read_bytes()) == result
    commit(p.root)
    (p.root / "later.py").write_text("unrelated = 1")
    commit(p.root)
    check = ["evidence-check", "--phase", "1"]
    assert p.run(*check)["verification"] == result
    receipt.write_text("{}")
    commit(p.root)
    p.run(*check, error="BAD_VERIFICATION")


def test_verified_native_binding_survives_downgrade(native_progress):
    from test_usage_capture import fixture_driver
    p = native_progress
    policy = p.root / ".devtools/review_tool.settings.json"
    policy.write_text(json.dumps(dict(panel_policy="required")))
    commit(p.root)
    git_in(p.root, "branch", "-f", "main", "HEAD")
    policy.unlink()
    commit(p.root)
    verified_candidate(p)
    attest(p, fixture_driver(p), error="BAD_VERIFICATION")


@pytest.mark.parametrize("part", ["focused", "slow"])
def test_verified_native_record_blocks(native_progress, part):
    from test_usage_capture import fixture_driver
    p = native_progress
    notes, path, _ = verified_candidate(p, selection=dict(VERIFICATION, slow={"command": EXIT_CHECK}))
    focused = "true\n  detail\n\nend" if part == "focused" else "true"
    slow = dict(command=EXIT_CHECK, exit=0, output="false")
    data = json.loads(path.read_bytes())
    data["gates"][0]["output"] = focused
    path.write_text(json.dumps(dict(data, slow=slow)))
    git_in(p.root, "commit", "-q", "--amend", "--no-edit", "--", str(path))
    record = verified_record(p, notes, path, attest(p, fixture_driver(p)))
    prefix, _, rest = record.read_text().partition("slow_cadence:")
    if part == "focused":
        prefix = prefix.replace('  output: "true"', '  output: |\n    true\n      detail\n\n    end')
    note = "  note: Verified separately.\n" if part == "slow" else ""
    valid = (prefix + f'slow_gate:\n  command: "{EXIT_CHECK}"\n  exit: 0\n  output: "false"\n' +
             note + "evidence:" + rest.partition("evidence:")[2])
    record.write_text(valid.replace("detail" if part == "focused" else "false", "different"))
    commit(p.root)
    p.unit("complete", error="BAD_VERIFICATION")
    git_in(p.root, "reset", "--soft", "HEAD~")
    record.write_text(valid)
    commit(p.root)
    assert p.unit("complete")["status"] == "complete"


@pytest.mark.parametrize("source", ["selection", "record"])
def test_verified_native_collection_aliases(native_progress, source):
    import runpy
    p = native_progress
    state = runpy.run_path(str(p.plugin / "skills/process-phase/scripts/milestone_state.py"))
    check = state["verification"]()["validate_commands"]
    p.prepare()
    raw = p.record("reader", "phase-1", 2, FOCUSED, [p.settings], output="true").read_text().replace(
        'slow_cadence:\n  command: "pytest tests"\n  trigger: "at milestone close"\n  reason: "the phase checks only Git"',
        'slow_gate:\n  command: "pytest tests"\n  exit: 0\n  output: done')

    def validate(cmd):
        if source == "selection":
            check({"focused": cmd}, SLOW_SELECTION)
            check({"focused": FOCUSED}, {"command": cmd})
        else:
            state["record_fields"](raw.replace('"pytest tests"', json.dumps(cmd)).encode(), "reader", "phase-1")

    for cmd in ('pytest --collectonly tests', 'pytest "--co" tests', "pytest --co; true",
                "pytest '--collect-only'|cat", "pytest --co", "python -m pytest --collect-only tests"):
        with pytest.raises(state["Refusal"], match="collection|slow gate"):
            validate(cmd)
    validate("python -m pytest -k 'collect or correct' --color=yes tests")


@pytest.mark.parametrize("side", ["dvtm"])
def test_verified_native_roadmap_historical_findings(tmp_path, side):
    from test_review_tool import finding_ledger
    p = ProgressProject(tmp_path, side, "phase")
    _, path = verified_roadmap(p, capture=False)
    parent = git_in(p.root, "rev-parse", "HEAD")
    result = p.run("complete", "--phase", "1", "--harness", "codex")["verification"]
    receipt = path.parent / "attestation.json"
    commit(p.root)
    good = git_in(p.root, "rev-parse", "HEAD")
    git_in(p.root, "reset", "--hard", parent)
    ledger = path.parent / "reviews/phase-01-r1/FINDINGS.md"
    ledger.write_text(finding_ledger("open"))
    commit(p.root)
    result["revision"] = git_in(p.root, "rev-parse", "HEAD")
    result["evidence"][ledger.relative_to(p.root).as_posix()] = progress_digest(ledger)
    git_in(p.root, "restore", "--source", good, "--", str(p.planning / "STATE.md"),
           str(p.planning / "ROADMAP.md"), str(p.planning / "REQUIREMENTS.md"))
    receipt.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    commit(p.root)
    p.run("evidence-check", "--phase", "1", error="FINDINGS")
    git_in(p.root, "reset", "--hard", good)
    assert p.run("evidence-check", "--phase", "1")["verification"]["revision"] == parent


def planning_observation(p, *, milestone=False, base=None, candidate=None):
    """Read the installed status envelope. Even a status usage error exits 0."""
    selector = ("--milestone", "reader", "--phase", "phase-1") if milestone else ("--phase", "01")
    bounds = ("--base", base, "--candidate", candidate) if base else ()
    field = "estimate_actual" if bounds else "planning_growth"
    before = progress_files(p.root)
    state = git_in(p.root, "status", "--porcelain=v2", "--branch")
    result = subprocess.run([p.plugin / "bin/dvt-python", p.plugin / "skills/process-phase/scripts/phase_tool.py",
                             "--format", "json", "status", "--planning", *selector, *bounds],
                            cwd=p.root, env=p.env, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    reply = json.loads(result.stdout)
    assert progress_files(p.root) == before
    assert git_in(p.root, "status", "--porcelain=v2", "--branch") == state
    error = reply.get("error", {})
    if not milestone and error.get("code") == "USAGE" and "unrecognized arguments: --planning" in error["message"]:
        # RED witness only. Ordinary status must succeed, and can never satisfy the opt-in contract.
        ordinary = p.run("status", *selector)
        assert field in ordinary, f"successful ordinary status lacks {field} for {ordinary['current_phase']}"
        pytest.fail("ordinary status exposed planning data without --planning")
    assert reply["ok"] and reply["tool"] == "phase_tool.status", reply
    assert field in reply["data"], reply
    return reply["data"][field]


def planning_words(prefix, count):
    """Count whitespace-separated words, including the heading and table cells."""
    assert len(prefix.split()) < count
    return prefix + "detail " * (count - len(prefix.split()) - 1) + "end\n"


def plan_set_digest(*plans):
    files = {path.name: progress_digest(path) for path in plans}
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


VERIFICATION_ROWS = ("## Verification\n| Gate | Command | Exit |\n|---|---|---|\n"
                     "| G1 | `pytest -q` | 0 |\n")
SECOND_GATE = "| G2 | `python scan.py` | 0 |\n"


@pytest.fixture(params=["phase", "milestone"])
def planning_draft(tmp_path, side, request):
    p = ProgressProject(tmp_path, side, request.param)
    milestone = request.param == "milestone"
    if milestone:
        folder = p.planning / "milestones/reader/notes"
    else:
        p.run("setup", "--base-branch", "main")
        (p.planning / "ROADMAP.md").write_text(ROADMAP)
        folder = p.planning / "phases/01-scan"
    folder.mkdir(parents=True, exist_ok=True)
    return p, milestone, folder


@pytest.mark.parametrize("side", ["dvtm"])
def test_planning_growth_retained_drafts(planning_draft):
    p, milestone, folder = planning_draft
    plan, spec = folder / "reader-plan.md", folder / "phase-1-spec.md"
    first, later = ("phase-1", "phase-2") if milestone else ("01-01-PLAN.md", "01-02-PLAN.md")
    header = "# Reader\n## 4. Phases\n" if milestone else ""
    expected = {}
    for label, total, local, gates in (("initial", 6600, 330, 1), ("previous", 9600, 840, 1),
                                       ("current", 12000, 1186, 2)):
        rows = VERIFICATION_ROWS + SECOND_GATE * (gates - 1)
        core = planning_words('### Phase 1 · List\ndvt-obligation {"id":"list","producer":"phase-1",'
                              '"consumer":"phase-1"}\n' + rows, local)
        rest = planning_words('### Phase 2 · Filter\ndvt-obligation {"id":"filter","producer":"phase-2",'
                              '"consumer":"phase-2"}\n', total - local - len(header.split()))
        if milestone:
            plan.write_text(header + core + rest)
            spec.write_text(planning_words("# Spec\n" + rows, local // 2))
            digest = progress_digest(plan)
            expected[spec.name, label] = (progress_digest(spec), local // 2, gates)
        else:
            (folder / first).write_text(core)
            (folder / later).write_text(rest)
            digest = plan_set_digest(folder / first, folder / later)
        expected["plan", label] = (digest, total, gates)
        expected[first, label] = (hashlib.sha256(core.encode()).hexdigest(), local, gates)
        expected[later, label] = (hashlib.sha256(rest.encode()).hexdigest(), len(rest.split()), 0)
        if label != "current":
            commit(p.root)
    view = planning_observation(p, milestone=milestone)
    for (item, label), counts in expected.items():
        row = view["items"][item][label]
        assert (row["sha256"], row["words"], row["gates"]) == counts, (item, label, row)
        assert row["obligations"] == (2 if item == "plan" else 0 if item == spec.name else 1)
    assert view["owner_required"] is False
    if not milestone:
        plain = p.run("status", "--phase", "01")
        brief = p.run("status", "--brief", "--phase", "01")
        assert set(brief) == {"current_phase", "phase_status", "active_step", "next_step"}
        assert brief.items() <= plain.items() and not {"planning_growth", "estimate_actual"} & plain.keys()


@pytest.mark.parametrize("side", ["dvtm"])
def test_planning_growth_transfers_and_reversion(planning_draft):
    p, milestone, folder = planning_draft
    plan = folder / ("reader-plan.md" if milestone else "01-01-PLAN.md")

    def draft(moved, words, *, outside=False):
        rows = [dict(id=f"O{i}", producer="phase-1" if i <= moved else "phase-2", consumer="phase-2")
                for i in range(1, 4)]
        if moved < 3:
            rows.extend(dict(id=key, producer="phase-2", consumer="phase-2") for key in ("cut", "wait"))
        else:
            rows.extend([dict(id="wait", defer="export"), dict(id="new", producer="phase-1", consumer="phase-1")])
        if outside:
            rows.append(dict(id="CSV", producer="phase-1", consumer="phase-2", scope="outside"))
        markers = "".join("dvt-obligation " + json.dumps(row) + "\n" for row in rows)
        plan.write_text(planning_words("# Plan\n## 4. Phases\nO99 in prose only.\n" + markers + VERIFICATION_ROWS
                                       + SECOND_GATE * (moved == 3), words))
        commit(p.root)
        return progress_digest(plan) if milestone else plan_set_digest(plan)

    initial = draft(0, 200)
    draft(1, 225)
    second = draft(2, 250)
    view = planning_observation(p, milestone=milestone)
    assert view["items"]["plan"]["growth_warnings"] == []  # exactly 25%
    assert not view["transfer_warnings"] and view["owner_required"] is False
    assert set(view["early"]) == {"O1", "O2"}
    third = draft(3, 251)
    view = planning_observation(p, milestone=milestone)
    item = view["items"]["plan"]
    assert item["growth_warnings"] == ["initial"] and item["previous"]["sha256"] == second
    assert item["initial"]["obligations"] == item["current"]["obligations"] == 5
    assert item["current"]["gates"] == 2
    changes = view["changes"]["initial"]
    assert changes["added"] == ["new"] and changes["removed"] == ["cut"]
    assert changes["deferred"] == {"wait": "export"}
    assert changes["transfers"] == {f"O{i}": {"producer": "phase-1", "consumer": "phase-2"} for i in range(1, 4)}
    assert set(view["changes"]["previous"]["transfers"]) == {"O3"}
    assert view["transfer_warnings"] == ["phase-1"] and view["owner_required"] is False
    assert draft(0, 200) == initial
    item = planning_observation(p, milestone=milestone)["items"]["plan"]
    assert item["current"]["sha256"] == item["initial"]["sha256"] == initial
    assert item["previous"]["sha256"] == third
    draft(0, 201, outside=True)
    if milestone:
        plan.write_text(plan.read_text() + "### Phase 3 · Export\n")
    else:
        (folder / "01-02-PLAN.md").write_text("# Export\n")
    view = planning_observation(p, milestone=milestone)
    assert view["owner_required"] is True and "CSV" in view["changes"]["initial"]["added"]
    new = view["items"]["phase-3" if milestone else "01-02-PLAN.md"]
    assert new["initial"] is None and new["previous"] is None and not new["growth_warnings"]


def test_planning_growth_advisory_dispatch(roadmap_scan):
    p = roadmap_scan
    p.prepare_scan()
    p.second.write_text(p.second.read_text() + "More detail.\n" * 150)
    view = planning_observation(p)
    assert "initial" in view["items"][p.second.name]["growth_warnings"]
    assert view["owner_required"] is False
    assert p.run("status", "--brief")["phase_status"] == "tests_approved"
    p.confirm_scan()
    p.approve_scan()
    assert p.run("wave-start", "01", "1")["plans"] == ["01-01"]
    p.blocked("missing wave accepted|prototype", *START_FILTER)


def estimate_line(low, high, source=2):
    return "dvt-estimate " + json.dumps(dict(fixtures=[low, high], source=[1, source], tests=[0, 0])) + "\n"


def cost_commit(p):
    commit(p.root)
    return git_in(p.root, "rev-parse", "HEAD")


def check_cost_history(p, frozen, edited, *, milestone=False, original=None):
    """Use actual retained endpoints, including candidates older than the checkout."""
    source = p.root / "src"
    source.mkdir(exist_ok=True)
    old = source / "original.py"
    old.write_text("unchanged = True\n" * 20)
    deleted = source / "obsolete.py"
    deleted.write_text("obsolete = True\n" * 8)
    base = cost_commit(p)
    old.rename(source / "renamed.py")
    deleted.unlink()
    fixture = p.root / "tests/fixtures/space and\ttab\nδ.txt"
    fixture.parent.mkdir(parents=True)
    (source / "reader.py").write_text("x = 1\n" * 4)
    (p.root / "tests/test_reader.py").write_text("def test_read(): assert True\n")
    generated = p.root / "generated/reader.py"
    generated.parent.mkdir()
    generated.write_text("# generated\n" * 2)
    candidates = {0: cost_commit(p)}
    for size in (5400, 8100, 9500):
        fixture.write_text("entry\n" * size)
        candidates[size] = cost_commit(p)
    approved = edited.read_text()
    edited.write_text(approved.replace("2700" if milestone else "1700", "9999"))
    stale = cost_commit(p)
    assert candidates[9500] != stale
    for size, candidate in candidates.items():
        cost = planning_observation(p, milestone=milestone, base=base, candidate=candidate)
        assert (cost["base"], cost["candidate"], cost["estimate_sha256"]) == (base, candidate, frozen)
        if original:
            assert cost["original_sha256"] == original
        rows = cost["categories"]
        for name, added, estimate, ratio in (("fixtures", size, [2000, 2700], size / 2700),
                                             ("source", 4, [1 if milestone else 2, 2], 2),
                                             ("tests", 1, [0, 0], None), ("generated", 2, None, None)):
            row = rows[name]
            assert (row["added"], row["estimate"]) == (added, estimate), (name, row)
            if ratio is None:
                assert row["ratio"] is None
            else:
                assert row["ratio"] == pytest.approx(ratio, abs=0.005)
        if size:
            assert fixture.relative_to(p.root).as_posix() in rows["fixtures"]["paths"]
        if size <= 5400:
            assert cost["questions"] == []
        else:
            question, = cost["questions"]
            assert question["category"] == "fixtures" and question["id"]
            assert re.search("next planning|close", question["consumer"], re.I)
            assert str(size) in question["question"] and "2700" in question["question"]
    # Even an edit inside the measured range cannot change the denominator.
    cost = planning_observation(p, milestone=milestone, base=base, candidate=stale)
    assert cost["estimate_sha256"] == frozen and cost["categories"]["fixtures"]["estimate"] == [2000, 2700]
    assert [q["category"] for q in cost["questions"]] == ["fixtures"]
    # With the edit as the base the estimate no longer has a binding.
    fixture.write_text(fixture.read_text() + "more\n")
    cost = planning_observation(p, milestone=milestone, base=stale, candidate=cost_commit(p))
    assert cost["reason"] and cost["categories"]["fixtures"]["added"] == 1
    assert cost["original_sha256"] == (original or frozen)
    assert cost["categories"]["fixtures"]["ratio"] is None and not cost["questions"]
    # Conversely, matching input bytes alone cannot replace the ruling or plan-set manifest.
    edited.write_text(approved)
    binding = edited.parent / ("phase-1-ruling.md" if milestone else f"01-EVIDENCE/dedup/plan-sets/{frozen}.json")
    binding.unlink()
    unbound = cost_commit(p)
    fixture.write_text(fixture.read_text() + "again\n")
    cost = planning_observation(p, milestone=milestone, base=unbound, candidate=cost_commit(p))
    assert cost["reason"] and cost["categories"]["fixtures"]["ratio"] is None and not cost["questions"]


def test_estimate_actual_roadmap(roadmap_scan):
    p = roadmap_scan
    p.prepare_scan()
    for plan, upper in ((p.first, 1000), (p.second, 1700)):
        plan.write_text(plan.read_text() + "\n" + estimate_line(1000, upper, source=1))
    p.confirm_scan()
    p.approve_scan()
    frozen = plan_set_digest(p.first, p.second)
    assert frozen in (p.planning / "STATE.md").read_text()
    check_cost_history(p, frozen, p.second)


def test_estimate_actual_milestone(native_progress):
    p = native_progress
    notes = p.prepare(verification=VERIFICATION)
    spec, approval = notes / "phase-1-spec.md", notes / "phase-1-approval.json"
    text = spec.read_text() + "\n## 10. Size\n"
    receipt = json.loads(approval.read_bytes())
    for upper in (2200, 2700):
        spec.write_text(text + estimate_line(2000, upper))
        receipt.update(spec_sha256=progress_digest(spec), previous=progress_digest(approval))
        p.decide(notes, receipt)
        approval.write_text(json.dumps(receipt))
        commit(p.root)
        if upper == 2200:
            original = progress_digest(spec)
    assert p.unit("check")["spec_sha256"] == progress_digest(spec)
    check_cost_history(p, progress_digest(spec), spec, milestone=True, original=original)


def check_unestimated(p, *, milestone):
    base = git_in(p.root, "rev-parse", "HEAD")
    (p.root / "reader.py").write_text("x = 1\n")
    (p.root / "binary.dat").write_bytes(b"\x00\x01")
    candidate = cost_commit(p)
    cost = planning_observation(p, milestone=milestone, base=base, candidate=candidate)
    assert re.search("missing|no estimate|unestimated", cost["reason"], re.I)
    assert cost["categories"]["source"]["added"] == 1 and not cost["questions"]
    assert all(row["estimate"] is None and row["ratio"] is None for row in cost["categories"].values())
    assert "binary.dat" in cost["unknown"]
    selector = ("--milestone", "reader", "--phase", "phase-1") if milestone else ("--phase", "01")
    for args, reason in ((("--base", base), "candidate|together"),
                         (("--candidate", candidate), "base|together"),
                         (("--base", base, "--candidate", "HEAD"), "full|commit ID"),
                         (("--base", candidate, "--candidate", base), "ancestor|descend")):
        p.run("status", "--planning", *selector, *args, error=re.compile(reason, re.I), code=0)


def test_estimate_actual_missing_roadmap(roadmap_scan):
    p = roadmap_scan
    p.prepare_scan()
    p.approve_scan()
    check_unestimated(p, milestone=False)


def test_estimate_actual_missing_milestone(native_progress):
    p = native_progress
    p.prepare()
    check_unestimated(p, milestone=True)


def test_estimate_actual_retained_prose(native_progress):
    p = native_progress
    notes = p.planning / "milestones/reader/notes"
    notes.mkdir(parents=True)
    plan, spec = notes / "reader-plan.md", notes / "phase-1-spec.md"
    plan.write_text("# Reader\n### Phase 1 · Read\n")
    command = f"ruling: owner approved {plan.relative_to(p.root)} sha256 {progress_digest(plan)}"
    p.record("reader", "plan", 1, command, [plan], '"n/a -- ruling"')
    spec.write_text("# Read\n## 10. Size\n" + estimate_line(2000, 2700))
    draft = cost_commit(p)
    gate = notes / "phase-1-gate.md"
    gate.write_text("# Phase 1 owner gate\n\nOwner approved the spec and estimates on these bytes.\n\n"
                    "## Bound inputs (SHA-256)\n\n"
                    f"    {progress_digest(plan)}  {plan.name}\n    {progress_digest(spec)}  {spec.name}\n")
    approved = cost_commit(p)
    (p.root / "reader.py").write_text("x = 1\n" * 6)
    end = cost_commit(p)
    for start in (draft, approved):
        cost = planning_observation(p, milestone=True, base=start, candidate=end)
        row = cost["categories"]["source"]
        assert row["added"] == 6
        if start == draft:
            assert row["ratio"] is None and cost["reason"] and not cost["questions"]
        else:
            assert cost["estimate_sha256"] == progress_digest(spec) and row["ratio"] == 3
            assert [q["category"] for q in cost["questions"]] == ["source"]


def test_planning_growth_empty_and_removed(tmp_path):
    p = ProgressProject(tmp_path, "dvtm", "milestone")
    folder = p.planning / "milestones/reader/notes"
    folder.mkdir(parents=True)
    plan, spec = folder / "reader-plan.md", folder / "phase-1-spec.md"
    plan.write_bytes(b"")
    spec.write_text("# Spec\n" + VERIFICATION_ROWS)
    commit(p.root)
    spec.unlink()
    plan.write_text("# Reader\n## 4. Phases\n### Phase 1\n" + VERIFICATION_ROWS
                    + "## 5. Later\n## 9. Verification story\n| Phase | Selection |\n|---|---|\n| 1 | pytest |\n")
    items = planning_observation(p, milestone=True)["items"]
    assert items["plan"]["initial"]["words"] == 0 and items["plan"]["growth_warnings"] == []
    assert items["plan"]["current"]["gates"] == 2 and items["phase-1"]["current"]["gates"] == 1
    assert items[spec.name]["current"] is None and items[spec.name]["previous"]["gates"] == 1


def test_estimate_actual_partial_set_and_pointer(tmp_path):
    p = RoadmapScan(tmp_path, "dvtp", "phase", objectives=True)
    p.prepare_scan()
    p.first.write_text(p.first.read_text() + "\n" + estimate_line(1, 2))
    p.second.write_text(p.second.read_text() + '\ndvt-estimate {"source":[1,1]}\n')
    p.confirm_scan()
    p.approve_scan()
    original = plan_set_digest(p.first, p.second)
    p.run("advance", "--to", "gaps_found")
    p.second.write_text(p.second.read_text().replace("[1,1]", "[1,2]"))
    p.run("dedup-init", "01", "--gap-plan", "01-02", "--base", git_in(p.root, "rev-parse", "HEAD"))
    p.approve_scan(manual_gap=True)
    base = git_in(p.root, "rev-parse", "HEAD")
    frozen = plan_set_digest(p.first, p.second)
    state = p.planning / "STATE.md"
    state.write_text(state.read_text().replace(frozen, original))
    stale = cost_commit(p)
    (p.root / "added.py").write_text("return_value = 1\n" * 9)
    candidate = cost_commit(p)
    p.first.unlink()  # the selected set lives at the base, independent of the worktree
    cost = planning_observation(p, base=base, candidate=candidate)
    assert cost["original_sha256"] == original and cost["estimate_sha256"] == frozen
    assert cost["categories"]["source"]["original"] == [2, 3]
    assert cost["categories"]["source"]["estimate"] == [2, 4]
    assert cost["categories"]["fixtures"]["estimate"] is None
    assert [q["category"] for q in cost["questions"]] == ["source"]
    cost = planning_observation(p, base=stale, candidate=candidate)
    assert cost["reason"] and cost["categories"]["source"]["ratio"] is None


def test_estimate_actual_prose_revisions(tmp_path):
    p = ProgressProject(tmp_path, "dvtm", "milestone")
    notes = p.planning / "milestones/reader/notes"
    notes.mkdir(parents=True)
    plan, spec, gate = notes / "reader-plan.md", notes / "phase-1-spec.md", notes / "phase-1-gate.md"
    plan.write_text("# Reader\n### Phase 1 · Read\n")
    command = f"ruling: owner approved {plan.relative_to(p.root)} sha256 {progress_digest(plan)}"
    p.record("reader", "plan", 1, command, [plan], '"n/a -- ruling"')
    ruling = "Owner approved the spec and estimates on these bytes."
    example = "Owner refused.\n\nExample\n~~~\n" + ruling + "\n~~~"
    revisions = []
    delegated = ("2026-12-14 · delegated approval (auto=true), under 001-plan.md and auto-intake.md.\n\n"
                 "Adopt §7, the verification scope and estimates on these bytes. Continue with the failing cases.")
    for upper, decision in ((1, ruling), (2, delegated), (1, ruling), (1, example)):
        spec.write_text("# Read\n## 10. Size\n" + estimate_line(1, 2, source=upper)
                        + "## 11. Approval\n" + estimate_line(1, 2, source=100))
        gate.write_text("# Phase 1 owner gate\n\n" + decision + "\n\n## Bound inputs (SHA-256)\n\n"
                        f"    {progress_digest(plan)}  {plan.name}\n    {progress_digest(spec)}  {spec.name}\n")
        revisions.append(cost_commit(p))
    (p.root / "reader.py").write_text("value = 1\n" * 3)
    candidate = cost_commit(p)
    cost = planning_observation(p, milestone=True, base=revisions[2], candidate=candidate)
    assert [row["estimates"]["source"][1] for row in cost["approvals"]] == [1, 2, 1]
    assert cost["categories"]["source"]["ratio"] == 3
    cost = planning_observation(p, milestone=True, base=revisions[3], candidate=candidate)
    assert cost["reason"] and cost["categories"]["source"]["ratio"] is None and not cost["questions"]


@pytest.mark.parametrize("side", ["dvtm"])
def test_planning_growth_r1_regression_reactivated(planning_draft):
    p, milestone, folder = planning_draft
    plan = folder / ("reader-plan.md" if milestone else "01-01-PLAN.md")
    producer, consumer = ("phase-1", "phase-2") if milestone else ("01", "02")
    active = dict(producer=producer, consumer=consumer)
    for count in (0, 2, 3):
        rows = [dict(id=key, **(active if i < count else {"defer": "export"}))
                for i, key in enumerate(("csv", "pdf", "txt"))]
        plan.write_text("".join("dvt-obligation " + json.dumps(row) + "\n" for row in rows))
        if count < 3:
            commit(p.root)
    view = planning_observation(p, milestone=milestone)
    assert view["changes"]["initial"]["transfers"] == dict(csv=active, pdf=active, txt=active)
    assert view["changes"]["previous"]["transfers"] == dict(txt=active)
    assert view["transfer_warnings"] == [producer] and not view["owner_required"]


@pytest.mark.parametrize("case", ["rejected", "retained", "fenced", "example", "subsection", "appendix", "misplaced"])
def test_estimate_actual_r1_regression_prose(native_progress, case):
    p = native_progress
    notes = p.planning / "milestones/reader/notes"
    notes.mkdir(parents=True)
    plan, spec = notes / "reader-plan.md", notes / "phase-1-spec.md"
    plan.write_text("# Reader\n")
    decision = "Adopt §7, the verification scope and estimates on these bytes."
    if case == "rejected":
        decision += " REJECTED"
    elif case == "retained":
        decision += " Continue with the failing cases after measured entry."
    detail = {"fenced": "  ~~~~text\n~~~\n# 11 items\n  ~~~~~\n",
              "example": "```text\n" + estimate_line(1, 100, source=50) + "```\n",
              "subsection": "### 1. Detail\n", "appendix": "## Appendix\n"}.get(case, "")
    heading = "## 9. Scope\n### 10. Detail\n" if case == "misplaced" else "## 10. Size\n"
    spec.write_text("# Read\n" + heading + detail + estimate_line(1, 2))
    (notes / "phase-1-gate.md").write_text(
        "2026-12-14 · delegated approval (auto=true), under 001-plan.md and auto-intake.md.\n\n"
        f"{decision}\n\n## Bound inputs (SHA-256)\n\n"
        f"    {progress_digest(plan)}  {plan.name}\n    {progress_digest(spec)}  {spec.name}\n")
    base = cost_commit(p)
    (p.root / "reader.py").write_text("x = 1\n" * 6)
    cost = planning_observation(p, milestone=True, base=base, candidate=cost_commit(p))
    row = cost["categories"]["source"]
    assert row["added"] == 6
    if case in ("rejected", "appendix", "misplaced"):
        assert row["ratio"] is None and cost["reason"] and not cost["questions"]
    else:
        assert cost["estimate_sha256"] == progress_digest(spec) and row["ratio"] == 3


def test_planning_growth_r1_regression_sections(native_progress):
    p = native_progress
    notes = p.planning / "milestones/reader/notes"
    notes.mkdir(parents=True)
    section = ("### Phase 1 · Read\r\n### 1. Detail\r\n## Verification\r\n"
               "   ````md\r\n```\r\n### Phase 9\r\n- **Verify:** example\r\n"
               'dvt-obligation {"id":"example","defer":"later"}\r\n# comment\r\n  `````\r\n'
               "| Case |\r\n|---|\r\n| Read |\r\n| List |\r\n").encode()
    plan = notes / "reader-plan.md"
    plan.write_bytes(b"## 4. Phases\r\n" + section + b"## Appendix\r\nExtra\r\n")
    items = planning_observation(p, milestone=True)["items"]
    assert "phase-9" not in items
    first = items["phase-1"]["current"]
    assert first["sha256"] == hashlib.sha256(section).hexdigest() and first["words"] == len(section.split())
    for row in (first, items["plan"]["current"]):
        assert (row["gates"], row["obligations"]) == (2, 0)


@pytest.mark.parametrize("ending", ["## Verification\n", " ~~~md\ndvt-obligation example only\n"],
                         ids=["verification", "open-fence"])
def test_planning_growth_r1_regression_roadmap_files(roadmap_scan, ending):
    p = roadmap_scan
    folder = p.planning / "phases/01-scan"
    folder.mkdir(parents=True, exist_ok=True)
    first, second = folder / "01-01-PLAN.md", folder / "01-02-PLAN.md"
    first.write_text(ending)
    second.write_text('| Name |\n|---|\n| Reader |\ndvt-obligation {"id":"csv","defer":"later"}\n')
    total = planning_observation(p)["items"]["plan"]["current"]
    assert (total["sha256"], total["obligations"], total["gates"]) == (plan_set_digest(first, second), 1, 0)
    first.write_text('dvt-obligation {"id":"csv","defer":"elsewhere"}\n')
    p.run("status", "--planning", "--phase", "01", error="PLANNING", code=0, message="distinct obligation")
    # Issue 228: no ledger cell can hold an ID that spans lines, so planning refuses it before review.
    first.write_text('dvt-obligation {"id":"export\\ncsv","defer":"elsewhere"}\n')
    p.run("status", "--planning", "--phase", "01", error="PLANNING", code=0, message="one line")


@pytest.mark.parametrize("side", ["dvtm"])
def test_planning_obligation_ids_fit_a_ledger_cell(side):
    import runpy
    reader = runpy.run_path(str(ROOT / "plugins" / side / "skills/process-phase/scripts/phase_tool.py"))["obligation_map"]
    line = 'dvt-obligation {"id":%s,"defer":"later"}\n'
    for key in ("export\ncsv", "a\u2028b", "a\rb", "a\x0bb"):
        with pytest.raises(ValueError, match="one line"):
            reader(line % json.dumps(key))
    # Surrounding whitespace is stripped by the ledger reader, and a pipe is written escaped.
    for key in ("list", " list ", "csv\n", "a|b", "two words"):
        assert list(reader(line % json.dumps(key))) == [key]


@pytest.mark.parametrize("side", ["dvtm"])
def test_estimate_actual_r2_regression_numbered_title(side):
    import runpy
    reader = runpy.run_path(str(ROOT / "plugins" / side / "skills/process-phase/scripts/phase_tool.py"))
    ranges = reader["estimate_ranges"]
    estimate = b'dvt-estimate {"source":[1,2]}\n'
    title = "# 01 — Reader Spec\n\n".encode()
    assert ranges(title + b"## 10. Size\n" + estimate, spec=True) == {"source": [1, 2]}
    assert ranges("# 10 — Reader Spec\n".encode() + estimate, spec=True) == {}
    assert ranges(title + b"## 9. Scope\n### 10. Detail\n" + estimate, spec=True) == {}
    assert ranges(b"# 9. Scope\n## 10. Detail\n" + estimate, spec=True) == {}
    assert ranges(b"# 10) Size\n## 1. Detail\n" + estimate, spec=True) == {"source": [1, 2]}


def test_planning_growth_r2_regression_closing_hashes(native_progress):
    p = native_progress
    notes = p.planning / "milestones/reader/notes"
    notes.mkdir(parents=True)
    section = b"### Phase 1\n## Verification ##\n| Case |\n|---|\n| Read |\n"
    (notes / "reader-plan.md").write_bytes(b"## 4. Phases\n" + section + b"## Verification##\n")
    row = planning_observation(p, milestone=True)["items"]["phase-1"]["current"]
    assert row["gates"] == 1
    assert row["sha256"] == hashlib.sha256(section).hexdigest() and row["words"] == len(section.split())


def test_wave_accept_alternate_review_receipt_override_and_replay(project):
    import runpy

    def ok(*args):
        code, res = phase(project, *args)
        assert code == 0, res
        return res

    def commit_file(path, text, msg):
        path.write_text(text)
        git_in(project, "add", str(path))
        git_in(project, "commit", "-qm", msg)
        return git_in(project, "rev-parse", "HEAD")

    cfg = project / ".devtools/components_index.settings.json"
    cfg.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(project / "scripts/components_index.settings.json", cfg)
    first, module = admitted_project(project)
    base = git_in(project, "rev-parse", "HEAD")
    integration = ok("wave-start", "01", "1")["data"]["integration_branch"]
    git_in(project, "switch", "-q", integration)
    candidate = commit_file(module, "def run():\n    return 1\n\ndef extra_job():\n    return 2\n", "candidate")
    audit = ok("dedup-audit", "01-01", "--base", base, "--candidate", candidate, "--driver", "codex")
    packet = json.loads((project / audit["data"]["folder"] / "packet.json").read_text())
    assert packet["inventory"]

    evidence_rel = (first.parent / "01-EVIDENCE").relative_to(project).as_posix()
    proj_rel, diff_rel = f"{evidence_rel}/alt-inputs/projection.json", f"{evidence_rel}/alt-inputs/diff.patch"
    proj_path, diff_path = project / proj_rel, project / diff_rel
    proj_path.parent.mkdir(parents=True, exist_ok=True)
    proj_keys = ("base", "candidate", "scope", "packet_sha256", "inventory", "files")
    proj_text = json.dumps({k: packet[k] for k in proj_keys}, sort_keys=True)
    proj_path.write_text(proj_text)
    diff_path.write_text(packet["diff"])

    receipt_rel = f"{evidence_rel}/alt-review"
    receipt_dir = project / receipt_rel
    review_tool = ".claude/skills/process-phase/scripts/review_tool.py"
    code, out = tool(
        project, "brief", receipt_rel, "--subject", "spec", "--question",
        "Audit dedup packet projection and product diff", "--file", proj_rel, "--file", diff_rel, script=review_tool,
    )
    assert code == 0, out

    helper = runpy.run_path(str(project / review_tool))
    agy_model = helper["AGY_MODEL"]
    agy_argv, agy_stdout = helper["command"]("agy", {"agy_model": agy_model})
    brief_sha = hashlib.sha256((receipt_dir / "BRIEF.md").read_bytes()).hexdigest()
    packet_brief_sha = hashlib.sha256((receipt_dir / "brief.json").read_bytes()).hexdigest()
    rows = [{"id": r["id"], "verdict": "ok", "counterpart": None, "search": "jobs", "reason": "no duplicate"}
            for r in packet["inventory"]]

    def write_receipt(run_overrides=None, review_rows=None, verdict="APPROVE"):
        body = {"packet_sha256": packet["packet_sha256"], "candidate": candidate,
                "rows": rows if review_rows is None else review_rows}
        raw = f"```json\n{json.dumps(body)}\n```\n\nVERDICT: {verdict}\n".encode()
        (receipt_dir / "review.md").write_bytes(raw)
        run_data = {
            "state": "done", "exit": 0, "reviewer": "agy", "model": agy_model, "observed_model": agy_model,
            "effort": "high", "effort_control": {"argv": ["--effort", "high"]}, "transport": "agy",
            "argv": agy_argv, "stdout": agy_stdout, "brief_sha256": brief_sha,
            "packet_brief_sha256": packet_brief_sha, "review_sha256": hashlib.sha256(raw).hexdigest(),
        }
        if run_overrides:
            run_data.update(run_overrides)
        run_bytes = json.dumps(run_data).encode()
        (receipt_dir / "run.json").write_bytes(run_bytes)
        return raw, run_bytes

    def restore_receipt():
        (receipt_dir / "review.md").write_bytes(valid_review)
        (receipt_dir / "run.json").write_bytes(valid_run)

    def refuse(*args, expected_ref=base):
        assert phase(project, *args)[0] == 1
        assert git_in(project, "rev-parse", "main") == expected_ref

    valid_review, valid_run = write_receipt()
    git_in(project, "switch", "-q", "main")
    accept = ("wave-accept", "01", "1", "--candidate", candidate)
    receipt_flag = ("--review-receipt", f"01-01={receipt_rel}")
    propose = (*accept, "--propose-override")

    for args in (accept, (*accept, *receipt_flag), (*propose, "--review-receipt", "01-01=../alt-review"),
                 (*propose, "--review-receipt", f"01-02={receipt_rel}")):
        refuse(*args)
    outside = project.parent / "outside-alt-review"
    shutil.copytree(receipt_dir, outside)
    escape_rel = f"{evidence_rel}/alt-escape"
    escape_link = project / escape_rel
    escape_link.symlink_to(outside)
    try:
        refuse(*propose, "--review-receipt", f"01-01={escape_rel}")
    finally:
        escape_link.unlink(missing_ok=True)
        shutil.rmtree(outside, ignore_errors=True)

    for kwargs in (
        {"run_overrides": {"model": "wrong-model", "observed_model": "wrong-model"}},
        {"run_overrides": {"exit": False}},
        {"run_overrides": {"review_sha256": "0" * 64}}, {"review_rows": []}, {"verdict": "CHANGES_REQUESTED"},
    ):
        write_receipt(**kwargs)
        refuse(*propose, *receipt_flag)
    (receipt_dir / "run.json").write_bytes(valid_run[:-1] + b', "exit": 0}')
    refuse(*propose, *receipt_flag)
    restore_receipt()

    proj_path.write_text("{}")
    refuse(*propose, *receipt_flag)
    proj_path.write_text(proj_text)
    diff_path.unlink()
    refuse(*propose, *receipt_flag)
    diff_path.write_text(packet["diff"])

    review_dir = project / audit["data"]["folder"] / "review"
    record_clean_fixture_review(project, audit["data"])
    try:
        refuse(*propose, *receipt_flag)
    finally:
        (review_dir / "review.md").unlink(missing_ok=True)
        (review_dir / "run.json").unlink(missing_ok=True)

    settings = project / ".devtools/review_tool.settings.json"
    settings.parent.mkdir(exist_ok=True)
    orig_settings = settings.read_text() if settings.exists() else None
    settings.write_text('{"panel_policy":"required"}')
    try:
        refuse(*propose, *receipt_flag)
    finally:
        if orig_settings is None:
            settings.unlink(missing_ok=True)
        else:
            settings.write_text(orig_settings)

    proposal = ok(*propose, *receipt_flag)
    findings = proposal["data"]["proposal"]["findings"]
    assert any(f.get("kind") == "reviewer" and f.get("scope") == "01-01" for f in findings), findings
    marker = proposal["data"]["proposal"]["scope"]

    for side in ("dvtp", "dvtm"):
        plugin = str(ROOT / "plugins" / side / "skills/process-phase/scripts/phase_tool.py")
        code, out = tool(project, "--format", "json", *propose, *receipt_flag, script=plugin)
        assert code == 0, out
        assert json.loads(out)["data"]["proposal"]["scope"] == marker
        assert tool(project, "--format", "json", *accept, *receipt_flag, script=plugin)[0] == 1
        assert git_in(project, "rev-parse", "main") == base

    refuse(*accept, "--override", "--dec", "DEC-001", *receipt_flag)
    refuse(*accept, "--override", "--dec", "DEC-999", *receipt_flag)

    git_in(project, "switch", "-q", integration)
    register = project / ".planning/DECISIONS.md"
    dec_line = f"| DEC-002 | Owner approves alternate review | {marker} |\n"
    decided = commit_file(register, register.read_text() + dec_line, "record alternate review override")
    changed_src = "def run():\n    return 1\n\ndef extra_job():\n    return 3\n"
    changed = commit_file(module, changed_src, "changed candidate after decision")
    git_in(project, "switch", "-q", "main")

    override = ("--override", "--dec", "DEC-002", *receipt_flag)
    refuse("wave-accept", "01", "1", "--candidate", changed, *override)
    git_in(project, "branch", "-f", integration, decided)

    tampered_rows = [{**r, "reason": "tampered after proposal"} for r in rows]
    write_receipt(review_rows=tampered_rows)
    refuse("wave-accept", "01", "1", "--candidate", decided, *override)

    restore_receipt()
    ok("wave-accept", "01", "1", "--candidate", decided, *override)
    assert git_in(project, "rev-parse", "main") == decided

    write_receipt(review_rows=tampered_rows)
    refuse("wave-start", "01", "2", expected_ref=decided)
    restore_receipt()
    ok("wave-start", "01", "2")


@pytest.fixture(params=["dvtp"])
def desktop_roadmap(tmp_path, request):
    p = ProgressProject(tmp_path, request.param, "phase")
    p.run("setup", "--base-branch", "main")
    (p.planning / "ROADMAP.md").write_text(ROADMAP + PHASE_BLOCK % ("1.1", "Gap", "gap", "not_started"))
    git_in(p.root, "switch", "-qc", "phase/01-scan")
    p.run("branch", "--set", "phase/01-scan")
    p.run("init", "--phase", "01")
    commit(p.root)
    journal = tmp_path / ".local/state/dev-tools-usage/journal.json"
    journal.parent.mkdir(parents=True)
    journal.write_text('{"session":"journal-canary-172"}')
    os.utime(journal, (1, 2))
    (tmp_path / "sitecustomize.py").write_text(
        "import os, sys\n"
        "def guard(event, args):\n"
        "    if event == 'open' and args[0] == os.environ['FIXTURE_JOURNAL']:\n"
        "        os._exit(92)\n"
        "sys.addaudithook(guard)\n")
    p.env.update(PYTHONPATH=str(tmp_path), FIXTURE_JOURNAL=str(journal))
    return p


def desktop_status(p, policy, binding, action, number="01", *, script=None):
    expected = dict(policy=policy, binding=binding, verification="unverified", action=action)
    script = script or p.plugin / "skills/process-phase/scripts/phase_tool.py"
    for fmt in ("json", "md"):
        result = subprocess.run([sys.executable, script, "--format", fmt, "status", "--phase", number],
                                cwd=p.root, env=p.env, capture_output=True, text=True)
        assert result.returncode == 0, result.stderr
        for private in ("turn-canary-172", "journal-canary-172", p.env["FIXTURE_JOURNAL"]):
            assert private not in result.stdout + result.stderr
        if fmt == "json":
            data = json.loads(result.stdout)["data"]
            assert data["usage"] == expected
        else:
            line, = (s for s in result.stdout.splitlines() if s.startswith("usage: "))
            assert json.loads(line.removeprefix("usage: ")) == expected
    assert Path(p.env["FIXTURE_JOURNAL"]).stat().st_atime_ns == 1_000_000_000
    return data


def test_desktop_usage_status(desktop_roadmap):
    p = desktop_roadmap
    installer = p.plugin / "skills/commit-checks/scripts/install.py"
    subprocess.run([sys.executable, installer, "--root", p.root], cwd=p.root, env=p.env, check=True)
    data = desktop_status(p, "optional", "missing", "continue_unmeasured")
    hook = data["readiness"]["hook"]
    assert (hook["state"], hook["detail"]) == ("managed", "active")
    p.env["DVT_CURRENT_TURN"] = "turn-canary-172"
    assert desktop_status(p, "optional", "present", "continue_unmeasured")["readiness"]["hook"] == hook
    assert p.run("status", "--phase", "01", "--brief") == dict(
        current_phase="01", phase_status="not_started", active_step=None, next_step="discuss")
    git_in(p.root, "config", "--unset", "core.hooksPath")
    assert desktop_status(p, "optional", "present", "continue_unmeasured")["readiness"]["hook"]["state"] == "missing"


def desktop_selection(p, capture, defect=None):
    path = p.planning / "01-DVT-VERIFICATION.json"
    context = p.planning / "phases/01-scan/01-CONTEXT.md"
    selection = dict(format="roadmap-verification/1", phase="01", project=p.project, planning_dir=p.planning.name,
                     branch="phase/01-scan", base_branch="main", base=p.project, driver="codex", dec="DEC-007",
                     context_sha256=progress_digest(context), capture=capture, review=False, refactoring=True,
                     requirements={"focused": FOCUSED}, regression=EXIT_CHECK)
    invalid = {"phase": "01.1", "branch": "main", "driver": "unknown", "context_sha256": "0"*64,
               "base": "HEAD", "project": "0"*40, "planning_dir": ".planning"}
    if defect in invalid:
        selection[defect] = invalid[defect]
    raw = json.dumps(selection)
    if defect == "duplicate":
        raw = '{"capture": false,' + raw[1:]
    path.write_text("{" if defect == "syntax" else raw)
    digest = "0"*64 if defect == "digest" else progress_digest(path)
    row = f"| DEC-007 | 2026-01-01 | verification 01 {digest} | Checks | owner approved |\n"
    with (p.planning / "DECISIONS.md").open("a") as log:
        log.write("\n" + row)
        if defect == "conflict":
            log.write(row.replace("owner approved", "proposed"))
    if defect == "symlink":
        target = path.with_suffix(".saved")
        path.rename(target)
        path.symlink_to(target.name)
    commit(p.root)
    return path


def test_desktop_usage_selected(desktop_roadmap):
    p = desktop_roadmap
    selection = desktop_selection(p, True)
    desktop_status(p, "required", "missing", "arrange_capture")
    p.env["DVT_CURRENT_TURN"] = "turn-canary-172"
    desktop_status(p, "required", "present", "check_entry")
    desktop_status(p, "optional", "present", "continue_unmeasured", "01.1")
    selection.unlink()
    desktop_status(p, "pending", "present", "resolve_policy")
    commit(p.root)
    del p.env["DVT_CURRENT_TURN"]
    desktop_status(p, "pending", "missing", "resolve_policy")


@pytest.mark.parametrize("defect", ["digest", "context_sha256", "branch", "driver", "phase", "syntax",
                                    "base", "project", "planning_dir",
                                    "duplicate", "conflict", "symlink"])
def test_desktop_usage_invalid(desktop_roadmap, defect):
    desktop_selection(desktop_roadmap, True, defect)
    desktop_status(desktop_roadmap, "pending", "missing", "resolve_policy")


def test_desktop_usage_governed(desktop_roadmap):
    from test_governed_completion import governance

    p = desktop_roadmap
    desktop_selection(p, False)
    desktop_status(p, "optional", "missing", "continue_unmeasured")
    governance(p.root, p.plugin, "phase", "codex")
    path = p.root / ".devtools/feature-choices.json"
    choices = json.loads(path.read_bytes())
    capture, = (row for row in choices["choices"] if row["feature"] == "capture")
    capture["decision"] = "enable"
    path.write_text(json.dumps(choices))
    commit(p.root)
    desktop_status(p, "required", "missing", "arrange_capture")
    capture["decision"] = "decline"
    path.write_text(json.dumps(choices))
    desktop_status(p, "pending", "missing", "resolve_policy")
    capture["decision"] = "enable"
    choices["choices"].remove(capture)
    path.write_text(json.dumps(choices))
    commit(p.root)
    desktop_status(p, "pending", "missing", "resolve_policy")


def test_desktop_usage_external_source(tmp_path):
    scripts = tmp_path / "external/scripts"
    shutil.copytree(ROOT / "skills/phase/process-phase/scripts", scripts)
    repo = tmp_path / "project"
    planning = repo / ".planning"
    planning.mkdir(parents=True)
    (planning / "STATE.md").write_text("---\ncurrent_phase: 01\nphase_status: not_started\n---\n")
    (planning / "ROADMAP.md").write_text(ROADMAP)
    git_in(repo, "init", "-qb", "main")
    commit(repo)
    base = git_in(repo, "rev-parse", "HEAD")
    git_in(repo, "switch", "-qc", "phase/01-scan")

    def usage():
        raw = subprocess.check_output([sys.executable, scripts / "phase_tool.py", "--root", repo,
                                       "--format", "json", "status", "--phase", "01"], cwd=repo)
        return json.loads(raw)["data"]["usage"]

    assert usage()["action"] == "continue_unmeasured"
    external = scripts / "phase_tool.settings.json"
    external.write_text("{}")
    assert usage()["action"] == "resolve_policy"
    external.unlink()
    settings = repo / ".devtools/phase_tool.settings.json"
    settings.parent.mkdir()
    settings.write_text('{"planning_dir":"other"}')
    commit(repo)
    assert usage()["action"] == "resolve_policy"
    settings.unlink()
    commit(repo)
    assert usage()["action"] == "resolve_policy"
    settings.write_text('{"phase_gaps":true}')
    commit(repo)
    assert usage()["policy"] == "optional"

    from types import SimpleNamespace
    state = planning / "STATE.md"
    state.write_text(state.read_text().replace("phase_status:", "base_branch: main\nphase_branch: phase/01-scan\nphase_status:"))
    assert usage()["policy"] == "pending"
    folder = planning / "phases/01-scan"
    folder.mkdir(parents=True)
    (folder / "01-CONTEXT.md").write_text("# Scan\n")
    desktop_selection(SimpleNamespace(root=repo, planning=planning, project=base), True)
    assert usage()["policy"] == "required"


def test_desktop_usage_sync_only(tmp_path):
    repo = tmp_path / "project"
    scripts = repo / ".claude/skills/process-phase/scripts"
    shutil.copytree(ROOT / "skills/phase/process-phase/scripts", scripts)
    (scripts / "phase_tool.settings.json").write_text('{"planning_dir":"my plans"}')
    planning = repo / "my plans"
    planning.mkdir()
    (planning / "STATE.md").write_text("---\ncurrent_phase: 01\nphase_status: not_started\n---\n")
    (planning / "ROADMAP.md").write_text(ROADMAP)
    git_in(repo, "init", "-qb", "main")
    commit(repo)
    raw = subprocess.check_output([sys.executable, scripts / "phase_tool.py", "--format", "json",
                                   "status", "--phase", "01"], cwd=repo)
    assert json.loads(raw)["data"]["usage"]["policy"] == "optional"


@pytest.mark.parametrize("sibling", [False, True])
def test_desktop_usage_synced_conflict(desktop_roadmap, sibling):
    p = desktop_roadmap
    scripts = p.root / ".claude/skills/process-phase/scripts"
    shutil.copytree(p.plugin / "skills/process-phase/scripts", scripts)
    script = scripts / "phase_tool.py"
    settings = scripts / "phase_tool.settings.json"
    if sibling:
        settings.write_text("{}")
    # Only the plugin's roadmap selects capture. The default copy has no decision.
    shutil.copytree(p.planning, p.root / ".planning")
    desktop_selection(p, True)
    desktop_status(p, "required", "missing", "arrange_capture")
    desktop_status(p, "pending", "missing", "resolve_policy", script=script)

    settings.write_text(json.dumps(dict(planning_dir=p.planning.name, phase_gaps=True)))
    commit(p.root)
    desktop_status(p, "required", "missing", "arrange_capture", script=script)
    original = p.settings.read_bytes()
    # Change only phase_gaps. Both files still identify the selected roadmap.
    p.settings.write_text(json.dumps(dict(json.loads(original), phase_gaps=True)))
    desktop_status(p, "pending", "missing", "resolve_policy", script=script)
    commit(p.root)
    desktop_status(p, "required", "missing", "arrange_capture", script=script)

    p.settings.unlink()
    commit(p.root)
    desktop_status(p, "pending", "missing", "resolve_policy", script=script)
    # An explicit default selects .planning, not the approved custom directory.
    p.settings.write_text("{}")
    commit(p.root)
    desktop_status(p, "pending", "missing", "resolve_policy", script=script)
    p.settings.write_bytes(original)
    commit(p.root)
    desktop_status(p, "required", "missing", "arrange_capture", script=script)


def test_desktop_usage_synced(desktop_roadmap):
    from test_governed_completion import governance

    p = desktop_roadmap
    scripts = p.root / ".claude/skills/process-phase/scripts"
    shutil.copytree(p.plugin / "skills/process-phase/scripts", scripts)
    shutil.copyfile(p.settings, scripts / "phase_tool.settings.json")
    desktop_selection(p, True)
    script = scripts / "phase_tool.py"
    desktop_status(p, "required", "missing", "arrange_capture", script=script)
    governance(p.root, p.plugin, "phase", "codex")
    commit(p.root)
    desktop_status(p, "pending", "missing", "resolve_policy", script=script)
    p.env["DVT_GOVERNANCE_RELEASE"] = str(p.plugin.resolve())
    desktop_status(p, "required", "missing", "arrange_capture", script=script)
    # A different phase tool or policy reader must not decide synced status.
    peer = p.plugin / "skills/process-phase/scripts/phase_tool.py"
    peer.write_bytes(peer.read_bytes() + b"\n# different release\n")
    desktop_status(p, "pending", "missing", "resolve_policy", script=script)
    peer.write_bytes(script.read_bytes())
    helper = p.plugin / "skills/commit-checks/scripts/governed.py"
    helper.write_bytes(b"raise AssertionError('mismatched reader executed')\n")
    desktop_status(p, "pending", "missing", "resolve_policy", script=script)
    helper.unlink()
    desktop_status(p, "pending", "missing", "resolve_policy", script=script)
    p.env["DVT_GOVERNANCE_RELEASE"] = str(ROOT.resolve())
    desktop_status(p, "required", "missing", "arrange_capture", script=script)
    (p.planning / "DECISIONS.md").write_text("# Replacement\n")
    desktop_status(p, "pending", "missing", "resolve_policy", script=script)


def test_desktop_usage_removed_governance(desktop_roadmap):
    from test_governed_completion import governance

    p = desktop_roadmap
    desktop_selection(p, False)
    governance(p.root, p.plugin, "phase", "codex")
    commit(p.root)
    (p.root / ".devtools/governed-completion.json").unlink()
    desktop_status(p, "pending", "missing", "resolve_policy")
    commit(p.root)
    desktop_status(p, "pending", "missing", "resolve_policy")


def test_fixture_git_path_preserves_selection(tmp_path, monkeypatch):
    tools = tmp_path / "developer tools"
    tools.mkdir()
    selected = tools / "git"
    selected.symlink_to(sys.executable)
    monkeypatch.setattr(sys, "platform", "darwin")
    monkeypatch.setattr(subprocess, "check_output", lambda *a, **kw: str(selected) + "\n")
    monkeypatch.setenv("PATH", str(tools))
    assert git_path(tmp_path) == str(tools)  # custom Git wins

    monkeypatch.setenv("PATH", "/usr/bin")
    monkeypatch.setattr(shutil, "which", lambda name: "/usr/bin/git")
    assert git_path(tmp_path / "a:b") == "/usr/bin"
    with monkeypatch.context() as wrong:
        wrong.setattr(subprocess, "check_output", lambda *a, **kw: "relative/git")
        with pytest.raises(ValueError, match="executable Git"):
            git_path(tmp_path)
    path = git_path(tmp_path)
    private, inherited = path.split(os.pathsep, 1)
    assert inherited == os.environ["PATH"] == "/usr/bin"
    assert list(Path(private).iterdir()) == [Path(private) / "git"]
    assert (Path(private) / "git").samefile(selected)
    monkeypatch.setattr(sys, "platform", "linux")
    assert git_path(tmp_path) == "/usr/bin"


def test_workflow_index_git_views(project):
    from test_commit_checks import check

    setup_widget_roadmap(project)
    commit(project)
    base = git_in(project, "rev-parse", "HEAD")
    proof = project / "docs/components/verification.json"
    saved = proof.read_bytes()
    proof.unlink()
    git_in(project, "add", "-u")
    proof.write_bytes(saved)
    assert "missing_proof" in check(project, "--staged", code=1)
    git_in(project, "commit", "-qm", "missing proof")
    invalid = git_in(project, "rev-parse", "HEAD")
    commit(project)
    assert "missing_proof" in check(project, "--range", base + "..HEAD", code=1)
    check(project, "--range", invalid + "..HEAD")


@pytest.mark.parametrize("side", ["dvtm"])
def test_compact_wave_acceptance(tmp_path, side):
    import runpy
    api = runpy.run_path(str(ROOT / "plugins" / side / "skills/process-roadmap-phase/scripts/phase_tool.py"))
    root = tmp_path.resolve()
    git_in(root, "init", "-q")
    git_in(root, "commit", "--allow-empty", "-qm", "base")
    tip = git_in(root, "rev-parse", "HEAD")
    result = dict(version=1, candidate=tip, audits=["evidence"] * 100)
    folder = root / "wave"
    path = folder / "integrations" / (tip + ".json")
    api["dedup_publish"](root, path, result)
    assert api["wave_acceptance"](root, folder) is None
    for _ in range(2):
        api["publish_acceptance"](root, folder, result)
        assert api["wave_acceptance"](root, folder) == result
    assert (folder / "accepted.json").stat().st_size < path.stat().st_size
    path.write_bytes(path.read_bytes() + b" ")
    with pytest.raises(ValueError, match="changed"):
        api["wave_acceptance"](root, folder)
    path.unlink()
    with pytest.raises(ValueError, match="missing"):
        api["wave_acceptance"](root, folder)
    api["dedup_publish"](root, root / "legacy/accepted.json", result)
    assert api["wave_acceptance"](root, root / "legacy") == result


@pytest.mark.parametrize("side", ["dvtm"])
def test_isolated_successor_preparation(tmp_path, side, monkeypatch):
    p = ProgressProject(tmp_path, side, "phase")
    p.run("setup", "--base-branch", "main")
    (p.planning / "ROADMAP.md").write_text(ROADMAP)
    (p.planning / "DECISIONS.md").write_text(
        "| DEC-001 | today | Prepare successor | Owner |\n"
        "| DEC-002 | today | hook-exception 02 | Fixture | Owner |\n")
    p.run("activate", "--phase", "1", "--phases", "1,2,4", "--dec", "DEC-001")
    state = p.planning / "STATE.md"
    state.write_text(state.read_text().replace("phase_status: not_started", "phase_status: plan_approved"))
    commit(p.root)
    assert p.run("status", "--brief")["prepare"] == ["02"]
    state.write_text(state.read_text().replace("phase_status: plan_approved", "phase_status: verified"))
    commit(p.root)
    base = git_in(p.root, "rev-parse", "HEAD")
    activate = ("activate", "--phase", "2", "--dec", "DEC-001", "--prepare-from", base)
    p.run(*activate, error="PREPARATION_ONLY")
    git_in(p.root, "worktree", "add", "-qb", "codex/dvt-prepare-02", str(tmp_path / "prep"), base)
    p.root = tmp_path / "prep"
    p.planning = p.root / "my plans"
    p.run(*activate[:-1], "0"*40, error="PREPARATION_ONLY")
    p.run(*activate)
    status = p.run("status", "--phase", "next")
    assert status["current_phase"] == "02" and status["preparation_base"] == base
    assert not status["deps_complete"] and status["requested_phases"] == ["01", "02", "04"]
    p.run("advance", "--to", "context_approved", error="GATE_BLOCKED")
    folder = p.planning / "phases/02-dupes"
    folder.mkdir(parents=True)
    (folder / "02-CONTEXT.md").write_text("# Context\n")
    p.run("advance", "--to", "context_approved", "--allow-missing-hook", "DEC-002")
    p.run("advance", "--to", "tests_approved", error="GATE_BLOCKED")
    test = p.root / "tests/acceptance/p02_dupes/test_scan.py"
    test.parent.mkdir(parents=True)
    test.write_text("def test_lists_files(): assert False\n")
    (folder / "02-EVIDENCE").mkdir(exist_ok=True)
    (folder / "02-EVIDENCE/red.txt").write_text("test_lists_files FAILED\n")
    p.run("testlock", "--phase", "2", "--write")
    p.run("advance", "--to", "tests_approved")
    commit(p.root)
    (folder / "02-01-PLAN.md").write_text(PLAN.replace("external:", 'capability: {"task":"01-01-T1",'
        '"target":"src/widget/scan.py","candidate":null,"verdict":"new because no scanner exists",'
        '"search":"scan"}\nexternal:').replace("01-01", "02-01").replace(
        'phase: "01"', 'phase: "02"').replace("p01_scan", "p02_dupes"))
    classic_objectives(p.root, folder / "02-01-PLAN.md", "src/widget/scan.py")
    commit(p.root)
    p.run("advance", "--to", "plan_approved", "--harness", "codex")
    assert "prepared_revision" not in p.run("status", "--brief")
    commit(p.root)
    ready = p.run("status", "--brief")
    assert ready["prepared_revision"] == git_in(p.root, "rev-parse", "HEAD")
    assert ready["next_step"] == "wait"
    import runpy
    from types import SimpleNamespace
    dispatch = runpy.run_path(str(p.plugin / "skills/process-roadmap/scripts/dispatch.py"))
    monkeypatch.setenv("DVT_PYTHON", sys.executable)
    plugin = side + "@" + json.loads((p.plugin / ".claude-plugin/plugin.json").read_text())["version"]
    pin = ready["prepared_revision"]
    calls = []
    def offer(auto=True, expected=pin, done=None):
        return dispatch["direct_verification"](
            state.parents[1], "01", SimpleNamespace(poll=lambda: done), plugin=plugin,
            auto=auto, revision=base, prepared={"02": (p.root, expected)},
            launch=lambda *args: calls.append(args) or "started")
    assert offer(auto=False) is None and offer(done=0) is None
    assert offer(expected=base) is None and not calls
    assert offer() == "started" and calls == [("02", p.root, pin)]
    original = test.read_bytes()
    test.write_bytes(original + b"\n")
    assert offer() is None and len(calls) == 1
    test.write_bytes(original)
    p.run("advance", "--to", "implemented", error="PREPARATION_ONLY")
    p.run("wave-start", "02", "1", error="PREPARATION_ONLY")
    p.run("complete", "--phase", "2", error="PREPARATION_ONLY")
    assert git_in(state.parents[1], "status", "--porcelain") == ""
