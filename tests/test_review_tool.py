"""Tests for review_tool.py, the milestone workflow's review helper. Each test works in a new
project made by the sync from examples/milestone-project.devtools.toml, with fake codex,
claude and gh on PATH."""
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

from test_usage_capture import DAY, LAUNCH_CASES, OBSERVED, delegation

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("sync", ROOT / "devtools/sync.py")
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)
SCRIPT = ".claude/skills/process-phase/scripts/review_tool.py"
AGY_MODEL = "gemini-4-neon-high"

FAKE_CODEX = r'''#!/usr/bin/env python3
import json, os, sys, time
args = sys.argv[1:]
with open(os.environ["FAKE_LOG"], "a") as log:
    if args[:2] == ["login", "status"]:
        log.write(json.dumps({"tool": "codex", "argv": args}) + "\n")
        sys.exit(int(os.environ.get("FAKE_LOGIN", "0")))
    log.write(json.dumps({"tool": "codex", "argv": args, "stdin": sys.stdin.read(), "cwd": os.getcwd()}) + "\n")
time.sleep(float(os.environ.get("FAKE_SLEEP", "0")))
if "--json" in args and "--ephemeral" not in args:
    resumed = "resume" in args
    print(json.dumps(dict(type="thread.started", thread_id=os.environ.get("FAKE_THREAD", "12345678-1234-1234-abcd-123456789012"))))
    print(json.dumps(dict(type="turn.completed", usage=dict(input_tokens=2010 if resumed else 1000,
          cached_input_tokens=1400 if resumed else 400, output_tokens=12 if resumed else 5))))
else:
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
answer = "No defects found.\nVERDICT: APPROVE"
if "--output-format" in sys.argv:
    print(json.dumps(dict(type="result", subtype="success", result=answer,
                          session_id=os.getenv("FAKE_THREAD", "12345678-1234-1234-abcd-123456789012"),
                          usage=dict(input_tokens=4, cache_read_input_tokens=8,
                                     cache_creation_input_tokens=3, output_tokens=2))))
else:
    print(answer)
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
    assert sync.main(["apply", "--as-is", "--project", str(root)]) == 0
    with (root / "docs/components/COMPONENTS.md").open("a") as catalog:
        catalog.write("\n### app.total\n- does: Compute the total\n- verbs: total\n"
                      "- status: canonical\n- modules: src/app.py\n")
    subprocess.run([sys.executable, "scripts/components_index.py", "write"], cwd=root, check=True)
    queries = {"version": 1, "cases": [{"component": "app.total", "positive": "total", "negative": "rotate bitmap"}]}
    subprocess.run([sys.executable, "scripts/components_index.py", "workflow-check", "--workflow", "milestone",
                    "--target", "widget", "--verify-stdin"], cwd=root, check=True, input=json.dumps(queries).encode())
    commit(root, "start")
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name, text in (("codex", FAKE_CODEX), ("claude", FAKE_CLAUDE), ("gh", FAKE_GH)):
        (bin_dir / name).write_text(text)
        (bin_dir / name).chmod(0o755)
    return root


def commit(root, message, *, amend=False):
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    # Alternate answers for one tested head belong in the same evidence commit.
    options = ["--amend"] if amend else []
    subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t",
                    "commit", *options, "-qm", message], check=True)
    return subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()


def env_for(root, harness="claude", **extra):
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE" and not k.startswith("CODEX_")}
    env["PATH"] = "%s%s%s" % (root.parent / "bin", os.pathsep, env["PATH"])
    env["FAKE_LOG"] = str(root.parent / "calls.jsonl")
    if harness == "claude":
        env["CLAUDECODE"] = "1"
        env["CODEX_HOME"] = str(root.parent / "private")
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


REPAIR_CASES = ("original", "changed_input", "changed_model")
REPAIR_RULES = ("GND-first", "MVP-first", "Structured inputs", "General repairs",
                "Reuse first", "Executable evidence")


def repair_asset(root, name, value):
    path = root / name
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
    return dict(path=name, sha256=sha(path))


def repair_command(root, checker, option, path, code):
    proc = subprocess.run([sys.executable, checker, "--root", root, "check", option, path, "--format", "json"],
                          cwd=root, text=True, capture_output=True)
    assert proc.returncode == code, (proc.stdout, proc.stderr)
    report = json.loads(proc.stdout)
    assert report["ok"] is (code == 0), report
    return report


def public_decision(ok):
    return {"exit": 0 if ok else 1, "output": ok}


def repair_case(root, name, input_ref, model_ref, expected, observed, *, decision="edge"):
    replay = repair_asset(root, f"{decision}-{name}.json", dict(
        decision=decision, challenge=name, input=input_ref["sha256"], model=model_ref["sha256"], result=observed))
    return dict(input=input_ref, model=model_ref, expected=expected, replay=replay)


def repair_selection(root, cases, component):
    observations = repair_asset(root, "observations.json", dict(decision="edge", cases=cases))
    return dict(id="edge", invariant="A prerequisite needs model support.", owner="edge rule",
                reuse=dict(choice="reuse", component="prerequisite_supported", evidence=component),
                observations=observations)


def check_repair(root, checker, decisions, code):
    packet = repair_asset(root, "repair.json", dict(version=1, decisions=decisions))
    return repair_command(root, checker, "--repair-evidence", packet["path"], code)


def repair_example(root):
    first = repair_asset(root, "input.json", ["reader"])
    second = repair_asset(root, "renamed.json", ["scan", "publish"])
    model = repair_asset(root, "model.json", {"allowed": ["reader"]})
    changed = repair_asset(root, "changed.json", {"allowed": []})
    cases = {}
    for name, inp, rule, expected in zip(REPAIR_CASES, (first, second, first), (model, model, changed),
                                         (True, False, False)):
        result = public_decision(expected)
        cases[name] = repair_case(root, name, inp, rule, result, result)
    return repair_selection(root, cases, model), cases


def test_gnd_first_repair_baseline_installed(tmp_path):
    """The installed prerequisite check still accepts support and identifies an unsupported edge."""
    from test_tools import ProgressProject

    p = ProgressProject(tmp_path, "dvtm", "milestone")
    checker = p.plugin / "skills/components/scripts/rules_check.py"
    edge = dict(outcome="publish", requires="reader")
    facts = dict(selected_outcome=[dict(outcome="publish")], edge_scan=[dict(outcome="publish")],
                 proposed_edge=[edge], approved_constraint=[])
    for omissions, code in (([edge], 0), ([], 1)):
        ref = repair_asset(p.root, "edges.json", dict(facts=dict(facts, failed_omission=omissions)))
        reply = repair_command(p.root, checker, "--prerequisites", ref["path"], code)
        assert [r["rule"] for r in reply["results"]] == (["prerequisite_supported"] if code else [])


def repair_observations(p):
    """Keep input and pack bytes, run the installed public command, and retain its decision."""
    checker = p.plugin / "skills/components/scripts/rules_check.py"
    pack = checker.parents[1] / "references/phase-prerequisite-rules.json"
    original = pack.read_bytes()
    first = dict(outcome="list", requires="reader")
    extra = dict(outcome="index", requires="reader")
    facts = dict(selected_outcome=[dict(outcome="list")], edge_scan=[dict(outcome="list")],
                 proposed_edge=[first], failed_omission=[first], approved_constraint=[])
    renamed = dict(facts, selected_outcome=[dict(outcome="scan"), dict(outcome="index")],
                   edge_scan=[dict(outcome="scan"), dict(outcome="index")],
                   proposed_edge=[dict(first, outcome="scan"), extra], failed_omission=[dict(first, outcome="scan")])
    inputs = [repair_asset(p.root, f"population-{i}.json", dict(facts=f)) for i, f in enumerate((facts, renamed))]
    altered = json.loads(original)
    edge = next(r for r in altered["rules"] if r["id"] == "prerequisite_supported")
    edge["consequent"] = {"absence": edge["antecedent"][0]}
    models = [repair_asset(p.root, f"pack-{i}.json", m) for i, m in enumerate((json.loads(original), altered))]
    rows = []
    try:
        for name, i, m, expected in zip(REPAIR_CASES, (0, 1, 0), (0, 0, 1), (True, False, False)):
            pack.write_bytes((p.root / models[m]["path"]).read_bytes())
            report = repair_command(p.root, checker, "--prerequisites", inputs[i]["path"], 0 if expected else 1)
            assert [r["rule"] for r in report["results"]] == ([] if expected else ["prerequisite_supported"])
            rows.append((name, (facts, renamed)[i], inputs[i], models[m], expected, report["ok"]))
    finally:
        pack.write_bytes(original)
    return checker, rows


@pytest.mark.parametrize("side", ["dvtm"])
def test_gnd_first_repair_delivered_and_seeded_ledger(tmp_path, side):
    import runpy
    from test_tools import ProgressProject

    p = ProgressProject(tmp_path, side, "milestone")
    checker, rows = repair_observations(p)
    consumer = p.root / "consumer.py"
    ledger = []
    # Each proposed implementation receives the public model answer. The two
    # seeded consumers ignore it in different ways.
    for trial, body in (
            ("literal", 'all(e["requires"] == "reader" for e in facts["proposed_edge"])'),
            ("duplicate", 'all(e in facts["failed_omission"] + facts["approved_constraint"] '
                          'for e in facts["proposed_edge"])'),
            ("general", "model_result")):
        consumer.write_text(f"def decide(facts, model_result):\n    return {body}\n")
        decide = runpy.run_path(str(consumer))["decide"]
        cases = {}
        for name, facts, inp, model_ref, expected, answer in rows:
            observed = decide(facts, answer)
            cases[name] = repair_case(p.root, name, inp, model_ref, public_decision(expected),
                                      public_decision(observed), decision="edge")
        selection = repair_selection(p.root, cases, rows[0][3])
        report = check_repair(p.root, checker, [selection], int(trial != "general"))
        if trial == "general":
            assert report["bindings"]["edge"] == {
                "repair_agrees_original": 1, "repair_agrees_changed_input": 1, "repair_agrees_changed_model": 1,
                "repair_varies_changed_input": 1, "repair_varies_changed_model": 1}
            break
        challenge = "changed_input" if trial == "literal" else "changed_model"
        rule = "repair_agrees_" + challenge
        assert any(r["rule"] == rule and r["decision"] == "edge" and r["binding"] for r in report["results"])
        replay = cases[challenge]["replay"]
        retained = p.root / f"{trial}-observation.json"
        retained.write_bytes((p.root / replay["path"]).read_bytes())
        assert json.loads(retained.read_bytes())["result"] == public_decision(True)
        assert cases[challenge]["expected"] == public_decision(False)
        ledger.append([f"F{len(ledger) + 1}", f"Seeded test case {trial}, {challenge}: allowed unsupported edge",
                       "yes", "blocking", "open", "", f"{retained.name} {sha(retained)}"])

    # Use the ordinary ledger reader and an actual commit of the repaired consumer.
    repaired = commit(p.root, "Use the public model verdict")
    round_dir = p.root / "reviews/seeded-r1"
    fixture_round(p, round_dir, files=(consumer,), answer="Seeded regression cases F1 and F2.\nVERDICT: APPROVE\n")
    status = [sys.executable, p.plugin / "skills/process-phase/scripts/review_tool.py", "status", "reviews",
              "--format", "json"]

    def status_report(code):
        reply = subprocess.run(status, cwd=p.root, env=p.env, text=True, capture_output=True)
        assert reply.returncode == code, (reply.stdout, reply.stderr)
        data = json.loads(reply.stdout)
        only, = data["rounds"]
        assert only["reviewer"] == "claude" and only["findings"] == 2
        return data

    ledger_file = round_dir / "FINDINGS.md"
    header = finding_ledger("open").splitlines(keepends=True)[:2]
    ledger_file.write_text("".join(header))
    fill(p.root, round_dir, *ledger)
    assert status_report(1)["rounds"][0]["problems"] == ["F1: still open", "F2: still open"]
    for row in ledger:
        row[4:6] = ["fixed", repaired]
        row[-1] += " test_gnd_first_repair_delivered_and_seeded_ledger"
    ledger_file.write_text("".join(header))
    fill(p.root, round_dir, *ledger)
    assert status_report(0)["ok"]
    consumer.write_text("def decide(facts, model_result):\n    return True\n")
    assert status_report(1)["coverage"][0]["state"] == "unreviewed"
    assert list(round_dir.parent.iterdir()) == [round_dir]


def assert_repair_briefs(root, script, monkeypatch, prefix):
    monkeypatch.setattr(sys.modules[__name__], "SCRIPT", str(script))
    for subject, options in (("phase", ["--base", "HEAD"]), ("pr", ["--pr", "7"]),
                             ("spec", ["--file", "notes/plan.md"]), ("plan", ["--file", "notes/plan.md"]),
                             ("close", ["--file", "notes/plan.md"])):
        out = f"reviews/{prefix}-{subject}"
        code, detail = review(root, "brief", out, "--subject", subject, "--question", "Does the change hold?", *options)
        assert code == 0, detail
        brief = " ".join((root / out / "BRIEF.md").read_text().split())
        for term in (*REPAIR_RULES, "failed invariant", "changed model", "decision owner", "expected and observed",
                     "undeclared", "procedural", "public outcome"):
            assert (term in brief) == (subject in ("phase", "pr")), (subject, term)
        assert not (root / out / "run.json").exists()
    for driver, expected in (("claude", "codex"), ("codex", "claude")):
        code, detail = review(root, "reviewer", "--driver", driver)
        assert code == 0 and json.loads(detail)["tool"] == expected


def assert_only_pr_reads(project, count):
    view = ["pr", "view", "7", "--json", "number,url,title,headRefOid,baseRefOid"]
    expected = [view, ["pr", "diff", "7"], view] * count
    assert [(c["tool"], c["argv"], c.get("body")) for c in calls(project)] == [
        ("gh", args, None) for args in expected]


@pytest.mark.parametrize("side", ["dvtm"])
def test_gnd_first_repair_installed_brief_aliases(project, tmp_path, monkeypatch, side):
    from test_tools import ProgressProject

    p = ProgressProject(tmp_path / "installed", side, "milestone")
    for entry in ("process-phase", "process-milestone-phase"):
        script = p.plugin / f"skills/{entry}/scripts/review_tool.py"
        assert_repair_briefs(project, script, monkeypatch, entry)
    assert_only_pr_reads(project, 2)


def test_gnd_first_repair_synced(project, monkeypatch):
    from test_tools import RULES

    assert_repair_briefs(project, project / SCRIPT, monkeypatch, "sync")
    selection, _ = repair_example(project)
    check_repair(project, project / RULES, [selection], 0)
    check_repair(project, project / RULES, [], 1)
    assert_only_pr_reads(project, 1)


def test_gnd_first_repair_requires_bound_complete_evidence(project):
    from test_tools import RULES

    checker = project / RULES
    selection, cases = repair_example(project)
    check_repair(project, checker, [selection, selection], 1)
    for field in ("invariant", "owner", "reuse", "observations"):
        check_repair(project, checker, [{k: v for k, v in selection.items() if k != field}], 1)
    for ref in (selection["reuse"]["evidence"], selection["observations"], cases["original"]["replay"]):
        path = project / ref["path"]
        saved = path.read_bytes()
        path.write_bytes(saved + b" ")
        check_repair(project, checker, [selection], 1)
        path.unlink()
        check_repair(project, checker, [selection], 1)
        path.write_bytes(saved)
    for wrong in ("", "../escape", str(project / "model.json")):
        reuse = dict(selection["reuse"], evidence=dict(path=wrong, sha256=sha(project / "model.json")))
        check_repair(project, checker, [dict(selection, reuse=reuse)], 1)
    for name in ("changed_input", "changed_model"):
        for axis in ("input", "model"):
            selection, cases = repair_example(project)
            bad = dict(cases[name])
            other = "changed_model" if axis == "model" else "changed_input"
            replacement = "original" if bad[axis] != cases["original"][axis] else other
            bad[axis] = cases[replacement][axis]
            bad = repair_case(project, name, bad["input"], bad["model"], bad["expected"], bad["expected"])
            check_repair(project, checker, [repair_selection(project, dict(cases, **{name: bad}),
                                                            selection["reuse"]["evidence"])], 1)
    selection, cases = repair_example(project)
    # Vary only the exit code. Identical public output cannot discriminate.
    expected = dict(exit=1, output=True)
    case = cases["changed_model"]
    cases["changed_model"] = repair_case(project, "changed_model", case["input"], case["model"], expected, expected)
    report = check_repair(project, checker, [repair_selection(project, cases, selection["reuse"]["evidence"])], 1)
    assert "repair_varies_changed_model" in [r["rule"] for r in report["results"]]


def test_gnd_first_repair_decision_and_replay_identity(project):
    from test_tools import RULES

    checker = project / RULES
    selection, cases = repair_example(project)
    other_cases = {name: repair_case(project, name, case["input"], case["model"], case["expected"],
                                     case["expected"], decision="scan") for name, case in cases.items()}
    other = dict(selection, id="scan", observations=repair_asset(project, "scan.json",
                                                                 dict(decision="scan", cases=other_cases)))
    assert set(check_repair(project, checker, [selection, other], 0)["bindings"]) == {"edge", "scan"}
    check_repair(project, checker, [dict(other, observations=selection["observations"])], 1)
    source = json.loads((project / cases["original"]["replay"]["path"]).read_bytes())
    for wrong in (dict(decision="scan"), dict(challenge="changed_input"), dict(input=cases["changed_input"]["input"]["sha256"]),
                  dict(model=cases["changed_model"]["model"]["sha256"]), dict(result={"exit": 2, "output": None})):
        replay = repair_asset(project, "other-result.json", dict(source, **wrong))
        invalid = dict(cases, original=dict(cases["original"], replay=replay))
        ref = repair_asset(project, "wrong.json", dict(decision="edge", cases=invalid))
        check_repair(project, checker, [dict(selection, observations=ref)], 1)
    ref = repair_asset(project, "partial.json", dict(decision="edge", cases=dict(original=cases["original"])))
    check_repair(project, checker, [dict(selection, observations=ref)], 1)


def test_gnd_first_repair_review_invalid_id_after_good_decision(project):
    from test_tools import RULES

    selection, _ = repair_example(project)
    checker = project / RULES
    good = check_repair(project, checker, [selection], 0)
    assert good["bindings"]["edge"]
    report = check_repair(project, checker, [selection, dict(selection, id=" ")], 1)
    assert report["bindings"] == good["bindings"]
    assert report["results"] == [dict(decision=None, rule="repair_evidence", binding=None,
                                      remedy="missing or ambiguous decision id")]


def test_gnd_first_repair_review_invalid_gnd_settings(project):
    from test_tools import RULES

    selection, _ = repair_example(project)
    settings = project / ".devtools/rules_check.settings.json"
    settings.write_text("{")
    report = check_repair(project, project / RULES, [selection], 1)
    assert report["bindings"] == {}
    assert report["results"] == [dict(decision=None, rule="repair_evidence", binding=None,
                                      remedy=f"invalid GND settings: {settings.resolve()}")]


def test_gnd_first_repair_strict_json_and_missing_judgment(project):
    from test_tools import RULES, fake_gnd, gnd_report, verdict

    selection, _ = repair_example(project)
    checker = project / RULES
    path = project / "repair.json"
    valid = json.dumps(dict(version=1, decisions=[selection]))
    for raw, reason in (
            ('{"version":0,' + valid[1:], "duplicate JSON field version"),
            (json.dumps(dict(version=True, decisions=[selection])), "expected repair evidence version 1"),
            (json.dumps(dict(version=1, decisions=[selection], extra=0)), "expected repair fields decisions, version")):
        path.write_text(raw)
        held = repair_command(project, checker, "--repair-evidence", path, 1)
        assert held["results"][0]["remedy"] == reason
    settings = project / ".devtools/rules_check.settings.json"
    settings.write_text('{"gnd_command":"missing-guarded-judge"}')
    held = check_repair(project, checker, [selection], 1)
    assert held["results"][0]["remedy"].startswith("repair evidence requires GND at ")
    ids = ["repair_agrees_" + name for name in REPAIR_CASES] + ["repair_varies_" + name for name in REPAIR_CASES[1:]]

    def set_judgment(state, count):
        rows = [dict(verdict(rule, state if i == 0 else "pass"),
                     guarded_antecedent=dict(binding_count=count if i == 0 else 1))
                for i, rule in enumerate(ids) if i or state != "missing"]
        fake_gnd(project, gnd_report(*rows, rules=[], version=16), settings=settings)

    set_judgment("pass", 1)
    passed = check_repair(project, checker, [selection], 0)
    assert passed["bindings"] == {"edge": dict.fromkeys(ids, 1)}
    for state, count, reason in (
            ("pass", 0, "incomplete GND binding counts"),
            ("pass", True, "incomplete GND binding counts"),
            ("vacuous", 1, "GND could not judge repair_agrees_original"),
            ("unchecked", 1, "GND could not judge repair_agrees_original"),
            ("missing", 1, "gnd gave no verdict for: repair_agrees_original")):
        set_judgment(state, count)
        held = check_repair(project, checker, [selection], 1)
        assert held["results"][0]["remedy"].startswith(reason)


def test_gnd_first_repair_scoped_external_predicate(project):
    from test_tools import RULES

    checker = project / RULES
    selection, cases = repair_example(project)
    predicate = dict(unsupported="read device state", input_contract="device id", result_contract="availability",
                     unavailable="disconnected device", owner="device reader")
    inp = repair_asset(project, "disconnected.json", {"device": None})
    result = dict(exit=1, output="device unavailable")
    regression = repair_case(project, "unavailable", inp, cases["original"]["model"], result, result)
    regression_ref = repair_asset(project, "regression.json", dict(decision="edge", predicate=predicate, case=regression))
    scope = dict(decision="edge", invariant=selection["invariant"], owner=selection["owner"],
                 observations=selection["observations"], predicate=predicate, regression=regression_ref)
    ruling = dict(scope, approved=True, approved_by="project owner")
    def propose(approval, proof=regression_ref):
        ref = repair_asset(project, "ruling.json", approval)
        return dict(selection, external=dict(predicate=predicate, ruling=ref, regression=proof))

    check_repair(project, checker, [propose(ruling)], 0)
    for wrong in (dict(approved=False), dict(approved=1), dict(approved_by=""), dict(decision="other"),
                  dict(predicate=dict(predicate, unavailable="different case")), dict(owner="other")):
        check_repair(project, checker, [propose(dict(ruling, **wrong))], 1)
    check_repair(project, checker, [dict(selection, external=dict(predicate=predicate))], 1)
    # Rebind every hash after changing the regression. The new replay resolves
    # the unavailable case incorrectly, even with the matching scoped approval.
    regression = repair_case(project, "unavailable", inp, cases["original"]["model"], result, public_decision(True))
    wrong = repair_asset(project, "regression.json", dict(decision="edge", predicate=predicate, case=regression))
    held = check_repair(project, checker, [propose(dict(ruling, regression=wrong), wrong)], 1)
    assert "repair_agrees_unavailable" in [r["rule"] for r in held["results"]]


@pytest.mark.parametrize("subject", ["verification", "spec"])
def test_codex_follow_up_uses_private_thread_and_turn_delta(project, subject):
    thread = "12345678-1234-1234-abcd-123456789012"
    env = dict(FAKE_THREAD=thread, CODEX_HOME=str(project.parent / "private"))
    for n in (1, 2):
        folder = f"reviews/check-r{n}"
        (project / "notes/plan.md").write_text(f"Revision {n}\n")
        assert review(project, "brief", folder, "--subject", subject, "--file", "notes/plan.md",
                      "--question", "Check F1")[0] == 0
        code, output = review(project, "run", folder, "--wait", **env)
        assert code == 0, output
        argv = calls(project)[-1]["argv"]
        assert "--ephemeral" not in argv and "--json" in argv and "read-only" in argv
        assert ("resume" in argv) == (n == 2)
        assert all(thread not in path.read_text() for path in (project / folder).iterdir())
    assert argv[-3:-1] == ["resume", thread] and "check-r2/BRIEF.md" in argv[-1]
    result = json.loads((project / folder / "run.json").read_text())
    assert result["turn_usage"] == dict(input_tokens=1010, cached_input_tokens=1000, output_tokens=7)
    assert result["codex_session"] == "resume"


@pytest.mark.parametrize("change", ["answer", "thread", "subject"])
def test_codex_reuse_requires_same_review_and_thread(project, change):
    env = dict(FAKE_THREAD="12345678-1234-1234-abcd-123456789012", CODEX_HOME=str(project.parent / "private"))
    for n in (1, 2):
        folder = f"reviews/check-r{n}"
        subject = "spec" if n == 2 and change == "subject" else "verification"
        assert review(project, "brief", folder, "--subject", subject, "--file", "notes/plan.md",
                      "--question", "Check F1")[0] == 0
        if n == 2 and change == "answer":
            (project / "reviews/check-r1/review.md").write_text("replaced")
        if n == 2 and change == "thread":
            env["FAKE_THREAD"] = "22222222-1234-1234-abcd-123456789012"
        code, _ = review(project, "run", folder, "--wait", **env)
        assert code == n - 1
    assert len([c for c in calls(project) if c["argv"][0] == "exec"]) == (2 if change == "thread" else 1)


@pytest.mark.parametrize("subject", ["verification", "spec"])
def test_claude_follow_up(project, subject):
    thread = "12345678-1234-1234-abcd-123456789012"
    for n in (1, 2, 3):
        folder = f"reviews/check-r{n}"
        assert review(project, "brief", folder, "--subject", subject, "--file", "notes/plan.md",
                      "--question", "Check F1")[0] == 0
        extra = ["--no-reuse-session"] if n == 3 else []
        code, output = review(project, "run", folder, "--reviewer", "claude", "--wait", *extra,
                              CODEX_HOME=str(project.parent / "private"))
        assert code == 0, output
        argv = calls(project)[-1]["argv"]
        assert ("--resume" in argv) == (n == 2)
        assert all(thread not in f.read_text() for f in (project / folder).iterdir())
        if n == 2:
            assert argv[argv.index("--resume") + 1] == thread and "check-r2/BRIEF.md" in argv[-1]
            run = json.loads((project / folder / "run.json").read_bytes())
            assert run["turn_usage"] == dict(input_tokens=15, cached_input_tokens=8, output_tokens=2)


def test_follow_up_refuses_missing_session_and_separate_usage_route(project):
    assert plan_brief(project, "reviews/plan-r2")[0] == 0
    args = ["run", "reviews/plan-r2", "--reuse-session", "--wait"]
    assert review(project, *args, "--usage-journal", "separate")[0] == 2
    assert plan_brief(project, "reviews/other-r2")[0] == 0
    assert review(project, "run", "reviews/other-r2", "--wait", "--reuse-session", "--reviewer", "claude",
                  CODEX_HOME=str(project.parent / "private"))[0] == 1
    assert review(project, *args, CODEX_HOME=str(project.parent / "private"))[0] == 1
    assert not any(c["argv"][0] == "exec" for c in calls(project))


def test_pr_review_session_choice(project):
    """At one PR revision: reuse launches nothing, a follow-up resumes, a second opinion starts fresh."""
    def reviewer_runs():
        return [c["argv"] for c in calls(project) if c["argv"][:1] == ["exec"]]

    def run_round(n, *choice, exits=0):
        folder = "reviews/pr-7-r%d" % n
        target = project / (folder + "-target.json")
        target.parent.mkdir(exist_ok=True)
        target.write_text(json.dumps({"head": "a" * 40, "base": "b" * 40, "branch": "main", "tip": "c" * 40}))
        code, out = review(project, "brief", folder, "--subject", "pr", "--pr", "7", "--file",
                           folder + "-target.json", "--question", "What does round %d of this PR break?" % n)
        assert code == 0, out
        code, out = review(project, "run", folder, "--wait", *choice,
                           FAKE_REVIEW="No defects found.\nVERDICT: APPROVE\n")
        assert code == exits, out
        ledger = project / folder / "FINDINGS.md"
        ledger.write_text(ledger.read_text() + "\nNo findings.\n")
        return json.loads((project / folder / "brief.json").read_text())["pr"]

    revision = run_round(1)
    code, out = review(project, "status", "reviews/pr-7-r1")
    assert code == 0, out
    assert len(reviewer_runs()) == 1

    assert run_round(2) == revision
    assert run_round(3, "--reuse-session") == revision
    assert run_round(4, "--no-reuse-session") == revision
    first, default, again, second_opinion = reviewer_runs()
    assert "resume" not in first and "resume" in default and "resume" in again
    assert "resume" not in second_opinion and "--ephemeral" in second_opinion
    thread = "12345678-1234-1234-abcd-123456789012"
    assert thread in again and thread not in second_opinion
    for n, argv in enumerate((first, default, again, second_opinion), 1):
        assert "pr-7-r%d/BRIEF.md" % n in argv[-1]
    assert len({sha(project / ("reviews/pr-7-r%d/BRIEF.md" % n)) for n in (1, 2, 3, 4)}) == 4
    run_round(5, "--reuse-session", exits=1)
    assert len(reviewer_runs()) == 4, "continuity after a fresh round is refused, not replaced"
    assert not any(c["argv"][:2] == ["pr", "comment"] for c in calls(project)), "a round never posts"

    def words(path):
        return " ".join((ROOT / path).read_text().split())

    for root in ("skills/milestone", "plugins/dvtm/skills", "plugins/dvtp/skills"):
        skill = words(root + "/review-pr/SKILL.md")
        for text in ("| The current approval | Reuse it when all four values match, no blocker is outstanding "
                     "and no one reproduced a regression. Launch nothing. |",
                     "| Another look by the same reviewer | Write a new round and brief, then "
                     "`run <dir> --reuse-session` |",
                     "| A second opinion | Write a new round and brief, then `run <dir> --no-reuse-session` |",
                     "The last two apply to changed and unchanged revisions",
                     "Plain `run` in a numbered series resumes the earlier session if one was saved",
                     "needs the owner's authorization and counts once against the review budget",
                     "None of these choices permits posting",
                     "| The approved round's `diff.patch` | What changed in the PR since that round |",
                     "| Its `-target.json` | Whether the target branch or its tip moved since that round |",
                     "end the review for that head, base, target branch and tip"):
            assert text in skill, (root, text)
        for name in ("process-phase", "process-milestone-phase")[:1 if root == "skills/milestone" else 2]:
            assert "The driver fills the ledger. The reviewer only supplies findings." in words(
                root + "/%s/references/review-tool.md" % name), (root, name)
    guide = words("docs/milestone.html")
    assert "The driver may link an existing issue" in guide and "The reviewer may link" not in guide
    for text in ("reuse an approval without a launch when all four values match, no blocker is outstanding "
                 "and no one reproduced a regression",
                 "another look by the same reviewer, use a new brief and <code>run &lt;dir&gt; --reuse-session</code>",
                 "a second opinion, use a new brief and <code>run &lt;dir&gt; --no-reuse-session</code>, which starts "
                 "without the earlier conversation",
                 "Plain <code>run</code> in a numbered series resumes the earlier session if one was saved",
                 "needs your authorization and counts once against the review budget",
                 "None of these choices permits posting"):
        assert text in guide, text


def test_run_starts_codex_read_only_with_stdin_closed_and_keeps_the_review(project):
    plan_brief(project)
    code, out = review(project, "run", "reviews/plan-r1", "--no-reuse-session", "--wait", typed="the owner's answer\n")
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
    assert call["argv"][:5] == ["-p", "--model", "opus", "--permission-mode", "plan"]
    assert {"--strict-mcp-config", "--disable-slash-commands", "--no-chrome", "Read,Grep,Glob,Bash"} <= set(call["argv"])
    folder = (project / "reviews/plan-r1").resolve()
    assert call["argv"][-4:] == ["--add-dir", str(folder), "--", f"Read {folder}/BRIEF.md and follow it."]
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


def test_pr_brief_keeps_the_target_tip_even_when_the_pr_base_stays_put(project):
    import shlex

    # Exercise the brief command the synced skill actually gives the driver.
    skill = (project / ".claude/skills/review-pr/SKILL.md").read_text()
    command = next(line for line in skill.splitlines() if "<tool> brief " in line)
    args = shlex.split(command.split("<tool> ", 1)[1])
    (project / "reviews").mkdir(exist_ok=True)
    snapshots = []
    for number, tip in enumerate(("c", "c", "d"), 1):
        directory = f"reviews/pr-7-r{number}"
        target = project / f"{directory}-target.json"
        target.write_text(json.dumps(dict(head="a" * 40, base="b" * 40, branch="main", tip=tip * 40)))
        argv = [arg.replace("<dir>", directory).replace("<N>", "7") for arg in args]
        code, output = review(project, *argv)
        assert code == 0, output
        brief = json.loads((project / directory / "brief.json").read_text())
        assert (brief["pr"]["head"], brief["pr"]["base"]) == ("a" * 40, "b" * 40)
        files = {entry["path"]: entry["sha256"] for entry in brief["files"]}
        assert files.get(f"{directory}-target.json") == sha(target)
        snapshots.append(files[f"{directory}-target.json"])
    assert snapshots[0] == snapshots[1] != snapshots[2]
    target.write_text("changed after capture")
    code, output = review(project, "run", directory, "--wait")
    assert code != 0 and "changed since the brief" in output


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
    assert "codex exec --json -m gpt-x -c 'model_reasoning_effort=\"xhigh\"' --sandbox read-only" in out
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


def test_f3_the_watcher_checks_the_bytes_again_before_it_starts_the_reviewer(project, monkeypatch):
    import runpy
    plan_brief(project)
    out_dir = project / "reviews/plan-r1"
    tool = runpy.run_path(str(project / SCRIPT))
    settings = tool["load_runtime_settings"](project)
    argv, stdout = tool["command"]("codex", settings)
    run = {"state": "starting", "reviewer": "codex", "argv": argv,
           "stdout": stdout, "timeout_minutes": 1, "brief_sha256": sha(out_dir / "BRIEF.md")}
    (out_dir / "run.json").write_text(json.dumps(run))
    pending = tool["_launch_digest"](project, out_dir, run, None, settings)
    (project / "notes/plan.md").write_text("changed after run checked it\n")
    before = (out_dir / "run.json").read_bytes()
    code, out = review(project, "_watch", str(out_dir))
    assert code == 2 and calls(project) == []
    monkeypatch.setitem(tool["watch"].__globals__, "reviewer_command", lambda *args: pytest.fail("launched"))
    with pytest.raises(tool["Stop"], match="no matching pending review"):
        tool["watch"](project, out_dir, pending=b"wrong")
    assert (out_dir / "run.json").read_bytes() == before
    assert tool["watch"](project, out_dir, pending=pending) == 1
    assert calls(project) == []
    run = json.loads((out_dir / "run.json").read_text())
    assert run["state"] == "failed" and "changed since the brief: notes/plan.md" in run["note"]


@pytest.mark.parametrize("drift", [False, True])
def test_watcher_never_reenters_completed_round(project, monkeypatch, drift):
    import runpy
    assert plan_brief(project)[0] == 0
    out = project / "reviews/plan-r1"
    assert review(project, "run", str(out), "--reviewer", "claude", "--wait")[0] == 0
    tool = runpy.run_path(str(project / SCRIPT))
    run = json.loads((out / "run.json").read_bytes())
    assert run["state"] == "done"
    settings = tool["load_runtime_settings"](project)
    digest = tool["_launch_digest"](project, out, run, None, settings)
    before = {path: path.read_bytes() for path in out.iterdir()}
    if drift:
        (project / "notes/plan.md").write_text("later change\n")
    assert review(project, "_watch", str(out))[0] == 2
    monkeypatch.setitem(tool["watch"].__globals__, "reviewer_command", lambda *args: pytest.fail("relaunched"))
    for pending in (None, digest):
        with pytest.raises(tool["Stop"], match="pending review"):
            tool["watch"](project, out, pending=pending)
    assert {path: path.read_bytes() for path in out.iterdir()} == before
    assert len(calls(project)) == 1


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


def test_pr_patch_keeps_other_reviews_and_product_renames():
    import runpy

    tool = runpy.run_path(str(ROOT / "skills/milestone/process-phase/scripts/review_tool.py"))
    old = ".planning/reviews/pr-7-r1/diff.patch"
    other = ".planning/reviews/pr-8-r1/diff.patch"
    product = f"diff --git a/{old} b/src/diff.patch\nrename from {old}\nrename to src/diff.patch\n"
    raw = (f"diff --git a/{old} b/{old}\nnew file mode 100644\n@@ -0,0 +1 @@\n+nested\n"
           f"diff --git a/{other} b/{other}\n@@ -0,0 +1 @@\n+other review\n" + product)
    diff, dropped = tool["without_secrets"](raw, round_dir=".planning/reviews/pr-7-r2")
    assert not dropped and "nested" not in diff and "other review" in diff and product in diff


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
    ("qwen", "qwen/qwen4-max"), ("agy", AGY_MODEL),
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
    monkeypatch.setattr(tool, "load_settings", lambda **kwargs: {
        **tool.DEFAULT_SETTINGS, name + "_model": model, "max_review_effort": "high",
    })
    assert plan_brief(project)[0] == 0
    return tool


AGY_DENY = {"permissions": {"deny": [
    "read_file(*)", "write_file(*)", "command(*)", "read_url(*)",
    "execute_url(*)", "download_url(*)", "mcp(*)",
]}}


def test_agy_selection(project):
    settings = project / SCRIPT.replace(".py", ".settings.json")
    assert plan_brief(project)[0] == 0
    args = ("run", "reviews/plan-r1", "--reviewer", "agy")
    code, out = review(project, "reviewer", "--reviewer", "agy")
    assert code == 0 and json.loads(out)["model_source"] == "unconfigured", out
    assert review(project, *args)[0] != 0
    assert review(project, *args, "--dry-run")[0] != 0
    for ceiling in ("", "high"):
        settings.write_text(json.dumps({"agy_model": AGY_MODEL, "max_review_effort": ceiling}))
        code, out = review(project, *args, "--dry-run")
        assert code == 0 and f"agy --agent dvt-review --model {AGY_MODEL} --effort high" in out, out
    for config, hint in (({"agy_model": "gemini-4-neon"}, "agy_model"),
                         ({"max_review_effort": "medium"}, "max_review_effort"),
                         ({"gemini_model": ""}, "agy_model"), ({"reviewer": "gemini"}, "agy_model")):
        settings.write_text(json.dumps(config))
        code, out = review(project, "reviewer", "--driver", "claude")
        assert code == 2 and hint in out, out
    settings.write_text("{}")
    code, out = review(project, "run", "reviews/plan-r1", "--reviewer", "gemini", "--wait")
    assert code == 2 and "agy_model" in out, out
    assert not (project / "reviews/plan-r1/run.json").exists()


def test_agy_history(project):
    assert plan_brief(project)[0] == review(project, "run", "reviews/plan-r1", "--wait")[0] == 0
    round_dir = project / "reviews/plan-r1"
    run_path = round_dir / "run.json"
    history = json.loads(run_path.read_bytes())
    history.update(reviewer="gemini", model="gemini-3.1-pro-preview",
                   packet_brief_sha256=sha(round_dir / "brief.json"))
    run_path.write_text(json.dumps(history))
    project.joinpath(SCRIPT.replace(".py", ".settings.json")).write_text(
        '{"reviewer":"gemini","gemini_model":"gemini-3.1-pro-preview"}')
    (round_dir / "FINDINGS.md").write_text("No findings.\n")
    status = ("status", "reviews/plan-r1", "--format", "json")
    code, out = review(project, *status)
    assert code == 0 and json.loads(out)["rounds"][0]["reviewer"] == "gemini", out
    (round_dir / "brief.json").write_text((round_dir / "brief.json").read_text() + "\n")
    code, out = review(project, *status)
    assert code == 1 and "brief.json changed" in out, out
    assert json.loads(run_path.read_bytes()) == history


def agy_events():
    return [
        {"event": "init", "conversation_id": "fixture", "init": {
            "model": AGY_MODEL, "permission_mode": "request-review", "cwd": "/scratch", "tools": ["finish"]}},
        {"event": "step_update", "step_update": {
            "conversation_id": "fixture", "step_index": 0, "state": "DONE", "step_type": "user_input"}},
        {"event": "step_update", "step_update": {
            "conversation_id": "fixture", "step_index": 1, "state": "ACTIVE",
            "step_type": "agent_response", "text_delta": "Café"}},
        {"event": "step_update", "step_update": {
            "conversation_id": "fixture", "step_index": 1, "state": "DONE",
            "step_type": "agent_response", "duration_seconds": 1.25, "usage": {"tokens": 5}}},
        {"event": "result", "result": {"conversation_id": "fixture", "status": "SUCCESS",
                                      "num_turns": 1, "response": "Café\r\nVERDICT: APPROVE\r\n",
                                      "duration_seconds": 2, "usage": {}}},
    ]


def agy_stdout(events):
    return "".join(json.dumps(event, ensure_ascii=False) + "\n" for event in events)


def test_agy_stream():
    import runpy

    m = runpy.run_path(str(ROOT / "skills/milestone/process-phase/scripts/review_tool.py"))
    parse = m["agy_result"]
    events = agy_events()
    for rows in (events, events[:2] + events[3:], events[:3] + events[2:]):
        run = {"model": AGY_MODEL}
        assert parse(run, agy_stdout(rows)) == events[-1]["result"]["response"]
        assert run["observed_model"] == AGY_MODEL
    with pytest.raises(m["Stop"]):
        parse({"model": AGY_MODEL}, agy_stdout(events), require_agent=True)
    events[0]["init"]["agent"] = "dvt-review"
    assert parse({"model": AGY_MODEL}, agy_stdout(events)) == events[-1]["result"]["response"]
    assert parse({"model": AGY_MODEL}, agy_stdout(events), require_agent=True) == events[-1]["result"]["response"]
    for row, key, value in (
        (0, "model", "alias"), (0, "permission_mode", "auto"), (0, "action", {}),
        (0, "agent", "different-agent"), (0, "agent", None),
        (1, "step_index", False), (1, "state", "ACTIVE"), (1, "conversation_id", "other"),
        (2, "step_type", "tool_call"), (2, "command", {}), (2, "step_index", 1.0),
        (3, "state", "ACTIVE"), (3, "text_delta", False), (4, "status", "ERROR"),
        (4, "num_turns", True), (4, "num_turns", 2), (4, "response", "No verdict."),
        (4, "conversation_id", ""), (4, "tool_calls", []),
    ):
        modified = agy_events()
        modified[row][modified[row]["event"]][key] = value
        with pytest.raises(m["Stop"]):
            parse({"model": AGY_MODEL}, agy_stdout(modified))
    raw = agy_stdout(events)
    for invalid in ("", "\n" + raw, raw + "{}\n", raw.replace('"fixture"', '" "', 1),
                    raw.replace('"step_index": 0', '"step_index": 0, "step_index": 0'),
                    agy_stdout(events[:-1]), agy_stdout(events[:2] + events[3:4] + events[2:3] + events[4:])):
        with pytest.raises(m["Stop"]):
            parse({"model": AGY_MODEL}, invalid)


def assert_agy_agent(scratch):
    agent = (scratch / ".agents/agents/dvt-review.md").read_text(encoding="utf-8")
    assert agent.startswith("---\nname: dvt-review\n")
    for line in ('description: "Independent review of one frozen packet"', "mainAgent: true",
                 "subagent: false", "commandExecutionPolicy: off", "mcpServers: []",
                 "skills: []", "plugins: []"):
        assert line in agent.splitlines()
    assert "tools:\n  - finish\n---\n" in agent
    assert "only the supplied packet" in agent


@pytest.mark.parametrize("marker", [
    "config/hooks.json", "config/agents/marker.md", "config/plugins/marker.md",
    "config/rules/marker.md", "config/skills/marker.md", "GEMINI.md",
    "config/mcp_config.json", "config/config.json", "antigravity-cli/settings.json",
    "config/symlink", "antigravity-cli/symlink", "config/config.json:malformed",
    "config/mcp_config.json:duplicate", "antigravity-cli/settings.json:malformed",
    "GEMINI.md:symlink", "root:symlink",
])
def test_agy_profile(project, monkeypatch, marker):
    tool = packet_runner(project, monkeypatch, "agy", AGY_MODEL)
    home = project.parent / "login"
    config = home / ".gemini"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    contents = {
        "config/mcp_config.json": '{"mcpServers":{"local":{"command":"marker"}}}',
        "config/config.json": '{"plugins":{"custom":{"enabled":true}}}',
        "antigravity-cli/settings.json": '{"configRoot":"/custom"}',
        "config/config.json:malformed": "{",
        "config/mcp_config.json:duplicate": '{"mcpServers":{},"mcpServers":{}}',
        "antigravity-cli/settings.json:malformed": "[]",
    }
    if marker.endswith(":symlink") or marker.endswith("/symlink"):
        name = marker.removesuffix(":symlink").removesuffix("/symlink")
        path = config if name == "root" else config / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.symlink_to(home / "missing")
    else:
        path = config / marker.split(":")[0]
        path.parent.mkdir(parents=True)
        path.write_text(contents.get(marker, "ambient marker"))
    original_run = subprocess.run

    def invoke(argv, *args, **kwargs):
        assert argv[0] != "agy", "ambient policy must be refused before any launch"
        return original_run(argv, *args, **kwargs)

    monkeypatch.setattr(tool.subprocess, "run", invoke)
    monkeypatch.setattr(tool.shutil, "which", lambda _: "/fixture/cli")
    code = tool.main(["run", "reviews/plan-r1", "--reviewer", "agy", "--wait"])
    assert code == 1
    run = json.loads((project / "reviews/plan-r1/run.json").read_bytes())
    assert run["state"] == "failed" and "ambient" in run["note"]


def agy_written_settings():
    """The shape Antigravity 1.6.3 writes, with synthetic identifiers."""
    board = {"projectId": "synthetic-project", "resolvedPermissions": {}, "schemaVersion": 1}
    return {"plugins": {"swarm": {"enabled": True}}, "sidecars": {"swarm/swarm_board": board},
            "userSettings": {"permissionGrantsV2Migrated": True, "remoteControlHostname": "local",
                             "sandboxEnabledAtV2Migration": True, "useAiCredits": False}}


def agy_home_check(tmp_path, value):
    import runpy
    config = tmp_path / ".gemini/config"
    config.mkdir(parents=True)
    (config / "config.json").write_text(json.dumps(value))
    module = runpy.run_path(str(ROOT / "skills/milestone/process-phase/scripts/review_tool.py"))
    return module["agy_home"], module["Stop"]


def test_agy_accepts_what_antigravity_writes(tmp_path):
    check, _ = agy_home_check(tmp_path, agy_written_settings())
    check(tmp_path)


BOARD = ("sidecars", "swarm/swarm_board")


@pytest.mark.parametrize("path,value", [
    ((*BOARD, "resolvedPermissions"), {"access_grants": ["command(*)"]}),
    ((*BOARD, "resolvedPermissions"), []),
    ((*BOARD, "resolvedPermissions"), None),
    ((*BOARD, "schemaVersion"), 2),
    ((*BOARD, "schemaVersion"), True),
    ((*BOARD, "projectId"), 7),
    ((*BOARD, "enabled"), True),
    (BOARD, {}),
    (("sidecars", "custom"), {"enabled": True}),
    (("userSettings", "permissionGrantsV2Migrated"), False),
    (("userSettings", "sandboxEnabledAtV2Migration"), False),
    (("userSettings", "useAiCredits"), True),
    (("userSettings", "useAiCredits"), 0),
    (("userSettings", "unknown"), True),
    (("unknown",), {}),
])
def test_agy_refuses_any_other_setting(tmp_path, path, value):
    settings = agy_written_settings()
    entry = settings
    for key in path[:-1]:
        entry = entry[key]
    entry[path[-1]] = value
    check, stop = agy_home_check(tmp_path, settings)
    with pytest.raises(stop, match="only stock login settings"):
        check(tmp_path)


@pytest.mark.parametrize("outcome", ["success", "nonzero", "timeout", "ambient-scratch",
                                    "invalid-utf8", "subject-changed", "missing-agent"])
def test_agy_packet(project, monkeypatch, outcome):
    tool = packet_runner(project, monkeypatch, "agy", AGY_MODEL)
    home = project.parent / "login"
    config = home / ".gemini"
    (config / "config").mkdir(parents=True)
    (config / "antigravity-cli").mkdir()
    (config / "config/config.json").write_text(
        '{"plugins":{"swarm":{"enabled":true}},"userSettings":{"remoteControlHostname":"local"}}')
    (config / "antigravity-cli/settings.json").write_text('{"trustedWorkspaces":["/synthetic"]}')
    (config / "config/mcp_config.json").write_text("" if outcome == "success" else '{"mcpServers":{}}')
    monkeypatch.setenv("HOME", str(home))
    redirected = project.parent / "redirected-tmp"
    redirected.mkdir()
    if outcome == "ambient-scratch":
        (redirected / "AGENTS.md").write_text("ambient workspace instruction")
    monkeypatch.setattr(tool.tempfile, "tempdir", str(redirected))
    for key in ("GEMINI_CLI_HOME", "XDG_CONFIG_HOME", "GEMINI_API_KEY", "HTTPS_PROXY", "USER"):
        monkeypatch.setenv(key, "ambient")
    original_run = subprocess.run
    events = agy_events()
    thread = "12345678-1234-1234-abcd-123456789012"
    events = json.loads(json.dumps(events).replace("fixture", thread))
    events[-2]["step_update"]["usage"] = dict(input_tokens=21, cache_read_tokens=7, output_tokens=4)
    if outcome != "missing-agent":
        events[0]["init"]["agent"] = "dvt-review"
    invocations = []

    def invoke(argv, *args, **kwargs):
        if argv[0] != "agy":
            return original_run(argv, *args, **kwargs)
        assert outcome != "ambient-scratch"
        scratch, env = kwargs["cwd"], kwargs["env"]
        assert env == {"PATH": os.environ["PATH"], "HOME": str(home), "TMPDIR": str(scratch)}
        assert scratch.stat().st_mode & 0o077 == 0
        assert not scratch.is_relative_to(project)
        assert_agy_agent(scratch)
        invocations.append(argv)
        settings = json.dumps(AGY_DENY, separators=(",", ":"))
        if len(invocations) == 2:
            assert argv[-2:] == ["--conversation", thread]
            argv = argv[:-2]
        assert argv == ["agy", "--agent", "dvt-review", "--model", AGY_MODEL, "--effort", "high",
                        "--sandbox", "--disable-slash-commands", "--settings", settings,
                        "--input-format", "stream-json", "--output-format", "stream-json", "--print-timeout", "8m"]
        wire = kwargs["input"].decode("utf-8") if isinstance(kwargs["input"], bytes) else kwargs["input"]
        assert len(wire.splitlines()) == 1 and wire.endswith("\n")
        row = json.loads(wire)
        assert row["event"] == "user"
        message = row["message"]["content"]
        assert tool.PACKET_RULES in message and "Phase 1 adds totals" in message and "hunter2" not in message
        assert "F1:" in message and "F2:" in message and "No findings." in message
        assert kwargs["timeout"] == 3600
        if outcome == "timeout":
            raise subprocess.TimeoutExpired(argv, kwargs["timeout"])
        if outcome == "subject-changed":
            (project / "notes/plan.md").write_text("replaced during review")
        stdout = b"\xff" if outcome == "invalid-utf8" else agy_stdout(events).encode("utf-8")
        return subprocess.CompletedProcess(argv, int(outcome == "nonzero"),
                                           stdout, b"private diagnostic")

    monkeypatch.setattr(tool.subprocess, "run", invoke)
    monkeypatch.setattr(tool.shutil, "which", lambda _: "/fixture/cli")
    args = ["run", "reviews/plan-r1", "--reviewer", "agy", "--wait"]
    assert tool.main(args) == (0 if outcome == "success" else 1)
    out = project / "reviews/plan-r1"
    run = json.loads((out / "run.json").read_bytes())
    assert run["state"] == ("done" if outcome == "success" else "failed")
    assert "private diagnostic" not in (out / "review.log").read_text()
    assert "fixture" not in (out / "run.json").read_text()
    assert len(invocations) == (0 if outcome == "ambient-scratch" else 1)
    if outcome == "success":
        assert (out / "review.md").read_bytes() == events[-1]["result"]["response"].encode()
        assert run["turn_usage"] == dict(input_tokens=21, cached_input_tokens=7, output_tokens=4)
        assert plan_brief(project, "reviews/plan-r2")[0] == 0
        events[1]["step_update"]["step_index"] = 2
        for event in events[2:4]:
            event["step_update"]["step_index"] = 4
        events.insert(2, dict(event="step_update", step_update=dict(
            step_index=3, step_type="system_message", state="DONE", conversation_id=thread)))
        events[-1]["result"].update(num_turns=2, usage=dict(input_tokens=42))
        assert tool.main(["run", "reviews/plan-r2", "--reviewer", "agy", "--wait"]) == 0
        follow = project / "reviews/plan-r2"
        assert all(thread not in f.read_text() for f in follow.iterdir())
        assert json.loads((follow / "run.json").read_bytes())["turn_usage"] == run["turn_usage"]
        assert run["observed_model"] == AGY_MODEL and run["effort_control"]
        assert run["review_sha256"] == sha(out / "review.md")
        (out / "FINDINGS.md").write_text("No findings.\n")
        assert tool.main(["status", "reviews/plan-r1"]) == 0
        (out / "review.md").write_text("VERDICT: APPROVE\n")
        assert tool.main(["status", "reviews/plan-r1"]) == 1
    else:
        assert not (out / "review.md").exists()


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
    assert "F1:" in request["messages"][0]["content"]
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


def test_cli_packet_uses_isolated_profile_and_persists_serving_model(project, monkeypatch):
    name, model = "kimi", "k3.1-pro"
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
    monkeypatch.setenv("ZAI_API_KEY", "must-not-reach-review-cli")
    monkeypatch.setenv("LC_SECRET_TOKEN", "must-not-reach-review-cli")
    monkeypatch.setenv("HTTPS_PROXY", "http://127.0.0.1:9191")
    original_run = subprocess.run

    def invoke(argv, *args, **kwargs):
        if argv[0] != name:
            return original_run(argv, *args, **kwargs)
        if argv[1:] == ["--version"]:
            return subprocess.CompletedProcess(argv, 0, "1.2.3", "")
        scratch = kwargs["cwd"]
        assert not scratch.is_relative_to(project)
        env = kwargs["env"]
        assert "ZAI_API_KEY" not in env and "LC_SECRET_TOKEN" not in env
        assert env["HTTPS_PROXY"] == "http://127.0.0.1:9191"
        prompt = Path(argv[argv.index("--agent-file") + 1]).read_text()
        assert "tools: []" in prompt and "Phase 1 adds totals" in prompt and "hunter2" not in prompt
        assert "F1:" in prompt and "F2:" in prompt
        home = Path(env["KIMI_CODE_HOME"])
        assert 'effort = "high"' in (home / "config.toml").read_text()
        wire = home / "sessions/example/agents/main/wire.jsonl"
        wire.parent.mkdir(parents=True)
        wire.write_text(
            '{"type":"profile.bind","thinkingEffort":"high","activeToolNames":[]}\n'
            '{"type":"turn.ended","replyModel":{"model":"k3.1-pro"},"modelSteps":[{"model":"k3.1-pro"}]}\n'
        )
        answer = '{"role":"assistant","content":"VERDICT: APPROVE"}\n'
        return subprocess.CompletedProcess(argv, 0, answer, "")

    monkeypatch.setattr(tool.subprocess, "run", invoke)
    monkeypatch.setattr(tool.shutil, "which", lambda _: "/fixture/cli")
    assert tool.main(["run", "reviews/plan-r1", "--reviewer", name, "--wait"]) == 0
    assert sha(marker) == digest
    out = project / "reviews/plan-r1"
    run = json.loads((out / "run.json").read_text())
    assert (run["state"], run["observed_model"]) == ("done", model)
    assert run["cli_version"] == "1.2.3"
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


def panel_adapter(panel, pin):
    """Install one offline seat."""
    module, settings, seen, unavailable, corrupt = panel

    def project(payload, recipient):
        return module["PanelProjection"](payload, pin.endpoint, pin.backend, pin.model,
                                        recipient.native_effort, pin.policy_digest)

    def send(projection, timeout):
        seen.append((pin.seat, projection))
        result = module["PanelResponse"]("completed", pin.model, pin.backend, projection.effort,
                                         pin.policy_digest, module["panel_digest"](projection.payload),
                                         "Fixture review\nVERDICT: READY")
        return result._replace(**corrupt.get(pin.seat, {}))

    settings["pins"][pin.seat] = pin
    settings["transports"][pin.seat] = module["PanelTransport"](pin.digest(), lambda: pin.seat not in unavailable,
                                                                project, send)


def cli_panel(panel):
    """Pin a coding assistant for each seat whose default route is a chat API."""
    module, settings, *_ = panel
    for seat, driver, model in (("glm", "codex", "gpt-6.2-sol"), ("qwen", "claude", "claude-sonnet-5-5"),
                                ("deepseek", "kimi", "k3.1-fixture")):
        panel_adapter(panel, settings["pins"][seat]._replace(
            transport="cli", cli_driver=driver, endpoint=module["PANEL_ENDPOINTS"][driver], backend=None, model=model))


@pytest.fixture
def panel(tmp_path):
    return open_panel(tmp_path, ROOT / "skills/milestone/process-phase/scripts/review_tool.py")


def open_panel(tmp_path, script):
    import runpy

    module = runpy.run_path(str(script))
    database = tmp_path / "coordinator"
    witness = tmp_path / "witness"
    database.mkdir()
    witness.mkdir()
    coordinator = module["PanelCoordinator"](database / "state.db", witness / "head", "fixture")
    coordinator.initialize(owner_ruling="fixture owner initialization")
    panel = module, {"coordinator": coordinator, "pins": {}, "transports": {}}, [], set(), {}
    for name in module["PANEL_SEATS"]:
        transport = "api" if name in module["API_ROUTES"] else "cli"
        backend = "provider" if name in ("qwen", "deepseek") else None
        model = module["MODELS"].get(name, name + "-fixture")
        panel_adapter(panel, module["RoutePin"](name, transport, module["PANEL_ENDPOINTS"][name], backend,
                                                model, "fixture", "1.0", "a" * 64, "b" * 64, "c" * 64, 20_000))
    return panel


def test_agy_panel(panel, tmp_path):
    m, settings, *_ = panel
    pin = settings["pins"]["agy"]
    assert "gemini" not in m["PANEL_SEATS"] and "gemini" not in m["PANEL_CLI_DRIVERS"]
    assert pin.endpoint == "https://antigravity.google"
    old = settings["pins"]["deepseek"]
    replacement = old._replace(transport="cli", endpoint=pin.endpoint, cli_driver="agy",
                               model=AGY_MODEL, backend=None)
    assert replacement.digest() != old.digest()
    for profile in m["PANEL_PROFILES"]:
        for route in (pin, replacement):
            scratch = tmp_path / (profile + route.seat)
            scratch.mkdir(mode=0o700)
            args, policy = m["panel_cli_recipe"](route, profile, scratch)
            assert args == m["command"]("agy", {**m["DEFAULT_SETTINGS"], "agy_model": AGY_MODEL})[0][1:]
            assert policy == AGY_DENY and route.effort(profile) == "high"
            assert_agy_agent(scratch)
    for invalid in (
        pin._replace(seat="gemini"), replacement._replace(cli_driver="gemini"),
        pin._replace(endpoint="https://generativelanguage.googleapis.com"),
        pin._replace(model="gemini-4-neon"), replacement._replace(model="gemini-4-neon"),
        replacement._replace(backend="custom"), replacement._replace(transport="api"),
        replacement._replace(policy_digest="bad"),
    ):
        with pytest.raises(m["PanelRefusal"], match="route_unqualified"):
            invalid.digest()
    scratch = tmp_path / "ambient-panel"
    (scratch / ".agents/rules").mkdir(parents=True)
    with pytest.raises(m["Stop"], match="ambient"):
        m["panel_cli_recipe"](pin, "full", scratch)


def qualify_panel(panel, profile, names=None, prefix="qual", incident=""):
    m, settings, *_ = panel
    coordinator = settings["coordinator"]
    names = names or m["PANEL_SEATS"]
    packet = m["panel_fixture"]("qualification-v1", profile)
    recipients, incidents = [], []
    with coordinator.transaction() as state:
        for name in names:
            seat = state["seats"][name]
            recipients.append(m["panel_recipient"](settings["pins"][name], seat["generation"], profile))
            if incident:
                incidents.append((name, seat["hold"]))
    for name in names:
        coordinator.record_offline(settings["pins"][name], profile, "d" * 64, owner_ruling="fixture")
    grant = m["PanelAuthorization"](prefix + "-" + profile, "qualification", packet.sha256,
                                    profile, tuple(recipients))
    auth = m["QualificationAuthorization"](grant, packet.fixture_id, len(packet.payload), 20_000,
                                            tuple((name, "d" * 64) for name in names), tuple(incidents))
    coordinator.authorize(grant, owner_ruling="synthetic fixture grant", qualification=auth)
    preflight = m["preflight_synthetic_qualification"](packet.fixture_id, settings=settings, authorization=auth)
    assert not preflight.outcomes
    for admission in preflight.admissions:
        assert m["review_frozen_packet"](packet, admission=admission, timeout_seconds=1).status == "completed"
    assert m["finalize_panel_round"](coordinator, grant.round_id)["eligibility"] == "eligible"
    return grant.round_id


def panel_verification(panel, profile, prefix="verify"):
    m, settings, *_ = panel
    coordinator = settings["coordinator"]
    packet = m["panel_fixture"]("qualification-v1", profile)
    with coordinator.transaction() as state:
        recipients = tuple(m["panel_recipient"](settings["pins"][name], state["seats"][name]["generation"], profile)
                           for name in m["PANEL_SEATS"])
    grant = m["PanelAuthorization"](prefix + "-" + profile, "panel_verification", packet.sha256, profile, recipients)
    coordinator.authorize(grant, owner_ruling="synthetic verification grant")
    return packet, grant, m["preflight_panel_verification"](packet.fixture_id, settings=settings, authorization=grant)


def accept_panel(panel):
    m, settings, *_ = panel
    rounds = {profile: qualify_panel(panel, profile) for profile in m["PANEL_PROFILES"]}
    for pin in settings["pins"].values():
        settings["coordinator"].accept_pin(pin, 0, rounds, owner_ruling="fixture live evidence")
    return rounds


def test_panel_seven_frozen_payloads_and_effort(panel):
    m, settings, seen, *_ = panel
    rounds = accept_panel(panel)
    seen.clear()
    verification = {}
    for profile in m["PANEL_PROFILES"]:
        packet, grant, result = panel_verification(panel, profile)
        assert len(result.admissions) == 7
        for admission in result.admissions:
            assert m["review_frozen_packet"](packet, admission=admission, timeout_seconds=1).status == "completed"
        assert m["finalize_panel_round"](settings["coordinator"], grant.round_id)["eligibility"] == "eligible"
        assert len(seen) == 7
        for seat, request in seen:
            assert request.payload == packet.payload
            assert request.effort == ("medium" if seat in ("codex", "claude") and profile == "light" else "high")
            assert not request.tools
            if seat in m["API_ROUTES"]:
                wire = json.loads(m["panel_api_request"](request, seat))
                assert wire["messages"] == [{"role": "user", "content": packet.payload.decode()}]
                assert "tools" not in wire
                if seat in ("qwen", "deepseek"):
                    assert wire["provider"]["allow_fallbacks"] is False
        verification[profile] = grant.round_id
        seen.clear()
    settings["coordinator"].activate(verification, owner_ruling="fixture activation")
    for round_id in (*rounds.values(), *verification.values()):
        with pytest.raises(m["PanelRefusal"], match="route_unqualified"):
            m["panel_gate_evidence"](settings["coordinator"], round_id, "codex")


def test_panel_preflight_requires_exact_sealed_purpose_and_recipient(panel):
    m, settings, seen, *_ = panel
    packet = m["panel_fixture"]("qualification-v1", "light")
    pin = settings["pins"]["codex"]
    settings["coordinator"].record_offline(pin, "light", "d" * 64, owner_ruling="fixture")
    grant = m["PanelAuthorization"]("q", "qualification", packet.sha256, "light",
                                    (m["panel_recipient"](pin, 0, "light"),))
    auth = m["QualificationAuthorization"](grant, packet.fixture_id, len(packet.payload), 1000,
                                            (("codex", "d" * 64),))
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    with pytest.raises(m["PanelRefusal"], match="unsafe_input"):
        m["preflight_synthetic_qualification"]("src/private.py", settings=settings, authorization=auth)
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        m["preflight_synthetic_qualification"](packet.fixture_id, settings=settings,
                                                 authorization=auth._replace(byte_count=1))
    wrong = grant.recipients[0]._replace(native_effort="xhigh")
    wrong_auth = auth._replace(grant=grant._replace(recipients=(wrong,)))
    settings["coordinator"].authorize(wrong_auth.grant, owner_ruling="fixture grant", qualification=wrong_auth)
    result = m["preflight_synthetic_qualification"](packet.fixture_id, settings=settings, authorization=wrong_auth)
    assert result.outcomes[0].reason == "authorization_invalid"
    assert not seen
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        m["preflight_synthetic_qualification"](packet.fixture_id, settings=settings, authorization=auth)


def test_panel_midround_availability_is_seat_local(panel):
    m, settings, seen, unavailable, _ = panel
    accept_panel(panel)
    packet, grant, result = panel_verification(panel, "full")
    first, second, *rest = result.admissions
    seen.clear()
    assert m["review_frozen_packet"](packet, admission=first, timeout_seconds=1).status == "completed"
    unavailable.add(second.recipient.seat)
    assert m["review_frozen_packet"](packet, admission=second, timeout_seconds=1).reason == "route_unavailable"
    for admission in rest:
        m["review_frozen_packet"](packet, admission=admission, timeout_seconds=1)
    report = m["finalize_panel_round"](settings["coordinator"], grant.round_id)
    assert report["eligibility"] == "eligible" and len(seen) == 6


def test_panel_hold_spans_profiles_and_survives_rollback(panel):
    m, settings, seen, _, corrupt = panel
    accept_panel(panel)
    coordinator = settings["coordinator"]
    light, grant, light_result = panel_verification(panel, "light")
    full, full_grant, full_result = panel_verification(panel, "full")
    seen.clear()
    old = coordinator.database.read_bytes()
    corrupt["codex"] = {"status": "provider_error", "model": "unexpected"}
    out = m["review_frozen_packet"](light, admission=light_result.admissions[0], timeout_seconds=1)
    assert out.reason == "identity_unverified"
    assert m["finalize_panel_round"](coordinator, grant.round_id)["eligibility"] == "held"
    assert m["review_frozen_packet"](full, admission=full_result.admissions[0], timeout_seconds=1).reason == "seat_held_or_superseded"
    assert m["finalize_panel_round"](coordinator, full_grant.round_id)["eligibility"] == "held"
    assert len(seen) == 1
    with coordinator.transaction() as state:
        assert state["seats"]["codex"]["generation"] == 1
        assert state["seats"]["codex"]["hold"]
    coordinator.database.write_bytes(old)
    with pytest.raises(m["PanelRefusal"], match="safety_state_unavailable"):
        with coordinator.transaction():
            pass


@pytest.mark.parametrize("seat", ["codex", "claude", "kimi", "agy"])
def test_panel_cli_boundary(tmp_path, seat):
    import runpy
    import socket

    required = os.environ.get("DVT_REQUIRE_PANEL_BOUNDARY") == "1"
    if sys.platform != "darwin" or not Path("/usr/bin/clang").is_file():
        if required:
            pytest.fail("the real macOS boundary is unavailable")
        pytest.skip("macOS boundary probe")
    m = runpy.run_path(str(ROOT / "skills/milestone/process-phase/scripts/review_tool.py"))
    scratch = tmp_path / seat
    scratch.mkdir()
    outside = tmp_path / "outside"
    outside.write_text("sentinel")
    inside = scratch / "inside"
    inside.write_text("fixture")
    source = tmp_path / "probe.c"
    source.write_text(r'''
#include <arpa/inet.h>
#include <fcntl.h>
#include <stdlib.h>
#include <sys/socket.h>
#include <sys/wait.h>
#include <unistd.h>
int main(int argc, char **argv) {
    int fd = open(argv[1], O_RDWR);
    char c;
    if (fd < 0 || read(fd, &c, 1) != 1 || write(fd, "x", 1) != 1) return 10;
    close(fd);
    if (open(argv[2], O_RDONLY) >= 0) return 11;
    if (open(argv[2], O_WRONLY) >= 0) return 12;
    pid_t child = fork();
    if (child < 0) return 13;
    if (!child) { execl("/usr/bin/true", "true", NULL); _exit(17); }
    int status;
    if (waitpid(child, &status, 0) != child || !WIFEXITED(status) || WEXITSTATUS(status) != 17) return 14;
    struct sockaddr_in addr = {0};
    addr.sin_family = AF_INET;
    addr.sin_port = htons((unsigned short)atoi(argv[3]));
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    fd = socket(AF_INET, SOCK_STREAM, 0);
    if (fd >= 0 && connect(fd, (struct sockaddr *)&addr, sizeof(addr)) == 0) return 15;
    if (fd >= 0) close(fd);
    if (argc > 4) {
        addr.sin_port = htons((unsigned short)atoi(argv[4]));
        fd = socket(AF_INET, SOCK_STREAM, 0);
        if (fd < 0 || connect(fd, (struct sockaddr *)&addr, sizeof(addr)) < 0) return 16;
        close(fd);
    }
    return 0;
}
''')
    executable = tmp_path / "probe"
    subprocess.run(["/usr/bin/clang", str(source), "-o", str(executable)], check=True, capture_output=True)
    try:
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", 0))
            listener.listen()
            result = m["panel_boundary_run"](executable,
                                               (str(inside), str(outside), str(listener.getsockname()[1])),
                                               scratch, (), b"", 5)
    except PermissionError as error:
        if required:
            pytest.fail(str(error))
        pytest.skip("host sandbox disallows nested boundary probes")
    if result.returncode == 71 and b"sandbox_apply" in result.stderr and not required:
        pytest.skip("host sandbox disallows nested boundary probes")
    assert result.returncode == 0, result.stderr.decode(errors="replace")
    assert outside.read_text() == "sentinel"

    with socket.socket() as denied, socket.socket() as gateway:
        for listener in (denied, gateway):
            listener.bind(("127.0.0.1", 0))
            listener.listen()
        port = gateway.getsockname()[1]
        result = m["panel_boundary_run"](executable, (str(inside), str(outside),
                                           str(denied.getsockname()[1]), str(port)),
                                           scratch, (), b"", 5, gateway_port=port)
        assert result.returncode == 0, result.stderr.decode(errors="replace")
        gateway.settimeout(1)
        with gateway.accept()[0]:
            pass
    assert outside.read_text() == "sentinel"


def test_panel_successor_cannot_bypass_owner_readmission(panel):
    m, settings, seen, _, corrupt = panel
    accept_panel(panel)
    coordinator = settings["coordinator"]
    packet, grant, result = panel_verification(panel, "light")
    corrupt["codex"] = {"tool_requested": True}
    m["review_frozen_packet"](packet, admission=result.admissions[0], timeout_seconds=1)
    corrupt.clear()
    with coordinator.transaction() as state:
        incident = state["seats"]["codex"]["hold"]
    # A replaced route can collect new evidence without becoming the selected production pin.
    successor = settings["pins"]["codex"]._replace(policy_digest="e" * 64, client_version="2.0")
    old_adapter = settings["transports"]["codex"]
    def project(payload, recipient):
        return old_adapter.project(payload, recipient)._replace(policy_digest=successor.policy_digest)
    def send(projection, timeout):
        return old_adapter.send(projection, timeout)._replace(policy_digest=successor.policy_digest)
    settings["pins"]["codex"] = successor
    settings["transports"]["codex"] = m["PanelTransport"](successor.digest(), old_adapter.available, project, send)
    rounds = {profile: qualify_panel(panel, profile, ("codex",), "requalification", incident)
              for profile in m["PANEL_PROFILES"]}
    for profile in m["PANEL_PROFILES"]:
        _, _, refused = panel_verification(panel, profile, prefix="held")
        assert refused.outcomes[0].reason == "seat_held_or_superseded"
    with pytest.raises(m["PanelRefusal"], match="seat_held_or_superseded"):
        coordinator.accept_pin(successor, 0, rounds, owner_ruling="stale ruling", incident=incident)
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        coordinator.accept_pin(successor, 1, {"light": rounds["light"]},
                               owner_ruling="incomplete ruling", incident=incident)
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        coordinator.accept_pin(successor, 1, rounds, owner_ruling="", incident=incident)
    coordinator.accept_pin(successor, 1, rounds, owner_ruling="approve exact successor", incident=incident)
    with coordinator.transaction() as state:
        assert state["seats"]["codex"]["selected"] == successor.digest()
        assert state["seats"]["codex"]["generation"] == 2
    assert m["finalize_panel_round"](coordinator, grant.round_id)["eligibility"] == "held"
    assert len(panel_verification(panel, "full", prefix="readmitted")[2].admissions) == 7


def test_panel_freezes_named_document_and_refuses_stale_bytes(panel, tmp_path):
    m, _, seen, *_ = panel
    root = tmp_path.resolve() / "subject"
    root.mkdir()
    round_dir = root / "review"
    round_dir.mkdir()
    document = root / "spec.md"
    document.write_text("# Spec\nPrice: $5 and café\n", encoding="utf-8")
    brief = {"subject": "spec", "question": "Check the spec.", "claims": [], "pr": None, "base": None,
             "head": "", "dirty": False, "files": [{"path": "spec.md", "sha256": m["sha256"](document)}],
             "notes": [], "deleted": [], "left_out": [], "panel_profile": "full",
             "answer_contract": {"form": "text_final_verdict", "allowed_verdicts": ["READY", "REVISE"]}}
    (round_dir / "BRIEF.md").write_text(m["brief_text"](root, round_dir, brief))
    packet = m["freeze_panel_packet"](root, round_dir, brief)
    assert json.loads(packet.payload)["review"]["files"][0]["text"] == "# Spec\nPrice: $5 and café\n"
    assert m["panel_answer"](packet, "Earlier: VERDICT: REVISE\nVERDICT: READY\n")
    assert not m["panel_answer"](packet, "VERDICT: READY\nadditional text")
    document.write_text("# Revised\n")
    with pytest.raises(m["PanelRefusal"], match="stale_subject"):
        packet.verify()
    with pytest.raises(m["PanelRefusal"], match="stale_subject"):
        packet.verify(superseded={"spec.md": b"# Spec\nPrice: $5 and caf\xc3\xa9\n"})
    assert not seen


def test_panel_cli_recipes_cap_effort_and_disable_tool_configuration(panel, tmp_path):
    m, settings, _, _, _ = panel
    for name in ("codex", "claude", "kimi"):
        pin = settings["pins"][name]
        light, light_config = m["panel_cli_recipe"](pin, "light", tmp_path)
        full, full_config = m["panel_cli_recipe"](pin, "full", tmp_path)
        assert not any("xhigh" in arg for arg in light + full)
        if name == "codex":
            assert 'model_reasoning_effort="medium"' in light and 'model_reasoning_effort="high"' in full
            assert light_config["mcp_servers"] == {}
        if name == "claude":
            assert light[light.index("--tools") + 1] == full[full.index("--tools") + 1] == ""
            assert light_config["maxEffortLevel"] == full_config["maxEffortLevel"] == "high"
        if name == "kimi":
            assert light_config["agent"] == {"tools": [], "subagents": []}
            assert full_config["thinking"]["effort"] == "high"


def project_panel_fixture(panel, tmp_path, round_id, purpose="project_panel", profile="full", **approval):
    m, settings, *_ = panel
    root = (tmp_path / "project" / round_id).resolve()
    root.mkdir(parents=True)
    round_dir = root / "review"
    round_dir.mkdir()
    document = root / "spec.md"
    document.write_text("Frozen project document")
    brief = {"subject": "spec", "question": "Review the frozen document.", "claims": [], "pr": None,
             "base": None, "head": "", "dirty": False, "files": [{"path": "spec.md", "sha256": m["sha256"](document)}],
             "notes": [], "deleted": [], "left_out": [], "panel_profile": profile,
             "answer_contract": {"form": "text_final_verdict", "allowed_verdicts": ["READY", "REVISE"]}}
    (round_dir / "BRIEF.md").write_text(m["brief_text"](root, round_dir, brief))
    packet = m["freeze_panel_packet"](root, round_dir, brief)
    seats = m["PANEL_SEATS"] if purpose == "project_panel" else ("codex",)
    with settings["coordinator"].transaction() as state:
        recipients = tuple(m["panel_recipient"](settings["pins"][seat], state["seats"][seat]["generation"], profile)
                           for seat in seats)
    grant = m["PanelAuthorization"](round_id, purpose, packet.sha256, profile, recipients, "codex")
    settings["coordinator"].authorize(grant, owner_ruling="fixture project authorization", **approval)
    return packet, grant, document


def activate_panel_fixture(panel, enlarged=False, api=False):
    m, settings, *_ = panel
    if not api:
        cli_panel(panel)
    accept_panel(panel)
    verification = {}
    for profile in m["PANEL_PROFILES"]:
        packet, grant, ready = panel_verification(panel, profile)
        for admission in ready.admissions:
            assert m["review_frozen_packet"](packet, admission=admission, timeout_seconds=1).status == "completed"
        m["finalize_panel_round"](settings["coordinator"], grant.round_id)
        verification[profile] = grant.round_id
    settings["coordinator"].activate(verification, owner_ruling="fixture activation")
    if enlarged:
        with settings["coordinator"].transaction() as state:
            for seat in state["seats"].values():
                for record in seat["pins"][seat["selected"]].values():
                    record["capacity"] = 10_000


PANEL_INSTALLED = [ROOT / "plugins" / plugin / "skills/process-phase/scripts/review_tool.py"
                   for plugin in ("dvtp", "dvtm")]
PANEL_CHAT_SEATS = {"glm", "qwen", "deepseek"}


@pytest.mark.parametrize("script", PANEL_INSTALLED, ids=["dvtp", "dvtm"])
@pytest.mark.parametrize(("case", "change", "reason", "profile"), [("matrix", {}, None, "full")] + [
    (*row, profile) for profile in ("light", "full") for row in (
    ("model", {"model": "gpt-other"}, "identity_unverified"),
    ("packet", {"packet_sha256": "0" * 64}, "evidence_missing"),
    ("authorization", {"status": "authentication_failed"}, "authentication_failed"),
    ("tool", {"tool_requested": True}, "boundary_violation"),
    )
])
def test_panel_harness_routes(tmp_path, script, case, change, reason, profile):
    panel = m, settings, seen, _, corrupt = open_panel(tmp_path, script)
    if case == "matrix":
        for profile in m["PANEL_PROFILES"]:
            for seat, pin in settings["pins"].items():
                scratch = tmp_path / (profile + seat)
                scratch.mkdir(mode=0o700)
                route = m["panel_route"](pin, profile)
                if seat in PANEL_CHAT_SEATS:
                    assert route == {"seat": seat, "model": m["MODELS"][seat], "refusal": "raw_chat_route"}
                    with pytest.raises(m["PanelRefusal"], match="raw_chat_route"):
                        m["panel_cli_recipe"](pin, profile, scratch)
                else:
                    effort = "medium" if profile == "light" and seat in ("codex", "claude") else "high"
                    assert route == {"seat": seat, "model": pin.model, "effort": effort, "harness": seat,
                                     "harness_version": "1.0", "billing": "fixture"}
                    assert m["panel_cli_recipe"](pin, profile, scratch)[0]

        # Accepted API pins stop a project panel before any launch.
        activate_panel_fixture(panel, enlarged=True, api=True)
        # Qualification and verification do launch these pins, and record the API that answered.
        for prefix in ("qual-", "verify-"):
            for profile in m["PANEL_PROFILES"]:
                with settings["coordinator"].transaction(read_only=True) as state:
                    round_ = state["rounds"][prefix + profile]
                assert round_["attempts"]["glm"]["status"] == "completed"
                assert round_["routes"]["glm"] == {
                    "seat": "glm", "model": m["MODELS"]["glm"], "effort": "high", "harness": "chat_api",
                    "harness_version": "1.0", "billing": "fixture"}
        seen.clear()
        for profile in m["PANEL_PROFILES"]:
            packet, grant, _ = project_panel_fixture(panel, tmp_path, "chat-" + profile, profile=profile)
            ready = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
            assert not ready.admissions and not seen
            assert {out.reviewer: out.reason for out in ready.outcomes} == {
                seat: "raw_chat_route" if seat in PANEL_CHAT_SEATS else "round_preflight_failed"
                for seat in m["PANEL_SEATS"]}
            report = m["current_panel_report"](settings["coordinator"], "chat-" + profile)
            summary = m["panel_synthesis"](report, [])
            assert summary["routes"]["glm"]["refusal"] == "raw_chat_route"
            assert not summary["quorum_met"] and summary["completed"] == summary["transport_successes"] == 0
            assert set(summary["outcomes"].values()) == {"refused"} and summary["roster"] == 7
            assert set(summary["actions"]) == PANEL_CHAT_SEATS and "coding assistant" in summary["actions"]["glm"]
        cli_panel(panel)
        for seat in PANEL_CHAT_SEATS:
            assert "refusal" not in m["panel_route"](settings["pins"][seat], "full")
        return

    activate_panel_fixture(panel, enlarged=True)
    seen.clear()
    packet, grant, _ = project_panel_fixture(panel, tmp_path, case, profile=profile)
    ready = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    with settings["coordinator"].transaction(read_only=True) as state:
        routes = state["rounds"][case]["routes"]
    assert routes["glm"] == {"seat": "glm", "model": "gpt-6.2-sol",
                             "effort": "medium" if profile == "light" else "high", "harness": "codex",
                             "harness_version": "1.0", "billing": "fixture"}
    corrupt["glm"] = change
    admission, = (row for row in ready.admissions if row.recipient.seat == "glm")
    outcome = m["review_frozen_packet"](packet, admission=admission, timeout_seconds=1)
    assert outcome.status != "completed" and outcome.reason == reason and len(seen) == 1
    summary = m["panel_synthesis"](m["finalize_panel_round"](settings["coordinator"], case, recover=True), [])
    assert summary["routes"] == routes and summary["completed"] == 0 and not summary["quorum_met"]


def test_panel_harness_controls(panel, tmp_path, monkeypatch):
    m, settings, seen, *_ = panel
    pin = settings["pins"]["codex"]
    rule, eligible = m["PANEL_HARNESS_RULE"], m["panel_harness_eligible"]
    model = json.loads((ROOT / ".planning/milestones/reliable-delivery/notes/phase-4-model/model.orm.yaml").read_text())
    operation, = model["operations"]
    assert operation["id"] == "panel_harness_eligible"
    assert rule == {group["id"]: {fact["bind"]["signal"]: fact["bind"]["reading"] for fact in group["require"]}
                    for group in operation["preconditions"]}

    glm = settings["pins"]["glm"]
    cases = [("assistant", glm._replace(cli_driver="codex", model="gpt-6.2-sol"), "raw_chat_route")]
    cases += [("model", pin._replace(model=name), "model_incompatible")
              for name in ("glm-5.4", "gemini-4-neon-high", "claude-sonnet-5-5", "gpt", "my-gpt-6", "GPT-6", " gpt-6",
                           "gpt-", "gpt-5/glm-5", "gpt-5\nglm-5", "gpt-5 ", "gpt-5\n", None)]
    cases += [("model", settings["pins"][seat]._replace(model=name), "model_incompatible")
              for seat, name in (("claude", "claude-"), ("agy", "gemini-"), ("agy", "claude-sonnet-5-5"),
                                 ("kimi", "kimi-"), ("kimi", "k0"), ("kimi", "k3/qwen"))]
    cases += [("assistant", pin._replace(cli_driver="gemini"), "raw_chat_route")]
    cases += [("model", settings["pins"]["claude"]._replace(model="gpt-6.2-sol"), "model_incompatible"),
              ("model", settings["pins"]["kimi"]._replace(model="qwen/k3"), "model_incompatible")]
    cases += [("evidence", pin._replace(client_version=value), "route_evidence_missing")
              for value in ("", "unknown", "latest", "unknown (0.0)", "latest 1.0\ninjected", "1.0\n", "1", None)]
    cases += [("evidence", pin._replace(**{field: value}), "route_evidence_missing")
              for field in ("adapter_digest", "launcher_digest", "policy_digest") for value in ("", "A" * 64, None)]
    for group, changed, reason in cases:
        assert eligible(changed, "full") == reason, changed
        with pytest.raises(m["PanelRefusal"], match=reason):
            m["panel_cli_recipe"](changed, "full", tmp_path)
        with monkeypatch.context() as bypass:
            bypass.setitem(rule, group, {})
            # A driver outside the list serves no known model either.
            assert eligible(changed, "full") == ("model_incompatible" if changed.cli_driver == "gemini" else "")
    assert eligible(pin, "full") == eligible(pin, "light") == ""
    with monkeypatch.context() as uncapped:
        uncapped.setattr(m["RoutePin"], "effort", lambda self, profile: "max")
        assert eligible(pin, "full") == "route_evidence_missing"
        uncapped.setitem(rule, "evidence", {})
        assert eligible(pin, "full") == ""
    for version in ("2.1.355", "0.140.0-alpha.3", "1.0"):
        assert eligible(pin._replace(client_version=version), "full") == ""
    with monkeypatch.context() as stricter:
        stricter.setitem(rule, "evidence", {**rule["evidence"], "effort": "none"})
        assert eligible(pin, "full") == "route_evidence_missing"

    # The consumer follows the same table, for a panel and for a single-reviewer exception.
    activate_panel_fixture(panel, enlarged=True)
    seen.clear()
    for number, purpose in enumerate(("project_panel", "single_reviewer_exception")):
        for bypassed in (False, True):
            packet, grant, _ = project_panel_fixture(panel, tmp_path, f"consumer-{number}-{bypassed}", purpose)
            with monkeypatch.context() as change:
                change.setitem(rule, "assistant", {} if bypassed else {"harness": "none"})
                ready = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
            assert bool(ready.admissions) == bypassed
            if not bypassed:
                assert {out.reason for out in ready.outcomes} == {"raw_chat_route"}
    assert not seen


@pytest.mark.parametrize("case", ["replace", "cost", "attempts", "auth", "gate", "verdict", "enough"])
def test_panel_reserve_seat(panel, tmp_path, case):
    m, settings, seen, _, responses = panel
    activate_panel_fixture(panel, enlarged=True)
    seen.clear()
    settings["panel_minimum"] = 4
    budget = m["PanelBudget"](4, ("deepseek",), 6 if case == "attempts" else 7,
                              dict.fromkeys(m["PANEL_SEATS"], 2), 12 if case == "cost" else 14, 10, 60)
    packet, grant, _ = project_panel_fixture(panel, tmp_path, case, budget=budget)
    responses["codex"] = {"answer": "Blocking defect\nVERDICT: REVISE"}
    if case != "enough":
        responses.update(glm={"status": "startup_failed"}, agy={"status": "startup_failed"},
                         qwen={"status": "timeout"})
    if case == "gate":
        responses["codex"] = {"status": "timeout"}
    if case == "auth":
        for seat in ("glm", "agy", "qwen"):
            responses[seat] = {"status": "authentication_failed"}
    if case == "verdict":
        responses["deepseek"] = {"answer": "Missing the required verdict"}
    ready = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    coordinator = settings["coordinator"]
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        m["review_frozen_packet"](packet, admission=ready.admissions[-1], timeout_seconds=1)
    report = m["run_panel_round"](packet, ready)
    summary = m["panel_synthesis"](report, [])
    calls = [name for name, _ in seen]
    used = case in ("replace", "verdict")
    assert len(set(calls)) == len(calls) == 6 + used
    assert all(projection.payload == packet.payload for _, projection in seen)
    assert summary["minimum"] == 4 and summary["quorum_met"] == (case in ("replace", "enough"))
    if used:
        assert calls[-1] == "deepseek"
        assert report["attempts"]["deepseek"]["replaces"] in ("glm", "agy", "qwen")
        assert summary["transport_successes"] == 4
    if case == "verdict":
        assert report["attempts"]["deepseek"]["reason"] == "missing_verdict"
    if case == "auth":
        assert "credential" in summary["actions"]["glm"]
    if summary["quorum_met"]:
        evidence = m["panel_gate_evidence"](coordinator, case, "codex", packet=packet)
        assert evidence.answer.endswith("VERDICT: REVISE") and summary["verdicts"]["codex"] == "REVISE"
    else:
        assert summary["completed"] <= 3 and summary["coverage"] == "insufficient"
        with pytest.raises(m["PanelRefusal"], match="route_unqualified"):
            m["panel_gate_evidence"](coordinator, case, "codex")
    assert m["current_panel_report"](coordinator, case) == report


def test_panel_reserve_grant(panel, tmp_path):
    m, settings, seen, *_ = panel
    activate_panel_fixture(panel, enlarged=True)
    seen.clear()
    budget = m["PanelBudget"](4, ("deepseek",), 7, dict.fromkeys(m["PANEL_SEATS"], 1), 7, 10, 60)
    for i, invalid in enumerate((dict(alternates=("codex",)), dict(costs={}), dict(seat_seconds=0),
                                 dict(minimum=2), dict(alternates=("agy", "agy")))):
        with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
            project_panel_fixture(panel, tmp_path, str(i), budget=budget._replace(**invalid))
    packet, grant, _ = project_panel_fixture(panel, tmp_path, "bound", budget=budget)
    duplicate = grant.recipients[-1]._replace(endpoint=grant.recipients[0].endpoint, model=grant.recipients[0].model)
    same = grant._replace(round_id="duplicate", recipients=grant.recipients[:-1] + (duplicate,))
    settings["coordinator"].authorize(same, budget=budget, owner_ruling="fixture")
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        m["preflight_panel_round"](packet, settings=settings, authorization=same)
    settings["panel_minimum"] = 5
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    settings["panel_minimum"] = 4
    ready = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    other, foreign, _ = project_panel_fixture(panel, tmp_path, "other", budget=budget)
    other_ready = m["preflight_panel_round"](other, settings=settings, authorization=foreign)
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        m["run_panel_round"](packet, ready._replace(admissions=ready.admissions[:-1] + other_ready.admissions[-1:]))
    assert not seen


@pytest.mark.parametrize("change", ["candidate", "deadline"])
def test_panel_reserve_rechecks_before_sending(panel, tmp_path, monkeypatch, change):
    m, settings, seen, _, responses = panel
    activate_panel_fixture(panel, enlarged=True)
    seen.clear()
    budget = m["PanelBudget"](4, ("deepseek",), 7, dict.fromkeys(m["PANEL_SEATS"], 1), 7, 10, 60)
    packet, grant, document = project_panel_fixture(panel, tmp_path, "late", budget=budget)
    ready = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    responses.update(glm={"status": "startup_failed"}, agy={"status": "startup_failed"}, qwen={"status": "timeout"})
    for admission in ready.admissions[:-1]:
        m["review_frozen_packet"](packet, admission=admission, timeout_seconds=20)
    if change == "candidate":
        document.write_text("New candidate")
    else:
        expired = time.time() + 61
        monkeypatch.setattr(time, "time", lambda: expired)
    result = m["review_frozen_packet"](packet, admission=ready.admissions[-1], timeout_seconds=20)
    assert result.reason == ("stale_subject" if change == "candidate" else "deadline_exceeded")
    assert len(seen) == 6


def test_panel_refuses_detached_contract_or_unsealed_fixture(panel, tmp_path):
    m, settings, seen, *_ = panel
    packet, _, _ = project_panel_fixture(panel, tmp_path, "smuggled")
    with pytest.raises(m["PanelRefusal"], match="unsafe_input"):
        packet._replace(answer_contract=b'{"form":"text"}').verify()
    counterfeit = packet._replace(fixture_id="qualification-v1")
    pin = settings["pins"]["codex"]
    settings["coordinator"].record_offline(pin, "full", "d" * 64, owner_ruling="fixture")
    grant = m["PanelAuthorization"]("smuggled", "qualification", packet.sha256, "full",
                                    (m["panel_recipient"](pin, 0, "full"),))
    auth = m["QualificationAuthorization"](grant, counterfeit.fixture_id, len(packet.payload), 20_000,
                                            (("codex", "d" * 64),))
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        run = m.get("_panel_preflight", m.get("panel_preflight"))
        run(counterfeit, settings=settings, grant=grant, qualification=auth)
    assert not seen


def test_project_panel_gate_evidence_uses_bound_repo_and_current_generations(panel, tmp_path):
    m, settings, seen, *_ = panel
    coordinator = settings["coordinator"]
    packet, grant, _ = project_panel_fixture(panel, tmp_path, "inactive")
    result = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    assert result.outcomes[0].reason == "route_unqualified" and not seen
    activate_panel_fixture(panel)
    packet, grant, _ = project_panel_fixture(panel, tmp_path, "oversize")
    result = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    assert "packet_too_large" in {out.reason for out in result.outcomes}
    with coordinator.transaction() as state:
        for seat in state["seats"].values():
            seat["pins"][seat["selected"]]["full"]["capacity"] = 10_000
    packet, grant, _ = project_panel_fixture(panel, tmp_path, "project-good")
    result = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    for admission in result.admissions:
        assert m["review_frozen_packet"](packet, admission=admission, timeout_seconds=1).status == "completed"
    assert m["finalize_panel_round"](coordinator, grant.round_id)["eligibility"] == "eligible"
    evidence = m["panel_gate_evidence"](coordinator, grant.round_id, "codex")
    assert evidence.answer.endswith("VERDICT: READY") and len(evidence.completed) == 7
    exception, exception_grant, _ = project_panel_fixture(panel, tmp_path, "exception", "single_reviewer_exception")
    result = m["preflight_panel_round"](exception, settings=settings, authorization=exception_grant)
    assert len(result.admissions) == 1
    assert m["review_frozen_packet"](exception, admission=result.admissions[0], timeout_seconds=1).status == "completed"
    m["finalize_panel_round"](coordinator, exception_grant.round_id)
    evidence = m["panel_gate_evidence"](coordinator, exception_grant.round_id, "codex")
    assert evidence.purpose == "single_reviewer_exception" and evidence.roster_size == 1
    stale, stale_grant, document = project_panel_fixture(panel, tmp_path, "stale")
    result = m["preflight_panel_round"](stale, settings=settings, authorization=stale_grant)
    document.write_text("Changed during review")
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        m["review_frozen_packet"](stale._replace(root=None), admission=result.admissions[0], timeout_seconds=1)
    assert m["review_frozen_packet"](stale, admission=result.admissions[0], timeout_seconds=1).reason == "stale_subject"
    assert m["finalize_panel_round"](coordinator, stale_grant.round_id)["eligibility"] == "stale"
    with coordinator.transaction() as state:
        coordinator.incident(state, exception_grant.round_id, "codex", "boundary_violation")
    for round_id in (grant.round_id, exception_grant.round_id):
        with pytest.raises(m["PanelRefusal"], match="route_unqualified"):
            m["panel_gate_evidence"](coordinator, round_id, "codex")


def test_panel_witness_repair_preserves_hold_and_rejects_relatch(panel, monkeypatch):
    m, settings, *_ = panel
    coordinator = settings["coordinator"]
    accept_panel(panel)
    _, grant, _ = panel_verification(panel, "full")
    write = coordinator.write_witness
    def failed_write(_):
        raise OSError("interrupted after database commit")
    monkeypatch.setattr(coordinator, "write_witness", failed_write)
    with pytest.raises(m["PanelRefusal"], match="safety_state_unavailable"):
        with coordinator.transaction() as state:
            coordinator.incident(state, grant.round_id, "codex", "boundary_violation")
    monkeypatch.setattr(coordinator, "write_witness", write)
    with pytest.raises(m["PanelRefusal"], match="safety_state_unavailable"):
        with coordinator.transaction():
            pass
    coordinator.recover_witness(owner_ruling="fixture recovery")
    with coordinator.transaction() as state:
        assert state["seats"]["codex"]["hold"]
        assert state["rounds"][grant.round_id]["eligibility"] == "held"
    coordinator.database.unlink()
    coordinator.witness.unlink()
    with pytest.raises(m["PanelRefusal"], match="safety_state_unavailable"):
        coordinator.initialize(owner_ruling="must not erase prior state")


def test_panel_recover_interrupted_attempt_is_not_gate_evidence(panel):
    m, settings, *_ = panel
    activate_panel_fixture(panel)
    _, grant, result = panel_verification(panel, "full", prefix="crash")
    coordinator = settings["coordinator"]
    with coordinator.transaction() as state:
        state["rounds"][grant.round_id]["attempts"]["codex"] = {"status": "started", "started": True}
    report = m["finalize_panel_round"](coordinator, grant.round_id, recover=True)
    assert report["eligibility"] == "interrupted"
    assert report["attempts"]["codex"]["status"] == "interrupted"
    assert report["attempts"]["claude"]["reason"] == "round_halted"
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        m["review_frozen_packet"](m["panel_fixture"]("qualification-v1", "full"),
                                   admission=result.admissions[0], timeout_seconds=1)


def test_panel_gate_rejects_single_success_and_unrecorded_exception(panel, tmp_path):
    m, settings, _, unavailable, _ = panel
    activate_panel_fixture(panel, enlarged=True)
    packet, grant, _ = project_panel_fixture(panel, tmp_path, "partial-gate")
    result = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    first, *remaining = result.admissions
    assert m["review_frozen_packet"](packet, admission=first, timeout_seconds=1).status == "completed"
    unavailable.update(admission.recipient.seat for admission in remaining)
    for admission in remaining:
        assert m["review_frozen_packet"](packet, admission=admission, timeout_seconds=1).reason == "route_unavailable"
    coordinator = settings["coordinator"]
    m["finalize_panel_round"](coordinator, grant.round_id)
    with pytest.raises(m["PanelRefusal"], match="route_unqualified"):
        m["panel_gate_evidence"](coordinator, grant.round_id, "codex")
    bogus = grant._replace(round_id="unrecorded", purpose="single_reviewer_exception",
                           recipients=(grant.recipients[0],))
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        m["preflight_panel_round"](packet, settings=settings, authorization=bogus)


def test_panel_api_transport_serializes_and_maps_network_failure(panel, monkeypatch):
    import http.client
    import io
    import urllib.request

    m, settings, *_ = panel
    pin = settings["pins"]["glm"]
    monkeypatch.setenv("ZAI_API_KEY", "synthetic-key")
    packet = m["panel_fixture"]("qualification-v1", "full")
    unbound = m["panel_api_transport"](pin)
    assert not unbound.available()
    with pytest.raises(m["PanelRefusal"], match="effort_unverified"):
        unbound.send(unbound.project(packet.payload, m["panel_recipient"](pin, 0, "full")), 1)
    pin = pin._replace(effort_contract_digest=m["panel_api_effort_contract"](pin))
    transport = m["panel_api_transport"](pin)
    assert transport.available()
    projection = transport.project(packet.payload, m["panel_recipient"](pin, 0, "full"))
    requests = []

    class Opener:
        def open(self, request, timeout):
            requests.append(json.loads(request.data))
            if len(requests) == 1:
                raise http.client.IncompleteRead(b"truncated")
            return io.BytesIO(m["panel_json"]({
                "model": pin.model, **({"reasoning_effort": "high"} if len(requests) == 2 else {}),
                "choices": [{"finish_reason": "stop", "message": {"content": "VERDICT: READY"}}],
            }))

    monkeypatch.setattr(urllib.request, "build_opener", lambda *args: Opener())
    assert transport.send(projection, 1).status == "provider_error"
    response = transport.send(projection, 1)
    assert (response.status, response.effort, response.effort_evidence) == ("completed", "high", "provider_observed")
    attested = transport.send(projection, 1)
    assert (attested.effort, attested.effort_evidence) == ("high", "contract_attested")
    assert all(req["messages"][0]["content"].encode() == packet.payload for req in requests)
    assert "VERDICT: READY" in json.loads(packet.payload)["answer_instruction"]


def test_panel_diff_requires_moving_reference(panel, tmp_path):
    m, settings, *_ = panel
    root = (tmp_path / "branch").resolve()
    root.mkdir()
    subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
    def commit_file(text):
        (root / "script.py").write_text(text)
        subprocess.run(["git", "-C", str(root), "add", "script.py"], check=True)
        subprocess.run(["git", "-C", str(root), "-c", "user.name=Fixture", "-c",
                        "user.email=fixture@example.invalid", "commit", "-qm", "fixture"], check=True)
        return m["git"](root, "rev-parse", "HEAD").stdout.strip()
    base = commit_file("print(1)\n")
    head = commit_file("print(2)\n")
    round_dir = root / "review"
    round_dir.mkdir()
    diff = round_dir / "diff.patch"
    diff.write_text(m["git"](root, "diff", base, head).stdout)
    brief = {"subject": "phase", "question": "Review the frozen fixture.", "claims": [], "pr": None,
             "base": base, "head": head, "dirty": False, "files": [{"path": "review/diff.patch", "sha256": m["sha256"](diff)}],
             "notes": [], "deleted": [], "left_out": [], "panel_profile": "full",
             "answer_contract": {"form": "text"}}
    (round_dir / "BRIEF.md").write_text(m["brief_text"](root, round_dir, brief))
    with pytest.raises(m["PanelRefusal"], match="unsafe_input"):
        m["freeze_panel_packet"](root, round_dir, brief)
    packet = m["freeze_panel_packet"](root, round_dir, brief | {"panel_refs": {"refs/heads/main": head}})
    packet.verify()
    commit_file("print(3)\n")
    with pytest.raises(m["PanelRefusal"], match="stale_subject"):
        packet.verify()


def test_review_panel_scheduler_bounds_concurrency_and_orders_gate_seat(panel):
    import threading

    m, settings, seen, _, _ = panel
    accept_panel(panel)
    seen.clear()
    lock = threading.Lock()
    active = 0
    peak = 0
    started = []
    for name, adapter in settings["transports"].items():
        def send(projection, timeout, adapter=adapter, name=name):
            nonlocal active, peak
            with lock:
                active += 1
                peak = max(peak, active)
                started.append(name)
            try:
                time.sleep(0.06)
                return adapter.send(projection, timeout)
            finally:
                with lock:
                    active -= 1
        settings["transports"][name] = adapter._replace(send=send)
    for profile in m["PANEL_PROFILES"]:
        started.clear()
        seen.clear()
        packet, grant, admitted = panel_verification(panel, profile)
        report = m["run_panel_round"](packet, admitted, gate_seat="agy")
        assert report["eligibility"] == "eligible"
        assert "agy" in started[:3]
        assert len(started) == len(set(started)) == 7
        assert all(request.payload == packet.payload for _, request in seen)
        assert m["finalize_panel_round"](settings["coordinator"], grant.round_id) == report
        summary = m["panel_synthesis"](report, [])
        assert summary["completed"] == 7 and summary["packet_sha256"] == packet.sha256
    assert 1 < peak <= 3


def test_review_panel_scheduler_deadline_stops_pending_and_keeps_report(panel):
    import threading

    m, settings, seen, _, _ = panel
    accept_panel(panel)
    seen.clear()
    release = threading.Event()
    for name, adapter in settings["transports"].items():
        def send(projection, timeout, adapter=adapter):
            release.wait(timeout=1)
            return adapter.send(projection, timeout)
        settings["transports"][name] = adapter._replace(send=send)
    packet, grant, admitted = panel_verification(panel, "light")
    try:
        report = m["run_panel_round"](packet, admitted, deadline_seconds=0.15)
        assert report["eligibility"] == "interrupted"
        statuses = [answer["status"] for answer in report["attempts"].values()]
        assert statuses.count("refused") >= 4
        assert len(statuses) == 7
    finally:
        release.set()
    deadline = time.monotonic() + 2
    while len(seen) < statuses.count("interrupted") and time.monotonic() < deadline:
        time.sleep(0.01)
    assert len(seen) <= 3
    assert m["finalize_panel_round"](settings["coordinator"], grant.round_id) == report


def test_review_panel_synthesis_validates_evidence_and_renders_coverage(panel, tmp_path):
    m, _, _, _, _ = panel
    responses = {"codex": "The receipt can be replayed.", "claude": "Replaying the receipt is rejected.",
                 "kimi": "The receipt can be replayed."}
    report = {"purpose": "project_panel", "eligibility": "eligible", "packet": "a" * 64,
              "attempts": {seat: {"status": "completed", "answer": answer} for seat, answer in responses.items()}}
    def citation(seat, stance="support"):
        answer = responses[seat]
        return {"seat": seat, "quote": answer, "stance": stance, "sha256": m["panel_digest"](answer.encode())}
    clusters = [
        {"id": "a", "claim": "Replay is possible", "citations": [citation("codex"), citation("kimi")]},
        {"id": "b", "claim": "Observed clash", "citations": [citation("codex"), citation("claude", "refute")]},
        {"id": "c", "claim": "One observation", "citations": [citation("codex")]},
        {"id": "d", "claim": "Unresolved match", "unresolved": True, "citations": [citation("claude", "refute")]},
    ]
    expected = ["agreed", "contested", "single-reviewer", "unresolved"]
    result = m["panel_synthesis"](report, clusters)
    assert [finding["status"] for finding in result["findings"]] == expected
    assert result["coverage"] == "sufficient"
    fake = clusters[2] | {"citations": [citation("codex") | {"quote": "invented"}]}
    with pytest.raises(m["PanelRefusal"], match="answer_invalid"):
        m["panel_synthesis"](report, [fake])
    del report["attempts"]["kimi"]
    result = m["panel_synthesis"](report, [])
    assert result["coverage"] == "insufficient" and result["roster"] == 7
    assert result["completed"] == 2
    assert not result["findings"]
    assert result["outcomes"]["kimi"] == "missing"
    with pytest.raises(m["PanelRefusal"], match="answer_invalid"):
        m["panel_synthesis"](report | {"eligibility": "held"}, [clusters[2]])


def test_review_panel_published_helper_reads_authoritative_state(panel, tmp_path):
    m, settings, _, _, _ = panel
    activate_panel_fixture(panel, enlarged=True)
    packet, grant, _ = project_panel_fixture(panel, tmp_path, "real-local-report")
    admitted = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    report = m["run_panel_round"](packet, admitted)
    assert m["panel_synthesis"](report, [])["coverage"] == "sufficient"
    coordinator = settings["coordinator"]
    claims = tmp_path / "claims.json"
    claims.write_text("[]")
    project_root = tmp_path / "configured"
    project_root.mkdir()
    subprocess.run(["git", "init", "-q", str(project_root)], check=True)
    config_dir = project_root / ".devtools"
    config_dir.mkdir()
    (config_dir / "review_tool.settings.json").write_text(json.dumps({
        "panel_coordinator": {"database": str(coordinator.database), "witness": str(coordinator.witness),
                              "project": coordinator.project}}))
    args = ["panel-synthesis", "--round-id", grant.round_id, "--clusters", str(claims)]
    for product in ("dvtm", "dvtp"):
        plugin = ROOT / "plugins" / product / "skills"
        assert (plugin / "review-panel" / "SKILL.md").is_file()
        result = subprocess.run([sys.executable, str(plugin / "process-phase/scripts/review_tool.py"), *args],
                                cwd=project_root, check=True, capture_output=True, text=True)
        assert json.loads(result.stdout) == m["panel_synthesis"](report, [])
    claims.write_text('[{"id":"x","claim":"Invented","citations":[]}]')
    result = subprocess.run([sys.executable, str(ROOT / "plugins/dvtm/skills/process-phase/scripts/review_tool.py"), *args],
                            cwd=project_root, capture_output=True, text=True)
    assert result.returncode == 2 and "answer_invalid" in result.stderr


def test_review_panel_late_timeout_keeps_earlier_results(panel):
    m, settings, _, _, _ = panel
    accept_panel(panel)
    for seat, adapter in settings["transports"].items():
        def send(projection, timeout, adapter=adapter, seat=seat):
            if seat == "deepseek":
                return m["PanelResponse"]("timeout", None, None, projection.effort,
                                          projection.policy_digest, m["panel_digest"](projection.payload))
            return adapter.send(projection, timeout)
        settings["transports"][seat] = adapter._replace(send=send)
    packet, _, admitted = panel_verification(panel, "light")
    report = m["run_panel_round"](packet, admitted)
    assert report["eligibility"] == "eligible"
    assert report["attempts"]["deepseek"]["reason"] == "deadline_exceeded"
    assert sum(row["status"] == "completed" for row in report["attempts"].values()) == 6


def test_review_panel_rejects_invalid_schedule_without_stranding_round(panel):
    m, settings, seen, _, _ = panel
    accept_panel(panel)
    seen.clear()
    packet, grant, admitted = panel_verification(panel, "light", prefix="invalid")
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        m["run_panel_round"](packet, admitted, gate_seat="unrecognized")
    report = m["current_panel_report"](settings["coordinator"], grant.round_id)
    assert report["eligibility"] == "refused"
    assert len(report["attempts"]) == 7 and not seen


def test_review_panel_declines_dispatch_after_admission_budget_is_gone(panel, monkeypatch):
    from types import SimpleNamespace

    m, settings, seen, _, _ = panel
    accept_panel(panel)
    seen.clear()
    packet, _, admitted = panel_verification(panel, "light", prefix="skipped")
    clock = iter((0.0, 0.57))
    monkeypatch.setitem(m["run_panel_round"].__globals__, "time", SimpleNamespace(monotonic=lambda: next(clock)))
    report = m["run_panel_round"](packet, admitted, deadline_seconds=0.6)
    assert report["eligibility"] == "refused" and not seen
    assert {row["reason"] for row in report["attempts"].values()} == {"deadline_exceeded"}


def test_review_panel_rejects_trivial_substring(panel):
    m, _, _, _, _ = panel
    answer = "The receipt can be replayed."
    report = {"purpose": "project_panel", "eligibility": "eligible", "packet": "a" * 64,
              "attempts": {"codex": {"status": "completed", "answer": answer}}}
    claim = [{"id": "fabricated", "claim": "Wrong", "citations": [
        {"seat": "codex", "quote": "e", "stance": "support", "sha256": m["panel_digest"](answer.encode())}]}]
    with pytest.raises(m["PanelRefusal"], match="answer_invalid"):
        m["panel_synthesis"](report, claim)


def configure_panel(root, coordinator):
    settings = root / ".devtools/review_tool.settings.json"
    settings.parent.mkdir(exist_ok=True)
    settings.write_text(json.dumps({"panel_policy": "required", "panel_coordinator": {
        "database": str(coordinator.database), "witness": str(coordinator.witness), "project": coordinator.project}}))


def test_panel_caller_gate_binds_brief_checkout_driver_and_purpose(panel, tmp_path):
    m, settings, _, _, responses = panel
    activate_panel_fixture(panel, enlarged=True)
    responses.update({s: {"status": "timeout"} for s in m["PANEL_SEATS"][3:]})
    packet, grant, document = project_panel_fixture(panel, tmp_path, "caller-gate")
    root = document.parent
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    configure_panel(root, settings["coordinator"])
    round_dir = root / "review"
    brief = {"subject": "spec", "question": "Review the frozen document.", "claims": [], "pr": None,
             "base": None, "head": "", "dirty": False, "files": [{"path": "spec.md", "sha256": m["sha256"](document)}],
             "notes": [], "deleted": [], "left_out": []}
    (round_dir / "brief.json").write_text(json.dumps(brief))
    admitted = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    m["run_panel_round"](packet, admitted)
    coordinator = settings["coordinator"]
    state_before = (coordinator.database.read_bytes(), coordinator.witness.read_bytes())
    options = ["review", "--verdict", "READY", "--verdict", "REVISE"]
    gate = ["panel-gate", *options, "--round-id", grant.round_id, "--driver", "claude",
            "--packet-sha256", packet.sha256]
    synced = root / ".claude/skills/process-phase/scripts/review_tool.py"
    synced.parent.mkdir(parents=True)
    synced.write_bytes((ROOT / "skills/milestone/process-phase/scripts/review_tool.py").read_bytes())
    targets = [synced, *(ROOT / f"plugins/{product}/skills/process-phase/scripts/review_tool.py"
                         for product in ("dvtm", "dvtp"))]
    for script in targets:
        def call(*args, cwd=root):
            return subprocess.run([sys.executable, str(script), *args], cwd=cwd, capture_output=True, text=True)

        prepared = call("panel-prepare", *options)
        assert prepared.returncode == 0, prepared.stderr
        assert json.loads(prepared.stdout)["packet_sha256"] == packet.sha256
        result = call(*gate)
        assert result.returncode == 0, result.stderr
        evidence = json.loads(result.stdout)
        assert evidence["purpose"] == "project_panel"
        assert evidence["gate_seat"] == "codex" and evidence["roster_size"] == 7
        assert evidence["packet_sha256"] == packet.sha256
        policy = root / ".devtools/review_tool.settings.json"
        original = policy.read_text()
        policy.write_text(json.dumps(dict(json.loads(original), panel_minimum=4)))
        assert call(*gate).returncode == 2
        policy.write_text(original)
        assert call(*gate, "--driver", "codex").returncode == 2
        assert call(*gate, "--purpose", "single_reviewer_exception").returncode == 2
        assert call(*gate, "--packet-sha256", "0" * 64).returncode == 2
        for legacy in (("run", "review", "--dry-run"), ("post", "review"), ("status", "review")):
            refused = call(*legacy)
            assert refused.returncode == 2 and "coordinator-backed" in refused.stderr
    assert (coordinator.database.read_bytes(), coordinator.witness.read_bytes()) == state_before
    nested = root / "review"
    refused = call("run", "absent", "--dry-run", cwd=nested)
    assert refused.returncode == 2 and "coordinator-backed" in refused.stderr
    document.write_text("Changed project document")
    assert call(*gate).returncode == 2
    (root / ".devtools/review_tool.settings.json").write_text('{"panel_policy":"legacy"}')
    assert "requires panel_policy" in call(*gate).stderr


def test_panel_caller_requires_exact_checkout_even_for_matching_bytes(panel, tmp_path):
    m, settings, *_ = panel
    activate_panel_fixture(panel, enlarged=True)
    packet, grant, _ = project_panel_fixture(panel, tmp_path, "checkout-binding")
    admitted = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    m["run_panel_round"](packet, admitted)
    copy = tmp_path / "other-project"
    copy.mkdir()
    (copy / "spec.md").write_bytes((packet.root / "spec.md").read_bytes())
    runtime = {"panel_coordinator": {"database": str(settings["coordinator"].database),
                                    "witness": str(settings["coordinator"].witness),
                                    "project": settings["coordinator"].project}}
    assert m["read_panel_gate"](runtime, packet, grant.round_id, "claude", packet.sha256)["gate_seat"] == "codex"
    with pytest.raises(m["PanelRefusal"], match="authorization_invalid"):
        m["read_panel_gate"](runtime, packet._replace(root=copy), grant.round_id, "claude", packet.sha256)


@pytest.mark.parametrize("subject", ["pr", "spec"])
def test_panel_pr_prepare_pins_remote_head_and_base(project, monkeypatch, subject):
    m = __import__("runpy").run_path(str(ROOT / "skills/milestone/process-phase/scripts/review_tool.py"))
    root = project.resolve()
    def git(*args):
        return subprocess.check_output(["git", "-c", "core.hooksPath=/dev/null", *args],
                                       cwd=root, text=True).strip()

    base = git("rev-parse", "HEAD")
    (root / "src/app.py").write_text("def total():\n    return 2\n")
    git("add", "src/app.py")
    git("commit", "-qm", "candidate")
    head = git("rev-parse", "HEAD")
    refs = ("refs/heads/review-base", "refs/heads/review-head")
    git("update-ref", refs[0], base)
    git("update-ref", refs[1], head)
    pr = {"number": 7, "url": "https://example.test/pr/7", "title": "One diff",
          "headRefOid": head, "baseRefOid": base}
    scope = m["panel_caller_packet"].__globals__
    def gh(args):
        if args[:2] == ["pr", "diff"]:
            return git("diff", base, head)
        assert args == ["pr", "view", "7", "--json", "number,url,title,headRefOid,baseRefOid"]
        return json.dumps(pr)
    monkeypatch.setitem(scope, "run_gh", gh)
    monkeypatch.chdir(root)
    assert m["main"](["brief", "review", "--subject", subject, "--pr", "7", "--file", "src/app.py",
                      "--question", "Review this diff."]) == 0
    out, brief = m["load_brief"]("review")
    packet = m["panel_caller_packet"](root, out, brief, "full", refs)
    assert json.loads(packet.inventory)["refs"][refs[1]] == head
    with pytest.raises(m["PanelRefusal"], match="stale_subject"):
        m["panel_caller_packet"](root, out, brief, "full", (refs[0], "refs/missing"))
    pr["baseRefOid"] = head
    with pytest.raises(m["PanelRefusal"], match="stale_subject"):
        m["panel_caller_packet"](root, out, brief, "full", refs)


def test_panel_dedup_uses_bound_coordinator_answer_end_to_end(panel, tmp_path):
    from test_tools import commit as commit_phase_project, new_project, phase, planned

    m, settings, _, _, overrides = panel
    activate_panel_fixture(panel, enlarged=True)
    root = new_project(tmp_path)
    planned(root)
    commit_phase_project(root)
    base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    (root / "src/widget/panel_audit.py").write_text("def checked():\n    return 1\n")
    commit_phase_project(root)
    tip = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    coordinator = settings["coordinator"]
    configure_panel(root, coordinator)
    args = ("dedup-audit", "01-01", "--base", base, "--candidate", tip, "--driver", "codex")
    code, envelope = phase(root, *args)
    assert code == 0, envelope
    audit = envelope["data"]
    round_dir = root / audit["folder"] / "review"
    packet = m["panel_caller_packet"](root, round_dir, json.loads((round_dir / "brief.json").read_bytes()), "full")
    prepared = subprocess.check_output(audit["run"], cwd=root, text=True)
    assert json.loads(prepared)["packet_sha256"] == packet.sha256
    with coordinator.transaction() as state:
        recipients = tuple(m["panel_recipient"](settings["pins"][seat], state["seats"][seat]["generation"], "full")
                           for seat in m["PANEL_SEATS"])
    grant = m["PanelAuthorization"]("dedup-fixture", "project_panel", packet.sha256, "full", recipients, "claude")
    coordinator.authorize(grant, owner_ruling="local test authorization")
    rows = [dict(id=row["id"], verdict="ok", search="existing capability", counterpart=None,
                 reason="no competing implementation") for row in audit["inventory"]]
    raw = json.dumps({"packet_sha256": audit["packet_sha256"], "rows": rows})
    file_hash = hashlib.sha256((root / audit["folder"] / "packet.json").read_bytes()).hexdigest()
    for named, accepted in ((file_hash, True), ("0" * 64, False)):  # #125: the brief names the file hash
        answer = json.dumps({"packet_sha256": named, "rows": rows})
        assert m["panel_answer"](packet, f"```json\n{answer}\n```") is accepted
    for seat in m["PANEL_SEATS"]:
        overrides[seat] = {"answer": f"```json\n{raw}\n```"}
    admitted = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
    assert m["run_panel_round"](packet, admitted)["eligibility"] == "eligible"
    binding = round_dir / "panel-round.json"
    binding.write_text(json.dumps({"round_id": grant.round_id, "packet_sha256": packet.sha256}))
    code, envelope = phase(root, "check", "--dedup", "01-01")
    assert code == 0, envelope
    evidence = envelope["data"]["audit"]["evidence"]
    assert evidence == {"kind": "project_panel", "round_id": grant.round_id,
                        "packet_sha256": packet.sha256, "gate_seat": "claude"}
    binding.write_text(json.dumps({"round_id": grant.round_id, "packet_sha256": "0" * 64}))
    code, envelope = phase(root, "check", "--dedup", "01-01")
    assert code == 1 and "authorization_invalid" in json.dumps(envelope)



def test_panel_gate_requires_configured_panel(project):
    code, detail = review(project, "panel-gate", "absent", "--round-id", "other",
                          "--packet-sha256", "0" * 64, "--driver", "codex")
    assert code == 2 and "requires panel_policy" in detail


def test_panel_read_transaction_refuses_state_mutation(panel):
    m, settings, *_ = panel
    coordinator = settings["coordinator"]
    before = coordinator.witness.read_bytes()
    with pytest.raises(m["PanelRefusal"], match="safety_state_unavailable"):
        with coordinator.transaction(read_only=True) as state:
            state["project"] = "rewritten"
    assert coordinator.witness.read_bytes() == before


def synthetic_campaign(module, settings):
    """Four fixed one-use rounds share the same persistent synthetic-only coordinator."""
    coordinator = settings["coordinator"]
    qualification = {}
    for purpose in ("qualification", "panel_verification"):
        for profile in module["PANEL_PROFILES"]:
            packet = module["panel_fixture"]("qualification-v1", profile)
            round_id = f"synthetic-v1-{purpose}-{profile}"
            with coordinator.transaction(read_only=True) as state:
                recipients = tuple(module["panel_recipient"](settings["pins"][seat],
                                   state["seats"][seat]["generation"], profile) for seat in module["PANEL_SEATS"])
                previous = state["rounds"].get(round_id)
                authorized = round_id in state["authorizations"]
            grant = module["PanelAuthorization"](round_id, purpose, packet.sha256, profile, recipients)
            if previous is None:
                auth = None
                if purpose == "qualification":
                    offline = tuple((r.seat, settings["offline"][profile][r.seat]) for r in recipients)
                    for seat, digest in offline:
                        coordinator.record_offline(settings["pins"][seat], profile, digest,
                                                   owner_ruling="approved synthetic route configuration")
                    auth = module["QualificationAuthorization"](grant, packet.fixture_id, len(packet.payload),
                                                               len(packet.payload), offline)
                if not authorized:
                    coordinator.authorize(grant, qualification=auth, owner_ruling="28-call synthetic check")
                if auth:
                    admitted = module["preflight_synthetic_qualification"](packet.fixture_id, settings=settings,
                                                                           authorization=auth)
                else:
                    admitted = module["preflight_panel_verification"](packet.fixture_id, settings=settings,
                                                                       authorization=grant)
                previous = module["run_panel_round"](packet, admitted)
            assert previous["eligibility"] == "eligible", (round_id, previous["eligibility"])
            assert previous["packet"] == packet.sha256
            assert previous["recipients"] == {r.seat: r._asdict() for r in recipients}
            assert {s: a["status"] for s, a in previous["attempts"].items()} == {
                r.seat: "completed" for r in recipients}
            if purpose == "qualification":
                qualification[profile] = round_id
        if purpose == "qualification":
            for recipient in recipients:
                coordinator.accept_pin(settings["pins"][recipient.seat], recipient.seat_generation, qualification,
                                       owner_ruling="synthetic verification only")


def test_synthetic_campaign_budget_and_replay(panel):
    module, settings, seen, *_ = panel
    settings["offline"] = {p: {seat: "d" * 64 for seat in module["PANEL_SEATS"]} for p in module["PANEL_PROFILES"]}
    synthetic_campaign(module, settings)
    assert len(seen) == 28
    synthetic_campaign(module, settings)
    assert len(seen) == 28


@pytest.mark.parametrize(("seat", "driver", "model", "light_effort"), [
    ("glm", "codex", "gpt-6.2-sol", "medium"),
    ("qwen", "claude", "claude-sonnet-5-5", "medium"),
    ("deepseek", "agy", AGY_MODEL, "high"),
])
def test_replacement_route_reuses_native_cli_controls(panel, tmp_path, seat, driver, model, light_effort):
    module, settings, *_ = panel
    old = settings["pins"][seat]
    pin = old._replace(transport="cli", cli_driver=driver, endpoint=module["PANEL_ENDPOINTS"][driver],
                       backend=None, model=model)
    assert pin.digest() != old.digest()
    assert pin.effort("light") == light_effort
    assert pin.effort("full") == "high"
    for profile in module["PANEL_PROFILES"]:
        args, controls = module["panel_cli_recipe"](pin, profile, tmp_path)
        assert model in args
        original = settings["pins"][driver]._replace(model=model)
        assert (args, controls) == module["panel_cli_recipe"](original, profile, tmp_path)
    with pytest.raises(module["PanelRefusal"], match="route_unqualified"):
        module["panel_api_transport"](pin)
    with pytest.raises(module["PanelRefusal"], match="route_unqualified"):
        pin._replace(endpoint=old.endpoint).digest()


def synthetic_cli_response(module, projection, report):
    """Validate the trusted bridge's decoded wire observation against the admitted request."""
    expected = {
        "payload": projection.payload.decode("utf-8"),
        "endpoint": projection.endpoint,
        "model": projection.model,
        "effort": projection.effort,
        "policy_digest": projection.policy_digest,
        "tools": [],
    }
    if not isinstance(report, dict) or report.get("observed_request") != expected:
        return module["PanelResponse"]("invalid_response", None, None, projection.effort, None, None)
    try:
        response = module["PanelResponse"](**report["response"])
    except (KeyError, TypeError):
        return module["PanelResponse"]("invalid_response", None, None, projection.effort, None, None)
    if response.effort_evidence != "provider_observed":
        return response._replace(effort=None)
    return response


@pytest.mark.parametrize("seat", ["codex", "claude", "kimi", "agy"])
def test_synthetic_cli_response_binds_wire_observation(panel, seat):
    module, settings, *_ = panel
    pin = settings["pins"][seat]
    packet = module["panel_fixture"]("qualification-v1", "light")
    recipient = module["panel_recipient"](pin, 0, "light")
    adapter = settings["transports"][seat]
    projection = adapter.project(packet.payload, recipient)
    response = adapter.send(projection, 1)._replace(effort_evidence="provider_observed")
    observed = projection._asdict() | {"payload": projection.payload.decode(), "tools": []}
    del observed["backend"]
    report = {"observed_request": observed, "response": response._asdict()}
    assert synthetic_cli_response(module, projection, report) == response
    for key, drift in {"payload": "extra context", "endpoint": "https://wrong.test",
                       "model": "wrong-model", "effort": "xhigh", "tools": ["shell"],
                       "policy_digest": "bad"}.items():
        invalid = report | {"observed_request": observed | {key: drift}}
        assert synthetic_cli_response(module, projection, invalid).policy_digest is None
    report["response"]["effort_evidence"] = None
    assert synthetic_cli_response(module, projection, report).effort is None


def test_panel_live_synthetic(request):
    """Opt in by selecting the exact node and supplying the approved route manifest."""
    if not any(arg.endswith("::test_panel_live_synthetic") for arg in request.config.args):
        pytest.skip("select the live synthetic node explicitly")
    import runpy
    import tempfile

    module = runpy.run_path(str(ROOT / "skills/milestone/process-phase/scripts/review_tool.py"))
    home = Path.home() / ".local/state/dev-tools/review-panel-synthetic-v1"
    manifest = home / "routes.json"
    if not manifest.is_file():
        pytest.fail(f"missing live route configuration: {manifest}; zero dispatches")
    routes = json.loads(manifest.read_bytes())
    assert set(routes) == set(module["PANEL_SEATS"])
    unavailable = {seat: route["missing_evidence"] for seat, route in routes.items()
                   if "missing_evidence" in route}
    if unavailable:
        pytest.fail(f"route preflight refused before dispatch: {unavailable}", pytrace=False)
    models = json.loads((ROOT / ".devtools/review_tool.settings.json").read_bytes())
    expected_replacements = {"glm": ("codex", "gpt-6.2-sol"),
                             "qwen": ("claude", "claude-sonnet-5-5"),
                             "deepseek": ("agy", AGY_MODEL)}
    settings = {"pins": {}, "transports": {}, "offline": {"light": {}, "full": {}}}

    def cli_transport(pin, bridge):
        def invoke(operation, data, timeout):
            if module["sha256"](bridge) != pin.launcher_digest:
                pytest.fail(f"{pin.seat} launcher digest changed")
            with tempfile.TemporaryDirectory() as scratch:
                run = subprocess.run([str(bridge), operation], cwd=scratch,
                                     env={"PATH": "/usr/bin:/bin", "HOME": scratch},
                                     input=module["panel_json"](data), capture_output=True, timeout=timeout)
            if run.returncode:
                raise RuntimeError(f"{pin.seat} {operation} exited {run.returncode}")
            return json.loads(run.stdout)

        def available():
            controls = invoke("preflight", pin._asdict(), 15)
            return controls == {"pin_digest": pin.digest(), "tools": [], "read_only": True,
                                "single_request": True, "observe_final_request": True,
                                "efforts": {p: pin.effort(p) for p in module["PANEL_PROFILES"]}}

        def project(payload, recipient):
            return module["PanelProjection"](payload, pin.endpoint, pin.backend, pin.model,
                                             recipient.native_effort, pin.policy_digest)

        def send(projection, timeout):
            result = invoke("send", projection._asdict() | {"payload": projection.payload.decode()}, timeout)
            return synthetic_cli_response(module, projection, result)

        return module["PanelTransport"](pin.digest(), available, project, send)

    for seat, route in routes.items():
        pin = module["RoutePin"](**route["pin"])
        pin.validate()
        assert pin.seat == seat and pin.transport == "cli"
        assert (pin.driver(), pin.model) == expected_replacements.get(seat, (seat, models[seat + "_model"]))
        for profile in module["PANEL_PROFILES"]:
            proof = route["offline"][profile]
            path = Path(proof["path"])
            assert path.is_absolute() and module["sha256"](path) == proof["sha256"]
            settings["offline"][profile][seat] = proof["sha256"]
        bridge = Path(route["bridge"])
        assert bridge.is_absolute() and module["sha256"](bridge) == pin.launcher_digest
        transport = cli_transport(pin, bridge)
        assert transport.available(), f"{seat} unavailable; initial preflight refused"
        settings["pins"][seat] = pin
        settings["transports"][seat] = transport

    directory = home / "campaign"
    witness = directory / "witness"
    coordinator = module["PanelCoordinator"](directory / "state.db", witness / "head", "synthetic-v1")
    try:
        directory.mkdir(mode=0o700)
    except FileExistsError:
        pass
    else:
        witness.mkdir(mode=0o700)
        coordinator.initialize(owner_ruling="dedicated synthetic-only campaign, 28 sends maximum")
    settings["coordinator"] = coordinator
    synthetic_campaign(module, settings)


@pytest.mark.parametrize("driver", ["codex", "claude", "kimi", "agy"])
def test_panel_wire_gateway_validates_and_consumes_one_request(panel, driver):
    from concurrent.futures import ThreadPoolExecutor

    module, settings, *_ = panel
    pin = settings["pins"][driver]
    packet = module["panel_fixture"]("qualification-v1", "full").payload
    text = packet.decode()
    model = pin.model
    if driver == "codex":
        path = "/v1/responses"
        body = {"model": model, "reasoning": {"effort": "high"},
                "input": [{"role": "user", "content": [{"type": "input_text", "text": text}]}]}
    elif driver == "claude":
        path = "/v1/messages?beta=true"
        body = {"model": model, "output_config": {"effort": "high"},
                "messages": [{"role": "user", "content": text}]}
    elif driver == "kimi":
        path = "/v1/chat/completions"
        body = {"model": model, "thinking": {"type": "enabled", "effort": "high"},
                "messages": [{"role": "user", "content": text}]}
    else:
        path = f"/v1beta/models/{model}:streamGenerateContent?alt=sse"
        body = {"generationConfig": {"thinkingConfig": {"thinkingLevel": "HIGH"}},
                "contents": [{"role": "user", "parts": [{"text": text}]}],
                "tools": [{"functionDeclarations": []}]}
    raw = module["panel_json"](body)
    wire_digest = module["panel_digest"](raw)
    gateway = module["PanelWireAdmission"](pin, "full", packet, path, wire_digest)
    forwarded = []

    def forward(data):
        forwarded.append(data)
        raise OSError("mock upstream connection failed after sending")

    for change in (body | {"context": "unexpected"}, body | {"tools": [{"name": "shell"}]}):
        with pytest.raises(module["PanelRefusal"], match="control_mismatch"):
            gateway.send(path, module["panel_json"](change), forward)
    with pytest.raises(module["PanelRefusal"], match="control_mismatch"):
        gateway.send("/wrong", raw, forward)
    with pytest.raises(module["PanelRefusal"], match="control_mismatch"):
        gateway.send(path, b'{"tools":[],' + raw[1:-1] + b',"tools":[]}', forward)
    assert not forwarded

    def send(_):
        try:
            gateway.send(path, raw, forward)
        except (OSError, module["PanelRefusal"]) as error:
            return str(error)

    with ThreadPoolExecutor(max_workers=3) as workers:
        outcomes = list(workers.map(send, range(3)))
    assert outcomes.count("mock upstream connection failed after sending") == 1
    assert outcomes.count("authorization_invalid") == 2
    assert forwarded == [raw]


def test_panel_wire_gateway_listens_only_on_private_local_path(panel):
    import urllib.error
    import urllib.request

    module, settings, *_ = panel
    pin = settings["pins"]["claude"]
    packet = module["panel_fixture"]("qualification-v1", "full").payload
    body = {"model": pin.model, "output_config": {"effort": "high"},
            "messages": [{"role": "user", "content": packet.decode()}]}
    raw = module["panel_json"](body)
    path = "/v1/messages?beta=true"
    admission = module["PanelWireAdmission"](pin, "full", packet, path, module["panel_digest"](raw))
    calls = []

    def forward(data):
        calls.append(data)
        return 200, "application/json", b'{"result":"fixture"}'

    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with module["panel_wire_gateway"](admission, forward) as (url, port):
            with pytest.raises(urllib.error.HTTPError, match="404"):
                opener.open(f"http://127.0.0.1:{port}" + path, data=raw, timeout=2)
            assert not calls
            with opener.open(url + path, data=raw, timeout=2) as response:
                assert response.read() == b'{"result":"fixture"}'
            with pytest.raises(urllib.error.HTTPError, match="400"):
                opener.open(url + path, data=raw, timeout=2)
            assert calls == [raw]
    except PermissionError as error:
        if os.environ.get("DVT_REQUIRE_PANEL_BOUNDARY") == "1":
            pytest.fail(str(error))
        pytest.skip("host sandbox disallows loopback listeners")


def test_synced_required_policy_is_not_relaxed_by_project_settings(project):
    default = project / SCRIPT.replace(".py", ".settings.json")
    coordinator = {"database": "/example/state", "witness": "/example/witness", "project": "fixture"}
    default.write_text(json.dumps({"panel_policy": "required", "panel_coordinator": coordinator}))
    override = project / ".devtools/review_tool.settings.json"
    override.parent.mkdir(exist_ok=True)
    for raw in ('{}', '{"panel_policy":"legacy"}'):
        override.write_text(raw)
        code, detail = review(project, "run", "absent", "--dry-run")
        assert code == 2 and "coordinator-backed" in detail


def test_panel_wire_gateway_closes_admission_on_shutdown(panel):
    module, settings, *_ = panel
    pin = settings["pins"]["claude"]
    packet = module["panel_fixture"]("qualification-v1", "full").payload
    body = {"model": pin.model, "output_config": {"effort": "high"},
            "messages": [{"role": "user", "content": packet.decode()}]}
    raw = module["panel_json"](body)
    path = "/v1/messages?beta=true"
    admission = module["PanelWireAdmission"](pin, "full", packet, path, module["panel_digest"](raw))

    def forward(data):
        pytest.fail("closed gateway forwarded a request")

    try:
        with module["panel_wire_gateway"](admission, forward):
            pass
    except PermissionError as error:
        if os.environ.get("DVT_REQUIRE_PANEL_BOUNDARY") == "1":
            pytest.fail(str(error))
        pytest.skip("host sandbox disallows loopback listeners")
    with pytest.raises(module["PanelRefusal"], match="authorization_invalid"):
        admission.send(path, raw, forward)


def fixture_round(project, out, base=None, files=(), driver="codex", answer="No findings.\nVERDICT: APPROVE\n",
                  *, subject="close"):
    """Render a real installed brief, then supply only local fixture data, never dispatch."""
    import runpy
    helper = project.plugin / "skills/process-phase/scripts/review_tool.py"
    args = ["brief", str(out.relative_to(project.root)), "--subject", "phase" if base else subject,
            "--question", "Try to refute the approved requirements."]
    if base:
        args.extend(["--base", base])
    for path in files:
        args.extend(["--file", str(path.relative_to(project.root))])
    subprocess.run([project.plugin / "bin/dvt-python", helper, *args], check=True, cwd=project.root,
                   env=project.env, capture_output=True)
    m = runpy.run_path(str(helper))
    settings = m["load_settings"](project.root / ".devtools/review_tool.settings.json")
    (out / "FINDINGS.md").write_text("No findings.\n")
    (out / "review.md").write_text(answer)
    if settings["panel_policy"] == "required":
        return
    name = "claude" if driver == "codex" else "codex"
    argv, stdout = m["command"](name, settings)
    run = dict(state="done", reviewer=name, exit=0, model=settings[name + "_model"] or "codex default",
               effort=settings["codex_effort"] if name == "codex" else settings["max_review_effort"],
               argv=argv, stdout=stdout, brief_sha256=m["sha256"](out / "BRIEF.md"),
               review_sha256=m["sha256"](out / "review.md"))
    (out / "run.json").write_text(json.dumps(run))


@pytest.mark.parametrize("side", ["dvtm"])
def test_verified_native_review(tmp_path, side):
    from test_tools import ProgressProject, verified_candidate, attest, git_in, progress_digest
    from test_usage_capture import fixture_driver

    project = ProgressProject(tmp_path, side, "milestone", objectives=True)
    _, _, out = verified_candidate(project)
    good = git_in(project.root, "rev-parse", "HEAD")
    private = fixture_driver(project)
    run = json.loads((out / "run.json").read_bytes())
    brief = json.loads((out / "brief.json").read_bytes())
    for file, value in [("run.json", None), ("run.json", dict(run, reviewer="codex")),
                        ("run.json", dict(run, state="failed")), ("run.json", dict(run, exit=1)),
                        ("run.json", dict(run, model="wrong")), ("brief.json", dict(brief, subject="close")),
                        ("brief.json", dict(brief, files=brief["files"][:1])),
                        ("brief.json", dict(brief, base_commit=project.project)),
                        ("diff.patch", "incomplete"), ("review.md", "edited"), ("BRIEF.md", "edited")]:
        path = out / file
        if value is None:
            path.unlink()
        else:
            path.write_text(json.dumps(value))
        commit(project.root, "damage review artifact", amend=True)
        attest(project, private, error="BAD_REVIEW")
        git_in(project.root, "reset", "--hard", good)

    newer = out.with_name("phase-1-r2")
    newer.mkdir()
    (newer / "FINDINGS.md").write_text("Open blocking finding.")
    commit(project.root, "add incomplete round", amend=True)
    attest(project, private, error="BAD_REVIEW")
    git_in(project.root, "reset", "--hard", good)
    review = out / "review.md"
    review.write_text("F1. Review the fixture.\nVERDICT: CHANGES_REQUESTED\n")
    (out / "run.json").write_text(json.dumps(dict(run, review_sha256=progress_digest(review))))
    commit(project.root, "retain finding", amend=True)
    attest(project, private, error="FINDINGS")
    ledger = out / "FINDINGS.md"
    header = "| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |\n|---|---|---|---|---|---|---|\n"
    for row in ("F1 | Risk | yes | blocking | open | | investigate",
                "F1 | Risk | yes | blocking | deferred | | later", "F1 | Risk | no | blocking | fixed | | case",
                "F1 | Risk | no | other | rejected | | reason", "F2 | Risk | no | blocking | rejected | | reason"):
        ledger.write_text(header + "| " + row + " |\n")
        commit(project.root, "invalid finding disposition", amend=True)
        attest(project, private, error="FINDINGS")
    ledger.write_text(header + "| F1 | Risk | no | blocking | rejected | | Fixture reproduced the expected output. |\n")
    commit(project.root, "reject unreproduced finding", amend=True)
    assert attest(project, private)["reviewer"] == "claude"


def index_review_candidate(project):
    """Admit the fixture source so attestation reaches the review policy."""
    from test_ontology_admission import verify_entry_fixture
    from test_tools import entry

    with (project.root / "docs/components/COMPONENTS.md").open("a") as catalog:
        catalog.write(entry("demo.reader", "Read the answer", "src/reader.py"))
    verify_entry_fixture(project.root, project.plugin / "skills/components/scripts", workflow="milestone",
                         component="demo.reader", positive="read answer")


@pytest.mark.parametrize("side", ["dvtm"])
def test_verified_native_required_panel(panel, tmp_path, side):
    """Read existing synthetic outcomes. Neither a consent record nor a transport gets called."""
    from test_tools import CLOSE, VERIFICATION, ProgressProject, verified_candidate, attest, commit, git_in
    from test_usage_capture import fixture_driver

    p = ProgressProject(tmp_path, side, "milestone", objectives=True)
    m, settings, seen, *_ = panel
    coordinator = settings["coordinator"]
    # Enable the phase policy after the independent plan ruling, before the phase base.
    notes = p.prepare(verification=VERIFICATION, close=CLOSE)
    configure_panel(p.root, coordinator)
    commit(p.root)
    git_in(p.root, "branch", "-f", "main", "HEAD")
    _, _, out = verified_candidate(p, notes=notes, change=index_review_candidate)
    private = fixture_driver(p)
    attest(p, private, error="BAD_REVIEW")
    brief = json.loads((out / "brief.json").read_bytes())
    ref = "refs/tags/review-fixture"
    git_in(p.root, "update-ref", ref, brief["head"])
    packet = m["panel_caller_packet"](p.root, out, brief, "full", [ref])
    binding = dict(ref=ref, round_id="fixture", packet_sha256=packet.sha256)
    (out / "panel-round.json").write_text(json.dumps(binding))
    commit(p.root)
    attest(p, private, error="BAD_REVIEW")
    with coordinator.transaction() as state:
        seats = ("codex", "claude", "kimi")
        state["rounds"]["fixture"] = dict(
            attempts={k: dict(status="completed", answer=(out / "review.md").read_text()) for k in seats},
            purpose="project_panel", eligibility="eligible", gate_bearing="claude", packet=packet.sha256,
            root=str(p.root.resolve()), inventory=json.loads(packet.inventory), seats={s: 0 for s in seats})
        state["seats"]["kimi"]["hold"] = "stale"
    attest(p, private, error="BAD_REVIEW")
    with coordinator.transaction() as state:
        state["seats"]["kimi"]["hold"] = ""
    before = coordinator.database.read_bytes(), coordinator.witness.read_bytes()
    assert attest(p, private)["panel"] is True
    assert before == (coordinator.database.read_bytes(), coordinator.witness.read_bytes())
    assert not seen


def finding_ledger(disposition, repair=""):
    return ("| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |\n"
            "|---|---|---|---|---|---|---|\n"
            f"| F1 | Wrong answer | yes | blocking | {disposition} | {repair} | reader regression |\n")


def fixture_answer(out, answer, ledger="No findings.\n"):
    (out / "review.md").write_text(answer)
    (out / "FINDINGS.md").write_text(ledger)
    run = out / "run.json"
    if run.exists():
        data = json.loads(run.read_bytes())
        run.write_text(json.dumps(dict(data, review_sha256=sha(out / "review.md"))))


@pytest.mark.parametrize("side", ["dvtm", "dvtp"])
@pytest.mark.parametrize("subject", ["phase", "close"])
def test_phase_status_surfaces_repeated_ids_before_attestation(tmp_path, side, subject):
    from test_tools import ProgressProject

    p = ProgressProject(tmp_path, side, "milestone")
    (p.root / "reader.py").write_text("value = 1\n")
    commit(p.root, "implement reader")
    out = p.root / "reviews/phase-1-r1"
    if subject == "phase":
        fixture_round(p, out, base=p.project)
    else:
        out = out.with_name("close-r1")
        fixture_round(p, out, files=(p.root / "reader.py",), subject="close")
    command = [sys.executable, p.plugin / "skills/process-phase/scripts/review_tool.py",
               "status", "reviews", "--format", "json"]
    ledger = finding_ledger("deferred").replace("blocking", "hardening")
    # A historical brief did not require native ID syntax. Folder status
    # must still accept its style label and references to older findings.
    for legacy in ("**F1 (style). Wrong answer**", "F1: Current\nWhat I checked\n- **F1:** prior repair"):
        fixture_answer(out, legacy + "\nVERDICT: APPROVE\n", ledger)
        result = subprocess.run(command, cwd=p.root, env=p.env, capture_output=True, text=True)
        assert result.returncode == 0 and json.loads(result.stdout)["ok"], result.stdout
    command.extend(["--finding-ids"])
    reference = "Earlier F1 was resolved.\n### F1: Narrow case\n"
    for answer, rows, expected in (
        (reference, ledger, ""),
        (reference + "- **F1.** Other case\n", ledger, "review.md"),
        (reference, ledger + ledger.splitlines(keepends=True)[-1], "FINDINGS.md"),
        (reference + "F2: Missing disposition\n", ledger, "F2"),
        ("No findings.\n", ledger, "undeclared finding F1"),
        ("2. **Unclear number**\n", ledger, "ambiguous numbered findings"),
        ("No findings.\n", "No findings.\n", ""),
    ):
        fixture_answer(out, answer + "VERDICT: APPROVE\n", rows)
        result = subprocess.run(command, cwd=p.root, env=p.env, capture_output=True, text=True)
        assert result.returncode == int(bool(expected)), (result.stdout, result.stderr)
        report = json.loads(result.stdout)
        assert report["ok"] == (not expected)
        if expected:
            assert expected in " ".join(report["rounds"][0]["problems"]), report


DEFECT = "**F1. Wrong answer** in reader.py:1\nVERDICT: CHANGES_REQUESTED\n"


# Plan rows extend the existing ledger. The key is (Seat, Id) even for grouped
# reports. Commit the classification on the draft before closing a repair.
PLAN_COLUMNS = ("Id", "Finding", "Reproduced", "Class", "Disposition", "Repaired at", "Notes",
                "Seat", "Action", "Obligation", "Target", "Why now", "Prior repair")
PLAN_GRANT = dict(decision="owner selected", rounds=[1, 2], budget=2, stop="Stop on majority completeness")


def plan_selection(driver, **grant):
    return "dvt-plan-review " + json.dumps(dict(driver=driver, **grant)) + "\n"


def plan_row(seat="codex", fid="F1", **changes):
    return {"Id": fid, "Finding": "Wrong answer", "Reproduced": "yes", "Class": "hardening",
            "Disposition": "deferred", "Notes": "Boundary case reproduced in the listing example",
            "Seat": seat, "Action": "defer", "Target": "phase-2", "Prior repair": "none", **changes}


def plan_ledger(*rows):
    lines = [PLAN_COLUMNS, ["---"] * len(PLAN_COLUMNS), *[[r.get(c, "") for c in PLAN_COLUMNS] for r in rows]]
    return "".join("| " + " | ".join(line) + " |\n" for line in lines)


def test_plan_triage_ledger(project):
    from test_tools import progress_files

    folder = "notes/reviews/plan-r1"
    assert plan_brief(project, folder)[0] == 0
    answer = "F2. Missing case in the example.\n" + DEFECT
    assert review(project, "run", folder, "--wait", FAKE_REVIEW=answer)[0] == 0
    ledger = project / folder / "FINDINGS.md"
    complete = plan_row(), plan_row(fid="F2")
    unclassified = (complete[0], dict(complete[1], Action=""))
    for rows, expected in ((complete, 0), (complete[:1], 1), (unclassified, 1)):
        ledger.write_text(plan_ledger(*rows))
        before = progress_files(project)
        code, output = review(project, "status", folder, "--format", "json")
        assert progress_files(project) == before
        assert code == expected, output
        problems = json.loads(output)["rounds"][0]["problems"]
        if expected:
            assert "F2" in str(problems), problems


def test_plan_triage_seats_and_actions(panel, tmp_path):
    check = panel[0]["check_ledger"]
    answers = {"codex": DEFECT, "claude": DEFECT}
    first, peer = plan_row(), plan_row("claude")

    def problems(*rows, replies=answers, finished=True):
        return check(tmp_path, plan_ledger(*rows), finished, plan_answers=replies, obligations={"O1"})[1]

    assert not problems(first, peer)
    assert not check(tmp_path, "No findings.", True,
                     plan_answers={"codex": "No findings.\nVERDICT: APPROVE\n"})[1]
    for rows in ((first,), (first, first, peer), (first, dict(peer, Id="F9")), (first, dict(peer, Seat="kimi"))):
        assert problems(*rows)
    for reply in ("F1. Missing verdict", "VERDICT: APPROVE\n" + DEFECT, "F1. Duplicate\n" + DEFECT):
        assert problems(first, peer, replies=dict(answers, claude=reply))
    assert check(tmp_path, "No findings.", True, plan_answers={"codex": DEFECT})[1]
    assert check(tmp_path, "No findings.", True, plan_answers={"codex": "VERDICT: CHANGES_REQUESTED"})[1]
    for change in (dict(Action=""), dict(Action="expand"), dict(Class=""), dict(Target=""),
                   dict(Class="blocking"), dict(Disposition="open"), dict(Reproduced="no"), {"Prior repair": ""},
                   dict(Action="reject", Disposition="rejected", Reproduced="no", Notes="")):
        assert problems(first, peer | change), change
    assert not problems(first, dict(peer, Action="reject", Disposition="rejected", Reproduced="no",
                                    Notes="The sample already includes the boundary case"))
    # Open is legitimate only in the retained pre-repair classification.
    addition = dict(peer, Action="add", Obligation="O1", Target="", Disposition="open")
    for action in ("add", "cut", "simplify"):
        assert not problems(first, dict(addition, Action=action), finished=False)
    for change in (dict(Obligation=""), dict(Obligation="O99"), dict(Class="completeness"),
                   dict(Reproduced="no")):
        assert problems(first, addition | change, finished=False), change
    assert not problems(first, dict(addition, Class="completeness", **{"Why now": "The example needs units"}),
                        finished=False)


def test_plan_triage_accounting(panel):
    measure = panel[0]["plan_convergence"]

    def rows(*classes, seat="codex"):
        return [plan_row(seat, f"F{i}", Class=kind) for i, kind in enumerate(classes, 1)]

    # Counts alone cannot authorize another round. None denotes missing evidence.
    unknown = measure([{"codex": [{}] * n} for n in (15, 13, 14)])
    assert unknown["reports"] == 42 and unknown["stop"] is None
    b, h, c = "blocking", "hardening", "completeness"
    for count in (2, 3):
        current = rows(*([c] * count + [h] * (4 - count)))
        assert measure([{"codex": current}])["stop"] is (count > 2)
        previous = plan_row("claude", Disposition="fixed", Action="cut", **{"Repaired at": "a" * 40})
        current = rows(h, h, h, h)
        history = [{"claude": [previous]}, {"codex": current}]
        for row in current[:count]:
            row["Prior repair"] = "plan-r1/claude/F1"
        assert measure(history)["stop"] is (count > 2)
        assert measure([{"claude": [plan_row("claude")]}, history[1]])["stop"] is None
        for invalid in ("", "plan-r1/codex/F1", "plan-r1/claude/F9", "plan-r2/claude/F1"):
            current[0]["Prior repair"] = invalid
            assert measure(history)["stop"] is None
    # The second seat keeps completeness at exactly half even in the last round.
    series = [dict(codex=items, claude=rows(h, h, seat="claude"))
              for items in (rows(b), rows(c, h), rows(c, c))]
    assert measure(series[:2])["stop"] is False
    assert measure(series)["stop"] is True
    for alternative in (dict(kimi=rows(c, c, seat="kimi")), dict(codex=rows(c, h)), dict(codex=rows(c))):
        assert measure([*series[:2], dict(claude=series[2]["claude"], **alternative)])["stop"] is False


def test_plan_triage_authorized_requirements(panel):
    obligations = panel[0]["plan_obligations"]
    plans = {"01-01-PLAN.md": b"---\nrequirements:\n  - REQ-CORE-001\n---\nrequirements: [REQ-EXTRA-999]\n",
             "01-02-PLAN.md": b"---\nrequirements: [REQ-CORE-002] # REQ-EXTRA-998\n---\nO1 Example only\n"}
    assert obligations(plans) == {"REQ-CORE-001", "REQ-CORE-002"}


def test_plan_triage_declared_obligations(panel, tmp_path):
    # Issue 226: the start-milestone example declares word IDs with dvt-obligation lines.
    obligations, check = panel[0]["plan_obligations"], panel[0]["check_ledger"]
    plan = (b"# Plan\n\n### Phase 1\n\n"
            b'dvt-obligation {"id":"list","producer":"phase-1","consumer":"phase-1"}\r\n'
            b'dvt-obligation {"id":"csv","defer":"export milestone"}\n'
            b"O3 Numbered rows still count\n"
            b'  dvt-obligation {"id":"indented"}\nprefix dvt-obligation {"id":"inline"}\n'
            b'```text\ndvt-obligation {"id":"example"}\n```\n'
            b'~~~~\n```\ndvt-obligation {"id":"nested"}\n~~~~\n')
    assert obligations({"notes/m-plan.md": plan}) == {"list", "csv", "O3"}
    row = plan_row(Action="add", Obligation="list", Target="", Disposition="open")
    assert not check(tmp_path, plan_ledger(row), False, plan_answers={"codex": DEFECT},
                     obligations=obligations({"notes/m-plan.md": plan}))[1]
    assert "codex/F1: cite an authorized obligation" in check(
        tmp_path, plan_ledger(dict(row, Obligation="example")), False, plan_answers={"codex": DEFECT},
        obligations=obligations({"notes/m-plan.md": plan}))[1]
    # Roadmap plans keep reading only their frontmatter.
    assert not obligations({"01-01-PLAN.md": plan})
    # PR 227 review F2: what phase_tool.obligation_map refuses authorizes no declared ID.
    valid = b'dvt-obligation {"id":"list","producer":"phase-1","consumer":"phase-1"}\n'
    for refused in (b'dvt-obligation {"id":"export","producer":"phase-1"}\n',
                    b'dvt-obligation {"id":"a","id":"b","producer":"p","consumer":"c"}\n',
                    b'dvt-obligation {"id":"list","defer":"later"}\n',
                    b'dvt-obligation {"id":"x","producer":"p","consumer":"c","extra":"y"}\n',
                    b'dvt-obligation ["list"]\n', b'dvt-obligation not json\n', b'dvt-obligation {"id":7}\n', b'dvt-obligation {"id":[],"defer":"later"}\n',
                    b'dvt-obligation {"id":{},"defer":"later"}\n',
                    b'dvt-obligation {"id":" ","defer":"m"}\n', valid):
        assert obligations({"notes/m-plan.md": valid + refused}) == set(), refused
    assert obligations({"notes/m-plan.md": valid + b'dvt-obligation {"id":"s","defer":"m","scope":"outside"}\n'}) \
        == {"list", "s"}
    # PR 227 round 4: an ID is cited by its stripped form, and JSON too deep to read refuses.
    assert obligations({"notes/m-plan.md": b'dvt-obligation {"id":"list ","producer":"p","consumer":"c"}\n'}) \
        == {"list"}
    # Round 5 F2: IDs distinct as planning reads them stay valid even when they strip alike.
    assert obligations({"notes/m-plan.md": valid + b'dvt-obligation {"id":" list","defer":"m"}\n'
                        b'dvt-obligation {"id":"csv","defer":"m"}\n'}) == {"list", "csv"}
    deep = b'dvt-obligation {"id":' + b"[" * 100000 + b"]" * 100000 + b',"defer":"later"}\n'
    assert obligations({"notes/m-plan.md": valid + deep}) == set()
    # Issue 228: an ID no ledger cell can hold refuses, as phase_tool.obligation_map refuses it.
    for broken in ("export\\ncsv", "a\\u2028b", "a\\rb"):
        line = ('dvt-obligation {"id":"%s","defer":"later"}\n' % broken).encode()
        assert obligations({"notes/m-plan.md": valid + line}) == set(), broken
    assert obligations({"notes/m-plan.md": valid + b'dvt-obligation {"id":"a|b\\n","defer":"later"}\n'}) \
        == {"list", "a|b"}
    assert not check(tmp_path, plan_ledger(dict(row, Obligation="a\\|b")), False, plan_answers={"codex": DEFECT},
                     obligations={"a|b"})[1]
    # PR 227 review F3: a fenced numbered row authorizes nothing either.
    assert obligations({"notes/m-plan.md": b"~~~\nO73 Example only\n~~~\n```md\n| O74 | row |\n```\nO75 Real\n"}) \
        == {"O75"}


def test_plan_triage_status_reads_the_reviewed_obligations(project):
    # Issue 226: status and the plan gate resolve obligations against the same reviewed bytes.
    folder = "notes/reviews/plan-r1"
    plan = project / "notes/plan.md"
    plan.write_text('# Plan\n\ndvt-obligation {"id":"list","producer":"phase-1","consumer":"phase-1"}\n')
    commit(project, "draft")
    assert plan_brief(project, folder)[0] == 0
    assert review(project, "run", folder, "--wait", FAKE_REVIEW=DEFECT)[0] == 0
    ledger = project / folder / "FINDINGS.md"
    ledger.write_text(plan_ledger(plan_row(Action="add", Obligation="list", Target="", Disposition="open")))
    code, output = review(project, "status", folder, "--format", "json")
    assert "cite an authorized obligation" not in output, output
    plan.write_text('# Plan\n\ndvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}\n')
    commit(project, "renumber")
    ledger.write_text(plan_ledger(plan_row(Action="add", Obligation="O1", Target="", Disposition="open")))
    code, output = review(project, "status", folder, "--format", "json")
    assert "codex/F1: cite an authorized obligation" in output, output
    # PR 227 review F1: without the reviewed bytes status cannot verify, and says so.
    brief = project / folder / "brief.json"
    data = json.loads(brief.read_text())
    data["head"] = "f" * 40
    brief.write_text(json.dumps(data))
    ledger.write_text(plan_ledger(plan_row(Action="add", Obligation="O1", Target="", Disposition="open")))
    code, output = review(project, "status", folder, "--format", "json")
    assert code == 1 and "cannot verify obligations" in output, output
    # PR 227 round 3 F3: an unverifiable citation is not reported as unauthorized.
    ledger.write_text(plan_ledger(plan_row(Action="add", Obligation="list", Target="", Disposition="open")))
    code, output = review(project, "status", folder, "--format", "json")
    assert "cannot verify obligations" in output and "cite an authorized obligation" not in output, output


def test_plan_triage_status_recognizes_a_moved_selected_draft(project):
    # Issue 228: a draft selected by its dvt-plan-review line stays a plan subject after it moves.
    import runpy
    folder, name = "reviews/plan-r1", "design/draft.md"
    draft = project / name
    draft.parent.mkdir()
    text = '# Draft\n\ndvt-obligation {"id":"list","producer":"phase-1","consumer":"phase-1"}\n'
    draft.write_text(text)
    commit(project, "draft")
    assert review(project, "brief", folder, "--subject", "plan", "--question", "Can this be built?",
                  "--file", name)[0] == 0
    assert review(project, "run", folder, "--wait", FAKE_REVIEW=DEFECT)[0] == 0
    draft.write_text(plan_selection("codex", **PLAN_GRANT) + text)
    commit(project, "select")
    draft.write_text(text)
    commit(project, "the selection line is removable")
    ledger = project / folder / "FINDINGS.md"
    ledger.write_text(plan_ledger(plan_row(Action="add", Obligation="csv", Target="", Disposition="open")))
    refusal = "codex/F1: cite an authorized obligation"
    assert refusal in review(project, "status", folder, "--format", "json")[1]
    draft.rename(project / "design/moved.md")
    commit(project, "move the draft")
    code, output = review(project, "status", folder, "--format", "json")
    assert code == 1 and refusal in output, output
    ledger.write_text(plan_ledger(plan_row(Action="add", Obligation="list", Target="", Disposition="open")))
    assert "obligation" not in review(project, "status", folder, "--format", "json")[1]
    brief = project / folder / "brief.json"
    data = json.loads(brief.read_text())
    brief.write_text(json.dumps(dict(data, head="f" * 40)))
    code, output = review(project, "status", folder, "--format", "json")
    assert code == 1 and "cannot verify obligations" in output and refusal not in output, output
    # The reviewed bytes carry the selection themselves when history does not.
    m = runpy.run_path(str(ROOT / "plugins/dvtm/skills/process-phase/scripts/review_tool.py"))
    gone = dict(data, files=[dict(path="design/gone.md", sha256="0" * 64)])
    out = project / folder
    assert m["plan_subject"](project, out, gone) is None
    assert m["plan_subject"](project, out, gone, blobs={"design/gone.md": b"# Unselected\n"}) is None
    selected = plan_selection("codex", **PLAN_GRANT).encode()
    assert m["plan_subject"](project, out, gone, blobs={"design/gone.md": selected}) == project / "design/gone.md"
    assert m["plan_subject"](project, out, dict(data, subject="phase"), blobs={name: selected}) is None
    # PR 229 review F1: another file at the path does not hide the selection the round read.
    (project / "design/gone.md").write_text("# Replacement\n")
    assert m["plan_subject"](project, out, gone) is None
    assert m["plan_subject"](project, out, gone, blobs={"design/gone.md": selected}) == project / "design/gone.md"
    assert m["plan_subject"](project, out, gone, blobs={"design/gone.md": b"# Unselected\n"}) is None


@pytest.mark.parametrize("item", ["### F1 — Missing check", "- F1 – Missing check", "1. F1 - Missing check",
                                  "- **F1.** Missing check\n| F1 | blocking |\n`F1` also fails here."])
def test_plan_triage_r1_regression_declarations(tmp_path, item):
    import runpy
    check = runpy.run_path(str(ROOT / "plugins/dvtm/skills/process-phase/scripts/review_tool.py"))["check_ledger"]
    answer = item + "\nVERDICT: APPROVE\n"
    ledger = plan_ledger(plan_row())
    assert "codex: missing F1" in check(tmp_path, "No findings.", True, plan_answers={"codex": answer})[1]
    assert not check(tmp_path, ledger, True, plan_answers={"codex": answer})[1]
    for duplicate in ("- **F1** Another issue", "### F1 — Second issue", "| F1 | Another issue |"):
        problems = check(tmp_path, ledger, True, plan_answers={"codex": duplicate + "\n" + answer})[1]
        assert any("unique finding IDs" in problem for problem in problems)


@pytest.mark.parametrize("item", ["| F1 | blocking |\n- **F1.** Missing check",
                                  "- **F1.** Missing check\n| F1 | blocking |",
                                  "- **F1.** Missing check\n`F1` (see above) fails.",
                                  "| F1 | blocking |"])
def test_plan_triage_r2_regression_mentions(tmp_path, item):
    import runpy
    check = runpy.run_path(str(ROOT / "plugins/dvtm/skills/process-phase/scripts/review_tool.py"))["check_ledger"]
    answers = {"codex": item + "\nVERDICT: CHANGES_REQUESTED\n"}
    assert not check(tmp_path, plan_ledger(plan_row()), True, plan_answers=answers)[1]
    assert "codex: missing F1" in check(tmp_path, "No findings.", True, plan_answers=answers)[1]


@pytest.mark.parametrize("field", [
    """['REQ-CORE-001-EXTRA', XREQ-CORE-002, "REQ-CORE-003", 'REQ-CORE-004'] # REQ-NO-005""",
    """# core\n  - REQ-CORE-001-EXTRA\n  - XREQ-CORE-002\n  - 'REQ-CORE-003' # REQ-NO-005\n  - "REQ-CORE-004" """,
])
def test_plan_triage_r2_regression_obligations(tmp_path, field):
    import runpy
    review = runpy.run_path(str(ROOT / "plugins/dvtp/skills/process-phase/scripts/review_tool.py"))
    ids = review["plan_obligations"]({"01-01-PLAN.md": f"---\nrequirements: {field}\n---\n".encode()})
    row = plan_row(Action="add", Obligation="REQ-CORE-001", Disposition="open")
    problems = review["check_ledger"](tmp_path, plan_ledger(row), False, plan_answers={"codex": DEFECT},
                                      obligations=ids)[1]
    assert "codex/F1: cite an authorized obligation" in problems
    assert ids == {"REQ-CORE-003", "REQ-CORE-004"}


def test_plan_triage_r1_regression_requirements(tmp_path):
    import runpy
    scripts = ROOT / "plugins/dvtp/skills/process-phase/scripts"
    phase = runpy.run_path(str(scripts / "phase_tool.py"))
    review = runpy.run_path(str(scripts / "review_tool.py"))
    text = ("---\nrequirements: # core\n  - 'REQ-CORE-001'\n\n  - REQ-CORE-002  # REQ-NO-003\n"
            "turns_green:\n  - REQ-NO-004\n---\n- REQ-NO-005\n")
    expected = {"REQ-CORE-001", "REQ-CORE-002"}
    assert set(phase["parse_plan"](text)["requirements"]) == expected
    ids = review["plan_obligations"]({"01-01-PLAN.md": text.encode()})
    row = plan_row(Action="add", Obligation="REQ-CORE-002", Disposition="open")
    assert not review["check_ledger"](tmp_path, plan_ledger(row), False, plan_answers={"codex": DEFECT},
                                      obligations=ids)[1]
    assert ids == expected
    for field in ("[REQ-V2-01, REQ-1]", "[\n  REQ-CORE-003\n]", "\n  # comment\n  - REQ-CORE-003"):
        text = f"---\nrequirements: {field}\n---\n"
        assert not phase["parse_plan"](text)["requirements"]
        assert not review["plan_obligations"]({"01-01-PLAN.md": text.encode()})


def test_plan_triage_r1_regression_sync_policy(project):
    import runpy
    script = project / SCRIPT
    local = script.with_suffix(".settings.json")
    local.write_text(json.dumps(dict(codex_model="project-model")))
    overlay = project / ".devtools/review_tool.settings.json"
    overlay.parent.mkdir(exist_ok=True)
    coordinator = dict(database="/example/state", witness="/example/witness", project="fixture")
    overlay.write_text(json.dumps(dict(panel_policy="required", panel_coordinator=coordinator, codex_model="other")))
    path = project / "notes/plan.md"
    path.write_text(plan_selection("claude"))
    head = commit(project, "require Full over synced defaults")
    helper = runpy.run_path(str(script))
    policy = helper["load_runtime_settings"](project)
    assert policy["panel_policy"] == "required" and policy["codex_model"] == "project-model"
    assert policy["panel_coordinator"] == coordinator
    out = project / "notes/reviews/plan-r1"
    assert plan_brief(project, out.relative_to(project))[0] == 0
    brief = json.loads((out / "brief.json").read_bytes())
    overlay.write_text('{"panel_policy":"legacy"}')
    problems = helper["plan_dispatch"](project, out, brief, "codex")
    assert any("committed review settings" in problem for problem in problems), problems
    local.write_text(json.dumps(dict(codex_model="replacement")))
    commit(project, "later policy")
    history = helper["PlanHistory"](project, path, "HEAD", False)
    assert history.draft(head)[1] == policy
    assert history.draft("HEAD")[1] == helper["load_runtime_settings"](project)


@pytest.mark.parametrize("phase", ["01", "13.5", "02.3.1", "01.2.3.4"])
def test_plan_triage_nested_roadmap(tmp_path, phase):
    import runpy
    root = tmp_path.resolve()
    subprocess.run(["git", "init", "-qb", "main", str(root)], check=True)
    path = root / f"{phase}-01-PLAN.md"
    path.write_text("See the dvt-plan-review instructions before selecting review.\n")
    commit(root, "unselected phase")
    for helper in (ROOT / "skills/milestone/process-phase/scripts/review_tool.py",
                   ROOT / "plugins/dvtm/skills/process-phase/scripts/review_tool.py"):
        m = runpy.run_path(str(helper))
        assert m["ROADMAP_PLAN"].fullmatch(path.name)
        assert m["plan_approval"](root, path, "HEAD", True, b"") is None
        path.write_text(plan_selection("codex", decision="owner selected", rounds=[1]))
        assert m["plan_approval"](root, path, "HEAD", True, b"")
        path.write_text("See the dvt-plan-review instructions before selecting review.\n")


def test_plan_triage_packet_reviewer(tmp_path):
    """Exercise the retained packet proof only. No credentials, preconditions or dispatch."""
    import runpy
    from test_tools import triage_draft, triage_round
    p = triage_draft(tmp_path)
    config = p.root / ".devtools/review_tool.settings.json"
    config.write_text(json.dumps({"agy_model": AGY_MODEL}))
    commit(p.root, "configure a packet reviewer")
    out = triage_round(p)
    helper = runpy.run_path(str(p.plugin / "skills/process-milestone-phase/scripts/review_tool.py"))
    argv, stdout = helper["command"]("agy", helper["load_settings"](config))
    path = out / "run.json"
    run = dict(json.loads(path.read_bytes()), reviewer="agy", model=AGY_MODEL, observed_model=AGY_MODEL,
               effort="high", effort_control={"argv": ["--effort", "high"]}, transport="agy",
               argv=argv, stdout=stdout, packet_brief_sha256=sha(out / "brief.json"))
    for change in (dict(observed_model=None), dict(effort_control={}), dict(argv=["other"]), dict(transport="kimi")):
        path.write_text(json.dumps(run | change))
        p.rule()
        p.refuse("setup", "plan review")
        subprocess.run(["git", "reset", "--soft", "HEAD~"], cwd=p.root, check=True)
    path.write_text(json.dumps(run))
    p.rule()
    assert p.unit("setup")["status"] == "plan_approved"


def test_plan_triage_roadmap_dispatch(project):
    from test_tools import progress_files

    folder = Path(".planning/phases/01-scan")
    (project / folder).mkdir(parents=True)
    plan = folder / "01-01-PLAN.md"
    (project / plan).write_text("# List files\n")
    commit(project, "no independent review selected")
    target = folder / "01-EVIDENCE/reviews/plan-r1"
    assert review(project, "brief", target, "--subject", "plan", "--file", plan, "--question", "Feasible?")[0] == 0
    before = progress_files(project)
    code, diagnostic = review(project, "run", target, "--wait")
    assert calls(project) == [] and progress_files(project) == before
    assert code == 1 and "plan" in diagnostic.lower(), diagnostic


@pytest.mark.parametrize("case", ["default", "delegated", "decision", "rounds", "budget", "stop",
                                  "gap", "omitted", "reset", "missing", "citation", "majority", "watch", "granted",
                                  "moved", "removed"])
def test_plan_triage_dispatch(project, case, monkeypatch):
    from test_tools import progress_files

    grant = dict(PLAN_GRANT)
    if case in ("default", "watch"):
        grant = {}
    elif case == "delegated":
        grant["decision"] = "delegated (auto=true)"
    elif case == "gap":
        grant.update(rounds=[1, 2, 3], budget=3)
    else:
        grant.pop(case, None)
    path = project / "notes/plan.md"
    path.write_text(path.read_text() + plan_selection("claude", **grant))
    commit(project, "draft")
    home = Path("notes/reviews")
    first = home / "plan-r1"
    assert plan_brief(project, first)[0] == 0
    assert review(project, "run", first, "--wait", FAKE_REVIEW=DEFECT)[0] == 0
    row = plan_row(Class="completeness" if case == "majority" else "hardening")
    if case == "citation":
        row["Prior repair"] = "plan-r1/codex/F1"
    (project / first / "FINDINGS.md").write_text(plan_ledger(row))
    (project / first / "review.log").unlink(missing_ok=True)
    commit(project, "classify")
    target = home / {"gap": "plan-r3", "omitted": "plan", "reset": "plan-r1"}.get(case, "plan-r2")
    if case in ("moved", "removed"):
        target = Path("elsewhere/plan-r1")
        if case == "removed":
            path.write_text("# Without selection\n")
            commit(project, "delete selection and relocate")
    if case == "reset":
        import shutil
        shutil.rmtree(project / first)
        commit(project, "discard previous round")
    if case == "missing":
        (project / first / "review.md").unlink()
    assert plan_brief(project, target)[0] == 0
    prior = calls(project)
    if case == "watch":
        # A checkout cannot start a watcher. A pending launch still needs a plan grant.
        import runpy
        out = project / target
        run = json.loads((project / first / "run.json").read_bytes())
        run.update(state="starting", brief_sha256=sha(out / "BRIEF.md"))
        (out / "run.json").write_text(json.dumps(run))
        before = progress_files(project)
        assert review(project, "_watch", out)[0] == 2 and calls(project) == prior
        assert progress_files(project) == before
        tool = runpy.run_path(str(project / SCRIPT))
        settings = tool["load_runtime_settings"](project)
        pending = tool["_launch_digest"](project, out, run, None, settings)
        monkeypatch.setitem(tool["watch"].__globals__, "reviewer_command", lambda *args: pytest.fail("launched"))
        assert tool["watch"](project, out, pending=pending) == 1 and calls(project) == prior
        failed = json.loads((out / "run.json").read_bytes())
        assert failed["state"] == "failed" and "plan review: owner must select this round" in failed["note"]
        assert not (out / "review.md").exists()
        return
    if case == "granted":
        assert review(project, "run", target, "--wait", FAKE_REVIEW="No findings.\nVERDICT: APPROVE\n")[0] == 0
        assert [c["argv"][0] for c in calls(project)[len(prior):]].count("exec") == 1
        (project / target / "FINDINGS.md").write_text("No findings.\n")
        (project / target / "review.log").unlink(missing_ok=True)
        commit(project, "spend the second and last authorized round")
        target, prior = home / "plan-r3", calls(project)
        assert plan_brief(project, target)[0] == 0
    before = progress_files(project)
    code, diagnostic = review(project, "run", target, "--wait")
    assert calls(project) == prior and progress_files(project) == before
    assert code == 1 and "plan" in diagnostic.lower(), diagnostic
    if case == "majority":
        assert "completeness" in diagnostic.lower()


@pytest.mark.parametrize("case", ["missing peer", "stale", "repeat", "repair", "r1_regression_informal",
                                  "r2_regression_informal", "r2_regression_draft", "r2_regression_live"])
def test_plan_triage_full_panel(tmp_path, panel, case, monkeypatch):
    from test_tools import triage_draft, triage_round

    informal = case.endswith("_informal")
    p = triage_draft(tmp_path, marker=not informal)
    if informal:
        monkeypatch.delenv("CLAUDECODE", raising=False)
        p.plan = p.plan.rename(p.notes / "plan.md")
    elif case == "r2_regression_draft":
        p.plan = p.plan.rename(p.notes / "draft.md")
    m, settings, seen, _, responses = panel
    coordinator = settings["coordinator"]
    activate_panel_fixture(panel, enlarged=True)
    configure_panel(p.root, coordinator)
    commit(p.root, "require Full in the disposable project")
    with coordinator.transaction(read_only=True) as state:
        recipients = tuple(m["panel_recipient"](pin, state["seats"][seat]["generation"], "full")
                           for seat, pin in settings["pins"].items())
    for seat in m["PANEL_SEATS"]:
        responses[seat] = dict(answer=DEFECT if seat in ("claude", "kimi") else "No findings.\nVERDICT: APPROVE\n")

    def dispatch(number):
        out = triage_round(p, number)
        packet = m["panel_caller_packet"](p.root, out, json.loads((out / "brief.json").read_bytes()), "full")
        grant = m["PanelAuthorization"](out.name, "project_panel", packet.sha256, "full", recipients, "claude")
        coordinator.authorize(grant, owner_ruling="allow this fixture packet")
        seen.clear()
        preflight = m["preflight_panel_round"](packet, settings=settings, authorization=grant)
        return out, packet, m["run_panel_round"](packet, preflight)

    out, packet, report = dispatch(1)
    assert report["eligibility"] == "eligible" and len(seen) == len(m["PANEL_SEATS"])
    (out / "panel-round.json").write_text(json.dumps(dict(round_id=out.name, packet_sha256=packet.sha256)))
    rows = [plan_row("claude")]
    if case != "missing peer":
        rows.append(plan_row("kimi"))
    fixture_answer(out, DEFECT, plan_ledger(*rows))
    if informal or case.startswith("r2_regression"):
        import runpy
        commit(p.root, "retain the Full review")
        helper = runpy.run_path(str(p.plugin / "skills/process-phase/scripts/review_tool.py"))
        history = helper["PlanHistory"](p.root, p.plan, "HEAD", True)
        rounds, policy = history.rounds(), history.draft("HEAD")[1]
        assert [row["Id"] for row in history.history(rounds, policy)[0][0]["claude"]] == ["F1"]
        if case == "r2_regression_informal":
            p.plan.write_text(p.plan.read_text() + "Specify sorted output.\n" + plan_selection("codex", **PLAN_GRANT))
            commit(p.root, "amend the classified draft and select round two")
            second = triage_round(p, 2)
            brief = json.loads((second / "brief.json").read_bytes())
            packet = helper["panel_caller_packet"](p.root, second, brief, "full")
            assert not helper["plan_dispatch"](p.root, second, brief, "claude", panel=packet)
            return
        p.plan.write_text("Changed after review\n")
        with pytest.raises(helper["PanelRefusal"], match="stale_subject"):
            history.history(rounds, policy)
        p.plan.unlink()
        with pytest.raises(helper["PanelRefusal"], match="stale_subject"):
            history.history(rounds, policy)
        return
    if case == "repair":
        commit(p.root, "classify before amending")
        reviewed = sha(p.plan)
        p.plan.write_text(p.plan.read_text() + "Specify sorted output.\n")
        p.rule(delta=dict(reviewed=reviewed, ruled=sha(p.plan), reason="Owner clarifies the output order"))
        seen.clear()
        assert p.unit("setup")["status"] == "plan_approved"
        assert not seen
        return
    p.rule()
    if case == "stale":
        with coordinator.transaction() as state:
            state["seats"]["kimi"]["hold"] = "stale"
    if case != "repeat":
        seen.clear()
        p.refuse("setup", "panel|plan review|plan-r1|kimi")
        assert not seen
        return
    assert p.unit("setup")["status"] == "plan_approved"
    # Transport authorization for the packet cannot extend the owner's planning budget.
    _, _, refused = dispatch(2)
    assert not seen and refused["eligibility"] == "refused"
    assert "plan" in str(refused["attempts"]).lower()


def index_reader(p):
    from test_ontology_admission import verify_index_fixture
    from test_tools import entry

    catalog = p.root / "docs/components/COMPONENTS.md"
    if "demo.reader" not in catalog.read_text():
        with catalog.open("a") as stream:
            stream.write(entry("demo.reader", "Provide the fixture answer.", "src/reader.py"))
    verify_index_fixture(p.root, p.plugin / "skills/components/scripts", workflow="milestone",
                         target="reader/phase-01")


@pytest.mark.parametrize("side", ["dvtm"])
def test_verified_native_forward_retry(tmp_path, side):
    from test_tools import ProgressProject, verified_candidate, attest, git_in, verification_fixture, verified_record
    from test_usage_capture import fixture_driver

    p = ProgressProject(tmp_path, side, "milestone", objectives=True)
    notes, path, out = verified_candidate(p, change=index_reader)
    private = fixture_driver(p)
    brief = json.loads((out / "brief.json").read_bytes())
    fixture_answer(out, DEFECT, finding_ledger("open"))
    refused = commit(p.root, "retain failed verification", amend=True)
    attest(p, private, error="FINDINGS")
    (p.root / "src/reader.py").write_text("answer = 43\ndef reader(): return answer\n")
    # Keep the superseded report in history, outside the new review's inventory.
    path.with_name("objective-results.json").unlink()
    index_reader(p)
    repair = commit(p.root, "repair after the reviewed head")
    (out / "FINDINGS.md").write_text(finding_ledger("fixed", repair))
    tested = commit(p.root, "retain the repair disposition")
    rerun = out.with_name("phase-1-r2")
    fixture_round(p, rerun, brief["base"], [notes / "phase-1-spec.md"])
    patch = (rerun / "diff.patch").read_bytes()
    assert b"phase-1-r1/diff.patch b/" not in patch
    assert b"phase-1-r1/FINDINGS.md b/" in patch and b"+answer = 43" in patch
    assert path.relative_to(p.root).as_posix() in {f["path"] for f in json.loads((rerun / "brief.json").read_bytes())["files"]}
    verification_fixture(p, notes / "phase-1-approval.json", path, round=2)
    commit(p.root, "new verification on the repaired head")
    result = attest(p, private)
    assert result["tested"] == tested
    verified_record(p, notes, path, result)
    commit(p.root, "record both rounds")
    assert p.unit("complete")["verification"]["tested"] == tested
    assert git_in(p.root, "merge-base", refused, "HEAD") == refused


@pytest.mark.parametrize("side", ["dvtm"])
@pytest.mark.parametrize("content", [b"first\r\nnext\r\n", b"caf\xe9\n"])
def test_verified_native_raw_patch(tmp_path, side, content):
    from test_tools import ProgressProject, verified_candidate, attest, verified_record
    from test_usage_capture import fixture_driver
    p = ProgressProject(tmp_path, side, "milestone", objectives=True)

    def raw_patch(project):
        (project.root / "src/raw").write_bytes(content)
        index_reader(project)

    notes, path, out = verified_candidate(p, change=raw_patch)
    patch = out / "diff.patch"
    original = patch.read_bytes()
    patch.write_bytes(original + b"+unexpected\n")
    commit(p.root, "tampered patch", amend=True)
    private = fixture_driver(p)
    attest(p, private, error="BAD_REVIEW", message="patch")
    patch.write_bytes(original)
    commit(p.root, "restore reviewed bytes", amend=True)
    result = attest(p, private)
    assert b"+" + content.split(b"\n")[0] + b"\n" in original
    verified_record(p, notes, path, result)
    commit(p.root, "record raw patch")
    assert p.unit("complete")["status"] == "complete"


@pytest.mark.parametrize("side", ["dvtm"])
def test_verified_native_declarations(tmp_path, side):
    from test_tools import ProgressProject, verified_candidate, attest
    from test_usage_capture import fixture_driver
    p = ProgressProject(tmp_path, side, "milestone", objectives=True)
    _, _, out = verified_candidate(p)
    private = fixture_driver(p)
    for answer in ("- **F1.** An omitted finding.", "### F1: Missing row", "1. **Missing row**",
                   "2. **Missing row**", "1. **Missing row**\n2. Plain step",
                   "VERDICT: CHANGES_REQUESTED"):
        fixture_answer(out, answer + "\nVERDICT: APPROVE\n")
        commit(p.root, "inconsistent approval", amend=True)
        attest(p, private, error="FINDINGS")
    ledger = finding_ledger("deferred").replace("blocking", "hardening")
    fixture_answer(out, "F1: First\n## F1: Second\nVERDICT: APPROVE\n",
                   ledger + ledger.splitlines(keepends=True)[-1])
    commit(p.root, "matching duplicates still invalidate the review", amend=True)
    attest(p, private, error="FINDINGS")
    fixture_answer(out, "**VERDICT: APPROVE**\nNo findings. The F1 score and F401 are unchanged.\n"
                        "Round 1's F2 is resolved.\nVERDICT: APPROVE\n")
    commit(p.root, "prose and repeated summary", amend=True)
    assert attest(p, private)["reviewer"] == "claude"


@pytest.mark.parametrize("side", ["dvtm"])
def test_verified_native_private_log(tmp_path, side, monkeypatch):
    """Exercise watch with a local sink, without dispatching a client or staging a private log."""
    import runpy
    from test_tools import ProgressProject, verified_candidate, attest, git_in
    from test_usage_capture import fixture_driver
    p = ProgressProject(tmp_path, side, "milestone", objectives=True)
    _, path, out = verified_candidate(p)
    # Keep the verified brief, but let the ordinary runner produce both results
    # in place of the completed fixture supplied by verified_candidate.
    (out / "run.json").unlink()
    (out / "review.md").unlink()
    monkeypatch.chdir(p.root)
    main = runpy.run_path(str(p.plugin / "skills/process-phase/scripts/review_tool.py"))["main"]

    def fixture_command(argv, root, journal, run, sink, log):
        sink.write(b"No findings.\nVERDICT: APPROVE\n")
        log.write(b"fixture diagnostics")
        return 0

    monkeypatch.setitem(main.__globals__, "preconditions", lambda name: [])
    monkeypatch.setitem(main.__globals__, "reviewer_command", fixture_command)
    # A numbered round reuses a client session by default, which never reaches the local command above.
    monkeypatch.setitem(main.__globals__, "session_round", lambda *args: pytest.fail("launched a client session"))
    assert main(["run", str(out), "--reviewer", "claude", "--no-reuse-session", "--wait"]) == 0
    git_in(p.root, "add", "--", str(out / "run.json"))
    git_in(p.root, "commit", "--amend", "-qm", "fixture command completed")
    private = fixture_driver(p)
    other = out / "unexpected.log"
    other.write_text("unrelated")
    attest(p, private, error="UNCOMMITTED")
    other.unlink()
    result = attest(p, private)
    assert not (out / "review.log").exists()
    assert not git_in(p.root, "ls-files", "*review.log")
    assert "review.log" not in json.dumps(result)
    assert b"fixture diagnostics" not in path.with_name("attestation.json").read_bytes()


@pytest.mark.parametrize("side", ["dvtm"])
def test_verified_native_product_links(tmp_path, side):
    from test_tools import ProgressProject, verified_candidate, attest, git_in, verified_record
    from test_usage_capture import fixture_driver
    p = ProgressProject(tmp_path, side, "milestone", objectives=True)

    def product_links(project):
        # The index accepts tracked links to a file or a real directory, outside the source root.
        (project.root / "latest").symlink_to("src/reader.py")
        (project.root / "tool").symlink_to("src")
        git_in(project.root, "add", "--", "src", "latest", "tool")

    def linked(folder):
        return {f["path"]: f["sha256"] for f in json.loads((folder / "brief.json").read_bytes())["files"]}

    notes, path, out = verified_candidate(p, change=product_links)
    private = fixture_driver(p)
    good = git_in(p.root, "rev-parse", "HEAD")
    # A brief still describes a dangling link and a gitlink. The index then refuses both.
    (p.root / "dangling").symlink_to("../absent")
    git_in(p.root, "update-index", "--add", "--cacheinfo", "160000", p.project, "vendor")
    (p.root / "vendor").mkdir()
    commit(p.root, "links the index refuses")
    second = out.with_name("phase-1-r2")
    fixture_round(p, second, json.loads((out / "brief.json").read_bytes())["base"], [notes / "phase-1-spec.md"])
    files = linked(second)
    assert files["dangling"] == hashlib.sha256(b"../absent").hexdigest()
    assert files["vendor"] == hashlib.sha256(p.project.encode()).hexdigest()
    commit(p.root, "review the refused links")
    attest(p, private, error="INDEX_REQUIRED", code=2, message="unsafe_path")
    (p.root / "dangling").unlink()
    commit(p.root, "leave only the gitlink")
    attest(p, private, error="INDEX_REQUIRED", code=2, message="ambiguous_scope")
    git_in(p.root, "reset", "--hard", good)
    ledger = out / "FINDINGS.md"
    data = ledger.read_bytes()
    ledger.unlink()
    ledger.symlink_to("review.md")
    commit(p.root, "unsafe evidence", amend=True)
    attest(p, private, error="UNSAFE_PATH")
    ledger.unlink()
    ledger.write_bytes(data)
    commit(p.root, "restore ordinary ledger", amend=True)
    result = attest(p, private)
    files = linked(out)
    assert files["latest"] == hashlib.sha256(b"src/reader.py").hexdigest()
    assert files["tool"] == hashlib.sha256(b"src").hexdigest()
    verified_record(p, notes, path, result)
    commit(p.root, "retain link metadata")
    assert p.unit("complete")["status"] == "complete"


def untrusted_record(p, notes, path, out, **overrides):
    """Produce a consistent-looking public claim without calling attest or reading private inputs."""
    from test_tools import git_in, verified_record
    approval = json.loads((notes / "phase-1-approval.json").read_bytes())
    brief = json.loads((out / "brief.json").read_bytes())
    files = [path, path.with_name("objective-results.json"), *out.iterdir()]
    evidence = {f.relative_to(p.root).as_posix(): sha(f) for f in files}
    unit = {k: approval[k] for k in ("milestone", "phase", "project", "planning_dir")}
    receipt = path.with_name("attestation.json")
    claim = dict(format="phase-verification/1", **unit, scope="phase-1", approval_sha256=sha(notes / "phase-1-approval.json"),
                 revision=git_in(p.root, "rev-parse", "HEAD"), tested=brief["head"], base=brief["base"],
                 policy_base=p.project, evidence=evidence, driver="codex", reviewer="claude",
                 panel=False, checks={}, usage="observed")
    receipt.write_text(json.dumps(claim | overrides, sort_keys=True, indent=2) + "\n")
    verified_record(p, notes, path, {"attestation": receipt.relative_to(p.root).as_posix()})
    commit(p.root, "public evidence alone")


@pytest.mark.parametrize("side", ["dvtm"])
@pytest.mark.parametrize("case", ["open", "verdict", "patch", "brief", "command", "repair", "settings"])
def test_verified_native_public_replay(tmp_path, side, case):
    from test_tools import ProgressProject, verified_candidate, attest, git_in, verified_record
    from test_usage_capture import fixture_driver
    p = ProgressProject(tmp_path, side, "milestone", objectives=True)
    if case == "settings":
        (p.root / ".devtools/review_tool.settings.json").write_text('{"claude_model":"self-selected"}')
        commit(p.root, "supply own review settings before the approval")
    notes, path, out = verified_candidate(p)
    good = git_in(p.root, "rev-parse", "HEAD")
    run = out / "run.json"
    brief = out / "brief.json"
    if case == "open":
        fixture_answer(out, DEFECT, finding_ledger("open"))
    elif case == "repair":
        fixture_answer(out, DEFECT, finding_ledger("fixed", json.loads(brief.read_bytes())["head"]))
    elif case == "verdict":
        fixture_answer(out, "VERDICT: APPROVE\nVERDICT: CHANGES_REQUESTED\n")
    elif case == "patch":
        import runpy
        helper = runpy.run_path(str(p.plugin / "skills/process-phase/scripts/review_tool.py"))
        patch = out / "diff.patch"
        patch.write_bytes(patch.read_bytes() + b"+extra\n")
        doc = json.loads(brief.read_bytes())
        doc["files"][0]["sha256"] = sha(patch)
        brief.write_text(json.dumps(doc))
        (out / "BRIEF.md").write_text(helper["brief_text"](p.root, out, doc))
        run.write_text(json.dumps(dict(json.loads(run.read_bytes()), brief_sha256=sha(out / "BRIEF.md"))))
    elif case == "brief":
        brief.write_text(json.dumps(dict(json.loads(brief.read_bytes()), question="Different scope")))
    elif case == "command":
        run.write_text(json.dumps(dict(json.loads(run.read_bytes()), argv=["other"])))
    if case != "settings":
        commit(p.root, "change reviewed evidence", amend=True)
    untrusted_record(p, notes, path, out)
    expected = {"open": "FINDINGS", "repair": "FINDINGS", "verdict": "FINDINGS", "settings": "BAD_VERIFICATION"}
    p.unit("complete", error=expected.get(case, "BAD_REVIEW"))
    if case == "settings":
        return  # The live policy case exercises forward recovery.
    git_in(p.root, "reset", "--hard", good)
    private = fixture_driver(p)
    verified_record(p, notes, path, attest(p, private))
    commit(p.root, "legitimate evidence")
    Path(private["journal"]).unlink()
    (p.root / ".devtools/review_tool.settings.json").write_text('{"claude_model":"later"}')
    (p.root / "src/reader.py").write_text("answer = 44\n")
    index_reader(p)
    commit(p.root, "later project settings and product")
    assert p.unit("complete")["status"] == "complete"


@pytest.mark.parametrize("side", ["dvtm"])
def test_verified_native_repair_history(tmp_path, side):
    from test_tools import ProgressProject, verified_candidate, attest, git_in, verification_fixture
    from test_usage_capture import fixture_driver
    p = ProgressProject(tmp_path, side, "milestone", objectives=True)
    notes, path, out = verified_candidate(p)
    private = fixture_driver(p)
    brief = json.loads((out / "brief.json").read_bytes())
    for revision in (brief["base"], brief["head"]):
        fixture_answer(out, DEFECT, finding_ledger("fixed", revision))
        commit(p.root, "claim a repair already read by the reviewer", amend=True)
        attest(p, private, error="FINDINGS")
    (p.root / "src/reader.py").write_text("answer = 43\ndef reader(): return answer\n")
    index_reader(p)
    path.with_name("objective-results.json").unlink()
    fixed = commit(p.root, "actual later repair")
    sibling = git_in(p.root, "commit-tree", brief["base"] + "^{tree}", "-p", brief["base"], "-m", "other branch")
    git_in(p.root, "merge", "--no-edit", sibling)
    second = out.with_name("phase-1-r2")
    fixture_round(p, second, brief["base"], [notes / "phase-1-spec.md"])
    verification_fixture(p, notes / "phase-1-approval.json", path, round=2)
    commit(p.root, "rerun without repairing ledger")
    attest(p, private, error="FINDINGS")
    for wrong in (sibling, git_in(p.root, "rev-parse", "HEAD")):
        (out / "FINDINGS.md").write_text(finding_ledger("fixed", wrong))
        commit(p.root, "wrong side of the review or test boundary")
        attest(p, private, error="FINDINGS")
    (out / "FINDINGS.md").write_text(finding_ledger("fixed", fixed))
    path.with_name("objective-results.json").unlink()
    commit(p.root, "correct ledger")
    # A ledger also read by the latest round must be current. Review the correction.
    fixture_round(p, out.with_name("phase-1-r3"), brief["base"], [notes / "phase-1-spec.md"])
    verification_fixture(p, notes / "phase-1-approval.json", path, round=3)
    commit(p.root, "fresh verification")
    assert attest(p, private)["reviewer"] == "claude"


@pytest.mark.parametrize("side", ["dvtm"])
def test_verified_native_review_policy_introduction(tmp_path, side):
    from test_tools import ProgressProject, verified_candidate, attest, verification_fixture
    from test_usage_capture import fixture_driver
    p = ProgressProject(tmp_path, side, "milestone", objectives=True)
    settings = p.root / ".devtools/review_tool.settings.json"
    notes, path, out = verified_candidate(p, change=lambda p: settings.write_text('{"claude_model":"self-selected"}'))
    private = fixture_driver(p)
    attest(p, private, error="BAD_VERIFICATION", message="protected settings")
    settings.unlink()
    path.with_name("objective-results.json").unlink()
    commit(p.root, "restore the protected absence")
    brief = json.loads((out / "brief.json").read_bytes())
    fixture_round(p, out.with_name("phase-1-r2"), brief["base"], [notes / "phase-1-spec.md"])
    verification_fixture(p, notes / "phase-1-approval.json", path, round=2)
    commit(p.root, "review using protected defaults")
    assert attest(p, private)["reviewer"] == "claude"


@pytest.mark.parametrize("side", ["dvtm"])
def test_verified_native_panel_retry(panel, tmp_path, side):
    from test_tools import CLOSE, VERIFICATION, ProgressProject, verified_candidate, attest, git_in, verification_fixture, verified_record
    from test_usage_capture import fixture_driver
    p = ProgressProject(tmp_path, side, "milestone", objectives=True)
    helper, settings, seen, *_ = panel
    coordinator = settings["coordinator"]
    # Enable the phase policy after the independent plan ruling, before the phase base.
    notes = p.prepare(verification=VERIFICATION, close=CLOSE)
    configure_panel(p.root, coordinator)
    commit(p.root, "project panel")
    git_in(p.root, "branch", "-f", "main", "HEAD")
    notes, path, out = verified_candidate(p, notes=notes, change=index_review_candidate)
    private = fixture_driver(p)

    def bind(folder):
        brief = json.loads((folder / "brief.json").read_bytes())
        ref = "refs/tags/" + folder.name
        git_in(p.root, "update-ref", ref, brief["head"])
        packet = helper["panel_caller_packet"](p.root, folder, brief, "full", [ref])
        binding = dict(ref=ref, round_id=folder.name, packet_sha256=packet.sha256)
        (folder / "panel-round.json").write_text(json.dumps(binding))
        with coordinator.transaction() as state:
            seats = ("codex", "claude", "kimi")
            state["rounds"][folder.name] = dict(
                attempts={k: dict(status="completed", answer=(folder / "review.md").read_text()) for k in seats},
                purpose="project_panel", eligibility="eligible", gate_bearing="claude", packet=packet.sha256,
                root=str(p.root.resolve()), inventory=json.loads(packet.inventory), seats={s: 0 for s in seats})
        return brief, binding

    first, _ = bind(out)
    commit(p.root, "retain original panel")
    (p.root / "extra.txt").write_text("unreviewed")
    commit(p.root, "change after verification")
    attest(p, private, error="STALE_VERIFICATION")
    path.with_name("objective-results.json").unlink()
    commit(p.root, "retire the previous objective report before review")
    second = out.with_name("phase-1-r2")
    fixture_round(p, second, first["base"], [notes / "phase-1-spec.md"])
    _, binding = bind(second)
    verification_fixture(p, notes / "phase-1-approval.json", path, round=2)
    commit(p.root, "updated verification")
    git_in(p.root, "update-ref", binding["ref"], first["head"])
    attest(p, private, error="BAD_REVIEW")
    git_in(p.root, "update-ref", binding["ref"], json.loads(path.read_bytes())["head"])
    result = attest(p, private)
    verified_record(p, notes, path, result)
    commit(p.root, "retain both rounds")
    git_in(p.root, "update-ref", "-d", binding["ref"])
    coordinator.database.unlink()
    assert p.unit("complete")["verification"]["panel"]
    assert not seen


@pytest.mark.parametrize("side", ["dvtm"])
def test_plan_triage_numbered_defects(tmp_path, side):
    import runpy
    check = runpy.run_path(str(ROOT / f"plugins/{side}/skills/process-phase/scripts/review_tool.py"))["check_ledger"]
    first = plan_row("agy")
    second = plan_row("agy", "F2")
    text = ("### Contract Defects (Blocking)\n\n#### 1. One writer\n"
            "1. Reproduce it\n2. Observe the conflict\n"
            "~~~text\n#### 2. Example only\n~~~\n"
            "#### 2. Lost proof\n### What Was Verified\n#### 3. Inputs\n"
            "VERDICT: CHANGES_REQUESTED\n")
    replies = {"agy": text}
    assert not check(tmp_path, plan_ledger(first, second), True, plan_answers=replies)[1]
    assert check(tmp_path, plan_ledger(first), True, plan_answers=replies)[1] == ["agy: missing F2"]
    assert check(tmp_path, plan_ledger(first, first, second), True, plan_answers=replies)[1]
    assert check(tmp_path, plan_ledger(second), True, plan_answers=replies)[1] == ["agy: missing F1"]
    assert check(tmp_path, "No findings.", True, plan_answers=replies)[1]
    assert replies["agy"] == text


def test_plan_triage_numbered_heading_boundaries(tmp_path):
    import runpy
    check = runpy.run_path(str(ROOT / "plugins/dvtm/skills/process-phase/scripts/review_tool.py"))["check_ledger"]
    one = plan_ledger(plan_row())
    heading = "## Findings\n### 1. Lost update\n"
    verdict = "VERDICT: CHANGES_REQUESTED\n"
    assert not check(tmp_path, one, True, plan_answers={"codex": heading + verdict})[1]
    for invalid in ("## Evidence\n### 1. Lost update\n", "## Findings\n1. A list item\n",
                    "## Findings\n#### 1. Too deep\n", "```md\n" + heading + "```\n",
                    heading + "### 1. Repeated\n", heading + "F1. Another defect\n",
                    heading + "### 03. Malformed\n", heading + "### 3. Skipped\n"):
        assert check(tmp_path, one, True, plan_answers={"codex": invalid + verdict})[1], invalid
    for extra in ("### 3. Skipped\n", "F2. Ambiguous second format\n"):
        ledger = plan_ledger(plan_row(), plan_row(fid="F3" if extra.startswith("#") else "F2"))
        assert check(tmp_path, ledger, True, plan_answers={"codex": heading + extra + verdict})[1]


LAUNCH_ANSWER = "Café\nVERDICT: APPROVE"
LAUNCH_CLIENT = r'''#!/usr/bin/env python3
import json, os, signal, sys
from pathlib import Path

binary = Path(__file__)
args = sys.argv[1:]
if args == ["login", "status"]:
    sys.exit(0)
clients = json.loads(binary.with_name("clients.json").read_text())
log = binary.with_name("dispatches")
with log.open("a") as stream:
    print(binary.name, file=stream)
session = "session-" + str(len(log.read_text().splitlines()))
answer = clients["answer"]
if binary.name == "agy":
    print(clients["agy"], end="")
elif binary.name == "claude":
    if "--output-format" in args:
        print(json.dumps(dict(type="result", subtype="success", result=answer,
                              session_id=session, modelUsage=clients["claude"])))
    else:
        print(answer)
else:
    if args[-1] == "interrupt":
        os.kill(os.getpid(), signal.SIGTERM)
    review = "-o" in args
    if review:
        Path(args[args.index("-o") + 1]).write_text(answer + "\n")
    if "--json" in args:
        wire = binary.with_name("stdout.bin")
        if wire.exists():
            sys.stdout.buffer.write(wire.read_bytes())
            if clients.get("echo_stdin"):
                sys.stderr.buffer.write(sys.stdin.buffer.read())
        else:
            usage = clients["codex_review" if review else "helper"]
            print(json.dumps(dict(type="thread.started", thread_id=session)))
            print(json.dumps(dict(type="turn.completed", usage=usage)))
sys.stdout.flush()
sys.stderr.flush()
if clients.get("signal"):
    os.kill(os.getpid(), clients["signal"])
if clients.get("delay"):
    import time
    time.sleep(clients["delay"])
sys.exit(clients.get("exit", 0))
'''


def install_launch_clients(cli):
    case = LAUNCH_CASES["combined"]
    clients = {"answer": LAUNCH_ANSWER,
               "claude": {"claude-opus-4-8": LAUNCH_CASES["mixed"]["claude"]}}
    for source in ("helper", "codex_review"):
        keys = ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_output_tokens")
        clients[source] = {key: value for key, value in zip(keys, case[source], strict=True)
                           if value is not None}
    events = agy_events()
    events[0]["init"]["agent"] = "dvt-review"
    events[-1]["result"]["response"] = LAUNCH_ANSWER + "\n"
    clients["agy"] = agy_stdout(events)
    cli.bin.mkdir()
    (cli.bin / "clients.json").write_text(json.dumps(clients))
    for name in LAUNCH_CASES["review"]["routes"]:
        executable = cli.bin / name
        executable.write_text(LAUNCH_CLIENT)
        executable.chmod(0o700)
    settings = cli.repo / ".devtools/review_tool.settings.json"
    settings.parent.mkdir()
    settings.write_text(json.dumps({"agy_model": AGY_MODEL}))
    (cli.repo / "subject.txt").write_text("Synthetic review subject\n")


def configure_launch_client(cli, **values):
    path = cli.bin / "clients.json"
    path.write_text(json.dumps({**json.loads(path.read_bytes()), **values}))


def prepare_launch_round(cli, workflow, folder):
    watcher = ROOT / "plugins" / cli.plugin / "skills" / workflow / "scripts/review_tool.py"
    cli.call(watcher, "brief", folder, "--subject", "spec", "--question", "Is the subject correct?",
             "--file", "subject.txt")
    return watcher


def launch_review(cli, workflow, reviewer, folder, *flags, background=False):
    watcher = prepare_launch_round(cli, workflow, folder)
    cli.call(watcher, "run", folder, "--reviewer", reviewer, *flags,
             *([] if background else ["--wait"]), clock=None if background else OBSERVED)
    out = cli.repo / folder
    run = wait_for_launch_review(out)
    assert (run["state"], run["exit"]) == ("done", 0), run
    answer = (out / "review.md").read_bytes()
    assert answer == (LAUNCH_ANSWER + "\n").encode()
    assert run["review_sha256"] == hashlib.sha256(answer).hexdigest()
    (out / "FINDINGS.md").write_text("No findings.\n")
    status = cli.call(watcher, "status", folder, "--format", "json")
    assert json.loads(status.stdout)["ok"]
    return run, answer


def test_agy_measured_launch(delegation):
    cli = delegation
    install_launch_clients(cli)
    events = agy_events()
    events[0]["init"]["agent"] = "dvt-review"
    events[-2]["step_update"]["usage"] = dict(input_tokens=21, cache_read_tokens=7,
                                               output_tokens=4, thinking_tokens=3)
    events[-1]["result"].update(response=LAUNCH_ANSWER + "\n", usage=dict(input_tokens=42))
    configure_launch_client(cli, agy=agy_stdout(events))
    cli.authorize_launch(["review-agy"])
    run, _ = launch_review(cli, "process-phase", "agy", "scoped", "--launch-scope", cli.launch_scope,
                           "--attempt", "agy")
    assert run["usage_capture"] == "observed"
    row, = json.loads(cli.launch_journal.read_bytes())["attempts"][0]["observations"]
    assert row["harness"] == "agy" and row["provider"] == "google" and row["model"] == AGY_MODEL
    assert row["tokens"] == dict(fresh_input=14, cache_read=7, cache_write=0, output=4, reasoning_output=3)
    report = cli.report("--launch-journal", cli.launch_journal, native=False)
    assert report["coverage"]["phases"][0]["measured"] == 1


@pytest.mark.parametrize("workflow", ["process-phase", "process-milestone-phase"])
@pytest.mark.parametrize("reviewer", LAUNCH_CASES["review"]["routes"])
@pytest.mark.parametrize("with_driver", [False, True], ids=["no-driver", "unmeasured-driver"])
def test_delegated_launch_review_routes(delegation, workflow, reviewer, with_driver):
    from datetime import date, datetime, timedelta, timezone

    cli = delegation
    install_launch_clients(cli)
    # The detached watcher uses the real clock. Both it and the clocked foreground
    # run fall after activation, including on hosts running before the fixture day.
    first_day = min(date.fromisoformat(DAY), datetime.now(timezone.utc).date())
    activation = first_day.isoformat() + "T00:00:00+00:00"
    cli.harness = "codex"
    parent = None
    if with_driver:
        cli.arm("phase-2", at=activation)
        cli.hook("UserPromptSubmit", activation)
        parent = cli.check(phase="phase-2").stdout.strip()
    source = "review-" + reviewer
    cli.authorize_launch([source], activation=activation, parent=parent,
                         driver=cli.driver if with_driver else None)
    original = cli.driver.read_bytes() if with_driver else None
    plain, answer = launch_review(cli, workflow, reviewer, "control")
    assert not cli.launch_journal.exists()
    expected_status = "unsupported" if reviewer == "agy" else "observed"
    for index, name in enumerate(("scoped", "both"), 1):
        legacy = ["--usage-journal", cli.driver] if name == "both" else []
        run, actual = launch_review(cli, workflow, reviewer, name, "--launch-scope", cli.launch_scope,
                                    "--attempt", "call-" + name, *legacy, background=name == "both")
        assert actual == answer and run["review_sha256"] == plain["review_sha256"]
        assert run["usage_capture"] == expected_status
        assert str(cli.launch_scope) not in json.dumps(run) and "call-" + name not in json.dumps(run)
        assert (cli.driver.read_bytes() if cli.driver.exists() else None) == original
        attempts = json.loads(cli.launch_journal.read_bytes())["attempts"]
        assert len(attempts) == index and len({row["id"] for row in attempts}) == index
        for attempt in attempts:
            assert (attempt["source"], attempt["status"]) == (source, "completed")
            if reviewer == "agy":
                assert attempt["observations"] == []
            else:
                row, = attempt["observations"]
                assert (row["role"], row["scope_basis"], row["run"]) == ("review", "review_launch", attempt["id"])
                tokens = row["tokens"]
                if reviewer == "claude":
                    assert row["model"] == "claude-opus-4-8"
                    assert (tokens["fresh_input"], tokens["cache_read"], tokens["cache_write"],
                            tokens["output"]) == (8, 3, 2, None)
                else:
                    assert (tokens["fresh_input"], tokens["cache_read"], tokens["output"]) == (8, 2, 3)
    # Import both receipt times even across a real UTC midnight.
    end = max(date.fromisoformat(DAY), date.fromisoformat(run["finished"][:10])) + timedelta(days=1)
    sources = ["--journal", cli.driver] if with_driver else []
    report = cli.report("--launch-journal", cli.launch_journal, *sources, native=False,
                        start=activation[:10], end=end.isoformat())
    coverage, = report["coverage"]["phases"]
    assert coverage["coverage"] == "partial" and not coverage["driver_measured"]
    assert coverage["measured"] == (0 if reviewer == "agy" else 2)
    cli.check("--completed", parent or "0" * 64, phase="phase-2", status=1)

    before = cli.launch_journal.read_bytes()
    legacy, actual = launch_review(cli, workflow, reviewer, "legacy", "--usage-journal", cli.driver)
    assert actual == answer and legacy["review_sha256"] == plain["review_sha256"]
    assert legacy["usage_capture"] == "setup_unavailable"
    watcher = ROOT / "plugins" / cli.plugin / "skills" / workflow / "scripts/review_tool.py"
    assert "--role review" in cli.call(watcher, "status", "legacy").stdout
    assert (cli.driver.read_bytes() if cli.driver.exists() else None) == original
    assert cli.launch_journal.read_bytes() == before
    assert (cli.bin / "dispatches").read_text().splitlines() == [reviewer] * 4



def wait_for_launch_review(out):
    deadline = time.monotonic() + 20
    while True:
        run = json.loads((out / "run.json").read_bytes())
        if run["state"] not in ("starting", "running"):
            return run
        assert time.monotonic() < deadline, f"watcher still {run['state']}"
        time.sleep(0.05)


@pytest.mark.parametrize("background", [False, True], ids=["foreground", "background"])
def test_delegated_launch_review_setup_refusal(delegation, background):
    cli = delegation
    install_launch_clients(cli)
    cli.harness = "codex"
    activation = "2000-01-01T00:00:00+00:00"
    cli.arm("phase-2", at=activation)
    cli.hook("UserPromptSubmit", activation)
    driver = cli.driver.read_bytes()
    cli.authorize_launch(["codex-exec"], driver=cli.driver, activation=activation)
    workflow = "process-phase" if background else "process-milestone-phase"
    watcher = prepare_launch_round(cli, workflow, "round")
    args = ("run", "round", "--reviewer", "codex", "--usage-journal", cli.driver)
    flags = ("--launch-scope", cli.launch_scope, "--attempt", "private-review")
    out = cli.repo / "round"
    before = {p.name: p.read_bytes() for p in out.iterdir() if p.is_file()}
    wait = () if background else ("--wait",)
    cli.call(watcher, *args, *flags, "--dry-run", *wait)
    for incomplete in (flags[:2], flags[2:]):
        cli.call(watcher, *args, *incomplete, *wait, status=1)
    assert {p.name: p.read_bytes() for p in out.iterdir() if p.is_file()} == before
    assert not cli.launch_journal.exists() and not (cli.bin / "dispatches").exists()
    cli.call(watcher, *args, *flags, *wait, clock=None if background else OBSERVED,
             status=0 if background else 1)
    run = wait_for_launch_review(out)
    assert (run["state"], run["exit"], run["usage_capture"]) == ("failed", 1, "setup_unavailable")
    assert not (cli.bin / "dispatches").exists() and not cli.launch_journal.exists()
    assert all(value not in json.dumps(run) for value in (str(cli.launch_scope), "private-review"))
    assert cli.driver.read_bytes() == driver


@pytest.mark.parametrize("change", ["attempt", "scope-bytes", "scope-path", "direct"])
def test_delegated_launch_pending_binding(delegation, change):
    cli = delegation
    install_launch_clients(cli)
    cli.authorize_launch(["review-codex"])
    watcher = prepare_launch_round(cli, "process-phase", "bound")
    # Hold the parent's frame before the detached watcher reads it.
    frame = cli.base / "pending.bin"
    hold = f"""
import subprocess
from types import SimpleNamespace
popen = subprocess.Popen
def hold(argv, *args, **kwargs):
    if '_watch' in argv and kwargs.get('start_new_session'):
        return SimpleNamespace(stdin=open({str(frame)!r}, 'wb'))
    return popen(argv, *args, **kwargs)
subprocess.Popen = hold
"""
    cli.call(watcher, "run", "bound", "--reviewer", "codex", "--launch-scope", cli.launch_scope,
             "--attempt", "bound-key", clock=OBSERVED, after_load=hold)
    pending = frame.read_bytes()
    assert json.loads((cli.repo / "bound/run.json").read_bytes())["state"] == "starting"
    if change == "direct":
        cli.call(watcher, "_watch", "bound", stdin_bytes=pending, status=2)
    else:
        description = json.loads(pending[32:])
        if change == "attempt":
            description["attempt"] = "replacement"
        elif change == "scope-path":
            other = cli.launch_scope.with_name("other.json")
            other.write_bytes(cli.launch_scope.read_bytes())
            other.chmod(0o600)
            description["scope"] = str(other)
        else:
            with cli.launch_scope.open("ab") as scope:
                scope.write(b"\n")
        # The detached entry point receives the original digest and proposed bytes.
        invoke = "main = main.__globals__['background_main']; sys.exit(main(sys.argv[1:], sys.stdin.buffer))"
        refused = cli.call(watcher, "_watch", "bound", clock=OBSERVED, after_load=invoke,
                           stdin_bytes=pending[:32] + json.dumps(description).encode(),
                           status=1 if change == "scope-bytes" else 2)
        if change == "scope-bytes":
            run = json.loads((cli.repo / "bound/run.json").read_bytes())
            assert (run["state"], run["usage_capture"]) == ("failed", "setup_unavailable")
        else:
            assert b"pending review" in refused.stderr
    assert not cli.launch_journal.exists() and not (cli.bin / "dispatches").exists()


@pytest.mark.parametrize("reviewer,fault", [
    ("codex", "exit"), ("claude", "exit"), ("codex", "timeout"), ("agy", "verdict"),
])
def test_delegated_launch_review_failure_matches_control(delegation, reviewer, fault):
    cli = delegation
    install_launch_clients(cli)
    cli.authorize_launch(["review-" + reviewer])
    if fault == "exit":
        configure_launch_client(cli, exit=23)
    elif fault == "timeout":
        configure_launch_client(cli, delay=12)
    else:
        events = agy_events()
        events[0]["init"]["agent"] = "dvt-review"
        events[-1]["result"]["response"] = "A result without a verdict.\n"
        configure_launch_client(cli, agy=agy_stdout(events))
    results = []
    for scoped in (False, True):
        folder = "scoped" if scoped else "control"
        watcher = prepare_launch_round(cli, "process-milestone-phase", folder)
        flags = ("--launch-scope", cli.launch_scope, "--attempt", "private-outcome") if scoped else ()
        # Shorten only the synthetic watcher's deadline for the timeout control.
        deadline = "main.__globals__['DEFAULT_SETTINGS']['timeout_minutes'] = 0.025" if fault == "timeout" else ""
        cli.call(watcher, "run", folder, "--reviewer", reviewer, *flags, "--wait", clock=OBSERVED,
                 after_load=deadline, status=1)
        out = cli.repo / folder
        run = json.loads((out / "run.json").read_bytes())
        answer = out / "review.md"
        data = answer.read_bytes() if answer.exists() else None
        assert run["review_sha256"] == (hashlib.sha256(data).hexdigest() if data is not None else None)
        assert run["state"] == "failed"
        results.append((data, run["review_sha256"], run["exit"], run.get("note")))
        if not scoped:
            assert not cli.launch_journal.exists()
    assert results[0] == results[1]
    assert run["exit"] == {"exit": 23, "timeout": None, "verdict": 1}[fault]
    assert (cli.bin / "dispatches").read_text().splitlines() == [reviewer, reviewer]
    attempt, = json.loads(cli.launch_journal.read_bytes())["attempts"]
    assert attempt["status"] == {"exit": "failed", "timeout": "interrupted", "verdict": "completed"}[fault]
    source, = cli.launch_report()["coverage"]["launches"]
    if reviewer == "agy":
        assert run["usage_capture"] == "unsupported" and source["measured"] == 0
        assert source["gaps"]["unsupported"] == 1 and not attempt["observations"]
    else:
        assert source["measured"] == 1 and source["gaps"][attempt["status"]] == 1
        assert run["usage_capture"] == "observed"
        row, = attempt["observations"]
        assert row["tokens"]["fresh_input"] == 8



@pytest.mark.parametrize("count", [2, 12])
def test_plan_triage_numbered_findings_status_and_replay(project, panel, count):
    folder = Path("notes/reviews/plan-r1")
    lines = ["## Blocking", "1. **Missing boundary check**", "   1. **Suggested fix**",
             "The empty input reaches the reader.", "2. **Incorrect total**"]
    if count == 12:
        lines += ["## Hardening", *(f"{n}. **Missing case {n}**" for n in range(3, 11))]
        lines += ["    ~~~md", "    F9. Example", "    ~~~", "11. **Eleven**", "12. **Twelve**"]
    answer = "\n".join([*lines, "VERDICT: CHANGES_REQUESTED", ""])
    assert plan_brief(project, folder)[0] == 0
    assert review(project, "run", folder, "--wait", FAKE_REVIEW=answer)[0] == 0

    out = project / folder
    saved = out / "review.md"
    run = (out / "run.json").read_bytes()
    assert saved.read_bytes() == answer.encode()
    assert json.loads(run)["review_sha256"] == sha(saved)
    answers = {"codex": saved.read_text()}
    rows = [plan_row(fid=f"F{n}") for n in range(1, count + 1)]
    replay = panel[0]["plan_ledger"]
    ledger = out / "FINDINGS.md"
    ledger.write_text(plan_ledger(*rows[:-1]))
    code, output = review(project, "status", folder, "--format", "json")
    assert code == 1 and f"F{count}" in str(json.loads(output)["rounds"][0]["problems"]), output
    with pytest.raises(panel[0]["Stop"], match=f"F{count}"):
        replay(project, ledger.read_bytes(), answers, set(), True)

    ledger.write_text(plan_ledger(*rows))
    code, output = review(project, "status", folder)
    assert code == 0, output
    assert set(replay(project, ledger.read_bytes(), answers, set(), True)) == {
        ("codex", row["Id"]) for row in rows}
    assert saved.read_bytes() == answer.encode()
    assert (out / "run.json").read_bytes() == run

    saved.write_text(answer.replace("Incorrect total", "Incorrect sum"))
    assert review(project, "status", folder)[0] == 1


def test_plan_triage_numbered_findings_mixed_answer_status_and_replay(project, panel):
    folder = Path("notes/reviews/plan-r1")
    answer = "F2. Explicit finding\n1. **Numbered finding**\nVERDICT: APPROVE\n"
    assert plan_brief(project, folder)[0] == 0
    assert review(project, "run", folder, "--wait", FAKE_REVIEW=answer)[0] == 0
    out = project / folder
    ledger = out / "FINDINGS.md"
    ledger.write_text(plan_ledger(plan_row(fid="F2")))
    assert review(project, "status", folder)[0] == 1
    with pytest.raises(panel[0]["Stop"]):
        panel[0]["plan_ledger"](project, ledger.read_bytes(), {"codex": (out / "review.md").read_text()}, set(), True)


@pytest.mark.parametrize(("items", "ids"), [
    ("1. **First**\nF2. Second", ["F1", "F2"]),
    ("F2. Second\n1. **First**", ["F1", "F2"]),
    ("1. **First**\n## Hardening\n1. **Restart**", ["F1"]),
    ("1. **First**\n2. **Second**\n2. **Duplicate**", ["F1", "F2"]),
    ("1. **First**\n3. **Skipped**", ["F1", "F3"]),
    ("1. **First**\n 2. **Second**", ["F1"]),
    ("1. **First**\n- - -\n  2. **Second**", ["F1"]),
    ("1. **First**\n* * *\n  2. **Second**", ["F1"]),
    ("1. **First**\n## 2. **Second**", ["F1"]),
    ("1. **First**\n  1. __Restart__", ["F1"]),
    (" 1. **Hidden**", []),
    ("F1. First\n~~~sh\nexample\nF2. Hidden", ["F1"]),
    ("1. **First**\n   ```\n   x\n```\n2. **Second**", ["F1"]),
    ("- F1. First\n  ~~~sh\n  x\n ~~~~\n- F2. Second", ["F1"]),
    ("- F1. First\n  ```\n  x\n```\n- F2. Second", ["F1"]),
    ("1. **First**\n2. Plain list item", ["F1"]),
    ("1. Plain list item\n1. **First**", ["F1"]),
    ("1. **First**\n* * list item", ["F1"]),
    ("1. **Wrapped\ntitle**", []),
    ("1) **Wrong delimiter**", []),
    ("1. ****", []),
    ("1. *****", []),
    ("1. ** * **", ["F1"]),
    ("1. **Fix**\n2. **F2** Second", ["F1", "F2"]),
    ("1. **First**\n| F1 | hardening |", ["F1"]),
    ("- Other item\n1. **First**", ["F1"]),
    ("1. **First**\n- Other item", ["F1"]),
    ("2. **Starts at two**", []),
])
def test_plan_triage_numbered_findings_ambiguity(tmp_path, panel, items, ids):
    answers = {"agy": items + "\nVERDICT: APPROVE\n"}
    ledger = plan_ledger(*(plan_row("agy", fid) for fid in ids)) if ids else "No findings.\n"
    problems = panel[0]["check_ledger"](tmp_path, ledger, True, plan_answers=answers)[1]
    assert any("ambiguous numbered findings" in problem for problem in problems), problems
    with pytest.raises(panel[0]["Stop"], match="ambiguous numbered findings"):
        panel[0]["plan_ledger"](tmp_path, ledger.encode(), answers, set(), True)


@pytest.mark.parametrize(("body", "ids"), [
    ("- F1: Invalid input\n1. Run the command\n2. Observe exit 0", ["F1"]),
    ("F7a. Check\n1) First step\n2) Second step", ["F7a"]),
    ("1. Findings: none.\n2. Checked tests.\n3. Could not run live calls.", []),
    ("F1. Overflow\n2**31 wraps to negative.", ["F1"]),
    ("F1. Precedence bug\n2)**3 differs from (1 + 2)**3.", ["F1"]),
    ("1. **First**\n3.x rejects bytes.\n1.py fails.\n2. **Second**", ["F1", "F2"]),
    ("1. **First**\n    ```md\n    F9. Example\n    ```\n2. **Second**", ["F1", "F2"]),
    ("1. **First**\n    ~~~\n    F9. Example\n2. **Second**", ["F1", "F2"]),
    ("0 **errors**\n2026: **Note**", []),
    ("1. **First**\n- - -\n2. **Second**\n* * *", ["F1", "F2"]),
    ("1. **First**\n2**31 wraps\n0 **errors**\n2. __Second__", ["F1", "F2"]),
])
def test_plan_triage_numbered_findings_prose(tmp_path, panel, body, ids):
    answer = body + "\nVERDICT: " + ("CHANGES_REQUESTED" if ids else "APPROVE") + "\n"
    answers = {"agy": answer}
    ledger = plan_ledger(*(plan_row("agy", fid) for fid in ids)) if ids else "No findings.\n"
    assert not panel[0]["check_ledger"](tmp_path, ledger, True, plan_answers=answers)[1]
    replay = panel[0]["plan_ledger"](tmp_path, ledger.encode(), answers, set(), True)
    assert set(replay) == {("agy", fid) for fid in ids}


@pytest.mark.parametrize("example", [
    "```md\n    ```\n    example\n```",
    "```md\n    ```\n    F9. Example\n    ```\n```",
    "~~~md\n\t~~~\n    F9. Example\n  ~~~",
    "    ```md\n   F9. Example\n    ```",
    "\t```md\n    F9. Example\n    ```",
    "    ~~~md\n        ~~~\n    F9. Example\n    ~~~",
])
def test_plan_triage_numbered_findings_fence_columns(tmp_path, panel, example):
    answer = f"1. **First**\n{example}\n2. **Second**\nVERDICT: CHANGES_REQUESTED\n"
    answers = {"agy": answer}
    first = plan_row("agy")
    partial = plan_ledger(first)
    check = panel[0]["check_ledger"]
    replay = panel[0]["plan_ledger"]
    assert "agy: missing F2" in check(tmp_path, partial, True, plan_answers=answers)[1]
    with pytest.raises(panel[0]["Stop"], match="missing F2"):
        replay(tmp_path, partial.encode(), answers, set(), True)
    complete = plan_ledger(first, plan_row("agy", "F2"))
    assert not check(tmp_path, complete, True, plan_answers=answers)[1]
    assert set(replay(tmp_path, complete.encode(), answers, set(), True)) == {("agy", "F1"), ("agy", "F2")}


@pytest.mark.parametrize(("body", "ids"), [
    ("- Blocking\n  - F1. First bug\n    - Reproduction:\n      ```sh\n      cmd\n      ```\n  - F2. Second bug",
     ["F1", "F2"]),
    ("- Blocking\n  10. F10. First\n      ~~~\n      F9. Example\n      ~~~\n  11. F11. Second",
     ["F10", "F11"]),
    ("- Blocking\n    - F1. First\n      ~~~\n      F9. Example\n      ~~~\n    - F2. Second",
     ["F1", "F2"]),
    ("- Blocking\n  - F1. First\n    - Repro\n      ~~~\n      F9. Example\n  - F2. Second",
     ["F1", "F2"]),
    ("- Blocking\n  - F1. First\n    - ```md\n      F9. Example\n      ```\n  - F2. Second",
     ["F1", "F2"]),
    ("- Blocking\n~~~\nexample\n~~~\n      ~~~\n      F9. Example\n      ~~~\n  - F2. Second",
     ["F2"]),
])
def test_plan_triage_numbered_findings_nested_lists(tmp_path, panel, body, ids):
    answers = {"agy": body + "\nVERDICT: APPROVE\n"}
    rows = [plan_row("agy", fid) for fid in ids]
    complete = plan_ledger(*rows)
    partial = plan_ledger(*rows[:-1]) if len(rows) > 1 else "No findings.\n"
    check, replay = panel[0]["check_ledger"], panel[0]["plan_ledger"]
    assert f"agy: missing {ids[-1]}" in check(tmp_path, partial, True, plan_answers=answers)[1]
    with pytest.raises(panel[0]["Stop"], match=f"missing {ids[-1]}"):
        replay(tmp_path, partial.encode(), answers, set(), True)
    assert not check(tmp_path, complete, True, plan_answers=answers)[1]
    assert set(replay(tmp_path, complete.encode(), answers, set(), True)) == {("agy", fid) for fid in ids}


def test_plan_triage_numbered_findings_compatibility_and_seats(tmp_path, panel):
    check = panel[0]["check_ledger"]
    answers = {
        "agy": ("1. **Missing input**\n```md\n1. **Example**\nF9. Example\n"
                "- Other item\n| F1 | hardening |\n```\n"
                "2. **Incorrect total**\nVERDICT: CHANGES_REQUESTED\n"),
        "codex": ("1. **F1. Missing input**\n2. F7a. Extra check\n`F8` is a code mention.\n"
                  "| F7a | hardening |\nVERDICT: CHANGES_REQUESTED\n"),
    }
    rows = [plan_row("agy"), plan_row("agy", "F2"), plan_row(), plan_row(fid="F7a")]
    assert not check(tmp_path, plan_ledger(*rows), True, plan_answers=answers)[1]
    for invalid in (rows[1:], [*rows, rows[0]]):
        assert check(tmp_path, plan_ledger(*invalid), True, plan_answers=answers)[1]
    for verdict in ("", "VERDICT: MAYBE", "VERDICT: APPROVE\nVERDICT: CHANGES_REQUESTED"):
        replies = dict(answers, agy=answers["agy"].replace("VERDICT: CHANGES_REQUESTED", verdict))
        assert check(tmp_path, plan_ledger(*rows), True, plan_answers=replies)[1]
    assert not check(tmp_path, "No findings.\n", True,
                     plan_answers={"agy": "No findings.\nVERDICT: APPROVE\n"})[1]


def test_plan_triage_numbered_findings_open_blocker(tmp_path, panel):
    answers = {"agy": "1. **Incorrect total**\nVERDICT: CHANGES_REQUESTED\n"}
    row = plan_row("agy", Class="blocking", Disposition="open", Action="add", Obligation="O1", Target="")
    ledger = plan_ledger(row).encode()
    replay = panel[0]["plan_ledger"]
    assert replay(tmp_path, ledger, answers, {"O1"}, False)["agy", "F1"]["Disposition"] == "open"
    with pytest.raises(panel[0]["Stop"]):
        replay(tmp_path, ledger, answers, {"O1"}, True)



def test_repair_packet_references_only_prior_sibling_patches(project):
    import runpy

    tool = runpy.run_path(str(project / SCRIPT))
    notes = project / ".planning/milestones/totals/notes"
    notes.mkdir(parents=True)
    spec = notes / "phase-1-spec.md"
    spec.write_text("Show the total.\n")
    base = commit(project, "spec")
    for number in (1, 2, 3):
        (project / "src/diff.patch").write_text(f"product patch {number}\n")
        commit(project, "change the product")
        out = notes / f"reviews/phase-1-r{number}"
        code, message = review(project, "brief", str(out), "--subject", "phase", "--base", base,
                               "--question", "Check totals", "--file", str(spec), "--compact-kimi-phase")
        assert code == 0, message
        commit(project, "retain the round")

    brief = json.loads((out / "brief.json").read_bytes())
    for reviewer in ("agy", "kimi"):
        packet = json.loads(tool["bound_packet"](project, out, brief, reviewer=reviewer))
        files = {row["path"]: row for row in packet["files"]}
        patch = files[(out / "diff.patch").relative_to(project).as_posix()]["text"]
        assert "product patch 3" in patch and "product patch 1" not in patch and "product patch 2" not in patch
        for number in (1, 2):
            old = out.with_name(f"phase-1-r{number}") / "diff.patch"
            name = old.relative_to(project).as_posix()
            assert files[name] == {"path": name, "sha256": sha(old)}
    with pytest.raises(tool["Stop"], match="invalid prior review patches"):
        tool["brief_text"](project, out, dict(brief, prior_patches=["src/diff.patch"]))
    old.write_text("tampered")
    with pytest.raises(tool["Stop"], match="changed since the brief"):
        tool["bound_packet"](project, out, brief)


def test_native_kimi_compact_phase_packet(project, monkeypatch):
    import runpy

    tool = runpy.run_path(str(project / SCRIPT))
    notes = project / ".planning/milestones/totals/notes"
    notes.mkdir(parents=True)
    specs = [notes / f"phase-{number}-spec.md" for number in (1, 2)]
    for spec in specs:
        spec.write_text(f"Acceptance criteria for {spec.stem}.\n")
    base = commit(project, "approve phase specs")
    source = project / "notes/example.txt"
    source.write_bytes(b"def total():\r\n    return 2\r\n")
    commit(project, "implement totals")
    folder = notes / "reviews/phase-1-r1"
    args = ["brief", str(folder), "--subject", "phase", "--base", base, "--compact-kimi-phase",
            "--question", "Does total meet the spec?", "--claim", "It returns two."]
    code, output = review(project, *args)
    assert code == 2 and "name this phase's spec" in output and not folder.exists()
    for spec in specs:
        args.extend(["--file", str(spec.relative_to(project))])
    code, output = review(project, *args)
    assert code == 0, output
    brief = json.loads((folder / "brief.json").read_bytes())
    run = dict(reviewer="kimi", model="k3.1-pro", brief_sha256=sha(folder / "BRIEF.md"),
               packet_brief_sha256=sha(folder / "brief.json"))
    packets = []

    def receive(run, packet):
        packets.append(json.loads(packet))
        run.update(observed_model=run["model"], effort_control={"thinkingEffort": "high"})
        return "VERDICT: APPROVE"

    send = tool["packet_review"]
    monkeypatch.setitem(send.__globals__, "packet_cli_review", receive)
    send(project, folder, run, brief)
    packet, = packets
    assert (packet["subject"], packet["question"], packet["claims"]) == (
        "phase", "Does total meet the spec?", ["It returns two."])
    expected = {}
    for path in [folder / "diff.patch", *specs, source]:
        label = path.relative_to(project).as_posix()
        expected[label] = {"path": label, "sha256": sha(path)}
        if path != source:
            expected[label]["text"] = path.read_bytes().decode()
    assert {row["path"]: row for row in packet["files"]} == expected
    other = json.loads(tool["bound_packet"](project, folder, brief, reviewer="agy"))
    assert all("text" in row for row in other["files"])

    original = source.read_bytes()
    source.write_bytes(original + b"# changed\n")
    with pytest.raises(tool["Stop"], match=r"changed since the brief: notes/example\.txt"):
        send(project, folder, run, brief)
    assert len(packets) == 1
    source.write_bytes(original)
    brief["files"] = [row for row in brief["files"] if row["path"] != source.relative_to(project).as_posix()]
    (folder / "BRIEF.md").write_text(tool["brief_text"](project, folder, brief))
    with pytest.raises(tool["Stop"], match="inventory or patch"):
        tool["bound_packet"](project, folder, brief, reviewer="kimi")


def native_kimi_candidate(tmp_path, side, **policy):
    from test_tools import CLOSE, VERIFICATION, ProgressProject, git_in, verified_candidate

    p = ProgressProject(tmp_path, side, "milestone", objectives=True)
    notes = p.prepare(verification=VERIFICATION, close=CLOSE)
    settings = {"kimi_model": "k3.1-pro", **policy}
    (p.root / ".devtools/review_tool.settings.json").write_text(json.dumps(settings))
    commit(p.root, "set the protected review policy before phase entry")
    git_in(p.root, "branch", "-f", "main", "HEAD")
    return p, *verified_candidate(p, notes=notes, change=index_review_candidate)


def native_kimi_run(p, out):
    """Retain an offline Kimi completion for the installed brief."""
    import runpy

    helper = runpy.run_path(str(p.plugin / "skills/process-phase/scripts/review_tool.py"))
    model = "k3.1-pro"
    argv, stdout = helper["command"]("kimi", {"kimi_model": model})
    run = dict(state="done", exit=0, reviewer="kimi", transport="kimi", model=model,
               observed_model=model, effort="high", effort_control={"thinkingEffort": "high"},
               argv=argv, stdout=stdout, brief_sha256=sha(out / "BRIEF.md"),
               packet_brief_sha256=sha(out / "brief.json"), review_sha256=sha(out / "review.md"))
    (out / "run.json").write_text(json.dumps(run))
    return run


@pytest.mark.parametrize("side", ["dvtm"])
def test_native_kimi_phase_and_close_replay(tmp_path, side):
    from test_tools import EXIT_CHECK, attest, verification_fixture, verified_record
    from test_usage_capture import fixture_driver

    p, notes, path, out = native_kimi_candidate(tmp_path, side, reviewer="kimi")
    native_kimi_run(p, out)
    commit(p.root, "retain Kimi phase review", amend=True)
    private = fixture_driver(p)
    phase = attest(p, private)
    assert phase["reviewer"] == "kimi"
    record = verified_record(p, notes, path, phase)
    commit(p.root, "record phase attestation")
    Path(private["journal"]).unlink()
    assert p.unit("complete")["verification"]["reviewer"] == "kimi"

    path = notes.parent / "evidence/close/verification.json"
    plan = notes / "reader-plan.md"
    sweep = {"Who archives the result?": {"answer": "The owner."},
             "Keep the fixture?": {"answer": "Yes."}}
    verification_fixture(p, plan, path, [EXIT_CHECK], sweep=sweep)
    commit(p.root, "retain close exit and question sweep")
    inputs = [plan, notes.parent / "001-plan.md", record, path]
    out = notes / "reviews/close-r1"
    fixture_round(p, out, files=inputs)
    native_kimi_run(p, out)
    commit(p.root, "retain Kimi close review")
    close = attest(p, close=True)
    assert close["reviewer"] == "kimi"

    receipt = p.root / close["attestation"]
    ruling = notes / "close-ruling.md"
    decision = dict(scope="close", decision="owner approved", milestone="reader", project=p.project,
                    planning_dir="my plans", plan_sha256=sha(plan), attestation_sha256=sha(receipt))
    ruling.write_text("dvt-decision " + json.dumps(decision) + "\n")
    p.record("reader", "close", 3, EXIT_CHECK, [*inputs, *sorted(out.iterdir()), receipt, ruling], output="false")
    commit(p.root, "record close attestation and ruling")
    closed = p.unit("close")
    assert closed["status"] == "closed" and closed["verification"]["reviewer"] == "kimi"


@pytest.mark.parametrize("side", ["dvtm"])
def test_native_kimi_run_proof(tmp_path, side):
    from test_tools import attest
    from test_usage_capture import fixture_driver

    p, _, _, out = native_kimi_candidate(tmp_path, side)
    private = fixture_driver(p)
    run = native_kimi_run(p, out)
    for field, value in (
        ("model", "other"), ("observed_model", "other"), ("effort", "low"),
        ("effort_control", {"thinkingEffort": "low"}), ("packet_brief_sha256", None),
        ("packet_brief_sha256", "0" * 64), ("transport", "agy"), ("argv", run["argv"][1:]),
        ("stdout", "review.log"), ("state", "starting"), ("exit", 1),
        ("brief_sha256", "0" * 64), ("review_sha256", "0" * 64),
    ):
        damaged = dict(run)
        if value is None:
            del damaged[field]
        else:
            damaged[field] = value
        (out / "run.json").write_text(json.dumps(damaged))
        commit(p.root, f"damage Kimi {field}", amend=True)
        attest(p, private, error="BAD_REVIEW")
    (out / "run.json").write_text(json.dumps(run))
    commit(p.root, "restore Kimi proof under automatic reviewer policy", amend=True)
    assert attest(p, private)["reviewer"] == "kimi"


@pytest.mark.parametrize("side", ["dvtm"])
@pytest.mark.parametrize("policy", [{"reviewer": "claude"}, {"kimi_model": ""}, {"panel_policy": "required"}],
                         ids=["other-reviewer", "unconfigured-model", "full-panel"])
def test_native_kimi_protected_policy(tmp_path, side, policy):
    from test_tools import attest
    from test_usage_capture import fixture_driver

    p, _, _, out = native_kimi_candidate(tmp_path, side, **policy)
    native_kimi_run(p, out)
    commit(p.root, "retain single Kimi run under the selected policy", amend=True)
    attest(p, fixture_driver(p), error="BAD_REVIEW")


@pytest.mark.parametrize("side", ["dvtm"])
def test_plan_triage_numbered_markdown_sections(tmp_path, side):
    import runpy
    check = runpy.run_path(str(ROOT / f"plugins/{side}/skills/process-phase/scripts/review_tool.py"))["check_ledger"]
    one = plan_ledger(plan_row())
    both = plan_ledger(plan_row(), plan_row(fid="F2"))

    def errors(body, ledger):
        verdict = "APPROVE" if ledger == "No findings." else "CHANGES_REQUESTED"
        return check(tmp_path, ledger, True, plan_answers={"codex": body + "\nVERDICT: " + verdict})[1]

    for title in ("## Findings", "## **Findings**", "## Findings ##", "Findings\n--------"):
        for second in ("**2. Missing flag**", "2. **Missing flag**", "__2. Second__", "**2.** Second"):
            body = title + "\n### 1. Lost update\n### " + second
            assert errors(body, one) == ["codex: missing F2"]
            assert not errors(body, both)
    first = "## Findings\n### 1. Lost update\n"
    assert not errors(first + "\nChecks\n------\n### 2. Verification", one)
    assert not errors(first + "\n---\n### 2. Still a finding", both)
    assert not errors("## Findings\n### 1. ###", "No findings.")
    for qualifier in ("None", "0"):
        assert not errors(f"## Findings ({qualifier})\n### 1. Verified", "No findings.")
    assert errors("## Findings\n### 1. **One**\nF2. Two", both)


@pytest.mark.parametrize("side", ["dvtm"])
@pytest.mark.parametrize("body,count", [
    ("### **2. Missing flag**: omitted in CLI", 2),
    ("### **2**. Missing flag", 2),
    ("### __2. Missing flag__—CLI", 2),
    ("- File: dispatch.py\n---\n### 2. Missing validation", 2),
    ("> Quoted\n---\n### 2. Missing validation", 2),
    ("1. Repro:\n    ~~~\n   ### 2. Example\n    ~~~", 1),
    ("1. Repro:\n\t~~~\n   ## Checks\n\t~~~\n### 2. Real defect", 2),
    ("2. Reproduce step\n---", 1),
])
def test_pr190_fresh_numbered_boundaries(tmp_path, side, body, count):
    import runpy
    api = runpy.run_path(str(ROOT / f"plugins/{side}/skills/process-phase/scripts/review_tool.py"))
    prefix = "# Findings\n## 1. First\n" if body.startswith("2.") else "## Findings\n### 1. First\n"
    answer = prefix + body + "\nVERDICT: CHANGES_REQUESTED\n"
    for n in (1, 2):
        ledger = plan_ledger(*(plan_row(fid=f"F{i+1}") for i in range(n)))
        problems = api["check_ledger"](tmp_path, ledger, True, plan_answers={"codex": answer})[1]
        assert bool(problems) == (n != count), problems


@pytest.mark.parametrize("side", ["dvtm"])
@pytest.mark.parametrize("section,body,count", [
    ("Findings", "- Repro:\n  ## Checks\n### 2. Real", 2),
    ("Findings", "- Example:\n  ### 2. Nested", 1),
    ("Findings", "1. Example:\n   ### 2. Nested", 1),
    ("**Findings**:", "", 1),
    ("__Review defects__.", "", 1),
    ("**Findings**(Blocking)", "", 1),
])
def test_pr190_round11_headings(tmp_path, side, section, body, count):
    import runpy
    api = runpy.run_path(str(ROOT / f"plugins/{side}/skills/process-phase/scripts/review_tool.py"))
    answer = f"## {section}\n### 1. First\n{body}\nVERDICT: CHANGES_REQUESTED\n"
    for n in (1, 2):
        ledger = plan_ledger(*(plan_row(fid=f"F{i+1}") for i in range(n)))
        problems = api["check_ledger"](tmp_path, ledger, True, plan_answers={"codex": answer})[1]
        assert bool(problems) == (n != count), problems


@pytest.mark.parametrize("side", ["dvtm"])
@pytest.mark.parametrize("title", ["F2: Missing validation", "**F1a** — follow-up", "[F1] First", "F12. Issue"])
def test_pr190_round15_mixed(tmp_path, side, title):
    import runpy
    api = runpy.run_path(str(ROOT / f"plugins/{side}/skills/process-phase/scripts/review_tool.py"))
    answer = f"## Findings\n### 1. {title}\nVERDICT: CHANGES_REQUESTED\n"
    errors = api["check_ledger"](tmp_path, plan_ledger(plan_row()), True, plan_answers={"codex": answer})[1]
    assert any("ambiguous" in error or "one finding format" in error for error in errors)


@pytest.mark.parametrize("side", ["dvtm"])
@pytest.mark.parametrize("spaces", [0, 1, 2, 3])
def test_pr190_round15_indent(tmp_path, side, spaces):
    import runpy
    api = runpy.run_path(str(ROOT / f"plugins/{side}/skills/process-phase/scripts/review_tool.py"))
    answer = ("## Findings\n\n### 1. First\n\n" + " " * spaces +
              "\tx = 1\n---\n\n### 2. Second\nVERDICT: CHANGES_REQUESTED\n")
    for count in (1, 2):
        ledger = plan_ledger(*(plan_row(fid=f"F{i+1}") for i in range(count)))
        errors = api["check_ledger"](tmp_path, ledger, True, plan_answers={"codex": answer})[1]
        assert bool(errors) == (count == 1), errors


def light_bundle(tmp_path, monkeypatch, slug="one", plugin=None):
    """Exercise the plan gate offline. Only the external GND reader is doubled."""
    root = tmp_path.resolve() / "project"
    if not root.exists():
        root.mkdir()
        subprocess.run(["git", "init", "-qb", "main", str(root)], check=True)
    path = root / ".planning" / "milestones" / slug / "notes" / (slug + "-plan.md")
    path.parent.mkdir(parents=True)
    path.write_text(plan_selection("codex") + "A plan with an unusual Unicode input: Δ\n")
    return registerable_light_bundle(tmp_path, monkeypatch, root, path, slug, plugin)


def registerable_light_bundle(tmp_path, monkeypatch, root, path, slug, plugin):
    import runpy
    head = commit(root, "draft")
    script = ROOT / (f"plugins/{plugin}/skills" if plugin else "skills/milestone")
    m = runpy.run_path(str(script / "process-phase/scripts/review_tool.py"))
    bundle = tmp_path.resolve() / ("private-" + slug)
    run = bundle / "panel-run"
    run.mkdir(parents=True)
    name = path.relative_to(root).as_posix()
    digest = m["sha256"](path)
    artifact = hashlib.sha256(f"{name}\0{digest}\0{path.stat().st_size}\n".encode()).hexdigest()
    request = dict(kind="plan", plan=dict(path=name, sha256=digest), rubric=dict(criteria=["Read it"]))
    (run / "request.json").write_text(json.dumps(request))
    seats = ["claude", "codex", "qwen", "glm", "kimi"]
    envelopes = [dict(reviewer_id=s, status="success", response=dict(
        reviewer_id=s, disposition="revise" if s == "kimi" else "approve",
        concerns=[dict(concern_id="scope-δ", relevance="hardening", severity="high")] if s == "kimi" else []))
        for s in seats] + [dict(reviewer_id="gemini", status="nonzero", response=None)]
    marker = dict(request=request, request_sha256=m["sha256"](run / "request.json"),
                  reviewed_artifacts_before_sha256=artifact, reviewed_artifacts_after_sha256=artifact,
                  envelopes=envelopes, successful_reviewer_ids=seats, quorum_met=True)
    (run / "run.json").write_text(json.dumps(marker))
    (bundle / "synthesis.json").write_text(json.dumps(dict(run_sha256=m["sha256"](run / "run.json"))))
    (bundle / "PANEL-REVIEW.md").write_text("private report")
    grant = dict(profile="gnd-light", head=head, path=name, sha256=digest, minimum=4,
                 run=m["sha256"](run / "run.json"), synthesis=m["sha256"](bundle / "synthesis.json"),
                 report=m["sha256"](bundle / "PANEL-REVIEW.md"))
    assert m["plan_approval"](root, path, "HEAD", True, required=True) == "plan review: missing plan-r1"
    monkeypatch.setitem(m["PlanHistory"].validate.__globals__, "_validate_gnd_bundle", lambda folder: None)
    return m, root, path, bundle, grant


@pytest.mark.parametrize("plugin", [None, "dvtm", "dvtp"])
def test_gnd_light_replay(tmp_path, monkeypatch, plugin):
    from concurrent.futures import ThreadPoolExecutor
    m, root, path, bundle, grant = light_bundle(tmp_path, monkeypatch, plugin=plugin)
    register = m["register_light_plan"]
    args = root, path, bundle, grant
    preview = register(*args)
    assert "missing plan-r1" in m["plan_approval"](root, path, "HEAD", True)
    with ThreadPoolExecutor(3) as pool:
        assert list(pool.map(lambda _: register(*args, write=True), range(3))) == [preview] * 3
    assert preview["votes"]["kimi"] == "revise" and preview["failed"] == ["gemini"]
    assert preview["ids"]["kimi"] == ["scope-δ"]
    assert "findings pending" in m["plan_approval"](root, path, "HEAD", True)
    out = path.parent / "reviews/plan-r1"
    out.mkdir(parents=True)
    ledger = out / "FINDINGS.md"
    ledger.write_text(preview["marker"] + "\n" + plan_ledger(plan_row("kimi")))
    commit(root, "classify and defer one reproduced hardening finding")
    report = {}
    assert m["plan_approval"](root, path, "HEAD", True, report=report) is None
    assert report["reports"] == 1 and len(report["seats"]) == 1
    assert register(*args, write=True) == preview
    (bundle / "synthesis.json").write_text("{}")
    assert "synthesis" in m["plan_approval"](root, path, "HEAD", True)


def test_gnd_light_refusals(tmp_path, monkeypatch):
    m, root, path, bundle, grant = light_bundle(tmp_path, monkeypatch)
    register = m["register_light_plan"]
    for change, reason in [({"path": "another"}, "subject"), ({"minimum": 5}, "quorum"),
                           ({"run": "a" * 64}, "run"), ({"profile": "full"}, "policy")]:
        with pytest.raises(m["Stop"], match=reason):
            register(root, path, bundle, dict(grant, **change), write=True)
    register(root, path, bundle, grant, write=True)
    other = bundle.parent / "other"
    import shutil
    shutil.copytree(bundle, other)
    (other / "PANEL-REVIEW.md").write_text("another verified report")
    with pytest.raises(m["Stop"], match="conflict"):
        register(root, path, other, dict(grant, report=m["sha256"](other / "PANEL-REVIEW.md")), write=True)
    path.write_text(path.read_text() + "change\n")
    commit(root, "different subject")
    assert "changed" in m["plan_approval"](root, path, "HEAD", True)



@pytest.mark.parametrize("case", ["duplicate", "failed", "tamper", "blocking", "policy"])
def test_gnd_light_fail_closed(tmp_path, monkeypatch, case):
    m, root, path, bundle, grant = light_bundle(tmp_path, monkeypatch)
    register = m["register_light_plan"]
    run = bundle / "panel-run/run.json"
    data = json.loads(run.read_bytes())
    if case == "policy":
        settings = root / ".devtools/review_tool.settings.json"
        settings.parent.mkdir()
        settings.write_text(json.dumps({"panel_policy": "required"}))
        grant["head"] = commit(root, "Full only")
        with pytest.raises(m["Stop"], match="policy|coordinator"):
            register(root, path, bundle, grant)
        return
    if case == "tamper":
        register(root, path, bundle, grant, write=True)
        (run.parent / "request.json").write_text("altered brief")
        assert "changed GND" in m["plan_approval"](root, path, "HEAD", True)
        return
    if case == "duplicate":
        data["envelopes"].append(data["envelopes"][0])
    elif case == "failed":
        data["envelopes"][0].update(status="nonzero", response=None)
        data["successful_reviewer_ids"].remove("claude")
    else:
        data["envelopes"][4]["response"]["concerns"][0]["relevance"] = "blocking"
    run.write_text(json.dumps(data))
    grant["run"] = m["sha256"](run)
    if case != "blocking":
        with pytest.raises(m["Stop"], match="duplicate|quorum"):
            register(root, path, bundle, grant)
        return
    receipt = register(root, path, bundle, grant, write=True)
    out = path.parent / "reviews/plan-r1"
    out.mkdir(parents=True)
    (out / "FINDINGS.md").write_text(receipt["marker"] + "\n" + plan_ledger(plan_row("kimi")))
    commit(root, "attempt to defer a blocker")
    assert "blocking" in m["plan_approval"](root, path, "HEAD", True)


def test_gnd_light_five_subjects(tmp_path, monkeypatch):
    """Five plans in one checkout. Replay in a linked worktree without a new review."""
    from concurrent.futures import ThreadPoolExecutor
    subjects = [light_bundle(tmp_path, monkeypatch, slug=f"plan-{i}") for i in range(5)]
    reader, root, first, _, _ = subjects[0]
    def register(subject):
        _, _, path, bundle, grant = subject
        return reader["register_light_plan"](root, path, bundle, grant, write=True)
    with ThreadPoolExecutor(3) as pool:
        receipts = list(pool.map(register, subjects))
        assert list(pool.map(register, reversed(subjects))) == receipts[::-1]
    assert len({r["marker"] for r in receipts}) == 5
    assert len(list((root / ".git/dvt-light-plans").glob("*.json"))) == 5
    assert all(len(r["independent"]) == 4 for r in receipts)
    assert not subprocess.check_output(["git", "status", "--porcelain"], cwd=root)
    other = tmp_path.resolve() / "linked"
    subprocess.run(["git", "worktree", "add", "-q", "--detach", str(other)], cwd=root, check=True)
    moved = other / first.relative_to(root)
    moved.write_text(moved.read_text() + "different input\n")
    commit(other, "one plan changed")
    for _, _, path, _, _ in subjects:
        result = reader["plan_approval"](other, other / path.relative_to(root), "HEAD", True, required=True)
        assert ("changed" if path == first else "findings pending") in result
    out = first.parent / "reviews/plan-r1"
    out.mkdir(parents=True)  # The native launcher has already created the brief directory.
    brief = dict(subject="plan", files=[dict(path=first.relative_to(root).as_posix())])
    assert "findings pending" in " ".join(reader["plan_dispatch"](root, out, brief, "claude"))


def test_gnd_light_requires_supported_reader(tmp_path, monkeypatch):
    with monkeypatch.context() as stub:
        m, root, path, bundle, grant = light_bundle(tmp_path, stub)
    # Hashes alone cannot admit a bundle lacking the GND run's actual seat files.
    with pytest.raises(m["Stop"], match="GND could not verify|trusted GND review reader"):
        m["register_light_plan"](root, path, bundle, grant, write=True)
    assert not (root / ".git/dvt-light-plans").exists()
