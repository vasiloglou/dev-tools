"""Phase 1 of prompt-skill-routing: the turn-route ledger for Claude Code.

The cases follow the approved spec (.planning/milestones/prompt-skill-routing/
notes/phase-1-spec.md, section 8). Each turn is fed through the commands that
setup installed in the project's Claude Code settings, never through internals.
"""
import hashlib
import json
import os
import secrets
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path

import pytest

from test_workflow_routing_guard import milestone as pending_milestone
from test_workflow_routing_setup import check_exit, install, project, setup  # noqa: F401

SETTINGS = ".claude/settings.json"
COMPANION = ".devtools/workflow-routing"
SUBMIT = "UserPromptSubmit"


def installed_commands(repo, event):
    """Return the routing companion's commands registered for one Claude Code event."""
    hooks = json.loads((repo / SETTINGS).read_bytes())["hooks"].get(event, [])
    return [handler["command"] for group in hooks for handler in group["hooks"]
            if f"{COMPANION}/prompt.py" in handler.get("command", "")]


def fire(repo, event, payload):
    """Deliver one event to every routing handler setup installed for it."""
    commands = installed_commands(repo, event)
    assert commands, f"setup installed no routing handler for {event}"
    outputs = []
    for command in commands:
        result = subprocess.run(command, shell=True, cwd=repo, capture_output=True, text=True,
                                input=json.dumps({"cwd": str(repo), "hook_event_name": event, **payload}),
                                timeout=5)
        check_exit(result, 0)
        outputs.append(result.stdout)
    return outputs


def route(repo, *args, session=None):
    """Run prompt.py as the model's Bash call does: Claude Code sets the session for its tools."""
    env = {k: v for k, v in os.environ.items() if k != "CLAUDE_CODE_SESSION_ID"}
    if session is not None:
        env["CLAUDE_CODE_SESSION_ID"] = session
    return subprocess.run([sys.executable, "-I", "-B", str(repo / COMPANION / "prompt.py"), *args],
                          cwd=repo, capture_output=True, text=True, timeout=5, env=env)


class Session:
    def __init__(self, repo):
        self.repo = repo
        self.id = str(uuid.uuid4())

    def submit(self, prompt):
        outputs = [o for o in fire(self.repo, SUBMIT, {"session_id": self.id, "prompt": prompt}) if o]
        assert len(outputs) == 1
        context = json.loads(json.loads(outputs[0])["hookSpecificOutput"]["additionalContext"])
        token = context["turn"]
        assert len(token) == 16 and int(token, 16) >= 0
        assert token in context["route"]
        return token

    def tool(self, name, tool_input):
        fire(self.repo, "PostToolUse", {"session_id": self.id, "tool_name": name,
                                        "tool_input": tool_input, "tool_response": {}})

    def stop(self):
        fire(self.repo, "Stop", {"session_id": self.id, "stop_hook_active": False})


def report(repo):
    result = route(repo, "report", "--format", "json")
    check_exit(result, 0)
    return json.loads(result.stdout)


def opted_in(project, install):  # noqa: F811
    args, _ = install("milestone", "disabled", "plugin")
    check_exit(setup(project, "apply", *args), 0)
    return Session(project)


def test_turn_route_ledger(project, install):  # noqa: F811
    session = opted_in(project, install)

    token = session.submit("File an issue for the broken link on the adopt page.")
    declared = route(project, "declare", "--token", token, "--route", "handle-issue", session=session.id)
    check_exit(declared, 0)
    # The Bash call that ran the declaration reports after it, so it is not late.
    session.tool("Bash", {"command": "python3 .devtools/workflow-routing/prompt.py declare"})
    session.tool("Skill", {"skill": "handle-issue"})
    session.stop()

    # Known-bad control: a declaration with no observed skill use is never routed.
    token = session.submit("File another issue.")
    check_exit(route(project, "declare", "--token", token, "--route", "handle-issue", session=session.id), 0)
    session.tool("Bash", {"command": "python3 .devtools/workflow-routing/prompt.py declare"})
    session.stop()

    turns = report(project)["turns"]
    assert [(t["harness"], t["declared"], t["used"], t["verdict"]) for t in turns] == [
        ("claude", "handle-issue", ["handle-issue"], "routed"),
        ("claude", "handle-issue", [], "mismatch"),
    ]


ISSUE, REVIEW = "handle-issue", "review-pr"
TARGET = "src/value.txt"


def journal(repo):
    common = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
                            cwd=repo, capture_output=True, text=True, check=True).stdout.strip()
    return Path(common) / "dev-tools" / "routing"


def journal_bytes(repo):
    path = journal(repo) / "turns.jsonl"
    return path.read_bytes() if path.exists() else None


def declare(session, token, value):
    """Declare as the model does: the Bash call that ran it reports afterwards."""
    check_exit(route(session.repo, "declare", "--token", token, "--route", value, session=session.id), 0)
    session.tool("Bash", {"command": f"python3 .devtools/workflow-routing/prompt.py declare --route {value}"})


def deny(session):
    """Deliver one write the installed guard denies while the milestone spec is unapproved."""
    outputs = fire(session.repo, "PreToolUse", {
        "session_id": session.id, "tool_name": "Write",
        "tool_input": {"file_path": str(session.repo / TARGET), "content": "fixture"}})
    assert any('"deny"' in output for output in outputs), outputs


def verdicts(repo):
    return [turn["verdict"] for turn in report(repo)["turns"]]


def guarded(project, install):  # noqa: F811
    args, _ = install("milestone", "disabled", "plugin")
    check_exit(setup(project, "apply", *args, "--write-guard"), 0)
    pending_milestone(project, False)
    return Session(project)


def no_delivery(s):
    s.tool("Bash", {"command": "ls"})
    s.stop()


def unsettled(s):
    s.submit("first")
    s.submit("second")


def gate_skipped(s):
    s.submit("write the value")
    deny(s)
    s.stop()


def late_route(s):
    token = s.submit("fix it")
    s.tool("Bash", {"command": "ls"})
    declare(s, token, ISSUE)
    s.tool("Skill", {"skill": ISSUE})
    s.stop()


def unrouted(s):
    s.submit("look around")
    s.tool("Read", {"file_path": "README.md"})
    s.stop()


def mismatch(s):
    declare(s, s.submit("fix it"), ISSUE)
    s.tool("Skill", {"skill": REVIEW})
    s.stop()


def continued(s):
    declare(s, s.submit("fix it"), ISSUE)
    s.tool("Skill", {"skill": ISSUE})
    s.stop()
    declare(s, s.submit("and the next one"), f"continue:{ISSUE}")
    s.stop()


def read_only(s):
    declare(s, s.submit("what does this do?"), "read-only")
    s.tool("Read", {"file_path": "README.md"})
    s.stop()


def read_only_edit(s):
    declare(s, s.submit("what does this do?"), "read-only")
    s.tool("Edit", {"file_path": "README.md"})
    s.stop()


def clarify(s):
    declare(s, s.submit("do the thing"), "clarify")
    s.tool("Grep", {"pattern": "thing"})
    s.stop()


def lane(s):
    declare(s, s.submit("fix the typo"), "none")
    s.tool("Bash", {"command": "ls"})
    s.stop()


def denial_then_late(s):
    token = s.submit("write the value")
    s.tool("Bash", {"command": "ls"})
    deny(s)
    declare(s, token, ISSUE)
    s.tool("Skill", {"skill": ISSUE})
    s.stop()


def late_with_skill(s):
    token = s.submit("fix it")
    s.tool("Edit", {"file_path": "README.md"})
    declare(s, token, ISSUE)
    s.tool("Skill", {"skill": ISSUE})
    s.stop()


def skill_without_receipt(s):
    s.tool("Skill", {"skill": ISSUE})
    s.stop()


# The spec's section 8 T2 rows, written before the code: each turn's exact verdicts.
VERDICT_ROWS = {
    "no-delivery": (no_delivery, ["no-delivery"]),
    "unsettled": (unsettled, ["unsettled", "open"]),
    "gate-skipped": (gate_skipped, ["gate-skipped"]),
    "late-route": (late_route, ["late-route"]),
    "unrouted": (unrouted, ["unrouted"]),
    "mismatch": (mismatch, ["mismatch"]),
    "continue": (continued, ["routed", "routed"]),
    "read-only": (read_only, ["read-only"]),
    "read-only-edit": (read_only_edit, ["mismatch"]),
    "clarify": (clarify, ["clarify"]),
    "none": (lane, ["lane"]),
    "denial-over-late": (denial_then_late, ["gate-skipped"]),
    "late-over-match": (late_with_skill, ["late-route"]),
    "skill-without-receipt": (skill_without_receipt, ["no-delivery"]),
}


@pytest.mark.parametrize("row", VERDICT_ROWS)
def test_verdict_table(project, install, row):  # noqa: F811
    play, expected = VERDICT_ROWS[row]
    session = guarded(project, install) if "denial" in row or row == "gate-skipped" else opted_in(project, install)
    play(session)
    assert verdicts(project) == expected


def refuse_unknown(s):
    s.submit("fix it")
    return secrets.token_hex(8), ISSUE


def refuse_settled(s):
    token = s.submit("fix it")
    s.stop()
    return token, ISSUE


def refuse_superseded(s):
    token = s.submit("fix it")
    s.submit("never mind")
    return token, ISSUE


def refuse_uninstalled(s):
    return s.submit("publish"), "publish-site"


def refuse_bad_continue(s):
    return s.submit("go on"), "continue:nope"


def refuse_second(s):
    token = s.submit("fix it")
    check_exit(route(s.repo, "declare", "--token", token, "--route", ISSUE, session=s.id), 0)
    return token, REVIEW


REFUSALS = {"unknown": refuse_unknown, "settled": refuse_settled, "superseded": refuse_superseded,
            "uninstalled": refuse_uninstalled, "bad-continue": refuse_bad_continue, "second": refuse_second}


@pytest.mark.parametrize("case", REFUSALS)
def test_declare_refusals(project, install, case):  # noqa: F811
    session = opted_in(project, install)
    token, value = REFUSALS[case](session)
    before = journal_bytes(project)
    assert before is not None
    result = route(project, "declare", "--token", token, "--route", value, session=session.id)
    check_exit(result, 2)
    assert result.stderr.strip()
    assert journal_bytes(project) == before


def test_journal_holds_no_prompt(project, install):  # noqa: F811
    session = opted_in(project, install)
    canaries = [secrets.token_hex(6) for _ in range(5)]
    token = session.submit(f"Please handle {canaries[0]} and {canaries[1]} today.")
    declare(session, token, ISSUE)
    session.tool("Skill", {"skill": ISSUE, "args": canaries[2]})
    session.tool("Skill", {"skill": f"skill-{canaries[3]}"})
    session.tool("Bash", {"command": f"echo {canaries[4]}"})
    session.stop()
    files = [path for path in journal(project).rglob("*") if path.is_file()]
    assert files
    for path in files:
        data = path.read_bytes()
        assert not any(canary.encode() in data for canary in canaries), path.name
    rows = [json.loads(line) for line in (journal(project) / "turns.jsonl").read_text().splitlines()]
    assert [row.get("skill") for row in rows if row.get("tool") == "Skill"] == [ISSUE, "other"]


def test_observer_latency(project, install):  # noqa: F811
    session = opted_in(project, install)
    session.submit("fix it")
    command, = installed_commands(project, "PostToolUse")
    payload = json.dumps({"cwd": str(project), "hook_event_name": "PostToolUse", "session_id": session.id,
                          "tool_name": "Read", "tool_input": {"file_path": "README.md"}, "tool_response": {}})
    elapsed = []
    for _ in range(50):
        start = time.perf_counter()
        result = subprocess.run(command, shell=True, cwd=project, input=payload,
                                capture_output=True, text=True, timeout=5)
        elapsed.append(time.perf_counter() - start)
        check_exit(result, 0)
        assert result.stdout == ""
    p95 = sorted(elapsed)[int(0.95 * len(elapsed)) - 1]
    assert p95 < 0.150, f"p95 {p95 * 1000:.0f} ms"
    assert len(report(project)["turns"][0]["tools"]) == 50


def test_no_journal_and_doctor(project, install):  # noqa: F811
    args, locators = install("milestone", "disabled", "plugin")
    check_exit(setup(project, "apply", *args), 0)
    settings = project / SETTINGS
    data = json.loads(settings.read_bytes())
    for event in ("PostToolUse", "Stop"):
        data["hooks"][event] = [group for group in data["hooks"].get(event, [])
                                if not any(f"{COMPANION}/prompt.py" in h.get("command", "") for h in group["hooks"])]
        if not data["hooks"][event]:
            del data["hooks"][event]
    settings.write_text(json.dumps(data, indent=2) + "\n")
    assert not installed_commands(project, "PostToolUse") and not installed_commands(project, "Stop")
    result = route(project, "report")
    check_exit(result, 0)
    assert result.stdout.strip() == "no journal for this worktree"
    doctor = setup(project, "doctor", *locators)
    assert doctor.returncode != 0
    assert "PostToolUse observer" in doctor.stdout + doctor.stderr


def test_not_opted_in(project, install, tmp_path):  # noqa: F811
    args, _ = install("milestone", "disabled", "plugin")
    check_exit(setup(project, "apply", *args), 0)
    commands = {event: installed_commands(project, event) for event in (SUBMIT, "PostToolUse", "Stop")}
    other = tmp_path / "other"
    other.mkdir()
    subprocess.run(["git", "init", "-q", str(other)], check=True)
    shutil.copytree(project / COMPANION, other / COMPANION)
    for event, listed in commands.items():
        for command in listed:
            payload = {"cwd": str(other), "hook_event_name": event, "session_id": "s", "prompt": "fix it",
                       "tool_name": "Skill", "tool_input": {"skill": ISSUE}, "tool_response": {}}
            result = subprocess.run(command, shell=True, cwd=other, input=json.dumps(payload),
                                    capture_output=True, text=True, timeout=5)
            check_exit(result, 0)
            assert result.stdout == ""
    assert not journal(other).exists()
    check_exit(route(other, "report"), 0)
    assert not journal(other).exists()


# --- Regression cases for review round phase-1-r1 ----------------------------------


def test_r1_f2_codex_missing_observer_leaves_turns_unsettled(project, install):  # noqa: F811
    """F2, as revised by phase 2: Codex now registers the observer; with it removed, turns stay open or unsettled."""
    args, _ = install("milestone", "plugin", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    hooks_file = project / ".codex/hooks.json"
    data = json.loads(hooks_file.read_bytes())
    for event in ("PostToolUse", "Stop"):
        data["hooks"][event] = [group for group in data["hooks"].get(event, [])
                                if not any("--observe" in h.get("command", "") for h in group["hooks"])]
        if not data["hooks"][event]:
            del data["hooks"][event]
    hooks_file.write_text(json.dumps(data, indent=2) + "\n")
    command, = [c for c in data["hooks"][SUBMIT][0]["hooks"]]
    for prompt in ("first", "second"):
        result = subprocess.run(command["command"], shell=True, cwd=project, capture_output=True, text=True, timeout=5,
                                input=json.dumps({"cwd": str(project), "hook_event_name": SUBMIT,
                                                  "session_id": "codex-session", "prompt": prompt}))
        check_exit(result, 0)
        assert "turn" in json.loads(json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"])
    assert verdicts(project) == ["unsettled", "open"]


def test_r1_f3_second_stop_stays_in_its_turn(project, install):  # noqa: F811
    """F3: a blocked Stop hook lets Claude continue; the turn keeps its rows until the next receipt."""
    s = opted_in(project, install)
    declare(s, s.submit("fix it"), ISSUE)
    s.tool("Skill", {"skill": ISSUE})
    s.stop()
    s.tool("Edit", {"file_path": "README.md"})
    s.stop()
    declare(s, s.submit("and the next one"), f"continue:{ISSUE}")
    s.stop()
    assert verdicts(project) == ["routed", "routed"]


def test_r1_f5_declare_accepts_plugin_qualified_name(project, install):  # noqa: F811
    """F5: the plugin-qualified name the observer accepts is accepted by declare."""
    s = opted_in(project, install)
    declare(s, s.submit("fix it"), f"dvtm:{ISSUE}")
    s.tool("Skill", {"skill": f"dvtm:{ISSUE}"})
    s.stop()
    assert [(t["declared"], t["verdict"]) for t in report(project)["turns"]] == [(ISSUE, "routed")]


def test_r1_f7_other_session_token_refused(project, install):  # noqa: F811
    """F7: a token belongs to its session; another session's open token is refused."""
    first, second = opted_in(project, install), Session(project)
    token = first.submit("fix it")
    second.submit("something else")
    before = journal_bytes(project)
    result = subprocess.run([sys.executable, "-I", "-B", str(project / COMPANION / "prompt.py"), "declare",
                             "--token", token, "--route", ISSUE], cwd=project, capture_output=True, text=True,
                            timeout=5, env={"PATH": "/usr/bin:/bin", "CLAUDE_CODE_SESSION_ID": second.id})
    check_exit(result, 2)
    assert journal_bytes(project) == before


def test_r1_f7_missing_session_refused(project, install):  # noqa: F811
    """F7: a declaration with no session cannot be bound to its turn."""
    s = opted_in(project, install)
    token = s.submit("fix it")
    before = journal_bytes(project)
    check_exit(route(project, "declare", "--token", token, "--route", ISSUE), 2)
    assert journal_bytes(project) == before


def test_r1_f8_unbound_skills_file_is_no_vocabulary(project, install):  # noqa: F811
    """F8: a skills.json that no longer matches its receipt digest supplies no names."""
    s = opted_in(project, install)
    skills = project / COMPANION / "skills.json"
    data = json.loads(skills.read_text())
    skills.write_text(json.dumps(dict(data, skills=[*data["skills"], "own-skill"])))
    token = s.submit("deploy")
    check_exit(route(project, "declare", "--token", token, "--route", "own-skill", session=s.id), 2)
    check_exit(route(project, "declare", "--token", token, "--route", ISSUE, session=s.id), 2)
    s.tool("Skill", {"skill": ISSUE})
    s.stop()
    rows = [json.loads(line) for line in (journal(project) / "turns.jsonl").read_text().splitlines()]
    assert [row.get("skill") for row in rows if row.get("tool") == "Skill"] == ["other"]


def test_r1_f10_compaction_keeps_the_last_thousand(project, install):  # noqa: F811
    """F10: past 1,000 receipts a worktree keeps its last 1,000 and their rows; other worktrees stay."""
    s = opted_in(project, install)
    s.submit("first")
    s.stop()
    path = journal(project) / "turns.jsonl"
    first = [json.loads(line) for line in path.read_text().splitlines()]
    receipt = first[0]
    rows = [{"v": 1, "kind": "receipt", "turn": "f" * 16, "session": "0" * 16, "harness": "claude",
             "worktree": "a" * 16, "ordinal": 1, "workflow": "milestone", "phase": "unknown", "gate": "unknown",
             "previous": None, "at": 1}]
    for i in range(1000):
        rows.append(dict(receipt, turn=f"{i:016x}", ordinal=i + 2))
        rows.append(dict(first[1], at=i))
    path.write_text("".join(json.dumps(row) + "\n" for row in first + rows))
    s.submit("last")
    kept = [json.loads(line) for line in path.read_text().splitlines()]
    mine = [r["turn"] for r in kept if r["kind"] == "receipt" and r["worktree"] == receipt["worktree"]]
    assert len(mine) == 1000 and receipt["turn"] not in mine and "0" * 16 not in mine
    assert "f" * 16 in [r.get("turn") for r in kept]
    stops = [r for r in kept if r["kind"] == "stop"]
    assert len(stops) == 999


def test_r1_f10_report_last_and_text(project, install):  # noqa: F811
    """F10: --last limits the report and the text form prints one line per turn."""
    s = opted_in(project, install)
    declare(s, s.submit("fix it"), ISSUE)
    s.tool("Skill", {"skill": ISSUE})
    s.stop()
    s.submit("look")
    s.tool("Read", {"file_path": "README.md"})
    s.stop()
    last = route(project, "report", "--last", "1", "--format", "json")
    check_exit(last, 0)
    assert [t["verdict"] for t in json.loads(last.stdout)["turns"]] == ["unrouted"]
    text = route(project, "report")
    check_exit(text, 0)
    assert text.stdout.splitlines() == [
        f"claude declared={ISSUE} used={ISSUE} tools=Bash,Skill verdict=routed",
        "claude declared=- used=- tools=Read verdict=unrouted",
    ]
    check_exit(route(project, "report", "--last", "0"), 2)


def test_r2_f1_missing_observer_leaves_turns_unsettled(project, install):  # noqa: F811
    """R2 F1: with the observer removed, prompts still get receipts; report shows them unsettled and doctor names it."""
    args, locators = install("milestone", "disabled", "plugin")
    check_exit(setup(project, "apply", *args), 0)
    settings = project / SETTINGS
    data = json.loads(settings.read_bytes())
    for event in ("PostToolUse", "Stop"):
        data["hooks"][event] = [group for group in data["hooks"].get(event, [])
                                if not any(f"{COMPANION}/prompt.py" in h.get("command", "") for h in group["hooks"])]
        if not data["hooks"][event]:
            del data["hooks"][event]
    settings.write_text(json.dumps(data, indent=2) + "\n")
    s = Session(project)
    s.submit("first")
    s.submit("second")
    assert verdicts(project) == ["unsettled", "open"]
    doctor = setup(project, "doctor", *locators)
    assert doctor.returncode != 0 and "PostToolUse observer" in doctor.stdout + doctor.stderr


HOOK_WITH_SLOW_BINDING = """
import importlib.util, sys
spec = importlib.util.spec_from_file_location("companion", sys.argv[1])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
bound = module.opt_in
def slow(*args, **kwargs):
    if kwargs.get("observe"):
        raise TimeoutError
    return bound(*args, **kwargs)
module.opt_in = slow
sys.exit(module.main(sys.argv[2:]))
"""


@pytest.mark.parametrize("event", ["guard", "prompt"])
def test_r2_f2_slow_journal_binding_keeps_the_hook_answer(project, install, event):  # noqa: F811
    """R2 F2: the alarm firing in the observer binding check never changes the guard's or the prompt hook's answer."""
    s = guarded(project, install)
    companion = project / COMPANION / "prompt.py"
    digest = hashlib.sha256(companion.read_bytes()).hexdigest()
    if event == "guard":
        argv, payload = ["claude", "--guard", digest], {
            "hook_event_name": "PreToolUse", "session_id": s.id, "tool_name": "Write",
            "tool_input": {"file_path": str(project / TARGET), "content": "fixture"}}
    else:
        argv, payload = ["claude"], {"hook_event_name": SUBMIT, "session_id": s.id, "prompt": "fix it"}
    result = subprocess.run([sys.executable, "-I", "-B", "-c", HOOK_WITH_SLOW_BINDING, str(companion), *argv],
                            cwd=project, capture_output=True, text=True, timeout=10,
                            input=json.dumps({"cwd": str(project), **payload}))
    check_exit(result, 0)
    if event == "guard":
        assert json.loads(result.stdout)["hookSpecificOutput"]["permissionDecision"] == "deny"
    else:
        context = json.loads(json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"])
        assert context["workflow"] == "milestone" and "turn" not in context


# --- Phase 2: routing policy and the Codex adapter ---------------------------------

CODEX_HOOKS = ".codex/hooks.json"


def codex_commands(repo, event):
    """Return the routing companion's commands registered for one Codex event."""
    hooks = json.loads((repo / CODEX_HOOKS).read_bytes())["hooks"].get(event, [])
    return [handler["command"] for group in hooks for handler in group["hooks"]
            if f"{COMPANION}/prompt.py" in handler.get("command", "")]


def codex_fire(repo, event, payload):
    """Deliver one Codex 0.178 event to every routing handler setup installed for it."""
    commands = codex_commands(repo, event)
    assert commands, f"setup installed no Codex routing handler for {event}"
    base = {"cwd": str(repo), "hook_event_name": event, "model": "gpt-5.4",
            "permission_mode": "default", "transcript_path": str(repo / "transcript.jsonl"),
            "turn_id": "turn-1"}
    outputs = []
    for command in commands:
        result = subprocess.run(command, shell=True, cwd=repo, capture_output=True, text=True,
                                input=json.dumps({**base, **payload}), timeout=5)
        check_exit(result, 0)
        outputs.append(result.stdout)
    return outputs


def codex_route(repo, *args, thread=None):
    """Run prompt.py as a Codex shell call: CODEX_THREAD_ID carries the session."""
    env = {k: v for k, v in os.environ.items() if k not in ("CLAUDE_CODE_SESSION_ID", "CODEX_THREAD_ID")}
    if thread is not None:
        env["CODEX_THREAD_ID"] = thread
    return subprocess.run([sys.executable, "-I", "-B", str(repo / COMPANION / "prompt.py"), *args],
                          cwd=repo, capture_output=True, text=True, timeout=5, env=env)


class CodexSession:
    def __init__(self, repo):
        self.repo = repo
        self.id = str(uuid.uuid4())
        self.last_raw = ""
        self.last_context = None

    def submit(self, prompt):
        outputs = [o for o in codex_fire(self.repo, SUBMIT, {"session_id": self.id, "prompt": prompt}) if o]
        assert len(outputs) == 1
        self.last_raw = outputs[0]
        assert len(self.last_raw.encode()) <= 2048
        context = json.loads(json.loads(self.last_raw)["hookSpecificOutput"]["additionalContext"])
        self.last_context = context
        token = context["turn"]
        assert len(token) == 16 and int(token, 16) >= 0
        assert token in context["route"]
        return token

    def tool(self, name, tool_input):
        codex_fire(self.repo, "PostToolUse", {
            "session_id": self.id, "tool_name": name, "tool_input": tool_input,
            "tool_response": "", "tool_use_id": f"call_{secrets.token_hex(4)}",
        })

    def bash(self, command):
        self.tool("Bash", {"command": command})

    def stop(self):
        codex_fire(self.repo, "Stop", {
            "session_id": self.id, "stop_hook_active": False, "last_assistant_message": "done",
        })


def codex_opted_in(project, install, workflow="milestone"):  # noqa: F811
    args, _ = install(workflow, "plugin", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    return CodexSession(project)


def codex_declare(session, token, value):
    check_exit(codex_route(session.repo, "declare", "--token", token, "--route", value, thread=session.id), 0)
    session.bash(f"python3 .devtools/workflow-routing/prompt.py declare --token {token} --route {value}")


def test_codex_skill_read_routed_and_private(project, install):  # noqa: F811
    """T1: Codex SKILL.md read yields routed; failed shlex split stays Bash; no command text enters the journal."""
    s = codex_opted_in(project, install)
    canaries = [secrets.token_hex(6) for _ in range(3)]
    token = s.submit(f"File an issue for {canaries[0]}.")
    codex_declare(s, token, ISSUE)
    s.bash(f"cat /abs/path/{canaries[1]}/.agents/skills/{ISSUE}/SKILL.md")
    s.bash(f"echo 'unterminated {canaries[2]}")
    s.bash("cat /abs/path/.agents/skills/not-installed/SKILL.md")
    s.stop()

    turns = report(project)["turns"]
    assert [(t["harness"], t["declared"], t["used"], t["tools"], t["verdict"]) for t in turns] == [
        ("codex", ISSUE, [ISSUE], ["Bash", "Skill", "Bash", "Bash"], "routed"),
    ]
    files = [path for path in journal(project).rglob("*") if path.is_file()]
    assert files
    for path in files:
        data = path.read_bytes()
        for forbidden in (*canaries, "SKILL.md", "cat ", "not-installed"):
            assert forbidden.encode() not in data, (path.name, forbidden)


def test_codex_declare_only_control_mismatch(project, install):  # noqa: F811
    """T2: a Codex declaration with no observed SKILL.md read is mismatch, never routed."""
    s = codex_opted_in(project, install)
    codex_declare(s, s.submit("File an issue."), ISSUE)
    s.stop()
    turns = report(project)["turns"]
    assert [(t["harness"], t["declared"], t["used"], t["verdict"]) for t in turns] == [
        ("codex", ISSUE, [], "mismatch"),
    ]


def test_codex_late_route(project, install):  # noqa: F811
    """Codex late-route fires only for a non-Bash non-read tool before declaration."""
    s = codex_opted_in(project, install)
    token1 = s.submit("File an issue.")
    s.bash("ls")
    codex_declare(s, token1, ISSUE)
    s.bash(f"cat /abs/path/.agents/skills/{ISSUE}/SKILL.md")
    s.stop()

    token2 = s.submit("File another issue.")
    s.tool("apply_patch", {"command": "*** Begin Patch\n*** Add File: src/a.txt\n+x\n*** End Patch\n"})
    codex_declare(s, token2, ISSUE)
    s.bash(f"cat /abs/path/.agents/skills/{ISSUE}/SKILL.md")
    s.stop()

    assert verdicts(project) == ["routed", "late-route"]


def test_codex_read_only_unobservable_and_mismatch(project, install):  # noqa: F811
    """T3: Codex read-only with Bash ls is unobservable; with apply_patch is mismatch."""
    s = codex_opted_in(project, install)
    codex_declare(s, s.submit("What does this module do?"), "read-only")
    s.bash("ls")
    s.stop()

    codex_declare(s, s.submit("What does this module do?"), "read-only")
    s.tool("apply_patch", {"command": "*** Begin Patch\n*** Add File: src/x.txt\n+hi\n*** End Patch\n"})
    s.stop()

    # apply_patch touching a SKILL.md path is never misread as a skill read.
    codex_declare(s, s.submit("What does this module do?"), "read-only")
    s.tool("apply_patch", {
        "command": f"*** Begin Patch\n*** Update File: .agents/skills/{ISSUE}/SKILL.md\n@@\n-a\n+b\n*** End Patch\n",
    })
    s.stop()

    assert verdicts(project) == ["unobservable", "mismatch", "mismatch"]


@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_route_policy_explicit_request_and_refusal(project, install, harness):  # noqa: F811
    """T4: /skill and $provider:skill bind explicit on the receipt and refuse conflicting declarations."""
    s = opted_in(project, install) if harness == "claude" else codex_opted_in(project, install)
    dec = (
        (lambda tok, val: route(project, "declare", "--token", tok, "--route", val, session=s.id))
        if harness == "claude"
        else (lambda tok, val: codex_route(project, "declare", "--token", tok, "--route", val, thread=s.id))
    )
    for prompt in (f"/{ISSUE} fix", f"$dvtm:{ISSUE}"):
        token = s.submit(prompt)
        rows = [json.loads(line) for line in (journal(project) / "turns.jsonl").read_text().splitlines()]
        receipt_row = [r for r in rows if r["kind"] == "receipt" and r["turn"] == token][0]
        assert receipt_row["explicit"] == ISSUE
        if harness == "codex":
            assert f"--route {ISSUE}." in s.last_context["route"]
            assert "Routing grants no approval." in s.last_context["route"]
        before = journal_bytes(project)
        refused = dec(token, "read-only")
        check_exit(refused, 2)
        assert refused.stderr.strip()
        assert journal_bytes(project) == before
        check_exit(dec(token, ISSUE), 0)
        s.stop()

    for prompt in ("/foo fix", f"$dvtp:{ISSUE}"):
        token = s.submit(prompt)
        rows = [json.loads(line) for line in (journal(project) / "turns.jsonl").read_text().splitlines()]
        receipt_row = [r for r in rows if r["kind"] == "receipt" and r["turn"] == token][0]
        assert "explicit" not in receipt_row
        check_exit(dec(token, "read-only"), 0)
        s.stop()


@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_route_policy_directive_continuation_and_budget(project, install, harness):  # noqa: F811
    """T5: turn 2 after routed handle-issue names continue:handle-issue and the gate within 2048 bytes."""
    delivery = ("disabled", "plugin") if harness == "claude" else ("plugin", "disabled")
    args, _ = install("phase", *delivery)
    check_exit(setup(project, "apply", *args), 0)
    (project / ".planning").mkdir(exist_ok=True)
    (project / ".planning/STATE.md").write_text('---\ncurrent_phase: "01"\nphase_status: context_approved\n---\n')
    (project / ".planning/ROADMAP.md").write_text("## Phase 1: Example\n- **Status:** context_approved\n")
    s = Session(project) if harness == "claude" else CodexSession(project)
    token1 = s.submit("Triage issue 42.")
    if harness == "claude":
        declare(s, token1, ISSUE)
        s.tool("Skill", {"skill": ISSUE})
    else:
        codex_declare(s, token1, ISSUE)
        s.bash(f"cat /abs/path/.agents/skills/{ISSUE}/SKILL.md")
    s.stop()

    fn = fire if harness == "claude" else codex_fire
    out, = [o for o in fn(project, SUBMIT, {"session_id": s.id, "prompt": "Continue with the next step."}) if o]
    assert len(out.encode()) <= 2048
    ctx = json.loads(json.loads(out)["hookSpecificOutput"]["additionalContext"])
    assert ctx["phase"] == "01" and ctx["gate"] == "context_approved"
    assert f"continue:{ISSUE}" in ctx["route"]
    assert "context_approved" in ctx["route"]
    assert "Routing grants no approval." in ctx["route"]

    no_tok, = [o for o in fn(project, SUBMIT, {"prompt": "status"}) if o]
    no_tok_ctx = json.loads(json.loads(no_tok)["hookSpecificOutput"]["additionalContext"])
    assert "turn" not in no_tok_ctx and "route" not in no_tok_ctx
    assert no_tok_ctx["gate"] == "context_approved"


def test_codex_declare_session_env(project, install):  # noqa: F811
    """T6: declare accepts CODEX_THREAD_ID when CLAUDE_CODE_SESSION_ID is unset, and refuses neither."""
    s = codex_opted_in(project, install)
    token1 = s.submit("File an issue.")
    check_exit(codex_route(project, "declare", "--token", token1, "--route", ISSUE, thread=s.id), 0)
    s.bash(f"cat /abs/path/.agents/skills/{ISSUE}/SKILL.md")
    s.stop()

    token2 = s.submit("File another issue.")
    before = journal_bytes(project)
    missing = codex_route(project, "declare", "--token", token2, "--route", ISSUE, thread=None)
    check_exit(missing, 2)
    assert missing.stderr.strip()
    assert journal_bytes(project) == before

    wrong = codex_route(project, "declare", "--token", token2, "--route", ISSUE, thread=str(uuid.uuid4()))
    check_exit(wrong, 2)
    assert journal_bytes(project) == before
    s.stop()

    assert verdicts(project) == ["routed", "unrouted"]


@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_route_policy_short_approval_keeps_gate_and_planning(project, install, harness):  # noqa: F811
    """T7: short approval 'yes' declared continue:handle-issue is routed and leaves gate and .planning unchanged."""
    delivery = ("disabled", "plugin") if harness == "claude" else ("plugin", "disabled")
    args, _ = install("phase", *delivery)
    check_exit(setup(project, "apply", *args), 0)
    (project / ".planning").mkdir(exist_ok=True)
    (project / ".planning/STATE.md").write_text('---\ncurrent_phase: "01"\nphase_status: context_approved\n---\n')
    (project / ".planning/ROADMAP.md").write_text("## Phase 1: Example\n- **Status:** context_approved\n")
    s = Session(project) if harness == "claude" else CodexSession(project)
    token1 = s.submit("Triage issue 7.")
    if harness == "claude":
        declare(s, token1, ISSUE)
        s.tool("Skill", {"skill": ISSUE})
    else:
        codex_declare(s, token1, ISSUE)
        s.bash(f"cat /abs/path/.agents/skills/{ISSUE}/SKILL.md")
    s.stop()

    def planning_bytes():
        return {p.relative_to(project): p.read_bytes()
                for p in sorted((project / ".planning").rglob("*")) if p.is_file()}

    def gate_facts(prompt_text):
        fn = fire if harness == "claude" else codex_fire
        out, = [o for o in fn(project, SUBMIT, {"session_id": s.id, "prompt": prompt_text}) if o]
        ctx = json.loads(json.loads(out)["hookSpecificOutput"]["additionalContext"])
        return ctx, (ctx["workflow"], ctx["phase"], ctx["gate"])

    before_planning = planning_bytes()
    ctx_yes, before_gate = gate_facts("yes")
    assert before_gate == ("phase", "01", "context_approved")
    assert "Routing grants no approval." in ctx_yes["route"]
    assert f"continue:{ISSUE}" in ctx_yes["route"]
    if harness == "claude":
        declare(s, ctx_yes["turn"], f"continue:{ISSUE}")
    else:
        codex_declare(s, ctx_yes["turn"], f"continue:{ISSUE}")
    s.stop()

    assert planning_bytes() == before_planning
    _, after_gate = gate_facts("status?")
    s.stop()
    assert after_gate == before_gate
    assert verdicts(project)[:2] == ["routed", "routed"]


def test_codex_continue_clarify_and_none(project, install):  # noqa: F811
    """T8: Codex continue:, clarify and none turns plus their known-bad controls."""
    s = codex_opted_in(project, install)
    codex_declare(s, s.submit("File an issue."), ISSUE)
    s.bash(f"cat /abs/path/.agents/skills/{ISSUE}/SKILL.md")
    s.stop()

    codex_declare(s, s.submit("Keep going."), f"continue:{ISSUE}")
    s.stop()

    codex_declare(s, s.submit("Do the thing."), "clarify")
    s.stop()

    codex_declare(s, s.submit("Do the thing."), "clarify")
    s.bash("ls")
    s.stop()

    codex_declare(s, s.submit("Do the thing."), "clarify")
    s.tool("apply_patch", {"command": "*** Begin Patch\n*** Add File: src/z.txt\n+z\n*** End Patch\n"})
    s.stop()

    codex_declare(s, s.submit("Fix the typo."), "none")
    s.bash("ls")
    s.stop()

    codex_declare(s, s.submit("Keep going after none."), f"continue:{ISSUE}")
    s.stop()

    codex_declare(s, s.submit("Fix the typo."), "none")
    s.bash(f"cat /abs/path/.agents/skills/{ISSUE}/SKILL.md")
    s.stop()

    assert verdicts(project) == [
        "routed", "routed", "clarify", "unobservable", "mismatch", "lane", "mismatch", "mismatch",
    ]
