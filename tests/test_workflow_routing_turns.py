"""Phase 1 of prompt-skill-routing: the turn-route ledger for Claude Code.

The cases follow the approved spec (.planning/milestones/prompt-skill-routing/
notes/phase-1-spec.md, section 8). Each turn is fed through the commands that
setup installed in the project's Claude Code settings, never through internals.
"""
import json
import subprocess
import sys
import uuid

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
