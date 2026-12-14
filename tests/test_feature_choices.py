"""Phase 3 choices and delivery drift. All projects, homes and releases are disposable."""

from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tomllib
from types import SimpleNamespace

import pytest

from test_commit_install import FEATURE_COMMAND, ROOT, feature_snapshot, put_json
from test_consumer_audit import GUARD, alias_project, commit, git, inspector, isolated, trusted


COMMAND = FEATURE_COMMAND.with_name("feature_choices.py")
UPGRADE = FEATURE_COMMAND.with_name("reach_upgrade.py")
MANIFEST = ".claude-plugin/plugin.json"
INVENTORY = "skills/commit-checks/references/feature-inventory.json"
CHOICES = ".devtools/feature-choices.json"
ROUTE = ".devtools/workflow-routing.json"
RECEIPT = ".devtools-receipt.json"
OWNERSHIP = ".devtools/ontology-policy.json"
REACH = ".devtools/reachability.json"
PREFERENCE = ".devtools/reach-upgrade.json"
RULES = ".devtools/commit-checks.settings.json"
UNITS = ("skills/commit-checks", "skills/coders")
FEATURES = ("index", "graph", "ownership", "hook", "project_rules", "reachability",
            "capture", "attribution", "comparison")
CLIENTS = ("codex", "claude")
WORKFLOWS = ("phase", "milestone")
PROVIDERS = ("dvtp", "dvtm")


def read(path):
    return json.loads(path.read_bytes())


@pytest.fixture(scope="module")
def copies(tmp_path_factory):
    base = tmp_path_factory.mktemp("deliveries").resolve()
    for name in (*PROVIDERS, "skills", "agents", "examples", "devtools"):
        src = ROOT / "plugins" / name if name in PROVIDERS else ROOT / name
        dest = base / name if name in PROVIDERS else base / "source" / name
        shutil.copytree(src, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    before = feature_snapshot(base)
    yield base
    assert feature_snapshot(base) == before


def route(w, workflow="phase", codex="dvtm", claude="disabled"):
    clients = dict(codex=codex, claude=claude)
    providers = {k: v for k, v in clients.items() if v in PROVIDERS}
    delivery = {k: "plugin" if k in providers else v for k, v in clients.items()}
    put_json(w.root / ROUTE, dict(version=1, workflow=workflow, delivery=delivery, providers=providers))


@pytest.fixture
def w(tmp_path, copies):
    box = tmp_path.resolve()
    root, home = box / "project", box / "home"
    root.mkdir()
    home.mkdir()
    git(root, "init", "-q", "--template=", "-b", "main")
    entry = root / "src/demo/cli.py"
    entry.parent.mkdir(parents=True)
    entry.write_text('raise RuntimeError("never import a consumer")\ndef main(): pass\n')
    (root / "pyproject.toml").write_text('[project.scripts]\ndemo = "demo.cli:main"\n')
    world = SimpleNamespace(box=box, root=root, home=home, package=copies / "dvtm",
                            source=copies / "source", copies=copies, path=root / CHOICES,
                            proposal=box / "proposal.json", env=isolated(home))
    route(world)
    commit(root)
    return world


def sync(w, *args):
    result = subprocess.run([sys.executable, "-I", "-B", w.source / "devtools/sync.py",
                             *args, "--project", w.root], env=w.env, cwd=w.root,
                            capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, (result.stdout, result.stderr)
    return result.stdout


def deliver(w, workflow="phase", omit=(), decline_agents=False):
    """Take the example's real destinations, settings and templates, without any post-apply command."""
    route(w, workflow, codex="dvtm", claude="sync")
    example = (w.source / f"examples/{workflow}-project.devtools.toml").read_text()
    blocks = []
    for block in example.split("\n[[sync]]")[1:]:
        source = tomllib.loads(block)["source"]
        if source not in omit and not (decline_agents and source == "agents"):
            blocks.append("[[sync]]" + block)
    config = ('declined = ["agents"]\n' if decline_agents else "") + "\n".join(blocks)
    assert "after_apply" not in tomllib.loads(config)
    (w.root / ".devtools.toml").write_text(config)
    sync(w, "apply", "--source", w.source, "--as-is")
    receipt = read(w.root / RECEIPT)
    assert set(UNITS) <= set(receipt["shipped"])
    for unit in UNITS:
        origins = [row["origin"] for row in receipt["files"].values()]
        assert (f"{unit}/SKILL.md" in origins) == (unit not in omit)
    assert not w.path.exists()
    return receipt


def noop(w, receipt):
    before = feature_snapshot(w.box)
    count = len(receipt["files"])
    assert count > 0
    assert f"{count} managed file(s), 0 problem(s)" in sync(w, "check", "--receipt-only")
    dry = sync(w, "apply", "--source", w.source, "--as-is", "--dry-run")
    line, = [line for line in dry.splitlines() if line.startswith("dry run: ")]
    assert json.loads(line.removeprefix("dry run: ")) == {"keep": count}
    assert feature_snapshot(w.box) == before


def legacy_doctor(w, package, target="HEAD"):
    return trusted(package, w.root, FEATURE_COMMAND, "--doctor", "--features", "--root", w.root,
                   "--target", target, "--harness", "codex", "--json")


def legacy_declines(w):
    result = trusted(w.package, w.root, UPGRADE, "decline", "--project", w.root, "--json")
    assert result.returncode == 0 and read(w.root / PREFERENCE) == {"declined": True}
    put_json(w.root / RULES, {"project_rules": False})
    assert not w.path.exists()


def policy(w, mode):
    put_json(w.root / OWNERSHIP, dict(format="devtools-ontology-policy/2", mode=mode,
                                      repository="fixture", owner="Owner", reason="Pilot policy"))
    commit(w.root)


def hook_row(w, decision="Proceed without the hook (hook-exception 01).", reason="Pilot"):
    plans = w.root / ".planning"
    plans.mkdir(exist_ok=True)
    (plans / "DECISIONS.md").write_text(f"| DEC-002 | 2025-01-01 | {decision} | {reason} | Owner |\n")


def enabled_base(w):
    path = w.root / REACH
    put_json(path, dict(version=1, runtime=True, source_dirs=["src"],
                        roots={"demo": {"path": "src/demo/cli.py", "name": "main"}}))
    target = commit(w.root)
    path.unlink()
    legacy_declines(w)
    commit(w.root)
    return target


@pytest.mark.parametrize("workflow", WORKFLOWS)
def test_legacy_noop_and_upgrade_without_either_dependency(w, workflow):
    receipt = deliver(w, workflow, omit=UNITS, decline_agents=True)
    assert all(not row["origin"].startswith("agents/") for row in receipt["files"].values())
    head = commit(w.root)
    noop(w, receipt)
    before = feature_snapshot(w.box)
    result = trusted(w.package, w.root, UPGRADE, "inspect", "--project", w.root,
                     "--target", head, "--json")
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["state"] == "partial" and report["declined"] == ["agents"]
    checks = {row["name"]: row["state"] for row in report["checks"]}
    assert (checks["worker"], checks["verifier"]) == ("present", "missing")
    assert not w.path.exists() and feature_snapshot(w.box) == before


@pytest.mark.parametrize("mode", ["required", "advisory", "disabled"])
def test_legacy_authorities(w, mode):
    legacy_declines(w)
    policy(w, mode)
    before = feature_snapshot(w.box)
    result = legacy_doctor(w, w.package)
    assert result.returncode == 1 and not result.stderr, result.stderr
    rows = {row["feature"]: row for row in json.loads(result.stdout)["features"]}
    assert {k for k, row in rows.items() if row["intent"] == "declined"} == (
        {"project_rules", "reachability"} | ({"ownership"} if mode == "disabled" else set()))
    assert rows["ownership"]["evidence"] == mode
    assert not w.path.exists() and feature_snapshot(w.box) == before


def test_legacy_target_wins(w):
    target = enabled_base(w)
    before = feature_snapshot(w.box)
    result = legacy_doctor(w, w.package, target)
    assert result.returncode == 1 and not result.stderr, result.stderr
    reach, = [row for row in json.loads(result.stdout)["features"] if row["feature"] == "reachability"]
    assert (reach["intent"], reach["evidence"], reach["setup"]) == ("selected", "base", "broken")
    assert not w.path.exists() and feature_snapshot(w.box) == before


def test_legacy_hook_scope(w):
    hook_row(w)
    before = feature_snapshot(w.box)
    code = """
import runpy, sys
from types import SimpleNamespace
from pathlib import Path
tool = runpy.run_path(sys.argv[1])
for phase in ("01", "02"):
    try:
        print(tool["require_dec"](SimpleNamespace(dir=Path(".planning")), "DEC-002", hook_phase=phase))
    except tool["ToolError"] as error:
        print(error.code)
"""
    tool = w.package / "skills/process-roadmap-phase/scripts/phase_tool.py"
    result = subprocess.run([sys.executable, "-I", "-B", "-c", code, tool], env=w.env, cwd=w.root,
                            capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == ["DEC-002", "HOOK_EXCEPTION_SCOPE"]
    assert feature_snapshot(w.box) == before


def planning_alias(w):
    alias_project(w.root)
    (w.root / "plans/phases").mkdir()


def test_legacy_pinned_alias_refusal(w, inspector):
    planning_alias(w)
    before = feature_snapshot(w.box)
    result = legacy_doctor(w, inspector)
    assert result.returncode == 2 and not result.stdout
    assert result.stderr == "commit checks: invalid feature input or unsafe path\n"
    assert feature_snapshot(w.box) == before


# Independent v1 examples. An acknowledgement identifies one delivery, never an observed
# hook, a trial authorization or proof of capture. A proposal cannot supply acknowledgements.
def choices(workflow="phase", client="codex", omit=(), **decisions):
    assert set(decisions) | set(omit) <= set(FEATURES)
    return [dict(workflow=workflow, client=client, feature=name, decision=decisions.get(name, "enable"),
                 owner="Fixture owner", date="2025-02-03", reason="Synthetic adoption", requirement=1)
            for name in FEATURES if name not in omit]


def release_version(release):
    if (release / MANIFEST).is_file():
        return read(release / MANIFEST)["version"]
    return (release / "devtools/PLUGIN_VERSION").read_text().strip()


def ack(root, workflow="phase", client="codex", **updates):
    provider = read(root / MANIFEST)["name"] if (root / MANIFEST).is_file() else None
    value = dict(workflow=workflow, client=client, delivery="plugin" if provider else "sync",
                 provider=provider, release=release_version(root), inventory=1)
    return {**value, **updates}


def save(w, rows, *acks):
    put_json(w.path, dict(version=1, choices=rows, acknowledgements=list(acks)))


def propose(w, rows):
    put_json(w.proposal, dict(version=1, choices=rows))
    return w.proposal


def feature(report, name):
    row, = [r for r in report["features"] if r["feature"] == name]
    return row


def unit(report, source):
    row, = [r for r in report["units"] if r["source"] == source]
    return row


def preserve(w, before, *, writing=False, interrupted=False):
    after = feature_snapshot(w.box)
    if writing or interrupted:
        # A sibling temporary file can change only this directory's timestamp.
        for snapshot in (before, after):
            mode, _, payload = snapshot["project/.devtools"]
            snapshot["project/.devtools"] = mode, None, payload
            if writing:
                snapshot.pop("project/" + CHOICES, None)
    assert after == before


def invoke(w, code, *, workflow="phase", client="codex", target="HEAD", release=None,
           proposal=None, apply=False, approve=None, extra=(), diagnostic=None, guard="", api=False):
    release = release or w.package
    package = release if (release / MANIFEST).is_file() else w.package
    script = package / COMMAND
    args = ["apply" if apply else "preview", "--project", w.root, "--workflow", workflow,
            "--client", client, "--target", target, "--release-root", release, *extra]
    if proposal is not None:
        args.extend(["--proposal", proposal])
    if approve is not None:
        args.extend(["--approve", approve])
    if api:
        guard = """
import json, runpy, sys
from pathlib import Path
script, project, workflow, client, target, release = sys.argv[1:]
resolve = runpy.run_path(script)["resolve"]
print(json.dumps(resolve(Path(project), workflow, client, target, Path(release))))
"""
        args = [w.root, workflow, client, target, release]
    before = feature_snapshot(w.box)
    cmd = [package / "bin/dvt-python", "-I", "-B"]
    if guard and script.is_file():
        cmd.extend(["-c", guard])
    result = subprocess.run([*cmd, script, *args], env=w.env, cwd=w.root, capture_output=True,
                            text=True, timeout=30)
    preserve(w, before, writing=apply and code == 0 and result.returncode == 0,
             interrupted=diagnostic == "write failed")
    if not script.is_file():
        assert result.returncode == 2 and not result.stdout and "can't open file" in result.stderr
        assert "feature_choices.py" in result.stderr and "No such file" in result.stderr
        pytest.fail(f"{package.name} has no {COMMAND} (launcher exited 2)", pytrace=False)
    assert result.returncode == code, (result.returncode, result.stdout, result.stderr)
    if code == 2:
        assert diagnostic and not result.stdout
        assert result.stderr == f"feature choices: {diagnostic}\n"
        return
    assert not result.stderr
    report = json.loads(result.stdout)
    assert (report["version"], report["workflow"], report["client"]) == (1, workflow, client)
    assert report["live"] == "unverified"
    assert len(report["features"]) == len(FEATURES)
    assert {r["feature"] for r in report["features"]} == set(FEATURES)
    assert type(report["acknowledged"]) is bool and type(report["eligible"]) is bool
    if code == 1:
        assert not report["eligible"]
        assert isinstance(report["action"], str) and report["action"].strip()
    if proposal is not None and not apply:
        assert re.fullmatch("[0-9a-f]{64}", report["preview_sha256"])
    return report


def approve(w, rows, **scope):
    proposal = propose(w, rows)
    preview = invoke(w, 0, proposal=proposal, **scope)
    assert preview["eligible"] and not preview["acknowledged"]
    done = invoke(w, 0, proposal=proposal, apply=True, approve=preview["preview_sha256"], **scope)
    assert done["eligible"] and done["acknowledged"]
    return done


@pytest.mark.parametrize("workflow", WORKFLOWS)
@pytest.mark.parametrize("client", CLIENTS)
@pytest.mark.parametrize("provider", PROVIDERS)
def test_t1_complete_and_missing(w, workflow, client, provider):
    release = w.copies / provider
    route(w, workflow, **{client: provider})
    scope = dict(workflow=workflow, client=client, release=release)
    rows = choices(workflow, client)
    saved = ack(release, workflow, client)
    save(w, rows[:-1], saved)
    pending = invoke(w, 1, **scope)
    assert feature(pending, "comparison")["state"] == "missing"
    assert not pending["acknowledged"]
    save(w, rows, saved)
    done = invoke(w, 0, **scope)
    assert (done["delivery"], done["provider"], done["release"]) == ("plugin", provider, saved["release"])
    assert done["eligible"] and done["acknowledged"] and done["action"] is None
    assert all((r["state"], r["decision"]) == ("current", "enable") for r in done["features"])


def test_t1_reusable_resolver_matches_cli(w):
    save(w, choices(comparison="decline"), ack(w.package))
    cli = invoke(w, 0)
    assert invoke(w, 0, api=True) == cli


def test_t1_disabled_does_not_inherit_or_acknowledge(w):
    save(w, choices(), ack(w.package))
    disabled = invoke(w, 0, client="claude")
    assert disabled["delivery"] == "disabled" and not disabled["acknowledged"]
    assert not disabled["eligible"] and {r["state"] for r in disabled["features"]} == {"inapplicable"}
    route(w, claude="dvtm")
    enabled = invoke(w, 1, client="claude")
    assert all(r["state"] == "missing" for r in enabled["features"])
    assert invoke(w, 0)["acknowledged"]


@pytest.mark.parametrize("other", ["client", "workflow"])
def test_t2_scope_never_falls_back(w, other):
    rows = choices(comparison="decline")
    rows[-1][other] = {"client": "claude", "workflow": "milestone"}[other]
    save(w, rows, ack(w.package))
    row = feature(invoke(w, 1), "comparison")
    assert (row["state"], row["decision"]) == ("missing", None)


@pytest.mark.parametrize("change,state", [
    ({"expires": "2025-03-01"}, "expired"), ({"requirement": 2}, "incompatible"),
])
def test_t2_unusable_decline(w, change, state):
    rows = choices(comparison="decline")
    rows[-1].update(change)
    save(w, rows, ack(w.package))
    report = invoke(w, 1)
    assert feature(report, "comparison")["state"] == state and not report["acknowledged"]


def test_t2_optional_decline_survives_replay(w):
    rows = choices(comparison="decline")
    rows[-1]["expires"] = "2999-01-01"
    approve(w, rows)
    assert read(w.path)["acknowledgements"] == [ack(w.package)]
    for _ in range(2):
        report = invoke(w, 0)
        row = feature(report, "comparison")
        assert (row["state"], row["decision"]) == ("current", "decline")
        assert report["acknowledged"] and report["action"] is None


@pytest.mark.parametrize("fault", [
    "unexpected", "duplicate-key", "duplicate-nested", "duplicate-choice", "duplicate-ack",
    "bad-version", "bad-ack", "missing-owner", "empty-reason", "bad-date", "bad-expiry",
    "bad-requirement", "unknown-feature", "unknown-client", "unknown-workflow", "unknown-decision",
])
def test_t2_invalid_document(w, fault):
    save(w, choices(), ack(w.package))
    doc = read(w.path)
    row = doc["choices"][0]
    if fault == "unexpected":
        row["trusted"] = True
    elif fault == "duplicate-choice":
        doc["choices"].append(row.copy())
    elif fault == "duplicate-ack":
        doc["acknowledgements"] *= 2
    elif fault == "bad-version":
        doc["version"] = True
    elif fault == "bad-ack":
        doc["acknowledgements"][0]["release"] = "latest"
    elif fault == "missing-owner":
        row.pop("owner")
    elif fault == "empty-reason":
        row["reason"] = "  "
    elif fault == "bad-date":
        row["date"] = "2025-02-29"
    elif fault == "bad-expiry":
        row["expires"] = "tomorrow"
    elif fault == "bad-requirement":
        row["requirement"] = True
    elif fault.startswith("unknown-"):
        row[fault.removeprefix("unknown-")] = "unknown"
    raw = json.dumps(doc)
    if fault in ("duplicate-key", "duplicate-nested"):
        key = "version" if fault == "duplicate-key" else "reason"
        raw = raw.replace(f'"{key}":', f'"{key}": "shadow", "{key}":', 1)
    w.path.write_text(raw)
    invoke(w, 2, diagnostic="invalid choices")


@pytest.mark.parametrize("fault", ["forged-ack", "foreign-client", "duplicate", "unapproved"])
def test_t2_no_implicit_approval(w, fault):
    proposal = propose(w, choices())
    doc = read(proposal)
    if fault == "unapproved":
        invoke(w, 2, proposal=proposal, apply=True, diagnostic="approval required")
        return
    if fault == "forged-ack":
        doc["acknowledgements"] = [ack(w.package)]
    elif fault == "foreign-client":
        doc["choices"][0]["client"] = "claude"
    else:
        doc["choices"].append(doc["choices"][0])
    put_json(proposal, doc)
    invoke(w, 2, proposal=proposal, diagnostic="invalid proposal")


def test_t3_legacy_declines_keep_source_and_scope(w):
    legacy_declines(w)
    save(w, choices(omit=("reachability", "project_rules", "comparison")))
    report = invoke(w, 1)
    for name, source in (("reachability", PREFERENCE), ("project_rules", RULES)):
        row = feature(report, name)
        assert (row["state"], row["decision"], row["source"]) == ("current", "decline", source)
    assert feature(report, "comparison")["state"] == "missing"
    approve(w, choices(omit=("reachability", "project_rules"), comparison="decline"))
    assert not ({"reachability", "project_rules"} & {r["feature"] for r in read(w.path)["choices"]})
    (w.root / PREFERENCE).unlink()
    assert feature(invoke(w, 1), "reachability")["state"] == "missing"


def test_t3_conflict_with_explicit_project_decline(w):
    legacy_declines(w)
    save(w, choices(omit=("project_rules",)), ack(w.package))
    report = invoke(w, 1)
    assert feature(report, "reachability")["state"] == "conflicting"
    assert not report["acknowledged"]


def test_t3_milestone_capture_cannot_be_declined_even_with_approval(w):
    route(w, "milestone")
    proposal = propose(w, choices("milestone", capture="decline", comparison="decline"))
    pending = invoke(w, 1, workflow="milestone", proposal=proposal)
    assert feature(pending, "capture")["state"] == "conflicting"
    assert feature(pending, "comparison")["state"] == "current"
    result = invoke(w, 1, workflow="milestone", proposal=proposal, apply=True,
                    approve=pending["preview_sha256"])
    assert not result["acknowledged"] and not w.path.exists()


def test_t3_target_reach_beats_both_declines(w):
    target = enabled_base(w)
    save(w, choices(omit=("project_rules",), reachability="decline"), ack(w.package))
    row = feature(invoke(w, 1, target=target), "reachability")
    assert (row["state"], row["source"]) == ("conflicting", "target")


@pytest.mark.parametrize("mode", ["required", "advisory", "disabled"])
def test_t3_respect_ownership_mode(w, mode):
    policy(w, mode)
    save(w, choices(omit=("ownership",)), ack(w.package))
    row = feature(invoke(w, 0), "ownership")
    assert (row["state"], row["source"], row["mode"]) == ("current", OWNERSHIP, mode)
    assert row["decision"] == ("decline" if mode == "disabled" else "enable")
    contrary = "enable" if mode == "disabled" else "decline"
    save(w, choices(ownership=contrary), ack(w.package))
    assert feature(invoke(w, 1), "ownership")["state"] == "conflicting"


def test_t3_expired_ownership_grace_is_not_authority(w):
    put_json(w.root / OWNERSHIP, dict(format="devtools-ontology-grace/1", repository="fixture",
                                      owner="Owner", reason="Transition", valid_until="2025-01-01"))
    commit(w.root)
    save(w, choices(ownership="decline"), ack(w.package))
    assert feature(invoke(w, 1), "ownership")["state"] in {"expired", "conflicting"}


def test_t3_hook_exception_only_for_named_phase_and_decision(w):
    hook_row(w)
    save(w, choices(omit=("hook",)), ack(w.package))
    scope = ("--phase", "01", "--allow-missing-hook", "DEC-002")
    row = feature(invoke(w, 0, extra=scope), "hook")
    assert (row["state"], row["source"]) == ("current", "DEC-002")
    for args in [(), ("--phase", "01"), ("--phase", "02", *scope[2:])]:
        assert feature(invoke(w, 1, extra=args), "hook")["state"] != "current"
    hook_row(w, decision="Discuss the hook.", reason="hook-exception 01")
    assert feature(invoke(w, 1, extra=scope), "hook")["state"] != "current"


@pytest.mark.parametrize("workflow", WORKFLOWS)
def test_t3_no_blanket_hook_decline(w, workflow):
    route(w, workflow)
    hook_row(w)
    if workflow == "milestone":
        # Neither a roadmap DEC nor a fragment without the bound receipt is a native exception.
        note = w.root / ".planning/milestones/demo/notes/phase-1-ruling.md"
        note.parent.mkdir(parents=True)
        note.write_text('dvt-decision {"hook_exception":"owner approved"}\n')
    save(w, choices(workflow, hook="decline"), ack(w.package, workflow))
    assert feature(invoke(w, 1, workflow=workflow), "hook")["state"] == "conflicting"


@pytest.mark.parametrize("workflow", WORKFLOWS)
def test_t4_both_omissions_survive_noop_and_agents_decline(w, workflow):
    receipt = deliver(w, workflow, omit=UNITS, decline_agents=True)
    prior = ack(w.source, workflow, "claude")
    rows = choices(workflow, "claude", project_rules="decline", omit=("attribution", "capture"))
    save(w, rows, prior)
    # Change only the trusted release metadata, outside the managed destinations.
    w.source = shutil.copytree(w.source, w.box / "updated")
    (w.source / "devtools/PLUGIN_VERSION").write_text(next_patch(prior["release"]) + "\n")
    noop(w, receipt)
    scope = dict(workflow=workflow, client="claude", release=w.source)
    report = invoke(w, 1, **scope)
    assert report["release"] == release_version(w.source) != prior["release"]
    assert not report["acknowledged"]
    for name in ("attribution", "capture"):
        row = feature(report, name)
        assert (row["state"], row["decision"]) == ("missing", None)
    for name in UNITS:
        assert unit(report, name)["state"] == "omitted"
    # A newly mandatory choice in the omitted inventory cannot be hidden by a keep-only sync.
    inventory = read(w.source / INVENTORY)
    rules = inventory["features"]["project_rules"]
    assert rules["workflows"][workflow] == "optional"
    assert feature(report, "project_rules")["state"] == "current"
    rules["workflows"][workflow] = "required"
    rules["requirement"] += 1
    inventory["version"] += 1
    put_json(w.source / INVENTORY, inventory)
    noop(w, receipt)
    revised = invoke(w, 1, **scope)
    assert revised["inventory"] == inventory["version"]
    assert feature(revised, "project_rules")["state"] == "incompatible"
    updated = choices(workflow, "claude")
    next(r for r in updated if r["feature"] == "project_rules")["requirement"] = rules["requirement"]
    proposal = propose(w, updated)
    blocked = invoke(w, 1, proposal=proposal, **scope)
    assert all(r["state"] == "current" for r in blocked["features"])
    assert all(unit(blocked, name)["state"] == "omitted" for name in UNITS)
    invoke(w, 1, apply=True, proposal=proposal, approve=blocked["preview_sha256"], **scope)


@pytest.mark.parametrize("fault,state", [
    ("moved", "moved"), ("receipt", "stale"), ("missing", "missing"), ("contents", "stale"),
])
def test_t4_sync_drift_is_client_specific(w, fault, state):
    receipt = deliver(w)
    save(w, choices() + choices(client="claude"), ack(w.package), ack(w.source, client="claude"))
    scope = dict(client="claude", release=w.source)
    ready = invoke(w, 0, **scope)
    assert ready["delivery"] == "sync" and ready["acknowledged"]
    assert all(unit(ready, name)["state"] == "current" for name in UNITS)
    name = "skills/coders"
    dest, = [d for d, item in receipt["files"].items() if item["origin"] == name + "/SKILL.md"]
    path = w.root / dest
    if fault == "moved":
        config = w.root / ".devtools.toml"
        old = str(Path(dest).parent)
        new = ".claude/skills/relocated/coders"
        config.write_text(config.read_text().replace(f'dest = "{old}"', f'dest = "{new}"'))
        assert not (w.root / new).exists() and path.is_file()
        assert any(s["dest"] == new for s in tomllib.loads(config.read_text())["sync"])
    elif fault == "missing":
        path.unlink()
    else:
        if fault == "contents":
            # Actual bytes and receipt agree, but the trusted source renders different bytes.
            path.write_text("substituted skill\n")
        receipt["files"][dest]["sha256"] = sha256(b"substituted skill\n").hexdigest()
        put_json(w.root / RECEIPT, receipt)
    pending = invoke(w, 1, **scope)
    assert not pending["acknowledged"] and unit(pending, name)["state"] == state
    assert unit(pending, "skills/commit-checks")["state"] == "current"
    assert invoke(w, 0)["acknowledged"]


def test_t4_provider_change_requires_its_own_approval(w):
    route(w, claude="dvtm")
    previous = ack(w.package, client="claude")
    save(w, choices() + choices(client="claude"), ack(w.package), previous)
    assert invoke(w, 0)["acknowledged"]
    route(w, codex="dvtp", claude="dvtm")
    replacement = w.copies / "dvtp"
    report = invoke(w, 1, release=replacement)
    assert report["provider"] == "dvtp" and not report["acknowledged"]
    assert invoke(w, 0, client="claude")["acknowledged"]
    approve(w, [], release=replacement)
    assert sorted(read(w.path)["acknowledgements"], key=lambda a: a["client"]) == [previous, ack(replacement)]


def next_patch(version):
    major, minor, patch = map(int, version.split("."))
    return f"{major}.{minor}.{patch + 1}"


def newer_package(w):
    release = shutil.copytree(w.package, w.box / "next" / "dvtm")
    manifest = read(release / MANIFEST)
    put_json(release / MANIFEST, dict(manifest, version=next_patch(manifest["version"])))
    return release


def test_t4_inventory_addition_and_revision_are_independent_of_version_ack(w):
    route(w, "milestone")
    # Partial adoption has no acknowledgement. A new capture decision must preserve the trial decline.
    save(w, choices("milestone", omit=("capture",), comparison="decline"))
    report = invoke(w, 1, workflow="milestone")
    assert feature(report, "capture")["state"] == "missing"
    assert feature(report, "comparison")["state"] == "current"
    assert not report["acknowledged"]
    approve(w, choices("milestone", omit=set(FEATURES) - {"capture"}), workflow="milestone")
    new = newer_package(w)
    inventory = read(new / INVENTORY)
    assert inventory["version"] == 1 and set(inventory["features"]) == set(FEATURES)
    capture = inventory["features"]["capture"]
    assert capture["workflows"]["milestone"] == "required" and "skills/coders" in capture["units"]
    assert capture["requirement"] == 1
    capture["requirement"] = 2
    inventory["version"] = 2
    put_json(new / INVENTORY, inventory)
    revised = invoke(w, 1, workflow="milestone", release=new)
    assert revised["inventory"] == 2 and not revised["acknowledged"]
    assert feature(revised, "capture")["state"] == "incompatible"
    assert feature(revised, "comparison")["decision"] == "decline"


def test_t5_release_advance_and_downgrade(w):
    save(w, choices(comparison="decline"), ack(w.package))
    new = newer_package(w)
    pending = invoke(w, 1, release=new)
    assert not pending["acknowledged"] and pending["release"] == release_version(new)
    assert feature(pending, "comparison")["state"] == "current"
    approve(w, [], release=new)
    assert read(w.path)["acknowledgements"] == [ack(new)]
    proposal = propose(w, [])
    old = invoke(w, 1, proposal=proposal)
    assert "downgrade" in old["action"].lower() and not old["acknowledged"]
    invoke(w, 1, apply=True, proposal=proposal, approve=old["preview_sha256"])


def test_t5_reenable_requires_reconciliation(w):
    save(w, choices(comparison="decline"), ack(w.package))
    assert invoke(w, 0)["acknowledged"]
    rows = choices(omit=set(FEATURES) - {"comparison"})
    rows[0].update(date="2025-04-01", reason="Reconsider trial")
    approve(w, rows)
    assert feature(invoke(w, 0), "comparison")["decision"] == "enable"
    assert len(read(w.path)["choices"]) == len(FEATURES)


@pytest.mark.parametrize("change", ["proposal", "choices", "target", "release", "route"])
def test_t5_stale_preview_cannot_authorize_apply(w, change):
    proposal = propose(w, choices())
    preview = invoke(w, 0, proposal=proposal)
    release = w.package
    if change == "proposal":
        propose(w, choices(comparison="decline"))
    elif change == "choices":
        save(w, choices(comparison="decline"))
    elif change == "target":
        (w.root / "new.txt").write_text("updated checkout\n")
        commit(w.root)
    elif change == "release":
        release = newer_package(w)
    else:
        route(w, codex="dvtp")
        release = w.copies / "dvtp"
    invoke(w, 2, proposal=proposal, apply=True, approve=preview["preview_sha256"],
           release=release, diagnostic="stale preview")


def test_t5_planning_alias_inside_checkout(w):
    planning_alias(w)
    save(w, choices(), ack(w.package))
    assert invoke(w, 0)["acknowledged"]
    (w.root / "plans/phases").rmdir()
    (w.root / "plans/milestones").mkdir()
    assert not invoke(w, 1)["eligible"]


@pytest.mark.parametrize("kind", ["escape", "private", "missing", "cycle"])
def test_t5_refuse_unsafe_planning_alias(w, kind):
    (w.root / ROUTE).unlink()
    link = w.root / ".planning"
    target = {"escape": "../elsewhere", "private": ".codex/sessions",
              "missing": "absent", "cycle": "loop"}[kind]
    path = w.root / target
    if kind == "cycle":
        path.symlink_to(".planning")
    elif kind != "missing":
        (path / "phases").mkdir(parents=True)
    link.symlink_to(target, target_is_directory=True)
    w.env["AUDIT_DENIED"] = os.path.abspath(path)
    invoke(w, 2, diagnostic="unsafe path", guard=GUARD)


@pytest.mark.parametrize("kind", ["choices", "parent", "proposal"])
def test_t5_no_redirected_write_or_read(w, kind):
    save(w, choices(omit=("comparison",)))
    proposal = propose(w, choices())
    token = invoke(w, 0, proposal=proposal)["preview_sha256"]
    path = {"choices": w.path, "parent": w.path.parent, "proposal": proposal}[kind]
    remote = w.box / "outside"
    path.rename(remote)
    path.symlink_to(remote, target_is_directory=remote.is_dir())
    w.env["AUDIT_DENIED"] = str(remote)
    invoke(w, 2, apply=True, proposal=proposal, approve=token, diagnostic="unsafe path", guard=GUARD)


# The child observes the real replacement boundary. Fail if the guard did not run,
# prior bytes changed early or the replacement was not a complete JSON document.
INTERRUPT = """
import atexit, hashlib, json, os, sys
from pathlib import Path
dest = Path(os.environ.pop("CHOICE_DEST"))
prior = os.environ.pop("CHOICE_PRIOR")
seen = []
def at_replace(event, args):
    if event == "os.rename" and Path(args[1]).name == dest.name:
        if hashlib.sha256(dest.read_bytes()).hexdigest() != prior:
            os._exit(95)
        source = Path(args[0])
        if not source.is_absolute() and args[2] != -1:
            source = dest.parent / source
        if source.resolve().parent != dest.parent or not json.loads(source.read_bytes())["acknowledgements"]:
            os._exit(96)
        seen.append(True)
        raise OSError("synthetic write interruption")
sys.addaudithook(at_replace)
atexit.register(lambda: None if seen == [True] else os._exit(98))
"""


def test_t6_interruption_control(w):
    save(w, choices(omit=("comparison",)))
    prior = w.path.read_bytes()
    temp = w.path.with_name(".new")
    put_json(temp, dict(version=1, choices=choices(), acknowledgements=[ack(w.package)]))
    env = dict(w.env, CHOICE_DEST=str(w.path), CHOICE_PRIOR=sha256(prior).hexdigest())
    code = """
try:
    os.replace(dest.with_name(".new"), dest)
except OSError as exc:
    print(str(exc))
"""
    result = subprocess.run([sys.executable, "-I", "-B", "-c", INTERRUPT + code],
                            cwd=w.root, env=env, text=True, capture_output=True, timeout=10)
    assert result.returncode == 0 and result.stdout == "synthetic write interruption\n"
    assert w.path.read_bytes() == prior and temp.exists()


def test_t6_atomic_restart_scoped_preservation_and_idempotence(w):
    route(w, claude="dvtp")
    other = choices(client="claude", comparison="decline")
    previous = ack(w.copies / "dvtp", client="claude")
    save(w, other, previous)
    prior = w.path.read_bytes()
    denied = [w.root / name for name in (".codex/config.toml", ".codex/hooks.json",
              ".claude/settings.json", ".claude/settings.local.json", ".devtools/coders.local.toml")]
    denied += [w.home / name for name in (".codex/sessions/private.jsonl", ".gitconfig",
               ".local/state/dev-tools-usage/journal.json")]
    for path in denied:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("synthetic-private")
    w.env.update(AUDIT_DENIED=os.pathsep.join(map(str, denied)), CHOICE_DEST=str(w.path),
                 CHOICE_PRIOR=sha256(prior).hexdigest())
    rows = choices()
    proposal = propose(w, rows)
    preview = invoke(w, 0, proposal=proposal, guard=GUARD)
    options = dict(proposal=proposal, apply=True, approve=preview["preview_sha256"])
    invoke(w, 2, **options, guard=INTERRUPT + GUARD, diagnostic="write failed")
    assert w.path.read_bytes() == prior
    assert invoke(w, 0, **options, guard=GUARD)["acknowledged"]
    doc = read(w.path)
    assert set(doc) == {"version", "choices", "acknowledgements"} and doc["version"] == 1
    assert sorted(doc["choices"], key=lambda r: (r["client"], r["feature"])) == sorted(
        other + rows, key=lambda r: (r["client"], r["feature"]))
    assert sorted(doc["acknowledgements"], key=lambda r: r["client"]) == [previous, ack(w.package)]
    data = w.path.read_bytes()
    before = feature_snapshot(w.box)
    repeat = invoke(w, 0, proposal=proposal, guard=GUARD)
    assert repeat["acknowledged"]
    assert invoke(w, 0, apply=True, proposal=proposal, approve=repeat["preview_sha256"],
                  guard=GUARD)["acknowledged"]
    assert w.path.read_bytes() == data and feature_snapshot(w.box) == before


# Round 1. Exercise the installed CLI with the same isolated homes, Git histories
# and read/write snapshots as the original decision and delivery cases.
PHASE_SETTINGS = ".devtools/phase_tool.settings.json"
EXCEPTION = ("--phase", "01", "--allow-missing-hook", "DEC-002")


def test_r1_f1_reconciled_hook_exception(w):
    approve(w, choices())
    original = w.path.read_bytes()
    hook_row(w)
    for phase, decision in (("02", "DEC-002"), ("01", "DEC-003")):
        report = invoke(w, 1, extra=("--phase", phase, "--allow-missing-hook", decision))
        assert feature(report, "hook")["state"] == "conflicting" and not report["acknowledged"]
    report = invoke(w, 0, extra=EXCEPTION)
    row = feature(report, "hook")
    assert (row["state"], row["source"], row["phase"]) == ("current", "DEC-002", "01")
    assert report["acknowledged"] and report["eligible"]
    # The exception must neither replace the normal choice nor leak into the next phase.
    normal = feature(invoke(w, 0, extra=("--phase", "02")), "hook")
    assert (normal["state"], normal["source"], normal["decision"]) == ("current", CHOICES, "enable")
    assert w.path.read_bytes() == original


@pytest.mark.parametrize("change", [{"decision": "decline"}, {"requirement": 2}, {"expires": "2025-03-01"}],
                         ids=["blanket", "wrong-revision", "expired"])
def test_r1_f1_scoped_exception_cannot_validate_bad_choice(w, change):
    hook_row(w)
    rows = choices()
    next(row for row in rows if row["feature"] == "hook").update(change)
    save(w, rows, ack(w.package))
    report = invoke(w, 1, extra=EXCEPTION)
    assert feature(report, "hook")["state"] in {"conflicting", "incompatible", "expired"}
    assert not report["acknowledged"]


# GUARD covers opens and directory listings. Workflow discovery also uses is_dir()
# and is_file(), which do not emit Python audit events.
HISTORY_STAT = """
import os
real_stat = os.stat
def checked_stat(path, *args, **kwargs):
    if isinstance(path, (str, bytes, os.PathLike)) and kwargs.get("follow_symlinks", True):
        actual = os.path.realpath(os.fsdecode(path))
        if actual == forbidden or actual.startswith(forbidden + os.sep):
            os._exit(96)
    return real_stat(path, *args, **kwargs)
forbidden = os.environ["AUDIT_DENIED"]
os.stat = checked_stat
"""


def test_r1_f2_override_ignores_unused_planning_link(w):
    put_json(w.root / PHASE_SETTINGS, {"planning_dir": "safe"})
    safe = w.root / "safe"
    safe.mkdir()
    outside = w.box / "elsewhere"
    (outside / "phases").mkdir(parents=True)
    (outside / "ROADMAP.md").write_text("## Phase 01: Outside\n")
    (w.root / ".planning").symlink_to("../elsewhere", target_is_directory=True)
    w.env["AUDIT_DENIED"] = str(outside)
    control = HISTORY_STAT + '\nfrom pathlib import Path\nPath(".planning/phases").is_dir()'
    probe = subprocess.run([sys.executable, "-I", "-B", "-c", control], cwd=w.root,
                           env=w.env, capture_output=True, timeout=10)
    assert probe.returncode == 96
    guard = HISTORY_STAT + GUARD
    save(w, choices(), ack(w.package))
    assert invoke(w, 0, guard=guard)["acknowledged"]
    # Force history discovery. Only the selected directory may establish the workflow.
    (w.root / ROUTE).unlink()
    (safe / "milestones").mkdir()
    assert "workflow" in invoke(w, 1, guard=guard)["action"].lower()
    (safe / "milestones").rmdir()
    (safe / "phases").mkdir()
    assert invoke(w, 0, guard=guard)["acknowledged"]


def test_r1_f3_relative_planning_link_uses_selected_history_and_decision(w):
    (w.root / ROUTE).unlink()
    put_json(w.root / PHASE_SETTINGS, {"planning_dir": "docs/planning"})
    (w.root / "docs").mkdir()
    (w.root / "docs/planning").symlink_to("../plans", target_is_directory=True)
    hook_row(w)
    (w.root / ".planning").rename(w.root / "plans")
    (w.root / "plans/phases").mkdir()
    save(w, choices(omit=("hook",)), ack(w.package))
    row = feature(invoke(w, 0, extra=EXCEPTION), "hook")
    assert (row["state"], row["source"], row["phase"]) == ("current", "DEC-002", "01")
    (w.root / "plans/phases").rmdir()
    (w.root / "plans/milestones").mkdir()
    assert "workflow" in invoke(w, 1, extra=EXCEPTION)["action"].lower()


@pytest.mark.parametrize("target", ["../../elsewhere", "../.codex/sessions", "redirect/../plans",
                                    "../../project/plans", "../absent", "../docs/planning"])
def test_r1_f3_no_escape_or_unsafe_cancellation(w, target):
    (w.root / ROUTE).unlink()
    put_json(w.root / PHASE_SETTINGS, {"planning_dir": "docs/planning"})
    docs = w.root / "docs"
    docs.mkdir()
    outside = w.box / "elsewhere"
    private = w.root / ".codex/sessions"
    for directory in (outside, private, w.root / "plans", docs / "plans"):
        (directory / "phases").mkdir(parents=True)
    (outside / "nested").mkdir()
    (docs / "redirect").symlink_to(outside / "nested", target_is_directory=True)
    (docs / "planning").symlink_to(target, target_is_directory=True)
    w.env["AUDIT_DENIED"] = os.pathsep.join(map(str, (outside, private)))
    invoke(w, 2, diagnostic="unsafe path", guard=GUARD)


@pytest.mark.parametrize("change", ["deleted", "disabled", "staged", "reason", "malformed", "redirected"])
def test_r1_f4_working_ownership_cannot_hide_drift(w, change):
    policy(w, "required")
    approve(w, choices())
    path = w.root / OWNERSHIP
    original = read(path)
    assert feature(invoke(w, 0), "ownership")["mode"] == "required"
    if change == "redirected":
        outside = w.box / "external-policy"
        path.rename(outside)
        path.symlink_to(outside)
        w.env["AUDIT_DENIED"] = str(outside)
        invoke(w, 2, diagnostic="unsafe path", guard=GUARD)
    elif change == "malformed":
        path.write_text("{")
        invoke(w, 2, diagnostic="invalid input")
    else:
        if change == "deleted":
            path.unlink()
        elif change in ("disabled", "staged"):
            put_json(path, dict(original, mode="disabled"))
            if change == "staged":
                git(w.root, "add", OWNERSHIP)
        else:
            put_json(path, dict(original, reason="Pending owner update"))
        report = invoke(w, 1)
        row = feature(report, "ownership")
        assert (row["state"], row["source"]) == ("conflicting", OWNERSHIP)
        assert not report["acknowledged"] and "ownership" in report["action"]


def test_r1_f4_ownership_bytes_bind_approval(w):
    policy(w, "required")
    proposal = propose(w, choices())
    token = invoke(w, 0, proposal=proposal)["preview_sha256"]
    path = w.root / OWNERSHIP
    path.write_bytes(path.read_bytes() + b"\n")
    invoke(w, 2, proposal=proposal, apply=True, approve=token, diagnostic="stale preview")
    assert not w.path.exists()


@pytest.mark.parametrize("change", ["removed", "restored-untracked", "weakened"])
def test_r1_f4_protected_ownership_survives_head_change(w, change):
    policy(w, "required")
    target = git(w.root, "rev-parse", "HEAD")
    path = w.root / OWNERSHIP
    data = path.read_bytes()
    if change == "weakened":
        policy(w, "disabled")
    else:
        path.unlink()
        commit(w.root)
        if change == "restored-untracked":
            path.write_bytes(data)
    save(w, choices(ownership="decline" if change == "weakened" else "enable"), ack(w.package))
    report = invoke(w, 1, target=target)
    assert feature(report, "ownership")["state"] == "conflicting"
    assert not report["acknowledged"]


def test_r1_f4_missing_policy_is_not_a_decision(w):
    save(w, choices(omit=("ownership",)), ack(w.package))
    row = feature(invoke(w, 1), "ownership")
    assert (row["state"], row["decision"], row["source"]) == ("missing", None, None)
    save(w, choices(), ack(w.package))
    assert feature(invoke(w, 0), "ownership")["source"] == CHOICES
    save(w, choices(omit=("ownership",)), ack(w.package))
    put_json(w.root / OWNERSHIP, dict(format="devtools-ontology-policy/2", repository="fixture",
                                      owner="Owner", reason="Uncommitted", mode="disabled"))
    assert feature(invoke(w, 1), "ownership")["state"] != "current"


def test_r1_f4_empty_tracked_policy_is_invalid(w):
    save(w, choices(), ack(w.package))
    put_json(w.root / OWNERSHIP, {})
    commit(w.root)
    invoke(w, 2, diagnostic="invalid input")


@pytest.mark.parametrize("version", ["latest", "0.02.20", "０.２.２０"], ids=["label", "leading-zero", "unicode"])
def test_r1_g1_first_ack_requires_canonical_version(w, version):
    release = newer_package(w)
    put_json(release / MANIFEST, dict(read(release / MANIFEST), version=version))
    invoke(w, 2, release=release, proposal=propose(w, choices()), diagnostic="invalid input")
    assert not w.path.exists()


@pytest.mark.parametrize("fault", ["features", "workflows", "planning", "receipt", "sync", "reach", "ownership"])
def test_r1_g2_bad_inputs_refuse_cleanly(w, fault):
    release = newer_package(w)
    client = "codex"
    if fault in ("features", "workflows"):
        inventory = read(release / INVENTORY)
        if fault == "features":
            inventory["features"] = []
        else:
            inventory["features"]["hook"]["workflows"] = None
        put_json(release / INVENTORY, inventory)
    elif fault == "planning":
        put_json(w.root / PHASE_SETTINGS, {"planning_dir": 123})
    elif fault in ("receipt", "sync"):
        route(w, claude="sync")
        client, release = "claude", w.source
        if fault == "receipt":
            put_json(w.root / RECEIPT, {"files": {"tool": {}}})
        else:
            (w.root / ".devtools.toml").write_text('[[sync]]\nsource = "skills/coders"\n')
    else:
        put_json(w.root / (REACH if fault == "reach" else OWNERSHIP), {"other": True})
        commit(w.root)
    invoke(w, 2, release=release, client=client, diagnostic="invalid input")


def test_r1_g3_unknown_inventory_id_cannot_be_acknowledged(w):
    # This inspector knows the nine v1 IDs. Exercise a newer sync source as data.
    release = shutil.copytree(w.source, w.box / "next-source")
    route(w, claude="sync")
    inventory = read(release / INVENTORY)
    inventory["version"] += 1
    inventory["features"]["new_gate"] = dict(inventory["features"]["index"])
    put_json(release / INVENTORY, inventory)
    invoke(w, 2, release=release, client="claude", proposal=propose(w, []), diagnostic="invalid input")
    assert not w.path.exists()


@pytest.mark.parametrize("name,source", [("project_rules", RULES), ("reachability", PREFERENCE)])
def test_r1_g4_legacy_decline_needs_new_requirement_review(w, name, source):
    legacy_declines(w)
    approve(w, choices(omit=("project_rules", "reachability")))
    release = newer_package(w)
    inventory = read(release / INVENTORY)
    inventory["version"] += 1
    spec = inventory["features"][name]
    assert spec["workflows"]["phase"] == "optional"
    spec["requirement"] += 1
    put_json(release / INVENTORY, inventory)
    proposal = propose(w, [])
    report = invoke(w, 1, release=release, proposal=proposal)
    row = feature(report, name)
    assert (row["decision"], row["source"], row["requirement"]) == ("decline", source, 2)
    assert row["state"] == "incompatible" and not report["acknowledged"]
    unchanged = "reachability" if name == "project_rules" else "project_rules"
    assert feature(report, unchanged)["state"] == "current"
    invoke(w, 1, release=release, proposal=proposal, apply=True, approve=report["preview_sha256"])
    reviewed = choices(omit=set(FEATURES) - {name}, **{name: "decline"})
    reviewed[0]["requirement"] = 2
    approve(w, reviewed, release=release)
    assert feature(invoke(w, 0, release=release), name)["state"] == "current"


def test_r1_g4_legacy_revision_and_applicability_are_independent(w):
    legacy_declines(w)
    approve(w, choices(omit=("project_rules", "reachability")))
    release = newer_package(w)
    inventory = read(release / INVENTORY)
    inventory["version"] += 1
    put_json(release / INVENTORY, inventory)
    proposal = propose(w, [])
    same = invoke(w, 0, release=release, proposal=proposal)
    assert feature(same, "reachability")["state"] == "current"
    inventory["features"]["reachability"]["workflows"]["phase"] = "required"
    put_json(release / INVENTORY, inventory)
    changed = invoke(w, 1, release=release, proposal=proposal)
    assert feature(changed, "reachability")["state"] == "conflicting"


def test_r1_g6_require_canonical_project_ancestors(w):
    save(w, choices(), ack(w.package))
    parent = w.box / "real"
    parent.mkdir()
    alias = w.box / "alias"
    alias.symlink_to(parent, target_is_directory=True)
    w.root.rename(parent / "project")
    w.root = alias / "project"
    invoke(w, 2, diagnostic="unsafe path")
    w.root = w.root.resolve()
    assert invoke(w, 0)["acknowledged"]


def test_r1_g7_head_only_reach_provenance(w):
    target = git(w.root, "rev-parse", "HEAD")
    put_json(w.root / REACH, dict(version=1, runtime=True, source_dirs=["src"],
                                  roots={"demo": {"path": "src/demo/cli.py", "name": "main"}}))
    save(w, choices(), ack(w.package))
    assert feature(invoke(w, 0, target=target), "reachability")["source"] == REACH
    head = commit(w.root)
    assert git(w.root, "merge-base", head, target) == target
    assert not git(w.root, "ls-tree", target, "--", REACH)
    assert feature(invoke(w, 0), "reachability")["source"] == "target"
    row = feature(invoke(w, 0, target=target), "reachability")
    assert (row["source"], row["decision"], row["state"]) == (REACH, "enable", "current")
    (w.root / REACH).unlink()
    assert feature(invoke(w, 1, target=target), "reachability")["state"] == "conflicting"


def test_r1_g8_disabled_client_is_inapplicable_across_workflows(w):
    save(w, choices(), ack(w.package))
    scope = dict(workflow="milestone", client="claude")
    report = invoke(w, 0, **scope)
    assert report["delivery"] == "disabled" and not report["eligible"] and not report["acknowledged"]
    assert not report["units"] and all(row["state"] == "inapplicable" for row in report["features"])
    proposal = propose(w, choices("milestone", "claude"))
    blocked = invoke(w, 1, **scope, proposal=proposal)
    invoke(w, 1, **scope, proposal=proposal, apply=True, approve=blocked["preview_sha256"])
    assert "workflow" in invoke(w, 1, workflow="milestone")["action"].lower()


def choice_sync_check(w, *, source=None, strict=False):
    args = ["check", "--project", w.root, "--source", source or w.source, "--as-is"]
    if strict:
        args.append("--strict")
    before = feature_snapshot(w.box)
    result = subprocess.run([sys.executable, "-I", "-B", w.source / "devtools/sync.py", *args],
                            env=w.env, cwd=w.root, text=True, capture_output=True, timeout=30)
    preserve(w, before)
    assert "0 problem(s)" in result.stdout and "not compared" not in result.stderr
    assert not w.path.exists()
    return result


def sync_without(w, omit, *, custom=False):
    """Silence optional reminders so no unrelated report can account for strict exit 5."""
    # Components also ships split scripts. Omit those mappings with their parent.
    config_data = tomllib.loads((w.source / "examples/phase-project.devtools.toml").read_text())
    sources = {item["source"] for item in config_data["sync"]
               if any(Path(item["source"]).is_relative_to(name) for name in omit)}
    deliver(w, omit=sources)
    config = w.root / ".devtools.toml"
    contents = config.read_text()
    if custom:
        contents = contents.replace('dest = ".claude/skills/process-phase"', 'dest = "tooling/process-phase"')
    config.write_text(f"declined = {json.dumps(omit)}\n" + contents)
    sync(w, "apply", "--source", w.source, "--as-is")
    receipt = read(w.root / RECEIPT)
    if custom:
        assert receipt["files"]["tooling/process-phase/SKILL.md"]["origin"] == "skills/phase/process-phase/SKILL.md"
    noop(w, receipt)
    report = invoke(w, 1, client="claude", release=w.source)
    assert {r["source"]: r["state"] for r in report["units"] if r["state"] != "current"} == {
        name: "omitted" for name in omit}
    assert not report["acknowledged"]


@pytest.mark.parametrize("omit", [(*UNITS, "skills/components"), ("skills/workflow-routing",)],
                         ids=["declined", "routing"])
def test_r1_f5_sync_noop_strict_counts_required_omissions(w, omit):
    sync_without(w, omit)
    plain = choice_sync_check(w)
    strict = choice_sync_check(w, strict=True)
    assert plain.returncode == 0 and plain.stdout == strict.stdout
    assert not any(text in strict.stdout for text in ("not current:", "not taken", "new in dev-tools"))
    assert "Feature choices (claude, phase): omitted " in strict.stdout
    assert all(name in strict.stdout for name in omit)
    assert "--claude-root" in strict.stdout and "--workflow phase" in strict.stdout
    assert strict.returncode == 5


def test_r1_f5_sync_noop_complete_strict(w):
    receipt = deliver(w)
    noop(w, receipt)
    strict = choice_sync_check(w, strict=True)
    assert strict.returncode == 0 and "Feature choices" not in strict.stdout


def test_r1_g5_relative_source_keeps_notice(w):
    (w.root / "source").symlink_to(w.source, target_is_directory=True)
    deliver(w, omit=UNITS)
    dry = sync(w, "apply", "--source", "source", "--as-is", "--dry-run")
    check = choice_sync_check(w, source="source")
    assert check.returncode == 0
    for text in (dry, check.stdout):
        assert "Feature choices (claude, phase): omitted skills/coders, skills/commit-checks" in text


@pytest.mark.parametrize("custom", [False, True], ids=["no-process-phase", "custom-destination"])
def test_r1_g9_explicit_sync_scope(w, custom):
    # The saved route explicitly binds Claude to phase sync and Codex to a plugin.
    omitted = "skills/coders" if custom else "skills/phase/process-phase"
    sync_without(w, (omitted,), custom=custom)
    plain = choice_sync_check(w)
    assert plain.returncode == 0 and "Feature choices (codex" not in plain.stdout
    assert "Feature choices (claude, phase)" in plain.stdout and omitted in plain.stdout
    assert choice_sync_check(w, strict=True).returncode == 5


def test_r1_g9_sync_hint_marks_local_target(w):
    deliver(w, omit=UNITS)
    checked = choice_sync_check(w)
    assert checked.returncode == 0
    hint, = [line for line in checked.stdout.splitlines() if "Feature choices (claude, phase)" in line]
    assert "inspect" in hint and "--target " in hint
    if "--target HEAD" in hint:
        assert "local" in checked.stdout.lower()


def test_r1_f1_approval_tracks_the_scoped_decision_bytes(w):
    hook_row(w)
    proposal = propose(w, choices())
    preview = invoke(w, 0, extra=EXCEPTION, proposal=proposal)
    assert feature(preview, "hook")["source"] == "DEC-002"
    hook_row(w, reason="Owner revised the reason for this phase")
    revised = invoke(w, 0, extra=EXCEPTION, proposal=proposal)
    assert revised["preview_sha256"] != preview["preview_sha256"]
    invoke(w, 2, extra=EXCEPTION, proposal=proposal, apply=True,
           approve=preview["preview_sha256"], diagnostic="stale preview")
    assert not w.path.exists()
    invoke(w, 0, extra=EXCEPTION, proposal=proposal, apply=True, approve=revised["preview_sha256"])
    assert read(w.path)["choices"] == choices()
    assert feature(invoke(w, 0), "hook")["decision"] == "enable"
