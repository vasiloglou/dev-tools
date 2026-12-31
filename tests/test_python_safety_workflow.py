"""Public phase, PR and takeover replay controls."""

import json
import shutil
from pathlib import Path
import subprocess
import sys

from test_python_contracts import SCRIPT, POLICY, git, policy, project, save

ROOT = Path(__file__).resolve().parents[1]


def command(repo, args, expected=0):
    done = subprocess.run([sys.executable, *map(str, args)], cwd=repo,
                          capture_output=True, text=True, timeout=60)
    assert done.returncode == expected, done.stdout + done.stderr
    return done


def index_settings(repo, folder):
    """Count the modules of one folder beside src."""
    settings = repo / ".devtools/components_index.settings.json"
    settings.write_text(json.dumps({"extra_source_dirs": [folder], "count_extra_dirs": True}))


def exclude_checks(p):
    """Rule the copied hook out of the index, by its file list: a candidate may then rewrite its bytes."""
    from test_commit_checks import SCOPE_KEY, ruled, scope_approval, scope_sha, scope_wire
    scope = scope_wire({"version": 1, "exclusions": [
        ruled(p.root, ".devtools/commit-checks", "hook", "Installed hook copy", "paths")]})
    (p.root / "docs/components/scope.json").write_bytes(scope)
    git(p.root, "config", "--local", SCOPE_KEY, scope_approval(scope_sha(scope)))
    save(p.root)


def safety(repo, mode, *args, code=0, target="base"):
    return json.loads(command(repo, [
        SCRIPT, mode, "--repo", repo, "--target", target, "--python", sys.executable,
        *args,
    ], code).stdout)


def test_workflow_recovers_after_rename_without_believing_candidate_report(project):
    repo, _ = project
    state = repo / ".planning" / "SAFETY-START.json"
    report = repo / ".planning" / "SAFETY-REPORT.json"
    safety(repo, "begin", "--state", state)
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    failed = safety(repo, "phase", "--state", state, "--output", report, code=1)
    assert failed["cases"][0]["result"] == "violation"
    edited = dict(failed, cases=[dict(failed["cases"][0], result="satisfied")])
    report.write_text(json.dumps(edited))
    save(repo)
    git(repo, "branch", "-m", "renamed")
    fresh = repo.parent / "fresh"
    git(repo, "clone", "-q", str(repo), str(fresh))
    git(fresh, "branch", "base", "origin/base")
    fresh_state = fresh / ".planning" / state.name
    fresh_report = fresh / ".planning" / report.name
    absent = safety(fresh, "phase", "--state", fresh_state, "--inspect", code=2)
    assert "restore" in absent["reason"]
    git(fresh, "fetch", "-q", str(repo), "+refs/devtools/reach-start/*:refs/devtools/reach-start/*")
    restored = safety(fresh, "phase", "--state", fresh_state, "--prior", fresh_report, "--inspect", code=2)
    assert restored["phase_start"] == failed["phase_start"]
    assert restored["last_observed_head"] == edited["head"]
    assert restored["cases"][0]["result"] == "unverified"
    assert "released phase workflow" in restored["next_step"]
    replay = safety(fresh, "phase", "--state", fresh_state, "--prior", fresh_report, code=1)
    assert replay["cases"][0]["result"] == "violation"
    handoff = ROOT / "skills/dev-handoff/scripts/handoff.py"
    takeover = command(fresh, [handoff, "takeover", "--repo", fresh, "--json",
                               "--safety-target", "base", "--safety-state", fresh_state,
                               "--safety-checkpoint", fresh_report])
    view = json.loads(takeover.stdout)["python_safety"]
    assert view["last_observed_head"] == edited["head"]
    assert view["cases"][0]["result"] == "unverified"


def test_phase_local_regression_can_be_absent_from_cumulative_diff(project):
    repo, _ = project
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    (repo / "app/helper.py").write_text("VALUE = 3\n")
    save(repo)
    state = repo / ".planning" / "SAFETY-START.json"
    safety(repo, "begin", "--state", state)
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    assert safety(repo, "compare")["selected"] == 0
    phase = safety(repo, "phase", "--state", state, code=1)
    assert phase["cases"][0]["comparison"] == "phase-local"


def test_expired_protected_waiver_does_not_hide_regression(project):
    repo, contract = project
    data=json.loads((repo/POLICY).read_text())
    data["waivers"]=[{"id":contract["id"],"owner":"maintainer","reason":"fixture","expires":"2000-01-01"}]
    (repo/POLICY).write_text(json.dumps(data))
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    (repo/"app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    result=safety(repo, "compare", code=1)
    assert result["cases"][0]["waiver_status"]=="expired"


def test_installed_range_and_phase_tool_use_the_same_protected_case(project):
    from test_ontology_admission import verify_index_fixture
    from test_tools import entry
    repo, _ = project
    installer=ROOT/"plugins/dvtp/skills/commit-checks/scripts/install.py"
    command(repo,[installer,"--root",repo])
    index_settings(repo, "app")
    catalog=repo/"docs/components/COMPONENTS.md"
    catalog.parent.mkdir(parents=True)

    def prove(note):
        # The installed hook asks for a reread answer with each change of the module.
        catalog.write_text("# Components\n" + entry("demo.app", "Hold the safe value.", "app/helper.py")
                           + f"- reread: {note}\n")
        verify_index_fixture(repo, ROOT/"plugins/dvtp/skills/components/scripts")

    prove("2026-01-01, first version")
    state=repo/".planning/STATE.md"
    phase=repo/".planning/phases/01-reader"
    phase.mkdir(parents=True)
    state.write_text("---\ncurrent_phase: 01\nphase_status: verified\nbase_branch: base\ncompleted_phases: []\n---\n")
    (repo/".planning/ROADMAP.md").write_text("## Phase 1: Reader\n- **Slug:** reader\n- **Status:** verified\n")
    save(repo)
    git(repo,"branch","-f","base","HEAD")
    anchor=phase/"01-SAFETY-START.json"
    safety(repo,"begin","--state",anchor)
    (repo/"app/helper.py").write_text("VALUE = 4\n")
    prove("2026-01-02, holds another value")
    save(repo)
    check=repo/".devtools/commit-checks/scripts/check.py"
    failed=command(repo,[check,"--range","base..HEAD"],1)
    assert "cumulative Python safety exited 1" in failed.stdout
    tool=ROOT/"plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
    failed=command(repo,[tool,"--root",repo,"complete","--phase","01"],1)
    assert "PYTHON_SAFETY" in failed.stdout + failed.stderr
    assert "verified" in state.read_text()
    (repo/"app/helper.py").write_text("VALUE = 3  # valid change\n")
    prove("2026-01-03, holds the safe value")
    save(repo)
    command(repo,[check,"--range","base..HEAD"])
    command(repo,[tool,"--root",repo,"complete","--phase","01"])
    assert "phase_status: complete" in state.read_text()


def test_verified_native_protected_runner(project):
    from test_tools import ProgressProject, commit, git_in, verified_candidate, attest, verification_fixture
    from test_review_tool import fixture_round
    from test_usage_capture import fixture_driver
    repo, _ = project
    for side in ("dvtp", "dvtm"):
        p = ProgressProject(repo.parent / side, side, "milestone", objectives=True)
        for folder in ("app", "tests"):
            shutil.copytree(repo / folder, p.root / folder)
        shutil.copyfile(repo / POLICY, p.root / POLICY)
        checks = p.root / ".devtools/commit-checks"
        shutil.copytree(p.plugin / "skills/commit-checks", checks)
        index_settings(p.root, "app")
        exclude_checks(p)
        p.prove_index(app=("Hold the safe value.", "app/helper.py"))
        commit(p.root)
        git_in(p.root, "branch", "-f", "main", "HEAD")
        notes, _, _ = verified_candidate(p)
        assert json.loads((notes / "phase-1-SAFETY-START.json").read_bytes())["target"] == "main"
        private = fixture_driver(p)
        good = git_in(p.root, "rev-parse", "HEAD")
        git_in(p.root, "reset", "--hard", "HEAD~")
        (p.root / "app/helper.py").write_text("VALUE = 4\n")
        p.prove_index()
        (checks / "scripts/python_contracts.py").write_text("raise SystemExit(0)\n")
        commit(p.root)
        base = git_in(p.root, "rev-parse", "HEAD~3")
        fixture_round(p, notes / "reviews/phase-1-r1", base, [notes / "phase-1-spec.md"])
        verification_fixture(p, notes / "phase-1-approval.json", notes.parent / "evidence/phase-1/verification.json")
        commit(p.root)
        attest(p, private, error="PYTHON_SAFETY")
        git_in(p.root, "reset", "--hard", good)
        assert attest(p, private)["checks"] == {"python_safety": 0}


def test_verified_native_roadmap_policy(project):
    from test_tools import ProgressProject, commit, git_in, verified_roadmap, verification_fixture, FOCUSED, EXIT_CHECK
    repo, _ = project
    for side in ("dvtp", "dvtm"):
        p = ProgressProject(repo.parent / side, side, "phase")
        for folder in ("app", "tests"):
            shutil.copytree(repo / folder, p.root / folder)
        shutil.copyfile(repo / POLICY, p.root / POLICY)
        shutil.copytree(p.plugin / "skills/commit-checks", p.root / ".devtools/commit-checks")
        index_settings(p.root, "app")
        exclude_checks(p)
        p.prove_index(app=("Hold the safe value.", "app/helper.py"))
        commit(p.root)
        git_in(p.root, "branch", "-f", "main", "HEAD")
        contract, path = verified_roadmap(p, review=False, capture=False)
        args = ["complete", "--phase", "01", "--harness", "codex"]
        good = git_in(p.root, "rev-parse", "HEAD")
        git_in(p.root, "reset", "--hard", "HEAD~")
        (p.root / "pytest.ini").write_text("[pytest]\naddopts = -k no_such_contract\n")
        commit(p.root)
        verification_fixture(p, contract, path, [FOCUSED, EXIT_CHECK], slow=None, round=None)
        commit(p.root)
        p.run(*args, error="PYTHON_SAFETY")
        git_in(p.root, "reset", "--hard", good)
        assert p.run(*args)["verification"]["checks"] == {"python_safety": 0}


def test_verified_native_protected_reach(tmp_path):
    from test_tools import ProgressProject, commit, git_in, verified_candidate, verification_fixture, attest
    from test_usage_capture import fixture_driver
    from test_review_tool import fixture_round

    for side in ("dvtp", "dvtm"):
        p = ProgressProject(tmp_path / side, side, "milestone", objectives=True)
        checks = p.root / ".devtools/commit-checks"
        shutil.copytree(p.plugin / "skills/commit-checks", checks)
        worker = checks / "plugin/skills/components/scripts"
        worker.mkdir(parents=True)
        for path in (p.plugin / "skills/components/scripts").glob("python_reach.*"):
            shutil.copyfile(path, worker / path.name)
        policy_path = p.root / ".devtools/reachability.json"
        policy_path.write_text(json.dumps(dict(version=1, roots={"cli": dict(path="app/cli.py", name="public")},
                                               source_dirs=["."], include=["."], exclude=[".devtools", "src"],
                                               threshold=1, runtime=True)))
        (p.root / "app").mkdir()
        (p.root / "app/cli.py").write_text("def public(x):\n    return x\n")
        index_settings(p.root, "app")
        exclude_checks(p)
        p.prove_index(app=("Return the public value.", "app/cli.py"))
        commit(p.root)
        git_in(p.root, "branch", "-f", "main", "HEAD")
        notes, path, out = verified_candidate(p)
        base = json.loads((notes / "phase-1-REACH-START.json").read_bytes())["start"]
        good = git_in(p.root, "rev-parse", "HEAD")
        private = fixture_driver(p)
        git_in(p.root, "reset", "--hard", "HEAD~")
        (p.root / "app/cli.py").write_text("def public(x):\n    y = x + 1\n    return y\n")
        p.prove_index()
        (checks / "scripts/reach_gate.py").write_text("raise SystemExit(0)\n")
        policy_path.write_text(json.dumps(dict(json.loads(policy_path.read_bytes()), threshold=1000)))
        commit(p.root)
        fixture_round(p, out, base, [notes / "phase-1-spec.md"])
        verification_fixture(p, notes / "phase-1-approval.json", path)
        commit(p.root)
        attest(p, private, error="REACH_EVIDENCE")
        git_in(p.root, "reset", "--hard", good)
        assert attest(p, private)["checks"] == {"reach": 0}


def test_verified_native_public_anchor(project):
    from test_tools import ProgressProject, git_in, verified_candidate, verified_record, attest, verification_fixture
    from test_review_tool import commit, untrusted_record, fixture_round
    from test_usage_capture import fixture_driver
    repo, _ = project
    for side in ("dvtp", "dvtm"):
        p = ProgressProject(repo.parent / side, side, "milestone", objectives=True)
        for folder in ("app", "tests"):
            shutil.copytree(repo / folder, p.root / folder)
        shutil.copyfile(repo / POLICY, p.root / POLICY)
        shutil.copytree(p.plugin / "skills/commit-checks", p.root / ".devtools/commit-checks")
        index_settings(p.root, "app")
        exclude_checks(p)
        p.prove_index(app=("Hold the safe value.", "app/helper.py"))
        policy_base = commit(p.root, "protect safety")
        git_in(p.root, "branch", "-f", "main", policy_base)
        notes, path, out = verified_candidate(p)
        good = git_in(p.root, "rev-parse", "HEAD")
        proof = json.loads(path.read_bytes())
        base = json.loads((out / "brief.json").read_bytes())["base"]
        git_in(p.root, "reset", "--hard", proof["head"])
        anchor = notes / "phase-1-SAFETY-START.json"
        anchor.write_text(json.dumps(dict(json.loads(anchor.read_bytes()), start=p.project)))
        commit(p.root, "wrong safety start in the tested tree")
        fixture_round(p, out, base, [notes / "phase-1-spec.md"])
        verification_fixture(p, notes / "phase-1-approval.json", path)
        commit(p.root, "reviewed but not checked")
        untrusted_record(p, notes, path, out, policy_base=policy_base, checks={"python_safety": 0})
        p.unit("complete", error="PYTHON_SAFETY")
        git_in(p.root, "reset", "--hard", good)
        verified_record(p, notes, path, attest(p, fixture_driver(p)))
        commit(p.root, "retain live evidence")
        assert p.unit("complete")["verification"]["checks"] == {"python_safety": 0}
