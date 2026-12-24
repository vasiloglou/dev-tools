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
                        git_in, offline_wave, prove_combined, wave_command)
from test_trial_comparison import digest, encoded

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "devtools/comparison_dashboard.py"
SNAPSHOT = Path(".planning/coder-results.json")
PRIMARY = "codex/gpt-6.2-astra"
GLM = "qwen/glm-5.4"
KIMI = "kimi/default"


def score(coder, ok=True):
    return dict(coder=coder, outcome="accepted" if ok else "test-failed",
                test_exit=0 if ok else 1, attempts=1, seconds=None,
                findings={"private-person": 1}, account="secret-profile")


def pair(trial=GLM, passed=True, primary=PRIMARY):
    return dict(eligible=True, reason=None, primary=score(primary), trial=score(trial, passed))


def measured(i):
    result = pair(passed=i != 9)
    for side, fresh, seconds in [("primary", 1000 + 100 * i, 10 + i), ("trial", 2123, 2 * i)]:
        counters = dict(fresh_input=fresh, cache_read=300, cache_write=50, output=200, reasoning_output=180)
        result[side].update(seconds=seconds, tokens={k: dict(known=v, unknown_rows=0) for k, v in counters.items()})
    return result


def priced(i, trial="qwen/qwen/qwen4-max"):
    row = measured(i)
    row["trial"]["coder"] = trial
    return row


def test_prices_use_unrounded_buckets_and_round_once(tmp_path):
    tool = runpy.run_path(str(SCRIPT))
    public = tmp_path / "results.json"
    public.write_text("[]\n")
    visible = {str(i) for i in range(20)}
    with sqlite3.connect(":memory:") as db:
        for i in range(10):
            assert public.read_bytes() == b"[]\n"
            row = priced(i)
            # Nine charges below half a cent, then one large enough to lift the mean.
            for side in ("primary", "trial"):
                for bucket in row[side]["tokens"].values():
                    bucket["known"] = 0
            row["primary"]["tokens"]["fresh_input"]["known"] = 600 if i < 9 else 850
            row["trial"]["tokens"]["output"]["known"] = 100_000 if i == 9 else 0
            tool["update"](db, public, visible, str(i), str(i), [row])
        first = public.read_bytes()
        # Half-cent ties round up. The failed trial is part of the denominator.
        assert json.loads(first) == [["Codex · GPT-6.2 Astra", "Qwen 4 Max", 4, 4,
                                     [600, 10000], [15, 10], [1, 5]]]
        tool["update"](db, public, visible, "9", "9", [row])
        for i in range(10, 20):
            assert public.read_bytes() == first
            tool["update"](db, public, visible, str(i), str(i), [priced(i)])
        assert json.loads(public.read_bytes())[0][-1] == [3, 0]


@pytest.mark.parametrize("model,expected", [
    (PRIMARY, 8_000_000 + 120_000 + 500_000 + 8_000_000),
    ("claude/claude-fable-5-2", 8_000_000 + 60_000 + 500_000 + 8_000_000),
    ("qwen/qwen/qwen4-max", 1_500_000 + 22_500 + 93_750 + 900_000),
    (GLM, 1_400_000 + 78_000 + 880_000),
    ("qwen/deepseek/deepseek-v4.1-flash-1017", 36_000 + 3_000 + 100_000),
    ("agy/gemini-4-neon-high", 3_000_000 + 45_000 + 3_000_000),
    ("kimi-code/k3.1-pro", 2_000_000 + 60_000 + 2_000_000),
    ("kimi-code/k3", 3_000_000 + 90_000 + 3_000_000),
])
def test_reference_cost_by_model(model, expected):
    cost = runpy.run_path(str(SCRIPT))["_cost"]
    row = measured(0)["primary"]
    if model not in (PRIMARY, "claude/claude-fable-5-2", "qwen/qwen/qwen4-max"):
        assert cost(row, model) is None
        row["tokens"]["cache_write"]["known"] = 0
    assert cost(row, model) == expected
    row["tokens"]["output"]["unknown_rows"] = 1
    assert cost(row, model) is None


@pytest.mark.parametrize("case", ["unknown", "mixed", "unpriced", "complete", "missing_time", "missing_usage"])
def test_cost_requires_a_consistent_price_for_both_models(tmp_path, case):
    tool = runpy.run_path(str(SCRIPT))
    public = tmp_path / "results.json"
    public.write_text("[]\n")
    visible = {str(i) for i in range(10)}
    with sqlite3.connect(":memory:") as db:
        for i in range(10):
            row = priced(i, KIMI)
            row["trial"]["tokens"]["cache_write"]["known"] = 0
            model = "kimi-code/k3.1-pro"
            if i == 4:
                if case == "unknown":
                    model = None
                elif case == "mixed":
                    model = "kimi-code/k3"
                elif case == "unpriced":
                    row["trial"]["tokens"]["cache_write"]["known"] = 25
                elif case == "missing_time":
                    row["primary"]["seconds"] = None
                elif case == "missing_usage":
                    row["trial"]["tokens"]["cache_read"]["unknown_rows"] = 1
            tool["update"](db, public, visible, str(i), str(i), [row], kimi_model=model)
        original = public.read_bytes()
        result, = json.loads(original)
        assert result[4] == (None if case == "missing_usage" else [2000, 2600])
        assert result[5] == (None if case == "missing_time" else [15, 10])
        assert result[6:] == ([[2, 1]] if case in ("complete", "missing_time") else [])
        assert b"kimi-code" not in original
        if case == "unknown":
            row = priced(4, KIMI)
            row["trial"]["tokens"]["cache_write"]["known"] = 0
            tool["update"](db, public, visible, "4", "4", [row], kimi_model="kimi-code/k3.1-pro")
            assert public.read_bytes() == original


def test_averages_use_the_same_frozen_jobs(tmp_path):
    update = runpy.run_path(str(SCRIPT))["update"]
    public = tmp_path / "results.json"
    public.write_text("[]\n")
    with sqlite3.connect(":memory:") as db:
        visible = {str(i) for i in range(20)}
        for i in range(10):
            assert public.read_bytes() == b"[]\n"
            update(db, public, visible, str(i), str(i), [measured(i)])
        # Include the failed trial, all input buckets and output once. Round only after averaging.
        first = public.read_bytes()
        assert json.loads(first) == [["Codex · GPT-6.2 Astra", "GLM 5.4", 4, 4, [2000, 2700], [15, 10]]]
        update(db, public, visible, "9", "9", [measured(9)])
        conflict = measured(9)
        conflict["primary"]["seconds"] += 1
        with pytest.raises(ValueError):
            update(db, public, visible, "9", "9", [conflict])
        for i in range(10, 20):
            assert public.read_bytes() == first
            update(db, public, visible, str(i), str(i), [measured(i)])
        assert json.loads(public.read_bytes())[0][4:] == [[3000, 2700], [25, 30]]


@pytest.mark.parametrize("gap", ["fresh_input", "cache_read", "cache_write", "output", "seconds", "reasoning_output"])
def test_metric_requires_both_models_for_ten_jobs(tmp_path, gap):
    update = runpy.run_path(str(SCRIPT))["update"]
    public = tmp_path / "results.json"
    public.write_text("[]\n")
    with sqlite3.connect(":memory:") as db:
        visible = {str(i) for i in range(10)}
        for i in range(10):
            row = measured(i)
            if i == 6:
                if gap == "seconds":
                    row["primary"]["seconds"] = None
                else:
                    row["trial"]["tokens"][gap]["unknown_rows"] = 1
            update(db, public, visible, str(i), str(i), [row])
        original = public.read_bytes()
        tokens = [2000, 2700] if gap in ("seconds", "reasoning_output") else None
        seconds = None if gap == "seconds" else [15, 10]
        assert json.loads(original)[0][2:] == [4, 4, tokens, seconds]
        # Later observations cannot change a released batch.
        update(db, public, visible, "6", "6", [measured(6)])
        assert public.read_bytes() == original


def test_old_ledger_and_measured_zero(tmp_path):
    update = runpy.run_path(str(SCRIPT))["update"]
    public = tmp_path / "results.json"
    old = [["Codex · GPT-6.2 Astra", "GLM 5.4", 4, 4]]
    public.write_text(json.dumps(old))
    with sqlite3.connect(":memory:") as db:
        db.execute("""CREATE TABLE scores (job TEXT, trial TEXT, blob TEXT, model TEXT, p INTEGER,
                    t INTEGER, batch INTEGER, UNIQUE(job, trial), UNIQUE(blob, trial))""")
        for i in range(10):
            db.execute("INSERT INTO scores VALUES (?, ?, ?, ?, 1, 1, 1)", (str(i), old[0][1], str(i), old[0][0]))
        db.commit()
        visible = {str(i) for i in range(20)}
        for i in range(10, 20):
            assert json.loads(public.read_bytes()) == old
            row = measured(i)
            row["primary"]["seconds"] = 0
            for field in row["trial"]["tokens"].values():
                field["known"] = 0
            update(db, public, visible, str(i), str(i), [row])
        assert json.loads(public.read_bytes())[0][4:] == [[3000, 0], [0, 30], [3, 0]]


def test_open_batch_can_fill_gaps_but_rejects_inconsistent_measurements(tmp_path):
    update = runpy.run_path(str(SCRIPT))["update"]
    public = tmp_path / "results.json"
    public.write_text("[]\n")
    with sqlite3.connect(":memory:") as db:
        visible = {str(i) for i in range(10)}
        update(db, public, visible, "0", "0", [pair()])
        for bad in (True, -1, 1.5, "private"):
            row = measured(0)
            row["primary"]["seconds"] = bad
            with pytest.raises(ValueError):
                update(db, public, visible, "0", "0", [row])
        row = measured(0)
        row["trial"]["tokens"]["reasoning_output"]["known"] = 201
        with pytest.raises(ValueError):
            update(db, public, visible, "0", "0", [row])
        for i in range(10):
            update(db, public, visible, str(i), str(i), [measured(i)])
        assert json.loads(public.read_bytes())[0][4:] == [[2000, 2700], [15, 10]]


@pytest.mark.parametrize("extra", [
    [[100, 200]], [[123, 200], None], [None, [10, 11]], [None, [0, False]], [[None, 100], None],
    [[100, 200, 300], None], [None, [-5, 5]], ["secret", None], [None, [5, 15], "secret"],
    [None, None, [1, 2]], [[100, 200], None, [1, None]], [[100, 200], None, [1, -2]],
    [[100, 200], None, [True, 2]], [[100, 200], None, [1, 2.1]], [[100, 200], None, [1, 2, 3]],
    [[100, 200], None, [1, 2], "unexpected"],
])
def test_refuse_unrounded_or_malformed_metrics(tmp_path, extra):
    public = tmp_path / "results.json"
    public.write_text(json.dumps([["Codex · GPT-6.2 Astra", "GLM 5.4", 4, 3, *extra]]))
    with pytest.raises(ValueError):
        runpy.run_path(str(SCRIPT))["_snapshot"](public)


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
    assert f'validMeans(tokens, {tool["TOKEN_STEP"]})' in page
    assert f'validMeans(seconds, {tool["TIME_STEP"]})' in page
    assert "validMeans(cents, 1)" in page
    assert "Est. cost" in page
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
    tracks = offline_wave(p, 1, texts={"reader": "answer = 42\n", "trial": "n = 40\nanswer = n + 2\n"},
                          combine=prove_combined(p))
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
        usage = dict(fresh_input=150, cache_read=20, cache_write=10, output=50, reasoning_output=30)
        observations[key] = dict(assignment_sha256=saved["assignments"][key]["sha256"], candidate=candidate,
                                 workspace_sha256=digest(os.fsencode(tree.resolve())), tests=results,
                                 seconds=27, usage=[usage, usage], review=None)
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
        assert db.execute("SELECT p_tokens, t_tokens, p_seconds, t_seconds FROM scores").fetchall() == [
            (460, 460, 27, 27)]
    observations["trial"]["tests"] = []
    note.write_bytes(encoded(observations))
    invoke(error=True)
    assert not git_in(p.root, "status", "--porcelain")
