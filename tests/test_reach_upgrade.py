"""Exercise the shipped project upgrade inspector in real Git projects."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT/"plugins/dvtm"
UNIT = ".devtools/commit-checks"
POLICY = ".devtools/reachability.json"
PRIOR = "skills/commit-checks/references/upgrade-prior.json"
COMPONENT_INDEX = "skills/components/scripts/components_index.py"
SELECTION = "skills/process-phase/references/verification-selection.md"
STANDING_RULES = "skills/process-phase/references/standing-rules.md"
PROVE = "skills/process-phase/templates/PROVE.md"
REGEX_PREVIOUS = "31a88c748421527cfab973edaedd1bf3bc7d737a"  # plugins-v0.2.45^{}
SUPPORTED_RELEASES = {
    "plugins-v0.1.53": "4ab142d046900e81ea71de500c4d61562a75064f",
    "plugins-v0.1.54": "11191b6b37a2ae5f64b2c288ed52f8877721d78b",
    "plugins-v0.1.58": "0dd174e50b1c579e3f7db61429f16511613d39e7",
    "plugins-v0.1.60": "42c3df4323080fffd77d5ec681058eeee7e91d84",
    "plugins-v0.1.66": "462bc237e0c58edbefbaf290c0f52149c000170f",
    "plugins-v0.1.96": "9d289256ecb8a70d2b7c803e5620b8b85a0b9c5e",
    "plugins-v0.2.0": "166725738f8ccb14381760555aeb06475b8f4da9",
}


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args], text=True).strip()


def put(repo, path, data):
    dest = repo/path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data.encode() if isinstance(data, str) else data)


def save(repo):
    git(repo, "add", ".")
    git(repo, "-c", "user.name=test", "-c", "user.email=test@localhost", "commit", "-qm", "fixture")
    return git(repo, "rev-parse", "HEAD")


def inspect(repo, target, plugin=PLUGIN, code=0):
    done = subprocess.run([sys.executable, "-I", plugin/"skills/commit-checks/scripts/reach_upgrade.py",
                           "inspect", "--project", repo, "--target", target, "--json"], capture_output=True, text=True)
    assert done.returncode == code, (done.stdout, done.stderr)
    return json.loads(done.stdout) if code == 0 else done.stderr


@pytest.fixture
def project(tmp_path):
    repo = tmp_path/"project"
    repo.mkdir()
    git(repo, "init", "-q")
    put(repo, "src/demo/cli.py", "raise RuntimeError('never import during discovery')\ndef main(): pass\n")
    put(repo, "pyproject.toml", '[project.scripts]\ndemo = "demo.cli:main"\n')
    put(repo, ".devtools.toml", 'declined = ["skills/coders"]\n')
    return repo, save(repo)


def test_both_plugins_in_isolation(project, tmp_path):
    repo, base = project
    before = (git(repo, "write-tree"), git(repo, "show-ref"), git(repo, "status", "--porcelain"))
    reports = []
    for name in ("dvtp", "dvtm"):
        plugin = tmp_path/name
        shutil.copytree(ROOT/"plugins"/name, plugin)
        reports.append(inspect(repo, base, plugin))
    assert reports[0] == reports[1]
    result = reports[0]
    assert result["state"] == "missing" and result["declined"] == ["skills/coders"]
    row, = result["candidates"]
    assert row["selectable"] and row["source_dirs"] == ["src"] and row["path"] == "src/demo/cli.py"
    assert (git(repo, "write-tree"), git(repo, "show-ref"), git(repo, "status", "--porcelain")) == before


@pytest.mark.parametrize(("name", "reason"), [
    ("dvtm", "milestone skill instructs begin and completion; procedural wiring"),
    ("dvt-milestone", "milestone skill instructs begin and completion; procedural wiring"),
    ("dvtp", "verify phase workflow selection"),
    ("dvt-phase", "verify phase workflow selection"),
])
def test_enabled_plugin_takes_precedence_over_standalone(project, name, reason):
    repo, base = project
    put(repo, ".claude/settings.json", json.dumps({"enabledPlugins": {f"{name}@dvt": True}}))
    put(repo, ".devtools/reach-upgrade.json", '{"standalone":true}')
    save(repo)
    phase = next(row for row in inspect(repo, base)["checks"] if row["name"] == "phase")
    assert (phase["state"], phase["reason"]) == ("manual", reason)


def test_paths_on_both_sides_and_diagnostics(project):
    repo, base = project
    put(repo, "src/demo/__main__.py", "from .cli import main\n")
    put(repo, "src/new.py", "def start(): pass\n")
    put(repo, "pyproject.toml", '[project.scripts]\na="demo.cli:main"\nb="demo.cli:main"\nc="new:start"\n')
    put(repo, ".github/workflows/test.yml", 'steps:\n  - run: python src/new.py\n  - run: python "$SCRIPT"\n')
    save(repo)
    rows = inspect(repo, base)
    candidates = {r["command"]: r for r in rows["candidates"]}
    assert candidates["a"]["selectable"] and len(candidates["a"]["origins"]) == 2
    assert candidates["c"]["base"] == "missing path" and not candidates["c"]["selectable"]
    assert not candidates["python -m demo"]["selectable"] and rows["diagnostics"]
    assert "python src/new.py" in candidates


def test_installation_inventory(project):
    repo, base = project
    shutil.copytree(PLUGIN/"skills/commit-checks", repo/UNIT)
    bundle = repo/UNIT/"plugin"
    shutil.copytree(PLUGIN/"skills/components", bundle/"skills/components")
    put(repo, UNIT+"/plugin/.claude-plugin/plugin.json", (PLUGIN/".claude-plugin/plugin.json").read_bytes())
    put(repo, "docs/components/COMPONENTS.md", "# Components\n")
    put(repo, ".github/workflows/renamed.yml", (ROOT/"examples/components-check.yml").read_bytes())
    save(repo)
    assert inspect(repo, base)["state"] == "partial"
    put(repo, POLICY, json.dumps(dict(version=1, runtime=True, threshold=37, source_dirs=["src"],
                                     roots={"demo":{"path":"src/demo/cli.py","name":"main"}})))
    save(repo)
    put(repo, ".devtools/reach-upgrade.json", '{"standalone":true}')
    save(repo)
    result = inspect(repo, base)
    assert result["state"] == "ready" and result["threshold"] == 37, result["checks"]
    with (repo/UNIT/"scripts/check.py").open("a") as f:
        f.write("# local edit\n")
    assert inspect(repo, base)["checks"][1]["state"] == "manual"
    save(repo)
    assert inspect(repo, base)["checks"][1]["state"] == "stale"
    put(repo, ".github/workflows/renamed.yml", "# " + (ROOT/"examples/components-check.yml").read_text())
    save(repo)
    assert inspect(repo, base)["checks"][-1]["state"] == "manual"


def test_reject_bad_inputs(project):
    repo, base = project
    for value in ('{', '{"version":1}'):
        put(repo, POLICY, value)
        assert POLICY in inspect(repo, base, code=2)
    (repo/POLICY).unlink()
    put(repo, ".devtools.toml", '[[sync]]\nsource="skills/commit-checks"\ndest="../escape"\n')
    assert "relative" in inspect(repo, base, code=2)
    put(repo, ".devtools.toml", '[[sync]]\nsource="skills/commit-checks"\ndest="u"\n'*2)
    assert "ambiguous" in inspect(repo, base, code=2)
    (repo/".devtools.toml").unlink()
    os.symlink(repo.parent/"outside", repo/".devtools.toml")
    assert ".devtools.toml" in inspect(repo, base, code=2)


def test_remote_target_freshness(project, tmp_path):
    repo, base = project
    remote = tmp_path/"upstream.git"
    subprocess.run(["git", "clone", "-q", "--bare", repo, remote], check=True)
    git(repo, "remote", "add", "upstream", str(remote))
    git(repo, "fetch", "-q", "upstream")
    branch = git(repo, "branch", "--show-current")
    assert inspect(repo, "upstream/"+branch)["target"] == base
    put(repo, "new.py", "")
    head = save(repo)
    git(repo, "update-ref", "refs/remotes/upstream/"+branch, head)
    assert "stale" in inspect(repo, "upstream/"+branch, code=2)


def test_review_policy_and_workflow(project):
    repo, base = project
    put(repo, POLICY, json.dumps(dict(version=1, runtime=True, source_dirs=["src"],
                                     roots={"removed":{"path":"src/demo/gone.py","name":"main"}})))
    put(repo, ".github/workflows/multiple.yml", "steps:\n  - run: |\n      python src/demo/cli.py\n  - run: 'python src/demo/cli.py'\n")
    put(repo, UNIT+"/scripts/check.py", "# legacy commit checks")
    save(repo)
    result = inspect(repo, base)
    checks = {r["name"]:r for r in result["checks"]}
    assert checks["policy"]["state"] == "manual"
    assert checks["phase"]["state"] == "manual"
    assert checks["verifier"]["state"] == "missing"
    assert any(r["command"] == "python src/demo/cli.py" for r in result["candidates"])


def test_review_invalid_inputs(project):
    repo, base = project
    for name, content in ((".devtools.toml", "[[sync]"), (".devtools.toml", '[[sync]]\nsource="skills/components"'),
                          ("pyproject.toml", "[project.scripts")):
        put(repo, ".devtools.toml", "")
        put(repo, name, content)
        save(repo)
        assert name in inspect(repo, base, code=2)


def test_review_phase_reference(project):
    repo, base = project
    tool = "skills/process-phase/scripts/phase_tool.py"
    put(repo, ".claude/"+tool, (ROOT/"plugins/dvtp"/tool).read_bytes())
    save(repo)
    for name in ("dvtp", "dvtm"):
        result = inspect(repo, base, ROOT/"plugins"/name)
        assert next(r for r in result["checks"] if r["name"]=="phase")["state"] == "present"


def test_legacy_and_unusable_directory_mapping(project):
    repo, base = project
    put(repo, UNIT+"/scripts/check.py", "# legacy checker\n")
    put(repo, ".devtools.toml", '[[sync]]\nsource="skills/components"\ndest="custom/components"\n')
    shutil.copytree(PLUGIN/"skills/components/scripts", repo/"custom/components/scripts")
    save(repo)
    result = inspect(repo, base)
    assert result["state"] == "missing"
    assert result["checks"][2]["state"] == "missing"


def test_no_python_and_duplicate_callable(tmp_path):
    git(tmp_path, "init", "-q")
    put(tmp_path, "README", "docs\n")
    base = save(tmp_path)
    assert inspect(tmp_path, base)["state"] == "inapplicable"
    put(tmp_path, "app.py", "def main(): pass\ndef main(value): pass\n")
    put(tmp_path, "pyproject.toml", '[project.scripts]\napp="app:main"\n')
    head = save(tmp_path)
    row, = inspect(tmp_path, head)["candidates"]
    assert row["head"] == "ambiguous top-level callable" and not row["selectable"]


def adoption_api(monkeypatch):
    path = ROOT/"skills/commit-checks/scripts"
    monkeypatch.syspath_prepend(str(path))
    import reach_adopt
    return reach_adopt


def test_prepare_and_publish(project, tmp_path, monkeypatch):
    adopter = adoption_api(monkeypatch)
    repo, base = project
    shadow = tmp_path/"shadow"
    git(repo, "clone", "-q", str(repo), str(shadow))
    names = adopter.prepare(repo, shadow, base, base, ["demo"])
    assert not (repo/POLICY).exists()
    assert "docs/components/modules/demo.md" in names
    assert not git(repo, "status", "--porcelain")
    assert set(adopter.publish(repo, shadow, names, base)) == set(names)
    policy = json.loads((repo/POLICY).read_bytes())
    assert policy["roots"]["demo"]["path"] == "src/demo/cli.py"
    assert adopter.publish(repo, shadow, names, base) == []
    assert git(repo, "diff", "--cached") == "" and git(repo, "rev-parse", "HEAD") == base
    head = save(repo)
    shadow = tmp_path/"second"
    git(repo, "clone", "-q", str(repo), str(shadow))
    again = adopter.prepare(repo, shadow, base, head, [])
    assert adopter.publish(repo, shadow, again, head) == []


def test_respect_declines_and_existing_files(project, tmp_path, monkeypatch):
    adopter = adoption_api(monkeypatch)
    repo, base = project
    shadow = tmp_path/"shadow"
    git(repo, "clone", "-q", str(repo), str(shadow))
    put(repo, ".devtools/reach-upgrade.json", '{"standalone":true}\n')
    adopter.set_declined(repo, True)
    with pytest.raises(ValueError, match="declined"):
        adopter.prepare(repo, shadow, base, base, ["demo"])
    adopter.set_declined(repo, False)
    assert adopter.preference(repo) == {"standalone":True,"declined":False}
    put(repo, ".github/workflows/components-check.yml", "name: custom\n")
    with pytest.raises(ValueError, match="local file"):
        adopter.prepare(repo, shadow, base, base, ["my-cli=src/demo/cli.py:main"])
    assert (repo/".github/workflows/components-check.yml").read_text() == "name: custom\n"
    assert not (repo/POLICY).exists()


def test_review_publish_preserves_preparation_input(project, tmp_path, monkeypatch):
    adopter = adoption_api(monkeypatch)
    repo, head = project
    shadow = tmp_path/"shadow"
    git(repo, "clone", "-q", str(repo), str(shadow))
    names = adopter.prepare(repo, shadow, head, head, ["demo"])
    put(repo, POLICY, '{"threshold":50}')
    with pytest.raises(ValueError, match="changed during preparation"):
        adopter.publish(repo, shadow, names, head)
    assert (repo/POLICY).read_text() == '{"threshold":50}'
    assert not (repo/UNIT).exists()


def test_review_prior_install_and_unrelated_ci(project, tmp_path, monkeypatch):
    adopter = adoption_api(monkeypatch)
    repo, base = project
    hook = PLUGIN/"skills/commit-checks/hooks/pre-commit"
    put(repo, UNIT+"/hooks/pre-commit", hook.read_bytes())
    (repo/UNIT/"hooks/pre-commit").chmod(0o750)
    # The 0.1.46 manifest includes the original description and keywords.
    prior = subprocess.check_output([
        "git", "--no-replace-objects", "cat-file", "blob",
        "698fa3d037dc1731825c077478fb435fefccbacf:plugins/dvt-milestone/.claude-plugin/plugin.json",
    ], cwd=ROOT)
    assert json.loads(prior)["version"] == "0.1.46"
    manifest = UNIT + "/plugin/.claude-plugin/plugin.json"
    put(repo, manifest, prior)
    put(repo, ".github/workflows/lint.yml", "steps:\n  - run: semver --range '>=1.0' 1.2.3\n")
    head = save(repo)
    shadow = tmp_path/"shadow"
    git(repo, "clone", "-q", str(repo), str(shadow))
    put(repo, manifest, prior + b" ")
    with pytest.raises(ValueError, match="plugin.json differs from release"):
        adopter.prepare(repo, shadow, base, head, ["demo"])
    assert (repo/manifest).read_bytes() == prior + b" " and not (repo/POLICY).exists()
    put(repo, manifest, prior)
    names = adopter.prepare(repo, shadow, base, head, ["demo"])
    assert ".github/workflows/lint.yml" not in names
    assert POLICY in adopter.publish(repo, shadow, names, head)



def action(repo, *args, code=0, plugin=PLUGIN, python=sys.executable):
    done = subprocess.run([python, "-I", plugin/"skills/commit-checks/scripts/reach_upgrade.py",
                           *args,"--project",repo], text=True, capture_output=True)
    assert done.returncode == code, (done.stdout, done.stderr)
    return done.stdout if code != 2 else done.stderr


@pytest.mark.parametrize("name", ["dvtm", "dvtp"])
def test_upgrade_backfill_is_local_and_replays_coverage(project, tmp_path, name):
    repo, _ = project
    plugin = ROOT / "plugins" / name
    private = tmp_path / "private"
    private.mkdir(mode=0o700)
    config = private / "backfill.json"
    snapshot = private / "snapshot.json"
    trace_root = tmp_path / "codex"
    trace = trace_root / "sessions/2026/12/05/rollout-synthetic.jsonl"
    put(trace.parent, trace.name, "\n".join(map(json.dumps, [
        {"type": "session_meta", "timestamp": "2026-12-05T10:00:00Z", "payload": {
            "cwd": str(repo), "id": "fixture", "cli_version": "0.174.0-alpha.17",
            "model_provider": "openai",
        }},
        {"type": "token_usage_record", "timestamp": "2026-12-05T10:01:00Z", "payload": {
            "thread_id": "fixture", "turn_id": "turn", "response_id": "response",
            "usage": {"input_tokens": 40, "cached_input_tokens": 10, "output_tokens": 5},
            "content": "private fixture prompt",
        }},
    ])) + "\n")
    config.write_text(json.dumps({
        "start": "2026-12-05", "end": "2026-12-06", "snapshot": str(snapshot),
        "codex_root": str(trace_root), "claude_root": str(tmp_path / "missing"),
    }))
    config.chmod(0o600)

    put(repo, ".devtools/usage-backfill.json", config.read_bytes())
    save(repo)
    skipped = json.loads(action(repo, "post-upgrade", plugin=plugin))
    assert skipped["token_backfill"] == {"status": "not-opted-in"}
    assert list(private.iterdir()) == [config]

    git(repo, "config", "--local", "devtools.usageBackfill", str(config))
    completed = json.loads(action(repo, "post-upgrade", plugin=plugin))["token_backfill"]
    assert completed["status"] == "verified"
    assert completed["sources"] == {"claude": "unavailable", "codex": "observed"}
    report = completed["report"]
    snapshot = private / completed["snapshot"]
    receipt = private / completed["digest_receipt"]
    assert receipt.read_text().strip() == report["snapshot_sha256"]
    assert report["totals"]["fresh_input"] == {"known": 30, "unknown_rows": 0}
    assert report["totals"]["cache_write"]["unknown_rows"] == 1
    assert report["coverage"]["project_history_completeness"] == "unknown"
    assert report["coverage"]["unassigned_phase"] == 1
    assert "private fixture prompt" not in snapshot.read_text()
    assert str(trace_root) not in json.dumps(completed)
    assert json.loads(action(repo, "post-upgrade", plugin=plugin))["token_backfill"] == completed

    trace.unlink()
    replay = subprocess.check_output([
        sys.executable, plugin / "skills/coders/scripts/usage_accounting.py", "report",
        "--snapshot", snapshot, "--sha256", receipt.read_text().strip(), "--rollups",
    ], text=True)
    assert json.loads(replay) == report


def test_enabled_upgrade_refuses_invalid_backfill_before_publishing(project, tmp_path):
    repo, base = project
    private = tmp_path / "private"
    private.mkdir(mode=0o700)
    config = private / "backfill.json"
    config.write_text("{}")
    config.chmod(0o600)
    git(repo, "config", "--local", "devtools.usageBackfill", str(config))
    before = git(repo, "status", "--porcelain")
    refused = action(repo, "enable", "--target", base, "--root", "demo", code=2)
    assert "token accounting backfill" in refused
    assert git(repo, "status", "--porcelain") == before
    assert not (repo / POLICY).exists()


def test_upgrade_prior_catalog():
    def released(revision, provider, path):
        return subprocess.check_output([
            "git", "--no-replace-objects", "cat-file", "blob", f"{revision}:plugins/{provider}/{path}",
        ], cwd=ROOT)

    # Keep the 0.2.0 catalog intact. Each new digest must come from a released file at that path.
    previous = released(SUPPORTED_RELEASES["plugins-v0.2.0"], "dvtm", PRIOR)
    expected = {key: set(values) for key, values in json.loads(previous).items()}
    expected[PRIOR].add(hashlib.sha256(previous).hexdigest())
    for tag, revision in SUPPORTED_RELEASES.items():
        provider = "dvt-milestone" if tag == "plugins-v0.1.53" else "dvtm"
        phase = "dvt-phase" if tag == "plugins-v0.1.53" else "dvtp"
        for name in (provider, phase):
            rules = released(revision, name, STANDING_RULES)
            expected.setdefault(STANDING_RULES, set()).add(hashlib.sha256(rules).hexdigest())
        expected.setdefault(PROVE, set()).add(hashlib.sha256(released(revision, phase, PROVE)).hexdigest())
        for path in (PRIOR, SELECTION):
            expected.setdefault(path, set()).add(hashlib.sha256(released(revision, provider, path)).hexdigest())
    # Pin the changed companions independently of the proposed installer's inventory.
    for tag in ("plugins-v0.1.96", "plugins-v0.2.0"):
        revision = SUPPORTED_RELEASES[tag]
        for provider in ("dvtp", "dvtm"):
            paths = [
                ".claude-plugin/plugin.json", "skills/commit-checks/scripts/check.py",
                "skills/commit-checks/scripts/install.py", "skills/process-phase/references/review-tool.md",
                "skills/process-phase/scripts/review_tool.py", COMPONENT_INDEX,
            ]
            if provider == "dvtp":
                paths.extend(["skills/process-phase/references/implement.md", "skills/process-phase/scripts/phase_tool.py"])
                if tag == "plugins-v0.2.0":
                    paths.append("skills/process-phase/scripts/codex_gate.py")
            if tag == "plugins-v0.2.0":
                paths.extend(["skills/components/scripts/rules_check.py", "skills/workflow-routing/scripts/setup.py",
                              "skills/workflow-routing/scripts/hook_setup.py", "skills/commit-checks/hooks/dvt-python",
                              "skills/process-phase/references/milestone-record-format.md",
                              "skills/process-phase/references/review-and-record.md",
                              "skills/process-phase/references/review-convergence.md"])
                if provider == "dvtm":
                    paths.append("skills/process-phase/references/spec-note-contract.md")
                else:
                    paths.append("skills/process-phase/references/plan.md")
                    paths.extend(f"skills/process-phase/templates/{name}.md"
                                 for name in ("CONTEXT", "PLAN", "PROVE", "SUMMARY", "TESTS"))
            for path in paths:
                expected.setdefault(path, set()).add(hashlib.sha256(released(revision, provider, path)).hexdigest())
    for provider in ("dvtp", "dvtm"):
        for path in (".claude-plugin/plugin.json", "skills/commit-checks/SKILL.md", PRIOR,
                     "skills/commit-checks/references/components-check.yml",
                     "skills/commit-checks/scripts/check.py", "skills/commit-checks/scripts/governed.py",
                     "skills/commit-checks/scripts/install.py",
                     "skills/components/scripts/rules_check.py",
                     "skills/process-phase/references/implement.md",
                     "skills/process-phase/references/milestone-record-format.md",
                     "skills/process-phase/references/plan.md",
                     "skills/process-phase/references/review-and-record.md",
                     "skills/process-phase/references/review-convergence.md",
                     "skills/process-phase/references/review-tool.md",
                     "skills/process-phase/references/spec-note-contract.md",
                     "skills/process-phase/references/specify.md",
                     "skills/process-phase/references/verification-selection.md",
                     "skills/process-phase/references/verify.md",
                     "skills/process-phase/scripts/milestone_state.py",
                     "skills/process-phase/scripts/phase_tool.py",
                     "skills/process-phase/scripts/phase_verification.py",
                     "skills/process-phase/scripts/review_tool.py",
                     "skills/workflow-routing/scripts/setup.py"):
            expected.setdefault(path, set()).add(hashlib.sha256(released(REGEX_PREVIOUS, provider, path)).hexdigest())
    catalog = (ROOT / PRIOR).read_bytes()
    assert {k: sorted(v) for k, v in json.loads(catalog).items()} == {k: sorted(v) for k, v in expected.items()}
    for provider in ("dvtp", "dvtm"):
        assert (ROOT / "plugins" / provider / PRIOR).read_bytes() == catalog


def install_supported_release(repo, tmp_path, tag, old_name):
    release = tmp_path / "release"
    git(ROOT, "clone", "-q", "--shared", "--branch", tag, str(ROOT), str(release))
    assert git(release, "--no-replace-objects", "rev-parse", "HEAD") == SUPPORTED_RELEASES[tag]
    installer = release / "plugins" / old_name / "skills/commit-checks/scripts/install.py"
    subprocess.run([sys.executable, installer, "--root", repo, "--prepare-manual"], check=True)


@pytest.mark.parametrize("tag,provider,relative", [
    ("plugins-v0.1.53", "dvt-milestone", f"plugin/{SELECTION}"),
    ("plugins-v0.1.53", "dvt-milestone", f"plugin/{STANDING_RULES}"),
    ("plugins-v0.1.53", "dvt-phase", f"plugin/{PROVE}"),
    ("plugins-v0.1.96", "dvtm", f"plugin/{COMPONENT_INDEX}"),
    ("plugins-v0.1.96", "dvtp", f"plugin/{COMPONENT_INDEX}"),
    ("plugins-v0.2.0", "dvtm", f"plugin/{COMPONENT_INDEX}"),
    ("plugins-v0.2.0", "dvtp", f"plugin/{COMPONENT_INDEX}"),
    ("plugins-v0.2.0", "dvtp", f"plugin/{STANDING_RULES}"),
    ("plugins-v0.2.0", "dvtm", "plugin/skills/process-phase/references/spec-note-contract.md"),
    ("plugins-v0.2.0", "dvtp", "plugin/skills/process-phase/templates/PLAN.md"),
    ("plugins-v0.2.0", "dvtm", "hooks/dvt-python"),
    ("plugins-v0.2.0", "dvtp", "hooks/dvt-python"),
])
def test_upgrade_refuses_edited_companion(project, tmp_path, tag, provider, relative):
    from test_workflow_routing_setup import snapshot

    repo, _ = project
    install_supported_release(repo, tmp_path, tag, provider)
    path = f"{UNIT}/{relative}"
    put(repo, path, (repo / path).read_bytes() + b" ")
    base = save(repo)
    before = snapshot(repo)
    new = "dvtp" if provider in ("dvt-phase", "dvtp") else "dvtm"
    error = action(repo, "enable", "--target", base, "--root", "demo", plugin=ROOT / "plugins" / new, code=2)
    assert f"{path} differs from release; preserve and reconcile the local file" in error
    assert snapshot(repo) == before
    assert git(repo, "rev-parse", "HEAD") == base
    assert not git(repo, "status", "--porcelain")


@pytest.mark.parametrize(("tag", "old_name", "new_name"), [
    ("plugins-v0.1.53", "dvt-phase", "dvtp"),
    ("plugins-v0.1.53", "dvt-milestone", "dvtm"),
    ("plugins-v0.1.54", "dvtp", "dvtp"),
    ("plugins-v0.1.54", "dvtm", "dvtm"),
    ("plugins-v0.1.58", "dvtp", "dvtp"),
    ("plugins-v0.1.58", "dvtm", "dvtm"),
    ("plugins-v0.1.60", "dvtp", "dvtp"),
    ("plugins-v0.1.60", "dvtm", "dvtm"),
    ("plugins-v0.1.66", "dvtp", "dvtp"),
    ("plugins-v0.1.66", "dvtm", "dvtm"),
])
def test_upgrade_from_supported_releases(project, tmp_path, tag, old_name, new_name):
    repo, _ = project
    install_supported_release(repo, tmp_path, tag, old_name)
    base = save(repo)

    if tag in ("plugins-v0.1.58", "plugins-v0.1.60"):
        private = tmp_path / "private"
        private.mkdir(mode=0o700)
        empty = tmp_path / "empty-trace-root"
        empty.mkdir()
        config = private / "backfill.json"
        config.write_text(json.dumps({
            "start": "2026-12-05", "end": "2026-12-06", "snapshot": str(private / "snapshot.json"),
            "codex_root": str(empty),
        }))
        config.chmod(0o600)
        git(repo, "config", "--local", "devtools.usageBackfill", str(config))
        initial = json.loads(action(repo, "post-upgrade", plugin=ROOT / "plugins" / new_name))["token_backfill"]
        put(repo, ".planning/reviews/pr-1-r1/run.json", '{"reviewer":"claude","state":"done"}')
    plugin = ROOT / "plugins" / new_name
    result = json.loads(action(repo, "enable", "--target", base, "--root", "demo", plugin=plugin))
    assert result["evidence_ok"]
    if tag in ("plugins-v0.1.58", "plugins-v0.1.60"):
        backfill = result["token_backfill"]
        assert backfill["status"] == "verified"
        assert backfill["sources"] == {"claude": "not-configured", "codex": "no-matching-files"}
        assert backfill["report"]["coverage"]["observations"] == 0
        assert backfill["snapshot"] != initial["snapshot"]
        for version in (initial, backfill):
            assert (private / version["snapshot"]).is_file()
            assert (private / version["digest_receipt"]).is_file()
    else:
        assert result["token_backfill"] == {"status": "not-opted-in"}
    assert f"{UNIT}/plugin/.claude-plugin/plugin.json" in result["written"]
    bundle = repo / UNIT / "plugin"
    for path in bundle.rglob("*"):
        if path.is_file():
            assert path.read_bytes() == (plugin / path.relative_to(bundle)).read_bytes()


def test_enable_trial_is_retained_and_preserves_index(project):
    repo, base = project
    put(repo, "unrelated.txt", "keep\n")
    git(repo, "add", "unrelated.txt")
    original = git(repo,"write-tree")
    result = json.loads(action(repo, "enable","--target",base,"--root","demo"))
    assert result["status"] == "adoption-trial" and result["evidence_ok"] and result["obligations"] == 0
    assert POLICY in result["included"] and "unrelated.txt" not in result["included"]
    assert git(repo,"rev-parse", result["proposed"]+"^{tree}") == result["tree"]
    assert git(repo,"write-tree") == original and git(repo,"rev-parse","HEAD") == base
    again = json.loads(action(repo, "enable","--target",base))
    assert again["written"] == [] and again["tree"] == result["tree"]
    put(repo, "src/demo/cli.py", "def main(): return 1\n")
    git(repo, "add", "src/demo/cli.py")
    put(repo, "src/demo/cli.py", "def main(): return 2\n")
    assert "mixed staged" in action(repo,"enable","--target",base,"--include-path","src/demo/cli.py",code=2)


def test_shipped_pr_job_uses_enabled_base(project, tmp_path, monkeypatch):
    import textwrap
    repo, _ = project
    source = "src/demo/cli.py"
    env_dir = tmp_path/"replay-env"
    subprocess.run([sys.executable,"-m","venv","--without-pip",env_dir],check=True)
    python = env_dir/"bin/python"
    site = Path(subprocess.check_output([python,"-c","import sysconfig; print(sysconfig.get_path('purelib'))"],text=True).strip())
    (site/"upgrade_demo_dependency.py").write_text("initial = 0\n")
    monkeypatch.setenv("PATH", str(python.parent)+os.pathsep+os.environ["PATH"])
    original = "def main():\n    from upgrade_demo_dependency import initial\n    return initial\n"
    growth = original.replace("    return initial\n", "    total = initial\n" + "    total += 1\n"*30 + "    return total\n")
    put(repo, source, original)
    put(repo, "docs/components/COMPONENTS.md", "# Components\n\n### demo.cli\n- does: Run demo\n- verbs: run demo\n- status: canonical\n- modules: src/demo/cli.py\n")
    base = save(repo)
    put(repo, source, growth)
    trial = json.loads(action(repo,"enable","--target",base,"--root","demo","--include-path",source,python=python))
    assert trial["status"] == "adoption-trial" and trial["ok"] and not trial["evidence_ok"] and trial["missing"]
    put(repo, source, original)
    enabled = save(repo)
    put(repo, source, growth)
    missing = json.loads(action(repo,"enable","--target",enabled,"--include-path",source,code=1,python=python))
    assert missing["status"] == "enforced" and not missing["evidence_ok"] and not missing["written"]
    put(repo, UNIT+"/scripts/check.py", "raise SystemExit('HEAD_SENTINEL')\n")
    catalog = repo/"docs/components/COMPONENTS.md"
    catalog.write_text(catalog.read_text().replace("- does: Run demo", "- does: Return the demo total"))
    bad = save(repo)

    workflow = (repo/".github/workflows/components-check.yml").read_text()
    shell = textwrap.dedent(workflow.split("        run: |\n")[-1])
    def run_job(tip, label):
        folder = tmp_path/label
        folder.mkdir()
        return subprocess.run(["bash","-e","-c",shell],cwd=repo,text=True,capture_output=True,
                              env=dict(os.environ, BASE_SHA=enabled,HEAD_SHA=tip,RUNNER_TEMP=str(folder)))
    failed = run_job(bad, "first")
    assert failed.returncode == 1 and "HEAD_SENTINEL" not in failed.stdout+failed.stderr
    rows = {key["id"]:dict(disposition="Exercise the changed demo command",base={"expect":0},head={"expect":30})
            for key in missing["missing"]}
    put(repo, ".devtools/reach-evidence.json", json.dumps({"version":1,"rows":rows}))
    accepted = run_job(save(repo), "second")
    assert accepted.returncode == 0, accepted.stdout+accepted.stderr


def test_sync_noop_reports_upgrade_and_decline(project):
    repo, _ = project
    put(repo,".devtools.toml",'[[sync]]\nsource="skills/coders"\ndest=".claude/skills/coders"\n')
    save(repo)
    cmd = [sys.executable,ROOT/"devtools/sync.py","apply","--project",repo,"--source",ROOT,"--as-is"]
    subprocess.run(cmd,check=True,capture_output=True)
    second = subprocess.run(cmd,check=True,capture_output=True,text=True)
    assert '"keep"' in second.stdout and "Reachability missing" in second.stdout
    action(repo,"decline")
    assert "Reachability missing" not in subprocess.run(cmd,check=True,capture_output=True,text=True).stdout
    action(repo,"reconsider")
    assert "Reachability missing" in subprocess.run(cmd,check=True,capture_output=True,text=True).stdout


def test_synced_mapped_index_trial(project):
    repo, _ = project
    cfg = (ROOT/"examples/milestone-project.devtools.toml").read_text().replace(
        'after_apply = [".devtools/bin/dvt-python scripts/components_index.py write", ".devtools/bin/dvt-python .devtools/commit-checks/scripts/install.py --after-sync"]',
        "after_apply = []").replace("scripts/components_index.py\"", "tools/index.py\"")
    cfg = cfg.replace('source = "skills/components/tools/index.py"', 'source = "skills/components/scripts/components_index.py"')
    cfg = cfg.replace('exclude = ["tools/index.py"', 'exclude = ["scripts/components_index.py"')
    put(repo, ".devtools.toml", cfg)
    base = save(repo)
    done = subprocess.run([sys.executable, ROOT/"devtools/sync.py","apply","--as-is","--project",repo],
                          capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    save(repo)
    result = json.loads(action(repo,"enable","--target",base,"--root","demo",plugin=PLUGIN))
    assert result["status"] == "adoption-trial" and result["evidence_ok"]
    assert "docs/components/graph.md" in result["written"]
    save(repo)
    assert action(repo, "advice") == ""


def test_enable_refuses_project_reader_the_release_holds(project):
    """Issue 236: a copy no delivery lists cannot read a workflow project."""
    repo, _ = project
    copy, delivered = "scripts/components_index.py", f"{UNIT}/plugin/{COMPONENT_INDEX}"
    put(repo, ".planning/phases/01-first/01-PLAN.md", "# Phase 1\n")
    put(repo, ".devtools/components_index.settings.json", json.dumps({"script_path": copy}))
    for reader in ((PLUGIN/COMPONENT_INDEX).read_bytes(), b"# the reader of an earlier release\n"):
        put(repo, copy, reader)
        base = save(repo)
        error = action(repo, "enable", "--target", base, "--root", "demo", code=2)
        assert copy in error and "missing_reader" in error and delivered in error
        assert "reconcile component index writer" not in error
        assert (repo/copy).read_bytes() == reader and git(repo, "status", "--porcelain") == ""
    git(repo, "rm", "-q", copy, ".devtools/components_index.settings.json")
    base = save(repo)
    result = json.loads(action(repo, "enable", "--target", base, "--root", "demo"))
    assert result["status"] == "adoption-trial" and result["evidence_ok"]
    assert delivered in result["written"]


def test_enable_keeps_project_reader_without_a_workflow(project):
    repo, _ = project
    copy = "scripts/components_index.py"
    put(repo, ".devtools/components_index.settings.json", json.dumps({"script_path": copy}))
    put(repo, copy, (PLUGIN/COMPONENT_INDEX).read_bytes())
    base = save(repo)
    result = json.loads(action(repo, "enable", "--target", base, "--root", "demo"))
    assert result["status"] == "adoption-trial" and result["evidence_ok"]
    assert [row["path"] for row in result["checks"] if row["name"] == "index"] == [copy]


def workflow_project_with_copy(project, monkeypatch):
    repo, _ = project
    repo = repo.resolve()
    copy, release = "scripts/components_index.py", (PLUGIN/COMPONENT_INDEX).read_bytes()
    put(repo, ".planning/phases/01-first/01-PLAN.md", "# Phase 1\n")
    put(repo, copy, release)
    return adoption_api(monkeypatch), repo, copy, Path(UNIT)/"plugin"/COMPONENT_INDEX, release


def test_held_reader_leaves_a_listed_copy_alone(project, monkeypatch):
    """PR 242 review F4: a sync-mapped copy and a receipt-listed copy are not asked."""
    adopter, repo, copy, delivered, release = workflow_project_with_copy(project, monkeypatch)
    older = b"# the reader of an earlier release\n"
    put(repo, copy, older)
    assert adopter.held_reader(repo, repo/copy, {}, delivered, release) is True
    assert (repo/copy).read_bytes() == older
    monkeypatch.setattr(adopter.subprocess, "run", lambda *a, **k: pytest.fail("a listed copy is not run"))
    assert adopter.held_reader(repo, repo/copy, {COMPONENT_INDEX: copy}, delivered, release) is False
    put(repo, ".devtools-receipt.json", json.dumps({"files": {copy: {"origin": COMPONENT_INDEX, "sha256": "0"*64}}}))
    assert adopter.held_reader(repo, repo/copy, {}, delivered, release) is False
    assert (repo/copy).read_bytes() == older


def test_mapped_reader_wins_over_an_unlisted_script_path(project, monkeypatch):
    """PR 242 review F2: while the reader is sync-mapped, script_path cannot choose another copy."""
    adopter, repo, copy, _, release = workflow_project_with_copy(project, monkeypatch)
    put(repo, "tools/index.py", release)
    put(repo, ".devtools/components_index.settings.json", json.dumps({"script_path": copy}))
    assert adopter.locations(repo)[0][COMPONENT_INDEX] == repo/copy
    put(repo, ".devtools.toml", f'[[sync]]\nsource="{COMPONENT_INDEX}"\ndest="tools/index.py"\n')
    assert adopter.read_config(repo)[1] == {COMPONENT_INDEX: "tools/index.py"}
    assert adopter.locations(repo)[0][COMPONENT_INDEX] == repo/"tools/index.py"


def test_held_reader_survives_a_malformed_receipt(project, monkeypatch):
    """PR 242 review F3: the delivered reader is settled before the receipt is read."""
    adopter, repo, copy, delivered, release = workflow_project_with_copy(project, monkeypatch)
    put(repo, str(delivered), release)
    monkeypatch.setattr(adopter.subprocess, "run", lambda *a, **k: pytest.fail("no reader runs on a bad receipt"))
    for receipt in ('{"files": null}', "[]", "{"):
        put(repo, ".devtools-receipt.json", receipt)
        assert adopter.held_reader(repo, repo/delivered, {}, delivered, release) is False
        with pytest.raises(ValueError, match=r"\.devtools-receipt\.json"):
            adopter.held_reader(repo, repo/copy, {}, delivered, release)
        assert (repo/copy).read_bytes() == release


def test_upgrade_advice_names_the_project_copy_in_both_plugins():
    """PR 242 review F1: the build must not turn the project's copy into the plugin's reader."""
    for name in ("dvtm", "dvtp"):
        text = (ROOT/f"plugins/{name}/skills/commit-checks/SKILL.md").read_text()
        advice = text[text.index("its own copy of the component index reader"):].split("\n\n")[0]
        assert "CLAUDE_PLUGIN_ROOT" not in advice and "`scripts` folder" in advice
        assert f"`{UNIT}/plugin/{COMPONENT_INDEX}`" in advice


def test_dirty_catalog_and_nested_sync_advice(project, tmp_path):
    repo, _ = project
    catalog = "docs/components/COMPONENTS.md"
    original = "# Components\n\n### demo.cli\n- does: Run demo\n- verbs: run demo\n- status: canonical\n- modules: src/demo/cli.py\n"
    put(repo, catalog, original)
    base = save(repo)
    put(repo, catalog, original.replace("Run demo","Keep the owner's description"))
    result = json.loads(action(repo, "enable", "--root","demo","--target",base))
    assert result["evidence_ok"] and "Keep the owner's description" in (repo/catalog).read_text()


def test_nested_sync_advice(project):
    repo, _ = project
    put(repo,"sub/.devtools.toml",'[[sync]]\nsource="skills/coders"\ndest="coders"\n')
    nested = subprocess.run([sys.executable, ROOT/"devtools/sync.py","apply","--as-is","--project",repo/"sub"],
                            check=True,text=True,capture_output=True)
    assert "Reachability inspection unavailable" not in nested.stdout


def test_automation_can_distinguish_a_required_choice(project):
    repo, base = project
    state = json.loads(action(repo,"enable","--target",base,"--json",code=3))
    assert state["status"] == "action-required" and state["selectable"] == ["demo"]
    assert state["next_actions"] == ["select-roots","decline"]
    assert json.loads(action(repo,"inspect","--target",base))["next_actions"] == state["next_actions"]
    assert json.loads(action(repo,"advice","--json"))["next_actions"] == state["next_actions"]
    put(repo, ".devtools.toml", "[[sync]")
    assert ".devtools.toml" in action(repo,"enable","--target",base,"--json",code=2)


def test_retain_resolved_root_outside_growth_scope(project):
    repo, base = project
    action(repo, "enable", "--target", base, "--root", "demo")
    policy = json.loads((repo / POLICY).read_bytes())
    policy["include"] = ["src/core"]
    put(repo, POLICY, json.dumps(policy))
    put(repo, "src/core/service.py", "def value(): return 1\n")
    base = save(repo)

    report = inspect(repo, base)
    root = next(row for row in report["candidates"] if row["command"] == "demo")
    assert root["base"] == root["head"] == "resolved" and not root["in_scope"]
    assert next(c for c in report["checks"] if c["name"] == "policy")["state"] == "present"
    trial = json.loads(action(repo, "enable", "--target", base))
    assert trial["evidence_ok"] and trial["obligations"] == 0
    assert json.loads((repo / POLICY).read_bytes()) == policy


def test_sync_advice_checks_delivered_release(project, tmp_path):
    repo, base = project
    action(repo, "enable", "--target", base, "--root", "demo")
    put(repo, ".devtools/reach-upgrade.json", '{"standalone":true}')
    probe = "skills/commit-checks/scripts/reach_probe.py"
    dest = UNIT + "/scripts/reach_probe.py"
    put(repo, ".devtools.toml", f'[[sync]]\nsource="{probe}"\ndest="{dest}"\n')
    save(repo)

    release = tmp_path / "release"
    shutil.copytree(ROOT / "skills", release / "skills", symlinks=True)
    shutil.copytree(ROOT / "examples", release / "examples")
    put(release, probe, (release / probe).read_text() + "\n# New release\n")
    sync = [sys.executable, ROOT / "devtools/sync.py", "apply", "--as-is",
            "--source", release, "--project", repo]
    subprocess.run([*sync, "--adopt"], capture_output=True, text=True, check=True)
    save(repo)
    again = subprocess.run(sync, capture_output=True, text=True, check=True)
    assert '"keep": 1' in again.stdout
    assert "Reachability" not in again.stdout
    assert "Reachability partial" in action(repo, "advice")


@pytest.mark.skipif(
    shutil.which("gnd") is None and importlib.util.find_spec("gnd") is None,
    reason="dispatch inspection requires GND",
)
def test_dispatch_inspection_queries_only_the_selected_committed_root(project):
    repo, base = project
    sample = (ROOT / "examples/dispatch-context/stage_table.py").read_bytes()
    put(repo, "src/demo/cli.py", sample)
    put(repo, "pyproject.toml", '[project.scripts]\ndemo = "demo.cli:run"\n')
    head = save(repo)
    put(repo, "src/demo/cli.py", "def this working copy does not parse\n")
    index = git(repo, "write-tree")
    assert "demo" in inspect(repo, head)["dispatch_context_help"]["roots"]
    plugin_script = PLUGIN / "skills/commit-checks/scripts/reach_upgrade.py"
    result = subprocess.run([sys.executable, "-I", plugin_script, "inspect", "--project", repo, "--target", head,
                             "--dispatch-root", "demo", "--json"], capture_output=True, text=True)
    assert result.returncode == 0, (result.stdout, result.stderr)
    report = json.loads(result.stdout)["dispatch"]
    assert report["revision"] == head and report["command"] == "demo"
    assert {row["root"] for row in report["query"]["roots"]} == {"demo.cli:run"}
    assert report["query"]["dispatch_context"]["suggestions"]
    assert git(repo, "write-tree") == index
    assert (repo / "src/demo/cli.py").read_text().startswith("def this working copy")

@pytest.mark.parametrize("tag", ["plugins-v0.1.58", "plugins-v0.1.66"])
def test_upgrade_refreshes_both_known_workflow_copies(project, tag):
    repo, _ = project
    official = "skills/commit-checks/references/components-check.yml"
    old = subprocess.check_output(
        ["git", "-C", ROOT, "show", f"{tag}:plugins/dvtm/{official}"]
    )
    paths = (".github/workflows/components-check.yml", ".github/workflows/renamed.yml")
    for path in paths:
        put(repo, path, old)
    base = save(repo)
    action(repo, "enable", "--target", base, "--root", "demo", plugin=PLUGIN)
    assert all((repo / path).read_bytes() == (PLUGIN / official).read_bytes() for path in paths)


def routed_release(repo, tmp_path, tag, workflow, provider):
    from test_workflow_routing_setup import (
        PLUGINS, check_exit, client_settings, extract_plugin, installed_setup, paired_plugin,
    )

    old = f"dvt-{workflow}" if tag == "plugins-v0.1.53" else PLUGINS[workflow]
    revision = REGEX_PREVIOUS if tag == "plugins-v0.2.45" else SUPPORTED_RELEASES[tag]
    previous, version = extract_plugin(tmp_path, revision, old)
    assert tag == f"plugins-v{version}"
    installer = previous / "skills/commit-checks/scripts/install.py"
    subprocess.run([sys.executable, "-I", installer, "--root", repo, "--prepare-manual"], check=True)
    if tag == "plugins-v0.2.45":
        assert not (repo / UNIT / "scripts/regex_review.py").exists()
        put(repo, ".github/workflows/components-check.yml",
            (previous / "skills/commit-checks/references/components-check.yml").read_bytes())
    put(repo, ".devtools/project.md", "Keep the selected workflow.\n")
    put(repo, ".devtools/components_index.settings.json", '{"package_dir":"src"}\n')
    put(repo, POLICY, json.dumps(dict(version=1, runtime=True, threshold=37, source_dirs=["src"],
                                     roots={"demo": {"path": "src/demo/cli.py", "name": "main"}})))
    put(repo, ".planning/STATE.md" if workflow == "phase" else ".planning/milestones/red/001-plan.md",
        "Owner gate pending\n")
    plugin = paired_plugin(tmp_path, provider)
    client_settings(repo, "codex", **{provider: True})
    check_exit(installed_setup(repo, plugin, "apply", "--workflow", workflow, "--codex", "plugin",
                               "--codex-plugin-root", plugin, "--codex-provider", provider), 0)
    return previous, plugin, save(repo)


@pytest.mark.parametrize("workflow", ["phase", "milestone"])
@pytest.mark.parametrize("tag,switch", [
    ("plugins-v0.1.53", True), ("plugins-v0.1.96", True), ("plugins-v0.2.0", True),
    ("plugins-v0.1.96", False), ("plugins-v0.2.0", False), ("plugins-v0.2.45", False),
])
def test_parity_upgrade_reach(project, tmp_path, workflow, tag, switch):
    from test_workflow_routing_setup import PLUGINS, snapshot

    repo, base = project
    old = PLUGINS[workflow]
    provider = ("dvtm" if old == "dvtp" else "dvtp") if switch else old
    previous, plugin, head = routed_release(repo, tmp_path, tag, workflow, provider)
    # Switched projects exercise adoption. Same-provider upgrades also check the old base verifier.
    target = base if switch else head
    command = ("enable", "--target", target)
    before = snapshot(repo)
    if switch:
        refusal = f"wrong provider {old}; use {provider}"
        assert refusal in inspect(repo, target, plugin, code=2)
        assert snapshot(repo) == before
        for prior in (None, plugin, repo / UNIT / "plugin"):
            options = ("--previous-release", prior) if prior else ()
            assert refusal in action(repo, *command, *options, plugin=plugin, code=2)
            assert snapshot(repo) == before
        command += ("--previous-release", previous)
    else:
        shutil.rmtree(previous)
    result = json.loads(action(repo, *command, plugin=plugin))
    assert result["ok"] and result["evidence_ok"] and result["head"] == head
    assert result["status"] == ("adoption-trial" if switch else "enforced")
    assert result["token_backfill"] == {"status": "not-opted-in"}
    assert result["roots"] == json.loads(before[Path(POLICY)][1])["roots"]
    assert git(repo, "rev-parse", "HEAD") == head and not git(repo, "diff", "--cached")
    after = snapshot(repo)
    for path, original in before.items():
        if tag == "plugins-v0.2.45" and path == Path(".github/workflows/components-check.yml"):
            assert after[path][1] == (plugin / "skills/commit-checks/references/components-check.yml").read_bytes()
        elif not path.is_relative_to(UNIT):
            assert after[path] == original
    if tag == "plugins-v0.2.45":
        from test_commit_checks import exercise_regex_delivery
        exercise_regex_delivery(tmp_path, repo / UNIT)
    assert (repo / UNIT / "plugin/.claude-plugin/plugin.json").read_bytes() == (
        plugin / ".claude-plugin/plugin.json").read_bytes()
    save(repo)
    assert git(repo, "rev-parse", "HEAD^{tree}") == result["tree"]
    saved = snapshot(repo)
    report = inspect(repo, target, plugin)
    assert report["threshold"] == 37 and report["declined"] == ["skills/coders"]
    phase = next(row for row in report["checks"] if row["name"] == "phase")
    if workflow == "phase":
        assert phase["state"] == "present"
    else:
        assert phase["state"] == "manual" and "milestone" in phase["reason"]
    assert snapshot(repo) == saved
    put(repo, ".codex/config.toml", f'[plugins."{provider}@dvt"]\nenabled=false\n')
    saved = snapshot(repo)
    assert f"provider {provider} is not enabled" in inspect(repo, target, plugin, code=2)
    assert snapshot(repo) == saved


@pytest.mark.parametrize("workflow", ["phase", "milestone"])
@pytest.mark.parametrize("tag", ["plugins-v0.1.53", "plugins-v0.1.96", "plugins-v0.2.0", "plugins-v0.2.45"])
def test_parity_upgrade_reach_edited_checker(project, tmp_path, workflow, tag):
    from test_workflow_routing_setup import PLUGINS, snapshot

    repo, base = project
    provider = PLUGINS[workflow]
    switch = tag == "plugins-v0.1.53"
    if switch:
        provider = "dvtm" if provider == "dvtp" else "dvtp"
    previous, plugin, head = routed_release(repo, tmp_path, tag, workflow, provider)
    path = f"{UNIT}/scripts/check.py"
    put(repo, path, (repo / path).read_bytes() + b" ")
    before = snapshot(repo)
    prior = ("--previous-release", previous)
    for options in ([prior] if switch else [(), prior]):
        # Existing roots take precedence even when the checker also needs reconciliation.
        error = action(repo, "enable", "--target", base, "--root", "demo", *options, plugin=plugin, code=2)
        assert "already defines the roots" in error and snapshot(repo) == before
        error = action(repo, "enable", "--target", base, *options, plugin=plugin, code=2)
        assert f"{path} differs from release; preserve and reconcile the local file" in error
        assert snapshot(repo) == before
        assert git(repo, "rev-parse", "HEAD") == head and not git(repo, "diff", "--cached")
        if not options:
            assert "--previous-release" in error and "trusted" in error


@pytest.mark.parametrize("side", ["dvtp", "dvtm"])
@pytest.mark.parametrize("layout", ["split", "union"])
def test_paired_mode_reach(project, tmp_path, monkeypatch, side, layout):
    from test_plugins import mode_install

    repo, base = project
    plugin = mode_install(tmp_path, side, layout)
    config = dict(version=1, delivery={"claude": "plugin", "codex": "disabled"},
                  providers={"claude": side})
    path = ".devtools/workflow-routing.json"
    put(repo, path, json.dumps(dict(config, workflow="milestone")))
    put(repo, ".claude/settings.json", '{"enabledPlugins":{"dvtp@dvt":true,"dvtm@dvt":true}}')
    put(repo, ".devtools/components_index.settings.json", "{}")
    shutil.copytree(plugin, repo / UNIT / "plugin")
    save(repo)
    adopter = adoption_api(monkeypatch)
    assert adopter.release_plugin(repo).name == side
    phase = next(r for r in inspect(repo, base, plugin)["checks"] if r["name"] == "phase")
    assert phase["state"] == "manual" and "milestone" in phase["reason"]
    put(repo, path, json.dumps(dict(config, workflow="phase")))
    save(repo)
    phase = next(r for r in inspect(repo, base, plugin)["checks"] if r["name"] == "phase")
    assert phase["state"] == ("present" if layout == "union" or side == "dvtp" else "manual")
    (repo / path).unlink()
    before = git(repo, "status", "--porcelain")
    with pytest.raises(ValueError, match="multiple enabled"):
        adopter.release_plugin(repo)
    assert "multiple enabled" in inspect(repo, base, plugin, code=2)
    assert git(repo, "status", "--porcelain") == before


@pytest.mark.parametrize("provider", ["dvtp", "dvtm"])
def test_choice_upgrade_inspect_selected_clients(project, tmp_path, provider):
    from test_commit_install import feature_snapshot, put_json
    from test_feature_choices import ack, choices

    root, base = project
    package = shutil.copytree(ROOT / "plugins" / provider, tmp_path / provider)
    put_json(root / ".devtools/workflow-routing.json", dict(
        version=1, workflow="milestone", delivery={"codex": "plugin", "claude": "plugin"},
        providers={"codex": provider, "claude": provider}))
    put_json(root / ".devtools/feature-choices.json", dict(
        version=1, choices=choices("milestone", "codex"), acknowledgements=[ack(package, "milestone")]))
    cmd = [sys.executable, "-I", "-B", package / "skills/commit-checks/scripts/reach_upgrade.py",
           "inspect", "--project", root, "--workflow", "milestone", "--target", base, "--json"]
    before = feature_snapshot(tmp_path)
    one = subprocess.run([*cmd, "--codex-root", package], cwd=root, capture_output=True, text=True)
    assert one.returncode == 0 and not one.stderr
    current = json.loads(one.stdout)["clients"]
    assert list(current) == ["codex"] and current["codex"]["acknowledged"]
    both = subprocess.run([*cmd, "--codex-root", package, "--claude-root", package],
                          cwd=root, capture_output=True, text=True)
    assert both.returncode == 1 and not both.stderr
    report = json.loads(both.stdout)
    assert not report["ok"] and report["clients"]["codex"] == current["codex"]
    pending = report["clients"]["claude"]
    assert not pending["eligible"] and {r["state"] for r in pending["features"]} == {"missing"}
    bad = subprocess.run([*cmd, "--claude-root", root / "absent"], cwd=root, capture_output=True, text=True)
    assert bad.returncode == 2 and not bad.stdout
    assert bad.stderr == "upgrade refused: invalid feature input or unsafe path\n"
    assert feature_snapshot(tmp_path) == before
