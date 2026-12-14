"""Run only local fixture commands through both sides of the spend check."""
import hashlib
import json
import shlex
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

from test_tools import commit, new_project, pre_mvp_writer, state


SCRIPT = ".claude/skills/process-phase/scripts/phase_tool.py"
MODES = ("start", "resume")
REQUEST = '{"asset":"fixture", "count":1}'


def call(root, *args, env=None):
    result = subprocess.run([sys.executable, SCRIPT, "--format", "json", *args], cwd=root,
                            env=env, capture_output=True, text=True)
    return result.returncode, json.loads(result.stdout), result.stderr


@pytest.fixture
def paid(tmp_path):
    root = new_project(tmp_path)
    assert call(root, "setup")[0] == 0
    with pre_mvp_writer(root / ".claude/skills/process-phase"):
        assert call(root, "init", "--phase", "1")[0] == 0
    pdir = next((root / ".planning/phases").glob("01-*"))
    (pdir / "01-CONTEXT.md").write_text("---\ntrial_home: evidence/local\n---\n")
    (root / ".planning/DECISIONS.md").write_text("| DEC-001 | Local fixture |\n")
    state(root, phase_status="implemented", active_step="verify")
    (root / "fixture.py").write_text(
        "import json, os\nfrom pathlib import Path\n"
        "data=json.loads(os.environ['DVT_REHEARSAL_INPUT'])\n"
        "Path('observed.json').write_text(json.dumps(data))\n")
    (root / "launcher.py").write_text(
        "import os, subprocess, sys\nfrom pathlib import Path\n"
        "mode=sys.argv[1]\n"
        f"p=subprocess.run([sys.executable, {SCRIPT!r}, 'rehearsal', '--check', '--phase','01',"
        f"'--entry','local','--request',{REQUEST!r},'--mode',mode])\n"
        "if p.returncode == 0: print('fixture dispatch',flush=True)\n"
        "sys.exit(p.returncode)\n")
    cfg = {"paths": ["fixture.py", "launcher.py"], "min_assets": 2,
           "rehearsal": [sys.executable, "fixture.py"],
           "modes": {m: [sys.executable, "launcher.py", m] for m in MODES}}
    settings = root / Path(SCRIPT).with_suffix(".settings.json")
    settings.write_text(json.dumps({**json.loads(settings.read_text()), "paid_entry_points": {"local": cfg}}))
    commit(root)
    code, env, _ = call(root, "trial", "--new", "--phase", "01", "--question", "Does the fixture run?",
                        "--asset", "fixture", "--rerun", shlex.join(cfg["rehearsal"]))
    assert code == 0, env
    return root, cfg, settings, env["data"]["id"]


def spend(root, action, *args):
    return call(root, "rehearsal", action, "--phase", "01", "--entry", "local",
                "--request", REQUEST, *args)


def record(root, trial, *modes):
    return spend(root, "--record", "--trial", trial, "--asset", "fixture", "--asset", "second",
                 *[arg for mode in modes for arg in ("--mode", mode)])


def test_launcher_refuses_failed_judgment_without_dispatch(paid, tmp_path, monkeypatch):
    import os

    root, cfg, _, _ = paid
    folder = tmp_path / "failed-judge"
    folder.mkdir()
    judge = folder / "gnd"
    judge.write_text("#!/bin/sh\nexit 2\n")
    judge.chmod(0o755)
    monkeypatch.setenv("PATH", str(folder) + os.pathsep + os.environ["PATH"])
    state_path = root / ".planning/STATE.md"
    before = state_path.read_bytes()
    for command in cfg["modes"].values():
        result = subprocess.run(command, cwd=root, text=True, capture_output=True)
        assert result.returncode == 2 and "TRIAL_JUDGE" in result.stdout + result.stderr
        assert "fixture dispatch" not in result.stdout
        assert state_path.read_bytes() == before


@pytest.mark.skipif(not shutil.which("gnd"), reason="the mandatory spend verdict needs GND")
def test_both_launchers_with_missing_matching_and_changed_receipt(paid):
    root, cfg, settings, trial = paid
    def launch():
        results = [subprocess.run(cmd, cwd=root, text=True, capture_output=True) for cmd in cfg["modes"].values()]
        return [(p.returncode, "fixture dispatch" in p.stdout) for p in results]

    assert launch() == [(1, False)] * 2
    code, env, _ = record(root, trial, *MODES)
    assert code == 0, env
    seen = json.loads((root / "observed.json").read_text())
    assert seen["request"] == json.loads(REQUEST) and set(seen["modes"]) == set(MODES)
    assert launch() == [(0, True)] * 2
    state(root, phase_status="plan_approved", active_step="implement")
    assert spend(root, "--check", "--mode", "start")[0] == 1
    assert spend(root, "--check", "--mode", "start", "--dec", "DEC-001")[0] == 0
    state(root, phase_status="implemented", active_step="verify")
    config = json.loads(settings.read_text())
    config["paid_entry_points"]["local"]["min_assets"] = 3
    settings.write_text(json.dumps(config))
    assert spend(root, "--check", "--mode", "start")[0] == 1
    config["paid_entry_points"]["local"]["min_assets"] = 2
    settings.write_text(json.dumps(config))
    with (root / "fixture.py").open("a") as stream:
        stream.write("# change\n")
    assert launch() == [(1, False)] * 2
    assert record(root, trial, *MODES)[0] == 1
    commit(root)
    assert launch() == [(1, False)] * 2


def test_record_requires_registered_trial_minimum_clean_and_success(paid):
    root, _, _, trial = paid
    assert record(root, "EXP-999-missing", *MODES)[0] != 0
    assert spend(root, "--record", "--mode", "start", "--trial", trial,
                 "--asset", "fixture", "--asset", "fixture")[0] == 1
    (root / "fixture.py").write_text("raise SystemExit(9)\n")
    commit(root)
    assert record(root, trial, "start")[0] == 1
    (root / "fixture.py").write_text("from pathlib import Path\nPath('fixture.py').write_text('# edited during rehearsal\\n')\n")
    commit(root)
    code, envelope, _ = record(root, trial, "start")
    assert code == 1 and envelope["error"]["code"] == "REHEARSAL_CHANGED"
    assert not list((root / ".planning").rglob("rehearsals/receipts/*.json"))


def test_explicit_probes_observe_each_refusal_and_verify_reuses_current_evidence(paid):
    root, cfg, settings, _ = paid
    directory = next((root / ".planning/phases").glob("01-*"))
    launcher = root / "launcher.py"
    initial = launcher.read_text()
    state(root, phase_status="plan_approved", active_step="implement")

    def gate():
        code, env, _ = call(root, "advance", "--to", "implemented")
        return code, " ".join(env["data"].get("problems", ()))

    assert "resume" in gate()[1]
    call(root, "check", "--all")
    assert not (directory / "rehearsals/probes").exists()
    # A refusal for a different reason, or a call supplying the wrong mode, is insufficient.
    for alteration in [
        initial.replace("p=subprocess.run(", "if mode=='resume': sys.exit(1)\np=subprocess.run("),
        initial.replace("'--mode',mode", "'--mode','start'"),
        initial.replace("sys.exit(p.returncode)", "sys.exit(9 if mode=='resume' else p.returncode)"),
    ]:
        launcher.write_text(alteration)
        code, env, stderr = call(root, "check", "--probe", "01")
        assert code == 1 and "resume" in str(env), (env, stderr)
        assert "probe local start" in stderr and "probe local resume" in stderr
    # A probe can observe the call and propagated code, even if this fixture also did local work.
    launcher.write_text(initial.replace("sys.exit(p.returncode)", "Path('local-work').touch()\nsys.exit(p.returncode)"))
    assert call(root, "check", "--probe", "01")[0] == 0
    assert (root / "local-work").exists()
    assert "probe" not in gate()[1]
    config = json.loads(settings.read_text())
    config["paid_entry_points"]["local"]["modes"]["retry"] = [sys.executable, "launcher.py", "retry"]
    settings.write_text(json.dumps(config))
    assert "retry" in gate()[1]
    launcher.write_text(initial)
    assert "start" in gate()[1]


@pytest.mark.skipif(not shutil.which("gnd"), reason="the mandatory spend verdict needs GND")
@pytest.mark.parametrize("nested", [False, True])
def test_only_a_committed_scoped_rehearsal_override_covers_a_missing_receipt(paid, nested):
    root, cfg, _, _ = paid
    if nested:
        monorepo = root.parent / "monorepo"
        root = Path(shutil.copytree(root, monorepo / "sub", ignore=shutil.ignore_patterns(".git")))
        subprocess.run(["git", "init", "-qb", "main"], cwd=monorepo, check=True)
        commit(monorepo)
    phase_dir = next((root / ".planning/phases").glob("01-*"))
    override = phase_dir / "rehearsals/overrides/sample.json"
    override.parent.mkdir(parents=True)
    row = {"version": 1, "phase": "01", "entry": "local", "request": json.loads(REQUEST),
           "mode": "start", "files": cfg["paths"], "reason": "Fixture rerun is unavailable", "decision": "DEC-001"}
    override.write_text(json.dumps(row))
    assert spend(root, "--check", "--mode", "start")[0] == 1
    commit(root)
    code, env, _ = spend(root, "--check", "--mode", "start")
    assert code == 0 and row["reason"] in str(env["data"]), env
    assert spend(root, "--check", "--mode", "resume")[0] == 1
    state(root, phase_status="plan_approved", active_step="implement")
    assert spend(root, "--check", "--mode", "start")[0] == 1
    assert spend(root, "--check", "--mode", "start", "--dec", "DEC-001")[0] == 0


@pytest.mark.skipif(not shutil.which("gnd"), reason="checks the real GND consumer of the fact packet")
def test_rehearsal_facts_round_trip_in_the_rule_checker(paid):
    root, _, _, trial = paid
    code, envelope, _ = record(root, trial, "start")
    assert code == 0, envelope
    packet = root / "launch-facts.json"
    checker = root / ".claude/skills/components/scripts/rules_check.py"
    for mode, expected in [("start", 0), ("resume", 1)]:
        code, envelope, _ = spend(root, "--facts", "--mode", mode)
        assert code == 0, envelope
        data = envelope["data"]
        assert data["facts"]["launch"] == [{"entry": "local", "mode": mode, "step": "verify"}]
        assert data["facts"]["known_decision"] == [{"decision": "DEC-001"}]
        receipt, = data["facts"]["receipt_digest"]
        assert receipt["digest"] == data["facts"]["launch_digest"][0]["digest"]
        assert receipt["receipt"] == data["facts"]["receipt"][0]["receipt"]
        packet.write_text(json.dumps(data))
        verdict = subprocess.run([sys.executable, checker, "check", "--trials", packet, "--format", "json"],
                                 cwd=root, capture_output=True, text=True)
        assert verdict.returncode == expected, verdict.stdout + verdict.stderr
        assert spend(root, "--check", "--mode", mode)[0] == expected


def test_changed_subtree_and_symlink_invalidate_probe_evidence(paid):
    root, _, settings, _ = paid
    tree = root / "local"
    tree.mkdir()
    helper = tree / "helper.py"
    helper.write_text("value = 1\n")
    launcher = root / "launcher.py"
    launcher.write_text("from local.helper import value\n" + launcher.read_text())
    # No generated bytecode in this fixture's counted source directory.
    config = json.loads(settings.read_text())
    entry = config["paid_entry_points"]["local"]
    entry["paths"].append("local")
    for argv in entry["modes"].values():
        argv.insert(1, "-B")
    settings.write_text(json.dumps(config))
    commit(root)
    assert call(root, "check", "--probe", "01")[0] == 0
    state(root, phase_status="plan_approved", active_step="implement")
    helper.write_text("value = 2\n")
    assert "no current probe" in str(call(root, "advance", "--to", "implemented")[1]["data"])
    helper.unlink()
    assert "no current probe" in str(call(root, "advance", "--to", "implemented")[1]["data"])
    helper.symlink_to("../fixture.py")
    code, envelope, stderr = call(root, "check", "--probe", "01")
    assert code == 1 and "probe local start:" not in stderr, (envelope, stderr)


@pytest.mark.skipif(not shutil.which("gnd"), reason="checks the GND verdict for each launch mode")
def test_independent_and_concurrent_rehearsals_preserve_all_covered_modes(paid):
    root, _, _, trial = paid
    with ThreadPoolExecutor(max_workers=2) as workers:
        runs = list(workers.map(lambda mode: record(root, trial, mode), MODES))
    assert all(code == 0 for code, _, _ in runs), runs
    files = {env["data"]["receipt"] for _, env, _ in runs}
    assert len(files) == 2 and all((root / f).is_file() for f in files)
    for mode in MODES:
        assert spend(root, "--check", "--mode", mode)[0] == 0

    # Additional recordings for the same mode may cover different sample assets.
    code, env, _ = spend(root, "--record", "--trial", trial, "--mode", "start",
                         "--asset", "fixture", "--asset", "another")
    assert code == 0, env
    for sample in ("another", "second"):
        assert spend(root, "--check", "--mode", "start", "--asset", "fixture", "--asset", sample)[0] == 0
    assert spend(root, "--check", "--mode", "resume", "--asset", "fixture", "--asset", "another")[0] == 1


@pytest.mark.skipif(not shutil.which("gnd"), reason="checks the GND receipt-identity join")
def test_current_digest_and_mode_must_belong_to_one_receipt_including_old_files(paid):
    root, _, _, trial = paid
    code, first, _ = record(root, trial, "start")
    assert code == 0, first
    receipt = root / first["data"]["receipt"]
    query = json.dumps(["local", json.loads(REQUEST)], sort_keys=True, separators=(",", ":"))
    legacy = receipt.parent / (hashlib.sha256(query.encode()).hexdigest() + ".json")
    receipt.replace(legacy)
    assert spend(root, "--check", "--mode", "start")[0] == 0
    with (root / "launcher.py").open("a") as stream:
        stream.write("# Updated launcher\n")
    commit(root)
    assert record(root, trial, "resume")[0] == 0
    assert spend(root, "--check", "--mode", "resume")[0] == 0
    refused, report, _ = spend(root, "--check", "--mode", "start")
    assert refused == 1, report
    assert legacy.is_file()
    assert record(root, trial, "start")[0] == 0
    for mode in MODES:
        assert spend(root, "--check", "--mode", mode)[0] == 0


def test_digest_tracks_git_executable_mode_and_nonignored_directory_entries(paid):
    root, _, settings, trial = paid
    folder = root / "replay"
    folder.mkdir()
    (folder / "tracked.txt").write_text("tracked\n")
    (folder / ".gitignore").write_text("ignored.txt\n")
    config = json.loads(settings.read_text())
    config["paid_entry_points"]["local"]["paths"].append("replay")
    settings.write_text(json.dumps(config))
    launcher = root / "launcher.py"
    launcher.chmod(0o755)
    commit(root)
    code, env, _ = record(root, trial, "start")
    assert code == 0, env
    saved = env["data"]["digest"]

    def current_digest():
        code, env, _ = spend(root, "--facts", "--mode", "start")
        assert code == 0, env
        return env["data"]["facts"]["launch_digest"][0]["digest"]

    (folder / "ignored.txt").write_text("ignored local configuration\n")
    assert current_digest() == saved
    launcher.chmod(0o700)
    assert not subprocess.check_output(["git", "status", "--porcelain", "--", "launcher.py"], cwd=root)
    assert current_digest() == saved
    launcher.chmod(0o600)
    assert current_digest() != saved
    launcher.chmod(0o755)
    (folder / "untracked.txt").write_text("new input\n")
    assert current_digest() != saved
    (folder / "untracked.txt").unlink()
    config["paid_entry_points"]["local"]["paths"].append("replay/ignored.txt")
    settings.write_text(json.dumps(config))
    code, env, _ = record(root, trial, "start")
    assert code == 1 and env["error"]["code"] == "REHEARSAL_PATH" and "nonignored" in env["error"]["message"]


def test_unbalanced_rerun_quotes_refuse_rehearsal_with_a_trial_finding(paid):
    root, _, _, _ = paid
    code, env, _ = call(root, "trial", "--new", "--phase", "01", "--question", "Can this trial rerun?",
                        "--asset", "fixture", "--rerun", "python3 -c 'print")
    assert code == 0, env
    code, env, _ = record(root, env["data"]["id"], "start")
    assert code == 1 and env["error"]["code"] == "REHEARSAL_TRIAL", env
    assert not (root / "observed.json").exists()
