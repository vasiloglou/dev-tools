"""Additional synthetic controls for the audit reader and its subprocess boundary."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

from test_consumer_audit import (
    AUDIT, BASE, END, GUARD, INDEX, PROBES, SECRET, START, audit, boundary, commit,
    current_plugin, doctor, git, inspector, poison, replay, repository, roster, single,
    template, trusted, world,
)
from test_commit_install import feature_snapshot, put_json


@pytest.mark.parametrize("case", ["include", "redirect", "alternates", "linked-backlink", "linked-config"])
def test_audit_rejects_redirected_metadata(world, case):
    w = world
    root = w.root
    private = w.box / "private"
    private.write_text("[alias]\n    example = " + SECRET + "\n")
    if case == "include":
        git(root, "config", "--local", "include.path", str(private))
    elif case == "redirect":
        (root / ".git/commondir").write_text(".\n")
    elif case == "alternates":
        (root / ".git/objects/info/alternates").write_text(str(w.box) + "\n")
    else:
        root = w.box / "linked"
        git(w.root, "worktree", "add", "-q", "--detach", str(root), "HEAD")
        directory = Path((root / ".git").read_text().strip().removeprefix("gitdir: "))
        if case == "linked-backlink":
            (directory / "gitdir").write_text(str(w.root / ".git") + "\n")
        else:
            (directory / "config.worktree").symlink_to(private)
    audit(w, "--root", root, "--harness", "codex", invalid=True)


@pytest.mark.parametrize("redirect", [True, False])
def test_audit_rejects_inspector_substitution(world, redirect):
    w = world
    package = shutil.copytree(w.inspector, w.box / "substitute")
    assert single(w, "claude", inspector=package)["probes"] == PROBES
    reader = package / "skills/workflow-routing/scripts/setup.py"
    reader.unlink()
    if redirect:
        reader.symlink_to(w.inspector / reader.relative_to(package))
    else:
        reader.write_text('from pathlib import Path\nPath("executed").touch()\n')
    before = feature_snapshot(w.box)
    result = subprocess.run([sys.executable, "-I", "-B", AUDIT, "--inspector", package,
                             "--root", w.root, "--harness", "claude", "--target", BASE],
                            cwd=w.box, env=w.env, text=True, capture_output=True, timeout=20)
    assert feature_snapshot(w.box) == before
    assert (result.returncode, result.stdout, result.stderr) == (2, "", "consumer audit: invalid input\n")


@pytest.mark.parametrize("destination", ["module", "outside", "client"])
def test_audit_module_link_bounds(world, destination):
    w = world
    module = w.root / "src/reader.py"
    shared = w.root / "library/reader.py"
    shared.parent.mkdir()
    module.rename(shared)
    module.symlink_to("../library/reader.py")
    assert trusted(w.inspector, w.root, INDEX, "--root", w.root, "write").returncode == 0
    if destination != "module":
        private = w.box / "outside.py" if destination == "outside" else w.root / ".claude/settings.py"
        private.parent.mkdir(exist_ok=True)
        shutil.copyfile(shared, private)
        module.unlink()
        module.symlink_to(os.path.relpath(private, module.parent))
    row = single(w)
    assert row["probes"]["index"] == ("working" if destination == "module" else "failed")
    assert SECRET + "-import" not in json.dumps(row)


RANGE_CHECK = "python3 skills/commit-checks/scripts/check.py --range origin/main..HEAD"
PR_JOB = "github.event_name == 'pull_request'"
PUSH_FIRST = "on:\n  push:\n    branches: [main]\n  pull_request:"
PR_FIRST = "on: [pull_request, push]"
RUNNER = 'runner="skills/commit-checks/scripts/check.py"\npython3 "$runner" --range "$BASE_SHA..$HEAD_SHA"'


@pytest.mark.parametrize("trigger,condition,run,expected", [
    pytest.param(PUSH_FIRST, "", RANGE_CHECK, "present", id="mapping"),
    pytest.param("on: [push, pull_request]", "", RANGE_CHECK, "present", id="list"),
    pytest.param('"on":\n  pull_request:', "", RANGE_CHECK, "present", id="quoted"),
    pytest.param(PUSH_FIRST, PR_JOB, RUNNER, "present", id="pr-runner"),
    pytest.param(PR_FIRST, PR_JOB, RUNNER, "present", id="pr-first"),
    pytest.param(PR_FIRST, "github.event_name == 'push'", RANGE_CHECK, "absent", id="push-job"),
    pytest.param("on: push", "", RANGE_CHECK, "absent", id="push-only"),
    pytest.param("on: pull_request", "", "python3 -m pytest", "absent", id="pr-only"),
    pytest.param("on: pull_request_target", "", RANGE_CHECK, "absent", id="different-event"),
    pytest.param(PR_FIRST, "", "echo " + RANGE_CHECK, "absent", id="echo"),
    pytest.param(PR_FIRST, "", "python3 -m pytest  # " + RANGE_CHECK, "absent", id="comment"),
    pytest.param(PR_FIRST, "", "python3 tools/healthcheck.py --range origin/main..HEAD",
                 "absent", id="different-script"),
    pytest.param(PR_FIRST, "", "python3 skills/commit-checks/scripts/check.py --staged\n"
                 "python3 report.py --range origin/main..HEAD", "absent", id="unrelated-range"),
])
def test_r3_f1_pr_range_wiring(world, trigger, condition, run, expected):
    checker = "skills/commit-checks/scripts/check.py"
    shutil.copy2(world.inspector / checker, world.root / checker)
    workflow = world.root / ".github/workflows/checks.yml"
    workflow.parent.mkdir(parents=True)
    predicate = f"    if: {condition}\n" if condition else ""
    workflow.write_text(f"name: checks\n{trigger}\njobs:\n  checks:\n{predicate}"
                        "    runs-on: ubuntu-latest\n    env:\n"
                        "      BASE_SHA: ${{ github.event.pull_request.base.sha }}\n"
                        "      HEAD_SHA: ${{ github.event.pull_request.head.sha }}\n"
                        "    steps:\n      - uses: actions/checkout@v4\n"
                        "        with:\n          fetch-depth: 0\n      - run: |\n"
                        + "".join(f"          {line}\n" for line in run.splitlines()))
    commit(world.root, "human")
    assert single(world)["pr"] == dict(wiring=expected, bypass_possible=True)


# The worker has an isolated interpreter and a fresh environment. Install the
# independent T4 observer there before the product adds its own restrictions.
def guarded_worker(injection=""):
    trap, separator, _ = GUARD.partition("sys.argv.pop(0)")
    assert separator
    return f"""
import os, subprocess, sys
bootstrap = "import os\\nos.environ['AUDIT_DENIED'] = " + repr(os.environ['AUDIT_DENIED']) + "\\n"
bootstrap += {trap!r} + {injection!r}
launch = subprocess.run
workers = 0
def observe_child(argv, *args, **kwargs):
    global workers
    if argv[0] == sys.executable and "-c" in argv:
        workers += 1
        argv = list(argv)
        code = argv.index("-c") + 1
        argv[code] = bootstrap + argv[code]
        result = launch(argv, *args, **kwargs)
        if result.returncode == 97:
            os._exit(97)
        return result
    return launch(argv, *args, **kwargs)
subprocess.run = observe_child
try:
    exec({GUARD!r})
finally:
    if workers != 1:
        os._exit(98)
"""


def test_r3_f2_worker_guard_positive_control(world):
    # Attempt a caught read from inside observe(), after restrict_reads().
    # This ordinary filename is denied only by the independent test observer.
    w = world
    sentinel = w.root / "forbidden.txt"
    sentinel.write_text(SECRET)
    w.env["AUDIT_DENIED"] = str(sentinel)
    injection = """
def attempt(frame, event, arg):
    if event == "call" and frame.f_code.co_name == "observe":
        sys.setprofile(None)
        try:
            with open("forbidden.txt") as stream:
                raise ValueError(stream.read())
        except (OSError, ValueError):
            pass
sys.setprofile(attempt)
"""
    before = feature_snapshot(w.box)
    call = subprocess.run([sys.executable, "-I", "-B", "-c", guarded_worker(injection),
                           AUDIT, "--inspector", w.inspector, "--target", BASE,
                           "--root", w.root, "--harness", "codex"],
                          cwd=w.box, env=w.env, capture_output=True, timeout=30)
    assert feature_snapshot(w.box) == before
    assert (call.returncode, call.stdout, call.stderr) == (97, b"", b"")


@pytest.mark.parametrize("private", [False, True], ids=["poisoned", "client-link"])
def test_r3_f2_worker_boundaries(world, private):
    w = world
    poison(w)
    if private:
        secret = w.root / ".claude/sessions"
        secret.mkdir()
        (secret / "hidden.py").write_text(SECRET)
        module = w.root / "src/reader.py"
        module.unlink()
        module.symlink_to("../.claude/sessions/hidden.py")
        w.env["AUDIT_DENIED"] += os.pathsep + str(secret)
    row = single(w, guard=guarded_worker())
    assert row["doctor_exit"] == 1
    expected = PROBES | dict(index="failed", graph="failed") if private else PROBES
    assert row["probes"] == expected


def frozen_setups(w, inspector, exit_code=1):
    result = doctor(inspector, w.root, "codex")
    assert (result.returncode, result.stderr) == (exit_code, "")
    return {item["feature"]: item["setup"] for item in json.loads(result.stdout)["features"]}


def test_r3_f3_graph_and_index_scope(world, inspector):
    # Exercise the real inspector. Only disabled delivery makes graph
    # inapplicable, and in that case the index is inapplicable too.
    w = world
    active = frozen_setups(w, inspector)
    assert active["index"] == active["graph"] == "configured"
    (w.root / "guide/catalog/graph.md").unlink()
    missing = frozen_setups(w, inspector)
    assert (missing["index"], missing["graph"]) == ("configured", "missing")
    put_json(w.root / ".devtools/workflow-routing.json",
             dict(version=1, workflow="phase", delivery=dict(codex="disabled", claude="plugin")))
    assert frozen_setups(w, inspector, 0) == dict.fromkeys(PROBES, "inapplicable")
    before = feature_snapshot(w.box)
    direct = boundary("audit_checkout")(w.root, "codex", BASE, w.inspector)
    assert feature_snapshot(w.box) == before
    assert direct == single(w)
    assert (direct["doctor_exit"], direct["delivery"]) == (0, "disabled")
    assert direct["probes"] == dict.fromkeys(PROBES, "inapplicable")


def fresh_catalog(w, fields):
    path = w.root / "guide/catalog/COMPONENTS.md"
    path.write_text("# Components\n\n### reader.input\n- does: Read input\n"
                    "- verbs: read input\n- status: canonical\n" + fields + "\n")
    for args in (("write",), ("--check", "--strict")):
        result = trusted(w.inspector, w.root, INDEX, "--root", w.root, *args)
        assert result.returncode == 0, (result.stdout, result.stderr)
    commit(w.root, "human")


@pytest.mark.parametrize("private", [False, True], ids=["clean", "private"])
def test_r3_f4_root_package(world, inspector, private):
    w = world
    for folder in (".devtools", "scripts"):
        path = w.root / folder / "components_index.settings.json"
        put_json(path, dict(json.loads(path.read_bytes()), package_dir="."))
    (w.root / "src/reader.py").rename(w.root / "reader.py")
    fresh_catalog(w, "- modules: reader.py, scripts/, skills/")
    assert frozen_setups(w, inspector)["index"] == "configured"
    if private:
        client = w.root / ".codex/sessions"
        client.mkdir(parents=True)
        (client / "hidden.py").write_text(SECRET)
        w.env["AUDIT_DENIED"] = str(client.parent)
        row = single(w, guard=guarded_worker())
        assert all(row["probes"][name] != "working" for name in ("index", "graph"))
    else:
        row = single(w)
        assert (row["doctor_exit"], row["probes"]["index"], row["probes"]["graph"]) == (
            1, "working", "working")


@pytest.mark.parametrize("binding", ["skills/commit-checks/hooks", ".git/hooks"], ids=["managed", "manual"])
def test_r3_f4_configured_hook(world, inspector, binding):
    w = world
    unit = "skills/commit-checks"
    # Each inspector checks its own release's launcher byte for byte.
    shutil.copytree(inspector / unit / "hooks", w.root / unit / "hooks")
    shutil.copy2(inspector / unit / "scripts/check.py", w.root / unit / "scripts/check.py")
    if binding == ".git/hooks":
        hook = w.root / binding / "pre-commit"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text(f"#!/bin/sh\n./{unit}/hooks/dvt-python {unit}/scripts/check.py --root . --staged || exit $?\n")
        hook.chmod(0o755)
        (hook.parent / "dvt-python").write_text(SECRET)
    git(w.root, "config", "--local", "core.hooksPath", binding)
    assert frozen_setups(w, inspector)["hook"] == "configured"
    shutil.copytree(w.inspector / unit / "hooks", w.root / unit / "hooks", dirs_exist_ok=True)
    shutil.copy2(w.inspector / unit / "scripts/check.py", w.root / unit / "scripts/check.py")
    w.env["AUDIT_DENIED"] = str(w.root / ".git/hooks/dvt-python")
    row = single(w, guard=guarded_worker())
    assert row["doctor_exit"] == 1
    assert {f["feature"]: f["setup"] for f in row["features"]}["hook"] == "configured"
    assert row["probes"]["hook"] == "untested"


@pytest.mark.parametrize("alias", [False, True], ids=["real", "symlink"])
def test_r3_f4_symlinked_stdlib(world, alias):
    # Model an interpreter whose trusted stdlib prefix is a symbolic link.
    # Only redirect lookups for the actual running interpreter's library.
    w = world
    prefix = w.box / "stdlib"
    if alias:
        prefix.symlink_to(Path(os.__file__).resolve().parent, target_is_directory=True)
    w.env["AUDIT_DENIED"] = str(w.root / ".claude")
    injection = f"""
import importlib.util
library = os.path.dirname(os.path.realpath(os.__file__))
sys.path.insert(0, {str(prefix)!r} if {alias!r} else library)
assert os.path.samefile(sys.path[0], library)
assert 'tomllib' not in sys.modules
assert importlib.util.find_spec('tomllib').origin.startswith(sys.path[0] + os.sep)
"""
    row = single(w, guard=guarded_worker(injection))
    assert row["doctor_exit"] == 1 and row["probes"] == PROBES


@pytest.mark.parametrize("case,location,field,bad", [
    pytest.param("exact", "receipt", "sha256", "not-hex", id="normal-digest"),
    pytest.param("empty", "receipt", "sha256", "not-hex", id="empty-digest"),
    pytest.param("unconfirmed", "receipt", "source", "", id="empty-source"),
    pytest.param("unconfirmed", "receipt", "interval", "invalid", id="empty-interval"),
    pytest.param("no-consent", "manifest", "window", [END, START], id="false-window"),
    pytest.param("no-consent", "input", "sha256", "A" * 64, id="false-input"),
    pytest.param("no-consent", "receipt", "interval", [END, END], id="false-receipt"),
    pytest.param("no-declaration", "manifest", "window", "invalid", id="omitted-window"),
    pytest.param("no-declaration", "input", "source", "", id="omitted-input"),
    pytest.param("no-declaration", "receipt", "sha256", "0" * 63, id="omitted-receipt"),
])
def test_r3_f5_malformed_recovery(world, case, location, field, bad):
    evidence = replay(case)
    if location == "receipt":
        if not evidence["receipts"]:
            evidence["receipts"].append(replay("exact")["receipts"][0])
        item = evidence["receipts"][0]
    elif location == "input":
        item = evidence["manifest"]["inputs"][0]
    else:
        item = evidence["manifest"]
    item[field] = bad
    entry = dict(repository(world.root, SECRET, "codex"), recovery=evidence)
    audit(world, "--roster", roster(world, entry), invalid=True)


@pytest.mark.parametrize("reasoning,expected", [(5, "replayed"), (10, "partial")])
def test_r3_f5_reasoning_is_part_of_output(reasoning, expected):
    evidence = replay("exact")
    evidence["receipts"][0]["counters"].update(output=5, reasoning_output=reasoning)
    assert boundary("recovery")(**evidence) == expected


def test_r3_f5_unmatched_valid_receipt():
    evidence = replay("empty")
    evidence["receipts"].append(replay("exact")["receipts"][0])
    assert boundary("recovery")(**evidence) == "partial"


@pytest.mark.parametrize("field,name", [
    ("modules", "src/sessions/store.py"), ("tests", "tests/transcripts/test_parse.py"),
    ("tests", "tests/unit"), ("duplicates", "legacy"), ("modules", "support"),
])
def test_r3_f6_public_catalog_paths(world, field, name):
    path = world.root / name
    leaf = path if path.suffix else path / "README.md"
    leaf.parent.mkdir(parents=True)
    leaf.write_text('"""Public fixture."""\n')
    extra = ", " + name if field == "modules" else f"\n- {field}: {name}"
    fresh_catalog(world, "- modules: src/reader.py" + extra)
    row = single(world)
    assert (row["doctor_exit"], row["probes"]["index"], row["probes"]["graph"]) == (
        1, "working", "working")


@pytest.mark.parametrize("change", ["sibling", "untracked", "redirect", "hardlink"])
def test_public_package_never_authorizes_history(world, change):
    w = world
    module = w.root / "src/sessions/store.py"
    module.parent.mkdir()
    module.write_text('"""Public code."""\n')
    fresh_catalog(w, "- modules: src/reader.py, src/sessions/store.py")
    history = module.with_name("history.jsonl")
    history.write_text(SECRET)
    denied = [history]
    if change == "untracked":
        git(w.root, "rm", "--cached", "src/sessions/store.py")
        git(w.root, "commit", "-qm", "Remove public module from inventory")
        denied.append(module)
    elif change in ("redirect", "hardlink"):
        client = w.root / ".claude/transcripts/hidden.py"
        client.parent.mkdir(parents=True)
        client.write_text(SECRET)
        module.unlink()
        if change == "redirect":
            module.symlink_to(client)
        else:
            module.hardlink_to(client)
        denied.extend((client, module))
    w.env["AUDIT_DENIED"] = os.pathsep.join(map(str, denied))
    row = single(w, guard=guarded_worker())
    for name in ("index", "graph"):
        assert (row["probes"][name] == "working") == (change == "sibling")


@pytest.mark.parametrize("layout", ["bare", "relative"])
def test_r3_f6_linked_layouts(world, inspector, layout):
    w = world
    common = w.root / ".git"
    linked = w.box / "linked"
    if layout == "bare":
        git(w.root, "config", "--local", "core.bare", "true")
        common = common.rename(w.box / "store.git")
        assert git(common, "rev-parse", "--is-bare-repository") == "true"
        git(common, "worktree", "add", "-q", "--detach", str(linked), "HEAD")
    else:
        try:
            git(w.root, "worktree", "add", "--relative-paths", "-q", "--detach", str(linked), "HEAD")
        except subprocess.CalledProcessError as error:
            if "unknown option" in error.stderr and "relative-paths" in error.stderr:
                pytest.skip("Git lacks worktree add --relative-paths")
            raise
    pointer = (linked / ".git").read_text().strip().removeprefix("gitdir: ")
    assert Path(pointer).is_absolute() == (layout == "bare")
    assert git(linked, "rev-parse", "--show-toplevel") == str(linked)
    assert git(linked, "rev-parse", "--path-format=absolute", "--git-common-dir") == str(common)
    w.root = linked
    assert frozen_setups(w, inspector)["index"] == "configured"
    assert single(w)["probes"] == PROBES


@pytest.mark.parametrize("modified", [False, True], ids=["tracked", "modified"])
def test_r3_f6_configured_ownership(world, inspector, modified):
    policy = world.root / ".devtools/ontology-policy.json"
    put_json(policy, dict(format="devtools-ontology-policy/2", repository=SECRET,
                          owner=SECRET, reason=SECRET, mode="required"))
    commit(world.root, "human")
    if modified:
        policy.write_text(policy.read_text() + "\n")
    assert frozen_setups(world, inspector)["ownership"] == "configured"
    row = single(world)
    assert row["doctor_exit"] == 1
    assert row["probes"]["ownership"] == ("failed" if modified else "working")


@pytest.mark.parametrize("gap", [False, True], ids=["complete", "second-gap"])
def test_r3_f6_multiple_sources(world, gap):
    evidence = replay("exact")
    second = dict(source="second", interval=[START, END], sha256="a" * 64)
    evidence["manifest"]["inputs"].append(second)
    if not gap:
        evidence["receipts"].append(dict(second, complete=True, counters=dict(
            fresh_input=8, cache_read=0, cache_write=0, output=5, reasoning_output=0)))
    entry = dict(repository(world.root, SECRET, "codex"), recovery=evidence)
    row, = audit(world, "--roster", roster(world, entry))["rows"]
    assert row["recovery"] == dict(status="partial" if gap else "replayed", window=[START, END],
                                   gaps=[[START, END]] if gap else [], history="unknown")
