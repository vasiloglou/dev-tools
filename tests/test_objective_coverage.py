"""Objective coverage from installed approval through witnessed execution and replay."""
import hashlib
import json
import multiprocessing
import os
import subprocess
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from contextlib import contextmanager
from copy import deepcopy

import pytest

import test_tools as fixtures
from test_tools import APPROVE_SCAN, MvpProject, RoadmapScan, commit, git_in, progress_digest


OVERLAP = ["stage", "work-ids", "nonempty", "intervals", "common-clock", "positive-overlap", "outputs"]
COMMAND = "python tests/check_stages.py"
PHASE = "phase-1"
BASELINE = "1f642e2388545b50f29119994085cab6fec36908"


def declarations(effect=False):
    clauses = {"c1": "Parallelize proposals", "c2": "Parallelize comparisons"}
    if effect:
        clauses = {"c1": "Write the report and read back its exact contents"}
    outcomes, rows = [], []
    for clause, name in zip(clauses, ["report"] if effect else ["proposals", "comparisons"], strict=True):
        shared = dict(id=name, phase=PHASE, kind="live-effect" if effect else "live-overlap",
                      observations=["effect", "outputs"] if effect else OVERLAP.copy())
        outcomes.append(dict(shared, clause=clause, behavior=clauses[clause]))
        rows.append(dict(shared, path="src/scan.py", entry=name, requirement="REQ-CORE-001", command=COMMAND,
                         observations=list(reversed(shared["observations"]))))
    return (dict(version=1, revision="owner-request-1", clauses=clauses, outcomes=outcomes),
            dict(version=2, rows=rows))


def line(label, value):
    return "" if value is None else "dvt-" + label + " " + json.dumps(value, separators=(",", ":"))


def digest(declaration):
    return hashlib.sha256(declaration.encode()).hexdigest()


def project(home, side, workflow, cls=None):
    home.mkdir(parents=True)
    cls = cls or (RoadmapScan if workflow == "phase" else MvpProject)
    p = cls(home, side, workflow)
    assert p.plugin.resolve() == home.resolve() / "offline cache" / side
    assert json.loads((p.plugin / ".claude-plugin/plugin.json").read_bytes())["name"] == side
    p.harness = "claude" if side == "dvtp" else "codex"
    p.env.update(PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", PYTEST_ADDOPTS="-p no:cacheprovider")
    if fixtures.REAL_GND:
        (p.root / ".devtools/rules_check.settings.json").write_text(
            json.dumps({"gnd_command": fixtures.REAL_GND}))
    if workflow == "milestone":
        p.notes = p.planning / "milestones/reader/notes"
        p.plan = p.notes / "reader-plan.md"
        p.tests = p.root / "tests/test_scan.py"
        p.scanner = p.root / "src/scan.py"
    return p


def probe(p):
    # A green offline check cannot establish the promised production behavior.
    script = p.root / "tests/check_stages.py"
    script.parent.mkdir(exist_ok=True)
    script.write_text(
        "from time import monotonic\n"
        "def fake_compare(a, b): return a == b\n"
        "start = monotonic()\n"
        "assert fake_compare('a', 'a')\n"
        "assert monotonic() >= start\n"
    )
    p.observe(COMMAND)


def roadmap(p):
    p.prepare_scan()
    probe(p)
    p.original_context = p.context.read_text()
    verify = "python -m pytest -q --phase 01 " + fixtures.ROADMAP_NODE
    assert verify in p.first.read_text()
    p.original_plan = p.first.read_text().replace(verify, COMMAND)
    p.first.write_text(p.original_plan)
    commit(p.root)


def milestone(p, source):
    declare_stages(p, source)
    initial_approval(p)


def declare_stages(p, source):
    core = dict(fixtures.MVP, outcome="Deliver the requested stages", requirement="REQ-CORE-001",
                command=COMMAND, expected="Assert every stage output")
    probe(p)
    p.declare(core, count=1, extra=line("objectives", source) + "\n")
    assert p.unit("setup")["status"] == "plan_approved"


def initial_approval(p, *, delegated=True):
    p.approve(key="REQ-CORE-001", command=COMMAND, delegated=delegated)
    p.spec = p.notes / "phase-1-spec.md"
    p.receipt = p.notes / "phase-1-approval.json"
    p.original_spec = p.spec.read_text()
    p.original_receipt = json.loads(p.receipt.read_bytes())
    p.original_receipt["paths"].append("tests/check_stages.py")


def bind(p, source, proof, *, version=3, stale=None, prose="", duplicate=False, renew=False):
    objectives, evidence = line("objectives", source), line("proof", proof)
    body = "\n" + prose + "\n" + evidence + "\n"
    if duplicate:
        body += evidence + "\n"
    body += "\n~~~text\ndvt-proof {example}\n~~~\n"
    if isinstance(p, RoadmapScan):
        p.context.write_text(p.original_context + "\n" + objectives + "\n")
        p.first.write_text(p.original_plan + body)
        return
    p.spec.write_text(p.original_spec + body)
    receipt = dict(p.original_receipt, format=f"milestone-phase/{version}", spec_sha256=progress_digest(p.spec),
                   obligations={row["id"]: ["REQ-CORE-001"] for row in (proof or {}).get("rows", [])}
                   or p.original_receipt["obligations"])
    if version == 3:
        receipt.update(objectives_sha256=digest(objectives), proof_sha256=digest(evidence))
        if stale:
            receipt[stale] = "0" * 64
    if renew:
        receipt.update(previous=progress_digest(p.receipt), plan_sha256=progress_digest(p.plan),
                       plan_record=p.gate.name, plan_record_sha256=progress_digest(p.gate))
    p.decide(p.notes, receipt)
    p.receipt.write_text(json.dumps(receipt))
    if renew:
        commit(p.root)
    else:
        # Each variant replaces the first approval in its own commit.
        git_in(p.root, "commit", "-qa", "--amend", "--no-edit")


def refuse(p, *terms, action="check", comparison_ready=False, **options):
    # The public fixture also checks exit 1, the error envelope and every worktree byte.
    pattern = "".join(f"(?=.*(?:{term}))" for term in terms)
    if comparison_ready:
        # A reversed rule can name "source comparison" as evidence even with valid approval.
        pattern = r"\A(?!.*(?:plan review|needs source comparison))" + pattern
    if isinstance(p, RoadmapScan):
        p.blocked("(?s)" + pattern, *APPROVE_SCAN)
    else:
        p.refuse(action, "(?s)" + pattern, **options)


def approve(p):
    if isinstance(p, RoadmapScan):
        p.approve_scan()
        assert p.run("status")["phase_status"] == "plan_approved"
    else:
        assert p.unit("check")["status"] == "ready"
        p.transition("start")
        assert p.unit("status")["status"] == "active"


def confirm_roadmap_source(p, source, *, dec="DEC-007"):
    marker = digest(line("objectives", source))
    row = (f"| {dec} | 2026-12-29 | objective-source phase-1 {marker} "
           "| Confirmed all outcomes against the request | owner approved |\n")
    register = p.register.read_text()
    if row not in register:
        p.register.write_text(register + row)
    decision = dict(phase=PHASE, scope="objective-source", decision="owner approved",
                    objectives_sha256=marker, dec=dec,
                    plans_sha256=fixtures.plan_set_digest(*p.folder.glob("01-*-PLAN.md")))
    with (p.folder / "01-DISCUSSION-LOG.md").open("a") as log:
        log.write("\n" + line("decision", decision) + "\n")
    commit(p.root)


def bind_confirmed(p, source, proof, **options):
    bind(p, source, proof, **options)
    if isinstance(p, RoadmapScan):
        confirm_roadmap_source(p, source)


def proof_cases(p, source, proof):
    def reject(terms, **changes):
        bad = deepcopy(proof)
        bad["rows"][1].update(changes)
        bind_confirmed(p, source, bad, prose="Require live overlapping comparisons and assert each output.")
        refuse(p, "comparisons", *terms, comparison_ready=True)

    timed = deepcopy(proof)
    timed["rows"][1].update(kind="offline-timer", observations=["elapsed"])
    bind_confirmed(p, source, timed, prose="Time comparisons with a fake comparator offline.")
    refuse(p, "comparisons", "live.overlap|live interval", "interval", "output", comparison_ready=True)
    for item in OVERLAP:
        reject([item], observations=[v for v in OVERLAP if v != item])
    for field in ("command", "path", "entry", "observations", "requirement", "kind"):
        bad = deepcopy(proof)
        del bad["rows"][1][field]
        bind_confirmed(p, source, bad)
        refuse(p, "comparisons", field, comparison_ready=True)
    reject(["command"], command="python -V")
    reject(["path"], path="")
    reject(["requirement"], requirement="unknown")
    reject(["path|relative"], path="../compare.py")
    reject(["phase"], phase="phase-2")
    reject(["duplicate|distinct|unique"], observations=OVERLAP + ["outputs"])
    reject(["extra|unknown|unexpected|keys|fields"], timer=True)
    bind_confirmed(p, source, dict(proof, rows=proof["rows"][:1]))
    refuse(p, "comparisons", "proof|row|missing", comparison_ready=True)
    bind_confirmed(p, source, dict(proof, rows=proof["rows"] + proof["rows"][1:]))
    refuse(p, "comparisons", "duplicate|distinct|unique", comparison_ready=True)
    bind_confirmed(p, source, dict(proof, extra=True))
    refuse(p, "proof", "extra|unknown|unexpected|keys|fields", comparison_ready=True)
    bind_confirmed(p, source, proof, duplicate=True)
    refuse(p, "proof", "one|duplicate|multiple", comparison_ready=True)
    bind_confirmed(p, source, None)
    refuse(p, "proof", comparison_ready=True)
    if not isinstance(p, RoadmapScan):
        for field in ("proof_sha256", "objectives_sha256"):
            bind(p, source, proof, stale=field)
            refuse(p, field.split("_")[0], "digest|sha256|stale|bind")
        bind(p, source, proof, version=2)
        refuse_old_start(p)
    bind_confirmed(p, source, dict(proof, rows=proof["rows"][::-1]),
                   prose="For each stage assert distinct nonempty work IDs, positive intersection of start and finish "
                         "intervals on one clock, and the exact outputs.")
    approve(p)


def invalid_sources():
    source, proof = declarations()
    first, second = source["outcomes"]
    yield dict(source, outcomes=[first]), dict(proof, rows=proof["rows"][:1]), "c2|comparisons"
    yield dict(source, outcomes=[first, dict(second, id="proposals")]), proof, "duplicate|distinct|unique"
    yield {k: v for k, v in source.items() if k != "revision"}, proof, "revision"
    yield dict(source, clauses=dict(source["clauses"], c2=" ")), proof, "c2|blank|clause"
    yield dict(source, outcomes=[first, dict(second, phase="phase-99")]), proof, "phase-99|unknown phase"
    yield dict(source, outcomes=[first, dict(second, kind="unresolved")]), proof, "unresolved|clarif|kind"
    yield dict(source, outcomes=[first, dict(second, observations=["outputs"])]), proof, "interval|overlap"
    yield dict(source, version=True), proof, "version"
    yield dict(source, unresolved=["c2"]), proof, "unresolved|unknown|extra|keys|fields"
    yield None, None, "objective|migration"


def intake(home, side, workflow):
    for i, (source, proof, reason) in enumerate(invalid_sources()):
        p = project(home / str(i), side, workflow)
        if workflow == "phase":
            roadmap(p)
            bind(p, source, proof)
            if source is not None:
                confirm_roadmap_source(p, source)
            refuse(p, reason, comparison_ready=True)
        else:
            p.declare(count=1, extra=line("objectives", source) + "\n")
            refuse(p, reason, action="setup")


def effect_case(p):
    source, proof = declarations(effect=True)
    if isinstance(p, RoadmapScan):
        roadmap(p)
    else:
        milestone(p, source)
    intent = "Write the report, read it back and assert exact contents."
    dry = deepcopy(proof)
    dry["rows"][0].update(kind="dry-run", observations=["outputs"])
    bind_confirmed(p, source, dry, prose="Preview the write without touching the file.")
    refuse(p, "report", "effect|write", comparison_ready=True)
    bind_confirmed(p, source, proof, prose=intent)
    if isinstance(p, RoadmapScan):
        # Replay the same first approval with only the installed rule changed.
        before = git_in(p.root, "rev-parse", "HEAD")
        approve(p)
        git_in(p.root, "reset", "--hard", before)
    else:
        assert p.unit("check")["status"] == "ready"
    pack = p.plugin / "skills/components/references/phase-prerequisite-rules.json"
    saved = pack.read_bytes()
    model = json.loads(saved)
    rule = next(r for r in model["rules"] if r["id"] == "objective_covered")
    rule["consequent"] = {"absence": rule["antecedent"][0]}
    try:
        pack.write_text(json.dumps(model))
        refuse(p, "objective_covered", "report", comparison_ready=True)
    finally:
        pack.write_bytes(saved)
    approve(p)


@contextmanager
def old_writer(p, revision=BASELINE):
    """Use the archived writer and its own rule pack in a separate cache."""
    current = p.plugin
    old = current.parent.parent / revision / current.name
    if not old.exists():
        old.mkdir(parents=True)
        archive = subprocess.check_output(
            [fixtures.GIT, "archive", f"{revision}:plugins/{current.name}"], cwd=fixtures.ROOT)
        subprocess.run(["tar", "-xf", "-", "-C", old], input=archive, check=True)
    p.plugin = old
    try:
        yield
    finally:
        p.plugin = current


def refuse_old_start(p):
    with old_writer(p):
        ready = p.unit("check")
        assert ready["status"] == "ready"
    refuse(p, "milestone-phase/3|v3|version 3|migrat|objective", action="start", expect=ready["token"])


def check_brief(out, source):
    # Transcription accuracy remains a human review decision.
    brief = (out / "BRIEF.md").read_text()
    assert "> Outcomes (JSON) | " + json.dumps(source["outcomes"], sort_keys=True) in brief.splitlines()
    for text in (source["revision"], *source["clauses"].values()):
        assert text in brief, (text, brief)


def roadmap_history(home, side):
    from test_review_tool import fixture_round, plan_selection

    p = project(home, side, "phase")
    with old_writer(p):
        roadmap(p)
    refuse(p, "objective|migrat")
    source, proof = declarations()
    bind(p, source, proof)
    p.first.write_text(p.first.read_text() + plan_selection(p.harness, decision="owner selected", rounds=[1]))
    commit(p.root)
    refuse(p, "plan review|plan-r1")
    out = p.evidence / "reviews/plan-r1"
    fixture_round(p, out, files=[p.first, p.second], driver=p.harness, subject="plan")
    check_brief(out, source)
    commit(p.root)
    approve(p)
    p.run("advance", "--to", "gaps_found")
    # Even a consistent new plan set must not silently replace the first approved request.
    changed = deepcopy(source)
    changed["clauses"]["c2"] = "Time comparisons offline"
    p.context.write_text(p.original_context + "\n" + line("objectives", changed) + "\n")
    refuse(p, "objective|original|clause|c2")

    old = project(home / "approved", side, "phase")
    with old_writer(old):
        old.prepare_scan()
        old.approve_scan()
        attempt = old.candidate()
        result = old.run(*attempt, "--run-pytest")
    assert old.run(*attempt) == result
    with old_writer(old):
        old.run(*old.candidate("2"))
        green = old.observe("python -m pytest -q --phase 01")
        (old.evidence / "green.txt").write_text(green + "\n")
        for plan in ("01-01", "01-02"):
            (old.folder / f"{plan}-SUMMARY.md").write_text("Scanner checks exited 0.\n")
        (old.folder / "01-VERIFICATION.md").write_text("See `01-EVIDENCE/green.txt`.\n")
        old.run("advance", "--to", "implemented")
        commit(old.root)
        old.run("advance", "--to", "verified")
        assert old.run("complete", "--phase", "01")["completed_phases"] == ["01"]
        commit(old.root)
    assert old.run("status")["current_phase"] == "02"
    assert not old.run("evidence-check", "--phase", "01")["unsupported"]


def milestone_history(home, side):
    from test_review_tool import PLAN_GRANT, plan_selection

    p = project(home, side, "milestone")
    source, proof = declarations()
    with old_writer(p):
        probe(p)
        core = dict(fixtures.MVP, requirement="REQ-CORE-001", command=COMMAND)
        p.declare(core, count=1)
        approved = git_in(p.root, "rev-parse", "HEAD")
        p.approve(key="REQ-CORE-001", command=COMMAND, delegated=True)
    refuse_old_start(p)
    # Fork at the old plan ruling, before the refused spec. Retain the first review.
    git_in(p.root, "reset", "--hard", approved)
    plan = p.plan.read_text().replace(plan_selection(p.harness), plan_selection(p.harness, **PLAN_GRANT))
    p.plan.write_text(plan + line("objectives", source) + "\n")
    commit(p.root)
    out = fixtures.triage_round(p, 2)
    check_brief(out, source)
    p.rule(2)
    assert p.unit("setup")["status"] == "plan_approved"
    initial_approval(p)
    bind(p, source, proof)
    approve(p)
    changed = deepcopy(source)
    changed["clauses"]["c2"] = "Time comparisons offline"
    p.plan.write_text(p.plan.read_text().replace(line("objectives", source), line("objectives", changed)))
    p.rule(3, delta=dict(reviewed=json.loads((out / "brief.json").read_bytes())["files"][0]["sha256"],
                         ruled=progress_digest(p.plan), reason="Replace comparison scope"))
    refuse(p, "objective|original|clause|c2", action="setup")


def native_history(home, side):
    """Corpus D. Replay a real v2 start, phase completion and both native close authorities."""
    from test_review_tool import fixture_round
    from test_usage_capture import fixture_driver

    p = project(home, side, "milestone", fixtures.ProgressProject)
    with old_writer(p):
        notes, path, _ = fixtures.verified_candidate(p)
        approval = notes / "phase-1-approval.json"
        assert json.loads(approval.read_bytes())["format"] == "milestone-phase/2"
    state = p.unit("status")
    assert state["status"] == "active" and state["approval_sha256"] == progress_digest(approval)
    record = fixtures.verified_record(p, notes, path, fixtures.attest(p, fixture_driver(p)))
    commit(p.root)
    assert p.unit("complete")["record_sha256"] == progress_digest(record)
    assert p.unit("status")["status"] == "complete"

    plan = notes / "reader-plan.md"
    close = notes.parent / "evidence/close/verification.json"
    sweep = {"Keep the fixture?": {"answer": "Yes."},
             "Who archives the result?": {"residual": "Archive locally.", "owner": "project owner"}}
    fixtures.verification_fixture(p, plan, close, [fixtures.EXIT_CHECK], sweep=sweep)
    commit(p.root)
    prior = [plan, notes.parent / "001-plan.md", record, close]
    review = notes / "reviews/close-r1"
    fixture_round(p, review, files=prior)
    commit(p.root)
    parent = git_in(p.root, "rev-parse", "HEAD")
    receipt = p.root / fixtures.attest(p, close=True)["attestation"]
    saved = receipt.read_bytes()
    for mode in ("missing grant", "owner", "delegated"):
        git_in(p.root, "reset", "--hard", parent)
        receipt.write_bytes(saved)
        ruling = notes / "close-ruling.md"
        evidence = [*prior, *sorted(review.iterdir()), receipt, ruling]
        decision = dict(scope="close", decision="owner approved", milestone="reader", project=p.project,
                        planning_dir=p.planning.name, plan_sha256=progress_digest(plan),
                        attestation_sha256=progress_digest(receipt))
        if mode != "owner":
            grant = notes / "close-delegation.md"
            grant.write_text(line("decision", dict(decision, decision="owner delegated (auto=true)")) + "\n")
            decision.update(decision="delegated (auto=true) approved", delegation_sha256=progress_digest(grant))
            if mode == "missing grant":
                grant.unlink()
            else:
                evidence.append(grant)
        ruling.write_text(line("decision", decision) + "\n")
        p.record("reader", "close", 3, fixtures.EXIT_CHECK, evidence, output="false")
        commit(p.root)
        if mode == "missing grant":
            p.unit("close", error="BAD_APPROVAL")
        else:
            assert p.unit("close")["status"] == "closed"


def legacy_authority(repo, plugin):
    """Corpus C. The same cited plan with reviewer authority must withhold completion."""
    import test_workflow_routing_hooks as hooks

    repo.mkdir()
    git_in(repo, "init", "-q")
    hooks.write(repo, ".devtools/project.md", "# Fixture policy\n")
    hooks.check_exit(hooks.setup(repo, "apply", "--workflow", "milestone", "--codex", "plugin",
                                 "--claude", "plugin", "--codex-plugin-root", plugin,
                                 "--claude-plugin-root", plugin), 0)
    hooks.write(repo, hooks.CLOSE_PLAN, "# Demo plan\n\nDeliver the offline example.\n")
    hooks.write(repo, hooks.AUDIT, "checked\n")
    hooks.commit(repo, "Configure milestone routing")
    for path, scope, body in ((hooks.FIRST, PHASE, "Phase completed."), (hooks.PRIOR, "AB2", "review pending")):
        hooks.commit_record(repo, path, hooks.record_text(hooks.CLOSE_DIR, scope, hooks.CHECK_GATE, "", body))
    text = hooks.close_text(repo)
    hooks.commit_record(repo, hooks.CLOSE_FILE, text.replace("owner approved", "reviewer approved"))
    hooks.observe_close(repo)
    git_in(repo, "reset", "--hard", "HEAD^")
    revision = hooks.commit_record(repo, hooks.CLOSE_FILE, text)
    hooks.observe_close(repo, hooks.closed(revision))


def init_cases(real_gnd):
    fixtures.REAL_GND = real_gnd


def run_cases(cases):
    """Submit every named case before collecting failures, including child tracebacks."""
    failures = []
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(fixtures.ROOT / "tests")
        with ProcessPoolExecutor(
            max_workers=min(8, os.cpu_count() or 1), mp_context=multiprocessing.get_context("spawn"),
            initializer=init_cases, initargs=(fixtures.REAL_GND,),
        ) as pool:
            jobs = [(name, pool.submit(case, *args)) for name, case, *args in cases]
            for name, job in jobs:
                error = job.exception()
                if error is not None:
                    failures.append(name + "\n" + "".join(traceback.format_exception(error)))
    if failures:
        raise AssertionError("\n".join(failures))


def mark_case(path, peer=None):
    path.write_text(str(os.getpid()))
    if peer is not None:
        assert fixtures.REAL_GND == "parent setting"
        deadline = time.monotonic() + 10
        while not peer.exists():
            if time.monotonic() >= deadline:
                raise TimeoutError("cases did not overlap")
            time.sleep(0.01)


def fail_case(path):
    mark_case(path)
    raise ValueError("deliberate failure")


def test_case_runner(tmp_path, monkeypatch):
    monkeypatch.setattr(os, "cpu_count", lambda: 2)
    first, second, last = (tmp_path / name for name in ("first", "second", "last"))
    with pytest.raises(AssertionError) as caught:
        run_cases([("failure A", fail_case, first), ("failure B", fail_case, second), ("success", mark_case, last)])
    message = str(caught.value)
    assert "failure A" in message and "failure B" in message
    assert "Traceback" in message and "in fail_case" in message
    assert all(path.is_file() for path in (first, second, last))

    monkeypatch.setattr(fixtures, "REAL_GND", "parent setting")
    left, right = tmp_path / "left", tmp_path / "right"
    run_cases([("left", mark_case, left, right), ("right", mark_case, right, left)])
    assert left.read_text() != right.read_text()


def project_case(home, side, workflow, case, *args):
    case(project(home, side, workflow), *args)


def spec_proofs(home, side, workflow):
    source, proof = declarations()
    p = project(home / "stages", side, workflow)
    if workflow == "phase":
        roadmap(p)
    else:
        milestone(p, source)
    proof_cases(p, source, proof)
    if workflow == "milestone":
        legacy_authority(home / "authority", p.plugin)


def test_spec_coverage(tmp_path):
    seen = set()
    proofs, cases = [], []
    for side in ("dvtm", "dvtp"):
        for workflow in ("phase", "milestone"):
            home = tmp_path / side / workflow
            name = f"{side}/{workflow}"
            proofs.append((f"{name}/proofs", spec_proofs, home, side, workflow))
            cases.append((f"{name}/intake", intake, home / "intake", side, workflow))
            cases.append((f"{name}/effect", project_case, home / "effect", side, workflow, effect_case))
            history = roadmap_history if workflow == "phase" else milestone_history
            cases.append((f"{name}/history", history, home / "history", side))
            if workflow == "milestone":
                cases.append((f"{name}/native", native_history, home / "native", side))
            seen.add((side, workflow))
    run_cases(proofs + cases)
    assert seen == {("dvtm", "phase"), ("dvtm", "milestone"), ("dvtp", "phase"), ("dvtp", "milestone")}


# The plan's exit command selects test_scan.py. Rerun the same live assertions there.
STAGE_EXIT_TEST = "import runpy\n\ndef test_stages():\n    runpy.run_path('tests/check_stages.py')\n"
STAGE_IMPLEMENTATION = '''
from time import monotonic_ns


def proposals(value, barrier=None):
    if barrier is not None:
        barrier.wait(timeout=10)
    return b"proposal:" + value.upper()


def comparisons(value, barrier=None):
    if barrier is not None:
        barrier.wait(timeout=10)
    return b"higher" if value > b"m" else b"lower"


def worker(operation, work, value, barrier=None):
    start = monotonic_ns()
    output = operation(value, barrier)
    return work, value, output, start, monotonic_ns()


def report(path, value):
    content = b"report:" + value
    path.write_bytes(content)
    return content, path.read_bytes()
'''


STAGE_ASSERTIONS = '''
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier
from time import monotonic_ns

sys.path.insert(0, str(Path("src").resolve()))
from scan import comparisons, proposals, report, worker


def checked(work, value, output, expected):
    assert work and value and output == expected
    return dict(work=work, input_sha256=sha256(value).hexdigest(),
                expected_sha256=sha256(expected).hexdigest(), output_sha256=sha256(output).hexdigest())


def trace(events, expected, overlap):
    items = []
    for (work, value, output, start, finish), want in zip(events, expected, strict=True):
        assert start < finish
        items.append(dict(checked(work, value, output, want), clock="monotonic_ns", start=start, finish=finish))
    assert len({i["work"] for i in items}) == len({i["input_sha256"] for i in items}) == 2
    intersection = min(i["finish"] for i in items) - max(i["start"] for i in items)
    assert (intersection > 0) == overlap
    return items


def parallel(operation, expected):
    barrier = Barrier(2)
    with ThreadPoolExecutor(2) as pool:
        jobs = [pool.submit(worker, operation, key, value, barrier) for key, value in inputs]
        return trace([job.result() for job in jobs], expected, True)


def simulated(value, barrier):
    barrier.wait(timeout=10)
    return {b"alpha": b"lower", b"zulu": b"higher"}[value]


inputs = [("left", b"alpha"), ("right", b"zulu")]
answers = [b"lower", b"higher"]
observed = dict(proposals=parallel(proposals, [b"proposal:ALPHA", b"proposal:ZULU"]),
                comparisons=parallel(comparisons, answers))
observed["serial"] = trace([worker(comparisons, *pair) for pair in inputs], answers, False)
observed["serial_proposals"] = trace([worker(proposals, *pair) for pair in inputs],
                                     [b"proposal:ALPHA", b"proposal:ZULU"], False)
first = worker(comparisons, "left", b"zulu")
second = worker(comparisons, "right", first[2])
assert first[4] <= second[3]
observed["chain"] = trace([first, second], answers[::-1], False)
start = monotonic_ns()
observed["simulated"] = parallel(simulated, answers)
observed["elapsed"] = monotonic_ns() - start
with TemporaryDirectory() as directory:
    path = Path(directory) / "result"
    start = monotonic_ns()
    output, readback = report(path, b"alpha")
    finish = monotonic_ns()
    assert readback == path.read_bytes() == b"report:alpha"
    observed["report"] = [dict(checked("write", b"alpha", output, b"report:alpha"),
                               readback_sha256=sha256(readback).hexdigest(),
                               clock="monotonic_ns", start=start, finish=finish)]
print(json.dumps(observed))
'''


COMPARISON_LINK = dict(reason="Compare the previous verdict against the pivot", producer="left", consumer="right")


def stage_project(p, effect, *, mandatory=False, allow_dependency=False):
    source, proof = declarations(effect=effect)
    if allow_dependency:
        comparison = source["outcomes"][-1]
        assert comparison["id"] == proof["rows"][-1]["id"] == "comparisons"
        source["revision"] = "owner-request-2"
        source["clauses"]["c2"] = comparison["behavior"] = (
            "Parallelize comparisons unless one comparison must consume the previous verdict. "
            "In that case document the dependency and verify both results in order.")
        comparison["observations"].append("dependency-allowed")
        proof["rows"][-1]["observations"].append("dependency-allowed")
    if isinstance(p, RoadmapScan):
        roadmap(p)
        directory = p.evidence
    else:
        milestone(p, source)
        directory = p.notes.parent / "evidence/phase-1"
    if mandatory and not effect:
        proof_history(p, source, proof, directory)
    bind_confirmed(p, source, proof)
    approve(p)
    return stage_results(p, source, proof, directory, mandatory)


def stage_inputs(p, mandatory):
    p.scanner.parent.mkdir(exist_ok=True)
    p.scanner.write_text(STAGE_IMPLEMENTATION)
    (p.root / "tests/check_stages.py").write_text(STAGE_ASSERTIONS)
    if mandatory:
        if isinstance(p, RoadmapScan):
            state = p.planning / "STATE.md"
            assert "phase_status: plan_approved" in state.read_text()
            state.write_text(state.read_text().replace("phase_status: plan_approved", "phase_status: verified"))
            p.index_scanner("phase")
        else:
            p.index_scanner("milestone")
    commit(p.root)


def observe_stages(p, phase="01", command=COMMAND):
    options = [] if isinstance(p, RoadmapScan) else ["--milestone", "reader"]
    witness = p.run("observe", "--phase", phase, *options, "--timeout", "30")
    assert witness["head"] == git_in(p.root, "rev-parse", "HEAD")
    run, = witness["commands"]
    assert run["command"] == command and run["exit"] == 0
    return witness, run["output"].strip()


def stage_results(p, source, proof, directory, mandatory):
    stage_inputs(p, mandatory)
    witness, output = observe_stages(p)
    return record_stages(p, source, proof, directory, mandatory, output, witness)


def stage_verification(p, directory, output):
    from test_review_tool import fixture_round

    assert json.loads(p.receipt.read_bytes())["format"] == "milestone-phase/3"
    review = p.notes / "reviews/phase-1-r1"
    fixture_round(p, review, p.review_base, [p.spec], driver=p.harness)
    verification = directory / "verification.json"
    fixtures.verification_fixture(p, p.receipt, verification, (), gates=[dict(command=COMMAND, exit=0, output=output)])
    return review, verification


def record_stages(p, source, proof, directory, mandatory, output, witness=None):
    head = git_in(p.root, "rev-parse", "HEAD")
    observed = json.loads(output)
    if mandatory and not isinstance(p, RoadmapScan):
        stage_verification(p, directory, output)
    rows = []
    for proof_row in proof["rows"]:
        row = {k: proof_row[k] for k in ("id", "phase", "kind", "path", "command")}
        assert p.root / row["path"] == p.scanner and row["command"] == COMMAND
        rows.append(dict(row, stage=row["id"], mode="live", exit=0, implementation_sha256=progress_digest(p.scanner),
                         items=observed[row["id"]]))
    envelope = dict(version=proof["version"], head=head,
                    objectives_sha256=digest(line("objectives", source)), rows=rows)
    if proof["version"] == 2:
        assert witness["head"] == head
        envelope["witness"] = witness
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "objective-results.json"
    path.write_text(json.dumps(envelope))
    commit(p.root)
    return path, envelope, observed


def check_stage_results(p, ids, pending=None, detail=None, *, constrained=()):
    import re

    args = ["check", "--objective-evidence", "--phase", "01"]
    if not isinstance(p, RoadmapScan):
        args.extend(["--milestone", "reader"])
    tool = p.plugin / "skills/process-phase/scripts/phase_tool.py"
    before = fixtures.progress_files(p.root)
    result = subprocess.run([p.plugin / "bin/dvt-python", tool, "--format", "json", *args],
                            cwd=p.root, env=p.env, text=True, capture_output=True, timeout=30)
    assert fixtures.progress_files(p.root) == before
    assert result.returncode == int(pending is not None), (args, result.stdout, result.stderr)
    reply = json.loads(result.stdout)
    if pending is None:
        assert reply["ok"] is True and reply["data"]["outcomes"] == sorted(ids), reply
        assert reply["data"]["constrained"] == sorted(constrained), reply
    else:
        assert reply["ok"] is False and reply["error"]["code"] == "EVIDENCE", reply
        message = reply["error"]["message"]
        assert pending in message and re.search(detail, message, re.I), (detail, message)


def stage_cases(p, effect):
    path, good, observed = stage_project(p, effect, allow_dependency=not effect)
    ids = ["report"] if effect else ["proposals", "comparisons"]
    check_stage_results(p, ids)

    def replace_evidence(body):
        path.write_text(body)
        git_in(p.root, "commit", "-q", "--amend", "--no-edit", "--only", "--", str(path.relative_to(p.root)))

    def variant(detail=None, *, envelope=None, constrained=(), **changes):
        doc = deepcopy(good)
        doc["rows"][-1].update(changes)
        doc.update(envelope or {})
        replace_evidence(json.dumps(doc))
        check_stage_results(p, ids, ids[-1] if detail else None, detail, constrained=constrained)

    row = good["rows"][-1]
    a = row["items"][0]
    if effect:
        with reversed_rule(p, "evidence_sufficient"):
            check_stage_results(p, ids, "report", "evidence_sufficient")
        variant("live|mode|effect", mode="dry-run")
        variant("item|effect|output|readback", items=[])
        variant("readback|output|missing|field", items=[{k: v for k, v in a.items() if k != "readback_sha256"}])
        variant("readback|output|expected", items=[dict(a, readback_sha256=digest("preview"))])
        variant("live|mode|effect", mode="simulated")
        for field, stale, detail in (("head", git_in(p.root, "rev-parse", "HEAD^^"), "head|revision|commit"),
                                     ("objectives_sha256", digest("stale"), "objective|digest|sha256")):
            variant(detail, envelope={field: stale})
        replace_evidence(json.dumps(good).replace('"exit": 0', '"exit": 0, "exit": 0'))
        check_stage_results(p, ids, "report", "duplicate|json|key")
        variant()
        path.write_text(path.read_text() + " ")
        check_stage_results(p, ids, "report", "commit|stale|chang|match|dirty|byte|worktree")
        path.write_text(json.dumps(good))
        p.scanner.write_text(STAGE_IMPLEMENTATION + "# changed after the run\n")
        check_stage_results(p, ids, "report", "implementation|stale|chang|match|dirty|worktree")
        return

    b = row["items"][1]
    proposal = good["rows"][0]
    variant(envelope={"rows": [row, proposal]})
    variant(items=[b, a])
    variant("overlap|intersection", items=observed["serial"])
    variant("live|mode|simulat", mode="simulated")
    variant("live|mode|simulat", mode="simulated", items=observed["simulated"])
    variant("stage|borrow|trace", stage=proposal["stage"], items=proposal["items"])
    variant("borrowed trace item", items=proposal["items"])
    variant("item|observ|overlap|elapsed|field|key", items=[], elapsed=observed["elapsed"])
    variant("item|observ|overlap|parallel|field|key", items=[], parallel=True)
    variant("item|work|two|overlap", items=[])
    variant("item|work|two|overlap", items=[a])
    variant("work|item|missing|field", items=[a, {k: v for k, v in b.items() if k != "work"}])
    variant("work|item|empty", items=[a, dict(b, work="")])
    variant("work|distinct|duplicate", items=[a, dict(b, work=a["work"])])
    for key in ("input_sha256", "expected_sha256", "output_sha256"):
        variant("empty|digest|sha256|input|output|expected", items=[a, dict(b, **{key: digest("")})])
    variant("interval|duration|finish|positive|overlap", items=[a, dict(b, finish=b["start"])])
    variant("overlap|intersection", items=[a, dict(b, start=a["finish"], finish=a["finish"] + 1)])
    variant("clock", items=[a, dict(b, clock="wall")])
    variant("output|expected|result", items=[a, dict(b, output_sha256=digest("wrong"))])
    variant("stage|borrow|trace", stage=proposal["stage"])
    variant("implementation|sha256|digest", implementation_sha256=digest("other code"))
    variant("path|relative", path="../scan.py")
    variant("command", command="python -V")
    variant("exit|integer", exit=False)
    variant("exit", exit=1)
    variant("missing|row|pending", envelope={"rows": [proposal]})
    variant("duplicate|unique|row", envelope={"rows": [proposal, row, row]})
    chain = observed["chain"]
    link = COMPARISON_LINK
    variant(items=chain, constraint=link, constrained=["comparisons"])
    # Requiring recorded observations alone must exclude the valid serial chain.
    pack = p.plugin / "skills/components/references/phase-prerequisite-rules.json"
    saved = pack.read_bytes()
    model = json.loads(saved)
    rule = next(r for r in model["rules"] if r["id"] == "evidence_sufficient")
    rule["consequent"] = next(branch for branch in rule["consequent"]["any_of"]
                              if branch.get("atom", {}).get("fact_type") == "recorded_observation")
    try:
        pack.write_text(json.dumps(model))
        check_stage_results(p, ids, "comparisons", "evidence_sufficient")
    finally:
        pack.write_bytes(saved)
    variant(items=chain[::-1], constraint=link, constrained=["comparisons"])
    variant("overlap|intersection|constraint", items=chain)
    variant("constraint|reason|dependency", items=chain, constraint=dict(link, reason=""))
    variant("constraint|consumer|work|dependency", items=chain, constraint=dict(link, consumer="missing"))
    first, second = chain
    variant("clock", items=[first, dict(second, clock="wall")], constraint=link)
    variant("constraint|input|output|dependency", items=[first, dict(second, input_sha256=digest("other"))],
            constraint=link)
    # Overlapping outer intervals are valid when the witnessed calls are ordered.
    variant(constraint=link, items=[first, dict(second, start=first["finish"] - 1)], constrained=["comparisons"])
    variant("witnessed producer completion", constraint=link,
            items=[dict(first, start=second["start"], finish=second["finish"]),
                   dict(second, start=first["start"], finish=first["finish"])])
    for i in range(2):
        incorrect = deepcopy(chain)
        incorrect[i]["output_sha256"] = digest("incorrect")
        variant("expected|output|result", items=incorrect, constraint=link)
    variant("constraint|item|two", items=chain + [dict(second, work="third")], constraint=link)
    variant("constraint|reason|dependency", items=chain, constraint=link["reason"])
    variant("review|exception|field|key|overlap|unexpected", items=chain, review_exception=True)
    variant("item|work|two|constraint|effect", items=[first], constraint=link)


def amend_report(p, path, report):
    path.write_text(json.dumps(report))
    git_in(p.root, "commit", "-q", "--amend", "--no-edit", "--only", "--", str(path.relative_to(p.root)))


def version_one_proof(proof):
    return dict(version=1, rows=[{k: v for k, v in row.items() if k != "entry"} for row in proof["rows"]])


def roadmap_stage_verification(p, citation):
    """Select verification so evidence-check replays the original phase attestation."""
    for plan in (p.first, p.second):
        plan.with_name(plan.name.replace("PLAN", "SUMMARY")).write_text("See the stage results.\n")
    (p.folder / "01-VERIFICATION.md").write_text(f"See `01-EVIDENCE/{citation}`.\n")
    selection = p.planning / "01-DVT-VERIFICATION.json"
    selection.write_text(json.dumps(dict(
        format="roadmap-verification/1", project=p.project, planning_dir=p.planning.name,
        phase="01", branch="phase/01-scan", base_branch="main",
        base=git_in(p.root, "merge-base", "main", "HEAD"), dec="DEC-008",
        context_sha256=progress_digest(p.context), driver=p.harness, review=False,
        capture=False, refactoring=True, requirements={"REQ-CORE-001": COMMAND},
        regression=fixtures.EXIT_CHECK)))
    with p.register.open("a") as register:
        register.write(f"| DEC-008 | 2026-12-30 | verification 01 {progress_digest(selection)} "
                       "| Checks | owner approved |\n")
    stage_inputs(p, True)
    output = p.observe(COMMAND)
    gates = [dict(command=COMMAND, exit=0, output=output),
             dict(command=fixtures.EXIT_CHECK, exit=0, output=p.observe(fixtures.EXIT_CHECK))]
    fixtures.verification_fixture(p, selection, p.evidence / "verification.json", (),
                                  gates=gates, slow=None, round=None)
    return output


def proof_history(p, source, proof, directory):
    """Fork at the same draft. Only the pre-witness writer can complete it with version 1."""
    draft = git_in(p.root, "rev-parse", "HEAD")
    legacy = version_one_proof(proof)
    bind_confirmed(p, source, legacy)
    refuse(p, "comparisons", "renew the version 1 approval", "dvt-proof version 2")
    roadmap_phase = isinstance(p, RoadmapScan)
    writer = "7bfe9fb97b9b78e8e5d0d5f6fdf08a46eae811a7"
    with old_writer(p, writer):
        approve(p)
        if roadmap_phase:
            output = roadmap_stage_verification(p, "objective-results.json")
        else:
            stage_inputs(p, True)
            output = p.observe(COMMAND)
        path, report, _ = record_stages(p, source, legacy, directory, True, output)
        assert report["version"] == 1 and "witness" not in report
    check_stage_results(p, [], "comparisons", "renew the version 1 approval")
    with old_writer(p, writer):
        if roadmap_phase:
            done = p.run("complete", "--phase", "01", "--harness", p.harness)
            assert done["completed_phases"] == ["01"]
            commit(p.root)
        else:
            finish_stages(p, path, report, None, 2)
    replay = p.run("evidence-check", "--phase", "01") if roadmap_phase else p.unit("complete")
    assert "unjudged_outcomes" not in replay
    assert replay["verification"]["evidence"][path.relative_to(p.root).as_posix()] == progress_digest(path)
    git_in(p.root, "reset", "--hard", draft)


def witness_cases(p, path, good, observed):
    ids = ["proposals", "comparisons"]
    check_stage_results(p, ids)
    with reversed_rule(p, "evidence_sufficient"):
        check_stage_results(p, ids, "comparisons", "evidence_sufficient")

    def rejected(report, detail):
        amend_report(p, path, report)
        check_stage_results(p, ids, "src/scan.py:comparisons", detail)

    def items(trace, detail):
        report = deepcopy(good)
        report["rows"][-1]["items"] = trace
        rejected(report, "comparisons: missing " + detail)

    execution = "distinct completed execution"
    items(observed["simulated"], execution)
    first, second = observed["serial"]
    run, = good["witness"]["commands"]
    left, right = [call for call in run["calls"] if call["entry"] == "comparisons"
                   and first["start"] <= call["start"] and call["finish"] <= second["finish"]]
    assert left["finish"] <= first["finish"] <= second["start"] <= right["start"]
    # Both outer windows span the serial pair, then both span just the first call.
    items([dict(first, finish=second["finish"]), dict(second, start=first["start"])], "positive intersection")
    items([first, dict(second, start=first["start"], finish=first["finish"])], execution)
    # Only the proposals witness fits these windows. Keep distinct comparison results.
    borrowed = deepcopy(good)
    borrowed["witness"]["commands"][0]["calls"] = [c for c in run["calls"] if c["entry"] == "proposals"]
    for item, other in zip(borrowed["rows"][-1]["items"], observed["proposals"], strict=True):
        item.update(start=other["start"], finish=other["finish"])
    rejected(borrowed, "comparisons: missing " + execution)
    rejected({k: v for k, v in good.items() if k != "witness"}, r"missing fields \['witness'\]")
    amend_report(p, path, good)

    p.scanner.write_text(STAGE_IMPLEMENTATION.replace("def comparisons(", "def substitute("))
    commit(p.root)
    options = [] if isinstance(p, RoadmapScan) else ["--milestone", "reader"]
    p.run("observe", "--phase", "01", *options, error="EVIDENCE",
          message="comparisons: define comparisons in src/scan.py")
    git_in(p.root, "reset", "--hard", "HEAD^")


def mandatory_stage_cases(p):
    path, good, observed = stage_project(p, False, mandatory=True)
    witness_cases(p, path, good, observed)
    serial = deepcopy(good)
    comparison = serial["rows"][-1]
    assert comparison["stage"] == "comparisons" and comparison["exit"] == 0
    comparison["items"] = observed["serial"]

    # This approval still requires unconditional overlap, even for a real dependency.
    linked = deepcopy(good)
    linked["rows"][-1].update(items=observed["chain"], constraint=COMPARISON_LINK)
    amend_report(p, path, linked)
    check_stage_results(p, ["proposals", "comparisons"], "comparisons",
                        "pending comparisons: dependency requires explicit approved scope or live overlap")

    amend_report(p, path, serial)
    refusal = dict(error="EVIDENCE", message="comparisons: missing positive intersection")
    if isinstance(p, RoadmapScan):
        candidate = git_in(p.root, "rev-parse", "HEAD")
        assert not (p.planning / "01-DVT-VERIFICATION.json").exists()
        args = ("complete", "--phase", "01")
        p.run(*args, **refusal)
        assert git_in(p.root, "rev-parse", "HEAD") == candidate
        amend_report(p, path, good)
        assert p.run(*args)["completed_phases"] == ["01"]
        return

    finish_stages(p, path, good, refusal, 2)
    path.write_text(json.dumps(serial))
    commit(p.root)
    p.unit("complete", error="BAD_RECORD", message="changed phase evidence: " + path.relative_to(p.root).as_posix())


def finish_stages(p, path, good, refusal, number):
    from test_usage_capture import fixture_driver

    candidate = git_in(p.root, "rev-parse", "HEAD")
    private = fixture_driver(p, harness=p.harness)

    def attest_candidate(**options):
        token = p.unit("status")["token"]
        return p.run("milestone", "attest", "--name", "reader", "--phase", PHASE, "--harness", p.harness,
                     "--expect", token, "--usage-stdin", private=private, **options)

    if refusal:
        attest_candidate(**refusal)
        assert git_in(p.root, "rev-parse", "HEAD") == candidate
        amend_report(p, path, good)
    result = attest_candidate()
    assert result["tested"] == good["head"] and result["approval_sha256"] == progress_digest(p.receipt)
    name = path.relative_to(p.root).as_posix()
    assert result["evidence"][name] == progress_digest(path)

    # Replay the selected command and its actual stdout with every retained public artifact.
    verification = path.with_name("verification.json")
    gate, = json.loads(verification.read_bytes())["gates"]
    files = [p.spec, p.receipt, p.notes / "phase-1-progress.json", p.root / result["attestation"]]
    files.extend(p.root / source for source in sorted(result["evidence"]))
    record = p.record("reader", PHASE, number, COMMAND, files, output=gate["output"])
    commit(p.root)
    done = p.unit("complete")
    assert done["status"] == "complete" and done["record_sha256"] == progress_digest(record)
    assert done["verification"]["evidence"][name] == progress_digest(path)
    assert "unjudged_outcomes" not in done
    return record


def test_stage_evidence(tmp_path):
    seen = set()
    mandatory, cases = [], []
    for side in ("dvtm", "dvtp"):
        for workflow in ("phase", "milestone"):
            home = tmp_path / side / workflow
            name = f"{side}/{workflow}"
            mandatory.append((f"{name}/mandatory", project_case, home / "mandatory", side, workflow,
                              mandatory_stage_cases))
            for effect in (False, True):
                label = "effect" if effect else "stages"
                cases.append((f"{name}/{label}", project_case, home / label, side, workflow, stage_cases, effect))
                seen.add((side, workflow, effect))
    run_cases(mandatory + cases)
    assert seen == {(side, workflow, effect) for side in ("dvtm", "dvtp")
                    for workflow in ("phase", "milestone") for effect in (False, True)}


def removal_row(outcome, old, new):
    return (f"| DEC-009 | 2026-12-30 | objective-change {outcome['id']} {old} {new} "
            f"| old: {outcome['behavior']} -> new: removed | owner approved |\n")


@contextmanager
def reversed_rule(p, rule_id):
    pack = p.plugin / "skills/components/references/phase-prerequisite-rules.json"
    saved = pack.read_bytes()
    model = json.loads(saved)
    rule = next(row for row in model["rules"] if row["id"] == rule_id)
    rule["consequent"] = {"absence": rule["antecedent"][0]}
    try:
        pack.write_text(json.dumps(model))
        yield
    finally:
        pack.write_bytes(saved)


def roadmap_scope(p):
    roadmap(p)
    source, proof = declarations()
    bind_confirmed(p, source, proof)
    approve(p)
    base = git_in(p.root, "rev-parse", "HEAD")
    original = p.context.read_text()
    context = p.context.relative_to(p.root).as_posix()
    blob = git_in(p.root, "hash-object", context)
    old = fixtures.plan_set_digest(p.first, p.second)
    state = p.planning / "STATE.md"
    assert old in state.read_text()
    p.run("advance", "--to", "gaps_found")
    commit(p.root)

    revised, remaining = deepcopy(source), deepcopy(proof)
    removed = revised["outcomes"].pop()
    dropped = remaining["rows"].pop()
    clause = revised["clauses"].pop("c2")
    assert removed["id"] == dropped["id"] == "comparisons"
    assert removed["clause"] == "c2" and clause == removed["behavior"]
    bind(p, revised, remaining)
    new = fixtures.plan_set_digest(p.first, p.second)
    assert new != old
    p.run("dedup-init", "01", "--gap-plan", "01-01", "--base", base)
    confirm_roadmap_source(p, revised, dec="DEC-008")
    register = p.register.read_text()
    ruling = removal_row(removed, old, new)

    def pending():
        refuse(p, "comparisons", "objective-change|scope|DEC-", comparison_ready=True)
        assert "phase_status: gaps_found" in state.read_text() and old in state.read_text()

    # Confirmation of the new source alone cannot authorize dropping an outcome.
    pending()
    for invalid in (ruling.replace("objective-change comparisons", "objective-change proposals"),
                    ruling.replace(old, digest(line("objectives", source))),
                    ruling.replace(new, digest(line("objectives", revised))),
                    ruling.replace("Parallelize comparisons", "Measure comparisons"),
                    ruling.replace("owner approved", "delegated (auto=true) approved"),
                    ruling.replace("owner approved", "review waiver"),
                    ruling + ruling.replace("objective-change", "unrelated"),
                    ruling + ruling.replace("DEC-009", "DEC-010")):
        p.register.write_text(register + invalid)
        commit(p.root)
        pending()

    p.register.write_text(register + ruling)
    p.blocked("commit|restore|comparisons", *APPROVE_SCAN)
    commit(p.root)
    with reversed_rule(p, "scope_change_valid"):
        refuse(p, "comparisons", "scope_change_valid", comparison_ready=True)
    approve(p)
    assert new in state.read_text()
    assert p.register.read_text() == register + ruling

    # As in mandatory_stage_cases, isolate completion after real plan approvals.
    assert not (p.planning / "01-DVT-VERIFICATION.json").exists()
    with (p.folder / "01-VERIFICATION.md").open("a") as verification:
        verification.write("\nComparisons deferred to phase 2.\n")
    with (p.folder / "01-DEFERRED.md").open("a") as ledger:
        ledger.write("| Comparisons | 01-VERIFICATION.md | Follow-up | Phase 2 |\n")

    # Keep the marker, description and owner label valid. Only the approved bytes differ.
    p.register.write_text(register + ruling.replace("2026-12-30", "2026-12-29"))
    stage_inputs(p, True)
    p.run("observe", "--phase", "01", error="EVIDENCE", message="comparisons")
    check_stage_results(p, ["proposals"], "comparisons", "DEC-|scope|objective-change|ruling")
    complete = ("complete", "--phase", "01")
    p.blocked("comparisons", *complete)
    assert "phase_status: verified" in state.read_text()

    p.register.write_text(register + ruling)
    commit(p.root)
    witness, output = observe_stages(p)
    record_stages(p, revised, remaining, p.evidence, False, output, witness)
    check_stage_results(p, ["proposals"])
    assert p.run(*complete)["completed_phases"] == ["01"]
    assert git_in(p.root, "rev-parse", f"{base}:{context}") == blob
    assert line("objectives", source) in original
    assert line("objectives", revised) in p.context.read_text()


def pending_comparisons(p, action, *terms, **options):
    refuse(p, "comparisons", *terms, action=action, **options)


def amend_comparisons(p, source, proof):
    from test_review_tool import PLAN_GRANT, plan_selection

    old = progress_digest(p.plan)
    revised, remaining = deepcopy(source), deepcopy(proof)
    removed = revised["outcomes"].pop()
    assert remaining["rows"].pop()["id"] == removed["id"] == "comparisons"
    assert revised["clauses"].pop(removed["clause"]) == removed["behavior"]
    plan = p.plan.read_text()
    selection = plan_selection(p.harness)
    assert plan.count(selection) == plan.count(line("objectives", source)) == 1
    plan = plan.replace(line("objectives", source), line("objectives", revised))
    p.plan.write_text(plan.replace(selection, plan_selection(p.harness, **PLAN_GRANT)))
    commit(p.root)
    check_brief(fixtures.triage_round(p, 2), revised)
    commit(p.root)
    reviewed = git_in(p.root, "rev-parse", "HEAD")
    new = progress_digest(p.plan)
    register = p.planning / "DECISIONS.md"
    ruling = removal_row(removed, old, new)

    def rule(delegated):
        if not delegated:
            p.rule(2)
            return
        grant = dict(project=p.project, planning_dir=p.planning.name, milestone="reader",
                     scope="plan", plan_sha256=new, decision="owner delegated (auto=true)")
        (p.notes / "auto-intake.md").write_text(line("decision", grant) + "\n")
        command = f"ruling: delegated (auto=true) amended {p.plan.relative_to(p.root)} sha256 {new}"
        p.gate = p.record("reader", "plan", 2, command, [p.plan], '"n/a -- ruling"')
        commit(p.root)

    for delegated in (False, True):
        for invalid in ("", ruling.replace("owner approved", "review exception"),
                        ruling.replace("owner approved", "delegated (auto=true) approved"),
                        ruling.replace(old, digest(line("objectives", source))),
                        ruling.replace(new, digest(line("objectives", revised))),
                        ruling + ruling.replace("objective-change", "unrelated")):
            if invalid:
                register.write_text(invalid)
                commit(p.root)
            rule(delegated)
            pending_comparisons(p, "setup", "scope_change_valid|objective-change|DEC-")
            git_in(p.root, "reset", "--hard", reviewed)

        # Even an exact row introduced by the plan ruling itself is too late.
        register.write_text(ruling)
        rule(delegated)
        pending_comparisons(p, "setup", "scope_change_valid|objective-change|DEC-")
        git_in(p.root, "reset", "--hard", reviewed)

        # A later decision cannot backfill a missing row at the original gate.
        rule(delegated)
        register.write_text(ruling)
        commit(p.root)
        pending_comparisons(p, "setup", "scope_change_valid|objective-change|DEC-")
        git_in(p.root, "reset", "--hard", reviewed)

    register.write_text(ruling)
    commit(p.root)
    authorized = git_in(p.root, "rev-parse", "HEAD")
    rule(False)
    assert p.unit("setup")["plan_sha256"] == new
    git_in(p.root, "reset", "--hard", authorized)
    rule(True)
    with reversed_rule(p, "scope_change_valid"):
        pending_comparisons(p, "setup", "scope_change_valid")
    approved = p.unit("setup")
    assert approved["status"] == "plan_approved" and approved["plan_sha256"] == new
    assert approved["plan_record"] == "002-plan.md" and register.read_text() == ruling
    return revised, remaining


def scope_receipts(p, source, proof):
    base = git_in(p.root, "rev-parse", "HEAD")
    partial = dict(proof, rows=proof["rows"][:1])
    for delegated in (False, True):
        initial_approval(p, delegated=delegated)
        bind(p, source, partial)
        pending_comparisons(p, "check", "proof|row|missing")
        bind(p, source, partial, prose=line("obligation", dict(id="comparisons", defer="later")))
        pending_comparisons(p, "check", "deferral")
        bind(p, source, proof)
        assert p.unit("check")["status"] == "ready"
        previous = progress_digest(p.receipt)
        spec = p.spec.read_text().replace(line("proof", proof), line("proof", partial))
        p.spec.write_text(spec + "dvt-clarification " + previous + "\n")
        row = dict(json.loads(p.receipt.read_bytes()), previous=previous, spec_sha256=progress_digest(p.spec),
                   proof_sha256=digest(line("proof", partial)), obligations={"proposals": ["REQ-CORE-001"]})
        p.decide(p.notes, row)
        p.receipt.write_text(json.dumps(row))
        commit(p.root)
        pending_comparisons(p, "check", "proof|row|missing")
        git_in(p.root, "reset", "--hard", base)


def close_stages(p, record, number, amended, *, unjudged=None):
    from test_review_tool import fixture_round

    home = p.notes.parent
    verification = home / "evidence/close/verification.json"
    output = p.observe(fixtures.BOTH)
    assert "1 passed" in output
    question = "Who archives the result?"
    residual = "Leave comparisons for later and archive the decision." if amended else "Archive both stage reports."
    sweep = {question: dict(residual=residual, owner="project owner")}
    fixtures.verification_fixture(p, p.plan, verification, (), sweep=sweep,
                                  gates=[dict(command=fixtures.BOTH, exit=0, output=output)])
    commit(p.root)
    prior = [p.plan, *sorted(home.glob("???-plan.md")), record, verification]
    review = p.notes / "reviews/close-r1"
    fixture_round(p, review, files=prior, driver=p.harness)
    commit(p.root)
    token = p.unit("status")["token"]
    register = p.planning / "DECISIONS.md"
    if amended:
        reviewed = git_in(p.root, "rev-parse", "HEAD")
        register.unlink()
        commit(p.root)
        pending_comparisons(p, "attest-close", "scope|DEC-", expect=token)
        assert not verification.with_name("attestation.json").exists()
        git_in(p.root, "reset", "--hard", reviewed)

    result = p.unit("attest-close", expect=token)
    assert result["reviewer"] == ("claude" if p.harness == "codex" else "codex")
    receipt = p.root / result["attestation"]
    ruling = p.notes / "close-ruling.md"
    decision = dict(scope="close", decision="owner approved", milestone="reader", project=p.project,
                    planning_dir=p.planning.name, plan_sha256=progress_digest(p.plan),
                    attestation_sha256=progress_digest(receipt))
    ruling.write_text(line("decision", decision) + "\n")
    files = [*prior, *sorted(review.iterdir()), receipt, ruling]
    close = p.record("reader", "close", number, fixtures.BOTH, files, output=output)
    commit(p.root)
    closed = p.unit("close")
    assert closed["status"] == "closed" and closed["record_sha256"] == progress_digest(close)
    raw = receipt.read_bytes()
    assert b'"unjudged_outcomes"' not in raw
    assert closed["verification"] == json.loads(raw)
    if unjudged is None:
        assert "unjudged_outcomes" not in result and "unjudged_outcomes" not in closed
    else:
        assert result["unjudged_outcomes"] == closed["unjudged_outcomes"] == unjudged
    if amended:
        saved = register.read_bytes()
        for changed in (saved.replace(b"2026-12-30", b"2026-12-29"), b""):
            register.write_bytes(changed)
            commit(p.root)
            for action in ("complete", "close", "refresh-close"):
                pending_comparisons(p, action, "scope|DEC-")
        register.write_bytes(saved)
        commit(p.root)
        assert p.unit("close") == closed


def milestone_scope(p, amended):
    source, proof = declarations()
    declare_stages(p, source)
    original = git_in(p.root, "rev-parse", "HEAD")
    plan = p.plan.relative_to(p.root).as_posix()
    blob = git_in(p.root, "hash-object", plan)
    if amended:
        source, proof = amend_comparisons(p, source, proof)
    else:
        scope_receipts(p, source, proof)
    initial_approval(p, delegated=not amended)
    if not amended:
        proof_history(p, source, proof, p.notes.parent / "evidence/phase-1")
    bind(p, source, proof)
    approve(p)
    p.transition("pause")
    if amended:
        paused = git_in(p.root, "rev-parse", "HEAD")
        token = p.unit("status")["token"]
        (p.planning / "DECISIONS.md").unlink()
        commit(p.root)
        pending_comparisons(p, "resume", "scope|DEC-", expect=token)
        git_in(p.root, "reset", "--hard", paused)
    p.transition("resume")
    assert p.unit("status")["status"] == "active"

    p.tests.write_text(STAGE_EXIT_TEST)
    path, good, observed = stage_results(p, source, proof, p.notes.parent / "evidence/phase-1", True)
    ids = ["proposals"] if amended else ["proposals", "comparisons"]
    assert [row["id"] for row in good["rows"]] == ids
    if amended:
        check_stage_results(p, ids)
    else:
        witness_cases(p, path, good, observed)
    missing = deepcopy(good)
    missing["rows"].pop()
    amend_report(p, path, missing)
    check_stage_results(p, ids, ids[-1], "missing result row")
    serial = deepcopy(good)
    serial["rows"][-1]["items"] = observed["serial_proposals" if amended else "serial"]
    exception = deepcopy(serial)
    exception["rows"][-1]["review_exception"] = True
    amend_report(p, path, exception)
    check_stage_results(p, ids, ids[-1], "review|exception|field|key|unexpected")
    amend_report(p, path, serial)
    refusal = dict(error="EVIDENCE", message=ids[-1] + ": missing positive intersection")
    number = 3 if amended else 2
    record = finish_stages(p, path, good, refusal, number)
    close_stages(p, record, number + 1, amended)
    assert git_in(p.root, "rev-parse", f"{original}:{plan}") == blob
    assert json.loads(path.read_bytes()) == good


# Phase 3 cases 4 and 5 only. All scope decisions belong to disposable projects.
def scope_round(p, source, number=2, *, reformat=False):
    from test_review_tool import PLAN_GRANT, plan_selection

    old = progress_digest(p.plan)
    plan = p.plan.read_text()
    previous, = (s for s in plan.splitlines() if "dvt-objectives" in s)
    selection, = (s for s in plan.splitlines(keepends=True) if s.startswith("dvt-plan-review "))
    grant = dict(PLAN_GRANT, rounds=list(range(1, number + 1)), budget=number)
    declaration = "dvt-objectives " + json.dumps(source, sort_keys=True) if reformat else line("objectives", source)
    plan = plan.replace(previous, declaration)
    p.plan.write_text(plan.replace(selection, plan_selection(p.harness, **grant)))
    commit(p.root)
    check_brief(fixtures.triage_round(p, number), source)
    return old, progress_digest(p.plan)


def scope_transition_case(p, case):
    source, proof = declarations()
    if case == "pipe":
        source["outcomes"][1]["behavior"] = "Compare A | B outputs"
    elif case == "code-pipe":
        source["outcomes"][1]["behavior"] = "Stream `producer | consumer` output"
    declare_stages(p, source)
    register = p.planning / "DECISIONS.md"
    if case == "reformat":
        scope_round(p, source, reformat=True)
    else:
        reduced = deepcopy(source)
        removed = reduced["outcomes"].pop(0 if case == "wrong-outcome" else 1)
        del reduced["clauses"][removed["clause"]]
        first = removal_row(removed, *scope_round(p, reduced))
    renewal = case in ("void-receipt", "void-checkpoint")
    if renewal or case in ("restore", "checkpoint", "reformat", "altered-row"):
        if case == "altered-row":
            register.write_text(first)
            commit(p.root)
            register.write_text(first.replace("2026-12-30", "2026-12-29"))
        p.rule(2)
        if case == "reformat":
            p.unit("setup", error="COVERAGE", message="restore the original approved objective declaration")
        else:
            pending_comparisons(p, "setup", "scope_change_valid|objective-change|DEC-")
        if case == "checkpoint":
            (p.notes / "phase-1-progress.json").write_text("{}\n")
            commit(p.root)
        if renewal:
            initial_approval(p)
            bind(p, reduced, dict(proof, rows=proof["rows"][:1]))
            pending_comparisons(p, "check", "scope_change_valid|objective-change|DEC-")
            if case == "void-checkpoint":
                p.historical_start(p.notes)
        scope_round(p, source, 3)
        p.rule(3)
        if renewal:
            bind(p, source, proof, renew=True)
        if case in ("checkpoint", "void-checkpoint"):
            pending_comparisons(p, "setup", "scope_change_valid|objective-change|DEC-")
            if renewal:
                pending_comparisons(p, "check", "scope_change_valid|objective-change|DEC-")
            return
        assert p.unit("setup")["plan_record"] == "003-plan.md"
        if renewal:
            ready = p.unit("check")
            assert ready["plan_record"] == "003-plan.md" and ready["status"] == "ready"
            assert p.unit("status")["approval_sha256"] == progress_digest(p.receipt)
            p.transition("start", token=ready["token"])
            assert p.unit("status")["status"] == "active"
        return

    if case == "wrong-outcome":
        first = first.replace("objective-change proposals", "objective-change comparisons")
    register.write_text(first.replace("A | B", r"A \| B"))
    commit(p.root)
    p.rule(2)
    if case == "wrong-outcome":
        refuse(p, "proposals", "scope_change_valid|objective-change|DEC-", action="setup")
        return
    assert p.unit("setup")["status"] == "plan_approved"
    if case in ("pipe", "code-pipe"):
        return

    # Keep the last decision intact while withdrawing only the intermediate one.
    proposal, = reduced["outcomes"]
    previous = proposal.copy()
    proposal["behavior"] = "Parallelize proposals in pairs"
    second = removal_row(previous, *scope_round(p, reduced, 3)).replace("DEC-009", "DEC-010")
    second = second.replace("new: removed", "new: " + proposal["behavior"])
    register.write_text(first + second)
    commit(p.root)
    p.rule(3)
    assert p.unit("setup")["plan_record"] == "003-plan.md"
    register.write_text(second)
    commit(p.root)
    pending_comparisons(p, "setup", "scope|DEC-")


def scope_draft(p):
    source, _ = declarations()
    p.notes.mkdir(parents=True)
    p.plan.write_text("# Scan\nO1 List all files.\n" + line("mvp", fixtures.MVP) + "\n"
                      + line("close", fixtures.CLOSE) + "\n" + line("objectives", source) + "\n")
    p.review_plan(p.plan, p.harness)
    return source


def corrected_ruling(p, defect="no-delta"):
    source = scope_draft(p)
    commit(p.root)  # Retain the completed review before editing the draft.
    original = line("objectives", source)
    edits = {"list": "- " + original, "comma": original[:-1] + ",}", "truncated": original[:-1],
             "no-delta": original + "\nSpecify stable output order."}
    p.plan.write_text(p.plan.read_text().replace(original, edits[defect]))
    p.rule()
    if defect == "no-delta":
        p.unit("setup", error="PLAN_REVIEW", message="dvt-plan-delta")
        source["outcomes"][1]["behavior"] = "Parallelize comparisons in pairs"
    else:
        p.unit("setup", error="COVERAGE", message="dvt-objectives")
        del source["clauses"]["c2"]
        source["outcomes"].pop()
    scope_round(p, source)
    p.rule(2)
    if defect == "no-delta":
        assert p.unit("setup")["status"] == "plan_approved"
    else:
        p.unit("setup", error="COVERAGE", message="original objective clause c2")


def early_ruling(p):
    import runpy

    scope_draft(p)
    out = p.notes / "reviews/plan-r1"
    ledger = out / "FINDINGS.md"
    classified = ledger.read_bytes()
    review = runpy.run_path(str(p.plugin / "skills/process-phase/scripts/review_tool.py"))
    ledger.write_text(review["ledger_text"](out, plan=True))
    p.rule()
    p.unit("setup", error="PLAN_REVIEW", message="retain a classification on the draft")
    ledger.write_bytes(classified)
    p.rule(2)
    assert p.unit("setup")["plan_record"] == "002-plan.md"

    settings = p.root / ".devtools/review_tool.settings.json"
    settings.write_text(json.dumps(dict(timeout_minutes=30)))
    p.rule(3)
    p.unit("setup", error="PLAN_REVIEW", message="review settings changed before approval")
    settings.unlink()
    p.rule(4)
    assert p.unit("setup")["plan_record"] == "004-plan.md"


def retained_ruling(p):
    from test_review_tool import DEFECT, fixture_answer, plan_ledger, plan_row

    source = scope_draft(p)
    out = p.notes / "reviews/plan-r1"
    reviewed = progress_digest(p.plan)
    row = plan_row("claude" if p.harness == "codex" else "codex", Class="blocking",
                   Action="add", Obligation="O1", Target="", Disposition="open")
    fixture_answer(out, DEFECT, plan_ledger(row))
    commit(p.root)
    p.plan.write_text(p.plan.read_text() + "List both files in sorted order.\n")
    commit(p.root)
    repair = git_in(p.root, "rev-parse", "HEAD")
    git_in(p.root, "tag", "repair")
    row.update(Disposition="fixed", Notes="test_lists_files", **{"Repaired at": "repair"})
    ledger = out / "FINDINGS.md"
    ledger.write_text(plan_ledger(row))
    p.rule(delta=dict(reviewed=reviewed, ruled=progress_digest(p.plan), reason="Specify listing order"))
    assert p.unit("setup")["status"] == "plan_approved"
    git_in(p.root, "commit", "--allow-empty", "-qm", "Later work")
    git_in(p.root, "tag", "-f", "repair")
    fault = "retain reviewed drafts, classifications and repairs in order"
    p.unit("setup", error="PLAN_REVIEW", message=fault)
    row["Repaired at"] = repair
    ledger.write_text(plan_ledger(row))
    commit(p.root)
    source["outcomes"][1].update(kind="live-effect", observations=["effect", "outputs"])
    scope_round(p, source)
    p.rule(2)
    refuse(p, fault + "|pending comparisons", action="setup")
    git_in(p.root, "tag", "-f", "repair", repair)
    pending_comparisons(p, "setup", "scope|DEC-")


def delegated_ranges(p):
    roadmap(p)
    source, proof = declarations()
    proof["rows"][1]["observations"].remove("positive-overlap")
    bind_confirmed(p, source, proof)
    refuse(p, "comparisons", "positive-overlap", comparison_ready=True)
    bind_confirmed(p, *declarations())
    register = p.register.read_text()
    row = "| DEC-{:03d} | 2026-12-30 | {} | Rule | delegated (auto=true) approved |\n"
    for decision in ("Approve plans for phases 1 and 2", "Approve plans for phase 0 to 2",
                     "Approve plans from phase 0 onward", "Approve plans for phase 0 and later",
                     "Approve plans for phase 0+", "Delegate phase 1 gates", "Delegate plan approval",
                     "Approve all gates through close", "Delegate all approvals", "Proceed without asking",
                     "Adopt incremental GND", "Approve the release checklist", "hook-exception 01 and all gates"):
        p.register.write_text(register + row.format(8, decision))
        commit(p.root)
        refuse(p, "DEC-008", "delegated approval requires independent plan review", "narrow")
    p.register.write_text(register + row.format(8, "hook-exception 01")
                          + row.format(9, "Delegate phases 2-4 and 6 gates"))
    commit(p.root)
    approve(p)


def scope_branch(p, missing):
    roadmap(p)
    source, proof = declarations()
    if not missing:
        proof_history(p, source, proof, p.evidence)
    bind_confirmed(p, source, proof)
    state = p.planning / "STATE.md"
    if missing:
        git_in(p.root, "switch", "-q", "main")
        git_in(p.root, "merge", "--ff-only", "phase/01-scan")
        state.write_text("".join(s for s in state.read_text().splitlines(True) if not s.startswith("phase_branch:")))
        commit(p.root)
    approve(p)
    if not missing:
        branch = "phase/01-other"
        git_in(p.root, "switch", "-qc", branch)
        check_stage_results(p, [], "01", "select the approved phase branch")
        assert p.run("branch", "--set", branch)["phase_branch"] == branch
        commit(p.root)
    path, good, observed = stage_results(p, source, proof, p.evidence, True)
    if missing:
        check_stage_results(p, ["proposals", "comparisons"])
    else:
        witness_cases(p, path, good, observed)
    assert p.run("complete", "--phase", "01")["completed_phases"] == ["01"]


def test_scope_at_close(tmp_path):
    # Start the longest cases on both sides first.
    checks = [
        ("milestone/amended", "milestone", milestone_scope, True),
        ("milestone/full", "milestone", milestone_scope, False),
        ("phase", "phase", roadmap_scope),
        ("ranges", "phase", delegated_ranges),
    ]
    for missing in (True, False):
        checks.append((f"branch-{missing}", "phase", scope_branch, missing))
    for case in ("restore", "checkpoint", "void-receipt", "void-checkpoint", "reformat", "altered-row",
                 "wrong-outcome", "intermediate", "pipe", "code-pipe"):
        checks.append((case, "milestone", scope_transition_case, case))
    checks.append(("early-ruling", "milestone", early_ruling))
    checks.append(("review-fault", "milestone", retained_ruling))
    for defect in ("no-delta", "list", "comma", "truncated"):
        checks.append((defect, "milestone", corrected_ruling, defect))
    cases = [(f"{side}/{name}", project_case, tmp_path / side / name, side, workflow, case, *args)
             for name, workflow, case, *args in checks for side in ("dvtm", "dvtp")]

    with ThreadPoolExecutor(max_workers=1) as pool:
        auto = pool.submit(
            subprocess.run, [sys.executable, "-I", "-B", "devtools/auto_close.py"], cwd=fixtures.ROOT,
            stdin=subprocess.DEVNULL, capture_output=True, timeout=780,
        )
        run_cases(cases)
        result = auto.result()
    assert result.returncode == 0, result.stderr.decode(errors="replace")
    assert result.stdout == b"auto close: dvtm dvtp, 1 prompt each, 4 reviews each, 2 verified, 0 skipped\n"
