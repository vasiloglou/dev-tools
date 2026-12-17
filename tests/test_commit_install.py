"""The delivered pre-commit hook and installer in real Git clones."""
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shlex
import shutil
import stat
import subprocess
import sys
import tomllib

import pytest

ROOT = Path(__file__).resolve().parents[1]
UNIT = ROOT / "skills/commit-checks"
DEST = Path(".devtools/commit-checks")


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-qb", "main")
    return root


def install(root, *args, script=None):
    return subprocess.run([sys.executable, script or UNIT / "scripts/install.py", "--root", root, *args],
                          cwd=root, capture_output=True, text=True)


def test_required_index_diagnostic(tmp_path, feature_releases):
    root = tmp_path / "consumer"
    root.mkdir()
    feature_project(root, 1, "phase", "codex", "dvtp", feature_releases)
    release = feature_releases / "dvtp"
    args = [release / "bin/dvt-python", "-I", "-B", release / FEATURE_COMMAND, "--doctor", "--features",
            "--root", root, "--target", "HEAD", "--harness", "codex", "--inspect-local", "--delivery-root", release]
    installation = feature_snapshot(release)
    for present in (True, False):
        if not present:
            (root / "guide/catalog/modules/_root.md").unlink()
        before = feature_snapshot(tmp_path)
        def report(*options):
            done = subprocess.run([*args, *options], cwd=root, capture_output=True, text=True,
                                  env={**os.environ, "DVT_PYTHON": sys.executable, "GIT_OPTIONAL_LOCKS": "0"})
            assert done.returncode in (0, 1), done.stderr
            return done.stdout
        row, = [r for r in json.loads(report("--json"))["features"] if r["feature"] == "index"]
        assert (row["evidence"], row["verification"], row["action"]) == (
            ("pages", "unverified", None) if present else ("partial", "unverified", "inspect_index"))
        assert "workflow-check" in report()
        assert feature_snapshot(tmp_path) == before
    assert feature_snapshot(release) == installation


def test_repeatable_install_fresh_clone_and_hook_dispatch(repo, tmp_path):
    result = install(repo)
    assert result.returncode == 0, result.stderr
    assert git(repo, "config", "--local", "--get", "core.hooksPath") == (DEST / "hooks").as_posix()
    hook = repo / DEST / "hooks/pre-commit"
    assert os.access(hook, os.X_OK)
    installer = repo / DEST / "scripts/install.py"
    assert install(repo, script=installer).returncode == 0
    # Dispatch through Git itself to establish that this clone uses the selected hook.
    checker = repo / DEST / "scripts/check.py"
    checker.write_text("import sys\nprint('checked staged fixture')\nsys.exit(9 if '--staged' in sys.argv else 0)\n")
    git(repo, "add", ".")
    command = ["git", "-c", "user.name=Fixture", "-c", "user.email=test@invalid", "commit", "-qm", "fixture"]
    refused = subprocess.run(command, cwd=repo, capture_output=True, text=True)
    assert refused.returncode and "checked staged fixture" in refused.stdout + refused.stderr
    shutil.copyfile(UNIT / "scripts/check.py", checker)
    git(repo, "add", ".")
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=test@invalid", "commit", "--no-verify", "-qm", "fixture")
    clone = tmp_path / "clone"
    git(tmp_path, "clone", "-q", "--local", str(repo), str(clone))
    rows = json.loads(install(clone, "--doctor", script=clone / DEST / "scripts/install.py").stdout)
    assert len(rows) == 1 and not rows[0]["ok"] and "install.py" in rows[0]["fix"]
    assert install(clone, script=clone / DEST / "scripts/install.py").returncode == 0
    assert json.loads(install(clone, "--doctor").stdout)[0]["ok"]


def test_a_project_that_owns_the_source_uses_its_tracked_hook(repo):
    source = repo / "skills/commit-checks"
    shutil.copytree(UNIT, source)
    result = install(repo, script=source / "scripts/install.py")
    assert result.returncode == 0, result.stderr
    assert git(repo, "config", "--local", "--get", "core.hooksPath") == "skills/commit-checks/hooks"
    assert not (repo / DEST).exists()


def test_nested_project_dispatches_to_its_synced_unit(repo):
    project = repo / "tools" / "nested project"
    unit = project / "automation" / "commit checks"
    shutil.copytree(UNIT, unit)
    (project / ".devtools.toml").write_text(
        '[[sync]]\nsource="skills/commit-checks"\ndest="automation/commit checks"\n')
    installer = unit / "scripts/install.py"
    rows = json.loads(install(project, "--doctor", script=installer).stdout)
    assert not rows[0]["ok"]
    argv = shlex.split(rows[0]["fix"])
    subprocess.run([sys.executable, *argv[1:]], cwd=repo, check=True)
    assert git(repo, "config", "--local", "--get", "core.hooksPath") == str(unit.relative_to(repo) / "hooks")
    (unit / "scripts/check.py").write_text(
        "import json, sys\nfrom pathlib import Path\n"
        "Path('dispatch.json').write_text(json.dumps(sys.argv[1:]))\n")
    git(repo, "hook", "run", "pre-commit")
    assert json.loads((repo / "dispatch.json").read_text()) == ["--root", str(project.resolve()), "--staged"]


@pytest.mark.parametrize("custom", [False, True])
def test_existing_hooks_are_left_in_place_with_a_manual_command(repo, custom):
    directory = repo / ".git/hooks"
    if custom:
        directory = repo / "hooks with spaces"
        directory.mkdir()
        git(repo, "config", "--local", "core.hooksPath", directory.name)
    hook = directory / "post-commit"
    hook.write_text("#!/bin/sh\nexit 0\n")
    hook.chmod(0o755)
    config = (repo / ".git/config").read_bytes()
    result = install(repo)
    assert result.returncode == 1, result.stderr
    assert "check.py" in result.stdout and "--staged" in result.stdout
    assert (repo / ".git/config").read_bytes() == config and not (repo / DEST).exists()
    assert hook.read_text() == "#!/bin/sh\nexit 0\n"


def test_sync_coexists_with_existing_hooks_and_doctor_recognises_the_manual_line(repo):
    unit = repo / DEST
    shutil.copytree(UNIT, unit)
    post = repo / ".git/hooks/post-checkout"
    post.write_text("#!/bin/sh\nexit 0\n")
    post.chmod(0o755)
    before = (repo / ".git/config").read_bytes()
    result = install(repo)
    assert result.returncode == 1
    line = result.stdout.splitlines()[-1]
    assert line.endswith("|| exit $?")
    assert install(repo, "--after-sync").returncode == 0
    doctor = json.loads(install(repo, "--doctor").stdout)[0]
    assert not doctor["ok"] and line in doctor["fix"]
    manual = post.with_name("pre-commit")
    manual.write_text("#!/bin/sh\n" + line + "\n")
    manual.chmod(0o755)
    doctor = json.loads(install(repo, "--doctor").stdout)[0]
    assert doctor["ok"] and "invocation" in doctor["detail"]
    assert install(repo, "--after-sync").returncode == install(repo).returncode == 0
    assert manual.read_text() == "#!/bin/sh\n" + line + "\n"
    assert (repo / ".git/config").read_bytes() == before
    (repo / ".devtools/commit-checks.settings.json").write_text(json.dumps(
        {"commands": {"manual dispatch": [sys.executable, "-c", "raise SystemExit(1)"]}}))
    git(repo, "add", ".")
    gate = subprocess.run(["git", "hook", "run", "pre-commit"], cwd=repo, capture_output=True, text=True)
    assert gate.returncode == 1 and "manual dispatch exited 1" in gate.stderr + gate.stdout


def test_plugin_install_delivers_the_component_and_phase_equipment(repo, tmp_path):
    plugin = tmp_path / "cache" / "dvtp"
    shutil.copytree(ROOT / "plugins/dvtp", plugin)
    shutil.copyfile(UNIT / "scripts/install.py", plugin / "skills/commit-checks/scripts/install.py")
    script = plugin / "skills/commit-checks/scripts/install.py"
    result = install(repo, script=script)
    assert result.returncode == 0, result.stderr
    package = repo / DEST / "plugin"
    for name in (".claude-plugin/plugin.json", "skills/components/scripts/components_index.py",
                 "skills/components/references/search-rules.json", "skills/process-phase/scripts/phase_tool.py"):
        assert (package / name).read_bytes() == (plugin / name).read_bytes()
    assert install(repo, script=script).returncode == 0

    custom = tmp_path / "existing"
    custom.mkdir()
    git(custom, "init", "-qb", "main")
    git(custom, "config", "--local", "core.hooksPath", "mine")
    result = install(custom, script=script)
    assert result.returncode == 1 and "--prepare-manual" in result.stdout and not (custom / DEST).exists()
    prepared = install(custom, "--prepare-manual", script=script)
    assert prepared.returncode == 0 and prepared.stdout.strip() == result.stdout.splitlines()[-1]
    assert (custom / DEST / "plugin/skills/components/scripts/components_index.py").is_file()
    assert git(custom, "config", "--get", "core.hooksPath") == "mine"

    owner = tmp_path / "owner"
    owner.mkdir()
    git(owner, "init", "-qb", "main")
    shutil.copytree(plugin / "skills/commit-checks", owner / "skills/commit-checks")
    assert install(owner, script=script).returncode == 0
    assert git(owner, "config", "--get", "core.hooksPath") == "skills/commit-checks/hooks"
    assert not (owner / "skills/commit-checks/plugin").exists()



def test_old_legacy_manual_invocation_is_replaced_not_appended(repo, tmp_path, monkeypatch):
    prepared = install(repo, "--prepare-manual")
    assert prepared.returncode == 0, prepared.stderr
    hook = repo / ".git/hooks/pre-commit"
    old = "python3 .devtools/commit-checks/scripts/check.py --root . --staged || exit $?"
    hook.write_text("#!/bin/sh\n" + old + "\n")
    hook.chmod(0o755)
    bin_dir = tmp_path / "old-bin"
    bin_dir.mkdir()
    old_python = bin_dir / "python3"
    old_python.write_text("#!/bin/sh\nexit 2\n")
    old_python.chmod(0o755)
    monkeypatch.setenv("PATH", os.pathsep.join([str(bin_dir), os.environ["PATH"]]))
    result = install(repo, "--doctor")
    row = json.loads(result.stdout)[0]
    assert not row["ok"] and "replace" in row["fix"].lower()
    assert "dvt-python" in row["fix"] and old in hook.read_text()


def test_phase_readiness_names_missing_and_managed_hooks(repo):
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "--allow-empty", "-qm", "baseline")
    args = ("--phase-readiness", "--target", "HEAD")
    config = repo / ".git/config"
    initial = config.read_bytes()
    missing = install(repo, *args)
    assert missing.returncode == 1, missing.stderr
    report = json.loads(missing.stdout)
    assert report["hook"]["state"] == "missing"
    assert "install.py" in report["hook"]["fix"]
    assert report["reachability"]["state"] == "not_enabled"
    assert config.read_bytes() == initial
    assert install(repo, "--phase-readiness", "--target", "not-a-target").returncode == 2
    assert install(repo).returncode == 0
    after_install = config.read_bytes()
    ready = install(repo, *args)
    assert ready.returncode == 0, ready.stdout + ready.stderr
    report = json.loads(ready.stdout)
    assert report["hook"]["state"] == "managed"
    assert report["checks"]["project_rules"]["configured"] is False
    assert config.read_bytes() == after_install


def test_phase_readiness_recognizes_decline_and_manual_hook(repo):
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "--allow-empty", "-qm", "baseline")
    hook = repo / ".git/hooks/pre-commit"
    hook.write_text("#!/bin/sh\n")
    hook.chmod(0o755)
    preparation = install(repo, "--prepare-manual")
    assert preparation.returncode == 0, preparation.stderr
    hook.write_text("#!/bin/sh\n" + preparation.stdout.splitlines()[-1] + "\n")
    pref = repo / ".devtools/reach-upgrade.json"
    pref.write_text('{"declined":true}')
    result = install(repo, "--phase-readiness", "--target", "HEAD")
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads(result.stdout)
    assert report["hook"]["state"] == "manual"
    assert report["reachability"]["state"] == "declined"



def test_phase_readiness_preserves_an_enabled_base_and_reports_a_broken_policy(repo):
    git(repo, "config", "user.name", "Fixture")
    git(repo, "config", "user.email", "fixture@example.invalid")
    git(repo, "commit", "--allow-empty", "-qm", "baseline")
    git(repo, "branch", "before-policy")
    assert install(repo).returncode == 0
    policy = repo / ".devtools/reachability.json"
    policy.write_text('{"version":1}')
    git(repo, "add", str(policy))
    git(repo, "commit", "--no-verify", "-qm", "enable")
    git(repo, "branch", "enabled")
    policy.unlink()
    git(repo, "commit", "--no-verify", "-qam", "remove at head")
    report = install(repo, "--phase-readiness", "--target", "enabled")
    assert report.returncode == 0 and json.loads(report.stdout)["reachability"]["state"] == "enabled"
    policy.write_text("{broken")
    report = install(repo, "--phase-readiness", "--target", "before-policy")
    assert report.returncode == 2 and "commit checks:" in report.stderr


def test_phase_readiness_preserves_a_working_older_managed_hook(repo, tmp_path, monkeypatch):
    plugin = ROOT / "plugins/dvtp/skills/commit-checks/scripts/install.py"
    assert install(repo, script=plugin).returncode == 0
    hook = repo / DEST / "hooks/pre-commit"
    hook.write_text('''#!/usr/bin/env python3
"""Run the delivered checker in the project whose hook Git selected."""
import os
from pathlib import Path
import sys

unit = Path(__file__).resolve().parents[1]
project = next((p for p in unit.parents if (p / ".devtools.toml").is_file() or (p / ".git").exists()), Path.cwd())
if unit.parent.name == ".devtools":
    project = unit.parent.parent
os.execv(sys.executable, [sys.executable, unit / "scripts/check.py", "--root", project, "--staged"])
''')
    python_bin = tmp_path / "fixture-bin"
    python_bin.mkdir()
    (python_bin / "python3").symlink_to(sys.executable)
    monkeypatch.setenv("PATH", os.pathsep.join([str(python_bin), os.environ["PATH"]]))
    result = install(repo, "--phase-readiness", "--target", "main", script=plugin)
    assert result.returncode == 0, result.stdout + result.stderr
    assert json.loads(result.stdout)["hook"]["state"] == "managed"
    assert git(repo, "hook", "run", "pre-commit") == ""
    (python_bin / "python3").unlink()
    old_python = python_bin / "python3"
    old_python.write_text("#!/bin/sh\nexit 2\n")
    old_python.chmod(0o755)
    result = install(repo, "--phase-readiness", "--target", "main", script=plugin)
    assert result.returncode == 1, result.stdout + result.stderr
    hook_report = json.loads(result.stdout)["hook"]
    assert hook_report["state"] == "outdated" and "reach_upgrade.py inspect" in hook_report["fix"]


# The approved inputs live separately from the scorer. No expected observation
# comes from the installer, the checker, the routing resolver or their output.
FEATURE_KEY = ROOT / ".planning/milestones/consumer-readiness/notes/phase-1-answers.json"
FEATURE_COMMAND = Path("skills/commit-checks/scripts/install.py")
FEATURE_MANIFEST = Path(".claude-plugin/plugin.json")
FEATURE_ACTIONS = {
    "index": "inspect_index", "graph": "inspect_graph", "ownership": "review_policy",
    "hook": "install_hook", "project_rules": "review_rules", "reachability": "inspect_reach",
    "capture": "review_capture", "attribution": "inspect_coders", "comparison": "review_trials",
}
# Some answers give only the changed setup. Complete those rows using the
# intent and reason rules in section 6. Keep the action on the affected row.
FEATURE_REASONS = {
    "C2": ("undecided", "unread"), "C3": ("selected", "partial"),
    "C4": ("selected", "absent"), "C5": ("undecided", "absent"),
    "C6": ("declined", "disabled"), "C7": ("selected", "expired"),
    "C8": ("selected", "grace"), "C9": ("selected", "absent"),
    "C10": ("selected", "unsupported"), "C11": ("undecided", "absent"),
    "C12": ("selected", "partial"), "C13": ("selected", "base"),
    "C14": ("declined", "choice"), "C15": ("selected", "partial"),
    "C16": ("selected", "partial"), "C17": ("selected", "partial"),
    "C18": ("undecided", "absent"), "C19": ("undecided", "unsupported"),
    "C26": ("selected", "unread"), "C29": ("selected", "handlers"),
    "C30": ("selected", "partial"),
}
INVALID_FEATURE_INPUT = {
    "C20": r"path|destination|sync",
    "C21": r"receipt|json",
    "C22": r"target|revision|ref\b",
    "C23": r"path|symlink|symbolic link|module",
    "C24": r"--doctor",
}


@pytest.fixture(scope="module")
def feature_key():
    raw = FEATURE_KEY.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == "62d01b1c387e8786997abdbbb287139230d4933b03f57e2a375d85609a83cbfa"
    key = json.loads(raw)
    assert [case["id"] for case in key["cases"]] == [f"C{i}" for i in range(1, 39)]
    assert [row["feature"] for row in key["baseline"]] == list(FEATURE_ACTIONS)
    return key


def expected_features(key, case, harness, workflow, plugin, inspector_version, delivery_version, head):
    rows = {row["feature"]: row.copy() for row in key["baseline"]}
    if workflow == "milestone":
        rows["comparison"].update(key["milestone_override"]["comparison"])
    delivery = "plugin" if plugin else "sync"
    action = None
    number = case["id"]

    def change(name, intent, setup, evidence):
        remedy = None if setup in {"configured", "declined", "inapplicable"} else FEATURE_ACTIONS[name]
        rows[name].update(intent=intent, setup=setup, evidence=evidence, action=remedy)

    if "row" in case:
        change(case["feature"], *case["row"])
    elif "setup" in case:
        intent, evidence = FEATURE_REASONS[number]
        change(case["feature"], intent, case["setup"], evidence)
    if number == "C2":
        if plugin:
            plugin, delivery_version = case["plugin"]["provider"], None
            action = case["plugin"]["action"]
            change("attribution", "selected", case["plugin"]["attribution"], "unread")
        if workflow == "phase":
            change("comparison", "undecided", case["phase"]["comparison"], "unread")
    elif number == "C25":
        workflow, action = "unknown", case["action"]
        change("comparison", "undecided", "unknown", "unsupported")
    elif number == "C28":
        delivery, plugin, delivery_version = case["delivery"], None, None
        for name in rows:
            change(name, *case["all_rows"])
    elif number == "C33":
        change("capture", "undecided", "missing", "absent")
        if workflow == "phase":
            change("comparison", "undecided", "missing", "absent")
    return dict(version=1, as_of="2026-12-13", harness=harness, workflow=workflow,
                delivery=delivery, provider=plugin, inspector_version=inspector_version,
                delivery_version=delivery_version, head=head, target=head, action=action,
                features=list(rows.values()))


def feature_variants():
    for i in range(1, 39):
        # Cross every axis for the core 0/1/2 cases. For each mutation use
        # complementary pairs covering both clients, workflows and providers
        # except where the input itself fixes a particular axis.
        variants = []
        if i in (1, 2, 22):
            variants = [(w, h, p) for w in ("phase", "milestone") for h in ("codex", "claude")
                        for p in ("dvtp", "dvtm", "sync")]
        else:
            for n, product in enumerate(("dvtp", "dvtm")):
                workflow = ("phase", "milestone")[(n + i) % 2]
                harness = ("codex", "claude")[(n + i // 2) % 2]
                if i in (18, 19):
                    workflow = "phase" if i == 18 else "milestone"
                if i in (26, 29, 30):
                    harness = "codex"
                if i in (20, 21, 25, 33):
                    product = "sync"
                variants.append((workflow, harness, product))
        for workflow, harness, product in variants:
            yield pytest.param(i, workflow, harness, product, id=f"C{i}-{workflow}-{harness}-{product}")


def put_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def feature_commit(root):
    git(root, "add", ".")
    # A detached repack after the commit would race the full Git directory snapshots.
    git(root, "-c", "gc.auto=0", "-c", "maintenance.auto=false",
        "-c", "core.hooksPath=/dev/null", "-c", "user.name=Fixture",
        "-c", "user.email=test@invalid", "commit", "-qm", "synthetic checkout")
    return git(root, "rev-parse", "HEAD")


def feature_sync(root, workflow, harness, omit_coders):
    """Render native sync files, then move the skills and rebind the receipt."""
    discovery = ".agents/skills" if harness == "codex" else ".claude/skills"
    sources = ["skills/components", "skills/commit-checks", "skills/workflow-routing",
               f"skills/{workflow}/process-phase"]
    if not omit_coders:
        sources.append("skills/coders")
    if workflow == "phase":
        sources.append("skills/route-roadmap-phase")
    else:
        sources.extend(("skills/milestone/start-milestone", "skills/milestone/process-milestone"))
    config = 'declined = ["skills/coders"]\n' if omit_coders else ""
    config += '[[sync]]\nsource="devtools/dvt-python"\ndest=".devtools/bin/dvt-python"\n'
    for source in sources:
        config += f'[[sync]]\nsource="{source}"\ndest="{discovery}/moved/{Path(source).name}"\n'
        if source.startswith("skills/milestone/"):
            config += 'values={planning_dir=".planning"}\n'
    (root / ".devtools.toml").write_text(config)
    render = runpy.run_path(str(ROOT / "devtools/sync.py"))["desired_files"]
    files = {}
    for dest, item in render(ROOT, tomllib.loads(config), root).items():
        path = root / dest.replace(f"{discovery}/moved/", f"{discovery}/original/")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(item["data"])
        path.chmod(item["mode"])
        files[dest] = dict(origin=item["origin"], mode=oct(item["mode"]), sha256=file_hash(path))
    skills = root / discovery / "moved"
    skills.with_name("original").rename(skills)
    put_json(root / ".devtools-receipt.json", {"files": files})
    return skills


@pytest.fixture(scope="module")
def feature_releases(tmp_path_factory):
    """Install into clean directories once. Each consumer gets its own mutable copies."""
    base = tmp_path_factory.mktemp("feature-releases")
    env = dict(os.environ, DVT_PYTHON=sys.executable, GIT_CONFIG_NOSYSTEM="1",
               GIT_CONFIG_GLOBAL=os.devnull)
    for name in ("dvtp", "dvtm"):
        release = base / name
        shutil.copytree(ROOT / "plugins" / name, release, ignore=shutil.ignore_patterns("__pycache__"))
        launcher = release / "bin/dvt-python"
        subprocess.run([launcher, "-I", "-B", "-c", "import sys; assert sys.version_info >= (3, 11)"],
                       env=env, cwd=base, check=True)
        template = base / (name + "-template")
        template.mkdir()
        subprocess.run(["git", "init", "-qb", "main"], cwd=template, env=env, check=True)
        subprocess.run([launcher, "-I", "-B", release / FEATURE_COMMAND, "--prepare-manual"],
                       cwd=template, env=env, capture_output=True, check=True)
    # Share immutable trial history, never the mutable index or worktree.
    seed = base / "milestone"
    seed.mkdir()
    subprocess.run(["git", "init", "-qb", "main"], cwd=seed, env=env, check=True)
    (seed / ".planning").mkdir()
    (seed / ".planning/PROJECT.md").write_text("# Reader\n")
    project = feature_commit(seed)
    git(seed, "checkout", "-qb", "topic")
    feature_milestone(seed, project)
    feature_commit(seed)
    return base


def feature_milestone(root, base):
    """Only the committed structural declarations are relevant to passive inspection."""
    home = root / ".planning/milestones/reader"
    notes = home / "notes"
    notes.mkdir(parents=True)
    primary = dict(id="reader", role="phase-implementer", account="default", coder="codex/fixture-a",
                   requirements=["REQ-1"], paths=["src/reader.py"], max_added=20, search="reader")
    trial = dict(primary, id="trial", trial_of="reader", coder="qwen/fixture-b", search="trial")
    execution = dict(base=base, waves=[[primary, trial]])
    unit = dict(project=base, planning_dir=".planning", milestone="reader", phase="phase-1")
    spec = notes / "phase-1-spec.md"
    spec.write_text("# Phase 1\nO1 covers REQ-1\ndvt-execution " + json.dumps(execution) + "\n")
    approval = notes / "phase-1-approval.json"
    put_json(approval, dict(unit, format="milestone-phase/1", execution=execution,
                            branch="topic", base_branch="main", decision="owner approved",
                            spec_sha256=file_hash(spec), paths=primary["paths"],
                            obligations={"O1": ["REQ-1"]}, requirements={"REQ-1": "git status"}))
    approved = feature_commit(root)
    put_json(notes / "phase-1-progress.json", dict(unit, action="start", previous=None,
                                                 head=approved, approval_sha256=file_hash(approval)))


def feature_project(root, i, workflow, harness, provider, releases):
    """Start with explicit selections and the real managed hook in this checkout."""
    if workflow == "milestone":
        git(root, "clone", "--local", "-q", str(releases / "milestone"), ".")
        if i == 19:
            record = root / ".planning/milestones/reader/002-phase-1.md"
            record.write_text("---\nmilestone: reader\nscope: phase-1\n---\n# Complete\n")
    else:
        git(root, "init", "-qb", "main")
    local = root / ".devtools"
    local.mkdir()
    other = "claude" if harness == "codex" else "codex"
    delivery = "plugin" if provider else "sync"
    route = dict(version=1, workflow=workflow, delivery={harness: delivery, other: "disabled"})
    if i == 28:
        route["delivery"][harness] = "disabled"
    elif provider and i != 2:
        route["providers"] = {harness: provider}
    if i == 25:
        route["workflow"] = "phase" if workflow == "milestone" else "milestone"
    put_json(local / "workflow-routing.json", route)
    if provider:
        unit = root / DEST
        shutil.copytree(releases / (provider + "-template") / DEST, unit)
        components = unit / "plugin/skills/components/scripts"
        settings = local
    else:
        skills = feature_sync(root, workflow, harness, i == 33)
        unit = skills / "commit-checks"
        components = settings = skills / "components/scripts"
    git(root, "config", "--local", "core.hooksPath", str(unit.relative_to(root) / "hooks"))
    put_json(settings / "components_index.settings.json",
             dict(package_dir="src", import_prefix="reader", docs_dir="guide/catalog",
                  script_path=str((components / "components_index.py").relative_to(root))))
    put_json(settings / "rules_check.settings.json", {"gnd_command": "fixture-secret-gnd"})
    if i != 33:
        coders = local if provider else skills / "coders/scripts"
        put_json(coders / "coders_tool.settings.json",
                 {"exclude": [".planning/", ".devtools/components/", "docs/components/"]})
    if i != 11:
        put_json(local / "commit-checks.settings.json", {"project_rules": i != 32})
    if i != 14:
        put_json(local / "reachability.json", {"version": 1})
    if i != 5:
        policy = dict(repository="fixture", owner="fixture-secret-owner", reason="synthetic policy")
        if i in (7, 8):
            policy.update(format="devtools-ontology-grace/1", valid_until=f"2026-12-{i + 5}")
        else:
            policy.update(format="devtools-ontology-policy/2", mode="disabled" if i == 6 else "required")
        put_json(local / "ontology-policy.json", policy)

    docs = root / "guide/catalog"
    (root / "src").mkdir()
    (root / "src/reader.py").write_text('"""Synthetic input."""\n')
    page = docs / "modules/_root.md"
    page.parent.mkdir(parents=True)
    page.write_text("# _root symbol inventory\n\n## reader.reader\nComponents: reader.input\n")
    (docs / "COMPONENTS.md").write_text(
        "# Components\n[Modules](modules/_root.md)\n[Graph](graph.md)\n\n"
        "### reader.input\n- does: Read input\n- verbs: read input\n"
        "- status: canonical\n- modules: src/reader.py\n")
    graph = docs / "graph.md"
    graph.write_text("# Graph\n\n### reader.input\n- uses: (none)\n")
    if workflow == "phase" and i != 33:
        (local / "coders.toml").write_text('[roles]\ncoders=["codex/fixture-a","qwen/fixture-b"]\n')
    if i == 18:
        (root / ".devtools.toml").write_text('declined=["agents"]\n')
    head = feature_commit(root)
    # Exercise a real linked worktree, including its common Git directory.
    if i in (26, 29, 30):
        linked = root.parent / "linked"
        git(root, "checkout", "-qb", "primary")
        git(root, "worktree", "add", "-q", str(linked), "topic" if workflow == "milestone" else "main")
        root = linked

    if i == 3:
        page.unlink()
    elif i in (4, 21):
        graph.unlink()
    elif i == 9:
        git(root, "config", "--local", "--unset", "core.hooksPath")
    elif i == 10:
        (unit / "hooks/pre-commit").write_text("#!/bin/sh\ntouch fixture-secret-executed\nexit 90\n")
    elif i == 12:
        (components / "rules_check.py").unlink()
    elif i == 13:
        (local / "reachability.json").unlink()
    elif i == 20:
        config = root / ".devtools.toml"
        config.write_text(config.read_text().replace(
            '/moved/commit-checks"', '/moved/../../../../fixture-secret-escape"'))
    elif i == 23:
        page.unlink()
        outside = root.parent / "fixture-secret-outside"
        outside.write_text("# Outside\n")
        page.symlink_to(outside)
    if i == 21:
        (root / ".devtools-receipt.json").write_text('{"files": fixture-secret-syntax')
    if i in (13, 14):
        put_json(local / "reach-upgrade.json", {"declined": True})
    if workflow == "phase" and i not in (18, 33):
        (root / ".devtools/coders.local.toml").write_text(
            '[trials]\ncoders=["qwen/fixture-b"]\nprimaries=["codex"]\nmax_runs_per_phase=1\n')
    return root, head, None if provider else skills


def feature_handlers(root, i, harness, provider, skills, private):
    """Build literal client commands and, where requested, a trusted caller's effective view."""
    if provider:
        if harness == "codex":
            (root / ".codex").mkdir(exist_ok=True)
            (root / ".codex/config.toml").write_text(f'[plugins."{provider}@dvt"]\nenabled=true\n')
        else:
            put_json(root / ".claude/settings.json", {"enabledPlugins": {provider + "@dvt": True}})
    if i == 33:
        return ""
    observer = skills / "coders/scripts/usage_capture.py"
    old = skills.parent.with_name("0.1.87") / "skills/coders/scripts/usage_capture.py"
    if i == 31:
        old = private / "another-distribution/0.1.87/skills/coders/scripts/usage_capture.py"
    if i == 17:
        (skills / "coders/scripts/coders_tool.py").unlink()
    if i == 35:
        observer.unlink()

    events = {}
    for event in ("UserPromptSubmit", "Stop"):
        if i == 15 and event == "Stop":
            continue
        stale = i in (31, 34) or (i == 38 and event == "Stop")
        journal = "other.json" if i == 16 and event == "Stop" else "journal.json"
        command = shlex.join([sys.executable, str(old if stale else observer), "hook", "--harness",
                              harness, "--journal", str(private / journal), "--trace-root", str(private)])
        events[event] = [{"type": "command", "command": command}]
    local = ".codex/hooks.json" if harness == "codex" else ".claude/settings.local.json"
    hooks = {"hooks": {name: [{"hooks": values}] for name, values in events.items()}}
    put_json(root / local, hooks)
    if i in (26, 29, 30):
        # Main and linked definitions can both be effective. A local file
        # alone cannot tell whether the client loaded an inherited definition.
        put_json(root.parent / "repo" / local, hooks)
    if i not in (29, 30, 36, 37):
        return ""
    # Version 1 uses flat per-event lists. Preserve duplicates in the
    # caller's effective set, even for two identical matching commands.
    effective = {name: [dict(values[0], enabled=i != 36)] * (2 if i == 30 else 1)
                 for name, values in events.items()}
    return json.dumps(dict(version=1, checkout=str(root.resolve()), harness=harness,
                           session="fixture-secret-session", hooks=effective))


# Use the real launcher, argparse, stdin, renderer and process exit. This
# bootstrap freezes only the clock and watches the process boundary. In
# particular, an attempted read must fail even if the CLI catches OSError.
FEATURE_BOOTSTRAP = r"""
import datetime, json, os, runpy, sys

class Day(datetime.date):
    @classmethod
    def today(cls):
        return cls(2026, 12, 13)

class Instant(datetime.datetime):
    @classmethod
    def now(cls, tz=None):
        return cls(2026, 12, 13, 12, tzinfo=tz)

datetime.date, datetime.datetime = Day, Instant
denied = tuple(json.loads(os.environ.pop("FIXTURE_DENIED")))
git = os.environ.pop("FIXTURE_GIT")

def refuse(reason):
    os.write(2, ("unexpected " + reason + "\n").encode())
    os._exit(97)

def check_path(path):
    if isinstance(path, (str, bytes, os.PathLike)):
        name = os.path.abspath(os.fsdecode(path))
        if any(name == item or name.startswith(item + os.sep) for item in denied):
            refuse("private input access")

def audit(event, args):
    if event in ("open", "os.listdir", "os.scandir"):
        check_path(args[0])
    if event == "subprocess.Popen" and os.fsdecode(args[0]) not in ("git", git):
        refuse("subprocess")
    if event in ("os.system", "os.exec", "os.posix_spawn", "socket.connect"):
        refuse("external command or network access")

def watching(function):
    def checked(path, *args, **kwargs):
        check_path(path)
        return function(path, *args, **kwargs)
    return checked

sys.addaudithook(audit)
os.stat, os.lstat, os.readlink = map(watching, (os.stat, os.lstat, os.readlink))
sys.argv.pop(0)
runpy.run_path(sys.argv[0], run_name="__main__")
"""


def feature_snapshot(folder):
    """Include both Git directories, refs, index, config, local settings and private data."""
    result = {}
    for parent, dirs, files in os.walk(folder):
        for name in dirs + files:
            path = Path(parent, name)
            info = path.lstat()
            payload = None
            if stat.S_ISLNK(info.st_mode):
                payload = os.readlink(path)
            elif stat.S_ISREG(info.st_mode):
                payload = file_hash(path)
            result[str(path.relative_to(folder))] = info.st_mode, info.st_mtime_ns, payload
    return result


def check_feature_text(output, expected):
    # Table spacing and the wording of guidance can change. All fields with
    # a value, the row order and the distinction between actions must survive.
    lines = [re.findall(r"[\w.-]+", line) for line in output.splitlines()]
    rows = [line for line in lines if line and line[0] in FEATURE_ACTIONS and "unverified" in line]
    assert len(rows) == 9
    for words, row in zip(rows, expected["features"], strict=True):
        assert words[0] == row["feature"]
        assert all(row[field] in words for field in ("intent", "setup", "verification", "evidence"))
        actions = set(words).intersection(FEATURE_ACTIONS.values())
        assert actions == ({row["action"]} if row["action"] else set())
    for key in ("as_of", "workflow", "harness", "delivery", "provider", "inspector_version", "delivery_version"):
        if expected[key]:
            assert expected[key] in output
    assert ("select_workflow" in output) == (expected["action"] == "select_workflow")
    assert re.search(r"(?im)^(?=.*\b(?:PR|pull request)\b)(?=.*\bunverified\b)", output)


def check_feature_result(result, case, expected, as_json, sensitive):
    output = result.stdout + result.stderr
    # An unknown option, bad interpreter or missing script can all exit 2.
    # Reject these before considering any of the five legitimate refusals.
    assert result.returncode != 97, "feature CLI attempted a prohibited read or subprocess"
    assert "usage:" not in result.stderr.lower() or case["id"] == "C24"
    assert all(marker not in output for marker in sensitive), "consumer data in output"
    assert result.returncode == case["exit"]
    if case["exit"] == 2:
        assert result.stdout == ""
        assert result.stderr.strip() and "Traceback" not in result.stderr
        diagnostic = result.stderr.strip().splitlines()[-1]
        assert re.search(INVALID_FEATURE_INPUT[case["id"]], diagnostic, re.I), diagnostic
        if case["id"] == "C24":
            assert "--features" in diagnostic
        assert re.search(r"invalid|malformed|unsafe|outside|escape|requires?|missing|unknown|"
                         r"not found|refus|must|bad|cannot|expected|not allowed", diagnostic, re.I)
    elif as_json:
        assert not result.stderr
        assert json.loads(result.stdout) == expected
    else:
        assert not result.stderr
        check_feature_text(result.stdout, expected)



@pytest.mark.parametrize("i,workflow,harness,product", list(feature_variants()))
def test_feature_corpus(tmp_path, monkeypatch, request, feature_releases, feature_key, i, workflow, harness, product):
    case = feature_key["cases"][i - 1]
    sandbox = tmp_path.resolve()
    private = sandbox / "fixture-secret-private"
    private.mkdir(mode=0o700)
    put_json(private / "journal.json", {"marker": "fixture-secret-journal"})
    home = sandbox / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    root = sandbox / "repo"
    root.mkdir()
    provider = None if product == "sync" else product
    root, head, skills = feature_project(root, i, workflow, harness, provider, feature_releases)
    denied = [private, home / ".codex", home / ".claude"]
    args = ["--features", "--root", root, "--target", "fixture-secret-ref" if i == 22 else "HEAD",
            "--harness", harness]
    if i != 24:
        args.append("--doctor")
    if i != 2:
        args.append("--inspect-local")
    if provider:
        inspector = feature_releases / provider
        launcher, script = inspector / "bin/dvt-python", inspector / FEATURE_COMMAND
        manifest = json.loads((inspector / FEATURE_MANIFEST).read_bytes())
        version = manifest["version"]
        delivered = "0.2.13" if i == 27 else "0.2.14" if i >= 34 else version
        delivery = inspector
        if i in (17, 27, 31, 35) or i >= 34:
            delivery = sandbox / "distribution" / provider / delivered
            shutil.copytree(inspector, delivery)
            put_json(delivery / FEATURE_MANIFEST, dict(manifest, version=delivered))
        skills = delivery / "skills"
        if i != 2:
            args.extend(("--delivery-root", delivery))
        if i in (34, 38):
            previous = delivery.with_name("0.1.87")
            previous.mkdir(mode=0)
            request.addfinalizer(lambda: previous.chmod(0o700))
            denied.append(previous)
    else:
        # Run a separate trusted copy of the relocated sync. Never import
        # checker code chosen by the consumer's mutable receipt.
        inspector = sandbox / "trusted"
        shutil.copytree(skills, inspector / "moved")
        launcher = inspector / "dvt-python"
        shutil.copy2(root / ".devtools/bin/dvt-python", launcher)
        script = inspector / "moved/commit-checks/scripts/install.py"
        version = delivered = None
    stdin = feature_handlers(root, i, harness, provider, skills, private)
    if stdin:
        args.append("--effective-hooks-stdin")
    for client, names in (("codex", (".codex/config.toml", ".codex/hooks.json")),
                          ("claude", (".claude/settings.json", ".claude/settings.local.json"))):
        if client != harness or i in (2, 28):
            denied.extend(root / name for name in names)
    if i in (2, 28):
        denied.append(root / ".devtools/coders.local.toml")
    trap = home / "bin"
    trap.mkdir()
    for name in ("python3", "fixture-secret-gnd", "codex", "claude", "qwen"):
        program = trap / name
        program.write_text('#!/bin/sh\ntouch "$HOME/fixture-secret-executed"\nexit 90\n')
        program.chmod(0o755)
    env = dict(HOME=str(home), PATH=str(trap) + os.pathsep + os.environ["PATH"],
               DVT_PYTHON=sys.executable, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               FIXTURE_DENIED=json.dumps(list(map(str, denied))), FIXTURE_GIT=shutil.which("git"))
    expected = None if case["exit"] == 2 else expected_features(
        feature_key, case, harness, workflow, provider, version, delivered, head)
    sensitive = (str(sandbox), "fixture-secret", "fixture-a", "fixture-b", str(sys.executable))
    before = feature_snapshot(sandbox)
    results = {}
    for as_json in (False, True):
        cmd = [launcher, "-I", "-B", "-c", FEATURE_BOOTSTRAP, script, *args]
        if as_json:
            cmd.append("--json")
        results[as_json] = subprocess.run(cmd, cwd=root, text=True, capture_output=True,
                                          input=stdin, env=env, timeout=15)
        assert feature_snapshot(sandbox) == before
    unsupported = ["JSON" if mode else "text" for mode, result in results.items()
                   if re.search(r"unrecognized arguments|unknown (?:argument|option)|"
                                r"no such option|unsupported (?:argument|option|flag)", result.stderr, re.I)]
    if unsupported:
        pytest.fail("installer rejected feature options in " + " and ".join(unsupported), pytrace=False)
    for as_json, result in results.items():
        check_feature_result(result, case, expected, as_json, sensitive)


# Review cases use the C1 builders and answer key without changing the frozen matrix.
@pytest.fixture
def review_project(tmp_path, monkeypatch, feature_releases, feature_key):
    from types import SimpleNamespace

    sandbox = tmp_path.resolve()
    home, private, root = sandbox / "home", sandbox / "fixture-secret-private", sandbox / "repo"
    for directory in (home, private, root):
        directory.mkdir()
    put_json(private / "journal.json", {"marker": "fixture-secret-journal"})
    for key, value in {"HOME": str(home), "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
                       "GIT_OPTIONAL_LOCKS": "0"}.items():
        monkeypatch.setenv(key, value)

    def build(provider="dvtm", harness="claude", workflow="phase"):
        project, head, skills = feature_project(root, 1, workflow, harness, provider, feature_releases)
        if provider:
            inspector = feature_releases / provider
            version = json.loads((inspector / FEATURE_MANIFEST).read_bytes())["version"]
            delivery = shutil.copytree(inspector, home / "cache" / provider / version)
            skills = delivery / "skills"
            launcher, script = inspector / "bin/dvt-python", inspector / FEATURE_COMMAND
        else:
            version = delivery = None
            inspector = sandbox / "trusted"
            shutil.copytree(skills, inspector / "moved")
            launcher = shutil.copy2(project / ".devtools/bin/dvt-python", inspector / "dvt-python")
            script = inspector / "moved/commit-checks/scripts/install.py"
        feature_handlers(project, 1, harness, provider, skills, private)
        expected = expected_features(feature_key, feature_key["cases"][0], harness, workflow,
                                     provider, version, version, head)
        env = dict(HOME=str(home), PATH=os.environ["PATH"], DVT_PYTHON=sys.executable,
                   GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_OPTIONAL_LOCKS="0")
        other = ".codex" if harness == "claude" else ".claude"
        return SimpleNamespace(root=project, home=home, skills=skills, delivery=delivery, harness=harness,
                               launcher=launcher, script=script, env=env, expected=expected,
                               denied=[private, home / ".claude", home / ".codex", project / other / "settings.json",
                                       project / other / "settings.local.json", project / other / "hooks.json",
                                       project / other / "config.toml"])
    return build


# The normal file-open trap cannot see Git reading ambient configuration in a child.
ISOLATED_FEATURE_GIT = """
import os, sys
protected_tree = os.environ.pop("FIXTURE_NO_WALK", None)
unreadable_tree = os.environ.pop("FIXTURE_UNREADABLE", None)
def require_isolated_git(event, args):
    if event in ("os.walk", "os.scandir", "os.listdir") and (protected_tree or unreadable_tree):
        if isinstance(args[0], (str, bytes, os.PathLike)):
            directory = os.path.abspath(os.fsdecode(args[0]))
            if protected_tree and (directory == protected_tree or directory.startswith(protected_tree + os.sep)):
                refuse("client directory walk")
            if unreadable_tree and directory == unreadable_tree and event != "os.walk":
                raise PermissionError("inaccessible fixture source")
    if event == "subprocess.Popen" and os.fsdecode(args[0]) in ("git", git):
        env = args[3] or os.environ
        if env.get("GIT_CONFIG_GLOBAL") != os.devnull or env.get("GIT_CONFIG_NOSYSTEM") != "1":
            refuse("ambient Git configuration")
sys.addaudithook(require_isolated_git)
"""


def review_cli(project, *args, script=None, guard=True):
    command = [project.launcher, "-I", "-B"]
    env = project.env.copy()
    if guard:
        command.extend(["-c", ISOLATED_FEATURE_GIT + FEATURE_BOOTSTRAP])
        env.update(FIXTURE_DENIED=json.dumps(list(map(str, project.denied))), FIXTURE_GIT=shutil.which("git"))
    before = feature_snapshot(project.root.parent)
    done = subprocess.run([*command, script or project.script, *args], cwd=project.root,
                          env=env, capture_output=True, text=True, timeout=20)
    assert feature_snapshot(project.root.parent) == before
    if guard:
        assert done.returncode != 97, "prohibited read or subprocess"
        assert all(token not in done.stdout + done.stderr for token in
                   (str(project.root.parent), "fixture-secret", "fixture-a", "fixture-b", "$HOME", "Traceback"))
    return done


def review_report(project, feature, *, gap=None, unsafe=False, literal_variant=False):
    args = ["--doctor", "--features", "--root", project.root, "--target", "HEAD",
            "--harness", project.harness, "--inspect-local"]
    if project.delivery:
        args.extend(["--delivery-root", project.delivery])
    report = review_cli(project, *args, "--json")
    text = review_cli(project, *args)
    assert report.returncode == text.returncode
    if unsafe:
        for done in (report, text):
            assert done.returncode == 2 and not done.stdout
            assert re.search(r"^commit checks: .*(unsafe|invalid|path)", done.stderr, re.I)
        return
    assert report.returncode in (0, 1), report.stderr
    assert not report.stderr and not text.stderr
    expected = dict(project.expected, features=[r.copy() for r in project.expected["features"]])
    row, = [r for r in expected["features"] if r["feature"] == feature]
    # Equivalent literal arguments may be recognized. Unsupported forms must stay unknown.
    if literal_variant and report.returncode == 0:
        gap = None
    if gap:
        setup, evidence, intent = gap
        row.update(setup=setup, evidence=evidence, intent=intent, action=FEATURE_ACTIONS[feature])
    actual = json.loads(report.stdout)
    observed, = [r for r in actual["features"] if r["feature"] == feature]
    assert (report.returncode, observed["setup"], observed["evidence"]) == (
        int(bool(gap or expected["action"])), row["setup"], row["evidence"])
    assert actual == expected
    check_feature_text(text.stdout, expected)
    if feature == "capture" and gap:
        guidance, = [line for line in text.stdout.splitlines() if line.startswith("review_capture ")]
        assert not re.search(r"(?<!never )(?<!not )\b(add|install|enable|create|register)\b", guidance, re.I)
    return text.stdout


@pytest.mark.parametrize("binding", ["implicit", "local-default", "local-custom"])
def test_r1_effective_hook(review_project, binding):
    p = review_project(None, "codex")
    git(p.root, "config", "--local", "--unset", "core.hooksPath")
    hook = p.root / ("custom/pre-commit" if binding == "local-custom" else ".git/hooks/pre-commit")
    hook.parent.mkdir(exist_ok=True)
    unit = ".agents/skills/moved/commit-checks"
    hook.write_text(f"#!/bin/sh\n./{unit}/hooks/dvt-python {unit}/scripts/check.py --root . --staged || exit $?\n")
    hook.chmod(0o755)
    elsewhere = p.home / "fixture-secret-hooks"
    elsewhere.mkdir()
    config = p.home / ".gitconfig"
    config.write_text(f'[core]\n    hooksPath = "{elsewhere}"\n')
    p.env["GIT_CONFIG_GLOBAL"] = str(config)
    p.denied.extend([config, elsewhere])
    if binding != "implicit":
        git(p.root, "config", "--local", "core.hooksPath", str(hook.parent.relative_to(p.root)))
    effective = subprocess.check_output(["git", "rev-parse", "--path-format=absolute", "--git-path", "hooks"],
                                        cwd=p.root, env=p.env, text=True).strip()
    assert Path(effective) == (elsewhere if binding == "implicit" else hook.parent)
    legacy = review_cli(p, "--doctor", "--passive", guard=False)
    assert legacy.returncode == 0
    assert json.loads(legacy.stdout)[0]["ok"] is (binding != "implicit")
    if binding != "implicit":
        p.expected["features"][3]["evidence"] = "manual"
        review_report(p, "hook")
    else:
        review_report(p, "hook", gap=("unknown", "unsupported", "selected"))


@pytest.mark.parametrize("case", ["complete", "root", "package", "extra", "unlinked", "relative-link", "url"])
def test_r1_module_pages(review_project, case):
    p = review_project()
    docs = p.root / "guide/catalog"
    catalog = docs / "COMPONENTS.md"
    if case in ("relative-link", "url"):
        link = "../modules/notes.md" if case == "relative-link" else "https://example.com/modules/readme.md"
        catalog.write_text(catalog.read_text() + f"\nSee [design notes]({link}).\n")
        review_report(p, "index")
        return
    catalog.write_text(catalog.read_text().replace("[Modules](modules/_root.md)\n", ""))
    if case == "unlinked":
        (docs / "modules/pkg.md").write_text("# Another inventory\n")
    else:
        # The shipped generator groups package roots, subpackages and extra source directories separately.
        settings = p.root / ".devtools/components_index.settings.json"
        put_json(settings, dict(json.loads(settings.read_bytes()), extra_source_dirs=["tools"]))
        for name in ("src/pkg/reader.py", "tools/helper.py"):
            path = p.root / name
            path.parent.mkdir()
            path.write_text('"""Reader."""\n')
        catalog.write_text(catalog.read_text().replace("src/reader.py", "src/reader.py, src/pkg/reader.py, tools/helper.py"))
        generator = p.skills / "components/scripts/components_index.py"
        done = subprocess.run([p.launcher, "-I", "-B", generator, "--root", p.root, "write"],
                              cwd=p.root, env=p.env, capture_output=True, text=True)
        assert done.returncode == 0, done.stderr
        assert {page.name for page in (docs / "modules").glob("*.md")} == {"_root.md", "pkg.md", "tools.md"}
        assert "](modules/" not in catalog.read_text()
        review_report(p, "index")
        if case == "complete":
            return
    page = {"root": "_root", "package": "pkg", "extra": "tools", "unlinked": "_root"}[case]
    (docs / "modules" / f"{page}.md").unlink()
    review_report(p, "index", gap=("broken", "partial", "selected"))


@pytest.mark.parametrize("delivery", ["source", "plugin"])
@pytest.mark.parametrize("mode", ["doctor", "readiness", "gnd", "abbreviated"])
def test_r1_legacy(review_project, delivery, mode):
    p = review_project()
    if mode != "abbreviated":
        (p.root / ".devtools/components_index.settings.json").unlink()
        outside = p.home / "external-docs"
        outside.mkdir()
        (p.root / "docs").symlink_to(outside, target_is_directory=True)
    script = UNIT / "scripts/install.py" if delivery == "source" else p.script
    options = {"doctor": ["--doctor", "--passive"], "abbreviated": ["--d", "--passive"],
               "readiness": ["--phase-readiness", "--target", "HEAD"], "gnd": ["--doctor-gnd", "--passive"]}
    if mode == "gnd":
        script = script.with_name("check.py")
    done = review_cli(p, *options[mode], "--root", p.root, script=script, guard=False)
    assert done.returncode == 0 and not done.stderr, done.stderr
    value = json.loads(done.stdout)
    if mode == "readiness":
        assert value["hook"]["state"] == "managed"
    elif mode == "gnd":
        assert isinstance(value["required"], bool)
    else:
        assert value[0]["name"] == "commit hook" and value[0]["ok"] is True


@pytest.mark.parametrize("kind", ["custom-hook", "skills-inside", "skills-escape", "delivery-alias"])
def test_r1_paths(review_project, kind):
    p = review_project()
    if kind == "custom-hook":
        git(p.root, "config", "--local", "--unset", "core.hooksPath")
        target = p.root / "scripts/pre-commit"
        target.parent.mkdir()
        target.write_text("#!/bin/sh\nexit 90\n")
        target.chmod(0o755)
        (p.root / ".git/hooks/pre-commit").symlink_to(target)
        review_report(p, "hook", gap=("unknown", "unsupported", "selected"))
    elif kind == "delivery-alias":
        review_report(p, "capture")
        alias = p.home / "fixture-secret-alias"
        alias.symlink_to(p.delivery.parent, target_is_directory=True)
        p.delivery = alias / p.delivery.name
        review_report(p, "capture", unsafe=True)
    else:
        inside = kind == "skills-inside"
        target = p.root / ".agents/skills" if inside else p.home / "fixture-secret-skills"
        target.mkdir(parents=True)
        (p.root / ".claude/skills").symlink_to(os.path.relpath(target, p.root / ".claude"), target_is_directory=True)
        if not inside:
            p.denied.append(target)
        review_report(p, "index", unsafe=not inside)


@pytest.mark.parametrize("scope", ["roles", "trials"])
def test_r1_pool_choices(review_project, scope):
    p = review_project()
    if scope == "roles":
        team = p.root / ".devtools/coders.toml"
        team.write_text(team.read_text().replace('"qwen/fixture-b"]', '"qwen/fixture-b","gemini"]'))
    else:
        (p.root / ".devtools/coders.local.toml").write_text('[trials]\ncoders=["gemini"]\n')
    pool = p.skills / "process-phase/scripts/coder_pool.py"
    # The pool checks the local file with Git. Exclude all client binaries from discovery.
    (p.home / "git").symlink_to(shutil.which("git"))
    p.env["PATH"] = str(p.home)
    done = review_cli(p, "--root", p.root, "show", "--json", script=pool, guard=False)
    if scope == "roles":
        assert done.returncode == 0
        value = json.loads(done.stdout)
        assert [c["tool"] for c in value["configured_coders"]] == ["codex", "qwen"]
        assert any("gemini" in line and "dropped" in line for line in value["warnings"])
    else:
        assert done.returncode != 0 and "invalid trials tool" in done.stderr
    p.env["PATH"] = os.environ["PATH"]
    review_report(p, "comparison", unsafe=scope == "trials")


@pytest.mark.parametrize("spelling", ["equals", "unbuffered", "exec", "redirect", "unquoted", "braces",
                                      "sync-journal", "quoted", "wrong-harness", "mismatch", "one-event"])
def test_r1_capture_commands(review_project, spelling):
    p = review_project(None if spelling == "sync-journal" else "dvtm")
    settings = p.root / ".claude/settings.local.json"
    data = json.loads(settings.read_bytes())
    hooks = data["hooks"]
    for event, groups in hooks.items():
        handler = groups[0]["hooks"][0]
        words = shlex.split(handler["command"])
        python, observer, hook, *flags = words
        if spelling == "equals":
            handler["command"] = shlex.join([python, observer, hook, *(
                f"{key}={value}" for key, value in zip(flags[::2], flags[1::2]))])
        elif spelling == "unbuffered":
            handler["command"] = shlex.join([python, "-u", *words[1:]])
        elif spelling == "exec":
            handler["command"] = "exec " + handler["command"]
        elif spelling == "redirect":
            handler["command"] += " 2>/dev/null || true"
        elif spelling in ("quoted", "unquoted", "braces"):
            suffix = Path(observer).relative_to(p.home)
            prefix = "$" + "{HOME}" if spelling == "braces" else "$HOME"
            target = f"{prefix}/{suffix}"
            if spelling != "unquoted":
                target = f'"{target}"'
            handler["command"] = f"{shlex.quote(python)} {target} " + shlex.join(words[2:])
        elif spelling == "sync-journal":
            journal = words[words.index("--journal") + 1]
            handler["command"] = handler["command"].replace(shlex.quote(journal), '"$HOME/journal.json"')
            p.denied.append(p.home / "journal.json")
        elif spelling == "wrong-harness":
            words[words.index("--harness") + 1] = "codex"
            handler["command"] = shlex.join(words)
        elif spelling == "mismatch" and event == "Stop":
            handler["command"] = handler["command"].replace("journal.json", "other.json")
    if spelling == "one-event":
        del hooks["Stop"]
    put_json(settings, data)
    if spelling in ("wrong-harness", "mismatch", "one-event"):
        review_report(p, "capture", gap=("broken", "partial", "selected"))
    elif spelling == "quoted":
        review_report(p, "capture")
    else:
        review_report(p, "capture", gap=("unknown", "unsupported", "selected"),
                      literal_variant=spelling in ("equals", "unbuffered"))


@pytest.mark.parametrize("scope", ["project", "split", "duplicate", "no-consent"])
def test_r1_capture_sources(review_project, scope):
    p = review_project()
    local = p.root / ".claude/settings.local.json"
    shared = p.root / ".claude/settings.json"
    pair = json.loads(local.read_bytes())["hooks"]
    if scope == "split":
        put_json(local, {"hooks": {"Stop": pair.pop("Stop")}})
    elif scope != "duplicate":
        local.unlink()
    put_json(shared, dict(json.loads(shared.read_bytes()), hooks=pair))
    if scope == "no-consent":
        p.denied.extend([shared, local])
        done = review_cli(p, "--doctor", "--features", "--target", "HEAD", "--harness", "claude", "--json")
        assert done.returncode == 1 and not done.stderr
        row = json.loads(done.stdout)["features"][6]
        assert row["setup"] == "unknown" and row["evidence"] == "unread"
    else:
        gap = ("broken", "partial", "selected") if scope == "duplicate" else None
        review_report(p, "capture", gap=gap)


@pytest.mark.parametrize("flags", [
    pytest.param(["--features", "--harness", "fixture-secret-value"], id="exact"),
    pytest.param(["--feat", "--harn", "fixture-secret-value"], id="abbreviated"),
    pytest.param(["--feat", "--harn=fixture-secret-value"], id="attached"),
    pytest.param(["--feat", "--harn", "claude", "--js=fixture-secret-value"], id="json-value"),
])
def test_r1_private_arguments(review_project, flags):
    p = review_project()
    done = review_cli(p, "--doctor", "--root", p.root, "--target", "HEAD", *flags)
    assert done.returncode == 2 and not done.stdout
    assert done.stderr == "commit checks: invalid feature arguments\n"


@pytest.mark.parametrize("filename", ["only-decoy", "extra-decoy"])
def test_r1_progress_filename(review_project, filename):
    p = review_project(workflow="milestone")
    notes = p.root / ".planning/milestones/reader/notes"
    exact = notes / "phase-1-progress.json"
    decoy = notes / "phase-1-progressXjson"
    shutil.copyfile(exact, decoy)
    if filename == "only-decoy":
        exact.unlink()
    head = feature_commit(p.root)
    p.expected.update(head=head, target=head)
    gap = ("unknown", "unsupported", "undecided") if filename == "only-decoy" else None
    review_report(p, "comparison", gap=gap)


def test_r1_route_action_alone(review_project):
    p = review_project(None, "codex")
    (p.skills / "process-phase/SKILL.md").unlink()
    p.expected["action"] = "select_workflow"
    review_report(p, "comparison")


@pytest.mark.parametrize("case", ["local", "project", "project-pair", "split", "false",
                                  "invalid-local", "invalid-project", "no-consent"])
def test_r2_disable_all_hooks(review_project, feature_key, case):
    p = review_project()
    shared = p.root / ".claude/settings.json"
    local = p.root / ".claude/settings.local.json"
    project_data, local_data = (json.loads(path.read_bytes()) for path in (shared, local))
    if case == "project-pair":
        project_data["hooks"] = local_data.pop("hooks")
    elif case == "split":
        project_data["hooks"] = {"Stop": local_data["hooks"].pop("Stop")}
    source = project_data if case in ("project", "split", "invalid-project") else local_data
    source["disableAllHooks"] = {"false": False, "invalid-local": 1,
                                 "invalid-project": "fixture-secret-invalid"}.get(case, True)
    put_json(shared, project_data)
    put_json(local, local_data)
    if case == "no-consent":
        p.denied.extend([shared, local, p.root / ".devtools/coders.local.toml"])
        expected = expected_features(feature_key, feature_key["cases"][1], "claude", "phase", "dvtm",
                                     p.expected["inspector_version"], None, p.expected["head"])
        for options in ([], ["--json"]):
            done = review_cli(p, "--doctor", "--features", "--target", "HEAD", "--harness", "claude", *options)
            check_feature_result(done, feature_key["cases"][1], expected, bool(options), ["fixture-secret"])
    elif case.startswith("invalid-"):
        review_report(p, "capture", unsafe=True)
    elif case == "false":
        review_report(p, "capture")
    else:
        review_report(p, "capture", gap=("broken", "handlers_disabled", "selected"))


def test_r2_local_hooks_override(review_project):
    p = review_project()
    for name, disabled in (("settings.json", True), ("settings.local.json", False)):
        path = p.root / ".claude" / name
        put_json(path, dict(json.loads(path.read_bytes()), disableAllHooks=disabled))
    review_report(p, "capture")


@pytest.mark.parametrize("case,tools", [
    ("absent", ["codex"]), ("implementer", ["codex"]), ("local-model", ["codex"]),
    ("different", ["claude"]), ("explicit-empty", []), ("explicit-list", ["codex"]),
])
def test_r2_pool_defaults(review_project, case, tools):
    p = review_project()
    team = p.root / ".devtools/coders.toml"
    local = p.root / ".devtools/coders.local.toml"
    team.unlink()
    if case != "absent":
        roles = {"implementer": 'implementer="codex"', "local-model": 'implementer="claude"',
                 "different": 'implementer="claude"', "explicit-empty": 'implementer="codex"\ncoders=[]',
                 "explicit-list": 'implementer="claude"\ncoders=["codex"]'}
        team.write_text("[roles]\n" + roles[case] + "\n")
    if case == "local-model":
        local.write_text(local.read_text() + '\n[roles]\nimplementer="codex/fixture-a"\n')
    # Compare the actual merged configuration, independent of installed tools or accounts.
    (p.home / "git").symlink_to(shutil.which("git"))
    p.env["PATH"] = str(p.home)
    pool = p.skills / "process-phase/scripts/coder_pool.py"
    result = review_cli(p, "--root", p.root, "show", "--json", script=pool, guard=False)
    assert result.returncode == 0 and not result.stderr
    observed = json.loads(result.stdout)
    assert [item["tool"] for item in observed["configured_coders"]] == tools
    assert observed["trials"]["primaries"] == ["codex"] and observed["trials"]["coders"] == ["qwen/fixture-b"]
    p.env["PATH"] = os.environ["PATH"]
    gap = None if "codex" in tools else ("broken", "partial", "selected")
    review_report(p, "comparison", gap=gap)


@pytest.mark.parametrize("case", ["per-skill", "codex", "shared", "agents", "normalized",
                                  "escape", "chained-escape", "private"])
def test_r2_skill_links(review_project, case):
    p = review_project()
    link = p.root / ".claude/skills"
    targets = {"codex": "../.codex/skills", "shared": "../shared/library",
               "agents": "../.agents/skills", "normalized": "../.agents/./skills"}
    if case in targets:
        target = targets[case]
    else:
        link.mkdir()
        link /= "components"
        target = "../../.agents/skills/notes"
    if case in ("escape", "chained-escape", "private"):
        denied = (p.root / ".codex/private" if case == "private" else p.home / "fixture-secret-outside")
        denied.mkdir(parents=True)
        p.denied.extend([denied, link / "scripts"])
        if case == "chained-escape":
            first = p.root / ".agents/skills/notes"
            first.parent.mkdir(parents=True)
            first.symlink_to(denied, target_is_directory=True)
        else:
            target = os.path.relpath(denied, link.parent)
        link.symlink_to(target, target_is_directory=True)
        review_report(p, "index", unsafe=True)
        return
    (link.parent / target).mkdir(parents=True)
    link.symlink_to(target, target_is_directory=True)
    assert link.resolve(strict=True).is_relative_to(p.root)
    for args in (["--doctor", "--passive"], ["--phase-readiness", "--target", "HEAD"]):
        legacy = review_cli(p, *args, guard=False)
        assert legacy.returncode == 0 and not legacy.stderr
    review_report(p, "index")


@pytest.mark.parametrize("flag,argument", [
    ("--journal", '"$HOME/j/journal.json"'), ("--journal", '"${HOME}/j/journal.json"'),
    ("--journal", '$HOME/j/journal.json'), ("--journal", '~/j/journal.json'),
    ("--trace-root", '"${HOME}/traces"'), ("--trace-root", '$HOME/traces'),
    ("--trace-root", '~/traces'),
], ids=["quoted", "braced", "bare", "tilde", "trace-braced", "trace-bare", "trace-tilde"])
def test_r2_private_expressions(review_project, flag, argument):
    p = review_project()
    local = p.root / ".claude/settings.local.json"
    data = json.loads(local.read_bytes())
    p.denied.extend([p.home / "j", p.home / "traces"])
    for groups in data["hooks"].values():
        handler, = groups[0]["hooks"]
        words = shlex.split(handler["command"])
        original = shlex.join([flag, words[words.index(flag) + 1]])
        assert handler["command"].count(original) == 1
        handler["command"] = handler["command"].replace(original, f"{flag} {argument}")
    put_json(local, data)
    gap = None if argument.startswith('"$HOME/') else ("unknown", "unsupported", "selected")
    review_report(p, "capture", gap=gap)


@pytest.mark.parametrize("case", ["empty", "extra", "missing-extra", "unreadable", ".claude", ".codex"])
def test_r2_module_groups(review_project, case):
    p = review_project()
    docs = p.root / "guide/catalog"
    catalog = docs / "COMPONENTS.md"
    body = catalog.read_text().replace("[Modules](modules/_root.md)\n", "")
    if case == "empty":
        (p.root / "src/reader.py").rename(p.root / "src/reader.ts")
        body = body.replace("src/reader.py", "src/reader.ts")
        expected = set()
    else:
        directory = case if case in (".claude", ".codex") else "tools"
        settings = p.root / ".devtools/components_index.settings.json"
        put_json(settings, dict(json.loads(settings.read_bytes()), extra_source_dirs=[directory]))
        guard = p.root / directory / "hooks/guard.py"
        guard.parent.mkdir(parents=True)
        guard.write_text('"""Example hook."""\nraise AssertionError("never run")\n')
        body = body.replace("src/reader.py", f"src/reader.py, {directory}/hooks/guard.py")
        expected = {"_root.md", f"{directory}.md"}
    catalog.write_text(body)
    # Establish the generator's groups before restricting the passive doctor's reads.
    generator = p.skills / "components/scripts/components_index.py"
    for operation in ("write", "--check"):
        done = subprocess.run([p.launcher, "-I", "-B", generator, "--root", p.root, operation],
                              cwd=p.root, env=p.env, capture_output=True, text=True, timeout=20)
        assert done.returncode == 0, done.stderr + done.stdout
    assert {item.name for item in (docs / "modules").glob("*.md")} == expected
    assert "](modules/" not in catalog.read_text()
    gap = None
    if case in (".claude", ".codex"):
        p.env["FIXTURE_NO_WALK"] = str(p.root / case)
        p.denied.append(p.root / case / "hooks")
        gap = ("unknown", "unread", "selected")
    elif case == "unreadable":
        # Simulate EACCES even under a privileged test runner.
        p.env["FIXTURE_UNREADABLE"] = str(p.root / "tools")
        gap = ("unknown", "unread", "selected")
    elif case == "missing-extra":
        (docs / "modules/tools.md").unlink()
        gap = ("broken", "partial", "selected")
    review_report(p, "index", gap=gap)


def test_r2_linked_client_source(review_project):
    p = review_project()
    settings = p.root / ".devtools/components_index.settings.json"
    put_json(settings, dict(json.loads(settings.read_bytes()), extra_source_dirs=[".agents/skills"]))
    link = p.root / ".agents/skills"
    link.parent.mkdir(exist_ok=True)
    target = p.root / ".claude/skills"
    (target / "private").mkdir(parents=True)
    link.symlink_to("../.claude/skills", target_is_directory=True)
    # os.walk will enter a symlink supplied as the top even with followlinks=False.
    p.env["FIXTURE_NO_WALK"] = str(link)
    p.denied.append(target / "private")
    review_report(p, "index", gap=("unknown", "unread", "selected"))


@pytest.mark.parametrize("case", ["encoded", "encoded-missing", "inline", "remote", "unrelated",
                                  "missing", "empty", "traversal", "encoded-traversal"])
def test_r2_module_references(review_project, case):
    p = review_project()
    docs = p.root / "guide/catalog"
    catalog = docs / "COMPONENTS.md"
    links = {
        "encoded": "[notes](modules/my%20notes.md)", "encoded-missing": "[notes](modules/my%20notes.md)",
        "inline": "Example `[Name](modules/NAME.md)` in prose.",
        "remote": "[notes](https://example.invalid/modules/notes.md)",
        "unrelated": "[notes](../modules/notes.md)",
        "missing": "[notes](modules/notes.md)", "empty": "[notes](modules/notes.md)",
        "traversal": "[notes](modules/../notes.md)", "encoded-traversal": "[notes](modules/%2e%2e/notes.md)",
    }
    catalog.write_text(catalog.read_text() + "\n" + links[case] + "\n")
    if case == "encoded":
        (docs / "modules/my notes.md").write_text("# Module inventory\n")
    if case == "empty":
        (docs / "modules/notes.md").write_text(" \n")
    if case.endswith("traversal"):
        (docs / "notes.md").write_text("# Outside the modules directory\n")
        p.denied.append(docs / "notes.md")
        review_report(p, "index", unsafe=True)
    else:
        gap = ("broken", "partial", "selected") if case in ("missing", "empty", "encoded-missing") else None
        review_report(p, "index", gap=gap)


def review_manual_hook(p, folder):
    folder.mkdir(parents=True, exist_ok=True)
    unit = DEST if p.delivery else (p.skills / "commit-checks").relative_to(p.root)
    hook = folder / "pre-commit"
    hook.write_text(f"#!/bin/sh\n./{unit}/hooks/dvt-python {unit}/scripts/check.py --root . --staged || exit $?\n")
    hook.chmod(0o755)
    effective = Path(git(p.root, "rev-parse", "--path-format=absolute", "--git-path", "hooks"))
    assert effective.resolve() == folder.resolve()
    return hook, effective


def review_legacy_manual(p):
    legacy = review_cli(p, "--doctor", "--passive", guard=False)
    assert legacy.returncode == 0 and not legacy.stderr
    assert json.loads(legacy.stdout)[0]["detail"] == "manual invocation present"
    readiness = review_cli(p, "--phase-readiness", "--target", "HEAD", guard=False)
    assert readiness.returncode == 0 and not readiness.stderr
    assert json.loads(readiness.stdout)["hook"]["state"] == "manual"


@pytest.mark.parametrize("provider,harness", [(None, "codex"), ("dvtm", "claude")])
def test_r2_implicit_hook_guidance(review_project, provider, harness):
    p = review_project(provider, harness)
    git(p.root, "config", "--local", "--unset", "core.hooksPath")
    review_manual_hook(p, p.root / ".git/hooks")
    review_legacy_manual(p)
    # Git sees the implicit default in this clean fixture. The private doctor
    # must leave it unresolved and explain how the owner can check the binding.
    text = review_report(p, "hook", gap=("unknown", "unsupported", "selected"))
    guidance, = [line for line in text.splitlines() if line.startswith("install_hook ")]
    assert "core.hooksPath" in guidance and re.search(r"local|checkout|worktree", guidance, re.I)


@pytest.mark.parametrize("case", ["relative", "absolute", "custom", "non-executable", "external",
                                  "redirected", "unrelated-git"])
def test_r2_git_metadata_hooks(review_project, case):
    p = review_project()
    metadata = Path(git(p.root, "rev-parse", "--absolute-git-dir"))
    assert metadata == p.root / ".git"
    folder = metadata / "custom-hooks"
    if case == "unrelated-git":
        folder = p.root / "nested/.git/custom-hooks"
    if case in ("external", "redirected"):
        outside = p.home / "fixture-secret-hooks"
        outside.mkdir()
        p.denied.append(outside)
        if case == "external":
            folder = outside
        else:
            folder.symlink_to(outside, target_is_directory=True)
    binding = folder if case in ("absolute", "external") else folder.relative_to(p.root)
    git(p.root, "config", "--local", "core.hooksPath", str(binding))
    hook, effective = review_manual_hook(p, folder)
    if case in ("relative", "absolute"):
        review_legacy_manual(p)
        p.expected["features"][3]["evidence"] = "manual"
        review_report(p, "hook")
    elif case in ("custom", "external") or (case == "redirected" and effective != folder):
        # Git can canonicalize the redirected directory to an external hooksPath.
        if case == "custom":
            hook.write_text("#!/bin/sh\nexit 90\n")
        if case == "redirected":
            p.denied.append(hook)
        review_report(p, "hook", gap=("unknown", "unsupported", "selected"))
    elif case == "non-executable":
        hook.chmod(0o644)
        review_report(p, "hook", gap=("broken", "partial", "selected"))
    else:
        p.denied.append(hook)
        review_report(p, "hook", unsafe=True)


def test_regex_review_enrollment(repo):
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=test@invalid", "commit", "--allow-empty", "-qm", "base")
    git(repo, "branch", "target")
    git(repo, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/heads/target")
    flag = "--bind-regex-target"
    for ref in ("HEAD", "target", "refs/heads/target~0", "refs/remotes/origin/HEAD", "refs/heads/main",
                "refs/heads/missing", "refs/tags/other"):
        assert install(repo, flag, ref).returncode == 2
    for extra in ("--doctor", "--prepare-manual", "--after-sync", "--passive", "--features"):
        assert install(repo, flag, "refs/heads/target", extra).returncode == 2
    assert install(repo, flag, "refs/heads/target").returncode == 0
    assert not (repo / DEST).exists()
    git(repo, "branch", "-D", "target")
    check = UNIT / "scripts/check.py"
    result = subprocess.run([sys.executable, check, "--staged"], cwd=repo, capture_output=True, text=True)
    assert result.returncode == 2 and flag in result.stdout


def test_regex_review_delivery(repo):
    assert install(repo, "--prepare-manual").returncode == 0
    scripts = repo / DEST / "scripts"
    reader = scripts / "regex_review.py"
    assert reader.read_bytes() == (UNIT / "scripts/regex_review.py").read_bytes()
    reader.unlink()
    command = [sys.executable, scripts / "check.py", "--staged"]
    subprocess.run(command, cwd=repo, check=True)
    policy = repo / ".devtools/regex-review.json"
    policy.write_text("{}")
    git(repo, "add", str(policy))
    result = subprocess.run(command, cwd=repo, capture_output=True, text=True)
    assert result.returncode == 2 and reader.name in result.stdout
    assert install(repo, "--prepare-manual").returncode == 2


MAIN = "refs/heads/main"
REGEX_POLICY = ".devtools/regex-review.json"
REGEX_CONFIG = dict(version=1, roots=["src"], inventory=["tests/test_patterns.py"], decisions=[])


def regex_topic(repo, *, protected=True):
    git(repo, "config", "user.name", "Fixture")
    git(repo, "config", "user.email", "fixture@example.invalid")
    (repo / "src").mkdir()
    (repo / "src/parser.py").write_text("def parse(s):\n    return s\n")
    (repo / "tests").mkdir()
    (repo / "tests/test_patterns.py").write_text("expected = []\n")
    if protected:
        put_json(repo / REGEX_POLICY, REGEX_CONFIG)
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "base")
    git(repo, "branch", "sibling")
    topic = repo.parent / "linked worktree"
    git(repo, "worktree", "add", "-qb", "topic", str(topic))
    return topic


def preflight(topic, code, *, script=None, target=MAIN):
    result = install(topic, "--phase-readiness", "--target", target, script=script)
    assert result.returncode == code, result.stdout + result.stderr
    if code == 2:
        assert result.stderr and "Traceback" not in result.stderr
        return
    report = json.loads(result.stdout)
    if code:
        assert report["hook"]["fix"]
    return report


@pytest.mark.parametrize("provider", ["dvtp", "dvtm"])
def test_regex_review_guide(repo, provider):
    topic = regex_topic(repo)
    script = ROOT / "plugins" / provider / FEATURE_COMMAND
    assert install(topic, script=script).returncode == 0
    assert install(topic, "--bind-regex-target", MAIN, script=script).returncode == 0
    unit = topic / DEST
    checker = unit / "scripts/check.py"
    reader = checker.with_name("regex_review.py")
    previous = "31a88c748421527cfab973edaedd1bf3bc7d737a"
    checker.write_bytes(subprocess.check_output(["git", "show", f"{previous}:skills/commit-checks/scripts/check.py"],
                                                cwd=ROOT))
    reader.unlink()
    source = topic / "src/parser.py"
    source.write_text('import re\ndef parse(s):\n    return re.compile(r"token")\n')
    git(topic, "add", "src/parser.py")

    def hook(code):
        result = subprocess.run(["git", "hook", "run", "pre-commit"], cwd=topic, text=True, capture_output=True)
        assert result.returncode == code, result.stderr
        return result.stdout + result.stderr

    assert "regex review" not in hook(0)
    stale = preflight(topic, 1, script=script)
    assert stale["inspector"]["provider"] == provider
    assert stale["inspector"]["version"] == (ROOT / "devtools/PLUGIN_VERSION").read_text().strip()
    assert stale["hook"]["path"] == str(unit / "hooks/pre-commit")
    assert stale["checker"]["path"] == str(checker)
    assert stale["checker"]["sha256"] == file_hash(checker)
    assert not stale["checker"]["verified"]
    assert stale["checks"]["regex_review"]["selection"] == "protected"
    assert stale["checks"]["regex_review"]["result"] == "unknown"
    unit.rename(topic.parent / "saved unit")
    assert install(topic, script=script).returncode == 0
    for inspector in (script, None):
        ready = preflight(topic, 0, script=inspector)
        assert ready["inspector"]["provider"] == (provider if inspector else "source")
        assert ready["checker"]["verified"] and ready["checker"]["sha256"] == file_hash(checker)
        assert ready["checks"]["project_rules"]["configured"] is False
        assert ready["checks"]["project_rules"]["result"] == "unknown"
    assert "src/parser.py:3:12 parse compile" in hook(1)
    source.write_text("def parse(s):\n    return s\n")
    git(topic, "add", "src/parser.py")
    assert "regex review exited 0" in hook(0)
    (unit / "hooks/pre-commit").unlink()
    assert preflight(topic, 1, script=script)["checker"]["path"] == "unknown"


def staged_regex(topic, code, signal):
    run = subprocess.run([sys.executable, "-I", UNIT / "scripts/check.py", "--staged"],
                         cwd=topic, text=True, capture_output=True)
    assert run.returncode == code and signal in run.stdout, run.stdout + run.stderr


@pytest.mark.parametrize("record", ["selection", "binding"])
@pytest.mark.parametrize("field", ["repository", "prefix", "ref", "commit", "version", "missing", "malformed"])
def test_regex_review_records(repo, record, field):
    topic = regex_topic(repo)
    assert install(topic).returncode == 0
    assert install(topic, "--bind-regex-target", MAIN).returncode == 0
    directory = git(topic, "rev-parse", "--path-format=absolute",
                    "--git-dir" if record == "binding" else "--git-common-dir")
    path, = (Path(directory) / "devtools/regex-review").glob(f"*/{record}.json")
    if field == "missing":
        path.unlink()
    elif field == "malformed":
        path.write_text("{")
    else:
        value = json.loads(path.read_bytes())
        value[field] = "refs/heads/sibling" if field == "ref" else "other"
        put_json(path, value)
    assert "--bind-regex-target" in preflight(topic, 1)["hook"]["fix"]
    staged_regex(topic, 2, "--bind-regex-target")


@pytest.mark.parametrize("proposed", ["index", "head", "neither"])
def test_regex_review_unselected(repo, proposed):
    topic = regex_topic(repo, protected=False)
    assert install(topic).returncode == 0
    if proposed != "neither":
        put_json(topic / REGEX_POLICY, REGEX_CONFIG)
        git(topic, "add", REGEX_POLICY)
        if proposed == "head":
            git(topic, "commit", "--no-verify", "-qm", "proposal")
        preflight(topic, 1)
        staged_regex(topic, 2, "trusted target")
    else:
        preflight(topic, 0)
        staged_regex(topic, 0, "unselected")
    assert install(topic, "--bind-regex-target", MAIN).returncode == 0
    preflight(topic, 1, target="refs/heads/sibling")
    preflight(topic, 1, target="main")
    selection = "unselected" if proposed == "neither" else "pending"
    assert preflight(topic, 0)["checks"]["regex_review"]["selection"] == selection
    staged_regex(topic, 0, selection)
    binding, = Path(git(topic, "rev-parse", "--git-dir")).glob("devtools/regex-review/*/binding.json")
    put_json(binding, dict(json.loads(binding.read_bytes()), ref="refs/heads/sibling"))
    preflight(topic, 1)
    staged_regex(topic, 2, "mismatched")


def test_regex_review_remote_only(repo):
    topic = regex_topic(repo, protected=False)
    assert install(topic).returncode == 0
    put_json(repo / REGEX_POLICY, REGEX_CONFIG)
    git(repo, "add", REGEX_POLICY)
    git(repo, "commit", "--no-verify", "-qm", "activate")
    assert preflight(topic, 1)["checks"]["regex_review"]["selection"] == "protected"
    staged_regex(topic, 0, "unselected locally")
    assert install(topic, "--bind-regex-target", MAIN).returncode == 0
    preflight(topic, 1, target="refs/heads/sibling")
    put_json(repo / REGEX_POLICY, {})
    git(repo, "commit", "--no-verify", "-qam", "invalid policy")
    preflight(topic, 2)
    preflight(topic, 2, target="refs/heads/missing")


@pytest.mark.parametrize("protected", [False, True])
def test_regex_review_manual_hook(repo, protected):
    topic = regex_topic(repo, protected=protected)
    hook = repo / ".git/hooks/pre-commit"
    line = install(topic, "--prepare-manual").stdout.strip()
    if protected:
        assert install(topic, "--bind-regex-target", MAIN).returncode == 0
    preflight(topic, 1)
    hook.write_text(f"#!/bin/sh\ntouch ran\nexit 0\n{line}\n")
    hook.chmod(0o755)
    report = preflight(topic, int(protected))
    assert report["checker"]["path"] == "unknown" and not (topic / "ran").exists()
    hook.write_text(f"#!/bin/sh\n{line}\n")
    assert preflight(topic, 0)["hook"]["state"] == "manual"
    (topic / DEST / "hooks/dvt-python").write_text("#!/bin/sh\ntouch ran\n")
    assert not preflight(topic, int(protected))["checker"]["verified"]
    assert not (topic / "ran").exists()


@pytest.mark.parametrize("file", ["hooks/pre-commit", "hooks/dvt-python", "scripts/check.py", "scripts/regex_review.py"])
def test_regex_review_dispatch(repo, file):
    topic = regex_topic(repo)
    assert install(topic).returncode == 0
    assert install(topic, "--bind-regex-target", MAIN).returncode == 0
    unit = topic / DEST
    path = unit / file
    path.write_text("#!/bin/sh\ntouch ran\n" if file.startswith("hooks/") else "open('ran', 'w').close()\n")
    assert not preflight(topic, 1)["checker"]["verified"]
    assert not (topic / "ran").exists()
    path.unlink()
    preflight(topic, 1)
    path.symlink_to(UNIT / file)
    preflight(topic, 1)


def test_regex_review_independent_inspector(repo):
    topic = regex_topic(repo)
    local = topic / "skills/commit-checks"
    shutil.copytree(UNIT, local)
    assert install(topic).returncode == 0
    assert install(topic, "--bind-regex-target", MAIN).returncode == 0
    assert preflight(topic, 0)["checker"]["verified"]
    (local / "scripts/check.py").write_text("open('ran', 'w').close()\n")
    preflight(topic, 1, script=local / "scripts/install.py")
    assert not (topic / "ran").exists()


def test_regex_review_sibling_advance(repo):
    topic = regex_topic(repo)
    assert install(topic).returncode == 0
    assert install(topic, "--bind-regex-target", MAIN).returncode == 0
    binding, = Path(git(topic, "rev-parse", "--git-dir")).glob("devtools/regex-review/*/binding.json")
    forged = dict(json.loads(binding.read_bytes()), ref="refs/heads/sibling")
    put_json(binding, forged)
    preflight(topic, 1)
    staged_regex(topic, 2, "mismatched")
    git(repo, "switch", "-q", "sibling")
    put_json(repo / REGEX_POLICY, dict(REGEX_CONFIG, roots=["elsewhere"]))
    git(repo, "commit", "--no-verify", "-qam", "remove guarded root")
    put_json(binding, dict(forged, commit=git(repo, "rev-parse", "HEAD")))
    (topic / "src/parser.py").write_text("import re\nre.compile('new')\n")
    git(topic, "add", "src/parser.py")
    preflight(topic, 1)
    staged_regex(topic, 2, "mismatched")
    assert install(topic, "--bind-regex-target", MAIN).returncode == 0
    preflight(topic, 0)
    staged_regex(topic, 1, "src/parser.py")


def test_regex_review_nested_dispatch(repo):
    topic = regex_topic(repo, protected=False)
    root = topic / "app"
    root.mkdir()
    config = '[[sync]]\nsource="skills/commit-checks"\ndest="custom/unit"\n'
    (root / ".devtools.toml").write_text(config)
    put_json(root / REGEX_POLICY, REGEX_CONFIG)
    git(topic, "add", "app")
    assert install(root).returncode == 0
    assert install(root, "--bind-regex-target", MAIN).returncode == 0
    assert preflight(root, 0)["checks"]["regex_review"]["policy"] == "app/" + REGEX_POLICY
    (root / "custom/.devtools.toml").write_text("")
    assert preflight(root, 1)["hook"]["dispatch"] == "unknown"


def test_regex_review_passive(repo, monkeypatch):
    topic = regex_topic(repo)
    assert install(topic).returncode == 0
    assert install(topic, "--bind-regex-target", MAIN).returncode == 0
    put_json(topic / ".devtools/commit-checks.settings.json", {"project_rules": True})
    trap = topic / "python3"
    trap.write_text("#!/bin/sh\ntouch ran\n")
    trap.chmod(0o755)
    monkeypatch.setenv("PATH", str(topic) + os.pathsep + os.environ["PATH"])
    before = (topic / DEST / "hooks/pre-commit").read_bytes()
    monkeypatch.delenv("DVT_PYTHON", raising=False)
    assert "DVT_PYTHON" in preflight(topic, 1)["hook"]["fix"]
    monkeypatch.setenv("DVT_PYTHON", sys.executable)
    report = preflight(topic, 0)
    assert report["checks"]["project_rules"] == dict(configured=True, installed=False, result="unknown")
    assert report["hook"]["launcher"] == str(topic / DEST / "hooks/dvt-python")
    reader = topic / DEST / "scripts/regex_review.py"
    assert report["checker"]["reader_sha256"] == file_hash(reader)
    assert not (topic / "ran").exists()
    assert before == (topic / DEST / "hooks/pre-commit").read_bytes()
    reader.chmod(0)
    try:
        if not os.access(reader, os.R_OK):
            preflight(topic, 2)
    finally:
        reader.chmod(0o644)
