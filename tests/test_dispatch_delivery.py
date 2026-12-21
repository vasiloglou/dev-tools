"""G5 installed worker, delivery receipts and offline refusal mutation."""
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

import pytest

from test_commit_install import feature_snapshot
from test_plugin_parity import repo, run_installed_probe
from test_process_roadmap import NAME, ROOT, story
from test_process_roadmap_dispatch import CLOSE, Host, checked_result, replay, seed


@pytest.mark.parametrize("side", ["dvtp", "dvtm"])
def test_isolated_dispatch(story, tmp_path, side, monkeypatch, capsysbinary):
    install = tmp_path / "solo" / side
    shutil.copytree(ROOT / "plugins" / side, install, ignore=shutil.ignore_patterns("__pycache__"))
    monkeypatch.delenv("CLAUDE_PLUGIN_ROOT", raising=False)
    monkeypatch.delenv("PYTHONPATH", raising=False)
    scripts = install / "skills/process-roadmap/scripts"
    entry = scripts / "roadmap.py"
    s = seed(story(), provider=side)
    h = Host(s, (3,), 1, entry=entry, provider=side)
    slug = s.slugs[3]
    argv = [NAME, "run", "--workers", "1", "--select", slug, "--harness", "codex"]
    before = feature_snapshot(s.root.parent)
    cli = subprocess.run([install / "bin/dvt-python", "-B", "-I", entry, *argv], cwd=s.root,
                         env=dict(os.environ, DVT_PYTHON=sys.executable), capture_output=True, timeout=30)
    assert cli.returncode == 2 and not cli.stdout and b"supervisor" in cli.stderr.lower()
    assert feature_snapshot(s.root.parent) == before
    # Go through the same installed main with the trusted host. Child uses
    # this installation's worker and controller, under an isolated Python.
    def installed_main():
        status = runpy.run_path(str(entry))["main"](argv, supervisor=h)
        return status, ""
    h.invoke = installed_main
    with h.running() as run:
        checked_result(run, h)
    out, err = capsysbinary.readouterr()
    assert not err and slug.encode() in out
    assert replay(h, slug)["last"] == CLOSE
    assert [r["status"] for r in h.usage(slug)] == ["qualified", "completed", "completed"]
    assert len(h.seen("launch", slug)) == 1 and not h.account.active


@pytest.mark.parametrize("client,folder", [("codex", ".agents/skills"), ("claude", ".claude/skills")])
def test_synced_dispatch(story, client, folder):
    from test_sync import apply, sync
    s = story()
    root = s.writer
    units = {"milestone/process-roadmap": "process-roadmap", "milestone/process-phase": "process-phase",
             "workflow-routing": "workflow-routing", "coders": "coders"}
    # Take the native wave reader and progress lock from the matching release.
    # A scripts-only mapping preserves the milestone workflow's saved identity.
    spec = (f'[[sync]]\nsource = "plugins/dvtm/skills/process-roadmap-phase/scripts"\n'
            f'dest = "{folder}/process-roadmap-phase/scripts"\n')
    for source, name in units.items():
        spec += f'[[sync]]\nsource = "skills/{source}"\ndest = "{folder}/{name}"\n'
        if name == "process-phase":
            spec += f'values = {{ planning_dir = "{s.planning}" }}\n'
    (root / ".devtools.toml").write_text(spec)
    (root / ".devtools/workflow-routing.json").write_text(json.dumps(dict(version=1, workflow="milestone",
        delivery={client: "sync", ("claude" if client == "codex" else "codex"): "disabled"})))
    assert apply(sync.SOURCE_ROOT, root) == 0
    # Every worker inherits the same synced installation and saved route.
    seed(s, provider=None)
    root = s.root
    files = json.loads((root / ".devtools-receipt.json").read_bytes())["files"]
    skill = f"{folder}/process-roadmap"
    for path in ("references/dispatch.md", "scripts/dispatch.py", "scripts/worker.py"):
        assert files[f"{skill}/{path}"]["origin"] == f"skills/milestone/process-roadmap/{path}"
        assert (root / skill / path).is_file()
    entry = root / skill / "scripts/roadmap.py"
    before = feature_snapshot(root)
    cli = subprocess.run([root / ".devtools/bin/dvt-python", "-B", "-I", entry, NAME, "run", "--workers", "1",
                          "--harness", client], cwd=root, capture_output=True, timeout=30,
                         env=dict(os.environ, DVT_PYTHON=sys.executable))
    assert cli.returncode == 2 and not cli.stdout and b"supervisor" in cli.stderr.lower()
    assert feature_snapshot(root) == before
    if client == "codex":
        h = Host(s, (3,), 1, entry=entry)
        with h.running() as run:
            checked_result(run, h)
        assert replay(h, s.slugs[3])["last"] == CLOSE


@pytest.mark.parametrize("provider", ["dvtp", "dvtm"])
def test_roadmap_dispatch_probe_rejects_missing_refusal(repo, provider):
    path = "skills/process-roadmap/scripts/roadmap.py"
    expected = [["draft-wait", "verified-worker-close", "phase-preview"],
                ["unknown-output", "missing-supervisor", "missing-prerequisite"]]
    result = run_installed_probe(repo, provider, path, "roadmap", expected)
    assert result.returncode == 0, result.stderr
    # Only alter the standalone run boundary. Preview, dispatch imports and
    # every authenticated worker still behave identically to the control.
    script = repo / "plugins" / provider / path
    entry = 'if __name__ == "__main__":'
    original = script.read_text()
    assert original.count(entry) == 1
    script.write_text(original.replace(entry, entry + '\n    if sys.argv[2:3] == ["run"]:\n        sys.exit(0)'))
    broken = run_installed_probe(repo, provider, path, "roadmap", expected)
    assert broken.returncode != 0 and "expected exit 2" in broken.stderr, broken.stderr


@pytest.mark.parametrize("client,folder", [("codex", ".agents/skills"), ("claude", ".claude/skills")])
def test_synced_phase_preview(tmp_path, client, folder):
    from test_process_roadmap import phase_block
    from test_sync import apply, commit, git, sync, write

    root = tmp_path / "phase project"
    root.mkdir()
    git(root, "init", "--template=", "-qb", "main")
    route = dict(version=1, workflow="phase",
                 delivery={name: "sync" if name == client else "disabled" for name in ("claude", "codex")})
    write(root / ".devtools/workflow-routing.json", json.dumps(route))
    marker = "process-phase/references/routing-planning-root.md"
    (root / ".devtools.toml").write_text(f'''
[[sync]]
source = "skills/milestone/process-roadmap"
dest = "{folder}/process-roadmap"
[[sync]]
source = "skills/workflow-routing"
dest = "{folder}/workflow-routing"
[[sync]]
source = "skills/phase/process-phase"
dest = "{folder}/process-phase"
[sync.settings."scripts/phase_tool.settings.json"]
planning_dir = ".plans"
process_skill = "{folder}/process-phase"
[[sync]]
source = "skills/milestone/{marker}"
dest = "{folder}/{marker}"
values = {{ planning_dir = ".plans" }}
''')
    assert apply(sync.SOURCE_ROOT, root) == 0
    files = json.loads((root / ".devtools-receipt.json").read_bytes())["files"]
    for path, source in (("process-roadmap/scripts/roadmap.py", "milestone"),
                         ("process-roadmap/phase-preview/model.orm.json", "milestone"),
                         ("process-phase/scripts/phase_tool.py", "phase"), (marker, "milestone")):
        assert files[f"{folder}/{path}"]["origin"] == f"skills/{source}/{path}"
    assert (root / folder / marker).read_text().strip() == ".plans"
    write(root / ".plans/ROADMAP.md", "# Roadmap\n" + phase_block("17.2", "none") + phase_block("17.3", "17.2"))
    write(root / ".plans/STATE.md", '---\ncompleted_phases: ""\ncurrent_phase: 17.2\nphase_status: not_started\n---\n')
    head = commit(root, "Synced phase preview")
    entry = root / folder / "process-roadmap/scripts/roadmap.py"
    expected = (f"phases=17.2,17.3 head={head} live=unavailable free=? authority=unchecked\n"
                "17.2 state=not_started graph=eligible recorded=- verified=- waiting=- scope=? conflict=- "
                "slot=? worker=? holds=scope,capacity next=declare-scope\n"
                "17.3 state=not_started graph=waiting recorded=- verified=- waiting=17.2 scope=? conflict=- "
                "slot=? worker=? holds=dependency,scope,capacity next=wait\n")
    before = feature_snapshot(root)
    for ids, operation, answer in (("17.2,17.3", "preview", (0, "preview " + expected, "")),
                                   ("17.2,17.3", "status", (0, "status " + expected, "")),
                                   ("17.3", "preview", (2, "", "error missing-prerequisite\n"))):
        cli = subprocess.run([root / ".devtools/bin/dvt-python", "-I", "-B", entry, "--phases", ids,
                              operation, "--harness", client], cwd=root, capture_output=True, text=True,
                             env=dict(os.environ, DVT_PYTHON=sys.executable), timeout=30)
        assert (cli.returncode, cli.stdout, cli.stderr) == answer
        assert feature_snapshot(root) == before
