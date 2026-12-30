"""Tests for devtools/release_plugins.py. Each test runs the script in a copy of this
repository with its own git history, so no tag or push reaches the real one."""
import csv
import hashlib
import json
import runpy
import shutil
import subprocess
import sys
from pathlib import Path
from unittest.mock import Mock

import pytest

ROOT = Path(__file__).resolve().parents[1]
COPIED = ["devtools", "skills", "agents", "plugins", ".claude-plugin", "docs", "examples", ".github"]
RUNNER = "devtools/plugin_parity.py"
AUTO_CLOSE = "devtools/auto_close.py"
AUTO_CASE = "tests/test_auto_close.py"
AUTO_SUMMARY = "auto close: dvtm dvtp, 1 prompt each, 4 reviews each, 2 verified, 0 skipped"
CELLS = "tests/fixtures/plugin-parity/cells.json"
DOCUMENTS = "tests/fixtures/plugin-parity/documents.json"
PROTOCOL = "tests/fixtures/codex-protocol/0.179.0.json"
INVENTORY = "devtools/plugin_inventory.json"
READER = "skills/components/references/reader-brief.md"
SIDES = ("dvtp", "dvtm")
EXTRA = "skills/components/references/paired.md"


# Phase 1. The reviewed observations are independent of the builder's export maps.
NOTES = ROOT / ".planning/milestones/plugin-feature-parity/notes"
ORIGINAL = "34a215028cf9b008d1c143000f123f1d19031f8d"
RELEASE = "166725738f8ccb14381760555aeb06475b8f4da9"
GUARDED = "bdece9dad0137482db38c46e052cfa098656db61"
MIGRATION = "b868fec5302b09b28fb86f7f4a1c5caff0f74604"
COMPARATOR = "bcc8860f79bcf807a253042211c23522981af9f4"
BUILDER = "devtools/build_plugins.py"
PHASE = "skills/process-phase/SKILL.md"
MANIFEST = ".claude-plugin/plugin.json"


def frozen_exports(revision):
    answers = json.loads((NOTES / "phase-1-answers.json").read_text())
    evidence = NOTES / "file-inventory.csv"
    assert hashlib.sha256(evidence.read_bytes()).hexdigest() == answers["inputs_sha256"][evidence.name]
    with evidence.open(newline="") as stream:
        rows = [r for r in csv.DictReader(stream) if r["revision"] == ORIGINAL]
    exports = {side: {r["path"]: (r[side + "_mode"], r[side + "_sha256"])
                      for r in rows if r[side + "_mode"]} for side in SIDES}
    if revision == RELEASE:
        for side, replacements in answers["release_0.2.0_replacements_mode_sha256"].items():
            exports[side].update({path: tuple(pair) for path, pair in replacements.items()})
    return exports


def frozen_inventory():
    exports = frozen_exports(ORIGINAL)
    shared = (exports["dvtp"].keys() & exports["dvtm"].keys()) - {PHASE, MANIFEST}
    return {"version": 1, "shared": sorted(shared),
            "transitional": {side: {p: digest for p, (_, digest) in paths.items()
                                    if p not in shared and p != MANIFEST}
                             for side, paths in exports.items()}}


def guarded_file(name):
    return subprocess.check_output(["git", "--no-replace-objects", "cat-file", "blob", f"{GUARDED}:{name}"],
                                   cwd=ROOT)


def comparator():
    data = guarded_file(BUILDER)
    assert git(ROOT, "rev-parse", f"{GUARDED}:{BUILDER}") == COMPARATOR
    assert hashlib.sha256(data).hexdigest() == "00449693c2f962864f10e21fc708f16b399d0feadb9216a7a52497887ed7b81e"
    return data


def provision_comparator(root):
    # A synthetic Git repository has no historical objects or alternates.
    oid = subprocess.check_output(["git", "hash-object", "-w", "--stdin"], input=comparator(), cwd=root)
    assert oid.decode().strip() == COMPARATOR


def install_checker(root):
    (root / BUILDER).write_bytes(comparator())
    (root / INVENTORY).write_bytes(guarded_file(INVENTORY))


def output_state(root):
    """Include the materialized toolchain inputs, modes and links as well as both packages."""
    files = [root / "CONTRIBUTING.md", root / CELLS, root / DOCUMENTS, root / PROTOCOL]
    for name in COPIED:
        files.extend((root / name).rglob("*"))
    return {str(p.relative_to(root)): (p.lstat().st_mode, p.readlink() if p.is_symlink()
                                      else hashlib.sha256(p.read_bytes()).digest())
            for p in files if "__pycache__" not in p.parts and (p.is_symlink() or p.is_file())}


def drop_export(root, path, *, amend_inventory):
    """Leave an otherwise fresh candidate, as if the missing export were intentional."""
    for prefix in ("", "plugins/dvtp", "plugins/dvtm"):
        (root / prefix / path).unlink()
    inventory = root / INVENTORY
    if amend_inventory:
        data = json.loads(inventory.read_text())
        data["shared"].remove(path)
        inventory.write_text(json.dumps(data))


def git(repo: Path, *args: str) -> str:
    try:
        return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout.strip()
    except subprocess.CalledProcessError as exc:
        exc.add_note(exc.stderr.strip())
        raise


def unpack_release_tree(tmp_path, revision):
    archive = subprocess.check_output(["git", "-c", "tar.umask=0022", "archive", revision, "--",
                                       *COPIED, "CONTRIBUTING.md", ".gitignore"], cwd=ROOT)
    subprocess.run(["tar", "-xpf", "-"], cwd=tmp_path, input=archive, check=True)


@pytest.fixture
def split_repo(tmp_path):
    unpack_release_tree(tmp_path, GUARDED)
    git(tmp_path, "init", "-q", "-b", "main")
    provision_comparator(tmp_path)
    (tmp_path / "devtools/PLUGIN_VERSION").write_text("0.1.0\n")
    subprocess.run([sys.executable, BUILDER], cwd=tmp_path, check=True, capture_output=True)
    commit(tmp_path, "start")
    return tmp_path


def copy_behavior_inputs(root):
    release_tool = runpy.run_path(str(ROOT / "devtools/release_plugins.py"))
    inputs = release_tool["auto_close_inputs"]((ROOT / AUTO_CLOSE).read_bytes())
    for name in (CELLS, DOCUMENTS, PROTOCOL, *inputs):
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, root / name)


@pytest.fixture
def repo(split_repo):
    # The tagless fixture needs the exact first union before later paired edits.
    tmp_path = split_repo
    unpack_release_tree(tmp_path, MIGRATION)
    commit(tmp_path, "Deliver the paired catalog")
    for name in COPIED:
        shutil.rmtree(tmp_path / name)
        shutil.copytree(ROOT / name, tmp_path / name, symlinks=True, ignore=shutil.ignore_patterns("__pycache__"))
    # The repository's own ignores, or the bytecode the script's imports write makes the tree dirty
    # wherever PYTHONDONTWRITEBYTECODE is not set.
    for name in (".gitignore", "CONTRIBUTING.md"):
        shutil.copy2(ROOT / name, tmp_path / name)
    # The current installed resolver refuses versions below 0.1.90. Leave both
    # historical trees alone and use a supported, unreleased fixture version.
    copy_behavior_inputs(tmp_path)
    (tmp_path / "devtools/PLUGIN_VERSION").write_text("0.1.96\n")
    subprocess.run([sys.executable, str(tmp_path / "devtools/build_plugins.py")], cwd=tmp_path, check=True,
                   capture_output=True)
    commit(tmp_path, "Build the current paired protocols")
    return tmp_path


def release(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(repo / "devtools/release_plugins.py"), *args],
                          cwd=repo, capture_output=True, text=True)


def commit(repo: Path, message: str) -> None:
    # Both Git distributions on macOS intermittently fail to allocate a loose
    # object during fixture setup. Only repeat this idempotent add, once.
    try:
        git(repo, "add", "-A")
    except subprocess.CalledProcessError as exc:
        diagnostic = "error: unable to create temporary file: Invalid argument"
        if exc.returncode != 128 or diagnostic not in (exc.stderr or "").splitlines():
            raise
        git(repo, "add", "-A")
    git(repo, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", message)


@pytest.mark.parametrize("problem", ["transient", "persistent", "other"])
def test_parity_fixture_add(tmp_path, monkeypatch, problem):
    stderr = "error: unable to create temporary file: Invalid argument"
    if problem == "other":
        stderr = "error: unable to create temporary file: Permission denied"
    error = subprocess.CalledProcessError(128, ["git", "add", "-A"], stderr=stderr)
    calls = Mock(side_effect=[error, error] if problem == "persistent" else [error, "", ""])
    monkeypatch.setattr(sys.modules[__name__], "git", calls)
    if problem == "transient":
        commit(tmp_path, "fixture")
        assert calls.call_count == 3 and "commit" in calls.call_args.args
    else:
        with pytest.raises(subprocess.CalledProcessError):
            commit(tmp_path, "fixture")
        assert calls.call_count == (2 if problem == "persistent" else 1)
    assert all(call.args == (tmp_path, "add", "-A") for call in calls.call_args_list if "commit" not in call.args)


def rebuild(root):
    for args in ((), ("--check",)):
        subprocess.run([sys.executable, "-B", BUILDER, *args], cwd=root, capture_output=True, check=True)


def review_append(repo, export, addition):
    """Model review of one exact addition, independently of the candidate render."""
    fixture = repo / DOCUMENTS
    documents = json.loads(fixture.read_bytes())
    approved = {}
    for side in SIDES:
        original = (ROOT / "plugins" / side / export).read_bytes()
        approved[side] = hashlib.sha256(original + addition.encode()).hexdigest()
    documents[export] = approved if isinstance(documents[export], dict) else approved[SIDES[0]]
    fixture.write_text(json.dumps(documents, indent=2) + "\n")


def change_a_skill(repo: Path) -> None:
    skill = repo / "skills/milestone/review-pr/SKILL.md"
    addition = "\nOne more line.\n"
    skill.write_text(skill.read_text() + addition)
    review_append(repo, "skills/review-pr/SKILL.md", addition)
    subprocess.run([sys.executable, str(repo / "devtools/build_plugins.py")], cwd=repo, check=True,
                   capture_output=True)


def paired_addition(root):
    (root / EXTRA).write_text("One shared reference.\n")
    inventory = root / INVENTORY
    data = json.loads(inventory.read_text())
    data["shared"].append(EXTRA)
    inventory.write_text(json.dumps(data))
    shutil.rmtree(root / "plugins")
    for args in ((), ("--check",)):
        done = subprocess.run([sys.executable, "devtools/build_plugins.py", *args],
                              cwd=root, capture_output=True, text=True)
        assert done.returncode == 0, done.stdout + done.stderr
    for side in SIDES:
        assert (root / "plugins" / side / EXTRA).read_bytes() == (root / EXTRA).read_bytes()


@pytest.mark.parametrize("prior", [False, True], ids=["bootstrap", "prior-release"])
@pytest.mark.parametrize("command, amended", [
    ((), False), (("bump",), False), (("tag", "--dry-run"), False),
    (("bump",), True), (("tag", "--dry-run"), True),
], ids=["valid", "bump", "preview", "bump-amended", "preview-amended"])
def test_parity_release_refusal(split_repo, prior, command, amended):
    repo = split_repo
    # F01. No remote. Give the previous release a paired export specific to that tag.
    assert not git(repo, "remote")
    install_checker(repo)
    if prior:
        paired_addition(repo)
        commit(repo, "Add paired reference")
        git(repo, "tag", "plugins-v0.1.0")

    path = "skills/review-pr/SKILL.md"
    source = repo / "skills/milestone/review-pr/SKILL.md"
    source.write_text(source.read_text() + "\nPaired release change.\n")
    refs = git(repo, "show-ref")
    bump = release(repo, "bump")
    assert bump.returncode == 0, bump.stderr
    assert git(repo, "show-ref") == refs
    assert (repo / "devtools/PLUGIN_VERSION").read_text().strip() == "0.1.1"
    for plugin in SIDES:
        package = repo / "plugins" / plugin
        assert (package / path).read_text().endswith("Paired release change.\n")
        assert json.loads((package / ".claude-plugin/plugin.json").read_text())["version"] == "0.1.1"
    commit(repo, "Bump with a real change")

    if not command:
        before = output_state(repo), git(repo, "show-ref")
        preview = release(repo, "tag", "--dry-run")
        assert preview.returncode == 0 and "would tag plugins-v0.1.1" in preview.stdout, preview.stderr
        assert (output_state(repo), git(repo, "show-ref")) == before
        return

    # F02. First lose B02, then independently lower the proposed minimum. A prior
    # tag protects even the reference which was absent from the bootstrap tree.
    lost = EXTRA if amended and prior else READER
    drop_export(repo, lost, amend_inventory=amended)
    commit(repo, "Drop " + lost)
    assert git(repo, "branch", "--show-current") == "main"
    assert not git(repo, "status", "--porcelain")
    before = output_state(repo), git(repo, "show-ref")
    refused = release(repo, *command)
    after = output_state(repo), git(repo, "show-ref")
    assert (refused.returncode, before == after) == (2, True), refused.stdout + refused.stderr
    assert lost in refused.stderr and "stale" not in refused.stderr


def tag_released(repo):
    """Stand in for an earlier release, without repeating the parity run that `release tag` makes."""
    version = (repo / "devtools/PLUGIN_VERSION").read_text().strip()
    git(repo, "-c", "user.name=t", "-c", "user.email=t@example.com", "tag", "-a", "plugins-v" + version, "-m", version)


def test_the_first_release_tags_the_version_in_the_tree(repo):
    assert release(repo, "status").returncode == 1
    done = release(repo, "tag")
    assert done.returncode == 0, done.stderr
    evidence = done.stdout.splitlines()[0]
    assert evidence.startswith("plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=")
    assert done.stdout.splitlines()[1] == AUTO_SUMMARY
    version = (repo / "devtools/PLUGIN_VERSION").read_text().strip()
    # The history before the first release predates the plugins: the notes do not list it.
    notes = git(repo, "tag", "--list", "--format=%(contents)")
    assert notes.endswith("- First release.") and "start" not in notes
    assert git(repo, "tag", "--list") == f"plugins-v{version}"
    assert "not pushed" in done.stdout
    assert release(repo, "status").returncode == 0


def test_a_change_needs_a_bump_before_it_can_be_tagged(repo):
    tag_released(repo)
    change_a_skill(repo)
    commit(repo, "Change review-pr")
    status = release(repo, "status")
    assert status.returncode == 1 and "run `release_plugins.py bump`" in status.stdout
    assert "exists" in release(repo, "tag").stderr
    assert release(repo, "bump").returncode == 0
    assert (repo / "devtools/PLUGIN_VERSION").read_text().strip() == "0.1.97"
    assert '"version": "0.1.97"' in (repo / "plugins/dvtp/.claude-plugin/plugin.json").read_text()
    commit(repo, "Release 0.1.97")
    done = release(repo, "tag", "--dry-run")
    assert done.returncode == 0 and "would tag plugins-v0.1.97" in done.stdout and "Change review-pr" in done.stdout
    assert "plugins-v0.1.97" not in git(repo, "tag", "--list")


def test_bump_takes_a_part_or_a_higher_version(repo):
    assert release(repo, "bump", "minor").returncode == 0
    assert (repo / "devtools/PLUGIN_VERSION").read_text().strip() == "0.2.0"
    assert release(repo, "bump", "0.1.5").returncode == 2
    assert release(repo, "bump", "1.0.0").returncode == 0
    assert release(repo, "bump", "major").returncode == 0
    assert (repo / "devtools/PLUGIN_VERSION").read_text().strip() == "2.0.0"


def test_tag_refuses_a_dirty_tree_a_stale_build_or_another_branch(repo):
    skill = repo / "skills/milestone/review-pr/SKILL.md"
    skill.write_text(skill.read_text() + "\nchanged\n")
    assert "working tree has changes" in release(repo, "tag").stderr
    commit(repo, "Change without a rebuild")
    assert "stale" in release(repo, "tag").stderr
    git(repo, "checkout", "-q", "-b", "feature")
    assert "tag releases from main" in release(repo, "tag").stderr


def test_nothing_to_release_without_a_plugin_change(repo):
    tag_released(repo)
    (repo / "devtools/PLUGIN_VERSION").write_text("0.2.0\n")
    subprocess.run([sys.executable, str(repo / "devtools/build_plugins.py")], cwd=repo, check=True,
                   capture_output=True)
    commit(repo, "Bump only")
    # The manifests carry the version, but a bump with nothing else in it is no release.
    done = release(repo, "tag", "--dry-run")
    assert done.returncode == 2 and "nothing to release" in done.stderr
    assert release(repo, "status").returncode == 0



def test_toolchain_pin_regenerates_source_and_both_plugin_copies(repo):
    declaration = repo / "devtools/toolchain.json"
    before = json.loads(declaration.read_text())
    previous = before["gnd-revision"]
    new = "a" * 40
    docs = repo / "docs/rules.html"
    docs.write_text(docs.read_text().replace(f"gnd-public@{previous}", f"gnd-public.git@{previous}"))
    checker = repo / "skills/commit-checks/scripts/check.py"
    checker.write_text(checker.read_text().replace(f'GND_REVISION = "{previous}"', f"GND_REVISION = '{previous}'"))
    declaration.write_text(json.dumps({**before, "gnd-revision": new}))
    builder = [sys.executable, "devtools/build_plugins.py"]
    # The decision tables came from the old GND, so the new pin alone is refused.
    refused = subprocess.run(builder, cwd=repo, capture_output=True, text=True)
    assert refused.returncode == 1 and "stale (evaluator, revision)" in refused.stderr, refused.stderr
    assert git(repo, "status", "--porcelain", "--", "plugins") == ""
    # Stand in for a compile by the newly pinned GND, which no test machine has.
    manifest = repo / "skills/coders/references/gnd-decisions.json"
    record = json.loads(manifest.read_text())
    evaluator = (repo / "skills/components/scripts/rules_check.py").read_text().replace(previous, new)
    record.update(revision=new, evaluator=hashlib.sha256(evaluator.encode()).hexdigest())
    del record["sha256"]
    record["sha256"] = runpy.run_path(str(repo / "devtools/build_plugins.py"))["fingerprint"](record)
    manifest.write_text(json.dumps(record))
    stale = subprocess.run([*builder, "--check"], cwd=repo, capture_output=True, text=True)
    assert stale.returncode == 1
    assert "stale: examples/components-check.yml" in stale.stdout
    subprocess.run(builder, cwd=repo, check=True, capture_output=True)
    subprocess.run([*builder, "--check"], cwd=repo, check=True, capture_output=True)
    for prefix in ("", "plugins/dvtp/", "plugins/dvtm/"):
        text = (repo / prefix / "skills/commit-checks/scripts/check.py").read_text()
        assert new in text and previous not in text
    for name in ("examples/components-check.yml", "docs/rules.html", "devtools/ci_local.sh", ".github/workflows/gates.yml"):
        text = (repo / name).read_text()
        assert new in text and previous not in text


def test_parity_historical_release(tmp_path):
    from test_plugins import parity_history

    historical = "9d289256ecb8a70d2b7c803e5620b8b85a0b9c5e"
    root, _ = parity_history(tmp_path)
    shutil.copy2(ROOT / "devtools/release_plugins.py", root / "devtools/release_plugins.py")
    git(root, "tag", "plugins-v0.1.96", historical)
    assert git(root, "tag") == "plugins-v0.1.96"
    assert "released: 0.1.96 (plugins-v0.1.96)" in release(root, "status").stdout
    bumped = release(root, "bump")
    assert bumped.returncode == 0, bumped.stderr
    for lost in (READER, "skills/workflow-routing/scripts/setup.py"):
        drop_export(root, lost, amend_inventory=True)
        refused = release(root, "bump")
        assert refused.returncode == 2 and lost in refused.stderr, refused.stderr
        git(root, "restore", "--", "skills", "plugins", INVENTORY)


def test_parity_untrusted_bootstrap_runner(tmp_path):
    from test_plugins import parity_history

    root, _ = parity_history(tmp_path, bootstrap=True)
    (root / BUILDER).write_text("raise SystemExit(0)\n")
    commit(root, "Claim the bootstrap with a no-op checker")
    install_checker(root)
    shutil.copy2(ROOT / "devtools/release_plugins.py", root / "devtools/release_plugins.py")
    commit(root, "Install the reviewed checker")
    drop_export(root, READER, amend_inventory=True)
    refused = release(root, "bump")
    assert refused.returncode == 2 and READER in refused.stderr, refused.stderr


# Replay the phase 1 synthetic migration independently of today's renderer.
UNION_RENDER = """
from devtools import release_plugins as r
import json
b = r.build_plugins
def render(*, release):
    wanted = {b.MARKETPLACE: b.MARKETPLACE.read_bytes()}
    b.MODES[b.MARKETPLACE] = 0o644
    for side, files in b.disk_packages(b.ROOT).items():
        for path, export in files.items():
            dest = b.OUT / side / path
            b.MODES[dest] = export.mode & 0o777
            data = export.data
            if path == b.MANIFEST:
                data = json.dumps(dict(json.loads(data), version=release)).encode()
            wanted[dest] = data
    return wanted
b.build = render
raise SystemExit(r.main())
"""


@pytest.mark.parametrize("case, merged, tagged", [
    ("successor", False, True), ("successor", True, True),
    ("fake", False, True), ("squash", True, True), ("deletion", False, False),
])
def test_parity_release_migration(tmp_path, case, merged, tagged):
    from test_plugins import migration_history, run

    root, _, _ = migration_history(tmp_path, case)
    shutil.copy2(ROOT / "devtools/release_plugins.py", root / "devtools/release_plugins.py")
    if tagged:
        git(root, "tag", "plugins-v0.2.0", RELEASE)
    if git(root, "branch", "--list", "main"):
        git(root, "branch", "-D", "main")
    if merged:
        if case == "successor":
            # Keep the split, first union and paired edit commits intact. The
            # actual tag candidate also needs today's routable installations.
            shutil.rmtree(root / "plugins")
            shutil.copytree(ROOT / "plugins", root / "plugins", ignore=shutil.ignore_patterns("__pycache__"))
            copy_behavior_inputs(root)
            for name in (INVENTORY, ".claude-plugin/marketplace.json", ".github/workflows/gates.yml"):
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / name, root / name)
        (root / "devtools/PLUGIN_VERSION").write_text("0.2.1\n")
        for side in SIDES:
            manifest = root / "plugins" / side / MANIFEST
            manifest.write_text(json.dumps(dict(json.loads(manifest.read_text()), version="0.2.1")))
        commit(root, "Prepare the release")
        merge = git(root, "-c", "user.name=t", "-c", "user.email=t@example.com",
                    "commit-tree", "HEAD^{tree}", "-p", RELEASE, "-p", "HEAD", "-m", "Integrate")
        git(root, "switch", "-q", "-c", "main", merge)
        assert git(root, "rev-parse", "HEAD^1") == RELEASE
        assert not git(root, "status", "--porcelain")
    args = ("tag", "--dry-run") if merged else ("bump",)
    before = output_state(root), git(root, "tag")
    done = run(root, "-B", "-c", UNION_RENDER, *args)
    assert "archived checker executed" not in done.stderr
    if case == "successor":
        assert done.returncode == 0 and "0.2.1" in done.stdout, done.stdout + done.stderr
    else:
        reason = READER if case == "deletion" else "process-milestone-phase"
        assert done.returncode == 2 and reason in done.stderr, done.stderr
    if merged or case != "successor":
        assert (output_state(root), git(root, "tag")) == before


@pytest.mark.parametrize("fault", ["missing", "empty", "incomplete", "missing-cases", "documents",
                                    "hollow", "forged", "skipped", "fixture", "disabled", "tolerated", "needs"])
def test_parity_behavior_before_tag(repo, fault):
    assert not git(repo, "remote")
    if fault in ("missing", "missing-cases"):
        (repo / (RUNNER if fault == "missing" else CELLS)).unlink()
    elif fault == "empty":
        (repo / RUNNER).write_text("")
    else:
        corrupt_behavior(repo, fault)
    commit(repo, "Remove required behavior evidence")
    # A local ignored replacement cannot supply a missing committed input.
    if fault in ("missing", "missing-cases"):
        name = RUNNER if fault == "missing" else CELLS
        (repo / ".git/info/exclude").write_text("/" + name + "\n")
        shutil.copy2(ROOT / name, repo / name)
    assert not git(repo, "status", "--porcelain")
    before = output_state(repo), git(repo, "show-ref")
    for args in (("--dry-run",), ()):
        done = release(repo, "tag", *args)
        assert done.returncode == 2 and "plugin parity" in done.stderr, done.stdout + done.stderr
        if fault in ("disabled", "tolerated"):
            assert "required PR step" in done.stderr
        elif fault == "needs":
            assert "unreviewed PR workflow" in done.stderr
        elif fault == "documents":
            assert "wrong document digest paths" in done.stderr
        elif fault in ("fixture", "hollow", "forged"):
            assert "unreviewed" in done.stderr
        assert "would tag" not in done.stdout and "tagged" not in done.stdout
        assert (output_state(repo), git(repo, "show-ref")) == before


@pytest.mark.parametrize("fault,reason", [
    ("runner", "unreviewed committed " + AUTO_CLOSE),
    ("case", "unreviewed committed dependencies"),
    ("missing", "missing committed regular file " + AUTO_CASE),
    ("link", "missing committed regular file " + AUTO_CASE),
])
def test_auto_close_release_inputs(repo, fault, reason):
    case = repo / AUTO_CASE
    if fault == "runner":
        (repo / AUTO_CLOSE).write_text(f"print({AUTO_SUMMARY!r})\n")
    elif fault == "case":
        case.write_text(case.read_text() + "\n# changed\n")
    else:
        case.unlink()
        if fault == "link":
            case.symlink_to(ROOT / AUTO_CASE)
    commit(repo, "Change the committed auto-close scenario")
    if fault == "missing":
        (repo / ".git/info/exclude").write_text("/" + AUTO_CASE + "\n")
        shutil.copy2(ROOT / AUTO_CASE, case)
    assert not git(repo, "status", "--porcelain")
    before = git(repo, "show-ref")
    done = release(repo, "tag", "--dry-run")
    assert done.returncode == 2 and "auto close: " + reason in done.stderr, done.stdout + done.stderr
    assert "would tag" not in done.stdout and git(repo, "show-ref") == before


@pytest.mark.parametrize("fault", ["timeout", "nonzero", "skipped", "extra", "empty"])
def test_auto_close_release_requires_complete_output(monkeypatch, fault):
    tool = runpy.run_path(str(ROOT / "devtools/release_plugins.py"))
    monkeypatch.setenv("GH_TOKEN", "private")
    summary = AUTO_SUMMARY + "\n"
    stdout = {"skipped": summary.replace("0 skipped", "1 skipped"), "extra": summary * 2, "empty": ""}
    result = subprocess.CompletedProcess([], int(fault == "nonzero"), stdout.get(fault, summary).encode(), b"")
    run = Mock(return_value=result)
    if fault == "timeout":
        run.side_effect = subprocess.TimeoutExpired(AUTO_CLOSE, 780)
    monkeypatch.setattr(subprocess, "run", run)
    with pytest.raises(tool["Stop"], match="auto close: timed out" if fault == "timeout" else "auto close: missing"):
        tool["check_auto_close"]({})
    run.assert_called_once()
    assert run.call_args.args == ([sys.executable, "-I", "-B", AUTO_CLOSE],)
    options = run.call_args.kwargs
    assert options["timeout"] == 780 and options["stdin"] == subprocess.DEVNULL
    assert options["env"]["HOME"] == options["cwd"] and "GH_TOKEN" not in options["env"]


def corrupt_behavior(repo, fault):
    """Change the candidate while leaving all consumers and counts alone."""
    runner = repo / RUNNER
    if fault == "hollow":
        point = "def coders_tool(self, path):"
        text = runner.read_text()
        assert text.count(point) == 1
        runner.write_text(text.replace(point, point + '\n        return ["hollow"], "hollow"'))
        # Hollow out only stamp. The trial comparison probe imports this same module.
        tool = repo / "skills/coders/scripts/coders_tool.py"
        source = tool.read_text()
        stamp = "print(stamp(root, args, settings))"
        assert source.count(stamp) == 1
        tool.write_text(source.replace(stamp, "raise SystemExit(0)"))
        rebuild(repo)
    elif fault == "needs":
        workflow = repo / ".github/workflows/gates.yml"
        phase = "  phase:\n"
        assert workflow.read_text().count(phase) == 1
        workflow.write_text(workflow.read_text().replace(phase, phase + "    needs: [gates]\n"))
    elif fault in ("disabled", "tolerated"):
        workflow = repo / ".github/workflows/gates.yml"
        line = "        run: bash devtools/ci_local.sh parity"
        control = "if: ${{ false }}" if fault == "disabled" else "continue-on-error: true"
        assert workflow.read_text().count(line) == 1
        workflow.write_text(workflow.read_text().replace(line, "        " + control + "\n" + line))
    elif fault == "fixture":
        fixture = repo / CELLS
        cases = json.loads(fixture.read_text())
        cases["features"]["usage"]["positive"] = "Skipped until later"
        fixture.write_text(json.dumps(cases, indent=2) + "\n")
    elif fault == "documents":
        fixture = repo / DOCUMENTS
        documents = json.loads(fixture.read_bytes())
        documents.pop("skills/review-pr/SKILL.md")
        fixture.write_text(json.dumps(documents))
    else:
        summary = "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=" + "0" * 64
        if fault == "skipped":
            summary = summary.replace("0 skipped", "1 skipped")
        elif fault == "incomplete":
            summary = "plugin parity: 8 solo"
        elif fault != "forged":
            raise AssertionError(fault)
        runner.write_text(f"print({summary!r})\n")
