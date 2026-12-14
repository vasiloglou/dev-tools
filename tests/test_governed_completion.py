"""Phase 4 live entry and handwritten completion, in disposable Git projects."""

from hashlib import sha256
import json
from pathlib import Path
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
from test_consumer_audit import git, isolated
from test_tools import ProgressProject, VERIFICATION, git_in
from test_usage_capture import CAPTURE
import test_usage_capture as capture_fixture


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


@pytest.fixture(scope="module", params=[False, True], ids=["legacy", "governed"])
def handwritten(tmp_path_factory, request):
    """One record, judged by the staged hook, independent range reader and native verifier."""
    home = tmp_path_factory.mktemp("handwritten").resolve()
    env = dict(isolated(home), TMPDIR=str(home))
    governed = request.param
    # ProgressProject's Git helpers inherit the process environment.
    with patch.dict(os.environ, env, clear=True):
        project = HookedProject(home, "dvtm", "milestone")
        repo = project.root
        subprocess.run([sys.executable, "-B", INSTALL, "--root", repo], cwd=repo,
                       check=True, capture_output=True)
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
    for change in ("phase-1", "thread-a"):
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
    ok(cli(root, package / "skills/components/scripts/components_index.py", "--root", root, "write"))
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
    evidence = next(clone.rglob("verification.json"))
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
        p = HookedProject(home, "dvtm", "milestone")
        root = p.root
        ok(cli(root, INSTALL, "--root", root))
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
        p = HookedProject(home, "dvtm", workflow)
        root = p.root
        ok(cli(root, p.plugin / "skills/commit-checks/scripts/install.py", "--root", root))
        governance(root, p.plugin, workflow)
        put(root, ".devtools/components_index.settings.json",
            dict(package_dir="src", import_prefix="reader", docs_dir="guide/catalog"))
        put(root, "src/reader.py", '"""Reader."""\n')
        put(root, "guide/catalog/COMPONENTS.md", "# Components\n\n### reader.input\n- does: Read input\n"
            "- verbs: read input\n- status: canonical\n- modules: src/reader.py\n")
        ok(cli(root, p.plugin / "skills/components/scripts/components_index.py", "--root", root, "write"))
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
