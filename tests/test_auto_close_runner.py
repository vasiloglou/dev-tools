"""One offline owner answer for the installed reader milestone and its reviews."""
import json
from pathlib import Path
import runpy
import shlex
import subprocess
from tempfile import TemporaryDirectory
from unittest.mock import patch

import pytest

from test_capture_upgrade import CAPTURE, FLAGS, PYTHON, add_pair, files
from test_milestone_actions import ANSWER
from test_milestone_grants import HARNESS, NOW, canonical, digest, identity, private, sandbox
from test_milestone_permissions_journey import ACTIONS, FIRST, Journey, intake, selection
from test_usage_capture import fixture_driver


MILESTONE = "reader"
STAGES = ("plan", "phase-1", "phase-1-retry", "phase-2", "close")
REVIEWS = ("plan", "phase", "phase", "close")
CALLS = 5  # Leave one call available for the final readiness check.


class NativeJourney(Journey):
    def run(self, operation, *, data):
        # Lab.prepare/apply normally compare against a source tree absent from release exports.
        # Use the same private CLI harness and Journey's independently pinned installed bytes.
        assert operation in ("prepare", "apply")
        relative = self.script.relative_to(self.plugin).as_posix()
        assert digest(self.script.read_bytes()) == self.installation["payload"][relative]
        before = files(self.projects)
        output = self.tool(PYTHON, "-I", "-S", "-B", "-c", HARNESS, self.home, str(NOW), "-",
                           self.script, operation, data=data)
        assert files(self.projects) == before
        return output

    def phase_driver(self, project, phase):
        # Actions.driver fixes phase-1 and replaces the capture inventory. Keep the bound
        # user hooks and give dispatch and native attestation the same observed phase entry.
        repo = project.root.resolve()
        evidence = fixture_driver(project, MILESTONE, phase, self.client)
        added = json.loads(Path(evidence["journal"]).read_bytes())
        state = json.loads(self.journal.read_bytes())
        state["worktrees"].update(added["worktrees"])
        completed, = added["runs"]
        turn = self.env["DVT_CURRENT_TURN"] = "fixture-" + phase
        completed.update(id=digest(canonical(completed)), turn=digest(f"{self.client}:{turn}".encode()))
        state["runs"].append(dict(completed, status="open", measurement="pending", observations=[]))
        private(self.journal, canonical(state))
        self.drivers[repo] = dict(phase=phase, session=evidence["session"], entry=completed["id"])
        entry = self.request(repo, "capture", self.terms["actions"]["capture"][0], {}, MILESTONE)
        self.authorize(entry)
        assert self.invoke(entry, mode="entry") == dict(action="capture", decision="observed")
        state["runs"][-1] = completed
        private(self.journal, canonical(state))
        return dict(journal=str(self.journal), session=evidence["session"], completed=completed["id"])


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
    lab.helper = lab.script.with_name("review_tool.py")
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


def retain_peer_review(tool, out, driver, settings, inputs, answer):
    """Adapt the verified offline response to native attestation's independent peer schema.

    The peer command is metadata only. Journey's fake sandbox is the sole client.
    """
    assert answer == ANSWER
    peer = "claude" if driver == "codex" else "codex"
    argv, stdout = tool["command"](peer, settings)
    run = dict(state="done", reviewer=peer, exit=0, model=settings[peer + "_model"] or "codex default",
               effort=settings["codex_effort"] if peer == "codex" else settings["max_review_effort"],
               argv=argv, stdout=stdout, brief_sha256=inputs["brief_sha256"],
               packet_brief_sha256=inputs["inventory_sha256"], packet_sha256=inputs["packet_sha256"],
               review_sha256=digest(answer), fixture="offline")
    (out / "review.md").write_bytes(answer)
    (out / "FINDINGS.md").write_bytes(answer.splitlines(keepends=True)[0])
    (out / "run.json").write_bytes(canonical(run))


class Owner:
    def __init__(self, base, side, p):
        base.mkdir(mode=0o700)
        self.sandbox = TemporaryDirectory(dir=base)
        self.project = p
        lab = self.lab = NativeJourney(Path(self.sandbox.name), side, client=p.harness)
        self.repo = bind_project(lab, p)
        lab.review["reviewer"]["subjects"] = ["plan", "phase", "close"]
        for level in lab.review["budget"].values():
            level.update(calls=CALLS, micro_usd=0)

        self.prompts = Prompts()
        self.stages, self.reviews = [], []
        preview = self.prompts.observe("intake", intake(lab, MILESTONE, "fresh", repo=self.repo))
        assert preview["questions"] == FIRST and "standing" in preview["choices"]
        assert preview["pending"] == ACTIONS and preview["diagnostics"] == {}
        # One answer signs exactly the displayed terms. A once marker cannot dispatch.
        self.terms = canonical(lab.terms)
        proposal = lab.prepare()
        lab.apply(proposal, lab.sign(proposal))
        recorded = intake(lab, MILESTONE, "fresh", repo=self.repo, write=True, answer=selection("standing"))
        self.ready("record", recorded)
        self.receipt = recorded["receipt"]

    def history(self, initial):
        api = runpy.run_path(str(self.lab.script.with_name("milestone_intake.py")))
        history, binding = api["append_history"](initial, self.receipt)
        assert history == initial + b"dvt-permission " + canonical(self.receipt) + b"\n"
        assert binding == digest(history)
        return history

    def ready(self, stage, view):
        self.prompts.observe(stage, view)
        assert view["questions"] == view["choices"] == view["pending"] == [], stage
        assert view["diagnostics"] == {}, (stage, view["diagnostics"])
        receipt = view["receipt"]
        assert receipt["scope"] == MILESTONE and receipt["source"] == "repository"
        assert receipt["outcome"] == "ready" and receipt["actions"] == ACTIONS
        assert canonical(view["prior"]) == self.terms
        count = len(self.reviews)
        balance = dict(calls=CALLS - count, micro_usd=0)
        assert view["remaining"] == dict(milestone=balance, cumulative=balance), stage
        lines = self.lab.log.read_text().splitlines() if self.lab.log.exists() else []
        assert len(lines) == count and all("mlx_lm generate" in line for line in lines), stage

    def allow(self, stage):
        assert len(self.stages) < len(STAGES) and stage == STAGES[len(self.stages)], stage
        mode = "resume" if stage == "phase-1-retry" else "nested"
        self.ready(stage, intake(self.lab, MILESTONE, mode, repo=self.repo))
        if stage in ("plan", "phase-2"):
            self.driver = self.lab.phase_driver(self.project, "phase-1" if stage == "plan" else stage)
        self.stages.append(stage)

    def review(self, scope, paths, *, base=None):
        lab, p = self.lab, self.project
        assert self.stages[-1] == scope
        subject = "phase" if base else scope
        assert subject == REVIEWS[len(self.reviews)]
        out = p.notes / "reviews" / f"{scope}-r1"
        folder = str(out.relative_to(p.root))
        args = ["brief", folder, "--subject", subject, "--question", "Try to refute the approved requirements."]
        if base:
            args.extend(["--base", base])
        for path in paths:
            args.extend(["--file", str(path.relative_to(p.root))])
        subprocess.run([lab.plugin / "bin/dvt-python", lab.helper, *args], cwd=self.repo, env=p.env,
                       check=True, capture_output=True, timeout=30)
        tool = runpy.run_path(str(lab.helper))
        settings = tool["load_runtime_settings"](self.repo)
        inventory = (out / "brief.json").read_bytes()
        packet = tool["bound_packet"](self.repo, out, json.loads(inventory)).encode()
        inputs = dict(folder=folder, subject=subject, brief_sha256=tool["sha256"](out / "BRIEF.md"),
                      inventory_sha256=digest(inventory), packet_sha256=digest(packet),
                      settings_sha256=digest(canonical(settings)))
        request = lab.request(self.repo, "review", lab.review, inputs, MILESTONE)
        lab.authorize(request)
        assert lab.invoke(request) == dict(action="review", decision="completed")
        reserved = json.loads(lab.ledger.read_bytes())["reservations"][request["id"]]
        assert reserved == dict(action="review", milestone=MILESTONE, micro_usd=0,
                                request_sha256=digest(canonical(request)))
        assert (lab.base / "input").read_bytes() == tool["PACKET_RULES"].encode() + b"\n\n" + packet
        # Actions.invoke exits 95 unless run_automatic returned these exact stub bytes.
        answer = (lab.base / "answer").read_bytes()
        if scope == "close":
            # Replay while the authorization is still current and before any native output exists.
            before = lab.ledger.read_bytes(), lab.log.read_bytes()
            lab.invoke(request, code=2)
            assert (lab.ledger.read_bytes(), lab.log.read_bytes()) == before
        self.reviews.append(subject)
        self.ready(scope + " review", intake(lab, MILESTONE, "nested", repo=self.repo))
        retain_peer_review(tool, out, p.harness, settings, inputs, answer)
        return out

    def refuse_outside_grant(self):
        # Neither a new action here nor a different checkout inherits consent.
        before = self.lab.ledger.read_bytes(), self.lab.log.read_bytes()
        view = intake(self.lab, MILESTONE, repo=self.repo, required=[*ACTIONS, "setup"])
        self.prompts.observe("outside grant", view)
        assert view["questions"] == view["choices"] == []
        assert view["pending"] == ["setup"] and view["diagnostics"] == {"setup": "missing"}
        assert view["receipt"]["outcome"] == "pending" and view["receipt"]["actions"] == ACTIONS
        intake(self.lab, MILESTONE, repo=self.lab.b, refuse=True)
        assert (self.lab.ledger.read_bytes(), self.lab.log.read_bytes()) == before

    def finish(self):
        try:
            assert tuple(self.stages) == STAGES and tuple(self.reviews) == REVIEWS
            self.ready("verified close", intake(self.lab, MILESTONE, repo=self.repo))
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


@pytest.mark.parametrize("changed, pin", [
    ("devtools/auto_close.py", "AUTO_CLOSE_SHA256"),
    ("tests/test_tools.py", "AUTO_CLOSE_DEPS_SHA256"),
])
def test_runner_refuses_unreviewed_input(runner, tmp_path, capsys, changed, pin):
    for name in (*runner["INPUTS"], "devtools/release_plugins.py"):
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes((runner["ROOT"] / name).read_bytes())
    with (tmp_path / changed).open("ab") as stream:
        stream.write(b"\n# changed\n")
    candidate = runpy.run_path(str(tmp_path / "devtools/auto_close.py"))
    with patch.object(subprocess, "Popen", side_effect=AssertionError("unexpected launch")):
        assert candidate["main"]() == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert pin in captured.err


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
