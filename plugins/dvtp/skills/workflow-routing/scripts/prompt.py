# dev-tools write-guard-v1
# dev-tools routing-providers-v1
"""Read worktree-bound context and guard supported native write requests."""

from collections import namedtuple
from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import re
import selectors
import signal
import stat
import subprocess
import sys
import time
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


def git_environment():
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1")
    return env


def git(cwd, *args):
    return subprocess.run(
        ["git", *args], cwd=cwd, env=git_environment(), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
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


# Completion is historical display data. Its Git reads have a shared budget
# separate from the HEAD-only phase reader and the write guard.
class _CloseBudget:
    def __init__(self):
        remaining, _ = signal.getitimer(signal.ITIMER_REAL)
        self.deadline = time.monotonic() + min(1.6, remaining - 0.1 if remaining else 1.6)
        self.remaining = 8 * 1024 * 1024

    def charge(self, size):
        self.remaining -= size
        if self.remaining < 0 or time.monotonic() >= self.deadline:
            raise ValueError("close lookup budget exhausted")

    def chunks(self, root, args, request=b""):
        self.charge(0)
        end = min(self.deadline, time.monotonic() + 0.4)
        cmd = ["git", "--literal-pathspecs", "-c", "core.fsmonitor=false",
               "-c", "core.commitGraph=false", *args]
        env = git_environment()
        env["GIT_GRAFT_FILE"] = os.devnull
        with subprocess.Popen(cmd, cwd=root, env=env,
                              stdin=subprocess.PIPE if request else subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as child:
            try:
                with selectors.DefaultSelector() as ready:
                    ready.register(child.stdout, selectors.EVENT_READ)
                    if request:
                        os.set_blocking(child.stdin.fileno(), False)
                        ready.register(child.stdin, selectors.EVENT_WRITE)
                    while ready.get_map():
                        left = end - time.monotonic()
                        if left <= 0:
                            raise TimeoutError
                        for key, _ in ready.select(left):
                            if key.fileobj is child.stdin:
                                n = os.write(key.fd, request[:4096])
                                request = request[n:]
                                if not request:
                                    ready.unregister(key.fd)
                                    child.stdin.close()
                            else:
                                chunk = os.read(key.fd, min(65536, self.remaining + 1))
                                self.charge(len(chunk))
                                if chunk:
                                    yield chunk
                                else:
                                    ready.unregister(key.fd)
                if child.wait(timeout=max(0, end - time.monotonic())):
                    raise ValueError("incomplete Git observation")
            finally:
                if child.poll() is None:
                    child.kill()

    def git(self, root, *args, request=b""):
        with closing(self.chunks(root, args, request)) as chunks:
            return b"".join(chunks)


def _close_tokens(chunks):
    """Split a streamed Git result at NULs, retaining raw path bytes."""
    pending = bytearray()
    for chunk in chunks:
        fields = chunk.split(b"\0")
        pending.extend(fields[0])
        if len(fields) > 1:
            yield bytes(pending)
            yield from fields[1:-1]
            pending = bytearray(fields[-1])
    if pending:
        raise ValueError("truncated Git field")


_CloseEdge = namedtuple("_CloseEdge", "revision parent changes")
_CloseCandidate = namedtuple("_CloseCandidate", "edge path corrections later_paths")
_FileEntry = namedtuple("_FileEntry", "mode oid")
_OID = rb"(?:[0-9a-f]{40}|[0-9a-f]{64})"
_REGULAR = {b"100644", b"100755"}


def _close_edges(root, head, budget):
    """Read the unfiltered first-parent walk, explicitly joining each edge."""
    args = ["log", "--first-parent", "--max-count=512", "--raw", "-r", "-z", "--no-abbrev",
            "--format=C%H %P", "--no-decorate", "--no-notes", "--no-color", "--no-relative", "--no-show-signature",
            "--no-ext-diff", "--no-textconv", "--ignore-submodules=none", "-M", "-l0", head, "--"]
    expected = head.encode("ascii")
    edge = None
    with closing(budget.chunks(root, args)) as chunks:
        tokens = iter(_close_tokens(chunks))
        for token in tokens:
            if not token:
                continue
            if token.startswith(b"C"):
                revision, _, parents = token[1:].partition(b" ")
                if revision != expected:
                    raise ValueError("disconnected first-parent history")
                if edge:
                    yield edge
                if not re.fullmatch(_OID, parents):
                    raise ValueError("close interval requires a single real parent")
                expected = parents
                edge = _CloseEdge(revision.decode(), parents.decode(), {})
                continue
            metadata = token.removeprefix(b"\n").split(b" ")
            if edge is None or len(metadata) != 5 or not metadata[0].startswith(b":"):
                raise ValueError("invalid raw diff")
            _, mode, _, oid, status = metadata
            for _ in range(2 if status.startswith((b"R", b"C")) else 1):
                raw = next(tokens, None)
                if not raw:
                    raise ValueError("missing path in raw diff")
                path = Path(os.fsdecode(raw))
                if path in edge.changes:
                    raise ValueError("ambiguous edge")
                edge.changes[path] = (status, _FileEntry(mode, oid))
        if edge:
            yield edge


def _close_history(root, planning, *, head, budget):
    shallow, common_dir = budget.git(root, "rev-parse", "--is-shallow-repository",
                                     "--git-common-dir").removesuffix(b"\n").split(b"\n")
    if (shallow != b"false" or not common_dir
            or os.path.lexists(root / os.fsdecode(common_dir) / "info" / "grafts")):
        return None
    subtree = planning / "milestones"
    later_paths = set()
    corrections = []
    with closing(_close_edges(root, head, budget)) as edges:
        for edge in edges:
            budget.charge(0)
            events = [path for path in edge.changes if path.is_relative_to(subtree)]
            if events:
                records = [path for path in events if path.parent.parent == subtree
                           and re.fullmatch(MILESTONE, path.parent.name)
                           and re.fullmatch(r"[0-9]{3}-close(?:-records)?\.md", path.name)]
                if len(records) != 1:
                    return None
                path, = records
                status, entry = edge.changes[path]
                if status != b"A" or entry.mode not in _REGULAR:
                    return None
                if path.name.endswith("-close.md"):
                    return _CloseCandidate(edge, path, list(reversed(corrections)), later_paths)
                if len(edge.changes) != 1:
                    return None
                corrections.append((edge.revision, path, entry))
            later_paths.update(edge.changes)
    return None


def _close_tree(root, revision, paths, budget):
    raw = budget.git(root, "ls-tree", "-r", "-z", "--full-tree", revision, "--", *map(str, paths))
    entries = {}
    for row in raw.split(b"\0")[:-1]:
        header, name = row.split(b"\t", 1)
        mode, kind, oid = header.split()
        if mode not in _REGULAR or kind != b"blob" or not re.fullmatch(_OID, oid):
            raise ValueError("ambiguous or nonregular evidence tree")
        entries[Path(os.fsdecode(name))] = _FileEntry(mode, oid)
    return entries


def _close_objects(root, ids, kind, budget):
    """Preflight object sizes and types before asking for the batch payload."""
    ids = list(dict.fromkeys(ids))
    if not ids:
        return {}
    request = b"".join(oid + b"\n" for oid in ids)
    rows = budget.git(root, "cat-file", "--batch-check", request=request).splitlines()
    if len(rows) != len(ids):
        raise ValueError("incomplete object inventory")
    sizes = []
    for row, oid in zip(rows, ids):
        actual, obj_type, size = row.split()
        if actual != oid or obj_type != kind or not size.isdigit() or int(size) > MAX_FILE:
            raise ValueError("unsupported evidence object")
        sizes.append(int(size))
    if sum(sizes) + sum(len(row) + 2 for row in rows) > budget.remaining:
        raise ValueError("oversized evidence batch")
    raw = budget.git(root, "cat-file", "--batch", request=request)
    offset = 0
    objects = {}
    for oid, size, row in zip(ids, sizes, rows):
        if not raw.startswith(row + b"\n", offset):
            raise ValueError("object identity changed")
        offset += len(row) + 1
        objects[oid] = raw[offset:offset + size]
        offset += size
        if raw[offset:offset + 1] != b"\n":
            raise ValueError("truncated object")
        offset += 1
    if offset != len(raw):
        raise ValueError("unexpected batch result")
    return objects


def _close_scalar(value):
    if value.startswith('"'):
        scalar, end = json.JSONDecoder().raw_decode(value)
        if not isinstance(scalar, str) or not re.fullmatch(r"(?: +#.*)?", value[end:]):
            raise ValueError("invalid quoted field")
        return scalar
    if value.startswith("'"):
        match = re.fullmatch(r"'((?:''|[^'])*)'(?: +#.*)?", value)
        if not match:
            raise ValueError("invalid quoted field")
        return match[1].replace("''", "'")
    value = re.split(r" +#", value, 1)[0]
    if not value or value[0] in "&*!|>{[#" or ": " in value:
        raise ValueError("unsupported plain scalar")
    return value


def _close_record(raw, path, scope):
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    header, sep, body = text.partition("\n---\n")
    if not sep or not header.startswith("---\n") or not body.strip():
        raise ValueError("incomplete close record")
    fields = {}
    blocks = {"gate", "gates", "evidence"}
    section = None
    lines = header.split("\n")[1:]
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        i += 1
        if not line or line.lstrip().startswith("#"):
            continue
        field = re.fullmatch(r"( *)(- )?([A-Za-z_][A-Za-z0-9_.-]*):(?: +(.+))?", line)
        if not field:
            raise ValueError("unsupported record mapping")
        indent, item, key, value = field.groups()
        if not indent:
            if item or key in fields:
                raise ValueError("duplicate or misplaced record field")
            section = key
            if key in blocks:
                if value and not value.startswith("#"):
                    raise ValueError("expected block")
                fields[key] = [{}] if key == "gate" else []
                continue
            row = fields
        else:
            listed = section in ("gates", "evidence")
            if (section not in blocks or (item and not listed)
                    or len(indent) != (4 if listed and not item else 2)):
                raise ValueError("invalid mapping indentation")
            if item:
                fields[section].append({})
            if not fields[section]:
                raise ValueError("missing list item")
            row = fields[section][-1]
        if not value or key in row:
            raise ValueError("missing or duplicate value")
        if key in ("note", "output") and re.fullmatch(r"[>|][+-]?(?: +#.*)?", value):
            start = i
            prefix = indent + ("    " if item else "  ")
            while i < len(lines) and (not lines[i].strip() or lines[i].startswith(prefix)):
                i += 1
            value = "\n".join(lines[start:i]).strip()
            if not value:
                raise ValueError("empty block scalar")
        else:
            scalar = _close_scalar(value)
            if key == "exit" and scalar != "n/a -- ruling" and not re.fullmatch(r"0(?: +#.*)?", value):
                raise ValueError("unsuccessful or malformed gate exit")
            value = scalar
        row[key] = value
    gate_key = "gate" if "gate" in fields else "gates"
    if (set(fields) != {"milestone", "station", "scope", "skill", "date", "evidence", gate_key}
            or fields["milestone"] != path.parent.name or fields["station"] != scope
            or fields["scope"] != scope or not fields["skill"].strip() or not fields["date"].strip()):
        raise ValueError("unexpected record fields or identity")
    citations = {}
    for pair in fields["evidence"]:
        if set(pair) != {"path", "sha256"} or not re.fullmatch(r"[0-9a-f]{64}", pair["sha256"]):
            raise ValueError("invalid evidence pair")
        name = pair["path"]
        cited = Path(name)
        if (not cited.parts or cited.as_posix() != name or cited.is_absolute() or ".." in cited.parts
                or any(part.casefold() == ".git" for part in cited.parts)
                or any(ord(c) < 32 or ord(c) == 127 for c in name) or cited in citations):
            raise ValueError("invalid or duplicate evidence path")
        citations[cited] = pair["sha256"]
    gates = []
    for row in fields[gate_key]:
        if not {"command", "exit"} <= row.keys() <= {"command", "exit", "output", "note"}:
            raise ValueError("invalid gate fields")
        command = row["command"]
        if not command.strip() or any(ord(c) < 32 for c in command):
            raise ValueError("invalid command")
        gates.append((command, row["exit"]))
    return gates, citations


def _close_message(raw, path, scope, planning):
    _, sep, message = raw.partition(b"\n\n")
    lines = message.decode().rstrip("\n").split("\n")
    types = "docs" if scope == "close-records" else "(?:feat|docs|fix|chore)"
    if not sep or not re.fullmatch(rf"{types}\({scope}\): \S.*", lines[0]):
        raise ValueError("record subject disagrees with scope")
    prefix = re.escape((planning / "milestones").as_posix())
    trailer = re.compile(rf"{prefix}/[^/]+/[0-9]{{3}}-[^/]+\.md")
    references = [line for line in lines[1:]
                  if line.lstrip().lower().startswith("record:") or trailer.fullmatch(line.strip())]
    allowed = {"Record: " + path.as_posix()}
    if scope == "close":
        allowed.add(path.as_posix())
    if len(references) != 1 or references[0] not in allowed:
        raise ValueError("missing or conflicting record reference")


def _native_path(path):
    name = path.name.casefold()
    return (name.startswith(("close-ruling.", "close-delegation.", "close-decision."))
            or re.search(r"(?:^|[-_.])(?:verification|attestation|sweep|decision)(?:[-_.]|$)", name)
            or re.fullmatch(r"phase-[0-9]+[a-z]?-(?:approval|ruling|delegation)\..+", name))


def _structured_decision(value):
    if isinstance(value, list):
        return any(_structured_decision(item) for item in value)
    if isinstance(value, dict):
        return (bool({"decision", "sweep", "attestation", "question_sweep"} & value.keys())
                or any(_structured_decision(item) for item in value.values()))
    return False


def _native_text(path, raw):
    if path.suffix.lower() == ".json" or raw.lstrip().startswith(b"{"):
        return _structured_decision(json.loads(raw, object_pairs_hook=unique_object))
    text = raw.decode("utf-8-sig")
    fence = ""
    for line in re.split(r"\r\n?|\n", text):
        marker = line.lstrip(" ")
        fence_indent = len(line) - len(marker) <= 3
        if fence:
            if fence_indent and marker.startswith(fence) and not marker.rstrip().strip(fence[0]):
                fence = ""
            continue
        if fence_indent and (opening := re.match(r"(?:`{3,}|~{3,})", marker)):
            fence = opening[0]
            if fence[0] == "`" and fence[0] in marker[opening.end():]:
                raise ValueError("ambiguous declaration fence")
            continue
        if (re.search(r"dvt-(?:close|obligation|mvp|plan-review|decision|sweep)", line, re.I)
                or re.search(r"(?:^|[/\s(])(?:verification\.json|attestation\.json|close-ruling\.md|"
                             r"close-delegation\.md|(?:question|close)-sweep\.[\w.-]+)\b", line, re.I)
                or re.search(r'"(?:sweep|question_sweep|decision|attestation)"\s*:', line, re.I)
                or re.match(r"(?:sweep|question_sweep)\s*:", marker, re.I)):
            return True
    if fence:
        raise ValueError("incomplete declaration scan")
    return False


def _ordinary_gate(command, status):
    return status == "0" and not re.match(r"\s*ruling\s*:", command, re.I)


def _close_evidence(root, planning, candidate, *, budget):
    edge, path, corrections, later_paths = candidate
    directory = path.parent
    plan = directory / "notes" / (directory.name + "-plan.md")
    tree = _close_tree(root, edge.revision, [directory], budget)
    if plan not in tree or path not in tree:
        raise ValueError("missing close or canonical plan")
    inspected = set(tree).union(name for _, name, _ in corrections)
    if len(inspected) > 256:
        raise ValueError("too many milestone evidence files")
    for name in tree:
        if name.is_relative_to(directory / "evidence") or _native_path(name):
            raise ValueError("native proof required")
        if name != path and name.parent == directory and re.match(r"[0-9]{3}-", name.name):
            if name.name[:3] >= path.name[:3]:
                raise ValueError("ambiguous record number")
    if path.name.startswith("000-"):
        raise ValueError("invalid record number")
    for changed, (status, entry) in edge.changes.items():
        if changed.is_relative_to(planning / "milestones"):
            if changed not in (path, plan) or status != b"A" or entry != tree[changed]:
                raise ValueError("unsupported close introduction")

    revisions = [edge.revision, *(rev for rev, _, _ in corrections)]
    commits = _close_objects(root, [rev.encode() for rev in revisions], b"commit", budget)
    _close_message(commits[edge.revision.encode()], path, "close", planning)
    originals = _close_objects(root, [entry.oid for entry in tree.values()], b"blob", budget)
    close = originals[tree[path].oid]
    gates, citations = _close_record(close, path, "close")
    if (plan not in citations or path in citations or len(inspected.union(citations)) > 256
            or later_paths.intersection(citations)):
        raise ValueError("incomplete or discontinuous close citations")
    ruling = (f"ruling: owner approved {plan.as_posix()} sha256 {citations[plan]}", "n/a -- ruling")
    if len(gates) < 2 or [row for row in gates if not _ordinary_gate(*row)] != [ruling]:
        raise ValueError("missing or conflicting owner ruling")

    external = citations.keys() - tree.keys()
    if external:
        entries = _close_tree(root, edge.revision, external, budget)
        if entries.keys() != external:
            raise ValueError("unresolved cited path")
        tree.update(entries)
        originals.update(_close_objects(root, [row.oid for row in entries.values()
                                               if row.oid not in originals], b"blob", budget))
    for name, entry in tree.items():
        raw = originals[entry.oid]
        if _native_path(name) or _native_text(name, raw):
            raise ValueError("native proof required")
        if name in citations:
            if name != plan and name in edge.changes:
                raise ValueError("cited earlier evidence changed at introduction")
            if hashlib.sha256(raw).hexdigest() != citations[name]:
                raise ValueError("citation digest mismatch")
    result = {"milestone": directory.name, "state": "closed", "revision": edge.revision,
              "record": path.relative_to(planning).as_posix()}
    result["residuals"] = {"count": "unknown", "source": result["record"]}
    return result, citations, hashlib.sha256(close).hexdigest(), commits


def _close_workspace(root, head, paths, budget):
    # Compare the index directly to the pinned tree, then hash the disk bytes.
    # Status can trust stat-cache hits, assume-unchanged bits and clean filters.
    tree = _close_tree(root, head, paths, budget)
    if len(tree) > 256:
        raise ValueError("worktree evidence exceeds lookup limit")
    names = list(map(str, paths))
    if budget.git(root, "ls-files", "--others", "--exclude-standard", "-z", "--", *names):
        raise ValueError("untracked milestone or evidence file")
    index = budget.git(root, "ls-files", "--stage", "-z", "--", *names)
    seen = set()
    for row in index.split(b"\0")[:-1]:
        metadata, name = row.split(b"\t", 1)
        mode, oid, stage = metadata.split()
        path = Path(os.fsdecode(name))
        if stage != b"0" or tree.get(path) != _FileEntry(mode, oid) or path in seen:
            raise ValueError("staged evidence change")
        seen.add(path)
        disk = root / path
        if disk.resolve() != disk:
            raise ValueError("linked evidence")
        info = disk.stat()
        if (not stat.S_ISREG(info.st_mode) or bool(info.st_mode & stat.S_IXUSR) != (mode == b"100755")
                or info.st_size > min(file_limit(path), budget.remaining)):
            raise ValueError("changed evidence mode or oversized file")
        content = bounded_file(root, path)
        budget.charge(len(content))
        algorithm = "sha1" if len(oid) == 40 else "sha256"
        blob = hashlib.new(algorithm, b"blob %d\0" % len(content))
        blob.update(content)
        if blob.hexdigest().encode() != oid:
            raise ValueError("worktree bytes differ")
    if tree.keys() != seen:
        raise ValueError("staged evidence removal")


def _close_continuity(root, planning, candidate, evidence, *, head, budget):
    result, citations, digest, commits = evidence
    corrections = candidate.corrections
    blobs = _close_objects(root, [entry.oid for _, _, entry in corrections], b"blob", budget)
    start = int(candidate.path.name[:3])
    for count, (rev, path, entry) in enumerate(corrections, 1):
        if path != candidate.path.with_name(f"{start + count:03d}-close-records.md"):
            raise ValueError("correction sequence is discontinuous")
        _close_message(commits[rev.encode()], path, "close-records", planning)
        raw = blobs[entry.oid]
        gates, refs = _close_record(raw, path, "close-records")
        if (refs != {candidate.path: digest} or len(gates) != 1
                or not _ordinary_gate(*gates[0]) or _native_text(path, raw)):
            raise ValueError("unsupported correction")
        result["corrections"] = {"count": count, "latest": path.relative_to(planning).as_posix()}

    subtree = planning / "milestones"
    paths = [subtree, *(path for path in citations if not path.is_relative_to(subtree))]
    for _ in range(2):
        _close_workspace(root, head, paths, budget)
    if budget.git(root, "rev-parse", "--verify", "HEAD").decode().strip() != head:
        raise ValueError("HEAD changed")
    budget.charge(0)
    return result


def _completion(root, planning, *, head):
    budget = _CloseBudget()
    try:
        candidate = _close_history(root, planning, head=head, budget=budget)
        if candidate:
            evidence = _close_evidence(root, planning, candidate, budget=budget)
            return _close_continuity(root, planning, candidate, evidence, head=head, budget=budget)
    except LOOKUP_ERRORS:
        pass
    return None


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
    completion = None
    try:
        if workflow == "phase":
            phase, gate = roadmap_facts(root, planning)
            record = []
        else:
            head = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
            phase, gate, *record = milestone_facts(root, planning)
            if record:
                if record[1] != head or git(root, "rev-parse", "--verify", "HEAD").decode().strip() != head:
                    phase, gate = UNKNOWN
                    record = []
            else:
                completion = _completion(root, planning, head=head)
    except LOOKUP_ERRORS:
        phase, gate = UNKNOWN
        record = []
    data = {"source": "dev-tools/workflow-routing", "workflow": workflow,
            "worktree": hashlib.sha256(os.fsencode(root)).hexdigest()[:16],
            "phase": phase, "gate": gate}
    if record:
        data["milestone"], data["revision"] = record
    output = {"hookEventName": EVENT, "additionalContext": json.dumps(data)}
    envelope = {"hookSpecificOutput": output}
    if completion:
        output["additionalContext"] = json.dumps(dict(data, completion=completion))
        if len(json.dumps(envelope).encode()) + 1 > 2048:
            output["additionalContext"] = json.dumps(data)
    return envelope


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
