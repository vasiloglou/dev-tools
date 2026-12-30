"""Offline installed milestone from one automatic grant through verified close.

The companion supplies owner = Owner(tmp_path / "rights", side, p) after project
initialization and before planning. owner.allow(stage) checks the same project
before plan, phase-1, phase-1-retry, phase-2 and close. owner.finish() returns
the total number of prompts. The paired runner bounds the entire scenario.
"""
import json
import os
from pathlib import Path
import sys

import pytest

from test_auto_close_runner import Owner
from test_objective_coverage import amend_report, check_stage_results, digest, line, project
from test_review_tool import fixture_round
from test_tools import (CLOSE, MVP, MvpProject, commit, fixture_objectives, fixture_result_proof,
                        git_in, progress_digest, verification_fixture)
from test_usage_capture import fixture_driver


COMMAND = "python tests/test_scan.py"
DELEGATED = "delegated (auto=true) approved"
GRANT = "owner delegated (auto=true)"
INITIAL_GRANT = (
    "Owner grants auto=true for reader through verified close with offline reviews only.\n"
    "For this standalone fixture the owner approves the missing commit hook exception "
    "for phase-1 and phase-2 only.\n"
)


def read(path):
    return json.loads(path.read_bytes())


def head(p):
    return git_in(p.root, "rev-parse", "HEAD")


def decision(path, scope, verdict, **fields):
    with path.open("a") as stream:
        stream.write("\n" + line("decision", dict(scope, decision=verdict, **fields)) + "\n")
    return progress_digest(path)


class AutoProject(MvpProject):
    """Keep each earlier delegation intact when the next spec is approved."""

    def decide(self, notes, receipt):
        assert receipt["decision"] == DELEGATED and receipt["format"] == "milestone-phase/3"
        scope = {k: receipt[k] for k in ("project", "planning_dir", "milestone", "phase",
                                         "plan_sha256", "spec_sha256")}
        scope["scope"] = "spec"
        intake = notes / "auto-intake.md"
        assert intake.read_text().startswith(INITIAL_GRANT)
        assert receipt["phase"] in ("phase-1", "phase-2") and receipt["hook_exception"] == "owner approved"
        grant = decision(intake, scope, GRANT)
        ruling = notes / (receipt["phase"] + "-ruling.md")
        receipt.update(delegation_sha256=grant,
                       ruling_sha256=decision(ruling, scope, DELEGATED, hook_exception=receipt["hook_exception"],
                                              delegation_sha256=grant))


def plan(p):
    p.notes.mkdir(parents=True, exist_ok=True)
    # Record the phase exceptions from the single fixture answer before any review.
    (p.notes / "auto-intake.md").write_text(INITIAL_GRANT)
    p.objectives = True
    p.scan_source = fixture_objectives(("O1", "phase-1", "Write and read back the first report"),
                                       ("O2", "phase-2", "Write and read back the uppercase summary"))
    core = dict(MVP, outcome="Write the first report", requirement="READ", command=COMMAND,
                expected="Read back report:alpha")
    close = dict(CLOSE, phases=["phase-1", "phase-2"], requirements={"exit": COMMAND})
    p.plan.write_text("\n".join(["# Reports", p.scan_source, line("mvp", core), line("close", close), ""]))
    p.review_plan(p.plan, p.harness)
    scope = dict(project=p.project, planning_dir=p.planning.name, milestone="reader",
                 scope="plan", plan_sha256=progress_digest(p.plan))
    decision(p.notes / "auto-intake.md", scope, GRANT)
    command = f"ruling: {DELEGATED} {p.plan.relative_to(p.root)} sha256 {progress_digest(p.plan)}"
    p.gate = p.record("reader", "plan", 1, command, [p.plan], '"n/a -- ruling"')
    commit(p.root)
    setup = p.unit("setup")
    assert setup["status"] == "plan_approved" and setup["plan_record_sha256"] == progress_digest(p.gate)
    assert not setup["legacy_plan_review"]
    return check_review(p, "plan", git_in(p.root, "rev-parse", "HEAD^"))


ASSERTIONS = '''from pathlib import Path
from tempfile import TemporaryDirectory
import json
import runpy

observed = {}


def exercise(key, module, expected):
    write = runpy.run_path(module)["write"]
    with TemporaryDirectory() as folder:
        path = Path(folder) / key
        output = write(path, "alpha")
        readback = path.read_text()
        assert output == readback == expected
        observed[key] = [output, readback]


exercise("O1", "src/reader.py", "report:alpha")
'''


def implement(p, number):
    first = number == 1
    module = "reader" if first else "scan"
    path = f"src/{module}.py"
    (p.root / "src").mkdir(exist_ok=True)
    expression = '"report:" + value' if first else 'value.upper()'
    (p.root / path).write_text(f"def write(path, value):\n    output = {expression}\n"
                               "    path.write_text(output)\n    return output\n")
    p.tests.parent.mkdir(exist_ok=True)
    extra = '' if first else 'exercise("O2", "src/scan.py", "ALPHA")\n'
    p.tests.write_text(ASSERTIONS + extra + "print(json.dumps(observed))\n")
    description = "Write the first report." if first else "Write the uppercase summary."
    p.prove_index(**{module: (description, path)})
    cases = read(p.root / "docs/components/verification.json")["cases"]
    expected = {"demo.reader"} if first else {"demo.reader", "demo.scan"}
    assert {case["component"] for case in cases} == expected
    commit(p.root)
    return head(p)


def verify(p, approval, folder, **extra):
    output = p.observe(COMMAND)
    expected = {"O1": ["report:alpha"] * 2}
    if folder.name != "phase-1":
        expected["O2"] = ["ALPHA"] * 2
    assert json.loads(output) == expected
    verification_fixture(p, approval, folder / "verification.json", (),
                         gates=[dict(command=COMMAND, exit=0, output=output)], **extra)
    return output


def evidence(p, spec, approval, tested, output):
    proof = fixture_result_proof(spec)
    key = proof["id"]
    actual, readback = json.loads(output)[key]
    expected = {"O1": "report:alpha", "O2": "ALPHA"}[key]
    item = dict(work=key, input_sha256=digest("alpha"), expected_sha256=digest(expected),
                output_sha256=digest(actual), readback_sha256=digest(readback))
    row = {k: proof[k] for k in ("id", "kind", "phase", "path", "command")}
    row.update(stage=key, mode="live", exit=0, items=[item],
               implementation_sha256=progress_digest(p.root / proof["path"]))
    return dict(version=1, head=tested, objectives_sha256=read(approval)["objectives_sha256"], rows=[row])


def check_review(p, scope, reviewed, attested=None):
    folder = p.notes / "reviews" / f"{scope}-r1"
    brief, run = read(folder / "brief.json"), read(folder / "run.json")
    subject = "phase" if scope.startswith("phase-") else scope
    peer = "claude" if p.harness == "codex" else "codex"
    assert brief["subject"] == subject and brief["head"] == reviewed and brief["dirty"] is False
    assert run["state"] == "done" and run["exit"] == 0 and run["reviewer"] == peer
    assert run["brief_sha256"] == progress_digest(folder / "BRIEF.md")
    assert run["review_sha256"] == progress_digest(folder / "review.md")
    assert "VERDICT: APPROVE" in (folder / "review.md").read_text()
    assert (folder / "FINDINGS.md").read_text().strip() == "No findings."
    if attested is not None:
        assert attested["reviewer"] == peer and attested["driver"] == p.harness
        for path in folder.iterdir():
            assert attested["evidence"][str(path.relative_to(p.root))] == progress_digest(path)
    return folder


def phase_run(p, number, records, allow):
    phase = f"phase-{number}"
    allow(phase)
    first = number == 1
    p.approve(phase, "READ" if first else "SUMMARY", COMMAND, None if first else records[-1], delegated=True)
    spec, approval, progress = [p.notes / f"{phase}-{name}" for name in ("spec.md", "approval.json", "progress.json")]
    ready = p.unit("check", phase=phase)
    assert ready["status"] == "ready" and ready["decision"] == DELEGATED
    assert ready["paths"] == ["src/reader.py" if first else "src/scan.py", "tests/test_scan.py"]
    started = p.unit("start", phase=phase, expect=ready["token"])
    assert started["status"] == "active" and started["hook_exception"] == "owner approved"
    assert started["readiness_exit"] == 1 and started["readiness"]["hook"]["state"] == "missing"
    commit(p.root)
    active = p.unit("status", phase=phase)
    assert active["status"] == "active" and active["approval_sha256"] == progress_digest(approval)
    assert active["review_base"] == ready["head"] == started["head"]
    tested = implement(p, number)
    folder = p.notes.parent / "evidence" / phase
    report = folder / "objective-results.json"
    review = p.notes / "reviews" / f"{phase}-r1"
    fixture_round(p, review, active["review_base"], [spec], driver=p.harness)
    output = verify(p, approval, folder)
    proof = evidence(p, spec, approval, tested, output)
    report.write_text(json.dumps(dict(proof, rows=[]) if first else proof))
    commit(p.root)
    private = fixture_driver(p, phase=phase, harness=p.harness)

    def attest(token, **options):
        return p.run("milestone", "attest", "--name", "reader", "--phase", phase, "--harness", p.harness,
                     "--expect", token, "--usage-stdin", private=private, **options)

    failure = None
    if first:
        before = p.unit("status", phase=phase)
        assert before["status"] == "active"
        failure = "O1: missing result row"
        attest(before["token"], error="EVIDENCE", message=failure)
        assert p.unit("status", phase=phase) == before and head(p) == before["head"]
        assert not (folder / "attestation.json").exists()
        allow("phase-1-retry")
        # Correct only the report. Rewriting verification.json here would select the failed evidence commit.
        amend_report(p, report, proof)
        assert head(p) != before["head"] and git_in(p.root, "rev-parse", "HEAD^") == tested
        rerun = p.observe(COMMAND)
        assert rerun == output and evidence(p, spec, approval, tested, rerun) == read(report)
        check_stage_results(p, ["O1"])

    current = p.unit("status", phase=phase)
    assert current["status"] == "active" and current["head"] == head(p)
    if first:
        assert current["token"] != before["token"]
    result = attest(current["token"])
    assert result["tested"] == tested and result["revision"] == current["head"]
    assert result["approval_sha256"] == progress_digest(approval)
    assert result["evidence"][str(report.relative_to(p.root))] == progress_digest(report)
    receipt = p.root / result["attestation"]
    files = [spec, approval, progress, receipt, *(p.root / name for name in sorted(result["evidence"]))]
    record = p.record("reader", phase, number + 1, COMMAND, files, output=output)
    commit(p.root)
    done = p.unit("complete", phase=phase)
    assert done["status"] == "complete" and done["record_sha256"] == progress_digest(record)
    assert done["record_revision"] == head(p) and done["verification"] == read(receipt)
    records.append(record)
    return failure, check_review(p, phase, tested, done["verification"])


def close_run(p, records):
    folder = p.notes.parent / "evidence/close"
    tested = head(p)
    output = verify(p, p.plan, folder, sweep={"Who archives the result?": {"answer": "The project owner."}})
    commit(p.root)
    reviewed = head(p)
    prior = [p.plan, p.gate, *records, folder / "verification.json"]
    review = p.notes / "reviews/close-r1"
    fixture_round(p, review, files=prior, driver=p.harness)
    commit(p.root)
    terminal = p.unit("status", phase="phase-2")
    assert terminal["status"] == "complete"
    result = p.unit("attest-close", phase="phase-2", expect=terminal["token"])
    receipt = p.root / result["attestation"]
    assert result["tested"] == tested and result["revision"] == head(p)
    assert result["attestation_sha256"] == progress_digest(receipt)
    scope = dict(scope="close", milestone="reader", project=p.project, planning_dir=p.planning.name,
                 plan_sha256=progress_digest(p.plan), attestation_sha256=progress_digest(receipt))
    grant, ruling = p.notes / "close-delegation.md", p.notes / "close-ruling.md"
    decision(ruling, scope, DELEGATED, delegation_sha256=decision(grant, scope, GRANT))
    files = [*prior, *sorted(review.iterdir()), receipt, grant, ruling]
    record = p.record("reader", "close", 4, COMMAND, files, output=output)
    commit(p.root)
    closed = p.unit("close", phase="phase-2")
    assert closed["status"] == "closed" and closed["record"] == record.name
    assert closed["record_sha256"] == progress_digest(record) and closed["verification"] == read(receipt)
    assert p.unit("refresh-close", phase="phase-2") == closed
    revision = git_in(p.root, "log", "-1", "--format=%H", "--", str(record.relative_to(p.root)))
    assert revision == head(p)
    return closed["record_sha256"], revision, check_review(p, "close", reviewed, closed["verification"])


@pytest.mark.parametrize("side", ["dvtm", "dvtp"])
def test_auto_close(tmp_path, side, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("DVT_PYTHON", sys.executable)
    monkeypatch.setenv("TMPDIR", str(tmp_path))
    p = project(tmp_path / "installation", side, "milestone", AutoProject)
    p.env["TMPDIR"] = str(tmp_path)
    owner = Owner(tmp_path / "rights", side, p)
    stages, records = [], []

    def allow(stage):
        owner.allow(stage)
        stages.append(stage)

    allow("plan")
    reviews = {plan(p)}
    failure, first = phase_run(p, 1, records, allow)
    _, second = phase_run(p, 2, records, allow)
    allow("close")
    sha, revision, last = close_run(p, records)
    reviews.update((first, second, last))
    prompts = owner.finish()
    assert prompts == 1 and len(reviews) == 4 and failure
    assert stages == ["plan", "phase-1", "phase-1-retry", "phase-2", "close"]
    if os.environ.get("DVT_AUTO_REPORT"):
        report = dict(version=1, provider=side, prompts=prompts, stages=stages, coverage_failure=failure,
                      record_sha256=sha, revision=revision, reviews=len(reviews))
        (Path(os.environ["DVT_AUTO_REPORT"]) / f"{side}.json").write_text(json.dumps(report) + "\n")
