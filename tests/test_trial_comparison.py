"""Offline comparisons through the roadmap round, trial import and report CLIs."""
from hashlib import sha256
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import time
from types import SimpleNamespace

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


def project(tmp_path):
    box = tmp_path.resolve()
    root, home, tools = box / "repo", box / "home", box / "bin"
    for folder in (root, home, tools):
        folder.mkdir()
    env = isolated(home)
    env.update(PATH=str(tools) + os.pathsep + os.defpath, TMPDIR=str(box), PYTHONDONTWRITEBYTECODE="1")
    scripts = box / "delivery/skills"
    shutil.copytree(ROOT / "skills/coders/scripts", scripts / "coders/scripts")
    phase_scripts = scripts / "process-phase/scripts"
    phase_scripts.mkdir(parents=True)
    for name in ("coder_pool.py", "codex_gate.py"):
        shutil.copy2(ROOT / "skills/phase/process-phase/scripts" / name, phase_scripts / name)
    git(root, "init", "-q", "--template=", "-b", "main")
    (root / "answer.py").write_text(ORIGINAL)
    (root / "brief.md").write_bytes(BRIEF)
    test = b"from answer import score\nassert score(4) == 9\nassert score(-2) == -3\n"
    (root / "verify.py").write_bytes(test)
    contract = dict(version=1, task=TASK, primary=PRIMARY, brief="brief.md", brief_sha256=digest(BRIEF),
                    requirements={"R1": "Double the input", "R2": "Add one"},
                    tests=[dict(path="verify.py", sha256=digest(test))], paths=["answer.py"],
                    max_added=4, max_rounds=1, timeout=10)
    (root / "contract.json").write_bytes(encoded(contract))
    (root / ".gitignore").write_text(".devtools/coders.local.toml\n**/04-EVIDENCE/trials/\n")
    git(root, "add", ".")
    git(root, "commit", "-qm", "Lock the exercise\n\nCoded-By: human")
    return SimpleNamespace(box=box, root=root, tools=tools, env=env, phase=root / PHASE,
                           script=scripts / "coders/scripts/coders_tool.py", gate=phase_scripts / "codex_gate.py",
                           base=git(root, "rev-parse", "HEAD"), contract=digest(encoded(contract)))


def experiment(tmp_path, *, failure=False):
    w = project(tmp_path)
    primary = shutil.copytree(w.root, w.box / "primary")
    (w.root / ".devtools").mkdir()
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
    w.folder = path.parent.parent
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
