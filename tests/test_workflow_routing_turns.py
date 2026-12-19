"""Phase 1 of prompt-skill-routing: the turn-route ledger for Claude Code.

The cases follow the approved spec (.planning/milestones/prompt-skill-routing/
notes/phase-1-spec.md, section 8). Each turn is fed through the commands that
setup installed in the project's Claude Code settings, never through internals.
"""
import json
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


def route(repo, *args):
    return subprocess.run([sys.executable, "-I", "-B", str(repo / COMPANION / "prompt.py"), *args],
                          cwd=repo, capture_output=True, text=True, timeout=5)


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
    declared = route(project, "declare", "--token", token, "--route", "handle-issue")
    check_exit(declared, 0)
    # The Bash call that ran the declaration reports after it, so it is not late.
    session.tool("Bash", {"command": "python3 .devtools/workflow-routing/prompt.py declare"})
    session.tool("Skill", {"skill": "handle-issue"})
    session.stop()

    # Known-bad control: a declaration with no observed skill use is never routed.
    token = session.submit("File another issue.")
    check_exit(route(project, "declare", "--token", token, "--route", "handle-issue"), 0)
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
    check_exit(route(session.repo, "declare", "--token", token, "--route", value), 0)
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
    check_exit(route(s.repo, "declare", "--token", token, "--route", ISSUE), 0)
    return token, REVIEW


REFUSALS = {"unknown": refuse_unknown, "settled": refuse_settled, "superseded": refuse_superseded,
            "uninstalled": refuse_uninstalled, "bad-continue": refuse_bad_continue, "second": refuse_second}


@pytest.mark.parametrize("case", REFUSALS)
def test_declare_refusals(project, install, case):  # noqa: F811
    session = opted_in(project, install)
    token, value = REFUSALS[case](session)
    before = journal_bytes(project)
    assert before is not None
    result = route(project, "declare", "--token", token, "--route", value)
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


def test_r1_f2_no_receipt_without_observer(project, install):  # noqa: F811
    """F2: a prompt in a project whose observer is not registered issues no token and keeps no journal."""
    args, _ = install("milestone", "plugin", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    command, = [c for c in json.loads((project / ".codex/hooks.json").read_bytes())["hooks"][SUBMIT][0]["hooks"]]
    result = subprocess.run(command["command"], shell=True, cwd=project, capture_output=True, text=True, timeout=5,
                            input=json.dumps({"cwd": str(project), "hook_event_name": SUBMIT,
                                              "session_id": "codex-session", "prompt": "fix it"}))
    check_exit(result, 0)
    context = json.loads(json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"])
    assert "turn" not in context and "route" not in context
    assert not journal(project).exists()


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
