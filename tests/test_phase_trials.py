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
    run("check", "--prove", "04", plain=True)
    (folder / "inputs.json").unlink()
    refused = run("check", "--prove", "04", plain=True, code=1)
    assert "invalid claim files" in json.dumps(refused)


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
