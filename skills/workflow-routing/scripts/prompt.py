"""Read-only UserPromptSubmit context for the worktree that owns this file."""

import hashlib
import json
import os
from pathlib import Path
import re
import signal
import stat
import subprocess
import sys


EVENT = "UserPromptSubmit"
LOCAL = Path(".devtools/workflow-routing")
MAX_FILE = 256 * 1024
PHASE_NUMBER = r"\d{1,4}(?:\.\d{1,4}){0,3}"
SCOPE = r"phase-[0-9]{1,4}[a-z]?"
MILESTONE = r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}"
ROADMAP_STATUS = {
    "not_started", "context_approved", "tests_approved", "plan_approved",
    "implemented", "verified", "gaps_found", "complete",
}
UNKNOWN = ("unknown", "unknown")


def bounded_file(root, relative):
    path = root / relative
    if not path.is_relative_to(root) or path.resolve() != path or not stat.S_ISREG(path.stat().st_mode):
        raise ValueError("not a worktree file")
    with path.open("rb") as source:
        content = source.read(MAX_FILE + 1)
    if len(content) > MAX_FILE:
        raise ValueError("file exceeds lookup limit")
    return content


def unique_object(pairs):
    values = dict(pairs)
    if len(values) != len(pairs):
        raise ValueError("duplicate JSON key")
    return values


def git(cwd, *args):
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1")
    return subprocess.run(
        ["git", *args], cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        check=True, timeout=0.4,
    ).stdout


def frontmatter(content, fields):
    """Extract unambiguous flat fields from an existing workflow artifact."""
    header = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", content, re.S)
    values = {}
    if header:
        for key, value in re.findall(r"^([a-z_]+):[ \t]*(.*)$", header[1], re.M):
            if key in fields:
                if key in values:
                    raise ValueError("conflicting front matter")
                values[key] = value.strip().strip('"').strip("'")
    return values


def phase_number(value):
    if re.fullmatch(PHASE_NUMBER, value):
        major, *suffix = map(int, value.split("."))
        return ".".join([f"{major:02d}", *map(str, suffix)])
    return ""


def roadmap_facts(root, planning):
    # STATE.md owns the phase. Confirm it against the corresponding roadmap
    # block so a partial update or differently scoped state stays unknown.
    state = frontmatter(bounded_file(root, planning / "STATE.md").decode(),
                        {"current_phase", "phase_status", "phase_branch", "base_branch", "registered_branches"})
    phase = phase_number(state.get("current_phase", ""))
    status = state.get("phase_status", "")
    if phase in ("", "00") or status not in ROADMAP_STATUS:
        return UNKNOWN
    roadmap = bounded_file(root, planning / "ROADMAP.md").decode()
    sections = re.split(r"^## ", roadmap, flags=re.M)
    matches = []
    for block in sections[1:]:
        heading = re.match(rf"Phase ({PHASE_NUMBER}):[^\n]+", block)
        if heading and phase_number(heading[1]) == phase:
            matches.append(re.findall(r"^- \*\*Status:\*\*[ \t]*(\S+)[ \t]*$", block, re.M))
    if len(matches) != 1 or len(matches[0]) != 1 or matches[0][0].strip("`") != status:
        return UNKNOWN
    primary = state.get("phase_branch")
    if primary and primary != state.get("base_branch"):
        branches = json.loads(state.get("registered_branches", "{}"), object_pairs_hook=unique_object)
        allowed = branches.get(phase, [])
        if not isinstance(allowed, list):
            return UNKNOWN
        branch = git(root, "symbolic-ref", "--quiet", "--short", "HEAD").decode().strip()
        if branch not in [primary, *allowed]:
            return UNKNOWN
    return phase, status


def milestone_facts(root, planning):
    # The record/commit contract binds a numbered record to the phase named
    # by the commit that wrote it. An ancestor or free-form ruling is ambiguous.
    head = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
    if int(git(root, "cat-file", "-s", head)) > MAX_FILE:
        return UNKNOWN
    message = git(root, "cat-file", "commit", head).decode().partition("\n\n")[2]
    subject = re.match(rf"(?:feat|docs|fix|chore)\(({SCOPE})\): ", message)
    if not subject:
        return UNKNOWN
    scope = subject[1]
    prefix = re.escape((planning / "milestones").as_posix())
    pattern = rf"(?:Record: )?({prefix}/({MILESTONE})/[0-9]{{3}}-{scope}\.md)"
    matches = [match.groups() for line in message.splitlines()[1:] if (match := re.fullmatch(pattern, line))]
    if len(matches) != 1:
        return UNKNOWN
    name, milestone = matches[0]
    relative = Path(name)
    # An additional matching record written by this same commit is ambiguous.
    changed_scope = git(root, "diff-tree", "--diff-filter=A", "--root", "--no-commit-id", "--name-only",
                        "-r", head, "--",
                        f":(glob){planning / 'milestones'}/*/*-{scope}.md").decode().splitlines()
    if changed_scope != [name]:
        return UNKNOWN
    content = bounded_file(root, relative)
    if int(git(root, "cat-file", "-s", f"{head}:{name}")) != len(content):
        return UNKNOWN
    if git(root, "cat-file", "blob", f"{head}:{name}") != content:
        return UNKNOWN
    header = frontmatter(content.decode(), {"milestone", "station", "scope", "gate", "gates"})
    gate = "gate" if "gate" in header else "gates"
    if header != {"milestone": milestone, "station": scope, "scope": scope, gate: ""}:
        return UNKNOWN
    if git(root, "rev-parse", "--verify", "HEAD").decode().strip() != head:
        return UNKNOWN
    return scope, "recorded", milestone, head


def opt_in(root, harness, script):
    config = json.loads(bounded_file(root, ".devtools/workflow-routing.json"), object_pairs_hook=unique_object)
    if (set(config) != {"version", "workflow", "delivery"} or type(config["version"]) is not int
            or config["version"] != 1 or config["workflow"] not in ("phase", "milestone")
            or set(config["delivery"]) != {"codex", "claude"}
            or any(value not in ("disabled", "plugin", "sync") for value in config["delivery"].values())
            or config["delivery"][harness] == "disabled"):
        return None
    receipt = json.loads(bounded_file(root, LOCAL / "hooks.json"), object_pairs_hook=unique_object)
    if receipt.get("version") != 1:
        return None
    digest = hashlib.sha256(bounded_file(root, script)).hexdigest()
    for binding in (receipt.get("current"), receipt.get("previous")):
        if binding and binding["config"] == config and binding["sha256"] == digest and harness in binding["handlers"]:
            planning = Path(binding["planning_dir"])
            if not planning.is_absolute() and ".." not in planning.parts:
                return config["workflow"], planning
    return None


def event_root(event, script):
    if (not isinstance(event, dict) or event.get("hook_event_name") != EVENT
            or not isinstance(event.get("cwd"), str) or not isinstance(event.get("prompt"), str)):
        return None
    cwd = Path(event["cwd"])
    if not cwd.is_absolute():
        return None
    root = Path(os.fsdecode(git(cwd, "rev-parse", "--show-toplevel").rstrip(b"\n"))).resolve()
    return root if root / LOCAL / "prompt.py" == script else None


def context(event, harness, script):
    root = event_root(event, script)
    binding = opt_in(root, harness, script) if root else None
    if binding is None:
        return None
    workflow, planning = binding
    try:
        phase, gate, *record = (roadmap_facts if workflow == "phase" else milestone_facts)(root, planning)
    except LOOKUP_ERRORS:
        phase, gate = UNKNOWN
        record = []
    data = {"source": "dev-tools/workflow-routing", "workflow": workflow,
            "worktree": hashlib.sha256(os.fsencode(root)).hexdigest()[:16],
            "phase": phase, "gate": gate}
    if record:
        data["milestone"], data["revision"] = record
    return {"hookSpecificOutput": {"hookEventName": EVENT, "additionalContext": json.dumps(data)}}


LOOKUP_ERRORS = (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError, subprocess.SubprocessError)


def timeout(_signal, _frame):
    raise TimeoutError


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("codex", "claude"):
        return
    signal.signal(signal.SIGALRM, timeout)
    signal.setitimer(signal.ITIMER_REAL, 1.75)
    try:
        raw = sys.stdin.buffer.read(1024 * 1024 + 1)
        if len(raw) <= 1024 * 1024:
            result = context(json.loads(raw, object_pairs_hook=unique_object), sys.argv[1], Path(__file__).resolve())
            if result is not None:
                print(json.dumps(result))
    except LOOKUP_ERRORS:
        pass
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


if __name__ == "__main__":
    main()
