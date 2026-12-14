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
    assert set(hooks) == {"UserPromptSubmit"} and len(hooks["UserPromptSubmit"]) == 1
    before = feature_snapshot(fresh)
    repeat = routing(fresh, package, "apply", *args)
    assert "update " not in repeat.stdout and feature_snapshot(fresh) == before
    doctor = routing(fresh, package, "doctor", "--codex-plugin-root", package)
    assert "phase routing is configured" in doctor.stdout and "unverified" in doctor.stdout
    resolved = routing(fresh, package, "resolve", "--harness", "codex", "--requested", "phase")
    assert (resolved.stdout, resolved.stderr) == ("phase\n", "")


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
    require_upgrade_action(after.stderr, version)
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


def enter(w):
    result = setup(w, "resolve", "--harness", w.client, "--requested", w.workflow)
    assert result.stdout == w.workflow + "\n"
    return result.stderr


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
    assert set(settings["hooks"]) == {"UserPromptSubmit", "SessionStart", "PreToolUse"}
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
    assert not setup(w, "resolve", "--harness", "claude", release=w.source).stderr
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
                     for handler in group["hooks"]] for event in ("SessionStart", "UserPromptSubmit", "Stop")}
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
    view["hooks"]["Stop"] *= 2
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
    for decision in ("allow", "decline"):
        consent(world, decision)
        event(world)
        assert bool(enter(world)) == (decision == "decline")
        proof = dict(session=SESSION, journal=str(box / "private-marker/absent.json"))
        refused(cli(project, release / FEATURE_COMMAND.with_name("governed.py"),
                    "enter", *args, data=proof, turn="unarmed"), "fresh")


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
