# dev-tools write-guard-v1
# dev-tools routing-providers-v1
"""Read worktree-bound context and guard supported native write requests."""

import hashlib
import json
import os
from pathlib import Path
import re
import signal
import stat
import subprocess
import sys
import tomllib


EVENT = "UserPromptSubmit"
GUARD = "PreToolUse"
TOOLS = {"codex": ("apply_patch",), "claude": ("Write", "Edit")}
LOCAL = Path(".devtools/workflow-routing")
MAX_FILE = 256 * 1024
MAX_ROADMAP_FILE = 2 * 1024 * 1024
PHASE_NUMBER = r"\d{1,4}(?:\.\d{1,4}){0,3}"
SCOPE = r"phase-[0-9]{1,4}[a-z]?"
MILESTONE = r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}"
FIELD_LINE = re.compile(r"^- \*\*(.+?):\*\*\s*(.*)$")
ROADMAP_STATUS = {
    "not_started", "context_approved", "tests_approved", "plan_approved",
    "implemented", "verified", "gaps_found", "complete",
}
UNKNOWN = ("unknown", "unknown")
SETTINGS_PATH = Path(".devtools/phase_tool.settings.json")
DEFAULT_BRANCH_PREFIX = "phase/"


def file_limit(path):
    return MAX_ROADMAP_FILE if Path(path).name == "ROADMAP.md" else MAX_FILE


def bounded_file(root, relative):
    path = root / relative
    if not path.is_relative_to(root) or path.resolve() != path or not stat.S_ISREG(path.stat().st_mode):
        raise ValueError("not a worktree file")
    limit = file_limit(relative)
    with path.open("rb") as source:
        content = source.read(limit + 1)
    if len(content) > limit:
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
        for key, value in re.findall(r"^([a-z_]+)[ \t]*:(.*)$", header[1], re.M):
            if key in fields:
                if key in values:
                    raise ValueError("conflicting front matter")
                # Keep quoted hashes in scalar values. Comments follow a complete scalar.
                value = value.removesuffix("\r")
                scalar = value.strip(" \t")
                if key in {"gate", "gates"} and scalar.startswith(("'", '"')):
                    # A quoted scalar is never a block mapping or a flow list.
                    # Keep its quotes so even an empty string stays distinct.
                    values[key] = scalar
                    continue
                single = re.fullmatch(r"'((?:[^']|'')*)'(?:[ \t]+#.*)?", scalar)
                if single:
                    scalar = single[1].replace("''", "'")
                    if key == "registered_branches":
                        # Require the entire quoted payload to decode as JSON.
                        scalar = json.dumps(scalar)
                elif key == "registered_branches":
                    # The branch decoder consumes its own JSON and trailing comment.
                    if not re.sub(r"[ \t]+#.*$", "", value).strip(" \t"):
                        scalar = ""
                elif scalar.startswith('"'):
                    quoted = re.fullmatch(r'"((?:[^"\\]|\\.)*)"(?:[ \t]+#.*)?', scalar)
                    if quoted:
                        scalar = json.loads('"' + quoted[1] + '"')
                elif key == "gates" and scalar.startswith("["):
                    # Only flat lists are supported. Preserve hashes within items.
                    # Match complete items so that an unquoted comment cannot
                    # consume the closing bracket or turn an empty list into a gate.
                    item = r""""(?:[^"\\]|\\.)+"|'(?:[^']|'')+'|[^\s,#\[\]'"]+(?:[ \t]+[^\s,#\[\]'"]+)*"""
                    if re.fullmatch(rf"\[\s*(?:{item})(?:\s*,\s*(?:{item}))*\s*,?\s*\](?:\s+#.*)?", scalar):
                        scalar = ""
                elif not scalar.startswith("'"):
                    # Retain the separator in "gate: # note" until stripping comments.
                    scalar = re.sub(r"[ \t]+#.*$", "", value).strip(" \t")
                values[key] = scalar
    return values


def phase_number(value):
    if re.fullmatch(PHASE_NUMBER, value):
        major, *suffix = map(int, value.split("."))
        return ".".join([f"{major:02d}", *map(str, suffix)])
    return ""


def branch_prefix(root, read):
    try:
        raw = read(root, SETTINGS_PATH)
    except FileNotFoundError:
        return DEFAULT_BRANCH_PREFIX
    except NotADirectoryError as error:
        raise ValueError("invalid phase_tool settings") from error
    settings = json.loads(raw.decode(), object_pairs_hook=unique_object)
    if not isinstance(settings, dict):
        raise ValueError("invalid phase_tool settings")
    prefix = settings.get("branch_prefix", DEFAULT_BRANCH_PREFIX)
    if not isinstance(prefix, str) or not prefix:
        raise ValueError("invalid branch_prefix")
    try:
        git(root, "check-ref-format", "--branch", f"{prefix}01-a")
    except (subprocess.CalledProcessError, ValueError) as error:
        raise ValueError("invalid branch_prefix") from error
    return prefix


def phase_branch_owner(branch, prefix):
    if not branch.startswith(prefix):
        return None
    head, sep, slug = branch.removeprefix(prefix).partition("-")
    if not sep or not slug:
        return None
    if not all(("a" <= ch <= "z") or ("0" <= ch <= "9") or ch == "-" for ch in slug):
        return None
    parts = head.split(".")
    if not (1 <= len(parts) <= 4) or len(parts[0]) < 2:
        return None
    if not all(part.isdecimal() for part in parts):
        return None
    return head


def phase_registrations(state, phase, prefix):
    raw = state.get("registered_branches")
    text = "" if raw is None else raw.strip()
    if not text:
        branches = {}
    else:
        branches, end = json.JSONDecoder(object_pairs_hook=unique_object).raw_decode(text)
        if not re.fullmatch(r"(?:\s+#.*)?", text[end:]):
            raise ValueError("invalid registered_branches")
        if isinstance(branches, str):
            branches = json.loads(branches, object_pairs_hook=unique_object)
        if branches is None or branches == []:
            branches = {}
        elif (
            not isinstance(branches, dict)
            or not all(
                isinstance(names, list) and all(isinstance(name, str) and name for name in names)
                for names in branches.values()
            )
        ):
            raise ValueError("invalid registered_branches")
    primary = state.get("phase_branch")
    if primary:
        owner = phase_branch_owner(primary, prefix) or phase
        if primary not in branches.setdefault(owner, []):
            branches[owner].append(primary)
    return branches


def roadmap_facts(root, planning, read=bounded_file, *, check_branch=True):
    # STATE.md owns the phase. Confirm it against the corresponding roadmap
    # block so a partial update or differently scoped state stays unknown.
    state = frontmatter(read(root, planning / "STATE.md").decode(),
                        {"current_phase", "phase_status", "phase_branch", "base_branch", "registered_branches"})
    phase = phase_number(state.get("current_phase", ""))
    status = state.get("phase_status", "")
    if phase in ("", "00") or status not in ROADMAP_STATUS:
        return UNKNOWN
    roadmap = read(root, planning / "ROADMAP.md").decode().replace("\r\n", "\n")
    sections = re.split(r"^## ", roadmap, flags=re.M)
    matches = []
    for block in sections[1:]:
        heading = re.match(rf"Phase ({PHASE_NUMBER}):[^\n]+", block)
        if heading and phase_number(heading[1]) == phase:
            statuses = []
            for line in block.splitlines():
                field = FIELD_LINE.match(line)
                if field and re.sub(r"\s*\(.*\)$", "", field.group(1)).strip() == "Status":
                    statuses.append(field.group(2).strip())
            matches.append(statuses)
    if (
        len(matches) != 1
        or len(matches[0]) != 1
        or not re.fullmatch(r"\S+", matches[0][0])
        or matches[0][0].strip("`") != status
    ):
        return UNKNOWN
    if check_branch:
        try:
            prefix = branch_prefix(root, read)
            branches = phase_registrations(state, phase, prefix)
        except ValueError:
            return UNKNOWN
        if branches:
            try:
                branch = git(root, "symbolic-ref", "--quiet", "--short", "HEAD").decode().removesuffix("\n")
            except subprocess.CalledProcessError as error:
                if error.returncode == 1:  # Detached HEAD has no branch-scoped authority.
                    return UNKNOWN
                raise
            if branch not in branches.get(phase, []):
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


def provider_active(root, harness, config):
    """Recheck project enablement locally, without loading a plugin or executing project code."""
    if config["delivery"][harness] == "sync":
        return True
    flags = {}
    if harness == "claude":
        for name in (".claude/settings.json", ".claude/settings.local.json"):
            try:
                body = bounded_file(root, name)
            except FileNotFoundError:
                continue
            entries = json.loads(body, object_pairs_hook=unique_object).get("enabledPlugins", {})
            if not isinstance(entries, dict):
                return False
            flags.update(entries)
    else:
        try:
            body = bounded_file(root, ".codex/config.toml")
        except FileNotFoundError:
            body = b""
        entries = tomllib.loads(body.decode()).get("plugins", {})
        if not isinstance(entries, dict):
            return False
        flags = {key: row.get("enabled") if isinstance(row, dict) else None for key, row in entries.items()}
    selected = {}
    for workflow, provider in (("phase", "dvtp"), ("milestone", "dvtm")):
        current, legacy = f"{provider}@dvt", f"dvt-{workflow}@dvt"
        if current in flags and legacy in flags and flags[legacy] is not False:
            return False
        if current in flags or legacy in flags:
            value = flags.get(current, flags.get(legacy))
            if type(value) is not bool:
                return False
            selected[provider] = value
    bound = config.get("providers", {}).get(harness)
    if not bound:
        # Preserve the original owner, but keep ambiguous unbound installs inert.
        if sum(selected.values()) > 1:
            return False
        bound = "dvtp" if config["workflow"] == "phase" else "dvtm"
    # Project flags are partial. A different enabled plugin cannot silence the owner.
    return selected.get(bound) is not False


def opt_in(root, harness, script, guard=False):
    if script != root / LOCAL / "prompt.py":
        return None
    try:
        config = json.loads(bounded_file(root, ".devtools/workflow-routing.json"), object_pairs_hook=unique_object)
    except FileNotFoundError:
        return None
    providers = config.get("providers", {})
    if (set(config) - {"write_guard", "providers"} != {"version", "workflow", "delivery"}
            or ("write_guard" in config and config["write_guard"] is not True)
            or (guard and config.get("write_guard") is not True)
            or type(config["version"]) is not int
            or config["version"] != 1 or config["workflow"] not in ("phase", "milestone")
            or set(config["delivery"]) != {"codex", "claude"}
            or any(value not in ("disabled", "plugin", "sync") for value in config["delivery"].values())
            or config["delivery"][harness] == "disabled"
            or not isinstance(providers, dict)
            or any(config["delivery"].get(client) != "plugin" or name not in ("dvtp", "dvtm")
                   for client, name in providers.items())
            or not provider_active(root, harness, config)):
        return None
    try:
        receipt = json.loads(bounded_file(root, LOCAL / "hooks.json"), object_pairs_hook=unique_object)
    except FileNotFoundError:
        return None
    if (type(receipt.get("version")) is not int or receipt["version"] != 1
            or not isinstance(receipt.get("current"), dict)):
        return None
    digest = hashlib.sha256(bounded_file(root, script)).hexdigest()
    for binding in (receipt.get("current"), receipt.get("previous")):
        key = "guards" if guard else "handlers"
        if (binding and binding["config"] == config and binding["sha256"] == digest
                and harness in binding["handlers"] and harness in binding.get(key, {})):
            planning = Path(binding["planning_dir"])
            if not planning.is_absolute() and ".." not in planning.parts:
                return config["workflow"], planning
    return None


def event_root(event, script, name=EVENT):
    if (not isinstance(event, dict) or event.get("hook_event_name") != name
            or not isinstance(event.get("cwd"), str)
            or (name == EVENT and not isinstance(event.get("prompt"), str))):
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


def commit_file(root, revision, path):
    """Read bounded regular blob bytes from a Git revision."""
    entry = git(root, "ls-tree", "-z", revision, "--", f":(literal){path.as_posix()}")
    if not entry:
        raise FileNotFoundError(path)
    if not entry.startswith((b"100644 blob ", b"100755 blob ")) or entry.count(b"\0") != 1:
        raise ValueError("expected a committed regular file")
    object_id = entry.split()[2].decode("ascii")
    if int(git(root, "cat-file", "-s", object_id)) > file_limit(path):
        raise ValueError("committed file exceeds lookup limit")
    return git(root, "cat-file", "blob", object_id)


def plan_approval_revision(root, planning, head, phase):
    """Find the start of the current approval, ignoring metadata and later lifecycle updates."""
    path = planning / "STATE.md"
    # Limit history reads on the synchronous hook. Never use a truncated
    # history as evidence that a plan was approved at its oldest revision.
    history = git(root, "log", "--first-parent", "--diff-merges=first-parent", "--root",
                  "--format=%H", "--no-patch", "--max-count=17", "--no-textconv", "-G", "^(current_phase|phase_status):",
                  head, "--", f":(literal){path.as_posix()}").decode().splitlines()
    approval = None
    for index, revision in enumerate(history):
        if index == 16:
            return None
        fields = frontmatter(commit_file(root, revision, path).decode(), {"current_phase", "phase_status"})
        if phase_number(fields.get("current_phase", "")) != phase:
            break
        status = fields.get("phase_status")
        if status == "plan_approved":
            approval = revision
        elif approval or status not in {"implemented", "verified", "complete"}:
            break
    else:
        if git(root, "rev-parse", "--is-shallow-repository").strip() == b"true":
            return None
    if not approval:
        return None

    def at_approval(checkout, relative):
        return commit_file(checkout, approval, relative)

    # The current branch was checked at HEAD. A secondary branch may have
    # been registered after the plan was approved on the primary branch.
    if roadmap_facts(root, planning, at_approval, check_branch=False) != (phase, "plan_approved"):
        return None
    return approval


def roadmap_gate(root, planning, head):
    """Bind a roadmap plan gate to the status revision, branch and plan bytes."""
    def committed(checkout, path):
        return commit_file(checkout, head, path)

    try:
        phase, status = roadmap_facts(root, planning, committed)
    except (FileNotFoundError, ValueError):
        return None
    if phase == "unknown":
        return None
    phase_dir = planning / "phases"
    plan_name = re.compile(rf"{re.escape(phase)}-[0-9]{{2}}-PLAN\.md")
    planning_files = {planning / name for name in ("STATE.md", "ROADMAP.md", "DECISIONS.md")}
    message = f"roadmap phase {phase} needs committed plan approval for this branch and plan"
    if status not in {"plan_approved", "implemented", "verified", "complete"}:
        return message, planning_files, phase
    try:
        state_path, roadmap_path = planning / "STATE.md", planning / "ROADMAP.md"
        state = frontmatter(committed(root, state_path).decode(), {"phase_branch", "base_branch", "dedup_plan_sets"})
        # roadmap_facts already checked primary and registered branches.
        if not state.get("phase_branch"):
            return message, planning_files, phase
        pointers = json.loads(state.get("dedup_plan_sets", "{}"), object_pairs_hook=unique_object)
        if not isinstance(pointers, dict):
            return message, planning_files, phase
        # A relock can reapprove an amended plan within a single commit.
        approval = head if phase in pointers else plan_approval_revision(root, planning, head, phase)
        if not approval:
            return message, planning_files, phase
        state_revision = git(root, "log", "-1", "--format=%H", head, "--",
                             f":(literal){state_path.as_posix()}").decode().strip()
        # Check the entire plan inventory, including ignored and untracked additions.
        paths = {path.relative_to(root)
                 for path in (root / phase_dir).glob(f"{phase}-*/{phase}-[0-9][0-9]-PLAN.md")}
        inventory = git(root, "ls-tree", "-r", "--name-only", "-z", approval, "--",
                        f":(literal){phase_dir.as_posix()}")
        locked = {path for raw in inventory.split(b"\0") if raw
                  and len((path := Path(os.fsdecode(raw))).relative_to(phase_dir).parts) == 2
                  and path.parent.name.startswith(f"{phase}-") and plan_name.fullmatch(path.name)}
        if (not paths or len({path.parent for path in paths}) != 1 or paths != locked
                or any(bounded_file(root, path) != committed(root, path) for path in (state_path, roadmap_path))
                or committed(root, roadmap_path) != commit_file(root, state_revision, roadmap_path)):
            return message, planning_files, phase
        files = {}
        for path in paths:
            body = committed(root, path)
            if bounded_file(root, path) != body or (approval != head and body != commit_file(root, approval, path)):
                return message, planning_files, phase
            files[path.name] = hashlib.sha256(body).hexdigest()
        if phase in pointers:
            digest = hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()
            if pointers[phase] != digest:
                return message, planning_files, phase
            manifest = next(iter(paths)).parent / f"{phase}-EVIDENCE" / "dedup" / "plan-sets" / f"{digest}.json"
            raw = committed(root, manifest)
            if (bounded_file(root, manifest) != raw or json.loads(raw, object_pairs_hook=unique_object)
                    != {"version": 1, "phase": phase, "files": files}):
                return message, planning_files, phase
    except LOOKUP_ERRORS:
        return message, planning_files, phase
    return "", planning_files, phase


def milestone_gate(root, planning, head):
    """Recognize the existing revision-scoped delegated spec gate convention."""
    subject = git(root, "show", "-s", "--format=%s", head).decode().strip()
    scope = re.match(r"docs\((phase-[1-9][0-9]{0,3}[a-z]?)\): ", subject)
    if not scope:
        return None
    phase = scope[1].removeprefix("phase-")
    prefix = planning / "milestones"
    changed = git(root, "diff-tree", "--root", "--no-commit-id", "--name-only", "-r", "-z", head, "--",
                  f":(glob){prefix}/*/notes/phase-{phase}-spec.md",
                  f":(glob){prefix}/*/notes/auto-intake.md")
    directories = {Path(os.fsdecode(name)).parent for name in changed.split(b"\0") if name}
    if len(directories) != 1:
        return None
    directory, = directories
    if not re.fullmatch(MILESTONE, directory.parent.name):
        return None
    spec, intake = directory / f"phase-{phase}-spec.md", directory / "auto-intake.md"
    planning_files = {spec, intake}
    message = f"milestone phase-{phase} needs revision-bound spec approval in auto-intake.md"
    try:
        body = commit_file(root, head, spec)
        ruling = commit_file(root, head, intake)
        if (bounded_file(root, spec) == body and bounded_file(root, intake) == ruling
                and os.fsencode(intake) in changed.split(b"\0")):
            text = ruling.decode().replace("\r\n", "\n")
            headings = list(re.finditer(r"(?m)^## (.*)$", text))
            matches = [match for match in headings
                       if match[1].rstrip() == f"Phase {phase} delegated approval"]
            if len(matches) == 1:
                digest = hashlib.sha256(body).hexdigest()
                pattern = (rf"(?:(?:[A-Z][a-z]+ [0-9]{{1,2}}, [0-9]{{4}}|[0-9]{{4}}-[0-9]{{2}}-[0-9]{{2}})\. )?"
                           rf"Under (?:the owner's [^\n]*? and )?(?:auto=true|`auto=true`), "
                           rf"approve phase {phase} spec SHA-256 (?:{digest}|`{digest}`)(?:[ .].*)?")
                start = matches[0].end()
                body_start = re.match(r"(?:[ \t]*\n)*", text[start:]).end() + start
                paragraph = re.split(r"\n(?:[ \t]*\n|## )", text[body_start:], maxsplit=1)[0]
                lines = paragraph.splitlines()
                if re.fullmatch(pattern, " ".join(line.strip() for line in lines)):
                    diff = git(root, "show", "--format=", "--no-ext-diff", "--no-textconv",
                               "--unified=0", head, "--", f":(literal){intake.as_posix()}")
                    # Bind added lines by their position in the new blob. A quotation
                    # elsewhere cannot renew an unchanged delegated approval.
                    first = text.count("\n", 0, body_start) + 1
                    for hunk in re.finditer(rb"(?m)^@@ -[0-9,]+ \+([0-9]+)(?:,([0-9]+))? @@", diff):
                        offset, size = int(hunk[1]), int(hunk[2] or 1)
                        if offset <= first and first + len(lines) <= offset + size:
                            return "", planning_files, None
    except LOOKUP_ERRORS:
        pass
    return message, planning_files, None


def patch_targets(command):
    """Validate the full native patch structure before accepting any target."""
    if not isinstance(command, str) or any(ch in command for ch in ("\0", "\r")):
        raise ValueError("invalid patch")
    lines = command.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if len(lines) < 3 or lines[0] != "*** Begin Patch" or lines[-1] != "*** End Patch":
        raise ValueError("invalid patch envelope")
    paths, kind, hunks, edits, moved = [], None, False, False, False
    for line in lines[1:-1]:
        header = re.fullmatch(r"\*\*\* (Add|Delete|Update) File: (.+)", line)
        if header:
            if kind == "Update" and not (edits or moved):
                raise ValueError("empty update")
            kind = header[1]
            paths.append(header[2])
            hunks = edits = moved = False
        elif kind == "Update" and not hunks and line.startswith("*** Move to: ") and not moved:
            paths.append(line.removeprefix("*** Move to: "))
            moved = True
        elif kind == "Update" and (line == "@@" or line.startswith("@@ ")):
            hunks = True
        elif kind == "Update" and hunks and (line[:1] in (" ", "+", "-") or line == "*** End of File"):
            edits = True
        elif kind != "Add" or not line.startswith("+"):
            raise ValueError("invalid patch body")
    if not paths or (kind == "Update" and not (edits or moved)):
        raise ValueError("missing patch target or update")
    return paths


def native_targets(root, event, harness):
    inputs = event["tool_input"]
    if not isinstance(inputs, dict):
        raise ValueError("missing native tool input")
    cwd = Path(event["cwd"]).resolve()
    if harness == "codex":
        if set(inputs) != {"command"} or cwd != root:
            raise ValueError("unbound patch workdir")
        names = patch_targets(inputs["command"])
    else:
        names = [inputs["file_path"]]
    targets = []
    for name in names:
        if (not isinstance(name, str) or not name or name != name.strip()
                or any(ord(char) < 32 for char in name)):
            raise ValueError("invalid destination")
        path = cwd / name
        # Normalize only the logical checkout prefix, never a link inside it.
        if not path.is_relative_to(root) and ".." not in path.parts:
            for prefix in reversed(path.parents):
                if prefix.resolve() == root:
                    path = root / path.relative_to(prefix)
                    break
        if (".." in path.parts or not path.is_relative_to(root) or path == root
                or path.resolve() != path or any(part.is_symlink() for part in (path, *path.parents)
                                                 if part.is_relative_to(root) and part != root)):
            raise ValueError("destination is outside the regular worktree")
        relative = path.relative_to(root)
        if ".git" in {part.casefold() for part in relative.parts}:
            raise ValueError("Git metadata destination")
        if path.exists() and (not path.is_file() or path.stat().st_nlink != 1):
            raise ValueError("destination is not a single regular file")
        targets.append(relative)
    return targets


def write_guard(event, harness, script):
    if not isinstance(event, dict) or event.get("tool_name") not in TOOLS[harness]:
        return None
    root = event_root(event, script, GUARD)
    binding = opt_in(root, harness, script, guard=True) if root else None
    if binding is None:
        return None
    workflow, planning = binding
    try:
        head = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
    except subprocess.CalledProcessError:
        # An unborn branch has no committed phase evidence.
        if not git(root, "for-each-ref", "--count=1", "--format=%(refname)", "refs/heads"):
            return None
        raise
    result = (roadmap_gate if workflow == "phase" else milestone_gate)(root, planning, head)
    if result is None:
        return None
    reason, planning_files, roadmap_phase = result
    if git(root, "rev-parse", "--verify", "HEAD").decode().strip() != head:
        reason = "approval revision changed during the write check; retry"
    if not reason:
        return None
    try:
        targets = native_targets(root, event, harness)
        def planning_target(path):
            if path in planning_files:
                return True
            if roadmap_phase is None or not path.is_relative_to(planning / "phases"):
                return False
            parts = path.relative_to(planning / "phases").parts
            return (len(parts) == 2 and parts[0].startswith(f"{roadmap_phase}-")
                    and re.fullmatch(rf"{re.escape(roadmap_phase)}-[\w.-]+\.md", parts[1]) is not None)

        if all(planning_target(path) for path in targets):
            return None
    except LOOKUP_ERRORS:
        reason = "cannot verify every write destination while " + reason
    return {"hookSpecificOutput": {"hookEventName": GUARD, "permissionDecision": "deny",
                                   "permissionDecisionReason": "dev-tools: " + reason}}


LOOKUP_ERRORS = (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError, subprocess.SubprocessError)


def timeout(_signal, _frame):
    raise TimeoutError


def main():
    if len(sys.argv) not in (2, 4) or sys.argv[1] not in TOOLS:
        return 1
    guarding = len(sys.argv) == 4
    script = Path(__file__).resolve()
    signal.signal(signal.SIGALRM, timeout)
    signal.setitimer(signal.ITIMER_REAL, 1.75)
    try:
        if guarding and (sys.argv[2] != "--guard" or hashlib.sha256(script.read_bytes()).hexdigest() != sys.argv[3]):
            raise ValueError("guard definition does not match companion")
        raw = sys.stdin.buffer.read(1024 * 1024 + 1)
        if len(raw) > 1024 * 1024:
            if guarding:
                print("dev-tools: write guard input exceeds 1 MiB", file=sys.stderr)
            return int(guarding)
        event = json.loads(raw, object_pairs_hook=unique_object)
        # The dedicated command cannot be mistaken for the prompt handler.
        callback = write_guard if guarding else context
        result = callback(event, sys.argv[1], script)
        if result is not None:
            print(json.dumps(result))
        return 0
    except LOOKUP_ERRORS:
        if guarding:
            print("dev-tools: write guard could not verify its inputs", file=sys.stderr)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    return int(guarding)


if __name__ == "__main__":
    sys.exit(main())
