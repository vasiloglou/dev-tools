"""Offline readiness regressions using the delivered routing and upgrade CLIs."""

import argparse
import json
import math
import os
from pathlib import Path
import platform
import runpy
import re
import shutil
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace

import pytest

from test_commit_install import DEST, FEATURE_COMMAND, ROOT, feature_handlers, feature_snapshot, put_json
from test_consumer_audit import commit, git, isolated, trusted
from test_feature_choices import (
    MANIFEST, ROUTE, approve, choices, copies, deliver, invoke, next_patch, read,
    release_version, route, w,
)
from test_workflow_routing_hooks import FILES
from test_workflow_routing_setup import PLUGIN_ENTRY, write


SCOPES = [("dvtp", "phase", "codex"), ("dvtm", "milestone", "claude")]


def routing(root, package, action, *args):
    before = feature_snapshot(root.parent) if action != "apply" else None
    done = trusted(package, root, PLUGIN_ENTRY, action, "--project", ".", *args)
    assert done.returncode == 0, (action, done.returncode, done.stderr)
    if before is not None:
        assert feature_snapshot(root.parent) == before
    return done


def plugin_args(package, workflow, client):
    return ["--workflow", workflow, "--" + client, "plugin", f"--{client}-plugin-root", package]


@pytest.fixture
def fresh(tmp_path):
    root = tmp_path.resolve() / "project"
    root.mkdir()
    git(root, "init", "-q", "--template=", "-b", "main")
    write(root, ".devtools/project.md", "# Fixture policy\n")
    write(root, "src/reader.py", 'raise RuntimeError("consumer code must stay inert")\n')
    commit(root)
    return root


def test_legacy_route_only_stays_usable(fresh, copies):
    """A routing-only install neither grants automatic inspection nor needs a new plan."""
    package = copies / "dvtp"
    args = plugin_args(package, "phase", "codex")
    routing(fresh, package, "apply", *args)
    saved = read(fresh / ROUTE)
    assert saved["workflow"] == "phase" and saved["providers"] == {"codex": "dvtp"}
    hooks = read(fresh / FILES["codex"])["hooks"]
    assert set(hooks) == {"UserPromptSubmit", "PostToolUse", "Stop"} and len(hooks["UserPromptSubmit"]) == 1
    before = feature_snapshot(fresh)
    repeat = routing(fresh, package, "apply", *args)
    assert "update " not in repeat.stdout and feature_snapshot(fresh) == before
    doctor = routing(fresh, package, "doctor", "--codex-plugin-root", package)
    assert "phase routing is configured" in doctor.stdout and "unverified" in doctor.stdout
    resolved = routing(fresh, package, "resolve", "--harness", "codex", "--requested", "phase")
    assert (resolved.stdout, remaining_entry_diagnostics(resolved.stderr)) == ("phase\n", "")


@pytest.mark.parametrize("provider,workflow,client", SCOPES)
def test_t1_routing_preview_offers_readiness_scope(fresh, copies, provider, workflow, client):
    """An explicit preview should tell the owner what remains beyond routing."""
    package = copies / provider
    result = routing(fresh, package, "preview", *plugin_args(package, workflow, client))
    assert f"+++ b/{ROUTE}" in result.stdout and f"+++ b/{FILES[client]}" in result.stdout
    assert "UserPromptSubmit" in result.stdout
    # Hook source in the proposed diff can mention a feature without offering it.
    offer = "\n".join(line for line in result.stdout.splitlines()
                      if not line.startswith(("+", "-", "@@")))
    scope = {
        "choices": r"choices?|decisions?", "component scope": r"component scope|source roots?",
        "catalog": r"catalog", "graph": r"graph", "ownership": r"ownership",
        "commit hook": r"commit hook|pre-commit", "CI": r"\bCI\b|pull.request checks?",
        "capture": r"capture", "trials": r"trials?|comparison",
    }
    missing = [name for name, pattern in scope.items() if not re.search(pattern, offer, re.I)]
    assert not missing, "routing preview omitted " + ", ".join(missing)
    assert re.search(r"preview|review|opt.in", offer, re.I), "no next action for readiness setup"


def verify_release_change(w, release, workflow, client):
    """Change just the release identity. Verify the choices CLI sees no other gap."""
    scope = dict(workflow=workflow, client=client, release=release)
    current = invoke(w, 0, **scope)
    assert current["acknowledged"] and current["action"] is None
    version = next_patch(release_version(release))
    if (release / MANIFEST).is_file():
        put_json(release / MANIFEST, dict(read(release / MANIFEST), version=version))
    else:
        (release / "devtools/PLUGIN_VERSION").write_text(version + "\n")
    drift = invoke(w, 1, **scope)
    assert drift["release"] == version and not drift["acknowledged"]
    assert drift["features"] == current["features"] and drift["units"] == current["units"]
    assert "acknowledge" in drift["action"] and version in drift["action"]
    return version


def remaining_entry_diagnostics(text, docs_dir="docs/components", verified=False):
    """The entry diagnostics without the component-index warning. An unverified index gives exactly
    one such warning; a verified one gives none (issue 261)."""
    lines = text.splitlines(keepends=True)
    warnings = [line for line in lines if line.startswith(f"{docs_dir}/COMPONENTS.md: ")]
    if verified:
        assert not warnings, warnings
        return text
    warning, = warnings
    assert re.search(r": (missing_catalog|starter_with_source|entry_gap|unassigned|stale_output|"
                     r"missing_proof|stale_proof|unsupported_source|ambiguous_scope)\. .+retry search", warning)
    return "".join(line for line in lines if line != warning)


def require_upgrade_action(text, version):
    lines = [line for line in text.splitlines() if line.strip()]
    assert len(lines) == 1, f"expected one upgrade action for {version}, got {len(lines)} lines"
    assert re.search(r"version|release|upgrade|" + re.escape(version), lines[0], re.I)
    assert re.search(r"preview|review|acknowledge|inspect|reconcile", lines[0], re.I)
    assert "/" not in lines[0] and "\\" not in lines[0]


@pytest.mark.parametrize("provider,workflow,client", SCOPES)
def test_t3_explicit_workflow_entry_signals_upgrade(w, provider, workflow, client):
    """Explicit entry can compare a public acknowledgement without starting monitoring."""
    package = shutil.copytree(w.copies / provider, w.box / "installed" / provider)
    route(w, workflow, codex="disabled" if client == "claude" else provider,
          claude="disabled" if client == "codex" else provider)
    write(w.root, ".devtools/project.md", "# Fixture policy\n")
    routing(w.root, package, "apply", *plugin_args(package, workflow, client))
    approve(w, choices(workflow, client, comparison="decline"),
            workflow=workflow, client=client, release=package)
    commit(w.root)
    selector = ["resolve", "--harness", client, "--requested", workflow]
    before = routing(w.root, package, *selector)
    assert before.stdout == workflow + "\n"
    version = verify_release_change(w, package, workflow, client)
    after = routing(w.root, package, *selector)
    assert after.stdout == before.stdout  # Existing selectors consume this exact value.
    assert version not in before.stderr
    assert not remaining_entry_diagnostics(before.stderr)
    require_upgrade_action(remaining_entry_diagnostics(after.stderr), version)
    assert after.stderr != before.stderr, "an unchanged notice cannot identify the release transition"


def sync_again(w, count):
    result = subprocess.run([sys.executable, "-I", "-B", w.source / "devtools/sync.py",
                             "apply", "--project", w.root, "--source", w.source, "--as-is"],
                            cwd=w.root, env=w.env, text=True, capture_output=True, timeout=30)
    assert result.returncode == 0, result.stderr
    summary, = [line for line in result.stdout.splitlines() if line.startswith("applied: ")]
    assert json.loads(summary.removeprefix("applied: ")) == {"keep": count}
    return result.stdout.splitlines() + result.stderr.splitlines()


def test_t3_complete_sync_signals_release_only_upgrade(w):
    """A keep-only sync can change the release with no omissions or changed tools."""
    w.source = shutil.copytree(w.source, w.box / "source")
    receipt = deliver(w)
    approve(w, choices("phase", "claude", comparison="decline"), client="claude", release=w.source)
    commit(w.root)
    saved = w.path.read_bytes()
    count = len(receipt["files"])
    assert count > 0
    before = sync_again(w, count)
    version = verify_release_change(w, w.source, "phase", "claude")
    after = sync_again(w, count)
    assert w.path.read_bytes() == saved
    # Existing reachability advice is independent of the release acknowledgement.
    require_upgrade_action("\n".join(line for line in after if line not in before), version)


RECEIPT = ".devtools/workflow-routing/hooks.json"
CUSTOM = {"hooks": [{"type": "command", "command": "echo private-marker"}]}
SESSION = "synthetic-session"


def setup(w, action, *args, code=0, release=None):
    package = release or w.package
    done = subprocess.run([sys.executable, "-I", "-B", package / PLUGIN_ENTRY, action,
                           "--project", ".", *args], cwd=w.root, env=w.env,
                          capture_output=True, text=True, timeout=30)
    assert done.returncode == code, (action, done.returncode, done.stderr)
    return done


def proposal(w, args, release=None):
    before = feature_snapshot(w.box)
    text = setup(w, "preview", *args, release=release).stdout
    assert feature_snapshot(w.box) == before
    for word in ("SessionStart", "permission", "component", "catalog", "graph", "ownership",
                 "commit hook", "CI", "capture", "trials", "choices", "unverified"):
        assert word in text
    assert "private-marker" not in text
    token, = re.findall(r"^Approval token (\S+)$", text, re.M)
    return [*args, "--approve", token]


def select(w, client="codex", workflow="phase", provider="dvtm", target="main"):
    w.client, w.workflow, w.package = client, workflow, w.copies / provider
    w.env.update(DVT_READINESS_ROOT=str(w.package))
    route(w, workflow, **{client: provider, "claude" if client == "codex" else "codex": "disabled"})
    write(w.root, ".devtools/project.md", "# Project policy\n")
    return [*plugin_args(w.package, workflow, client), "--readiness", "--target", target]


def consent(w, decision="allow", *extra, code=0):
    return setup(w, "permission", "--harness", w.client, "--decision", decision, *extra, code=code)


def enter(w, docs_dir="docs/components", verified=False):
    result = setup(w, "resolve", "--harness", w.client, "--requested", w.workflow)
    assert result.stdout == w.workflow + "\n"
    return remaining_entry_diagnostics(result.stderr, docs_dir, verified)


def invocation(w):
    groups = read(w.root / FILES[w.client])["hooks"]["SessionStart"]
    command, = [handler["command"] for group in groups for handler in group["hooks"]
                if "DVT_READINESS_ROOT" in handler["command"]]
    payload = json.dumps(dict(hook_event_name="SessionStart", cwd=str(w.root), session_id=SESSION,
                              prompt="private-marker"))
    return dict(args=["/bin/sh", "-c", command], cwd=w.root, env=w.env, input=payload,
                capture_output=True, text=True, timeout=10)


def event(w, expected="", **overrides):
    done = subprocess.run(**(invocation(w) | overrides))
    assert done.returncode == 0 and not done.stderr
    assert len(done.stdout.splitlines()) == int(bool(expected)), done.stdout
    assert expected.lower() in done.stdout.lower(), done.stdout
    assert not any(secret in done.stdout for secret in ("private-marker", SESSION, "/", "\\"))
    return done.stdout


@pytest.mark.parametrize("provider", ["dvtp", "dvtm"])
@pytest.mark.parametrize("workflow", ["phase", "milestone"])
@pytest.mark.parametrize("client", ["codex", "claude"])
def test_t1_setup_scope(w, provider, workflow, client):
    args = select(w, client, workflow, provider)
    put_json(w.root / FILES[client], {"other": "private-marker", "hooks": {"SessionStart": [CUSTOM]}})
    result = setup(w, "preview", *args)
    assert "Starter coverage is unverified" in result.stdout and "Blocked" in result.stdout
    approved = proposal(w, [*args, "--write-guard"])
    setup(w, "apply", *approved)
    settings = read(w.root / FILES[client])
    assert settings["other"] == "private-marker"
    observer = {"PostToolUse", "Stop"} | ({"UserPromptExpansion"} if client == "claude" else set())
    assert set(settings["hooks"]) == {"UserPromptSubmit", "SessionStart", "PreToolUse"} | observer
    assert len(settings["hooks"]["SessionStart"]) == 2 and settings["hooks"]["SessionStart"][0] == CUSTOM
    assert read(w.root / RECEIPT)["current"]["startup"]["target"] == "main"
    event(w, "permission")
    consent(w)
    event(w, "choices")
    assert "choices" in enter(w)


def ready(w, client="codex", workflow="phase", provider="dvtm", target="main"):
    """A real managed hook, indexed source, inactive trial and no usage journal or live client."""
    args = select(w, client, workflow, provider, target)
    done = trusted(w.package, w.root, FEATURE_COMMAND, "--prepare-manual")
    assert not done.returncode, done.stderr
    git(w.root, "config", "--local", "core.hooksPath", str(DEST / "hooks"))
    put_json(w.root / ".devtools/components_index.settings.json",
             dict(package_dir="src", import_prefix="demo", docs_dir="docs/components",
                  script_path=str(DEST / "plugin/skills/components/scripts/components_index.py")))
    write(w.root, "docs/components/COMPONENTS.md",
          "# Components\n[Modules](modules/demo.md)\n\n### demo.app\n- does: Read\n"
          "- verbs: read\n- status: canonical\n- modules: src/demo/cli.py\n")
    write(w.root, "docs/components/modules/demo.md", "# demo\n")
    feature_handlers(w.root, 1, client, provider, w.package / "skills", w.box / "private-marker")
    setup(w, "apply", *proposal(w, args))
    rows = choices(workflow, client, graph="decline", reachability="decline",
                   project_rules="decline", ownership="decline")
    approve(w, rows, client=client, workflow=workflow, release=w.package)
    commit(w.root)
    consent(w)
    return args


@pytest.mark.parametrize("provider,workflow,client", SCOPES)
def test_t3_delivered_startup(w, provider, workflow, client):
    ready(w, client, workflow, provider)
    before = feature_snapshot(w.box)
    event(w)
    assert not enter(w)
    assert feature_snapshot(w.box) == before
    (w.root / "docs/components/modules/demo.md").unlink()
    event(w, "index")
    assert "index" in enter(w)


@pytest.mark.parametrize("mixed", [False, True])
def test_t1_synced_setup(w, mixed):
    synced_setup(w, mixed)


def synced_setup(w, mixed):
    deliver(w)
    write(w.root, ".devtools/project.md", "# Fixture policy\n")
    w.client = "claude"
    args = ["--workflow", "phase", "--claude", "sync", "--readiness", "--target", "main",
            "--sync-root", w.source]
    release = w.package if mixed else w.source
    if mixed:
        put_json(w.root / ".devtools/phase_tool.settings.json",
                 dict(package_prefix="myapp", phase_branch_check=True))
        args += ["--codex", "plugin", "--codex-plugin-root", w.package]
    else:
        route(w, codex="disabled", claude="sync")
    approved = proposal(w, args, release=release)
    setup(w, "apply", *approved, release=release)
    assert "SessionStart" in read(w.root / FILES["claude"])["hooks"]
    w.env["DVT_READINESS_ROOT"] = str(w.source)
    event(w, "permission")
    setup(w, "permission", "--harness", "claude", "--decision", "allow", release=w.source)
    event(w, "choices")
    git(w.root, "config", "--local", "core.hooksPath", str(DEST / "hooks"))
    write(w.root, "src/myapp/app.py", "def run(): pass\n")
    write(w.root, "docs/components/COMPONENTS.md", "# Components\n[Source](modules/_root.md)\n")
    write(w.root, "docs/components/modules/_root.md", "# Source\n")
    rows = choices("phase", "claude", graph="decline", ownership="decline", project_rules="decline",
                   reachability="decline", capture="decline", comparison="decline")
    approve(w, rows, client="claude", release=w.source)
    event(w)
    assert not remaining_entry_diagnostics(setup(w, "resolve", "--harness", "claude", release=w.source).stderr)
    if mixed:
        w.client = "codex"
        w.env["DVT_READINESS_ROOT"] = str(w.package)
        event(w, "permission")


@pytest.mark.parametrize("at", ["instructions", "handler", "route", "receipt"])
def test_t2_interruption_and_repeat(w, monkeypatch, at):
    args = select(w)
    (w.root / ROUTE).unlink()
    put_json(w.root / FILES[w.client], {"hooks": {"SessionStart": [CUSTOM]}})
    approved = proposal(w, args)
    before = feature_snapshot(w.box)
    assert "approve" in setup(w, "apply", *args, code=1).stderr
    assert feature_snapshot(w.box) == before
    main = runpy.run_path(str(w.package / PLUGIN_ENTRY))["main"]
    original = main.__globals__["atomic_write"]
    stop = {"instructions": "AGENTS.md", "handler": FILES[w.client], "route": ROUTE,
            "receipt": RECEIPT}[at]

    def interrupt(path, data, mode):
        if path == w.root / stop and (at != "receipt" or "previous" not in json.loads(data)):
            raise OSError("interrupted")
        original(path, data, mode)

    monkeypatch.chdir(w.root)
    monkeypatch.setattr(os, "environ", w.env.copy())
    monkeypatch.setitem(main.__globals__, "atomic_write", interrupt)
    assert main(["apply", "--project", ".", *map(str, approved)]) == 2
    setup(w, "apply", *approved)
    assert "previous" not in read(w.root / RECEIPT)
    hooks = read(w.root / FILES[w.client])["hooks"]
    assert len(hooks["SessionStart"]) == 2 and hooks["SessionStart"][0] == CUSTOM
    assert len(hooks["UserPromptSubmit"]) == 1
    before = feature_snapshot(w.box)
    assert "update " not in setup(w, "apply", *approved).stdout
    assert feature_snapshot(w.box) == before


@pytest.mark.parametrize("change", ["policy", "settings", "target", "head", "choices", "mode"])
def test_t2_stale_approval(w, change):
    args = select(w)
    approved = proposal(w, args)
    if change == "policy":
        write(w.root, ".devtools/project.md", "# Edited\n")
    elif change == "settings":
        put_json(w.root / FILES[w.client], {"extra": True})
    elif change == "target":
        approved[approved.index("main")] = "HEAD"
    elif change == "head":
        commit(w.root)
    elif change == "choices":
        put_json(w.path, dict(version=1, choices=[], acknowledgements=[]))
    else:
        (w.root / ".devtools/project.md").chmod(0o600)
    before = feature_snapshot(w.box)
    assert "stale" in setup(w, "apply", *approved, code=1).stderr
    assert feature_snapshot(w.box) == before


@pytest.mark.parametrize("change", ["edit", "duplicate", "unowned"])
def test_t2_ownership(w, change):
    args = select(w)
    setup(w, "apply", *proposal(w, args))
    path = w.root / FILES[w.client]
    doc = read(path)
    groups = doc["hooks"]["SessionStart"]
    if change == "edit":
        groups[0]["hooks"][0]["command"] = "echo user-owned"
    elif change == "duplicate":
        groups.append(groups[0])
    else:
        receipt = read(w.root / RECEIPT)
        del receipt["current"]["startup"]
        put_json(w.root / RECEIPT, receipt)
    put_json(path, doc)
    before = feature_snapshot(w.box)
    assert "SessionStart" in setup(w, "preview", *args, code=1).stderr
    assert feature_snapshot(w.box) == before


def test_t2_integration_target_and_refresh(w):
    args = select(w)
    for invalid in ("../main", "main^", "unresolved", ""):
        before = feature_snapshot(w.box)
        result = setup(w, "preview", *args[:-1], invalid, code=1)
        assert "integration target" in result.stderr
        assert feature_snapshot(w.box) == before
    setup(w, "apply", *proposal(w, args))
    assert "Integration target main" in setup(w, "preview", *args[:-2]).stdout
    assert "readiness" in setup(w, "apply", *args[:-3], code=1).stderr
    git(w.root, "branch", "integration")
    consent(w)
    setup(w, "apply", *proposal(w, [*args[:-1], "integration"]))
    event(w, "permission")


def test_t3_selected_release_and_target(w):
    w.copies = shutil.copytree(w.copies / "dvtm", w.box / "copy/dvtm").parent
    ready(w)
    event(w)
    path = w.package / MANIFEST
    original = read(path)
    put_json(path, dict(original, version=next_patch(original["version"])))
    event(w, "release")
    require_upgrade_action(enter(w), "release")
    put_json(path, original)
    event(w, "release", env=dict(w.env, DVT_READINESS_ROOT=str(w.source)))
    write(w.root, ".codex/config.toml", '[plugins."dvtm@dvt"]\nenabled=false\n')
    event(w, "release")
    blocked = setup(w, "resolve", "--harness", "codex", "--requested", "phase", code=1)
    assert "provider" in blocked.stderr and not blocked.stdout
    write(w.root, ".codex/config.toml", '[plugins."dvtm@dvt"]\nenabled=true\n')
    git(w.root, "branch", "-m", "renamed")
    event(w, "review")


def test_t3_local_only(w):
    ready(w, target="HEAD")
    event(w, "local-only")
    assert "Local-only" in enter(w)


def test_t4_no_settings_before_permission(w):
    ready(w)
    # Inject an independent read trap into the actual isolated interpreter.
    # No consumer Python or real settings are on this path.
    import shlex
    _, _, _, _, _, bootstrap, client = shlex.split(invocation(w)["args"][-1])
    guard = """
import os, sys
def stop(name, args):
    if name == "open" and ".codex" in str(args[0]):
        os._exit(91)
sys.addaudithook(stop)
"""
    trapped = [sys.executable, "-I", "-B", "-c", guard + bootstrap, client]
    active = list((w.home / ".local/state/dev-tools-readiness").glob("*.json"))
    assert len(active) == 1 and active[0].stat().st_mode & 0o777 == 0o600
    assert subprocess.run(**(invocation(w) | {"args": trapped})).returncode == 91
    consent(w, "decline")
    event(w, args=trapped)
    assert "Monitoring off" in enter(w)
    consent(w, "revoke")
    assert not active[0].exists()
    event(w, "permission", args=trapped)
    assert "permission" in enter(w)
    consent(w, "allow", "--days", "0", code=1)
    consent(w)
    grant = read(active[0])
    assert grant.keys() == {"scope", "expires", "decision"} and str(w.root) not in str(grant)
    for altered in (dict(grant, expires=1), dict(grant, scope="0" * 64), dict(grant, decision="other")):
        put_json(active[0], altered)
        event(w, "permission", args=trapped)
    consent(w)
    copy = shutil.copytree(w.package, w.box / "release/dvtm")
    event(w, "permission", args=trapped, env=dict(w.env, DVT_READINESS_ROOT=str(copy)))
    event(w, "review", args=trapped, input="malformed private-marker")
    event(w, "trusted", args=trapped, env=dict(w.env, DVT_READINESS_ROOT=str(w.root)))


def test_t4_disabled_client(w):
    args = select(w)
    setup(w, "apply", *proposal(w, args))
    old = invocation(w)
    args = ["--workflow", "phase", "--codex", "disabled", "--claude", "plugin",
            "--claude-plugin-root", w.package, "--readiness", "--target", "main"]
    setup(w, "apply", *proposal(w, args))
    assert "SessionStart" not in read(w.root / FILES["codex"])["hooks"]
    done = subprocess.run(**old)
    assert (done.returncode, done.stdout, done.stderr) == (0, "", "")


def linked_checkout(w):
    linked = w.box / "linked"
    git(w.root, "worktree", "add", "-q", "-b", "linked", str(linked))
    w.root = linked
    names = [FILES[w.client]] + ([".claude/settings.local.json"] if w.client == "claude" else [])
    definitions = [read(linked / name)["hooks"] for name in names]
    hooks = {event: [handler for obj in definitions for group in obj.get(event, [])
                     for handler in group["hooks"]] for event in ("SessionStart", "UserPromptSubmit", "PostToolUse", "Stop")}
    return dict(version=1, session=SESSION, checkout=str(linked), harness=w.client,
                definitions=definitions, hooks=hooks)


@pytest.mark.parametrize("provider,workflow,client", SCOPES)
def test_t6_effective_producers(w, provider, workflow, client):
    ready(w, client, workflow, provider)
    grants = w.home / ".local/state/dev-tools-readiness"
    original, = grants.glob("*.json")
    view = linked_checkout(w)
    event(w, "permission")
    consent(w)
    linked, = set(grants.glob("*.json")) - {original}
    shutil.copyfile(original, linked)
    event(w, "permission")
    consent(w)
    event(w, "inspect effective")
    assert "effective" in enter(w)
    w.env.update(DVT_EFFECTIVE_HANDLERS=json.dumps(view), DVT_READINESS_SESSION=SESSION)
    event(w)
    assert not enter(w)
    for key, value in (("checkout", str(w.box / "project")), ("harness", "other"), ("session", "old"),
                       ("fresh", False), ("definitions", []), ("hooks", {})):
        w.env["DVT_EFFECTIVE_HANDLERS"] = json.dumps(dict(view, **{key: value}))
        event(w, "inspect effective")
    # Duplicate the capture producer, not the routing observer, which must stay single.
    view["hooks"]["Stop"] += [h for h in view["hooks"]["Stop"] if "--observe" not in h.get("command", "")]
    w.env["DVT_EFFECTIVE_HANDLERS"] = json.dumps(view)
    event(w, "capture")


def test_t6_silence_never_arms_a_governed_turn(tmp_path):
    from test_governed_completion import cli, procedural, refused, save

    box = tmp_path.resolve()
    project, release, args, _, _ = procedural(box)
    world = SimpleNamespace(box=box, root=project, package=release, client="codex",
                            workflow="milestone", env=isolated(box))
    world.env["DVT_READINESS_ROOT"] = str(release)
    write(project, ".devtools/project.md", "# Project policy\n")
    feature_handlers(project, 1, "codex", release.name, release / "skills", box / "private-marker")
    options = [*plugin_args(release, "milestone", "codex"), "--readiness", "--target", "target"]
    setup(world, "apply", *proposal(world, options))
    save(project)
    docs_dir = read(project / ".devtools/components_index.settings.json")["docs_dir"]
    for decision in ("allow", "decline"):
        consent(world, decision)
        event(world)
        expected = "Monitoring off by local choice. Check mandatory evidence at entry.\n" if decision == "decline" else ""
        assert enter(world, docs_dir, verified=True) == expected  # procedural() verified this index
        proof = dict(session=SESSION, journal=str(box / "private-marker/absent.json"))
        refused(cli(project, release / FEATURE_COMMAND.with_name("governed.py"),
                    "enter", *args, data=proof, turn="unarmed"), "fresh")


@pytest.mark.parametrize("change", ["timeout", "bootstrap", "forged"])
def test_r1_startup_migration(w, change):
    args = select(w)
    native = w.root / FILES[w.client]
    put_json(native, {"hooks": {"SessionStart": [CUSTOM]}})
    setup(w, "apply", *proposal(w, args))
    consent(w)
    old = read(w.root / RECEIPT)
    saved = old["current"]["startup"]["groups"][w.client]
    if change == "forged":
        saved["hooks"][0]["command"] = "echo unowned"
        settings = read(native)
        settings["hooks"]["SessionStart"][1] = saved
        put_json(native, settings)
        put_json(w.root / RECEIPT, old)
        before = feature_snapshot(w.box)
        assert "startup" in setup(w, "preview", *args, code=1).stderr
        assert feature_snapshot(w.box) == before
        return

    # Model the next delivery in a disposable copy. The old receipt and hooks stay intact.
    new = shutil.copytree(w.package, w.box / "upgrade" / w.package.name)
    outgoing = release_version(new)
    version = next_patch(outgoing)
    put_json(new / MANIFEST, dict(read(new / MANIFEST), version=version))
    module = new / Path(PLUGIN_ENTRY).with_name("hook_setup.py")
    source = module.read_text()
    start = source.index("def startup_group(")
    end = source.index("\n\n", start)
    body = source[start:end]
    if change == "timeout":
        updated = body.replace('"timeout": 3', '"timeout": 4')
    else:
        updated = body.replace("shlex.quote(BOOTSTRAP)", 'shlex.quote("# updated\\n" + BOOTSTRAP)')
    assert body != updated
    # The simulated upgrade must retain the outgoing release's vetted pair.
    module.write_text(source[:start] + updated + source[end:] +
                      f"\nSTARTUP_HISTORY[{outgoing!r}] = STARTUP_V1\n")
    w.package = new
    w.env["DVT_READINESS_ROOT"] = str(new)
    args = [*plugin_args(new, w.workflow, w.client), "--readiness", "--target", "main"]
    approved = proposal(w, args)
    setup(w, "apply", *approved)
    current = read(w.root / RECEIPT)["current"]["startup"]
    assert current["releases"][w.client] == version
    group = current["groups"][w.client]
    assert group != saved and read(native)["hooks"]["SessionStart"] == [CUSTOM, group]
    assert "configured" in setup(w, "doctor", "--codex-plugin-root", new).stdout
    event(w, "permission")
    assert "permission" in enter(w)


def effective(w, view):
    w.env.update(DVT_EFFECTIVE_HANDLERS=json.dumps(view), DVT_READINESS_SESSION=SESSION)


@pytest.mark.parametrize("case", ["lost-stop", "lost-submit", "startup", "root", "path",
                                  "route", "guard", "old-guard", "unrelated"])
def test_r1_inherited_handlers(w, case):
    args = ready(w, "claude", "milestone")
    setup(w, "apply", *proposal(w, [*args, "--write-guard"]))
    commit(w.root)
    view = linked_checkout(w)
    project, local = view["definitions"]
    hooks = view["hooks"]
    hooks["PreToolUse"] = project["PreToolUse"][0]["hooks"].copy()
    consent(w)
    effective(w, view)
    event(w)
    if case.startswith("lost-"):
        name = "Stop" if case == "lost-stop" else "UserPromptSubmit"
        project.setdefault(name, []).extend(local[name])
        path = w.root / FILES[w.client]
        put_json(path, dict(read(path), hooks=project))
        handler, = local[name][0]["hooks"]
        assert hooks[name].count(handler) == 1
        hooks[name].append(handler)
        effective(w, view)
        event(w, "capture")  # Honest flattening exposes both producers.
        hooks[name].pop()
    elif case in ("root", "path", "unrelated"):
        command = {"root": "echo DVT_READINESS_ROOT old", "unrelated": "echo custom",
                   "path": "python3 /old/workflow-routing/scripts/hook_setup.py"}[case]
        hooks["SessionStart"].append(dict(type="command", command=command))
    elif case == "old-guard":
        handler, = hooks["PreToolUse"]
        hooks["PreToolUse"].append(dict(handler, command=handler["command"][:-64] + "0" * 64))
    else:
        name = {"route": "UserPromptSubmit", "guard": "PreToolUse", "startup": "SessionStart"}[case]
        hooks[name].extend(project[name][0]["hooks"])
    effective(w, view)
    event(w, "" if case == "unrelated" else "inspect effective")


@pytest.mark.parametrize("workflow", ["phase", "milestone"])
def test_r1_sync_entry_without_route(w, workflow):
    w.source = shutil.copytree(w.source, w.box / "source")
    deliver(w, workflow)
    (w.root / ROUTE).unlink()
    assert not (w.root / RECEIPT).exists()
    approve(w, choices(workflow, "claude", comparison="decline"),
            workflow=workflow, client="claude", release=w.source)
    commit(w.root)
    before = feature_snapshot(w.root)

    def resolve(requested):
        return subprocess.run([sys.executable, "-I", "-B", w.source / PLUGIN_ENTRY, "resolve",
                               "--project", ".", "--harness", "claude", "--requested", requested],
                              cwd=w.root, env=w.env, text=True, capture_output=True, timeout=30)

    current = resolve(workflow)
    refused = resolve("phase" if workflow == "milestone" else "milestone")
    version = verify_release_change(w, w.source, workflow, "claude")
    changed = resolve(workflow)
    assert feature_snapshot(w.root) == before
    assert (current.returncode, refused.returncode, changed.returncode) == (0, 1, 0), current.stderr
    assert current.stdout == changed.stdout == workflow + "\n" and not remaining_entry_diagnostics(current.stderr)
    assert "conflicts" in refused.stderr and not refused.stdout
    require_upgrade_action(remaining_entry_diagnostics(changed.stderr), version)


def test_r1_sync_timing(w):
    synced_setup(w, False)
    w.workflow, w.package = "phase", w.source
    for case in ("healthy", "drift"):
        if case == "drift":
            (w.root / "docs/components/modules/_root.md").unlink()
        path = timed_path(w, case, 1)
        assert all(row["valid"] for row in [path["cold"], *path["warmups"], *path["samples"]])


def test_r1_timing_interpreter(w, monkeypatch):
    """Exercise the smoke runner with no ambient override and a detectable PATH fallback."""
    marker = w.box / "fallback"
    fallback = write(w.box, "bin/python3", '#!/bin/sh\n: > "$HOME/fallback"\nexit 92\n')
    fallback.chmod(0o755)
    monkeypatch.delenv("DVT_PYTHON", raising=False)
    monkeypatch.setattr(os, "defpath", str(fallback.parent) + os.pathsep + os.defpath)
    env = isolated(w.box)
    parity = runpy.run_path(str(ROOT / "devtools/plugin_parity.py"))
    assert parity["environment"](w.box)["DVT_PYTHON"] == env["DVT_PYTHON"] == sys.executable
    args = select(w)
    setup(w, "apply", *proposal(w, args))
    event(w, "permission", env=dict(env, DVT_READINESS_ROOT=str(w.package)))
    assert not marker.exists()
    chosen = write(w.box, "chosen python", '#!/bin/sh\nprintf "%s " "$1" "$2" "$3" > "$HOME/flags"\n'
                   'exec "$REAL" "$@"\n')
    chosen.chmod(0o755)
    event(w, "permission", env=dict(env, DVT_READINESS_ROOT=str(w.package),
                                    REAL=sys.executable, DVT_PYTHON=str(chosen)))
    assert (w.box / "flags").read_text() == "-I -B -c " and not marker.exists()
    assert subprocess.run(["/bin/sh", "-c", "exec python3"], env=env, cwd=w.root).returncode == 92
    assert marker.exists()

    output = w.box / "smoke.json"
    monkeypatch.setattr(sys, "argv", [__file__, "--smoke", "--output", str(output)])
    real_run = subprocess.run
    launches = []

    def observe(*args, **kwargs):
        cmd = kwargs.get("args", [])
        if cmd[:2] == ["/bin/sh", "-c"] and "DVT_READINESS_ROOT" in cmd[2]:
            child = kwargs["env"]
            assert child["PATH"].split(os.pathsep)[0] == str(fallback.parent)
            launches.append(child["DVT_PYTHON"])
        return real_run(*args, **kwargs)

    monkeypatch.setattr(subprocess, "run", observe)
    status = timing()
    report = read(output)
    assert report["smoke"] and not report["meets_budget"] and report["live"] == "unverified"
    assert report["python"] == platform.python_version() and report["repetitions"] == 2
    scenarios = {"healthy", "drift", "local-refusal", "linked-unresolved", "linked-resolved"}
    assert {(p["provider"], p["workflow"], p["client"], p["scenario"]) for p in report["paths"]} == {
        (*scope, case) for scope in SCOPES for case in scenarios}
    assert launches == [sys.executable] * (8 * len(SCOPES) * len(scenarios))
    for path in report["paths"]:
        assert len(path["warmups"]) == 5 and len(path["samples"]) == 2
        assert all(r["valid"] for r in [path["cold"], *path["warmups"], *path["samples"]])
    # The reference budget is measured separately. A slow developer host can still exercise smoke.
    assert status == int(any(p["p95_ms"] > report["limit_ms"] for p in report["paths"]))


@pytest.mark.parametrize("change", ["create-phase", "edit-phase", "governed-head", "index"])
def test_r1_setup_inputs(w, change):
    args = ready(w) + ["--write-guard"]
    settings = w.root / ".devtools/phase_tool.settings.json"
    if change == "edit-phase":
        put_json(settings, dict(phase_branch_check=True))
    approved = proposal(w, args)
    if change == "index":
        assert "index enable current setup configured" in setup(w, "preview", *args).stdout
        (w.root / "docs/components/modules/demo.md").unlink()
        assert "index enable current setup broken" in setup(w, "preview", *args).stdout
    elif change == "governed-head":
        put_json(w.root / ".devtools/governed-completion.json", dict(version=1))
        commit(w.root)
    else:
        put_json(settings, dict(phase_branch_check=False))
    before = feature_snapshot(w.box)
    refused = setup(w, "apply", *approved, code=1)
    assert "stale" in refused.stderr and feature_snapshot(w.box) == before


@pytest.mark.parametrize("case", ["additional", "declined", "opaque", "foreign", "unrelated"])
def test_r1_capture_evidence(w, case):
    w.copies = shutil.copytree(w.package, w.home / "installed/dvtm").parent
    ready(w)
    path = w.root / FILES[w.client]
    doc = read(path)
    producers = {}
    for name in ("UserPromptSubmit", "Stop"):
        groups = doc["hooks"][name]
        capture, = [g for g in groups if "usage_capture.py" in g["hooks"][0]["command"]]
        producers[name], = capture["hooks"]
        if case != "additional":
            groups.remove(capture)
    if case != "additional":
        put_json(path, doc)
        approve(w, choices(graph="decline", reachability="decline", project_rules="decline",
                           ownership="decline", capture="decline"), release=w.package)
        commit(w.root)
    view = linked_checkout(w)
    consent(w)
    effective(w, view)
    event(w)
    for name, handler in producers.items():
        command = handler["command"]
        if case in ("additional", "opaque"):
            command = 'python3 "$PRIVATE/usage_capture.py" hook --harness codex'
        elif case == "foreign":
            command = command.replace(str(w.package), str(w.box / "other"))
        elif case == "unrelated":
            command = "echo unrelated"
        view["hooks"][name].append(dict(handler, command=command))
    effective(w, view)
    doctor = subprocess.run([sys.executable, "-I", "-B", w.package / FEATURE_COMMAND, "--doctor",
                             "--features", "--root", w.root, "--target", "main", "--harness", "codex",
                             "--inspect-local", "--delivery-root", w.package,
                             "--effective-hooks-stdin", "--json"], input=json.dumps(view),
                            cwd=w.root, env=w.env, text=True, capture_output=True, timeout=30)
    assert doctor.returncode in (0, 1) and not doctor.stderr
    row, = [item for item in json.loads(doctor.stdout)["features"] if item["feature"] == "capture"]
    assert row["setup"] == {"additional": "broken", "declined": "configured"}.get(case, "unknown")
    assert row["intent"] == ("undecided" if case == "unrelated" else "selected")
    event(w, "" if case == "unrelated" else "capture")


@pytest.mark.parametrize("form", ["relative", "symlink"])
def test_r1_sync_upgrade_source(w, form):
    w.source = shutil.copytree(w.source, w.box / "source")
    receipt = deliver(w)
    approve(w, choices("phase", "claude", comparison="decline"), client="claude", release=w.source)
    commit(w.root)
    before = sync_again(w, len(receipt["files"]))
    version = verify_release_change(w, w.source, "phase", "claude")
    source = w.box / "alias"
    source.symlink_to(w.source, target_is_directory=True)
    supplied = source if form == "symlink" else os.path.relpath(w.source, w.root)
    result = subprocess.run([sys.executable, "-I", "-B", w.source / "devtools/sync.py",
                             "apply", "--project", ".", "--source", supplied, "--as-is"],
                            cwd=w.root, env=w.env, text=True, capture_output=True, timeout=30)
    assert result.returncode == 0, result.stderr
    after = result.stdout.splitlines() + result.stderr.splitlines()
    require_upgrade_action("\n".join(line for line in after if line not in before), version)


def test_r1_permission_damaged(w):
    ready(w)
    grant, = (w.home / ".local/state/dev-tools-readiness").glob("*.json")
    grant.write_text('{"private-marker":')
    explicit = enter(w)
    event(w, "permission")
    assert "permission" in explicit


def test_r1_decline_during_upgrade(w):
    w.copies = shutil.copytree(w.copies / "dvtm", w.box / "release/dvtm").parent
    ready(w)
    version = verify_release_change(w, w.package, w.workflow, w.client)
    event(w, "release")
    before = feature_snapshot(w.box)
    refused = consent(w, "decline", code=1)
    assert feature_snapshot(w.box) == before
    consent(w, "revoke")
    assert not list((w.home / ".local/state/dev-tools-readiness").glob("*.json"))
    require_upgrade_action(refused.stderr, version)
    assert "workflow-routing preview" in refused.stderr or version in refused.stderr


@pytest.mark.parametrize("client", ["claude", "codex"])
def test_r1_provider_and_permission(w, client):
    import shlex

    def settings(enabled):
        if client == "codex":
            write(w.root, ".codex/config.toml", '[plugins."dvtm@dvt"]\nenabled='
                  + str(enabled).lower() + '\n[plugins."dvtp@dvt"]\nenabled=true\n')
        else:
            path = w.root / FILES[client]
            doc = read(path) if path.exists() else {}
            put_json(path, dict(doc, enabledPlugins={"dvtm@dvt": enabled, "dvtp@dvt": True}))

    select(w, client)
    selector = ["--harness", client, "--requested", w.workflow]
    settings(False)
    assert "provider" in setup(w, "resolve", *selector, code=1).stderr
    settings(True)
    assert not enter(w)  # An explicit binding disambiguates two enabled providers.
    ready(w, client)
    settings(False)
    guard = """
import os, sys, runpy
from pathlib import Path
def trap(name, args):
    if name == "open" and isinstance(args[0], (str, bytes)):
        path = Path(os.fsdecode(args[0])).absolute()
        if any(path.is_relative_to(Path.cwd() / name) for name in (".claude", ".codex")):
            os._exit(91)
sys.addaudithook(trap)
"""
    python = [sys.executable, "-I", "-B", "-c"]
    bootstrap = shlex.split(invocation(w)["args"][-1])[-2]
    hook = [*python, guard + bootstrap, client]
    script = guard + "sys.argv = sys.argv[1:]\nrunpy.run_path(sys.argv[0], run_name='__main__')"
    explicit = [*python, script, w.package / PLUGIN_ENTRY, "resolve", "--project", ".", *selector]
    consent(w)
    blocked = setup(w, "resolve", *selector, code=1)
    assert "provider" in blocked.stderr and not blocked.stdout
    for command in (hook, explicit):
        assert subprocess.run(**(invocation(w) | {"args": command})).returncode == 91

    for state in ("decline", "revoke", "expired", "recreated"):
        if state in ("decline", "revoke"):
            consent(w, state)
        else:
            consent(w)
            if state == "expired":
                grant, = (w.home / ".local/state/dev-tools-readiness").glob("*.json")
                put_json(grant, dict(read(grant), expires=1))
            else:
                old = w.root.rename(w.box / "old")
                shutil.copytree(old, w.root)
                assert (w.root / ".git").stat().st_ino != (old / ".git").stat().st_ino
        event(w, "" if state == "decline" else "permission", args=hook)
        result = subprocess.run(**(invocation(w) | {"args": explicit}))
        assert (result.returncode, result.stdout) == (0, w.workflow + "\n")
        assert ("Monitoring off" if state == "decline" else "permission") in result.stderr
        wrong = setup(w, "resolve", *selector, release=w.copies / "dvtp", code=1)
        assert "provider" in wrong.stderr and not wrong.stdout


@pytest.mark.parametrize("case", ["project", "local", "override", "invalid", "root", "path"])
def test_r1_claude_local(w, case):
    ready(w, "claude", "milestone")
    project = w.root / FILES[w.client]
    local = w.root / ".claude/settings.local.json"
    if case in ("project", "override"):
        put_json(project, dict(read(project), disableAllHooks=True))
    if case in ("local", "override", "invalid"):
        value = {"local": True, "override": False, "invalid": "false"}[case]
        put_json(local, dict(read(local), disableAllHooks=value))
    if case in ("root", "path"):
        settings = read(local)
        command = ("echo DVT_READINESS_ROOT" if case == "root"
                   else "python3 /old/workflow-routing/scripts/hook_setup.py")
        settings["hooks"]["SessionStart"] = [{"hooks": [dict(type="command", command=command)]}]
        put_json(local, settings)
    event(w, "" if case == "override" else "review")


def test_r1_readiness_doctor(w):
    args = select(w)
    path = w.root / FILES[w.client]
    put_json(path, {"hooks": {"SessionStart": [CUSTOM]}})
    setup(w, "apply", *proposal(w, args))
    before = feature_snapshot(w.box)
    result = setup(w, "doctor", "--codex-plugin-root", w.package)
    assert "configured" in result.stdout and "unverified" in result.stdout
    assert feature_snapshot(w.box) == before
    doc = read(path)
    doc["hooks"]["SessionStart"] = [CUSTOM]
    put_json(path, doc)
    before = feature_snapshot(w.box)
    refused = setup(w, "doctor", "--codex-plugin-root", w.package, code=1)
    assert "SessionStart" in refused.stderr and "private-marker" not in refused.stderr
    assert feature_snapshot(w.box) == before


@pytest.mark.parametrize("delivery", ["sync", "plugin"])
def test_r1_dual_releases(w, delivery):
    write(w.root, ".devtools/project.md", "# Fixture policy\n")
    plugin = shutil.copytree(w.package, w.box / "installed/dvtm")
    args = [*plugin_args(plugin, "phase", "codex"), "--claude", delivery, "--readiness", "--target", "main"]
    if delivery == "sync":
        deliver(w)
        put_json(w.root / ".devtools/phase_tool.settings.json",
                 dict(package_prefix="myapp", phase_branch_check=True))
        invoking = w.source
        args += ["--sync-root", invoking]
    else:
        route(w, claude="dvtp")
        invoking = w.copies / "dvtp"
        args += ["--claude-plugin-root", invoking]
    module = (plugin / PLUGIN_ENTRY).with_name("hook_setup.py")
    data = module.read_bytes()
    module.write_bytes(data + b"\n# Different release\n")
    before = feature_snapshot(w.box)
    assert "update both releases" in setup(w, "preview", *args, release=invoking, code=1).stderr
    assert feature_snapshot(w.box) == before
    module.write_bytes(data)
    setup(w, "apply", *proposal(w, args, release=invoking), release=invoking)
    for client, release in (("claude", invoking), ("codex", plugin)):
        w.client = client
        event(w, "permission", env=dict(w.env, DVT_READINESS_ROOT=str(release)))


@pytest.mark.parametrize("stop", ["native", "final"])
def test_r1_interrupted_update(w, monkeypatch, stop):
    args = select(w)
    path = w.root / FILES[w.client]
    put_json(path, {"hooks": {"SessionStart": [CUSTOM]}})
    setup(w, "apply", *proposal(w, args))
    old = read(w.root / RECEIPT)["current"]
    approved = proposal(w, [*args, "--write-guard"])
    main = runpy.run_path(str(w.package / PLUGIN_ENTRY))["main"]
    atomic = main.__globals__["atomic_write"]

    def interrupt(dest, data, mode):
        if (stop == "native" and dest == path or
                stop == "final" and dest == w.root / RECEIPT and "previous" not in json.loads(data)):
            raise OSError("interrupted update")
        atomic(dest, data, mode)

    monkeypatch.chdir(w.root)
    monkeypatch.setattr(os, "environ", w.env.copy())
    monkeypatch.setitem(main.__globals__, "atomic_write", interrupt)
    assert main(["apply", "--project", ".", *map(str, approved)]) == 2
    pending = read(w.root / RECEIPT)
    assert pending["previous"] == old and pending["current"]["config"]["write_guard"]
    assert "interrupted" in setup(w, "resolve", "--harness", w.client, code=1).stderr
    page = write(w.root, "docs/components/graph.md", "# Changed graph\n")
    before = feature_snapshot(w.box)
    assert "stale" in setup(w, "apply", *approved, code=1).stderr
    assert feature_snapshot(w.box) == before
    page.unlink()
    setup(w, "apply", *approved)
    assert read(w.root / RECEIPT) == {"version": 1, "current": pending["current"]}
    hooks = read(path)["hooks"]
    assert hooks["SessionStart"] == [CUSTOM, old["startup"]["groups"][w.client]]
    assert len(hooks["UserPromptSubmit"]) == len(hooks["PreToolUse"]) == 1
    before = feature_snapshot(w.box)
    setup(w, "apply", *approved)
    assert feature_snapshot(w.box) == before


def test_upgrade_only_vetted_groups(w):
    args = select(w)
    setup(w, "apply", *proposal(w, args))
    module = (w.package / PLUGIN_ENTRY).with_name("hook_setup.py")
    api = runpy.run_path(str(module))
    state = read(w.root / RECEIPT)["current"]
    startup = state["startup"]
    codex = startup["groups"]["codex"]
    for client in ("codex", "claude"):
        assert api["fingerprint"](api["startup_group"](client)) == api["STARTUP_HISTORY"]["0.2.24"][client]
    # Simulate a changed current declaration, keeping the actual vetted v1 groups.
    monkey_group = api["startup_group"]
    api["known_startup"].__globals__["startup_group"] = lambda client: {"hooks": []}
    startup["releases"]["codex"] = "0.2.24"
    api["receipt_state"](state)
    startup["groups"]["codex"] = monkey_group("claude")
    with pytest.raises(ValueError, match="invalid managed startup"):
        api["receipt_state"](state)
    startup["groups"]["codex"] = codex
    startup["releases"]["codex"] = "0.2.23"
    with pytest.raises(ValueError, match="invalid managed startup"):
        api["receipt_state"](state)


def test_setup_projection_is_public_only(w):
    select(w)
    scripts = (w.package / FEATURE_COMMAND).parent
    choices_api = runpy.run_path(str(scripts / "feature_choices.py"))
    install = runpy.run_path(str(scripts / "install.py"))
    projected = read(w.root / ROUTE)
    put_json(w.proposal, dict(version=1, choices=choices()))
    before = feature_snapshot(w.box)
    with pytest.raises(choices_api["Refusal"]):
        choices_api["evaluate"](w.root, "phase", "codex", "main", w.package,
                                proposal=w.proposal, setup_route=projected)
    with pytest.raises(ValueError, match="public facts"):
        install["feature_report"](w.root, target="main", harness="codex",
                                  inspect_local=True, setup_route=projected)
    assert feature_snapshot(w.box) == before


def test_unrouted_sync_requires_matching_delivery(w):
    (w.root / ROUTE).unlink()
    args = ["resolve", "--harness", "codex", "--requested", "phase"]
    assert "select a synced workflow" in setup(w, *args, code=1, release=w.source).stderr
    deliver(w)
    (w.root / ROUTE).unlink()
    before = feature_snapshot(w.box)
    result = setup(w, *args, code=1, release=w.source)
    assert "expected one synced phase" in result.stderr and not result.stdout
    assert feature_snapshot(w.box) == before


def test_startup_code_reuse_keeps_settings_fresh(w, monkeypatch):
    package = shutil.copytree(w.package, w.box / "installed/dvtm")
    api = runpy.run_path(str(package / PLUGIN_ENTRY))
    module = (package / PLUGIN_ENTRY).with_name("hook_setup.py")
    hooks = api["routing_hooks"]()
    assert api["read_object"](w.root / ROUTE)["workflow"] == "phase"
    route(w, "milestone")
    assert api["read_object"](w.root / ROUTE)["workflow"] == "milestone"
    assert api["routing_hooks"]() is hooks
    load = runpy.run_path

    def changing_release(script):
        namespace = load(script)
        module.write_bytes(module.read_bytes() + b"\n# Concurrent update\n")
        return namespace

    module.write_bytes(module.read_bytes() + b"\n# Updated delivery\n")
    with monkeypatch.context() as patch:
        patch.setattr(runpy, "run_path", changing_release)
        with pytest.raises(api["Conflict"], match="changed while loading"):
            api["routing_hooks"]()
    assert api["routing_hooks"]() is not hooks
    prior = module.rename(module.with_suffix(".old"))
    module.symlink_to(prior)
    with pytest.raises(api["Conflict"], match="redirected"):
        api["routing_hooks"]()


def test_startup_linked_rechecks_git_paths(w, monkeypatch):
    ready(w, "claude", "milestone")
    effective(w, linked_checkout(w))
    consent(w)
    monkeypatch.setattr(os, "environ", w.env.copy())
    inspect = runpy.run_path(str((w.package / PLUGIN_ENTRY).with_name("hook_setup.py")))["readiness"]
    args = w.root, w.package, w.client, SESSION
    assert inspect(*args, explicit=False) is None
    git(w.root, "config", "--local", "core.hooksPath", "other hooks")
    assert "hook" in inspect(*args, explicit=False)
    git(w.root, "config", "--local", "core.hooksPath", str(DEST / "hooks"))
    assert inspect(*args, explicit=False) is None
    consent(w, "revoke")
    assert "permission" in inspect(*args, explicit=False)


def test_startup_combined_policy_tree(w):
    from test_feature_choices import OWNERSHIP, REACH, feature

    put_json(w.root / OWNERSHIP, dict(format="devtools-ontology-admission/1", repository="fixture"))
    put_json(w.root / REACH, dict(version=1))
    commit(w.root)
    result = invoke(w, 1, target="main")
    assert feature(result, "ownership")["mode"] == "required"
    assert feature(result, "reachability")["source"] == "target"
    (w.root / REACH).unlink()
    changed = invoke(w, 1, target="main")
    assert feature(changed, "ownership")["state"] == "current"
    assert feature(changed, "reachability")["state"] == "conflicting"


def test_startup_isolated_preference_read(w, monkeypatch):
    from test_feature_choices import PREFERENCE

    scripts = (w.package / FEATURE_COMMAND).parent
    reader = runpy.run_path(str(scripts / "install.py"))["feature_git"]
    status = runpy.run_path(str(scripts / "check.py"))["reachability_status"]
    monkeypatch.setitem(status.__globals__, "git", lambda *_: pytest.fail("ambient Git reader"))
    pref = w.root / PREFERENCE
    put_json(pref, dict(declined=True))
    revision = commit(w.root)
    assert status(w.root, [revision], reader=reader)["state"] == "declined"
    pref.unlink()
    pref.symlink_to("untrusted")
    with pytest.raises(ValueError, match="preference"):
        status(w.root, [commit(w.root)], reader=reader)


def test_startup_target_requires_one_verified_commit(w):
    head = git(w.root, "rev-parse", "HEAD")
    git(w.root, "tag", "-a", "release", "-m", "fixture")
    assert invoke(w, 1, target="release")["target"] == head
    git(w.root, "tag", "main")
    invoke(w, 2, target="main", diagnostic="invalid input")
    assert invoke(w, 1, target="refs/heads/main")["target"] == head
    git(w.root, "switch", "-q", "-c", "change")
    write(w.root, "src/demo/new.py", "# new work\n")
    changed = commit(w.root)
    report = invoke(w, 1, target="refs/heads/main")
    assert (report["head"], report["target"]) == (changed, head)


def test_startup_unborn_doctor(w):
    root = w.box / "unborn"
    root.mkdir()
    git(root, "init", "-q", "--template=", "-b", "main")
    command = [FEATURE_COMMAND, "--doctor", "--features", "--root", root, "--harness", "codex", "--json"]
    result = trusted(w.package, root, *command, "--target", "main")
    assert result.returncode == 1 and not result.stderr
    report = json.loads(result.stdout)
    assert report["head"] is None and report["target"] is None
    refused = trusted(w.package, root, *command, "--target", "other")
    assert refused.returncode == 2 and "invalid target" in refused.stderr and not refused.stdout


def timed_path(w, name, count):
    """Time the complete installed shell command and child, excluding fixture construction."""
    call = invocation(w)
    expected = {"drift": "index", "linked-unresolved": "effective"}.get(name)
    records = []
    for _ in range(6 + count):
        start = time.perf_counter_ns()
        proc = subprocess.run(**call)
        elapsed = (time.perf_counter_ns() - start) / 1_000_000
        lines = len(proc.stdout.splitlines())
        valid = (not proc.stderr and proc.returncode == 0 and lines == int(bool(expected))
                 and (expected is None or expected in proc.stdout) and not any(
                     secret in proc.stdout for secret in ("/", "\\", SESSION, "private-marker")))
        records.append(dict(ms=elapsed, status=proc.returncode, lines=lines, valid=valid))
    cold, warmups, samples = records[0], records[1:6], records[6:]
    p95 = sorted(row["ms"] for row in samples)[math.ceil(0.95 * count) - 1]
    return dict(client=w.client, workflow=w.workflow, provider=w.package.name, scenario=name,
                cold=cold, warmups=warmups, samples=samples, p95_ms=p95,
                ok=p95 <= 300 and all(row["valid"] for row in records))


def timing():
    parser = argparse.ArgumentParser(description="Synthetic readiness hooks only. Never start a client.")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    if not __debug__ or args.output.exists() or args.output.is_symlink():
        parser.error("use ordinary Python and a new output file")
    count = 2 if args.smoke else 100
    mac = platform.mac_ver()[0]
    model = "other"
    if mac and subprocess.run(["/usr/sbin/sysctl", "-n", "machdep.cpu.brand_string"],
                              capture_output=True, text=True).stdout.strip() == "Apple M5 Max":
        model = "Apple M5 Max"
    reference = (model == "Apple M5 Max" and mac == "26.6.2" and platform.machine() == "arm64"
                 and sys.version_info[:2] == (3, 11))
    paths = []
    for provider, workflow, client in SCOPES:
        with tempfile.TemporaryDirectory() as directory:
            box = Path(directory).resolve()
            project, home = box / "project", box / "home"
            project.mkdir()
            home.mkdir()
            git(project, "init", "-q", "--template=", "-b", "main")
            write(project, "src/demo/cli.py", "def main(): pass\n")
            commit(project)
            package = shutil.copytree(ROOT / "plugins" / provider, box / "copies" / provider)
            world = SimpleNamespace(box=box, root=project, home=home, env=isolated(home),
                                    copies=package.parent, proposal=box / "proposal.json",
                                    path=project / ".devtools/feature-choices.json")
            ready(world, client, workflow, provider)
            paths.append(timed_path(world, "healthy", count))
            page = project / "docs/components/modules/demo.md"
            page.unlink()
            paths.append(timed_path(world, "drift", count))
            page.write_text("# demo\n")
            consent(world, "decline")
            paths.append(timed_path(world, "local-refusal", count))
            view = linked_checkout(world)
            consent(world)
            paths.append(timed_path(world, "linked-unresolved", count))
            world.env["DVT_EFFECTIVE_HANDLERS"] = json.dumps(view)
            paths.append(timed_path(world, "linked-resolved", count))
    ok = all(row["ok"] for row in paths)
    report = dict(version=1, synthetic=True, live="unverified", smoke=args.smoke,
                  python=platform.python_version(), model=model, macos=mac, arch=platform.machine(),
                  reference=reference, repetitions=count, limit_ms=300, statistic="nearest-rank",
                  paths=paths, meets_budget=reference and ok and not args.smoke)
    with args.output.open("x") as file:
        json.dump(report, file, indent=2)
        file.write("\n")
    return int(not ok or not (args.smoke or reference))


if __name__ == "__main__":
    sys.exit(timing())
