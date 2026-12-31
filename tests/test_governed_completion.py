"""Phase 4 live entry and handwritten completion, in disposable Git projects."""

from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import runpy
import shutil
import os
import textwrap
from types import SimpleNamespace
import subprocess
import sys
from unittest.mock import patch
from uuid import uuid4

import pytest

from test_commit_checks import CHECK, INSTALL, ROOT, put
from test_feature_choices import ack, choices, copies, deliver, hook_row, w
from test_consumer_audit import archived_plugin, git, isolated
from test_tools import ProgressProject, VERIFICATION, git_in
from test_ontology_admission import verify_entry_fixture
from test_usage_capture import CAPTURE
import test_usage_capture as capture_fixture
import test_tools as native


POLICY = ".devtools/governed-completion.json"


def test_fresh3_missed_stop_and_submit(tmp_path):
    home = tmp_path.resolve()
    repo = home / "work"
    repo.mkdir()
    git(repo, "init", "-q", "--template=", "-b", "main")
    journal = home / "private/journal.json"
    session, a, b = (str(uuid4()) for _ in range(3))
    scope = ("--repo", repo, "--milestone", "reader", "--phase", "phase-1")
    gate = ("check", *scope, "--harness", "codex", "--session", session)

    def capture(*args, event=None, current=None):
        env = isolated(home)
        if current is not None:
            # The launcher knows the prompt independently of the observer.
            env["DVT_CURRENT_TURN"] = current
        return subprocess.run(
            [sys.executable, "-B", CAPTURE, *args, "--journal", journal], cwd=repo,
            env=env, input=json.dumps(event) if event else "", text=True, capture_output=True)

    assert capture("arm", *scope, "--role", "implementation").returncode == 0
    submit = dict(hook_event_name="UserPromptSubmit", cwd=str(repo), session_id=session, turn_id=a)
    assert capture(*gate, current=a).returncode == 1
    assert capture("hook", "--harness", "codex", event=submit).returncode == 0
    first = capture(*gate, current=a)
    repeat = capture(*gate, current=a)
    assert first.returncode == repeat.returncode == 0
    run, = json.loads(journal.read_bytes())["runs"]
    assert run["status"] == "open"
    run_id = run["id"]
    assert run_id and first.stdout.strip() == repeat.stdout.strip() == run_id

    assert capture(*gate).returncode == 1
    assert capture(*gate[:-1], "other", current=a).returncode == 1
    assert capture(*gate, "--completed", run_id).returncode == 1
    # Neither Stop A nor UserPromptSubmit B reached the observer.
    later = capture(*gate, current=b)
    if later.returncode != 1:
        pytest.fail(f"FRESH3 expected exit 1, got {later.returncode}, "
                    f"returned A's run={later.stdout.strip() == run_id}", pytrace=False)
    assert not later.stdout.strip()
    assert "turn" in later.stderr.lower()
    assert all(value not in later.stderr for value in (a, b, session, run_id))
    retained, = json.loads(journal.read_bytes())["runs"]
    assert retained["id"] == run_id and retained["measurement"] != "observed"
    assert not retained["observations"]
    assert capture("arm", *scope).returncode == 0
    assert capture(*gate, current=b).returncode == 1
    c = str(uuid4())
    assert capture("hook", "--harness", "codex", event=dict(submit, turn_id=c)).returncode == 0
    fresh = capture(*gate, current=c)
    assert fresh.returncode == 0 and fresh.stdout.strip() != run_id
    for missed in (a, None):
        stop = dict(submit, hook_event_name="Stop", turn_id=missed)
        assert capture("hook", "--harness", "codex", event=stop).returncode == 0
        assert capture(*gate, current=c).stdout == fresh.stdout
    assert capture(*gate, "--completed", run_id).returncode == 1
    assert [r["status"] for r in json.loads(capture(*gate, "--runs").stdout)] == ["superseded", "open"]


class HookedProject(ProgressProject):
    def decide(self, notes, receipt):
        # This project has the managed hook and no owner exception.
        receipt["hook_exception"] = None
        super().decide(notes, receipt)


def native_project(home, workflow="milestone", *, exception=False):
    project_type = ProgressProject if exception else HookedProject
    project = project_type(home, "dvtm", workflow, objectives=True)
    # The isolated hook and phase environments cannot discover GND on the caller's PATH.
    if native.REAL_GND:
        put(project.root, ".devtools/rules_check.settings.json", {"gnd_command": native.REAL_GND})
    return project


@pytest.fixture(scope="module", params=[False, True], ids=["legacy", "governed"])
def handwritten(tmp_path_factory, request):
    """One record, judged by the staged hook, independent range reader and native verifier."""
    home = tmp_path_factory.mktemp("handwritten").resolve()
    env = dict(isolated(home), TMPDIR=str(home))
    governed = request.param
    # ProgressProject's Git helpers inherit the process environment.
    with patch.dict(os.environ, env, clear=True):
        project = native_project(home)
        repo = project.root
        subprocess.run([sys.executable, "-B", project.plugin / "skills/commit-checks/scripts/install.py", "--root", repo], cwd=repo,
                       check=True, capture_output=True)
        verify_entry_fixture(repo, project.plugin / "skills/components/scripts", workflow="milestone")
        notes = project.prepare(verification=VERIFICATION)
        started = project.move("start")
        assert started["readiness_exit"] == 0 and started["hook_exception"] is None
        if governed:
            # Trial adoption on its own commit. The next completion is governed.
            put(repo, POLICY, {"version": 1})
            git_in(repo, "add", POLICY)
            git_in(repo, "commit", "-qm", "Adopt governed completion")

        # Write a numbered claim with real gate output and citations, skipping attest.
        record = project.finish(notes)
        evidence = notes.parent / "evidence/phase-1"
        assert not (evidence / "attestation.json").exists()
        git_in(repo, "add", str(evidence / "git.txt"))
        git_in(repo, "commit", "-qm", "Retain the focused Git observation")
        base = git_in(repo, "rev-parse", "HEAD")
        name = record.relative_to(repo).as_posix()
        assert bool(git_in(repo, "ls-tree", "--name-only", base, "--", POLICY)) == governed
        git_in(repo, "add", name)
        assert git_in(repo, "diff", "--cached", "--name-only") == name
        staged = subprocess.run(["git", "hook", "run", "pre-commit"], cwd=repo,
                                capture_output=True, text=True)
        assert "checking staged tree" in staged.stdout + staged.stderr
        git_in(repo, "commit", "--no-verify", "-qm", "Claim completion without an attestation")
        tip = git_in(repo, "rev-parse", "HEAD")
        assert git_in(repo, "diff", "--name-only", base, tip) == name
        replay = subprocess.run([sys.executable, "-B", CHECK, "--root", repo, "--range", f"{base}..{tip}"],
                                cwd=repo, capture_output=True, text=True)
        assert f"checking {tip}" in replay.stdout
    return project, governed, name, {"staged": staged, "range": replay}


@pytest.mark.parametrize("view", ["staged", "range"])
def test_handwritten_git_views(handwritten, view):
    _, governed, name, results = handwritten
    result = results[view]
    expected = 1 if governed else 0
    if result.returncode != expected:
        pytest.fail(f"{view} checked {name} without an attestation, "
                    f"expected exit {expected}, got {result.returncode}", pytrace=False)
    if governed:
        output = result.stdout + result.stderr
        assert name in output and "attestation" in output.lower()


def test_handwritten_native_refusal(handwritten):
    project, *_ = handwritten
    project.unit("complete", error="BAD_VERIFICATION", message="attestation")


def cli(root, tool, *argv, data=None, turn=None):
    env = dict(isolated(root.parent), TMPDIR=str(root.parent))
    if turn is not None:
        env["DVT_CURRENT_TURN"] = turn
    return subprocess.run([sys.executable, "-B", tool, *argv], cwd=root, env=env,
                          input=json.dumps(data) if data else "", text=True, capture_output=True)


def ok(result):
    assert result.returncode == 0, result.stderr
    return result.stdout.strip()


def refused(result, reason):
    assert result.returncode == 1 and reason in result.stderr, (result.returncode, result.stderr)


def test_fresh3_session_only_mutation(tmp_path):
    copy = tmp_path / "old"
    shutil.copytree(CAPTURE.parent, copy)
    old = copy / CAPTURE.name
    source = old.read_text()
    predicate = 'current is None or active[0].get("turn") != current'
    assert source.count(predicate) == 1
    old.write_text(source.replace(predicate, "False"))
    # Exercise only the lost boundary. The old predicate also misses FRESH5.
    repo = tmp_path.resolve() / "work"
    repo.mkdir()
    git(repo, "init", "-q", "--template=")
    args = ["--milestone", "reader", "--phase", "phase-1"]
    gate = [*args, "--harness", "codex", "--session", "same"]
    ok(cli(repo, old, "arm", *args))
    ok(cli(repo, old, "hook", "--harness", "codex", data=dict(
        hook_event_name="UserPromptSubmit", cwd=str(repo), session_id="same", turn_id="a")))
    assert ok(cli(repo, old, "check", *gate, turn="a")) == ok(cli(repo, old, "check", *gate, turn="b"))


def submit(root, tool, milestone="reader", phase="phase-1", turn="turn-a"):
    journal = root.parent / "private/driver.json"
    binding = dict(session="thread-a", journal=str(journal))
    args = ["--journal", journal, "--milestone", milestone, "--phase", phase]
    ok(cli(root, tool, "arm", *args))
    event = dict(cwd=str(root), session_id=binding["session"], turn_id=turn, hook_event_name="UserPromptSubmit")
    hook = ["hook", "--journal", journal, "--harness", "codex", "--trace-root", root.parent]
    ok(cli(root, tool, *hook, data=event))
    gate = ["check", *args, "--session", binding["session"], "--harness", "codex"]
    return binding, event, hook, gate


def stop(root, tool, binding, event, hook, gate):
    run = ok(cli(root, tool, *gate, turn=event["turn_id"]))
    trace = capture_fixture.CaptureTest.codex_trace(
        SimpleNamespace(repo=root, traces=root.parent), event["turn_id"], "observation", 40)
    ok(cli(root, tool, *hook, data=dict(event, hook_event_name="Stop", transcript_path=str(trace))))
    report = json.loads(ok(cli(root, tool, *gate, "--completed", run)))
    assert report["observations"] == 1 and report["status"] == "completed"
    for change in (gate[gate.index("--phase") + 1], binding["session"]):
        wrong = ["different" if x == change else x for x in gate]
        assert cli(root, tool, *wrong, "--completed", run).returncode == 1
    return dict(binding, completed=run)


def save(root, message="fixture", credit=True):
    git(root, "add", ".")
    git(root, "commit", "-qm", message + ("\n\nCoded-By: human" if credit else ""))
    return git(root, "rev-parse", "HEAD")


def governance(root, package, workflow="milestone", client="codex", omit=()):
    put(root, ".devtools/feature-choices.json",
        dict(version=1, choices=choices(workflow, client, omit, graph="decline", ownership="decline",
                                       project_rules="decline", reachability="decline", comparison="decline",
                                       capture="enable" if workflow == "milestone" else "decline"),
             acknowledgements=[ack(package, workflow, client)]))
    put(root, POLICY, {"version": 1})


def procedural(home, phase=False):
    root = home / "work"
    root.mkdir()
    git(root, "init", "-q", "--template=", "-b", "main")
    workflow, client = ("phase", "claude") if phase else ("milestone", "codex")
    package = ROOT / "plugins" / ("dvtp" if phase else "dvtm")
    scripts = package / "skills/commit-checks/scripts"
    put(root, ".devtools/workflow-routing.json",
        dict(version=1, workflow=workflow, delivery={client: "plugin", ("codex" if phase else "claude"): "disabled"},
             providers={client: package.name}))
    ok(cli(root, scripts / "install.py", "--root", root))
    put(root, ".devtools/components_index.settings.json",
        dict(package_dir="src", import_prefix="reader", docs_dir="guide/catalog"))
    put(root, "src/reader.py", '"""Reader."""\n')
    put(root, "guide/catalog/COMPONENTS.md", "# Components\n\n### reader.input\n- does: Read input\n"
        "- verbs: read input\n- status: canonical\n- modules: src/reader.py\n")
    verify_entry_fixture(root, package / "skills/components/scripts", workflow=workflow,
                         component="reader.input", positive="read input")
    if phase:
        put(root, ".planning/STATE.md", "---\ncurrent_phase: 01\ncompleted_phases: \nphase_status: verified\n---\n")
    save(root)
    governance(root, package, workflow, client)
    base = save(root, "Trial governance")
    git(root, "branch", "target")
    prefix = ".planning/milestones/reader"
    approval = ".planning/01-DVT-VERIFICATION.json" if phase else prefix + "/notes/phase-1-approval.json"
    spec = ".planning/phases/01-read/01-CONTEXT.md" if phase else prefix + "/notes/phase-1-spec.md"
    evidence = ".planning/phases/01-read/01-EVIDENCE" if phase else prefix + "/evidence/phase-1"
    spec_file = put(root, spec, "# Approved scope\nRead Git state\n")
    contract = dict(format="procedural-phase/1", milestone=None if phase else "reader",
                    phase="01" if phase else "phase-1", decision="owner approved", base=base, driver=client,
                    spec_sha256=sha256(spec_file.read_bytes()).hexdigest(),
                    requirements={"REQ-1": "git rev-parse --is-inside-work-tree"})
    put(root, approval, contract)
    save(root)
    argv = ["--target", "target", "--phase", contract["phase"], "--harness", client]
    if not phase:
        argv.extend(["--milestone", "reader", "--usage-stdin"])
    return root, package, argv, approval, evidence


def candidate(home, phase=False):
    root, package, args, approval, folder = procedural(home, phase)
    tool = package / "skills/commit-checks/scripts/governed.py"
    observer = package / "skills/coders/scripts/usage_capture.py"
    private = None
    if not phase:
        binding, *events = submit(root, observer)
        private = binding
        refused(cli(root, tool, "enter", *args, data=private, turn="stale"), "fresh")
    entered = ok(cli(root, tool, "enter", *args, data=private, turn="turn-a"))
    if not phase:
        private = stop(root, observer, binding, *events)
        assert private["completed"] == entered
    output = git(root, "rev-parse", "--is-inside-work-tree")
    put(root, folder + "/verification.json", dict(
        head=git(root, "rev-parse", "HEAD"), approval_sha256=sha256((root / approval).read_bytes()).hexdigest(),
        gates=[dict(command="git rev-parse --is-inside-work-tree", exit=0, output=output)]))
    save(root)
    if phase:
        name = ".planning/STATE.md"
        put(root, name, "---\ncurrent_phase: 01\ncompleted_phases: 01\nphase_status: complete\n---\n")
    else:
        name = ".planning/milestones/reader/002-phase-1.md"
        put(root, name, "---\nstation: phase-1\nmilestone: reader\nscope: phase-1\n---\n# Read Git state\n")
        args.extend(["--record", name])
    companion = ok(cli(root, tool, "attest", *args, data=private))
    raw = (root / companion).read_text()
    for marker in [str(home), "turn-a", "observation-body", "thread-a", entered, *(private or {}).values()]:
        assert marker not in raw
    assert json.loads(raw)["usage"] == (None if phase else dict(status="observed", observations=1))
    return root, tool, name, companion


@pytest.mark.parametrize("phase", [False, True], ids=["milestone", "roadmap"])
def test_fresh_clone_public_replay(tmp_path, phase):
    home = tmp_path.resolve()
    root, tool, name, companion = candidate(home, phase)
    git(root, "add", name, companion)
    raw = (root / companion).read_bytes()
    (root / companion).write_bytes(b"{}")
    ok(cli(root, CHECK, "--staged"))
    (root / companion).write_bytes(raw)
    save(root)
    clone = home / "fresh" / "clone"
    clone.mkdir(parents=True)
    subprocess.run(["git", "clone", "--local", "--no-hardlinks", "-q", str(root), "."],
                   cwd=clone, env=dict(isolated(clone.parent), GIT_ALLOW_PROTOCOL="file"), check=True)
    argv = ["--range", "origin/target..HEAD"]
    assert not (clone.parent / "private").exists()
    assert "governed range checked" in ok(cli(clone, tool, "pr", *argv))
    ok(cli(clone, CHECK, *argv))
    evidence = next((clone / ".planning").rglob("verification.json"))  # not the index proof
    git(clone, "rm", "-q", str(evidence))
    refused(cli(clone, CHECK, "--staged"), "retain approved")
    git(clone, "restore", "--staged", "--worktree", str(evidence))
    (clone / companion).unlink()
    git(clone, "add", "-u")
    refused(cli(clone, CHECK, "--staged"), "retain prior")



def test_entry_scope_and_takeover(tmp_path):
    root, package, args, approval, _ = procedural(tmp_path.resolve())
    tool = package / "skills/commit-checks/scripts/governed.py"
    observer = package / "skills/coders/scripts/usage_capture.py"
    binding = dict(session="thread-a", journal=str(root.parent / "private/driver.json"))

    def enter(*extra, turn="turn-a"):
        return cli(root, tool, "enter", *args, *extra, data=binding, turn=turn)

    refused(enter(), "fresh")
    submit(root, observer)
    assert ok(enter())
    refused(enter(turn="takeover"), "fresh")
    handoff = package / "skills/dev-handoff/scripts/handoff.py"
    ok(cli(root, handoff, "write", "--base", "target", "--machine", "same", "--to", "codex"))
    takeover = ["takeover", "--base", "target", "--enter-phase", "phase-1", "--milestone", "reader",
                "--harness", "codex", "--usage-stdin", "--json"]
    refused(cli(root, handoff, *takeover, data=binding, turn="stale"), "fresh governed turn")
    report = ok(cli(root, handoff, *takeover, data=binding, turn="turn-a"))
    assert json.loads(report)["entered"] and binding["session"] not in report
    assert enter("--exception", "DEC-001").returncode == 1
    git(root, "config", "--local", "core.hooksPath", "missing")
    refused(enter(), "managed hook")
    git(root, "config", "--local", "core.hooksPath", ".devtools/commit-checks/hooks")
    path = root / ".devtools/feature-choices.json"
    original = path.read_bytes()
    for missing in ("ownership", "capture", "hook", "index"):
        governance(root, package, omit=(missing,))
        refused(enter(), "commit or restore")
        save(root)
        refused(enter(), "resolve every applicable decision")
        path.write_bytes(original)
        save(root)
    assert ok(enter())
    # A new worktree with the same project and approved inputs has no open run.
    other = root.parent / "other"
    git(root, "worktree", "add", "-q", "--detach", str(other), "HEAD")
    refused(cli(other, tool, "enter", *args, data=binding, turn="turn-a"), "fresh")


def test_reject_staged_proof_mutations_and_later_repair(tmp_path):
    root, tool, name, companion = candidate(tmp_path.resolve())
    path = root / companion
    good = path.read_bytes()
    git(root, "add", name)
    refused(cli(root, CHECK, "--staged"), "attestation")
    for key, value in [
        ("revision", "0" * 40), ("tested", "0" * 40), ("record", "wrong"), ("record_sha256", "0" * 64),
        ("verification_sha256", "0" * 64), ("components.base", "0" * 40), ("components.exit", False),
        ("scope.phase", "phase-2"), ("scope.base", "0" * 40), ("scope.approval_sha256", "0" * 64),
        ("scope.policy_sha256", "0" * 64), ("scope.decisions", {}), ("usage", None),
        ("usage.observations", 2), ("usage.observations", True), ("usage.session", "private-canary"), ("unknown", "private-canary")
    ]:
        proof = json.loads(good)
        first, dot, last = key.partition(".")
        (proof[first] if dot else proof)[last or first] = value
        path.write_text(json.dumps(proof, sort_keys=True, indent=2) + "\n")
        git(root, "add", companion)
        path.write_bytes(good)
        result = cli(root, CHECK, "--staged")
        refused(result, "governed completion")
        assert "private-canary" not in result.stderr + result.stdout
    git(root, "restore", "--staged", companion)
    git(root, "commit", "--no-verify", "-qm", "Omit companion")
    save(root, "Attempt repair")
    refused(cli(root, tool, "pr", "--range", "target..HEAD"), "attestation")


def test_protected_target_and_coded_by(tmp_path):
    root = tmp_path.resolve() / "work"
    root.mkdir()
    git(root, "init", "-q", "--template=", "-b", "main")
    # Pre-adoption records stay readable.
    put(root, ".planning/milestones/old/002-phase-1.md", "# Old phase\n")
    old = save(root)
    put(root, POLICY, {"version": 1})
    adoption = save(root)
    ok(cli(root, CHECK, "--range", f"{old}..{adoption}"))
    for setting in (None, {"version": True}, {"version": 1, "disabled": True}):
        if setting:
            put(root, POLICY, setting)
        else:
            (root / POLICY).unlink()
        git(root, "add", "-u")
        refused(cli(root, CHECK, "--staged"), "governed completion")
    git(root, "restore", "--staged", "--worktree", POLICY)
    put(root, "src/count.py", "value = 1\n")
    save(root, credit=False)
    refused(cli(root, CHECK, "--range", f"{adoption}..HEAD"), "Coded-By")
    git(root, "switch", "-qc", "diverged", old)
    put(root, "src/other.py", "value = 2\n")
    save(root)
    refused(cli(root, CHECK, "--range", f"{adoption}..HEAD"), "cannot remove")


def test_governed_native_start_and_resume(tmp_path):
    home = tmp_path.resolve()
    with patch.dict(os.environ, dict(isolated(home), TMPDIR=str(home)), clear=True):
        p = native_project(home)
        root = p.root
        ok(cli(root, p.plugin / "skills/commit-checks/scripts/install.py", "--root", root))
        verify_entry_fixture(root, p.plugin / "skills/components/scripts", workflow="milestone")
        governance(root, p.plugin)
        save(root)
        p.prepare(verification=VERIFICATION)
        token = p.unit("status")["token"]
        p.unit("start", expect=token, error="BAD_VERIFICATION")
        private, *_ = submit(root, p.plugin / "skills/coders/scripts/usage_capture.py")
        p.env["DVT_CURRENT_TURN"] = "turn-a"
        args = ["milestone", "start", "--name", "reader", "--phase", "phase-1",
                "--harness", "codex", "--expect", token, "--usage-stdin"]
        assert p.run(*args, private=private)["status"] == "active"
        save(root)
        p.move("pause")
        args[1], args[-2] = "resume", p.unit("status")["token"]
        p.env["DVT_CURRENT_TURN"] = "missing-after-takeover"
        p.run(*args, private=private, error="BAD_VERIFICATION")



@pytest.mark.parametrize("workflow", ["phase", "milestone"])
def test_native_companion_replay(tmp_path, workflow):
    from test_review_tool import fixture_round
    from test_tools import attest, verification_fixture, verified_record, verified_roadmap

    home = tmp_path.resolve()
    with patch.dict(os.environ, dict(isolated(home), TMPDIR=str(home)), clear=True):
        p = native_project(home, workflow)
        root = p.root
        ok(cli(root, p.plugin / "skills/commit-checks/scripts/install.py", "--root", root))
        governance(root, p.plugin, workflow)
        put(root, ".devtools/components_index.settings.json",
            dict(package_dir="src", import_prefix="reader", docs_dir="guide/catalog"))
        put(root, "src/reader.py", '"""Reader."""\ndef reader(): return "input"\n')
        put(root, "guide/catalog/COMPONENTS.md", "# Components\n\n### reader.input\n- does: Read input\n"
            "- verbs: read input\n- status: canonical\n- modules: src/reader.py\n")
        verify_entry_fixture(root, p.plugin / "skills/components/scripts", workflow=workflow,
                             component="reader.input", positive="read input")
        save(root)
        # The parent already requires governance when the record is introduced.
        if workflow == "milestone":
            notes = p.prepare(verification=VERIFICATION)
            base = git(root, "rev-parse", "HEAD")
            observer = p.plugin / "skills/coders/scripts/usage_capture.py"
            binding, *events = submit(root, observer)
            p.env["DVT_CURRENT_TURN"] = "turn-a"
            p.run("milestone", "start", "--name", "reader", "--phase", "phase-1",
                  "--harness", "codex", "--expect", p.unit("status")["token"], "--usage-stdin", private=binding)
            save(root)
            (root / "README.md").write_text("Read Git state\n")
            save(root)
            private = stop(root, observer, binding, *events)
            folder = notes / "reviews/phase-1-r1"
            fixture_round(p, folder, base, [notes / "phase-1-spec.md"])
            checks = notes.parent / "evidence/phase-1/verification.json"
            verification_fixture(p, notes / "phase-1-approval.json", checks)
            save(root)
            record = verified_record(p, notes, checks, attest(p, private))
            tool = p.plugin / "skills/commit-checks/scripts/governed.py"
            ok(cli(root, tool, "attest", "--target", "main", "--milestone", "reader", "--phase", "phase-1",
                   "--harness", "codex", "--usage-stdin", "--record", record.relative_to(root), data=private))
        else:
            with patch("test_tools.commit", save):
                verified_roadmap(p, review=False, capture=False)
            p.run("complete", "--phase", "01", "--harness", "codex")
        save(root)
        ok(cli(root, CHECK, "--range", "HEAD^..HEAD"))
        if workflow == "milestone":
            assert p.unit("complete")["status"] == "complete"
        else:
            assert p.run("evidence-check", "--phase", "01")["verification"]["driver"] == "codex"



def test_synced_procedural_entry_and_hook_exception(w):
    deliver(w)
    root = w.root
    governance(root, w.source, "phase", "claude")
    base = save(root)
    context = put(root, ".planning/phases/01-reader/01-CONTEXT.md", "Read the project.")
    put(root, ".planning/01-DVT-VERIFICATION.json", dict(
        format="procedural-phase/1", milestone=None, phase="01", driver="claude", base=base,
        spec_sha256=sha256(context.read_bytes()).hexdigest(), decision="owner approved",
        requirements={"REQ-1": "git status --short"}))
    hook_row(w)
    save(root)
    gate = w.source / "skills/commit-checks/scripts/governed.py"
    args = ("enter", "--harness", "claude", "--target", base, "--phase", "01")
    refused(cli(root, gate, *args), "managed hook")
    assert ok(cli(root, gate, *args, "--exception", "DEC-002")) == "entry verified"
    refused(cli(root, gate, *args, "--exception", "DEC-003"), "unauthorized hook exception")
    put(root, ".planning/STATE.md", "---\ncompleted_phases: 01\n---\n")
    git(root, "add", ".planning/STATE.md")
    refused(cli(root, CHECK, "--staged"), "attestation")
    save(root)
    refused(cli(root, gate, "pr", "--range", base + "..HEAD"), "attestation")


@pytest.mark.parametrize("trial", [False, True])
def test_delivered_pr_judges_with_target_reader(tmp_path, trial):
    root = tmp_path.resolve() / "adopter"
    root.mkdir()
    git(root, "init", "-q", "--template=", "-b", "main")
    ok(cli(root, INSTALL, "--root", root))
    installed = save(root)
    put(root, POLICY, {"version": 1})
    adoption = save(root)
    target = installed if trial else adoption
    script = (ROOT / "skills/commit-checks/references/components-check.yml").read_text()
    assert script == (ROOT / "examples/components-check.yml").read_text()
    job = textwrap.dedent(script.split("      - name: Check each pull-request commit", 1)[1].split("        run: |\n")[1])

    def run(tip):
        return subprocess.run(["bash", "-e", "-c", job], cwd=root, capture_output=True, text=True,
                              env=dict(isolated(root.parent), BASE_SHA=target, HEAD_SHA=tip,
                                       RUNNER_TEMP=str(root.parent), PATH=str(Path(sys.executable).parent) + os.pathsep + os.defpath))

    trap = 'from pathlib import Path\nPath("untrusted-reader-ran").touch()\n'
    for name in ("check.py", "governed.py"):
        put(root, ".devtools/commit-checks/scripts/" + name, trap)
    put(root, ".planning/milestones/demo/002-phase-1.md", "# Unverified\n")
    refused(run(save(root)), "attestation")
    assert not (root / "untrusted-reader-ran").exists()


# Phase 4 review. All commands below use fixture repositories and the shipped readers.
GOVERNED = CHECK.with_name("governed.py")
STATE = ".planning/STATE.md"
CHOICE_FILE = ".devtools/feature-choices.json"


def review_gate(package):
    return package / "skills/commit-checks/scripts/governed.py"


def review_results(root, base="HEAD"):
    """Exercise both Git views even if one reader mistakenly accepts the change."""
    git(root, "add", ".")
    staged = cli(root, CHECK, "--staged")
    before = git(root, "rev-parse", base)
    tip = save(root)
    args = ["--range", before + ".." + tip]
    return staged, cli(root, CHECK, *args), cli(root, GOVERNED, "verify", *args)


def review_refusals(results):
    assert [r.returncode for r in results] == [1] * len(results), [r.stderr[:110] for r in results]
    assert all("governed completion" in r.stderr for r in results)


def review_checks(root, approval, folder):
    cmd = "git rev-parse --is-inside-work-tree"
    put(root, folder + "/verification.json", dict(
        head=git(root, "rev-parse", "HEAD"),
        approval_sha256=sha256((root / approval).read_bytes()).hexdigest(),
        gates=[dict(command=cmd, exit=0, output=git(root, *cmd.split()[1:]))]))
    save(root)


@pytest.mark.parametrize("later", ["open", "interrupted", "failed", "entered", "entered-failed", "takeover"])
def test_r1_measured_turn_and_later_prompt(tmp_path, later):
    """F1. An administrative submit is different from admitting a new implementer."""
    root, package, args, approval, folder = procedural(tmp_path.resolve())
    gate = review_gate(package)
    observer = package / "skills/coders/scripts/usage_capture.py"
    binding, event, hook, check = submit(root, observer)
    entered = ok(cli(root, gate, "enter", *args, data=binding, turn="turn-a"))
    review_checks(root, approval, folder)
    measured = stop(root, observer, binding, event, hook, check)
    assert measured["completed"] == entered
    ok(cli(root, gate, "confirm", *args, data=measured))
    second = dict(event, turn_id="turn-b")
    if later == "takeover":
        second["session_id"] = "second-session"
    ok(cli(root, observer, *hook, data=second))
    if later in ("interrupted", "failed"):
        end = "Interrupt" if later == "interrupted" else "StopFailure"
        ok(cli(root, observer, *hook, data=dict(second, hook_event_name=end)))
    if later in ("entered", "entered-failed"):
        assert ok(cli(root, gate, "enter", *args, data=binding, turn="turn-b")) != entered
        if later == "entered-failed":
            ok(cli(root, observer, *hook, data=dict(second, hook_event_name="StopFailure")))
    if later == "takeover":
        handoff = package / "skills/dev-handoff/scripts/handoff.py"
        ok(cli(root, handoff, "write", "--base", "target", "--machine", "same", "--to", "codex"))
        report = ok(cli(root, handoff, "takeover", "--base", "target", "--enter-phase", "phase-1",
                        "--milestone", "reader", "--harness", "codex", "--usage-stdin", "--json",
                        data=dict(binding, session=second["session_id"]), turn="turn-b"))
        assert json.loads(report)["entered"]
    first, last = json.loads(Path(binding["journal"]).read_bytes())["runs"]
    replaced = later in ("entered", "entered-failed", "takeover")
    assert ("governed" in last) == replaced and first["status"] == "completed"
    ended = later in ("interrupted", "failed", "entered-failed")
    assert last["status"] == (later.removeprefix("entered-") if ended else "open")
    record = ".planning/milestones/reader/002-phase-1.md"
    put(root, record, "---\nstation: phase-1\nmilestone: reader\nscope: phase-1\n---\n# Read Git state\n")
    confirmed = cli(root, gate, "confirm", *args, data=measured, turn="turn-b")
    written = cli(root, gate, "attest", *args, "--record", record, data=measured, turn="turn-b")
    for result in (confirmed, written):
        assert all(value not in result.stdout + result.stderr for value in measured.values())
    if replaced:
        review_refusals([confirmed, written])
        assert not (root / folder / "completion.json").exists()
        ok(cli(root, observer, *check, "--completed", entered))
        if later == "takeover":
            # Older journals kept two admissions without a replacement marker.
            journal = Path(binding["journal"])
            state = json.loads(journal.read_bytes())
            state["runs"][0].pop("replaced", None)
            journal.write_text(json.dumps(state))
            review_refusals([cli(root, gate, "confirm", *args, data=measured)])
    else:
        assert [confirmed.returncode, written.returncode] == [0, 0]
        assert json.loads((root / written.stdout.strip()).read_bytes())["usage"] == {
            "status": "observed", "observations": 1}


@pytest.mark.parametrize("scenario", ["concurrent", "inherited", "credit", "novel", "drop"])
def test_r1_merge_parents(tmp_path, scenario):
    """F2. Distinguish historical target evidence from a new claim or a merge resolution."""
    # These paths count for attribution. Keep them under tests, which the index does not count,
    # so introducing a module does not independently require a catalog change.
    if scenario in ("concurrent", "inherited", "drop"):
        root, gate, record, companion = candidate(tmp_path.resolve())
        save(root)
        ok(cli(root, gate, "verify", "--range", "target..main"))
    else:
        root, package, *_ = procedural(tmp_path.resolve())
        gate = review_gate(package)
        put(root, "tests/product/main.py", "value = 1\n")
        save(root)
    git(root, "switch", "-qc", "feature", "main^" if scenario in ("inherited", "drop") else "target")
    put(root, "tests/product/feature.py", "other = 2\n")
    save(root)
    git(root, "merge", "--no-ff", "--no-commit", "main")
    if scenario == "drop":
        git(root, "rm", "-qf", companion)
    elif scenario == "novel":
        put(root, "tests/product/resolution.py", "combined = 3\n")
    if scenario in ("inherited", "drop"):
        staged = cli(root, CHECK, "--staged")
        if scenario == "drop":
            refused(staged, "retain prior")
        else:
            ok(staged)
    save(root, "Merge target", credit=False)
    assert git(root, "rev-parse", "HEAD^2") == git(root, "rev-parse", "main")
    # First-parent range isolates the merge from target-only history on the earlier feature commit.
    revisions = "HEAD^1..HEAD" if scenario in ("inherited", "drop") else "main..HEAD"
    result = cli(root, gate, "verify", "--range", revisions)
    checked = cli(root, CHECK, "--range", revisions)
    if scenario == "novel":
        refused(result, "Coded-By")
        refused(checked, "Coded-By")
    elif scenario == "drop":
        refused(result, "retain prior")
        refused(checked, "retain prior")
    else:
        assert [result.returncode, checked.returncode] == [0, 0], (result.stderr, checked.stderr)
        assert "governed range checked" in result.stdout


@pytest.mark.parametrize("dirty", ["hide-module", "edit-catalog"])
def test_r1_compare_reviewed_tree(tmp_path, dirty):
    """F8. A local repair cannot certify an undocumented committed module."""
    root, package, args, approval, folder = procedural(tmp_path.resolve(), phase=True)
    gate = review_gate(package)
    ok(cli(root, gate, "enter", *args))
    module = put(root, "src/unindexed.py", "value = 1\n")
    catalog = root / "guide/catalog/COMPONENTS.md"
    save(root)
    review_checks(root, approval, folder)
    index = package / "skills/components/scripts/components_index.py"
    compare = ("--no-cache", "changed", "--base", "target", "--strict")
    broken = cli(root, index, *compare)
    assert broken.returncode == 1 and "unindexed.py" in broken.stdout
    if dirty == "hide-module":
        module.unlink()
    else:
        catalog.write_text(catalog.read_text().replace("src/reader.py", "src/reader.py, src/unindexed.py")
                           .replace("Read input", "Read indexed and unindexed input"))
        verify_entry_fixture(root, index.parent, component="reader.input", positive="read input")
    ok(cli(root, index, *compare))
    put(root, STATE, "---\ncurrent_phase: 01\ncompleted_phases: 01\nphase_status: complete\n---\n")
    result = cli(root, gate, "attest", *args)
    proof = root / ".planning/01-DVT-COMPLETION.json"
    if result.returncode == 0:
        assert json.loads(proof.read_bytes())["components"]["exit"] == 0
        git(root, "restore", "--", "src", "guide")
        assert cli(root, index, *compare).returncode == 1
        save(root)
        replay = cli(root, gate, "verify", "--range", "HEAD^..HEAD")
        pytest.fail(f"dirty attestation exited 0, replay exited {replay.returncode}", pytrace=False)
    refused(result, "governed completion")
    assert not proof.exists()


@pytest.mark.parametrize("name", ["tests/fixtures/milestones/demo/002-phase-1.md",
                                   "docs/examples/01-DVT-COMPLETION.json",
                                   "tests/fixtures/milestones/demo/evidence/phase-1/completion.json"])
def test_r1_unrelated_completion_examples(tmp_path, name):
    """F10. Only the protected planning tree owns these names."""
    root, *_ = procedural(tmp_path.resolve(), phase=True)
    put(root, name, "{}\n")
    results = review_results(root)
    assert [r.returncode for r in results] == [0, 0, 0], results[0].stderr


@pytest.mark.parametrize("mode", ["managed", "manual", "missing"])
def test_r1_active_checker(tmp_path, mode):
    """G1. Inspect the actual readiness answer before testing the installed reader."""
    root, package, args, *_ = procedural(tmp_path.resolve(), phase=True)
    gate = review_gate(package)
    if mode != "managed":
        git(root, "config", "core.hooksPath", ".project-hooks")
    if mode == "manual":
        hook = put(root, ".project-hooks/pre-commit", "#!/bin/sh\n./.devtools/commit-checks/hooks/dvt-python "
                   ".devtools/commit-checks/scripts/check.py --root . --staged || exit $?\n")
        hook.chmod(0o755)
    ready = cli(root, gate.with_name("install.py"), "--phase-readiness", "--target", "target")
    assert ready.returncode == int(mode == "missing")
    assert json.loads(ready.stdout)["hook"]["state"] == mode
    entered = cli(root, gate, "enter", *args)
    if mode == "missing":
        refused(entered, "managed hook")
        return
    ok(entered)
    (root / ".devtools/commit-checks/scripts/governed.py").unlink()
    refused(cli(root, gate, "enter", *args), "governed completion")


def test_r1_private_journal_boundary(tmp_path):
    """G2. Reuse a real armed journal and verify rejection inside either checkout."""
    root, package, args, *_ = procedural(tmp_path.resolve())
    gate = review_gate(package)
    binding, *_ = submit(root, package / "skills/coders/scripts/usage_capture.py")
    other = root.parent / "linked"
    git(root, "worktree", "add", "--detach", "-q", str(other), "HEAD")
    original = Path(binding["journal"])
    for worktree in (root, other):
        copy = worktree / "private/journal.json"
        copy.parent.mkdir(mode=0o700)
        shutil.copy2(original, copy)
        bad = dict(binding, journal=str(copy))
        refused(cli(root, gate, "enter", *args, data=bad, turn="turn-a"), "fresh")
        assert copy.read_bytes() == original.read_bytes()
    # Bound the lock reentrancy control, including the read performed inside transaction.
    result = subprocess.run([sys.executable, "-B", gate, "enter", *args], cwd=root, timeout=15,
                            env=dict(isolated(root.parent), DVT_CURRENT_TURN="turn-a"),
                            input=json.dumps(binding), text=True, capture_output=True)
    assert ok(result)


def test_r1_takeover_inherits_target(tmp_path):
    """G6. A stale topic must not skip the target's entry blocker."""
    root, package, *_ = procedural(tmp_path.resolve())
    handoff = package / "skills/dev-handoff/scripts/handoff.py"
    git(root, "switch", "-qc", "old", "target^")
    assert not (root / POLICY).exists() and git(root, "ls-tree", "target", "--", POLICY)
    ok(cli(root, handoff, "write", "--base", "target", "--machine", "same", "--to", "codex"))
    note = root / ".planning/handoffs/old.md"
    note.write_text(note.read_text().replace("_TODO: fill before handing off._", "Check the fixture."))
    result = json.loads(ok(cli(root, handoff, "takeover", "--base", "target", "--json")))
    assert result["head"] == "ok"
    assert "Check the fixture" in result["next_step"]
    assert any("governed" in item.lower() for item in result["blocking"]), (result["ready"], result["blocking"])
    assert not result["ready"]


@pytest.fixture
def review_project(tmp_path):
    """Keep native helpers, Git identity, hooks and installed packages inside the fixture."""
    home = tmp_path.resolve()

    def create(workflow="milestone", *, governed=True, exception=False, capture=False):
        project = native_project(home, workflow, exception=exception)
        root = project.root
        ok(cli(root, review_gate(project.plugin).with_name("install.py"), "--root", root))
        if exception:
            git(root, "config", "core.hooksPath", "unconfigured")
        if governed:
            governance(root, project.plugin, workflow)
            if capture:
                doc = json.loads((root / CHOICE_FILE).read_bytes())
                next(row for row in doc["choices"] if row["feature"] == "capture")["decision"] = "enable"
                put(root, CHOICE_FILE, doc)
        put(root, ".devtools/components_index.settings.json",
            dict(package_dir="src", import_prefix="reader", docs_dir="guide/catalog"))
        put(root, "src/reader.py", '"""Reader."""\ndef reader(): return "input"\n')
        put(root, "guide/catalog/COMPONENTS.md", "# Components\n\n### reader.input\n- does: Read input\n"
            "- verbs: read input\n- status: canonical\n- modules: src/reader.py\n")
        verify_entry_fixture(root, project.plugin / "skills/components/scripts", workflow=workflow,
                             component="reader.input", positive="read input")
        save(root)
        return project

    with patch.dict(os.environ, dict(isolated(home), TMPDIR=str(home)), clear=True), patch.object(native, "commit", save):
        yield create


def review_milestone(p, *, execution=None):
    notes = p.prepare(verification=VERIFICATION, execution=execution)
    base = git(p.root, "rev-parse", "HEAD")
    observer = p.plugin / "skills/coders/scripts/usage_capture.py"
    binding, *events = submit(p.root, observer)
    p.env["DVT_CURRENT_TURN"] = "turn-a"
    start = p.run("milestone", "start", "--name", "reader", "--phase", "phase-1",
                  "--harness", "codex", "--expect", p.unit("status")["token"], "--usage-stdin", private=binding)
    checkpoint = json.loads((notes / "phase-1-progress.json").read_bytes())
    assert start["status"] == "active" and checkpoint["head"] == base
    return notes, base, observer, binding, events


def test_r1_native_checkpoint_order(review_project):
    """F3. A delayed initial checkpoint has the wrong parent and cannot change the phase base."""
    p = review_project()
    notes, base, observer, binding, events = review_milestone(p)
    put(p.root, "src/reader.py", "value = 2\n")
    git(p.root, "add", "src/reader.py")
    git(p.root, "commit", "-qm", "Product before checkpoint\n\nCoded-By: human")
    product = git(p.root, "rev-parse", "HEAD")
    assert base != product and not git(p.root, "ls-tree", "HEAD", "--", str(notes / "phase-1-progress.json"))
    private = stop(p.root, observer, binding, *events)
    args = ["confirm", "--milestone", "reader", "--phase", "phase-1", "--harness", "codex",
            "--target", "main", "--usage-stdin"]
    p.unit("status", error="UNCOMMITTED")
    refused(cli(p.root, review_gate(p.plugin), *args, data=private), "governed completion")
    save(p.root)
    p.unit("status", error="BAD_PROGRESS")
    refused(cli(p.root, review_gate(p.plugin), *args, data=private), "governed completion")


@pytest.mark.parametrize("version", [2, 3])
def test_r1_retain_ruling_and_phase_base(review_project, version, tmp_path_factory):
    """F3, F4, F9. Keep the original base and ruling of an approved hook exception."""
    from test_review_tool import fixture_round

    if version == 2:
        # ProgressProject copies its plugin before installing the checker and proving the index.
        writer = archived_plugin(tmp_path_factory, "1f642e2388545b50f29119994085cab6fec36908", "0.3.19")
        with patch.object(native, "ROOT", writer.parents[1]):
            p = review_project(exception=True)
        p.objectives = False
    else:
        p = review_project(exception=True)
    root = p.root
    notes, base, observer, binding, events = review_milestone(p)
    save(root)
    assert json.loads((notes / "phase-1-approval.json").read_bytes())["format"] == f"milestone-phase/{version}"
    put(root, "README.md", "Reviewed work\n")
    save(root)
    assert p.unit("status")["review_base"] == base
    private = stop(root, observer, binding, *events)
    fixture_round(p, notes / "reviews/phase-1-r1", base, [notes / "phase-1-spec.md"])
    checks = notes.parent / "evidence/phase-1/verification.json"
    native.verification_fixture(p, notes / "phase-1-approval.json", checks)
    save(root)
    record = native.verified_record(p, notes, checks, native.attest(p, private))
    path = ok(cli(root, review_gate(p.plugin), "attest", "--target", "main", "--milestone", "reader",
                  "--phase", "phase-1", "--harness", "codex", "--usage-stdin", "--record",
                  record.relative_to(root), data=private))
    proof = json.loads((root / path).read_bytes())
    assert proof["components"]["base"] == proof["scope"]["base"] == base
    assert proof["scope"]["exception"] == "owner approved"
    assert proof["scope"]["decisions"]["hook"] == "decline"
    completed = save(root)
    ok(cli(root, GOVERNED, "verify", "--range", "HEAD^..HEAD"))
    assert p.unit("complete")["status"] == "complete"
    ruling = notes / "phase-1-ruling.md"
    results = []
    for case in ("rewrite", "remove"):
        git(root, "switch", "-qc", case, completed)
        if case == "rewrite":
            ruling.write_text("Withdrawn.\n")
        else:
            ruling.unlink()
        results.extend(review_results(root))
    review_refusals(results)


def test_r1_retain_exception_row(tmp_path):
    """F4. Keep the authorizing decision, while allowing independent later decisions."""
    root, package, args, approval, folder = procedural(tmp_path.resolve(), phase=True)
    hook_row(SimpleNamespace(root=root))
    save(root)
    args.extend(["--exception", "DEC-002"])
    gate = review_gate(package)
    ok(cli(root, gate, "enter", *args))
    review_checks(root, approval, folder)
    put(root, STATE, "---\ncurrent_phase: 01\ncompleted_phases: 01\nphase_status: complete\n---\n")
    proof = ok(cli(root, gate, "attest", *args))
    assert json.loads((root / proof).read_bytes())["scope"]["exception"] == "DEC-002"
    save(root)
    ok(cli(root, gate, "verify", "--range", "HEAD^..HEAD"))
    register = root / ".planning/DECISIONS.md"
    original = register.read_text()
    extra = "| DEC-003 | 2026-01-01 | A later decision | Separate work | Owner |\n"
    register.write_text(original + extra)
    for result in review_results(root):
        ok(result)
    appended = git(root, "rev-parse", "HEAD")
    results = []
    for case in ("rewrite", "remove"):
        git(root, "switch", "-qc", case, appended)
        retained = original.replace("hook-exception 01", "hook-exception 02") if case == "rewrite" else ""
        register.write_text(retained + extra)
        results.extend(review_results(root))
    review_refusals(results)


@pytest.mark.parametrize("case", ["leading-blank", "block", "block-only", "scalar"])
def test_r1_roadmap_completion_claims(tmp_path, case):
    """F5. Unsupported frontmatter must not silently conceal a completion."""
    root, package, *_ = procedural(tmp_path.resolve(), phase=True)
    block = case.startswith("block")
    phase = "02" if case == "block-only" else "01"
    status = "not_started" if case == "block-only" else "complete"
    value = "\n  - 01" if block else ' "01"'
    raw = f"---\ncurrent_phase: {phase}\ncompleted_phases:{value}\nphase_status: {status}\n---\n"
    put(root, STATE, ("\n" if case == "leading-blank" else "") + raw)
    phase_tool = package / "skills/process-phase/scripts/phase_tool.py"
    status = json.loads(ok(cli(root, phase_tool, "--format", "json", "status")))["data"]
    if case == "scalar":
        assert status["completed_phases"] == ["01"]
    review_refusals(review_results(root))


@pytest.mark.parametrize("state_number", ["1.1", "01.1"])
def test_r1_decimal_roadmap_completion(tmp_path, state_number):
    """F5. The native reader canonicalizes a single-digit major before comparing paths."""
    root, package, _, approval, _ = procedural(tmp_path.resolve(), phase=True)
    gate = review_gate(package)
    contract = json.loads((root / approval).read_bytes())
    folder = ".planning/phases/01.1-insert"
    spec = put(root, folder + "/01.1-CONTEXT.md", "# Approved scope\nRead Git state\n")
    assert contract["spec_sha256"] == sha256(spec.read_bytes()).hexdigest()
    approval = ".planning/01.1-DVT-VERIFICATION.json"
    put(root, approval, dict(contract, phase="01.1"))
    put(root, STATE, "---\ncurrent_phase: 1.1\ncompleted_phases: \nphase_status: verified\n---\n")
    roadmap = put(root, ".planning/ROADMAP.md", "## Phase 1.1: Insert\n- **Status:** verified\n")
    save(root)
    args = ["--phase", "01.1", "--target", "target", "--harness", "claude"]
    ok(cli(root, gate, "enter", *args))
    review_checks(root, approval, folder + "/01.1-EVIDENCE")
    put(root, STATE, f'---\ncurrent_phase: {state_number}\ncompleted_phases: "{state_number}"\nphase_status: complete\n---\n')
    roadmap.write_text(roadmap.read_text().replace("verified", "complete"))
    phase_tool = package / "skills/process-phase/scripts/phase_tool.py"
    status = json.loads(ok(cli(root, phase_tool, "--format", "json", "status")))["data"]
    assert status["completed_phases"] == ["01.1"]
    ok(cli(root, gate, "attest", *args))
    results = review_results(root)
    assert [r.returncode for r in results] == [0, 0, 0], results[0].stderr


@pytest.mark.parametrize("case", ["trial", "diverged", "historical"])
def test_r1_native_replay_policy(review_project, case):
    """F6. Compare a genuine native landing with the public Git reader."""
    p = review_project("phase", governed=False)
    native.verified_roadmap(p, review=False, capture=False)
    p.run("complete", "--phase", "01", "--harness", "codex")
    root = p.root
    if case == "trial":
        put(root, POLICY, {"version": 1})
    landing = save(root)
    if case == "trial":
        refused(cli(root, CHECK, "--range", "HEAD^..HEAD"), "trial adoption separately")
    else:
        if case == "diverged":
            git(root, "switch", "-q", "main")
        put(root, POLICY, {"version": 1})
        adopted = save(root)
        if case == "diverged":
            git(root, "update-ref", "refs/remotes/origin/main", adopted)
            git(root, "switch", "-q", "phase/01-scan")
            assert git(root, "merge-base", landing, adopted) != landing
            refused(cli(root, CHECK, "--range", "origin/main..HEAD"), "cannot remove")
        else:
            ok(cli(root, CHECK, "--range", "HEAD^..HEAD"))
    if case == "historical":
        assert p.run("evidence-check", "--phase", "01")["verification"]["driver"] == "codex"
    else:
        p.run("evidence-check", "--phase", "01", error="BAD_VERIFICATION")


def test_r1_native_review_and_capture(review_project):
    """F7, F9 and G3. Use the native evidence/reviews directory and real measured stdin."""
    p = review_project("phase", capture=True)
    put(p.root, ".devtools/python-safety.json", {"version": 1, "contracts": []})
    save(p.root)
    git(p.root, "branch", "-f", "main", "HEAD")
    contract, checks = native.verified_roadmap(p, review=True, capture=True)
    assert (checks.parent / "reviews/phase-01-r1/FINDINGS.md").is_file()
    selection = json.loads(contract.read_bytes())
    assert selection["review"] and selection["capture"]
    observer = p.plugin / "skills/coders/scripts/usage_capture.py"
    binding, *events = submit(p.root, observer, "roadmap.01", "phase-01")
    args = ["--phase", "01", "--harness", "codex", "--usage-stdin"]
    gate = review_gate(p.plugin)
    ok(cli(p.root, gate, "enter", "--target", "main", *args, data=binding, turn="turn-a"))
    completed = stop(p.root, observer, binding, *events)
    event, hook, _ = events
    ok(cli(p.root, observer, *hook, data=dict(event, turn_id="administrative")))
    result = p.run("complete", *args, private=completed)
    assert result["verification"]["usage"] == "observed"
    attestation = json.loads((checks.parent / "attestation.json").read_bytes())
    assert attestation["reviewer"] and attestation["usage"] == "observed"
    assert attestation["checks"] == {"python_safety": 0} and "milestone" not in attestation
    assert any("/reviews/phase-01-r1/" in path for path in attestation["evidence"])
    save(p.root)
    ok(cli(p.root, CHECK, "--range", "HEAD^..HEAD"))
    assert p.run("evidence-check", "--phase", "01")["verification"]["usage"] == "observed"


@pytest.mark.parametrize("case", ["reserved", "empty", "shared", "duplicate"])
def test_r1_roadmap_command_contract(review_project, case):
    """F7. The native producer reserves regression and records one result per distinct command."""
    p = review_project("phase")
    # Prepare each selection and its owner row before the very first approval commit.
    def approved(root):
        approval = p.planning / "01-DVT-VERIFICATION.json"
        if approval.exists() and not git(root, "ls-tree", "HEAD", "--", str(approval)):
            old = sha256(approval.read_bytes()).hexdigest()
            spec = json.loads(approval.read_bytes())
            if case == "reserved":
                spec["requirements"] = {"regression": native.FOCUSED}
            elif case == "empty":
                spec["regression"] = ""
            else:
                spec["requirements"]["second"] = native.FOCUSED
            approval.write_text(json.dumps(spec))
            decisions = p.planning / "DECISIONS.md"
            decisions.write_text(decisions.read_text().replace(old, sha256(approval.read_bytes()).hexdigest()))
        return save(root)

    with patch.object(native, "commit", approved):
        _, checks = native.verified_roadmap(p, review=False, capture=False)
    gate = review_gate(p.plugin)
    args = ["--phase", "01", "--harness", "codex"]
    if case in ("reserved", "empty"):
        p.run("complete", *args, error="BAD_VERIFICATION", message="scoped roadmap selection")
        refused(cli(p.root, gate, "enter", "--target", "main", *args), "governed completion")
    elif case == "duplicate":
        data = json.loads(checks.read_bytes())
        data["gates"].append(data["gates"][0])
        checks.write_text(json.dumps(data))
        save(p.root)
        p.run("complete", *args, error="BAD_VERIFICATION", message="per selected command")
    else:
        assert p.run("complete", *args)["verification"]["driver"] == "codex"
        save(p.root)
        ok(cli(p.root, gate, "verify", "--range", "HEAD^..HEAD"))


def test_r1_legacy_missing_base(review_project):
    """F9. A missing required state field must not cause an internal error."""
    p = review_project("phase", governed=False)
    p.run("setup", "--base-branch", "main")
    (p.planning / "ROADMAP.md").write_text(native.ROADMAP)
    git(p.root, "switch", "-qc", "phase/01-scan")
    p.run("branch", "--set", "phase/01-scan")
    state = p.planning / "STATE.md"
    text = state.read_text().replace("phase_status: not_started", "phase_status: verified")
    state.write_text("".join(line for line in text.splitlines(True) if not line.startswith("base_branch:")))
    assert "base_branch:" not in state.read_text()
    save(p.root)
    script = p.plugin / "skills/process-phase/scripts/phase_tool.py"
    check = cli(p.root, script, "--format", "json", "check", "--state")
    assert check.returncode == 1 and "base_branch" in check.stdout
    result = cli(p.root, script, "--format", "json", "complete", "--phase", "01", "--harness", "codex")
    reply = json.loads(result.stdout)
    if result.returncode == 0:
        assert reply["ok"] and reply["data"]["completed_phases"] == ["01"]
    else:
        assert result.returncode in (1, 2) and not reply["ok"]
        assert reply["error"]["code"] != "INTERNAL", reply["error"]
        assert "base" in reply["error"]["message"].lower()


def test_r1_roadmap_entry_and_wave(review_project):
    """F9, G5. First approval, a gap return and wave-start must use fresh launcher evidence."""
    p = review_project("phase", capture=True)
    p.run("setup", "--base-branch", "main")
    (p.planning / "ROADMAP.md").write_text(native.ROADMAP)
    git(p.root, "switch", "-qc", "phase/01-scan")
    p.run("branch", "--set", "phase/01-scan")
    # This waiver-based plan predates mandatory prototype locks.
    with native.pre_mvp_writer(p.plugin / "skills/process-phase"):
        folder = p.root / p.run("init", "--phase", "1")["phase_dir"]
    (folder / "01-TESTS.md").write_text(native.TESTS)
    (folder / "01-01-PLAN.md").write_text(native.PLAN.replace("src/widget/scan.py", "src/reader.py"))
    register = p.planning / "DECISIONS.md"
    register.write_text("| DEC-001 | 2026-01-01 | Fixture artifact waiver | Fixture | Owner |\n")
    native.classic_objectives(p.root, folder / "01-01-PLAN.md", "src/reader.py")
    approval = p.planning / "01-DVT-VERIFICATION.json"
    approval.write_text(json.dumps(dict(format="roadmap-verification/1", project=p.project, planning_dir="my plans",
        phase="01", branch="phase/01-scan", base_branch="main", base=p.project, dec="DEC-007",
        context_sha256=native.progress_digest(folder / "01-CONTEXT.md"), driver="codex", review=False,
        capture=True, refactoring=True, requirements={"focused": native.FOCUSED}, regression=native.EXIT_CHECK)))
    register.write_text(register.read_text() +
        f"| DEC-007 | 2026-01-01 | verification 01 {native.progress_digest(approval)} | Checks | owner approved |\n")
    save(p.root)
    p.run("advance", "--to", "context_approved")
    p.run("advance", "--to", "tests_approved", "--override", "DEC-001")
    save(p.root)
    observer = p.plugin / "skills/coders/scripts/usage_capture.py"
    advance = ("advance", "--to", "plan_approved", "--override", "DEC-001")
    for index, command in enumerate((advance, advance, ("wave-start", "01", "1"))):
        if index == 1:
            p.run("advance", "--to", "gaps_found")
            native.confirm_classic_source(folder / "01-01-PLAN.md")
            save(p.root)
        current = f"roadmap-{index}"
        private, *_ = submit(p.root, observer, "roadmap.01", "phase-01", current)
        args = (*command, "--harness", "codex", "--usage-stdin")
        p.env["DVT_CURRENT_TURN"] = "wrong"
        p.run(*args, private=private, error="BAD_VERIFICATION")
        p.env["DVT_CURRENT_TURN"] = current
        p.run(*args, private=private)
        assert json.loads(Path(private["journal"]).read_bytes())["runs"][-1]["governed"]
        save(p.root)


@pytest.mark.parametrize("route", ["amend", "wave"])
def test_r1_milestone_resume_entry(review_project, route):
    """F9. Exercise both refusal and admitted calls for amended work and native waves."""
    p = review_project()
    execution = None
    if route == "wave":
        execution = native.execution_tracks(p, ["reader"])
        native.execution_search(p, execution)
        for folder in ("receipts", "decisions"):
            shutil.copytree(p.root / "docs/components" / folder, p.root / "guide/catalog" / folder)
    notes, base, observer, *_ = review_milestone(p, execution=execution)
    save(p.root)
    if route == "amend":
        approval = notes / "phase-1-approval.json"
        update = json.loads(approval.read_bytes())
        spec = notes / "phase-1-spec.md"
        spec.write_text(spec.read_text() + "Clarify the Git observation.\n")
        update.update(spec_sha256=native.progress_digest(spec), previous=native.progress_digest(approval))
        p.decide(notes, update)
        approval.write_text(json.dumps(update))
        save(p.root)
    for action in (["amend"] if route == "amend" else ["wave-start", "wave-resume"]):
        args = ["milestone", action, "--name", "reader", "--phase", "phase-1", "--harness", "codex", "--usage-stdin"]
        if route == "wave":
            args.extend(["--wave", "1"])
        if action != "wave-resume":
            args.extend(["--expect", p.unit("status")["token"]])
        private, *_ = submit(p.root, observer, turn=action)
        p.env["DVT_CURRENT_TURN"] = "stale"
        p.run(*args, private=private, error="BAD_VERIFICATION")
        p.env["DVT_CURRENT_TURN"] = action
        p.run(*args, private=private)
        if action != "wave-resume":
            save(p.root)
        assert p.unit("status")["review_base"] == base
        assert not (p.root.parent / "unauthorized").exists()


@pytest.mark.parametrize("field", ["inventory", "expires", "valid_until"])
def test_r1_public_choice_types(tmp_path, field):
    """F10. Compare the release's choice validator with reconstruction from a real commit."""
    root, package, args, *_ = procedural(tmp_path.resolve(), phase=True)
    gate = review_gate(package)
    reader = runpy.run_path(str(gate))
    resolver = runpy.run_path(str(gate.with_name("feature_choices.py")))
    doc = json.loads((root / CHOICE_FILE).read_bytes())
    if field == "valid_until":
        policy = dict(format="devtools-ontology-policy/2", owner="Fixture", reason="Trial",
                      repository="reader", mode="disabled", valid_until=None)
        put(root, ".devtools/ontology-policy.json", policy)
        with pytest.raises(resolver["Refusal"]):
            resolver["verify_policy"](policy, date.today())
    else:
        if field == "inventory":
            doc["acknowledgements"][0]["inventory"] = True
        else:
            doc["choices"][0]["expires"] = None
        path = put(root, CHOICE_FILE, doc)
        with pytest.raises(resolver["Refusal"]):
            resolver["validate"](path.read_bytes())
    tree = reader["Tree"](root, save(root))
    refused(cli(root, gate, "enter", *args), "governed completion")
    with pytest.raises((ValueError, TypeError)):
        reader["decision_map"](tree, "phase", "claude", date.today(), None)


def test_r1_parentless_side_history(tmp_path):
    """F10. An imported root still needs a safe and explicit history decision."""
    root, package, *_ = procedural(tmp_path.resolve(), phase=True)
    base = git(root, "rev-parse", "HEAD")
    git(root, "switch", "--orphan", "unrelated")
    put(root, "imported.py", "value = 1\n")
    save(root, credit=False)
    git(root, "switch", "main")
    git(root, "merge", "--allow-unrelated-histories", "-qm", "Import", "unrelated")
    interval = base + "..HEAD"
    assert any(len(row.split()) == 1 for row in git(root, "rev-list", "--parents", interval).splitlines())
    results = [cli(root, GOVERNED, "verify", "--range", interval), cli(root, CHECK, "--range", interval)]
    review_refusals(results)
    reader = runpy.run_path(str(review_gate(package)))
    # An unsupported history should result in a deliberate public refusal, never a tuple-unpack error.
    with pytest.raises(reader["Refusal"]):
        reader["Tree"](root, git(root, "rev-parse", "HEAD")).credited(base)


def test_r1_governed_pr_with_python_safety(tmp_path):
    """G4. Both checks must run even when the PR supplies a different safety runner."""
    root = tmp_path.resolve() / "work"
    root.mkdir()
    git(root, "init", "-q", "--template=", "-b", "main")
    ok(cli(root, INSTALL, "--root", root))
    put(root, POLICY, {"version": 1})
    put(root, ".devtools/python-safety.json", {"version": 1, "contracts": []})
    base = save(root)
    put(root, ".devtools/commit-checks/scripts/python_contracts.py", "raise SystemExit('wrong runner')\n")
    put(root, ".devtools/python-safety.json", {"version": 1, "contracts": None})
    tip = save(root)
    workflow = (ROOT / "examples/components-check.yml").read_text()
    assert workflow == (ROOT / "skills/commit-checks/references/components-check.yml").read_text()
    job = textwrap.dedent(workflow.split("      - name: Check each pull-request commit", 1)[1].split("        run: |\n")[1])
    run = subprocess.run(["bash", "-e", "-c", job], cwd=root, text=True, capture_output=True,
                         env=dict(isolated(root.parent), BASE_SHA=base, HEAD_SHA=tip, RUNNER_TEMP=str(root.parent),
                                  PATH=str(Path(sys.executable).parent) + os.pathsep + os.defpath))
    output = run.stdout + run.stderr
    assert "governed range checked" in output and "cumulative Python safety" in output
    assert "wrong runner" not in output and "contracts and amendments must be arrays" in output
    assert run.returncode != 0


@pytest.mark.parametrize("case", ["trial", "diverged"])
def test_r1_milestone_replay_policy(review_project, case):
    """F6. Use the actual numbered writer and native replay in addition to the roadmap path."""
    p = review_project(governed=False)
    def index_input(p):
        verify_entry_fixture(p.root, p.plugin / "skills/components/scripts", workflow="milestone",
                             component="reader.input", positive="read input")

    notes, checks, _ = native.verified_candidate(p, change=index_input)
    private = capture_fixture.fixture_driver(p)
    native.verified_record(p, notes, checks, native.attest(p, private))
    if case == "trial":
        put(p.root, POLICY, {"version": 1})
    save(p.root)
    if case == "trial":
        refused(cli(p.root, CHECK, "--range", "HEAD^..HEAD"), "trial adoption separately")
    else:
        git(p.root, "switch", "main")
        put(p.root, POLICY, {"version": 1})
        git(p.root, "update-ref", "refs/remotes/origin/main", save(p.root))
        git(p.root, "switch", "topic/work")
        refused(cli(p.root, CHECK, "--range", "origin/main..HEAD"), "cannot remove")
    result = cli(p.root, p.plugin / "skills/process-phase/scripts/phase_tool.py", "--format", "json",
                 "milestone", "complete", "--name", "reader", "--phase", "phase-1", "--harness", "codex")
    assert result.returncode == 1
    assert json.loads(result.stdout)["error"]["code"] in {"STALE_VERIFICATION", "BAD_VERIFICATION"}


def test_pr152_governed_release_renewal(tmp_path):
    root, package, args, *_ = procedural(tmp_path.resolve(), phase=True)
    gate = review_gate(package)
    choices_file = root / CHOICE_FILE
    old = json.loads(choices_file.read_bytes())
    old["acknowledgements"][0]["release"] = "0.2.9"
    put(root, CHOICE_FILE, old)
    save(root)
    git(root, "branch", "-f", "target", "HEAD")
    proposal = put(root.parent, "proposal.json", {"version": 1, "choices": []})
    resolver = gate.with_name("feature_choices.py")
    options = ["--workflow", "phase", "--client", "claude", "--target", "target",
               "--release-root", package, "--proposal", proposal]
    preview = json.loads(ok(cli(root, resolver, "preview", *options)))
    ok(cli(root, resolver, "apply", *options, "--approve", preview["preview_sha256"]))
    git(root, "add", CHOICE_FILE)
    ok(cli(root, CHECK, "--staged"))
    save(root)
    ok(cli(root, gate, "pr", "--range", "target..HEAD"))
    ok(cli(root, gate, "enter", *args))
    updated = json.loads(choices_file.read_bytes())
    updated["choices"][0]["date"] = "2025-03-01"
    put(root, CHOICE_FILE, updated)
    save(root)
    ok(cli(root, gate, "verify", "--range", "target..HEAD"))
    for edit in ("decision", "release", "provider", "remove", "requirement", "backdate"):
        doc = json.loads(json.dumps(updated))
        choice = doc["choices"][0]
        if edit == "remove":
            doc["choices"].pop()
        elif edit == "release":
            doc["acknowledgements"][0]["release"] = "0.2.10"
        elif edit == "provider":
            doc["acknowledgements"][0]["provider"] = "dvtm"
        elif edit == "requirement":
            choice["requirement"] = True
        elif edit == "backdate":
            choice["date"] = "2025-01-01"
        else:
            choice["decision"] = "decline" if choice["decision"] == "enable" else "enable"
        put(root, CHOICE_FILE, doc)
        git(root, "add", CHOICE_FILE)
        refused(cli(root, CHECK, "--staged"), "protected")
        git(root, "restore", "--staged", "--worktree", CHOICE_FILE)


def test_pr152_exception_marker(tmp_path):
    root, package, args, *_ = procedural(tmp_path.resolve(), phase=True)
    gate = review_gate(package)
    git(root, "config", "core.hooksPath", "missing")
    for marker in ("01.", "01.1", "01suffix", "01 and hook-exception 02"):
        hook_row(SimpleNamespace(root=root), "Allow hook-exception " + marker)
        save(root)
        outcome = cli(root, gate, "enter", *args, "--exception", "DEC-002")
        assert outcome.returncode == (0 if marker == "01." else 1), outcome.stderr


def test_pr152_roadmap_section_boundary(tmp_path):
    root, package, *_ = procedural(tmp_path.resolve(), phase=True)
    gate = review_gate(package)
    path = ".planning/ROADMAP.md"
    put(root, path, "## Phase 01: Read\n- **Status:** planned\n## Notes\n- **Status:** complete\n")
    save(root)
    ok(cli(root, gate, "verify", "--range", "HEAD^..HEAD"))
    put(root, path, "## Notes\n## Phase 01: Read\n- **Status:** complete\n")
    save(root)
    refused(cli(root, gate, "verify", "--range", "HEAD^..HEAD"), "attestation")
