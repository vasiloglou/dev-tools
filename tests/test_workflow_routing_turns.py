"""Phase 1 of prompt-skill-routing: the turn-route ledger for Claude Code.

The cases follow the approved spec (.planning/milestones/prompt-skill-routing/
notes/phase-1-spec.md, section 8). Each turn is fed through the commands that
setup installed in the project's Claude Code settings, never through internals.
"""
import hashlib
import json
import os
import re
import secrets
import shlex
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


def hook_python(repo):
    """The interpreter the installed hooks run, which the directive names outside a synced launcher."""
    result = subprocess.run('"${DVT_PYTHON:-python3}" -I -c "import sys; print(sys.executable)"', shell=True,
                            cwd=repo, capture_output=True, text=True, timeout=5)
    check_exit(result, 0)
    return result.stdout.strip()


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

    def expand(self, name, source="plugin"):
        """Claude Code expanded a typed /command: the typed record of a slash load."""
        fire(self.repo, "UserPromptExpansion", {
            "session_id": self.id, "expansion_type": "slash_command", "command_name": name,
            "command_args": "", "command_source": source, "prompt": f"/{name}"})

    def stop(self, continued=False):
        fire(self.repo, "Stop", {"session_id": self.id, "stop_hook_active": continued})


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
    """F3: a blocked Stop hook lets Claude continue; its Stop says so, and the turn keeps those rows."""
    s = opted_in(project, install)
    declare(s, s.submit("fix it"), ISSUE)
    s.tool("Skill", {"skill": ISSUE})
    s.stop()
    s.tool("Edit", {"file_path": "README.md"})
    s.stop(continued=True)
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
    def __init__(self, repo, plugin_root=None):
        self.repo = repo
        self.plugin_root = Path(plugin_root) if plugin_root is not None else None
        self.id = str(uuid.uuid4())
        self.last_raw = ""
        self.last_context = None

    def skill_path(self, skill=ISSUE):
        assert self.plugin_root is not None
        path = self.plugin_root / "skills" / skill / "SKILL.md"
        assert path.is_file(), path
        return path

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

    def tool(self, name, tool_input, cwd=None):
        payload = {
            "session_id": self.id, "tool_name": name, "tool_input": tool_input,
            "tool_response": "", "tool_use_id": f"call_{secrets.token_hex(4)}",
        }
        if cwd is not None:
            payload["cwd"] = str(cwd)
        codex_fire(self.repo, "PostToolUse", payload)

    def bash(self, command, cwd=None):
        self.tool("Bash", {"command": command}, cwd=cwd)

    def stop(self):
        codex_fire(self.repo, "Stop", {
            "session_id": self.id, "stop_hook_active": False, "last_assistant_message": "done",
        })


def codex_opted_in(project, install, workflow="milestone"):  # noqa: F811
    args, locators = install(workflow, "plugin", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    plugin_root = locators[locators.index("--codex-plugin-root") + 1]
    return CodexSession(project, plugin_root)


def codex_declare(session, token, value):
    check_exit(codex_route(session.repo, "declare", "--token", token, "--route", value, thread=session.id), 0)
    session.bash(f"python3 .devtools/workflow-routing/prompt.py declare --token {token} --route {value}")


def test_codex_skill_read_routed_and_private(project, install):  # noqa: F811
    """T1: Codex SKILL.md read yields routed; failed shlex split stays Bash; no command text enters the journal."""
    s = codex_opted_in(project, install)
    canaries = [secrets.token_hex(6) for _ in range(3)]
    token = s.submit(f"File an issue for {canaries[0]}.")
    codex_declare(s, token, ISSUE)
    s.bash(f"cat {shlex.quote(str(s.skill_path(ISSUE)))} # {canaries[1]}")
    s.bash(f"echo 'unterminated {canaries[2]}")
    s.bash(f"cat {shlex.quote(str(s.plugin_root / 'skills/not-installed/SKILL.md'))}")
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
    """Codex Bash before declaration gives unobservable; non-Bash non-read gives late-route."""
    s = codex_opted_in(project, install)
    skill_cmd = f"cat {shlex.quote(str(s.skill_path(ISSUE)))}"
    token1 = s.submit("File an issue.")
    s.bash("ls")
    codex_declare(s, token1, ISSUE)
    s.bash(skill_cmd)
    s.stop()

    token2 = s.submit("File another issue.")
    s.tool("apply_patch", {"command": "*** Begin Patch\n*** Add File: src/a.txt\n+x\n*** End Patch\n"})
    codex_declare(s, token2, ISSUE)
    s.bash(skill_cmd)
    s.stop()

    assert verdicts(project) == ["unobservable", "late-route"]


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
    args, locators = install("phase", *delivery)
    check_exit(setup(project, "apply", *args), 0)
    (project / ".planning").mkdir(exist_ok=True)
    (project / ".planning/STATE.md").write_text('---\ncurrent_phase: "01"\nphase_status: context_approved\n---\n')
    (project / ".planning/ROADMAP.md").write_text("## Phase 1: Example\n- **Status:** context_approved\n")
    plugin_root = locators[locators.index("--codex-plugin-root") + 1] if harness == "codex" else None
    s = Session(project) if harness == "claude" else CodexSession(project, plugin_root)
    token1 = s.submit("Triage issue 42.")
    if harness == "claude":
        declare(s, token1, ISSUE)
        s.tool("Skill", {"skill": ISSUE})
    else:
        codex_declare(s, token1, ISSUE)
        s.bash(f"cat {shlex.quote(str(s.skill_path(ISSUE)))}")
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
    s.bash(f"cat {shlex.quote(str(s.skill_path(ISSUE)))}")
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
    args, locators = install("phase", *delivery)
    check_exit(setup(project, "apply", *args), 0)
    (project / ".planning").mkdir(exist_ok=True)
    (project / ".planning/STATE.md").write_text('---\ncurrent_phase: "01"\nphase_status: context_approved\n---\n')
    (project / ".planning/ROADMAP.md").write_text("## Phase 1: Example\n- **Status:** context_approved\n")
    plugin_root = locators[locators.index("--codex-plugin-root") + 1] if harness == "codex" else None
    s = Session(project) if harness == "claude" else CodexSession(project, plugin_root)
    token1 = s.submit("Triage issue 7.")
    if harness == "claude":
        declare(s, token1, ISSUE)
        s.tool("Skill", {"skill": ISSUE})
    else:
        codex_declare(s, token1, ISSUE)
        s.bash(f"cat {shlex.quote(str(s.skill_path(ISSUE)))}")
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
    skill_cmd = f"cat {shlex.quote(str(s.skill_path(ISSUE)))}"
    codex_declare(s, s.submit("File an issue."), ISSUE)
    s.bash(skill_cmd)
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
    s.bash(skill_cmd)
    s.stop()

    assert verdicts(project) == [
        "routed", "routed", "clarify", "unobservable", "mismatch", "lane", "mismatch", "mismatch",
    ]


# --- Regression cases for review round phase-2-r1 ----------------------------------


def test_p2_r1_f1_codex_skill_read_punctuation_cd_and_nested_shell(project, install):  # noqa: F811
    """P2-R1 F1: Codex skill reads with shell punctuation, cd from event cwd, comments and one nested shell."""
    args, _ = install("milestone", "sync", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    s = CodexSession(project)
    skill = "process-phase"
    rel = f".agents/skills/{skill}/SKILL.md"
    commands = [
        (f"cat {rel}; echo done", None),
        (f"cat {rel}|head -40", None),
        (f"cat {rel}>/dev/null", None),
        (f"(cat {rel})", None),
        (f"cat {rel}&&echo ok", None),
        (f"cd .agents/skills/{skill} && cat SKILL.md", None),
        (f"bash -lc 'cat {rel} | head -100'", None),
        (f"cat {rel} # it's the skill", None),
        (f"sh -c 'cd .agents/skills/{skill} && sed -n \"1,20p\" SKILL.md'", None),
        (f"zsh -lc 'nl -ba {rel}'", None),
        (f"head -n 20 .agents/skills/{skill}/references/../SKILL.md", None),
        (f"cat {skill}/SKILL.md", project / ".agents/skills"),
    ]
    for command, cwd in commands:
        codex_declare(s, s.submit("Run the phase."), skill)
        s.bash(command, cwd=cwd)
        s.stop()

    turns = report(project)["turns"]
    assert [(t["used"], t["verdict"]) for t in turns] == [([skill], "routed")] * len(commands)


def test_p2_r1_f2_codex_non_read_or_uninstalled_path_not_used(project, install, tmp_path):  # noqa: F811
    """P2-R1 F2: writes, deletes, echoes, mentions, nonexistent and non-installed paths never count as skill use."""
    args, _ = install("milestone", "sync", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    s = CodexSession(project)
    skill = "process-phase"
    rel = f".agents/skills/{skill}/SKILL.md"
    outside = tmp_path / f"other/{skill}/SKILL.md"
    for extra in (
        project / f"plugins/dvtp/skills/{skill}/SKILL.md",
        project / f"docs/{skill}/SKILL.md",
        outside,
    ):
        extra.parent.mkdir(parents=True, exist_ok=True)
        extra.write_text("# not an installed skill delivery path\n")

    codex_declare(s, s.submit("Run the phase."), skill)
    for command in (
        f"rm {rel}",
        f"echo x > {rel}",
        f"cat /dev/null > {rel}",
        f"sed -i 's/a/b/' {rel}",
        f"git commit -m 'rewrite {rel}'",
        f"cat /nonexistent/skills/{skill}/SKILL.md",
        f"cat plugins/dvtp/skills/{skill}/SKILL.md",
        f"cat docs/{skill}/SKILL.md",
        f"echo see {rel}",
        f"cat {shlex.quote(str(outside))}",
        f"bash -lc 'bash -lc \"cat {rel}\"'",
        f"cat {rel}; echo 'unterminated",
    ):
        s.bash(command)
    s.stop()

    turn, = report(project)["turns"]
    assert turn["used"] == []
    assert "Skill" not in turn["tools"]
    assert turn["verdict"] == "mismatch"


def test_p2_r1_f3_codex_declare_selects_session_env_by_harness(project, install):  # noqa: F811
    """P2-R1 F3: declare selects CODEX_THREAD_ID for codex turns and CLAUDE_CODE_SESSION_ID for claude turns."""
    args, locators = install("milestone", "plugin", "plugin")
    check_exit(setup(project, "apply", *args), 0)
    plugin_root = locators[locators.index("--codex-plugin-root") + 1]
    codex_s, claude_s = CodexSession(project, plugin_root), Session(project)

    def run_declare(token, value, **vars_):
        env = {k: v for k, v in os.environ.items() if k not in ("CLAUDE_CODE_SESSION_ID", "CODEX_THREAD_ID")}
        env.update(vars_)
        return subprocess.run([sys.executable, "-I", "-B", str(project / COMPANION / "prompt.py"),
                               "declare", "--token", token, "--route", value],
                              cwd=project, capture_output=True, text=True, timeout=5, env=env)

    both = {"CLAUDE_CODE_SESSION_ID": claude_s.id, "CODEX_THREAD_ID": codex_s.id}
    codex_tok = codex_s.submit("File an issue.")
    check_exit(run_declare(codex_tok, ISSUE, **both), 0)
    codex_s.bash(f"cat {shlex.quote(str(codex_s.skill_path(ISSUE)))}")
    codex_s.stop()

    claude_tok = claude_s.submit("File an issue.")
    check_exit(run_declare(claude_tok, ISSUE, **both), 0)
    claude_s.tool("Skill", {"skill": ISSUE})
    claude_s.stop()

    codex_tok2 = codex_s.submit("Another issue.")
    before = journal_bytes(project)
    check_exit(run_declare(codex_tok2, ISSUE, CLAUDE_CODE_SESSION_ID=codex_s.id), 2)
    assert journal_bytes(project) == before
    codex_s.stop()

    claude_tok2 = claude_s.submit("Another issue.")
    before = journal_bytes(project)
    check_exit(run_declare(claude_tok2, ISSUE, CODEX_THREAD_ID=claude_s.id), 2)
    assert journal_bytes(project) == before
    claude_s.stop()

    assert verdicts(project) == ["routed", "routed", "unrouted", "unrouted"]


def test_p2_r1_f4_codex_bash_before_declare_unobservable(project, install):  # noqa: F811
    """P2-R1 F4: Codex Bash before declaration reports unobservable where it would otherwise pass."""
    s = codex_opted_in(project, install)
    skill_cmd = f"cat {shlex.quote(str(s.skill_path(ISSUE)))}"

    t1 = s.submit("File an issue.")
    s.bash("rm -rf src")
    codex_declare(s, t1, ISSUE)
    s.bash(skill_cmd)
    s.stop()

    # A skill read before declaration is a read, not an unobservable Bash call.
    t2 = s.submit("File another issue.")
    s.bash(skill_cmd)
    codex_declare(s, t2, ISSUE)
    s.stop()

    t3 = s.submit("Keep going.")
    s.bash("ls")
    codex_declare(s, t3, f"continue:{ISSUE}")
    s.stop()

    t4 = s.submit("Fix the typo.")
    s.bash("ls")
    codex_declare(s, t4, "none")
    s.stop()

    # A turn that would fail stays mismatch rather than unobservable.
    t5 = s.submit("File one more issue.")
    s.bash("ls")
    codex_declare(s, t5, ISSUE)
    s.stop()

    assert verdicts(project) == ["unobservable", "routed", "unobservable", "unobservable", "mismatch"]


def test_p2_r1_f5_codex_receipt_without_observers_issues_no_token_or_journal(project, install):  # noqa: F811
    """P2-R1 F5: Codex-only setup with observers removed from receipt current issues no token and writes no journal."""
    args, _ = install("milestone", "plugin", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    receipt_path = project / COMPANION / "hooks.json"
    receipt = json.loads(receipt_path.read_text())
    assert "observers" in receipt["current"]
    del receipt["current"]["observers"]
    receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")

    out, = [o for o in codex_fire(project, SUBMIT, {"session_id": "codex-session", "prompt": "fix it"}) if o]
    context = json.loads(json.loads(out)["hookSpecificOutput"]["additionalContext"])
    assert context["workflow"] == "milestone"
    assert "turn" not in context and "route" not in context
    assert not journal(project).exists()


def test_p2_r1_f6_codex_skills_read_journaled_as_other(project, install):  # noqa: F811
    """P2-R1 F6 / close-r1 F5: Codex skills.read is journaled as other; because Codex cannot observe what other did, read-only and pre-declare turns report unobservable instead of mismatch or late-route."""
    s = codex_opted_in(project, install)
    codex_declare(s, s.submit("What does this module do?"), "read-only")
    s.tool("skills.read", {"skill": ISSUE})
    s.stop()

    token2 = s.submit("File an issue.")
    s.tool("skills.read", {"skill": ISSUE})
    codex_declare(s, token2, ISSUE)
    s.bash(f"cat {shlex.quote(str(s.skill_path(ISSUE)))}")
    s.stop()

    rows = [json.loads(line) for line in (journal(project) / "turns.jsonl").read_text().splitlines()]
    tool_names = [row["tool"] for row in rows if row.get("kind") == "tool"]
    assert "skills.read" not in tool_names
    assert tool_names.count("other") == 2
    turns = report(project)["turns"]
    assert [(t["tools"], t["verdict"]) for t in turns] == [
        (["Bash", "other"], "unobservable"),
        (["other", "Bash", "Skill"], "unobservable"),
    ]


# --- Phase 3: live-rehearsal fixes -----------------------------------------------


def test_claude_slash_invocation_counts_as_use_and_continues(project, install):  # noqa: F811
    """Claude /<skill> counts as skill use once Claude Code reports its expansion, and feeds continue:<skill>."""
    s = opted_in(project, install)
    canary = secrets.token_hex(6)

    token1 = s.submit(f"/{ISSUE} what about {canary}?")
    s.expand(f"dvtm:{ISSUE}")  # Claude Code reports a bare /name by its resolved plugin name
    rows = [json.loads(line) for line in (journal(project) / "turns.jsonl").read_text().splitlines()]
    receipt1 = [r for r in rows if r["kind"] == "receipt" and r["turn"] == token1][0]
    assert receipt1["explicit"] == ISSUE
    assert "invoked" not in receipt1
    assert [r["skill"] for r in rows if r["kind"] == "expand"] == [ISSUE]
    for path in journal(project).rglob("*"):
        if path.is_file():
            assert canary.encode() not in path.read_bytes()

    declare(s, token1, ISSUE)
    s.tool("Read", {"file_path": "README.md"})
    s.stop()

    out2, = [o for o in fire(project, SUBMIT, {"session_id": s.id, "prompt": "Tell me more."}) if o]
    assert len(out2.encode()) <= 2048
    ctx2 = json.loads(json.loads(out2)["hookSpecificOutput"]["additionalContext"])
    assert f"continue:{ISSUE}" in ctx2["route"]
    rows = [json.loads(line) for line in (journal(project) / "turns.jsonl").read_text().splitlines()]
    receipt2 = [r for r in rows if r["kind"] == "receipt" and r["turn"] == ctx2["turn"]][0]
    assert receipt2["previous"] == ISSUE
    assert "invoked" not in receipt2

    check_exit(route(project, "declare", "--token", ctx2["turn"], "--route", f"continue:{ISSUE}", session=s.id), 0)
    s.stop()

    turns = report(project)["turns"]
    assert [(t["harness"], t["declared"], t["used"], t["verdict"]) for t in turns] == [
        ("claude", ISSUE, [ISSUE], "routed"),
        ("claude", f"continue:{ISSUE}", [], "routed"),
    ]


def test_codex_dollar_invocation_without_skill_read_stays_mismatch(project, install):  # noqa: F811
    """Codex $<skill> (and /<skill>) and Claude $<skill> still need observed skill use."""
    args, locators = install("milestone", "plugin", "plugin")
    check_exit(setup(project, "apply", *args), 0)
    plugin_root = locators[locators.index("--codex-plugin-root") + 1]
    codex_s, claude_s = CodexSession(project, plugin_root), Session(project)

    for prompt in (f"${ISSUE} question", f"/{ISSUE} question"):
        token = codex_s.submit(prompt)
        codex_declare(codex_s, token, ISSUE)
        codex_s.stop()

    claude_tok = claude_s.submit(f"${ISSUE} question")
    declare(claude_s, claude_tok, ISSUE)
    claude_s.stop()

    rows = [json.loads(line) for line in (journal(project) / "turns.jsonl").read_text().splitlines()]
    receipts = [r for r in rows if r["kind"] == "receipt"]
    assert all("invoked" not in r for r in receipts)
    turns = report(project)["turns"]
    assert [(t["harness"], t["declared"], t["used"], t["verdict"]) for t in turns] == [
        ("codex", ISSUE, [], "mismatch"),
        ("codex", ISSUE, [], "mismatch"),
        ("claude", ISSUE, [], "mismatch"),
    ]


def test_issue_246_slash_load_is_credited_from_the_expansion_record(project, install):  # noqa: F811
    """phase-3-r1 F1b, F1c: a slash load is what Claude Code expanded, not what the prompt text looks like."""
    s = opted_in(project, install)
    # --disable-slash-commands: the prompt starts with /name, but nothing expands.
    declare(s, s.submit(f"/{ISSUE} question"), ISSUE)
    s.stop()
    # Stacked prompt: Claude Code expands only the first command; the second is its argument.
    declare(s, s.submit(f"/{ISSUE} /{REVIEW} question"), ISSUE)
    s.expand(ISSUE)
    s.stop()
    # The bare name resolved to another plugin's skill, a built-in, or an MCP prompt: no credit.
    declare(s, s.submit(f"/{ISSUE} question"), ISSUE)
    s.expand(f"other-plugin:{ISSUE}")
    s.expand("help", source="builtin")
    fire(project, "UserPromptExpansion", {"session_id": s.id, "expansion_type": "mcp_prompt",
                                          "command_name": ISSUE, "prompt": f"/{ISSUE}"})
    s.stop()
    # An expansion after the turn settled binds to no turn.
    s.expand(ISSUE)
    turns = report(project)["turns"]
    assert [(t["declared"], t["used"], t["verdict"]) for t in turns] == [
        (ISSUE, [], "mismatch"),
        (ISSUE, [ISSUE], "routed"),
        (ISSUE, [], "mismatch"),
    ]
    hooks = json.loads((project / SETTINGS).read_bytes())["hooks"]
    assert len(installed_commands(project, "UserPromptExpansion")) == 1 and "matcher" not in hooks["UserPromptExpansion"][0]


def test_issue_246_f1d_a_codex_only_skill_is_not_credited_to_claude(project, install):  # noqa: F811
    """phase-3-r1 F1d: with mixed delivery each harness is credited only with its own delivery's skills."""
    args, locators = install("milestone", "plugin", "sync")
    check_exit(setup(project, "apply", *args), 0)
    plugin_root = locators[locators.index("--codex-plugin-root") + 1]
    lists = json.loads((project / COMPANION / "skills.json").read_text())
    assert ISSUE in lists["harnesses"]["codex"] and ISSUE not in lists["harnesses"]["claude"]
    assert "components" in lists["harnesses"]["claude"]
    assert lists["skills"] == sorted(set(lists["harnesses"]["codex"]) | set(lists["harnesses"]["claude"]))

    claude_s = Session(project)
    token = claude_s.submit(f"/{ISSUE} question")  # Codex-only: no binding, no use
    check_exit(route(project, "declare", "--token", token, "--route", ISSUE, session=claude_s.id), 2)
    declare(claude_s, token, "none")
    claude_s.tool("Skill", {"skill": ISSUE})
    claude_s.stop()
    declare(claude_s, claude_s.submit("/components question"), "components")
    claude_s.expand("components", source="projectSettings")
    claude_s.stop()

    codex_s = CodexSession(project, plugin_root)
    codex_declare(codex_s, codex_s.submit("File an issue."), ISSUE)
    codex_s.bash(f"cat {shlex.quote(str(codex_s.skill_path(ISSUE)))}")
    codex_s.stop()

    rows = [json.loads(line) for line in (journal(project) / "turns.jsonl").read_text().splitlines()]
    receipts = [r for r in rows if r["kind"] == "receipt"]
    assert "explicit" not in receipts[0] and "invoked" not in receipts[0]
    assert receipts[1]["explicit"] == "components"
    turns = report(project)["turns"]
    assert [(t["harness"], t["declared"], t["used"], t["verdict"]) for t in turns] == [
        ("claude", "none", [], "lane"),
        ("claude", "components", ["components"], "routed"),
        ("codex", ISSUE, [ISSUE], "routed"),
    ]


@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_directive_requires_every_turn_and_uses_dvt_python(project, install, harness):  # noqa: F811
    """Without a synced launcher the directive names the hook's interpreter and requires declaring in every turn.

    Issue 246 (close F2 remainder): a command that starts with "${DVT_PYTHON:-python3}" is not admitted by a
    Claude Code prefix allow rule, so plugin delivery names the absolute interpreter path instead.
    """
    python = hook_python(project)
    s = opted_in(project, install) if harness == "claude" else codex_opted_in(project, install)
    fn = fire if harness == "claude" else codex_fire
    assert not (project / ".devtools/bin/dvt-python").exists()

    def submit_ctx(prompt):
        out, = [o for o in fn(project, SUBMIT, {"session_id": s.id, "prompt": prompt}) if o]
        assert len(out.encode()) <= 2048
        return json.loads(json.loads(out)["hookSpecificOutput"]["additionalContext"])

    def check_common(text):
        assert f"Run: {python} .devtools/workflow-routing/prompt.py declare" in text
        assert os.path.isabs(python) and "${" not in text
        assert ".devtools/bin/dvt-python" not in text
        assert " python3 " not in text
        lower = text.lower()
        assert "every turn" in lower
        assert "read-only" in lower and "short reply" in lower
        assert "before any tool other than a read" in lower
        assert "Gate: unknown." in text
        assert "Routing grants no approval." in text

    ctx1 = submit_ctx("What does this module do?")
    check_common(ctx1["route"])
    assert "--route <skill|continue:skill|read-only|clarify|none>." in ctx1["route"]
    s.stop()

    ctx2 = submit_ctx(f"/{ISSUE} question")
    check_common(ctx2["route"])
    assert f"--route {ISSUE}." in ctx2["route"]
    if harness == "claude":
        s.expand(ISSUE)
        declare(s, ctx2["turn"], ISSUE)
    else:
        codex_declare(s, ctx2["turn"], ISSUE)
        s.bash(f"cat {shlex.quote(str(s.skill_path(ISSUE)))}")
    s.stop()

    ctx3 = submit_ctx("ok, thanks")
    check_common(ctx3["route"])
    assert f"--route continue:{ISSUE} (default for follow-up; or <skill|read-only|clarify|none>)." in ctx3["route"]
    s.stop()


@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_close_f2_directive_prefers_synced_launcher(project, install, harness):  # noqa: F811
    """Close F2: directive uses .devtools/bin/dvt-python when regular and executable, else the hook's interpreter."""
    delivery = ("disabled", "sync") if harness == "claude" else ("sync", "disabled")
    args, _ = install("milestone", *delivery)
    check_exit(setup(project, "apply", *args), 0)
    s = Session(project) if harness == "claude" else CodexSession(project)
    fn = fire if harness == "claude" else codex_fire
    launcher = project / ".devtools/bin/dvt-python"
    assert launcher.is_file() and not launcher.is_symlink() and os.access(launcher, os.X_OK)

    def submit_route(prompt):
        out, = [o for o in fn(project, SUBMIT, {"session_id": s.id, "prompt": prompt}) if o]
        assert len(out.encode()) <= 2048
        ctx = json.loads(json.loads(out)["hookSpecificOutput"]["additionalContext"])
        return ctx["turn"], ctx["route"]

    tok1, text1 = submit_route("What does this module do?")
    assert (
        f"Run: .devtools/bin/dvt-python .devtools/workflow-routing/prompt.py "
        f"declare --token {tok1} --route <skill|continue:skill|read-only|clarify|none>."
    ) in text1
    assert "${DVT_PYTHON:-python3}" not in text1
    s.stop()

    launcher.chmod(0o644)
    tok2, text2 = submit_route("What does this module do?")
    assert (
        f"Run: {hook_python(project)} .devtools/workflow-routing/prompt.py "
        f"declare --token {tok2} --route <skill|continue:skill|read-only|clarify|none>."
    ) in text2
    assert ".devtools/bin/dvt-python" not in text2
    s.stop()

    target = project / ".devtools/bin/real-launcher"
    launcher.rename(target)
    target.chmod(0o755)
    launcher.symlink_to(target)
    tok3, text3 = submit_route("What does this module do?")
    assert (
        f"Run: {hook_python(project)} .devtools/workflow-routing/prompt.py "
        f"declare --token {tok3} --route <skill|continue:skill|read-only|clarify|none>."
    ) in text3
    assert ".devtools/bin/dvt-python" not in text3
    s.stop()

    launcher.unlink()
    tok4, text4 = submit_route("What does this module do?")
    assert (
        f"Run: {hook_python(project)} .devtools/workflow-routing/prompt.py "
        f"declare --token {tok4} --route <skill|continue:skill|read-only|clarify|none>."
    ) in text4
    assert ".devtools/bin/dvt-python" not in text4
    s.stop()


@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_issue_246_f7_plugin_delivery_ignores_a_leftover_launcher(project, install, harness):  # noqa: F811
    """pr-243-r2 F7: a leftover executable .devtools/bin/dvt-python is named only under sync delivery."""
    s = opted_in(project, install) if harness == "claude" else codex_opted_in(project, install)
    fn = fire if harness == "claude" else codex_fire
    launcher = project / ".devtools/bin/dvt-python"
    launcher.parent.mkdir(parents=True, exist_ok=True)
    launcher.write_text("#!/bin/sh\nexit 1\n")
    launcher.chmod(0o755)
    out, = [o for o in fn(project, SUBMIT, {"session_id": s.id, "prompt": "What does this module do?"}) if o]
    text = json.loads(json.loads(out)["hookSpecificOutput"]["additionalContext"])["route"]
    assert f"Run: {hook_python(project)} .devtools/workflow-routing/prompt.py declare" in text
    assert ".devtools/bin/dvt-python" not in text


def _hook_setup():
    import runpy
    return runpy.run_path(str(Path(__file__).resolve().parents[1] / "skills/workflow-routing/scripts/hook_setup.py"))


def test_issue_246_f8_an_inherited_observer_is_rejected_when_the_observer_is_off(tmp_path, monkeypatch):
    """pr-243-r2 F8: with the observer off, an inherited routing observer fails, and PostToolUse may be unlisted."""
    hs = _hook_setup()
    root = tmp_path.resolve()
    definitions = [{"SessionStart": [hs["startup_group"]("claude")], "UserPromptSubmit": [hs["group"]("claude")]}]
    hooks = {event: [h for group in groups for h in group["hooks"]] for event, groups in definitions[0].items()}
    view = dict(version=1, checkout=str(root), harness="claude", session="s", definitions=definitions, hooks=hooks)
    monkeypatch.setenv("DVT_EFFECTIVE_HANDLERS", json.dumps(view))
    assert hs["effective_handlers"](root, "claude", definitions, "s", guard=False) == view
    observer = hs["observer_groups"]("claude", "d" * 64)
    for event in ("PostToolUse", "Stop", "UserPromptExpansion"):
        inherited = dict(view, hooks=dict(hooks, **{event: observer[event]["hooks"]}))
        monkeypatch.setenv("DVT_EFFECTIVE_HANDLERS", json.dumps(inherited))
        with pytest.raises(ValueError, match="Inspect effective session handlers"):
            hs["effective_handlers"](root, "claude", definitions, "s", guard=False)
    # With the observers on, a launcher may list the expansion observer once or not at all (issue 246).
    on = dict(hooks, **{event: observer[event]["hooks"] for event in ("PostToolUse", "Stop")})
    full = [dict(definitions[0], **{event: [observer[event]] for event in ("PostToolUse", "Stop")})]
    for extra, ok in (([], True), (observer["UserPromptExpansion"]["hooks"], True),
                      (observer["UserPromptExpansion"]["hooks"] * 2, False)):
        seen = dict(view, definitions=full, hooks=dict(on, UserPromptExpansion=extra))
        monkeypatch.setenv("DVT_EFFECTIVE_HANDLERS", json.dumps(seen))
        call = lambda: hs["effective_handlers"](root, "claude", full, "s", guard=False, observer=True, expansion=True)
        if ok:
            assert call() == seen
        else:
            with pytest.raises(ValueError, match="Inspect effective session handlers"):
                call()


# --- Close review round close-r1: F10 and F5 -------------------------------------


def test_close_r1_f10_follow_up_keeps_active_skill_across_no_skill_turns(project, install):  # noqa: F811
    """Close-r1 F10: lane, read-only and clarify turns keep previous active skill; mismatch drops it."""
    s_none = opted_in(project, install)
    declare(s_none, s_none.submit("File an issue."), ISSUE)
    s_none.tool("Skill", {"skill": ISSUE})
    s_none.stop()
    declare(s_none, s_none.submit("Keep going."), f"continue:{ISSUE}")
    s_none.stop()
    declare(s_none, s_none.submit("ok, thanks"), "none")
    s_none.stop()
    tok_after_none = s_none.submit("Now finish the issue.")
    declare(s_none, tok_after_none, f"continue:{ISSUE}")
    s_none.stop()

    s_ro = Session(project)
    declare(s_ro, s_ro.submit("File an issue."), ISSUE)
    s_ro.tool("Skill", {"skill": ISSUE})
    s_ro.stop()
    declare(s_ro, s_ro.submit("Keep going."), f"continue:{ISSUE}")
    s_ro.stop()
    declare(s_ro, s_ro.submit("What does this do?"), "read-only")
    s_ro.tool("Read", {"file_path": "README.md"})
    s_ro.stop()
    tok_after_ro = s_ro.submit("Now finish the issue.")
    declare(s_ro, tok_after_ro, f"continue:{ISSUE}")
    s_ro.stop()

    s_clarify = Session(project)
    declare(s_clarify, s_clarify.submit("File an issue."), ISSUE)
    s_clarify.tool("Skill", {"skill": ISSUE})
    s_clarify.stop()
    declare(s_clarify, s_clarify.submit("Which file?"), "clarify")
    s_clarify.stop()
    tok_after_clarify = s_clarify.submit("That one.")
    declare(s_clarify, tok_after_clarify, f"continue:{ISSUE}")
    s_clarify.stop()

    s_mismatch = Session(project)
    declare(s_mismatch, s_mismatch.submit("File an issue."), ISSUE)
    s_mismatch.tool("Skill", {"skill": ISSUE})
    s_mismatch.stop()
    declare(s_mismatch, s_mismatch.submit("What does this do?"), "read-only")
    s_mismatch.tool("Edit", {"file_path": "README.md"})
    s_mismatch.stop()
    tok_after_mismatch = s_mismatch.submit("Keep going.")
    declare(s_mismatch, tok_after_mismatch, f"continue:{ISSUE}")
    s_mismatch.stop()

    rows = [json.loads(line) for line in (journal(project) / "turns.jsonl").read_text().splitlines()]
    receipts = {r["turn"]: r["previous"] for r in rows if r["kind"] == "receipt"}
    assert receipts[tok_after_none] == ISSUE
    assert receipts[tok_after_ro] == ISSUE
    assert receipts[tok_after_clarify] == ISSUE
    assert receipts[tok_after_mismatch] is None
    # Owner ruling on the second half (issue 246): a claim after a claim is unobservable, not routed.
    assert verdicts(project) == [
        "routed", "routed", "lane", "unobservable",
        "routed", "routed", "read-only", "unobservable",
        "routed", "clarify", "routed",
        "routed", "mismatch", "mismatch",
    ]


def test_close_r1_f6_rows_after_a_settled_turn_are_a_missed_receipt(project, install):  # noqa: F811
    """Close-r1 F6: a turn whose prompt hook wrote no receipt shows as no-delivery and keeps the active skill."""
    s = opted_in(project, install)
    declare(s, s.submit("What does this do?"), "read-only")
    s.tool("Read", {"file_path": "README.md"})
    s.stop()
    s.tool("Write", {"file_path": "README.md"})  # the next prompt's receipt was never written
    s.tool("Bash", {"command": "make"})
    s.stop()
    assert verdicts(project) == ["read-only", "no-delivery"]

    t = Session(project)
    declare(t, t.submit("File an issue."), ISSUE)
    t.tool("Skill", {"skill": ISSUE})
    t.stop()
    t.tool("Edit", {"file_path": "README.md"})
    t.stop()
    t.stop()  # a repeated Stop adds no turn
    declare(t, t.submit("Keep going."), f"continue:{ISSUE}")
    t.stop()
    assert verdicts(project)[2:] == ["routed", "no-delivery", "routed"]


def test_close_r1_f7_claude_read_only_turn_with_bash_is_unobservable(project, install):  # noqa: F811
    """Close-r1 F7: Claude cannot class a shell command or subagent as a read, so it is unobservable, as in Codex."""
    s = opted_in(project, install)
    declare(s, s.submit("What changed?"), "read-only")
    s.tool("Bash", {"command": "git log --oneline -5"})
    s.stop()
    token = s.submit("Which file?")
    check_exit(route(project, "declare", "--token", token, "--route", "clarify", session=s.id), 0)
    s.tool("Read", {"file_path": "README.md"})  # a read lands before the declaration's own Bash report
    s.tool("Bash", {"command": "python3 .devtools/workflow-routing/prompt.py declare"})
    s.stop()
    declare(s, s.submit("Look around."), "read-only")
    s.tool("Agent", {"prompt": "survey"})
    s.stop()
    declare(s, s.submit("And now?"), "read-only")
    s.tool("Edit", {"file_path": "README.md"})
    s.stop()
    assert verdicts(project) == ["unobservable", "clarify", "unobservable", "mismatch"]


def test_close_r1_f10_claims_alone_do_not_keep_a_turn_routed(project, install):  # noqa: F811
    """Close-r1 F10, second half: routed once after an observed use; later claims alone are unobservable."""
    s = opted_in(project, install)
    declare(s, s.submit("File an issue."), ISSUE)
    s.tool("Skill", {"skill": ISSUE})
    s.stop()
    for prompt in ("Keep going.", "And the tests.", "Push it."):
        declare(s, s.submit(prompt), f"continue:{ISSUE}")
        s.tool("Edit", {"file_path": "README.md"})
        s.stop()
    declare(s, s.submit("Once more."), f"continue:{ISSUE}")
    s.tool("Skill", {"skill": ISSUE})
    s.stop()
    declare(s, s.submit("Finish."), f"continue:{ISSUE}")
    s.stop()
    assert verdicts(project) == ["routed", "routed", "unobservable", "unobservable", "routed", "routed"]


def test_close_r1_f12_an_unreadable_journal_line_is_skipped(project, install):  # noqa: F811
    """Close-r1 F12: one unparsable line no longer stops turn tokens; report counts it."""
    s = opted_in(project, install)
    declare(s, s.submit("What does this do?"), "read-only")
    s.stop()
    with open(journal(project) / "turns.jsonl", "ab") as out:
        out.write(b'{"v":1,"kind":"tool"\n\xff\xfe not json\n[1,2]\n')
    declare(s, s.submit("And this?"), "read-only")  # submit asserts a turn token is issued
    s.stop()
    assert verdicts(project) == ["read-only", "read-only"]
    assert report(project)["skipped_lines"] == 3
    text = route(project, "report")
    check_exit(text, 0)
    assert text.stdout.rstrip().endswith("3 unreadable journal lines skipped")


def test_close_r1_f5_codex_other_tool_unobservable(project, install):  # noqa: F811
    """Close-r1 F5: Codex other tool reports unobservable on skill, continue and read-only turns; Claude stays mismatch."""
    args, locators = install("milestone", "plugin", "plugin")
    check_exit(setup(project, "apply", *args), 0)
    plugin_root = locators[locators.index("--codex-plugin-root") + 1]
    codex_s, claude_s = CodexSession(project, plugin_root), Session(project)

    tok1 = codex_s.submit("File an issue.")
    check_exit(codex_route(project, "declare", "--token", tok1, "--route", ISSUE, thread=codex_s.id), 0)
    codex_s.tool("skills.read", {"skill": ISSUE})
    codex_s.stop()

    tok2 = codex_s.submit("Keep going.")
    codex_declare(codex_s, tok2, f"continue:{ISSUE}")
    codex_s.tool("bad tool!", {})
    codex_s.stop()

    codex_declare(codex_s, codex_s.submit("What does this module do?"), "read-only")
    codex_s.tool("bad tool!", {})
    codex_s.stop()

    declare(claude_s, claude_s.submit("File an issue."), ISSUE)
    claude_s.tool("bad tool!", {})
    claude_s.stop()

    turns = report(project)["turns"]
    assert [(t["harness"], t["declared"], t["tools"], t["verdict"]) for t in turns] == [
        ("codex", ISSUE, ["other"], "unobservable"),
        ("codex", f"continue:{ISSUE}", ["Bash", "other"], "unobservable"),
        ("codex", "read-only", ["Bash", "other"], "unobservable"),
        ("claude", ISSUE, ["Bash", "other"], "mismatch"),
    ]


# --- PR 243 review round 2: F2, F5, F6 -------------------------------------------

def test_pr243_r2_f2_codex_read_only_keeps_active_skill(project, install):  # noqa: F811
    """PR 243 r2 F2: a Codex read-only turn that reads with Bash keeps the active skill."""
    s = codex_opted_in(project, install)
    codex_declare(s, s.submit("File an issue."), ISSUE)
    s.bash(f"cat {shlex.quote(str(s.skill_path(ISSUE)))}")
    s.stop()

    codex_declare(s, s.submit("What does this module do?"), "read-only")
    s.bash("sed -n '1,20p' README.md")
    s.stop()

    token = s.submit("Now file it.")
    assert f"continue:{ISSUE}" in s.last_context["route"]
    codex_declare(s, token, f"continue:{ISSUE}")
    s.stop()

    # Guard: a mismatch turn still drops the active skill.
    codex_declare(s, s.submit("Something else."), REVIEW)
    s.stop()
    s.submit("And then?")
    s.stop()

    turns = report(project)["turns"]
    assert [(t["declared"], t["verdict"]) for t in turns[:4]] == [
        (ISSUE, "routed"), ("read-only", "unobservable"), (f"continue:{ISSUE}", "routed"), (REVIEW, "mismatch"),
    ]
    receipts = [json.loads(line) for line in (journal(project) / "turns.jsonl").read_text().splitlines()
                if json.loads(line).get("kind") == "receipt"]
    assert [r["previous"] for r in receipts] == [None, ISSUE, ISSUE, ISSUE, None]


def test_pr243_r2_f5_codex_other_after_declare_is_unobservable(project, install):  # noqa: F811
    """PR 243 r2 F5: Codex none or continue: then skills.read is unobservable; Claude none is unchanged."""
    s = codex_opted_in(project, install)
    codex_declare(s, s.submit("File an issue."), ISSUE)
    s.bash(f"cat {shlex.quote(str(s.skill_path(ISSUE)))}")
    s.stop()

    codex_declare(s, s.submit("Keep going."), f"continue:{ISSUE}")
    s.tool("skills.read", {"skill": REVIEW})
    s.stop()

    codex_declare(s, s.submit("ok, thanks"), "none")
    s.tool("skills.read", {"skill": REVIEW})
    s.stop()

    turns = report(project)["turns"]
    assert [(t["declared"], t["verdict"]) for t in turns] == [
        (ISSUE, "routed"), (f"continue:{ISSUE}", "unobservable"), ("none", "unobservable"),
    ]


def test_pr243_r2_f5_claude_none_with_other_unchanged(project, install):  # noqa: F811
    """PR 243 r2 F5 guard: a Claude none turn with an unnamed tool still reports lane."""
    s = opted_in(project, install)
    declare(s, s.submit("ok, thanks"), "none")
    s.tool("bad tool!", {})
    s.stop()
    assert [t["verdict"] for t in report(project)["turns"]] == ["lane"]


HOOK_WITH_LONG_FACTS = """
import importlib.util, sys
spec = importlib.util.spec_from_file_location("companion", sys.argv[1])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
module.UNKNOWN = ("p" * int(sys.argv[2]), "unknown")
module.milestone_facts = lambda root, planning: module.UNKNOWN
sys.exit(module.main(sys.argv[3:]))
"""


@pytest.mark.parametrize("length", [1700, 10])
def test_pr243_r2_f6_no_receipt_without_a_directive(project, install, length):  # noqa: F811
    """PR 243 r2 F6: a turn whose directive cannot fit the budget writes no receipt."""
    s = opted_in(project, install)
    companion = project / COMPANION / "prompt.py"
    before = journal_bytes(project) or b""
    result = subprocess.run([sys.executable, "-I", "-B", "-c", HOOK_WITH_LONG_FACTS, str(companion), str(length), "claude"],
                            cwd=project, capture_output=True, text=True, timeout=10,
                            input=json.dumps({"cwd": str(project), "hook_event_name": SUBMIT,
                                              "session_id": s.id, "prompt": "fix it"}))
    check_exit(result, 0)
    assert len(result.stdout.encode()) <= 2048
    context = json.loads(json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"])
    after = journal_bytes(project) or b""
    receipts = [json.loads(line) for line in after[len(before):].decode().splitlines()
                if json.loads(line).get("kind") == "receipt"]
    if length > 1000:
        assert "turn" not in context and receipts == []
    else:
        assert "turn" in context and len(receipts) == 1


def test_issue_246_codex_line_breaks_separate_commands(project, install):  # noqa: F811
    """#246 (pr-243-r2 F3): a line break ends a command, as a shell reads it."""
    args, _ = install("milestone", "sync", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    s = CodexSession(project)
    skill = "process-phase"
    rel = f".agents/skills/{skill}/SKILL.md"

    codex_declare(s, s.submit("Run the phase."), skill)
    s.bash(f"set -e\ncat {rel}")
    s.stop()

    codex_declare(s, s.submit("Run the phase."), skill)
    s.bash(f"cat README.md\necho {rel}")
    s.bash(f"echo x # a comment\necho {rel}")
    s.stop()

    turns = report(project)["turns"]
    assert [(t["used"], t["verdict"]) for t in turns] == [([skill], "routed"), ([], "mismatch")]


def test_issue_246_codex_bash_flag_sets_unwrapped(project, install):  # noqa: F811
    """#246 (pr-243-r2 F3): bash with combined or extra flags before -c is unwrapped."""
    args, _ = install("milestone", "sync", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    s = CodexSession(project)
    skill = "process-phase"
    rel = f".agents/skills/{skill}/SKILL.md"
    commands = [
        f"bash -ec 'cat {rel}'",
        f"bash -euo pipefail -c 'cat {rel}'",
        f"bash -e -o pipefail -c 'cat {rel}'",
        f"bash --noprofile --norc -c 'cat {rel}'",
    ]
    for command in commands:
        codex_declare(s, s.submit("Run the phase."), skill)
        s.bash(command)
        s.stop()

    codex_declare(s, s.submit("Run the phase."), skill)
    s.bash(f"bash -o -c 'cat {rel}'")  # -c is the -o argument here: no script follows
    s.stop()

    turns = report(project)["turns"]
    assert [(t["used"], t["verdict"]) for t in turns] == (
        [([skill], "routed")] * len(commands) + [([], "mismatch")])


def test_issue_246_codex_compound_command_keeps_the_other_commands(project, install):  # noqa: F811
    """#246 (pr-243-r2 F4): a skill read joined to another command does not hide that command, and every skill read in it counts."""
    args, _ = install("milestone", "sync", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    s = CodexSession(project)
    skill, other = "process-phase", "process-milestone"
    rel = f".agents/skills/{skill}/SKILL.md"

    t1 = s.submit("Run the phase.")
    s.bash(f"git commit -m x && cat {rel}")
    codex_declare(s, t1, skill)
    s.stop()

    t2 = s.submit("Run the phase.")
    s.bash(f"cd .agents/skills/{skill} && cat SKILL.md")
    codex_declare(s, t2, skill)
    s.stop()

    t3 = s.submit("Run the phase.")
    codex_declare(s, t3, skill)
    s.bash(f"cat {rel} .agents/skills/{other}/SKILL.md")
    s.stop()

    turns = report(project)["turns"]
    assert [(t["tools"][0], t["used"], t["verdict"]) for t in turns] == [
        ("Bash", [skill], "unobservable"),
        ("Skill", [skill], "routed"),
        ("Bash", [skill, other], "mismatch"),
    ]


def _issue_246_turns(project, install, cases):  # noqa: F811
    """Run one Codex turn per (command, before_declare) and return (used, verdict) per turn."""
    args, _ = install("milestone", "sync", "disabled")
    check_exit(setup(project, "apply", *args), 0)
    s = CodexSession(project)
    for command, before in cases:
        token = s.submit("Run the phase.")
        if before:
            s.bash(command)
        codex_declare(s, token, "process-phase")
        if not before:
            s.bash(command)
        s.stop()
    return [(t["used"], t["verdict"]) for t in report(project)["turns"]]


REL = ".agents/skills/process-phase/SKILL.md"
READ = (["process-phase"], "routed")
MISSED = ([], "mismatch")
HIDDEN = (["process-phase"], "unobservable")


def test_pr249_r1_f1_escaped_and_quoted_line_breaks_do_not_end_a_command(project, install):  # noqa: F811
    """pr-249-r1 F1: a line continuation or a quoted line break stays inside its command."""
    cases = [
        (f"cat \\\n  {REL}", False),
        (f"cat \\\n{REL}", False),
        (f"sed -n -e '\n' -e '1,50p' {REL}", False),
        (f'echo "a\nb"\ncat {REL}', False),
        (f"cat \"{REL}\" # it's\n", False),
    ]
    assert _issue_246_turns(project, install, cases) == [READ] * len(cases)


def test_pr249_r1_f2_heredoc_bodies_are_not_commands(project, install):  # noqa: F811
    """pr-249-r1 F2: the body of a heredoc is data, up to its delimiter line."""
    cases = [
        (f"tee notes.md <<'EOF'\ncat {REL}\nEOF", False),
        (f"git commit -F - <<EOF\ncat {REL}\nEOF\necho done", False),
        (f"cat <<-EOF | head\n\tcat {REL}\n\tEOF\ncat {REL}", False),
        (f"cat <<< x\ncat {REL}", False),
    ]
    assert _issue_246_turns(project, install, cases) == [MISSED, MISSED, READ, READ]


def test_pr249_r1_f3_substitutions_and_writes_are_other_commands(project, install):  # noqa: F811
    """pr-249-r1 F3: substitutions and file writes keep the Bash row; the outer read and the subshell pop survive."""
    cases = [
        (f"cat {REL} <(git commit -m x)", True),
        (f"cat {REL} `git commit -m x`", True),
        (f"cat {REL} $(git commit -m x)", True),
        (f'cat {REL} "$(git commit -m x)"', True),
        (f"cat {REL} > src/app.py", True),
        (f"cat {REL} &> out.txt", True),
        (f"cat {REL} >/dev/null 2>&1", True),
        (f"cat <(echo x) {REL}", False),
        (f"(cd /tmp)>/dev/null\ncat {REL}", False),
    ]
    assert _issue_246_turns(project, install, cases) == [HIDDEN] * 6 + [READ] * 3


def test_pr249_r1_f4_shell_flags_name_options_and_dry_runs(project, install):  # noqa: F811
    """pr-249-r1 F4: an attached -o names an option; -n and noexec run no script."""
    cases = [
        (f"sh -oerrexit -c 'cat {REL}'", False),
        (f"zsh -opipefail -c 'cat {REL}'", False),
        (f"bash -n -c 'cat {REL}'", False),
        (f"bash -nc 'cat {REL}'", False),
        (f"bash -o noexec -c 'cat {REL}'", False),
        (f"sh -onoclobber a b c 'cat {REL}'", False),
    ]
    assert _issue_246_turns(project, install, cases) == [READ, READ] + [MISSED] * 4


# --- Issue 246, Codex group ---------------------------------------------------------


def directive_command(session, token, value):
    """The declare command exactly as the turn's directive gave it, with the route filled in."""
    text = session.last_context["route"]
    prefix = re.search(r"Run: (.+?) \.devtools/workflow-routing/prompt\.py declare", text).group(1)
    return f"{prefix} .devtools/workflow-routing/prompt.py declare --token {token} --route {value}"


def declare_rows(repo):
    rows = [json.loads(line) for line in (journal(repo) / "turns.jsonl").read_text().splitlines()]
    return [(row["turn"], row["route"]) for row in rows if row["kind"] == "declare"]


@pytest.mark.parametrize("wrap", ["{}", "bash -lc {!r}", "cd . && {} 2>&1", "{} || true"])
def test_issue_246_codex_observer_records_the_declaration_a_sandbox_blocked(project, install, wrap):  # noqa: F811
    """close-r1 F3: the declare command could not write the journal; the observer, outside the sandbox, records it."""
    s = codex_opted_in(project, install)
    token = s.submit("File an issue.")
    s.bash(wrap.format(directive_command(s, token, ISSUE)))  # the command ran in the sandbox and wrote nothing
    s.bash(f"cat {shlex.quote(str(s.skill_path(ISSUE)))}")
    s.stop()

    assert declare_rows(project) == [(token, ISSUE)]
    turn, = report(project)["turns"]
    assert (turn["declared"], turn["used"], turn["tools"], turn["verdict"]) == (
        ISSUE, [ISSUE], ["Bash", "Skill"], "routed")


def test_issue_246_codex_observer_does_not_repeat_a_declaration_that_was_written(project, install):  # noqa: F811
    """Outside a sandbox the command writes its own row; the observer adds none, and a second route is refused."""
    s = codex_opted_in(project, install)
    token = s.submit("File an issue.")
    check_exit(codex_route(project, "declare", "--token", token, "--route", ISSUE, thread=s.id), 0)
    s.bash(directive_command(s, token, ISSUE))
    s.bash(directive_command(s, token, "none"))
    s.stop()

    assert declare_rows(project) == [(token, ISSUE)]


def test_issue_246_codex_observer_refuses_what_declare_refuses(project, install, tmp_path):  # noqa: F811
    """Only this project's declare command, for this session's open turn and an installed route, is recorded."""
    s = codex_opted_in(project, install)
    other = CodexSession(project, s.plugin_root)
    foreign = other.submit("Another session's turn.")
    token = s.submit("File an issue.")
    command = directive_command(s, token, ISSUE)
    elsewhere = tmp_path / "elsewhere/.devtools/workflow-routing/prompt.py"
    elsewhere.parent.mkdir(parents=True)
    elsewhere.write_text("")
    for refused in (
        f"echo {command}",
        f"echo {shlex.quote(command)}",
        command.replace(token, "0" * 16),
        command.replace(token, foreign),
        command.replace(f"--route {ISSUE}", "--route not-installed"),
        command.replace(f"--route {ISSUE}", ""),
        command + " --extra",
        command.replace(".devtools/workflow-routing/prompt.py", shlex.quote(str(elsewhere))),
        command.replace(" declare ", " report "),
        f"cd {shlex.quote(str(elsewhere.parent))} && python3 prompt.py declare --token {token} --route {ISSUE}",
    ):
        s.bash(refused)
    s.stop()
    late = s.submit("A second prompt.")
    s.bash(directive_command(s, token, ISSUE))  # the first turn is settled
    s.stop()

    assert declare_rows(project) == []
    assert verdicts(project)[-2:] == ["unrouted", "unrouted"] and late != token


def test_issue_246_claude_observer_records_no_declaration(project, install):  # noqa: F811
    """The rule is Codex's: a Claude Code Bash row is never read for a declaration."""
    s = opted_in(project, install)
    token = s.submit("File an issue.")
    s.tool("Bash", {"command": f"python3 .devtools/workflow-routing/prompt.py declare --token {token} --route {ISSUE}"})
    s.stop()

    assert declare_rows(project) == []


def read_only_journal(repo):
    """What a sandbox that keeps .git read-only does to the journal's lock, for a user who is not root."""
    lock = journal(repo) / "turns.lock"
    lock.chmod(0o400)
    return lock


@pytest.mark.skipif(os.geteuid() == 0, reason="root opens a read-only lock")
def test_issue_246_codex_declare_exits_0_when_the_journal_is_read_only(project, install):  # noqa: F811
    """close-r1 F3: a valid declaration that cannot be written exits 0 and writes nothing; an invalid one still fails."""
    s = codex_opted_in(project, install)
    token = s.submit("File an issue.")
    read_only_journal(project)
    before = journal_bytes(project)

    left = codex_route(project, "declare", "--token", token, "--route", ISSUE, thread=s.id)
    check_exit(left, 0)
    assert "observer" in left.stdout and left.stderr == ""
    for args, thread in ((("--token", token, "--route", "not-installed"), s.id),
                         (("--token", "0" * 16, "--route", ISSUE), s.id),
                         (("--token", token, "--route", ISSUE), str(uuid.uuid4())),
                         (("--token", token, "--route", ISSUE), None)):
        refused = codex_route(project, "declare", *args, thread=thread)
        check_exit(refused, 2)
        assert refused.stderr.startswith("route: ") and "Errno" not in refused.stderr
    assert journal_bytes(project) == before


@pytest.mark.skipif(os.geteuid() == 0, reason="root opens a read-only lock")
def test_issue_246_claude_declare_still_fails_when_the_journal_is_read_only(project, install):  # noqa: F811
    """Claude Code has no observer that records a declaration, so a write that fails stays an error."""
    s = opted_in(project, install)
    token = s.submit("File an issue.")
    read_only_journal(project)

    failed = route(project, "declare", "--token", token, "--route", ISSUE, session=s.id)
    check_exit(failed, 2)
    assert "Errno" in failed.stderr


SEATBELT = "/usr/bin/sandbox-exec"


def seatbelt_runs():
    try:
        return subprocess.run([SEATBELT, "-p", "(version 1)(allow default)", "/usr/bin/true"],
                              capture_output=True, timeout=5).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


@pytest.mark.skipif(sys.platform != "darwin", reason="Seatbelt is the macOS sandbox Codex uses")
def test_issue_246_codex_declare_under_a_real_read_only_git_sandbox(project, install):  # noqa: F811
    """The consumer's own condition: Seatbelt denies every write under .git, as Codex's workspace-write does."""
    if not seatbelt_runs():
        pytest.skip("sandbox-exec cannot start here")
    s = codex_opted_in(project, install)
    token = s.submit("File an issue.")
    git_dir = (project / ".git").resolve()
    profile = f'(version 1)(allow default)(deny file-write* (subpath "{git_dir}"))'
    before = journal_bytes(project)
    env = {k: v for k, v in os.environ.items() if k != "CLAUDE_CODE_SESSION_ID"} | {"CODEX_THREAD_ID": s.id}
    argv = [sys.executable, "-I", "-B", str(project / COMPANION / "prompt.py"), "declare", "--token", token, "--route", ISSUE]

    result = subprocess.run([SEATBELT, "-p", profile, *argv], cwd=project, capture_output=True, text=True, timeout=10, env=env)
    check_exit(result, 0)
    assert "observer" in result.stdout
    assert journal_bytes(project) == before
    s.bash(directive_command(s, token, ISSUE))
    s.bash(f"cat {shlex.quote(str(s.skill_path(ISSUE)))}")
    s.stop()

    assert verdicts(project) == ["routed"]


def test_issue_246_codex_plugin_cache_read_is_credited(project, install, tmp_path):  # noqa: F811
    """codex-plugin-skill-read: Codex 0.179 loads a plugin skill with cat of its copy in the plugin cache."""
    s = codex_opted_in(project, install)
    cache = tmp_path / "home/.codex/plugins/cache/dvt/dvtm/0.2.104"
    shutil.copytree(s.plugin_root, cache)
    token = s.submit(f"Use the ${ISSUE} skill.")
    codex_declare(s, token, ISSUE)
    s.bash(f"cat {cache}/skills/{ISSUE}/SKILL.md")
    s.stop()

    turn, = report(project)["turns"]
    assert (turn["used"], turn["tools"], turn["verdict"]) == ([ISSUE], ["Bash", "Skill"], "routed")
