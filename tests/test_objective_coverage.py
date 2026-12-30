"""Objective intent at the installed approval gates. No implementation trace is due yet."""
import hashlib
import json
import subprocess
from contextlib import contextmanager
from copy import deepcopy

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
        rows.append(dict(shared, path="src/scan.py", requirement="REQ-CORE-001", command=COMMAND,
                         observations=list(reversed(shared["observations"]))))
    return (dict(version=1, revision="owner-request-1", clauses=clauses, outcomes=outcomes),
            dict(version=1, rows=rows))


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
    core = dict(fixtures.MVP, outcome="Deliver the requested stages", requirement="REQ-CORE-001",
                command=COMMAND, expected="Assert every stage output")
    probe(p)
    p.declare(core, count=1, extra=line("objectives", source) + "\n")
    assert p.unit("setup")["status"] == "plan_approved"
    initial_approval(p)


def initial_approval(p):
    p.approve(key="REQ-CORE-001", command=COMMAND, delegated=True)
    p.spec = p.notes / "phase-1-spec.md"
    p.receipt = p.notes / "phase-1-approval.json"
    p.original_spec = p.spec.read_text()
    p.original_receipt = json.loads(p.receipt.read_bytes())
    p.original_receipt["paths"].append("tests/check_stages.py")


def bind(p, source, proof, *, version=3, stale=None, prose="", duplicate=False):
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
    p.decide(p.notes, receipt)
    p.receipt.write_text(json.dumps(receipt))
    # Each variant is a different first approval, never an amendment of a rejected receipt.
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


def confirm_roadmap_source(p, source):
    marker = digest(line("objectives", source))
    row = (f"| DEC-007 | 2026-12-29 | objective-source phase-1 {marker} "
           "| Confirmed all outcomes against the request | owner approved |\n")
    register = p.register.read_text()
    if row not in register:
        p.register.write_text(register + row)
    decision = dict(phase=PHASE, scope="objective-source", decision="owner approved",
                    objectives_sha256=marker, dec="DEC-007",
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
    for field in ("command", "path", "observations", "requirement", "kind"):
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
def old_writer(p):
    """Use the actual pre-coverage release in a separate cache, including its rule pack."""
    current = p.plugin
    old = current.parent.parent / "baseline" / current.name
    if not old.exists():
        old.mkdir(parents=True)
        archive = subprocess.check_output(
            [fixtures.GIT, "archive", f"{BASELINE}:plugins/{current.name}"], cwd=fixtures.ROOT)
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


def test_spec_coverage(tmp_path):
    seen = set()
    for side in ("dvtm", "dvtp"):
        for workflow in ("phase", "milestone"):
            home = tmp_path / side / workflow
            source, proof = declarations()
            p = project(home / "stages", side, workflow)
            if workflow == "phase":
                roadmap(p)
            else:
                milestone(p, source)
            proof_cases(p, source, proof)
            intake(home / "intake", side, workflow)
            effect_case(project(home / "effect", side, workflow))
            if workflow == "phase":
                roadmap_history(home / "history", side)
            else:
                milestone_history(home / "history", side)
                native_history(home / "native", side)
                legacy_authority(home / "authority", p.plugin)
            seen.add((side, workflow))
    assert seen == {("dvtm", "phase"), ("dvtm", "milestone"), ("dvtp", "phase"), ("dvtp", "milestone")}
