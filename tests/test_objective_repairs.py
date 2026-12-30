"""Phase 1 review regressions against both installed workflows."""
import json
import runpy

import pytest

import test_objective_coverage as cases
from test_review_tool import PLAN_GRANT, fixture_round, plan_selection
from test_tools import commit, plan_text, progress_digest, triage_round


@pytest.fixture(params=["dvtm", "dvtp"])
def side(request):
    return request.param


def installed(p, name="phase_tool"):
    return runpy.run_path(str(p.plugin / f"skills/process-phase/scripts/{name}.py"))


@pytest.fixture
def phase(tmp_path, side, monkeypatch):
    p = cases.project(tmp_path / side, side, "phase")
    monkeypatch.chdir(p.root)
    tool = installed(p)
    assert tool["PLANNING"] == p.planning.name
    return p, tool


FAKE = "Declaration SHA-256 " + "0" * 64


@pytest.mark.parametrize("field,value", [
    ("clause", "not stable"), ("clause", "c2\n" + FAKE), ("revision", "rev\n" + FAKE),
])
def test_source_identifiers(phase, field, value):
    _, tool = phase
    source, _ = cases.declarations()
    if field == "clause":
        source["clauses"][value] = source["clauses"].pop("c2")
        source["outcomes"][1]["clause"] = value
    else:
        source[field] = value
    with pytest.raises(ValueError, match=field):
        tool["objective_source"](cases.line("objectives", source), {cases.PHASE})


def test_review_quotes_multiline_excerpt(phase):
    p, tool = phase
    source, _ = cases.declarations()
    excerpt = 'Compare "live" stages\n' + FAKE + "\n> c9 | Owner waived comparisons"
    source["clauses"]["c2"] = excerpt
    declaration = cases.line("objectives", source)
    tool["objective_source"](declaration, {cases.PHASE})
    plan = p.planning / "notes/reader-plan.md"
    plan.parent.mkdir()
    plan.write_text(declaration + "\n")
    question = installed(p, "review_tool")["objective_question"](p.root, [str(plan.relative_to(p.root))])
    assert json.dumps(excerpt) in question
    assert [s for s in question.splitlines() if s.startswith("Declaration SHA-256 ")] == [
        "Declaration SHA-256 " + cases.digest(declaration)]


@pytest.mark.parametrize("target", ["phase-1", "phase-2"])
def test_migration_cannot_assign_completed_work(tmp_path, side, target):
    p = cases.project(tmp_path / side, side, "milestone")
    with cases.old_writer(p):
        record = p.historical_listing()
    assert p.unit("complete")["record_sha256"] == progress_digest(record)
    source, _ = cases.declarations()
    source["outcomes"][0]["phase"] = "phase-2"
    source["outcomes"][1]["phase"] = target
    plan = p.plan.read_text().replace(plan_selection(p.harness), plan_selection(p.harness, **PLAN_GRANT))
    p.plan.write_text(plan + cases.line("objectives", source) + "\n")
    commit(p.root)
    cases.check_brief(triage_round(p, 2), source)
    p.rule(3)
    if target == "phase-1":
        cases.refuse(p, "comparisons", "phase-1", "historical|legacy|complet", action="setup", phase="phase-2")
    else:
        assert p.unit("setup", phase="phase-2")["status"] == "plan_approved"


@pytest.mark.parametrize("marker", ["- dvt-proof", "> dvt-proof", "**dvt-proof**", "1. dvt-proof", "\ufeffdvt-proof"])
def test_decorated_duplicate(phase, marker):
    _, tool = phase
    _, proof = cases.declarations()
    line = cases.line("proof", proof)
    duplicate = line.replace("dvt-proof", marker, 1)
    read = tool["objective_declaration"]
    assert read(f"{line}\n~~~\n{duplicate}\n~~~\n", "dvt-proof") == (cases.digest(line), proof)
    with pytest.raises(ValueError, match="dvt-proof"):
        read(f"{line}\n{duplicate}\n", "dvt-proof")


@pytest.mark.parametrize("verify", [
    "`pytest a`, then `{cmd}`", "Run `{cmd}` and expect exit 0", "``{cmd}``",
])
def test_roadmap_listed_commands(phase, verify):
    p, tool = phase
    source, proof = cases.declarations()
    folder = p.planning / "phases/01-scan"
    folder.mkdir(parents=True)
    (folder / "01-CONTEXT.md").write_text(cases.line("objectives", source) + "\n")
    plan = plan_text("01", files="`src/scan.py`").replace("`pytest tests/unit -q`", verify.format(cmd=cases.COMMAND))
    path = folder / "01-01-PLAN.md"
    pl = tool["Planning"](p.root)
    path.write_text(plan + cases.line("proof", proof) + "\n")
    binding, _ = tool["roadmap_objectives"](pl, "01", folder)
    assert binding["objectives_sha256"] == cases.digest(cases.line("objectives", source))
    proof["rows"][1]["command"] = "python unlisted.py"
    path.write_text(plan + cases.line("proof", proof) + "\n")
    with pytest.raises(ValueError, match="comparisons.*command"):
        tool["roadmap_objectives"](pl, "01", folder)


# F5. Roadmap advance has no manual switch. Require independent comparison by
# default. Only a unique committed owner_row for the exact declaration and
# phase confirms manual approval. Delegation and migration still require review.
def roadmap_request(p):
    source, proof = cases.declarations()
    cases.bind(p, source, proof)
    commit(p.root)
    return source, cases.digest(cases.line("objectives", source))


def source_dec(digest, decision="owner approved", number="DEC-007"):
    return (f"| {number} | 2026-12-29 | objective-source phase-1 {digest} "
            f"| Confirmed both stages against the request | {decision} |\n")


def test_roadmap_missing_source_comparison(phase):
    p, _ = phase
    cases.roadmap(p)
    roadmap_request(p)
    cases.refuse(p, "plan review|plan-r1|source comparison")


@pytest.mark.parametrize("change", ["none", "clause", "self-review"])
def test_roadmap_source_comparison(phase, change):
    p, _ = phase
    cases.roadmap(p)
    source, digest = roadmap_request(p)
    selection = plan_selection(p.harness, decision="owner selected", rounds=[1])
    p.first.write_text(p.first.read_text() + selection)
    commit(p.root)
    out = p.evidence / "reviews/plan-r1"
    driver = p.harness
    if change == "self-review":
        # fixture_round supplies the opposite reviewer. Keep the declared driver fixed.
        driver = "claude" if p.harness == "codex" else "codex"
    fixture_round(p, out, files=[p.first, p.second], driver=driver, subject="plan")
    cases.check_brief(out, source)
    assert "Declaration SHA-256 " + digest in (out / "BRIEF.md").read_text()
    commit(p.root)
    if change == "clause":
        clause = source["clauses"]["c2"]
        context = p.context.read_text()
        assert context.count(clause) == 2  # Preserve the mapped behavior and both plans.
        p.context.write_text(context.replace(clause, "Parallelize all comparisons", 1))
        commit(p.root)
        cases.refuse(p, "review", "objective|clause|source")
    elif change == "self-review":
        cases.refuse(p, "plan review|reviewer")
    else:
        cases.approve(p)


@pytest.mark.parametrize("case", [
    "manual", "uncommitted", "stale", "wrong-phase", "unrelated", "delegated",
    "mixed", "duplicate-id", "delegated-log", "migration",
])
def test_roadmap_manual_source_confirmation(phase, case):
    p, _ = phase
    if case == "migration":
        with cases.old_writer(p):
            cases.roadmap(p)
            p.approve_scan()
            p.run("advance", "--to", "gaps_found")
            commit(p.root)
    else:
        cases.roadmap(p)
    _, digest = roadmap_request(p)
    row = source_dec(digest)
    delegated = "delegated (auto=true) approved"
    if case == "stale":
        row = source_dec(cases.digest(p.context.read_text()))
    elif case == "wrong-phase":
        row = row.replace("phase-1", "phase-2")
    elif case == "unrelated":
        row = row.replace("objective-source", "verification")
    elif case == "delegated":
        row = source_dec(digest, delegated)
    elif case == "mixed":
        row += source_dec(digest, delegated, "DEC-008")
    elif case == "duplicate-id":
        row += row
    elif case == "delegated-log":
        log = p.folder / "01-DISCUSSION-LOG.md"
        log.write_text(log.read_text() + f"\nPhase 01 plan delegated approval (auto=true) objective-source phase-1 {digest}\n")
    p.register.write_text(p.register.read_text() + row)
    if case != "uncommitted":
        commit(p.root)
    if case == "manual":
        cases.approve(p)
    elif case == "migration":
        cases.refuse(p, "plan review|plan-r1")
    else:
        cases.refuse(p, "plan review|plan-r1|source comparison|objective-source|DEC-007|delegated approval")


def test_receipt_directory_boundary(tmp_path, side):
    p = cases.project(tmp_path / side, side, "milestone")
    source, proof = cases.declarations()
    cases.milestone(p, source)
    paths = p.original_receipt["paths"]
    paths[paths.index("src/scan.py")] = "src"
    proof["rows"][1]["path"] = "src-other/scan.py"
    cases.bind(p, source, proof)
    cases.refuse(p, "comparisons", "path")
    proof["rows"][1]["path"] = "src/scan.py"
    cases.bind(p, source, proof)
    cases.approve(p)


@pytest.mark.parametrize("current", ["1", "2"])
def test_unpadded_legacy_wave(phase, current):
    p, tool = phase
    (p.planning / "STATE.md").write_text(f"---\ncurrent_phase: {current}\nphase_status: plan_approved\n---\n")
    commit(p.root)
    pl = tool["Planning"](p.root)
    if current == "1":
        tool["check_wave_objectives"](pl, "01")
    else:
        with pytest.raises(ValueError, match="objective binding"):
            tool["check_wave_objectives"](pl, "01")


@pytest.mark.parametrize("missing", [True, False])
def test_minimum_observation_judged_at_plan_gate(tmp_path, side, missing):
    p = cases.project(tmp_path / side, side, "milestone")
    source, _ = cases.declarations()
    if missing:
        source["outcomes"][1]["observations"].remove("intervals")
    p.declare(count=1, extra=cases.line("objectives", source) + "\n")
    if missing:
        cases.refuse(p, "objective_covered", "comparisons", "intervals", action="setup")
    else:
        assert p.unit("setup")["status"] == "plan_approved"
