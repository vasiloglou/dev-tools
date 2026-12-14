"""Offline readiness regressions using the delivered routing and upgrade CLIs."""

import json
import re
import shutil
import subprocess
import sys

import pytest

from test_commit_install import feature_snapshot, put_json
from test_consumer_audit import commit, git, trusted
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
