"""Phase 2 audit contract. Only synthetic projects, declarations and digest receipts."""

import copy
from datetime import date, datetime, timezone
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tarfile
from types import SimpleNamespace

import pytest

from test_commit_install import FEATURE_ACTIONS, FEATURE_COMMAND, ROOT, feature_snapshot, put_json


AUDIT = ROOT / FEATURE_COMMAND.with_name("audit.py")
INDEX = "skills/components/scripts/components_index.py"
CLIENTS = ("codex", "claude")
BASE = "audit-base"
SECRET = "fixture-private"
# A phase 1 declaration is never evidence of successful execution.
SETUP = dict(index="configured", graph="configured", ownership="missing", hook="missing",
             project_rules="missing", reachability="missing", capture="unknown",
             attribution="unknown", comparison="unknown")
PROBES = dict(index="working", graph="working", ownership="untested", hook="failed",
              project_rules="untested", reachability="untested", capture="untested",
              attribution="working", comparison="untested")
UNASSESSED = dict(status="unassessed", window=None, gaps=[], history="unknown")


def isolated(home):
    return dict(HOME=str(home), PATH=os.defpath, DVT_PYTHON=sys.executable, LC_ALL="C",
                GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_OPTIONAL_LOCKS="0",
                GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="", GIT_TERMINAL_PROMPT="0")


def git(root, *args):
    return subprocess.check_output(
        ["git", "-c", "gc.auto=0", "-c", "maintenance.auto=false", "-c", "core.hooksPath=/dev/null",
         "-c", "core.fsmonitor=false", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid", *args],
        cwd=root, env=isolated(root.parent), text=True, stderr=subprocess.PIPE).strip()


def commit(root, trailer=None):
    git(root, "add", ".")
    message = SECRET + "-subject"
    if trailer:
        message += "\n\nCoded-By: " + trailer
    git(root, "commit", "-qm", message)
    return git(root, "rev-parse", "HEAD")


def trusted(package, root, script, *args):
    return subprocess.run([package / "bin/dvt-python", "-I", "-B", package / script, *args],
                          cwd=root, env=isolated(root.parent), capture_output=True, text=True, timeout=30)


def archived_plugin(tmp_path_factory, revision, version):
    """Extract a complete historical delivery, keeping its readers together."""
    folder = tmp_path_factory.mktemp("trusted").resolve()
    raw = subprocess.check_output(["git", "archive", "--format=tar", revision, "plugins/dvtm"],
                                  cwd=ROOT, env=isolated(folder))
    with tarfile.open(fileobj=io.BytesIO(raw)) as archive:
        assert all((item.isdir() or item.isfile()) and not Path(item.name).is_absolute()
                   and ".." not in Path(item.name).parts for item in archive)
        archive.extractall(folder, filter="data")
    package = folder / "plugins/dvtm"
    manifest = json.loads((package / ".claude-plugin/plugin.json").read_bytes())
    assert (manifest["name"], manifest["version"]) == ("dvtm", version)
    return package


@pytest.fixture(scope="module")
def inspector(tmp_path_factory):
    """Keep the approved Phase 1 inspector for the historical controls and choices suite."""
    package = archived_plugin(tmp_path_factory, "175b8a44", "0.2.17")
    preflight = trusted(package, package.parent, FEATURE_COMMAND, "--help")
    assert preflight.returncode == 0 and "--features" in preflight.stdout and not preflight.stderr
    return package


@pytest.fixture(scope="module")
def current_plugin(tmp_path_factory):
    folder = tmp_path_factory.mktemp("current").resolve()
    package = shutil.copytree(ROOT / "plugins/dvtm", folder / "dvtm", symlinks=True)
    manifest = json.loads((package / ".claude-plugin/plugin.json").read_bytes())
    version = (ROOT / "devtools/PLUGIN_VERSION").read_text().strip()
    assert (manifest["name"], manifest["version"]) == ("dvtm", version)
    assert (package / AUDIT.relative_to(ROOT)).read_bytes() == AUDIT.read_bytes()
    return package


@pytest.fixture(scope="module")
def template(tmp_path_factory, current_plugin):
    """Generate real pages and isolate the attribution range from an uncredited base."""
    root = tmp_path_factory.mktemp("template").resolve()
    git(root, "init", "-q", "--template=", "-b", "main")
    put_json(root / ".devtools/workflow-routing.json",
             dict(version=1, workflow="phase", delivery=dict.fromkeys(CLIENTS, "plugin")))
    put_json(root / ".devtools/components_index.settings.json",
             dict(package_dir="src", import_prefix="reader", docs_dir="guide/catalog",
                  script_path="scripts/components_index.py"))
    put_json(root / ".devtools/coders_tool.settings.json", {"exclude": ["notes/"]})
    for path in ("scripts/components_index.py", "scripts/coders_tool.py", "skills/commit-checks/scripts/install.py"):
        script = root / path
        script.parent.mkdir(parents=True, exist_ok=True)
        script.write_text('from pathlib import Path\nPath(__file__).with_suffix(".ran").touch()\n'
                          'raise SystemExit("fixture-private-consumer-executed")\n')
    # The archived doctor consults adjacent settings for a project copy. The
    # trusted plugin reads .devtools. Give both readers the same explicit scope.
    shutil.copyfile(root / ".devtools/components_index.settings.json",
                    root / "scripts/components_index.settings.json")
    src = root / "src/reader.py"
    src.parent.mkdir()
    src.write_text('"""Synthetic module."""\nraise RuntimeError("fixture-private-import")\n'
                   'def read():\n    return 1\n')
    docs = root / "guide/catalog"
    docs.mkdir(parents=True)
    (docs / "COMPONENTS.md").write_text(
        "# Components\n\n### reader.input\n- does: Read fixture-private input\n"
        "- verbs: read input\n- status: canonical\n- modules: src/reader.py\n")
    result = trusted(current_plugin, root, INDEX, "--root", root, "write")
    assert result.returncode == 0 and not result.stderr, result.stderr
    commit(root)
    git(root, "branch", BASE)
    (root / "notes").mkdir()
    (root / "notes/excluded.md").write_text("outside the counted scope\n")
    commit(root)
    (root / "counted.txt").write_text("counted\n")
    commit(root, "human")
    return root


@pytest.fixture
def world(tmp_path, current_plugin, template):
    box = tmp_path.resolve()
    home = box / "home"
    home.mkdir()
    root = shutil.copytree(template, box / (SECRET + " alpha"))
    return SimpleNamespace(box=box, home=home, root=root, inspector=current_plugin, env=isolated(home))


def alias_project(root, target="plans"):
    # Without a saved route the pinned inspector must validate the planning path.
    (root / ".devtools/workflow-routing.json").unlink()
    (root / target).mkdir(parents=True, exist_ok=True)
    (root / ".planning").symlink_to(target, target_is_directory=True)


def checkout(root, *clients):
    return {"root": str(root), "clients": list(clients or CLIENTS)}


def repository(root, key=SECRET + "-key", *clients):
    return {"key": key, "checkouts": [checkout(root, *clients)]}


def roster(w, *entries):
    path = w.box / (SECRET + "-roster.json")
    put_json(path, {"version": 1, "repositories": list(entries)})
    return path


def totals(repositories=1, checkouts=1, pairs=1, excluded=0):
    return dict(repositories=repositories, checkouts=checkouts, pairs=pairs, excluded=excluded)


def doctor(package, root, client):
    return trusted(package, root, FEATURE_COMMAND, "--doctor", "--features", "--root", root,
                   "--target", BASE, "--harness", client, "--json")


def test_phase_one_controls(world, inspector):
    """Prove the gap and refusal on the actual frozen CLI before judging audit output."""
    w = world
    other = shutil.copytree(w.root, w.box / "linked-plans")
    alias_project(other)
    before = feature_snapshot(w.box)
    for client in CLIENTS:
        gap = doctor(inspector, w.root, client)
        assert gap.returncode == 1 and not gap.stderr, gap.stderr
        value = json.loads(gap.stdout)
        assert value["delivery"] == "plugin" and value["delivery_version"] is None
        assert value["action"] == "select_workflow"
        assert {r["feature"]: r["setup"] for r in value["features"]} == SETUP
        refusal = doctor(inspector, other, client)
        assert refusal.returncode == 2 and not refusal.stdout
        assert refusal.stderr == "commit checks: invalid feature input or unsafe path\n"
    assert feature_snapshot(w.box) == before


def test_probe_controls(world):
    """The generated index stays fresh across a code-only edit that merits a reread."""
    root = world.root
    check = ("--root", root, "--check", "--strict")
    fresh = trusted(world.inspector, root, INDEX, *check)
    assert (fresh.returncode, fresh.stdout, fresh.stderr) == (0, "", "")
    assert git(root, "rev-list", "--count", BASE + "..HEAD") == "2"
    src = root / "src/reader.py"
    src.write_text(src.read_text().replace("return 1", "return 2"))
    commit(root, "human")
    lead = trusted(world.inspector, root, INDEX, "--root", root, "review")
    assert lead.returncode == 0 and "reader.input: 1 commit(s) to its modules since " in lead.stdout
    assert trusted(world.inspector, root, INDEX, *check).returncode == 0
    (root / "guide/catalog/graph.md").write_text("# fixture-private stale graph\n")
    stale = trusted(world.inspector, root, INDEX, *check)
    assert stale.returncode == 1 and stale.stdout.strip() == "stale or missing: guide/catalog/graph.md"


def audit(w, *args, target=BASE, public=False, invalid=False, guard=None, runner=None, inspector=None):
    """A missing runner and a usage error must never satisfy a refusal test."""
    runner = runner or w.inspector
    inspector = inspector or w.inspector
    script = runner / AUDIT.relative_to(ROOT)
    command = [runner / "bin/dvt-python", "-I", "-B"]
    if guard:
        command.extend(["-c", guard])
    command.extend([script, "--inspector", inspector, "--target", target, *args])
    if public:
        command.append("--public")
    before = feature_snapshot(w.box)
    start = datetime.now(timezone.utc).date()
    result = subprocess.run(command, cwd=w.box, env=w.env, capture_output=True, text=True, timeout=60)
    assert feature_snapshot(w.box) == before
    if not script.is_file():
        assert "audit.py" in result.stderr
        if guard:
            assert result.returncode == 1 and "FileNotFoundError" in result.stderr
        else:
            assert result.returncode == 2 and "can't open file" in result.stderr
        pytest.fail("audit.py CLI is absent", pytrace=False)
    assert result.returncode != 97, "forbidden access"
    assert "usage:" not in result.stderr.lower() and "unrecognized arguments" not in result.stderr
    if invalid:
        assert (result.returncode, result.stdout, result.stderr) == (2, "", "consumer audit: invalid input\n")
        return
    assert result.returncode == 0 and result.stderr == ""
    report = json.loads(result.stdout)
    assert type(report["version"]) is int and report["version"] == 1
    if public:
        for marker in (SECRET, str(w.box), git(w.root, "rev-parse", "HEAD")):
            assert marker not in result.stdout
    else:
        assert start <= date.fromisoformat(report["as_of"]) <= datetime.now(timezone.utc).date()
        identity = report["inspector"]
        version = json.loads((inspector / ".claude-plugin/plugin.json").read_bytes())["version"]
        assert (identity["provider"], identity["version"]) == ("dvtm", version)
        assert identity["install_sha256"] == sha256((inspector / FEATURE_COMMAND).read_bytes()).hexdigest()
    return report


def single(w, client="codex", **options):
    report = audit(w, "--root", w.root, "--harness", client, **options)
    assert report["totals"] == totals() and report["excluded"] == []
    row, = report["rows"]
    assert row["root"] == str(w.root) and row["harness"] == client
    return row


def check_setup(row, expected):
    assert row["doctor_exit"] == 1 and row["action"] == "select_workflow"
    assert row["delivery"] == "plugin" and row["delivery_version"] is None
    assert len(row["features"]) == len(FEATURE_ACTIONS) == 9
    assert {r["feature"]: r["setup"] for r in row["features"]} == expected
    assert all(r["verification"] == "unverified" for r in row["features"])


def test_current_audit_refuses_archived_readers(world, inspector):
    w = world
    assert (inspector / FEATURE_COMMAND).read_bytes() != (w.inspector / FEATURE_COMMAND).read_bytes()
    args = ("--root", w.root, "--harness", "codex")
    assert audit(w, *args)["rows"][0]["probes"] == PROBES
    audit(w, *args, inspector=inspector, invalid=True)


def test_t1_t2_roster_reconciles_gaps_and_refusals(world):
    check_roster(world)


def test_phase_two_roster_replay(world, inspector, tmp_path_factory):
    # Phase 2's runner has the exact readers approved in Phase 1.
    runner = archived_plugin(tmp_path_factory, "c49ca267", "0.2.19")
    check_roster(world, runner=runner, inspector=inspector)


def check_roster(w, **packages):
    other = shutil.copytree(w.root, w.box / (SECRET + " beta"))
    alias_project(other)
    commit(other, "human")
    omitted = {"key": SECRET + "-gamma", "excluded": SECRET + "-no-authority"}
    path = roster(w, repository(w.root, "alpha"), repository(other, "beta"), omitted)
    report = audit(w, "--roster", path, **packages)
    assert report["totals"] == totals(3, 2, 4, 1)
    assert report["excluded"] == [{"key": omitted["key"], "reason": omitted["excluded"]}]
    expected = {(key, client): root for key, root in (("alpha", w.root), ("beta", other)) for client in CLIENTS}
    assert len(report["rows"]) == len(expected)
    for row in report["rows"]:
        root = expected.pop((row["key"], row["harness"]))
        assert row["root"] == str(root)
        assert row["head"] == git(root, "rev-parse", "HEAD")
        assert row["target"] == git(root, "rev-parse", BASE)
        assert row["recovery"] == UNASSESSED
        if root == w.root:
            check_setup(row, SETUP)
            assert row["probes"] == PROBES and row["reread_leads"] == 0
        else:
            assert row["doctor_exit"] == 2 and row["features"] == []
            assert row["delivery"] == "unknown" and row["delivery_version"] is None
            assert row["action"] == "review_input"
            # The supplemental checks only need the independent public index.
            assert row["probes"]["index"] == row["probes"]["graph"] == "working"
            assert row["probes"]["capture"] == "untested"
    assert not expected
    public = audit(w, "--roster", path, public=True, **packages)
    assert public["totals"] == totals(3, 2, 4, 1) and len(public["rows"]) == 4
    assert public["rows"][:2] == [public_row(client) for client in CLIENTS]
    for client, row in zip(CLIENTS, public["rows"][2:], strict=True):
        assert set(row) == set(public_row(client))
        assert (row["repository"], row["checkout"], row["harness"]) == (2, 1, client)
        assert row["doctor_exit"] == 2 and row["setup"] == {} and row["action"] == "review_input"
        assert row["probes"]["index"] == row["probes"]["graph"] == "working"


def test_t1_linked_worktrees_count_separately_at_same_head(world):
    w = world
    linked = w.box / "linked"
    git(w.root, "worktree", "add", "-q", "--detach", str(linked), "HEAD")
    entry = repository(w.root)
    entry["checkouts"].append(checkout(linked, "claude"))
    report = audit(w, "--roster", roster(w, entry))
    assert report["totals"] == totals(1, 2, 3)
    assert sorted((row["root"], row["harness"]) for row in report["rows"]) == sorted([
        (str(w.root), "codex"), (str(w.root), "claude"), (str(linked), "claude")])
    assert {row["head"] for row in report["rows"]} == {git(w.root, "rev-parse", "HEAD")}
    assert all(row["key"] == entry["key"] for row in report["rows"])


@pytest.mark.parametrize("invalid", [
    "alias", "duplicate-root", "duplicate-key", "duplicate-client", "unknown-client", "empty-clients",
    "blank-reason", "mixed-exclusion", "mixed-cli", "raw-history", "malformed", "version", "traversal",
    "split-identity", "option", "unsafe-ref",
])
def test_t1_t4_refuse_invalid_requests(world, invalid):
    w = world
    entry = repository(w.root)
    entries = [entry]
    selected = entry["checkouts"][0]
    if invalid == "alias":
        alias = w.box / "alias"
        alias.symlink_to(w.root, target_is_directory=True)
        entries.append(repository(alias, "other"))
    elif invalid == "split-identity":
        linked = w.box / "linked"
        git(w.root, "worktree", "add", "-q", "--detach", str(linked), "HEAD")
        entries.append(repository(linked, "other"))
    elif invalid == "duplicate-root":
        entry["checkouts"].append(checkout(w.root))
    elif invalid == "duplicate-key":
        entries.append(dict(key=entry["key"], excluded="outside scope"))
    elif invalid in ("duplicate-client", "unknown-client", "empty-clients"):
        selected["clients"] = {"duplicate-client": ["codex", "codex"], "unknown-client": [SECRET],
                               "empty-clients": []}[invalid]
    elif invalid == "blank-reason":
        entries.append(dict(key="other", excluded="  "))
    elif invalid == "mixed-exclusion":
        entry["excluded"] = SECRET
    elif invalid == "raw-history":
        entry["recovery"] = {"transcript": SECRET}
    elif invalid == "traversal":
        selected["root"] = str(w.home / ".." / w.root.name)
    path = roster(w, *entries)
    if invalid == "malformed":
        path.write_text("{" + SECRET)
    elif invalid == "version":
        put_json(path, {"version": True, "repositories": entries})
    extra = ["--root", w.root, "--harness", "codex"] if invalid == "mixed-cli" else []
    target = {"option": "--upload-pack=" + SECRET, "unsafe-ref": "HEAD:../" + SECRET}.get(invalid, BASE)
    audit(w, "--roster", path, *extra, target=target, invalid=True)


@pytest.mark.parametrize("change,probe,leads", [
    ("stale-graph", dict(index="failed", graph="failed"), 0),
    ("missing-graph", dict(index="failed", graph="failed"), 0),
    ("stale-page", dict(index="failed"), 0),
    ("unassigned", dict(index="failed"), 0),
    ("reread", {}, 1),
    ("missing-credit", dict(attribution="failed"), 0),
    ("invalid-credit", dict(attribution="failed"), 0),
    ("empty-range", dict(attribution="untested"), 0),
    ("disabled-policy", dict(ownership="inapplicable"), 0),
    ("pull-request", {}, 0),
])
def test_t3_scoped_probes(world, change, probe, leads):
    w, root = world, world.root
    setup = SETUP.copy()
    if change.startswith("stale-"):
        page = "graph.md" if change == "stale-graph" else "modules/_root.md"
        (root / "guide/catalog" / page).write_text("# fixture-private stale\n")
    elif change == "missing-graph":
        (root / "guide/catalog/graph.md").unlink()
        setup["graph"] = "missing"
    elif change == "unassigned":
        (root / "src/orphan.py").write_text('"""Unassigned."""\n')
        assert trusted(w.inspector, root, INDEX, "--root", root, "write").returncode == 0
        assert trusted(w.inspector, root, INDEX, "--root", root, "--check").returncode == 0
        strict = trusted(w.inspector, root, INDEX, "--root", root, "--check", "--strict")
        assert strict.returncode == 1 and "src/orphan.py" in strict.stdout
    elif change == "reread":
        src = root / "src/reader.py"
        src.write_text(src.read_text().replace("return 1", "return 2"))
        commit(root, "human")
    elif change.endswith("-credit"):
        (root / "counted.txt").write_text("new counted edit\n")
        commit(root, "codex" if change == "invalid-credit" else None)
    elif change == "disabled-policy":
        put_json(root / ".devtools/ontology-policy.json", dict(format="devtools-ontology-policy/2",
                 repository=SECRET, owner=SECRET, reason=SECRET, mode="disabled"))
        commit(root, "human")
        setup["ownership"] = "declined"
    elif change == "pull-request":
        workflow = root / ".github/workflows/checks.yml"
        workflow.parent.mkdir(parents=True)
        workflow.write_text("name: fixture-private\non: pull_request\njobs:\n  gates:\n"
                            "    runs-on: ubuntu-latest\n    steps:\n"
                            "      - run: python3 skills/commit-checks/scripts/check.py --range audit-base..HEAD\n")
        commit(root, "human")
    row = single(w, target="HEAD" if change == "empty-range" else BASE)
    check_setup(row, setup)
    assert row["probes"] == PROBES | probe
    assert row["reread_leads"] == leads
    assert row["pr"] == dict(wiring="present" if change == "pull-request" else "absent", bypass_possible=True)


def test_attribution_controls(world, inspector):
    """Check counted paths and malformed trailers with the frozen reader in isolation."""
    code = """
import json, runpy, sys
from pathlib import Path
reader = runpy.run_path(sys.argv[1])
settings = json.loads(Path(".devtools/coders_tool.settings.json").read_text())
settings["history_tools"] = ["codex", "claude"]
rows, count = reader["check_rows"](Path.cwd(), sys.argv[2], None, settings)
print(json.dumps([count, [row["why"] for row in rows]]))
"""
    w = world
    script = inspector / "skills/coders/scripts/coders_tool.py"
    for credit, count, reasons in (("human", 1, []), ("codex", 2, ["missing or invalid model"]),
                                   (None, 3, ["no Coded-By trailer", "missing or invalid model"])):
        if credit != "human":
            (w.root / "counted.txt").write_text(f"edit {count}\n")
            commit(w.root, credit)
        proc = subprocess.run([sys.executable, "-I", "-B", "-c", code, script, BASE],
                              env=w.env, cwd=w.root, capture_output=True, text=True, timeout=20)
        assert proc.returncode == 0 and json.loads(proc.stdout) == [count, reasons]


# A hard exit stops broad exception handlers from hiding forbidden reads.
GUARD = r"""
import os, runpy, sys
denied = os.environ.pop("AUDIT_DENIED").split(os.pathsep)
def trap(event, args):
    if event in ("open", "os.scandir", "os.listdir") and isinstance(args[0], (str, bytes)):
        path = os.path.realpath(os.fsdecode(args[0]))
        if any(path == name or path.startswith(name + os.sep) for name in denied):
            os._exit(97)
    if event in ("socket.connect", "os.system"):
        os._exit(97)
    if event == "subprocess.Popen":
        exe, argv, cwd, env = args
        if os.path.basename(exe) == "git":
            env = os.environ if env is None else env
            if (env.get("GIT_CONFIG_GLOBAL") != os.devnull or env.get("GIT_CONFIG_NOSYSTEM") != "1"
                    or env.get("GIT_OPTIONAL_LOCKS") != "0" or env.get("GIT_NO_LAZY_FETCH") != "1"):
                os._exit(97)
sys.addaudithook(trap)
sys.argv.pop(0)
runpy.run_path(sys.argv[0], run_name="__main__")
"""


def poison(w):
    forbidden = [w.home / ".gitconfig", w.home / ".git-credentials", w.home / "journal.json",
                 w.root / ".devtools/coders.local.toml", w.root / ".claude/settings.json",
                 w.root / ".claude/settings.local.json", w.root / ".codex/config.toml",
                 w.root / ".codex/hooks.json", w.box / "outside/history.json"]
    for path in forbidden:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(SECRET + "-forbidden")
    w.env["AUDIT_DENIED"] = os.pathsep.join(map(str, forbidden))
    tools = w.box / "poison"
    tools.mkdir()
    for name in ("python", "python3", "gnd", "claude", "codex", "gh", "ssh", "git", "helper"):
        script = tools / name
        script.write_text('#!/bin/sh\n: > "$0.ran"\necho fixture-private-executed >&2\nexit 96\n')
        script.chmod(0o755)
    w.env["PATH"] = str(tools) + os.pathsep + os.defpath
    # Don't pre-supply the guarantees the runner is supposed to establish.
    for name in ("GIT_CONFIG_GLOBAL", "GIT_CONFIG_NOSYSTEM", "GIT_OPTIONAL_LOCKS", "GIT_NO_LAZY_FETCH"):
        del w.env[name]
    for name in ("core.fsmonitor", "diff.external", "credential.helper"):
        git(w.root, "config", "--local", name, str(tools / "helper"))
    put_json(w.root / ".devtools/rules_check.settings.json", {"gnd_command": str(tools / "gnd")})
    return forbidden


def test_trap_controls(world):
    w = world
    forbidden = poison(w)
    caller = w.box / "attempt.py"
    caller.write_text("import sys\nopen(sys.argv[1]).read()\n")
    for path in (forbidden[0], forbidden[-1]):
        call = subprocess.run([sys.executable, "-I", "-B", "-c", GUARD, caller, path],
                              cwd=w.box, env=w.env, capture_output=True, timeout=10)
        assert call.returncode == 97 and not call.stdout and not call.stderr
    before = feature_snapshot(w.box)
    call = subprocess.run(["gnd"], cwd=w.box, env=w.env, capture_output=True, timeout=10)
    assert call.returncode == 96 and b"fixture-private-executed" in call.stderr
    assert "poison/gnd.ran" in feature_snapshot(w.box).keys() - before.keys()


@pytest.mark.parametrize("location", ["normal", "outside", "private", "docs-traversal"])
def test_t4_no_ambient_execution_or_private_reads(world, location):
    w = world
    poison(w)
    if location == "docs-traversal":
        for folder in (".devtools", "scripts"):
            path = w.root / folder / "components_index.settings.json"
            put_json(path, dict(json.loads(path.read_bytes()), docs_dir="../outside"))
        w.env["AUDIT_DENIED"] += os.pathsep + str(w.box / "outside")
    elif location != "normal":
        path = w.box / "outside" if location == "outside" else w.root / ".claude/private"
        alias_project(w.root, path)
        put_json(path / "STATE.md", {"forbidden": SECRET})
        w.env["AUDIT_DENIED"] += os.pathsep + str(path)
    row = single(w, guard=GUARD)
    assert "forbidden" not in json.dumps(row) and "fixture-private-executed" not in json.dumps(row)
    assert row["recovery"] == UNASSESSED
    if location == "normal":
        check_setup(row, SETUP)
        assert row["probes"] == PROBES
    else:
        assert row["doctor_exit"] == 2 and row["features"] == []
        assert "working" not in row["probes"].values()


def boundary(name):
    if not AUDIT.is_file():
        pytest.fail(f"audit.py {name} boundary is absent", pytrace=False)
    function = runpy.run_path(str(AUDIT))[name]
    assert callable(function)
    return function


START, MIDDLE, END = ("2025-03-01T00:00:00Z", "2025-03-02T00:00:00Z", "2025-03-03T00:00:00Z")
SOURCE = SECRET + "-input"


def replay(case):
    # Two adjacent half-open intervals. Receipts arrive independently in reverse order.
    inputs = [dict(source=SOURCE, interval=[START, MIDDLE], sha256=sha256(b"first").hexdigest()),
              dict(source=SOURCE, interval=[MIDDLE, END], sha256=sha256(b"second").hexdigest())]
    manifest = dict(consent=True, window=[START, END], inputs=inputs)
    counters = dict(fresh_input=9, cache_read=5, cache_write=0, output=4, reasoning_output=1)
    last = dict(source=SOURCE, interval=[MIDDLE, END], sha256=sha256(b"second").hexdigest(),
                complete=True, counters=counters.copy())
    first = dict(source=SOURCE, interval=[START, MIDDLE], sha256=sha256(b"first").hexdigest(),
                 complete=True, counters=dict.fromkeys(counters, 0))
    receipts = [last, first]
    if case == "no-consent":
        manifest["consent"] = False
    elif case == "no-declaration":
        del manifest["consent"]
    elif case in ("empty", "unconfirmed"):
        inputs.clear()
        receipts.clear()
        manifest["confirmed_empty"] = case == "empty"
    elif case == "missing":
        receipts.remove(last)
    elif case == "duplicate":
        receipts.append(first.copy())
    elif case == "unmatched":
        receipts.append(dict(first, source="another"))
    elif case == "wrong-source":
        last["source"] = "another"
    elif case == "stale":
        last["sha256"] = sha256(b"older").hexdigest()
    elif case == "interval":
        last["interval"][0] = START
    elif case in ("gap", "overlap"):
        beginning = "2025-03-02T01:00:00Z" if case == "gap" else "2025-03-01T23:00:00Z"
        inputs[1]["interval"][0] = last["interval"][0] = beginning
    elif case == "short-window":
        inputs.pop()
        receipts.remove(last)
    elif case == "incomplete":
        first["complete"] = False
    elif case == "missing-counter":
        del last["counters"]["cache_write"]
    elif case in ("unknown", "negative", "boolean"):
        last["counters"]["reasoning_output"] = {"unknown": None, "negative": -1, "boolean": True}[case]
    else:
        assert case == "exact"
    return dict(manifest=manifest, receipts=receipts)


@pytest.mark.parametrize("case,expected", [
    ("exact", "replayed"), ("no-consent", "unassessed"), ("no-declaration", "unassessed"),
    ("empty", "unavailable"),
    *((case, "partial") for case in ("unconfirmed", "missing", "duplicate", "unmatched", "wrong-source",
                                     "stale", "interval", "gap", "overlap", "short-window", "incomplete",
                                     "missing-counter", "unknown", "negative", "boolean")),
])
def test_t5_recovery_requires_independent_complete_evidence(case, expected):
    evidence = replay(case)
    before = copy.deepcopy(evidence)
    assert boundary("recovery")(evidence["manifest"], evidence["receipts"]) == expected
    assert evidence == before


@pytest.mark.parametrize("case,status", [
    ("exact", "replayed"), ("missing", "partial"), ("empty", "unavailable"), ("no-consent", "unassessed"),
])
def test_t5_cli_recovery_never_certifies_history(world, case, status):
    w = world
    entry = repository(w.root, SECRET, "codex")
    entry["recovery"] = replay(case)
    row, = audit(w, "--roster", roster(w, entry))["rows"]
    window = None if case == "no-consent" else [START, END]
    gaps = [[MIDDLE, END]] if case == "missing" else []
    assert row["recovery"] == dict(status=status, window=window, gaps=gaps, history="unknown")
    assert row["probes"]["capture"] == "untested"


def public_row(client, *, repository=1, checkout=1, recovery="unassessed"):
    return dict(repository=repository, checkout=checkout, harness=client, delivery="plugin", doctor_exit=1,
                setup=SETUP, probes=PROBES, reread_leads=0, pr=dict(wiring="absent", bypass_possible=True),
                action="select_workflow", recovery=recovery)


@pytest.mark.parametrize("client", CLIENTS)
def test_t2_t7_single_and_roster_public_projection(world, client):
    w = world
    path = roster(w, repository(w.root, SECRET, client))
    direct = audit(w, "--root", w.root, "--harness", client, public=True)
    batch = audit(w, "--roster", path, public=True)
    assert direct == batch == dict(version=1, totals=totals(), rows=[public_row(client)])


def test_t7_public_reconciliation_and_redaction(world):
    w = world
    second = shutil.copytree(w.root, w.box / (SECRET + " second"))
    (second / "guide/catalog/graph.md").write_text(SECRET + "-stale")
    first = repository(w.root, SECRET + "-one")
    first["recovery"] = replay("exact")
    path = roster(w, first, repository(second, SECRET + "-two"), dict(key=SECRET, excluded=SECRET + "-reason"))
    private = audit(w, "--roster", path)
    exported = audit(w, "--roster", path, public=True)
    assert private["totals"] == exported["totals"] == totals(3, 2, 4, 1)
    assert len(private["rows"]) == 4 and len(private["excluded"]) == 1
    rows = [public_row(client, recovery="replayed") for client in CLIENTS]
    stale = dict(PROBES, graph="failed", index="failed")
    rows.extend(dict(public_row(client, repository=2), probes=stale) for client in CLIENTS)
    assert exported == dict(version=1, totals=totals(3, 2, 4, 1), rows=rows)
    assert boundary("public_report")(private) == exported


def test_t7_public_boundary_refuses_uncontrolled_values(world):
    w = world
    report = audit(w, "--roster", roster(w, repository(w.root, SECRET, "codex")))
    project = boundary("public_report")
    assert project(report) == dict(version=1, totals=totals(), rows=[public_row("codex")])
    for path, value in [
        (("action",), SECRET), (("delivery",), SECRET), (("harness",), SECRET),
        (("features", 0, "setup"), SECRET), (("probes", "graph"), SECRET),
        (("probes", SECRET), "working"), (("pr", "wiring"), SECRET), (("pr", "bypass_possible"), SECRET),
        (("recovery", "status"), SECRET), (("reread_leads",), -1), (("reread_leads",), True),
        (("doctor_exit",), SECRET),
    ]:
        forged = copy.deepcopy(report)
        owner = forged["rows"][0]
        for part in path[:-1]:
            owner = owner[part]
        owner[path[-1]] = value
        with pytest.raises(ValueError):
            project(forged)
