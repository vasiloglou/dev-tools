"""Offline contract for the installed supervisor. All private state belongs to the fixture."""
import importlib.util
import os
import fcntl
import json
import multiprocessing
from pathlib import Path
import re
import shutil
import sys

import pytest

from test_usage_controller import EDIT, ORIGINAL, PRIVATE, case, install_probe, review_attempts, schemas


PHASES = ["phase-1", "phase-2"]
PHASE_STAGES = ["prepare", "ready", "implementation", "gates", "diff", "refactoring",
                "attest", "record", "commit", "complete"]
CLOSE_STAGES = ["exit-gates", "close-review", "sweep", "close-ruling", "close-record", "close"]


def selection(scope="milestone", phase=None, **choices):
    roadmap = scope == "roadmap"
    verification = dict(native=True, capture=True, review=True, refactoring=True)
    return dict(scope=scope, milestone=None if roadmap else "fixture",
                phases=[phase] if roadmap else PHASES.copy(), phase=phase,
                provider="dvtm", harness="codex", verification=verification | choices)


class Supervisor:
    """The application supplies operations and observed state. It never selects a successor."""

    def __init__(self, case, selected):
        self.case = case
        self.selected = selected
        self.effects = []
        self.decisions = []
        self.completed = []
        self.closed = False
        self.repair = False
        self.recovery = False
        self.reconciled = True
        self.receipts = set()
        self.denied = None
        self.fail = {}
        self.repairs_requested = False

    def authorize(self, route, selected, unit, stage, work=None):
        assert route == self.case.route and selected == self.selected
        self.decisions.append((unit, stage))
        if work is not None:
            assert work == self.work(unit, stage)
        return (unit, stage) != self.denied

    def state(self):
        return dict(completed=self.completed.copy(), closed=self.closed,
                    repair=self.repair, recovery=self.recovery)

    def receipt(self, unit):
        return unit in self.receipts

    def reconcile(self, unit):
        return self.reconciled

    def work(self, unit, stage):
        roadmap = self.selected["scope"] == "roadmap"
        return dict(milestone="roadmap." + unit if roadmap else "fixture",
                    phase="phase-" + unit.split(".")[0] if roadmap else unit,
                    purpose="recovery" if stage == "recovery" else "implementation",
                    prompt=f"{PRIVATE} {stage} {unit}", files=[unit + ".txt"], reviews=0)

    def stage(self, stage, unit, proof=None):
        self.effects.append((unit, stage))
        if stage in self.fail:
            return self.fail[stage]
        if stage == "attest" and self.selected["verification"]["capture"]:
            row = review_attempts(self.case)[-1]
            assert proof == dict(journal=str(self.case.state / "implementation.json"),
                                 session=row["session"], completed=row["run"])
        if stage == "ordinary":
            (self.case.b / (unit + ".txt")).write_text(EDIT)
        if stage in {"gates", "affected-gates", "regression"}:
            assert (self.case.b / (unit + ".txt")).read_text() == EDIT
        if stage == "affected-gates":
            self.repair = False
        if stage in {"complete", "local-close"}:
            self.completed.append(unit)
            self.receipts.add(unit)
        if stage == "close":
            self.closed = True
            self.receipts.add(None)
        return True

    def review(self, stage, unit):
        assert stage in {"diff", "close-review"}
        self.effects.append((unit, stage))
        if stage == "diff":
            self.repair = self.repairs_requested
        return self.fail.get(stage, True)


def coordinator(case):
    advance = getattr(case.controller, "advance", None)
    assert callable(advance), "implement usage_controller.advance(route, selection, supervisor)"
    return advance


def setup_walk(case, monkeypatch, selected, *, qualified=True):
    advance = coordinator(case)
    supervisor = Supervisor(case, selected)
    case.route["timeout"] = 15
    case.route["reviews"] = 4
    if qualified:
        if selected["scope"] == "roadmap":
            unit = selected["phase"]
            case.drive(milestone="roadmap." + unit, phase="phase-" + unit.split(".")[0])
        else:
            case.drive()
    real_drive = case.controller.drive

    def observed(route, work, authorize, **kwargs):
        unit = work["milestone"].removeprefix("roadmap.") if selected["scope"] == "roadmap" else work["phase"]
        stage = "repair" if supervisor.repair else work["purpose"]
        assert work == supervisor.work(unit, stage)
        supervisor.effects.append((unit, stage))
        case.edit, case.edit_path = True, work["files"][0]
        result = real_drive(route, work, authorize, **kwargs)
        assert (case.b / case.edit_path).read_text() == EDIT
        return result

    monkeypatch.setattr(case.controller, "drive", observed)
    return supervisor, lambda: advance(case.route, selected, supervisor)


@pytest.fixture(params=["dvtm"])
def desktop_route(case, request, monkeypatch, capfd):
    side = request.param
    source = Path(__file__).resolve().parents[1] / "plugins" / side
    skills = Path(shutil.copytree(source, case.base / "installed")) / "skills"
    scripts = skills / "coders/scripts"
    for name in ("usage_accounting", "usage_capture", "usage_controller"):
        spec = importlib.util.spec_from_file_location(name, scripts / (name + ".py"))
        module = importlib.util.module_from_spec(spec)
        monkeypatch.setitem(sys.modules, name, module)
        spec.loader.exec_module(module)
    controller = case.controller
    for sibling in (controller, controller.capture, controller.history, controller.capture.history):
        assert Path(sibling.__file__).parent == scripts
    selected = selection("roadmap", "01.1", review=False, refactoring=False)
    selected["provider"] = side
    case.route.update(timeout=15, max_turns=2)
    host = Supervisor(case, selected)
    yield skills, host
    out, err = capfd.readouterr()
    case.verify_private([out, err])
    if (case.state / "controller.json").is_file():
        for row in review_attempts(case):
            for key in ("reservation", "session", "run", "turn"):
                if row.get(key):
                    assert row[key] not in out and row[key] not in err


def desktop_section(skills):
    guide = (skills / "coders/SKILL.md").read_text()
    section = re.search(r"^## From Codex Desktop[ \t]*\n(.*?)(?=^## |\Z)", guide, re.M | re.S)
    assert section
    return section[1]


def test_desktop_route_guide_example(supervised, case):
    skills, host = supervised
    assert "drive(" not in desktop_section(skills)
    run_example(skills, host)
    assert (case.b / "01.1.txt").read_text() == EDIT
    assert host.completed == ["01.1"]


@pytest.mark.parametrize("outcome", ["stable", "restart", "alternating", "denied", "account", "exhausted"])
def test_desktop_preflight_retry(case, desktop_route, outcome):
    _, host = desktop_route
    case.route["max_startups"] = 3 if outcome == "exhausted" else 4
    case.drive(milestone="roadmap.01.1", phase="phase-01")
    case.fault = "mcp-disabled"
    original = host.authorize

    def authorize(route, selected, unit, stage, work=None):
        if stage == "requalification":
            assert work["purpose"] == "qualification" and not work["files"]
            case.edit = False
            if outcome == "account":
                case.account = "other@example.invalid"
            if outcome == "alternating":
                case.fault = ""
            return outcome != "denied"
        if stage == "implementation":
            case.edit, case.edit_path = True, "01.1.txt"
        return original(route, selected, unit, stage, work)

    host.authorize = authorize
    if outcome == "restart":
        def refuse():
            with pytest.raises(case.controller.Blocked, match="registrations"):
                case.controller.drive(case.route, host.work("01.1", "implementation"), lambda *_: True)

        process = multiprocessing.get_context("fork").Process(target=refuse)
        process.start()
        process.join(20)
        assert process.exitcode == 0
    if outcome in ("stable", "restart"):
        assert case.controller.advance(case.route, host.selected, host) == {"status": "completed"}
        rows = review_attempts(case)
        assert [r["status"] for r in rows] == ["qualified", "refused", "qualified", "completed"]
        assert [r["charge"] for r in rows] == ["turn", "startup", "startup", "turn"]
        assert rows[1]["work_sha256"] == rows[2]["requalifies"] == rows[3]["work_sha256"]
        assert len(case.events("turn/start")) == 3 and (case.b / "01.1.txt").read_text() == EDIT
    else:
        with pytest.raises(case.controller.Blocked) as error:
            case.controller.advance(case.route, host.selected, host)
        if outcome == "alternating":
            assert "stabilize" in str(error.value) and "registrations" in str(error.value)
        assert len(case.events("turn/start")) == 1 and not host.completed


def test_desktop_route_measured(case, desktop_route):
    _, host = desktop_route
    target = case.b / "01.1.txt"
    target.write_text(ORIGINAL)
    qualified = case.drive(milestone="roadmap.01.1", phase="phase-01")
    assert qualified["status"] == "qualified"
    assert qualified["events"] == ["reserved", "entry", "stop", "completed"]
    assert not case.events("thread/start")[0]["params"]["dynamicTools"]
    assert not case.events("reply") and target.read_text() == case.target.read_text() == ORIGINAL
    case.verify_private(qualified)

    case.edit, case.edit_path = True, target.name
    report = case.controller.advance(case.route, host.selected, host)
    assert report == {"status": "completed"}
    assert host.completed == ["01.1"] and ("01.1", "implementation") in host.decisions
    assert [row["open"] for row in case.events("entry-at-peer")] == [True, True]
    reply, = case.events("reply")
    assert reply["open"] and reply["message"]["result"]["success"]
    assert target.read_text() == EDIT and case.target.read_text() == ORIGINAL
    assert host.effects == [("01.1", stage) for stage in
                            ("prepare", "ready", "gates", "regression", "attest", "local-close")]
    qual, row = review_attempts(case)
    assert (qual["status"], row["status"], row["milestone"], row["phase"]) == (
        "qualified", "completed", "roadmap.01.1", "phase-01")
    run, = json.loads((case.state / "implementation.json").read_bytes())["runs"]
    assert (run["id"], run["status"], run["measurement"]) == (row["run"], "completed", "observed")
    assert run["observations"]


@pytest.mark.parametrize("reason", ["unqualified", "revoked", "mismatched"])
def test_desktop_route_denied(case, desktop_route, monkeypatch, reason):
    _, host = desktop_route
    if reason != "unqualified":
        assert case.drive(milestone="roadmap.01.1", phase="phase-01")["status"] == "qualified"
    if reason == "mismatched":
        host.selected["provider"] = "dvtp" if host.selected["provider"] == "dvtm" else "dvtm"
    if reason == "revoked":
        original = host.authorize

        def authorize(*args):
            return original(*args) and len(case.events("entry-at-peer")) < 2

        monkeypatch.setattr(host, "authorize", authorize)
    case.edit, case.edit_path = True, "01.1.txt"
    with pytest.raises(case.controller.Blocked) as refused:
        case.controller.advance(case.route, host.selected, host)
    case.verify_private(str(refused.value))
    assert len(case.events("launch")) == {"unqualified": 0, "revoked": 2, "mismatched": 1}[reason]
    if reason == "revoked":
        assert [row["open"] for row in case.events("entry-at-peer")] == [True, True]
    assert not case.events("reply") and not host.completed
    assert not (case.b / case.edit_path).exists() and case.target.read_text() == ORIGINAL


def test_desktop_route_optional_declined(case, desktop_route):
    _, host = desktop_route
    host.selected["verification"]["capture"] = False
    report = case.controller.advance(case.route, host.selected, host)
    assert report == {"status": "completed"}
    assert host.completed == ["01.1"] and ("01.1", "ordinary") in host.effects
    assert not case.events("launch") and not list(case.state.iterdir())
    assert not list(Path(case.route["trace_root"]).iterdir())


def milestone_limits(**changes):
    return dict(milestone="fixture", plan_sha256="a" * 64, implementation=2, recovery=1, review=3,
                seconds=300, micro_usd=20, costs=dict(qualification=1, implementation=2, recovery=3, review=4)) | changes


def test_close_budget_startup_refusal(case):
    case.route.update(max_turns=2, max_startups=3, milestone_budget=milestone_limits(implementation=1, micro_usd=3))
    case.drive()
    case.fault = "mcp-disabled"
    with pytest.raises(case.controller.ConfigurationDrift):
        case.drive("implementation")
    assert case.controller.milestone_usage(case.route)["remaining"]["implementation"] == 1
    case.fault = ""
    assert case.drive("implementation")["status"] == "completed"
    used = case.controller.milestone_usage(case.route)["used"]
    assert used["implementation"] == 1 and used["micro_usd"] == 3


@pytest.mark.parametrize("changed", [False, True])
def test_close_budget_resume(case, monkeypatch, changed):
    case.route["milestone_budget"] = milestone_limits(review=1)
    supervisor, walk = setup_walk(case, monkeypatch, selection())
    supervisor.completed = PHASES.copy()
    supervisor.receipts.update(PHASES)
    supervisor.fail["sweep"] = False
    git = case.controller.history.git
    git(case.b, "add", "note.txt")
    git(case.b, "-c", "user.name=Fixture", "-c", "user.email=f@invalid", "commit", "-qm", "candidate")
    with pytest.raises(case.controller.Blocked, match="sweep"):
        walk()
    supervisor.fail.clear()
    supervisor.review_current = lambda stage, unit: True
    if changed:
        git(case.b, "-c", "user.name=Fixture", "-c", "user.email=f@invalid", "commit", "-qm", "fresh", "--allow-empty")
        with pytest.raises(case.controller.Blocked, match="review"):
            walk()
        assert not supervisor.closed
    else:
        assert walk()["status"] == "completed"
    assert supervisor.effects.count((None, "close-review")) == 1
    usage = case.controller.milestone_usage(case.route)
    assert usage["used"]["review"] == 1 and usage["remaining"]["review"] == 0
    assert usage["used"]["micro_usd"] == 5


@pytest.mark.parametrize("recovery", [0, 1])
def test_close_budget_evidence_only(case, monkeypatch, recovery):
    case.route["milestone_budget"] = milestone_limits(recovery=recovery)
    host, walk = setup_walk(case, monkeypatch, selection())
    host.completed = PHASES.copy()
    host.receipts.update(PHASES)
    review = host.review

    def correction(stage, unit):
        review(stage, unit)
        return "repair-evidence" if host.effects.count((None, "close-review")) == 1 else True

    host.review = correction
    if recovery:
        assert walk()["status"] == "completed"
        assert [stage for _, stage in host.effects] == ["plan", "exit-gates", "close-review",
                                                        "close-recovery", *CLOSE_STAGES]
    else:
        with pytest.raises(case.controller.Blocked, match="budget"):
            walk()
        assert not host.closed and host.effects[-1] == (None, "close-review")
    used = case.controller.milestone_usage(case.route)["used"]
    assert (used["review"], used["recovery"], used["micro_usd"]) == ((2, 1, 12) if recovery else (1, 0, 5))


def test_close_budget_expired_review_never_closes(case, monkeypatch):
    case.route["milestone_budget"] = milestone_limits()
    host, walk = setup_walk(case, monkeypatch, selection())
    host.completed = PHASES.copy()
    host.receipts.update(PHASES)

    def late_review(stage, unit):
        clock = case.controller.time
        expired = clock.time() + 301
        monkeypatch.setattr(clock, "time", lambda: expired)
        return True

    host.review = late_review
    with pytest.raises(case.controller.Blocked, match="budget"):
        walk()
    assert not host.closed and (None, "sweep") not in host.effects
    assert case.controller.milestone_usage(case.route)["used"]["review"] == 1


@pytest.mark.parametrize("limit", ["micro_usd", "seconds", "implementation", "recovery"])
def test_close_budget_bounds(case, monkeypatch, limit):
    from test_usage_controller import review_confirmation, review_settle

    case.route["milestone_budget"] = milestone_limits(**{limit: int(limit in ("micro_usd", "seconds"))})
    case.drive()
    if limit == "seconds":
        clock = case.controller.time
        expired = clock.time() + 5
        monkeypatch.setattr(clock, "time", lambda: expired)
    if limit == "recovery":
        case.fault = "unknown-dispatch"
        with pytest.raises(case.controller.Blocked):
            case.drive("implementation")
        review_settle(case, review_confirmation(case))
        case.fault = ""
    before = case.events("turn/start")
    with pytest.raises(case.controller.Blocked, match="budget"):
        case.drive("recovery" if limit == "recovery" else "implementation")
    case.route.pop("milestone_budget")
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    assert case.events("turn/start") == before


def test_progress_two_phases_and_close_once(case, monkeypatch):
    # The initiating chat resolves B while in A. Its supervisor enters B before advancing.
    monkeypatch.chdir(case.a)
    selected = selection()
    assert Path(case.route["repo"]) == case.b
    monkeypatch.chdir(case.b)
    supervisor, walk = setup_walk(case, monkeypatch, selected)
    case.route["max_turns"] = 3
    report = walk()
    case.verify_private(report)
    for row in review_attempts(case):
        assert all(row[field] not in json.dumps(report) for field in ("reservation", "run", "turn", "session"))
    expected = [(None, "plan")]
    for unit in PHASES:
        expected.extend((unit, stage) for stage in PHASE_STAGES)
    expected.extend((None, stage) for stage in CLOSE_STAGES)
    assert supervisor.effects == expected
    assert set(expected) <= set(supervisor.decisions)
    assert len(case.events("entry-at-peer")) == len(case.events("turn/start")) == 3
    assert all(event["open"] for event in case.events("entry-at-peer"))
    assert [r["status"] for r in review_attempts(case)] == ["qualified", "completed", "completed"]
    assert not list(case.a.glob("phase-*.txt"))
    case.verify_private(walk())
    assert supervisor.effects == expected and len(case.events("turn/start")) == 3


def test_progress_direct_resume_uses_prior_receipt(case, monkeypatch):
    supervisor, walk = setup_walk(case, monkeypatch, selection("direct", PHASES[1]))
    supervisor.completed.append(PHASES[0])
    with pytest.raises(case.controller.Blocked):
        walk()
    assert len(case.events("turn/start")) == 1 and not supervisor.effects
    supervisor.receipts.add(PHASES[0])
    walk()
    assert supervisor.effects == [(None, "plan")] + [(PHASES[1], s) for s in PHASE_STAGES]
    before = supervisor.effects.copy()
    walk()
    assert supervisor.effects == before and len(case.events("turn/start")) == 2


@pytest.mark.parametrize("unit", ["01", "02.1"])
@pytest.mark.parametrize("native,capture,review,refactor", [
    (False, False, False, False), (True, False, False, True),
    (True, False, True, False), (True, True, False, False), (True, True, True, True),
])
def test_progress_roadmap_selection(case, monkeypatch, unit, native, capture, review, refactor):
    selected = selection("roadmap", unit, native=native, capture=capture, review=review, refactoring=refactor)
    supervisor, walk = setup_walk(case, monkeypatch, selected, qualified=capture)
    walk()
    stages = ["prepare", "ready", "implementation" if capture else "ordinary", "gates"]
    if review:
        stages.append("diff")
    if refactor:
        stages.append("refactoring")
    stages += ["regression"] + (["attest"] if native else []) + ["local-close"]
    assert supervisor.effects == [(unit, s) for s in stages]
    before = supervisor.effects.copy()
    walk()
    assert supervisor.effects == before
    if capture:
        qual, row = review_attempts(case)
        assert (qual["status"], row["milestone"], row["phase"]) == (
            "qualified", "roadmap." + unit, "phase-" + unit.split(".")[0])
    else:
        assert not case.events("launch") and not list(case.state.iterdir())


@pytest.mark.parametrize("stage", ["prepare", "implementation", "gates", "diff", "refactoring",
                                   "record", "commit", "complete", *CLOSE_STAGES])
def test_progress_revocation_at_effect(case, monkeypatch, stage):
    supervisor, walk = setup_walk(case, monkeypatch, selection())
    unit = None if stage in CLOSE_STAGES else PHASES[1]
    supervisor.denied = unit, stage
    with pytest.raises(case.controller.Blocked) as refused:
        walk()
    case.verify_private(str(refused.value))
    boundary = getattr(refused.value, "stage", None)
    diagnostic = str(refused.value).lower().replace("-", " ")
    assert boundary == stage or stage.replace("-", " ") in diagnostic
    order = [(None, "plan")] + [(u, s) for u in PHASES for s in PHASE_STAGES]
    order += [(None, s) for s in CLOSE_STAGES]
    assert supervisor.effects == order[:order.index((unit, stage))]
    assert (unit, stage) in supervisor.decisions


@pytest.mark.parametrize("stage", ["ready", "gates", "diff", "commit", "close-ruling"])
def test_progress_truthy_effect_failure(case, monkeypatch, stage):
    supervisor, walk = setup_walk(case, monkeypatch, selection())
    supervisor.fail[stage] = 1
    with pytest.raises(case.controller.Blocked):
        walk()
    assert supervisor.effects[-1][1] == stage and not supervisor.closed
    if stage == "commit":
        supervisor.reconciled = False  # hand-off cannot establish whether commit took effect
        before = supervisor.effects.copy()
        with pytest.raises(case.controller.Blocked):
            walk()
        assert supervisor.effects == before and len(case.events("turn/start")) == 2


def test_progress_repair_is_new_measured_turn(case, monkeypatch):
    supervisor, walk = setup_walk(case, monkeypatch, selection("direct", PHASES[0]))
    supervisor.repairs_requested = True
    walk()
    expected = PHASE_STAGES.copy()
    expected[expected.index("refactoring"):expected.index("refactoring")] = ["repair", "affected-gates"]
    assert supervisor.effects == [(None, "plan")] + [(PHASES[0], s) for s in expected]
    rows = review_attempts(case)
    assert [r["status"] for r in rows] == ["qualified", "completed", "completed"]
    assert len({r["reservation"] for r in rows}) == 3


@pytest.mark.parametrize("damage", ["old-success", "open", "foreign-root", "wrong-unit", "review-role",
                                    "foreign-session", "superseded", "unobserved", "changed-work",
                                    "reused-reservation", "stale-activation"])
def test_progress_private_recheck_after_driver_returns(case, monkeypatch, damage):
    driver = case.controller.drive
    supervisor, walk = setup_walk(case, monkeypatch, selection())
    if damage in {"old-success", "reused-reservation"}:
        old = driver(case.route, supervisor.work(PHASES[0], "implementation"), lambda *_: True)
        old_row = review_attempts(case)[-1]
    real = case.controller.drive
    returned = []

    def damaged(route, work, authorize, **kwargs):
        if damage == "old-success":
            returned.append(old["status"])
            return old
        success = real(route, work, authorize, **kwargs)
        # Destroy only the evidence available to the independent supervisor.
        # The stopped driver's positive return has already been computed.
        journal = case.state / "implementation.json"
        state = json.loads(journal.read_bytes())
        run = state["runs"][-1]
        if damage in {"changed-work", "reused-reservation"}:
            path = case.state / "controller.json"
            book = json.loads(path.read_bytes())
            field, value = (("work_sha256", "0" * 64) if damage == "changed-work"
                            else ("reservation", old_row["reservation"]))
            book["attempts"][-1][field] = value
            path.write_text(json.dumps(book))
        elif damage == "stale-activation":
            for unit in reversed(PHASES):
                case.controller.capture.arm(journal, case.b, "fixture", unit, "implementation")
        else:
            foreign = case.controller.history.digest(str(case.a))
            field, value = {"open": ("status", "open"), "foreign-root": ("worktree", foreign),
                            "wrong-unit": ("phase", PHASES[1]), "review-role": ("role", "review"),
                            "foreign-session": ("session", "a" * 64), "superseded": ("status", "superseded"),
                            "unobserved": ("measurement", "unavailable")}[damage]
            run[field] = value
            journal.write_text(json.dumps(state))
        returned.append(success["status"])
        return success

    monkeypatch.setattr(case.controller, "drive", damaged)
    with pytest.raises(case.controller.Blocked) as refused:
        walk()
    case.verify_private(str(refused.value))
    assert returned == ["completed"]
    assert supervisor.effects[:3] == [(None, "plan"), (PHASES[0], "prepare"), (PHASES[0], "ready")]
    assert all(stage in {"plan", "prepare", "ready", "implementation"} for _, stage in supervisor.effects)
    assert not supervisor.completed and not supervisor.closed


@pytest.mark.parametrize("denial", ["manual", "missing-install", "wrong-provider", "review-unavailable",
                                    "exhausted", "different-checkout"])
def test_progress_admission_before_any_effect(case, monkeypatch, denial):
    supervisor, walk = setup_walk(case, monkeypatch, selection(), qualified=False)
    checks = []

    def authorize(route, selected, unit, stage, work=None):
        checks.append(stage)
        # Each dependency is established by the trusted host in its current intake.
        if denial == "different-checkout":
            return True
        if denial == "wrong-provider":
            return selected["provider"] == "dvtp"
        return {"manual": False, "missing-install": None, "exhausted": 0,
                "review-unavailable": "unknown"}[denial]

    supervisor.authorize = authorize
    if denial == "different-checkout":
        monkeypatch.chdir(case.a)
    with pytest.raises(case.controller.Blocked):
        walk()
    if denial != "different-checkout":
        assert checks
    assert not supervisor.effects and not case.events("launch")


def test_progress_review_gap_requires_reconciliation_and_fresh_recovery(case, monkeypatch):
    driver = case.controller.drive
    supervisor, walk = setup_walk(case, monkeypatch, selection("direct", PHASES[0]))
    case.fault = "interrupted"
    with pytest.raises(case.controller.Blocked):
        driver(case.route, supervisor.work(PHASES[0], "implementation"), lambda *_: True)
    assert review_attempts(case)[-1]["status"] == "gap"
    case.fault = ""
    supervisor.recovery = True
    supervisor.reconciled = False
    with pytest.raises(case.controller.Blocked):
        walk()
    assert not supervisor.effects and len(case.events("turn/start")) == 2
    supervisor.reconciled = True
    walk()
    assert supervisor.effects == [(None, "plan")] + [
        (PHASES[0], "recovery" if stage == "implementation" else stage) for stage in PHASE_STAGES]
    assert [r["status"] for r in review_attempts(case)] == ["qualified", "gap", "completed"]


def test_progress_nested_resume_skips_only_receipted_prefix(case, monkeypatch):
    supervisor, walk = setup_walk(case, monkeypatch, selection())
    supervisor.completed.append(PHASES[0])
    supervisor.receipts.add(PHASES[0])
    walk()
    assert supervisor.effects == ([(None, "plan")] + [(PHASES[1], s) for s in PHASE_STAGES]
                                  + [(None, s) for s in CLOSE_STAGES])
    assert len(case.events("turn/start")) == 2


@pytest.mark.parametrize("change", ["no-new-receipt", "eligibility-changed"])
def test_progress_success_from_operation_cannot_grant_successor(case, monkeypatch, change):
    supervisor, walk = setup_walk(case, monkeypatch, selection())
    stage = supervisor.stage

    def changed(name, unit, proof=None):
        result = stage(name, unit, proof)
        if name == "complete":
            if change == "no-new-receipt":
                supervisor.receipts.clear()
            else:
                supervisor.completed.clear()
        return result

    supervisor.stage = changed
    with pytest.raises(case.controller.Blocked):
        walk()
    assert len(case.events("turn/start")) == 2
    assert supervisor.effects[-1] == (PHASES[0], "complete")


def test_progress_cannot_delegate_measured_turn_to_claude(case, monkeypatch):
    selected = selection() | {"harness": "claude"}
    supervisor, walk = setup_walk(case, monkeypatch, selected, qualified=False)
    with pytest.raises(case.controller.Blocked):
        walk()
    assert not supervisor.effects and not case.events("launch")


@pytest.mark.parametrize("field,value", [("milestone", "other"), ("phase", "phase-2"), ("purpose", "qualification")])
def test_progress_work_cannot_replace_selected_unit(case, monkeypatch, field, value):
    supervisor, walk = setup_walk(case, monkeypatch, selection("direct", PHASES[0]))
    work = supervisor.work
    supervisor.work = lambda unit, stage: work(unit, stage) | {field: value}
    with pytest.raises(case.controller.Blocked):
        walk()
    assert len(case.events("launch")) == 1
    assert (PHASES[0], "implementation") not in supervisor.effects
    assert not supervisor.receipts


def test_progress_authorize_exact_work_again_at_edit(case, monkeypatch):
    supervisor, walk = setup_walk(case, monkeypatch, selection("direct", PHASES[0]))
    original = supervisor.authorize
    checked = []

    def revoke(route, selected, unit, stage, work=None):
        if stage == "implementation" and work is not None:
            checked.append(work.copy())
            if len(case.events("entry-at-peer")) == 2:
                return False
        return original(route, selected, unit, stage, work)

    supervisor.authorize = revoke
    with pytest.raises(case.controller.Blocked):
        walk()
    assert checked and all(work == supervisor.work(PHASES[0], "implementation") for work in checked)
    assert len(case.events("turn/start")) == 2 and not (case.b / "phase-1.txt").exists()
    assert not supervisor.receipts and (PHASES[0], "gates") not in supervisor.effects


def test_progress_handoff_cannot_widen_saved_roadmap_selection(case, monkeypatch):
    saved = selection("roadmap", "02.1", native=True, capture=False, review=False, refactoring=False)
    supervisor, walk = setup_walk(case, monkeypatch, saved, qualified=False)
    supervisor.fail["ready"] = False
    with pytest.raises(case.controller.Blocked):
        walk()
    before = supervisor.effects.copy()
    assert before == [("02.1", "prepare"), ("02.1", "ready")]
    supervisor.fail.clear()
    requested = saved | {"verification": saved["verification"] | {"capture": True, "review": True}}
    supervisor.authorize = lambda route, selected, unit, stage, work=None: selected == saved
    with pytest.raises(case.controller.Blocked):
        coordinator(case)(case.route, requested, supervisor)
    assert supervisor.effects == before and not case.events("launch") and not list(case.state.iterdir())


def test_ordinary_milestone_keeps_measured_reviewed_work(case, monkeypatch):
    selected = selection("direct", PHASES[0], native=False)
    supervisor, walk = setup_walk(case, monkeypatch, selected)
    walk()
    assert supervisor.effects == [(None, "plan")] + [
        (PHASES[0], stage) for stage in PHASE_STAGES if stage != "attest"]
    assert review_attempts(case)[-1]["status"] == "completed"


@pytest.mark.parametrize("harness", ["codex", "claude"])
def test_ordinary_roadmap_both_clients(case, monkeypatch, harness):
    selected = selection("roadmap", "02.1", native=False, capture=False, review=False, refactoring=False)
    selected["harness"] = harness
    supervisor, walk = setup_walk(case, monkeypatch, selected, qualified=False)
    assert walk() == {"status": "completed"}
    assert [stage for _, stage in supervisor.effects] == [
        "prepare", "ready", "ordinary", "gates", "regression", "local-close"]
    assert not case.events("launch") and not list(case.state.iterdir())


@pytest.mark.parametrize("damage", ["work", "selection", "source", "route", "reconcile"])
def test_progress_recheck_measured_runway(case, monkeypatch, damage):
    selected = selection("direct", PHASES[0])
    supervisor, walk = setup_walk(case, monkeypatch, selected)

    def authorize(route, selection, unit, stage, work=None):
        if stage == "implementation":
            if damage == "work":
                work["files"].append("extra.txt")
            elif damage == "source":
                selected["phases"].append("phase-3")
            elif damage == "selection":
                selection["verification"]["review"] = 1
            elif damage == "route":
                route["max_turns"] += 1
            else:
                supervisor.reconciled = False
        return True

    supervisor.authorize = authorize
    with pytest.raises(case.controller.Blocked):
        walk()
    assert len(case.events("launch")) == 1 and not supervisor.completed
    assert (PHASES[0], "implementation") not in supervisor.effects


@pytest.mark.parametrize("receipt", [True, None, 0, "unknown"])
def test_progress_unverified_receipt_before_first_effect(case, monkeypatch, receipt):
    supervisor, walk = setup_walk(case, monkeypatch, selection())
    supervisor.receipt = lambda unit: receipt if unit == PHASES[1] else False
    with pytest.raises(case.controller.Blocked):
        walk()
    assert not supervisor.effects and len(case.events("launch")) == 1


def test_attest_cannot_substitute_an_unverified_proof(case, monkeypatch):
    supervisor, walk = setup_walk(case, monkeypatch, selection("direct", PHASES[0]))
    stage = supervisor.stage

    def replace_proof(name, unit, proof=None):
        result = stage(name, unit, proof)
        if name == "attest":
            proof["completed"] = "previous"
        return result

    supervisor.stage = replace_proof
    with pytest.raises(case.controller.Blocked):
        walk()
    assert supervisor.effects[-1] == (PHASES[0], "attest")
    assert not supervisor.receipts


def test_ordinary_record_rechecks_binding_after_review(case, monkeypatch):
    selected = selection("direct", PHASES[0], native=False)
    supervisor, walk = setup_walk(case, monkeypatch, selected)
    stage = supervisor.stage

    def change_binding(name, unit, proof=None):
        result = stage(name, unit, proof)
        if name == "refactoring":
            case.controller.capture.arm(case.state / "implementation.json", case.b,
                                        "fixture", PHASES[1], "implementation")
        return result

    supervisor.stage = change_binding
    with pytest.raises(case.controller.Blocked):
        walk()
    assert supervisor.effects[-1] == (PHASES[0], "refactoring")
    assert not supervisor.receipts


@pytest.mark.parametrize("checkpoint", ["closed", "direct-complete", "plan", "both", "ordinary-recovery"])
def test_review3_pending_flags_before_first_effect(case, monkeypatch, checkpoint):
    selected = selection("direct", PHASES[0]) if checkpoint == "direct-complete" else selection()
    if checkpoint == "ordinary-recovery":
        selected = selection("roadmap", "02.1", capture=False)
    driver = case.controller.drive
    host, walk = setup_walk(case, monkeypatch, selected, qualified=checkpoint in {"plan", "both"})
    if checkpoint in {"closed", "direct-complete"}:
        host.completed = selected["phases"].copy()
        host.receipts.update(host.completed)
        if checkpoint == "closed":
            host.closed = True
            host.receipts.add(None)
    host.recovery = checkpoint in {"both", "ordinary-recovery"}
    host.repair = checkpoint != "ordinary-recovery"
    if checkpoint == "both":
        case.fault = "interrupted"
        with pytest.raises(case.controller.Blocked):
            driver(case.route, host.work(PHASES[0], "implementation"), lambda *_: True)
        case.fault = ""
    launches = len(case.events("launch"))
    with pytest.raises(case.controller.Blocked):
        walk()
    assert not host.effects
    assert len(case.events("launch")) == launches


@pytest.mark.parametrize("callback,flag", [
    ("diff", "both"), ("refactoring", "repair"), ("regression", "repair"),
    ("authorize", "repair"), ("receipt", "repair"), ("close-review", "repair"),
])
def test_review3_findings_stop_dependent_effect(case, monkeypatch, callback, flag):
    close = callback == "close-review"
    selected = selection() if close else selection("roadmap", "02.1", capture=False,
                                                  review=callback in {"diff", "refactoring"})
    host, walk = setup_walk(case, monkeypatch, selected, qualified=False)
    if close:
        host.completed = PHASES.copy()
        host.receipts.update(PHASES)
    name = ("review" if callback in {"diff", "close-review"} else callback
            if callback in {"authorize", "receipt"} else "stage")
    original = getattr(host, name)
    at_change = []

    def changed(*args):
        result = original(*args)
        if not at_change and (args[0] == callback or callback == "authorize" and args[3] == "ordinary"
                              or callback == "receipt" and args[0] is None and host.completed):
            host.repair = True
            host.recovery = flag == "both"
            at_change.append(host.effects.copy())
        return result

    monkeypatch.setattr(host, name, changed)
    with pytest.raises(case.controller.Blocked):
        walk()
    assert at_change == [host.effects]
    assert not case.events("launch") and not host.closed


@pytest.mark.parametrize("capture,damage", [
    (True, "extra"), (True, "partial"), (True, "wrong-type"), (True, "padded"),
    (True, "noncanonical"), (False, "extra"), (False, "partial"), (False, "wrong-type"),
    (False, "noncanonical"), (False, "minimal-extra"),
])
def test_review3_route_rejected_before_callbacks(case, monkeypatch, capture, damage):
    selected = selection("roadmap", "02.1", capture=capture)
    host, walk = setup_walk(case, monkeypatch, selected, qualified=False)
    route = case.route
    if damage in {"partial", "minimal-extra"}:
        for key in list(route.keys() - {"repo", "branch", "version"}):
            del route[key]
    if damage in {"extra", "minimal-extra"}:
        route["unexpected"] = True
    elif damage == "wrong-type":
        route["reviews"] = True
    elif damage == "padded":
        route["state"] += " "
    elif damage == "noncanonical":
        route["repo"] += "/."
    calls = []

    def callback(*args):
        calls.append(True)
        return True

    for name in ("authorize", "state", "work", "reconcile", "stage", "review", "receipt"):
        monkeypatch.setattr(host, name, callback)
    with pytest.raises(case.controller.Blocked):
        walk()
    assert not calls and not list(case.state.iterdir()) and not case.events("launch")


def test_review3_unknown_state_field(case, monkeypatch):
    host, walk = setup_walk(case, monkeypatch, selection("roadmap", "01", capture=False), qualified=False)
    read = host.state
    host.state = lambda: read() | {"finding": True}
    with pytest.raises(case.controller.Blocked):
        walk()
    assert not host.effects and not case.events("launch")


@pytest.mark.parametrize("checkpoint", ["new", "phases-complete", "closed"])
def test_review3_close_reconciliation_boundary(case, monkeypatch, checkpoint):
    host, walk = setup_walk(case, monkeypatch, selection(), qualified=checkpoint == "new")
    if checkpoint == "closed":
        host.closed = True
        host.receipts.add(None)
    if checkpoint != "new":
        host.completed = PHASES.copy()
        host.receipts.update(PHASES)
    host.reconcile = lambda unit: unit is not None
    with pytest.raises(case.controller.Blocked, match="close-reconciliation"):
        walk()
    assert host.completed == PHASES and host.closed is (checkpoint == "closed")
    assert not any(stage in CLOSE_STAGES for _, stage in host.effects)


@pytest.mark.parametrize("damage", ["opposite", "missing", "swapped", "foreign-repository", "symlink"])
def test_review3_installed_manifest_even_at_renamed_root(case, monkeypatch, damage):
    import shutil

    root = Path(__file__).resolve().parents[1] / "plugins"
    install = case.base / "explicit installation"
    shutil.copytree(root / "dvtm", install)
    manifest = install / ".claude-plugin/plugin.json"
    selected = selection("roadmap", "02.1", capture=False)
    host, walk = setup_walk(case, monkeypatch, selected, qualified=False)
    monkeypatch.setattr(case.controller, "__file__", str(install / "skills/coders/scripts/usage_controller.py"))
    assert walk() == {"status": "completed"}
    before = host.decisions.copy()
    if damage in {"opposite", "swapped"}:
        selected["provider"] = "dvtp"
    if damage == "swapped":
        shutil.copyfile(root / "dvtp/.claude-plugin/plugin.json", manifest)
    elif damage == "missing":
        manifest.unlink()
    elif damage == "symlink":
        manifest.unlink()
        manifest.symlink_to(root / "dvtm/.claude-plugin/plugin.json")
    elif damage == "foreign-repository":
        manifest.write_text(json.dumps(json.loads(manifest.read_bytes()) | {"repository": "foreign"}))
    with pytest.raises(case.controller.Blocked):
        walk()
    assert host.decisions == before and not case.events("launch")


@pytest.mark.parametrize("fault", ["changed", "protocol", "host", "mcp-reordered", "mcp-changed",
                                   "unknown-effective", "changed-stage"])
def test_codex_compatibility_diagnostics(case, monkeypatch, fault):
    from test_usage_controller import omit_thread, schemas

    case.fault = "mcp-disabled"
    host, run = setup_walk(case, monkeypatch, selection("direct", "phase-1"))
    cli = Path(case.route["executable"]).resolve()
    message = "Progress pending at implementation. Reconcile the checkpoint and current authority."
    if fault == "changed":
        cli.write_text(cli.read_text() + "\n")
        message = "Qualify the changed Codex route."
    elif fault == "protocol":
        documents = schemas("0.177.4")
        omit_thread(documents)
        cli.with_suffix(".json").write_text(json.dumps(documents))
        message = "Unsupported Codex turn event format."
    elif fault == "host":
        def unavailable(*args):
            raise ValueError(PRIVATE)
        host.work = unavailable
    else:
        case.fault = fault
    if fault == "mcp-reordered":
        assert run()["status"] == "completed"
        return
    with pytest.raises(case.controller.Blocked) as error:
        run()
    if fault == "mcp-changed":
        assert "Configuration drift" in str(error.value)
    else:
        assert str(error.value) == message
    case.verify_private(str(error.value))
    assert len(case.events("turn/start")) == 1
    assert not any(stage == "requalification" for _, stage in host.decisions)


def test_route_refusal_preserves_retry(case, desktop_route):
    _, host = desktop_route
    case.route["max_startups"] = 5
    case.drive(milestone="roadmap.01.1", phase="phase-01")
    case.fault = "mcp-disabled"
    link = Path(case.route["executable"])
    cli = link.resolve()
    other = shutil.copy2(cli, cli.with_name("other"))
    decisions = []

    def authorize(route, selected, unit, stage, work=None):
        case.edit, case.edit_path = stage == "implementation", "01.1.txt"
        if stage == "requalification":
            decisions.append(stage)
            if len(decisions) == 3:
                link.unlink()
                link.symlink_to(other)
        return True

    host.authorize = authorize
    with pytest.raises(case.controller.Blocked, match="Qualify the changed Codex route"):
        case.controller.advance(case.route, host.selected, host)
    assert [r["status"] for r in review_attempts(case)] == ["qualified", "refused", "refused"]
    assert len(case.events("turn/start")) == 1
    link.unlink()
    link.symlink_to(cli)
    assert case.controller.advance(case.route, host.selected, host) == {"status": "completed"}
    rows = review_attempts(case)
    assert [r["charge"] for r in rows] == ["turn", "startup", "startup", "startup", "turn"]
    assert rows[1]["work_sha256"] == rows[3]["requalifies"] == rows[4]["work_sha256"]
    assert len(case.events("turn/start")) == 3


class AutomaticSupervisor(Supervisor):
    def __init__(self, case, selected):
        super().__init__(case, selected)
        self.reports = []
        self.case.edit_path = "01.1.txt"
        self.case.identity = dict(automatic=True)

    def preview_work(self, unit, stage):
        return self.work(unit, stage)

    def qualification_status(self, outcome, reason):
        self.reports.append((outcome, reason))

    def authorize_clear(self, route, stage):
        return route == self.case.route and stage in ("discovery", "clear-qualification")

    def authorize(self, route, selected, unit, stage, work=None):
        if stage in ("qualification", "requalification"):
            assert work == dict(self.preview_work(unit, "implementation"), purpose="qualification",
                                files=[], prompt="Reply ready without editing.")
            self.decisions.append((unit, stage))
            return self.denied != (unit, stage)
        return super().authorize(route, selected, unit, stage, work)


@pytest.fixture
def supervised(case, desktop_route, monkeypatch):
    skills, host = desktop_route
    monkeypatch.setattr(case.controller, "qualification_root", lambda: case.base / "proofs", raising=False)
    case.route.update(version="0.179.0", timeout=30)
    install_probe(Path(case.route["executable"]).resolve(), "0.179.0", schemas("0.179.0"))
    return skills, AutomaticSupervisor(case, host.selected)


def child_check(action, *args):
    # Never send a child's private traceback to the public streams.
    try:
        action(*args)
    except (Exception, pytest.fail.Exception) as exc:
        raise SystemExit(getattr(exc, 'reason', type(exc).__name__)) from None


def run_example(skills, host):
    snippet, = re.findall(r"^```python\n(.*?)^```$", desktop_section(skills), re.M | re.S)
    env = dict(route=host.case.route, selection=host.selected,
               installed_provider=host.selected["provider"], supervisor=host,
               authorize_turn=lambda *_: pytest.fail("unexpected manual qualification"))
    exec(compile(snippet, "Desktop example", "exec"), env)
    assert env["result"] == {"status": "completed"}


def new_ledger(case, name, turns=1):
    case.state = case.base / name
    case.state.mkdir(mode=0o700)
    case.route.update(state=str(case.state), max_turns=turns)


@pytest.mark.parametrize("split", [True, False])
def test_qualification_reuse(case, supervised, split, monkeypatch):
    skills, host = supervised
    if split:
        case.route["max_startups"] = 2
    def other_provider():
        provider = "dvtp" if host.selected["provider"] == "dvtm" else "dvtm"
        source = Path(__file__).resolve().parents[1] / "plugins" / provider
        other = Path(shutil.copytree(source, case.base / "other-provider")) / "skills"
        for name in ("usage_accounting", "usage_capture", "usage_controller"):
            spec = importlib.util.spec_from_file_location(name, other / "coders/scripts" / (name + ".py"))
            module = importlib.util.module_from_spec(spec)
            sys.modules[name] = module
            spec.loader.exec_module(module)
        case.controller.qualification_root = lambda: case.base / "proofs"
        host.selected["provider"] = provider
        run_example(other, host)

    first = multiprocessing.get_context("fork").Process(target=child_check, args=(other_provider,))
    first.start()
    first.join(25)
    assert first.exitcode == 0
    rows = review_attempts(case)
    assert [r["status"] for r in rows] == ["qualified", "completed"]
    assert [r["charge"] for r in rows] == ["turn", "turn"]
    assert (case.b / "01.1.txt").read_text() == EDIT
    new_ledger(case, "branch-two")
    case.b = case.a
    case.route.update(repo=str(case.b), branch="base")
    monkeypatch.chdir(case.b)
    case.target = case.b / "note.txt"
    case.target.write_text(ORIGINAL)
    if split:
        case.route["max_startups"] = 1
    host.denied = ("01.1", "qualification")
    run_example(skills, host)
    row, = review_attempts(case)
    assert row["status"] == "completed" and row["charge"] == "turn"
    assert len({r["session"] for r in [*rows, row]}) == 3
    assert len(case.events("turn/start")) == 3 and len(case.events("launch")) == 3
    assert [bool(r["params"]["dynamicTools"]) for r in case.events("thread/start")] == [False, True, True]
    assert host.reports == [("reused", "match")]
    assert not (case.state / "qualification.json").exists()
    assert (case.b / "01.1.txt").read_text() == EDIT


def test_qualification_authority(case, supervised):
    _, host = supervised
    case.route.update(max_turns=1, max_startups=1)
    with pytest.raises(case.controller.Blocked):
        coordinator(case)(case.route, host.selected, host)
    assert not host.effects and not case.events("turn/start")
    row, = review_attempts(case)
    assert (row["status"], row["charge"]) == ("refused", "startup")
    assert host.reports == [("blocked", "capacity")]


@pytest.mark.parametrize("field,value", [("user", None), ("user", ""), ("workspace", None),
                                         ("workspace", " "), ("workspace", 12), ("user", [PRIVATE])])
def test_qualification_identity(case, supervised, field, value):
    _, host = supervised
    case.identity[field] = value
    with pytest.raises(case.controller.Blocked):
        coordinator(case)(case.route, host.selected, host)
    assert host.reports == [("blocked", "identity")]
    assert not host.effects and not case.events("turn/start")


@pytest.mark.parametrize("split", [True, False])
def test_qualification_status(case, supervised, split):
    _, host = supervised
    assert coordinator(case)(case.route, host.selected, host) == {"status": "completed"}
    assert host.reports == [("performed", "first-use")]
    new_ledger(case, "clear")
    if split:
        case.route["max_startups"] = 1
    assert case.controller.clear_qualification(case.route, host) == {"status": "cleared"}
    row, = review_attempts(case)
    assert (row["status"], row["charge"]) == ("cleared", "startup" if split else "turn")
    assert "journal" not in row and len(case.events("turn/start")) == 2
    case.verify_private(host.reports)


def test_qualification_concurrency(case, supervised):
    _, host = supervised
    ctx = multiprocessing.get_context("fork")
    barrier = ctx.Barrier(2)

    def start(name):
        new_ledger(case, name, 2)
        barrier.wait(timeout=10)
        assert coordinator(case)(case.route, host.selected, host) == {"status": "completed"}

    jobs = [ctx.Process(target=child_check, args=(start, name)) for name in ("left", "right")]
    for job in jobs:
        job.start()
    for job in jobs:
        job.join(timeout=25)
        assert job.exitcode == 0
    assert len(case.events("turn/start")) == 3
    assert sum(not r["params"]["dynamicTools"] for r in case.events("thread/start")) == 1


def resume_auto(case, host, name, turns=1):
    new_ledger(case, name, turns)
    return AutomaticSupervisor(case, host.selected)


def auto_run(case, host):
    assert coordinator(case)(case.route, host.selected, host) == {"status": "completed"}


def auto_stop(case, host):
    with pytest.raises(case.controller.Blocked) as caught:
        coordinator(case)(case.route, host.selected, host)
    case.verify_private([str(caught.value), host.reports])


def test_qualification_versions(case, supervised):
    _, host = supervised
    auto_run(case, host)
    auto_run(case, host)  # A receipted phase never rediscovers.
    assert len(case.events("launch")) == 2
    auto_stop(case, AutomaticSupervisor(case, host.selected))
    assert len(case.events("launch")) == 2
    for field in ("user", "workspace", "model"):
        host = resume_auto(case, host, field)
        if field == "model":
            case.route[field] += "-new"
        else:
            case.identity[field] = PRIVATE
        auto_stop(case, host)
        assert host.reports == [("blocked", "capacity")]
    case.route["model"] = case.route["model"].removesuffix("-new")
    host = resume_auto(case, host, "same")
    auto_run(case, host)
    assert host.reports == [("reused", "match")]
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    new_ledger(case, "manual", 2)
    with pytest.raises(case.controller.Blocked):
        case.drive("implementation")
    assert len(case.events("turn/start")) == 3
    case.route.update(version="0.177.4")
    install_probe(Path(case.route["executable"]).resolve(), "0.177.4", schemas("0.177.4"))
    host = resume_auto(case, host, "version")
    auto_stop(case, host)
    assert host.reports == [("blocked", "capacity")]


def test_qualification_variants(case, supervised):
    _, host = supervised
    case.fault = "mcp-disabled"
    auto_run(case, host)
    case.route["max_startups"] = 3
    case.fault = "mcp-changed"
    host = resume_auto(case, host, "other")
    auto_run(case, host)
    assert [(r["status"], r["charge"]) for r in review_attempts(case)] == [
        ("refused", "startup"), ("qualified", "startup"), ("completed", "turn")]
    assert host.reports == [("invalidated", "inventory"), ("performed", "inventory")]
    case.fault = "mcp-reordered"
    host = resume_auto(case, host, "return")
    auto_run(case, host)
    assert host.reports == [("reused", "match")]
    assert len(case.events("turn/start")) == 5


@pytest.mark.parametrize("fault", ["failed", "header-version", "no-observation", "trace-model",
                                   "network", "early-edit", "unknown-dispatch"])
def test_qualification_withheld(case, supervised, fault):
    _, host = supervised
    case.fault = fault
    auto_stop(case, host)
    assert not host.effects and not (case.b / "01.1.txt").exists()
    attempts = len(case.events("turn/start"))
    case.fault = ""
    host = resume_auto(case, host, "later")
    auto_stop(case, host)
    assert not host.effects and len(case.events("turn/start")) == attempts
    assert host.reports[-1] in (("blocked", "pending"), ("blocked", "capacity"))


def test_qualification_storage(case, supervised):
    _, host = supervised
    auto_run(case, host)
    root = case.base / "proofs"
    data, = root.glob("*.json")
    original = data.read_bytes()
    case.verify_private(original.decode())
    for i, damage in enumerate(("permissive", "link", "shared", "tag", "missing")):
        saved = case.base / "old"
        data.rename(saved)
        if damage == "permissive":
            data.write_bytes(original)
            data.chmod(0o644)
        elif damage == "link":
            data.symlink_to(saved)
        elif damage == "shared":
            os.link(saved, data)
        elif damage == "tag":
            data.write_bytes(original.replace(b'"tag"', b'"bad"'))
            data.chmod(0o600)
        host = resume_auto(case, host, f"damage-{i}", 2)
        auto_stop(case, host)
        assert not host.effects and len(case.events("turn/start")) == 2
        data.unlink(missing_ok=True)
        saved.rename(data)
    host = resume_auto(case, host, "restored")
    auto_run(case, host)
    assert host.reports == [("reused", "match")]


@pytest.mark.parametrize("split", [True, False])
def test_qualification_wait_deadline(case, supervised, split):
    _, host = supervised
    auto_run(case, host)
    lock, = [p for p in (case.base / "proofs").glob("*.lock") if p.name != "init.lock"]
    host = resume_auto(case, host, "wait")
    case.route["timeout"] = 3
    if split:
        case.route["max_startups"] = 1
    with lock.open("r+") as fd:
        fcntl.flock(fd, fcntl.LOCK_EX)
        auto_stop(case, host)
    row, = review_attempts(case)
    assert (row["status"], row["charge"]) == ("refused", "startup" if split else "turn")
    assert host.reports == [("blocked", "timeout")] and len(case.events("turn/start")) == 2


def test_qualification_clear_during_prepare(case, supervised, monkeypatch):
    _, host = supervised
    auto_run(case, host)
    host = resume_auto(case, host, "wait")
    stage = host.stage

    def clear(effect, unit, proof=None):
        if effect == "prepare":
            state = case.base / "clear"
            state.mkdir(mode=0o700)
            change = dict(case.route, state=str(state))
            monkeypatch.setattr(host, "authorize_clear", lambda route, _: route == change)
            assert case.controller.clear_qualification(change, host) == {"status": "cleared"}
        return stage(effect, unit, proof)

    monkeypatch.setattr(host, "stage", clear)
    auto_stop(case, host)
    row, = review_attempts(case)
    assert row["status"] == "refused" and len(case.events("turn/start")) == 2
    host = resume_auto(case, host, "after", 2)
    auto_run(case, host)
    assert host.reports == [("performed", "cleared")]


@pytest.mark.parametrize("where", ["discovery", "production", "submitted", "published-local"])
def test_qualification_crash(case, supervised, where):
    _, host = supervised
    case.route.update(max_turns=4)
    api = case.controller

    def crash():
        if where == "discovery":
            case.fault = "crash-at-launch"
        elif where == "production":
            api.Admission.measured = lambda *a, **kw: os._exit(23)
        elif where == "submitted":
            original = api.capture.hook

            def stop(journal, client, event, root):
                if event["hook_event_name"] == "Stop":
                    os._exit(23)
                return original(journal, client, event, root)

            api.capture.hook = stop
        else:
            api.publish_qualification = lambda *a, **kw: os._exit(23)
        auto_run(case, host)

    process = multiprocessing.get_context("fork").Process(target=child_check, args=(crash,))
    process.start()
    process.join(35)
    assert process.exitcode == 23
    state = case.state
    original_route = case.route.copy()
    if where == "discovery":
        auto_stop(case, host)
        assert not case.events("turn/start") and host.reports[-1] == ("blocked", "pending")
        from test_usage_controller import review_confirmation, review_settle
        review_settle(case, review_confirmation(case), milestone="roadmap.01.1", phase="phase-01")
        auto_run(case, host)
        assert review_attempts(case)[0]["discovery_audit"]["attempt"] == 1
        return
    host = resume_auto(case, host, "other", 2)
    auto_stop(case, host)
    assert host.reports == [("blocked", "pending")]
    assert len(case.events("turn/start")) == int(where != "production")
    if where == "published-local":
        case.state, case.route = state, original_route
        auto_run(case, host)
        assert [r["status"] for r in review_attempts(case)] == ["qualified", "completed"]
        assert len(case.events("turn/start")) == 2


@pytest.mark.parametrize("changed", ["binary", "policy", "plan", "routing"])
def test_qualification_binding(case, supervised, changed, monkeypatch):
    _, host = supervised
    auto_run(case, host)
    host = resume_auto(case, host, changed, 2)
    if changed == "binary":
        with Path(case.route["executable"]).open("a") as stream:
            stream.write("\n# newly installed binary\n")
    elif changed == "policy":
        api = case.controller
        monkeypatch.setattr(api, "LOCAL_FEATURES", api.LOCAL_FEATURES - {"credential_masking"})
    elif changed == "plan":
        case.identity.update(plan="plus")
    else:
        case.identity.update(routing="us")
    auto_run(case, host)
    assert host.reports == [("invalidated", "binding"), ("performed", "binding")]
    assert len(case.events("turn/start")) == 4


@pytest.mark.parametrize("point", [2, 3, 4, 5])
def test_qualification_peer_switch(case, supervised, point):
    _, host = supervised
    case.identity.update(switch=point)
    auto_stop(case, host)
    assert not host.effects and len(case.events("turn/start")) == int(point >= 4)
    assert host.reports == [("blocked", "identity")]
    host = resume_auto(case, host, "next")
    auto_stop(case, host)
    assert not host.effects and len(case.events("turn/start")) == int(point >= 4)


def test_qualification_retry_limit(case, supervised, monkeypatch):
    _, host = supervised
    auto_run(case, host)
    host = resume_auto(case, host, "drift")
    case.fault = "live-features"
    case.route.update(max_startups=6)
    host.denied = ("01.1", "requalification")
    auto_stop(case, host)
    assert not host.effects and len(case.events("turn/start")) == 2
    host.denied = None
    real = host.qualification_status

    def changed(outcome, reason):
        real(outcome, reason)
        if (outcome, reason) == ("performed", "inventory"):
            case.fault = "mcp-disabled"

    monkeypatch.setattr(host, "qualification_status", changed)
    auto_stop(case, host)
    auto_stop(case, host)
    assert not host.effects and len(case.events("turn/start")) == 3
    assert sum("requalifies" in row for row in review_attempts(case)) == 1


def test_qualification_budget(case, supervised):
    _, host = supervised
    host.selected = dict(selection("direct", "phase-1"), provider=host.selected["provider"])
    case.route.update(milestone_budget=milestone_limits(micro_usd=2), reviews=3, max_startups=3)
    auto_stop(case, host)
    assert host.reports == [("blocked", "capacity")]
    assert not host.effects and not case.events("turn/start")
    assert case.controller.milestone_usage(case.route)["used"]["micro_usd"] == 0


def test_qualification_private_record(case, supervised):
    _, host = supervised
    auto_run(case, host)
    api = case.controller
    root = case.base / "proofs"
    key = (root / "key").read_bytes()
    record, = root.glob("*.json")
    data = json.loads(record.read_bytes())
    combo = data["combination"]
    plain = api.read_qualification(record.read_bytes(), combo, key=key)
    for damage in (dict(version=True), dict(generation=0), dict(extra=True),
                   dict(variants=plain["variants"] * 2), dict(producer="invalid"),
                   dict(variants=[dict(plain["variants"][0], observations=False)])):
        value = plain | damage
        raw = api.history.serialize(dict(value, tag=api.sealed(key, "record", value)))
        with pytest.raises(api.Blocked):
            api.read_qualification(raw, combo, key=key)
    for raw in (b"{", b'{"version":1,' + record.read_bytes()[1:],
                api.history.serialize(dict(data, tag="a" * 64)), b"x" * (api.MAX_PROOF + 1)):
        with pytest.raises((api.Blocked, ValueError)):
            api.read_qualification(raw, combo, key=key)

def test_bound_recovery(case, supervised):
    _, host = supervised
    case.route.update(max_turns=4)
    case.fault = "failed"
    auto_stop(case, host)
    assert review_attempts(case)[-1]["status"] == "gap"
    case.fault = ""
    host.recovery = True
    auto_run(case, host)
    assert [r["status"] for r in review_attempts(case)] == ["gap", "qualified", "completed"]


def test_work_recovery(case, supervised, monkeypatch):
    _, host = supervised
    case.route.update(max_turns=4)
    notice = host.qualification_status

    def fail_work(outcome, reason):
        notice(outcome, reason)
        if outcome == "performed":
            case.fault = "failed"

    monkeypatch.setattr(host, "qualification_status", fail_work)
    auto_stop(case, host)
    assert review_attempts(case)[-1]["status"] == "gap"
    case.fault = ""
    host.recovery = True
    auto_run(case, host)
    assert [r["status"] for r in review_attempts(case)] == ["qualified", "gap", "completed"]


def test_clear_rechecks_route(case, supervised, monkeypatch):
    _, host = supervised
    auto_run(case, host)
    new_ledger(case, "discovery")
    root = case.base / "proofs"
    head, = root.glob("*.head")
    old = head.read_bytes()

    def change(route, stage):
        if stage == "clear-qualification":
            route["model"] = "another-model"
        return True

    monkeypatch.setattr(host, "authorize_clear", change)
    with pytest.raises(case.controller.Blocked):
        case.controller.clear_qualification(case.route, host)
    assert head.read_bytes() == old
    assert len(case.events("turn/start")) == 2


@pytest.mark.parametrize("stage", ["admission", "work-intent", "discovery", "qualification"])
def test_qualification_denials(case, supervised, stage):
    _, host = supervised
    host.denied = ("01.1", stage)
    auto_stop(case, host)
    assert not host.effects and not case.events("turn/start")
    assert len(case.events("launch")) == int(stage == "qualification")


@pytest.mark.parametrize("damage", ["work", "authority", "report", "deadline"])
def test_qualification_after_hit(case, supervised, monkeypatch, damage):
    _, host = supervised
    auto_run(case, host)
    host = resume_auto(case, host, "waiting")
    head, = (case.base / "proofs").glob("*.head")
    old = head.read_bytes()
    stage = host.stage

    def revoke(effect, unit, proof=None):
        if effect == "ready" and damage == "work":
            original = host.work
            monkeypatch.setattr(host, "work", lambda *a: dict(original(*a), files=["changed.txt"]))
        if effect == "ready" and damage == "deadline":
            from types import SimpleNamespace
            clock = case.controller.time
            monkeypatch.setattr(case.controller, "time", SimpleNamespace(
                monotonic=lambda: clock.monotonic() + case.route["timeout"] + 1,
                sleep=clock.sleep, time=clock.time))
        if effect == "ready" and damage == "authority":
            host.denied = ("01.1", "implementation")
        return stage(effect, unit, proof)

    def error(*_):
        raise ValueError(PRIVATE)

    monkeypatch.setattr(host, "stage", revoke)
    if damage == "report":
        monkeypatch.setattr(host, "qualification_status", error)
    auto_stop(case, host)
    assert len(case.events("turn/start")) == 2
    assert review_attempts(case)[-1]["status"] == "refused"
    assert head.read_bytes() == old

def test_refused_invalidation(case, supervised, monkeypatch):
    _, host = supervised
    auto_run(case, host)
    api = case.controller
    host = resume_auto(case, host, "blocked")
    with monkeypatch.context() as changed:
        changed.setattr(api, "LOCAL_FEATURES", api.LOCAL_FEATURES - {"credential_masking"})
        auto_stop(case, host)
    host = resume_auto(case, host, "original")
    auto_run(case, host)
    assert host.reports == [("reused", "match")]


def test_clear_after_drift(case, supervised):
    _, host = supervised
    auto_run(case, host)
    case.fault = "live-features"
    host = resume_auto(case, host, "drifting", 2)
    case.route["max_startups"] = 6
    host.denied = ("01.1", "requalification")
    auto_stop(case, host)
    host.denied = None
    assert case.controller.clear_qualification(case.route, host) == {"status": "cleared"}
    auto_run(case, host)
    assert host.reports[-1] == ("performed", "cleared")
    assert len(case.events("turn/start")) == 4


def test_requalification_check_refusal(case, supervised, monkeypatch):
    _, host = supervised
    api = case.controller
    auto_run(case, host)
    host = resume_auto(case, host, "drifting", 2)
    case.route["max_startups"] = 6
    case.fault = "live-features"
    original = api.Admission.thread

    def expire(attempt, work, qualification, generation):
        if qualification:
            attempt.deadline = 0
        return original(attempt, work, qualification, generation)

    with monkeypatch.context() as context:
        context.setattr(api.Admission, "thread", expire)
        auto_stop(case, host)
    with api.ledger(case.state, 2, settling=True) as book:
        assert book["attempts"][-1]["status"] == "refused"
    auto_run(case, host)


def test_settlement_reader_contention(case, supervised, monkeypatch):
    import threading
    _, host = supervised
    api = case.controller
    original = api.Admission.persist
    delayed = []

    def read_ledger(attempt):
        if attempt.row.get("entering") and not delayed:
            lock = (case.state / "controller.lock").open("rb")
            fcntl.flock(lock, fcntl.LOCK_EX)
            delayed.append(threading.Timer(0.08, lock.close))
            delayed[0].start()
        original(attempt)

    monkeypatch.setattr(api.Admission, "persist", read_ledger)
    auto_run(case, host)
    assert delayed and len(case.events("turn/start")) == 2


@pytest.mark.parametrize("failure", ["version", "prepare", "failed"])
def test_qualification_diagnostic(case, supervised, failure):
    _, host = supervised
    if failure == "version":
        case.route["version"] = "0.177.4"
    elif failure == "prepare":
        host.fail["prepare"] = False
    else:
        case.fault = "failed"
    with pytest.raises(case.controller.Blocked) as exc:
        coordinator(case)(case.route, host.selected, host)
    case.verify_private([str(exc.value), host.reports])
    assert ("blocked", "authority") not in host.reports
    if failure == "prepare":
        assert "prepare" in str(exc.value)
    if failure == "version":
        assert str(exc.value) == case.controller.REASONS["version"]


def test_routing_schema(case, supervised):
    api = case.controller
    account = dict(userId="user", account=dict(type="chatgpt", planType="unknown", email="a@b.invalid"),
                   workspaceRouting=dict(chatgptAccountId="workspace", backendOrigin="https://example.invalid/backend-api",
                                         accountRoutingOverride="NO_CONSTRAINT"))
    assert api.read_account(account, key=bytes(32))[:2] == ("user", "workspace")


@pytest.mark.parametrize("fault", ["unknown-dispatch", "disconnect"])
def test_settle_qualification(case, supervised, fault):
    from test_usage_controller import review_confirmation, review_settle

    _, host = supervised
    case.route.update(max_turns=4)
    case.fault = fault
    auto_stop(case, host)
    row, = review_attempts(case)
    assert row["status"] == "uncertain"
    case.fault = ""
    review_settle(case, review_confirmation(case), milestone="roadmap.01.1", phase="phase-01")
    host.recovery = True
    auto_run(case, host)
    assert [r["status"] for r in review_attempts(case)] == ["gap", "qualified", "completed"]
    assert len(case.events("turn/start")) == 3


def test_qualification_routing_ready(case, supervised):
    _, host = supervised
    case.identity.update(notify_read=1)
    auto_run(case, host)
    assert host.reports == [("performed", "first-use")]
    host = resume_auto(case, host, "routing-ready-reuse")
    auto_run(case, host)
    assert host.reports == [("reused", "match")]
    assert len(case.events("turn/start")) == 3


@pytest.mark.parametrize("change", [
    dict(notify_read=2), dict(copies=2), dict(notification={"reason": "login"}),
    dict(notification={"authMode": "apiKey"}), dict(notification={"planType": "plus"}),
])
def test_qualification_routing_refused(case, supervised, change):
    _, host = supervised
    case.identity.update({"notify_read": 1, **change})
    auto_stop(case, host)
    assert host.reports == [("blocked", "identity")]
    assert not case.events("turn/start")


def test_qualification_account_update(case, supervised):
    _, host = supervised
    case.fault = "account-update"
    auto_stop(case, host)
    assert not case.events("turn/start")


def test_clear_other_model(case, supervised):
    _, host = supervised
    auto_run(case, host)
    original = case.route["model"]
    new_ledger(case, "clear-other")
    case.route["model"] = original + "-other"
    assert case.controller.clear_qualification(case.route, host) == {"status": "cleared"}
    case.route["model"] = original
    host = resume_auto(case, host, "original")
    auto_run(case, host)
    assert host.reports == [("reused", "match")]
    assert len(case.events("turn/start")) == 3


@pytest.mark.parametrize("deny_at", [1, 2])
def test_qualification_late_refusal(case, supervised, monkeypatch, deny_at):
    _, host = supervised
    auto_run(case, host)
    api = case.controller
    other = resume_auto(case, host, "other", 2)
    original = other.authorize
    head, = (case.base / "proofs").glob("*.head")
    before = head.read_bytes()
    checkout = case.b
    branch = case.route["branch"]
    case.b = case.a
    case.route.update(repo=str(case.b), branch="base")
    monkeypatch.chdir(case.b)
    checks = []

    def revoke(unit_route, selected, unit, stage, request=None):
        if stage == "qualification":
            checks.append(stage)
            if len(checks) == deny_at:
                return False
        return original(unit_route, selected, unit, stage, request)

    with monkeypatch.context() as patch:
        patch.setattr(api, "LOCAL_FEATURES", api.LOCAL_FEATURES - {"credential_masking"})
        patch.setattr(other, "authorize", revoke)
        auto_stop(case, other)
    case.b = checkout
    case.route.update(repo=str(checkout), branch=branch)
    monkeypatch.chdir(checkout)
    assert len(checks) == deny_at
    assert len(case.events("turn/start")) == 2
    assert review_attempts(case)[-1]["status"] == "refused"
    assert head.read_bytes() == before
    back = resume_auto(case, host, "back", 1)
    auto_run(case, back)
    assert back.reports == [("reused", "match")]


@pytest.mark.parametrize("where", ["failed", "verified"])
def test_qualification_replacement(case, supervised, monkeypatch, where):
    _, host = supervised
    api = case.controller
    auto_run(case, host)
    other = resume_auto(case, host, "other", 3)
    with monkeypatch.context() as patch:
        patch.setattr(api, "LOCAL_FEATURES", api.LOCAL_FEATURES - {"credential_masking"})
        if where == "failed":
            case.fault = "failed"
            auto_stop(case, other)
            assert review_attempts(case)[-1]["status"] == "gap"
            case.fault = ""
        else:
            def crash():
                api.publish_qualification = lambda *args, **kwargs: os._exit(23)
                auto_run(case, other)

            process = multiprocessing.get_context("fork").Process(target=child_check, args=(crash,))
            process.start()
            process.join(30)
            assert process.exitcode == 23
            assert review_attempts(case)[-1]["status"] == "qualified"
            auto_run(case, other)
            assert other.reports == [("reused", "match")]
            assert len(case.events("turn/start")) == 4
            return
    back = resume_auto(case, host, "back")
    auto_run(case, back)
    assert back.reports == [("reused", "match")]


@pytest.mark.parametrize("retry_first", [False, True])
def test_qualification_terminal_gap(case, supervised, retry_first):
    from test_usage_controller import review_confirmation, review_settle

    _, host = supervised
    api = case.controller
    case.route.update(max_turns=6)

    def crash():
        original = api.capture.hook

        def interrupt(journal, client, event, root):
            if event["hook_event_name"] == "Stop":
                os._exit(23)
            return original(journal, client, event, root)

        api.capture.hook = interrupt
        auto_run(case, host)

    process = multiprocessing.get_context("fork").Process(target=child_check, args=(crash,))
    process.start()
    process.join(30)
    assert process.exitcode == 23
    row, = review_attempts(case)
    assert row["status"] == "gap" and row["charge"] == "turn"
    proof = review_confirmation(case)
    unit = dict(milestone="roadmap.01.1", phase="phase-01")
    host.recovery = True
    if retry_first:
        auto_stop(case, host)
        assert host.reports[-1] == ("blocked", "pending")
        with pytest.raises(api.Blocked):
            review_settle(case, review_confirmation(case), **unit)
    with pytest.raises(api.Blocked):
        review_settle(case, dict(proof, driver_stopped=False), **unit)
    assert len(case.events("turn/start")) == 1
    review_settle(case, proof, **unit)
    with pytest.raises(api.Blocked):
        review_settle(case, proof, **unit)
    settled = review_attempts(case)[0]
    assert settled == dict(row, settlement=dict(receipt=proof, prior_status="gap"))
    auto_run(case, host)
    assert [r["status"] for r in review_attempts(case)][-2:] == ["qualified", "completed"]
    assert len(case.events("turn/start")) == 3


@pytest.fixture
def evidence_start(case, supervised, monkeypatch, capfd):
    """Run the installed issue entry with the standard synthetic CLI transport."""
    import runpy

    skills, _ = supervised
    import shlex

    # Exercise the command published in both installed entry paths.
    commands = []
    for entry in ("handle-issue", "start-milestone"):
        body = (skills / entry / "SKILL.md").read_text()
        line, = [line for line in body.splitlines() if "--evidence-issue N" in line]
        commands.append(shlex.split(line.replace("${CLAUDE_PLUGIN_ROOT}", str(skills.parent))))
    assert commands[0] == commands[1]
    launcher, *flags, script, versions, driver_flag, client, issue_flag, placeholder = commands[0]
    assert Path(launcher).is_file() and flags == ["-E", "-s"] and client == "codex" and placeholder == "N"
    main = runpy.run_path(script)["main"]
    monkeypatch.setenv("PATH", str(case.base) + os.pathsep + os.defpath)
    monkeypatch.delenv("CODEX_HOME")
    (case.base / ".codex").mkdir()
    sessions = case.base / ".codex/sessions"
    sessions.mkdir()
    case.route.update(trace_root=str(sessions))

    def start(number="270", *extra, driver="codex"):
        result = main([versions, driver_flag, driver, issue_flag, number, *extra])
        out, err = capfd.readouterr()
        case.verify_private([out, err])
        return result, out + err

    return start


def test_evidence_issue_start(case, evidence_start, monkeypatch):
    case.identity.update(notify_read=1)
    code, output = evidence_start()
    assert code == 0 and "performed" in output and "0.179.0" in output
    case.route.update(repo=str(case.a), branch="base")
    monkeypatch.chdir(case.a)
    code, output = evidence_start("271")
    assert code == 0 and "reused" in output
    assert len(case.events("turn/start")) == 1
    assert all(not e["params"]["dynamicTools"] for e in case.events("thread/start"))
    assert case.target.read_text() == ORIGINAL
    assert not list(case.base.rglob("implementation.json"))
    assert len(list(case.base.rglob("qualification.json"))) == 1


@pytest.mark.parametrize("desktop_route", ["dvtm", "dvtp"], indirect=True)
def test_issue_feature_lifecycle(case, evidence_start):
    name = "analytics_plan_history"
    old = dict(name=name, stage="experimental", enabled=False)
    case.identity.update(global_flags=[old], thread_flags=[old])
    assert "0.179.0 qualification performed" in evidence_start("350")[1]
    case.route.update(version="0.180.0")
    install_probe(Path(case.route["executable"]).resolve(), "0.180.0", schemas("0.179.0"))
    removed = dict(name=name, stage="removed", enabled=True)
    case.identity.update(global_flags=[removed], thread_flags=[removed])
    code, output = evidence_start("350")
    assert code == 0 and "0.180.0 qualification performed" in output, output
    before = {p: p.read_bytes() for p in case.base.rglob("qualification.json")}
    assert len(before) == 2
    case.identity.update(thread_flags=[dict(removed, stage="stable")])
    code, output = evidence_start("350")
    assert code == 1 and all(word in output for word in (name, "stable", "0.180.0", "Requalify"))
    assert len(case.events("turn/start")) == 2
    rows = [row for p in case.base.rglob("controller.json") for row in json.loads(p.read_bytes())["attempts"]]
    refused, = [row for row in rows if row["status"] == "refused"]
    assert refused["charge"] == "startup" and "turn" not in refused
    assert {p: p.read_bytes() for p in case.base.rglob("qualification.json")} == before
    case.identity.update(thread_flags=[removed])
    assert "reused" in evidence_start("350")[1]
    assert len(case.events("turn/start")) == 2
    assert not list(case.base.rglob("implementation.json"))


@pytest.mark.parametrize("desktop_route", ["dvtm", "dvtp"], indirect=True)
def test_feature_refusal_before_work(case, supervised):
    _, host = supervised
    case.route.update(max_startups=3)
    case.identity.update(thread_flags=[dict(name="other_removed", enabled=True, stage="removed")])
    with pytest.raises(case.controller.Blocked, match="0.179.0.*other_removed.*removed"):
        auto_run(case, host)
    assert not case.events("turn/start")
    refused, = review_attempts(case)
    assert refused["status"] == "refused" and refused["charge"] == "startup"
    case.identity.update(thread_flags=[])
    auto_run(case, host)
    assert [row["status"] for row in review_attempts(case)] == ["refused", "qualified", "completed"]


def test_evidence_issue_changes(case, evidence_start):
    assert evidence_start()[0] == 0
    case.route.update(version="0.180.0")
    install_probe(Path(case.route["executable"]).resolve(), "0.180.0", schemas("0.179.0"))
    for change in ({}, {"user": "other"}, {"workspace": "other"}, {"model": "gpt-6.3-astra"}):
        if "model" in change:
            case.route.update(change)
            case.identity.update(configured_model=change["model"])
        else:
            case.identity.update(change)
        code, output = evidence_start()
        assert code == 0 and "performed" in output, (change, output)
        code, output = evidence_start()
        assert code == 0 and "reused" in output, (change, output)
    assert len(case.events("turn/start")) == 5


def test_evidence_issue_blocked(case, evidence_start):
    assert evidence_start("0")[0] != 0
    assert evidence_start(driver="claude")[0] != 0
    assert not case.events("launch")
    code, output = evidence_start("270", "--model", "not-an-exact-model")
    assert code != 0 and "exact Codex model" in output
    case.identity.update(workspace=None)
    code, output = evidence_start()
    assert code != 0 and "blocked" in output and "workspace" in output
    assert not case.events("turn/start")


def test_evidence_issue_concurrent(case, evidence_start):
    ctx = multiprocessing.get_context("fork")
    barrier = ctx.Barrier(2)

    def begin(issue):
        barrier.wait(timeout=10)
        code, _ = evidence_start(issue)
        assert code == 0

    jobs = [ctx.Process(target=child_check, args=(begin, issue)) for issue in ("270", "271")]
    for job in jobs:
        job.start()
    for job in jobs:
        job.join(35)
        assert job.exitcode == 0
    assert len(case.events("turn/start")) == 1


def test_evidence_issue_to_work(case, evidence_start, supervised):
    _, host = supervised
    assert evidence_start()[0] == 0
    host = resume_auto(case, host, "work-after-start")
    host.denied = ("01.1", "qualification")
    auto_run(case, host)
    assert host.reports == [("reused", "match")]
    assert len(case.events("turn/start")) == 2


def test_evidence_issue_no_proof(case, evidence_start):
    case.fault = "no-observation"
    assert evidence_start()[0] == 1
    case.fault = ""
    code, output = evidence_start()
    assert code == 0 and "performed" in output
    assert len(case.events("turn/start")) == 2


def test_evidence_issue_wrong_provider(case, evidence_start, supervised):
    skills, _ = supervised
    provider = skills.parent / ".claude-plugin/plugin.json"
    disabled = json.loads(provider.read_bytes())["name"] + "@dvt"
    (case.b / ".codex").mkdir()
    (case.b / ".codex/config.toml").write_text(f'[plugins."{disabled}"]\nenabled = false\n')
    assert evidence_start()[0] != 0
    assert not case.events("launch")


def test_evidence_issue_checkout_executable(case, evidence_start, monkeypatch):
    rogue = case.b / "codex"
    rogue.write_text("#!/bin/sh\nexit 1\n")
    rogue.chmod(0o700)
    monkeypatch.setenv("PATH", str(case.b) + os.pathsep + os.environ["PATH"])
    code, output = evidence_start()
    assert code != 0 and "trusted absolute Codex" in output
    assert not case.events("launch")


def test_evidence_issue_invalidates_inventory(case, evidence_start):
    assert evidence_start()[0] == 0
    case.fault = "live-features"
    code, output = evidence_start()
    assert code == 0 and "performed" in output
    assert "reused" in evidence_start()[1]
    assert len(case.events("turn/start")) == 2


@pytest.fixture
def claude_issue(case, supervised, evidence_start, monkeypatch):
    """Use the installed entry and isolate only the Claude Code process boundary."""
    import shlex
    import subprocess

    skills, _ = supervised
    commands = []
    for entry in ("handle-issue", "start-milestone"):
        body = (skills / entry / "SKILL.md").read_text()
        line, = [line for line in body.splitlines() if "--driver claude --evidence-issue" in line]
        commands.append(shlex.split(line.replace("${CLAUDE_PLUGIN_ROOT}", str(skills.parent))))
    assert commands[0] == commands[1]
    assert commands[0][:4] == [str(skills.parent / "bin/dvt-python"), "-E", "-s",
                              str(skills / "coders/scripts/coders_tool.py")]
    assert commands[0][4:] == ["versions", "--driver", "claude", "--evidence-issue", "ISSUE", "--model", "MODEL"]
    cli = case.base / "claude"
    cli.write_text("#!/bin/sh\nexit 1\n")
    cli.chmod(0o700)
    case.banner = "2.1.348 (Claude Code)"
    case.login = dict(loggedIn=True, authMethod="claude.ai", apiProvider="firstParty", email=case.account,
                      orgId=PRIVATE, storedLoginOrganizationUuid=PRIVATE)
    case.turns = case.base / "measurements"
    run = subprocess.run

    def launch(args, **kwargs):
        if args[0] != str(cli):
            return run(args, **kwargs)
        assert "CONTROLLER_FIXTURE_SECRET" not in kwargs["env"]
        assert not list(Path(kwargs["cwd"]).iterdir())
        if args[1:] == ["--version"]:
            return subprocess.CompletedProcess(args, 0, case.banner.encode())
        if args[1:] == ["auth", "status", "--json"]:
            return subprocess.CompletedProcess(args, 0, json.dumps(case.login).encode())
        assert kwargs["input"] == b"Reply ready without editing."
        assert args[args.index("--tools") + 1] == "" and "--safe-mode" in args and "--restricted" in args
        assert "--no-session-persistence" in args and args[args.index("--max-turns") + 1] == "1"
        with case.turns.open("a") as log:
            print("turn", file=log)
        model = args[args.index("--model") + 1]
        session = args[args.index("--session-id") + 1]
        usage = dict(input_tokens=3, output_tokens=4, cache_creation_input_tokens=10, cache_read_input_tokens=0)
        measured = dict(inputTokens=3, outputTokens=4, cacheCreationInputTokens=10, cacheReadInputTokens=0,
                        provider="firstParty")
        answer = dict(type="result", subtype="success", is_error=False, session_id=session, num_turns=1,
                      stop_reason="end_turn", permission_denials=[], usage=usage, modelUsage={model: measured})
        if case.fault == "capacity":
            return subprocess.CompletedProcess(args, 1, PRIVATE.encode())
        if case.fault == "drift":
            case.login.update(email="other@invalid")
        if case.fault == "mismatch":
            measured.update(outputTokens=0)
        if isinstance(case.fault, dict):
            answer.update(case.fault)
        return subprocess.CompletedProcess(args, 0, json.dumps(answer).encode())

    monkeypatch.setattr(subprocess, "run", launch)

    def start(model="claude-sonnet-5-5"):
        return evidence_start("273", "--model", model, driver="claude")

    return start


def test_evidence_issue_claude_upgrade(case, claude_issue, monkeypatch, evidence_start):
    assert "performed" in claude_issue()[1]
    monkeypatch.chdir(case.a)
    assert "reused" in claude_issue()[1]
    case.banner = "2.1.354 (Claude Code)"
    assert "performed" in claude_issue()[1]
    monkeypatch.chdir(case.b)
    assert "reused" in claude_issue()[1]
    assert case.turns.read_text().splitlines() == ["turn"] * 2
    rows = [json.loads(p.read_bytes()) for p in case.base.glob("issue-start-*/controller.json")]
    assert sorted(r["charge"] for r in rows) == ["startup", "startup", "turn", "turn"]
    assert all((r["charge"] == "turn") == ("usage" in r) for r in rows)
    assert "performed" in evidence_start()[1]
    assert "reused" in claude_issue()[1]
    assert len(case.events("turn/start")) == 1
    case.login.update(email="other@invalid")
    assert "performed" in claude_issue()[1]
    case.login.update(orgId="other", storedLoginOrganizationUuid="other")
    assert "performed" in claude_issue()[1]
    assert "performed" in claude_issue("claude-opus-5-5")[1]
    assert len(case.turns.read_text().splitlines()) == 5
    for path in (case.base / "proofs").glob("claude-*.json"):
        case.verify_private(path.read_text())
    assert case.target.read_text() == ORIGINAL


def test_evidence_issue_claude_blocked(case, claude_issue, monkeypatch):
    assert claude_issue("sonnet")[0] == 1
    case.login.update(loggedIn=False)
    assert "workspace" in claude_issue()[1]
    case.login.update(loggedIn=True)
    case.banner = "unknown"
    assert "compatible" in claude_issue()[1]
    case.banner = "2.1.354 (Claude Code)"
    with monkeypatch.context() as env:
        env.setenv("ANTHROPIC_API_KEY", PRIVATE)
        assert claude_issue()[0] == 1
    assert not case.turns.exists()
    for case.fault in ("capacity", "mismatch", "drift", dict(is_error=True), dict(num_turns=2),
                       dict(session_id="wrong"), dict(usage={}), dict(modelUsage={}), dict(stop_reason="max_tokens")):
        code, message = claude_issue()
        assert code == 1 and "blocked" in message
        assert not list((case.base / "proofs").glob("*.head"))
    case.fault = ""
    assert "performed" in claude_issue()[1]
    proof, = (case.base / "proofs").glob("*.json")
    proof.write_text("{}")
    assert claude_issue()[0] == 1
    assert len(case.turns.read_text().splitlines()) == 10


def test_evidence_issue_claude_concurrent(case, claude_issue):
    ctx = multiprocessing.get_context("fork")
    barrier = ctx.Barrier(2)

    def begin():
        barrier.wait(timeout=10)
        assert claude_issue()[0] == 0

    jobs = [ctx.Process(target=child_check, args=(begin,)) for _ in range(2)]
    for job in jobs:
        job.start()
    for job in jobs:
        job.join(35)
        assert job.exitcode == 0
    assert case.turns.read_text().splitlines() == ["turn"]
