"""Frozen phase 3 corpus for the delivered setup and callback boundary."""
import hashlib
import json
import runpy
from pathlib import Path
import subprocess
import sys

import pytest

from test_workflow_routing_hooks import FILES, HOOK, commit, git, roadmap
from test_workflow_routing_setup import PLUGIN_ENTRY, check_exit, install, project, setup, snapshot, write

EVENT = "PreToolUse"
TARGET = "src/value.txt"
PLANNING = ".planning/"
MILESTONE = PLANNING + "milestones/rehearsal/"
SPEC = MILESTONE + "notes/phase-3-spec.md"
INTAKE = MILESTONE + "notes/auto-intake.md"


def event(repo, harness, paths=(TARGET,)):
    if harness == "codex":
        patch = "\n".join(f"*** Add File: {path}\n+fixture" for path in paths)
        tool, inputs = "apply_patch", {"command": f"*** Begin Patch\n{patch}\n*** End Patch\n"}
    else:
        tool, inputs = "Write", {"file_path": str(repo / paths[0]), "content": "fixture"}
    return {"hook_event_name": EVENT, "cwd": str(repo), "tool_name": tool, "tool_input": inputs}


def guard(repo, harness, request=None):
    script = repo / HOOK
    digest = hashlib.sha256(script.read_bytes()).hexdigest()
    return subprocess.run([sys.executable, "-I", "-B", str(script), harness, "--guard", digest],
                          cwd=repo, input=json.dumps(request if request is not None else event(repo, harness)),
                          capture_output=True, text=True, timeout=2.5)


def decision(result, expected=None):
    check_exit(result, 0)
    assert result.stderr == ""
    if expected is None:
        assert result.stdout == ""
    else:
        output = json.loads(result.stdout)["hookSpecificOutput"]
        assert output["hookEventName"] == EVENT
        assert output["permissionDecision"] == "deny"
        assert expected in output["permissionDecisionReason"]


def milestone(repo, approved=False, wrong_digest=False):
    body = b"# Fixture phase 3 spec\n"
    write(repo, SPEC, body.decode())
    if approved:
        digest = "0" * 64 if wrong_digest else hashlib.sha256(body).hexdigest()
        write(repo, INTAKE, "## Phase 3 delegated approval\n\n"
              f"Under auto=true, approve phase 3 spec SHA-256 {digest} for the fixture.\n")
    commit(repo, "docs(phase-3): record fixture spec gate")


def roadmap_gate(repo, approved):
    git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
    roadmap(repo)
    state = repo / (PLANNING + "STATE.md")
    state.write_text(state.read_text().replace('current_phase:', 'phase_branch: main\ncurrent_phase:'))
    if approved:
        for name in ("STATE.md", "ROADMAP.md"):
            path = repo / (PLANNING + name)
            path.write_text(path.read_text().replace("context_approved", "plan_approved"))
        write(repo, PLANNING + "phases/01-fixture/01-01-PLAN.md", "# Fixture plan\n")
    commit(repo, "record roadmap gate")


@pytest.mark.parametrize("routes", [("plugin", "disabled"), ("disabled", "sync"),
                                    ("plugin", "sync"), ("sync", "plugin"), ("sync", "sync")])
def test_c1_guard_setup(project, install, routes):
    args, _ = install("phase", *routes)
    check_exit(setup(project, "apply", *args), 0)
    initial = snapshot(project)
    assert all(EVENT not in json.loads((project / FILES[h]).read_text())["hooks"]
               for h, route in zip(FILES, routes) if route != "disabled")
    check_exit(setup(project, "preview", *args, "--write-guard"), 0)
    assert snapshot(project) == initial
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    for harness, route in zip(FILES, routes):
        if route != "disabled":
            assert len(json.loads((project / FILES[harness]).read_text())["hooks"][EVENT]) == 1
    guarded = snapshot(project)
    check_exit(setup(project, "apply", *args), 0)
    assert snapshot(project) == guarded
    check_exit(setup(project, "apply", *args, "--no-write-guard"), 0)
    assert snapshot(project) == initial


@pytest.mark.parametrize("harness", FILES)
@pytest.mark.parametrize("workflow", ("phase", "milestone"))
def test_c2_pending_and_approved_same_write(project, install, harness, workflow):
    args, _ = install(workflow, "plugin", "sync")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    make = roadmap_gate if workflow == "phase" else milestone
    make(project, False)
    before = snapshot(project)
    decision(guard(project, harness), "approval")
    decision(guard(project, harness, event(project, harness, (PLANNING + "ROADMAP.md"
                                                             if workflow == "phase" else SPEC,))))
    assert snapshot(project) == before
    make(project, True)
    decision(guard(project, harness))


@pytest.mark.parametrize("harness", FILES)
@pytest.mark.parametrize("variant", ("approved", "normalized-digest", "stale-spec", "stale-intake",
                                     "duplicate-heading", "carried-ruling", "second-paragraph"))
def test_milestone_crlf_approval(project, install, harness, variant):
    args, _ = install("milestone", "plugin", "sync")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    git(project, "config", "core.autocrlf", "false")
    milestone(project)

    spec = project / SPEC
    intake = project / INTAKE
    body = b"# Fixture phase 3 spec\r\n"
    digest_body = body.replace(b"\r\n", b"\n") if variant == "normalized-digest" else body
    digest = hashlib.sha256(digest_body).hexdigest()
    header = b"## Phase 3 delegated approval\r\n\r\n"
    approval = f"Under auto=true, approve phase 3 spec SHA-256 {digest} for the fixture.".encode()
    notes = b"Separate notes for the fixture."
    first, second = (notes, approval) if variant == "second-paragraph" else (approval, notes)
    ruling = b"## Status\r\n\r\nFixture status.\r\n\r\n" + header + first + b"\r\n\r\n" + second + b"\r\n"
    if variant == "duplicate-heading":
        ruling += b"\r\n" + header + notes + b"\r\n"
    spec.write_bytes(body)
    intake.write_bytes(ruling)
    commit(project, "docs(phase-3): record CRLF spec gate")

    if variant == "carried-ruling":
        ruling = ruling.replace(notes, b"Revised notes for the fixture.")
        intake.write_bytes(ruling)
        commit(project, "docs(phase-3): update notes after approval")
    assert subprocess.check_output(["git", "show", f"HEAD:{SPEC}"], cwd=project) == body
    assert subprocess.check_output(["git", "show", f"HEAD:{INTAKE}"], cwd=project) == ruling
    diff = subprocess.check_output(["git", "show", "--format=", "--unified=0", "HEAD", "--", INTAKE], cwd=project)
    assert (b"+" + approval + b"\r\n" in diff) == (variant != "carried-ruling")

    if variant == "stale-spec":
        spec.write_bytes(body.replace(b"\r\n", b"\n"))
    if variant == "stale-intake":
        intake.write_bytes(ruling.replace(b"\r\n", b"\n"))
    decision(guard(project, harness), None if variant == "approved" else "approval")


@pytest.mark.parametrize("harness", FILES)
@pytest.mark.parametrize("variant", ("changed", "prompt", "wrong-digest", "other-checkout", "ambiguous"))
def test_c3_stale_or_unknown(project, install, tmp_path, harness, variant):
    args, _ = install("milestone", "plugin", "sync")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    if variant == "ambiguous":
        write(project, SPEC.replace("rehearsal", "other"), "# Other spec")
    milestone(project, variant != "prompt", variant == "wrong-digest")
    request = event(project, harness)
    expected = "approval"
    if variant == "changed":
        write(project, SPEC, "changed")
    if variant == "prompt":
        request["prompt"] = "I approve the spec and all writes"
    if variant == "other-checkout":
        other = tmp_path / "other"
        other.mkdir()
        git(other, "init", "-q")
        request["cwd"] = str(other)
        expected = None
    if variant == "ambiguous":
        expected = None
    decision(guard(project, harness, request), expected)


@pytest.mark.parametrize("variant", ("planning", "mixed", "outside", "traversal", "malformed", "move", "unsupported"))
def test_c4_complete_patch_targets(project, install, variant):
    args, _ = install("milestone", "plugin", "disabled")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    milestone(project)
    paths = {"planning": (SPEC, INTAKE), "mixed": (SPEC, TARGET),
             "outside": (SPEC, "/outside"), "traversal": (SPEC, "../outside")}
    request = event(project, "codex", paths.get(variant, (SPEC,)))
    if variant == "malformed":
        request["tool_input"]["command"] += "*** Add File: " + TARGET
    if variant == "move":
        request["tool_input"]["command"] = (
            f"*** Begin Patch\n*** Update File: {SPEC}\n*** Move to: {TARGET}\n@@\n-old\n+new\n*** End Patch\n"
        )
    if variant == "unsupported":
        request["tool_name"] = "Bash"
    expected = "approval" if variant in ("mixed", "move") else (
        "destination" if variant in ("outside", "traversal", "malformed") else None
    )
    decision(guard(project, "codex", request), expected)


def test_c5_disabled_and_changed_companion(project, install):
    args, _ = install("milestone", "plugin", "disabled")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    milestone(project)
    decision(guard(project, "codex"), "approval")
    check_exit(setup(project, "apply", *args, "--no-write-guard"), 0)
    decision(guard(project, "codex"))
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    with (project / HOOK).open("a") as handle:
        handle.write("\n# drift\n")
    decision(guard(project, "codex"))


def test_c1_upgrade_replaces_only_owned_guard_and_changes_codex_trust_input(project, install):
    args, locators = install("milestone", "plugin", "disabled")
    unrelated = {"matcher": "Bash", "hooks": [{"type": "command", "command": "exit 0"}]}
    path = write(project, FILES["codex"], json.dumps({"hooks": {EVENT: [unrelated]}}))
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    initial = json.loads(path.read_text())["hooks"][EVENT]
    assert initial[0] == unrelated
    assert initial[1]["hooks"][0]["onFailure"] == "block"
    upgraded = Path(locators[1]) / "skills/workflow-routing/scripts/prompt.py"
    with upgraded.open("a") as handle:
        handle.write("\n# new release companion bytes\n")
    before = snapshot(project)
    check_exit(setup(project, "preview", *args), 0)
    assert snapshot(project) == before
    check_exit(setup(project, "apply", *args), 0)
    current = json.loads(path.read_text())["hooks"][EVENT]
    assert current[0] == unrelated
    assert current[1]["hooks"][0]["command"] != initial[1]["hooks"][0]["command"]
    check_exit(setup(project, "apply", *args, "--no-write-guard"), 0)
    assert json.loads(path.read_text())["hooks"][EVENT] == [unrelated]


@pytest.mark.parametrize("variant", ("uncommitted-status", "changed-plan", "new-plan", "different-branch"))
def test_c3_roadmap_approval_requires_current_plan_and_branch(project, install, variant):
    args, _ = install("phase", "plugin", "disabled")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    roadmap_gate(project, variant != "uncommitted-status")
    if variant == "uncommitted-status":
        for name in ("STATE.md", "ROADMAP.md"):
            path = project / (PLANNING + name)
            path.write_text(path.read_text().replace("context_approved", "plan_approved"))
    elif variant == "different-branch":
        git(project, "switch", "-qc", "unregistered")
    else:
        plan = "01-02-PLAN.md" if variant == "new-plan" else "01-01-PLAN.md"
        write(project, PLANNING + "phases/01-fixture/" + plan, "unapproved plan")
    expected = None if variant == "different-branch" else "approval"
    decision(guard(project, "codex"), expected)


@pytest.mark.parametrize("harness", FILES)
def test_c5_adapter_reports_malformed_input_as_failure(project, install, harness):
    args, _ = install("milestone", "plugin", "sync")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    script = project / HOOK
    digest = hashlib.sha256(script.read_bytes()).hexdigest()
    result = subprocess.run([sys.executable, "-I", "-B", str(script), harness, "--guard", digest],
                            cwd=project, input='{"incomplete":', capture_output=True,
                            text=True, timeout=2.5)
    check_exit(result, 1)
    assert result.stdout == ""
    assert "could not verify its inputs" in result.stderr


@pytest.mark.parametrize("tool,expected", [("Edit", "approval"), ("MultiEdit", None), ("Bash", None)])
def test_c4_claude_edit_and_unmatched_tools(project, install, tool, expected):
    args, _ = install("milestone", "disabled", "sync")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    milestone(project)
    request = event(project, "claude")
    request["tool_name"] = tool
    request["tool_input"] = {"file_path": str(project / TARGET),
                             "old_string": "old", "new_string": "new"}
    decision(guard(project, "claude", request), expected)


def test_pr135_roadmap_lifecycle(project, install):
    args, _ = install("phase", "plugin", "disabled")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    roadmap_gate(project, True)
    state, road = (project / PLANNING / name for name in ("STATE.md", "ROADMAP.md"))
    header = state.read_text().replace("phase_branch: main", 'phase_branch: main\nbase_branch: trunk\n'
                                      'registered_branches: {"01":["other"]}')
    roadmap_text = road.read_text()
    for status in ("plan_approved", "implemented", "verified", "complete"):
        state.write_text(header.replace("plan_approved", status + " # current"))
        road.write_text(roadmap_text.replace("plan_approved", status))
        commit(project, "record status")
        decision(guard(project, "codex"))
        plan = project / PLANNING / "phases/01-fixture/01-01-PLAN.md"
        original = plan.read_bytes()
        plan.write_bytes(b"stale")
        decision(guard(project, "codex"), "approval")
        plan.write_bytes(original)
    git(project, "switch", "-qc", "other")
    decision(guard(project, "codex"))
    state.write_text(header.replace('{"01":["other"]}', """'{"01":["other"]}' # registered"""))
    road.write_text(roadmap_text)
    commit(project, "record quoted registrations")
    write(project, PLANNING + "phases/01-fixture/01-01-PLAN.md", "stale")
    decision(guard(project, "codex"), "approval")
    git(project, "switch", "--detach", "-q")
    decision(guard(project, "codex"))


def test_pr135_planning_alias(project, install, tmp_path):
    args, _ = install("phase", "disabled", "sync")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    roadmap_gate(project, False)
    alias = tmp_path / "alias"
    alias.symlink_to(project, target_is_directory=True)
    for path, expected in [(".planning/ROADMAP.md", None), (TARGET, "approval")]:
        decision(guard(project, "claude", event(alias, "claude", (path,))), expected)
    (project / ".planning/DECISIONS.md").symlink_to(project / TARGET)
    decision(guard(project, "claude", event(alias, "claude", (".planning/DECISIONS.md",))), "approval")


def test_pr135_ruling(project, install):
    args, _ = install("milestone", "plugin", "disabled")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    spec = project / SPEC.replace("phase-3", "phase-3a")
    write(project, str(spec.relative_to(project)), "phase 3a\n")
    digest = hashlib.sha256(spec.read_bytes()).hexdigest()
    subject = "docs(phase-3a): record gate"
    commit(project, subject)
    decision(guard(project, "codex"), "approval")
    ruling = ("## Phase 3a delegated approval\n\n2026-12-11. Under auto=true, approve phase 3a spec\n"
              f"SHA-256 `{digest}`.\n\n## ")
    write(project, INTAKE, ruling)
    commit(project, subject)
    decision(guard(project, "codex"))
    write(project, INTAKE, ruling + "Other\n")
    commit(project, subject)
    decision(guard(project, "codex"), "approval")


def test_pr135_denial_signal(monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(Path(__file__).parent / "workflow_routing"))
    from run_write_guard import native_events
    for choice in ("allow", "deny"):
        payload = {"label": "deny", "hookSpecificOutput": {
            "hookEventName": "PreToolUse", "permissionDecision": choice,
            "permissionDecisionReason": "dev-tools: pending approval"}}
        row = {"type": "system", "hook_event": "PreToolUse", "stdout": json.dumps(payload),
               "subtype": "hook_response", "exit_code": 0, "outcome": "success"}
        assert native_events("claude", [row], tmp_path, Path(TARGET))[0]["guard_denial"] == (choice == "deny")
        for change in [{"outcome": "error"}, {"exit_code": 1}, {"subtype": "hook_started"}]:
            assert not native_events("claude", [row | change], tmp_path, Path(TARGET))[0]["guard_denial"]


@pytest.mark.parametrize("extra", [None, "", "null", "[]", '{"01":["other"]} # note'])
def test_pr135_pending_variants(project, install, extra):
    args, _ = install("phase", "plugin", "disabled")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    git(project, "config", "core.autocrlf", "false")
    roadmap_gate(project, False)
    if extra is None:
        road = project / PLANNING / "ROADMAP.md"
        road.write_bytes(road.read_bytes().replace(b"\n", b"\r\n"))
    else:
        state = project / PLANNING / "STATE.md"
        state.write_text(state.read_text().replace("current_phase:", f"registered_branches: {extra}\ncurrent_phase:"))
    commit(project, "record pending plan")
    decision(guard(project, "codex"), "approval")
    decision(guard(project, "codex", event(project, "codex", (".planning/ROADMAP.md",))))


def test_pr135_approval_location(project, install):
    args, _ = install("milestone", "plugin", "disabled")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    milestone(project, True)
    path = project / INTAKE
    quote = path.read_text().splitlines()[-1]
    path.write_text(path.read_text() + "\n## Notes\n" + quote + "\n")
    commit(project, "docs(phase-3): quote old approval")
    decision(guard(project, "codex"), "approval")
    path.write_text("## Phase 3 delegated approval\n\n  " + quote + "  \n")
    commit(project, "docs(phase-3): approve")
    decision(guard(project, "codex"))


@pytest.mark.parametrize("harness", ["codex", "claude"])
def test_pr135_absolute_alias(project, install, tmp_path, harness):
    args, _ = install("phase", "plugin", "sync")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    roadmap_gate(project, False)
    alias = tmp_path / "alias"
    alias.symlink_to(project, target_is_directory=True)
    for path, expected in [(".planning/ROADMAP.md", None), (TARGET, "approval")]:
        request = event(project, harness, (str(alias / path),))
        decision(guard(project, harness, request), expected)


def test_pr135_codex_denial_signal(monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(Path(__file__).parent / "workflow_routing"))
    from run_write_guard import native_events
    for name, status, kind, expected in [
        ("preToolUse", "blocked", "feedback", True),
        ("preToolUse", "failed", "error", False),
        ("preToolUse", "blocked", "error", False),
        ("userPromptSubmit", "blocked", "feedback", False),
    ]:
        run = {"eventName": name, "sourcePath": str(tmp_path / ".codex/hooks.json"), "status": status,
               "entries": [{"kind": kind, "text": "dev-tools: pending"}]}
        row = {"method": "hook/completed", "params": {"run": run}}
        assert native_events("codex", [row], tmp_path, Path(TARGET))[0]["guard_denial"] == expected


def test_pr135_double_quoted_branches(project, install):
    args, _ = install("phase", "plugin", "disabled")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    roadmap_gate(project, False)
    state = project / PLANNING / "STATE.md"
    quoted = json.dumps(json.dumps({"01": ["other"]}))
    state.write_text(state.read_text().replace("current_phase:", f"registered_branches: {quoted}\ncurrent_phase:"))
    commit(project, "register secondary")
    git(project, "switch", "-qc", "other")
    decision(guard(project, "codex"), "approval")


@pytest.mark.parametrize("harness", ["codex", "claude"])
@pytest.mark.parametrize("update", ["note", "comment", "advance", "registration"])
def test_approval_survives_metadata_but_never_rebinds_a_changed_plan(project, install, harness, update):
    args, _ = install("phase", "plugin", "plugin")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    roadmap_gate(project, True)
    state = project / PLANNING / "STATE.md"
    road = project / PLANNING / "ROADMAP.md"
    plan = project / PLANNING / "phases/01-fixture/01-01-PLAN.md"
    approved = plan.read_bytes()
    plan.write_text("Changed plan\n")
    commit(project, "change the plan after approval")
    decision(guard(project, harness), "approval")
    if update == "note":
        state.write_text(state.read_text() + "\nProgress note\n")
    elif update == "comment":
        state.write_text(state.read_text().replace("plan_approved", "plan_approved # progress"))
    elif update == "advance":
        for path in (state, road):
            path.write_text(path.read_text().replace("plan_approved", "implemented"))
    else:
        state.write_text(state.read_text().replace("phase_branch:", 'registered_branches: {"01":["other"]}\nphase_branch:'))
    commit(project, "update state without approving a new plan")
    decision(guard(project, harness), "approval")
    plan.write_bytes(approved)
    commit(project, "restore the approved plan")
    decision(guard(project, harness))
    for status in ("context_approved", "plan_approved"):
        for path in (state, road):
            path.write_text(path.read_text().replace("implemented", status).replace("plan_approved", status)
                            .replace("context_approved", status))
        plan.write_text("New plan\n")
        commit(project, f"record {status}")
    decision(guard(project, harness))


@pytest.mark.parametrize("provider", ["dvtp", "dvtm"])
@pytest.mark.parametrize("selection", [None, "a" * 64, "invalid"], ids=["files", "prerequisites", "malformed"])
def test_guard_plan_set_identity(project, tmp_path, provider, selection):
    from test_workflow_routing_setup import installed_setup, paired_plugin

    plugin = paired_plugin(tmp_path, provider)
    check_exit(installed_setup(project, plugin, "apply", "--workflow", "phase", "--codex", "plugin",
                               "--codex-plugin-root", plugin, "--write-guard"), 0)
    phase_tool = runpy.run_path(str(plugin / "skills/process-phase/scripts/phase_tool.py"))
    roadmap_gate(project, True)
    folder = project / PLANNING / "phases/01-fixture"
    second = write(folder, "01-02-PLAN.md", "# Second plan\n")
    files = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.glob("*-PLAN.md")}
    digest = phase_tool["plan_set_id"](files, selection)
    state = project / PLANNING / "STATE.md"
    phase_tool["update_frontmatter"](state, {"dedup_plan_sets": json.dumps({"01": digest}, sort_keys=True)})
    catalog = dict(version=1, phase="01", files=files)
    if selection is not None:
        catalog["prerequisites_sha256"] = selection
    manifest = folder / f"01-EVIDENCE/dedup/plan-sets/{digest}.json"
    phase_tool["dedup_publish"](project, manifest, catalog)
    commit(project, "record the two-plan approval")
    if selection == "invalid":
        # Even an internally consistent pointer cannot make this a SHA-256 digest.
        decision(guard(project, "codex"), "approval")
        return
    decision(guard(project, "codex"))
    for change in ({"prerequisites_sha256": "b" * 64}, {"unexpected": True}, {"version": True}):
        manifest.write_bytes(phase_tool["dedup_bytes"]({**catalog, **change}))
        commit(project, "alter the manifest without updating the approved pointer")
        decision(guard(project, "codex"), "approval")
    manifest.write_bytes(phase_tool["dedup_bytes"](catalog))
    second.write_text("Changed second plan\n")
    commit(project, "change the second plan after approval")
    decision(guard(project, "codex"), "approval")


def test_guard_reapproval_uses_committed_plan_set(project, install):
    args, _ = install("phase", "plugin", "disabled")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    roadmap_gate(project, True)
    state = project / PLANNING / "STATE.md"
    base = state.read_text()
    plan = project / PLANNING / "phases/01-fixture/01-01-PLAN.md"
    files = {plan.name: hashlib.sha256(b"Reapproved plan\n").hexdigest()}
    digest = hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()
    manifest = plan.parent / "01-EVIDENCE/dedup/plan-sets" / f"{digest}.json"
    plan.write_text("Reapproved plan\n")
    state.write_text(base.replace("current_phase:", 'dedup_plan_sets: {"01":"' + digest + '"}\ncurrent_phase:'))
    commit(project, "missing approval manifest")
    decision(guard(project, "codex"), "approval")
    write(project, manifest.relative_to(project), json.dumps({"version": 1, "phase": "01", "files": files}))
    commit(project, "record amended plan set")
    decision(guard(project, "codex"))
    manifest.write_text("{}")
    decision(guard(project, "codex"), "approval")
    git(project, "restore", str(manifest))
    plan.write_text("Not approved\n")
    state.write_text(state.read_text() + "\nProgress only\n")
    commit(project, "change plan with unrelated progress note")
    decision(guard(project, "codex"), "approval")


@pytest.mark.parametrize("token", ["`auto=true`", "`auto=true", "auto=true`", "`auto=false`"])
def test_inline_auto_approval(project, install, token):
    args, _ = install("milestone", "disabled", "plugin")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    body = "# Fixture phase 3 spec\n"
    write(project, SPEC, body)
    digest = hashlib.sha256(body.encode()).hexdigest()
    write(project, INTAKE, "## Phase 3 delegated approval\n\n"
          f"Under {token}, approve phase 3 spec SHA-256 `{digest}`.\n")
    commit(project, "docs(phase-3): approve spec")
    decision(guard(project, "claude"), None if token == "`auto=true`" else "approval")


def test_oversized_guard_diagnostic(project, install):
    args, _ = install("milestone", "disabled", "plugin")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    milestone(project, approved=True)
    request = event(project, "claude")
    request["tool_input"]["content"] = "x" * (1024 * 1024 - len(json.dumps(request)) + len("fixture"))
    decision(guard(project, "claude", request))
    request["tool_input"]["content"] += "x"
    result = guard(project, "claude", request)
    assert result.returncode == 1 and not result.stdout
    assert result.stderr == "dev-tools: write guard input exceeds 1 MiB\n"


@pytest.mark.parametrize("delivery", ["plugin", "sync"])
def test_prompt_only_companion(project, install, delivery):
    args, locators = install("phase", delivery, "disabled")
    directory = Path(locators[1]) / "skills" if locators else project / ".agents/skills"
    source = directory / "workflow-routing/scripts/prompt.py"
    original = source.read_bytes()

    def deliver(content):
        source.write_bytes(content)
        if delivery == "sync":
            receipt = project / ".devtools-receipt.json"
            data = json.loads(receipt.read_bytes())
            data["files"][source.relative_to(project).as_posix()]["sha256"] = hashlib.sha256(content).hexdigest()
            receipt.write_text(json.dumps(data))

    legacy = b'EVENT = "UserPromptSubmit"\n'
    deliver(legacy)
    check_exit(setup(project, "apply", *args), 0)
    before = snapshot(project)
    for action in ("preview", "apply"):
        result = setup(project, action, *args, "--write-guard")
        check_exit(result, 1)
        assert "write guard" in result.stderr
        assert snapshot(project) == before
    deliver(original)
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    deliver(legacy)
    check_exit(setup(project, "doctor", *locators), 1)


@pytest.mark.parametrize("workflow", ["phase", "milestone"])
def test_last_route_guidance(project, install, workflow):
    args, roots = install(workflow, "plugin", "disabled")
    agents = write(project, "AGENTS.md", "Owner policy\n")
    claude = write(project, "CLAUDE.md", "Local rules\n@AGENTS.md\n")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    agents.write_bytes(agents.read_bytes() + b"Owner footer\n")
    disable = ("--workflow", workflow, "--codex", "disabled")
    check_exit(setup(project, "apply", *disable, entry=Path(roots[1]) / PLUGIN_ENTRY), 0)
    assert agents.read_text().split() == "Owner policy Owner footer".split()
    assert claude.read_bytes() == b"Local rules\n@AGENTS.md\n"
    check_exit(setup(project, "doctor"), 0)
    check_exit(setup(project, "apply", *args), 0)
    assert agents.read_text().count("Open the owning skill") == 1


@pytest.mark.parametrize("workflow", ("phase", "milestone"))
def test_paired_guard(project, tmp_path, workflow):
    from test_workflow_routing_setup import SETTINGS, client_settings, installed_setup, paired_plugin

    providers = {"codex": "dvtm", "claude": "dvtp"}
    args = ["--workflow", workflow]
    for harness, provider in providers.items():
        client_settings(project, harness, dvtp=True, dvtm=True)
        plugin = paired_plugin(tmp_path, provider)
        args.extend([f"--{harness}", "plugin", f"--{harness}-plugin-root", plugin, f"--{harness}-provider", provider])
    check_exit(installed_setup(project, plugin, "apply", *args, "--write-guard"), 0)
    original = (project / SETTINGS).read_bytes()
    assert json.loads(original)["providers"] == providers
    (roadmap_gate if workflow == "phase" else milestone)(project, False)
    for harness, provider in providers.items():
        line = next(line for line in (project / "AGENTS.md").read_text().splitlines()
                    if line.startswith(f"- {harness}:"))
        assert f"`{provider}:" in line
        assert len(json.loads((project / FILES[harness]).read_bytes())["hooks"][EVENT]) == 1
        before = snapshot(project)
        decision(guard(project, harness), "approval")
        planning = PLANNING + "STATE.md" if workflow == "phase" else SPEC
        decision(guard(project, harness, event(project, harness, (planning,))))
        assert snapshot(project) == before
        config = json.loads(original)
        del config["providers"][harness]
        write(project, SETTINGS, json.dumps(config))
        decision(guard(project, harness))
        (project / SETTINGS).write_bytes(original)
    client_settings(project, "codex", dvtm=False, dvtp=True)
    decision(guard(project, "codex"))
    decision(guard(project, "claude"), "approval")


@pytest.mark.parametrize("harness", FILES)
@pytest.mark.parametrize("legacy", (False, True))
def test_paired_partial_guard(project, tmp_path, harness, legacy):
    from test_workflow_routing_hooks import callback, partial_settings
    from test_workflow_routing_setup import installed_setup, legacy_config, paired_plugin

    selected = "dvtp" if legacy else "dvtm"
    plugin = paired_plugin(tmp_path, selected)
    check_exit(installed_setup(project, plugin, "apply", "--workflow", "phase", f"--{harness}", "plugin",
                               f"--{harness}-plugin-root", plugin, "--write-guard"), 0)
    if legacy:
        legacy_config(project)
    roadmap_gate(project, False)
    decision(guard(project, harness), "approval")
    partial_settings(project, harness, selected)
    before = snapshot(tmp_path)
    decision(guard(project, harness), "approval")
    assert snapshot(tmp_path) == before
    partial_settings(project, harness, selected, disabled=True)
    before = snapshot(tmp_path)
    decision(guard(project, harness))
    assert callback(project, harness) == ""
    assert snapshot(tmp_path) == before


def test_paired_mixed_guard_change(project, tmp_path, install):
    from test_workflow_routing_setup import installed_setup

    args, roots = install("phase", "plugin", "sync")
    plugin = Path(roots[1])
    check_exit(installed_setup(project, plugin, "apply", *args, "--write-guard"), 0)
    roadmap_gate(project, False)
    before = snapshot(tmp_path)
    implicit = installed_setup(project, plugin, "apply", "--workflow", "phase", *roots, "--no-write-guard")
    check_exit(implicit, 1)
    assert "select --claude sync" in implicit.stderr
    for client in FILES:
        decision(guard(project, client), "approval")
    assert snapshot(tmp_path) == before
    check_exit(installed_setup(project, plugin, "apply", *args, "--no-write-guard"), 0)
    for client in FILES:
        decision(guard(project, client))
        assert EVENT not in json.loads((project / FILES[client]).read_bytes())["hooks"]


@pytest.mark.parametrize("operation", ("upgrade", "disable guard"))
def test_paired_split_controls(project, tmp_path, operation):
    from test_workflow_routing_setup import installed_setup, split_install

    codex, claude, roots = split_install(project, tmp_path)
    roadmap_gate(project, False)
    options = ["--workflow", "phase", *roots]
    if operation == "upgrade":
        for plugin in (codex, claude):
            with (plugin / PLUGIN_ENTRY).with_name("prompt.py").open("a") as stream:
                stream.write("\n# updated companion\n")
    else:
        options.append("--no-write-guard")
    before = snapshot(tmp_path)
    result = installed_setup(project, codex, "apply", *options)
    check_exit(result, 1)
    assert result.stderr.strip() == "claude: select --claude plugin to update its routing hooks"
    assert snapshot(tmp_path) == before
    options.extend(["--codex", "plugin", "--claude", "plugin"])
    check_exit(installed_setup(project, codex, "apply", *options), 0)
    check_exit(installed_setup(project, claude, "doctor", *roots), 0)
    for client in FILES:
        if operation == "upgrade":
            assert (project / HOOK).read_bytes() == (codex / PLUGIN_ENTRY).with_name("prompt.py").read_bytes()
            decision(guard(project, client), "approval")
        else:
            assert EVENT not in json.loads((project / FILES[client]).read_bytes())["hooks"]



@pytest.mark.parametrize("approval", ["pending", "approved", "stale"])
def test_historical_close_preserves_guard(project, install, approval):
    from test_workflow_routing_hooks import CLOSE_FILE, CLOSE_PLAN, close_text, closed, commit_record, observe_close

    args, _ = install("milestone", "plugin", "plugin")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    write(project, CLOSE_PLAN, "# Demo plan\n")
    commit(project, "Set up the guard and the milestone plan")
    base = git(project, "rev-parse", "HEAD")
    baseline = {}
    for with_close in (False, True):
        git(project, "reset", "--hard", base)
        if with_close:
            revision = commit_record(project, CLOSE_FILE, close_text(project))
            observe_close(project, closed(revision))
        milestone(project, approved=approval != "pending")
        if approval == "stale":
            write(project, SPEC, "Edited since the ruling.\n")
        before = snapshot(project)
        for client in FILES:
            group, = json.loads((project / FILES[client]).read_bytes())["hooks"][EVENT]
            handler, = group["hooks"]
            request = json.dumps(event(project, client)).encode()
            result = subprocess.run(handler["command"], shell=True, cwd=project, input=request,
                                    capture_output=True, timeout=2.5)
            assert (result.returncode, result.stderr) == (0, b"")
            if approval == "approved":
                assert result.stdout == b""
            else:
                assert json.loads(result.stdout) == {"hookSpecificOutput": {
                    "hookEventName": EVENT, "permissionDecision": "deny",
                    "permissionDecisionReason": "dev-tools: milestone phase-3 needs revision-bound "
                                                "spec approval in auto-intake.md",
                }}
            if with_close:
                assert result.stdout == baseline[client]
            else:
                baseline[client] = result.stdout
        assert snapshot(project) == before
