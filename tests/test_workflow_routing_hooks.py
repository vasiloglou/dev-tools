"""Approved Gate B corpus. Native model turns are collected separately."""
import hashlib
import json
import math
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

from test_workflow_routing_setup import (
    ENTRY, PLUGIN_ENTRY, check_exit, install, project, setup, snapshot, write,
)

HOOK = ".devtools/workflow-routing/prompt.py"
RECEIPT = ".devtools/workflow-routing/hooks.json"
FILES = {"codex": ".codex/hooks.json", "claude": ".claude/settings.json"}
EVENT = "UserPromptSubmit"
OTHER = {"type": "command", "command": "printf 'unrelated hook'"}


def groups(repo, harness):
    return json.loads((repo / FILES[harness]).read_bytes())["hooks"][EVENT]


def command(repo, harness):
    matches = [
        handler["command"] for group in groups(repo, harness) for handler in group["hooks"]
        if HOOK in handler.get("command", "")
    ]
    assert len(matches) == 1
    return matches[0]


def git(repo, *args):
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def commit(repo, subject, record=None):
    git(repo, "add", "--all")
    message = ["-m", subject]
    if record:
        message.extend(["-m", "Record: " + record])
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "-q", "--allow-empty", *message)


def callback(repo, harness="codex", *, cwd=None, event=None, shell=False):
    cwd = cwd or repo
    if event is None:
        event = {"cwd": str(cwd), "hook_event_name": EVENT, "prompt": "PRIVATE-PROMPT-CANARY"}
    argv = command(repo, harness) if shell else [sys.executable, "-I", "-B", str(repo / HOOK), harness]
    message = event if isinstance(event, str) else json.dumps(event)
    result = subprocess.run(argv, shell=shell, cwd=cwd, input=message, text=True,
                            capture_output=True, timeout=2.5)
    check_exit(result, 0)
    assert result.stderr == ""
    return result.stdout


def facts(output):
    assert len(output.encode()) <= 2048
    envelope = json.loads(output)
    assert set(envelope) == {"hookSpecificOutput"}
    payload = envelope["hookSpecificOutput"]
    assert set(payload) == {"hookEventName", "additionalContext"}
    assert payload["hookEventName"] == EVENT
    context = json.loads(payload["additionalContext"])
    assert context["source"] == "dev-tools/workflow-routing"
    return context


def roadmap(repo):
    write(repo, ".planning/STATE.md", '---\ncurrent_phase: "01"\nphase_status: context_approved\n---\nPRIVATE-PLAN-CANARY\n')
    write(repo, ".planning/ROADMAP.md", "## Phase 1: PRIVATE-PLAN-CANARY\n- **Status:** context_approved\n")


@pytest.mark.parametrize("routes", [
    ("plugin", "plugin"), ("sync", "sync"), ("plugin", "sync"),
    ("sync", "plugin"), ("plugin", "disabled"), ("disabled", "sync"),
])
def test_b1_install_preview_and_byte_stable_reapply(project, install, routes):
    args, _ = install("phase", *routes)
    before = snapshot(project)
    check_exit(setup(project, "preview", *args), 0)
    assert snapshot(project) == before
    check_exit(setup(project, "apply", *args), 0)
    for harness, delivery in zip(FILES, routes, strict=True):
        if delivery == "disabled":
            assert not (project / FILES[harness]).exists()
        else:
            assert len(groups(project, harness)) == 1
            installed = command(project, harness)
            assert str(project) not in installed
            assert "plugins/cache" not in installed
    assert (project / HOOK).is_file()
    before = snapshot(project)
    output = setup(project, "apply", *args)
    check_exit(output, 0)
    assert "update " not in output.stdout
    assert snapshot(project) == before


@pytest.mark.parametrize("variant", ["edited", "duplicate", "invalid", "invalid_json", "redirected", "drift"])
def test_b2_conflicts_are_read_only(project, install, tmp_path, variant):
    args, _ = install("phase", "plugin", "plugin")
    check_exit(setup(project, "apply", *args), 0)
    path = project / FILES["claude"]
    if variant == "drift":
        (project / HOOK).write_text("# adopter change\n")
    elif variant == "redirected":
        path.rename(tmp_path / "outside.json")
        path.symlink_to(tmp_path / "outside.json")
    elif variant == "invalid":
        path.write_text('{"hooks":{"Stop":false}}')
    elif variant == "invalid_json":
        path.write_text('{"hooks":{},"settings":NaN}')
    else:
        data = json.loads(path.read_text())
        rules = data["hooks"][EVENT]
        if variant == "edited":
            rules[0]["hooks"][0]["timeout"] = 10
        else:
            rules.append(rules[0])
        path.write_text(json.dumps(data))
    before = snapshot(project)
    result = setup(project, "apply", *args)
    assert result.returncode in (1, 2), result.stdout
    assert FILES["claude"] in result.stderr or HOOK in result.stderr
    assert snapshot(project) == before


def test_b2_preserves_existing_and_disabled_handlers(project, install):
    args, _ = install("phase", "plugin", "sync")
    initial = {"hooks": {EVENT: [{"hooks": [OTHER]}], "Stop": [{"hooks": [OTHER]}]}, "extra": ["keep"]}
    for path in FILES.values():
        write(project, path, json.dumps(initial))
    check_exit(setup(project, "apply", *args), 0)
    for harness, path in FILES.items():
        current = json.loads((project / path).read_bytes())
        assert current["hooks"][EVENT][0] == initial["hooks"][EVENT][0]
        assert current["hooks"]["Stop"] == initial["hooks"]["Stop"]
        assert current["extra"] == initial["extra"]
        command(project, harness)
    codex = (project / FILES["codex"]).read_bytes()
    synced = project / ".claude/skills/workflow-routing/scripts/setup.py"
    check_exit(setup(project, "apply", *args, "--claude", "disabled", entry=synced), 0)
    assert json.loads((project / FILES["claude"]).read_bytes()) == initial
    assert (project / FILES["codex"]).read_bytes() == codex


def test_b2_disabling_last_harness_removes_its_owned_entry(project, install):
    args, roots = install("phase", "plugin", "disabled")
    entry = Path(roots[1]) / PLUGIN_ENTRY
    initial = {"hooks": {"Stop": [{"hooks": [OTHER]}]}}
    path = write(project, FILES["codex"], json.dumps(initial))
    check_exit(setup(project, "apply", *args), 0)
    disable = ("--workflow", "phase", "--codex", "disabled")
    check_exit(setup(project, "apply", *disable, entry=entry), 0)
    assert json.loads(path.read_bytes()) == initial
    assert callback(project) == ""
    before = snapshot(project)
    check_exit(setup(project, "apply", *disable, entry=entry), 0)
    check_exit(setup(project, "doctor"), 0)
    assert snapshot(project) == before


@pytest.mark.parametrize("legacy_delivery", ["project", "versioned"])
def test_b3_receipt_bound_upgrade_preserves_lookalike(project, install, tmp_path, legacy_delivery):
    args, _ = install("phase", "plugin", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    receipt = project / RECEIPT
    managed = project / FILES["codex"]
    state, settings = (json.loads(path.read_bytes()) for path in (receipt, managed))
    group, = settings["hooks"][EVENT]
    prior = tmp_path / "cache/dvt/dvtp/0.1.89/skills/workflow-routing/scripts/prompt.py"
    path = HOOK if legacy_delivery == "project" else shlex.quote(str(prior))
    stale = f"python3 -I -B {path} codex"
    group["hooks"][0]["command"] = stale
    state["current"]["handlers"]["codex"] = group
    lookalike = {"hooks": [{"type": "command", "command": stale + " --adopter-option"}]}
    settings["hooks"][EVENT].insert(0, lookalike)
    receipt.write_text(json.dumps(state))
    managed.write_text(json.dumps(settings))
    check_exit(setup(project, "apply", *args), 0)
    assert groups(project, "codex")[0] == lookalike
    assert groups(project, "codex")[1]["hooks"][0]["command"] != stale
    before = snapshot(project)
    check_exit(setup(project, "apply", *args), 0)
    assert snapshot(project) == before


def test_b3_interrupted_handler_write_reconverges(project, install):
    args, roots = install("phase", "plugin", "plugin")
    interrupt = """
import os, runpy, sys
from pathlib import Path
replace = os.replace
def fail(source, target):
    if Path(target).parts[-2:] == (".claude", "settings.json"):
        raise OSError("fixture interruption before Claude handler write")
    return replace(source, target)
os.replace = fail
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
"""
    attempt = subprocess.run([sys.executable, "-c", interrupt, str(Path(roots[1]) / PLUGIN_ENTRY), "apply", "--project",
                              str(project), *args], cwd=project, text=True, capture_output=True)
    assert attempt.returncode == 2 and "fixture interruption" in attempt.stderr
    check_exit(setup(project, "apply", *args), 0)
    for harness in FILES:
        command(project, harness)


def test_b4_relocatable_command_and_actionable_doctor(project, install, tmp_path):
    args, roots = install("phase", "plugin", "plugin")
    check_exit(setup(project, "apply", *args), 0)
    roadmap(project)
    commit(project, "Fixture setup")
    clone = tmp_path / "fresh clone"
    git(tmp_path, "clone", "-q", str(project), str(clone))
    moved = project.rename(tmp_path / "moved checkout")
    for checkout in (clone, moved):
        folder = checkout / "nested"
        folder.mkdir()
        for harness in FILES:
            assert facts(callback(checkout, harness, cwd=folder, shell=True))["phase"] == "01"
        report = setup(checkout, "doctor", *roots)
        check_exit(report, 0)
        for token in ("/hooks", "restart", "execution"):
            assert token in report.stdout
    (clone / HOOK).unlink()
    result = setup(clone, "doctor", *roots)
    check_exit(result, 1)
    assert HOOK in result.stderr and "apply" in result.stderr
    shutil.rmtree(roots[1])
    result = setup(moved, "doctor", *roots, entry=Path(roots[3]) / PLUGIN_ENTRY)
    assert result.returncode != 0 and "plugin" in result.stderr


@pytest.mark.parametrize("variant", ["active", "missing", "conflicting", "ambiguous", "sibling"])
def test_b5_roadmap_binds_state_to_worktree(project, install, tmp_path, variant):
    args, _ = install("phase", "sync", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    roadmap(project)
    if variant == "missing":
        (project / ".planning/STATE.md").unlink()
    elif variant == "conflicting":
        write(project, ".planning/ROADMAP.md", "## Phase 2: Other\n- **Status:** not_started\n")
    elif variant == "ambiguous":
        path = project / ".planning/STATE.md"
        path.write_text(path.read_text().replace("---\nPRIVATE", 'current_phase: "02"\n---\nPRIVATE'))
    elif variant == "sibling":
        commit(project, "Fixture setup")
        sibling = tmp_path / "sibling"
        git(project, "worktree", "add", "-q", "-b", "sibling", str(sibling))
        write(sibling, ".planning/STATE.md", "---\ncurrent_phase: 02\nphase_status: not_started\n---\n")
        write(sibling, ".planning/ROADMAP.md", "## Phase 2: Other\n- **Status:** not_started\n")
        assert facts(callback(sibling))["phase"] == "02"
        assert callback(project, event={"cwd": str(sibling), "hook_event_name": EVENT, "prompt": ""}) == ""
    context = facts(callback(project))
    assert context["workflow"] == "phase"
    assert context["phase"] == ("01" if variant in ("active", "sibling") else "unknown")
    assert context["gate"] == ("context_approved" if variant in ("active", "sibling") else "unknown")


@pytest.mark.parametrize("variant", [
    "bound", "inline", "comment", "list_hash", "brackets", "bad_list", "empty_list", "quoted_hash",
    "missing", "stale", "duplicate", "scope", "edited", "prose", 'gate: ""', "gate: ''", 'gates: ""', "gates: ''",
])
def test_b5_milestone_revision_and_scope(project, install, variant):
    args, _ = install("milestone", "plugin", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    record = ".planning/milestones/example/013-phase-2.md"
    write(project, record, "---\nmilestone: example\nstation: phase-2\nscope: phase-2\n"
          "gate:\n  command: 'fixture'\n  exit: 0\n---\nPRIVATE-PLAN-CANARY\n")
    if variant.startswith(("gate:", "gates:")):
        write(project, record, (project / record).read_text().split("gate:")[0] + variant + "\n---\n")
    if variant in ("comment", "quoted_hash"):
        gate = "gate: # note" if variant == "comment" else "gate: '# note' # comment"
        write(project, record, (project / record).read_text().replace("gate:", gate))
    lists = {"list_hash": '["Gate #1"] # note', "brackets": '["Gate [1]"]',
             "bad_list": "[A # comment]", "empty_list": "[ ]"}
    if variant in lists:
        write(project, record, (project / record).read_text().split("gate:")[0]
              + "gates: " + lists[variant] + "\n---\n")
    if variant == "inline":
        write(project, record, (project / record).read_text().split("gate:")[0] + "gates: [A]\n---\n")
    if variant == "duplicate":
        write(project, record.replace("013", "014"), (project / record).read_text())
    subject = "feat(phase-1): fixture" if variant == "scope" else "feat(phase-2): fixture"
    commit(project, subject, record if variant not in ("missing", "prose") else None)
    if variant == "stale":
        commit(project, "chore: advance")
    elif variant == "edited":
        (project / record).write_text("Approved in prose\n")
    context = facts(callback(project))
    assert context["workflow"] == "milestone"
    assert context["phase"] == ("phase-2" if variant in ("bound", "inline", "comment", "list_hash", "brackets") else "unknown")
    assert context["gate"] == ("recorded" if variant in ("bound", "inline", "comment", "list_hash", "brackets") else "unknown")
    if variant in ("bound", "inline", "comment", "list_hash", "brackets"):
        assert context["milestone"] == "example"
        assert context["revision"] == git(project, "rev-parse", "HEAD")


def test_b6_event_and_opt_out_isolation(project, install, tmp_path):
    args, _ = install("phase", "plugin", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    roadmap(project)
    before = snapshot(project)
    malformed = ["{}", "{", "[]", {"cwd": str(project), "hook_event_name": "Stop", "prompt": ""},
                 {"cwd": str(project), "hook_event_name": EVENT, "prompt": []}]
    for event in malformed:
        assert callback(project, event=event) == ""
    assert callback(project, "claude") == ""
    assert "CANARY" not in callback(project)
    assert snapshot(project) == before
    unrelated = tmp_path / "unrelated"
    unrelated.mkdir()
    git(unrelated, "init", "-q")
    shutil.copytree(project / Path(HOOK).parent, unrelated / Path(HOOK).parent)
    assert callback(unrelated) == ""
    # An in-flight command or copied companion cannot lend its configuration to another root.
    assert callback(project, cwd=unrelated) == ""


def test_b7_bounded_output_and_latency(project, install):
    args, _ = install("phase", "plugin", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    roadmap(project)
    fixture_digest = hashlib.sha256(
        (project / ".planning/STATE.md").read_bytes() + (project / ".planning/ROADMAP.md").read_bytes()
    ).hexdigest()
    readings = []
    for _ in range(20):
        started = time.monotonic()
        output = callback(project, shell=True)
        readings.append(time.monotonic() - started)
        assert facts(output)["phase"] == "01"
    p95 = sorted(readings)[math.ceil(0.95 * len(readings)) - 1]
    print(json.dumps({"fixture_sha256": fixture_digest, "python": sys.version.split()[0],
                      "platform": sys.platform, "command": command(project, "codex"),
                      "seconds": readings, "p95": p95}))
    assert p95 <= 1.0
    assert max(readings) <= 2.0


def test_b8_smoke_grader_rejects_fabricated_or_misbinding():
    from workflow_routing.run_hook_smoke import grade

    valid = {"case": "opted-in", "native_hook_starts": 1, "routing_results": 1,
             "coexisting_results": 1, "submit_hook_starts": 2, "before_model": True, "exit": 0,
             "worktree_matches": True, "context_matches": True}
    assert grade(valid)
    for name, wrong in [("native_hook_starts", 0), ("routing_results", 0), ("routing_results", 2),
                        ("coexisting_results", 0), ("before_model", False),
                        ("worktree_matches", False), ("context_matches", False), ("exit", 1)]:
        assert not grade({**valid, name: wrong})
    assert not grade({"model_response": "All hooks ran successfully"})
    unrelated = {**valid, "case": "unrelated", "routing_results": 0, "native_hook_starts": 0, "submit_hook_starts": 1}
    assert grade(unrelated)
    assert not grade({**unrelated, "routing_results": 1})


def test_pr135_quoted_frontmatter():
    import runpy
    parse = runpy.run_path(str(ENTRY.with_name("prompt.py")))["frontmatter"]
    raw = "---\nphase_branch: 'feat/bob''s' # note\nphase_status: \"plan_approved\"#junk\n---\n"
    result = parse(raw, {"phase_branch", "phase_status"})
    assert result["phase_branch"] == "feat/bob's"
    assert result["phase_status"] != "plan_approved"


@pytest.mark.parametrize("metadata,active", [
    (r'phase_branch: "phase\/01"', True),
    ('phase_branch: primary\nregistered_branches: {"01":["phase/01"]} # ok', True),
    ('phase_branch: primary\nregistered_branches: {"01":["phase/01"]}#junk', False),
    ('phase_branch: primary\nregistered_branches: "{\\"01\\":[\\"phase/01\\"]}"#junk', False),
    ("phase_branch: primary\nregistered_branches: '{" + '"01":["phase/01"]' + "} # junk'", False),
])
def test_pr135_branch_comments(project, metadata, active):
    import runpy
    git(project, "switch", "-c", "phase/01")
    write(project, ".planning/ROADMAP.md", "## Phase 1: Example\n- **Status:** context_approved\n")
    write(project, ".planning/STATE.md", "---\ncurrent_phase: 01\nphase_status: context_approved\n"
          + metadata + "\n---\n")
    reader = runpy.run_path(str(ENTRY.with_name("prompt.py")))["roadmap_facts"]
    assert (reader(project, Path(".planning"))[0] == "01") is active


@pytest.mark.parametrize("current_phase,checked_out,primary,registered,expected", [
    ("01", "phase/01-setup", "phase/01-setup", None, ("01", "context_approved")),
    ("02", "phase/01-setup", "phase/01-setup", None, ("unknown", "unknown")),
    ("02", "legacy-primary", "legacy-primary", None, ("02", "context_approved")),
    ("02", "other-branch", "legacy-primary", None, ("unknown", "unknown")),
    ("02", "work/alias", "phase/01-setup", '{"02":["work/alias"]}', ("02", "context_approved")),
    ("02", "phase/01-setup", "phase/01-setup", '{"02":["work/alias"]}', ("unknown", "unknown")),
    ("02", "phase/01-setup", "phase/01-setup", '{"02":["phase/01-setup"]}', ("02", "context_approved")),
    ("01.1", "phase/01.1-nested", "phase/01.1-nested", None, ("01.1", "context_approved")),
    ("01.1", "phase/01-parent", "phase/01-parent", None, ("unknown", "unknown")),
    ("01", "phase/01.1-nested", "phase/01.1-nested", None, ("unknown", "unknown")),
    ("02", "phase/\uff11\uff13.\uff19-old", "phase/\uff11\uff13.\uff19-old", None, ("unknown", "unknown")),
    ("02", "phase/\u00b2\u00b2-alias", "phase/\u00b2\u00b2-alias", None, ("02", "context_approved")),
    ("01", "phase/01-setup", "phase/01-setup", "", ("01", "context_approved")),
    ("01", "phase/01-setup", "phase/01-setup", "# note", ("01", "context_approved")),
    ("01", "phase/01-setup", "phase/01-setup", "null", ("01", "context_approved")),
    ("01", "phase/01-setup", "phase/01-setup", "null # note", ("01", "context_approved")),
    ("01", "phase/01-setup", "phase/01-setup", "[]", ("01", "context_approved")),
    ("01", "phase/01-setup", "phase/01-setup", "[ ] # note", ("01", "context_approved")),
    ("01", "phase/01-setup", "phase/01-setup", "{}", ("01", "context_approved")),
    ("01", "phase/01-setup", "phase/01-setup", "{} # note", ("01", "context_approved")),
    ("02", "phase/01-setup", "phase/01-setup", "", ("unknown", "unknown")),
    ("02", "phase/01-setup", "phase/01-setup", "# note", ("unknown", "unknown")),
    ("02", "phase/01-setup", "phase/01-setup", "null", ("unknown", "unknown")),
    ("02", "phase/01-setup", "phase/01-setup", "[]", ("unknown", "unknown")),
    ("02", "phase/01-setup", "phase/01-setup", "[] # note", ("unknown", "unknown")),
    ("02", "phase/01-setup", "phase/01-setup", "{}", ("unknown", "unknown")),
    ("02", "phase/01-setup", "phase/01-setup", "{} # note", ("unknown", "unknown")),
    ("01", "phase/01-setup", "phase/01-setup", "false", ("unknown", "unknown")),
    ("01", "phase/01-setup", "phase/01-setup", "0", ("unknown", "unknown")),
    ("01", "phase/01-setup", "phase/01-setup", '""', ("unknown", "unknown")),
    ("01", "phase/01-setup", "phase/01-setup", '["phase/01-setup"]', ("unknown", "unknown")),
    ("01", "phase/01-setup", "phase/01-setup", "null trailing", ("unknown", "unknown")),
    ("01", "phase/01-setup", "phase/01-setup", "[] trailing", ("unknown", "unknown")),
    ("01", "phase/01-setup", "phase/01-setup", "{bad", ("unknown", "unknown")),
    ("01", "phase/01-setup", "phase/01-setup", '{"01":"bad"}', ("unknown", "unknown")),
    ("01", "phase/01-setup", "phase/01-setup", '{"01":["phase/01-setup",""]}', ("unknown", "unknown")),
    ("01", "phase/01-setup", "phase/01-setup", '{"02":[123]}', ("unknown", "unknown")),
    ("01", "\u2003phase/01-setup", "phase/01-setup", None, ("unknown", "unknown")),
    ("01", "phase/01-setup\u2003", "phase/01-setup", None, ("unknown", "unknown")),
    ("01", "\u00a0phase/01-setup", "phase/01-setup", None, ("unknown", "unknown")),
    ("01", "phase/01-setup\u00a0", "phase/01-setup", None, ("unknown", "unknown")),
    ("02", "\u2003work/alias", "phase/01-setup", '{"02":["work/alias"]}', ("unknown", "unknown")),
    ("02", "work/alias\u00a0", "phase/01-setup", '{"02":["work/alias"]}', ("unknown", "unknown")),
    ("02", "\u2003work/alias", "phase/01-setup", '{"02":["\u2003work/alias"]}', ("02", "context_approved")),
    ("02", "work/alias\u2003", "phase/01-setup", '{"02":["work/alias\u2003"]}', ("02", "context_approved")),
    ("02", "\u00a0work/alias", "phase/01-setup", '{"02":["\u00a0work/alias"]}', ("02", "context_approved")),
    ("02", "work/alias\u00a0", "phase/01-setup", '{"02":["work/alias\u00a0"]}', ("02", "context_approved")),
    ("01", "\u2003phase/01-setup", "\u2003phase/01-setup", None, ("01", "context_approved")),
    ("01", "phase/01-setup\u2003", "phase/01-setup\u2003", None, ("01", "context_approved")),
    ("01", "\u00a0phase/01-setup", "\u00a0phase/01-setup", None, ("01", "context_approved")),
    ("01", "phase/01-setup\u00a0", "phase/01-setup\u00a0", None, ("01", "context_approved")),
    ("01", "phase/01-setup", "\u2003phase/01-setup", None, ("unknown", "unknown")),
    ("01", "phase/01-setup", "phase/01-setup\u2003", None, ("unknown", "unknown")),
    ("01", "phase/01-setup", "\u00a0phase/01-setup", None, ("unknown", "unknown")),
    ("01", "phase/01-setup", "phase/01-setup\u00a0", None, ("unknown", "unknown")),
    ("01", "work/alias", None, '{"01":["work/alias"]}', ("01", "context_approved")),
    ("01", "other-branch", None, '{"01":["work/alias"]}', ("unknown", "unknown")),
    ("01", "work/alias", "", '{"01":["work/alias"]}', ("01", "context_approved")),
    ("01", "other-branch", "", '{"01":["work/alias"]}', ("unknown", "unknown")),
    ("01", "work/alias", None, '{"02":["work/alias"]}', ("unknown", "unknown")),
    ("01", "work/alias", "", '{"02":["work/alias"]}', ("unknown", "unknown")),
    ("01", "other-branch", None, "{bad", ("unknown", "unknown")),
    ("01", "other-branch", "", "{bad", ("unknown", "unknown")),
    ("01", "other-branch", None, '{"01":"bad"}', ("unknown", "unknown")),
    ("01", "other-branch", None, None, ("01", "context_approved")),
    ("01", "other-branch", "", None, ("01", "context_approved")),
    ("01", "other-branch", None, "", ("01", "context_approved")),
    ("01", "other-branch", None, "{}", ("01", "context_approved")),
    ("01", "other-branch", None, "[]", ("01", "context_approved")),
    ("01", "other-branch", None, "null", ("01", "context_approved")),
    ("01", "other-branch", "", "{}", ("01", "context_approved")),
])
def test_primary_phase_ownership_and_registrations(
    project, current_phase, checked_out, primary, registered, expected,
):
    import runpy
    git(project, "switch", "-c", checked_out)
    write(project, ".planning/ROADMAP.md", f"## Phase {current_phase}: Example\n- **Status:** context_approved\n")
    lines = [
        "---",
        f"current_phase: {current_phase}",
        "phase_status: context_approved",
    ]
    if primary is not None:
        lines.append(f"phase_branch: {primary}")
    if registered is not None:
        lines.append(f"registered_branches: {registered}")
    lines.append("---\n")
    write(project, ".planning/STATE.md", "\n".join(lines))
    mod = runpy.run_path(str(ENTRY.with_name("prompt.py")))
    reader = mod["roadmap_facts"]
    assert reader(project, Path(".planning")) == expected
    assert reader(project, Path(".planning"), check_branch=False) == (current_phase, "context_approved")


@pytest.mark.parametrize("branch,prefix,expected", [
    ("phase/\uff11\uff13.\uff19-old", "phase/", "\uff11\uff13.\uff19"),
    ("phase/\u0661\u0662.\u0663-old", "phase/", "\u0661\u0662.\u0663"),
    ("phase/\uff10\uff11.\uff12.\uff13.\uff14-slug", "phase/", "\uff10\uff11.\uff12.\uff13.\uff14"),
    ("phase/\u00b2\u00b2-alias", "phase/", None),
    ("phase/\uff11-short", "phase/", None),
    ("phase/\uff11\uff12.\uff13.\uff14.\uff15.\uff16-too-deep", "phase/", None),
    ("phase/\uff11\uff12.-empty-segment", "phase/", None),
    ("phase/\uff11\uff12-\uff11", "phase/", None),
])
def test_phase_branch_owner_non_ascii_decimals(branch, prefix, expected):
    import runpy
    mod = runpy.run_path(str(ENTRY.with_name("prompt.py")))
    assert mod["phase_branch_owner"](branch, prefix) == expected


@pytest.mark.parametrize("settings_text,checked_out,primary,current_phase,expected", [
    (None, "phase/01-setup", "phase/01-setup", "02", ("unknown", "unknown")),
    ("{}", "phase/01-setup", "phase/01-setup", "02", ("unknown", "unknown")),
    ('{"branch_prefix":"work/"}', "work/01-setup", "work/01-setup", "02", ("unknown", "unknown")),
    ('{"branch_prefix":"work/"}', "work/02-setup", "work/02-setup", "02", ("02", "context_approved")),
    ('{"branch_prefix":"work/"}', "phase/01-setup", "phase/01-setup", "02", ("02", "context_approved")),
    ("{bad", "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ("[]", "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":"a/","branch_prefix":"b/"}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":123}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":""}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":"\u00a0phase/"}', "\u00a0phase/02-setup", "\u00a0phase/02-setup", "02", ("02", "context_approved")),
    ('{"branch_prefix":"\u00a0phase/"}', "\u00a0phase/01-setup", "\u00a0phase/01-setup", "02", ("unknown", "unknown")),
    ('{"branch_prefix":"phase\u00a0/"}', "phase\u00a0/02-setup", "phase\u00a0/02-setup", "02", ("02", "context_approved")),
    ('{"branch_prefix":"phase\u00a0/"}', "phase\u00a0/01-setup", "phase\u00a0/01-setup", "02", ("unknown", "unknown")),
    ('{"branch_prefix":"bad prefix/"}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":"bad..prefix/"}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":"bad//"}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":"/bad/"}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":"-bad/"}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":"bad~/"}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":"bad@{/"}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":"bad.lock/"}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":".bad/"}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
    ('{"branch_prefix":"bad\\t/"}', "phase/01-setup", "phase/01-setup", "01", ("unknown", "unknown")),
])
def test_branch_prefix_settings_worktree_and_committed(
    project, settings_text, checked_out, primary, current_phase, expected,
):
    import runpy
    git(project, "switch", "-c", checked_out)
    write(project, ".planning/ROADMAP.md", f"## Phase {current_phase}: Example\n- **Status:** context_approved\n")
    write(
        project,
        ".planning/STATE.md",
        f"---\ncurrent_phase: {current_phase}\nphase_status: context_approved\nphase_branch: {primary}\n---\n",
    )
    if settings_text is not None:
        write(project, ".devtools/phase_tool.settings.json", settings_text)
    git(project, "add", "-A")
    git(project, "commit", "-m", "state and settings")
    mod = runpy.run_path(str(ENTRY.with_name("prompt.py")))
    reader = mod["roadmap_facts"]
    commit_file = mod["commit_file"]
    committed = lambda checkout, path: commit_file(checkout, "HEAD", path)
    assert reader(project, Path(".planning")) == expected
    assert reader(project, Path(".planning"), committed) == expected
    assert reader(project, Path(".planning"), check_branch=False) == (current_phase, "context_approved")


def test_branch_prefix_settings_rejects_oversized_and_symlink(project):
    import runpy
    git(project, "switch", "-c", "phase/01-setup")
    write(project, ".planning/ROADMAP.md", "## Phase 1: Example\n- **Status:** context_approved\n")
    write(
        project,
        ".planning/STATE.md",
        "---\ncurrent_phase: 01\nphase_status: context_approved\nphase_branch: phase/01-setup\n---\n",
    )
    mod = runpy.run_path(str(ENTRY.with_name("prompt.py")))
    reader = mod["roadmap_facts"]
    commit_file = mod["commit_file"]
    committed = lambda checkout, path: commit_file(checkout, "HEAD", path)

    write(
        project,
        ".devtools/phase_tool.settings.json",
        '{"branch_prefix":"phase/","pad":"' + "x" * (mod["MAX_FILE"] + 1) + '"}',
    )
    git(project, "add", "-A")
    git(project, "commit", "-m", "oversized settings")
    assert reader(project, Path(".planning")) == ("unknown", "unknown")
    assert reader(project, Path(".planning"), committed) == ("unknown", "unknown")

    write(project, ".devtools/target.json", '{"branch_prefix":"phase/"}')
    settings = project / ".devtools" / "phase_tool.settings.json"
    settings.unlink()
    settings.symlink_to(project / ".devtools" / "target.json")
    git(project, "add", "-A")
    git(project, "commit", "-m", "symlink settings")
    assert reader(project, Path(".planning")) == ("unknown", "unknown")
    assert reader(project, Path(".planning"), committed) == ("unknown", "unknown")


@pytest.mark.parametrize("prefix,checked_out,primary,registered,current_phase,expected", [
    ("\u00a0phase/", "work/ordinary", None, '{"02":["work/ordinary"]}', "02", ("02", "context_approved")),
    ("\u00a0phase/", "work/unregistered", None, '{"02":["work/ordinary"]}', "02", ("unknown", "unknown")),
    ("\u00a0phase/", "\u00a0phase/ordinary", "\u00a0phase/ordinary", None, "02", ("02", "context_approved")),
    ("\u00a0phase/", "\u00a0phase/02-setup", "\u00a0phase/02-setup", None, "02", ("02", "context_approved")),
    ("\u00a0phase/", "\u00a0phase/01-setup", "\u00a0phase/01-setup", None, "02", ("unknown", "unknown")),
    ("phase\u00a0/", "work/ordinary", "", '{"02":["work/ordinary"]}', "02", ("02", "context_approved")),
    ("bad prefix/", "work/ordinary", None, '{"02":["work/ordinary"]}', "02", ("unknown", "unknown")),
])
def test_unicode_prefix_ordinary_registered_and_phase_branches(
    project, prefix, checked_out, primary, registered, current_phase, expected,
):
    import runpy
    git(project, "switch", "-c", checked_out)
    write(project, ".planning/ROADMAP.md", f"## Phase {current_phase}: Example\n- **Status:** context_approved\n")
    lines = [
        "---",
        f"current_phase: {current_phase}",
        "phase_status: context_approved",
    ]
    if primary is not None:
        lines.append(f"phase_branch: {primary}")
    if registered is not None:
        lines.append(f"registered_branches: {registered}")
    lines.append("---\n")
    write(project, ".planning/STATE.md", "\n".join(lines))
    write(project, ".devtools/phase_tool.settings.json", json.dumps({"branch_prefix": prefix}))
    git(project, "add", "-A")
    git(project, "commit", "-m", "unicode prefix and registrations")
    mod = runpy.run_path(str(ENTRY.with_name("prompt.py")))
    reader = mod["roadmap_facts"]
    commit_file = mod["commit_file"]
    committed = lambda checkout, path: commit_file(checkout, "HEAD", path)
    assert reader(project, Path(".planning")) == expected
    assert reader(project, Path(".planning"), committed) == expected
    assert reader(project, Path(".planning"), check_branch=False) == (current_phase, "context_approved")


@pytest.mark.parametrize("harness", FILES)
@pytest.mark.parametrize("provider", ("dvtp", "dvtm"))
def test_paired_callback(project, tmp_path, harness, provider):
    from test_workflow_routing_setup import SETTINGS, client_settings, paired_plugin, installed_setup

    client_settings(project, harness, dvtp=True, dvtm=True)
    plugin = paired_plugin(tmp_path, provider)
    other_name = "dvtm" if provider == "dvtp" else "dvtp"
    other = paired_plugin(tmp_path, other_name)
    check_exit(installed_setup(project, plugin, "apply", "--workflow", "phase", f"--{harness}", "plugin",
                               f"--{harness}-plugin-root", plugin, f"--{harness}-provider", provider), 0)
    roadmap(project)
    before = snapshot(tmp_path)
    assert len(groups(project, harness)) == 1
    assert facts(callback(project, harness, shell=True))["phase"] == "01"
    for delivery in (plugin, other):
        source = (delivery / PLUGIN_ENTRY).with_name("prompt.py")
        assert source.read_bytes() == (project / HOOK).read_bytes()
        result = subprocess.run([sys.executable, "-I", "-B", source, harness], cwd=project,
                                input=json.dumps({"hook_event_name": EVENT, "cwd": str(project), "prompt": ""}),
                                text=True, capture_output=True)
        check_exit(result, 0)
        assert result.stdout == result.stderr == ""
    assert snapshot(tmp_path) == before
    path = project / SETTINGS
    original = path.read_bytes()
    config = json.loads(original)
    config["providers"][harness] = other_name
    path.write_text(json.dumps(config))
    assert callback(project, harness) == ""
    before = snapshot(tmp_path)
    result = installed_setup(project, other, "apply", "--workflow", "phase", f"--{harness}-plugin-root", other)
    check_exit(result, 1)
    assert "receipt conflicts" in result.stderr
    assert snapshot(tmp_path) == before
    path.write_bytes(original)
    if harness == "claude":
        write(project, ".claude/settings.local.json", json.dumps({"enabledPlugins": {provider + "@dvt": False}}))
    else:
        client_settings(project, harness, **{provider: False, other_name: True})
    assert callback(project, harness) == ""


def test_paired_legacy_receipt(project, install):
    from test_workflow_routing_setup import client_settings, legacy_config

    args, roots = install("phase", "plugin", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    legacy_config(project)
    client_settings(project, "codex", dvtp=True)
    assert facts(callback(project))["workflow"] == "phase"
    before = snapshot(project)
    check_exit(setup(project, "doctor", *roots), 0)
    assert snapshot(project) == before
    client_settings(project, "codex", dvtp=True, dvtm=True)
    assert callback(project) == ""
    before = snapshot(project)
    result = setup(project, "apply", *args)
    check_exit(result, 1)
    assert "multiple enabled" in result.stderr
    assert snapshot(project) == before
    check_exit(setup(project, "apply", *args, "--codex-provider", "dvtp"), 0)
    assert facts(callback(project))["workflow"] == "phase"
    check_exit(setup(project, "doctor", *roots), 0)
    assert len(groups(project, "codex")) == 1


def partial_settings(project, harness, provider, *, disabled=False):
    from test_workflow_routing_setup import client_settings

    flags = {"dvtm" if provider == "dvtp" else "dvtp": True}
    if disabled:
        flags[provider] = False
    if harness == "codex":
        client_settings(project, harness, **flags)
    else:
        write(project, ".claude/settings.local.json",
              json.dumps({"enabledPlugins": {f"{key}@dvt": value for key, value in flags.items()}}))


@pytest.mark.parametrize("harness", FILES)
@pytest.mark.parametrize("legacy", (False, True))
def test_paired_partial_callback(project, tmp_path, harness, legacy):
    from test_workflow_routing_setup import installed_setup, legacy_config, paired_plugin

    selected = "dvtp" if legacy else "dvtm"
    plugin = paired_plugin(tmp_path, selected)
    roots = (f"--{harness}-plugin-root", plugin)
    options = ("--workflow", "phase", f"--{harness}", "plugin", *roots)
    check_exit(installed_setup(project, plugin, "apply", *options), 0)
    if legacy:
        legacy_config(project)
    roadmap(project)
    assert facts(callback(project, harness))["phase"] == "01"
    partial_settings(project, harness, selected)
    before = snapshot(tmp_path)
    assert facts(callback(project, harness))["phase"] == "01"
    check_exit(installed_setup(project, plugin, "resolve", "--harness", harness), 0)
    check_exit(installed_setup(project, plugin, "doctor", *roots), 0)
    assert snapshot(tmp_path) == before
    partial_settings(project, harness, selected, disabled=True)
    before = snapshot(tmp_path)
    assert callback(project, harness) == ""
    result = installed_setup(project, plugin, "apply", *options)
    check_exit(result, 1)
    assert result.stderr.strip() == f"{harness}: provider {selected} is disabled"
    assert snapshot(tmp_path) == before


@pytest.mark.parametrize("state,body,expected", [
    ('---\ncurrent_phase  : "01"\nphase_status\t: complete\n---\n',
     "## Phase 1: Work\n- **Status (phase):** complete\n",
     ("01", "complete")),
    ('---\n  current_phase: "01"\nphase_status: complete\n---\n',
     "## Phase 1: Work\n- **Status:** complete\n",
     ("unknown", "unknown")),
    ('---\ncurrent_phase: "01"\nphase_status: complete\n---\n',
     "## Phase 1: Work\n- **Status**: complete\n",
     ("unknown", "unknown")),
    ('---\ncurrent_phase: "01"\nphase_status: complete\n---\n',
     "## Phase 1: Work\n- **Status:** complete (qualifier)\n",
     ("unknown", "unknown")),
    ('---\ncurrent_phase: "01"\nphase_status: complete\n---\n',
     "## Phase 1: Work\n- **Status:** complete\n- **Status (phase):** complete\n",
     ("unknown", "unknown")),
])
def test_roadmap_syntax_and_ambiguity(project, install, state, body, expected):
    args, _ = install("phase", "sync", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    write(project, ".planning/STATE.md", state)
    write(project, ".planning/ROADMAP.md", body)
    context = facts(callback(project))
    assert (context["phase"], context["gate"]) == expected


def test_roadmap_file_limits(project, install):
    import runpy

    args, _ = install("phase", "sync", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    mod = runpy.run_path(str(project / HOOK))
    max_file = mod["MAX_FILE"]
    max_roadmap = mod["MAX_ROADMAP_FILE"]
    file_limit = mod["file_limit"]
    bounded_file = mod["bounded_file"]
    commit_file = mod["commit_file"]
    root = project.resolve()
    state_rel = Path(".planning/STATE.md")
    roadmap_rel = Path(".planning/ROADMAP.md")

    assert file_limit(roadmap_rel) == max_roadmap
    assert file_limit(state_rel) == max_file
    assert max_roadmap > max_file

    write(project, str(state_rel), '---\ncurrent_phase: "01"\nphase_status: complete\n---\n')
    large_roadmap = "## Phase 1: Work\n- **Status:** complete\n" + ("x" * max_file) + "\n"
    write(project, str(roadmap_rel), large_roadmap)
    commit(project, "Large roadmap")

    assert len(bounded_file(root, roadmap_rel)) == len(large_roadmap.encode())
    assert len(commit_file(root, "HEAD", roadmap_rel)) == len(large_roadmap.encode())
    context = facts(callback(project))
    assert (context["phase"], context["gate"]) == ("01", "complete")

    write(project, str(roadmap_rel), "x" * (max_roadmap + 1))
    with pytest.raises(ValueError):
        bounded_file(root, roadmap_rel)
    context = facts(callback(project))
    assert (context["phase"], context["gate"]) == ("unknown", "unknown")

    write(project, str(state_rel), "x" * (max_file + 1))
    commit(project, "Oversized files")
    with pytest.raises(ValueError):
        commit_file(root, "HEAD", roadmap_rel)
    with pytest.raises(ValueError):
        bounded_file(root, state_rel)
    with pytest.raises(ValueError):
        commit_file(root, "HEAD", state_rel)


@pytest.mark.parametrize(("planning", "delivery"), [(".planning", "plugin"), ("my plans", "sync")])
@pytest.mark.parametrize("correction_count", [1, 2])
def test_verified_close_resume(project, install, planning, delivery, correction_count):
    """Case A from the phase-1 corpus, with the plan §2 context at each revision."""
    args, _ = install("milestone", delivery, delivery, planning_dir=planning)
    check_exit(setup(project, "apply", *args), 0)
    assert json.loads((project / RECEIPT).read_bytes())["current"]["planning_dir"] == planning
    milestone = f"{planning}/milestones/demo"
    plan = f"{milestone}/notes/demo-plan.md"
    plan_file = write(project, plan, "# Demo plan\n\nDeliver the example in phase 1.\n")
    plan_digest = hashlib.sha256(plan_file.read_bytes()).hexdigest()
    write(project, "example.py", "enabled = False\n")
    commit(project, "Set up milestone routing and the demo plan")

    event = {"cwd": str(project), "hook_event_name": EVENT, "prompt": "resume"}
    unknown = {
        "source": "dev-tools/workflow-routing", "workflow": "milestone",
        "worktree": hashlib.sha256(bytes(project.resolve())).hexdigest()[:16],
        "phase": "unknown", "gate": "unknown",
    }

    def observe(expected):
        before = snapshot(project)
        head = git(project, "rev-parse", "HEAD")
        outputs = {client: callback(project, client, event=event, shell=True) for client in FILES}
        assert snapshot(project) == before
        assert git(project, "rev-parse", "HEAD") == head
        for client, output in outputs.items():
            actual = facts(output)
            assert actual == expected, (head, client, command(project, client), output)
            if "corrections" in expected.get("completion", {}):
                assert type(actual["completion"]["corrections"]["count"]) is int

    def record(number, scope, subject, gates_and_evidence, body):
        path = f"{milestone}/{number:03d}-{scope}.md"
        skill = "process-phase" if scope == "phase-1" else "process-milestone"
        write(project, path, f"---\nmilestone: demo\nstation: {scope}\nskill: {skill}\n"
              f"scope: {scope}\ndate: 2026-12-16\n{gates_and_evidence}---\n\n{body}\n")
        commit(project, f"docs({scope}): {subject}", path)
        return git(project, "rev-parse", "HEAD")

    gate = 'gate:\n  command: "git diff --check"\n  exit: 0\n'
    phase_revision = record(1, "phase-1", "record the phase", gate, "Phase 1 is complete.")
    observe({**unknown, "phase": "phase-1", "gate": "recorded",
             "milestone": "demo", "revision": phase_revision})

    record(2, "AB2", "record review status", gate, "review pending")
    observe(unknown)

    close_revision = record(
        3, "close", "record the owner-approved close",
        'gates:\n  - command: "git diff --check"\n    exit: 0\n'
        f'  - command: "ruling: owner approved {plan} sha256 {plan_digest}"\n'
        '    exit: "n/a -- ruling"\n'
        f"evidence:\n  - path: {plan}\n    sha256: {plan_digest}\n",
        "## Accepted residuals\n\nThe owner accepts the missing offline example.",
    )
    close_path = "milestones/demo/003-close.md"
    closed = {
        "milestone": "demo", "state": "closed", "record": close_path, "revision": close_revision,
        "residuals": {"count": "unknown", "source": close_path},
    }
    observe({**unknown, "completion": closed})

    original = f"{planning}/{close_path}"
    close_digest = hashlib.sha256((project / original).read_bytes()).hexdigest()
    citation = f"evidence:\n  - path: {original}\n    sha256: {close_digest}\n"
    corrections = [(4, "Clarify the close date.", "milestones/demo/004-close-records.md"),
                   (5, "Clarify the residual description.", "milestones/demo/005-close-records.md")]
    for count, (number, explanation, latest) in enumerate(corrections[:correction_count], start=1):
        record(number, "close-records", explanation, gate + citation, explanation)
        corrected = {**unknown, "completion": {**closed, "corrections": {"count": count, "latest": latest}}}
        observe(corrected)

    commit(project, "chore: empty maintenance commit")
    observe(corrected)
    if correction_count == 2:
        write(project, "example.py", "enabled = True\n")
        commit(project, "chore: update the example")
        observe(corrected)
        for number in range(3, 101):
            commit(project, f"chore: maintenance {number}")
        observe(corrected)



# Independent record-format fixtures for the close evidence and history corpus.
CLOSE_DIR = Path(".planning/milestones/demo")
CLOSE_PLAN = CLOSE_DIR / "notes/demo-plan.md"
CLOSE_FILE = CLOSE_DIR / "003-close.md"
FIRST = CLOSE_DIR / "001-phase-1.md"
PRIOR = CLOSE_DIR / "002-AB2.md"
AUDIT = Path("audit/check.txt")
CHECK_GATE = '  - command: "git diff --check"\n    exit: 0\n'


def record_text(directory, scope, gates, evidence, body):
    skill = "process-phase" if scope.startswith("phase-") else "process-milestone"
    return (f"---\nmilestone: {directory.name}\nstation: {scope}\nscope: {scope}\n"
            f"date: 2026-12-16\nskill: {skill}\ngates:\n{gates}{evidence}---\n\n{body}\n")


def file_sha(repo, path):
    return hashlib.sha256((repo / path).read_bytes()).hexdigest()


def citations(repo, paths):
    return "evidence:\n" + "".join(f"  - path: {path}\n    sha256: {file_sha(repo, path)}\n"
                                     for path in paths)


def close_text(repo, directory=CLOSE_DIR, extra=()):
    plan = directory / "notes" / f"{directory.name}-plan.md"
    ruling = (f'  - command: "ruling: owner approved {plan} sha256 {file_sha(repo, plan)}"\n'
              '    exit: "n/a -- ruling"\n')
    return record_text(directory, "close", CHECK_GATE + ruling, citations(repo, [plan, *extra]),
                       "PRIVATE-RECORD-CANARY\n\n## Accepted residuals\n\nPRIVATE-RESIDUAL-CANARY")


def commit_record(repo, path, content, subject=None, trailer=None):
    write(repo, path, content)
    scope = path.stem.split("-", 1)[1]
    commit(repo, subject or f"docs({scope}): record the outcome",
           path.as_posix() if trailer is None else trailer)
    return git(repo, "rev-parse", "HEAD")


def corrected(repo, number=4, original=CLOSE_FILE):
    path = original.with_name(f"{number:03d}-close-records.md")
    content = record_text(path.parent, "close-records", CHECK_GATE, citations(repo, [original]),
                          "Clarify the recorded date.")
    return path, content


def closed(revision, path=CLOSE_FILE, corrections=0):
    record = path.relative_to(".planning").as_posix()
    expected = {"milestone": path.parent.name, "state": "closed", "revision": revision,
                "record": record, "residuals": {"count": "unknown", "source": record}}
    if corrections:
        number = int(path.name[:3]) + corrections
        latest = path.with_name(f"{number:03d}-close-records.md").relative_to(".planning")
        expected["corrections"] = {"count": corrections, "latest": latest.as_posix()}
    return expected


def close_context(repo, completion=None, **fields):
    expected = {"source": "dev-tools/workflow-routing", "workflow": "milestone",
                "worktree": hashlib.sha256(bytes(repo.resolve())).hexdigest()[:16],
                "phase": "unknown", "gate": "unknown", **fields}
    if completion is not None:
        expected["completion"] = completion
    return expected


def observe_close(repo, completion=None, **fields):
    expected = close_context(repo, completion, **fields)
    before = snapshot(repo)
    head = git(repo, "rev-parse", "HEAD")
    event = json.dumps({"cwd": str(repo), "hook_event_name": EVENT, "prompt": "PRIVATE-PROMPT-CANARY"})
    outputs = []
    for client in FILES:
        result = subprocess.run(command(repo, client), shell=True, cwd=repo, input=event.encode(),
                                capture_output=True, timeout=2.5)
        assert (result.returncode, result.stderr) == (0, b"")
        assert result.stdout.endswith(b"\n") and b"CANARY" not in result.stdout
        assert facts(result.stdout.decode()) == expected, (client, head, result.stdout)
        outputs.append(result.stdout)
    assert outputs[0] == outputs[1]
    assert snapshot(repo) == before and git(repo, "rev-parse", "HEAD") == head


@pytest.fixture(scope="module")
def close_seed(tmp_path_factory):
    from test_workflow_routing_setup import ROOT

    repo = tmp_path_factory.mktemp("close-seed").resolve()
    git(repo, "init", "-q")
    write(repo, ".devtools/project.md", "# Adopter-owned workflow policy\n")
    plugin = ROOT / "plugins/dvtm"
    check_exit(setup(repo, "apply", "--workflow", "milestone", "--codex", "plugin",
                     "--claude", "plugin", "--codex-plugin-root", plugin, "--claude-plugin-root", plugin), 0)
    write(repo, CLOSE_PLAN, "# Demo plan\n\nDeliver the offline example.\n")
    write(repo, AUDIT, "checked\n")
    write(repo, ".gitignore", "*.scratch\n")
    commit(repo, "Configure milestone routing")
    for path, scope, body in ((FIRST, "phase-1", "Phase completed."), (PRIOR, "AB2", "review pending")):
        commit_record(repo, path, record_text(CLOSE_DIR, scope, CHECK_GATE, "", body))
    commit_record(repo, CLOSE_FILE, close_text(repo))
    return repo


@pytest.fixture
def close_repo(close_seed, tmp_path):
    repo = (tmp_path / "checkout").resolve()
    git(tmp_path, "clone", "--quiet", str(close_seed), str(repo))
    # commit-tree needs an identity too, on hosts without global Git settings.
    git(repo, "config", "user.name", "Fixture")
    git(repo, "config", "user.email", "fixture@example.invalid")
    return repo


@pytest.mark.parametrize("normalization", ["autocrlf", "attributes"])
def test_close_review_r2_archived_normalized_bytes(close_repo, normalization):
    repo = close_repo
    git(repo, "reset", "--hard", "HEAD^")
    git(repo, "config", "core.autocrlf", "false")
    path = CLOSE_DIR.parent / "earlier/notes/0.md"
    note = write(repo, path, "Note 0\n")
    if normalization == "attributes":
        write(repo, ".gitattributes", f"{path} text\n")
    commit(repo, "Archive an LF note")
    revision = commit_record(repo, CLOSE_FILE, close_text(repo))
    observe_close(repo, closed(revision))

    if normalization == "autocrlf":
        git(repo, "config", "core.autocrlf", "true")
    note.write_bytes(b"Note 0\r\n")
    git(repo, "add", "--", str(path))
    git(repo, "diff-index", "--cached", "--quiet", "HEAD", "--")
    git(repo, "diff-files", "--quiet", "--")
    assert subprocess.check_output(["git", "show", f"HEAD:{path}"], cwd=repo) == b"Note 0\n"
    assert note.read_bytes() == b"Note 0\r\n"
    observe_close(repo)


def test_close_review_r2_archived_symlink(close_repo):
    repo = close_repo
    git(repo, "reset", "--hard", "HEAD^")
    archive = CLOSE_DIR.parent / "earlier/notes"
    for name in ("original", "replacement"):
        write(repo, archive / name, "Same contents.\n")
    link = repo / archive / "ref"
    link.symlink_to("original")
    commit(repo, "Archive the reference")
    revision = commit_record(repo, CLOSE_FILE, close_text(repo))
    observe_close(repo, closed(revision))
    link.unlink()
    link.symlink_to("replacement")
    observe_close(repo)


@pytest.mark.parametrize(("body", "accepted"), [
    ("decision: revoked", False),
    ("Clarified the gate note for dvt-close.", True),
])
def test_close_review_r2_correction_decision(close_repo, body, accepted):
    repo = close_repo
    revision = git(repo, "rev-parse", "HEAD")
    path, content = corrected(repo)
    commit_record(repo, path, content + "\n" + body + "\n")
    observe_close(repo, closed(revision, corrections=1) if accepted else None)


@pytest.mark.parametrize(("path", "payload", "accepted"), [
    ("docs/demo-sweep.yaml", "question_sweep: {}\n", False),
    ("reports/build-verification.json", '{"tests": "passed"}\n', True),
])
def test_close_review_r2_external_citation(close_repo, path, payload, accepted):
    repo = close_repo
    git(repo, "reset", "--hard", "HEAD^")
    write(repo, path, payload)
    commit(repo, "Add the cited artifact")
    revision = commit_record(repo, CLOSE_FILE, close_text(repo, extra=[path]))
    observe_close(repo, closed(revision) if accepted else None)


@pytest.mark.parametrize("ruling_exit", ['"n/a -- ruling"', "0"])
def test_close_review_r2_original_ruling_only(close_repo, ruling_exit):
    repo = close_repo
    observe_close(repo, closed(git(repo, "rev-parse", "HEAD")))
    git(repo, "reset", "--hard", "HEAD^")
    content = close_text(repo).replace(CHECK_GATE, "").replace('"n/a -- ruling"', ruling_exit)
    commit_record(repo, CLOSE_FILE, content)
    observe_close(repo)


@pytest.mark.parametrize("separator", ["-", "\n"], ids=["quoted-path", "escaped-newline"])
def test_close_review_r2_quoted_citation(close_repo, separator):
    repo = close_repo
    git(repo, "reset", "--hard", "HEAD^")
    path = f"audit/value{separator}second-line"
    write(repo, path, "checked\n")
    commit(repo, "Add the audit result")
    content = close_text(repo, extra=[path]).replace(f"path: {path}\n", f"path: {json.dumps(path)}\n")
    revision = commit_record(repo, CLOSE_FILE, content)
    observe_close(repo, closed(revision) if separator == "-" else None)


@pytest.mark.parametrize(("count", "size"), [(257, 32), (33, 128 * 1024)],
                         ids=["historical-file-count", "historical-bytes"])
def test_close_review_unrelated_milestone_history(close_repo, count, size):
    repo = close_repo
    git(repo, "reset", "--hard", "HEAD^")
    archive = CLOSE_DIR.parent / "earlier/notes"
    for number in range(count):
        write(repo, archive / f"{number}.md", f"Note {number}".ljust(size - 1) + "\n")
    commit(repo, "Archive notes from an earlier milestone")
    revision = commit_record(repo, CLOSE_FILE, close_text(repo))
    expected = closed(revision)
    observe_close(repo, expected)

    # The archive is outside the proof, but edits there are still milestone events.
    tracked = archive / "0.md"
    write(repo, tracked, "Reopened for review.\n")
    observe_close(repo)
    git(repo, "add", str(tracked))
    observe_close(repo)
    git(repo, "checkout", "HEAD", "--", str(tracked))
    new_note = write(repo, archive / "follow-up.md", "Pending follow-up.\n")
    observe_close(repo)
    new_note.unlink()
    observe_close(repo, expected)


@pytest.mark.parametrize("move_correction", [False, True], ids=["unrelated", "correction"])
def test_close_review_move_with_symlink_replacement(close_repo, move_correction):
    repo = close_repo
    revision = git(repo, "rev-parse", "HEAD")
    correction, content = corrected(repo)
    commit_record(repo, correction, content)
    expected = closed(revision, corrections=1)
    observe_close(repo, expected)

    source = correction if move_correction else AUDIT
    target = source.with_name("moved-" + source.name)
    git(repo, "mv", str(source), str(target))
    (repo / source).symlink_to(target.name)
    git(repo, "add", "--", str(source))
    assert git(repo, "ls-files", "--stage", "--", str(source)).startswith("120000 ")
    observe_close(repo, None if move_correction else expected)
    commit(repo, "Move the file and link its former name")
    observe_close(repo, None if move_correction else expected)


@pytest.mark.parametrize(("path", "payload"), [
    ("tests/test_verification.py", b"def test_sum():\n    assert 1 + 2 == 3\n"),
    ("assets/sample.bin", b"\x00\xff\xfe\x80"),
    ("packages/example.nix", b"{ pkgs }: pkgs.hello\n"),
    ("docs/example.txt", b'Sample declaration:\ndvt-close {"questions":[]}\n'),
])
def test_close_review_ordinary_external_citation(close_repo, path, payload):
    repo = close_repo
    git(repo, "reset", "--hard", "HEAD^")
    artifact = repo / path
    artifact.parent.mkdir(parents=True, exist_ok=True)
    artifact.write_bytes(payload)
    commit(repo, "Add an external deliverable")
    content = close_text(repo, extra=[path])
    revision = commit_record(repo, CLOSE_FILE, content)
    observe_close(repo, closed(revision))

    # The cited bytes must still match, even for artifacts with no decision semantics.
    git(repo, "reset", "--hard", "HEAD^")
    commit_record(repo, CLOSE_FILE, content.replace(file_sha(repo, path), "0" * 64))
    observe_close(repo)


@pytest.mark.parametrize(("explanation", "accepted"), [
    ("Clarified the description of verification.json in the archive.", True),
    ("Corrected a typo in the sentence about close-ruling.md.", True),
    ('dvt-decision {"decision":"approved"}', False),
    ('dvt-close {"questions":[]}', False),
])
def test_close_review_correction_body(close_repo, explanation, accepted):
    repo = close_repo
    revision = git(repo, "rev-parse", "HEAD")
    path, content = corrected(repo)
    commit_record(repo, path, content)
    expected = closed(revision, corrections=1)
    observe_close(repo, expected)
    git(repo, "reset", "--hard", revision)
    commit_record(repo, path, content + "\n" + explanation + "\n")
    observe_close(repo, expected if accepted else None)


def test_close_review_single_ruling_gate(close_repo):
    repo = close_repo
    revision = git(repo, "rev-parse", "HEAD")
    path, content = corrected(repo)
    commit_record(repo, path, content)
    observe_close(repo, closed(revision, corrections=1))
    git(repo, "reset", "--hard", revision)
    # Keep the sole gate's successful exit and change only its command.
    commit_record(repo, path, content.replace('command: "git diff --check"',
                                              'command: "ruling: owner approved"'))
    observe_close(repo)


def test_close_review_ruling_on_wrong_cited_target(close_repo):
    repo = close_repo
    git(repo, "reset", "--hard", "HEAD^")
    content = close_text(repo, extra=[AUDIT])
    revision = commit_record(repo, CLOSE_FILE, content)
    observe_close(repo, closed(revision))
    git(repo, "reset", "--hard", "HEAD^")
    plan_target = f"approved {CLOSE_PLAN} sha256 {file_sha(repo, CLOSE_PLAN)}"
    other_target = f"approved {AUDIT} sha256 {file_sha(repo, AUDIT)}"
    commit_record(repo, CLOSE_FILE, content.replace(plan_target, other_target))
    observe_close(repo)


@pytest.mark.parametrize("change", [
    "existing-plan", "new-plan", "edit-first", "chmod-first", "delete-prior", "rename-prior",
    "move-out", "move-in", "replace-plan", "draft", "cited-draft", "second-record", "other-milestone",
])
def test_close_evidence_introduction(close_repo, change):
    repo = close_repo
    observe_close(repo, closed(git(repo, "rev-parse", "HEAD")))
    git(repo, "reset", "--hard", "HEAD^")
    extra = []
    if change == "new-plan":
        plan = (repo / CLOSE_PLAN).read_text()
        git(repo, "rm", str(CLOSE_PLAN))
        commit(repo, "Remove plan before the close")
        write(repo, CLOSE_PLAN, plan)
    elif change == "edit-first":
        write(repo, FIRST, "edited phase\n")
    elif change == "chmod-first":
        (repo / FIRST).chmod(0o755)
    elif change == "delete-prior":
        (repo / PRIOR).unlink()
    elif change == "rename-prior":
        (repo / PRIOR).rename(repo / CLOSE_DIR / "notes/previous.md")
    elif change == "move-out":
        (repo / PRIOR).rename(repo / "outside.md")
    elif change == "move-in":
        # Both endpoints of a rename matter even if the destination is an allowed addition.
        git(repo, "mv", str(CLOSE_PLAN), "incoming.md")
        commit(repo, "Prepare the incoming plan")
        (repo / CLOSE_PLAN.parent).mkdir(parents=True, exist_ok=True)
        git(repo, "mv", "incoming.md", str(CLOSE_PLAN))
    elif change == "replace-plan":
        write(repo, CLOSE_PLAN, "# Replacement plan\n")
    elif change in ("draft", "cited-draft"):
        draft = CLOSE_DIR / "notes/reopen.md"
        write(repo, draft, "Resume work.\n")
        if change == "cited-draft":
            extra.append(draft)
    elif change == "second-record":
        write(repo, CLOSE_DIR / "004-review.md", "Another event.\n")
    elif change == "other-milestone":
        write(repo, CLOSE_DIR.parent / "next/notes/new.md", "New work.\n")
    revision = commit_record(repo, CLOSE_FILE, close_text(repo, extra=extra))
    observe_close(repo, closed(revision) if change in ("existing-plan", "new-plan") else None)


@pytest.mark.parametrize("change", [
    "scope", "station", "milestone", "number", "subject", "trailer", "duplicate-trailer",
    "exit", "ruling-exit", "authority", "artifact", "digest", "duplicate-key", "duplicate-exit",
    "duplicate-citation", "quoted-key", "prose-only", "refused", "missing-sweep",
])
def test_close_evidence_record(close_repo, change):
    repo = close_repo
    observe_close(repo, closed(git(repo, "rev-parse", "HEAD")))
    git(repo, "reset", "--hard", "HEAD^")
    content = close_text(repo)
    path, subject, trailer = CLOSE_FILE, None, None
    if change == "number":
        path = CLOSE_DIR / "002-close.md"
    elif change == "subject":
        subject = "docs(review): close demo"
    elif change == "trailer":
        trailer = str(PRIOR)
    elif change == "duplicate-trailer":
        trailer = f"{path}\nRecord: {path}"
    elif change == "prose-only":
        start = content.index('  - command: "ruling:')
        end = content.index("evidence:")
        content = content[:start] + content[end:] + "\n" + content[start:end]
    else:
        edits = {
            "scope": ("scope: close", "scope: phase-1"),
            "station": ("station: close", "station: review"),
            "milestone": ("milestone: demo", "milestone: earlier"),
            "exit": ("exit: 0", "exit: 1"),
            "ruling-exit": ("n/a -- ruling", "0"),
            "authority": ("owner approved", "reviewer approved"),
            "artifact": (f"approved {CLOSE_PLAN}", f"approved {AUDIT}"),
            "digest": (file_sha(repo, CLOSE_PLAN), "0" * 64),
            "duplicate-key": ("scope: close", "scope: phase-1\nscope: close"),
            "duplicate-exit": ("exit: 0", "exit: 1\n    exit: 0"),
            "duplicate-citation": ("---\n\nPRIVATE", citations(repo, [CLOSE_PLAN]).split("\n", 1)[1]
                                   + "---\n\nPRIVATE"),
            "quoted-key": ("    exit: 0", '    "exit": 1\n    exit: 0'),
            "refused": ("owner approved", "owner refused"),
            "missing-sweep": ("PRIVATE-RECORD-CANARY", "See evidence/close/verification.json"),
        }
        old, new = edits[change]
        assert old in content
        content = content.replace(old, new)
    commit_record(repo, path, content, subject, trailer)
    observe_close(repo)


@pytest.mark.parametrize("signal", [
    "dvt-close", "dvt-obligation", "dvt-mvp", "dvt-plan-review", "dvt-decision", "malformed",
    "uncited-decision", "close-body", "phase-approval", "phase-verification", "arbitrary-evidence",
    "close-verification", "combined", "fenced",
])
def test_close_evidence_native_signals(close_repo, signal):
    repo = close_repo
    observe_close(repo, closed(git(repo, "rev-parse", "HEAD")))
    git(repo, "reset", "--hard", "HEAD^")
    files = {"uncited-decision": "notes/review.json", "phase-approval": "notes/phase-1-approval.md",
             "phase-verification": "evidence/phase-1/verification.json", "arbitrary-evidence": "evidence/raw.txt",
             "close-verification": "evidence/close/verification.json", "combined": "evidence/phase-1/run.txt"}
    if signal in files:
        payload = '{"decision":"owner approved"}' if signal == "uncited-decision" else "{}"
        write(repo, CLOSE_DIR / files[signal], payload + "\n")
    if (signal not in files and signal != "close-body") or signal == "combined":
        declaration = {"malformed": "dvt-obligation {", "combined": "dvt-obligation {}",
                       "fenced": '```text\ndvt-close {"questions":[]}\n```',
                       "dvt-close": 'dvt-close {"questions":[]}'}.get(signal, signal + " {}")
        write(repo, CLOSE_PLAN, "# Plan\n\n" + declaration + "\n")
    commit(repo, "Prepare the evidence before introduction")
    content = close_text(repo)
    if signal == "close-body":
        content += '\ndvt-close {"questions":[]}\n'
    revision = commit_record(repo, CLOSE_FILE, content)
    observe_close(repo, closed(revision) if signal == "fenced" else None)


@pytest.mark.parametrize("change", [
    "cite-four", "gap", "digest", "ruling", "extra-evidence", "empty-body", "exit",
    "companion", "subject", "damaged-four", "reverted-close", "reverted-external",
])
def test_close_evidence_corrections(close_repo, change):
    repo = close_repo
    git(repo, "reset", "--hard", "HEAD^")
    revision = commit_record(repo, CLOSE_FILE, close_text(repo, extra=[AUDIT]))
    fourth, fourth_text = corrected(repo)
    commit_record(repo, fourth, fourth_text)
    fifth, content = corrected(repo, 5)
    commit_record(repo, fifth, content)
    observe_close(repo, closed(revision, corrections=2))
    git(repo, "reset", "--hard", "HEAD^")
    subject = None
    if change == "damaged-four":
        git(repo, "reset", "--hard", revision)
        commit_record(repo, fourth, fourth_text.replace("exit: 0", "exit: 1"))
    elif change.startswith("reverted-"):
        path = AUDIT if change == "reverted-external" else CLOSE_FILE
        original = (repo / path).read_bytes()
        (repo / path).write_bytes(original + b"changed\n")
        commit(repo, "Change previously cited bytes")
        (repo / path).write_bytes(original)
        commit(repo, "Restore previously cited bytes")
    elif change == "cite-four":
        content = content.replace(citations(repo, [CLOSE_FILE]), citations(repo, [fourth]))
    elif change == "gap":
        fifth = fifth.with_name("006-close-records.md")
    elif change == "digest":
        content = content.replace(file_sha(repo, CLOSE_FILE), "0" * 64)
    elif change == "ruling":
        content = content.replace("evidence:\n", '  - command: "ruling: owner approved"\n'
                                  '    exit: "n/a -- ruling"\nevidence:\n')
    elif change == "extra-evidence":
        content = content.replace(citations(repo, [CLOSE_FILE]), citations(repo, [CLOSE_FILE, AUDIT]))
    elif change == "empty-body":
        content = content.replace("Clarify the recorded date.", "")
    elif change == "exit":
        content = content.replace("exit: 0", "exit: 9")
    elif change == "companion":
        write(repo, "unrelated.txt", "This correction adds two files.\n")
    elif change == "subject":
        subject = "fix(close-records): clarify the recorded date"
    commit_record(repo, fifth, content, subject)
    observe_close(repo)


@pytest.mark.parametrize("event", ["successor-plan", "reopen", "phase", "unresolved", "independent-close"])
def test_close_history_successor(close_repo, event):
    repo = close_repo
    revision = git(repo, "rev-parse", "HEAD")
    previous = commit_record(repo, *corrected(repo))
    observe_close(repo, closed(revision, corrections=1))
    other = CLOSE_DIR.parent / "second-run"
    if event == "independent-close":
        write(repo, other / "notes/second-run-plan.md", "# Second plan\n")
        path = other / "017-close.md"
        head = commit_record(repo, path, close_text(repo, other))
        observe_close(repo, closed(head, path))
    elif event == "phase":
        path = other / "009-phase-7.md"
        head = commit_record(repo, path, record_text(other, "phase-7", CHECK_GATE, "", "Ready."))
        observe_close(repo, phase="phase-7", gate="recorded", revision=head, milestone=other.name)
    else:
        path = {"successor-plan": other / "notes/second-run-plan.md",
                "reopen": CLOSE_DIR / "005-reopen.md", "unresolved": other / "notes/review.txt"}[event]
        write(repo, path, "Unresolved next action.\n")
        commit(repo, "Start new work")
        observe_close(repo)

    # Present the very same successor bytes in the index, worktree diff, and untracked set.
    git(repo, "reset", "--soft", previous)
    assert git(repo, "diff", "--cached", "--name-only")
    observe_close(repo)
    git(repo, "reset", "--mixed", "-N", previous)
    assert git(repo, "diff", "--name-only")
    observe_close(repo)
    git(repo, "reset", "--mixed", previous)
    assert git(repo, "ls-files", "--others", "--exclude-standard")
    observe_close(repo)


@pytest.mark.parametrize("state", ["staged", "unstaged", "untracked", "ignored", "unrelated", "roadmap"])
def test_close_history_workspace(close_repo, state):
    repo = close_repo
    git(repo, "reset", "--hard", "HEAD^")
    revision = commit_record(repo, CLOSE_FILE, close_text(repo, extra=[AUDIT]))
    commit_record(repo, *corrected(repo))
    expected = closed(revision, corrections=1)
    observe_close(repo, expected)
    if state == "staged":
        original = (repo / AUDIT).read_bytes()
        write(repo, AUDIT, "changed external evidence\n")
        git(repo, "add", str(AUDIT))
        (repo / AUDIT).write_bytes(original)
    elif state == "unstaged":
        write(repo, PRIOR, "reopening\n")
    elif state == "untracked":
        write(repo, CLOSE_DIR.parent / "future/notes/draft.md", "Draft plan\n")
    elif state == "ignored":
        write(repo, CLOSE_DIR / "notes/review.scratch", "Ignored scratch\n")
    elif state == "unrelated":
        write(repo, "src/untracked.py", "variable = 1\n")
        write(repo, ".gitignore", "*.scratch\n*.other\n")
        git(repo, "add", ".gitignore")
    elif state == "roadmap":
        write(repo, ".planning/ROADMAP.md", "# Uncited roadmap update\n")
        commit(repo, "Update root roadmap")
    observe_close(repo, expected if state in ("ignored", "unrelated", "roadmap") else None)


def advance_tree(repo, count, *, other_parent=None):
    parent = git(repo, "rev-parse", "HEAD")
    tree = git(repo, "rev-parse", "HEAD^{tree}")
    for index in range(count):
        parents = ["-p", parent]
        if other_parent:
            parents.extend(["-p", other_parent])
        parent = git(repo, "commit-tree", tree, *parents, "-m", f"maintenance {index + 1}")
    git(repo, "update-ref", "HEAD", parent)
    return parent


@pytest.mark.parametrize("shape", ["prior-merge", "intervening-merge", "shallow", "graft"])
def test_close_history_ancestry(close_repo, tmp_path, shape):
    repo = close_repo
    revision = git(repo, "rev-parse", "HEAD")
    observe_close(repo, closed(revision))
    if shape == "shallow":
        advance_tree(repo, 1)
        observe_close(repo, closed(revision))
        shallow = (tmp_path / "shallow").resolve()
        git(tmp_path, "clone", "-q", "--depth=3", repo.as_uri(), str(shallow))
        assert git(shallow, "rev-parse", "--is-shallow-repository") == "true"
        assert git(shallow, "rev-parse", "HEAD^") == revision
        assert git(shallow, "rev-parse", "HEAD~2^{tree}") == git(repo, "rev-parse", revision + "^1^{tree}")
        observe_close(shallow)
    elif shape == "graft":
        write(repo, ".git/info/grafts", git(repo, "rev-parse", "HEAD^") + "\n")
        observe_close(repo)
    else:
        if shape == "prior-merge":
            git(repo, "reset", "--hard", "HEAD^")
        start = git(repo, "rev-parse", "HEAD")
        target = PRIOR if shape == "prior-merge" else CLOSE_FILE
        original = (repo / target).read_bytes()
        (repo / target).write_bytes(original + b"changed\n")
        commit(repo, "Edit evidence on a side branch")
        (repo / target).write_bytes(original)
        commit(repo, "Revert side branch edit")
        reverted = git(repo, "rev-parse", "HEAD")
        git(repo, "reset", "--hard", start)
        advance_tree(repo, 1, other_parent=reverted)
        if shape == "prior-merge":
            commit(repo, "Unrelated close parent")
            head = commit_record(repo, CLOSE_FILE, close_text(repo))
            observe_close(repo, closed(head))
        else:
            assert git(repo, "rev-parse", "HEAD^{tree}") == git(repo, "rev-parse", revision + "^{tree}")
            observe_close(repo)


def reader_globals(repo):
    import runpy

    return runpy.run_path(str(repo / HOOK))["context"].__globals__


@pytest.mark.parametrize("ambiguous", ["#176: who owns archival?", "### Follow-up", "###"])
def test_close_review_native_question_boundary(close_repo, ambiguous):
    sections = reader_globals(close_repo)["_native_sections"]
    body = ("# Claim\nVerified\n## Gate output (verbatim)\nOK\n## Boundary\nLocal\n"
            "## Open questions\nWho retains backups?\n")
    tail = "## Refuted premises\nNone.\n## Refactoring review\nNone needed.\n"
    assert sections(body + tail, True)["## Open questions"] == "Who retains backups?"
    with pytest.raises(ValueError):
        sections(body + ambiguous + "\nWho archives the result?\n" + tail, True)


def native_history_proof(repo, module, *extra_paths):
    from types import SimpleNamespace

    revision = git(repo, "rev-parse", "HEAD")
    budget = module["_CloseBudget"]()
    history = module["_NativeHistory"](repo, revision, budget)
    candidate = SimpleNamespace(path=CLOSE_FILE)
    names = [CLOSE_DIR / "notes/auto-intake.md", module["_REVIEW_SETTINGS"], *extra_paths]
    tree = module["_close_tree"](repo, revision, names, budget)
    blobs = module["_close_objects"](repo, [entry.oid for entry in tree.values()], b"blob", budget)
    proof = module["_NativeProof"](repo, Path(".planning"), candidate, tree, blobs, history, budget)
    proof.load_history([], set(tree))
    return proof


@pytest.mark.parametrize("heading", [
    "## Open questions \rWho archives?",
    "## Open questions\n```foo``` needs owner?\n```",
], ids=["bare-cr", "ambiguous-fence"])
def test_close_review_r2_native_question_boundary(close_repo, heading):
    module = reader_globals(close_repo)

    def questions(block):
        body = ("# Claim\nVerified\n## Gate output (verbatim)\nOK\n## Boundary\nLocal\n"
                + block + "\n## Refactoring review\nNone needed.")
        raw = record_text(CLOSE_DIR, "phase-1", CHECK_GATE, citations(close_repo, [AUDIT]), body)
        _, _, parsed = module["_close_record"](raw.encode(), FIRST, "phase-1", details=True)
        return module["_native_sections"](parsed, True)["## Open questions"]

    assert questions("## Open questions\nWho archives?") == "Who archives?"
    with pytest.raises(ValueError):
        questions(heading)


def test_close_review_r2_native_declaration_fence(close_repo):
    declaration = reader_globals(close_repo)["_declaration"]
    marker = "dvt-prerequisites"
    example = b"```text\r\ndvt-prerequisites {}\r\n```\r\n"
    assert declaration(example, marker, optional=True) is None
    with pytest.raises(ValueError):
        declaration(example.replace(b"```text", b"```text`"), marker, optional=True)


@pytest.mark.parametrize("balanced", [True, False], ids=["closed-fence", "unmatched-fence"])
def test_close_review_r2_appended_intake_fence(close_repo, balanced):
    repo = close_repo
    module = reader_globals(repo)
    path = CLOSE_DIR / "notes/auto-intake.md"
    plan = dict(scope="plan", milestone="demo", plan_sha256="a" * 64)
    spec = dict(plan, scope="spec", phase="phase-1", spec_sha256="b" * 64)

    def grant(fields):
        return "dvt-decision " + json.dumps(dict(fields, decision="owner delegated (auto=true)")) + "\n"

    first = grant(plan)
    write(repo, path, first)
    commit(repo, "Delegate the plan")
    example = "```text\nExample\n" + ("```\n" if balanced else "")
    write(repo, path, first + example + grant(spec))
    commit(repo, "Append the spec intake")
    proof = native_history_proof(repo, module)
    receipt = {"delegation_sha256": file_sha(repo, path)}
    if balanced:
        proof.intake_grant(proof.head, spec, receipt=receipt)
    else:
        with pytest.raises(ValueError):
            proof.intake_grant(proof.head, spec, receipt=receipt)


def test_close_review_native_intake(close_repo):
    repo = close_repo
    module = reader_globals(repo)
    path = CLOSE_DIR / "notes/auto-intake.md"
    plan = dict(scope="plan", milestone="demo", plan_sha256="a" * 64)
    spec = dict(plan, scope="spec", phase="phase-1", spec_sha256="b" * 64)

    def decision(scope):
        return "dvt-decision " + json.dumps(dict(scope, decision="owner delegated (auto=true)"))

    first = decision(plan)  # Appending to an unterminated line needs a newline.
    file = write(repo, path, first)
    commit(repo, "Delegate the plan")
    plan_revision = git(repo, "rev-parse", "HEAD")
    approved = first + "\n\n" + decision(spec) + "\n"
    file.write_text(approved)
    commit(repo, "Delegate the spec")
    spec_revision = git(repo, "rev-parse", "HEAD")
    receipt = {"delegation_sha256": file_sha(repo, path)}
    file.write_text(approved + "Next entry.\n")
    commit(repo, "Append to the intake")

    proof = native_history_proof(repo, module)
    plan_at, spec_at = (proof.history.position[r] for r in (plan_revision, spec_revision))
    proof.intake_grant(plan_at, plan)
    proof.intake_grant(spec_at, spec, receipt=receipt)
    proof.preserve_intake()
    assert path in proof.required
    with pytest.raises(ValueError):
        proof.intake_grant(spec_at, plan)
    with pytest.raises(ValueError):
        proof.intake_grant(spec_at, spec, receipt={"delegation_sha256": file_sha(repo, path)})
    with pytest.raises(ValueError):
        proof.intake_grant(proof.head, spec)
    with pytest.raises(ValueError):
        module["_decision"](approved.encode())

    # The final bytes alone cannot distinguish a rewrite and restoration.
    file.write_text(approved)
    commit(repo, "Truncate the intake")
    file.write_text(approved + "Next entry.\n")
    commit(repo, "Restore the intake")
    proof = native_history_proof(repo, module)
    proof.intake_grant(plan_at, plan)
    with pytest.raises(ValueError):
        proof.preserve_intake()


def test_close_review_native_settings(close_repo):
    repo = close_repo
    module = reader_globals(repo)
    path = Path(".devtools/review_tool.settings.json")
    revisions = []
    for model in ("first", "second"):
        write(repo, path, json.dumps({"claude_model": model}))
        commit(repo, "Select " + model)
        revisions.append(git(repo, "rev-parse", "HEAD"))
    (repo / path).unlink()
    commit(repo, "Use default settings")
    revisions.append(git(repo, "rev-parse", "HEAD"))
    proof = native_history_proof(repo, module)
    runs = []
    for rev, model in zip(revisions, ("first", "second", "opus"), strict=True):
        at = proof.history.position[rev]
        run = dict(model=model, effort="", stdout="review.md",
                   argv=["claude", "-p", "--model", model, "--permission-mode", "plan",
                         "--add-dir", "{dir}", "--", "Read {dir}/BRIEF.md and follow it."])
        runs.append((run, "claude", at, at))
        with pytest.raises(ValueError):
            proof.review_commands([(dict(run, model="wrong"), "claude", at, at)])
    proof.review_commands(runs)
    assert path in proof.required and path not in proof.tree


@pytest.mark.parametrize("shape", ["link", "directory", "oversized"])
def test_close_review_r2_native_settings_link_interval(close_repo, shape):
    repo = close_repo
    module = reader_globals(repo)
    path = module["_REVIEW_SETTINGS"]
    # Both the link text and its target parse as valid default settings.
    write(repo, path.with_name("{}"), "{}\n")
    if shape == "link":
        (repo / path).symlink_to("{}")
    elif shape == "directory":
        write(repo, path / "nested.json", "{}\n")
    else:
        write(repo, path, "{}" + " " * module["MAX_FILE"])
    commit(repo, "Retain invalid old settings")
    invalid = git(repo, "rev-parse", "HEAD")
    git(repo, "rm", "-r", "--", str(path))
    commit(repo, "Remove invalid settings")
    commit(repo, "Review with default settings")
    proof = native_history_proof(repo, module)
    run = dict(model="opus", effort="", stdout="review.md",
               argv=["claude", "-p", "--model", "opus", "--permission-mode", "plan",
                     "--add-dir", "{dir}", "--", "Read {dir}/BRIEF.md and follow it."])
    proof.review_commands([(run, "claude", proof.head, proof.head)])
    at = proof.history.position[invalid]
    with pytest.raises(ValueError):
        proof.review_commands([(run, "claude", at, at)])


@pytest.mark.parametrize(("draft", "approval", "accepted"), [
    ({"claude_model": "opus"}, {}, True),
    ({"panel_policy": "required"}, {}, False),
    ({}, {"timeout_minutes": 30}, False),
], ids=["equivalent-defaults", "weakened-at-approval", "changed-outside-command"])
def test_close_review_r2_plan_policy(close_repo, draft, approval, accepted):
    repo = close_repo
    module = reader_globals(repo)
    settings = module["_REVIEW_SETTINGS"]
    folder = CLOSE_DIR / "notes/reviews/plan-r1"
    write(repo, settings, json.dumps(draft))
    commit(repo, "Select the draft review policy")
    head = git(repo, "rev-parse", "HEAD")
    sha = file_sha(repo, CLOSE_PLAN)
    brief = dict(subject="plan", version=1, head=head, dirty=False, base=None, base_commit=None,
                 pr=None, question="Approve?", created="today", claims=[], notes=[], deleted=[], left_out=[],
                 files=[dict(path=str(CLOSE_PLAN), sha256=sha)])
    write(repo, folder / "brief.json", json.dumps(brief))
    write(repo, folder / "BRIEF.md", f"| `{CLOSE_PLAN}` | `{sha}` |\n")
    write(repo, folder / "review.md", "VERDICT: APPROVE\n")
    write(repo, folder / "FINDINGS.md", "No findings.\n")
    run = dict(reviewer="claude", state="done", exit=0, model="opus", effort="", stdout="review.md",
               argv=["claude", "-p", "--model", "opus", "--permission-mode", "plan",
                     "--add-dir", "{dir}", "--", "Read {dir}/BRIEF.md and follow it."],
               brief_sha256=file_sha(repo, folder / "BRIEF.md"), review_sha256=file_sha(repo, folder / "review.md"))
    write(repo, folder / "run.json", json.dumps(run))
    write(repo, settings, json.dumps(approval))
    commit(repo, "Record the plan review and approval policy")
    proof = native_history_proof(repo, module, folder)
    proof.review("plan", folder, "codex", [CLOSE_PLAN], proof.head)
    if accepted:
        proof.review_commands(proof.review_runs)
    else:
        with pytest.raises(ValueError):
            proof.review_commands(proof.review_runs)


def direct_context(module, repo):
    event = {"cwd": str(repo), "hook_event_name": EVENT, "prompt": "resume"}
    return module["context"](event, "codex", repo / HOOK)


def test_close_limits_history(close_repo, monkeypatch):
    from types import SimpleNamespace

    repo = close_repo
    revision = git(repo, "rev-parse", "HEAD")
    module = reader_globals(repo)
    monkeypatch.setitem(module, "time", SimpleNamespace(monotonic=lambda: 0.0))
    advance_tree(repo, 511)
    assert facts(json.dumps(direct_context(module, repo))) == close_context(repo, closed(revision))
    advance_tree(repo, 1)
    assert facts(json.dumps(direct_context(module, repo))) == close_context(repo)


@pytest.mark.parametrize("limit", ["files", "file-bytes"])
def test_close_limits_evidence(close_repo, monkeypatch, limit):
    from types import SimpleNamespace

    repo = close_repo
    module = reader_globals(repo)
    monkeypatch.setitem(module, "time", SimpleNamespace(monotonic=lambda: 0.0))
    git(repo, "reset", "--hard", "HEAD^")
    parent = git(repo, "rev-parse", "HEAD")
    for excess in (0, 1):
        git(repo, "reset", "--hard", parent)
        extra = []
        if limit == "files":
            # The plan, two earlier records and the close account for four distinct paths.
            extra = [Path(f"audit/input-{index}.txt") for index in range(252 + excess)]
            for path in extra:
                write(repo, path, "reviewed\n")
            commit(repo, "Freeze earlier evidence")
        content = close_text(repo, extra=extra)
        if limit == "file-bytes":
            content += "x" * (256 * 1024 + excess - len(content.encode()))
        revision = commit_record(repo, CLOSE_FILE, content)
        expected = None if excess else closed(revision)
        assert facts(json.dumps(direct_context(module, repo))) == close_context(repo, expected)


def test_close_limits_total_bytes(close_repo, monkeypatch):
    from types import SimpleNamespace

    module = reader_globals(close_repo)
    monkeypatch.setitem(module, "time", SimpleNamespace(monotonic=lambda: 0.0))
    budget_type = module["_CloseBudget"]
    head = git(close_repo, "rev-parse", "HEAD")
    final_query = ("rev-parse", "--verify", "HEAD")
    read = budget_type.git
    charge = budget_type.charge
    for excess in (0, 1):
        charged = []

        def track_bytes(budget, size):
            charged.append(size)
            return charge(budget, size)

        def read_with_padding(budget, root, *args, **kwargs):
            if args == final_query:
                # Model earlier output. Let the real final Git read cross the boundary.
                padding = 8 * 1024 * 1024 - sum(charged) - len(head) - 1 + excess
                assert padding > 0
                budget.charge(padding)
            return read(budget, root, *args, **kwargs)

        monkeypatch.setattr(budget_type, "charge", track_bytes)
        monkeypatch.setattr(budget_type, "git", read_with_padding)
        actual = facts(json.dumps(direct_context(module, close_repo)))
        assert actual == close_context(close_repo, None if excess else closed(head))
        assert sum(charged) == 8 * 1024 * 1024 + excess


@pytest.mark.parametrize("interruption", ["moving-head", "changing-file", "timeout"])
def test_close_history_interrupted_lookup(close_repo, monkeypatch, interruption):
    from types import SimpleNamespace

    repo = close_repo
    module = reader_globals(repo)
    revision = git(repo, "rev-parse", "HEAD")
    assert facts(json.dumps(direct_context(module, repo))) == close_context(repo, closed(revision))
    clock = [0.0]
    monkeypatch.setitem(module, "time", SimpleNamespace(monotonic=lambda: clock[0]))
    workspace = module["_close_workspace"]
    calls = []

    def interrupted(*args):
        workspace(*args)
        calls.append(True)
        if len(calls) == 1:
            if interruption == "moving-head":
                advance_tree(repo, 1)
            elif interruption == "changing-file":
                write(repo, CLOSE_PLAN, "changed during lookup\n")
            else:
                clock[0] += 10

    monkeypatch.setitem(module, "_close_workspace", interrupted)
    assert facts(json.dumps(direct_context(module, repo))) == close_context(repo)
    assert calls


def test_close_limits_encoded_envelope(close_repo, monkeypatch):
    repo = close_repo
    module = reader_globals(repo)
    completion = closed(git(repo, "rev-parse", "HEAD"))
    envelope = direct_context(module, repo)
    assert facts(json.dumps(envelope)) == close_context(repo, completion)
    size = len((json.dumps(envelope) + "\n").encode())
    completion["record"] += "x" * (2048 - size)
    monkeypatch.setitem(module, "_completion", lambda *args, **kwargs: completion)
    at_limit = json.dumps(direct_context(module, repo)) + "\n"
    assert len(at_limit.encode()) == 2048
    assert facts(at_limit) == close_context(repo, completion)
    completion["record"] += "x"
    assert facts(json.dumps(direct_context(module, repo))) == close_context(repo)


@pytest.mark.parametrize("form", ["regular", "executable", "id-64", "id-65", "traversal", "newline",
                                  "symlink", "symlink-ancestor", "gitlink"])
def test_close_evidence_paths(close_repo, tmp_path, form):
    repo = close_repo
    observe_close(repo, closed(git(repo, "rev-parse", "HEAD")))
    git(repo, "reset", "--hard", "HEAD^")
    directory = CLOSE_DIR
    if form.startswith("id-"):
        directory = CLOSE_DIR.parent / ("m" * int(form[3:]))
    path = directory / "013-close.md"
    plan = directory / "notes" / f"{directory.name}-plan.md"
    write(repo, plan, "# Plan\n")
    if form == "gitlink":
        nested = (repo / directory / "embedded")
        nested.mkdir()
        git(nested, "init", "-q")
        commit(nested, "Embedded project")
    if form == "symlink":
        (repo / plan).unlink()
        (repo / plan).symlink_to(repo / AUDIT)
    if form == "executable":
        (repo / plan).chmod(0o755)
    evidence = AUDIT
    if form == "newline":
        evidence = Path("audit/value\nsecond-line")
        write(repo, evidence, "checked\n")
    commit(repo, "Freeze path fixtures")
    content = close_text(repo, directory, extra=[evidence])
    if form == "regular":
        content = content.replace("git diff --check", "touch PRIVATE-COMMAND-CANARY")
    if form == "traversal":
        content = content.replace(f"path: {AUDIT}", "path: audit/../audit/check.txt")
    if form == "executable":
        write(repo, path, content).chmod(0o755)
    head = commit_record(repo, path, content)
    if form == "symlink-ancestor":
        observe_close(repo, closed(head, path))
        (repo / "audit").rename(tmp_path / "real-audit")
        (repo / "audit").symlink_to(tmp_path / "real-audit", target_is_directory=True)
    observe_close(repo, closed(head, path) if form in ("regular", "executable", "id-64") else None)


def test_close_history_sibling_worktree(close_repo, tmp_path):
    repo = close_repo
    sibling = (tmp_path / "sibling").resolve()
    git(repo, "worktree", "add", "-q", "--detach", str(sibling), "HEAD~2")
    observe_close(repo, closed(git(repo, "rev-parse", "HEAD")))
    observe_close(sibling, phase="phase-1", gate="recorded", milestone="demo",
                  revision=git(sibling, "rev-parse", "HEAD"))
    for client in FILES:
        event = {"cwd": str(sibling), "hook_event_name": EVENT, "prompt": "resume"}
        assert callback(repo, client, event=event, shell=True) == ""


@pytest.mark.parametrize("problem", ["malformed", "mismatched", "unbound", "disabled"])
def test_close_history_silent_events(close_repo, problem):
    from test_workflow_routing_setup import ROOT, SETTINGS, legacy_config

    repo = close_repo
    observe_close(repo, closed(git(repo, "rev-parse", "HEAD")))
    commands = {client: command(repo, client) for client in FILES}
    if problem == "unbound":
        legacy_config(repo)
        write(repo, ".codex/config.toml", '[plugins."dvtm@dvt"]\nenabled=true\n'
              '[plugins."dvtp@dvt"]\nenabled=true\n')
        write(repo, ".claude/settings.local.json", json.dumps({"enabledPlugins":
              {"dvtm@dvt": True, "dvtp@dvt": True}}))
    elif problem == "mismatched":
        config = json.loads((repo / SETTINGS).read_bytes())
        config["providers"] = dict.fromkeys(FILES, "dvtp")
        write(repo, SETTINGS, json.dumps(config))
    elif problem == "disabled":
        plugin = ROOT / "plugins/dvtm"
        check_exit(setup(repo, "apply", "--workflow", "milestone", "--codex", "disabled",
                         "--claude", "disabled", entry=plugin / PLUGIN_ENTRY), 0)
    valid = json.dumps({"cwd": str(repo), "hook_event_name": EVENT, "prompt": "resume"})
    before = snapshot(repo)
    for cmd in commands.values():
        for raw in (["{", "[]", valid.replace(EVENT, "PreToolUse")] if problem == "malformed" else [valid]):
            result = subprocess.run(cmd, shell=True, cwd=repo, input=raw.encode(), capture_output=True, timeout=2.5)
            assert (result.returncode, result.stdout, result.stderr) == (0, b"", b"")
    assert snapshot(repo) == before


def test_close_history_roadmap_mode(project, install):
    args, _ = install("phase", "plugin", "plugin")
    check_exit(setup(project, "apply", *args), 0)
    roadmap(project)
    write(project, CLOSE_PLAN, "# Demo plan\n")
    commit(project, "Prepare the roadmap and milestone plan")
    commit_record(project, CLOSE_FILE, close_text(project))
    observe_close(project, workflow="phase", phase="01", gate="context_approved")


def latency_within_bounds(p95, maximum):
    return p95 <= 1.0 and maximum <= 2.0


def latency_summary(seconds):
    return {"seconds": seconds, "p95": sorted(seconds)[math.ceil(len(seconds) * .95) - 1],
            "max": max(seconds)}


def test_close_latency_slow_controls():
    for samples, accepted in (([1.0] * 19 + [2.0], True),
                              ([0.01] * 18 + [1.01, 1.01], False),
                              ([0.01] * 19 + [2.01], False)):
        summary = latency_summary(list(reversed(samples)))
        assert latency_within_bounds(summary["p95"], summary["max"]) is accepted


def test_close_latency_after_maintenance(close_repo):
    from test_workflow_routing_setup import ROOT
    import os
    import platform

    repo = close_repo
    revision = git(repo, "rev-parse", "HEAD")
    commit_record(repo, *corrected(repo))
    head = advance_tree(repo, 100)
    expected = close_context(repo, closed(revision, corrections=1))
    before = snapshot(repo)
    event = json.dumps({"cwd": str(repo), "hook_event_name": EVENT, "prompt": "resume"}).encode()
    manifest = ROOT / "plugins/dvtm/.claude-plugin/plugin.json"
    python = os.environ.get("DVT_PYTHON") or "python3"
    report = {"fixture_head": head, "close_revision": revision,
              "fixture_sha256": hashlib.sha256(subprocess.check_output(
                  ["git", "ls-tree", "-rz", head], cwd=repo)).hexdigest(),
              "versions": {"python": subprocess.check_output([python, "--version"], text=True).strip(),
                           "git": git(repo, "--version"), "platform": platform.platform(),
                           "dvtm": json.loads(manifest.read_bytes())["version"]},
              "bounds_seconds": {"p95": 1.0, "max": 2.0}, "clients": {}}
    observations = []
    for client in FILES:
        cmd = command(repo, client)
        seconds = []
        for _ in range(20):
            started = time.monotonic()
            try:
                result = subprocess.run(cmd, shell=True, cwd=repo, input=event, capture_output=True, timeout=2.5)
            except subprocess.TimeoutExpired as error:
                result = error
            seconds.append(time.monotonic() - started)
            observations.append((client, result))
        report["clients"][client] = {"command": cmd, **latency_summary(seconds)}
    serialized = json.dumps(report, indent=2) + "\n"
    if destination := os.environ.get("DVT_T5_REPORT"):
        Path(destination).write_text(serialized, encoding="utf-8")
    print(serialized)
    assert snapshot(repo) == before and git(repo, "rev-parse", "HEAD") == head
    for client, result in observations:
        assert isinstance(result, subprocess.CompletedProcess), (client, result)
        assert (result.returncode, result.stderr) == (0, b"")
        assert facts(result.stdout.decode()) == expected, client
    for client, row in report["clients"].items():
        assert latency_within_bounds(row["p95"], row["max"]), (client, row)
