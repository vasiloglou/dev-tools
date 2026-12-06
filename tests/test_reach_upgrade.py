"""Exercise the shipped project upgrade inspector in real Git projects."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT/"plugins/dvt-milestone"
UNIT = ".devtools/commit-checks"
POLICY = ".devtools/reachability.json"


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
    for name in ("dvt-phase", "dvt-milestone"):
        plugin = tmp_path/name
        shutil.copytree(ROOT/"plugins"/name, plugin)
        reports.append(inspect(repo, base, plugin))
    assert reports[0] == reports[1]
    result = reports[0]
    assert result["state"] == "missing" and result["declined"] == ["skills/coders"]
    row, = result["candidates"]
    assert row["selectable"] and row["source_dirs"] == ["src"] and row["path"] == "src/demo/cli.py"
    assert (git(repo, "write-tree"), git(repo, "show-ref"), git(repo, "status", "--porcelain")) == before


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
    put(repo, ".claude/"+tool, (ROOT/"plugins/dvt-phase"/tool).read_bytes())
    save(repo)
    for name in ("dvt-phase", "dvt-milestone"):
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
    manifest = (PLUGIN/".claude-plugin/plugin.json").read_text()
    prior = manifest.replace(json.loads(manifest)["version"], "0.1.46")
    put(repo, UNIT+"/plugin/.claude-plugin/plugin.json", prior)
    put(repo, ".github/workflows/lint.yml", "steps:\n  - run: semver --range '>=1.0' 1.2.3\n")
    head = save(repo)
    shadow = tmp_path/"shadow"
    git(repo, "clone", "-q", str(repo), str(shadow))
    names = adopter.prepare(repo, shadow, base, head, ["demo"])
    assert ".github/workflows/lint.yml" not in names
    assert POLICY in adopter.publish(repo, shadow, names, head)

