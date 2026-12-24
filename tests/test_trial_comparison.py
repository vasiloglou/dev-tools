"""Offline comparisons through the roadmap round, trial import and report CLIs."""
from hashlib import sha256
import json
import os
import runpy
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import textwrap
import time
from types import SimpleNamespace

import pytest

from test_tools import (
    LockedUnit, ProgressProject, commit, execution_search, execution_tracks, git_in, offline_wave, prove_combined,
    wave_command,
)
from test_commit_install import ROOT, feature_snapshot
from test_consumer_audit import git, isolated


PHASE = ".planning/phases/04-quality"
TASK = "04-01-T1"
PRIMARY = "codex/fixture-a"
TRIAL = "qwen/fixture-b"
BRIEF = b"fixture-private-brief\nDouble the input, then add one.\n"
ORIGINAL = "def score(n):\n    total = n\n    return total\n"
FIRST = "def score(n):\n    total = n * 2\n    total += 1\n    return total\n"
SECOND = "def score(n):\n    return 2 * n + 1\n"
FAILED = "def score(n):\n    return 2 * abs(n) + 1\n"
BUCKETS = ("fresh_input", "cache_read", "cache_write", "output", "reasoning_output")


def digest(data):
    return sha256(data).hexdigest()


def encoded(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def cli(w, *args):
    result = subprocess.run([sys.executable, "-I", "-B", w.script, *args], cwd=w.root,
                            env=w.env, capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, (args[0], result.returncode, result.stderr)
    if args[0] == "report":
        assert not result.stderr
        for private in ("fixture-private", str(w.box), w.base, "return 2 *", "trial.patch"):
            assert private not in result.stdout
    return json.loads(result.stdout)


def project(tmp_path, side=None, rounds=1):
    box = tmp_path.resolve()
    root, home, tools = box / "repo", box / "home", box / "bin"
    for folder in (root, home, tools):
        folder.mkdir()
    env = isolated(home)
    env.update(PATH=str(tools) + os.pathsep + os.defpath, TMPDIR=str(box), PYTHONDONTWRITEBYTECODE="1")
    # On macOS the system Git launcher initializes xcrun_db in TMPDIR.
    subprocess.run(["git", "--version"], cwd=root, env=env, capture_output=True, check=True)
    scripts = box / "delivery/skills"
    if side:
        shutil.copytree(ROOT / "plugins" / side, scripts.parent)
    else:
        shutil.copytree(ROOT / "skills/coders/scripts", scripts / "coders/scripts")
    phase_scripts = scripts / "process-phase/scripts"
    phase_scripts.mkdir(parents=True, exist_ok=True)
    for name in () if side else ("coder_pool.py", "codex_gate.py"):
        shutil.copy2(ROOT / "skills/phase/process-phase/scripts" / name, phase_scripts / name)
    git(root, "init", "-q", "--template=", "-b", "main")
    if side:
        (root / ".devtools").mkdir()
        (root / ".devtools/workflow-routing.json").write_bytes(encoded(dict(
            version=1, workflow="phase", delivery=dict(codex="plugin", claude="plugin"),
            providers=dict(codex=side, claude=side))))
    (root / "answer.py").write_text(ORIGINAL)
    (root / "brief.md").write_bytes(BRIEF)
    test = b"from answer import score\nassert score(4) == 9\nassert score(-2) == -3\n"
    (root / "verify.py").write_bytes(test)
    contract = dict(version=1, task=TASK, primary=PRIMARY, brief="brief.md", brief_sha256=digest(BRIEF),
                    requirements={"R1": "Double the input", "R2": "Add one"},
                    tests=[dict(path="verify.py", sha256=digest(test))], paths=["answer.py"],
                    max_added=4, max_rounds=rounds, timeout=10)
    (root / "contract.json").write_bytes(encoded(contract))
    (root / ".gitignore").write_text(".devtools/coders.local.toml\n**/04-EVIDENCE/trials/\n")
    git(root, "add", ".")
    git(root, "commit", "-qm", "Lock the exercise\n\nCoded-By: human")
    return SimpleNamespace(box=box, root=root, tools=tools, env=env, phase=root / PHASE,
                           script=scripts / "coders/scripts/coders_tool.py", gate=phase_scripts / "codex_gate.py",
                           base=git(root, "rev-parse", "HEAD"), contract=digest(encoded(contract)))


def experiment(tmp_path, *, failure=False, side=None):
    w = project(tmp_path, side)
    primary = shutil.copytree(w.root, w.box / "primary")
    (w.root / ".devtools").mkdir(exist_ok=True)
    (w.root / ".devtools/coders.local.toml").write_text(
        '[trials]\ncoders=["qwen/fixture-b"]\nprimaries=["codex/fixture-a"]\nevery=1\nmax_runs_per_phase=1\n')
    w.phase.mkdir(parents=True)
    args = ["trial", "--phase-dir", PHASE, "--task", TASK, "--primary", PRIMARY]
    gates = ["--allow", "answer.py", "--max-added", "4"]
    verify = [sys.executable, "-B", "verify.py"]

    # Use the same locked test and real scope gate on a separate primary tree.
    assert git(primary, "rev-parse", "HEAD") == w.base
    (primary / "answer.py").write_text(FIRST)
    subprocess.run([sys.executable, "-B", w.gate, "--base", w.base, *gates], cwd=primary,
                   env=w.env, capture_output=True, check=True, timeout=10)
    primary_test = subprocess.run(verify, cwd=primary, env=w.env, check=True, timeout=10)
    assert git(primary, "diff", "--numstat", w.base) == "2\t1\tanswer.py"
    patch = subprocess.check_output(["git", "diff", "--binary", "--full-index", w.base, "--"],
                                    cwd=primary, env=w.env)
    first = cli(w, "round", "--phase-dir", PHASE, "--task", TASK, "--coder", PRIMARY,
                "--round", "1", "--outcome", "accepted", "--scope-exit", "0", "--added", "2",
                "--seconds", "17", "--discarded")

    # The only provider on this PATH is a local test double. It checks the
    # input, records its private working directory and writes the fixture edit.
    fake = w.tools / "qwen"
    code = (
        "import sys\nfrom pathlib import Path\n"
        "assert sys.argv[1:] == ['-m', 'fixture-b']\n"
        f"assert sys.stdin.buffer.read() == {BRIEF!r}\n"
        f"assert Path('answer.py').read_text() == {ORIGINAL!r}\n"
        "print('fixture-private-log', Path.cwd())\n"
        f"Path('answer.py').write_text({FAILED if failure else SECOND!r})\n"
    )
    fake.write_text("#!/bin/sh\nexec " + shlex.join([sys.executable, "-I", "-B", "-c", code]) + ' "$@"\n')
    fake.chmod(0o700)
    assert shutil.which("qwen", path=w.env["PATH"]) == str(fake)
    before = feature_snapshot(w.box)
    preview = cli(w, *args)
    assert feature_snapshot(w.box) == before, "preview changed the checkout or reserved a slot"
    assert preview["selected"] == [TRIAL]
    directory, = preview["directories"]
    started = time.monotonic()
    answer = cli(w, *args, "--coder", TRIAL, "--brief", "brief.md", "--base", w.base,
                 "--command", json.dumps(["qwen", "-m", "{model}"]), "--test", json.dumps(verify),
                 "--one-round", "--timeout", "10", *gates)
    elapsed = time.monotonic() - started
    path = w.root / answer["result"]
    assert answer["selected"] == [TRIAL] and path == w.root / directory / "result.json"
    result = json.loads(path.read_bytes())
    assert (result["primary"], result["base"], result["brief_sha256"]) == (PRIMARY, w.base, digest(BRIEF))
    trial_patch = path.with_name("trial.patch")
    assert result["patch_sha256"] == digest(trial_patch.read_bytes())
    assert git(w.root, "apply", "--numstat", str(trial_patch)) == "1\t2\tanswer.py"
    log = (w.root / ".git/coders-trial-logs" / directory / "round-1.log").read_bytes()
    assert result["transcript_sha256"] == [digest(log)]
    trial_tree = Path(log.decode().strip().removeprefix("fixture-private-log "))
    assert trial_tree.parent == w.box and trial_tree not in (primary, w.root) and not trial_tree.exists()
    last, = result["rounds"]
    assert (last["cli_exit"], last["scope_exit"], last["test_exit"]) == (0, 0, int(failure))
    assert last["outcome"] == ("test-failed" if failure else "accepted")
    assert 0 <= last["seconds"] <= elapsed + 1
    w.seconds = last["seconds"]  # Use the pre-import measurement, including a measured zero.
    w.trial_exit = last["test_exit"]
    for _ in range(2):
        assert cli(w, "trial", "--phase-dir", PHASE, "--import-result", str(path)) == {"imported": 1}
    ledger = (w.phase / "coders-rounds.jsonl").read_text().splitlines()
    assert [json.loads(line) for line in ledger] == [first, last]
    assert git(w.root, "rev-parse", "HEAD") == w.base and (w.root / "answer.py").read_text() == ORIGINAL
    fake.write_text('#!/bin/sh\ntouch "$HOME/fixture-private-launch"\nexit 95\n')
    w.folder, w.result = path.parent.parent, path
    w.inputs = [(primary, first, patch, primary_test.returncode),
                (trial_tree, last, trial_patch.read_bytes(), last["test_exit"])]
    return w


def evidence(w, *, partial=False, missing_test=False):
    """Supervisor evidence for one pair. Measurements are synthetic and contain no computed scores."""
    (w.folder / "primary.patch").write_bytes(w.inputs[0][2])
    candidates = []
    for tree, row, patch, test_exit in w.inputs:
        primary = row["run"] == "primary"
        if primary:
            tokens = [(12, 0, 3, 5, 2), (8, 7, 1, 4, 0)]
            review = [{"id": "F1", "class": "blocking", "reproduced": False}]
        else:
            tokens = [(6, 2, 0, 8, 1), (4, 1, None if partial else 0, 2, 1)]
            review = None if partial else [
                {"id": "F1", "class": "hardening", "reproduced": True},
                {"id": "F2", "class": "blocking", "reproduced": True},
                {"id": "F3", "class": "completeness", "reproduced": False},
            ]
        tests = [] if missing_test and not primary else [dict(path="verify.py", exit=test_exit)]
        candidates.append(dict(run=row["run"], coder=row["coder"], base=w.base, contract_sha256=w.contract,
                               workspace_sha256=digest(os.fsencode(tree)), patch_sha256=digest(patch),
                               rounds_sha256=digest(encoded([row])), tests=tests, review=review,
                               usage=[dict(zip(BUCKETS, values, strict=True)) for values in tokens]))
    record = dict(version=1, task=TASK, contract="contract.json", candidates=candidates)
    (w.folder / "comparison.json").write_bytes(encoded(record))


def report(w):
    before = feature_snapshot(w.box)
    data = cli(w, "report", "--phase-dir", PHASE, "--json")
    assert feature_snapshot(w.box) == before, "report changed a checkout, ledger, reservation or private evidence"
    return data


def test_legacy_report_and_repeat_import(tmp_path):
    w = experiment(tmp_path)
    data = report(w)
    assert data["rounds"]["outcomes"] == {"accepted": 1}
    assert data["trials"] == [dict(coder=TRIAL, runs=1, unmeasured=0, paired=1,
                                  paired_primary_added=2, paired_trial_added=1,
                                  success=dict(numerator=1, denominator=1, rate=1.0))]


def comparison(w, expected):
    data = report(w)
    trial, = data["trials"]
    assert trial["paired"] == trial["runs"] == 1
    assert trial["success"]["numerator"] == int(w.trial_exit == 0)
    assert "comparison" in data, (
        f"report exited 0 with one legacy task match but omitted comparison. Expected {expected}")
    result = data["comparison"]
    assert result["version"] == 1
    return result


def counts(fresh, read, write, output, reasoning, *, missing_write=0):
    return dict(fresh_input=dict(known=fresh, unknown_rows=0), cache_read=dict(known=read, unknown_rows=0),
                cache_write=dict(known=write, unknown_rows=missing_write), output=dict(known=output, unknown_rows=0),
                reasoning_output=dict(known=reasoning, unknown_rows=0))


def test_matched_implementations(tmp_path):
    w = experiment(tmp_path)
    evidence(w)
    result = comparison(w, "one eligible pair with measured changes, reviews and all five token buckets")
    print(json.dumps(result, sort_keys=True))
    assert result["coverage"] == dict(matched=1, outcome=1, added=1, deleted=1, seconds=1,
                                      findings=1, tokens=dict.fromkeys(BUCKETS, 1))
    pair, = result["pairs"]
    assert pair["eligible"] is True and pair["reason"] is None
    assert pair["primary"] == dict(coder=PRIMARY, attempts=1, outcome="accepted", test_exit=0,
                                   added=2, deleted=1, seconds=17, tokens=counts(20, 7, 4, 9, 2),
                                   findings=dict(blocking=0, hardening=0, completeness=0))
    assert pair["trial"] == dict(coder=TRIAL, attempts=1, outcome="accepted", test_exit=0,
                                 added=1, deleted=2, seconds=w.seconds, tokens=counts(10, 3, 0, 10, 2),
                                 findings=dict(blocking=1, hardening=1, completeness=0))


def test_failed_trial_and_partial_coverage(tmp_path):
    w = experiment(tmp_path, failure=True)
    evidence(w, partial=True)
    result = comparison(w, "a measured test failure with no matched review or cache-write coverage")
    print(json.dumps(result, sort_keys=True))
    pair, = result["pairs"]
    assert pair["eligible"] is True and pair["reason"] is None
    assert pair["trial"] == dict(coder=TRIAL, attempts=1, outcome="test-failed", test_exit=1,
                                 added=1, deleted=2, seconds=w.seconds, tokens=counts(10, 3, 0, 10, 2, missing_write=1),
                                 findings=None)
    assert result["coverage"] == dict(matched=1, outcome=1, added=1, deleted=1, seconds=1, findings=0,
                                      tokens=dict(fresh_input=1, cache_read=1, cache_write=0, output=1, reasoning_output=1))


def test_missing_locked_result_excludes_pair(tmp_path):
    w = experiment(tmp_path)
    evidence(w, missing_test=True)
    result = comparison(w, "missing_test exclusion and zero matched denominators")
    pair, = result["pairs"]
    assert pair["eligible"] is False and pair["reason"] == "missing_test"
    assert result["coverage"] == dict(matched=0, outcome=0, added=0, deleted=0, seconds=0,
                                      findings=0, tokens=dict.fromkeys(BUCKETS, 0))


def invoke(w, *args):
    return subprocess.run([sys.executable, "-I", "-B", w.script, *args], cwd=w.root,
                          env=w.env, capture_output=True, text=True, timeout=30)


def test_dev_tools_trial_selection(tmp_path):
    """Exercise the project's pre-approval recipe against a disposable pool."""
    w = project(tmp_path, "dvtm")
    config = w.root / ".devtools"
    shutil.copyfile(ROOT / ".devtools/coders.toml", config / "coders.toml")
    policy = (ROOT / ".devtools/project.md").read_text().split("## Sample coding jobs for comparison\n", 1)[1]
    recipe = textwrap.dedent(policy.split("```sh\n", 1)[1].split("```", 1)[0])
    consent = textwrap.dedent(policy.split("```toml\n", 1)[1].split("```", 1)[0])
    local = config / "coders.local.toml"
    for tool in ("codex", "claude", "qwen", "kimi"):
        path = w.tools / tool
        path.write_text("#!/bin/sh\nexit 99\n")
        path.chmod(0o755)
    jobs = [f"demo/phase-2/job-{i}" for i in range(100)]
    selected = [job for job in jobs if int(digest(job.encode()), 16) % 5 == 0]

    def choose(primary, job=selected[0], *, refused=False):
        env = dict(w.env, P=str(w.box / "delivery"), JOB=job, PRIMARY=primary)
        run = subprocess.run(["sh", "-c", recipe], cwd=w.root, env=env, text=True,
                             capture_output=True, timeout=10)
        if refused:
            assert run.returncode and not run.stdout and run.stderr
        else:
            assert run.returncode == 0, run.stderr
            return json.loads(run.stdout)

    codex, claude = "codex/gpt-6.2-astra", "claude/claude-fable-5-2"
    assert choose(codex) == []
    local.write_text(consent)
    available = ["qwen/glm-5.4", "kimi/default", "qwen/deepseek/deepseek-v4.1-flash-1017",
                 "qwen/qwen/qwen4-max"]
    assert choose(codex) == choose(claude) == available
    assert choose(codex, next(job for job in jobs if job not in selected)) == []
    local.write_text(consent.replace("every = 5", "every = 0"))
    assert choose(codex) == []
    local.write_text(consent.replace("every = 5", "every = 1"))
    choose(codex, refused=True)
    local.write_text(consent.replace("max_runs_per_phase = 2", "max_runs_per_phase = 0"))
    assert choose(codex) == []
    local.write_text(consent + '\n[coders.codex]\nrisk = "medium"\n')
    assert choose(codex) == [] and choose(claude) == available
    local.write_text(f'[roles]\ncoders = ["{codex}", "qwen/unapproved-model"]\n'
                     '[trials]\ncoders = ["qwen/unapproved-model"]\nevery = 5\nmax_runs_per_phase = 2\n')
    assert choose(codex) == []
    narrow = f'[trials]\ncoders = ["{codex}", "{claude}", "qwen", "qwen/glm-5.4", "kimi/default"]\nevery = 5\n'
    local.write_text(narrow)
    choose(codex, refused=True)
    for cap in (3, 8):
        local.write_text(narrow + f"max_runs_per_phase = {cap}\n")
        choose(codex, refused=True)
    local.write_text(narrow + 'max_runs_per_phase = 1\n[coders.qwen]\nrisk = "medium"\n')
    assert choose(claude) == [] and choose(codex) == ["kimi/default"]
    local.write_text(narrow + f'max_runs_per_phase = 2\nprimaries = ["{claude}"]\n')
    assert choose(codex) == [] and choose(claude) == ["qwen/glm-5.4", "kimi/default"]
    for invalid in ("[parallel]\nmax_tracks = 0", "[parallel]\nmax_sessions_per_account = 0",
                    "[roles]\ncoders = []", '[roles]\ncoders = ["agy/gemini-4-neon-high"]',
                    '[coders.qwen]\naccounts = [{name="z.ai"}]',
                    '[coders.qwen]\naccounts = [{name="zai"}, {name="zai"}]'):
        local.write_text(consent + "\n" + invalid)
        choose(codex, refused=True)

    # Admission maps a missing model to "default" before matching accounts.
    for alias in ("kimi", "kimi/default"):
        local.write_text(consent + f'\n[roles]\ncoders = ["{codex}", "{alias}"]\n')
        assert choose(codex) == ["kimi/default"]
    local.write_text(consent + f'\n[roles]\ncoders = ["{codex}", "kimi", "kimi/default"]\n')
    choose(codex, refused=True)


def test_dev_tools_trial_selector_lock(tmp_path):
    """Exercise the same loader and locked selector used in this checkout."""
    p = ProgressProject(tmp_path, "dvtm", "milestone")
    unit = LockedUnit(p, indexed=True)
    selector = "skills/phase/pytest/phase_selection.py"
    source = p.root / selector
    source.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / selector, source)
    shutil.copyfile(ROOT / "tests/conftest.py", p.root / "tests/conftest.py")
    unit.contract["fixtures"].append(selector)
    unit.revise_spec()
    unit.initial()
    selected = subprocess.run([sys.executable, "-B", "-m", "pytest", "-p", "no:cacheprovider",
                               "--collect-only", "-q", "--milestone", "reader/phase-1"],
                              cwd=p.root, env=p.env, capture_output=True, text=True, timeout=30)
    assert selected.returncode == 0, selected.stdout + selected.stderr
    assert {unit.node, unit.guard} <= set(selected.stdout.splitlines())
    source.write_text(source.read_text() + "\n# drift\n")
    commit(p.root)
    unit.act("check-lock", error="LOCK_DRIFT")


@pytest.mark.parametrize("side", ["dvtm", "dvtp", "source-mode"])
def test_trial_of_approved_wave(tmp_path, side):
    mode_only = side == "source-mode"
    p = ProgressProject(tmp_path, "dvtp" if mode_only else side, "milestone")
    contract = execution_tracks(p, ["reader", "trial"], trials=True)
    execution_search(p, contract)
    unit = LockedUnit(p, execution=contract, indexed=True)
    p.notes = unit.notes
    unit.initial()
    wave_command(p, "start", 1)
    commit(p.root)
    tracks = offline_wave(p, 1, texts={"reader": "answer = 42\n", "trial": "n = 40\nanswer = n + 2\n"},
                          combine=prove_combined(p))
    if mode_only:
        # Use the real admission and assignment for both direct children.
        tree = tmp_path / "workers 1/trial"
        base = git(p.root, "rev-parse", "HEAD")
        assigned = git(tree, "show", "-s", "--format=%B", "HEAD")
        assert assigned.startswith("dvt-track ") and "Coded-By" not in assigned
        slot = next(i for i, arg in enumerate(tracks) if arg.startswith("trial="))
        empty = git(p.root, "commit-tree", "HEAD^{tree}", "-p", base, "-m", assigned)
        tracks[slot] = "trial=" + empty
        wave_command(p, "audit", 1, *tracks, error="SCOPE", message="empty candidate")
        git(tree, "switch", "-q", "--detach", base)
        (tree / "src/reader.py").chmod(0o755)
        git(tree, "commit", "-qam", assigned)
        git_in(p.root, "fetch", "-q", "--no-tags", str(tree), "HEAD:refs/fixture/mode")
        tracks[slot] = "trial=" + git(tree, "rev-parse", "HEAD")
        assert git(tree, "diff", "--numstat", base, "HEAD") == "0\t0\tsrc/reader.py"
    audit = wave_command(p, "audit", 1, *tracks)
    packet = audit["packet"]
    folder = p.root / audit["folder"]
    folder.mkdir(parents=True)
    path = folder / "packet.json"
    path.write_bytes(encoded(packet))
    commit(p.root)
    p.script = p.plugin / "skills/coders/scripts/coders_tool.py"
    if mode_only:
        source = tmp_path / "source/skills"
        for folder in ("coders/scripts", "phase/process-phase/scripts"):
            shutil.copytree(ROOT / "skills" / folder, source / folder)
        p.script = source / "coders/scripts/coders_tool.py"
        # Wave attribution uses the assignment. Counted history has its own trailer gate.
        checked = invoke(SimpleNamespace(script=p.script, root=tree, env=p.env), "check", "--base", base, "--json")
        assert checked.returncode == 1 and "no Coded-By trailer" in checked.stdout
    args = ("report", "--wave", str(path.relative_to(p.root)), "--json")
    p.box, p.base = tmp_path, packet["base"]
    assert cli(p, *args)["comparison"]["pairs"] == [dict(eligible=False, reason="incomplete")]
    saved = json.loads((p.notes / "phase-1-wave-1-start.json").read_bytes())
    observations = {}
    for key, candidate in packet["tracks"].items():
        tree = tmp_path / "workers 1" / key
        results = []
        for node in (unit.node, unit.guard):
            file, test = node.split("::")
            code = "import runpy; runpy.run_path(" + repr(file) + ")[" + repr(test) + "]()"
            done = subprocess.run([sys.executable, "-B", "-c", code], cwd=tree, env=p.env, timeout=10,
                                  capture_output=True)
            failed = mode_only and key == "trial" and node == unit.node
            assert done.returncode == int(failed)
            if failed:
                assert b"wrong total" in done.stderr
            results.append(dict(path=node, exit=done.returncode))
        observations[key] = dict(assignment_sha256=saved["assignments"][key]["sha256"], candidate=candidate,
                                 workspace_sha256=digest(os.fsencode(tree.resolve())), tests=results,
                                 seconds=12 if key == "reader" else None, usage=[], review=None)
    note = p.root / ".git/coders-comparisons" / (packet["packet_sha256"] + ".json")
    note.parent.mkdir()
    note.write_bytes(encoded(observations))
    before = feature_snapshot(tmp_path)
    result = cli(p, *args)["comparison"]
    pair, = result["pairs"]
    assert pair["eligible"] and pair["primary"]["coder"] == "codex/a" and pair["trial"]["coder"] == "qwen/c"
    assert [(pair[k]["added"], pair[k]["deleted"], pair[k]["outcome"]) for k in ("primary", "trial")] == [
        (1, 1, "accepted"), (0, 0, "test-failed") if mode_only else (2, 1, "accepted")]
    assert result["coverage"] == dict(matched=1, outcome=1, added=1, deleted=1, seconds=0, findings=0,
                                      tokens=dict.fromkeys(BUCKETS, 0))
    assert before == feature_snapshot(tmp_path)
    for replacement, reason in [
        ({"candidate": packet["tracks"]["reader"]}, "assignment_mismatch"),
        ({"tests": results[:1]}, "missing_test"),
        ({"workspace_sha256": observations["reader"]["workspace_sha256"]}, "isolation"),
    ]:
        note.write_bytes(encoded(dict(observations, trial=dict(observations["trial"], **replacement))))
        refused = invoke(p, *args)
        assert (refused.returncode, refused.stdout, refused.stderr.strip()) == (2, "", "coders: comparison refused: " + reason)
    note.write_bytes(encoded(observations))
    p.local.unlink()
    assert "no_consent" in invoke(p, *args).stderr
    assert not (tmp_path / "unauthorized").exists()


@pytest.mark.parametrize("side", ["dvtm", "dvtp"])
def test_trial_import_comparison(tmp_path, side):
    w = experiment(tmp_path, side=side)
    args = ("trial", "--phase-dir", PHASE, "--import-result", str(w.result), "--primary-tree")
    before = feature_snapshot(w.box)
    for tree, code in ((w.root, "0"), (w.box / "primary", "1")):
        refused = invoke(w, *args, tree, "--primary-test-exit", code)
        assert refused.returncode == 2 and "comparison refused" in refused.stderr
        assert feature_snapshot(w.box) == before
    for _ in range(2):
        assert cli(w, *args, w.box / "primary", "--primary-test-exit", "0") == {"imported": 1}
    note = json.loads((w.folder / "comparison.json").read_bytes())
    assert [r["coder"] for r in note["candidates"]] == [PRIMARY, TRIAL]
    assert (w.folder / "primary.patch").read_bytes() == w.inputs[0][2]
    result = comparison(w, "import-generated comparison")
    assert result["coverage"] == dict(matched=1, outcome=1, added=1, deleted=1, seconds=1,
                                      findings=0, tokens=dict.fromkeys(BUCKETS, 0))
    pair, = result["pairs"]
    for key, added, deleted in (("primary", 2, 1), ("trial", 1, 2)):
        assert (pair[key]["added"], pair[key]["deleted"]) == (added, deleted)
        assert pair[key]["tokens"] == dict.fromkeys(BUCKETS, dict(known=0, unknown_rows=1))
    text = invoke(w, "report", "--phase-dir", PHASE)
    assert text.returncode == 0 and "Matched comparison" in text.stdout and "fixture-private" not in text.stdout
    assert not (w.box / "home/fixture-private-launch").exists()


@pytest.fixture(scope="module")
def retained(tmp_path_factory):
    w = experiment(tmp_path_factory.mktemp("retained"))
    evidence(w)
    return w


def exclusion(w, reason):
    data = report(w)["comparison"]
    assert data["coverage"] == dict(matched=0, outcome=0, added=0, deleted=0, seconds=0,
                                    findings=0, tokens=dict.fromkeys(BUCKETS, 0))
    pair, = data["pairs"]
    assert not pair["eligible"] and pair["reason"] == reason


@pytest.mark.parametrize("mutation,reason", [
    (dict(coder=PRIMARY), "duplicate_identity"), (dict(run="primary"), "duplicate_identity"),
    (dict(base="1" * 40), "base_mismatch"), (dict(contract_sha256="1" * 64), "contract_mismatch"),
    (dict(rounds_sha256="1" * 64), "stale_rounds"), (dict(patch_sha256="1" * 64), "patch_mismatch"),
    (dict(workspace_sha256="1" * 64), "isolation"), (dict(tests=[dict(path="verify.py", exit=1)]), "outcome_mismatch"),
    (dict(tests=[dict(path="verify.py", exit=False)]), "invalid_test"),
    (dict(tests=[dict(path="other.py", exit=0)]), "missing_test"),
    (dict(tests=[dict(path="verify.py", exit=0)] * 2), "invalid_test"),
    (dict(usage=[dict.fromkeys(BUCKETS, -1)]), "invalid_usage"),
    (dict(review=[{"id": "F", "class": "blocking", "reproduced": True}] * 2), "invalid_evidence"),
    (dict(prompt="fixture-private"), "invalid_evidence"),
])
def test_candidate_binding(retained, mutation, reason):
    path = retained.folder / "comparison.json"
    raw = path.read_bytes()
    data = json.loads(raw)
    data["candidates"][1].update(mutation)
    try:
        path.write_bytes(encoded(data))
        exclusion(retained, reason)
    finally:
        path.write_bytes(raw)


@pytest.mark.parametrize("change,reason", [
    ("remove", "no_consent"), ("primary", "no_consent"), ("sampling", "no_consent"), ("capacity", "capacity"),
    ("reservation", "not_reserved"), ("tamper", "stale_result"), ("patch", "patch_mismatch"),
    ("prune", "incomplete"), ("link", "unsafe_path"), ("duplicate", "duplicate_key"),
])
def test_evidence_authority(retained, change, reason):
    w = retained
    local = w.root / ".devtools/coders.local.toml"
    path = {"reservation": w.root / ".git/coders-trials.sqlite3", "tamper": w.result,
            "patch": w.result.with_name("trial.patch"), "prune": w.folder / "comparison.json",
            "duplicate": w.folder / "comparison.json", "link": w.folder / "comparison.json"}.get(change, local)
    original = path.read_bytes()
    try:
        if change == "link":
            path.unlink()
            path.symlink_to(w.root / "brief.md")
        elif change in ("reservation", "remove", "prune"):
            path.unlink()
        elif change == "duplicate":
            path.write_bytes(b'{"version":1,' + original[1:])
        elif change in ("tamper", "patch"):
            path.write_bytes(original + b" ")
        elif change == "primary":
            path.write_bytes(original.replace(PRIMARY.encode(), b"claude/different"))
        elif change == "sampling":
            path.write_bytes(original.replace(b"every=1", b"every=0"))
        else:
            path.write_bytes(original.replace(b"phase=1", b"phase=0"))
        exclusion(w, reason)
    finally:
        path.unlink(missing_ok=True)
        path.write_bytes(original)


def test_trial_refuses_before_reservation(tmp_path):
    w = project(tmp_path)
    w.phase.mkdir(parents=True)
    (w.root / ".devtools").mkdir()
    local = w.root / ".devtools/coders.local.toml"
    trap = w.tools / "qwen"
    trap.write_text('#!/bin/sh\ntouch "$HOME/fixture-private-launch"\nexit 95\n')
    trap.chmod(0o700)
    args = ["trial", "--phase-dir", PHASE, "--task", TASK, "--primary", PRIMARY, "--coder", TRIAL,
            "--brief", "brief.md", "--base", w.base, "--command", json.dumps(["qwen", "-m", "{model}"]),
            "--test", json.dumps([sys.executable, "-B", "verify.py"]), "--one-round", "--timeout", "10",
            "--allow", "answer.py", "--max-added", "4", "--contract", "contract.json"]
    assert cli(w, *args) == {"selected": []}
    local.write_text('[trials]\ncoders=["qwen/fixture-b"]\nprimaries=["codex"]\nevery=1\nmax_runs_per_phase=1\n')
    before = feature_snapshot(w.box)
    for flag, value, reason in [
        ("--max-added", "5", "budget_mismatch"), ("--allow", "other.py", "budget_mismatch"),
        ("--timeout", "20", "budget_mismatch"), ("--brief", "answer.py", "brief_mismatch"),
        ("--primary", "codex/other", "identity_mismatch"), ("--contract", "../contract.json", "unsafe_path"),
        ("--test", json.dumps([sys.executable, "-B", "other.py"]), "test_mismatch"),
    ]:
        bad = args.copy()
        bad[bad.index(flag) + 1] = value
        done = invoke(w, *bad)
        assert (done.returncode, done.stderr.strip()) == (2, "coders: comparison refused: " + reason)
    assert feature_snapshot(w.box) == before


def test_retry_and_exhaustion(tmp_path):
    w = project(tmp_path, rounds=2)
    primary = shutil.copytree(w.root, w.box / "primary")
    (primary / "answer.py").write_text(FIRST)
    subprocess.run([sys.executable, "-B", "verify.py"], cwd=primary, env=w.env, check=True, timeout=10)
    (w.root / ".devtools").mkdir()
    (w.root / ".devtools/coders.local.toml").write_text(
        '[trials]\ncoders=["qwen/fixture-b"]\nprimaries=["codex"]\nevery=0\nmax_runs_per_phase=1\n')
    w.phase.mkdir(parents=True)
    cli(w, "round", "--phase-dir", PHASE, "--task", TASK, "--coder", PRIMARY, "--round", "1",
        "--outcome", "accepted", "--scope-exit", "0", "--added", "2", "--seconds", "0", "--discarded")
    tool = w.tools / "qwen"
    code = ("import sys\nfrom pathlib import Path\n"
            f"Path('answer.py').write_text({SECOND!r} if 'Focused test output' in sys.stdin.read() else {FAILED!r})")
    tool.write_text("#!/bin/sh\nexec " + shlex.join([sys.executable, "-I", "-B", "-c", code]) + "\n")
    tool.chmod(0o700)
    args = ("trial", "--phase-dir", PHASE, "--primary", PRIMARY, "--task", TASK)
    assert cli(w, *args) == {"selected": []}
    result = cli(w, *args, "--request", "--coder", TRIAL, "--brief", "brief.md", "--base", w.base,
                 "--command", json.dumps(["qwen", "-m", "{model}"]), "--contract", "contract.json",
                 "--test", json.dumps([sys.executable, "-B", "verify.py"]), "--timeout", "10",
                 "--allow", "answer.py", "--max-added", "4")
    rows = json.loads((w.root / result["result"]).read_bytes())["rounds"]
    assert [r["test_exit"] for r in rows] == [1, 0]
    for _ in range(2):
        assert cli(w, "trial", "--phase-dir", PHASE, "--import-result", result["result"],
                   "--primary-tree", primary, "--primary-test-exit", "0") == {"imported": 2}
    before = feature_snapshot(tmp_path)
    assert cli(w, *args, "--request", "--task", "04-01-T2")["selected"] == []
    assert feature_snapshot(tmp_path) == before
    data = report(w)["comparison"]
    pair, = data["pairs"]
    assert data["coverage"]["matched"] == data["coverage"]["seconds"] == 1
    assert pair["primary"]["seconds"] == 0 and pair["trial"]["attempts"] == 2
    assert pair["trial"]["seconds"] == sum(row["seconds"] for row in rows)
    assert (pair["trial"]["added"], pair["trial"]["outcome"]) == (1, "accepted")


def test_legacy_skips_and_missing_primary(tmp_path):
    w = project(tmp_path)
    w.phase.mkdir(parents=True)
    legacy = dict(version=1, task=TASK, coder=TRIAL, run="trial/" + TRIAL, round=1, added=0,
                  outcome="failed", scope_exit=0, seconds=0, kept=False)
    skipped = dict(legacy, task="04-01-T2", version=2, trial=True, cli_exit="not run", scope_exit="not run",
                   test_exit="not run", outcome="coder-not-run")
    (w.phase / "coders-rounds.jsonl").write_bytes(encoded(legacy) + b"\n" + encoded(skipped) + b"\n")
    data = report(w)
    assert data["trials"][0]["unmeasured"] == 1
    assert data["comparison"]["coverage"]["matched"] == 0
    assert data["comparison"]["pairs"] == [
        dict(eligible=False, reason="unmeasured", outcome="failed", attempts=1),
        dict(eligible=False, reason="incomplete", outcome="coder-not-run", attempts=1),
    ]


def test_committed_inputs_and_patch_replay(retained):
    """Use the original Git evidence, including non-matching hunks with a fresh sidecar digest."""
    w = retained
    path = w.folder / "comparison.json"
    patch_path = w.folder / "primary.patch"
    original, patch = path.read_bytes(), patch_path.read_bytes()
    try:
        for altered in (patch.replace(b"total = n * 2", b"total = n * 3"),
                        patch.replace(b"-    total = n", b"-    total = 2")):
            assert altered != patch
            data = json.loads(original)
            data["candidates"][0]["patch_sha256"] = digest(altered)
            path.write_bytes(encoded(data))
            patch_path.write_bytes(altered)
            exclusion(w, "patch_mismatch")
    finally:
        path.write_bytes(original)
        patch_path.write_bytes(patch)


@pytest.mark.parametrize("edit,reason", [
    (dict(requirements={}), "requirements"),
    (dict(brief_sha256="a" * 64), "input_mismatch"),
    (dict(tests=[]), "missing_test"),
    (dict(tests=[dict(path="verify.py", sha256="a" * 64)]), "input_mismatch"),
    (dict(paths=["verify.py"]), "scope_mismatch"),
    (dict(max_rounds=True), "budget_mismatch"),
    (dict(timeout=0), "budget_mismatch"),
])
def test_bad_committed_contract(tmp_path, edit, reason):
    w = project(tmp_path)
    path = w.root / "contract.json"
    path.write_bytes(encoded(dict(json.loads(path.read_bytes()), **edit)))
    git(w.root, "commit", "-qam", "Change one committed input")
    base = git(w.root, "rev-parse", "HEAD")
    path.write_bytes(git(w.root, "show", w.base + ":contract.json").encode())
    # Restoring the working copy cannot repair a malformed lock on the chosen base.
    reader = runpy.run_path(str(w.script))["compare"]
    with pytest.raises(ValueError, match="comparison refused: " + reason):
        reader("locked", w.root, base, "contract.json", TASK, PRIMARY)


def test_new_and_deleted_text_replay(tmp_path):
    w = project(tmp_path)
    (w.root / "answer.py").unlink()
    (w.root / "replacement.py").write_bytes(b"line one\nline two")
    git(w.root, "add", "-A")
    patch = subprocess.check_output(["git", "diff", "--binary", "--full-index", "--no-renames", w.base],
                                    cwd=w.root, env=w.env)
    reader = runpy.run_path(str(w.script))["compare"]
    spec = dict(paths=["answer.py", "replacement.py"], max_added=2)
    assert reader("changes", w.root, w.base, patch, spec) == (2, 3)
    with pytest.raises(ValueError, match="scope_mismatch"):
        reader("changes", w.root, w.base, patch, dict(spec, max_added=1))
    with pytest.raises(ValueError, match="patch_mismatch"):
        reader("changes", w.root, w.base, patch.replace(b"+++ b/replacement.py", b"+++ b/verify.py"), spec)


def offline_trial(w, edit, *, task=TASK, paths=("answer.py",), primary=PRIMARY):
    """Set up a local double behind the real trial CLI, reservation, scope gate and locked test."""
    w.phase.mkdir(parents=True)
    local = w.root / ".devtools/coders.local.toml"
    local.parent.mkdir(exist_ok=True)
    local.write_text(f'[trials]\ncoders=["{TRIAL}"]\nprimaries=["{primary}"]\nevery=1\nmax_runs_per_phase=2\n')
    tool = w.tools / "qwen"
    program = ("import sys\nfrom pathlib import Path\n"
               f"assert sys.stdin.buffer.read() == {BRIEF!r}\n"
               "assert sys.argv[1:] == ['-m', 'fixture-b']\n"
               "print(Path.cwd())\n" + edit)
    tool.write_text("#!/bin/sh\nexec " + shlex.join([sys.executable, "-I", "-B", "-c", program]) + ' "$@"\n')
    tool.chmod(0o700)
    assert shutil.which("qwen", path=w.env["PATH"]) == str(tool)
    return ("trial", "--phase-dir", PHASE, "--task", task, "--primary", primary, "--coder", TRIAL,
            "--brief", "brief.md", "--base", w.base, "--command", json.dumps(["qwen", "-m", "{model}"]),
            "--test", json.dumps([sys.executable, "-B", "verify.py"]), "--timeout", "10", "--one-round",
            "--max-added", "4", *(word for path in paths for word in ("--allow", path)))


@pytest.mark.parametrize("case,edit,marker,primary_exit,trial_exit", [
    ("failed", "", b"", 0, 1),
    ("accepted", "", b"", 0, 0),
    ("primary", f"Path('answer.py').write_text({SECOND!r})", b"@@ ", 1, 0),
    ("create", "Path('empty.txt').touch()", b"new file mode 100644", 0, 1),
    ("delete", "Path('empty.txt').unlink()", b"deleted file mode 100644", 0, 1),
    ("mode", "Path('answer.py').chmod(0o755)", b"old mode 100644\nnew mode 100755", 0, 1),
], ids=["failed", "accepted", "primary", "create", "delete", "mode"])
def test_zero_line_comparison(tmp_path, case, edit, marker, primary_exit, trial_exit):
    w = project(tmp_path)
    lock = w.root / "contract.json"
    spec = json.loads(lock.read_bytes())
    if case == "accepted":
        (w.root / "answer.py").write_text(SECOND)  # Already meets the same two assertions.
    if case in ("create", "delete"):
        spec["paths"].append("empty.txt")
        lock.write_bytes(encoded(spec))
        if case == "delete":
            (w.root / "empty.txt").touch()
    if case in ("accepted", "create", "delete"):
        git(w.root, "add", ".")
        git(w.root, "commit", "-qm", "Lock zero-line exercise\n\nCoded-By: human")
        w.base, w.contract = git(w.root, "rev-parse", "HEAD"), digest(lock.read_bytes())
    primary = shutil.copytree(w.root, w.box / "primary")
    args = offline_trial(w, edit, paths=spec["paths"])
    if case != "primary":
        (primary / "answer.py").write_text(FIRST)
    scope = subprocess.run([sys.executable, "-B", w.gate, "--base", w.base, "--json", *args[args.index("--max-added"):]],
                           cwd=primary, env=w.env, check=True, capture_output=True, timeout=10)
    tested = subprocess.run([sys.executable, "-B", "verify.py"], cwd=primary, env=w.env,
                            capture_output=True, timeout=10)
    primary_lines = {"primary": (0, 0), "accepted": (3, 1)}.get(case, (2, 1))
    trial_lines = (1, 2) if case == "primary" else (0, 0)
    assert (json.loads(scope.stdout)["added"], tested.returncode) == (primary_lines[0], primary_exit)
    patch = subprocess.check_output(["git", "diff", "--binary", "--full-index", w.base, "--"],
                                    cwd=primary, env=w.env)
    assert (patch == b"") == (case == "primary")
    first = cli(w, "round", "--phase-dir", PHASE, "--task", TASK, "--coder", PRIMARY, "--round", "1",
                "--outcome", "test-failed" if primary_exit else "accepted", "--scope-exit", "0",
                "--added", str(primary_lines[0]), "--seconds", "17", "--discarded")
    w.result = w.root / cli(w, *args)["result"]
    w.folder = w.result.parent.parent
    result = json.loads(w.result.read_bytes())
    last, = result["rounds"]
    assert (last["cli_exit"], last["scope_exit"], last["test_exit"], last["added"]) == (0, 0, trial_exit, trial_lines[0])
    assert last["outcome"] == ("test-failed" if trial_exit else "accepted")
    raw = w.result.with_name("trial.patch").read_bytes()
    assert digest(raw) == result["patch_sha256"]
    if marker:
        assert marker in raw
    else:
        assert raw == b""
    log = w.root / ".git/coders-trial-logs" / w.result.parent.relative_to(w.root) / "round-1.log"
    tree = Path(log.read_text().strip())
    assert tree.parent == w.box and not tree.exists()
    w.inputs = [(primary, first, patch, primary_exit), (tree, last, raw, trial_exit)]

    # Exercise both consumers even if the first rejects the measured result.
    load = ("trial", "--phase-dir", PHASE, "--import-result", str(w.result))
    paired = invoke(w, *load, "--primary-tree", primary, "--primary-test-exit", str(primary_exit))
    assert cli(w, *load) == {"imported": 1}
    evidence(w)
    comparison = report(w)["comparison"]
    pair, = comparison["pairs"]
    coverage = comparison["coverage"]
    if case in ("primary", "failed"):
        empty = w.folder / "primary.patch" if case == "primary" else w.result.with_name("trial.patch")
        assert empty.read_bytes() == b""
        empty.unlink()
        missing = report(w)["comparison"]
        assert missing["coverage"]["matched"] == missing["coverage"]["outcome"] == 0
        assert not missing["pairs"][0]["eligible"] and missing["pairs"][0]["reason"]
    assert (paired.returncode, pair["eligible"], pair["reason"], coverage["matched"], coverage["outcome"]) == (
        0, True, None, 1, 1), paired.stderr
    assert json.loads(paired.stdout) == {"imported": 1}
    assert coverage["added"] == coverage["deleted"] == 1
    for name, lines, code in (("primary", primary_lines, primary_exit), ("trial", trial_lines, trial_exit)):
        row = pair[name]
        assert (row["added"], row["deleted"], row["test_exit"]) == (*lines, code)
        assert row["outcome"] == ("test-failed" if code else "accepted")


@pytest.mark.parametrize("kind", ["other-task", "ordinary", "keys", "values"])
def test_ordinary_trial_ignores_unrelated_contract(tmp_path, kind):
    w = project(tmp_path)
    path = w.root / "contract.json"
    task = "04-01-T2" if kind == "other-task" else TASK
    if kind != "other-task":
        path.write_bytes(encoded({
            "ordinary": {"project": "fixture"},
            "keys": {"brief_sha256": digest(BRIEF), "max_rounds": 1},
            "values": {"fields": ["brief_sha256", "max_rounds"]},
        }[kind]))
        git(w.root, "commit", "-qam", "Unrelated application data\n\nCoded-By: human")
        w.base = git(w.root, "rev-parse", "HEAD")
    args = offline_trial(w, f"Path('answer.py').write_text({SECOND!r})", task=task)
    before = feature_snapshot(w.box)
    for explicit in ("contract.json", "missing.json"):
        rejected = invoke(w, *args, "--contract", explicit)
        assert rejected.returncode == 2 and "comparison refused" in rejected.stderr
        assert feature_snapshot(w.box) == before, "invalid explicit selection reserved or launched"
    answer = cli(w, *args)
    assert answer["selected"] == [TRIAL]
    result = w.root / answer["result"]
    assert not result.with_name("comparison-run.json").exists()
    saved = json.loads(result.read_bytes())
    assert saved["task"] == task and saved["primary"] == PRIMARY
    row, = saved["rounds"]
    assert (row["cli_exit"], row["scope_exit"], row["test_exit"], row["outcome"]) == (0, 0, 0, "accepted")
    assert cli(w, "trial", "--phase-dir", PHASE, "--import-result", result) == {"imported": 1}
    assert report(w)["comparison"]["coverage"]["matched"] == 0


@pytest.mark.parametrize("tool,allowed", [("custom", ["custom", "qwen"]), ("codex", ["qwen"])])
def test_trial_primary_tool_authority(tmp_path, tool, allowed):
    w = project(tmp_path, side="dvtm")
    (w.root / ".devtools/coders_tool.settings.json").write_bytes(encoded(dict(tools=allowed)))
    primary = tool + "/fixture-a"
    if primary != PRIMARY:
        lock = w.root / "contract.json"
        lock.write_bytes(encoded(dict(json.loads(lock.read_bytes()), primary=primary)))
        git(w.root, "commit", "-qam", "Select fixture primary\n\nCoded-By: human")
        w.base = git(w.root, "rev-parse", "HEAD")
    args = offline_trial(w, "", primary=primary)
    attempt = invoke(w, "round", "--phase-dir", PHASE, "--task", TASK, "--coder", primary, "--round", "1",
                     "--scope-exit", "0", "--outcome", "test-failed", "--added", "0", "--seconds", "1", "--discarded")
    policy = subprocess.run([sys.executable, "-I", "-B", w.gate.with_name("coder_pool.py"), "show", "--json"],
                            cwd=w.root, env=w.env, capture_output=True, text=True, timeout=10)
    if tool == "custom":
        assert attempt.returncode == 0 and json.loads(attempt.stdout)["coder"] == primary
        assert policy.returncode == 1 and "invalid trials tool or model" in policy.stderr
    else:
        assert attempt.returncode == 2 and "unknown tool" in attempt.stderr
        assert policy.returncode == 0 and primary in json.loads(policy.stdout)["trials"]["primaries"]
    before = feature_snapshot(w.box)
    done = invoke(w, *args, "--contract", "contract.json")
    if done.returncode == 0:
        result = w.root / json.loads(done.stdout)["result"]
        assert result.with_name("comparison-run.json").is_file()
        assert json.loads(result.read_bytes())["rounds"][0]["cli_exit"] == 0
    assert done.returncode == 2, "a primary rejected by the pool or round ledger must not consume a trial"
    assert feature_snapshot(w.box) == before


@pytest.mark.parametrize("path,refusal", [
    ("./tests/checks/milestones/reader/phase-1/test_reader.py", "UNSAFE_PATH"),
    ("src/../tests/checks/milestones/reader/phase-1/test_reader.py", "UNSAFE_PATH"),
    ("tests/checks/milestones/reader/phase-1/test_reader.py", "BAD_EXECUTION"),
    ("data/reader/original", "BAD_EXECUTION"),
])
def test_locked_wave_scope_at_admission(tmp_path, path, refusal):
    p = ProgressProject(tmp_path, "dvtm", "milestone")
    contract = execution_tracks(p, ["reader", "trial"], trials=True)
    for track in contract["waves"][0]:
        track["paths"] = [path]
    execution_search(p, contract)
    LockedUnit(p, execution=contract)
    p.unit("status", error=refusal)
    assert not p.writes and not (tmp_path / "unauthorized").exists()


def test_explicit_empty_contract_cannot_select_default(tmp_path):
    w = project(tmp_path)
    args = offline_trial(w, "")
    before = feature_snapshot(w.box)
    refused = invoke(w, *args, "--contract", "")
    assert refused.returncode == 2, "empty explicit path launched a trial"
    assert "contract" in refused.stderr.lower() or "comparison refused" in refused.stderr
    assert feature_snapshot(w.box) == before


def test_unverified_metadata_has_no_zero_credit(tmp_path):
    w = project(tmp_path)
    reader = runpy.run_path(str(w.script))["compare"]
    header = b"diff --git a/answer.py b/answer.py\n"
    for patch in (
        b"\n", header,
        header + b"old mode 100755\nnew mode 100644\n",  # Incorrect base mode.
        header + b"old mode 100644\nnew mode 120000\n",
        header + b"deleted file mode 100644\nindex " + git(w.root, "rev-parse", "HEAD:answer.py").encode()
        + b".." + b"0" * len(w.base) + b"\n",  # Missing hunks for a nonempty file.
        b"diff --git a/verify.py b/verify.py\nold mode 100644\nnew mode 100755\n",
    ):
        with pytest.raises(ValueError, match="comparison refused"):
            reader("changes", w.root, w.base, patch, dict(paths=["answer.py"], max_added=4))


def test_comparison_from_aliased_checkout(retained, tmp_path):
    w = retained
    alias = tmp_path / "checkout"
    alias.symlink_to(w.root, target_is_directory=True)
    other = SimpleNamespace(**{**vars(w), "root": alias})
    result = report(other)["comparison"]
    assert result == report(w)["comparison"] and result["coverage"]["matched"] == 1
    preview = ("trial", "--phase-dir", PHASE, "--task", "04-01-T2", "--primary", PRIMARY)
    before = feature_snapshot(w.box)
    assert cli(other, *preview)["selected"] == []
    assert feature_snapshot(w.box) == before
    db = w.root / ".git/coders-trials.sqlite3"
    saved = tmp_path / "reservation"
    db.rename(saved)
    try:
        db.symlink_to(saved)
        denied = invoke(other, *preview)
        assert denied.returncode == 2 and "invalid reservation path" in denied.stderr
        exclusion(other, "unsafe_path")
    finally:
        db.unlink(missing_ok=True)
        saved.rename(db)


def test_import_cannot_select_contract(retained):
    w = retained
    before = feature_snapshot(w.box)
    for name in ("contract.json", ""):
        refused = invoke(w, "trial", "--phase-dir", PHASE, "--import-result", w.result, "--contract", name)
        assert refused.returncode == 2, "an explicit contract option at import must not rewrite the ledger"
        assert "contract" in refused.stderr.lower()
        assert feature_snapshot(w.box) == before


def test_implicit_lock_refuses_invalid_evidence_before_reservation(tmp_path):
    w = project(tmp_path)
    lock = w.root / "contract.json"
    original = json.loads(lock.read_bytes())
    args = list(offline_trial(w, ""))
    for raw, reason in [
        (encoded(dict(original, brief_sha256="0" * 64)), "input_mismatch"),
        (encoded(dict(original, primary="codex/other")), "identity_mismatch"),
        (encoded(dict(original, tests=[])), "missing_test"),
        (encoded(original)[:-1], "invalid evidence"),
    ]:
        lock.write_bytes(raw)
        git(w.root, "commit", "-qam", "Change the implicit lock\n\nCoded-By: human")
        args[args.index("--base") + 1] = git(w.root, "rev-parse", "HEAD")
        lock.write_bytes(encoded(original))
        before = feature_snapshot(w.box)
        denied = invoke(w, *args)
        assert (denied.returncode, denied.stderr.strip()) == (2, "coders: comparison refused: " + reason)
        assert feature_snapshot(w.box) == before


@pytest.mark.parametrize("side", ["dvtp", "dvtm"])
@pytest.mark.parametrize("rename", [False, True], ids=["unicode", "rename"])
def test_pr152_import_git_paths(tmp_path, side, rename):
    w = project(tmp_path, side)
    lock = w.root / "contract.json"
    spec = json.loads(lock.read_bytes())
    source = "before.py" if rename else "café.py"
    target = "after.py" if rename else source
    (w.root / source).write_text("x = 1\n")
    spec["paths"] += sorted({source, target})
    lock.write_bytes(encoded(spec))
    git(w.root, "add", ".")
    git(w.root, "commit", "-qm", "Lock both paths")
    w.base = git(w.root, "rev-parse", "HEAD")
    primary = shutil.copytree(w.root, w.box / "primary")
    (primary / "answer.py").write_text(FIRST)
    edit = (f"Path({source!r}).rename({target!r})" if rename
            else f"Path({source!r}).write_text('x = 2\\n')")
    args = offline_trial(w, edit, paths=spec["paths"])
    cli(w, "round", "--phase-dir", PHASE, "--task", TASK, "--coder", PRIMARY, "--round", "1",
        "--outcome", "accepted", "--scope-exit", "0", "--added", "2", "--seconds", "17", "--discarded")
    w.result = w.root / cli(w, *args)["result"]
    cli(w, "trial", "--phase-dir", PHASE, "--import-result", str(w.result),
        "--primary-tree", primary, "--primary-test-exit", "0")
    pair, = report(w)["comparison"]["pairs"]
    assert pair["eligible"]
    trial = pair["trial"]
    assert (trial["outcome"], trial["added"], trial["deleted"]) == ("test-failed", 1, 1)
