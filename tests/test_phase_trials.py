"""Public phase commands for registered analysis experiments and legacy prove records."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "skills/phase/process-phase/scripts/phase_tool.py"
OLD_HEADER = ("Goal", "Asset (hash)", "Metric before → after; items lost", "Inputs given (paths)",
              "Tools allowed", "Instruction file (path, sha256)", "Model, effort", "Turns",
              "Wall", "Spend", "Evidence folder")
GND = shutil.which("gnd")


@pytest.fixture
def project(tmp_path):
    repo = tmp_path / "project"
    phase = repo / ".planning/phases/04-local"
    phase.mkdir(parents=True)
    planning = repo / ".planning"
    (phase / "04-CONTEXT.md").write_text("---\ntrial_home: trials/04\n---\n")
    (planning / "STATE.md").write_text("---\ncurrent_phase: 04\nphase_status: context_approved\nphase_branch: main\nbase_branch: main\n---\n")
    (planning / "ROADMAP.md").write_text("## Phase 4: Local\n- **Slug:** local\n")
    (planning / "DECISIONS.md").write_text("| DEC-001 | Allow fixture |\n")
    for args in [("init", "-qb", "main"), ("add", "."), ("-c", "user.name=Test", "-c", "user.email=test@invalid", "commit", "-qm", "base")]:
        subprocess.run(["git", *args], check=True, cwd=repo)
    bin_dir = tmp_path / "plain-bin"
    bin_dir.mkdir()
    (bin_dir / "git").symlink_to(shutil.which("git"))

    def run(*args, plain=False, code=0):
        env = dict(os.environ, PATH=str(bin_dir) if plain else os.environ["PATH"])
        done = subprocess.run([sys.executable, TOOL, "--root", repo, "--format", "json", *args],
                              cwd=repo, capture_output=True, text=True, env=env)
        assert done.returncode == code, (done.stdout, done.stderr)
        return json.loads(done.stdout)

    return repo, run


def register(run, *args, plain=False):
    return run("trial", "--phase", "04", "--new", "--question", "Will | this `work`?\nsecond line",
               "--asset", "fixture", "--rerun", "printf '| ` \n'", *args, plain=plain)["data"]["id"]


def method(repo, trial=None, folder="trials/04", version=True):
    path = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
    path.parent.mkdir(exist_ok=True)
    header = list(OLD_HEADER)
    row = ["G1", *(["none"] * 9), folder]
    if version:
        header.append("Trial id")
        row.append(trial or "unknown")
    lines = ["---\nprove_format: 2\n---" if version else "", "### Method record",
             *["| " + " | ".join(cells) + " |" for cells in (header, ["---"] * len(header), row)]]
    path.write_text("\n".join(lines) + "\n")


def test_plain_register_branch_and_close_round_trip(project):
    repo, run = project
    first = register(run, plain=True)
    assert subprocess.check_output(["git", "branch", "--list"], cwd=repo, text=True).strip() == "* main"
    second = register(run, "--branch", plain=True)
    log = repo / "trials/04/trials.jsonl"
    rows = [json.loads(line) for line in log.read_text().splitlines()]
    assert len(rows) == 2 and rows[0]["id"] == first and rows[0]["experiment"] is False
    assert rows[0]["rerun"] == "printf '| ` \n'" and rows[0]["question"].endswith("?\nsecond line")
    assert subprocess.check_output(["git", "branch", "--show-current"], cwd=repo, text=True).strip() == "main"
    run("trial", "--close", second, "--phase", "04", "--result", "negative\nno improvement",
        "--disposition", "dropped", plain=True)
    assert "trial/04/002" in json.dumps(run("status", "--phase", "04", plain=True))
    run("trial", "--close", "EXP-900-unknown", "--phase", "04", plain=True, code=1)
    assert (repo / "trials/04" / first).is_dir()


def test_old_prove_header_stays_valid_only_without_a_trial_home(project):
    repo, run = project
    method(repo, version=False)
    result = run("check", "--prove", "04", plain=True, code=1)
    assert "prove_format" in json.dumps(result)
    (repo / ".planning/phases/04-local/04-CONTEXT.md").write_text("# Legacy\n")
    run("check", "--prove", "04", plain=True)
    run("trial", "--new", "--phase", "04", "--question", "q", "--asset", "a", "--rerun", "c",
        plain=True, code=1)


def conclusions(path, kind="answered", disposition="kept", evidence="measure.txt"):
    (path / "measure.txt").write_text("measured 3\n")
    reason = "\n    reason: No signal" if kind == "unanswered" else ""
    (path / "CONCLUSIONS.md").write_text(
        f"---\nid: {path.name}\ndisposition: {disposition}\nresolves:\n  - id: Q1\n    outcome: {kind}"
        f"{reason}\n    evidence: {evidence}\n---\nMeasurement.\n"
    )


@pytest.mark.skipif(not GND, reason="requires the pinned GND experiment CLI")
def test_native_close_records_only_success_and_rechecks_the_digest(project):
    repo, run = project
    identifier = register(run)
    home = repo / "trials/04"
    path = home / identifier
    subprocess.run([GND, "exp", "validate", path], check=True, capture_output=True)
    log = home / "trials.jsonl"
    before = log.read_bytes()
    close = ["trial", "--close", identifier, "--phase", "04"]
    result = run(*close, code=1)
    assert "14" in json.dumps(result) and log.read_bytes() == before
    (path / "CONCLUSIONS.md").write_text("---\nresolves: [\n---\n")
    result = run(*close, code=1)
    assert "3" in json.dumps(result) and log.read_bytes() == before
    conclusions(path, evidence="../elsewhere")
    run(*close, code=1)
    assert log.read_bytes() == before
    conclusions(path)
    method(repo, identifier, "trials/04/" + identifier)
    run("check", "--prove", "04", code=1)  # Native close succeeds, but the trial is still open.
    run(*close)
    run("check", "--prove", "04")
    with (path / "CONCLUSIONS.md").open("a") as out:
        out.write("A different measurement.\n")
    run("check", "--prove", "04", code=1)


def test_status_lists_trials_orphan_folders_and_unregistered_empty_branches(project):
    repo, run = project
    subprocess.run(["git", "branch", "trial/04/777"], cwd=repo, check=True)
    assert "trial/04/777" in json.dumps(run("status", "--phase", "04", plain=True))
    orphan = repo / "trials/04/EXP-400-interrupted"
    orphan.mkdir(parents=True)
    result = run("trial", "--phase", "04", "--new", "--question", "q", "--asset", "asset",
                 "--rerun", "repeat", plain=True)["data"]
    assert result["orphan_folders"] == [orphan.name]
    trial = result["id"]
    summary = run("status", "--phase", "04", plain=True)["data"]["trial_status"]
    assert summary["trials"][0]["id"] == trial and summary["trials"][0]["state"] == "open"
    assert summary["orphan_folders"] == [orphan.name]
    run("trial", "--phase", "04", "--close", trial, "--result", "measurement", "--disposition", "kept", plain=True)
    assert run("status", "--phase", "04", plain=True)["data"]["trial_status"]["trials"][0]["state"] == "kept"


@pytest.mark.skipif(not GND, reason="requires the pinned GND experiment CLI")
def test_three_trials_judged_by_registered_answers_and_scoped_folders(project):
    repo, run = project
    home = repo / "trials/04"
    kept = register(run)
    dropped = register(run, "--branch")
    open_id = register(run)
    conclusions(home / kept)
    conclusions(home / dropped, "unanswered", "dropped")
    run("trial", "--close", kept, "--phase", "04")
    run("trial", "--close", dropped, "--phase", "04")
    method(repo, kept, "trials/04/" + kept)
    run("check", "--prove", "04")
    for other, evidence in [(dropped, "trials/04/" + dropped), (open_id, "trials/04/" + open_id),
                            ("EXP-999-no-row", "trials/04"), (kept, ".planning")]:
        method(repo, other, evidence)
        run("check", "--prove", "04", code=1)
    method(repo, kept, "trials/04/" + kept)
    conclusions(home / open_id, "unanswered", "kept")
    run("trial", "--close", open_id, "--phase", "04")
    assert "answered" in json.dumps(run("check", "--prove", "04", code=1))


@pytest.mark.skipif(not GND, reason="requires the pinned GND experiment CLI")
def test_plain_log_findings_and_missing_log(project):
    repo, run = project
    run("trial", "--phase", "04", "--new", "--paid", "--decision", "DEC-404", "--question", "q", "--asset", "a",
        "--rerun", "c", plain=True, code=1)
    ident = register(run, "--paid", "--decision", "DEC-001", "--branch", plain=True)
    home = repo / "trials/04"
    method(repo, ident, "trials/04/" + ident)
    log = home / "trials.jsonl"
    row = json.loads(log.read_text())
    row["rerun"] = ""
    row["spend_decision"] = "DEC-404"
    log.write_text(json.dumps(row) + "\n")
    subprocess.run(["git", "branch", "-D", "trial/04/001"], cwd=repo, check=True, capture_output=True)
    data = json.dumps(run("check", "--prove", "04", code=1))
    assert all(word in data for word in ("rerun", "decision", "branch"))
    log.unlink()
    assert "log" in json.dumps(run("check", "--prove", "04", code=1))


def test_branch_starts_from_the_named_phase_and_nested_orphans_are_reported(project):
    repo, run = project
    subprocess.run(["git", "switch", "-qc", "another-checkout"], cwd=repo, check=True)
    subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@invalid",
                    "commit", "--allow-empty", "-qm", "another tip"], cwd=repo, check=True)
    nested = repo / "trials/04/archive/EXP-200-orphan"
    nested.mkdir(parents=True)
    ident = register(run, "--branch", plain=True)
    branch = run("status", "--phase", "04", plain=True)["data"]["trial_status"]["trials"][0]["branch"]
    assert subprocess.check_output(["git", "rev-parse", branch], cwd=repo) == subprocess.check_output(["git", "rev-parse", "main"], cwd=repo)
    assert subprocess.check_output(["git", "branch", "--show-current"], cwd=repo, text=True).strip() == "another-checkout"
    listing = run("status", "--phase", "04", plain=True)["data"]["trial_status"]
    assert listing["orphan_folders"] == ["archive/" + nested.name]
    assert ident in json.dumps(listing)
    state = repo / ".planning/STATE.md"
    state.write_text(state.read_text().replace("current_phase: 04", "current_phase: 05"))
    result = run("trial", "--new", "--phase", "04", "--question", "q", "--asset", "sample", "--rerun", "c",
                 "--branch", plain=True, code=1)
    assert "phase branch" in json.dumps(result)


@pytest.mark.skipif(not GND, reason="requires the pinned GND experiment CLI")
def test_native_folder_and_other_refs_under_the_prefix_are_not_trial_branches(project):
    repo, run = project
    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
    context.write_text("---\ntrial_home: trial/04\n---\n")
    subprocess.run(["git", "branch", "trial/04/notes"], cwd=repo, check=True)
    register(run)
    listing = run("status", "--phase", "04")["data"]["trial_status"]
    assert listing["trials"][0]["branch"] is None
    assert listing["unregistered_branches"] == []


@pytest.mark.skipif(not GND, reason="requires the pinned GND experiment CLI")
@pytest.mark.parametrize("change", ["missing", "unparseable", "cost omitted"])
def test_prove_reports_unavailable_open_experiment_metadata(project, change):
    repo, run = project
    ident = register(run, "--paid", "--decision", "DEC-001")
    method(repo)
    prove = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
    prove.write_text("\n".join(prove.read_text().splitlines()[:-1]) + "\n")
    (repo / ".planning/DECISIONS.md").write_text("| DEC-002 | unrelated |\n")
    assert "decision" in json.dumps(run("check", "--prove", "04", code=1))
    spec = repo / "trials/04" / ident / "SPEC.md"
    if change == "missing":
        spec.unlink()
    elif change == "unparseable":
        spec.write_text("---\nincomplete: [\n---\n")
    else:
        spec.write_text(spec.read_text().replace("cost: paid\n", "").replace("spend_decision: DEC-001\n", ""))
    result = run("check", "--prove", "04", code=2)
    assert result["error"]["code"] == "EXPERIMENT_DATA"
    assert ident in result["error"]["message"] and "SPEC.md" in result["error"]["message"]
    assert "warning" in run("status", "--phase", "04")["data"]["trial_status"]


@pytest.mark.parametrize("bad_close", [[], "closed", {}, {"result": 10, "disposition": "kept", "sha256": "a" * 64},
                                        {"result": "ok", "disposition": "kept", "sha256": []}])
def test_malformed_close_is_a_located_log_input_error(project, bad_close):
    repo, run = project
    register(run, plain=True)
    path = repo / "trials/04/trials.jsonl"
    row = json.loads(path.read_bytes())
    row["close"] = bad_close
    path.write_text(json.dumps(row) + "\n")
    result = run("facts", "--phase", "04", "--trials", plain=True, code=2)
    assert result["error"]["code"] == "TRIAL_LOG"
    assert "trials.jsonl:1:" in result["error"]["message"]
    assert "warning" in run("status", "--phase", "04", plain=True)["data"]["trial_status"]


def test_plain_proof_explicitly_reports_skipped_judgment(project):
    repo, run = project
    register(run, plain=True)
    method(repo, "EXP-999-unregistered", "trials/04")
    data = run("check", "--prove", "04", plain=True)["data"]
    assert data["issues"] == []
    assert any("trial rules" in note and "GND" in note for note in data["notes"])


@pytest.mark.skipif(not GND, reason="requires the pinned GND experiment CLI")
def test_code_spans_and_native_close_result_follow_the_structured_outcome(project):
    repo, run = project
    trial = register(run)
    folder = repo / "trials/04" / trial
    conclusions(folder)
    run("trial", "--close", trial, "--phase", "04")
    method(repo, "`" + trial + "`", "`trials/04/" + trial + "`")
    run("check", "--prove", "04")
    record = json.loads((folder.parent / "trials.jsonl").read_text())
    assert record["close"]["result"] == "Q1: answered"
    other = register(run)
    conclusions(folder.parent / other)
    run("trial", "--close", other, "--phase", "04", "--result", "measured 3")
    assert json.loads((folder.parent / "trials.jsonl").read_text().splitlines()[-1])["close"]["result"] == "measured 3"


@pytest.mark.skipif(not GND, reason="requires the pinned GND experiment CLI")
def test_configured_wrapper_with_no_gnd_on_path_reads_flow_yaml(project):
    repo, _ = project
    plugin = repo.parent / "installed"
    (plugin / ".claude-plugin").mkdir(parents=True)
    (plugin / ".claude-plugin/plugin.json").write_text("{}")
    shutil.copytree(ROOT / "skills/phase/process-phase", plugin / "skills/process-phase")
    shutil.copytree(ROOT / "skills/components", plugin / "skills/components")
    wrapper = repo.parent / "runner.py"
    wrapper.write_text("import os, sys\nos.execv(" + repr(GND) + ", [" + repr(GND) + ", *sys.argv[1:]])\n")
    config = repo / ".devtools/rules_check.settings.json"
    config.parent.mkdir()
    import shlex
    config.write_text(json.dumps({"gnd_command": shlex.join([sys.executable, str(wrapper)])}))
    env = dict(os.environ, PATH=str(repo.parent / "plain-bin"))
    def run(*args):
        done = subprocess.run([sys.executable, plugin / "skills/process-phase/scripts/phase_tool.py",
                               "--root", repo, "--format", "json", *args], env=env, cwd=repo, capture_output=True, text=True)
        assert done.returncode == 0, done.stdout + done.stderr
        return json.loads(done.stdout)["data"]
    row = run("trial", "--new", "--phase", "04", "--question", "Q?", "--asset", "a", "--rerun", "c")
    assert row["experiment"]
    trial = row["id"]
    dest = repo / "trials/04" / trial
    (dest / "measurement.txt").write_text("3\n")
    (dest / "CONCLUSIONS.md").write_text(
        f"---\nid: {trial}\ndisposition: kept\nresolves: [{{'id': Q1, 'outcome': answered, 'evidence': measurement.txt}}]\n---\n"
    )
    run("trial", "--close", trial, "--phase", "04")
    method(repo, trial, "trials/04/" + trial)
    assert run("check", "--prove", "04")["issues"] == []


@pytest.mark.skipif(not GND, reason="requires the trial rules")
def test_plain_close_digest_covers_exact_saved_result(project):
    repo, run = project
    trial = register(run, plain=True)
    run("trial", "--close", trial, "--phase", "04", "--result", "measured 4\n ", "--disposition", "kept", plain=True)
    method(repo, trial, "trials/04/" + trial)
    folder = repo / "trials/04"
    (folder / trial / "measurement.txt").write_text("Independent plain-folder evidence.\n")
    run("check", "--prove", "04")
    log = folder / "trials.jsonl"
    row = json.loads(log.read_bytes())
    row["close"]["result"] = row["close"]["result"].strip()
    log.write_text(json.dumps(row) + "\n")
    assert "digest" in json.dumps(run("check", "--prove", "04", code=1))


@pytest.mark.skipif(not GND, reason="requires the pinned GND experiment CLI")
def test_blank_explicit_native_result_uses_the_answer(project):
    repo, run = project
    trial = register(run)
    home = repo / "trials/04"
    conclusions(home / trial)
    run("trial", "--close", trial, "--phase", "04", "--result", " \n ")
    assert json.loads((home / "trials.jsonl").read_text())["close"]["result"] == "Q1: answered"


def claim_fixture(project, case):
    repo, run = project
    phase = repo / ".planning/phases/04-local"
    context = phase / "04-CONTEXT.md"
    plain = case != "native"
    trial = register(run, plain=plain)
    folder = repo / "trials/04" / trial
    if not plain:
        conclusions(folder)
    if case != "open":
        run("trial", "--phase", "04", "--close", trial, "--result", "measured",
            "--disposition", "dropped" if case == "dropped" else "kept", plain=plain)
    log = folder.parent / "trials.jsonl"
    if case in ("foreign", "stale close"):
        row = json.loads(log.read_text())
        if case == "foreign":
            row["phase"] = "05"
        else:
            row["close"]["result"] = "changed"
        log.write_text(json.dumps(row) + "\n")
    mode = "optional" if case == "mode" else "required"
    home = "" if case == "no home" else "trial_home: trials/04\n"
    verdict = "Pivot: replacement measured" if case == "pivot" else "Go"
    goals = "| Goal id | Verdict |\n|---|---|\n| G1 | " + verdict + " |\n"
    if case == "shared":
        goals += "| G2 | Go |\n"
    if case == "mixed":
        goals += "| G2 | Kill |\n"
        (folder / "failed.txt").write_text("G2 failed, no renewals\n")
    if case == "missing verdict":
        goals = goals.replace("Go |", " |")
    context.write_text(f"---\n{home}claim_controls: {mode}\n---\n## Goals and targets\n" + goals)
    method(repo, trial, version=case != "legacy")
    proof = phase / "04-EVIDENCE/prove.md"
    methods = proof.read_text()
    row = methods.splitlines()[-1]
    if case == "missing verdict":
        methods = methods.removesuffix(row + "\n")
    if case == "second method table":
        methods += methods[methods.index("### Method record"):]
    if case in ("shared", "duplicate method"):
        methods += (row.replace("G1", "G2") if case == "shared" else row) + "\n"
    if case == "outside evidence":
        methods = methods.replace("trials/04", ".planning")
    if case == "mixed":
        methods += "\n## 6. Deferrals\n| Deferred item | Reason | Destination |\n|---|---|---|\n| G2 | failed.txt | todo |\n"

    def save(name, obj):
        raw = json.dumps(obj).encode()
        if name == "controls":
            if case == "duplicate key":
                raw = b'{"version":1,' + raw[1:]
            elif case == "encoding":
                raw += b"\xff"
            elif case == "malformed":
                raw = raw[:-1]
        (folder / (name + ".json")).write_bytes(raw)
        return hashlib.sha256(raw).hexdigest()

    claims, inputs, expected = [], {}, {}
    for goal in (["G1", "G2"] if case == "shared" else ["G1"]):
        good, bad = goal + "-active", goal + "-inactive"
        inputs.update({good: "eligible patron", bad: "inactive patron"})
        expected.update({good: "allow", bad: "deny"})
        if case == "one side":
            expected[bad] = "allow"
        controls = [{"id": good, "observed": "allow"}, {"id": bad, "observed": expected[bad]}]
        claims.append(dict(goal=goal, hypothesis="Only active patrons borrow", scope="One copy",
                           falsifier="Inactive patron borrows", limits="No renewals", controls=controls))
    if case == "unpaired":
        del inputs[bad]
    if case == "blank input":
        inputs[good] = " "
    report = dict(version=1, trial=trial, inputs_sha256=save("inputs", inputs),
                  expectations_sha256=save("expectations", expected), claims=claims)
    if case == "empty":
        controls.clear()
    elif case == "repeat":
        controls.append(controls[0])
    elif case == "blank":
        claims[0]["limits"] = " "
    elif case == "enum":
        controls[0]["observed"] = "yes"
    elif case == "wrong allow":
        controls[1]["observed"] = "allow"
    elif case in ("wrong deny", "unknown"):
        controls[0]["observed"] = "deny" if case == "wrong deny" else "unknown"
    elif case == "field":
        report["extra"] = True
    elif case == "version":
        report["version"] = True
    elif case == "trial":
        report["trial"] = "EXP-099-trial"
    elif case == "missing goal":
        claims.clear()
    elif case == "extra goal":
        claims.append(dict(claims[0], goal="G3"))
    digest = save("controls", report)
    heading = "### Claim controls\n"
    binding = f"| G1 | {trial} | {digest} |\n"
    section = "## 4. Validated oracle cases\n" + heading + "| Goal | Trial id | SHA256 |\n|---|---|---|\n" + binding
    if case == "missing verdict":
        section = section.removesuffix(binding)
    if case == "shared":
        section += binding.replace("G1", "G2")
    elif case == "duplicate binding":
        section += binding
    elif case == "duplicate heading":
        section += heading
    elif case == "invalid digest":
        section = section.replace(digest, digest.upper())
    elif case == "wrong section":
        section = section.replace("4.", "3.")
    elif case == "missing table":
        section = ""
    proof.write_text(methods.replace("### Method record", section + "\n## 5. Contract\n### Method record", 1))
    if case in ("controls", "inputs", "expectations"):
        with (folder / (case + ".json")).open("ab") as stream:
            stream.write(b"\n")
    if case in ("missing", "directory", "symlink"):
        path = folder / "controls.json"
        path.rename(repo / "outside")
        if case == "directory":
            path.mkdir()
        if case == "symlink":
            path.symlink_to(repo / "outside")
    if case == "linked folder":
        folder.rename(repo / "outside")
        folder.symlink_to(repo / "outside")
    return folder


def test_claim_nested_goals(project):
    repo, run = project
    claim_fixture(project, "plain")
    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
    original = context.read_text()
    extra = "| Goal id | Verdict |\n|---|---|\n| G2 | Go |\n"
    for level in (1, 2, 3, 6):
        context.write_text(original + "\n" + "#" * level + " Additional targets\n" + extra)
        nested = level > 2
        result = run("check", "--prove", "04", plain=True, code=int(nested))
        assert ("missing method record for G2" in str(result)) == nested


@pytest.mark.parametrize("case", ["plain", "pivot", "shared", "mixed",
                                  pytest.param("native", marks=pytest.mark.skipif(not GND, reason="requires GND"))])
def test_claim_controls_replay(project, case):
    folder = claim_fixture(project, case)
    run = project[1]
    result = run("check", "--prove", "04", plain=case != "native")
    assert run("check", "--prove", "04", plain=case != "native") == result
    if case == "mixed":
        assert (folder / "failed.txt").read_text() == "G2 failed, no renewals\n"


@pytest.mark.parametrize("case", [
    "one side", "empty", "repeat", "blank", "enum", "field", "version", "malformed",
    "duplicate key", "encoding", "wrong allow", "wrong deny", "unknown", "duplicate heading",
    "missing verdict", "second method table", "wrong section", "missing table", "invalid digest", "unpaired", "blank input", "inputs",
    "expectations", "controls", "missing goal", "extra goal", "duplicate method", "duplicate binding",
    "trial", "missing", "directory", "symlink", "linked folder", "outside evidence", "open",
    "dropped", "foreign", "mode", "legacy", "no home", "stale close",
])
def test_claim_controls_refuse(project, case):
    folder = claim_fixture(project, case)
    response = project[1]("check", "--prove", "04", plain=True, code=1)
    assert response["error"]["code"] == "CHECK_FAILED"
    result = json.dumps(response)
    assert "eligible patron" not in result
    if case in ("wrong allow", "wrong deny", "unknown"):
        assert folder.name in result and ("G1-inactive" if case == "wrong allow" else "G1-active") in result
        assert ("inconclusive" if case == "unknown" else "mismatch") in result


@pytest.mark.parametrize("client", ["codex", "claude"])
def test_claim_controls_synced(project, client, monkeypatch):
    from test_sync import mixed_example

    repo, run = project
    skills = mixed_example(repo, "phase", client)
    monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
    folder = claim_fixture(project, "plain")
    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
    context.write_text(context.read_text().replace("claim_controls: required", "'claim_controls': 'required'"))
    run("check", "--prove", "04", plain=True)
    (folder / "inputs.json").unlink()
    refused = run("check", "--prove", "04", plain=True, code=1)
    assert "invalid claim files" in json.dumps(refused)
    claim_fixture(project, "wrong allow")
    context.write_text(context.read_text().replace("claim_controls: required", "'claim_controls': 'required'"))
    assert "mismatch" in str(run("check", "--prove", "04", plain=True, code=1))


@pytest.mark.parametrize("fragment,where,code", [
    ("~~~sh\n# replay\n~~~", "before", 0),
    ("````sh\n```\n# replay\n````", "inside", 0),
    ("<!-- draft\n### Claim controls\n### Method record\n-->", "before", 0),
    ("<!--\n{table}\n-->", "replace", 1),
    ("~~~md\n{table}\n~~~", "replace", 1),
    ("Uncomment the `<!--` block.", "before", 0),
    ("| C1 | ``<!-- hidden `` |", "before", 0),
    ("<!-->", "before", 0),
    ("<!-- note -->", "prefix", 1),
    ("    ", "indent", 1),
    ("\t", "indent", 1),
    ("    ", "example", 0),
])
def test_claim_controls_markdown(project, fragment, where, code):
    repo, run = project
    claim_fixture(project, "plain")
    proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
    start, heading, tail = proof.read_text().partition("### Claim controls\n")
    table, rest = tail.split("\n## 5.", 1)
    if where in ("indent", "example"):
        code_block = "\n".join(fragment + line for line in table.splitlines())
        table = "\n" + code_block + ("\n\n" + table if where == "example" else "")
    elif where == "prefix":
        heading = fragment + heading
    elif where == "replace":
        table = fragment.format(table=table)
    elif where == "before":
        start += fragment + "\n"
    else:
        heading += fragment + "\n"
    proof.write_text(start + heading + table + "\n## 5." + rest)
    response = run("check", "--prove", "04", plain=True, code=code)
    if code:
        assert "Claim controls" in json.dumps(response["data"]["issues"])


LENDING = ROOT / "examples/prove-lending"


def lending():
    import runpy
    return runpy.run_path(str(LENDING / "generate.py"))


def test_challenge_decisions(tmp_path):
    from itertools import product
    api = lending()
    for values in product((True, False, None), repeat=3):
        expected = "allow" if all(values) else "unknown" if all(x is not False for x in values) else "deny"
        assert api["decide"](*values) == expected
    source = ROOT / ".planning/milestones/prove-experiments/notes/phase-2-corpus"
    for name in ("answers.json", "inputs.json"):
        assert (LENDING / name).read_bytes() == (source / name).read_bytes()
    shutil.copytree(LENDING, tmp_path / "bad")
    answers = tmp_path / "bad/answers.json"
    answers.write_text(answers.read_text().replace('"allow"', '"deny"'))
    (tmp_path / "out").mkdir()
    with pytest.raises(ValueError, match="anchor"):
        api["generate"](answers.with_name("model.json"), tmp_path / "out", seed=17)


@pytest.mark.skipif(not GND, reason="requires pinned GND with synth")
def test_challenge_replay(project, tmp_path):
    repo, run = project
    generate = lending()["generate"]
    trials = []
    for seed in (17, 29):
        trial = register(run, plain=True)
        trials.append(trial)
        folder = repo / "trials/04" / trial
        replay = tmp_path / "replay" / trial
        replay.mkdir(parents=True)
        manifest = generate(LENDING / "model.json", folder, seed=seed)
        generate(LENDING / "model.json", replay, seed=seed)
        for name in ("challenge-inputs.json", "challenge-expectations.json"):
            assert (folder / name).read_bytes() == (replay / name).read_bytes()
        with pytest.raises(FileExistsError):
            generate(LENDING / "model.json", folder, seed=seed)
        cases = manifest["cases"]
        labels = json.loads((folder / "challenge-expectations.json").read_text())
        assert {c["id"] for c in cases} == set(labels)
        assert {c["variant"]: labels[c["id"]] for c in cases if c["origin"] == "authored"} == {
            **json.loads((LENDING / "answers.json").read_text()), "boundary": "allow", "late": "deny"}
        generated = [c for c in cases if c["origin"] == "generated"]
        assert sorted(c["class"] for c in generated) == ["conforming", "violating"]
        assert {c["variant"] for c in manifest["uncovered"]} == {"empty", "unsupported"}
        summary = json.loads((folder / "run.json").read_text())
        assert len(cases) == summary["count"] <= 50 and summary["seconds"] <= 30
        run("trial", "--phase", "04", "--close", trial, "--result", "generated",
            "--disposition", "kept", plain=True)
        method(repo, trial)
        result = run("check", "--prove", "04", plain=True)
        assert "inadequate_measurement" in str(result) and "13 cases, 2 generated, 13/15 variants" in str(result)
        assert "empty 0/15 zero subjects" in str(result) and "unsupported 0/15 no generator coverage" in str(result)
        context = repo / ".planning/phases/04-local/04-CONTEXT.md"
        before = context.read_text()
        context.write_text(before.replace("trial_home:", "challenge: required\ntrial_home:"))
        assert "inadequate_measurement" in str(run("check", "--prove", "04", plain=True, code=1))
        context.write_text(before)
    assert len(set(trials)) == 2


@pytest.mark.parametrize("mode,exit_code", [("required", 1), ("optional", 1), ("advisory", 0)])
def test_challenge_mode(project, mode, exit_code):
    claim_fixture(project, "plain")
    context = project[0] / ".planning/phases/04-local/04-CONTEXT.md"
    context.write_text(context.read_text().replace("trial_home:", f"challenge: {mode}\ntrial_home:"))
    result = project[1]("check", "--prove", "04", plain=True, code=exit_code)
    if exit_code:
        assert "challenge" in str(result).lower()


@pytest.mark.parametrize("case", [
    "missing", "directory", "symlink", "encoding", "duplicate key", "field", "stale",
    "duplicate case", "foreign", "trial", "missing label", "extra label", "swap", "nan",
    "advisory", "required", "empty", "bad coverage", "open", "dropped", "missing class",
])
def test_challenge_files(project, case):
    repo, run = project
    trial = register(run, plain=True)
    folder = repo / "trials/04" / trial
    if case != "open":
        run("trial", "--phase", "04", "--close", trial, "--result", "ready",
            "--disposition", "dropped" if case == "dropped" else "kept", plain=True)
    method(repo, trial)
    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
    if case != "advisory":
        context.write_text(context.read_text().replace("trial_home:", "challenge: required\ntrial_home:"))

    def digest(obj):
        return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

    def save(name, obj):
        raw = json.dumps(obj).encode()
        (folder / name).write_bytes(raw)
        return hashlib.sha256(raw).hexdigest()

    deps = dict.fromkeys(("model", "generator", "adapter", "decisions", "gnd"), "a" * 64)
    required = ["yes", "no"]
    obligation = dict(id="decision", rule_sha256="b" * 64, dependencies=deps,
                      scope={"desk": "one"}, required=required)
    inputs, answers, cases = {}, {}, []
    for variant, label in zip(required, ("allow", "deny")):
        value = {"x": variant}
        row = dict(variant=variant, obligation="decision", origin="authored", input_sha256=digest(value))
        key = digest(dict(**row, seed=17, dependencies=deps))
        inputs[key], answers[key] = value, label
        cases.append(dict(**row, id=key))
    gaps = []
    if case == "empty":
        inputs, answers, cases = {}, {}, []
        gaps = [dict(obligation="decision", variant=v, count=0, denominator=2, reason="empty")
                for v in required]
    if case == "duplicate case":
        cases.append(cases[0])
    if case == "foreign":
        cases[0]["id"] = "0" * 64
    if case == "bad coverage":
        required.append("lost")
    if case == "missing class":
        cases[0]["origin"] = "generated"
    if case == "missing label":
        answers.pop(key)
    if case == "extra label":
        answers["x"] = "deny"
    if case == "nan":
        inputs[key]["x"] = float("nan")
    manifest = dict(version=1, seed=17, cases=cases, obligations=[obligation], uncovered=gaps)
    report = dict(version=1, trial="other" if case == "trial" else trial,
                  manifest_sha256=save("manifest.json", manifest),
                  inputs_sha256=save("challenge-inputs.json", inputs),
                  expectations_sha256=save("challenge-expectations.json", answers))
    if case == "swap":
        save("challenge-expectations.json", dict(zip(answers, reversed(list(answers.values())))))
    if case == "field":
        report["extra"] = True
    if case == "stale":
        report["manifest_sha256"] = "d" * 64
    save("challenge.json", report)
    path = folder / "challenge.json"
    if case == "missing":
        path.unlink()
    if case == "directory":
        path.unlink()
        path.mkdir()
    if case == "symlink":
        path.symlink_to(path.rename(folder / "other"))
    if case == "encoding":
        path.write_bytes(b"\xff")
    if case == "duplicate key":
        path.write_bytes(b'{"version":1,' + path.read_bytes()[1:])
    result = run("check", "--prove", "04", plain=True, code=int(case != "advisory"))
    if case in ("advisory", "required", "empty"):
        assert "inadequate_measurement" in str(result)
        assert ("0 cases" if case == "empty" else "2 cases") in str(result)
        assert "0 generated" in str(result)
    else:
        assert "inadequate_measurement" not in str(result)
        assert result["error"]["code"] == "CHECK_FAILED" and "challenge" in str(result).lower()


@pytest.mark.parametrize("client", ["codex", "claude"])
def test_challenge_synced(project, client, monkeypatch):
    from test_sync import mixed_example
    skills = mixed_example(project[0], "phase", client)
    monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
    test_challenge_files(project, "required")


@pytest.mark.parametrize("fault", ["missing", "quarantine", "wrong", "timeout", "limit"])
def test_challenge_generation_failure(tmp_path, monkeypatch, fault):
    generate = lending()["generate"]
    env = generate.__globals__
    if fault == "timeout":
        monkeypatch.setitem(env, "SECONDS", 0)
    if fault == "limit":
        monkeypatch.setitem(env, "LIMIT", 1)

    def synth(*args, **kwargs):
        # Contradict the expected conforming result with an actual duplicate.
        pop = tmp_path / "facts"
        meta = tmp_path / "meta"
        pop.write_text(json.dumps(dict(population=dict(label="conforming"),
                                       facts=dict(held=[dict(copy=1, branch=x) for x in [1, 2]]))))
        meta.write_text("{}")
        rows = [] if fault == "missing" else [
            {"class": "conforming", "population": str(pop), "sidecar": str(meta)}]
        return subprocess.CompletedProcess([], 0, json.dumps(dict(exit_code=0, populations=rows,
                                                                 quarantined=fault == "quarantine")))

    monkeypatch.setattr(subprocess, "run", synth)
    with pytest.raises((ValueError, TimeoutError), match={
            "missing": "missing", "wrong": "uniqueness", "quarantine": "quarantined",
            "timeout": "time budget", "limit": "case budget"}[fault]):
        generate(LENDING / "model.json", tmp_path, seed=17)
    summary = json.loads((tmp_path / "run.json").read_text())
    assert summary["truncated"] and summary["count"] == (0 if fault == "limit" else 11)
    assert not (tmp_path / "challenge.json").exists()


@pytest.mark.parametrize("fault", ["target", "isolation", "verdict", "seed", "facts", "list", "all"])
def test_challenge_sidecar(project, fault):
    repo, run = project
    trial = register(run, plain=True)
    folder = repo / "trials/04" / trial
    method(repo, trial)
    run("trial", "--phase", "04", "--close", trial, "--result", "ready", "--disposition", "kept", plain=True)

    def save(name, obj):
        raw = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()
        if name:
            (folder / name).write_bytes(raw)
        return hashlib.sha256(raw).hexdigest()

    deps = dict.fromkeys(("model", "generator", "adapter", "decisions", "gnd"), "a" * 64)
    ob = dict(id="test", rule_sha256="b" * 64, dependencies=deps, scope={"desk": 1}, required=["v"])
    value = {"copy": 1}
    row = dict(variant="v", obligation="test", origin="generated", constraint="unique",
               input_sha256=save(None, value), **{"class": "violating"})
    ident = save(None, dict(**row, seed=0, dependencies=deps))
    pop = {"population": {"label": "violating"}, "facts": {"held": [{"x": 1}]}}
    if fault in ("facts", "all"):
        del pop["facts"]
    row["population_sha256"] = save("violating.json", pop)
    meta = {"population_sha256": row["population_sha256"], "class": "violating", "baseline_seed": 0,
            "expectations": {"unique": {"expected_verdict": "fail"}}, "target": "unique",
            "isolation_verified": True}
    changes = {"target": ("target", "other"), "isolation": ("isolation_verified", False),
               "verdict": ("expectations", {"unique": {"expected_verdict": "pass"}}),
               "seed": ("baseline_seed", False), "list": ("expectations", ["unique"])}
    for key, (field, replacement) in changes.items():
        if fault in (key, "all"):
            meta[field] = replacement
    row["sidecar_sha256"] = save("violating.meta.json", meta)
    manifest = dict(version=1, seed=0, cases=[dict(**row, id=ident)], obligations=[ob], uncovered=[])
    save("challenge.json", dict(version=1, trial=trial, manifest_sha256=save("manifest.json", manifest),
                                inputs_sha256=save("challenge-inputs.json", {ident: value}),
                                expectations_sha256=save("challenge-expectations.json", {ident: "deny"})))
    assert "invalid evidence" in str(run("check", "--prove", "04", plain=True))


@pytest.mark.parametrize("kind,pairs,expected", [
    ("conforming", [(1, 1), (2, 1)], True),
    ("conforming", [(1, 1), (2, 2)], True),
    ("violating", [(1, 1), (1, 2), (2, 3)], None),
    ("violating", [(1, 1), (2, 2), (2, 3)], None),
    ("violating", [(1, 1), (2, 2)], "reject"),
])
def test_challenge_grouping(kind, pairs, expected):
    api = lending()
    rows = [dict(copy=c, branch=b) for c, b in pairs]
    pop = json.dumps(dict(population=dict(label=kind), facts=dict(held=rows))).encode()
    verdict = "fail" if kind == "violating" else "pass"
    meta = {"class": kind, "population_sha256": hashlib.sha256(pop).hexdigest(), "target": api["TARGET"],
            "seed": 17, "baseline_seed": 17, "isolation_verified": True, "gnd_version": "0.7.4",
            "generator_version": "gnd-synth/1", "expectations": {api["TARGET"]: {"expected_verdict": verdict}}}
    if expected == "reject":
        with pytest.raises(ValueError, match="uniqueness"):
            api["population"](pop, meta, kind, 17)
    else:
        value = api["population"](pop, meta, kind, 17)
        assert value["observations"][1] is expected and len(value["held"]) == len(rows)
        if expected is None:
            assert value["loan"]["copy"] == pairs[1][0]


@pytest.mark.parametrize("supplied", [False, True])
def test_challenge_mixed_methods(project, supplied):
    repo, run = project
    trial = register(run, plain=True)
    run("trial", "--phase", "04", "--close", trial, "--result", "ready", "--disposition", "kept", plain=True)
    method(repo, trial)
    proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
    row = proof.read_text().splitlines()[-1].replace("G1", "G2").replace("trials/04", ".planning")
    proof.write_text(proof.read_text() + row + "\n")
    if supplied:
        (repo / "trials/04" / trial / "challenge.json").write_text("{}")
    result = run("check", "--prove", "04", plain=True)
    assert ("invalid evidence" in str(result)) == supplied
    assert "challenge needs" not in str(result)


@pytest.mark.skipif(not GND, reason="requires pinned GND with synth")
def test_challenge_conflict(tmp_path):
    path = tmp_path / "challenge.json"
    path.write_text("keep")
    with pytest.raises(FileExistsError):
        lending()["generate"](LENDING / "model.json", tmp_path, seed=17)
    assert list(tmp_path.iterdir()) == [path] and path.read_text() == "keep"


def experiment():
    import runpy
    return runpy.run_path(str(LENDING / "experiment.py"))


def test_variation_controls():
    import runpy
    corpus = ROOT / ".planning/milestones/prove-experiments/notes/phase-3-corpus"
    inputs, answers = (json.loads((corpus / name).read_text()) for name in ("inputs.json", "answers.json"))
    api = experiment()
    subject = runpy.run_path(str(LENDING / "subjects.py"))["checkout"]
    eligible = dict(member=[1, 1], desk=1, checkout=10, observations=[True] * 3)
    for variant, payload in inputs.items():
        rendered = api["render"](eligible, variant=variant)
        assert json.dumps(rendered, sort_keys=True) == json.dumps(payload, sort_keys=True)
        assert subject(payload) == api["oracle"](payload) == answers[variant]
        assert subject(payload, ignore_branch=True) == ("allow" if variant == "other-desk" else answers[variant])
    for invalid in (True, 7.0, "07", "+7", "٧"):
        with pytest.raises(ValueError):
            subject(dict(inputs["base"], local=invalid))
    assert subject(dict(inputs["base"], events=None)) == "unknown"
    assert subject(dict(inputs["base"], held=[{"copy": 1, "branch": 1}, {"copy": 2, "branch": 2}],
                        copy=1)) == "allow"
    assert subject(dict(inputs["base"], held=[{"copy": 1, "branch": 1}, {"copy": 1, "branch": 2}],
                        copy=1)) == "unknown"


def test_variation_minimum():
    from itertools import combinations
    api = experiment()
    data = dict(desk=1, local=7, checkout=10, note="noise",
                events=[["grant", 1, 8, 8], ["grant", 2, 7, 9], ["grant", 3, 7, 4]])
    original = json.dumps(data)
    result = api["reduce_failure"](data, subject="ignore-branch", expected="deny", observed="allow")
    assert json.dumps(data) == original
    candidates = [dict(desk=1, local=7, checkout=10, events=list(rows))
                  for n in range(4) for rows in combinations(data["events"], n)
                  if any(r[2] == 7 for r in rows)]
    smallest = min(candidates, key=lambda v: (len(api["canonical"](v)), api["canonical"](v)))
    assert result["reduced"] == smallest and len(result["transformations"]) == 3
    assert not api["reduce_failure"](smallest, subject="ignore-branch",
                                     expected="deny", observed="allow")["transformations"]
    for pair in [("allow", "deny"), ("deny", "unknown"), ("deny", "deny")]:
        with pytest.raises(ValueError):
            api["reduce_failure"](data, subject="ignore-branch", expected=pair[0], observed=pair[1])


@pytest.fixture(scope="module")
def executions(tmp_path_factory):
    if not GND:
        pytest.skip("requires GND synthesis")
    runs = {}
    for seed in (17, 29):
        trial = tmp_path_factory.mktemp("execution") / "EXP-001-trial"
        trial.mkdir()
        lending()["generate"](LENDING / "model.json", trial, seed=seed)
        experiment()["measure"](trial)
        runs[seed] = trial
    return runs


def test_variation_replay(executions, project):
    repo, run = project
    for seed, trial in executions.items():
        ident = run("trial", "--phase", "04", "--new", "--question", f"Seed {seed} checkout variations",
                    "--asset", "fictional desk", "--rerun", f"generate.py --seed {seed} then experiment.py",
                    plain=True)["data"]["id"]
        replay = repo / "trials/04" / ident
        lending()["generate"](LENDING / "model.json", replay, seed=seed)
        before = (replay / "challenge.json").read_bytes()
        api = experiment()
        api["measure"](replay)
        assert (replay / "challenge.json").read_bytes() == before
        for name in ("variations", "variation-inputs", "variation-expectations", "observations", "reductions"):
            assert (trial / (name + ".json")).read_bytes() == (replay / (name + ".json")).read_bytes()
        with pytest.raises(FileExistsError):
            api["measure"](replay)
        inputs = json.loads((trial / "variation-inputs.json").read_text())
        answers = json.loads((trial / "variation-expectations.json").read_text())
        rows = json.loads((trial / "observations.json").read_text())["rows"]
        assert len(inputs) == len(answers) == 19 and len(rows) == 38
        assert all(not set(x).intersection({"observations", "variant", "expected", "class"}) for x in inputs.values())
        failures = [r for r in rows if answers[r["id"]] != r["observed"]]
        assert len(failures) == 2 and all(r["subject"] == "ignore-branch" for r in failures)
        assert all(answers[r["id"]] == "deny" and r["observed"] == "allow" for r in failures)
        result = json.loads((trial / "execution.json").read_text())
        assert not result["truncated"] and result["seconds"] <= 30
        run("trial", "--phase", "04", "--close", ident, "--result", "measured",
            "--disposition", "kept", plain=True)
        method(repo, ident)
        assert "38/38 executed, 2 mismatches" in str(run("check", "--prove", "04", plain=True))


@pytest.mark.parametrize("case", ["ok", "missing", "variation", "repeat", "foreign", "stale", "link",
                                   "partial", "lineage", "reduced", "different", "truncated", "bad time",
                                   "changed answer", "wrong source", "no-op", "unbased", "adapter only", "subject only", "prior", "codex", "claude",
                                   "incomplete", "false incomplete", "not truncated"])
def test_variation_report(project, executions, case, monkeypatch):
    repo, run = project
    if case in ("codex", "claude"):
        from test_sync import mixed_example
        skills = mixed_example(repo, "phase", case)
        monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
    trial = register(run, plain=True)
    folder = repo / "trials/04" / trial
    shutil.copytree(executions[17], folder, dirs_exist_ok=True)
    run("trial", "--phase", "04", "--close", trial, "--result", "observed", "--disposition", "kept", plain=True)
    method(repo, trial)
    context = repo / ".planning/phases/04-local/04-CONTEXT.md"

    def read(name):
        return json.loads((folder / (name + ".json")).read_text())

    def write(name, obj):
        raw = json.dumps(obj).encode()
        (folder / (name + ".json")).write_bytes(raw)
        return hashlib.sha256(raw).hexdigest()

    report = read("execution")
    obs, reductions, variants = (read(n) for n in ("observations", "reductions", "variations"))
    rows = obs["rows"]
    if case == "missing":
        rows.pop(0)
    if case == "variation":
        variants["required"].append("lost")
    if case == "repeat":
        rows.append(rows[0])
    if case == "foreign":
        rows[0]["id"] = "f" * 64
    if case == "stale":
        rows[0]["manifest_sha256"] = "e" * 64
    if case == "lineage":
        reductions["rows"][0]["original_input_sha256"] = "d" * 64
    if case == "reduced":
        reductions["rows"][0]["reduced"]["desk"] = 7
    if case == "different":
        reductions["rows"][0]["expected"] = "unknown"
    if case in ("incomplete", "false incomplete", "not truncated"):
        reductions["rows"][0]["incomplete"] = case != "false incomplete"
        report["truncated"] = case != "not truncated"
    if case == "truncated":
        report["truncated"] = True
    if case == "bad time":
        report["seconds"] = False
    if case == "changed answer":
        answers = read("variation-expectations")
        answers[rows[0]["id"]] = "unknown"
        variants["expectations_sha256"] = write("variation-expectations", answers)
    if case in ("no-op", "wrong source", "unbased"):
        row = next(v for v in variants["cases"] if v["variant"] == "rename")
        base = next(v for v in variants["cases"] if v["variant"] == "base" and v["source"] == row["source"])
        payloads, answers = read("variation-inputs"), read("variation-expectations")
        old = row.pop("id")
        if case == "wrong source":
            row["source"] = "f" * 64
        else:
            payloads[old] = payloads[base["id"]]
            row["input_sha256"] = base["input_sha256"]
        if case == "unbased":
            variants["cases"].remove(base)
            del payloads[base["id"]], answers[base["id"]]
            rows[:] = [r for r in rows if r["id"] != base["id"]]
        identity = dict(**row, manifest_sha256=variants["manifest_sha256"],
                        adapter_sha256=variants["adapter_sha256"])
        new = hashlib.sha256(json.dumps(identity, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        row["id"] = new
        payloads[new], answers[new] = payloads.pop(old), answers.pop(old)
        for item in rows:
            if item["id"] == old:
                item["id"] = new
        variants["inputs_sha256"] = write("variation-inputs", payloads)
        variants["expectations_sha256"] = write("variation-expectations", answers)
    report.update(observations_sha256=write("observations", obs), reductions_sha256=write("reductions", reductions),
                  variations_sha256=write("variations", variants))
    write("execution", report)
    if case == "link":
        path = folder / "observations.json"
        path.symlink_to(path.rename(folder / "saved"))
    if case == "partial":
        (folder / "execution.json").unlink()
    if case in ("adapter only", "subject only"):
        for name in ("execution", "variations", "variation-inputs", "variation-expectations",
                     "observations", "reductions"):
            (folder / (name + ".json")).unlink()
        (folder / ("subjects.py" if case == "adapter only" else "experiment.py")).unlink()
    if case == "prior":
        context.write_text(context.read_text().replace("trial_home:", "claim_controls: required\ntrial_home:"))
    result = str(run("check", "--prove", "04", plain=True, code=int(case == "prior")))
    context.write_text(context.read_text().replace("trial_home:", "challenge: required\ntrial_home:"))
    required = str(run("check", "--prove", "04", plain=True, code=1))
    for response in (result, required):
        if case in ("ok", "missing", "variation", "truncated", "codex", "claude", "prior", "incomplete"):
            assert "inadequate_measurement" in response and "2 mismatches" in response
            assert ("37/38 executed" if case == "missing" else "38/38 executed") in response
            if case == "variation":
                assert "checkout/lost 0/1" in response
            if case == "incomplete":
                assert "1 incomplete reductions" in response
            if case == "truncated":
                assert "truncated" in response
        else:
            assert "invalid evidence" in response


@pytest.mark.skipif(not GND, reason="requires GND synthesis")
@pytest.mark.parametrize("limit,value", [("SECONDS", 0), ("LIMIT", 14), ("LIMIT", 20)])
def test_variation_budget(tmp_path, limit, value, monkeypatch):
    lending()["generate"](LENDING / "model.json", tmp_path, seed=17)
    measure = experiment()["measure"]
    monkeypatch.setitem(measure.__globals__, limit, value)
    report = measure(tmp_path)
    assert report["truncated"] is True
    rows = json.loads((tmp_path / "observations.json").read_text())["rows"]
    if value == 20:
        replay, = json.loads((tmp_path / "reductions.json").read_text())["rows"]
        assert replay["incomplete"] and replay["transformations"] == []
    assert len(rows) == (0 if limit == "SECONDS" else 2 if value == 14 else 14)


def test_variation_crash():
    api = experiment()
    with pytest.raises(ValueError):
        api["reduce_failure"](dict(desk=1, checkout=10, local=7, events=[["bad", 2, 7, 8]]),
                              subject="ignore-branch", expected="deny", observed="allow")


def test_variation_crashing_candidate(monkeypatch):
    api = experiment()
    original = api["observe"]
    def subject(item, name):
        if not item["events"]:
            raise ValueError("empty")
        return original(item, name)
    monkeypatch.setitem(api["reduce_failure"].__globals__, "observe", subject)
    payload = dict(desk=1, local=7, checkout=10, note="morning", events=[["grant", 2, 7, 9]])
    result = api["reduce_failure"](payload, subject="ignore-branch", expected="deny", observed="allow")
    assert result["transformations"] == ["remove-note"]


@pytest.mark.parametrize("case", ["partial", "desk", "decimal", "invalid", "bad event"])
def test_variation_generalization(case):
    api = experiment()
    if case == "partial":
        data = api["render"](dict(desk=1, member=[2, 1], checkout=10, observations=[True, False, None]),
                             variant="base")
        assert api["oracle"](data) == api["checkout"](data) == "deny"
    elif case == "desk":
        data = api["render"](dict(desk=2, member=[2, 5], checkout=10, observations=[True] * 3),
                             variant="other-desk")
        assert api["oracle"](data) == api["checkout"](data) == "deny"
        assert api["observe"](data, "ignore-branch") == "allow"
    elif case == "decimal":
        data = dict(desk="1", local="7", checkout=10, events=[["grant", 1, "7", 9]])
        assert api["oracle"](data) == api["checkout"](data) == "allow"
    else:
        local = "07" if case == "invalid" else 7
        data = dict(desk=1, local=local, checkout=10,
                    events=[["bad" if case == "bad event" else "grant", 1, local, 9]])
        with pytest.raises(ValueError):
            api["oracle"](data)


def test_variation_future_identifier():
    api = experiment()
    payload = dict(desk=1, local=7, checkout=10, events=[["grant", 1, "07", 12]])
    for evaluate in (api["oracle"], api["checkout"]):
        with pytest.raises(ValueError, match="invalid identifier"):
            evaluate(payload)


def fault_context(repo, trial, pin, mode="required"):
    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
    anchor = f"fault_plan_{trial}: {pin}\n" if pin else ""
    context.write_text(f"---\ntrial_home: trials/04\nchallenge: {mode}\n{anchor}---\n")
    return context


def test_fault_controls():
    import runpy
    approved = ROOT / ".planning/milestones/prove-experiments/notes/phase-4-corpus"
    for name in ("controls", "answers"):
        assert (LENDING / f"fault-{name}.json").read_bytes() == (approved / f"{name}.json").read_bytes()
    fault = runpy.run_path(str(LENDING / "subjects.py"))["faulty_checkout"]
    payload = dict(desk=1, local="7", events=[["grant", 1, 7, 10]], checkout=10)
    for name in json.loads((approved / "answers.json").read_text()):
        assert fault(payload, fault=name) == ("deny" if name == "always-deny" else "allow")
    with pytest.raises(ValueError):
        fault(payload, fault="other")


@pytest.mark.skipif(not GND, reason="requires pinned GND synthesis")
def test_fault_measurement(project):
    repo, run = project
    approved = ROOT / ".planning/milestones/prove-experiments/notes/phase-4-corpus"
    answers = json.loads((approved / "answers.json").read_text())
    for seed in (17, 29):
        trial = register(run, plain=True)
        folder = repo / "trials/04" / trial
        lending()["generate"](LENDING / "model.json", folder, seed=seed)
        report = experiment()["measure"](folder, validate_faults=True)
        assert not report["truncated"] and report["seconds"] <= 30
        def read(name):
            return json.loads((folder / (name + ".json")).read_text())
        plan, validation = read("fault-plan"), read("validation")
        assert {x["fault"]: [x["expected"], x["faulty"]] for x in plan["controls"]} == answers
        rows = read("observations")["rows"] + read("fault-observations")["rows"]
        matrix = {(r["id"], r["subject"]): r["observed"] for r in rows}
        assert len(matrix) == len(rows) == 19 * 8
        omitted = set(validation["withheld"])
        assert omitted == {k for k, v in read("variation-inputs").items()
                           if any(b != v["desk"] for _, b, _, _ in v["events"] or [])}
        assert len(omitted) == 2
        for key, expected in read("variation-expectations").items():
            assert matrix[key, "reference"] == expected
            assert (matrix[key, "ignore-branch"] != expected) == (key in omitted)
        for control in plan["controls"]:
            assert matrix[control["case"], control["fault"]] == control["faulty"]
        with pytest.raises(FileExistsError):
            experiment()["measure"](folder, validate_faults=True)
        run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
        method(repo, trial)
        fault_context(repo, trial, validation["plan_sha256"])
        result = str(run("check", "--prove", "04", plain=True, code=1))
        assert "inadequate_measurement" in result and "7/7 detected" in result and "0 reference mismatches" in result
        assert "withheld 6/7" in result and "ignore-branch survived" in result


@pytest.mark.skipif(not GND, reason="requires pinned GND synthesis")
@pytest.mark.parametrize("key", ["LIMIT", "SECONDS", "crash"])
def test_fault_budget(tmp_path, monkeypatch, key):
    lending()["generate"](LENDING / "model.json", tmp_path, seed=17)
    api = experiment()
    if key == "crash":
        def crash(*args, **kwargs):
            raise ValueError("unavailable")
        monkeypatch.setitem(api["measure"].__globals__, "faulty_checkout", crash)
    else:
        monkeypatch.setitem(api["measure"].__globals__, key, 14 if key == "LIMIT" else 0)
    result = api["measure"](tmp_path, validate_faults=True)
    assert result["truncated"]
    assert len(json.loads((tmp_path / "fault-observations.json").read_text())["rows"]) <= 6


def fault_fixture(project, case, *, obligation=None, scope=None):
    repo, run = project
    trial = register(run, plain=True)
    folder = repo / "trials/04" / trial
    run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
    method(repo, trial)

    def save(name, obj):
        raw = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()
        if name:
            (folder / name).write_bytes(raw)
        return hashlib.sha256(raw).hexdigest()

    deps = dict.fromkeys(("model", "generator", "adapter", "decisions", "gnd"), "a" * 64)
    ob = obligation or dict(id="demo", rule_sha256="b" * 64, dependencies=deps, scope=scope or {"desk": 1}, required=["eligible"])
    item = dict(local=1)
    row = dict(obligation=ob["id"], variant="eligible", origin="authored", input_sha256=save(None, item))
    source = save(None, dict(**row, seed=17, dependencies=deps))
    manifest = dict(version=1, seed=17, cases=[dict(**row, id=source)], obligations=[ob], uncovered=[])
    digest = save("manifest.json", manifest)
    save("challenge.json", dict(version=1, trial=trial, manifest_sha256=digest,
         inputs_sha256=save("challenge-inputs.json", {source: item}),
         expectations_sha256=save("challenge-expectations.json", {source: "allow"})))
    adapter = save("experiment.py", {})
    inputs, cases = {}, []
    additional = case in ("retained", "retained error", "neutral reference", "collapsed")
    third = 2 if case == "collapsed" else 3
    for name, local in [("base", 1), ("rename", 2)] + ([("third", third)] if additional else []):
        payload = dict(local=local)
        variant = dict(source=source, variant=name, relation="identity" if local == 1 else "preserve",
                       input_sha256=save(None, payload))
        key = save(None, dict(**variant, adapter_sha256=adapter, manifest_sha256=digest))
        inputs[key] = payload
        cases.append(dict(**variant, id=key))
    a, b, *rest = inputs
    variants = dict(version=1, manifest_sha256=digest, adapter_sha256=adapter, cases=cases,
                    required=["rename", "absent"] if case == "gap" else ["rename"] + (["third"] if additional else []),
                    inputs_sha256=save("variation-inputs.json", inputs),
                    expectations_sha256=save("variation-expectations.json", dict.fromkeys(inputs, "allow")))
    observations, reductions = [], []
    for i, key in enumerate(inputs):
        for name in ("reference", "ignore-branch"):
            wrong = (name == "reference" and case == "reference" and key == b)
            wrong |= name == "reference" and case == "neutral reference" and key in rest
            wrong |= name == "ignore-branch" and (key == b if case == "unrelated" else key == a)
            observed = "deny" if wrong else "allow"
            observations.append(dict(id=key, subject=name, observed=observed, manifest_sha256=digest))
            if wrong:
                reductions.append(dict(id=key, subject=name, observed=observed, expected="allow", source=source,
                                  original_input_sha256=cases[i]["input_sha256"], transformations=[], reduced=inputs[key]))
    if case == "no reduction":
        reductions.clear()
    if case == "no execution":
        observations.pop()
    execution = dict(version=1, trial=trial, manifest_sha256=digest, variations_sha256=save("variations.json", variants),
                     subjects_sha256=save("subjects.py", {}), truncated=case == "truncated", seconds=1,
                     observations_sha256=save("observations.json", dict(rows=observations)),
                     reductions_sha256=save("reductions.json", dict(rows=reductions)))
    controls = [dict(fault="ignore-branch", case=a, expected="allow", faulty="deny"),
                dict(fault="reject", case=b, expected="allow", faulty="deny")]
    plan = dict(version=1, trial=trial, manifest_sha256=digest, variations_sha256=execution["variations_sha256"],
                subjects_sha256=execution["subjects_sha256"], candidate="product", controls=controls)
    pin = save(None, plan)
    rows = [dict(id=key, subject=name, observed="allow") for name in ("reject", "product") for key in inputs]
    rows[1]["observed"] = "allow" if case == "survives" else "deny"
    if case == "collapsed":
        rows[2]["observed"] = rows[1]["observed"]
    if case in ("defect", "survives", "reference", "gap", "truncated"):
        rows[-1]["observed"] = "deny"
    if case == "missing":
        rows.pop()
    if case == "repeat":
        rows.append(rows[0])
    if case in ("no fault", "retained error"):
        rows.pop(0)
    if case == "duplicate":
        controls.append(controls[0])
    if case == "overlap":
        plan["candidate"] = "reject"
    if case == "same":
        controls[0]["faulty"] = "allow"
    if case == "answer":
        controls[0].update(expected="unknown")
    if case == "foreign":
        rows[-1]["id"] = "e" * 64
    if case == "shorter":
        controls.pop()
        rows = rows[2:]
    if case == "cross":
        rows.append(dict(id=a, subject="reference", observed="allow"))
    report = dict(version=1, trial=trial, plan_sha256=save("fault-plan.json", plan),
                  execution_sha256=save("execution.json", execution), withheld=[a],
                  observations_sha256=save("fault-observations.json", dict(rows=rows)))
    if case == "field":
        report["extra"] = True
    if case == "stale":
        report["execution_sha256"] = "a" * 64
    if case == "all":
        report["withheld"] = [a, b]
    if additional:
        report["withheld"] = rest
    if case == "null":
        report["execution_sha256"] = None
    save("validation.json", report)
    path = folder / "validation.json"
    if case == "partial":
        path.unlink()
    if case == "link":
        path.symlink_to(path.rename(folder / "saved"))
    if case == "encoding":
        path.write_bytes(b"\xff")
    if case == "nan":
        report["version"] = float("nan")
        save("validation.json", report)
    return trial, None if case == "unbound" else pin if case == "shorter" else report["plan_sha256"]


@pytest.mark.parametrize("case", ["ok", "defect", "reference", "unrelated", "survives", "missing", "gap",
    "truncated", "unbound", "all", "repeat", "cross", "foreign", "duplicate", "overlap", "same", "answer",
    "field", "stale", "shorter", "partial", "link", "encoding", "nan", "prior", "codex", "claude",
    "retained", "retained error", "null", "neutral reference", "no fault", "no execution", "no reduction", "collapsed"])
def test_fault_status(project, case, monkeypatch):
    repo, run = project
    if case in ("codex", "claude"):
        from test_sync import mixed_example
        skills = mixed_example(repo, "phase", case)
        monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
    trial, pin = fault_fixture(project, case)
    for mode in ("advisory", "required"):
        context = fault_context(repo, trial, pin, mode)
        if case == "prior":
            context.write_text(context.read_text().replace("challenge:", "claim_controls: required\nchallenge:"))
        good = case in ("ok", "codex", "claude", "all", "retained")
        result = str(run("check", "--prove", "04", plain=True,
                         code=int(case == "prior" or (mode == "required" and not good))))
        if good:
            assert " supported," in result and "2/2 detected" in result
            if case == "all":
                assert "untested" in result
            if case == "retained":
                assert "withheld 2/2 supported" in result
        elif case == "defect":
            assert "product_defect" in result
        elif case in ("reference", "unrelated", "survives", "missing", "gap", "truncated", "unbound",
                      "retained error", "no fault", "no execution", "neutral reference"):
            assert "inadequate_measurement" in result and "detected" in result
            if case == "retained error":
                assert "withheld 2/2 inadequate_measurement" in result
            if case in ("survives", "unrelated"):
                assert "1/2 detected" in result and "survived" in result
        elif case != "prior":
            assert "invalid evidence" in result


@pytest.mark.parametrize("binding", ["both", "absent", "duplicate", "foreign", "stale", "malformed"])
def test_fault_multiple_trials(project, binding):
    repo, run = project
    first, one = fault_fixture(project, "ok")
    proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
    row = proof.read_text().splitlines()[-1]
    second, two = fault_fixture(project, "ok")
    assert first != second and one != two
    proof.write_text(proof.read_text() + row.replace("G1", "G2") + "\n")
    context = fault_context(repo, first, one)
    extra = {"both": f"fault_plan_{second}: {two}", "absent": "",
             "duplicate": f"fault_plan_{first}: {one}\nfault_plan_{second}: {two}",
             "foreign": f"fault_plan_EXP-099-trial: {two}\nfault_plan_{second}: {two}",
             "malformed": f"fault_plan_{second}: not-hex",
             "stale": f"fault_plan_{second}: {one}"}[binding]
    context.write_text(context.read_text().replace("trial_home:", extra + "\ntrial_home:"))
    response = str(run("check", "--prove", "04", plain=True, code=int(binding != "both")))
    if binding == "both":
        assert all(f"challenge {trial} supported," in response for trial in (first, second))
    elif binding == "absent":
        assert f"challenge {second} inadequate_measurement" in response
    else:
        assert "invalid evidence" in response
        unaffected = second if binding == "duplicate" else first
        assert f"challenge {unaffected} supported," in response
        if binding == "foreign":
            assert f"challenge {second} supported," in response


@pytest.mark.parametrize("setting, code, expected", [
    ('"challenge": required', 1, "product_defect"),
    ("'challenge': 'required' # enforce", 1, "product_defect"),
    ('"challenge": advisory', 0, "product_defect"),
    ('"challenge": required\nchallenge: advisory', 1, "challenge needs"),
    ('"challenge": optional', 1, "challenge needs"),
    ('"challenge:note": required', 0, "product_defect"),
])
def test_challenge_quoted_mode(project, setting, code, expected):
    repo, run = project
    trial, pin = fault_fixture(project, "defect")
    context = fault_context(repo, trial, pin)
    context.write_text(context.read_text().replace("challenge: required", setting))
    assert expected in str(run("check", "--prove", "04", plain=True, code=code))


@pytest.mark.parametrize("pattern", [
    'fault_plan_{trial}: "{pin}"', "fault_plan_{trial}: '{pin}'", '"fault_plan_{trial}": {pin}',
    "fault_plan_{trial}: {pin} # measured", "'fault_plan_{trial}': '{pin}' # measured",
])
def test_fault_frontmatter(project, pattern):
    repo, run = project
    trial, pin = fault_fixture(project, "ok")
    context = fault_context(repo, trial, pin)
    context.write_text(context.read_text().replace(f"fault_plan_{trial}: {pin}", pattern.format(trial=trial, pin=pin)))
    assert " supported," in str(run("check", "--prove", "04", plain=True))


@pytest.mark.parametrize("name,expected", [
    ("read-future", "deny"), ("ignore-availability", "deny"), ("literal-patron", "deny"),
    ("unknown-as-deny", "deny"), ("ignore-branch", "deny"), ("always-deny", "deny"), ("always-allow", "allow"),
])
def test_fault_contrast(name, expected):
    data = dict(desk=1, local=7, checkout=10, events=[])
    assert experiment()["faulty_checkout"](data, fault=name) == expected


@pytest.mark.parametrize("case", ["bogus", "duplicate", "reference", "same", "wrong"])
def test_fault_freeze(tmp_path, case, monkeypatch):
    api = experiment()
    freeze = api["freeze_faults"]
    controls, answers = (json.loads((LENDING / f"fault-{name}.json").read_text()) for name in ("controls", "answers"))
    manifest = {"cases": []}
    cases, labels = [], {}
    for i, control in enumerate(controls):
        key = str(i)
        manifest["cases"].append(dict(id=key, obligation="checkout", variant=control["source"]))
        cases.append(dict(id=key, source=key, variant=control["variation"]))
        labels[key] = answers[control["fault"]][0]
    if case == "duplicate":
        controls[0] = controls[1]
    elif case == "reference":
        controls[0]["fault"] = "reference"
        answers["reference"] = answers.pop("always-allow")
    else:
        answers["always-allow"] = {"bogus": ["deny", "bogus"], "same": ["deny", "deny"],
                                   "wrong": ["allow", "deny"]}[case]
    (tmp_path / "fault-controls.json").write_text(json.dumps(controls))
    (tmp_path / "fault-answers.json").write_text(json.dumps(answers))
    monkeypatch.setitem(freeze.__globals__, "HERE", tmp_path)
    with pytest.raises(ValueError):
        freeze(tmp_path, manifest, "a" * 64, "b" * 64, "c" * 64, cases, {}, labels)
    assert not (tmp_path / "fault-plan.json").exists()


def promotion_notes(run, code=0):
    result = run("check", "--prove", "04", plain=True, code=code)
    return [json.loads(n.removeprefix("replay proposal ")) for n in result["data"].get("notes", [])
            if n.startswith("replay proposal ")]


def promotion_hash(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


@pytest.mark.skipif(not GND, reason="requires pinned GND synthesis")
@pytest.mark.parametrize("seed", [17, 29])
def test_promotion_replay(project, seed):
    repo, run = project
    corpus = ROOT / ".planning/milestones/prove-experiments/notes/phase-5-corpus"
    controls = json.loads((corpus / "controls.json").read_text())
    answers = json.loads((corpus / "answers.json").read_text())
    trial = register(run, plain=True)
    folder = repo / "trials/04" / trial
    lending()["generate"](LENDING / "model.json", folder, seed=seed)
    experiment()["measure"](folder, validate_faults=True)
    run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
    method(repo, trial)

    def read(name):
        return json.loads((folder / (name + ".json")).read_bytes())

    def snapshot():
        return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.iterdir() if p.is_file()}

    hashes = snapshot()
    context = fault_context(repo, trial, read("validation")["plan_sha256"])
    assert not promotion_notes(run, 1)
    context.write_text(context.read_text().replace("trial_home:", "challenge_replays: propose\ntrial_home:"))
    proposals = promotion_notes(run, 1)
    assert len(proposals) == 2
    context.write_text(context.read_text().replace("required", "advisory"))
    assert proposals == promotion_notes(run) == promotion_notes(run)
    assert hashes == snapshot()
    m = read("manifest")
    ob, = [o for o in m["obligations"] if o["id"] == controls["rule"]]
    expected = []
    for selector, steps in zip(controls["sources"], answers["transformations"], strict=True):
        source, = [c for c in m["cases"] if c["obligation"] == ob["id"] and c["variant"] == selector["source"]]
        case, = [c for c in read("variations")["cases"] if c["source"] == source["id"]
                 and c["variant"] == selector["variation"]]
        replay = dict(id=case["id"], source=source["id"], original_input_sha256=case["input_sha256"],
                      transformations=steps, reduced=controls["input"], subject="ignore-branch",
                      expected=answers["input"]["expected"], observed=answers["input"]["ignore-branch"])
        expected.append(dict(version=1, trial=trial, seed=seed, obligation=ob["id"], rule_sha256=ob["rule_sha256"],
                             dependencies=ob["dependencies"], manifest_sha256=hashes["manifest.json"],
                             variations_sha256=hashes["variations.json"], adapter_sha256=hashes["experiment.py"],
                             subjects_sha256=hashes["subjects.py"], reductions_sha256=hashes["reductions.json"],
                             expectations_sha256=hashes["variation-expectations.json"],
                             replay_sha256=promotion_hash(replay), expected_sha256=promotion_hash(replay["expected"]),
                             replay=replay))
    assert proposals == sorted(expected, key=lambda p: p["replay"]["id"])
    assert not list(repo.rglob("*TESTLOCK.json"))
    exercise_promotion_lock(repo, run, expected[0], controls, answers)
    assert hashes == snapshot()


def exercise_promotion_lock(repo, run, chosen, controls, answers):
    tests = repo / "tests/acceptance/p04_replay"
    fixtures = repo / "tests/fixtures/p04_replay"
    for path in (tests, fixtures):
        path.mkdir(parents=True)
    test = tests / "test_checkout.py"
    helper = tests / "p04_helpers.py"
    for dest in (test, helper):
        shutil.copyfile(LENDING / "regression" / dest.name, dest)
    product = repo / "subjects.py"
    shutil.copyfile(LENDING / "subjects.py", product)
    fixture = fixtures / "checkout.json"
    fixture.write_text(json.dumps(chosen, sort_keys=True))
    altered = json.loads(fixture.read_bytes())
    altered["replay"]["expected"] = "allow"
    altered.update(expected_sha256=promotion_hash("allow"), replay_sha256=promotion_hash(altered["replay"]))
    fixture.write_text(json.dumps(altered))
    review = LENDING / "regression/review.py"

    def compare(code):
        result = subprocess.run([sys.executable, "-B", review, fixture], cwd=repo, text=True,
                                input=json.dumps(run("check", "--prove", "04", plain=True)), capture_output=True)
        assert result.returncode == code, result.stderr
        assert ("proposal differs" if code else "proposal matches") in result.stdout

    compare(1)
    fixture.write_text(json.dumps(chosen, sort_keys=True))
    compare(0)

    def check(subject, code, message=""):
        result = subprocess.run([sys.executable, "-B", test], cwd=repo, text=True, capture_output=True,
                                env=dict(os.environ, CHECKOUT_SUBJECT=subject, PYTHONPATH=str(repo)))
        assert result.returncode == code and message in result.stderr, (result.stdout, result.stderr)

    inventory = {p: p.read_bytes() for p in (fixture, helper, test)}
    check("ignore-branch", 1, "AssertionError: expected deny, observed allow")
    check("invalid", 1, "unknown subject")
    product.write_text("def checkout(*args, **kwargs): return 'deny'\n")
    check("reference", 1, "AssertionError: expected allow, observed deny")
    shutil.copyfile(LENDING / "subjects.py", product)
    assert all(p.read_bytes() == raw for p, raw in inventory.items())
    assert chosen["replay"]["reduced"] == controls["input"] and answers["contrast"]["expected"] == "allow"
    phase = repo / ".planning/phases/04-local"
    (phase / "04-TESTS.md").write_text(
        "checkout → test_checkout_replay. Branch mismatch red on ignore-branch. Same-desk contrast "
        "rejects constant denial. Reviewed helper, test and exact fixture. No broader coverage. "
        "Initial Specify approval delegated under auto=true for this disposable demonstration.\n")
    write = ("testlock", "--phase", "04", "--write", "--fixture", str(fixtures.relative_to(repo)))
    run(*write, plain=True)
    lock = phase / "04-TESTLOCK.json"
    original = lock.read_bytes()
    verify = ("check", "--testlock", "04")
    run(*verify, plain=True)
    check("reference", 0)
    for field in ("expected", "reduced", "manifest_sha256", "generator", "adapter_sha256"):
        obj = json.loads(inventory[fixture])
        target = (obj["replay"] if field in obj["replay"] else
                  obj["dependencies"] if field == "generator" else obj)
        target[field] = "allow" if field == "expected" else "changed"
        fixture.write_text(json.dumps(obj, sort_keys=True))
        run(*verify, plain=True, code=1)
    run(*write, plain=True, code=1)
    assert run(*write, "--relock", plain=True, code=2)["error"]["code"] == "NEEDS_DEC"
    assert original == lock.read_bytes()
    fixture.unlink()
    run(*verify, plain=True, code=1)
    fixture.write_bytes(inventory[fixture])
    for p in (helper, test):
        p.write_bytes(inventory[p] + b"\n")
        run(*verify, plain=True, code=1)
        p.write_bytes(inventory[p])
    extra = fixtures / "extra.json"
    extra.write_text("{}")
    run(*verify, plain=True, code=1)
    extra.unlink()
    run(*verify, plain=True)
    assert original == lock.read_bytes()


@pytest.mark.parametrize("case", ["codex", "claude", "missing", "wrong", "matching", "truncated",
                                   "incomplete", "source", "stale", "validation", "unkept", "foreign",
                                   "prior", "duplicate", "invalid", "mixed"])
def test_promotion_controls(project, executions, monkeypatch, case):
    repo, run = project
    if case in ("codex", "claude"):
        from test_sync import mixed_example
        skills = mixed_example(repo, "phase", case)
        monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
    trial = register(run, plain=True)
    folder = repo / "trials/04" / trial
    shutil.copytree(executions[17], folder, dirs_exist_ok=True)
    method(repo, trial)
    context = fault_context(repo, trial, None, "advisory")
    enabled = context.read_text().replace("trial_home:", "challenge_replays: propose\ntrial_home:")
    context.write_text(enabled)
    if case == "unkept":
        assert not promotion_notes(run)
    run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
    original = promotion_notes(run)
    assert len(original) == 2
    if case in ("codex", "claude", "unkept"):
        return
    if case in ("duplicate", "invalid", "prior"):
        setting = {"duplicate": "challenge_replays: propose", "invalid": "challenge_replays: write",
                   "prior": "claim_controls: required"}[case]
        context.write_text(enabled.replace("challenge_replays: propose",
                                            setting if case == "invalid" else setting + "\nchallenge_replays: propose"))
        assert promotion_notes(run, 1) == (original if case == "prior" else [])
        return
    if case == "foreign":
        method(repo, "EXP-999-trial")
        assert not promotion_notes(run)
        context.write_text(enabled.replace("advisory", "required"))
        assert not promotion_notes(run, 1)
        return
    if case == "mixed":
        proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
        first = proof.read_text().splitlines()[-1]
        second = register(run, plain=True)
        (folder.parent / second / "challenge.json").write_text("{}")
        run("trial", "--phase", "04", "--close", second, "--result", "bad", "--disposition", "kept", plain=True)
        method(repo, second)
        proof.write_text(proof.read_text() + first.replace("G1", "G2") + "\n")
        assert promotion_notes(run) == original
        return
    report = json.loads((folder / "execution.json").read_bytes())
    obs = json.loads((folder / "observations.json").read_bytes())
    reductions = json.loads((folder / "reductions.json").read_bytes())
    row = reductions["rows"][0]
    reference = next(x for x in obs["rows"] if x["id"] == row["id"] and x["subject"] == "reference")
    if case == "missing":
        obs["rows"].remove(reference)
    if case == "wrong":
        reference["observed"] = row["observed"]
        reductions["rows"].append(dict(row, subject="reference"))
    if case == "matching":
        next(x for x in obs["rows"] if x["id"] == row["id"] and x["subject"] == row["subject"])["observed"] = row["expected"]
        reductions["rows"].remove(row)
    if case in ("truncated", "incomplete"):
        report["truncated"] = True
        if case == "incomplete":
            row["incomplete"] = True
    if case == "source":
        row["source"] = "0" * 64
    if case == "validation":
        (folder / "validation.json").write_text("{}")
    for name, data in (("observations", obs), ("reductions", reductions)):
        raw = json.dumps(data).encode()
        (folder / (name + ".json")).write_bytes(raw)
        report[name + "_sha256"] = hashlib.sha256(raw).hexdigest()
    (folder / "execution.json").write_text(json.dumps(report))
    if case == "stale":
        (folder / "reductions.json").unlink()
    remaining = promotion_notes(run)
    ids = [p["replay"]["id"] for p in original if p["replay"]["id"] != row["id"]]
    assert [p["replay"]["id"] for p in remaining] == (ids if case in ("missing", "wrong", "matching") else [])
    context.write_text(enabled.replace("advisory", "required"))
    assert promotion_notes(run, 1) == remaining


@pytest.mark.parametrize("setting, code", [("challenge_replays: propose", 0),
                                           ('"challenge": required', 1),
                                           ("'challenge': advisory", 0),
                                           ("challenge_replays: replace", 1),
                                           ("'challenge_replays': write", 1),
                                           ('"challenge_replays": propose\nchallenge_replays: propose', 1),
                                           ('"challenge_replays:note": reviewed', 0),
                                           ("'challenge_replays:note': reviewed", 0),
                                           ('"challenge_replays :note": reviewed', 0),
                                           ("'challenge_replays\": propose", 1),
                                           ("challenge_replays-note: reviewed", 0)])
def test_promotion_legacy(project, setting, code):
    repo, run = project
    method(repo, version=False)
    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
    context.write_text(f"---\n{setting}\n---\n")
    assert not promotion_notes(run, code)
    assert not list(repo.rglob("*TESTLOCK.json"))


@pytest.mark.parametrize("extra, selected", [
    ("challenge_replays-note: reviewed", False),
    ("'challenge_replays-note': reviewed", True),
    ('"challenge_replays.meta": reviewed', True),
    ("challenge_replays/other: reviewed", False),
    ('"challenge_replays:note": reviewed', False),
    ("'challenge_replays:note': reviewed", True),
    ('"challenge_replays :note": reviewed', True),
])
def test_promotion_other_keys(project, executions, extra, selected):
    repo, run = project
    trial = register(run, plain=True)
    shutil.copytree(executions[17], repo / "trials/04" / trial, dirs_exist_ok=True)
    run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
    method(repo, trial)
    context = fault_context(repo, trial, None, "advisory")
    setting = "'challenge_replays': \"propose\" # selected\n" if selected else ""
    context.write_text(context.read_text().replace("trial_home:", extra + "\n" + setting + "trial_home:"))
    assert len(promotion_notes(run)) == (2 if selected else 0)


def test_promotion_guidance():
    roots = [ROOT / "skills/phase/process-phase"]
    roots.extend(ROOT / "plugins" / provider / "skills" / skill
                 for provider in ("dvtm", "dvtp") for skill in ("process-phase", "process-roadmap-phase"))
    for root in roots:
        template = root / "templates/PROVE.md"
        text = template.read_text()
        assert "references/trials.md" in text and "references/specify.md" in text, template


INHERIT = ROOT / ".planning/milestones/prove-experiments/notes/phase-6-corpus"


def inheritance_fixture(project, *, case="ok", local=None, scope=None):
    repo, run = project
    source, pin = fault_fixture(project, case, scope=scope)
    home = repo / "trials/04"
    old = home / source
    ob, = json.loads((old / "manifest.json").read_bytes())["obligations"]
    extra = dict(ob, id="reciprocal", scope={"desk": 2})
    if local:
        trial, local_pin = fault_fixture(project, local, obligation=extra)
        folder = home / trial
        snapshot = folder / "inherited" / source
        shutil.copytree(old, snapshot)
    else:
        trial, local_pin, folder = source, None, old
        snapshot = folder / "inherited" / source
        snapshot.mkdir(parents=True)
        for p in list(folder.iterdir()):
            if p.is_file():
                p.rename(snapshot / p.name)
    meta = dict(phase="03", revision="c" * 40, trial=source, plan_sha256=pin)
    for name in ("challenge", "validation"):
        meta[name + "_sha256"] = hashlib.sha256((snapshot / (name + ".json")).read_bytes()).hexdigest()
    row = dict(ob, source_sha256=promotion_hash(dict(source=meta, obligation=ob)))
    report = dict(version=1, trial=trial, source=meta, obligations=[row])
    return folder, snapshot, report, local_pin


def bind_inheritance(repo, folder, report, local_pin=None, mode="required"):
    raw = json.dumps(report).encode()
    (folder / "inheritance.json").write_bytes(raw)
    ctx = fault_context(repo, folder.name, local_pin, mode)
    binding = f"inheritance_{folder.name}: {hashlib.sha256(raw).hexdigest()}"
    ctx.write_text(ctx.read_text().replace("trial_home:", binding + "\ntrial_home:"))
    return ctx


def inheritance_result(run, code):
    data = run("check", "--prove", "04", plain=True, code=code)["data"]
    messages = data.get("notes", []) + [r["message"] for r in data.get("issues", [])]
    return "\n".join(messages)


@pytest.mark.parametrize("control", json.loads((INHERIT / "controls.json").read_bytes()), ids=lambda c: c["case"])
def test_inheritance_corpus(project, control):
    repo, run = project
    answer = json.loads((INHERIT / "answers.json").read_bytes())[control["case"]]
    folder, _, report, pin = inheritance_fixture(project, local="ok" if "local" in control else None)
    row, = report["obligations"]
    if "change" in control:
        key = control["change"]
        (row if key == "rule_sha256" else row["dependencies"])[key] = "d" * 64
    for field in ("scope", "required"):
        if field in control:
            row[field] = control[field]
    if "add" in control:
        report["obligations"].append(dict(row, **control["add"], source_sha256=None))
    for mode in ("required", "advisory"):
        bind_inheritance(repo, folder, report, pin, mode)
        summary = inheritance_result(run, answer["exit"] if mode == "required" else 0)
        for name, status in answer["prior"].items():
            assert f"{name}={status}" in summary
        assert "remaining=" + (",".join(answer["remaining"]) or "none") in summary
        assert ("inadequate_measurement" if answer["exit"] else "supported") in summary
        assert "reused=" + str(list(answer["prior"].values()).count("covered")) + "/" + str(len(answer["prior"])) in summary
        assert report["source"]["revision"] in summary
        if "change" in control:
            assert control["change"] in summary
        if "local" in control:
            assert "local=supported" in summary


@pytest.mark.parametrize("case", [
    "revision", "trial", "phase", "future", "root", "plan", "manifest", "row", "swap", "duplicate",
    "foreign", "dropped", "open", "stale close", "encoding", "nan", "link", "parent", "escape", "missing",
    "recursive", "unbound", "dangling", "unrelated", "orphan", "extra", "duplicate pin", "bad pin", "no row",
    "stale pin", "empty", "version", "duplicate key", "source id", "new digest", "local link",
])
def test_inheritance_invalid(project, case):
    repo, run = project
    folder, snap, report, pin = inheritance_fixture(project, local="ok" if case == "unrelated" else None)
    meta, rows = report["source"], report["obligations"]
    if case in ("revision", "phase", "future", "root", "plan", "escape", "source id"):
        field, value = {"revision": ("revision", "d" * 40), "phase": ("phase", "04"), "future": ("phase", "11"),
                        "root": ("validation_sha256", "0" * 64), "plan": ("plan_sha256", "0" * 64),
                        "escape": ("trial", "../" + snap.name), "source id": ("trial", "EXP-999-trial")}[case]
        meta[field] = value
        if case != "revision":
            ob, = json.loads((snap / "manifest.json").read_bytes())["obligations"]
            rows[0]["source_sha256"] = promotion_hash(dict(source=meta, obligation=ob))
    if case == "trial":
        report["trial"] = "EXP-900-other"
    if case == "manifest":
        (snap / "manifest.json").write_text("{}")
    if case == "row":
        rows[0]["source_sha256"] = "1" * 64
    if case == "no row":
        rows[0]["source_sha256"] = None
    if case == "swap":
        rows.append(dict(rows[0], id="another"))
        rows[0]["source_sha256"] = None
    if case == "new digest":
        rows.append(dict(rows[0], id="new"))
    if case == "duplicate":
        rows.append(rows[0])
    if case == "empty":
        rows.clear()
    if case == "version":
        report["version"] = True
    if case == "extra":
        report["status"] = "supported"
    if case == "foreign":
        method(repo, "EXP-999-trial")
    if case in ("open", "dropped", "stale close"):
        log = folder.parent / "trials.jsonl"
        item = json.loads(log.read_bytes())
        if case == "open":
            del item["close"]
        elif case == "dropped":
            item["close"]["disposition"] = "dropped"
        else:
            item["close"]["result"] = "edited"
        log.write_text(json.dumps(item) + "\n")
    if case in ("link", "parent"):
        path = snap.parent if case == "parent" else snap / "observations.json"
        path.symlink_to(path.rename(repo / "outside"))
    if case == "missing":
        (snap / "reductions.json").unlink()
    if case == "recursive":
        (snap / "inheritance.json").write_text("{}")
    if case == "orphan":
        (folder / "observations.json").write_text("{}")
    if case == "nan":
        rows[0]["scope"]["desk"] = float("nan")
    ctx = bind_inheritance(repo, folder, report, pin)
    path = folder / "inheritance.json"
    if case in ("encoding", "duplicate key"):
        raw = path.read_bytes()
        new = b"\xff" if case == "encoding" else b'{"version":1,' + raw[1:]
        ctx.write_text(ctx.read_text().replace(hashlib.sha256(raw).hexdigest(), hashlib.sha256(new).hexdigest()))
        path.write_bytes(new)
    if case == "local link":
        path.symlink_to(path.rename(repo / "outside"))
    if case == "stale pin":
        path.write_bytes(path.read_bytes() + b"\n")
    if case == "dangling":
        path.unlink()
    if case == "unbound":
        ctx = fault_context(repo, folder.name, None)
    if case in ("duplicate pin", "bad pin"):
        line = next(x for x in ctx.read_text().splitlines() if x.startswith("inheritance_"))
        ctx.write_text(ctx.read_text().replace(line, line + "\n" + line if case == "duplicate pin" else line[:-2]))
    for mode in ("required", "advisory"):
        ctx.write_text(ctx.read_text().replace("challenge: required", "challenge: " + mode))
        message = inheritance_result(run, int(mode == "required"))
        assert "challenge" in message and "demo=covered" not in message


@pytest.mark.parametrize("case", ["ok", "defect", "gap", "missing", "truncated", "survives", "reference",
                                   "codex", "claude", "prior", "mixed", "nested", "model", "gnd", "array"])
def test_inheritance_verdict(project, case, monkeypatch):
    repo, run = project
    if case in ("codex", "claude"):
        from test_sync import mixed_example
        skills = mixed_example(repo, "phase", case)
        monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
    folder, _, report, pin = inheritance_fixture(project, case=case)
    row = report["obligations"][0]
    if case in ("model", "gnd"):
        row["dependencies"][case] = "9" * 64
    if case in ("nested", "array"):
        row["scope"]["desk"] = [{"id": None if case == "nested" else 1}]
    ctx = bind_inheritance(repo, folder, report, pin)
    if case == "mixed":
        proof = ctx.parent / "04-EVIDENCE/prove.md"
        first = proof.read_text().splitlines()[-1]
        second = register(run, plain=True)
        method(repo, second)
        proof.write_text(proof.read_text() + first.replace("G1", "G2") + "\n")
    setting = "claim_controls: required\n" if case == "prior" else ""
    ctx.write_text(ctx.read_text().replace("trial_home:", setting + "challenge_replays: propose\ntrial_home:"))
    message = inheritance_result(run, int(case not in ("ok", "codex", "claude")))
    if case in ("ok", "codex", "claude", "prior", "mixed", "defect"):
        assert "demo=covered" in message
        assert ("product_defect" if case == "defect" else "supported") in message
    else:
        kind = "changed" if case in ("model", "gnd", "array") else "unknown" if case == "nested" else "untested"
        assert f"demo={kind}" in message and "inadequate_measurement" in message
    assert "replay proposal " not in message


@pytest.mark.parametrize("source, local, status", [
    ("ok", "defect", "product_defect"), ("defect", "ok", "product_defect"),
    ("defect", "gap", "inadequate_measurement"), ("ok", "truncated", "inadequate_measurement"),
])
def test_inheritance_priority(project, source, local, status):
    repo, run = project
    folder, _, report, pin = inheritance_fixture(project, case=source, local=local)
    row = report["obligations"][0]
    report["obligations"].append(dict(row, id="reciprocal", scope={"desk": 2}, source_sha256=None))
    bind_inheritance(repo, folder, report, pin)
    result = inheritance_result(run, 1)
    assert f"challenge {folder.name} {status}," in result
    assert "demo=covered" in result and "reciprocal=untested" in result


@pytest.mark.parametrize("setting", ["inheritance_notes: previous result", "inheritance_policy: unchanged"])
def test_inheritance_absent(project, setting):
    repo, run = project
    trial, pin = fault_fixture(project, "ok")
    context = fault_context(repo, trial, pin)
    context.write_text(context.read_text().replace("trial_home:", setting + "\ntrial_home:"))
    assert " supported," in inheritance_result(run, 0)


@pytest.mark.parametrize("case", ["ordered", "missing", "array", "source null", "same revision",
                                   "local conflict", "quoted", "unbound local"])
def test_inheritance_dimensions(project, case):
    scope = {"desk": 1, "members": ["a", "b"]}
    if case == "source null":
        scope["desk"] = None
    local = "ok" if case in ("local conflict", "unbound local") else None
    repo, run = project
    folder, _, report, pin = inheritance_fixture(project, local=local, scope=scope)
    row, = report["obligations"]
    row["scope"] = {"members": ["a", "b"], "desk": 1}
    if case == "array":
        row["scope"]["members"].reverse()
    if case == "missing":
        del row["scope"]["desk"]
    if case == "same revision":
        report["source"]["revision"] = "a" * 64
        original = {k: v for k, v in row.items() if k != "source_sha256"}
        row["source_sha256"] = promotion_hash(dict(source=report["source"], obligation=original))
    if local:
        report["obligations"].append(dict(row, id="reciprocal", source_sha256=None,
                                          scope={"desk": 1 if case == "local conflict" else 2}))
    ctx = bind_inheritance(repo, folder, report, None if case == "unbound local" else pin)
    if case == "quoted":
        key = "inheritance_" + folder.name
        ctx.write_text(ctx.read_text().replace(key + ":", f'"{key}" :').replace("\ntrial_home:", " # approved\ntrial_home:"))
    ok = case in ("ordered", "same revision", "quoted")
    result = inheritance_result(run, int(not ok))
    if ok:
        assert "demo=covered" in result
    elif case == "local conflict":
        assert "invalid evidence" in result
    elif case == "unbound local":
        assert "inadequate_measurement" in result and "remaining=reciprocal" in result
    elif case == "source null":
        assert "demo=unknown" in result
    else:
        assert "demo=changed" in result and "scope." in result


def test_prove_configuration_corpus():
    import runpy
    api = runpy.run_path(str(TOOL))
    corpus = ROOT / ".planning/milestones/structured-prove-parsing/notes/phase-1-corpus"
    observations = {}
    for case in json.loads((corpus / "inputs.json").read_bytes()):
        settings = api["_prove_settings"](case["document"], role=case["role"])
        pins = api["_resolve_pins"](settings, trials={"EXP-001-a", "EXP-002-b"})
        if settings.errors:
            result = dict(error="global", line=settings.errors[0].line)
        elif pins.errors:
            problem = pins.errors[0]
            result = dict(error="unattributed", line=problem.line)
            if problem.trial:
                result.update(error="trial", trial=problem.trial)
                assert problem.trial not in pins.faults and problem.trial not in pins.imports
                if pins.faults:
                    result.update(unaffected=next(iter(pins.faults)))
        else:
            result = dict(fields=dict(settings.fields))
        assert case["id"] not in observations
        observations[case["id"]] = result
    answers = json.loads((corpus / "answers.json").read_bytes())
    assert len(answers) == len(observations) == 320
    for key, result in observations.items():
        assert result == answers[key], key


@pytest.mark.parametrize("case", ["plain", "wrong allow"])
def test_prove_configuration_claim(project, case):
    repo, run = project
    claim_fixture(project, case)
    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
    original = context.read_text()
    corpus = ROOT / ".planning/milestones/structured-prove-parsing/notes/phase-1-corpus"
    for item in json.loads((corpus / "inputs.json").read_bytes()):
        if item["id"].startswith("claim_controls-"):
            setting = item["document"].splitlines()[1]
            body = original.replace("claim_controls: required", setting)
            context.write_bytes(body.replace("\n", "\r\n" if "\r" in item["document"] else "\n").encode())
            result = run("check", "--prove", "04", plain=True, code=int(case != "plain"))
            if case != "plain":
                assert "mismatch" in str(result)


def test_prove_configuration_invalid(project):
    repo, run = project
    claim_fixture(project, "plain")
    path = repo / ".planning/phases/04-local/04-CONTEXT.md"
    data = path.read_bytes()
    for value in (b'claim_controls: required\n"claim_controls": required', b"claim_controls: 'required",
                  b"claim_controls: \xff", b"prove_format: 2\n  more", b"claim_controls: required\n  more",
                  b'"claim_controls" junk: required', b"trial_home: a\x00b"):
        path.write_bytes(data.replace(b"claim_controls: required", value))
        issues = run("check", "--prove", "04", plain=True, code=1)["data"]["issues"]
        assert issues[0]["line"] >= 3 and "CONTEXT.md" in str(issues[0])


def test_prove_configuration_home(project):
    repo, run = project
    path = repo / ".planning/phases/04-local/04-CONTEXT.md"
    path.write_text("---\nnotes: |\n  challenge: optional\n\"trial_home\": 'data/#04' # safe\n---\n")
    trial = register(run, plain=True)
    assert (repo / "data/#04" / trial).is_dir()
    run("trial", "--phase", "04", "--close", trial, "--result", "measured", "--disposition", "kept", plain=True)
    assert trial in str(run("facts", "--phase", "04", "--trials", plain=True))
    method(repo, trial, folder="data/#04")
    proof = path.parent / "04-EVIDENCE/prove.md"
    proof.write_text(proof.read_text().replace("prove_format: 2", "'prove_format': '2' # version"))
    run("check", "--prove", "04", plain=True)


@pytest.mark.parametrize("client", ["source", "codex", "claude"])
def test_prove_configuration_isolation(project, client, monkeypatch):
    repo, run = project
    if client != "source":
        from test_sync import mixed_example
        skills = mixed_example(repo, "phase", client)
        monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
    first, one = fault_fixture(project, "ok")
    proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
    row = proof.read_text().splitlines()[-1]
    second, two = fault_fixture(project, "ok")
    proof.write_text(proof.read_text() + row.replace("G1", "G2") + "\n")
    context = fault_context(repo, first, one)
    base = f"trial_home: trials/04\n'challenge_replays': 'propose'\nfault_plan_{second}: {two}\n"
    good = f"fault_plan_{first}: {one}\n"

    def observe(mode, extra, invalid=True):
        selector = f"challenge: {mode}\n" if mode else ""
        context.write_text("---\n" + base + selector + extra + "---\n")
        result = run("check", "--prove", "04", plain=True, code=int(invalid and mode == "required"))
        assert ("invalid evidence" in str(result)) == invalid
        notes = result["data"].get("notes", [])
        return {p["trial"]: p for p in (json.loads(n.removeprefix("replay proposal ")) for n in notes
                                       if n.startswith("replay proposal "))}

    expected = observe("", good, False)
    assert set(expected) == {first, second}
    for mode in ("required", "advisory", ""):
        for quote in ("", "'", '"'):
            broken = f'"fault_plan_{first}: {quote}{one}{quote}\n'
            for conflict in (broken + good, good + broken):
                assert observe(mode, conflict) == {second: expected[second]}
        assert observe(mode, good + f"inheritance_EXP_001-a: {one}\n") == {}
        assert observe(mode, good + f"inheritance_EXP-001-b: {one}\n") == expected
        assert observe(mode, good + "inheritance_expected: ok\n'challenge:note': ok\n", False) == expected


def test_prove_parser_contract(project, monkeypatch, capsys, tmp_path):
    import ast
    import symtable
    import runpy
    repo, _ = project
    monkeypatch.setenv("PATH", str(tmp_path / "plain-bin"))
    api = runpy.run_path(str(TOOL))
    calls = []
    original = api["_front_tokens"]

    def tokens(text, *, role):
        calls.append(role)
        return original(text, role=role)

    namespace = api["main"].__globals__
    monkeypatch.setitem(namespace, "_front_tokens", tokens)
    legacy = api["parse_frontmatter"]

    def guard(text):
        assert "trial_home:" not in text and "prove_format:" not in text
        return legacy(text)

    monkeypatch.setitem(namespace, "parse_frontmatter", guard)

    blocks = []
    def observe_blocks(text, settings, **kwargs):
        blocks.append(settings.role)
        return api["_prove_blocks"](text, settings, **kwargs)

    monkeypatch.setitem(namespace, "_prove_blocks", observe_blocks)

    def command(*args):
        calls.clear()
        blocks.clear()
        code = api["main"](["--root", str(repo), "--format", "json", *args])
        response = json.loads(capsys.readouterr().out)
        assert code == 0 or "--all" in args and response["error"]["code"] == "CHECK_FAILED", response
        assert sorted(calls) == (["context"] if args[0] == "trial" else ["context", "proof"])
        assert sorted(blocks) == {"trial": [], "facts": ["proof"], "check": ["context", "proof"]}[args[0]]
        return response["data"]

    trial = command("trial", "--phase", "04", "--new", "--question", "Demo?", "--asset", "copy",
                    "--rerun", "demo")["id"]
    command("trial", "--phase", "04", "--close", trial, "--disposition", "kept", "--result", "done")
    method(repo, trial)
    command("facts", "--phase", "04", "--trials")
    command("check", "--prove", "04")
    command("check", "--all", "--prove", "04")
    with monkeypatch.context() as patch:
        patch.setitem(namespace, "_front_tokens", lambda text, **kw: tokens(text, **kw) and tokens(text, **kw))
        with pytest.raises(AssertionError):
            command("check", "--prove", "04")

    engines = {"re", "regex", "fnmatch", "glob"}

    def check_import(node):
        if isinstance(node, ast.Import):
            assert all(item.name.split(".")[0] not in engines for item in node.names)
        if isinstance(node, ast.ImportFrom):
            assert (node.module or "").split(".")[0] not in engines

    def globals_used(scope):
        names = set(scope.get_globals())
        for child in scope.get_children():
            if child.get_type() == "function":
                names.update(globals_used(child))
        return names

    def audit(source):
        tree = ast.parse(source)
        functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
        scopes = {child.get_name(): child for child in symtable.symtable(source, str(TOOL), "exec").get_children()}
        # The standalone Prove section includes registration, facts, inheritance,
        # promotion and dispatch. Also follow every local syntax helper it calls.
        pending = [name for name, fn in functions.items()
                   if functions["_trial_id"].lineno <= fn.lineno <= functions["check_prove"].lineno]
        assert {"cmd_trial", "trial_facts", "check_challenge", "_challenge_inheritance",
                "_replay_proposal", "_replay_deletions", "_claim_bindings"} <= set(pending)
        external = {"rel", "issue", "git", "trial_checker", "_premise_notes", "premise_issues", "judge_phase_facts"}
        forbidden = {"re", "regex", "fnmatch", "glob", "parse_frontmatter", "split_frontmatter",
                     "markdown_tables", "eval", "exec", "__import__", "DEC_ROW", "DEC_ID", "PHASE_ID"}
        for node in tree.body:
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                for item in node.names:
                    if (getattr(node, "module", None) or item.name).split(".")[0] in forbidden:
                        forbidden.add(item.asname or item.name)
            if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value and any(
                    isinstance(x, ast.Name) and x.id in forbidden for x in ast.walk(node.value)):
                forbidden.update(t.id for t in ast.walk(node) if isinstance(t, ast.Name)
                                 and isinstance(t.ctx, ast.Store))
        visited = set()
        while pending:
            name = pending.pop()
            if name in visited:
                continue
            visited.add(name)
            fn = functions[name]
            dependencies = globals_used(scopes[name])
            # Default expressions are evaluated in the enclosing module.
            dependencies.update(t.id for t in ast.walk(fn.args) if isinstance(t, ast.Name))
            for node in ast.walk(fn):
                check_import(node)
                if isinstance(node, ast.Name):
                    assert node.id not in forbidden, (name, node.id)
                    if node.id in functions and node.id not in external and node.id in dependencies:
                        pending.append(node.id)
        assert {"_front_tokens", "_quoted_scalar", "_front_entry", "_pin_prefix"} <= visited

    source = TOOL.read_text()
    audit(source)
    for declaration, call in (("import re as engine", "engine.match('', value)"),
                              ("from re import fullmatch as compare", "compare('', value)"),
                              ("compiled = re.compile('')", "compiled.search(value)")):
        with pytest.raises(AssertionError):
            audit(source.replace("def _trial_id(value):", declaration + "\ndef _trial_id(value):\n    " + call))
    for declaration, call in (
        ("def helper(value): return re.search('', value)", "any(helper(x) for x in value)"),
        ("def helper(value): return re.search('', value)", "def nested(arg=helper(value)): return arg"),
        ("compiled: object = re.compile('')", "compiled.search(value)"),
        ("compiled, _unused = re.compile(''), 1", "compiled.search(value)"),
        ("", "import re._parser as engine"),
    ):
        with pytest.raises(AssertionError):
            audit(source.replace("def _trial_id(value):", declaration + "\ndef _trial_id(value):\n    " + call))
    adapter = ast.parse((LENDING / "experiment.py").read_text())
    for node in ast.walk(adapter):
        check_import(node)
    with pytest.raises(AssertionError):
        check_import(ast.parse("from re._parser import parse").body[0])
    for call in ("markdown_tables(text)", "re.match('', text)"):
        with pytest.raises(AssertionError):
            audit(source.replace("    doc = ProveBlocks(", "    " + call + "\n    doc = ProveBlocks("))
    for extra in ("re.match('', value)", "import re as engine\n    engine.match('', value)", "helper(value)"):
        changed = source.replace("def _trial_id(value):", "def _trial_id(value):\n    " + extra)
        with pytest.raises(AssertionError):
            audit(changed + "\ndef helper(value):\n    return re.match('', value)\n")

    def profile(frame, event, arg):
        if event == "call":
            assert frame.f_globals.get("__name__") != "re"

    previous = sys.getprofile()
    try:
        sys.setprofile(profile)
        assert api["_prior_phase"]("03", "04")
        assert api["is_trial_branch"]("trial/04/001", "04")
        assert api["_trial_decisions"]("| DEC-001 |") == {"DEC-001"}
        assert api["_replay_deletions"]({"events": [1]}, ["remove-event-0"]) == {"events": []}
        doc = api["_prove_settings"]("", role="proof")
        for width in (1, 2, 5000):
            example = "`" * width + "a|b" + "`" * width
            assert api["literal_cell"](example) == "a|b"
            api["_prove_blocks"]("### Method record\n| " + example + " |", doc)
        for value in ("'a''b'", '"a\\\\b"', '"a\\"b"', "Ω", "-" * 5000):
            document = "---\ntrial_home\t:\t" + value + "\n---\n"
            assert not api["_prove_settings"](document, role="context").errors
        line = '"challenge": "required"'
        for i in range(1, len(line)):
            result = api["_prove_settings"]("---\n" + line[:i] + "\n---\n", role="context")
            if i >= len('"challenge'):
                assert result.errors
        for value in (": required", "required:", "required required", "'required'junk"):
            assert api["_prove_settings"]("---\nchallenge: " + value + "\n---", role="context").errors
        doc = "---\nfault_plan_EXP-001-a: " + "a" * 64 + "\n---"
        api["_resolve_pins"](api["_prove_settings"](doc, role="context"), trials={"EXP-001-a"})
    finally:
        sys.setprofile(previous)


def test_prove_configuration_unsafe_home(project):
    repo, run = project
    path = repo / ".planning/phases/04-local/04-CONTEXT.md"
    (repo / "alias").symlink_to(repo.parent, target_is_directory=True)
    for value in (str(repo / "other"), "../other", "alias/other"):
        path.write_text(f'---\n"trial_home": "{value}"\n---\n')
        for args in (("facts", "--trials"), ("trial", "--new", "--question", "Demo?", "--asset", "copy",
                                           "--rerun", "demo")):
            assert run(*args, "--phase", "04", code=1, plain=True)["error"]["code"] == "TRIAL_HOME"
        assert not (repo / "other").exists() and not (repo.parent / "other").exists()


def test_prove_configuration_bad_pins(project):
    repo, run = project
    trial, pin = fault_fixture(project, "ok")
    context = fault_context(repo, trial, pin)
    for mode in ("required", "advisory"):
        for wrong in (pin.upper(), pin[:-1], pin + "b", pin + " junk", "g" + pin[1:], '"' + pin):
            context.write_text(f"---\ntrial_home: trials/04\nchallenge: {mode}\nchallenge_replays: propose\n"
                               f"fault_plan_{trial}: {wrong}\n---\n")
            result = run("check", "--prove", "04", plain=True, code=int(mode == "required"))
            assert "invalid evidence for fault plan" in str(result)
            assert " supported," not in str(result) and "replay proposal " not in str(result)
            assert wrong not in str(result)


@pytest.mark.parametrize("key", ['"claim_controls" required', '""claim_controls": required',
                                 "''claim_controls': required", "claim_controls required",
                                 '"claim_controls required', "'claim_controls\trequired", "'claim_controls'' required"])
def test_prove_damaged_selector(project, key):
    repo, run = project
    claim_fixture(project, "wrong allow")
    path = repo / ".planning/phases/04-local/04-CONTEXT.md"
    path.write_text(path.read_text().replace("claim_controls: required", key))
    result = run("check", "--prove", "04", plain=True, code=1)
    assert any(i["line"] == 3 and "claim_controls" in i["message"] for i in result["data"]["issues"])


@pytest.mark.parametrize("key", ['"fault_plan_{trial}" {pin}', '""fault_plan_{trial}": {pin}',
                                 '"fault_plan_{trial} {pin}'])
def test_prove_damaged_pin(project, key):
    repo, run = project
    trial, pin = fault_fixture(project, "ok")
    context = fault_context(repo, trial, pin, mode="advisory")
    extra = key.format(trial=trial, pin=pin)
    context.write_text(context.read_text().replace("trial_home:", extra + "\ntrial_home:"))
    result = run("check", "--prove", "04", plain=True)
    assert "invalid evidence" in str(result) and " supported," not in str(result)


@pytest.mark.parametrize("body,lines", [('challenge: ""\nchallenge: required\n---', [2, 3]),
                                         ("challenge: bogus\n---", [2]), ("claim_controls: required", [1])])
def test_prove_invalid_field_view(body, lines):
    import runpy
    doc = runpy.run_path(str(TOOL))["_prove_settings"]("---\n" + body, role="context")
    assert [e.line for e in doc.errors] == lines
    assert not doc.fields


@pytest.mark.parametrize("reverse", [False, True])
def test_prove_distinct_pin_errors(reverse):
    import runpy
    api = runpy.run_path(str(TOOL))
    lines = ["inheritance_EXP-001-a: bad", "fault_plan_EXP-001-a: " + "0" * 64]
    doc = api["_prove_settings"]("\n".join(["---", *lines[::-1 if reverse else 1], "---"]), role="context")
    pins = api["_resolve_pins"](doc, trials={"EXP-001-a"})
    assert not pins.faults and not pins.imports and pins.invalid == {"EXP-001-a"}
    assert len(pins.errors) == 1 and "inheritance" in pins.errors[0].message


def test_prove_challenge_direct(project):
    import runpy
    api = runpy.run_path(str(TOOL))
    path = project[0] / ".planning/phases/04-local/04-CONTEXT.md"
    path.write_text("---\ntrial_home: trials/04\nchallenge: bogus\n---\n")
    issues = api["check_challenge"](api["Planning"](project[0]), "04", [], facts={}, notes=[])
    assert issues[0]["line"] == 3 and issues[0]["rule"] == "prove"


def test_prove_space_in_metadata(project):
    repo, run = project
    claim_fixture(project, "plain")
    path = repo / ".planning/phases/04-local/04-CONTEXT.md"
    path.write_text(path.read_text().replace("trial_home:", "challenge note: keep local\ntrial_home:"))
    run("check", "--prove", "04", plain=True)


def test_prove_space_in_reserved_key():
    import runpy
    api = runpy.run_path(str(TOOL))
    trial = "EXP-001-a"
    line = f"fault_plan_{trial}"
    doc = api["_prove_settings"](f"---\n{line} note: draft\n{line}: " + "b" * 64 + "\n---", role="context")
    pins = api["_resolve_pins"](doc, trials={trial})
    assert pins.errors[0].trial is None and trial in pins.faults


@pytest.mark.parametrize("client", ["source", "codex", "claude"])
def test_visible_methods(project, client, monkeypatch):
    repo, run = project
    if client != "source":
        from test_sync import mixed_example
        skills = mixed_example(repo, "phase", client)
        monkeypatch.setattr(sys.modules[__name__], "TOOL", skills / "process-phase/scripts/phase_tool.py")
    corpus = ROOT / ".planning/milestones/structured-prove-parsing/notes/phase-2-corpus"
    cases = json.loads((corpus / "inputs.json").read_bytes())
    answers = json.loads((corpus / "answers.json").read_bytes())
    assert len(cases) == len(answers) == len({i["id"] for i in cases}) == 40
    phase = repo / ".planning/phases/04-local"
    context, proof = phase / "04-CONTEXT.md", phase / "04-EVIDENCE/prove.md"
    ids, pins, blocks = {}, {}, {}
    for label, kind in [("A", "ok"), ("B", "defect")]:
        ids[label], pins[label] = fault_fixture(project, kind)
        blocks[label] = proof.read_text().partition("### Method record")[2].strip()
    def snapshot():
        return {p: hashlib.sha256(p.read_bytes()).digest() for p in (repo / "trials").rglob("*") if p.is_file()}
    frozen = snapshot()
    heading = "### Method record (required)\n"
    for case in cases:
        name, order, shape, mode = (case[k] for k in ("id", "order", "shape", "mode"))
        expected = answers[name]
        if client != "source" and name not in ("fence-required-B", "table-advisory-AB", "single-required-A"):
            continue
        visible = order[-1]
        pin = f"fault_plan_{ids[visible]}: {pins[visible]}"
        selector = {"required": "challenge: required", "advisory": "challenge: advisory",
                    "claim": "claim_controls: required", "none": "", "replay": "challenge_replays: propose",
                    "pin": pin}[mode]
        if not expected["withhold"]:
            selector += "\n" + pin
        context.write_text(f"---\ntrial_home: trials/04\n{selector}\n---\n")
        first = heading + blocks[order[0]]
        prior = {"single": "", "table": first, "heading": first, "comment": "<!--\n" + first + "\n-->",
                 "indent": "\n".join("    " + row for row in first.splitlines()),
                 "fence": "````md\n```\n" + first + "\n````"}[shape]
        doc = "---\nprove_format: 2\n---\n" + prior + "\n\n" + ("" if shape == "table" else heading) + blocks[visible]
        proof.write_bytes(doc.replace("\n", "\r\n").encode())
        before = context.read_bytes(), proof.read_bytes()
        response = run("check", "--prove", "04", plain=True, code=expected["check"])
        result = str(response["data"])
        if expected["withhold"]:
            assert "ambiguous" in result and " supported," not in result and "replay proposal " not in result, name
        else:
            status = "supported" if visible == "A" else "product_defect"
            assert f"challenge {ids[visible]} {status}," in result, name
            for hidden in set(order) - {visible}:
                assert f"challenge {ids[hidden]} " not in result, name
        facts = run("facts", "--phase", "04", "--trials", plain=True, code=expected["facts"])
        if expected["facts"]:
            assert "ambiguous" in str(facts["error"]) and "method_trial" not in str(facts)
        else:
            rows = facts["data"]["facts"]["method_trial"]
            assert [row["trial"] for row in rows] == [ids[k] for k in expected["methods"]], name
        assert before == (context.read_bytes(), proof.read_bytes())
    assert frozen == snapshot()


def test_prove_literal_rows(project):
    repo, run = project
    trial = register(run, plain=True)
    method(repo, trial)
    proof = repo / ".planning/phases/04-local/04-EVIDENCE/prove.md"
    original = proof.read_text()
    for cell in ("Ω\\|π", "`a|b`", "``a`|<!--|b``", "x <!-- | --> y"):
        proof.write_text(original.replace("none", cell, 1))
        run("check", "--prove", "04", plain=True)
        assert trial in str(run("facts", "--phase", "04", "--trials", plain=True))
    for bad in (original + original[original.index("|"):], original.replace("--- |", "--x |", 1), original.replace("none", "a|b", 1),
                original + "\n~~~md\n", original + "\n<!--\n", original.replace("none", "`broken", 1)):
        proof.write_text(bad)
        result = run("check", "--prove", "04", plain=True, code=1)
        assert result["data"]["issues"][0]["line"] > 0
        run("facts", "--phase", "04", "--trials", plain=True, code=1)


@pytest.mark.parametrize("case", ["comment", "escape", "goals", "context", "draft", "tabs", "fence", "after"])
def test_prove_document_edges(project, case):
    repo, run = project
    trial, pin = fault_fixture(project, "ok")
    phase = repo / ".planning/phases/04-local"
    context, proof = phase / "04-CONTEXT.md", phase / "04-EVIDENCE/prove.md"
    settings = f"---\ntrial_home: trials/04\nchallenge: required\nfault_plan_{trial}: {pin}\n---\n"
    context.write_text(settings)
    original = proof.read_text()
    if case in ("draft", "context"):
        context.write_text("---\ntrial_home: trials/04\n" + ("challenge: bad\n" if case == "context" else "") + "---\n")
        if case == "draft":
            proof.write_text("# Draft\n")
        result = run("facts", "--phase", "04", "--trials", plain=True, code=int(case == "context"))
        assert "method_trial" not in str(result)
        return
    if case == "after":
        other, _ = fault_fixture(project, "defect")
        hidden = proof.read_text().partition("### Method record")[2]
        context.write_text(settings)
        proof.write_text(original + "\n~~~\n### Method record" + hidden + "\n~~~\n")
        assert other not in str(run("check", "--prove", "04", plain=True)["data"])
        facts = run("facts", "--phase", "04", "--trials", plain=True)["data"]["facts"]
        assert [row["trial"] for row in facts["method_trial"]] == [trial]
        return
    if case == "goals":
        context.write_text(settings + "## Goals and targets\n| Goal | Verdict |\n|--|bad|\n| G1 | Go |\n")
    elif case == "tabs":
        context.write_text(settings + "## Goals and targets\t(test)\n| Goal | Verdict |\n|--|--|\n| G9 | Go |\n")
    elif case == "escape":
        proof.write_text(original.replace("none", "\\``a|b`", 1))
    else:
        proof.write_text(original + ("\n<!-- note --> `\n" if case == "comment" else "\n~~~\n~~~\u00a0\n"))
    bad = case in ("goals", "tabs", "fence")
    data = run("check", "--prove", "04", plain=True, code=int(bad))["data"]
    if case in ("goals", "fence"):
        assert " supported," not in str(data) and "replay proposal " not in str(data)
    elif case == "tabs":
        assert "missing method record for G9" in str(data)
    else:
        assert " supported," in str(data)


def test_prove_nested_goal_sibling(project):
    repo, run = project
    claim_fixture(project, "plain")
    context = repo / ".planning/phases/04-local/04-CONTEXT.md"
    context.write_text(context.read_text() + "\n### Goals and targets (detail)\n### More\n"
                       "| Goal id | Verdict |\n|---|---|\n| G2 | Go |\n")
    assert "missing method record for G2" in str(run("check", "--prove", "04", plain=True, code=1))


@pytest.mark.parametrize("prefix", ["###<!--x-->", "##<!--x-->#"])
def test_prove_heading_marker(project, prefix):
    repo, run = project
    trial, pin = fault_fixture(project, "ok")
    phase = repo / ".planning/phases/04-local"
    proof = phase / "04-EVIDENCE/prove.md"
    (phase / "04-CONTEXT.md").write_text(
        f"---\ntrial_home: trials/04\nchallenge: required\nfault_plan_{trial}: {pin}\n---\n")
    proof.write_text(proof.read_text() + "\n" + prefix + " Method record\n")
    assert " supported," in str(run("check", "--prove", "04", plain=True))
    assert trial in str(run("facts", "--phase", "04", "--trials", plain=True)["data"]["facts"]["method_trial"])


def test_prove_parser_contract_scalars():
    import runpy
    api = runpy.run_path(str(TOOL))
    assert api["_trial_id"]("EXP-001-a")
    for name in ("EXP-٠٠١-a", "EXP-001--a"):
        assert not api["_trial_id"](name)
    assert api["is_trial_branch"]("trial/04/007", "04")
    for branch in ("trial/04/７７７", "trial/04/007/", "trial/4/007"):
        assert not api["is_trial_branch"](branch, "04")
    assert api["_trial_decisions"]("| DEC-1000 |\n| DEC-0001 |\n| DEC-9999 |\n| DEC-9999 |") == {"DEC-1000"}
    assert api["_trial_decisions"]("| DEC-007 |\n| DEC-07 |\n|DEC-００７|\n|DEC-008") == {"DEC-007"}
    for size in (40, 41, 63, 64, 65):
        assert api["_pin_digest"]("a" * size) == (size == 64)
        assert api["_prove_hex"]("f" * size, (40, 64)) == (size in (40, 64))
    for value in (None, 123, "F" * 64, "０" * 64):
        assert not api["_pin_digest"](value)
    for phase in ("03", "03.1"):
        assert api["_prior_phase"](phase, "04")
    for phase in ("3", "03.01", "03.", "04", "03.1.2.3.4", None):
        assert not api["_prior_phase"](phase, "04")
    events = {"events": ["a", "b"]}
    for i in (0, 1):
        assert api["_replay_deletions"](events, [f"remove-event-{i}"])["events"] == [events["events"][1-i]]
    for step in [None, 1] + ["remove-event-" + s for s in ("2", "00", "-1", "１", "", "9" * 5000)]:
        with pytest.raises(ValueError):
            api["_replay_deletions"](events, [step])
    oracle = runpy.run_path(str(LENDING / "experiment.py"))["oracle"]
    for desk in ("0", "12", "00", "+1", "１"):
        data = dict(desk=desk, local=1, checkout=1, events=[])
        if desk in ("0", "12"):
            oracle(data)
        else:
            with pytest.raises(ValueError):
                oracle(data)


def test_prove_parser_contract_decision_lines():
    import runpy
    api = runpy.run_path(str(TOOL))
    for sep in ("\u2028", "\u2029", "\v", "\f", "\x85"):
        assert api["_trial_decisions"]("prose" + sep + "| DEC-123 |") == set()
    assert api["_trial_decisions"]("prose\r\n| DEC-123 |") == {"DEC-123"}


def test_gnd_first_reader_flat_identifier(project):
    repo, run = project
    path = repo / "registry.py"
    path.write_text("from re import fullmatch as token\n"
                    "def rows(block): return block.splitlines()\n"
                    "def register(block, key):\n"
                    "    assert token(r'EXP-[0-9]{3}', key)\n"
                    "    return rows(block)\n")
    args = ("reader-audit", "--reader", "rows", "--consumer", "register", "--source", path.name)
    assert run(*args, plain=True)["ok"]
    path.write_text(path.read_text().replace("}', key)", "}', block)"))
    refusal = run(*args, plain=True, code=1)
    assert refusal["data"]["line"] == 4 and "second parse" in refusal["error"]["message"]


def test_prove_parser_contract_missing_events():
    import runpy
    with pytest.raises(ValueError):
        runpy.run_path(str(TOOL))["_replay_deletions"]({}, ["remove-event-"])


@pytest.mark.parametrize("args", [("facts", "--phase", "０４", "--trials"), ("check", "--prove", "０４")])
def test_prove_parser_contract_phase(project, args):
    repo, run = project
    method(repo, register(run, plain=True))
    assert "BAD_PHASE" in str(run(*args, plain=True, code=2))
