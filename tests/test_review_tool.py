"""Tests for review_tool.py, the milestone workflow's review helper. Each test works in a new
project made by the sync from examples/milestone-project.devtools.toml, with fake codex,
claude and gh on PATH."""
import importlib.util
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("sync", ROOT / "devtools/sync.py")
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)
SCRIPT = ".claude/skills/process-phase/scripts/review_tool.py"

FAKE_CODEX = r'''#!/usr/bin/env python3
import json, os, sys, time
args = sys.argv[1:]
with open(os.environ["FAKE_LOG"], "a") as log:
    if args[:2] == ["login", "status"]:
        log.write(json.dumps({"tool": "codex", "argv": args}) + "\n")
        sys.exit(int(os.environ.get("FAKE_LOGIN", "0")))
    log.write(json.dumps({"tool": "codex", "argv": args, "stdin": sys.stdin.read(), "cwd": os.getcwd()}) + "\n")
time.sleep(float(os.environ.get("FAKE_SLEEP", "0")))
print("codex log line")
if os.environ.get("FAKE_REVIEW", "x"):
    with open(args[args.index("-o") + 1], "w") as out:
        out.write(os.environ.get("FAKE_REVIEW", "F1. src/app.py:1 returns the wrong total.\nVERDICT: CHANGES_REQUESTED\n"))
sys.exit(int(os.environ.get("FAKE_EXIT", "0")))
'''
FAKE_CLAUDE = r'''#!/usr/bin/env python3
import json, os, sys
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write(json.dumps({"tool": "claude", "argv": sys.argv[1:], "stdin": sys.stdin.read()}) + "\n")
print("No defects found.\nVERDICT: APPROVE")
'''
FAKE_GH = r'''#!/usr/bin/env python3
import json, os, sys
args = sys.argv[1:]
with open(os.environ["FAKE_LOG"], "a") as log:
    body = open(args[args.index("--body-file") + 1]).read() if "--body-file" in args else None
    log.write(json.dumps({"tool": "gh", "argv": args, "body": body}) + "\n")
if args[:2] == ["pr", "view"]:
    print(json.dumps({"number": 7, "url": "https://github.com/o/r/pull/7", "title": "Add totals",
                      "headRefOid": os.environ.get("FAKE_HEAD", "a" * 40), "baseRefOid": "b" * 40}))
elif args[:2] == ["pr", "diff"]:
    print("diff --git a/.env b/.env\n+TOKEN=hunter2\ndiff --git a/src/app.py b/src/app.py\n+def total(): return 2")
elif args[:2] == ["pr", "comment"]:
    print("https://github.com/o/r/pull/7#issuecomment-1")
'''


@pytest.fixture
def project(tmp_path):
    root = tmp_path / "widget"
    (root / "src").mkdir(parents=True)
    (root / "src/app.py").write_text("def total():\n    return 1\n")
    (root / ".env").write_text("TOKEN=hunter2\n")
    (root / ".gitignore").write_text(".env\n")
    (root / "notes").mkdir()
    (root / "notes/plan.md").write_text("# Plan\n\nPhase 1 adds totals.\n")
    (root / ".devtools.toml").write_text((ROOT / "examples/milestone-project.devtools.toml").read_text())
    subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
    assert sync.main(["apply", "--project", str(root)]) == 0
    with (root / "docs/components/COMPONENTS.md").open("a") as catalog:
        catalog.write("\n### app.total\n- does: Compute the total\n- verbs: total\n"
                      "- status: canonical\n- modules: src/app.py\n")
    subprocess.run([sys.executable, "scripts/components_index.py", "write"], cwd=root, check=True)
    commit(root, "start")
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name, text in (("codex", FAKE_CODEX), ("claude", FAKE_CLAUDE), ("gh", FAKE_GH)):
        (bin_dir / name).write_text(text)
        (bin_dir / name).chmod(0o755)
    return root


def commit(root, message):
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", message],
                   check=True)
    return subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()


def env_for(root, harness="claude", **extra):
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE" and not k.startswith("CODEX_")}
    env["PATH"] = "%s%s%s" % (root.parent / "bin", os.pathsep, env["PATH"])
    env["FAKE_LOG"] = str(root.parent / "calls.jsonl")
    if harness == "claude":
        env["CLAUDECODE"] = "1"
    elif harness == "codex":
        env["CODEX_SANDBOX"] = "seatbelt"
    env.update(extra)
    return env


def review(root, *args, harness="claude", typed="", **extra):
    """Run the tool; ``typed`` is what its own stdin carries, which a reviewer must never read."""
    proc = subprocess.run([sys.executable, SCRIPT, *args], cwd=root, capture_output=True, text=True,
                          env=env_for(root, harness, **extra), input=typed)
    return proc.returncode, proc.stdout + proc.stderr


def calls(root):
    path = root.parent / "calls.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines()] if path.is_file() else []


def plan_brief(root, name="reviews/plan-r1"):
    return review(root, "brief", name, "--subject", "plan", "--question",
                  "Can every phase of this plan be implemented and tested as written?",
                  "--file", "notes/plan.md", "--claim", "Phase 1 needs no new dependency.")


def sha(path):
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fill(root, round_dir, *rows):
    ledger = root / round_dir / "FINDINGS.md"
    ledger.write_text(ledger.read_text() + "".join("| " + " | ".join(row) + " |\n" for row in rows))


def test_the_brief_lists_each_file_with_its_digest_and_forbids_credentials(project):
    code, out = plan_brief(project)
    assert code == 0, out
    brief = (project / "reviews/plan-r1/BRIEF.md").read_text()
    assert "Can every phase of this plan be implemented and tested as written?" in brief
    assert "| `notes/plan.md` | `%s` |" % sha(project / "notes/plan.md") in brief
    assert "- C1. Phase 1 needs no new dependency." in brief
    assert "Do not open `.env` files" in brief
    assert "VERDICT: APPROVE" in brief
    data = json.loads((project / "reviews/plan-r1/brief.json").read_text())
    assert data["files"] == [{"path": "notes/plan.md", "sha256": sha(project / "notes/plan.md")}]
    assert "| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |" in (
        project / "reviews/plan-r1/FINDINGS.md").read_text()


def test_a_named_credential_file_is_refused_and_a_round_is_never_rewritten(project):
    code, out = review(project, "brief", "reviews/x", "--subject", "plan", "--question", "q", "--file", ".env")
    assert code == 2 and "looks like a credential file" in out
    assert not (project / "reviews/x").exists()
    assert plan_brief(project)[0] == 0
    code, out = plan_brief(project)
    assert code == 2 and "never rewritten" in out


def test_a_phase_brief_carries_the_diff_and_new_files_but_no_credential(project):
    base = subprocess.run(["git", "-C", str(project), "rev-parse", "HEAD"], capture_output=True,
                          text=True).stdout.strip()
    (project / "src/app.py").write_text("def total():\n    return 2\n")
    (project / "src/new.py").write_text("X = 1\n")
    (project / "config").mkdir()
    (project / "config/secrets.json").write_text('{"key": "hunter2"}\n')
    code, out = review(project, "brief", "reviews/p1-r1", "--subject", "phase", "--base", base,
                       "--question", "Does phase 1 meet its criteria?")
    assert code == 0, out
    assert "left out: config/secrets.json" in out
    data = json.loads((project / "reviews/p1-r1/brief.json").read_text())
    assert [f["path"] for f in data["files"]] == ["reviews/p1-r1/diff.patch", "src/app.py", "src/new.py"]
    assert data["left_out"] == ["config/secrets.json"]
    diff = (project / "reviews/p1-r1/diff.patch").read_text()
    assert "+    return 2" in diff and "hunter2" not in diff
    brief = (project / "reviews/p1-r1/BRIEF.md").read_text()
    assert "new: src/new.py" in brief and "with uncommitted changes" in brief
    assert "hunter2" not in brief


FITTED_CHECK = "## A standing check: code fitted to its examples"


def test_a_diff_brief_tells_the_reviewer_to_look_for_code_fitted_to_its_examples(project):
    base = subprocess.run(["git", "-C", str(project), "rev-parse", "HEAD"], capture_output=True,
                          text=True).stdout.strip()
    (project / "src/app.py").write_text("def total():\n    return 2\n")
    assert review(project, "brief", "reviews/p1-r1", "--subject", "phase", "--base", base,
                  "--question", "Does phase 1 meet its criteria?")[0] == 0
    assert review(project, "brief", "reviews/pr7", "--subject", "pr", "--pr", "7",
                  "--question", "Does this PR do what its description says?")[0] == 0
    for name in ("reviews/p1-r1", "reviews/pr7"):
        brief = (project / name / "BRIEF.md").read_text()
        # One line, so that where the brief wraps its lines is not part of the test.
        check = " ".join(brief[brief.index(FITTED_CHECK):brief.index("## Rules")].split())
        # What to look for, that a pattern over a flat token is not a finding, and that a
        # finding needs an input the tests lack together with the wrong result.
        assert "a parser or an existing reader in this repository already reads" in check
        assert "A regular expression is not a finding in itself" in check
        assert "build a legal input that the tests and fixtures lack" in check
        assert "what the code returned and what it should have returned" in check
        assert "A suspicion with no breaking input is style" in check
        # After what to read and before the rules, so it is not read as one of the author's claims.
        assert brief.index("## What to read") < brief.index(FITTED_CHECK)


def test_a_brief_with_no_diff_subject_carries_no_check_for_fitted_code(project):
    assert plan_brief(project)[0] == 0
    for subject in ("spec", "close"):
        assert review(project, "brief", "reviews/%s-r1" % subject, "--subject", subject,
                      "--question", "q", "--file", "notes/plan.md")[0] == 0
    for name in ("plan-r1", "spec-r1", "close-r1"):
        brief = (project / "reviews" / name / "BRIEF.md").read_text()
        assert "fitted to its examples" not in brief and "regular expression" not in brief
        assert "## Rules" in brief


def test_run_starts_codex_read_only_with_stdin_closed_and_keeps_the_review(project):
    plan_brief(project)
    code, out = review(project, "run", "reviews/plan-r1", "--wait", typed="the owner's answer\n")
    assert code == 0, out
    [call] = [c for c in calls(project) if c["argv"][:1] != ["login"]]
    assert call["tool"] == "codex" and call["stdin"] == "" and Path(call["cwd"]).resolve() == project.resolve()
    assert call["argv"][:2] == ["exec", "--ephemeral"]
    assert ["--sandbox", "read-only"] == call["argv"][call["argv"].index("--sandbox"):][:2]
    assert 'model_reasoning_effort="high"' in call["argv"]
    assert call["argv"][-1] == "Read %s/BRIEF.md and follow it." % (project / "reviews/plan-r1").resolve()
    run = json.loads((project / "reviews/plan-r1/run.json").read_text())
    assert run["state"] == "done" and run["exit"] == 0 and run["reviewer"] == "codex"
    assert run["brief_sha256"] == sha(project / "reviews/plan-r1/BRIEF.md")
    assert run["review_sha256"] == sha(project / "reviews/plan-r1/review.md")
    assert "{dir}" in " ".join(run["argv"]) and str(project) not in json.dumps(run)
    assert "codex log line" in (project / "reviews/plan-r1/review.log").read_text()
    code, out = review(project, "run", "reviews/plan-r1")
    assert code == 2 and "a new round is a new brief" in out


def test_under_codex_the_reviewer_is_claude_in_plan_mode_and_auto_needs_a_harness(project):
    plan_brief(project)
    code, out = review(project, "run", "reviews/plan-r1", "--dry-run", harness=None)
    assert code == 2 and "pass --reviewer" in out
    code, out = review(project, "run", "reviews/plan-r1", "--wait", harness="codex", typed="y\n")
    assert code == 0, out
    [call] = calls(project)
    assert call["tool"] == "claude" and call["stdin"] == ""
    assert call["argv"][:6] == ["-p", "--model", "opus", "--permission-mode", "plan", "--add-dir"]
    folder = (project / "reviews/plan-r1").resolve()
    assert call["argv"][6:] == [str(folder), "--", f"Read {folder}/BRIEF.md and follow it."]
    assert (project / "reviews/plan-r1/review.md").read_text() == "No defects found.\nVERDICT: APPROVE\n"


def test_run_refuses_bytes_that_changed_after_the_brief_and_a_codex_that_is_not_logged_in(project):
    plan_brief(project)
    code, out = review(project, "run", "reviews/plan-r1", "--wait", FAKE_LOGIN="1")
    assert code == 1 and "codex login status exited 1" in out and "nothing was launched" in out
    (project / "notes/plan.md").write_text("# Plan\n\nPhase 1 adds totals and averages.\n")
    code, out = review(project, "run", "reviews/plan-r1", "--wait")
    assert code == 1 and "changed since the brief: notes/plan.md" in out
    assert [c["argv"] for c in calls(project)] == [["login", "status"]]
    assert not (project / "reviews/plan-r1/run.json").exists()


def test_run_in_the_background_returns_at_once_and_status_follows_it(project):
    plan_brief(project)
    started = time.monotonic()
    code, out = review(project, "run", "reviews/plan-r1", FAKE_SLEEP="2")
    assert code == 0 and "in the background" in out and time.monotonic() - started < 2
    code, out = review(project, "status", "reviews")
    assert code == 1 and ("running" in out or "starting" in out), out
    deadline = time.monotonic() + 20
    while json.loads((project / "reviews/plan-r1/run.json").read_text())["state"] != "done":
        assert time.monotonic() < deadline, "the background review never finished"
        time.sleep(0.2)
    code, out = review(project, "status", "reviews")
    assert "reviews/plan-r1: plan review by codex (codex default), done, 0 finding(s)" in out
    assert "the ledger has no rows" in out and code == 1


def test_a_failed_or_empty_review_is_recorded_as_failed(project):
    plan_brief(project)
    plan_brief(project, "reviews/plan-r2")
    assert review(project, "run", "reviews/plan-r1", "--wait", FAKE_EXIT="3")[0] == 1
    assert review(project, "run", "reviews/plan-r2", "--wait", FAKE_REVIEW="")[0] == 1
    code, out = review(project, "status", "reviews")
    assert code == 1
    assert "the review failed (exit 3)" in out
    assert "the review failed (the reviewer exited 0 and wrote no review)" in out
    assert "unreviewed: notes/plan.md (reviews/plan-r2 has no finished review)" in out


def test_the_ledger_needs_every_cell_and_a_fixed_finding_needs_reproduction_and_a_commit(project):
    plan_brief(project)
    review(project, "run", "reviews/plan-r1", "--wait")
    fill(project, "reviews/plan-r1",
         ["F1", "wrong total", "", "blocking", "fixed", "", ""],
         ["F2", "typo", "no", "completeness", "fixed", "abc123", ""],
         ["F3", "race", "yes", "severe", "deferred", "", ""],
         ["F4", "unclear", "yes", "hardening", "open", "", ""])
    code, out = review(project, "status", "reviews/plan-r1")
    assert code == 1
    assert "F1: fill Reproduced" in out
    assert "F2: fixed, but not reproduced" in out and "F2: Repaired at 'abc123' is not a commit or tag here" in out
    assert "F3: Class is one of blocking, hardening, completeness, not 'severe'" in out
    assert "F3: deferred, with no target in Notes" in out
    assert "F4: still open" in out


def test_a_repair_is_unreviewed_until_a_later_round_reads_its_bytes(project):
    plan_brief(project)
    review(project, "run", "reviews/plan-r1", "--wait")
    (project / "notes/plan.md").write_text("# Plan\n\nPhase 1 adds totals, with a test.\n")
    repaired = commit(project, "repair F1")
    fill(project, "reviews/plan-r1", ["F1", "no test", "yes", "blocking", "fixed", repaired[:12], "test_total"])
    code, out = review(project, "status", "reviews")
    assert code == 1
    assert "unreviewed: notes/plan.md (changed since reviews/plan-r1 read %s)" % (
        json.loads((project / "reviews/plan-r1/brief.json").read_text())["files"][0]["sha256"][:12]) in out
    assert "problem" not in out
    plan_brief(project, "reviews/plan-r2")
    review(project, "run", "reviews/plan-r2", "--wait", FAKE_REVIEW="Nothing found.\nVERDICT: APPROVE\n")
    ledger = project / "reviews/plan-r2/FINDINGS.md"
    ledger.write_text(ledger.read_text() + "\nNo findings.\n")
    code, out = review(project, "status", "reviews", "--format", "json")
    data = json.loads(out)
    assert code == 0 and data["ok"], out
    assert data["coverage"] == [{"path": "notes/plan.md", "state": "reviewed", "round": "reviews/plan-r2"}]


def test_a_pr_review_reads_the_diff_at_its_head_and_posts_only_with_yes(project):
    code, out = review(project, "brief", "reviews/pr7", "--subject", "pr", "--pr", "7", "--question",
                       "Does this PR do what its description says, and nothing else?")
    assert code == 0, out
    assert "left out: .env" in out
    brief = (project / "reviews/pr7/BRIEF.md").read_text()
    assert "at head `%s`" % ("a" * 40) in brief and "not in your checkout" in brief
    assert "hunter2" not in (project / "reviews/pr7/diff.patch").read_text()
    code, out = review(project, "post", "reviews/pr7")
    assert code == 2 and "no finished review" in out
    review(project, "run", "reviews/pr7", "--wait")
    fill(project, "reviews/pr7", ["F1", "wrong total", "yes", "blocking", "deferred", "", "phase 2"])
    code, out = review(project, "post", "reviews/pr7", FAKE_HEAD="c" * 40)
    assert code == 0 and "not posted" in out
    assert "The PR head is now `%s`. This review did not read it." % ("c" * 40) in out
    assert not any(c["argv"][:2] == ["pr", "comment"] for c in calls(project))
    code, out = review(project, "post", "reviews/pr7", "--yes")
    assert code == 0 and "posted: https://github.com/o/r/pull/7#issuecomment-1" in out
    [posted] = [c for c in calls(project) if c["argv"][:2] == ["pr", "comment"]]
    assert posted["argv"][2] == "7"
    assert "returns the wrong total" in posted["body"] and "| F1 | wrong total |" in posted["body"]
    assert "PR head is now" not in posted["body"]
    code, out = review(project, "post", "reviews/pr7", "--yes")
    assert code == 2 and "already posted" in out


def test_sanitize_replaces_this_machines_paths_and_says_so(project):
    plan_brief(project)
    home = str(Path.home())
    review(project, "run", "reviews/plan-r1", "--wait",
           FAKE_REVIEW="F1. %s/notes/plan.md:3 and %s/.codex are named.\n" % (project, home))
    code, out = review(project, "status", "reviews/plan-r1")
    assert "names this machine's home folder" in out
    code, out = review(project, "sanitize", "reviews/plan-r1")
    assert code == 0 and "review.md: replaced 2 absolute path(s)" in out
    text = (project / "reviews/plan-r1/review.md").read_text()
    assert text.startswith("<!-- Edited by review_tool.py sanitize")
    assert "F1. <repo>/notes/plan.md:3 and <home>/.codex are named." in text and home not in text


def test_settings_choose_the_model_and_an_unknown_setting_is_an_error(project):
    plan_brief(project)
    settings = project / ".claude/skills/process-phase/scripts/review_tool.settings.json"
    assert json.loads(settings.read_text())["reviewer"] == "auto"
    settings.write_text(json.dumps({"codex_model": "gpt-x", "codex_effort": "xhigh"}))
    code, out = review(project, "run", "reviews/plan-r1", "--dry-run")
    assert code == 0
    assert "codex exec --ephemeral -m gpt-x -c 'model_reasoning_effort=\"xhigh\"' --sandbox read-only" in out
    assert "-o reviews/plan-r1/review.md 'Read reviews/plan-r1/BRIEF.md and follow it.'" in out
    settings.write_text(json.dumps({"reviewr": "codex"}))
    code, out = review(project, "run", "reviews/plan-r1", "--dry-run")
    assert code == 2 and "unknown setting(s): reviewr" in out, "a settings file it cannot use: the command could not run"
    settings.write_text("{")
    code, out = review(project, "status", "reviews")
    assert code == 2 and "review_tool.settings.json: not valid JSON" in out and "Traceback" not in out, out
    settings.write_text(json.dumps({"codex_model": 7}))
    code, out = review(project, "status", "reviews")
    assert code == 2 and "codex_model must be a string" in out and "Traceback" not in out, out


# Regression tests for the findings of the first review of this helper (F1 to F6).

def test_f1_a_credential_file_renamed_away_is_still_left_out_of_the_diff(project):
    lines = ['  "setting_%d": %d,' % (i, i) for i in range(12)]
    (project / "auth.json").write_text("{\n" + "\n".join(lines) + '\n  "token": "hunter2"\n}\n')
    base = commit(project, "add auth")
    subprocess.run(["git", "-C", str(project), "mv", "auth.json", "config.json"], check=True)
    (project / "config.json").write_text("{\n" + "\n".join(lines) + '\n  "token": "hunter3"\n}\n')
    assert "rename from auth.json" in subprocess.run(["git", "-C", str(project), "diff", base], capture_output=True,
                                                    text=True).stdout
    code, out = review(project, "brief", "reviews/p-r1", "--subject", "phase", "--base", base, "--question", "q")
    assert code == 0, out
    diff = (project / "reviews/p-r1/diff.patch").read_text()
    assert "hunter2" not in diff and "left out: auth.json" in out


def test_f2_a_pr_that_moves_while_the_brief_is_written_is_refused(project):
    flip = project.parent / "flip"
    gh = project.parent / "bin/gh"
    gh.write_text(gh.read_text().replace(
        '"headRefOid": os.environ.get("FAKE_HEAD", "a" * 40)',
        '"headRefOid": ("c" * 40 if os.path.exists(%r) else "a" * 40)' % str(flip)).replace(
        'elif args[:2] == ["pr", "diff"]:', 'elif args[:2] == ["pr", "diff"]:\n    open(%r, "w").close()' % str(flip)))
    code, out = review(project, "brief", "reviews/pr7", "--subject", "pr", "--pr", "7", "--question", "q")
    assert code == 2 and "moved while" in out
    assert not (project / "reviews/pr7").exists()


def test_f3_a_changed_file_stops_the_run_before_any_command(project):
    plan_brief(project)
    (project / "notes/plan.md").write_text("changed\n")
    code, out = review(project, "run", "reviews/plan-r1", "--wait")
    assert code == 1 and calls(project) == []


def test_f3_the_watcher_checks_the_bytes_again_before_it_starts_the_reviewer(project):
    plan_brief(project)
    out_dir = project / "reviews/plan-r1"
    run = {"state": "starting", "reviewer": "codex", "argv": ["codex", "exec", "-o", "{dir}/review.md", "x"],
           "stdout": "review.log", "timeout_minutes": 1, "brief_sha256": sha(out_dir / "BRIEF.md")}
    (out_dir / "run.json").write_text(json.dumps(run))
    (project / "notes/plan.md").write_text("changed after run checked it\n")
    code, out = review(project, "_watch", str(out_dir))
    assert code == 1 and calls(project) == []
    run = json.loads((out_dir / "run.json").read_text())
    assert run["state"] == "failed" and "changed since the brief: notes/plan.md" in run["note"]


def test_f4_an_unfinished_round_fails_status_even_with_nothing_to_cover(project):
    review(project, "brief", "reviews/pr7", "--subject", "pr", "--pr", "7", "--question", "q")
    code, out = review(project, "status", "reviews/pr7")
    assert code == 1 and "problem: not run yet" in out


def test_f5_coverage_does_not_depend_on_the_order_rounds_are_named(project):
    plan_brief(project, "reviews/a")
    plan_brief(project, "reviews/b")
    review(project, "run", "reviews/a", "--wait")
    review(project, "run", "reviews/b", "--wait", FAKE_EXIT="3")
    for name in ("a", "b"):
        path = project / "reviews" / name / "brief.json"
        data = json.loads(path.read_text())
        data["created"] = "2026-01-01T00:00:00+00:00"
        path.write_text(json.dumps(data))
    first = review(project, "status", "reviews/a", "reviews/b", "--format", "json")[1]
    second = review(project, "status", "reviews/b", "reviews/a", "--format", "json")[1]
    assert json.loads(first)["coverage"] == json.loads(second)["coverage"]
    assert json.loads(first)["coverage"][0]["state"] == "unreviewed"


def test_f6_a_fixed_finding_names_its_regression_test(project):
    plan_brief(project)
    review(project, "run", "reviews/plan-r1", "--wait")
    fill(project, "reviews/plan-r1", ["F1", "wrong total", "yes", "blocking", "fixed", "HEAD", ""])
    code, out = review(project, "status", "reviews/plan-r1")
    assert "F1: fixed, with no regression test in Notes" in out


# Regression tests for the second round's findings (R2-F1 to R2-F5).

def test_r2_f1_a_credential_diff_is_left_out_under_any_diff_prefix_setting(project):
    base = subprocess.run(["git", "-C", str(project), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    (project / ".gitignore").write_text("")
    (project / ".env").write_text("TOKEN=hunter2\n")
    base = commit(project, "track .env")
    (project / ".env").write_text("TOKEN=hunter3\n")
    subprocess.run(["git", "-C", str(project), "config", "diff.noprefix", "true"], check=True)
    code, out = review(project, "brief", "reviews/p-r1", "--subject", "phase", "--base", base, "--question", "q")
    assert code == 0, out
    assert "hunter" not in (project / "reviews/p-r1/diff.patch").read_text() and "left out: .env" in out


def test_r2_f2_the_new_name_of_a_renamed_credential_file_is_not_listed(project):
    lines = ['  "setting_%d": %d,' % (i, i) for i in range(12)]
    (project / "auth.json").write_text("{\n" + "\n".join(lines) + '\n  "token": "hunter2"\n}\n')
    base = commit(project, "add auth")
    subprocess.run(["git", "-C", str(project), "mv", "auth.json", "config.json"], check=True)
    code, out = review(project, "brief", "reviews/p-r1", "--subject", "phase", "--base", base, "--question", "q")
    assert code == 0, out
    data = json.loads((project / "reviews/p-r1/brief.json").read_text())
    assert "config.json" not in [f["path"] for f in data["files"]] and "config.json" in data["left_out"]


def test_r2_f3_a_rounds_own_diff_that_changed_fails_status(project):
    review(project, "brief", "reviews/pr7", "--subject", "pr", "--pr", "7", "--question", "q")
    review(project, "run", "reviews/pr7", "--wait")
    ledger = project / "reviews/pr7/FINDINGS.md"
    ledger.write_text(ledger.read_text() + "\nNo findings.\n")
    assert review(project, "status", "reviews/pr7")[0] == 0
    (project / "reviews/pr7/diff.patch").write_text("edited\n")
    code, out = review(project, "status", "reviews/pr7")
    assert code == 1 and "problem: changed since the brief: reviews/pr7/diff.patch" in out


def test_r2_f4_a_removed_line_that_reads_like_a_file_name_keeps_its_diff(project):
    (project / "notes/guide.md").write_text("Never commit\n-- a/.env\nfiles.\n")
    base = commit(project, "guide")
    (project / "notes/guide.md").write_text("Never commit\nfiles.\n")
    code, out = review(project, "brief", "reviews/p-r1", "--subject", "phase", "--base", base, "--question", "q")
    assert code == 0, out
    assert "notes/guide.md" in (project / "reviews/p-r1/diff.patch").read_text() and "left out" not in out


def test_r2_f5_a_ledger_row_after_a_blank_line_is_still_read(project):
    plan_brief(project)
    review(project, "run", "reviews/plan-r1", "--wait")
    ledger = project / "reviews/plan-r1/FINDINGS.md"
    ledger.write_text(ledger.read_text() + "| F1 | a | yes | completeness | rejected | | style only |\n\n"
                      "| F2 | b | yes | blocking | open | | |\n")
    code, out = review(project, "status", "reviews/plan-r1")
    assert code == 1 and "F2: still open" in out and "2 finding(s)" in out


# Regression tests for the third round's findings (R3-F1 to R3-F7).

def renamed_credential(project, new_name):
    lines = ['  "setting_%d": %d,' % (i, i) for i in range(12)]
    (project / "auth.json").write_text("{\n" + "\n".join(lines) + '\n  "token": "hunter2"\n}\n')
    base = commit(project, "add auth")
    (project / new_name).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "-C", str(project), "mv", "auth.json", new_name], check=True)
    return base


def test_r3_f1_rename_detection_turned_off_still_leaves_the_credential_out(project):
    base = renamed_credential(project, "config.json")
    subprocess.run(["git", "-C", str(project), "config", "diff.renames", "false"], check=True)
    code, out = review(project, "brief", "reviews/p-r1", "--subject", "phase", "--base", base, "--question", "q")
    assert code == 0, out
    data = json.loads((project / "reviews/p-r1/brief.json").read_text())
    assert "hunter2" not in (project / "reviews/p-r1/diff.patch").read_text()
    assert "config.json" not in [f["path"] for f in data["files"]]


@pytest.mark.parametrize("new_name", ["dir with space/con\tfig.json", "configé.json"])
def test_r3_f2_quoted_paths_are_read_as_git_means_them(project, new_name):
    base = renamed_credential(project, new_name)
    code, out = review(project, "brief", "reviews/p-r1", "--subject", "phase", "--base", base, "--question", "q")
    assert code == 0, out
    data = json.loads((project / "reviews/p-r1/brief.json").read_text())
    assert "hunter2" not in (project / "reviews/p-r1/diff.patch").read_text()
    assert new_name not in [f["path"] for f in data["files"]] and new_name in data["left_out"]


def test_r3_f2_a_quoted_pr_diff_header_is_unquoted():
    spec = importlib.util.spec_from_file_location("review_tool", ROOT / "skills/milestone/process-phase/scripts/review_tool.py")
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    diff = ('diff --git "a/sub\\tdir/.env" "b/sub\\tdir/.env"\n--- "a/sub\\tdir/.env"\n+++ "b/sub\\tdir/.env"\n'
            '@@ -1 +1 @@\n-A=1\n+A=2\ndiff --git a/ok.py b/ok.py\n@@ -1 +1 @@\n-x\n+y\n')
    kept, dropped = tool.without_secrets(diff)
    assert dropped == ["sub\tdir/.env"] and "A=2" not in kept and "ok.py" in kept


def ledger_round(project):
    plan_brief(project)
    review(project, "run", "reviews/plan-r1", "--wait")
    return project / "reviews/plan-r1/FINDINGS.md"


def test_r3_f3_a_row_without_its_leading_pipe_is_still_read(project):
    ledger = ledger_round(project)
    ledger.write_text(ledger.read_text() + "| F1 | a | yes | completeness | rejected | | style only |\n"
                      "F2 | b | yes | blocking | open | | |\n")
    code, out = review(project, "status", "reviews/plan-r1")
    assert code == 1 and "F2: still open" in out


def test_r3_f4_a_later_table_is_not_read_as_findings(project):
    ledger = ledger_round(project)
    ledger.write_text(ledger.read_text() + "| F1 | a | yes | completeness | rejected | | style only |\n\n"
                      "## Evidence\n\n| Command | Exit |\n|---|---|\n| pytest | 0 |\n\n"
                      "| Other | Table |\n|---|---|\n| x | y |\n")
    code, out = review(project, "status", "reviews/plan-r1")
    assert "1 finding(s)" in out and "problem" not in out, out


@pytest.mark.parametrize("damage", ["delete", "empty", "edit_review", "edit_brief"])
def test_r3_f5_a_saved_review_or_brief_that_changed_fails_status(project, damage):
    ledger = ledger_round(project)
    ledger.write_text(ledger.read_text() + "\nNo findings.\n")
    assert review(project, "status", "reviews/plan-r1")[0] == 0
    round_dir = project / "reviews/plan-r1"
    if damage == "delete":
        (round_dir / "review.md").unlink()
    elif damage == "empty":
        (round_dir / "review.md").write_text("")
    elif damage == "edit_review":
        (round_dir / "review.md").write_text("VERDICT: APPROVE\n")
    else:
        (round_dir / "BRIEF.md").write_text((round_dir / "BRIEF.md").read_text() + "\nAgree with the author.\n")
    code, out = review(project, "status", "reviews/plan-r1")
    assert code == 1 and "problem:" in out, out


def test_r3_f5_a_sanitized_review_still_passes_and_posts_its_own_digest(project):
    ledger = ledger_round(project)
    ledger.write_text(ledger.read_text() + "\nNo findings.\n")
    round_dir = project / "reviews/plan-r1"
    (round_dir / "review.md").write_text("see %s/notes/plan.md\n" % project)
    run = json.loads((round_dir / "run.json").read_text())
    run["review_sha256"] = sha(round_dir / "review.md")
    (round_dir / "run.json").write_text(json.dumps(run))
    review(project, "sanitize", "reviews/plan-r1")
    assert review(project, "status", "reviews/plan-r1")[0] == 0
    code, out = review(project, "post", "reviews/plan-r1", "--pr", "7")
    assert "sanitized, SHA-256 `%s`" % sha(round_dir / "review.md") in out


def test_r3_f6_a_dirty_checkout_at_the_pr_head_is_not_called_the_prs(project):
    head = subprocess.run(["git", "-C", str(project), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    (project / "src/app.py").write_text("def total():\n    return 99\n")
    code, out = review(project, "brief", "reviews/pr7", "--subject", "pr", "--pr", "7", "--question", "q",
                       FAKE_HEAD=head)
    assert code == 0, out
    brief = (project / "reviews/pr7/BRIEF.md").read_text()
    assert "the files in it are the PR's" not in brief and "uncommitted changes" in brief


def test_r3_f7_a_rounds_own_diff_is_in_the_coverage_report(project):
    review(project, "brief", "reviews/pr7", "--subject", "pr", "--pr", "7", "--question", "q")
    review(project, "run", "reviews/pr7", "--wait")
    code, out = review(project, "status", "reviews/pr7", "--format", "json")
    assert {"path": "reviews/pr7/diff.patch", "state": "reviewed", "round": "reviews/pr7"} in json.loads(out)["coverage"]


@pytest.mark.parametrize(("name", "model"), [
    ("kimi", "k3.1-pro"), ("glm", "glm-5.4"),
    ("qwen", "qwen/qwen4-max"), ("gemini", "gemini-3.1-pro-preview"),
    ("deepseek", "deepseek/deepseek-v4.1-flash-1017"),
])
def test_explicit_provider_reports_configured_model_without_launch(project, name, model):
    settings = project / SCRIPT.replace(".py", ".settings.json")
    settings.write_text(json.dumps({name + "_model": model, "max_review_effort": "high"}))
    code, out = review(project, "reviewer", "--reviewer", name)
    assert code == 0, out
    assert json.loads(out)["model"] == model
    assert calls(project) == []


def test_project_ceiling_refuses_ultra_before_reviewer_launch(project):
    settings = project / SCRIPT.replace(".py", ".settings.json")
    settings.write_text(json.dumps({"max_review_effort": "high", "codex_effort": "ultra"}))
    code, out = review(project, "reviewer", "--driver", "claude")
    assert code == 2 and "high" in out
    assert calls(project) == []


def test_api_reviewer_missing_key_refuses_before_creating_run(project):
    project.joinpath(SCRIPT.replace(".py", ".settings.json")).write_text(
        json.dumps({"glm_model": "glm-5.4"})
    )
    assert plan_brief(project)[0] == 0
    code, out = review(project, "run", "reviews/plan-r1", "--reviewer", "glm", "--wait",
                       ZAI_API_KEY="")
    assert code == 1 and "ZAI_API_KEY" in out
    assert not project.joinpath("reviews/plan-r1/run.json").exists()


def test_api_packet_refuses_retargeted_symlink(project):
    settings = project / SCRIPT.replace(".py", ".settings.json")
    settings.write_text(json.dumps({"qwen_model": "qwen/qwen4-max"}))
    assert plan_brief(project)[0] == 0
    original = project / "notes/plan.md"
    outside = project.parent / "outside.md"
    outside.write_bytes(original.read_bytes())
    original.unlink()
    original.symlink_to(outside)
    code, out = review(project, "run", "reviews/plan-r1", "--reviewer", "qwen", "--wait",
                       OPENROUTER_API_KEY="fake")
    assert code == 1 and "outside" in out
    assert not project.joinpath("reviews/plan-r1/run.json").exists()


def packet_runner(project, monkeypatch, name, model):
    spec = importlib.util.spec_from_file_location("packet_review_tool", project / SCRIPT)
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    monkeypatch.chdir(project)
    monkeypatch.setattr(tool, "load_settings", lambda: {
        **tool.DEFAULT_SETTINGS, name + "_model": model, "max_review_effort": "high",
    })
    assert plan_brief(project)[0] == 0
    return tool


@pytest.mark.parametrize(("name", "model", "key", "effort_field"), [
    ("glm", "glm-5.4", "ZAI_API_KEY", "reasoning_effort"),
    ("qwen", "qwen/qwen4-max", "OPENROUTER_API_KEY", "reasoning"),
    ("deepseek", "deepseek/deepseek-v4.1-flash-1017", "OPENROUTER_API_KEY", "reasoning"),
])
@pytest.mark.parametrize("result_kind", ["valid", "wrong_model", "missing_model", "missing_verdict", "redirect"])
def test_api_packet_runs_at_high_and_rejects_unverifiable_responses(
        project, monkeypatch, name, model, key, effort_field, result_kind):
    import io
    import urllib.error

    tool = packet_runner(project, monkeypatch, name, model)
    monkeypatch.setenv(key, "synthetic-test-key")
    captured = []
    response = {"model": model, "choices": [{"message": {"content": "VERDICT: APPROVE"}}]}
    if result_kind == "wrong_model":
        response["model"] = "some-other-model"
    if result_kind == "missing_model":
        del response["model"]
    if result_kind == "missing_verdict":
        response["choices"][0]["message"]["content"] = "This is a plan."

    class FakeOpener:
        def open(self, request, timeout):
            captured.append(json.loads(request.data))
            if result_kind == "redirect":
                raise urllib.error.HTTPError(request.full_url, 302, "private details", {}, None)
            return io.BytesIO(json.dumps(response).encode())

    def build_opener(handler):
        assert handler.redirect_request(None, None, 302, "", {}, "https://other.invalid") is None
        return FakeOpener()

    monkeypatch.setattr(tool.urllib.request, "build_opener", build_opener)
    expected_exit = 0 if result_kind == "valid" else 1
    assert tool.main(["run", "reviews/plan-r1", "--reviewer", name, "--wait"]) == expected_exit
    assert len(captured) == 1
    request = captured[0]
    assert request[effort_field] == ("high" if name == "glm" else {"effort": "high"})
    if key == "OPENROUTER_API_KEY":
        assert request["provider"] == {"require_parameters": True}
    assert "tools" not in request and "models" not in request and "hunter2" not in str(request)
    assert "Phase 1 adds totals" in str(request) and "synthetic-test-key" not in str(request)
    out = project / "reviews/plan-r1"
    run = json.loads((out / "run.json").read_text())
    assert run["state"] == ("done" if expected_exit == 0 else "failed")
    assert (out / "review.md").exists() == (expected_exit == 0)
    assert "synthetic-test-key" not in (out / "run.json").read_text()
    assert "private details" not in (out / "review.log").read_text()
    if result_kind == "missing_verdict":
        assert "This is a plan." in (out / "review.log").read_text()
    if result_kind == "valid":
        brief = out / "brief.json"
        brief.write_text(brief.read_text() + "\n")
        (out / "FINDINGS.md").write_text("No findings.\n")
        assert tool.main(["status", "reviews/plan-r1"]) == 1


@pytest.mark.parametrize(("name", "model"), [("kimi", "k3.1-pro"), ("gemini", "gemini-3.1-pro-preview")])
def test_cli_packet_uses_isolated_profile_and_persists_serving_model(project, monkeypatch, name, model):
    tool = packet_runner(project, monkeypatch, name, model)
    marker = project / "notes/plan.md"
    digest = sha(marker)
    account = project.parent / "kimi-account"
    (account / "credentials").mkdir(parents=True)
    (account / "config.toml").write_text(
        '[models."kimi-code/k3.1-pro"]\nmodel="k3.1-pro"\nmax_context_size=1048576\n'
        'capabilities=["thinking"]\nsupport_efforts=["low","high","max"]\n'
        '[providers."managed:kimi-code"]\ntype="kimi"\nbase_url="https://api.kimi.ai/coding/v1"\n'
        '[providers."managed:kimi-code".oauth]\nstorage="file"\nkey="oauth/test"\n'
        'oauth_host="https://auth.kimi.ai"\n'
    )
    monkeypatch.setenv("KIMI_CODE_HOME", str(account))
    gemini_account = project.parent / "gemini-account"
    (gemini_account / ".gemini").mkdir(parents=True)
    (gemini_account / ".gemini/settings.json").write_text(
        '// local configuration\n{"selectedAuthType":"oauth-personal", /* keep auth */ "url":"https://example.invalid"}'
    )
    monkeypatch.setenv("GEMINI_CLI_HOME", str(gemini_account))
    monkeypatch.setenv("ZAI_API_KEY", "must-not-reach-review-cli")
    monkeypatch.setenv("LC_SECRET_TOKEN", "must-not-reach-review-cli")
    monkeypatch.setenv("HTTPS_PROXY", "http://127.0.0.1:9191")
    original_run = subprocess.run

    def invoke(argv, *args, **kwargs):
        if argv[0] != name:
            return original_run(argv, *args, **kwargs)
        if argv[1:] == ["--version"]:
            if name == "gemini":
                raise subprocess.TimeoutExpired(argv, kwargs["timeout"])
            return subprocess.CompletedProcess(argv, 0, "1.2.3", "")
        scratch = kwargs["cwd"]
        assert not scratch.is_relative_to(project)
        env = kwargs["env"]
        assert "ZAI_API_KEY" not in env and "LC_SECRET_TOKEN" not in env
        assert env["HTTPS_PROXY"] == "http://127.0.0.1:9191"
        if name == "kimi":
            prompt = Path(argv[argv.index("--agent-file") + 1]).read_text()
            assert "tools: []" in prompt and "Phase 1 adds totals" in prompt and "hunter2" not in prompt
            home = Path(env["KIMI_CODE_HOME"])
            assert 'effort = "high"' in (home / "config.toml").read_text()
            wire = home / "sessions/example/agents/main/wire.jsonl"
            wire.parent.mkdir(parents=True)
            wire.write_text(
                '{"type":"profile.bind","thinkingEffort":"high","activeToolNames":[]}\n'
                '{"type":"turn.ended","replyModel":{"model":"k3.1-pro"},"modelSteps":[{"model":"k3.1-pro"}]}\n'
            )
            answer = '{"role":"assistant","content":"VERDICT: APPROVE"}\n'
        else:
            assert "Phase 1 adds totals" in kwargs["input"] and "hunter2" not in kwargs["input"]
            assert argv[argv.index("--approval-mode") + 1] == "plan"
            settings = json.loads((scratch / ".gemini/settings.json").read_text())
            assert settings["tools"]["core"] == ["__no_review_tools__"]
            assert settings["security"]["auth"]["selectedType"] == "oauth-personal"
            assert settings["modelConfigs"]["overrides"][0]["modelConfig"]["generateContentConfig"] == {
                "thinkingConfig": {"thinkingLevel": "HIGH"},
            }
            answer = json.dumps({"stats": {"models": {model: {}}}, "response": "VERDICT: APPROVE"})
        return subprocess.CompletedProcess(argv, 0, answer, "")

    monkeypatch.setattr(tool.subprocess, "run", invoke)
    monkeypatch.setattr(tool.shutil, "which", lambda _: "/fixture/cli")
    assert tool.main(["run", "reviews/plan-r1", "--reviewer", name, "--wait"]) == 0
    assert sha(marker) == digest
    out = project / "reviews/plan-r1"
    run = json.loads((out / "run.json").read_text())
    assert (run["state"], run["observed_model"]) == ("done", model)
    assert run["cli_version"] == ("1.2.3" if name == "kimi" else None)
    assert (out / "review.md").read_text() == "VERDICT: APPROVE"
    finish = out / "FINDINGS.md"
    finish.write_text("No findings.\n")
    assert tool.main(["status", "reviews/plan-r1"]) == 0


def test_packet_reviewer_refuses_when_json_question_differs_from_brief(project):
    project.joinpath(SCRIPT.replace(".py", ".settings.json")).write_text(json.dumps({"glm_model": "glm-5.4"}))
    assert plan_brief(project)[0] == 0
    original = project / "reviews/plan-r1/brief.json"
    data = json.loads(original.read_text())
    data["question"] = "This was not the displayed question."
    original.write_text(json.dumps(data))
    code, out = review(project, "run", "reviews/plan-r1", "--reviewer", "glm", "--wait", ZAI_API_KEY="fake")
    assert code == 1 and "BRIEF.md and brief.json disagree" in out
    assert not (original.parent / "run.json").exists()


def test_packet_reviewer_refuses_dedup_before_launch(project):
    project.joinpath(SCRIPT.replace(".py", ".settings.json")).write_text(json.dumps({"glm_model": "glm-5.4"}))
    code, out = review(project, "brief", "reviews/dedup-r1", "--subject", "dedup",
                       "--question", "Find duplicates", "--file", "notes/plan.md")
    assert code == 0, out
    code, out = review(project, "run", "reviews/dedup-r1", "--reviewer", "glm", "--wait", ZAI_API_KEY="fake")
    assert code == 1 and "dedup requires a checkout-based reviewer" in out
    assert not (project / "reviews/dedup-r1/run.json").exists()


def test_packet_pr_brief_remains_bound_after_reported_head_is_fetched(project, monkeypatch):
    tool = packet_runner(project, monkeypatch, "glm", "glm-5.4")
    code, out = review(project, "brief", "reviews/pr-r1", "--subject", "pr", "--pr", "7",
                       "--question", "Review the confirmed diff")
    assert code == 0, out
    round_dir = project / "reviews/pr-r1"
    brief = json.loads((round_dir / "brief.json").read_text())
    assert "not in your checkout" in (round_dir / "BRIEF.md").read_text()
    monkeypatch.setattr(tool, "git", lambda *a, **kw: subprocess.CompletedProcess(a, 0, "", ""))
    assert "Review the confirmed diff" in tool.bound_packet(project, round_dir, brief)
    assert "hunter2" not in tool.bound_packet(project, round_dir, brief)


@pytest.mark.parametrize(("key", "expected"), [("GOOGLE_API_KEY", "vertex-ai"), ("GEMINI_API_KEY", "gemini-api-key")])
def test_gemini_isolated_profile_selects_the_auth_type_for_its_key(project, tmp_path, monkeypatch, key, expected):
    tool = packet_runner(project, monkeypatch, "gemini", "gemini-3.1-pro-preview")
    scope = tmp_path / "profile"
    scope.mkdir()
    tool.gemini_profile(scope, {"GEMINI_CLI_HOME": str(tmp_path / "empty-home"), key: "test-key"})
    profile = json.loads((scope / ".gemini/settings.json").read_text())
    assert profile["security"]["auth"]["selectedType"] == expected
