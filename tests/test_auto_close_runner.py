"""One offline owner answer for the installed reader milestone and its reviews."""
import json
from pathlib import Path
import runpy
import shlex
import subprocess
from tempfile import TemporaryDirectory
from unittest.mock import patch

import pytest

from test_capture_upgrade import CAPTURE, FLAGS, PYTHON, add_pair
from test_milestone_grants import canonical, digest, identity, private, sandbox
from test_milestone_permissions_journey import ACTIONS, FIRST, Journey, intake, selection


MILESTONE = "reader"
STAGES = ("plan", "phase-1", "phase-1-retry", "phase-2", "close")
REVIEWS = ("plan", "phase", "phase", "close")


def bind_project(lab, p):
    """Use the native journey's checkout and installation with the isolated account."""
    repo = p.root.resolve()
    ref = lab.git(repo, "symbolic-ref", "HEAD")
    assert ref == "refs/heads/topic/work"
    tree = dict(root=identity(repo), admin=identity(repo / ".git"), refs=[ref])
    lab.projects = repo  # The record harness checks this tree for unintended writes.
    lab.pins.update(clone=tree["admin"], worktrees=[tree])
    lab.terms["worktrees"] = [tree]
    lab.terms["actions"]["commit"] = [
        dict(branch=ref, commit_scope=dict(operation="commit", paths=[module, "tests/test_scan.py"]))
        for module in ("src/reader.py", "src/scan.py")
    ]

    # Keep Journey's independently computed payload pins for the same provider.
    plugin = p.plugin.resolve()
    assert plugin.name == lab.plugin.name
    lab.script = plugin / lab.script.relative_to(lab.plugin)
    lab.plugin = plugin
    lab.pins["installation"]["root"] = str(plugin)
    private(lab.host, canonical(lab.pins))

    # Inventory the pair as user settings so no private paths enter project commits.
    hooks = lab.home / "hooks.json"
    command = shlex.join([str(PYTHON), *FLAGS, str(plugin / CAPTURE), "hook", "--harness", lab.client,
                          "--journal", str(lab.journal), "--trace-root", str(lab.traces)])
    private(hooks, canonical(add_pair({}, command)))
    scope = dict(repo=str(repo), client=lab.client, milestone=MILESTONE)
    sources = dict(project=[], user=[str(hooks)], managed=[], plugin=[], parent=[], other=[])
    inventory = lab.state / ("capture-" + digest(canonical(scope)) + ".json")
    private(inventory, canonical(dict(version=1, request=scope, complete=True, quiescent=True,
                                      sources=sources, controllers=[], unrelated=[])))
    return repo


class Prompts:
    def __init__(self):
        self.count = 0

    def observe(self, stage, view):
        self.count += len(view["questions"])
        if self.count > 1:
            raise AssertionError(f"second owner prompt at {stage}: {view['questions']}")
        return view


class Owner:
    def __init__(self, base, side, p):
        base.mkdir(mode=0o700)
        self.sandbox = TemporaryDirectory(dir=base)
        lab = self.lab = Journey(Path(self.sandbox.name), side, client=p.harness)
        self.repo = bind_project(lab, p)
        lab.review["reviewer"]["subjects"] = ["plan", "phase", "close"]
        for level in lab.review["budget"].values():
            level.update(calls=len(STAGES), micro_usd=0)

        self.prompts = Prompts()
        self.stages = []
        preview = self.prompts.observe("intake", intake(lab, MILESTONE, "fresh", repo=self.repo))
        assert preview["questions"] == FIRST and "once" in preview["choices"]
        assert preview["pending"] == ACTIONS and preview["diagnostics"] == {}
        # A once marker alone grants nothing. Replay only this answer with its exact terms.
        self.terms = canonical(lab.terms)
        self.answer = selection("once")
        recorded = intake(lab, MILESTONE, "fresh", repo=self.repo, write=True, answer=self.answer)
        self.ready("record", recorded)

    def ready(self, stage, view):
        self.prompts.observe(stage, view)
        assert view["questions"] == view["choices"] == view["pending"] == [], stage
        assert view["diagnostics"] == {}, (stage, view["diagnostics"])
        receipt = view["receipt"]
        assert receipt["scope"] == MILESTONE and receipt["source"] == "once"
        assert receipt["outcome"] == "ready" and receipt["actions"] == ACTIONS
        review, = self.lab.terms["actions"]["review"]
        assert set(REVIEWS) <= set(review["reviewer"]["subjects"])
        for level in review["budget"].values():
            assert level["calls"] >= len(REVIEWS) and level["micro_usd"] == 0
        assert not self.lab.log.exists()

    def allow(self, stage):
        assert len(self.stages) < len(STAGES) and stage == STAGES[len(self.stages)], stage
        assert canonical(self.lab.terms) == self.terms
        mode = "resume" if stage == "phase-1-retry" else "nested"
        self.ready(stage, intake(self.lab, MILESTONE, mode, repo=self.repo, answer=self.answer))
        self.stages.append(stage)

    def refuse_outside_grant(self):
        # Neither a new action here nor a different checkout inherits consent.
        before = self.lab.ledger.read_bytes()
        view = intake(self.lab, MILESTONE, repo=self.repo, answer=self.answer, required=[*ACTIONS, "setup"])
        self.prompts.observe("outside grant", view)
        assert view["questions"] == view["choices"] == []
        assert view["pending"] == ["setup"] and view["diagnostics"] == {"setup": "missing"}
        assert view["receipt"]["outcome"] == "pending" and view["receipt"]["actions"] == ACTIONS
        intake(self.lab, MILESTONE, repo=self.lab.b, answer=self.answer, refuse=True)
        assert self.lab.ledger.read_bytes() == before and not self.lab.log.exists()

    def finish(self):
        try:
            assert tuple(self.stages) == STAGES
            assert canonical(self.lab.terms) == self.terms
            self.ready("verified close", intake(self.lab, MILESTONE, repo=self.repo, answer=self.answer))
            self.refuse_outside_grant()
            assert self.prompts.count == 1
            return self.prompts.count
        finally:
            self.sandbox.cleanup()


def test_second_owner_prompt_fails_immediately(sandbox):
    lab = Journey(sandbox)
    lab.prepare_scope(lab.a, MILESTONE)
    prompts = Prompts()
    preview = prompts.observe("intake", intake(lab, MILESTONE, "fresh"))
    assert preview["questions"] == FIRST and prompts.count == 1
    with pytest.raises(AssertionError, match="second owner prompt at phase-1-retry"):
        prompts.observe("phase-1-retry", preview)
    assert prompts.count == 2 and not lab.log.exists()


@pytest.fixture
def runner():
    return runpy.run_path(str(Path(__file__).resolve().parents[1] / "devtools/auto_close.py"))


@pytest.mark.parametrize("fault, reason", [
    ("missing provider", "expected exactly dvtm.json and dvtp.json"),
    ("second prompt", "dvtp: expected prompts=1"),
    ("missing close proof", "dvtp: unexpected provider or receipt fields"),
])
def test_runner_requires_both_verified_closes(runner, tmp_path, fault, reason):
    for side, digit in (("dvtm", "1"), ("dvtp", "2")):
        receipt = dict(version=1, provider=side, prompts=1, reviews=4, stages=STAGES,
                       coverage_failure="O1: missing result row", record_sha256=digit * 64, revision=digit * 40)
        (tmp_path / f"{side}.json").write_text(json.dumps(receipt))
    runner["validate_reports"](tmp_path)
    path = tmp_path / "dvtp.json"
    if fault == "missing provider":
        path.unlink()
    else:
        receipt = json.loads(path.read_bytes())
        if fault == "second prompt":
            receipt["prompts"] = 2
        else:
            del receipt["record_sha256"]
        path.write_text(json.dumps(receipt))
    with pytest.raises(ValueError, match=reason):
        runner["validate_reports"](tmp_path)


def test_runner_refuses_skipped_provider(runner, tmp_path):
    path = tmp_path / "results.xml"
    path.write_text(
        '<testsuites><testsuite tests="2" failures="0" errors="0" skipped="1">'
        '<testcase classname="tests.test_auto_close" name="test_auto_close[dvtm]"/>'
        '<testcase classname="tests.test_auto_close" name="test_auto_close[dvtp]"><skipped/></testcase>'
        '</testsuite></testsuites>'
    )
    with pytest.raises(ValueError, match="two successful pytest cases with no skips"):
        runner["validate_junit"](path)


def test_runner_refuses_timeout(runner, capsys):
    with patch.object(subprocess, "Popen") as launch:
        child = launch.return_value
        child.returncode = 1
        child.communicate.side_effect = subprocess.TimeoutExpired("pytest", 720)
        assert runner["main"]() == 1
        child.communicate.assert_called_once_with(input="", timeout=720)
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "auto close: pytest timed out after 720 seconds\n"
