"""CLI contracts for coder attribution, against disposable Git repositories."""
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/coders/scripts/coders_tool.py"
CORPUS = json.loads((ROOT / "tests/coders_corpus/expected.json").read_text())
GOOD = "Coded-By: codex/m"


def run(repo, *args, **kwargs):
    return subprocess.run(args, cwd=repo, capture_output=True, text=True, **kwargs)


def git(repo, *args):
    result = run(repo, "git", *args)
    assert result.returncode == 0, result.stderr
    return result.stdout.strip()


def commit(repo, subject, trailers="", path="src/a.py", content=None):
    target = repo / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content if content is not None else subject + "\n")
    git(repo, "add", "--", path)
    git(repo, "commit", "-qm", subject + "\n\n" + trailers)
    return git(repo, "rev-parse", "HEAD")


@pytest.fixture
def repo(tmp_path, monkeypatch):
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-qb", "main")
    git(root, "config", "user.name", "Fixture")
    git(root, "config", "user.email", "fixture@example.invalid")
    return root


def tool(repo, *args, code=0, script=SCRIPT):
    result = run(repo, sys.executable, str(script), *args)
    assert result.returncode == code, (result.stdout, result.stderr)
    return result


@pytest.mark.parametrize("case", CORPUS["trailers"])
@pytest.mark.parametrize("configured", [False, True], ids=["defaults", "custom-git"])
def test_trailer_corpus(repo, case, configured):
    base = commit(repo, "base")
    if configured:
        git(repo, "config", "trailer.separators", "=")
        git(repo, "config", "i18n.logOutputEncoding", "UTF-16LE")
    entry = CORPUS["trailers"][case]
    trailer = "Coded-By: " + entry["value"]
    refused = entry["refused_part"]
    for label, block in [("alone", trailer), ("paired", trailer + "\n" + GOOD)]:
        commit(repo, label, block)
        check = tool(repo, "check", "--base", base, code=int(bool(refused)))
        if refused:
            assert refused in check.stdout
        base = git(repo, "rev-parse", "HEAD")


@pytest.mark.parametrize("case", CORPUS["histories"])
def test_history_corpus(repo, case):
    commits = {"base": commit(repo, "base")}
    base = commits["base"]
    if case == "missing":
        commits["change"] = commit(repo, "change")
    elif case == "excluded":
        commit(repo, "plan", path=".planning/plan.md")
    elif case == "old":
        commit(repo, "credited", GOOD)
    elif case == "mixed":
        commits["first"] = commit(repo, "first")
        commit(repo, "credited", GOOD)
        commits["last"] = commit(repo, "last")
    elif case == "closing":
        commit(repo, "close", GOOD + "\nRecord: .planning/record.md")
    else:
        assert case == "root"
    args = ["--all"] if case == "root" else ["--base", base]
    expected = CORPUS["histories"][case]
    check = tool(repo, "check", *args, "--json", code=expected["exit"])
    rows = json.loads(check.stdout)
    assert sorted(r["commit"] for r in rows) == sorted(commits[k] for k in expected["refused"])
