"""Offline installed behavior. Mutation and release tests never run inside the gate."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

import pytest

from test_release_plugins import (
    CELLS, COPIED, MIGRATION, ROOT, RUNNER, SIDES, break_route, drop_export, git, output_state,
    paired_addition, rebuild,
)


def gate(root):
    # No checkout imports, site packages or asserts. Deliberately poison fallback roots.
    env = dict(os.environ, CLAUDE_PLUGIN_ROOT=str(ROOT / "plugins/dvtp"), PYTHONPATH=str(ROOT),
               CODEX_HOME=str(ROOT), PYTEST_ADDOPTS="--collect-only")
    return subprocess.run([sys.executable, "-I", "-S", "-B", "-O", RUNNER], cwd=root,
                          capture_output=True, text=True, env=env, timeout=120)


def check_summary(done):
    assert done.returncode == 0, done.stderr
    assert re.fullmatch(r"plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, "
                        r"0 skipped, sha256=[0-9a-f]{64}\n", done.stdout), done.stdout


@pytest.fixture
def repo(tmp_path):
    """No historical Git trees are needed to mutate a current render."""
    for name in COPIED:
        shutil.copytree(ROOT / name, tmp_path / name, symlinks=True, ignore=shutil.ignore_patterns("__pycache__"))
    (tmp_path / CELLS).parent.mkdir(parents=True)
    for name in (".gitignore", "CONTRIBUTING.md", CELLS):
        shutil.copy2(ROOT / name, tmp_path / name)
    git(tmp_path, "init", "-q", "--template=", "-b", "main")
    return tmp_path


def test_offline_parity():
    check_summary(gate(ROOT))


def test_independent_cases_cover_the_verified_union():
    cases = json.loads((ROOT / CELLS).read_bytes())
    paths = [path for feature in cases["features"].values() for path in feature["owners"]]
    assert len(paths) == len(set(paths)) == 176
    assert len(cases["solo"]) == 8 and len(cases["dual"]) == 12
    for side in SIDES:
        minimum = git(ROOT, "ls-tree", "-r", "--name-only", f"{MIGRATION}:plugins/{side}").splitlines()
        assert len(minimum) == 168 and set(minimum) <= set(paths)
        assert hashlib.sha256(("\n".join(sorted(minimum)) + "\n").encode()).hexdigest() == (
            "eac4298083f6bed4d396845b2f245ea91570bafd5b9e210f20cab00456812c16")
        assert set(paths) == {p.relative_to(ROOT / "plugins" / side).as_posix()
                              for p in (ROOT / "plugins" / side).rglob("*")
                              if p.is_file() and not {"__pycache__", ".DS_Store"}.intersection(p.parts)}


@pytest.mark.parametrize("problem", ["solo", "dual", "duplicate", "skip", "missing-control", "merged-group",
                                     "wrong-mode", "substitute",
                                     "missing-file", "new-export", "lower-floor"])
def test_parity_selection_cannot_shrink(repo, problem):
    fixture = repo / CELLS
    cases = json.loads(fixture.read_bytes())
    if problem in ("solo", "dual"):
        cases[problem].pop()
    elif problem == "duplicate":
        cases["solo"][0] = cases["solo"][1]
    elif problem == "skip":
        cases["features"]["attribution"]["skip"] = True
    elif problem == "missing-control":
        del cases["features"]["attribution"]["negative"]
    elif problem == "merged-group":
        cases["features"]["usage"]["owners"].update(cases["features"].pop("attribution")["owners"])
    elif problem == "wrong-mode":
        cases["features"]["attribution"]["mode"] = "milestone"
    elif problem == "substitute":
        cases["features"]["attribution"]["owners"]["skills/coders/scripts/coders_tool.py"] = "@usage_capture"
    elif problem == "lower-floor":
        lost = "skills/components/references/reader-brief.md"
        del cases["features"]["components"]["owners"][lost]
        drop_export(repo, lost, amend_inventory=True)
        rebuild(repo)
    elif problem == "new-export":
        paired_addition(repo)
    fixture.write_text(json.dumps(cases))
    if problem == "missing-file":
        fixture.unlink()
    before = output_state(repo)
    done = gate(repo)
    assert done.returncode == 1 and not done.stdout
    assert "coverage" in done.stderr and output_state(repo) == before, done.stderr


@pytest.mark.parametrize("original, replacement, reason", [
    ("plugin = install(root, provider)", 'plugin = install(root, "dvtp")', "wrong installation"),
    ("pair = getattr(probes, probe)(path)", 'pair = ["skipped", "skipped"]', "incomplete result"),
])
def test_parity_selection_cannot_substitute_results(repo, original, replacement, reason):
    runner = repo / RUNNER
    text = runner.read_text()
    assert text.count(original) == 1
    runner.write_text(text.replace(original, replacement))
    done = gate(repo)
    assert done.returncode == 1 and reason in done.stderr and not done.stdout, done.stderr


@pytest.mark.parametrize("path,old,new,reason", [
    ("skills/coders/scripts/coders_tool.py", None, "", "coders_tool.py"),
    ("skills/coders/scripts/coders_tool.py", None, "raise SystemExit(0)\n", "coders_tool.py"),
    ("skills/coders/scripts/coders_tool.py", "return \"Coded-By: \" + value", "return 'skipped'", "coders_tool.py"),
    ("skills/phase/process-phase/scripts/codex_gate.py", "return violations", "return []", "codex_gate.py"),
    ("skills/phase/process-phase/scripts/milestone_execution.py", "len(tracks) <= limits",
     "0 <= limits", "milestone_execution.py"),
    ("skills/components/scripts/ontology_snapshot.py", "raise ValueError(\"a source scope prefix",
     "return {}  # a source scope prefix", "ontology_snapshot.py"),
    ("skills/phase/pytest/phase_selection.py", "items[:] = keep", "items[:] = items", "phase_selection.py"),
    ("skills/disk-cleanup/scripts/disk_cleanup.py", '        plan_error(f"{path}: not a version',
     '        Path(path).unlink()\n        plan_error(f"{path}: not a version', "disk_cleanup.py"),
    ("agents/phase-implementer.md", "Do not spawn this retired delegate", "Spawn this delegate", "phase-implementer"),
    ("skills/phase/process-phase/templates/TESTS.md", "## Traceability", "## Example", "TESTS.md"),
])
def test_parity_equal_but_incomplete(repo, path, old, new, reason):
    source = repo / path
    if old is None:
        source.write_text(new)
    else:
        text = source.read_text()
        assert old in text
        source.write_text(text.replace(old, new))
    rebuild(repo)
    before = output_state(repo)
    done = gate(repo)
    assert done.returncode == 1 and reason in done.stderr and not done.stdout, done.stderr
    assert output_state(repo) == before


def test_parity_one_sided(repo):
    path = repo / "plugins/dvtm/skills/coders/scripts/coders_tool.py"
    path.write_text(path.read_text() + "\n# unpaired change\n")
    done = gate(repo)
    assert done.returncode == 1 and "shared payload differs" in done.stderr, done.stderr


def test_parity_single_route(repo):
    break_route(repo)
    done = gate(repo)
    assert done.returncode == 1 and "dvtm/phase/codex" in done.stderr, done.stderr
    assert "single route disabled" in done.stderr


@pytest.mark.parametrize("effect", ["output", "mode"])
def test_parity_divergent_effects(repo, effect):
    path = repo / "skills/workflow-routing/scripts/setup.py"
    text = path.read_text()
    if effect == "output":
        point = '    return installed, directory, inside(root, POLICY), provider'
        change = '    if provider == "dvtm" and diagnostics is None: print("divergent behavior")\n'
    else:
        point = '        if name == receipt and content == transition:'
        change = ('        if name == "CLAUDE.md" and "dvtm" in config["providers"].values():\n'
                  '            paths[name].chmod(0o400)\n')
    assert point in text
    path.write_text(text.replace(point, change + point))
    rebuild(repo)
    done = gate(repo)
    assert done.returncode == 1 and "divergent solo results" in done.stderr, done.stderr


def test_parity_refusal_cannot_write(repo):
    path = repo / "skills/workflow-routing/scripts/setup.py"
    text = path.read_text()
    point = '        raise Conflict(f"{client}: multiple enabled providers'
    assert point in text
    path.write_text(text.replace(point, '        (root / "stray").touch()\n' + point))
    rebuild(repo)
    done = gate(repo)
    assert done.returncode == 1 and "changed" in done.stderr and "unbound" in done.stderr, done.stderr
