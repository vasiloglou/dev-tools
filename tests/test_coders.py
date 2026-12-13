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


@pytest.fixture
def local_tool(tmp_path):
    import shutil

    folder = tmp_path / "skills/coders/scripts"
    folder.mkdir(parents=True)
    return Path(shutil.copy(SCRIPT, folder))


def configure(script, **settings):
    script.with_suffix(".settings.json").write_text(json.dumps(settings))


def test_stamp_pending_and_committed(repo, tmp_path):
    base = commit(repo, "base")
    (repo / "src/a.py").write_text("staged\n")
    git(repo, "add", "src")
    message = tmp_path / "message"
    message.write_text("close\n")
    check = lambda code: tool(repo, "check", "--base", base, "--pending", str(message), code=code)
    assert "(pending)" in check(1).stdout
    stamp = tool(repo, "stamp", "--tool", "codex", "--model", "m1", "--cli-version", "1").stdout
    message.write_text("close\n\n" + stamp + "Record: .planning/record.md\n")
    check(0)
    (repo / "second").write_text("also staged\n")
    git(repo, "add", "second")
    git(repo, "commit", "-qF", str(message))
    assert "1 commit(s) checked" in tool(repo, "check", "--base", base).stdout
    git(repo, "commit", "--amend", "-qm", "other message")
    assert git(repo, "rev-parse", "--short", "HEAD") in tool(repo, "check", "--base", base, code=1).stdout


def test_pool_stamp(repo, local_tool, tmp_path, monkeypatch):
    fake = tmp_path / "codex"
    fake.write_text("#!/bin/sh\necho codex-cli 9.9.9\n")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path) + os.pathsep + os.environ["PATH"])
    pool = repo / "pool.py"
    configure(local_tool, pool_script="pool.py")
    for model, effort in [("actual", "high"), ("", "")]:
        entry = dict(tool="codex", account="private", env={"TEST": "private-value"}, model=model, effort=effort)
        pool.write_text("import json\nprint(json.dumps(" + repr({"coders": {"pool": [entry]}}) + "))\n")
        args = ["stamp", "--from-pool", "codex/private"]
        if model:
            result = tool(repo, *args, script=local_tool)
            assert result.stdout == "Coded-By: codex/actual; effort=high; cli=9.9.9\n"
            assert not result.stderr
        else:
            assert "--model" in tool(repo, *args, script=local_tool, code=2).stderr
        override = "m2" if model else "default"
        result = tool(repo, *args, "--model", override, script=local_tool)
        assert result.stdout == f"Coded-By: codex/{override}" + ("; effort=high" if effort else "") + "; cli=9.9.9\n"
        assert not result.stderr


def test_counts_groups_and_historical_identity(repo, local_tool):
    configure(local_tool, index_script="index.py", coauthor_map={"Historical Writer": "claude/older"})
    commit(repo, "first", GOOD, content="".join(f"value {n}\n" for n in range(10)))
    commit(repo, "mixed", GOOD + "\nCoded-By: claude/m", "b", "last line")
    commit(repo, "empty", path="empty", content="")
    commit(repo, "old", "Co-Authored-By: Historical Writer <fixture@example.invalid>", "old")
    commit(repo, "body", "Co-Authored-By: Historical Writer <fixture@example.invalid>\n\nend of body", "unknown")
    (repo / "link").symlink_to("b")
    (repo / "binary").write_bytes(b"\0abc")
    git(repo, "add", "link", "binary")
    git(repo, "commit", "-qm", "other")
    rows = [{"component": group, "path": path} for group, path in
            [("a.x", "src/a.py"), ("b.y", "src/a.py"), ("a.x", "b")]]
    (repo / "index.py").write_text("import json\nprint(json.dumps(" + repr({"facts": {"component_has_module": rows}}) + "))")
    (repo / "b").write_text("working tree differs\n")
    result = tool(repo, "who", "--json", script=local_tool)
    assert json.loads(result.stdout) == [
        dict(group="(no component)", coder="claude/older", inferred=True, lines=1),
        dict(group="(no component)", coder="unknown", inferred=False, lines=1),
        dict(group="a.x", coder="claude/m + codex/m", inferred=False, lines=1),
        dict(group="a.x + b.y", coder="codex/m", inferred=False, lines=10),
    ]
    assert "skipped: 2 file(s)" in result.stderr and "note:" in result.stderr
    refused = json.loads(tool(repo, "check", "--all", "--json", code=1, script=local_tool).stdout)
    assert {"old", "body"} <= {row["subject"] for row in refused}


def test_pathspec_fallback_and_settings_errors(repo, local_tool, tmp_path):
    for path in ("src/a/x.py", "src/b/x.py", "src/b/y.py"):
        commit(repo, path, GOOD, path)
    result = tool(repo, "who", "--json", "src/*/x.py", script=local_tool)
    assert [r["group"] for r in json.loads(result.stdout)] == ["src/a/x.py", "src/b/x.py"]
    assert not result.stderr
    rows = json.loads(tool(repo, "who", "--by", "folder", "--json", script=local_tool).stdout)
    assert [(r["group"], r["lines"]) for r in rows] == [("src/a", 1), ("src/b", 2)]
    assert "index_script" in tool(repo, "who", "--by", "component", script=local_tool, code=2).stderr
    assert "pool_script" in tool(repo, "stamp", "--from-pool", "codex", script=local_tool, code=2).stderr
    assert "git" in tool(tmp_path, "who", code=2).stderr
    assert tool(repo, "check", "--base", "no-such-base", code=2).stderr
    configure(local_tool, surprise=True)
    assert "surprise" in tool(repo, "who", script=local_tool, code=2).stderr


def test_cherry_pick_rebase_and_moved_block(repo):
    base = commit(repo, "base")
    git(repo, "checkout", "-qb", "source")
    block = "an identifiable line that belongs to the first coder\n" * 4
    other = "another distinctive line that stays in the file\n" * 8
    pick = commit(repo, "block", GOOD, "story", block + other)
    git(repo, "checkout", "-qb", "target", base)
    commit(repo, "target", GOOD, "target")
    git(repo, "cherry-pick", pick)
    for _ in range(2):
        tool(repo, "check", "--base", base)
        assert json.loads(tool(repo, "who", "--json", "story").stdout)[0]["coder"] == "codex/m"
        if _ == 0:
            git(repo, "checkout", "-qb", "third", base)
            commit(repo, "third", GOOD, "third")
            git(repo, "rebase", "third", "target")
    commit(repo, "move", "Coded-By: claude/m", "story", other + "".join("  " + s for s in block.splitlines(True)))
    assert json.loads(tool(repo, "who", "--json", "story").stdout) == [
        dict(group="story", coder="codex/m", inferred=False, lines=12)
    ]


@pytest.mark.parametrize("kind", ["independent", "same-file", "conflict", "extra", "octopus", "octopus-extra"])
def test_merge_gate(repo, kind, tmp_path, monkeypatch):
    import shutil

    base = commit(repo, "base", content="one\ntwo\nthree\nfour\nfive\n")
    git(repo, "checkout", "-qb", "side")
    commit(repo, "side", GOOD, content="One\ntwo\nthree\nfour\nfive\n")
    git(repo, "checkout", "-q", "main")
    if kind == "conflict":
        commit(repo, "main", GOOD, content="ONE\ntwo\nthree\nfour\nfive\n")
        assert run(repo, "git", "merge", "--no-commit", "side").returncode == 1
        git(repo, "checkout", "--ours", "src/a.py")
        git(repo, "add", "src/a.py")
    else:
        if kind == "same-file":
            commit(repo, "main", GOOD, content="one\ntwo\nthree\nfour\nFIVE\n")
        else:
            commit(repo, "main", GOOD, "main-file")
        branches = ["side"]
        if kind.startswith("octopus"):
            git(repo, "checkout", "-qb", "third", base)
            commit(repo, "third", GOOD, "third-file")
            git(repo, "checkout", "-q", "main")
            branches.append("third")
        git(repo, "merge", "--no-ff", "--no-commit", *branches)
        if kind.endswith("extra"):
            (repo / "extra").write_text("added in the merge")
            git(repo, "add", "extra")
    git(repo, "commit", "-qm", "merge")
    refused = kind in ("extra", "conflict", "octopus-extra")
    rows = json.loads(tool(repo, "check", "--base", base, "--json", code=int(refused)).stdout)
    assert [r["commit"] for r in rows] == ([git(repo, "rev-parse", "HEAD")] if refused else [])
    git(repo, "commit", "--amend", "-qm", "merge\n\n" + GOOD)
    tool(repo, "check", "--base", base)
    if kind == "conflict":
        real = shutil.which("git")
        fake = tmp_path / "git"
        fake.write_text(f'#!/bin/sh\ncase " $* " in *" --version "*) echo "git version 2.30";; *) exec "{real}" "$@";; esac\n')
        fake.chmod(0o755)
        monkeypatch.setenv("PATH", str(tmp_path) + ":" + os.environ["PATH"])
        assert "2.36" in tool(repo, "check", "--base", base, code=2).stderr


def test_attribute_snapshot_and_refused_trailers(repo):
    commit(repo, "attributes", GOOD, ".gitattributes", "data -diff\n")
    commit(repo, "data", GOOD, "data", "binary by attribute\n")
    commit(repo, "unusable", GOOD + "\nCoded-By: invalid", "other")
    (repo / ".gitattributes").write_text("data diff\n")
    rows = json.loads(tool(repo, "who", "--by", "file", "--json").stdout)
    assert all(r["group"] != "data" for r in rows)
    assert next(r["coder"] for r in rows if r["group"] == "other") == "unknown"


def test_custom_excludes_and_root_summary(repo, local_tool):
    configure(local_tool, exclude=["notes/", "generated"])
    commit(repo, "base", path="generated")
    commit(repo, "notes", path="notes/entry")
    assert "0 commit(s) checked" in tool(repo, "check", "--all", script=local_tool).stdout
    git(repo, "mv", "generated", "counted")
    git(repo, "commit", "-qm", "rename")
    assert "no Coded-By trailer" in tool(repo, "check", "--all", script=local_tool, code=1).stdout


def test_workflows_locate_the_attribution_gates():
    phase = ROOT / "skills/phase/process-phase"
    for path in [phase / "SKILL.md", ROOT / "skills/milestone/process-phase/SKILL.md"]:
        assert "the `coders` skill" in path.read_text()
    for name in ["implement", "specify"]:
        text = (phase / f"references/{name}.md").read_text()
        assert text.index("stamp") < text.index("--base HEAD~1")
    impl = (phase / "references/implement.md").read_text().split("## 3. Locked acceptance tests")[1]
    assert "stamps the re-lock commit" in impl and "--base HEAD~1" in impl
    close = (phase / "references/close.md").read_text()
    assert close.index("pending-message") < close.index("merge --no-ff -F") < close.index("--base HEAD^1")


def test_signature_display_does_not_change_machine_records(repo, tmp_path):
    key = tmp_path / "fixture-signing-key"
    subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(key)], check=True)
    signers = tmp_path / "allowed-signers"
    signers.write_text("fixture@example.invalid " + key.with_suffix(".pub").read_text())
    for name, value in [("gpg.format", "ssh"), ("user.signingkey", str(key)), ("commit.gpgsign", "true"),
                        ("gpg.ssh.allowedSignersFile", str(signers)), ("log.showSignature", "true")]:
        git(repo, "config", name, value)
    base = commit(repo, "root")
    commit(repo, "signed", GOOD)
    tool(repo, "check", "--base", base)
    rows = json.loads(tool(repo, "who", "--json").stdout)
    assert [r["coder"] for r in rows] == ["codex/m"]


def test_blame_ignores_local_revision_preferences(repo):
    commit(repo, "root", GOOD)
    git(repo, "config", "blame.ignoreRevsFile", "absent-ignore-file")
    assert json.loads(tool(repo, "who", "--json").stdout)[0]["coder"] == "codex/m"


def test_pending_first_commit(repo, tmp_path):
    (repo / "first").write_text("first\n")
    git(repo, "add", "first")
    message = tmp_path / "message"
    for trailer, code in [("", 1), (GOOD, 0)]:
        message.write_text(f"root\n\n{trailer}\n")
        result = tool(repo, "check", "--all", "--pending", str(message), code=code)
        assert "1 commit(s) checked" in result.stdout


def test_pause_commit_sites_require_attribution():
    scripts = [ROOT / "skills/phase/process-phase/references/implement.md",
               ROOT / "skills/phase/process-phase/references/orient.md",
               ROOT / "skills/dev-handoff/SKILL.md"]
    for path in scripts:
        text = path.read_text().lower()
        assert any("stamp" in line and "wip" in line and "--base head~1" in line for line in text.splitlines()), path


def test_pathspec_from_subdirectory(repo):
    commit(repo, "root", GOOD)
    commit(repo, "other", GOOD, "other")
    for spec, group in [("a.py", "src/a.py"), (":(top)other", "other")]:
        rows = json.loads(tool(repo / "src", "who", "--by", "file", "--json", spec).stdout)
        assert [r["group"] for r in rows] == [group]


def test_coders_references_resolve_in_source():
    entry = ROOT / "skills/coders/SKILL.md"
    assert "name: coders" in entry.read_text()
    for workflow in ("phase", "milestone"):
        spec = ROOT / f"skills/{workflow}/process-phase/SKILL.md"
        assert "the `coders` skill" in spec.read_text()
        assert "../coders/SKILL.md" not in spec.read_text()


def test_close_merge_preserves_prepared_trailer(repo, tmp_path):
    base = commit(repo, "base")
    git(repo, "checkout", "-qb", "phase")
    commit(repo, "phase edit", GOOD)
    git(repo, "checkout", "-q", "main")
    commit(repo, "base edit", GOOD)
    msg = tmp_path / "merge-message"
    msg.write_text("merge phase\n\n" + GOOD + "\n")
    merge = run(repo, "git", "merge", "--no-ff", "-F", str(msg), "phase")
    assert merge.returncode == 1
    git(repo, "checkout", "--theirs", "src/a.py")
    git(repo, "add", "src/a.py")
    git(repo, "commit", "--no-edit")
    assert GOOD in git(repo, "log", "-1", "--format=%B")
    tool(repo, "check", "--base", base)


def test_report_charges_the_original_coder(repo):
    expected = json.loads((ROOT / "tests/coders_corpus/report-expected.json").read_text())
    a = "".join(f"a{n}\n" for n in range(10))
    b = "".join(f"b{n}\n" for n in range(10))
    commit(repo, "first", GOOD, "first", a)
    commit(repo, "second", "Coded-By: claude/n", "second", b)
    git(repo, "mv", "first", "renamed")
    git(repo, "commit", "-qm", "rename\n\nCoded-By: human")
    repair = commit(repo, "fix(parser): repair three", "Coded-By: human", "renamed",
                    "".join(f"new{n}\n" if n < 3 else f"a{n}\n" for n in range(10)))
    commit(repo, "rewrite", "Coded-By: human", "second", b.replace("b", "B", 5))
    commit(repo, "missing check", "Coded-By: human\nRepairs: phase-2-r1/F3\nRepairs: pr-57-r2/F10", "new")
    report = json.loads(tool(repo, "report", "--json").stdout)
    assert (report["repairs"], report["findings"]) == (expected["repairs"], expected["findings"])
    rows = {r["group"]: r for r in report["rows"]}
    for name in ("codex/m", "claude/n"):
        assert {k: rows[name][k] for k in expected[name]} == expected[name]
        assert rows[name]["lines_written"] == 10
    assert rows["codex/m"]["lines_standing"] == 7
    assert rows["human"]["repairs_made"] == 2 and rows["human"]["lines_repaired_by"] == 3
    assert rows["codex/m"]["repair_share"] == {"numerator": 3, "denominator": 3, "rate": 1}
    assert set(rows["codex/m"]) == {"group", "inferred", "lines_written", "lines_standing",
        "repaired_lines", "repairs_charged", "repairs_made", "lines_repaired_by", "findings",
        "self_rewrites", "other_rewrites", "repair_share"}
    bounded = json.loads(tool(repo, "report", "--json", "--since", repair).stdout)
    assert bounded["since"] == repair and bounded["repairs"] == 1
    assert json.loads(tool(repo, "report", "--json", "--since", "2099-01-01").stdout)["repairs"] == 0


def test_repairs_trailer_corpus(repo):
    expected = json.loads((ROOT / "tests/coders_corpus/report-expected.json").read_text())
    for ref in expected["accepted_references"]:
        assert tool(repo, "stamp", "--repairs", ref).stdout == f"Repairs: {ref}\n"
    for ref in expected["refused_references"]:
        tool(repo, "stamp", "--repairs", ref, code=2)
        commit(repo, "invalid " + ref, GOOD + "\nRepairs: " + ref)
    rows = json.loads(tool(repo, "check", "--all", "--json", code=1).stdout)
    assert len(rows) == len(expected["refused_references"])
    assert all("Repairs" in r["why"] for r in rows)


def test_report_joint_writer_and_merge_first_parent(repo, local_tool):
    base = commit(repo, "base", GOOD, content="original\n")
    git(repo, "checkout", "-qb", "side")
    commit(repo, "side", "Coded-By: claude/n", content="side value\n")
    git(repo, "checkout", "-q", "main")
    parent = commit(repo, "joint", GOOD + "\nCoded-By: human", content="first parent\n")
    assert run(repo, "git", "merge", "--no-commit", "side").returncode == 1
    (repo / "src/a.py").write_text("resolution\n")
    git(repo, "add", "src/a.py")
    git(repo, "commit", "-qm", "fix: resolve\n\n" + GOOD)
    rows = json.loads(tool(repo, "report", "--since", parent, "--json").stdout)["rows"]
    assert next(r for r in rows if r["group"] == "codex/m + human")["repaired_lines"] == 1
    assert next(r for r in rows if r["group"] == "claude/n")["repaired_lines"] == 0
    commit(repo, "joint again", GOOD + "\nCoded-By: human", content="another\n")
    commit(repo, "same", GOOD + "\nCoded-By: human", content="yet another\n")
    commit(repo, "single", GOOD, content="one writer\n")
    rows = json.loads(tool(repo, "report", "--since", base, "--json").stdout)["rows"]
    row = next(r for r in rows if r["group"] == "codex/m + human")
    assert (row["self_rewrites"], row["other_rewrites"]) == (1, 1)
    configure(local_tool, index_script="index.py")
    (repo / "index.py").write_text('print(\'{"facts":{"component_has_module":[{"path":"src/a.py","component":"core"}]}}\')')
    report = json.loads(tool(repo, "report", "--by", "component", "--json", script=local_tool).stdout)
    assert len(report["rows"]) == 1 and report["rows"][0]["group"] == "core"


def test_report_pending_repair_and_uncounted_history(repo, tmp_path):
    commit(repo, "base", content="before\n")
    (repo / "src/a.py").write_text("after\n")
    git(repo, "add", "src/a.py")
    msg = tmp_path / "message"
    msg.write_text("repair\n\n" + GOOD + "\nRepairs: wrong\n")
    assert "Repairs" in tool(repo, "check", "--all", "--pending", str(msg), code=1).stdout
    commit(repo, "counted", GOOD, "src/a.py", "after\n")
    commit(repo, "fix: plan", GOOD, ".planning/x", "ignored\n")
    rpt = json.loads(tool(repo, "report", "--json").stdout)
    assert rpt["repairs"] == 0 and rpt["unknown_standing_lines"] == 0
    assert next(r for r in rpt["rows"] if r["group"] == "unknown")["other_rewrites"] == 1


def test_report_rename_across_exclusions_and_empty_denominator(repo):
    commit(repo, "outside", GOOD, ".planning/x", "content\n")
    git(repo, "mv", ".planning/x", "counted")
    git(repo, "commit", "-qm", "take file\n\nCoded-By: human")
    rpt = json.loads(tool(repo, "report", "--json").stdout)
    row = next(r for r in rpt["rows"] if r["group"] == "human")
    assert row["lines_written"] == 1
    assert row["repair_share"] == dict(numerator=0, denominator=0, rate=None)
    git(repo, "mv", "counted", ".planning/x")
    git(repo, "commit", "-qm", "drop file\n\nCoded-By: human")
    rpt = json.loads(tool(repo, "report", "--json").stdout)
    assert sum(r["self_rewrites"] + r["other_rewrites"] for r in rpt["rows"]) == 1


def test_report_text_binary_transitions(repo):
    base = commit(repo, "text", GOOD, content="one\ntwo\n")
    (repo / "src/a.py").write_bytes(b"\0\x01")
    git(repo, "add", "src/a.py")
    git(repo, "commit", "-qm", "fix: use a blob\n\nCoded-By: human")
    commit(repo, "back to text", "Coded-By: human", content="new\n")
    rows = json.loads(tool(repo, "report", "--since", base, "--json").stdout)["rows"]
    assert next(r["repaired_lines"] for r in rows if r["group"] == "codex/m") == 2
    assert next(r["lines_written"] for r in rows if r["group"] == "human") == 1


def test_report_distinct_findings_across_commits(repo):
    ref = GOOD + "\nRepairs: phase-2-r1/F1"
    commit(repo, "first finding repair", ref)
    commit(repo, "rest of repair", ref)
    result = json.loads(tool(repo, "report", "--json").stdout)
    assert result["repairs"] == 2
    assert result["findings"] == result["rows"][0]["findings"] == 1


@pytest.mark.parametrize("path", ["link", ".planning/only"])
def test_report_refuses_malformed_history_reference(repo, path):
    commit(repo, "base", GOOD)
    if path == "link":
        (repo / "link").symlink_to("src/a.py")
        git(repo, "add", "link")
        git(repo, "commit", "-qm", "link\n\n" + GOOD + "\nRepairs: broken")
    else:
        commit(repo, "plan only", GOOD + "\nRepairs: broken", path)
    assert "Repairs" in tool(repo, "report", "--json", code=2).stderr


def test_report_fix_subject_separator(repo):
    commit(repo, "fix:\tstarts with tab", GOOD)
    commit(repo, "fix:\u00a0starts with nonbreaking space", GOOD)
    commit(repo, "fix(scope)!: normal separator", GOOD)
    result = json.loads(tool(repo, "report", "--json").stdout)
    assert result["repairs"] == 1


def test_versions_due_corpus(repo, local_tool, tmp_path, monkeypatch):
    from datetime import datetime, timezone, timedelta

    expected = json.loads((ROOT / "tests/coders_corpus/versions.json").read_text())
    logs = tmp_path / "calls"
    for name in ("codex", "npm"):
        fake = tmp_path / name
        fake.write_text(f'#!/bin/sh\necho "{name} $*" >> "{logs}"\necho 1.2.3\n')
        fake.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path) + os.pathsep + os.environ["PATH"])
    path = repo / ".devtools/coders.local.json"
    path.parent.mkdir()
    today = datetime.now(timezone.utc).date()
    for case in expected["due"]:
        if case["age"] is not None:
            date = (today - timedelta(days=case["age"])).isoformat()
            path.write_text(json.dumps({"version":1,"date":date,"answer":"keep"}))
        logs.write_text("")
        result = tool(repo, "versions", "--driver", "codex", "--due", "--json", code=case["exit"], script=local_tool)
        if case["exit"] == 3:
            row, = json.loads(result.stdout)
            assert (row["role"], row["installed"], row["latest"]) == ("driver", "1.2.3", "1.2.3")
            assert logs.read_text().splitlines() == ["codex --version", "npm view @openai/codex version"]
        else:
            assert not result.stdout and not result.stderr and not logs.read_text()
    for answer in expected["answers"]:
        tool(repo, "versions", "--answered", answer, script=local_tool)
        assert json.loads(path.read_text()) == {"version":1,"answer":answer,"date":today.isoformat()}


def test_version_roles_and_timeout(repo, local_tool, tmp_path, monkeypatch):
    import shutil

    tools = tmp_path / "commands"
    tools.mkdir()
    (tools / "git").symlink_to(shutil.which("git"))
    (tools / "claude").write_text("#!/bin/sh\necho '2.3.4 (Claude Code)'\n")
    (tools / "claude").chmod(0o755)
    log = tmp_path / "registry"
    (tools / "npm").write_text(f'#!/bin/sh\necho "$*" >> "{log}"\nexec /bin/sleep 5\n')
    (tools / "npm").chmod(0o755)
    monkeypatch.setenv("PATH", str(tools))
    pool = repo / "pool.py"
    review = repo / "review.py"
    shutil.copy(ROOT / "skills/phase/process-phase/scripts/coder_pool.py", pool)
    shutil.copy(ROOT / "skills/milestone/process-phase/scripts/review_tool.py", review)
    (repo / ".devtools").mkdir()
    (repo / ".devtools/coders.toml").write_text('[roles]\ncoders=["agy"]\n[coders.agy]\nmodel="custom"\n')
    configure(local_tool, pool_script="pool.py", review_script="review.py", version_timeout_seconds=1.5)
    rows = json.loads(tool(repo, "versions", "--driver", "codex", "--json", script=local_tool).stdout)
    by_role = {(row["role"], row["tool"]): row for row in rows}
    assert by_role["coder", "agy"]["model"] == "custom"
    assert by_role["coder", "agy"]["installed"] == "unknown"
    assert by_role["reviewer", "claude"]["model"] == "opus"
    assert by_role["reviewer", "claude"]["model_source"] == "built-in"
    assert by_role["coder", "claude"]["model"] == "default"
    assert by_role["driver", "codex"]["model"] == ""
    assert all(row["latest"] == "unknown" for row in rows)
    assert len(log.read_text().splitlines()) == 2
    assert by_role["coder", "agy"]["update_command"] == "agy update"
    review.with_suffix(".settings.json").write_text('{"reviewer":"claude","claude_model":"custom-review"}')
    configure(local_tool, review_script="review.py")
    log.unlink()
    rows = json.loads(tool(repo, "versions", "--driver", "codex", "--no-latest", "--json", script=local_tool).stdout)
    assert [r["role"] for r in rows] == ["driver", "reviewer"]
    assert rows[-1]["model"] == "custom-review" and rows[-1]["model_source"] == "configured"
    assert not log.exists()


def test_version_stamp_shared_across_worktrees(repo, local_tool, tmp_path):
    commit(repo, "base", GOOD)
    linked = tmp_path / "linked"
    git(repo, "worktree", "add", "--detach", str(linked), "HEAD")
    tool(linked, "versions", "--answered", "later", script=local_tool)
    shared = repo / ".devtools/coders.local.json"
    assert json.loads(shared.read_text())["answer"] == "later"
    assert not (linked / ".devtools/coders.local.json").exists()
    assert not tool(linked, "versions", "--due", script=local_tool).stdout
    (linked / ".devtools").mkdir()
    private = linked / ".devtools/coders.local.json"
    private.write_text("corrupt")
    assert "stamp" in tool(linked, "versions", "--due", code=2, script=local_tool).stderr
    tool(linked, "versions", "--answered", "keep", script=local_tool)
    assert json.loads(private.read_text())["answer"] == "keep"
    assert json.loads(shared.read_text())["answer"] == "later"


def test_versions_accepts_display_model_alias_and_marks_fallback(repo, local_tool, tmp_path, monkeypatch):
    import shutil

    commands = tmp_path / "bin"
    commands.mkdir()
    (commands / "git").symlink_to(shutil.which("git"))
    (commands / "claude").write_text("#!/bin/sh\necho 2.0.0\n")
    (commands / "claude").chmod(0o755)
    monkeypatch.setenv("PATH", str(commands))
    shutil.copy(ROOT / "skills/phase/process-phase/scripts/coder_pool.py", repo / "pool.py")
    configure(local_tool, pool_script="pool.py")
    (repo / ".devtools").mkdir()
    (repo / ".devtools/coders.toml").write_text('[roles]\ncoders=["agy"]\n[coders.claude]\nmodel="sonnet[1m]"\n')
    rows = json.loads(tool(repo, "versions", "--driver", "codex", "--no-latest", "--json", script=local_tool).stdout)
    fallback, = [r for r in rows if r["role"] == "coder" and r["tool"] == "claude"]
    assert fallback["model"] == "sonnet[1m]" and fallback["selection"] == "fallback"


def test_versions_shared_stamp_when_worktree_z_is_unavailable(repo, local_tool, tmp_path, monkeypatch):
    import shutil

    commit(repo, "base", GOOD)
    linked = tmp_path / "linked"
    git(repo, "worktree", "add", "--detach", str(linked), "HEAD")
    real = shutil.which("git")
    fake = tmp_path / "git"
    fake.write_text(f'#!/bin/sh\ncase " $* " in *" worktree list --porcelain -z "*) exit 129;; *) exec "{real}" "$@";; esac\n')
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path) + os.pathsep + os.environ["PATH"])
    tool(linked, "versions", "--answered", "keep", script=local_tool)
    assert json.loads((repo / ".devtools/coders.local.json").read_text())["answer"] == "keep"


def test_versions_retains_driver_on_helper_failure(repo, local_tool, tmp_path, monkeypatch):
    configure(local_tool, pool_script="bad.py", review_script="bad.py")
    (repo / "bad.py").write_text("raise SystemExit(2)\n")
    fake = tmp_path / "codex"
    fake.write_text("#!/bin/sh\necho 1.2.3\n")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path) + os.pathsep + os.environ["PATH"])
    result = tool(repo, "versions", "--driver", "codex", "--due", "--no-latest", "--json", code=3, script=local_tool)
    assert [r["role"] for r in json.loads(result.stdout)] == ["driver"]
    assert "coder" in result.stderr and "reviewer" in result.stderr


PHASE = ".planning/phases/04-quality"


def add_round(repo, task="04-01-T1", coder="codex/m", number=1, outcome="accepted",
              scope=0, kept=True, run_id="primary", extra=(), code=0):
    return tool(repo, "round", "--phase-dir", PHASE, "--task", task, "--coder", coder,
                "--round", str(number), "--run", run_id, "--outcome", outcome,
                "--scope-exit", str(scope), "--added", "7", "--seconds", "19",
                "--kept" if kept else "--discarded", *extra, code=code)


def test_round_metrics_and_identity(repo):
    commit(repo, "base", GOOD)
    (repo / PHASE).mkdir(parents=True)
    assert "rounds" not in json.loads(tool(repo, "report", "--json").stdout)
    add_round(repo, outcome="scope-refused", scope=1, kept=False)
    add_round(repo, coder="claude/stuck", number=2)
    add_round(repo, task="04-01-T2")
    for name in ("claude/trial", "agy/trial"):
        add_round(repo, coder=name, kept=False, run_id="trial/" + name)
    add_round(repo, code=2)
    add_round(repo, outcome="scope-refused", scope=1, kept=False, extra=["--replace"])
    result = json.loads(tool(repo, "report", "--json").stdout)["rounds"]
    assert (result["tasks"], result["rounds"]) == (2, 3)
    rows = {r["coder"]: r for r in result["rows"]}
    assert set(rows) == {"claude/stuck", "codex/m"}
    assert rows["codex/m"]["scope_refusals"] == 1
    assert rows["codex/m"]["first_acceptance"] == {"numerator": 1, "denominator": 2, "rate": 0.5}
    assert rows["claude/stuck"]["first_acceptance"]["denominator"] == 0
    assert result["outcomes"] == {"accepted": 2}
    stored = [json.loads(s) for s in (repo / PHASE / "coders-rounds.jsonl").read_text().splitlines()]
    assert len(stored) == 5 and {r["seconds"] for r in stored} == {19}


def test_round_task_join_cherry_pick(repo):
    base = commit(repo, "base", GOOD)
    (repo / PHASE).mkdir(parents=True)
    add_round(repo, outcome="test-failed")
    add_round(repo, coder="claude/stuck", number=2)
    add_round(repo, task="04-01-T2")
    check = ("check", "--base", base, "--phase-dir", PHASE)
    assert "04-01-T1" in tool(repo, *check, code=1).stdout
    first = tool(repo, "stamp", "--task", "04-01-T1").stdout.strip()
    second = tool(repo, "stamp", "--task", "04-01-T2").stdout.strip()
    assert first == "Task: 04-01-T1"
    git(repo, "switch", "-qc", "track")
    bad = commit(repo, "same description", first + "\nCoded-By: claude/stuck")
    assert "codex/m" in tool(repo, *check, code=1).stdout
    git(repo, "switch", "-q", "main")
    good = commit(repo, "same description", first + "\n" + GOOD + "\nCoded-By: claude/stuck")
    commit(repo, "same description", second + "\n" + GOOD, path="src/b.py")
    tool(repo, *check)
    git(repo, "switch", "-qc", "picked", base)
    commit(repo, "independent", GOOD, path="src/c.py")
    git(repo, "cherry-pick", good, "main")
    tool(repo, *check)
    commit(repo, "duplicate", first + "\n" + GOOD)
    assert "2 commits" in tool(repo, *check, code=1).stdout
    assert bad != good


def test_round_schema_refusals(repo):
    commit(repo, "base", GOOD)
    folder = repo / PHASE
    folder.mkdir(parents=True)
    add_round(repo, outcome="scope-refused", scope=0, code=2)
    add_round(repo, kept=True, run_id="trial/codex/m", code=2)
    tool(repo, "stamp", "--task", "a description", code=2)
    (folder / "coders-rounds.jsonl").write_text('{"version":73}\n')
    assert "73" in tool(repo, "report", "--json", code=2).stderr
    assert "73" in add_round(repo, code=2).stderr


@pytest.mark.parametrize("first_kept", [True, False])
def test_supervisor_round_retention(repo, first_kept):
    base = commit(repo, "base", GOOD)
    folder = repo / PHASE
    folder.mkdir(parents=True)
    add_round(repo, outcome="test-failed", kept=first_kept)
    trailers = "Task: 04-01-T1\nCoded-By: claude/supervisor"
    if first_kept:
        trailers += "\n" + GOOD
    commit(repo, "finish task", trailers)
    check = ("check", "--phase-dir", PHASE, "--base", base)
    assert "04-01-T1" in tool(repo, *check, code=1).stdout
    add_round(repo, coder="claude/supervisor", number=2)
    tool(repo, *check)
    ledger = folder / "coders-rounds.jsonl"
    with ledger.open("a") as out:
        out.write("\n")
    assert "line 3" in tool(repo, *check, code=2).stderr


def test_task_commit_needs_primary_ledger_in_its_phase(repo):
    base = commit(repo, "base", GOOD)
    (repo / PHASE).mkdir(parents=True)
    commit(repo, "task", GOOD + "\nTask: 04-01-T1")
    check = ("check", "--phase-dir", PHASE, "--base", base)
    assert "primary round" in tool(repo, *check, code=1).stdout
    add_round(repo, run_id="trial/codex/m", kept=False)
    assert "primary round" in tool(repo, *check, code=1).stdout
    add_round(repo)
    tool(repo, *check)
    other = repo / ".planning/phases/05-other"
    other.mkdir()
    commit(repo, "another task", GOOD + "\nTask: 05-01-T2")
    tool(repo, "round", "--phase-dir", str(other), "--task", "05-01-T2", "--coder", "codex/m",
         "--round", "1", "--outcome", "accepted", "--scope-exit", "0", "--seconds", "1", "--added", "1", "--kept")
    tool(repo, *check)


def test_models_share_one_account_and_stamp_separately(repo, local_tool, tmp_path, monkeypatch):
    import shutil

    commands = tmp_path / "commands"
    commands.mkdir()
    for name in ("qwen", "kimi"):
        fake = commands / name
        fake.write_text("#!/bin/sh\necho 1.2.3\n")
        fake.chmod(0o755)
    monkeypatch.setenv("PATH", str(commands) + os.pathsep + os.environ["PATH"])
    pool = repo / "pool.py"
    shutil.copy(ROOT / "skills/phase/process-phase/scripts/coder_pool.py", pool)
    configure(local_tool, pool_script="pool.py")
    (repo / ".devtools").mkdir()
    (repo / ".devtools/coders.toml").write_text(
        '[roles]\ncoders=["qwen/deepseek-v4-pro","qwen/qwen3.7-max","kimi/vendor/model"]\n'
        '[coders.qwen]\naccounts=[{name="private",env={PROFILE="private-value"}}]\n'
        '[parallel]\nmax_sessions_per_account=1\n')
    data = json.loads(run(repo, sys.executable, str(pool), "show", "--json").stdout)
    assert [(e["tool"], e["model"]) for e in data["coders"]["pool"]] == [
        ("qwen", "deepseek-v4-pro"), ("qwen", "qwen3.7-max"), ("kimi", "vendor/model")]
    assert data["coders"]["capacity"] == 2
    assert data["configured_coders"] == [{"tool": e["tool"], "model": e["model"]} for e in data["coders"]["pool"]]
    select = ["stamp", "--from-pool", "qwen/private"]
    tool(repo, *select, code=2, script=local_tool)
    for model in ("deepseek-v4-pro", "qwen3.7-max"):
        assert tool(repo, *select, "--pool-model", model, script=local_tool).stdout == f"Coded-By: qwen/{model}; cli=1.2.3\n"
    assert tool(repo, *select, "--pool-model", "qwen3.7-max", "--model", "stuck", script=local_tool).stdout == "Coded-By: qwen/stuck; cli=1.2.3\n"
    assert tool(repo, "stamp", "--from-pool", "kimi", script=local_tool).stdout == "Coded-By: kimi/vendor/model; cli=1.2.3\n"
    tool(repo, "stamp", "--tool", "kimi", "--model", "m", "--pool-model", "not-a-selector", code=2, script=local_tool)


@pytest.mark.parametrize("candidate", ["qwen/", "qwen/@unusable", "qwen/a b"])
def test_explicit_pool_model_is_stampable(repo, candidate):
    (repo / ".devtools").mkdir()
    (repo / ".devtools/coders.toml").write_text(f'[roles]\ncoders=["{candidate}"]\n')
    result = run(repo, sys.executable, str(ROOT / "skills/phase/process-phase/scripts/coder_pool.py"), "show")
    assert result.returncode == 1 and "tool/model" in result.stderr


@pytest.fixture
def trial_project(repo, local_tool, tmp_path, monkeypatch):
    import shutil

    commands = tmp_path / "bin"
    commands.mkdir()
    fake = commands / "qwen"
    fake.write_text(
        "#!" + sys.executable + "\n" +
        "import os,sys,time\nfrom pathlib import Path\n"
        "brief=sys.stdin.read()\nassert brief.startswith('Implement the fixture.')\n"
        "mode=os.getenv('TRIAL_MODE','ok')\n"
        "if mode=='exit': sys.exit(9)\n"
        "if mode=='timeout': time.sleep(10)\n"
        "if mode=='scope': Path('outside').write_text('refuse')\n"
        "ok = mode not in ('test','retry') or (mode=='retry' and 'MEASURED FAILURE' in brief)\n"
        "Path('answer').write_text('yes' if ok else 'no')\n")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", str(commands) + os.pathsep + os.environ["PATH"])
    (repo / PHASE).mkdir(parents=True)
    (repo / ".devtools").mkdir()
    shutil.copy(ROOT / "skills/phase/process-phase/scripts/coder_pool.py", repo / "pool.py")
    shutil.copy(ROOT / "skills/phase/process-phase/scripts/codex_gate.py", repo / "gate.py")
    configure(local_tool, pool_script="pool.py", scope_script="gate.py")
    (repo / "brief").write_text("Implement the fixture.\n")
    (repo / "verify.py").write_text("from pathlib import Path\nassert Path('answer').read_text() == 'yes', 'MEASURED FAILURE'\n")
    git(repo, "add", "--", "brief", "verify.py")
    commit(repo, "base", GOOD)
    return local_tool


def trial_config(repo, every=1, cap=3, models=("m",), local=True):
    dest = repo / ".devtools" / ("coders.local.toml" if local else "coders.toml")
    dest.write_text('[trials]\ncoders=' + json.dumps(["qwen/" + m for m in models]) +
                    f'\nevery={every}\nmax_runs_per_phase={cap}\n')


def trial_args(task="04-01-T1", coder="qwen/m", primary="codex", timeout=10):
    return ["trial", "--phase-dir", PHASE, "--task", task, "--primary", primary, "--coder", coder,
            "--base", "HEAD", "--brief", "brief", "--command", json.dumps(["qwen", "-m", "{model}"]),
            "--test", json.dumps([sys.executable, "-B", "verify.py"]), "--allow", "answer",
            "--max-added", "10", "--timeout", str(timeout)]


def test_trial_selection_and_local_consent(repo, trial_project):
    args = ["trial", "--phase-dir", PHASE, "--primary", "codex", "--task", "04-01-T1"]
    for config in ("missing", "roles-only", "team-only"):
        if config == "roles-only":
            (repo / ".devtools/coders.local.toml").write_text('[roles]\ncoders=["codex"]\n')
        if config == "team-only":
            trial_config(repo, local=False)
        assert json.loads(tool(repo, *trial_args(), script=trial_project).stdout)["selected"] == []
        assert not list((repo / PHASE).iterdir())
    trial_config(repo, every=0)
    assert not json.loads(tool(repo, *args, script=trial_project).stdout)["selected"]
    assert json.loads(tool(repo, *args, "--request", script=trial_project).stdout)["selected"]
    trial_config(repo, every=2)
    import hashlib
    for n in range(6):
        task = f"04-01-T{n}"
        preview = json.loads(tool(repo, *args[:-1], task, script=trial_project).stdout)
        assert bool(preview["selected"]) == (int.from_bytes(hashlib.sha256(task.encode()).digest(), "big") % 2 == 0)
    assert not json.loads(tool(repo, *trial_args(primary="agy"), "--request", script=trial_project).stdout)["selected"]


@pytest.mark.parametrize("mode,cli,scope,test_exit,rounds", [
    ("ok", 0, 0, 0, 1), ("exit", 9, "not run", "not run", 1),
    ("timeout", 124, "not run", "not run", 1), ("scope", 0, 1, "not run", 1),
    ("test", 0, 0, 1, 2), ("retry", 0, 0, 0, 2)])
def test_trial_evidence_and_import(repo, trial_project, monkeypatch, mode, cli, scope, test_exit, rounds):
    import hashlib
    trial_config(repo)
    monkeypatch.setenv("TRIAL_MODE", mode)
    add_round(repo)
    ledger = repo / PHASE / "coders-rounds.jsonl"
    git(repo, "add", "--", str(ledger))
    (repo/"src/a.py").write_text("primary only")
    (repo/"loose").write_text("untracked")
    before = (git(repo,"rev-parse","HEAD"),git(repo,"write-tree"),ledger.read_bytes(),
              git(repo,"worktree","list","--porcelain"),git(repo,"branch","--list"))
    result = json.loads(tool(repo, *trial_args(timeout=1 if mode=="timeout" else 10), script=trial_project).stdout)
    path = repo / result["result"]
    saved = json.loads(path.read_text())
    assert len(saved["rounds"]) == rounds
    last = saved["rounds"][-1]
    assert (last["cli_exit"], last["scope_exit"], last["test_exit"]) == (cli,scope,test_exit)
    assert set(p.name for p in path.parent.iterdir()) == {"result.json","trial.patch"}
    assert saved["patch_sha256"] == hashlib.sha256((path.parent/"trial.patch").read_bytes()).hexdigest()
    assert (git(repo,"rev-parse","HEAD"),git(repo,"write-tree"),ledger.read_bytes(),
            git(repo,"worktree","list","--porcelain"),git(repo,"branch","--list")) == before
    assert (repo/"src/a.py").read_text() == "primary only" and (repo/"loose").read_text() == "untracked"
    for _ in range(2):
        tool(repo,"trial","--phase-dir",PHASE,"--import-result",str(path),script=trial_project)
    report=json.loads(tool(repo,"report","--json",script=trial_project).stdout)
    assert report["rounds"]["rounds"] == 1
    row, = report["trials"]
    assert row["runs"] == 1 and row["success"]["numerator"] == int(test_exit == 0)
    assert row["paired_primary_added"] == 7
    (path.parent/"trial.patch").write_text("corrupt")
    tool(repo,"trial","--phase-dir",PHASE,"--import-result",str(path),code=2,script=trial_project)


def test_trial_concurrent_cap(repo, trial_project):
    models = ["m" + str(n) for n in range(5)]
    trial_config(repo, models=models, cap=3)
    procs = [subprocess.Popen([sys.executable, str(trial_project), *trial_args(task="04-T"+str(i),coder="qwen/"+m)],
                             cwd=repo, stdout=subprocess.PIPE, stderr=subprocess.PIPE) for i,m in enumerate(models)]
    for p in procs:
        out, err = p.communicate(timeout=45)
        assert p.returncode == 0, (out,err)
    assert len(list((repo/PHASE).rglob("result.json"))) == 3


def test_trial_test_not_started_and_local_authority(repo, trial_project):
    trial_config(repo)
    args = trial_args()
    args[args.index("--test") + 1] = '["missing-fixture-command"]'
    reply = json.loads(tool(repo, *args, script=trial_project).stdout)
    saved = json.loads((repo / reply["result"]).read_text())
    row, = saved["rounds"]
    assert (row["scope_exit"],row["test_exit"],row["outcome"]) == (0, "not run", "test-not-run")
    tool(repo,"trial","--phase-dir",PHASE,"--import-result",reply["result"],script=trial_project)
    git(repo,"add","--",".devtools/coders.local.toml")
    check = tool(repo, *trial_args(task="04-01-T2"), code=2, script=trial_project)
    assert "pool.py exited" in check.stderr


def test_trial_commits_remain_private(repo, trial_project, monkeypatch):
    import shutil
    trial_config(repo)
    fake = Path(shutil.which("qwen"))
    fake.write_text(fake.read_text() +
        "\nimport subprocess\nsubprocess.run(['git','switch','-qc','trial-only'],check=True)\n"
        "subprocess.run(['git','add','answer'],check=True)\n"
        "subprocess.run(['git','-c','user.name=Fixture','-c','user.email=test@example.invalid','commit','-qm','trial'],check=True)\n")
    head = git(repo,"rev-parse","HEAD")
    branches = git(repo,"branch","--list")
    reply = json.loads(tool(repo,*trial_args(),script=trial_project).stdout)
    result = json.loads((repo/reply["result"]).read_text())
    assert result["rounds"][0]["test_exit"] == 0
    assert git(repo,"rev-parse","HEAD") == head and git(repo,"branch","--list") == branches
    assert b"new file" in (repo/reply["result"]).with_name("trial.patch").read_bytes()


def test_trial_retry_excludes_test_side_effects(repo, trial_project, monkeypatch):
    trial_config(repo)
    monkeypatch.setenv("TRIAL_MODE","retry")
    args=trial_args()
    args[args.index("--test")+1]=json.dumps([sys.executable,"-c",
        "from pathlib import Path; Path('test-output').write_text('scratch'); exec(Path('verify.py').read_text())"])
    reply=json.loads(tool(repo,*args,script=trial_project).stdout)
    path=repo/reply["result"]
    assert json.loads(path.read_text())["rounds"][-1]["outcome"] == "accepted"
    assert b"test-output" not in path.with_name("trial.patch").read_bytes()


@pytest.mark.skipif(os.name=="nt", reason="POSIX signal and process group")
@pytest.mark.parametrize("signum", [2, 15])
def test_trial_interrupt_stops_child(repo, trial_project, monkeypatch, tmp_path, signum):
    import signal
    import shutil
    import time
    trial_config(repo)
    fake=Path(shutil.which("qwen"))
    marker=tmp_path/"running.json"
    fake.write_text("#!"+sys.executable+"\nimport os,time,json\nfrom pathlib import Path\n"+
                    f"Path({str(marker)!r}).write_text(json.dumps([os.getpid(),os.getcwd()]))\ntime.sleep(30)\n")
    # A non-interactive shell may launch background jobs with SIGINT ignored.
    command = [sys.executable, str(trial_project), *trial_args(timeout=60)]
    proc = subprocess.Popen(
        ["sh", "-c", 'trap "" INT; exec "$@"', "ci-job", *command], cwd=repo,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    pid = None
    try:
        for _ in range(200):
            if marker.exists(): break
            time.sleep(.05)
        pid,tree=json.loads(marker.read_text())
        proc.send_signal(signum)
        assert proc.wait(timeout=10) != 0
        with pytest.raises(ProcessLookupError):
            os.kill(pid,0)
        assert not Path(tree).exists()
    finally:
        if pid:
            try: os.kill(pid,signal.SIGKILL)
            except ProcessLookupError: pass
        if proc.poll() is None:
            proc.kill(); proc.wait()


def test_trial_success_denominator_excludes_unmeasured(repo,trial_project):
    trial_config(repo)
    add_round(repo,task="04-T0",coder="qwen/m",run_id="trial/qwen/m",kept=False)
    before=json.loads(tool(repo,"report","--json",script=trial_project).stdout)["trials"][0]
    assert before["success"] == {"numerator":0,"denominator":0,"rate":None}
    reply=json.loads(tool(repo,*trial_args(),script=trial_project).stdout)
    tool(repo,"trial","--phase-dir",PHASE,"--import-result",reply["result"],script=trial_project)
    after=json.loads(tool(repo,"report","--json",script=trial_project).stdout)["trials"][0]
    assert after["runs"] == 2 and after["success"] == {"numerator":1,"denominator":1,"rate":1.0}


@pytest.mark.parametrize("status", [1,2])
def test_trial_scope_gate_error_is_not_a_refusal(repo,trial_project,status):
    trial_config(repo)
    (repo/"gate.py").write_text(f"raise SystemExit({status})\n")
    reply=json.loads(tool(repo,*trial_args(),script=trial_project).stdout)
    row,=json.loads((repo/reply["result"]).read_text())["rounds"]
    assert (row["scope_exit"],row["test_exit"],row["outcome"]) == (status,"not run","scope-error")
    tool(repo,"trial","--phase-dir",PHASE,"--import-result",reply["result"],script=trial_project)


def test_agy_stamps_new_work_and_preserves_historical_credit(repo):
    commit(repo, "historical", "Coded-By: gemini/old")
    assert json.loads(tool(repo, "who", "--json").stdout)[0]["coder"] == "gemini/old"
    tool(repo, "check", "--all")
    tool(repo, "stamp", "--tool", "gemini", "--model", "old", code=2)
    result = tool(repo, "stamp", "--tool", "agy", "--model", "gemini-4-neon-high", "--cli-version", "1.5.29")
    assert result.stdout.strip() == "Coded-By: agy/gemini-4-neon-high; cli=1.5.29"


def test_retired_round_is_readable_but_cannot_be_written(repo, local_tool):
    commit(repo, "base", GOOD)
    (repo / PHASE).mkdir(parents=True)
    add_round(repo, coder="agy/current")
    ledger = repo / PHASE / "coders-rounds.jsonl"
    ledger.write_text(ledger.read_text().replace("agy/current", "gemini/old"))
    assert "gemini/old" in tool(repo, "report", "--json").stdout
    add_round(repo, coder="gemini/old", number=2, code=2)
    add_round(repo, coder="agy/current", number=2)
    configure(local_tool, tools=["agy"])
    assert "unknown tool" in tool(repo, "report", "--json", code=2, script=local_tool).stderr


@pytest.mark.parametrize("side", ["dvtp", "dvtm"])
@pytest.mark.parametrize("layout", ["split", "union"])
def test_paired_mode_pool(repo, tmp_path, side, layout, monkeypatch):
    import runpy
    from test_plugins import mode_install

    plugin = mode_install(tmp_path, side, layout)
    script = plugin / SCRIPT.relative_to(ROOT)
    api = runpy.run_path(str(script))
    control = repo / ".devtools"
    control.mkdir()
    config = control / "workflow-routing.json"
    pool = plugin / "skills/process-phase/scripts/coder_pool.py"
    assert bool(api["load_settings"](repo)["pool_script"]) == (side == "dvtp")
    config.write_text(json.dumps(dict(version=1, workflow="milestone", providers={"codex": side},
                                      delivery={"codex": "plugin", "claude": "disabled"})))
    settings = api["load_settings"](repo)
    assert not settings["pool_script"] and not settings["scope_script"]
    assert not any(row["role"] == "coder" for row in api["version_roles"](repo, None, settings))
    (repo / PHASE).mkdir(parents=True)
    trial_config(repo)
    args = ["trial", "--phase-dir", PHASE, "--primary", "codex", "--task", "04-01-T1"]
    assert json.loads(tool(repo, *args, script=script).stdout)["selected"] == []
    assert not list((repo / PHASE).iterdir())
    if pool.is_file():
        fake = tmp_path / "codex"
        fake.write_text("#!/bin/sh\nexit 1\n")
        fake.chmod(0o755)
        monkeypatch.setenv("PATH", str(tmp_path) + os.pathsep + os.environ["PATH"])
        result = tool(repo, "stamp", "--from-pool", "codex", "--model", "m", "--cli-version", "1",
                      script=script)
        assert "Coded-By: codex/m" in result.stdout
    (control / "coders_tool.settings.json").write_text('{"pool_script":"tools/pool.py"}')
    assert api["load_settings"](repo)["pool_script"] == repo / "tools/pool.py"
