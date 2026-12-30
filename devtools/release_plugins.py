#!/usr/bin/env python3
"""Release the Claude Code plugins in plugins/ (dvtp, dvtm).

Claude Code keeps an installed plugin until its version changes, so every change to the
skills ships under a new version. A release takes two steps, matching how changes land:

    python3 devtools/release_plugins.py status
        The released version, the version in the tree, and whether plugins/ changed since
        the last release (a release is due).

    python3 devtools/release_plugins.py bump [patch|minor|major|X.Y.Z]
        On the branch with the change: writes devtools/PLUGIN_VERSION and rebuilds plugins/.
        Commit the result with the change, so the pull request carries the new version.

    python3 devtools/release_plugins.py tag [--push] [--github] [--dry-run]
        On main, after the pull request is merged: checks the tree is clean, plugins/ is what
        a build writes and the version is not released yet. Both a dry run and a tag require
        the offline behavior checks on the committed installations. Creates the annotated tag
        plugins-vX.Y.Z with notes from the commits since the last release. --push pushes the
        tag to origin; --github also creates the GitHub release (needs gh). Without them
        nothing leaves this machine.

Exit codes: 0 ok; 1 status found a release is due; 2 the step cannot run.
"""
from __future__ import annotations

import sys

if sys.version_info < (3, 11):  # toolchain minimum
    sys.stderr.write(f"{sys.argv[0]} needs Python 3.11 or newer (this is {sys.version_info[0]}.{sys.version_info[1]})\n")
    raise SystemExit(2)


import argparse
import ast
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_plugins", ROOT / "devtools" / "build_plugins.py")
build_plugins = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build_plugins)
PREFIX = "plugins-v"
RELEASE_BRANCH = "main"
AUTO_CLOSE = "devtools/auto_close.py"
AUTO_CLOSE_SHA256 = "85ddaa75125a923ba3e022a3d08312d30f4c1b48297c0f5b4a42d87d801e58d1"
AUTO_CLOSE_DEPS_SHA256 = "719da161baa4772cd356977f9fafc1aa5cd8104c1aa5104ddf73d37bb66bfefe"
AUTO_CLOSE_SUMMARY = "auto close: dvtm dvtp, 1 prompt each, 4 reviews each, 2 verified, 0 skipped"
# What a plugin is built from: a change here changes plugins/.
SOURCES = ["plugins", "skills", "agents", "devtools/build_plugins.py", build_plugins.INVENTORY, "devtools/PLUGIN_VERSION",
           "devtools/toolchain.json", "devtools/dvt-python"]


class Stop(Exception):
    """The step cannot run; exit 2 with this message."""


def git(*args: str, check: bool = True) -> str:
    done = subprocess.run(["git", "--no-replace-objects", *args], cwd=ROOT, capture_output=True, text=True)
    if check and done.returncode != 0:
        raise Stop(f"git {' '.join(args)}: {(done.stderr or done.stdout).strip()}")
    return done.stdout.strip() if done.returncode == 0 else ""


def released() -> list[tuple[tuple[int, int, int], str]]:
    """Every release tag, oldest first, as (version, tag)."""
    tags = []
    for tag in git("tag", "--list", PREFIX + "*").splitlines():
        match = build_plugins.SEMVER.match(tag[len(PREFIX):])
        if match:
            tags.append((tuple(int(n) for n in match.groups()), tag))
    return sorted(tags)


def parse(version: str) -> tuple[int, int, int]:
    match = build_plugins.SEMVER.match(version)
    if not match:
        raise Stop(f"{version!r} is not a version like 1.2.3")
    return tuple(int(n) for n in match.groups())


def next_version(current: str, part: str) -> str:
    if build_plugins.SEMVER.match(part):
        if parse(part) <= parse(current):
            raise Stop(f"{part} is not above the current version {current}")
        return part
    major, minor, patch = parse(current)
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    if part == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise Stop(f"bump takes patch, minor, major or a version, not {part!r}")


def only_version(tag: str, path: str) -> bool:
    """True when a plugin manifest differs from the tag's in its version alone."""
    if not path.endswith("/.claude-plugin/plugin.json") or not (ROOT / path).is_file():
        return False
    try:
        before = json.loads(git("show", f"{tag}:{path}", check=False) or "null")
        after = json.loads((ROOT / path).read_text(encoding="utf-8"))
    except ValueError:
        return False
    if not isinstance(before, dict) or not isinstance(after, dict):
        return False
    before.pop("version", None)
    after.pop("version", None)
    return before == after


def changed_since(tag: str) -> list[str]:
    """Files under plugins/ that differ between the tag and the working tree. A manifest whose
    version alone changed is not a change: a bump with nothing in it is no release."""
    paths = [line for line in git("diff", "--name-only", tag, "--", "plugins").splitlines() if line]
    return [path for path in paths if not only_version(tag, path)]


def cmd_status(args) -> int:
    tags = released()
    current = build_plugins.version()
    print(f"version in the tree: {current}")
    if not tags:
        print("released: none yet")
        print("a release is due: run `release_plugins.py tag` on main")
        return 1
    last = tags[-1][1]
    print(f"released: {last[len(PREFIX):]} ({last})")
    changed = changed_since(last)
    stale = build_plugins.stale(build_plugins.build())
    if stale:
        print(f"plugins/ is stale ({len(stale)} file(s)): run `python3 devtools/build_plugins.py`")
    if not changed and not stale:
        print("no change since the last release")
        return 0
    print(f"{len(changed)} plugin file(s) changed since {last}")
    if parse(current) <= tags[-1][0]:
        print("a release is due: run `release_plugins.py bump` on the branch with the change")
    else:
        print(f"{current} is ready: after the merge, run `release_plugins.py tag` on {RELEASE_BRANCH}")
    return 1


def release_floor(tags: list[tuple[tuple[int, int, int], str]]) -> tuple[str, bytes]:
    """Select the previous release and its comparator independently of the working tree."""
    base = git("rev-parse", "--verify", f"refs/tags/{tags[-1][1]}^{{commit}}") if tags else None
    if base and base not in {build_plugins.BOOTSTRAP, build_plugins.FIRST_RELEASE, build_plugins.HISTORICAL}:
        return base, build_plugins.git_bytes(ROOT, "cat-file", "blob", f"{base}:devtools/build_plugins.py")

    # The first inventory can be on the second parent of a single integration.
    # It supplies data only. No pre-inventory release has a trusted comparator.
    if not base:
        inventory = build_plugins.INVENTORY
        revisions = git("rev-list", "--reverse", "--topo-order", "--full-history", "HEAD", "--", inventory).splitlines()
        if not revisions:
            raise Stop(f"missing committed bootstrap {inventory}")
        base = revisions[0]
        raw = build_plugins.git_bytes(ROOT, "cat-file", "blob", f"{base}:{inventory}")
        build_plugins.verify_bootstrap(build_plugins.parse_inventory(raw))

    checker = build_plugins.git_bytes(ROOT, "cat-file", "blob", "bcc8860f79bcf807a253042211c23522981af9f4")
    if hashlib.sha256(checker).hexdigest() != "00449693c2f962864f10e21fc708f16b399d0feadb9216a7a52497887ed7b81e":
        raise Stop("invalid bootstrap plugin comparator")
    return base, checker


def materialize(preview: Path, exports: dict[str, tuple[bytes, int]]) -> None:
    for path, (data, mode) in exports.items():
        if not build_plugins.literal_path(path):
            raise Stop(f"invalid export path: {path}")
        copy = preview / path
        copy.parent.mkdir(parents=True, exist_ok=True)
        copy.write_bytes(data)
        copy.chmod(mode)


def check_exports(checker: bytes, base: str, exports: dict[str, tuple[bytes, int]]) -> None:
    """Run the Git blob in isolation on a disposable copy of the proposed package data."""
    with tempfile.TemporaryDirectory() as folder:
        preview = Path(folder)
        materialize(preview, exports)
        env = dict(os.environ, GIT_DIR=git("rev-parse", "--absolute-git-dir"), GIT_WORK_TREE=str(preview))
        done = subprocess.run([sys.executable, "-I", "-S", "-B", "-", "--check", "--parity-base", base],
                              input=checker, cwd=preview, env=env, capture_output=True)
        if done.returncode:
            raise Stop(done.stderr.decode(errors="replace").strip() or "plugin parity comparison failed")


def committed_blob(head: str, name: str, gate: str) -> bytes:
    if not git("ls-tree", head, "--", name).startswith("100644 blob "):
        raise Stop(f"{gate}: missing committed regular file {name}")
    return build_plugins.git_bytes(ROOT, "cat-file", "blob", f"{head}:{name}")


def auto_close_inputs(source: bytes) -> tuple[str, ...]:
    """Read the reviewed manifest without importing candidate code."""
    if hashlib.sha256(source).hexdigest() != AUTO_CLOSE_SHA256:
        raise Stop(f"auto close: unreviewed committed {AUTO_CLOSE}")
    try:
        value, = [node.value for node in ast.parse(source).body
                  if isinstance(node, ast.Assign) and len(node.targets) == 1
                  and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "INPUTS"]
        names = ast.literal_eval(value)
    except (SyntaxError, TypeError, ValueError) as exc:
        raise Stop("auto close: expected one literal INPUTS assignment") from exc
    if (not isinstance(names, tuple) or AUTO_CLOSE not in names
            or not all(build_plugins.literal_path(name) for name in names) or len(set(names)) != len(names)):
        raise Stop("auto close: invalid INPUTS")
    return names


def check_auto_close(exports: dict[str, tuple[bytes, int]]) -> None:
    # The runner requires gnd on PATH and runs pytest with this isolated interpreter.
    with tempfile.TemporaryDirectory() as folder:
        materialize(Path(folder), exports)
        env = dict(HOME=folder, PATH=os.environ.get("PATH", os.defpath), GIT_CONFIG_NOSYSTEM="1",
                   GIT_TERMINAL_PROMPT="0")
        try:
            done = subprocess.run([sys.executable, "-I", "-B", AUTO_CLOSE], cwd=folder, env=env,
                                  stdin=subprocess.DEVNULL, capture_output=True, timeout=780)
        except subprocess.TimeoutExpired as exc:
            raise Stop("auto close: timed out after 780 seconds") from exc
        if done.returncode or done.stdout != (AUTO_CLOSE_SUMMARY + "\n").encode():
            raise Stop("auto close: " + (done.stderr.decode(errors="replace").strip() or "missing or incomplete evidence"))
        print(AUTO_CLOSE_SUMMARY)


def check_behavior(head: str) -> None:
    """Exercise only committed files, without checkout filters, ignored replacements or release credentials."""
    runner = "devtools/plugin_parity.py"
    reviewed = {
        runner: "1bacb803302040084d87c36b7567257b2307083b01a1a53a255f0a653fb5e3b6",
        "tests/fixtures/plugin-parity/cells.json": "65a712ea71bb56ef556696fb872e0f2df67b4fefbb86024ba55f65b163873d70",
        "tests/fixtures/codex-protocol/0.179.0.json": "46316fd838fd66bafdc5c43b54834f7614743549c4c0a8a4d07551aa70828547",
    }
    inputs = [*reviewed, "tests/fixtures/plugin-parity/documents.json",
              "devtools/build_plugins.py", ".github/workflows/gates.yml",
              ".claude-plugin/marketplace.json", "devtools/PLUGIN_VERSION"]
    packages, inventory = build_plugins.git_packages(ROOT, head)
    if not inventory:
        raise Stop("plugin parity: missing committed inventory")
    exports = {f"plugins/{side}/{name}": (entry.data, entry.git_mode)
               for side, package in packages.items() for name, entry in package.items()}
    scenario = exports.copy()
    exports[build_plugins.INVENTORY] = (inventory, 0o644)
    for name in inputs:
        data = committed_blob(head, name, "plugin parity")
        if name in reviewed and hashlib.sha256(data).hexdigest() != reviewed[name]:
            raise Stop(f"plugin parity: unreviewed committed {name}")
        exports[name] = (data, 0o644)

    source = committed_blob(head, AUTO_CLOSE, "auto close")
    scenario[AUTO_CLOSE] = (source, 0o644)
    dependencies = {}
    for name in auto_close_inputs(source):
        if name == AUTO_CLOSE:
            continue
        data = exports[name][0] if name in exports else committed_blob(head, name, "auto close")
        dependencies[name] = hashlib.sha256(data).hexdigest()
        scenario[name] = (data, 0o644)
    if build_plugins.fingerprint(dependencies) != AUTO_CLOSE_DEPS_SHA256:
        raise Stop("auto close: unreviewed committed dependencies")
    # Export the pin declarations as data outside the manifest they cover.
    release = "devtools/release_plugins.py"
    scenario[release] = (committed_blob(head, release, "auto close"), 0o644)

    with tempfile.TemporaryDirectory() as folder:
        materialize(Path(folder), exports)
        env = dict(HOME=folder, PATH=os.environ.get("PATH", os.defpath), GIT_CONFIG_NOSYSTEM="1")
        done = subprocess.run([sys.executable, "-I", "-S", "-B", runner], cwd=folder, env=env,
                              capture_output=True, text=True)
        if done.returncode or not re.fullmatch(
                r"plugin parity: 8 solo, 12 dual, 210 paths, 63 executable pairs, 0 skipped, sha256=[0-9a-f]{64}\n",
                done.stdout):
            raise Stop("plugin parity: " + (done.stderr.strip() or "missing or incomplete evidence"))
        print(done.stdout, end="")
    check_auto_close(scenario)


def release_build(tags: list[tuple[tuple[int, int, int], str]], release: str) -> dict[Path, bytes]:
    """Validate the render before changing the version, generated files or refs."""
    wanted = build_plugins.build(release=release)
    base, checker = release_floor(tags)
    raw = (ROOT / build_plugins.INVENTORY).read_bytes()
    exports = {path.relative_to(ROOT).as_posix(): (data, build_plugins.MODES[path])
               for path, data in wanted.items() if path.is_relative_to(build_plugins.OUT)
               or path == build_plugins.MARKETPLACE}
    exports[build_plugins.INVENTORY] = (raw, 0o644)
    exports["devtools/PLUGIN_VERSION"] = ((release + "\n").encode(), 0o644)
    check_exports(checker, base, exports)
    return wanted


def cmd_bump(args) -> int:
    current = build_plugins.version()
    tags = released()
    floor = max(parse(current), tags[-1][0] if tags else (0, 0, 0))
    new = next_version(".".join(map(str, floor)), args.part)
    wanted = release_build(tags, new)
    build_plugins.VERSION_FILE.write_text(new + "\n", encoding="utf-8")
    build_plugins.write(wanted)
    print(f"plugins: {current} -> {new}; commit devtools/PLUGIN_VERSION and plugins/ with the change")
    return 0


def notes(previous: str | None, version: str) -> str:
    """The commits since the last release that touched what the plugins are built from. The first
    release has no earlier one to count from, and its history predates the plugins, so it says so."""
    if not previous:
        return f"dvt plugins {version}\n\n- First release.\n"
    log = git("log", "--no-merges", "--format=- %s (%h)", f"{previous}..HEAD", "--", *SOURCES)
    return f"dvt plugins {version}\n\n" + (log or "- No commit message names the change.") + "\n"


def cmd_tag(args) -> int:
    branch = git("rev-parse", "--abbrev-ref", "HEAD")
    if branch != RELEASE_BRANCH and not args.any_branch:
        raise Stop(f"on {branch}: tag releases from {RELEASE_BRANCH} (--any-branch to override)")
    if git("status", "--porcelain"):
        raise Stop("the working tree has changes: commit or set them aside first")
    tags = released()
    version = build_plugins.version()
    stale = build_plugins.stale(release_build(tags, version))
    if stale:
        raise Stop(f"plugins/ is stale ({len(stale)} file(s)): run `python3 devtools/build_plugins.py` and commit")
    tag = PREFIX + version
    if any(name == tag for _, name in tags):
        raise Stop(f"{tag} exists: run `release_plugins.py bump` on a branch first")
    if tags and parse(version) <= tags[-1][0]:
        raise Stop(f"{version} is not above the last release {tags[-1][1]}")
    previous = tags[-1][1] if tags else None
    if previous and not changed_since(previous):
        raise Stop(f"plugins/ has not changed since {previous}: nothing to release")
    head = git("rev-parse", "HEAD")
    check_behavior(head)
    if git("rev-parse", "HEAD") != head or git("status", "--porcelain"):
        raise Stop("the release candidate changed during plugin parity")
    text = notes(previous, version)
    if args.dry_run:
        print(f"would tag {tag} at {git('rev-parse', '--short', 'HEAD')}:\n\n{text}")
        return 0
    git("tag", "-a", tag, head, "-m", text)
    print(f"tagged {tag}")
    if args.push or args.github:
        git("push", "origin", tag)
        print(f"pushed {tag} to origin")
    if args.github:
        if not shutil.which("gh"):
            raise Stop("gh is not installed: the tag is pushed; create the release on GitHub by hand")
        done = subprocess.run(["gh", "release", "create", tag, "--title", f"dvt plugins {version}",
                               "--notes", text], cwd=ROOT, capture_output=True, text=True)
        if done.returncode != 0:
            raise Stop(f"gh release create: {(done.stderr or done.stdout).strip()}")
        print(done.stdout.strip())
    if not (args.push or args.github):
        print(f"not pushed: git push origin {tag} (or rerun with --push / --github)")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status", help="say whether a release is due")
    bump = sub.add_parser("bump", help="raise the version and rebuild plugins/")
    bump.add_argument("part", nargs="?", default="patch", help="patch (default), minor, major or X.Y.Z")
    tag = sub.add_parser("tag", help="tag the version in the tree as a release")
    tag.add_argument("--push", action="store_true", help="push the tag to origin")
    tag.add_argument("--github", action="store_true", help="push the tag and create the GitHub release")
    tag.add_argument("--dry-run", action="store_true", help="print the tag and its notes; change nothing")
    tag.add_argument("--any-branch", action="store_true", help=f"allow a branch other than {RELEASE_BRANCH}")
    args = parser.parse_args(argv)
    try:
        return {"status": cmd_status, "bump": cmd_bump, "tag": cmd_tag}[args.command](args)
    except (Stop, OSError, ValueError) as exc:
        print(f"release_plugins.py {args.command}: {exc}", file=sys.stderr)
        return 2
    except SystemExit as exc:  # the build could not run
        if isinstance(exc.code, int):
            raise
        print(f"release_plugins.py {args.command}: {exc.code}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
