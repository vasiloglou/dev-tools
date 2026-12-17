"""Offline checks of dev-tools' private reporting and public snapshot."""
import json
import os
from pathlib import Path
import runpy
import sqlite3
import subprocess
import sys

import pytest

from test_tools import (LockedUnit, ProgressProject, commit, execution_search, execution_tracks,
                        git_in, offline_wave, wave_command)
from test_trial_comparison import digest, encoded

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "devtools/comparison_dashboard.py"
SNAPSHOT = Path(".planning/coder-results.json")
PRIMARY = "codex/gpt-6.2-astra"
GLM = "qwen/glm-5.4"
KIMI = "kimi/default"


def score(coder, ok=True):
    return dict(coder=coder, outcome="accepted" if ok else "test-failed",
                test_exit=0 if ok else 1, attempts=1, seconds=123456,
                findings={"private-person": 1}, account="secret-profile")


def pair(trial=GLM, passed=True, primary=PRIMARY):
    return dict(eligible=True, reason=None, primary=score(primary), trial=score(trial, passed))


def test_nonoverlapping_batches(tmp_path):
    tool = runpy.run_path(str(SCRIPT))
    public = tmp_path / "results.json"
    public.write_text("[]\n")
    with sqlite3.connect(":memory:") as db:
        visible = set()

        def observe(job, *pairs, packet=None):
            blob = packet or f"packet-{job}"
            visible.add(blob)
            tool["update"](db, public, visible, blob, f"private-job-{job}", pairs)
            return json.loads(public.read_bytes())

        for i in range(9):
            assert observe(i, pair(passed=i < 7), pair(KIMI)) == []
        assert observe(8, pair(passed=False), pair(KIMI)) == []
        assert observe(9, {"eligible": False, "reason": "incomplete"}) == []
        assert observe(10, pair("qwen/private-model"), pair(primary="private/coder")) == []
        assert observe(11, pair(primary="claude/claude-fable-5-2")) == []
        assert public.read_bytes() == b"[]\n"
        first = observe(9, pair(passed=False))
        assert first == [["Codex · GPT-6.2 Astra", "GLM 5.4", 4, 3]]
        assert observe(12, pair()) == first
        both = observe(12, pair(KIMI))
        assert both == first + [["Codex · GPT-6.2 Astra", "Kimi", 4, 4]]
        for i in range(13, 21):
            assert observe(i, pair(passed=False)) == both
        second = [[*first[0][:2], 4, 0], both[1]]
        assert observe(21, pair(passed=False)) == second
        assert observe(21, pair(passed=False)) == second
        with pytest.raises(ValueError):
            observe(21, pair(passed=True))
        with pytest.raises(ValueError):
            observe(21, pair(passed=False), packet="replacement")
        assert json.loads(public.read_bytes()) == second
        with sqlite3.connect(":memory:") as fresh, pytest.raises(ValueError):
            tool["update"](fresh, public, visible, "packet-22", "private-job-22", [pair()])
        assert json.loads(public.read_bytes()) == second


def test_reachability_and_refusals(tmp_path):
    tool = runpy.run_path(str(SCRIPT))
    public = tmp_path / "results.json"
    public.write_text("[]\n")
    blobs = {str(i) for i in range(10)}
    with sqlite3.connect(":memory:") as db:
        for i in range(10):
            tool["update"](db, public, blobs - {"0"}, str(i), str(i), [pair()])
        assert public.read_bytes() == b"[]\n"
        for bad in [dict(pair(), eligible=1), dict(pair(), trial=dict(score(GLM), test_exit=1)),
                    dict(pair(), primary=dict(score(PRIMARY), attempts=2))]:
            with pytest.raises(ValueError):
                tool["update"](db, public, blobs, "new", "new", [bad])
        assert public.read_bytes() == b"[]\n"
        tool["update"](db, public, blobs, "9", "9", [pair()])
        expected = public.read_bytes()
        assert json.loads(expected) == [["Codex · GPT-6.2 Astra", "GLM 5.4", 4, 4]]
        public.write_text("[]\n")
        tool["update"](db, public, blobs - {"0"}, "9", "9", [pair()])
        assert public.read_bytes() == b"[]\n"
        tool["update"](db, public, blobs, "9", "9", [pair()])
        assert public.read_bytes() == expected
        db.execute("UPDATE scores SET model='secret-profile'")
        db.commit()
        public.write_text("[]\n")
        with pytest.raises(ValueError):
            tool["update"](db, public, blobs, "next", "next", [pair()])
        assert public.read_bytes() == b"[]\n"
        for broken in ('[["private-job", "Kimi", 0, 4]]', '[["Codex · GPT-6.2 Astra","Kimi",0,5]]'):
            public.write_text(broken)
            with pytest.raises(ValueError):
                tool["update"](db, public, blobs, "9", "9", [pair()])
            assert public.read_text() == broken


def test_public_contract():
    tool = runpy.run_path(str(SCRIPT))
    page = (ROOT / "docs/coder-dashboard.html").read_text()
    assert "https://raw.githubusercontent.com/vasiloglou/dev-tools/main/" + str(SNAPSHOT) in page
    for key, name in [("PRIMARIES", "primary"), ("TRIALS", "trial")]:
        labels = json.loads(page.split(f"const {name} = ", 1)[1].split(";", 1)[0])
        assert labels == list(tool[key].values())
    assert "innerHTML" not in page
    tool["_snapshot"](ROOT / SNAPSHOT)
    policy = (ROOT / ".devtools/project.md").read_text()
    assert "devtools/comparison_dashboard.py" in policy and "--unassisted" in policy
    assert "--assisted" in policy


def test_real_wave_and_consent(tmp_path):
    """The installed report validates a real packet, lock, private reservation and observations."""
    p = ProgressProject(tmp_path, "dvtm", "milestone")
    contract = execution_tracks(p, ["reader", "trial"], trials=True)
    for t, coder in zip(contract["waves"][0], [PRIMARY, GLM]):
        t["coder"] = coder
    (p.root / ".devtools/coders.toml").write_bytes((ROOT / ".devtools/coders.toml").read_bytes())
    p.local.write_text(f'[trials]\ncoders=["{GLM}"]\nprimaries=["codex"]\nmax_runs_per_phase=1\n')
    public = p.root / SNAPSHOT
    public.parent.mkdir(exist_ok=True)
    public.write_text("[]\n")
    execution_search(p, contract)
    unit = LockedUnit(p, execution=contract, indexed=True)
    p.notes = unit.notes
    unit.initial()
    wave_command(p, "start", 1)
    commit(p.root)
    tracks = offline_wave(p, 1, texts={"reader": "answer = 42\n", "trial": "n = 40\nanswer = n + 2\n"})
    audit = wave_command(p, "audit", 1, *tracks)
    packet = audit["packet"]
    path = p.root / audit["folder"] / "packet.json"
    path.parent.mkdir(parents=True)
    path.write_bytes(encoded(packet))
    commit(p.root)
    saved = json.loads((p.notes / "phase-1-wave-1-start.json").read_bytes())
    observations = {}
    for key, candidate in packet["tracks"].items():
        tree = tmp_path / "workers 1" / key
        results = []
        for node in (unit.node, unit.guard):
            file, test = node.split("::")
            code = "import runpy; runpy.run_path(" + repr(file) + ")[" + repr(test) + "]()"
            subprocess.run([sys.executable, "-B", "-c", code], cwd=tree, env=p.env, check=True)
            results.append(dict(path=node, exit=0))
        observations[key] = dict(assignment_sha256=saved["assignments"][key]["sha256"], candidate=candidate,
                                 workspace_sha256=digest(os.fsencode(tree.resolve())), tests=results,
                                 seconds=None, usage=[], review=None)
    note = p.root / ".git/coders-comparisons" / (packet["packet_sha256"] + ".json")
    note.parent.mkdir()
    note.write_bytes(encoded(observations))
    private = p.root / ".git/coder-dashboard.sqlite3"

    def invoke(mode="--unassisted", error=False):
        result = subprocess.run([sys.executable, "-I", "-B", SCRIPT, "--plugin", p.plugin,
                                 "--wave", path.relative_to(p.root), mode],
                                cwd=p.root, env=p.env, text=True, capture_output=True, timeout=30)
        assert result.returncode == (2 if error else 0), result.stderr
        assert public.read_bytes() == b"[]\n"
        assert not any(s in result.stdout + result.stderr for s in ("reader", "packet.json", str(p.root)))
        assert not (tmp_path / "unauthorized").exists()

    invoke()
    git_in(p.root, "config", "--local", "devtools.comparisonDashboard", "true")
    invoke("--assisted")
    assert not private.exists()
    invoke()
    invoke()
    assert private.stat().st_mode & 0o777 == 0o600
    with sqlite3.connect(private) as db:
        assert db.execute("SELECT COUNT(*) FROM scores").fetchone() == (1,)
    observations["trial"]["tests"] = []
    note.write_bytes(encoded(observations))
    invoke(error=True)
    assert not git_in(p.root, "status", "--porcelain")
