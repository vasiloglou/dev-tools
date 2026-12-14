"""Additional synthetic controls for the audit reader and its subprocess boundary."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

from test_consumer_audit import (
    AUDIT, BASE, INDEX, SECRET, audit, git, inspector, single, template, trusted, world,
)
from test_commit_install import feature_snapshot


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
