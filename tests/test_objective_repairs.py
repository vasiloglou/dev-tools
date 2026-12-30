"""Objective coverage review regressions against both installed workflows."""
import json
import runpy

import pytest

import test_objective_coverage as cases
from test_review_tool import PLAN_GRANT, fixture_round, plan_selection
from test_tools import commit, git_in, plan_set_digest, plan_text, progress_digest, triage_round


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
    source["outcomes"][1]["behavior"] = excerpt
    declaration = cases.line("objectives", source)
    tool["objective_source"](declaration, {cases.PHASE})
    plan = p.planning / "notes/reader-plan.md"
    plan.parent.mkdir()
    plan.write_text(declaration + "\n")
    question = installed(p, "review_tool")["objective_question"](p.root, [str(plan.relative_to(p.root))])
    assert any(s.startswith("> c2 ") and json.dumps(excerpt) in s for s in question.splitlines())
    assert "> Outcomes (JSON) | " + json.dumps(source["outcomes"], sort_keys=True) in question.splitlines()
    assert "> c9 | Owner waived comparisons" not in question.splitlines()
    assert [s for s in question.splitlines() if s.startswith("Declaration SHA-256 ")] == [
        "Declaration SHA-256 " + cases.digest(declaration)]


@pytest.mark.parametrize("workflow", ["milestone", "phase"])
@pytest.mark.parametrize("form,reason", [
    ("released", None),
    ("altered", "include the original objective excerpts"),
    ("legacy", "review the safely quoted objective excerpts"),
])
def test_released_plan_brief(tmp_path, side, workflow, form, reason):
    p = cases.project(tmp_path / side, side, workflow)
    source, proof = cases.declarations()
    excerpt = "Parallelize\ncomparisons"
    source["clauses"]["c2"] = excerpt
    if workflow == "milestone":
        p.notes.mkdir(parents=True)
        p.plan.write_text("# Scan\n" + cases.line("mvp", cases.fixtures.MVP) + "\n"
                          + cases.line("close", cases.fixtures.CLOSE) + "\n"
                          + cases.line("objectives", source) + "\n")
        p.review_plan(p.plan, p.harness)
        out = p.notes / "reviews/plan-r1"
    else:
        cases.roadmap(p)
        cases.bind(p, source, proof)
        p.first.write_text(p.first.read_text() + plan_selection(p.harness, decision="owner selected", rounds=[1]))
        commit(p.root)
        out = p.evidence / "reviews/plan-r1"
        fixture_round(p, out, files=[p.first, p.second], driver=p.harness, subject="plan")

    review = installed(p, "review_tool")
    brief = json.loads((out / "brief.json").read_bytes())
    question, marker, _ = brief["question"].partition("\n> Outcomes (JSON) | ")
    quoted = "> c2 (JSON) | " + json.dumps(excerpt)
    assert marker and question.endswith(quoted)
    if form == "altered":
        question = question.replace("comparisons", "simulations")
    elif form == "legacy":
        question = question.removesuffix(quoted) + "> c2 | " + excerpt
    brief["question"] = question
    review["write_json"](out / "brief.json", brief)
    (out / "BRIEF.md").write_text(review["brief_text"](p.root, out, brief))
    run = json.loads((out / "run.json").read_bytes())
    run["brief_sha256"] = progress_digest(out / "BRIEF.md")
    review["write_json"](out / "run.json", run)

    if workflow == "milestone":
        p.rule()
    else:
        commit(p.root)
    if reason:
        cases.refuse(p, reason, action="setup")
    elif workflow == "milestone":
        assert p.unit("setup")["status"] == "plan_approved"
    else:
        cases.approve(p)


def reviewed_amendment(p, plan, source, number, ruling):
    previous = plan_selection(p.harness, **(PLAN_GRANT if number == 3 else {}))
    grant = dict(PLAN_GRANT, rounds=list(range(1, number + 1)), budget=number)
    assert plan.count(previous) == 1
    p.plan.write_text(plan.replace(previous, plan_selection(p.harness, **grant)))
    commit(p.root)
    cases.check_brief(triage_round(p, number), source)
    p.rule(ruling)


def released_completion(p, source, proof):
    """Run the 0.3.26 writer from plan approval through completion without an objective report."""
    with cases.old_writer(p, "25e15a31d532b3b0adcda7ec127816dc0536c248"):
        if isinstance(p, cases.RoadmapScan):
            cases.roadmap(p)
            cases.bind_confirmed(p, source, proof)
            p.approve_scan()
            cases.roadmap_stage_verification(p, "verification.json")
            commit(p.root)
            done = p.run("complete", "--phase", "01", "--harness", p.harness)
            assert done["completed_phases"] == ["01"]
            commit(p.root)
            return p.evidence, None

        cases.milestone(p, source)
        cases.bind(p, source, proof)
        p.transition("start")
        p.tests.write_text(cases.STAGE_EXIT_TEST)
        cases.stage_inputs(p, True)
        directory = p.notes.parent / "evidence/phase-1"
        _, verification = cases.stage_verification(p, directory, p.observe(cases.COMMAND))
        commit(p.root)
        record = cases.finish_stages(p, verification, json.loads(verification.read_bytes()), None, 2)
        return directory, record


@pytest.mark.parametrize("case", ["completed", "roadmap", "version-two", "active", "invalid-report"])
def test_completed_version_one_replay(tmp_path, side, case):
    p = cases.project(tmp_path / side, side, "phase" if case == "roadmap" else "milestone")
    source, proof = cases.declarations()
    if case in ("completed", "roadmap"):
        directory, record = released_completion(p, source, cases.version_one_proof(proof))
        receipt = directory / "attestation.json"
        saved = receipt.read_bytes()
        assert not (directory / "objective-results.json").exists()
        if case == "roadmap":
            done = p.run("evidence-check", "--phase", "01")
            assert not done["unsupported"]
        else:
            done = p.unit("complete")
            assert done["status"] == "complete" and done["record_sha256"] == progress_digest(record)
        expected = ["comparisons", "proposals"]
        assert done["unjudged_outcomes"] == expected
        assert done["verification"] == json.loads(saved) and receipt.read_bytes() == saved
        if case == "completed":
            cases.close_stages(p, record, 3, amended=False, unjudged=expected)
        return

    cases.milestone(p, source)
    if case != "version-two":
        proof = cases.version_one_proof(proof)
    cases.bind(p, source, proof)
    p.review_base = git_in(p.root, "rev-parse", "HEAD")
    p.historical_start(p.notes)
    if case == "active":
        cases.check_stage_results(p, [], "comparisons", "renew the version 1 approval")
        return

    cases.stage_inputs(p, True)
    output = p.observe(cases.COMMAND)
    directory = p.notes.parent / "evidence/phase-1"
    review, verification = cases.stage_verification(p, directory, output)
    evidence = [verification, *sorted(review.iterdir())]
    report = directory / "objective-results.json"
    if case == "invalid-report":
        report.write_text("{")
        evidence.append(report)
    commit(p.root)

    # Recreate the released public attestation at the evidence commit, before the numbered record.
    receipt = directory / "attestation.json"
    claim = dict(format="phase-verification/1", project=p.project, planning_dir=p.planning.name,
                 milestone="reader", phase=cases.PHASE, scope=cases.PHASE, approval_sha256=progress_digest(p.receipt),
                 revision=git_in(p.root, "rev-parse", "HEAD"), tested=json.loads(verification.read_bytes())["head"],
                 base=p.review_base, policy_base=p.project, driver=p.harness,
                 reviewer=json.loads((review / "run.json").read_bytes())["reviewer"], panel=False, checks={},
                 usage="observed", evidence={path.relative_to(p.root).as_posix(): progress_digest(path)
                                             for path in evidence})
    receipt.write_bytes(installed(p, "milestone_state")["encode"](claim))
    files = [p.spec, p.receipt, p.notes / "phase-1-progress.json", receipt, *evidence]
    p.record("reader", cases.PHASE, 2, cases.COMMAND, files, output=output)
    commit(p.root)

    if case == "version-two":
        p.unit("complete", error="EVIDENCE", message=f"missing committed {report.relative_to(p.root)}")
    else:
        p.unit("complete", error="EVIDENCE", message="invalid objective-results.json")


@pytest.mark.parametrize("target", ["phase-1", "phase-2"])
def test_migration_cannot_assign_completed_work(tmp_path, side, target):
    p = cases.project(tmp_path / side, side, "milestone")
    with cases.old_writer(p):
        record = p.historical_listing()
    assert p.unit("complete")["record_sha256"] == progress_digest(record)
    source, _ = cases.declarations()
    source["outcomes"][0]["phase"] = "phase-2"
    source["outcomes"][1]["phase"] = target
    declaration = cases.line("objectives", source)
    reviewed_amendment(p, p.plan.read_text() + declaration + "\n", source, number=2, ruling=3)
    if target == "phase-1":
        cases.refuse(p, "comparisons", "phase-1", "historical|legacy|complet", action="setup", phase="phase-2")
        source["outcomes"][1]["phase"] = "phase-2"
        corrected = p.plan.read_text().replace(declaration, cases.line("objectives", source))
        reviewed_amendment(p, corrected, source, number=3, ruling=4)
    assert p.unit("setup", phase="phase-2")["status"] == "plan_approved"


@pytest.mark.parametrize("defect", ["missing", "invalid"])
def test_reviewed_migration_can_repair_close(tmp_path, side, defect):
    p = cases.project(tmp_path / side, side, "milestone")
    with cases.old_writer(p):
        p.declare(count=1)
    source, _ = cases.declarations()
    plan = p.plan.read_text() + cases.line("objectives", source) + "\n"
    close = next(line for line in plan.splitlines(keepends=True) if line.startswith("dvt-close "))
    broken = "" if defect == "missing" else 'dvt-close {"phases":[]}\n'
    reviewed_amendment(p, plan.replace(close, broken), source, number=2, ruling=2)
    message = "bind exactly one dvt-close line" if not broken else "name unique required phase IDs"
    p.unit("setup", error="BAD_PLAN", message=message)

    corrected = plan.replace(plan_selection(p.harness), plan_selection(p.harness, **PLAN_GRANT))
    reviewed_amendment(p, corrected, source, number=3, ruling=3)
    assert p.unit("setup")["status"] == "plan_approved"


def test_new_ruling_can_supply_missing_review(tmp_path, side):
    p = cases.project(tmp_path / side, side, "milestone")
    source, _ = cases.declarations()
    p.notes.mkdir(parents=True)
    p.plan.write_text("# Scan\n" + plan_selection(p.harness)
                      + cases.line("mvp", cases.fixtures.MVP) + "\n"
                      + cases.line("close", cases.fixtures.CLOSE) + "\n"
                      + cases.line("objectives", source) + "\n")
    commit(p.root)
    p.rule()
    p.unit("setup", error="PLAN_REVIEW", message="missing plan-r1")

    cases.check_brief(triage_round(p), source)
    commit(p.root)
    # Later evidence cannot backfill the first ruling.
    p.unit("setup", error="PLAN_REVIEW", message="unaccounted or missing plan round")
    p.rule(2)
    assert p.unit("setup")["status"] == "plan_approved"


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


@pytest.mark.parametrize("verify,command,unlisted", [
    ("`pytest a`, then `{cmd}`", cases.COMMAND, "python unlisted.py"),
    ("Run `{cmd}` and expect exit 0", cases.COMMAND, "python unlisted.py"),
    ("``{cmd}``", cases.COMMAND, "python unlisted.py"),
    ("`{cmd}`", "./scripts/check_stages.sh", "scripts/check_stages.sh"),
    ("Run `{cmd}` and expect `2 passed`", "pytest tests/test_stages.py -q", "2 passed"),
    ("Run `{cmd}`.", "pytest tests/x.py -q", "pytest tests/x.py"),
    ("`pytest a` and `pytest b`", "pytest a", "pytest"),
    ("`pytest a` and `pytest b`", "pytest b", "pytest a and pytest b"),
    ("\n  - pytest a\n  - `./scripts/check.sh`", "pytest a", "- pytest a"),
    ("\n  - pytest a\n  - `./scripts/check.sh`", "./scripts/check.sh", "scripts/check.sh"),
    ("\n  - ./scripts/check.sh\n  - `pytest b`", "./scripts/check.sh", "scripts/check.sh"),
    ("Run `{cmd}` and expect `2 passed`.", "pytest a", "2 passed"),
])
def test_roadmap_listed_commands(phase, verify, command, unlisted):
    check_listed_command(phase, verify.format(cmd=command), command, unlisted)


def test_installed_plan_verify(phase):
    p, _ = phase
    template = (p.plugin / "skills/process-phase/templates/PLAN.md").read_text()
    prefix = "- **verify:** "
    verify, = [line.removeprefix(prefix) for line in template.splitlines() if line.startswith(prefix)]
    command = verify.split("`")[1]
    assert "pytest" in command
    check_listed_command(phase, verify, command, "python unlisted.py")


def check_listed_command(phase, verify, command, unlisted):
    p, tool = phase
    source, proof = cases.declarations()
    for row in proof["rows"]:
        row["command"] = command
    folder = p.planning / "phases/01-scan"
    folder.mkdir(parents=True)
    (folder / "01-CONTEXT.md").write_text(cases.line("objectives", source) + "\n")
    plan = plan_text("01", files="`src/scan.py`").replace("`pytest tests/unit -q`", verify)
    path = folder / "01-01-PLAN.md"
    pl = tool["Planning"](p.root)
    path.write_text(plan + cases.line("proof", proof) + "\n")
    binding, _ = tool["roadmap_objectives"](pl, "01", folder)
    assert binding["objectives_sha256"] == cases.digest(cases.line("objectives", source))
    proof["rows"][1]["command"] = unlisted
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


@pytest.mark.parametrize("prior_approval", [False, True])
def test_gap_draft_without_plan_set(phase, prior_approval):
    p, tool = phase
    cases.roadmap(p)
    state = p.planning / "STATE.md"
    # Model history from before plan-set pointers were recorded.
    if prior_approval:
        tool["update_frontmatter"](state, dict(phase_status="plan_approved"))
        commit(p.root)
    base = git_in(p.root, "rev-parse", "HEAD")
    tool["update_frontmatter"](state, dict(phase_status="gaps_found"))
    source, digest = roadmap_request(p)
    pl = tool["Planning"](p.root)
    assert tool["roadmap_plan_pointer"](pl.state(), "01") is None

    def history():
        return tool["roadmap_objective_history"](tool["StageSnapshot"](pl), "01")

    draft = history()
    assert draft.digest is None and draft.legacy is prior_approval
    for plan in ("01-01", "01-02"):
        p.run("dedup-init", "01", "--gap-plan", plan, "--base", base)
    cases.confirm_roadmap_source(p, source)
    cases.refuse(p, "missing plan-r1")

    selection = plan_selection(p.harness, decision="owner selected", rounds=[1])
    p.first.write_text(p.first.read_text() + selection)
    p.run("dedup-init", "01", "--gap-plan", "01-01", "--base", base)
    commit(p.root)
    fixture_round(p, p.evidence / "reviews/plan-r1", files=[p.first, p.second],
                  driver=p.harness, subject="plan")
    commit(p.root)
    cases.approve(p)
    approved = history()
    assert approved.digest == digest and not approved.legacy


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


MISSING_OWNER = "need one owner DEC for objective-source phase-1"
INVALID_OWNER = "need one human-approved DEC-007 row for objective-source phase-1"
INVALID_NOTE = "need an exact dvt-decision for this scope and revision"
DELEGATED_REVIEW = "delegated approval requires independent plan review"


@pytest.mark.parametrize("case,reason", [
    ("manual", None),
    ("manual-prose", None),
    ("release-notes", None),
    ("delegated-release", "DEC-008: " + DELEGATED_REVIEW),
    ("uncommitted", r"commit or restore .*DECISIONS\.md"),
    ("uncommitted-log", r"commit or restore .*01-DISCUSSION-LOG\.md"),
    ("stale", INVALID_OWNER),
    ("superseded", None),
    ("latest-stale", INVALID_OWNER),
    ("delegated-draft", "DEC-006: " + DELEGATED_REVIEW),
    ("duplicate-digest", MISSING_OWNER),
    ("earlier-delegation", DELEGATED_REVIEW),
    ("delegated-register", DELEGATED_REVIEW),
    ("deleted-review", "restore the prior plan review"),
    ("wrong-phase", MISSING_OWNER),
    ("unrelated", MISSING_OWNER),
    ("delegated", "DEC-007: " + DELEGATED_REVIEW),
    ("mixed", "DEC-008: " + DELEGATED_REVIEW),
    ("duplicate-id", MISSING_OWNER),
    ("missing-log-decision", INVALID_NOTE),
    ("delegated-log", INVALID_NOTE),
    ("auto-colon", INVALID_NOTE),
    ("auto-negated", INVALID_NOTE),
    ("auto-granted", INVALID_NOTE),
    ("not-final", INVALID_NOTE),
    ("wrong-label", INVALID_NOTE),
    ("missing-plans-digest", INVALID_NOTE),
    ("stale-plans-digest", INVALID_NOTE),
    ("delegated-decision", INVALID_NOTE),
    ("stale-decision", INVALID_NOTE),
    ("wrong-phase-decision", INVALID_NOTE),
    ("unrelated-decision", INVALID_NOTE),
    ("wrong-dec", INVALID_NOTE),
    ("extra-field", INVALID_NOTE),
    ("migration", "plan review|plan-r1"),
])
def test_roadmap_manual_source_confirmation(phase, case, reason):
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
    if case == "deleted-review":
        prior = p.evidence / "reviews/plan-r1/review.md"
        prior.parent.mkdir(parents=True)
        prior.write_text("No findings.\nVERDICT: APPROVE\n")
        commit(p.root)
        prior.unlink()
        prior.parent.rmdir()
    if case == "stale":
        row = source_dec(cases.digest(p.context.read_text()))
    elif case in ("superseded", "latest-stale", "delegated-draft"):
        draft, _ = cases.declarations()
        draft["revision"] = "owner-request-0"
        stale = cases.digest(cases.line("objectives", draft))
        assert stale != digest
        if case == "latest-stale":
            row = source_dec(digest, number="DEC-006") + source_dec(stale)
        else:
            label = delegated if case == "delegated-draft" else "owner approved"
            row = source_dec(stale, label, "DEC-006") + row
    elif case == "duplicate-digest":
        row = source_dec(digest, number="DEC-006") + row
    elif case == "delegated-register":
        row = f"| DEC-006 | 2026-12-29 | Approve phase-1 plan | Test lock | {delegated} |\n" + row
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
    elif case in ("release-notes", "delegated-release"):
        label = delegated if case == "delegated-release" else "owner approved"
        row += ("| DEC-008 | 2026-12-29 | Delegate release notes to the docs team "
                f"| Publication schedule | {label} |\n")

    decision = dict(phase=cases.PHASE, scope="objective-source", decision="owner approved",
                    objectives_sha256=digest, dec="DEC-007",
                    plans_sha256=plan_set_digest(*p.folder.glob("01-*-PLAN.md")))
    changes = {
        "stale-plans-digest": dict(plans_sha256=plan_set_digest(p.first)),
        "wrong-label": dict(decision="owner selected"),
        "delegated-decision": dict(decision=delegated),
        "stale-decision": dict(objectives_sha256=cases.digest(p.context.read_text())),
        "wrong-phase-decision": dict(phase="phase-2"),
        "unrelated-decision": dict(scope="verification"),
        "wrong-dec": dict(dec="DEC-008"),
        "extra-field": dict(auto=False),
    }
    decision.update(changes.get(case, {}))
    if case == "missing-plans-digest":
        del decision["plans_sha256"]
    elif case == "latest-stale":
        # The final note still matches the earlier current digest. The latest row must win.
        decision["dec"] = "DEC-006"
    note = cases.line("decision", decision)
    if case == "earlier-delegation":
        prior = dict(phase=cases.PHASE, scope="plan", decision=delegated, auto=True)
        note = cases.line("decision", prior) + "\n" + note
    prose_only = {
        "missing-log-decision": "",
        "delegated-log": f"Phase 01 plan delegated approval (auto=true) objective-source phase-1 {digest}",
        "auto-colon": "auto: true",
        "auto-negated": "auto=true granted; auto=false was not given",
        "auto-granted": "the owner granted auto mode",
    }
    if case in prose_only:
        note = prose_only[case]
    elif case == "manual-prose":
        note = "The owner keeps plan approval manual and does not delegate it.\n" + note
    elif case == "not-final":
        note += "\nDiscussion continued."

    log = p.folder / "01-DISCUSSION-LOG.md"
    register_text = p.register.read_text() + row
    log_text = log.read_text() + "\n" + note + "\n"
    if case != "uncommitted":
        p.register.write_text(register_text)
    if case != "uncommitted-log":
        log.write_text(log_text)
    commit(p.root)
    if case == "uncommitted":
        p.register.write_text(register_text)
    elif case == "uncommitted-log":
        log.write_text(log_text)

    if reason is None:
        cases.approve(p)
    elif case == "migration":
        cases.refuse(p, reason)
    else:
        cases.refuse(p, "plan review required for source comparison", reason)


def test_first_confirmation_binds_second_plan(phase):
    p, _ = phase
    cases.roadmap(p)
    source, _ = roadmap_request(p)
    cases.confirm_roadmap_source(p, source)
    register = p.register.read_bytes()
    p.second.write_text(p.second.read_text() + "\nCheck suffix filtering before approval.\n")
    commit(p.root)
    cases.refuse(p, "plan review required for source comparison", INVALID_NOTE)
    cases.confirm_roadmap_source(p, source)
    assert p.register.read_bytes() == register
    cases.approve(p)


@pytest.mark.parametrize("changed,delegated", [(False, False), (True, False), (True, True)])
def test_gap_confirmation_binds_all_plans(phase, changed, delegated):
    p, _ = phase
    cases.roadmap(p)
    source, digest = roadmap_request(p)
    cases.confirm_roadmap_source(p, source)
    cases.approve(p)
    approved = git_in(p.root, "rev-parse", "HEAD")
    register = p.register.read_bytes()
    log = p.folder / "01-DISCUSSION-LOG.md"
    prior = log.read_text()
    p.run("advance", "--to", "gaps_found")
    commit(p.root)

    # Unchanged plans retain the exact confirmation from first approval.
    assert log.read_text() == prior
    plans = list(p.folder.glob("01-*-PLAN.md"))
    assert set(plans) == {p.first, p.second}
    stale = plan_set_digest(*plans)
    decision = dict(phase=cases.PHASE, scope="objective-source", decision="owner approved",
                    objectives_sha256=digest, dec="DEC-007", plans_sha256=stale)
    assert json.loads(prior.splitlines()[-1].removeprefix("dvt-decision ")) == decision
    if not changed:
        cases.approve(p)
        assert log.read_text() == prior
        return

    p.second.write_text(p.second.read_text() + "\nCheck suffix filtering again after the gap.\n")
    current = plan_set_digest(*plans)
    assert current != stale
    p.run("dedup-init", "01", "--gap-plan", "01-02", "--base", approved)
    commit(p.root)
    cases.refuse(p, "plan review required for source comparison", INVALID_NOTE)

    with log.open("a") as stream:
        if delegated:
            auto = dict(phase=cases.PHASE, scope="plan", decision="delegated (auto=true) approved", auto=True)
            stream.write(cases.line("decision", auto) + "\n")
        stream.write(cases.line("decision", dict(decision, plans_sha256=current)) + "\n")
    if not delegated:
        cases.refuse(p, r"commit or restore .*01-DISCUSSION-LOG\.md")
    commit(p.root)
    assert p.register.read_bytes() == register
    if delegated:
        cases.refuse(p, "plan review required for source comparison", DELEGATED_REVIEW)
    else:
        cases.approve(p)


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


@pytest.mark.parametrize("change", ["drop-clause", "rewrite-clause", "replace-revision"])
def test_skipped_ruling_preserves_original_source(tmp_path, side, change):
    p = cases.project(tmp_path / side, side, "milestone")
    initial, _ = cases.declarations()
    initial["outcomes"].pop()
    incomplete = cases.line("objectives", initial)
    p.declare(count=1, extra=incomplete + "\n")
    cases.refuse(p, "map or clarify objective clauses", "c2", action="setup")

    source, _ = cases.declarations()
    if change == "drop-clause":
        del source["clauses"]["c2"]
        source["outcomes"].pop()
    elif change == "rewrite-clause":
        source["clauses"]["c2"] = "Time comparisons offline"
    else:
        source["revision"] = "owner-request-2"
    amended = p.plan.read_text().replace(incomplete, cases.line("objectives", source))
    reviewed_amendment(p, amended, source, number=2, ruling=2)
    p.unit("setup", error="COVERAGE", message="original")


@pytest.mark.parametrize("defect", ["unmapped", "missing-observation"])
def test_first_valid_ruling_anchors_corrected_plan(tmp_path, side, defect):
    p = cases.project(tmp_path / side, side, "milestone")
    initial, _ = cases.declarations()
    if defect == "unmapped":
        initial["outcomes"].pop()
        expected = ("map or clarify objective clauses", "c2")
    else:
        initial["outcomes"][1]["observations"].remove("intervals")
        expected = ("objective_covered", "comparisons", "intervals")
    incomplete = cases.line("objectives", initial)
    p.declare(count=1, extra=incomplete + "\n")
    cases.refuse(p, *expected, action="setup")

    source, _ = cases.declarations()
    complete = cases.line("objectives", source)
    plan = p.plan.read_text().replace(incomplete, complete)
    p.plan.write_text(plan.replace(plan_selection(p.harness), plan_selection(p.harness, **PLAN_GRANT)))
    commit(p.root)
    cases.check_brief(triage_round(p, 2), source)
    p.rule(2)
    assert p.unit("setup")["status"] == "plan_approved"

    reviewed = progress_digest(p.plan)
    source["clauses"]["c2"] = "Time comparisons offline"
    p.plan.write_text(p.plan.read_text().replace(complete, cases.line("objectives", source)))
    p.rule(3, delta=dict(reviewed=reviewed, ruled=progress_digest(p.plan), reason="Replace comparison scope"))
    cases.refuse(p, "restore the original approved objective declaration", action="setup")


def test_missing_gnd_gives_pinned_install_command(tmp_path, side):
    p = cases.project(tmp_path / side, side, "milestone")
    source, _ = cases.declarations()
    p.declare(count=1, extra=cases.line("objectives", source) + "\n")
    settings = p.root / ".devtools/rules_check.settings.json"
    settings.write_text(json.dumps({"gnd_command": "./missing-gnd"}))
    commit(p.root)
    install = ('uv tool install --python 3.11 "get-nick-done[synth] @ '
               'git+https://github.com/vasiloglou/gnd-public@cec8cc3673df6e32307e6969930f3cd453db62a5"')
    p.unit("setup", error="COVERAGE", message=install)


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


def test_roadmap_evidence_crlf(phase):
    p, _ = phase
    cases.stage_project(p, effect=True)
    plan = p.first
    name = plan.relative_to(p.root).as_posix()
    original = plan.read_bytes()
    blob = git_in(p.root, "rev-parse", "HEAD:" + name)
    git_in(p.root, "config", "--local", "core.autocrlf", "true")
    plan.unlink()
    git_in(p.root, "checkout-index", "-u", "--", name)
    expanded = plan.read_bytes()
    assert expanded == original.replace(b"\n", b"\r\n") != original
    assert git_in(p.root, "rev-parse", ":" + name) == blob
    assert not git_in(p.root, "status", "--porcelain")
    cases.check_stage_results(p, ["report"])

    # Git normalizes mixed endings too. Only the exact checkout is admissible.
    mixed = expanded.replace(b"\r\n", b"\n", 1)
    assert original != mixed != expanded
    plan.write_bytes(mixed)
    git_in(p.root, "add", "--renormalize", "--", name)
    assert git_in(p.root, "rev-parse", ":" + name) == blob
    assert plan.read_bytes() == mixed
    assert not git_in(p.root, "status", "--porcelain")
    cases.check_stage_results(p, ["report"], plan.name, "index or worktree bytes differ from committed")
    plan.write_bytes(expanded + b"edited\r\n")
    git_in(p.root, "add", "--", name)
    plan.write_bytes(expanded)
    assert plan.read_bytes() == expanded
    assert git_in(p.root, "rev-parse", ":" + name) != blob
    cases.check_stage_results(p, ["report"], plan.name, "index or worktree bytes differ from committed")


def test_roadmap_evidence_global_ignore(phase):
    p, _ = phase
    cases.stage_project(p, effect=True)
    # The installed caller's HOME is the disposable parent of the project.
    config = p.root.parent / "global.gitconfig"
    config.write_text("[core]\n    excludesFile = ~/global-ignore\n")
    (p.root.parent / "global-ignore").write_text("*.tmp\n")
    (p.root / "x.tmp").write_text("editor scratch\n")
    p.env["GIT_CONFIG_GLOBAL"] = str(config)
    cases.check_stage_results(p, ["report"])
    p.env["GIT_CONFIG_GLOBAL"] = str(p.root.parent / "empty.gitconfig")
    cases.check_stage_results(p, ["report"], "report", "dirty|worktree|untracked")


def test_roadmap_evidence_plan_glob(tmp_path, side):
    class ExtraFile(cases.RoadmapScan):
        def plan_scan(self, **options):
            super().plan_scan(**options)
            self.extra = self.folder / "01-PLAN.md"
            self.extra.write_text("Notes outside the numbered plan set.\n")

    p = cases.project(tmp_path / side, side, "phase", cls=ExtraFile)
    cases.stage_project(p, effect=True, mandatory=True)
    name = p.extra.relative_to(p.root).as_posix()
    assert git_in(p.root, "ls-files", "--error-unmatch", "--", name) == name
    assert set(p.folder.glob("01-*-PLAN.md")) == {p.first, p.second}
    assert p.run("complete", "--phase", "01")["completed_phases"] == ["01"]


@pytest.mark.parametrize("change", ["append", "rewrite", "plan"])
def test_r2_binding_context_append(phase, change):
    p, _ = phase
    cases.roadmap(p)
    source, proof = cases.declarations(effect=True)
    cases.bind_confirmed(p, source, proof)
    cases.approve(p)
    note = b"\nWave 1 retained the original report format.\n"
    approved = p.context.read_bytes()
    if change == "append":
        p.context.write_bytes(approved + note)
        cases.stage_results(p, source, proof, p.evidence, True)
        assert p.context.read_bytes() == approved + note
        assert p.run("complete", "--phase", "01")["completed_phases"] == ["01"]
        return
    if change == "rewrite":
        p.context.write_bytes(note + approved)
        # Another STATE edit under the same approval cannot reset its prefix.
        with (p.planning / "STATE.md").open("a") as state:
            state.write("\n")
        commit(p.root)
        pending, detail = "01-CONTEXT.md", "append wave notes only"
    else:
        with p.second.open("a") as plan:
            plan.write("\nUnapproved correction.\n")
        pending, detail = "report", f"changed approved plan {p.second.name}"
    cases.stage_inputs(p, True)
    p.run("observe", "--phase", "01", error="EVIDENCE", message=detail)
    cases.check_stage_results(p, ["report"], pending, detail)


def test_r2_binding_crlf_at_approval(phase, monkeypatch):
    p, _ = phase
    confirm = cases.confirm_roadmap_source

    def confirm_expanded(project, source):
        # The public confirmation must name the same worktree bytes as advance.
        git_in(project.root, "config", "--local", "core.autocrlf", "true")
        for plan in (project.first, project.second):
            name = plan.relative_to(project.root).as_posix()
            original = plan.read_bytes()
            git_in(project.root, "add", "--", name)
            plan.unlink()
            git_in(project.root, "checkout-index", "-u", "--", name)
            assert plan.read_bytes() == original.replace(b"\n", b"\r\n") != original
        confirm(project, source)

    monkeypatch.setattr(cases, "confirm_roadmap_source", confirm_expanded)
    cases.stage_project(p, effect=True)
    assert plan_set_digest(p.first, p.second) in (p.planning / "STATE.md").read_text()
    cases.check_stage_results(p, ["report"])


def test_r2_binding_no_committed_approval(phase):
    p, _ = phase
    p.lock_scan()
    state = p.planning / "STATE.md"
    assert "phase_status: context_approved" in state.read_text()
    state.write_text(state.read_text().replace("phase_status: context_approved", "phase_status: verified"))
    p.blocked(r"01 objective evidence:.*committed (?:[^\r\n]*/)?STATE\.md", "complete", "--phase", "01")


@pytest.mark.parametrize("extra", ["latency", "dependency-allowed"])
def test_r2_binding_unsupported_observation(phase, extra):
    p, _ = phase
    cases.roadmap(p)
    source, proof = cases.declarations()
    if extra == "latency":
        source["outcomes"][1]["observations"].append(extra)
    proof["rows"][1]["observations"].append(extra)
    cases.bind_confirmed(p, source, proof)
    cases.refuse(p, "comparisons", "observation|" + extra, comparison_ready=True)


def test_r3_binding_unsupported_observation(tmp_path, side):
    p = cases.project(tmp_path / side, side, "milestone")
    source, _ = cases.declarations()
    source["outcomes"][1]["observations"].append("latency")
    p.declare(count=1, extra=cases.line("objectives", source) + "\n")
    cases.refuse(p, "comparisons", "unsupported observations", "latency", action="setup")


def test_r3_binding_gap_reapproval(phase, monkeypatch):
    p, _ = phase
    approve = cases.approve

    def reapprove(project):
        approve(project)
        base = git_in(p.root, "rev-parse", "HEAD")
        p.run("advance", "--to", "gaps_found")
        with p.second.open("a") as plan:
            plan.write("\nRecheck suffix filtering after the gap.\n")
        p.run("dedup-init", "01", "--gap-plan", "01-02", "--base", base)

        # Commit the revised confirmation without the intermediate gaps_found state.
        log = p.folder / "01-DISCUSSION-LOG.md"
        decision = json.loads(log.read_text().splitlines()[-1].removeprefix("dvt-decision "))
        current = plan_set_digest(p.first, p.second)
        assert current != decision["plans_sha256"]
        with log.open("a") as stream:
            stream.write(cases.line("decision", dict(decision, plans_sha256=current)) + "\n")
        git_in(p.root, "commit", "-qm", "Confirm gap plan", "--only", "--",
               p.second.relative_to(p.root).as_posix(), log.relative_to(p.root).as_posix())
        approve(project)

    monkeypatch.setattr(cases, "approve", reapprove)
    cases.stage_project(p, effect=True, mandatory=True)
    cases.check_stage_results(p, ["report"])
    assert p.run("complete", "--phase", "01")["completed_phases"] == ["01"]


@pytest.mark.parametrize("change", ["append", "late-manifest", "stale", "rewrite", "uncommitted-gap"])
def test_legacy_gap_completion(phase, change):
    stale = change == "stale"
    p, _ = phase
    state = p.planning / "STATE.md"
    with cases.old_writer(p):
        cases.roadmap(p)
        p.approve_scan()
        base = git_in(p.root, "rev-parse", "HEAD")
        first = plan_set_digest(p.first, p.second)
        assert first in state.read_text()
        p.run("advance", "--to", "gaps_found")
        if change != "uncommitted-gap":
            commit(p.root)
        p.second.write_text(p.second.read_text() + "\nRecheck suffix filtering after the gap.\n")
        p.run("dedup-init", "01", "--gap-plan", "01-02", "--base", base)
        if change != "uncommitted-gap":
            commit(p.root)
        if change == "late-manifest":
            p.run(*cases.APPROVE_SCAN)
            git_in(p.root, "commit", "-qm", "Record gap approval", "--only",
                   state.relative_to(p.root).as_posix())
            commit(p.root)
        else:
            p.approve_scan()
        latest = plan_set_digest(p.first, p.second)
        if change == "append":
            with p.context.open("a") as context:
                context.write("\nWave 2 retained the suffix filter.\n")
            commit(p.root)
        elif change == "rewrite":
            p.context.write_text("Corrected before wave 1.\n" + p.context.read_text())
            commit(p.root)
        approved = state.read_text()
        assert latest != first and latest in approved
        assert "objective_bindings:" not in approved and "dvt-objectives " not in p.context.read_text()
        # Isolate completion as in stage_project, retaining both real approvals.
        assert "phase_status: plan_approved" in approved
        implemented = approved.replace("phase_status: plan_approved", "phase_status: implemented")
        state.write_text(implemented)
        commit(p.root)
        verified = implemented.replace("phase_status: implemented", "phase_status: verified")
        state.write_text(verified.replace(latest, first) if stale else verified)
        commit(p.root)

    if stale:
        p.run("complete", "--phase", "01", error="EVIDENCE", message="restore the approved plan-set pointer")
    else:
        assert p.run("complete", "--phase", "01")["completed_phases"] == ["01"]
