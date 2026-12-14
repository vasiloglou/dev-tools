"""Phase 4 live entry and handwritten completion, in disposable Git projects."""

import json
import os
import subprocess
import sys
from unittest.mock import patch
from uuid import uuid4

import pytest

from test_commit_checks import CHECK, INSTALL, put
from test_consumer_audit import git, isolated
from test_tools import ProgressProject, VERIFICATION, git_in
from test_usage_capture import CAPTURE


POLICY = ".devtools/governed-completion.json"


def test_fresh3_missed_stop_and_submit(tmp_path):
    home = tmp_path.resolve()
    repo = home / "work"
    repo.mkdir()
    git(repo, "init", "-q", "--template=", "-b", "main")
    journal = home / "private/journal.json"
    session, a, b = (str(uuid4()) for _ in range(3))
    scope = ("--repo", repo, "--milestone", "reader", "--phase", "phase-1")
    gate = ("check", *scope, "--harness", "codex", "--session", session)

    def capture(*args, event=None, current=None):
        env = isolated(home)
        if current is not None:
            # The launcher knows the prompt independently of the observer.
            env["DVT_CURRENT_TURN"] = current
        return subprocess.run(
            [sys.executable, "-B", CAPTURE, *args, "--journal", journal], cwd=repo,
            env=env, input=json.dumps(event) if event else "", text=True, capture_output=True)

    assert capture("arm", *scope, "--role", "implementation").returncode == 0
    submit = dict(hook_event_name="UserPromptSubmit", cwd=str(repo), session_id=session, turn_id=a)
    assert capture("hook", "--harness", "codex", event=submit).returncode == 0
    first = capture(*gate, current=a)
    repeat = capture(*gate, current=a)
    assert first.returncode == repeat.returncode == 0
    run, = json.loads(journal.read_bytes())["runs"]
    assert run["status"] == "open"
    run_id = run["id"]
    assert run_id and first.stdout.strip() == repeat.stdout.strip() == run_id

    # Neither Stop A nor UserPromptSubmit B reached the observer.
    later = capture(*gate, current=b)
    if later.returncode != 1:
        pytest.fail(f"FRESH3 expected exit 1, got {later.returncode}, "
                    f"returned A's run={later.stdout.strip() == run_id}", pytrace=False)
    assert not later.stdout.strip()
    assert "turn" in later.stderr.lower()
    assert all(value not in later.stderr for value in (a, b, session, run_id))
    retained, = json.loads(journal.read_bytes())["runs"]
    assert retained["id"] == run_id and retained["measurement"] != "observed"
    assert not retained["observations"]


class HookedProject(ProgressProject):
    def decide(self, notes, receipt):
        # This project has the managed hook and no owner exception.
        receipt["hook_exception"] = None
        super().decide(notes, receipt)


@pytest.fixture(scope="module", params=[False, True], ids=["legacy", "governed"])
def handwritten(tmp_path_factory, request):
    """One record, judged by the staged hook, independent range reader and native verifier."""
    home = tmp_path_factory.mktemp("handwritten").resolve()
    env = dict(isolated(home), TMPDIR=str(home))
    governed = request.param
    # ProgressProject's Git helpers inherit the process environment.
    with patch.dict(os.environ, env, clear=True):
        project = HookedProject(home, "dvtm", "milestone")
        repo = project.root
        subprocess.run([sys.executable, "-B", INSTALL, "--root", repo], cwd=repo,
                       check=True, capture_output=True)
        notes = project.prepare(verification=VERIFICATION)
        started = project.move("start")
        assert started["readiness_exit"] == 0 and started["hook_exception"] is None
        if governed:
            # Trial adoption on its own commit. The next completion is governed.
            put(repo, POLICY, {"version": 1})
            git_in(repo, "add", POLICY)
            git_in(repo, "commit", "-qm", "Adopt governed completion")

        # Write a numbered claim with real gate output and citations, skipping attest.
        record = project.finish(notes)
        evidence = notes.parent / "evidence/phase-1"
        assert not (evidence / "attestation.json").exists()
        git_in(repo, "add", str(evidence / "git.txt"))
        git_in(repo, "commit", "-qm", "Retain the focused Git observation")
        base = git_in(repo, "rev-parse", "HEAD")
        name = record.relative_to(repo).as_posix()
        assert bool(git_in(repo, "ls-tree", "--name-only", base, "--", POLICY)) == governed
        git_in(repo, "add", name)
        assert git_in(repo, "diff", "--cached", "--name-only") == name
        staged = subprocess.run(["git", "hook", "run", "pre-commit"], cwd=repo,
                                capture_output=True, text=True)
        assert "checking staged tree" in staged.stdout + staged.stderr
        git_in(repo, "commit", "--no-verify", "-qm", "Claim completion without an attestation")
        tip = git_in(repo, "rev-parse", "HEAD")
        assert git_in(repo, "diff", "--name-only", base, tip) == name
        replay = subprocess.run([sys.executable, "-B", CHECK, "--root", repo, "--range", f"{base}..{tip}"],
                                cwd=repo, capture_output=True, text=True)
        assert f"checking {tip}" in replay.stdout
    return project, governed, name, {"staged": staged, "range": replay}


@pytest.mark.parametrize("view", ["staged", "range"])
def test_handwritten_git_views(handwritten, view):
    _, governed, name, results = handwritten
    result = results[view]
    expected = 1 if governed else 0
    if result.returncode != expected:
        pytest.fail(f"{view} checked {name} without an attestation, "
                    f"expected exit {expected}, got {result.returncode}", pytrace=False)
    if governed:
        output = result.stdout + result.stderr
        assert name in output and "attestation" in output.lower()


def test_handwritten_native_refusal(handwritten):
    project, *_ = handwritten
    project.unit("complete", error="BAD_VERIFICATION", message="attestation")
