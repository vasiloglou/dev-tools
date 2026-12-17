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
import shlex
import signal
import stat
import subprocess
import sys
import textwrap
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
        self.commits_left = 512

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


def _close_edges(root, head, budget, *, prior=False):
    """Read the unfiltered first-parent walk, explicitly joining each edge."""
    args = ["log", "--first-parent", f"--max-count={budget.commits_left}", "--raw", "-r", "-z", "--no-abbrev",
            "--format=C%H %P", "--no-decorate", "--no-notes", "--no-color", "--no-relative", "--no-show-signature",
            "--no-ext-diff", "--no-textconv", "--ignore-submodules=none", "-M", "-l0", head, "--"]
    if prior:
        args[1:1] = ["--root", "--diff-merges=first-parent"]
        args[args.index("-M")] = "--no-renames"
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
                if not (re.fullmatch(_OID, parents) or prior and all(
                        re.fullmatch(_OID, parent) for parent in parents.split())):
                    raise ValueError("close interval requires a single real parent")
                expected = parents.partition(b" ")[0]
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
                    # A rename and a type change can share a raw path. Keep both
                    # endpoints visible, but never qualify this path as an addition.
                    edge.changes[path] = (b"?", _FileEntry(b"", b""))
                else:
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
            budget.commits_left -= 1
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
    """Read one framed Git batch, checking each header before collecting its payload."""
    ids = list(dict.fromkeys(ids))
    if not ids:
        return {}
    request = b"".join(oid + b"\n" for oid in ids)
    objects = {}
    pending = bytearray()
    with closing(budget.chunks(root, ["cat-file", "--batch"], request)) as chunks:
        def fill():
            chunk = next(chunks, None)
            if chunk is None:
                raise ValueError("truncated Git object")
            pending.extend(chunk)

        for oid in ids:
            while b"\n" not in pending:
                if len(pending) > 96:
                    raise ValueError("invalid object header")
                fill()
            end = pending.index(10)
            actual, obj_type, length = pending[:end].split()
            wanted = kind[oid] if isinstance(kind, dict) else kind
            if actual != oid or obj_type != wanted or not length.isdigit() or len(length) > 9:
                raise ValueError("unexpected object identity or type")
            size = int(length)
            if size > MAX_FILE:
                raise ValueError("oversized evidence object")
            start = end + 1
            end = start + size
            while len(pending) <= end:
                fill()
            if pending[end] != 10:
                raise ValueError("invalid object terminator")
            objects[oid] = bytes(pending[start:end])
            del pending[:end + 1]
        if pending or next(chunks, None) is not None:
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


def _close_record(raw, path, scope, *, details=False):
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    _require_close("\r" not in text)
    header, sep, body = text.partition("\n---\n")
    if not sep or not header.startswith("---\n") or not body.strip():
        raise ValueError("incomplete close record")
    fields = {}
    blocks = {"gate", "gates", "evidence", "slow_gate", "slow_cadence"}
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
                fields[key] = [] if key in ("gates", "evidence") else [{}]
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
        if key in ("note", "output", "reason", "trigger") and re.fullmatch(r"[>|][+-]?(?: +#.*)?", value):
            start = i
            prefix = indent + ("    " if item else "  ")
            while i < len(lines) and (not lines[i].strip() or lines[i].startswith(prefix)):
                i += 1
            value = textwrap.dedent("\n".join(lines[start:i])).strip("\n")
            if not value.strip():
                raise ValueError("empty block scalar")
        else:
            scalar = _close_scalar(value)
            if key == "exit" and scalar != "n/a -- ruling" and not re.fullmatch(r"0(?: +#.*)?", value):
                raise ValueError("unsuccessful or malformed gate exit")
            value = scalar
        row[key] = value
    gate_key = "gate" if "gate" in fields else "gates"
    slow = fields.keys() & {"slow_cadence", "slow_gate"} if details else set()
    if (set(fields) - slow != {"milestone", "station", "scope", "skill", "date", "evidence", gate_key}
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
    if details:
        return fields, citations, body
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


_DECISION_VALUE = re.compile(r"(?:(?:owner|delegated \(auto=true\)) )?"
                             r"(?:approved|refused|rejected|revoked|reopen(?:ed)?|delegated \(auto=true\))", re.I)


def _structured_decision(value, *, external=False):
    if isinstance(value, list):
        return any(_structured_decision(item, external=external) for item in value)
    if isinstance(value, dict):
        if {"sweep", "question_sweep"} & value.keys():
            return True
        if {"decision", "attestation"} & value.keys():
            decision = value.get("decision")
            if (not external or {"plan_sha256", "attestation_sha256", "milestone"} & value.keys()
                    or isinstance(decision, str) and _DECISION_VALUE.fullmatch(decision)):
                return True
        return any(_structured_decision(item, external=external) for item in value.values())
    return False


def _native_text(path, raw):
    if path.suffix.lower() == ".json" or raw.lstrip().startswith(b"{"):
        return _structured_decision(json.loads(raw, object_pairs_hook=unique_object))
    text = raw.decode("utf-8-sig")
    check_references = bool(re.fullmatch(r"[0-9]{3}-close\.md", path.name)
                            or re.search(r"(?:^|[-_.])plan(?:[-_.]|$)", path.name, re.I))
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
                or (check_references and re.search(
                    r"(?:^|[/\s(])(?:verification\.json|attestation\.json|close-ruling\.md|"
                    r"close-delegation\.md|(?:question|close)-sweep\.[\w.-]+)\b", line, re.I))
                or re.search(r'"(?:sweep|question_sweep|decision|attestation)"\s*:', line, re.I)
                or re.match(r"(?:sweep|question_sweep)\s*:", marker, re.I)):
            return True
    if fence:
        raise ValueError("incomplete declaration scan")
    return False


def _correction_signal(raw, original):
    # A correction may describe a declaration. Only declarations and mapping
    # fields carry authority here, including machine payloads inside fences.
    text = raw.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    keys = {"decision", "ruling", "question_sweep", "sweep", "attestation", "residual",
            "residuals", "residual_source", "residual-source", "source", "revocation", "reopen", "reopening"}
    marker = r"^[ \t]*dvt-(?:close|obligation|mvp|plan-review|decision|sweep)\b[ \t]*(?:\{|\[|$)"
    if re.search(marker, text, re.I | re.M):
        return True
    field = re.compile(r"""(?:^[ \t]*(?:-[ \t]+)?|[{,]\s*)("(?:\\.|[^"\\\n])*"|'[^'\n]*'|[\w-]+)\s*:""", re.M)
    for match in field.finditer(text):
        token = match[1]
        key = json.loads(token) if token.startswith('"') else token.strip("'")
        if key.casefold() not in keys:
            continue
        if (match[0].strip().casefold() == "sweep:" and
                re.match(rf"[ \t]*unchanged(?: from {re.escape(original.name)})?\.?[ \t]*$",
                         text[match.end():], re.I | re.M)):
            continue
        return True
    return False


def _external_native_signal(path, raw):
    name = path.name.casefold()
    suffix = path.suffix.casefold()
    if (name in {"verification.json", "attestation.json"}
            or name.startswith(("close-ruling.", "close-delegation.", "close-decision."))
            or re.fullmatch(r"(?:close|owner|phase-[0-9]+[a-z]?)[-_.]"
                            r"(?:decision|approval|ruling|delegation|verification|attestation|sweep)"
                            r"\.(?:json|md|txt|ya?ml)", name)
            or re.fullmatch(r"(?:question[-_.])?sweep\.(?:json|md|txt|ya?ml)", name)):
        return True
    if suffix in {".md", ".txt"} and re.search(r"(?:^|[-_.])(?:plan|spec)(?:[-_.]|$)", name):
        return _native_text(path, raw)
    if suffix == ".json":
        return _structured_decision(json.loads(raw, object_pairs_hook=unique_object), external=True)
    if suffix in {".md", ".txt", ".yaml", ".yml"}:
        if raw.lstrip().startswith(b"{"):
            try:
                return _structured_decision(json.loads(raw, object_pairs_hook=unique_object), external=True)
            except json.JSONDecodeError:
                pass  # A text deliverable may start with a brace.
        # An ordinary deliverable can quote a declaration as an example. Look
        # for an actual ruling or sweep outside Markdown examples.
        text = raw.decode("utf-8-sig", errors="surrogateescape").replace("\r\n", "\n").replace("\r", "\n")
        markers = "close|obligation|mvp|plan-review|decision|sweep" if _native_path(path) else "decision|sweep"
        signal = re.compile(rf"^[ \t]*(?:dvt-(?:{markers})\b|(?:question_sweep|sweep)\s*:)", re.I | re.M)
        decision = re.compile(r"""^[ \t]*decision[ \t]*:[ \t]*["']?(.+?)["']?[ \t]*$""", re.I | re.M)
        if not (signal.search(text) or decision.search(text)):
            return False
        visible = (_native_lines(text) if suffix in {".md", ".txt"}
                   else ((line, True) for line in text.splitlines()))
        for line, active in visible:
            if not active:
                continue
            if signal.match(line):
                return True
            match = decision.fullmatch(line)
            if match and _DECISION_VALUE.fullmatch(match[1]):
                return True
    return False


def _ordinary_gate(command, status):
    return status == "0" and not re.match(r"\s*ruling\s*:", command, re.I)


def _require_close(condition):
    if not condition:
        raise ValueError("incomplete or conflicting native close evidence")


def _nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def _native_command(value):
    if not _nonblank(value) or re.search(r"[\0\r\n]", value):
        return False
    words = shlex.shlex(value, posix=True, punctuation_chars=True)
    words.whitespace_split = True
    words.commenters = ""
    return not any(word in ("--co", "--collect-only", "--collectonly") for word in words)


def _document(raw):
    value = json.loads(raw.decode(), object_pairs_hook=unique_object)
    _require_close(isinstance(value, dict))
    return value


def _native_lines(text):
    """Keep fenced output out of headings and declarations."""
    _require_close("\r" not in text)
    fence = ""
    for line in text.split("\n"):
        marker = line.lstrip(" ")
        indented = len(line) - len(marker) > 3
        if fence:
            if not indented and marker.startswith(fence) and not marker.rstrip(" ").strip(fence[0]):
                fence = ""
            elif line.strip():
                yield "    " + line, False
        elif not indented and marker.startswith(("\x60\x60\x60", "~~~")):
            fence = marker[:len(marker) - len(marker.lstrip(marker[0]))]
            _require_close(fence[0] != "`" or "`" not in marker[len(fence):])
        else:
            yield line, True
    _require_close(not fence)


def _declaration(raw, marker, *, optional=False, historical=False):
    text = raw.decode().replace("\r\n", "\n")
    lines = [line for line, visible in _native_lines(text) if visible and marker in line]
    if historical:
        lines = lines[-1:]
    if optional and not lines:
        return None
    _require_close(len(lines) == 1 and lines[0].startswith(marker + " "))
    return _document(lines[0][len(marker) + 1:].encode())


def _decision(raw, *, historical=False):
    row = _declaration(raw, "dvt-decision", historical=historical)
    _require_close(raw.rstrip().split(b"\n")[-1].startswith(b"dvt-decision "))
    return row


def _native_sections(body, phase):
    titles = ["# Claim", "## Gate output (verbatim)", "## Boundary", "## Open questions"]
    if phase:
        titles.append("## Refactoring review")
    sections = {}
    active = None
    for line, _ in _native_lines(body):
        if line.startswith("#"):
            if active == "## Open questions":
                # Only a peer or higher ATX heading clearly ends the question list.
                _require_close(re.match(r"^#{1,2}[ \t]+\S", line))
            active = next((s for s in titles if line == s or line.startswith(s + " ")), None)
            if active:
                _require_close(active not in sections)
                sections[active] = []
        elif active:
            sections[active].append(line)
    sections = {key: "\n".join(lines).strip() for key, lines in sections.items()}
    _require_close(sections.keys() == set(titles) and all(
        value or key == "## Open questions" for key, value in sections.items()))
    return sections


class _NativeHistory:
    """Index original parent edges once for every phase, checkpoint and tested interval."""
    def __init__(self, root, parent, budget):
        with closing(_close_edges(root, parent, budget, prior=True)) as walk:
            self.edges = list(reversed(list(walk)))
        _require_close(self.edges and not self.edges[0].parent)
        self.position = {edge.revision: index for index, edge in enumerate(self.edges)}
        self.paths = {}
        self.merges = set()
        for index, edge in enumerate(self.edges):
            if " " in edge.parent:
                self.merges.add(index)
            for name, change in edge.changes.items():
                self.paths.setdefault(name, []).append((index, *change))
        self.project = self.edges[0].revision
        if self.merges:
            roots = budget.git(root, "rev-list", "--max-parents=0", parent).decode().splitlines()
            _require_close(roots == [self.project])

    def added(self, path):
        versions = self.paths[path]
        _require_close(len(versions) == 1 and versions[0][1] == b"A")
        return versions[0][0]

    def entry(self, path, at):
        for index, status, entry in reversed(self.paths.get(path, ())):
            if index <= at:
                return None if status == b"D" else entry
        return None

    def delta(self, before, after):
        _require_close(0 <= before <= after and not any(before < i <= after for i in self.merges))
        return {name for edge in self.edges[before + 1:after + 1] for name in edge.changes}


def _native_results(fields, sections, row, selection, approval, *, close):
    keys = {"head", "approval_sha256", "gates", "refactoring", "round", "slow"}
    _require_close(row.keys() == (keys | {"sweep"} if close else keys)
                   and row["approval_sha256"] == approval)
    requirements, slow = selection["requirements"], selection["slow"]
    _require_close(isinstance(requirements, dict) and requirements and all(map(_native_command, requirements.values()))
                   and slow.keys() in ({"command"}, {"command", "trigger", "reason"})
                   and all(map(_nonblank, slow.values())) and _native_command(slow["command"])
                   and slow["command"] not in requirements.values())
    gates = fields.get("gate", fields.get("gates"))
    observed = row["gates"]
    _require_close(isinstance(observed, list) and len(observed) == len(gates) == len(set(requirements.values())))
    by_command = {g["command"]: g for g in observed}
    _require_close(by_command.keys() == set(requirements.values()) == {g["command"] for g in gates})
    for gate in gates:
        result = by_command[gate["command"]]
        _require_close(result.keys() == {"command", "exit", "output"} and type(result["exit"]) is int
                       and result["exit"] == 0 and gate["exit"] == "0" and _nonblank(result["output"])
                       and result["output"] == gate.get("output"))
    if "trigger" in slow:
        _require_close("slow_gate" not in fields and fields.get("slow_cadence") == [slow] and row["slow"] == slow)
    else:
        gate, = fields["slow_gate"]
        result = row["slow"]
        _require_close("slow_cadence" not in fields and type(result["exit"]) is int and result["exit"] == 0
                       and _nonblank(result["output"]) and result == dict(slow, exit=0, output=gate["output"])
                       and {k: v for k, v in gate.items() if k != "note"} == dict(result, exit="0"))
    refactor = row["refactoring"]
    _require_close(refactor.keys() == {"decision", "reason"} and refactor["decision"] in ("executed", "none needed")
                   and _nonblank(refactor["reason"]) and refactor["reason"] in sections["## Refactoring review"])
    if close:
        _require_close(sections["## Open questions"] in ("", "None."))


def _native_sweep(questions, sweep):
    _require_close(isinstance(sweep, dict) and sweep.keys() == questions)
    for disposition in sweep.values():
        _require_close(disposition.keys() in ({"answer"}, {"residual", "owner"}, {"deferred", "owner", "target"})
                       and all(map(_nonblank, disposition.values())))
    return sum("residual" in row for row in sweep.values())


def _sha(raw):
    return hashlib.sha256(raw).hexdigest()


_REVIEW_SETTINGS = Path(".devtools/review_tool.settings.json")


class _NativeProof:
    def __init__(self, root, planning, candidate, tree, blobs, history, budget):
        self.root, self.history, self.budget = root, history, budget
        self.tree, self.blobs = tree, blobs
        self.path = candidate.path
        self.home = self.path.parent
        self.notes = self.home / "notes"
        self.plan = self.notes / (self.home.name + "-plan.md")
        self.project = planning / "PROJECT.md"
        self.intake = self.notes / "auto-intake.md"
        self.first_intake = None
        self.unit = dict(project=history.project, planning_dir=str(planning), milestone=self.home.name)
        self.inputs = {}
        self.review_runs = []
        self.settings_children = [p for p in history.paths if _REVIEW_SETTINGS in p.parents]
        self.required = set()
        self.records = {}
        self.bindings = {}
        self.head = len(history.edges) - 1

    def raw(self, path):
        return self.blobs[self.tree[path].oid]

    def load_history(self, phases, inspected):
        paths = {self.notes / (phase + "-progress.json") for phase in phases}
        if self.intake in self.history.paths:
            paths.add(self.intake)
        inspected.update(paths | {_REVIEW_SETTINGS})
        _require_close(len(inspected) <= 256)
        ids = set()
        for path in paths:
            for _, status, entry in self.history.paths[path]:
                if status == b"D":
                    continue
                _require_close(entry.mode in _REGULAR)
                ids.add(entry.oid)
        self.blobs.update(_close_objects(self.root, ids - self.blobs.keys(), b"blob", self.budget))

    def intake_bytes(self, at):
        entry = self.history.entry(self.intake, at)
        _require_close(entry and entry.mode in _REGULAR)
        self.required.add(self.intake)
        self.first_intake = at if self.first_intake is None else min(at, self.first_intake)
        return self.blobs[entry.oid]

    def intake_grant(self, at, decision, *, receipt=None):
        raw = self.intake_bytes(at)
        _require_close(_decision(raw, historical=True) == dict(decision, decision="owner delegated (auto=true)"))
        if receipt is not None:
            _require_close(receipt["delegation_sha256"] == _sha(raw))

    def preserve_intake(self):
        if self.first_intake is None:
            return
        entry = self.history.entry(self.intake, self.first_intake)
        previous = self.blobs[entry.oid]
        for index, status, current in self.history.paths[self.intake]:
            if index > self.first_intake:
                _require_close(status == b"M" and current.mode == entry.mode)
                raw = self.blobs[current.oid]
                _require_close(raw == previous or raw.startswith(
                    previous if previous.endswith(b"\n") else previous + b"\n"))
                previous = raw
        _require_close(previous == self.raw(self.intake))

    def pin(self, path, at):
        _require_close(self.history.entry(path, at) == self.tree[path])
        self.required.add(path)
        return _sha(self.raw(path))

    def record(self, path, at):
        scope = path.stem[4:]
        fields, refs, body = _close_record(self.raw(path), path, scope, details=True)
        for name, sha in refs.items():
            _require_close(_literal_native_path(str(name)))
            if path == self.path:
                _require_close(_sha(self.raw(name)) == sha)
            elif name == self.intake:
                _require_close(_sha(self.intake_bytes(at)) == sha)
            else:
                _require_close(self.pin(name, at) == sha)
        self.required.update(refs)
        phase = scope == "close" or bool(re.fullmatch(_NATIVE_PHASE, scope))
        return fields, refs, _native_sections(body, phase)

    def review(self, subject, folder, driver, inputs, at, base=None, *, latest=True):
        brief_path = folder / "brief.json"
        brief = _document(self.raw(brief_path))
        reviewed = self.history.position[brief["head"]]
        _require_close(type(brief["version"]) is int and brief["version"] == 1 and brief["subject"] == subject
                       and reviewed <= at and brief["base"] == brief["base_commit"] == base
                       and brief["dirty"] is False and brief["pr"] is None and _nonblank(brief["question"])
                       and _nonblank(brief["created"]) and brief["notes"] == brief["left_out"] == []
                       and isinstance(brief["claims"], list) and all(map(_nonblank, brief["claims"])))
        proof = {folder / name for name in ("brief.json", "BRIEF.md", "review.md", "FINDINGS.md", "run.json")}
        expected = set(inputs)
        removed = set()
        if subject == "phase":
            start = self.history.position[base]
            for name in self.history.delta(start, reviewed):
                before, after = self.history.entry(name, start), self.history.entry(name, reviewed)
                if before != after:
                    (expected if after else removed).add(name)
            expected.add(folder / "diff.patch")
            proof.add(folder / "diff.patch")
        _require_close(brief["deleted"] == sorted(map(str, removed)) and isinstance(brief["files"], list)
                       and len(brief["files"]) == len(expected) and folder / "review.log" not in self.tree)
        for row in brief["files"]:
            name = Path(row["path"])
            _require_close(row.keys() == {"path", "sha256"} and str(name) == row["path"] and name in expected
                           and re.fullmatch(r"[a-f0-9]{64}", row["sha256"]))
            expected.remove(name)
            entry = self.history.entry(name, at if name == folder / "diff.patch" else reviewed)
            _require_close(entry and entry.mode in _REGULAR)
            _require_close(self.inputs.setdefault((name, entry.oid), row["sha256"]) == row["sha256"])
        _require_close(not expected)
        hashes = {p: self.pin(p, at) for p in proof}
        reviewer = _other_reviewer(driver)
        run = _document(self.raw(folder / "run.json"))
        answer = self.raw(folder / "review.md").decode().strip()
        ledger = self.raw(folder / "FINDINGS.md").decode().strip()
        # A findings ledger requiring repair or a panel packet needs its own replay.
        policy = at if latest else reviewed
        self.review_runs.append((run, reviewer, reviewed if subject == "plan" else policy, policy))
        rendered = self.raw(folder / "BRIEF.md").decode().splitlines()
        listed = [line for line in rendered if line.startswith("| `")]
        _require_close(listed == ["| `{}` | `{}` |".format(r["path"], r["sha256"]) for r in brief["files"]])
        _require_close(ledger == "No findings." and answer and answer.splitlines()[-1].strip(" *\x60") == "VERDICT: APPROVE"
                       and not re.search(r"(?im)^\s*(?:[-*#\s]*F[1-9]\d*\b|.*VERDICT: CHANGES_REQUESTED)", answer)
                       and run["reviewer"] == reviewer and run["state"] == "done" and type(run["exit"]) is int
                       and run["exit"] == 0 and run["brief_sha256"] == hashes[folder / "BRIEF.md"]
                       and hashes[folder / "review.md"] in (run.get("review_sha256"), run.get("sanitized_sha256"))
                       and run.get("packet_brief_sha256", hashes[brief_path]) == hashes[brief_path])
        return reviewed, hashes

    def settings_entry(self, at):
        entry = self.history.entry(_REVIEW_SETTINGS, at)
        if entry:
            _require_close(entry.mode in _REGULAR)
        else:
            # A linked ancestor or a directory at the selected revision is not absence.
            _require_close(self.history.entry(_REVIEW_SETTINGS.parent, at) is None and not any(
                self.history.entry(p, at) for p in self.settings_children))
        return entry

    def review_commands(self, runs):
        self.required.add(_REVIEW_SETTINGS)
        revisions = {at for _, _, reviewed, approved in runs for at in (reviewed, approved)}
        entries = {at: self.settings_entry(at) for at in revisions}
        ids = {entry.oid for entry in entries.values() if entry}
        self.blobs.update(_close_objects(self.root, ids - self.blobs.keys(), b"blob", self.budget))
        defaults = dict(reviewer="auto", panel_policy="legacy", panel_coordinator={}, timeout_minutes=60,
                        claude_model="opus", codex_model="", codex_effort="high", max_review_effort="",
                        kimi_model="", glm_model="", qwen_model="", agy_model="", deepseek_model="")
        policies = {}
        for oid in ids:
            values = _document(self.blobs[oid])
            _require_close(all(k in defaults and type(v) is type(defaults[k]) for k, v in values.items()))
            policies[oid] = defaults | values
        for run, reviewer, reviewed, approved in runs:
            draft, ruling = entries[reviewed], entries[approved]
            settings = policies[draft.oid] if draft else defaults
            _require_close(settings == (policies[ruling.oid] if ruling else defaults))
            self.review_command(run, reviewer, settings)

    def review_command(self, run, reviewer, settings):
        _require_close(settings.get("reviewer", "auto") in ("auto", reviewer)
                       and settings.get("panel_policy", "legacy") == "legacy")
        prompt = "Read {dir}/BRIEF.md and follow it."
        if reviewer == "claude":
            model = settings.get("claude_model", "opus")
            effort = settings.get("max_review_effort", "")
            _require_close(effort in ("", "high"))
            argv = ["claude", "-p", "--model", model, "--permission-mode", "plan"]
            if effort:
                argv += ["--effort", "high", "--settings", '{"maxEffortLevel":"high"}']
            argv += ["--add-dir", "{dir}", "--", prompt]
            stdout = "review.md"
        else:
            model = settings.get("codex_model", "")
            effort = settings.get("codex_effort", "high")
            argv = ["codex", "exec", "--ephemeral"]
            if model:
                argv += ["-m", model]
            argv += ["-c", f'model_reasoning_effort="{effort}"', "--sandbox", "read-only", "--color", "never",
                     "--skip-git-repo-check", "--add-dir", "{dir}", "-o", "{dir}/review.md", prompt]
            stdout = "review.log"
        _require_close(run["model"] == (model or "codex default") and run["effort"] == effort
                       and run["argv"] == argv and run["stdout"] == stdout)

    def verify(self, record, at, parent, unit, selection, approval, base, driver, inputs):
        fields, refs, sections = self.records[record]
        scope = record.stem[4:]
        close = scope == "close"
        folder = self.home / "evidence" / scope
        verification, attestation = folder / "verification.json", folder / "attestation.json"
        raw = self.raw(attestation)
        saved, row = _document(raw), _document(self.raw(verification))
        _require_close({attestation, verification} <= refs.keys()
                       and self.history.entry(attestation, parent) is None)
        _native_results(fields, sections, row, selection, approval, close=close)
        tested = self.history.position[row["head"]]
        policy = self.history.position[saved["policy_base"]]
        _require_close(base <= tested <= parent and policy <= tested)
        # Additional protected policies require evidence beyond the basic public attestation.
        for name in (".devtools/review_tool.settings.json", ".devtools/phase_tool.settings.json",
                     ".devtools/python-safety.json", ".devtools/reachability.json"):
            path = Path(name)
            current, original, baseline = (self.settings_entry(i) if path == _REVIEW_SETTINGS
                                           else self.history.entry(path, i) for i in (parent, base, policy))
            _require_close(current == original == baseline)
            if name in (".devtools/python-safety.json", ".devtools/reachability.json"):
                _require_close(current is None)
        number = row["round"]
        _require_close(type(number) is int and 0 < number <= min(9999, len(self.tree)))
        reviews = self.notes / "reviews"
        actual = {p.parent.name for p in self.tree if p.parent.parent == reviews
                  and re.fullmatch(re.escape(scope) + r"-r[0-9]+", p.parent.name)}
        _require_close(actual == {f"{scope}-r{i}" for i in range(1, number + 1)})
        proof = {verification: self.pin(verification, parent)}
        previous = base
        for i in range(1, number + 1):
            prefix = reviews / f"{scope}-r{i}"
            reviewed, hashes = self.review("close" if close else "phase", prefix, driver, inputs, parent,
                                           None if close else self.history.edges[base].revision, latest=i == number)
            _require_close(previous <= reviewed <= (parent if close else tested))
            previous = reviewed
            proof.update(hashes)
        delta = self.history.delta(tested, parent)
        _require_close(delta <= proof.keys() and verification in delta
                       and self.history.entry(verification, tested) != self.tree[verification]
                       and all(p == verification or p.parent == prefix for p in delta))
        if close:
            _require_close(self.history.delta(tested, reviewed) == {verification}
                           and self.history.entry(verification, reviewed) == self.tree[verification])
        else:
            _require_close(reviewed == tested)
        expected = dict(format="phase-verification/1", **unit, scope=scope, approval_sha256=approval,
                        revision=self.history.edges[parent].revision, tested=row["head"],
                        base=self.history.edges[base].revision, policy_base=saved["policy_base"],
                        evidence={str(p): sha for p, sha in proof.items()}, driver=driver,
                        reviewer=_other_reviewer(driver), panel=False, checks={})
        if not close:
            expected["usage"] = "observed"
            _require_close(self.history.edges[at].changes.keys() == {record, attestation}
                           and self.history.added(attestation) == at)
        _require_close(raw == (json.dumps(expected, indent=2, sort_keys=True) + "\n").encode()
                       and all(refs.get(p) == sha for p, sha in proof.items()))
        return row, tested

    def phase(self, path, plan_record, mvp):
        at = self.history.added(path)
        phase = path.stem[4:]
        unit = dict(self.unit, phase=phase)
        spec, approval, ruling, progress = (self.notes / (phase + suffix) for suffix in
                                            ("-spec.md", "-approval.json", "-ruling.md", "-progress.json"))
        _, refs, _ = self.records[path]
        _require_close({spec, approval, progress} <= refs.keys())
        receipt = _document(self.raw(approval))
        approved = self.history.added(approval)
        _require_close(0 < approved < at and self.history.added(plan_record) <= approved)
        binding = dict(unit, format="milestone-phase/2", plan_record=plan_record.name,
                       plan_sha256=self.pin(self.plan, approved), project_sha256=self.pin(self.project, approved),
                       plan_record_sha256=self.pin(plan_record, approved), spec_sha256=self.pin(spec, approved),
                       ruling_sha256=self.pin(ruling, approved))
        other = {"decision", "verification", "hook_exception", "delegation_sha256", "previous", "branch",
                 "base_branch", "dependencies", "obligations", "paths", "requirements"}
        _require_close(receipt.keys() == binding.keys() | other and all(receipt[k] == v for k, v in binding.items())
                       and receipt["previous"] is None and receipt["hook_exception"] in (None, "owner approved")
                       and all(map(_nonblank, (receipt["branch"], receipt["base_branch"])))
                       and receipt["branch"] != receipt["base_branch"])
        for marker in ("dvt-acceptance", "dvt-execution", "dvt-premises"):
            _require_close(_declaration(self.raw(spec), marker, optional=True) is None)
        selection = receipt["verification"]
        _require_close(selection.keys() == {"driver", "slow"} and selection == _declaration(self.raw(spec), "dvt-verification"))
        decision = dict(unit, scope="spec", plan_sha256=binding["plan_sha256"], spec_sha256=binding["spec_sha256"])
        grant = receipt["delegation_sha256"]
        if receipt["decision"] == "delegated (auto=true) approved":
            self.intake_grant(approved, decision, receipt=receipt)
        else:
            _require_close(receipt["decision"] == "owner approved" and grant is None)
        _require_close(_decision(self.raw(ruling)) == dict(decision, decision=receipt["decision"],
                       delegation_sha256=grant, hook_exception=receipt["hook_exception"]))
        deps = receipt["dependencies"]
        _require_close(isinstance(deps, dict))
        for prior, sha in deps.items():
            prior_path = self.bindings[prior][0]
            _require_close(self.history.added(prior_path) < approved and self.pin(prior_path, approved) == sha)
        core = mvp["core"]
        if phase == core[-1]:
            _require_close(receipt["requirements"][mvp["requirement"]] == mvp["command"])
        if phase not in core:
            _require_close(core[-1] in deps)
        elif core.index(phase):
            _require_close(core[core.index(phase) - 1] in deps)
        obligations = receipt["obligations"]
        spec_text = self.raw(spec).decode()
        words = set(re.findall(r"[a-zA-Z0-9]+(?:[_.-][a-zA-Z0-9]+)*", spec_text))
        _require_close(isinstance(obligations, dict) and obligations and obligations.keys() <= words
                       and all(isinstance(ids, list) and ids and len(ids) == len(set(ids)) for ids in obligations.values())
                       and {key for ids in obligations.values() for key in ids} == receipt["requirements"].keys()
                       and receipt["requirements"].keys() <= words and isinstance(receipt["paths"], list)
                       and receipt["paths"] and all(_literal_native_path(p) for p in receipt["paths"])
                       and set(receipt["requirements"].values()) <= {line.strip() for line in spec_text.splitlines()})
        versions = self.history.paths[progress]
        started = versions[0][0]
        base = started - 1
        active, previous = False, None
        for index, status, entry in versions:
            _require_close(approved < index < at and entry.mode in _REGULAR
                           and self.history.entry(approval, index - 1) == self.tree[approval])
            data = self.blobs[entry.oid]
            action = "start" if previous is None else "pause" if active else "resume"
            expected = dict(unit, action=action, previous=previous, head=self.history.edges[index].parent,
                            approval_sha256=refs[approval])
            _require_close(status == (b"A" if previous is None else b"M")
                           and data == (json.dumps(expected, indent=2, sort_keys=True) + "\n").encode())
            active, previous = not active, _sha(data)
        _require_close(active and previous == refs[progress])
        for name in refs:
            if name.is_relative_to(self.home / "evidence" / phase):
                _require_close(self.history.entry(name, started) != self.tree[name])
        _, tested = self.verify(path, at, at - 1, unit, dict(selection, requirements=receipt["requirements"]),
                                refs[approval], base, selection["driver"], [spec])
        _require_close(started <= tested)
        self.bindings[phase] = path, base, selection["driver"]

    def reviewed_bytes(self, inspected):
        _require_close(len(inspected | self.required | {p for p, _ in self.inputs}) <= 256)
        missing = [oid for _, oid in self.inputs if oid not in self.blobs]
        self.blobs.update(_close_objects(self.root, missing, b"blob", self.budget))
        for (_, oid), sha in self.inputs.items():
            _require_close(_sha(self.blobs[oid]) == sha)


_NATIVE_PHASE = r"phase-[1-9][0-9]{0,3}[a-z]?"


def _other_reviewer(driver):
    return {"codex": "claude", "claude": "codex"}[driver]


def _literal_native_path(name):
    path = Path(name)
    return (path.parts and path.as_posix() == name and not path.is_absolute() and ".." not in path.parts
            and not any(part.casefold() == ".git" for part in path.parts) and not re.search(r"[\x00-\x1f\\]", name))


def _native_close_message(raw, path, planning):
    _, sep, message = raw.partition(b"\n\n")
    lines = message.decode().strip().split("\n")
    _require_close(sep and lines[0].strip())
    if re.match(r"^[\w.-]+\(", lines[0]):
        _require_close(re.fullmatch(r"[\w.-]+\(close\): \S.*", lines[0]))
    prefix = str(planning / "milestones") + "/"
    refs = [line for line in lines[1:] if line.strip().lower().startswith("record:") or
            line.strip().startswith(prefix) and re.search(r"/[0-9]{3}-[^/]+\.md$", line.strip())]
    _require_close(not refs or refs in ([str(path)], ["Record: " + str(path)]))


def _native_close(root, planning, candidate, tree, blobs, inspected, citations, budget):
    edge, path = candidate.edge, candidate.path
    history = _NativeHistory(root, edge.parent, budget)
    proof = _NativeProof(root, planning, candidate, tree, blobs, history, budget)
    folder = proof.home / "evidence" / "close"
    ruling = proof.notes / "close-ruling.md"
    grant = proof.notes / "close-delegation.md"
    verification, attestation = folder / "verification.json", folder / "attestation.json"
    for marker in ("dvt-decision", "dvt-close", "dvt-sweep"):
        _require_close(_declaration(proof.raw(path), marker, optional=True) is None)
    verdict = _decision(proof.raw(ruling))
    delegated = verdict.get("decision") == "delegated (auto=true) approved"
    allowed = {path, attestation, ruling}
    if delegated:
        allowed.add(grant)
    _require_close({path, attestation} <= edge.changes.keys() <= allowed
                   and all(status == b"A" and entry == tree[p] for p, (status, entry) in edge.changes.items())
                   and allowed - {path} <= citations.keys() and verification in citations
                   and (delegated or grant not in tree))
    plan_sha = proof.pin(proof.plan, proof.head)
    decision = dict(proof.unit, scope="close", plan_sha256=plan_sha, attestation_sha256=citations[attestation])
    if delegated:
        _require_close(_decision(proof.raw(grant)) == dict(decision, decision="owner delegated (auto=true)"))
        decision.update(decision="delegated (auto=true) approved", delegation_sha256=citations[grant])
    else:
        decision.update(decision="owner approved")
    _require_close(verdict == decision)
    contract = _declaration(proof.raw(proof.plan), "dvt-close")
    phases = contract["phases"]
    _require_close(contract.keys() == {"phases", "requirements", "questions", "slow"}
                   and isinstance(phases, list) and phases and all(re.fullmatch(_NATIVE_PHASE, p) for p in phases)
                   and len(phases) == len(set(phases)) and isinstance(contract["questions"], list)
                   and all(map(_nonblank, contract["questions"])))
    _require_close(_declaration(proof.raw(proof.plan), "dvt-prerequisites", optional=True) is None)
    mvp = _declaration(proof.raw(proof.plan), "dvt-mvp")
    _require_close(mvp.keys() == {"version", "outcome", "requirement", "command", "expected", "checkpoint", "core"}
                   and type(mvp["version"]) is int and mvp["version"] == 1 and isinstance(mvp["core"], list)
                   and mvp["core"] and mvp["core"] == phases[:len(mvp["core"])]
                   and all(_nonblank(mvp[k]) for k in ("outcome", "requirement", "command", "expected", "checkpoint")))
    inventory = sorted(p for p in history.paths if p.parent == proof.home and re.match(r"[0-9].*-.*\.md$", p.name))
    _require_close(all(re.fullmatch(r"[0-9]{3}-[A-Za-z0-9_.-]+\.md", p.name) and
                       "000" < p.name[:3] < path.name[:3] and p.stem[4:] != "close" for p in inventory)
                   and len({p.name[:3] for p in inventory}) == len(inventory)
                   and [p.stem[4:] for p in inventory if re.fullmatch(_NATIVE_PHASE, p.stem[4:])] == phases
                   and set(inventory) <= citations.keys())
    origins = [history.added(p) for p in inventory]
    _require_close(origins == sorted(origins) and not any(i >= origins[0] for i in history.merges))
    approvals = {p for p in tree if p.parent == proof.notes and re.fullmatch(_NATIVE_PHASE + "-approval.json", p.name)}
    _require_close(approvals == {proof.notes / (p + "-approval.json") for p in phases})

    # Resolve all prior record citations in one batch, including external phase evidence.
    required = {proof.project}
    if history.entry(_REVIEW_SETTINGS, proof.head):
        required.add(_REVIEW_SETTINGS)
    for prior in inventory:
        _, refs, _ = _close_record(proof.raw(prior), prior, prior.stem[4:], details=True)
        required.update(refs)
    _extend_close_tree(root, edge.revision, tree, blobs, inspected, required, budget)
    proof.load_history(phases, inspected)
    questions = set(contract["questions"])
    plan_record = None
    for prior, at in zip(inventory, origins):
        scope = prior.stem[4:]
        proof.records[prior] = fields, refs, sections = proof.record(prior, at)
        questions.update(line.strip() for line in sections["## Open questions"].splitlines()
                         if line.strip() not in ("", "None."))
        if scope == "plan":
            plan_record = prior
            gate, = fields.get("gate", fields.get("gates"))
            expected = f"{proof.plan} sha256 {plan_sha}"
            _require_close(refs[proof.plan] == plan_sha and gate["exit"] == "n/a -- ruling" and
                           gate["command"] in {f"ruling: {who} {action} {expected}"
                                              for who in ("owner", "delegated (auto=true)") for action in ("approved", "amended")})
            if gate["command"].startswith("ruling: delegated "):
                proof.intake_grant(at, dict(proof.unit, scope="plan", plan_sha256=plan_sha))
            selection = _declaration(proof.raw(proof.plan), "dvt-plan-review")
            _require_close(selection.keys() == {"driver"})
            plan_reviews = proof.notes / "reviews"
            rounds = {p.parent for p in tree if p.parent.parent == plan_reviews and re.fullmatch(r"plan-r\d+", p.parent.name)}
            _require_close(rounds == {plan_reviews / "plan-r1"})
            reviewed, _ = proof.review("plan", plan_reviews / "plan-r1", selection["driver"], [proof.plan], at)
            _require_close(reviewed < at and history.entry(proof.plan, reviewed) == tree[proof.plan])
        elif scope in phases:
            _require_close(plan_record is not None)
            proof.phase(prior, plan_record, mvp)
    proof.records[path] = proof.record(path, proof.head)
    terminal, base, driver = proof.bindings[phases[-1]]
    inputs = [proof.plan, *inventory, verification]
    row, tested = proof.verify(path, None, proof.head, proof.unit, contract, plan_sha, base, driver, inputs)
    _require_close(all(p.is_relative_to(proof.home) for p in history.delta(history.added(terminal), tested)))
    count = _native_sweep(questions, row["sweep"])
    proof.preserve_intake()
    proof.review_commands(proof.review_runs)
    proof.reviewed_bytes(inspected)
    _require_close(not candidate.later_paths.intersection(proof.required)
                   and not any(_REVIEW_SETTINGS in p.parents for p in candidate.later_paths))
    return {"count": count, "source": str(verification.relative_to(planning))}, proof.required


def _extend_close_tree(root, revision, tree, blobs, inspected, required, budget):
    inspected.update(required)
    _require_close(len(inspected) <= 256)
    external = required - tree.keys()
    if external:
        entries = _close_tree(root, revision, external, budget)
        _require_close(entries.keys() == external)
        tree.update(entries)
        blobs.update(_close_objects(root, [row.oid for row in entries.values() if row.oid not in blobs], b"blob", budget))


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
        if name != path and name.parent == directory and re.match(r"[0-9]{3}-", name.name):
            if name.name[:3] >= path.name[:3]:
                raise ValueError("ambiguous record number")
    if path.name.startswith("000-"):
        raise ValueError("invalid record number")

    kinds = {entry.oid: b"blob" for entry in tree.values()}
    for revision, _, entry in corrections:
        kinds[revision.encode()] = b"commit"
        kinds[entry.oid] = b"blob"
    kinds[edge.revision.encode()] = b"commit"
    objects = _close_objects(root, kinds, kinds, budget)
    close = objects[tree[path].oid]
    fields, citations, _ = _close_record(close, path, "close", details=True)
    if plan not in citations or path in citations or later_paths.intersection(citations):
        raise ValueError("incomplete or discontinuous close citations")
    _extend_close_tree(root, edge.revision, tree, objects, inspected, citations.keys(), budget)
    for name, sha in citations.items():
        if _sha(objects[tree[name].oid]) != sha:
            raise ValueError("citation digest mismatch")

    milestone_files = [name for name in tree if name.is_relative_to(directory)]
    native = (bool(fields.keys() & {"slow_gate", "slow_cadence"})
              or any(name.is_relative_to(directory / "evidence") or _native_path(name) for name in milestone_files)
              or any(_native_text(name, objects[tree[name].oid]) for name in milestone_files)
              or any(_external_native_signal(name, objects[tree[name].oid])
                     for name in citations if not name.is_relative_to(directory)))
    result = {"milestone": directory.name, "state": "closed", "revision": edge.revision,
              "record": path.relative_to(planning).as_posix()}
    message = objects[edge.revision.encode()]
    if native:
        _native_close_message(message, path, planning)
        result["residuals"], citations = _native_close(root, planning, candidate, tree, objects, inspected, citations, budget)
    else:
        _close_message(message, path, "close", planning)
        for changed, (status, entry) in edge.changes.items():
            if changed.is_relative_to(planning / "milestones"):
                if changed not in (path, plan) or status != b"A" or entry != tree[changed]:
                    raise ValueError("unsupported close introduction")
            if changed in citations and changed != plan:
                raise ValueError("cited earlier evidence changed at introduction")
        gates = [(g["command"], g["exit"]) for g in fields.get("gate", fields.get("gates"))]
        ruling = (f"ruling: owner approved {plan.as_posix()} sha256 {citations[plan]}", "n/a -- ruling")
        if len(gates) < 2 or [row for row in gates if not _ordinary_gate(*row)] != [ruling]:
            raise ValueError("missing or conflicting owner ruling")
        result["residuals"] = {"count": "unknown", "source": result["record"]}
    return result, citations, _sha(close), objects


def _check_disk_blob(content, oid, budget):
    budget.charge(len(content))
    algorithm = "sha1" if len(oid) == 40 else "sha256"
    blob = hashlib.new(algorithm, b"blob %d\0" % len(content))
    blob.update(content)
    if blob.hexdigest().encode() != oid:
        raise ValueError("worktree bytes differ")


def _check_archive_bytes(root, archives, sizes, budget):
    # Blob sizes are immutable across the two workspace observations.
    missing = dict.fromkeys(entry.oid for entry in archives.values() if entry.oid not in sizes)
    if missing:
        rows = budget.git(root, "cat-file", "--batch-check=%(objectsize)",
                          request=b"\n".join(missing) + b"\n").splitlines()
        sizes.update(zip(missing, map(int, rows), strict=True))

    # CRLF cleaning shortens the file. Other conversions can preserve length.
    attrs = budget.git(root, "check-attr", "--all", "-z", "--stdin",
                       request=b"\0".join(map(os.fsencode, archives)) + b"\0")
    fields = iter(_close_tokens([attrs]))
    transformed = {Path(os.fsdecode(name)) for name, attr, _ in zip(fields, fields, fields, strict=True)
                   if attr in (b"filter", b"ident", b"working-tree-encoding")}
    parents = set()
    for path, (mode, oid) in archives.items():
        disk = root / path
        if disk.parent not in parents:
            if disk.parent.resolve() != disk.parent:
                raise ValueError("linked archive directory")
            parents.add(disk.parent)
        info = disk.lstat()
        if mode == b"120000":
            if not stat.S_ISLNK(info.st_mode):
                raise ValueError("changed archive link")
            _check_disk_blob(os.readlink(os.fsencode(disk)), oid, budget)
        else:
            if (not stat.S_ISREG(info.st_mode) or info.st_size != sizes[oid]
                    or bool(info.st_mode & stat.S_IXUSR) != (mode == b"100755")):
                raise ValueError("changed archive file")
            if path in transformed:
                if info.st_size > budget.remaining:
                    raise ValueError("archive file exceeds lookup budget")
                _check_disk_blob(bounded_file(root, path), oid, budget)


def _close_workspace(root, head, paths, budget, tree, archive_sizes):
    # Compare the index directly to the pinned tree, then hash the disk bytes.
    # Status can trust stat-cache hits, assume-unchanged bits and clean filters.
    if len(tree) > 256:
        raise ValueError("worktree evidence exceeds lookup limit")
    if _REVIEW_SETTINGS in paths and _REVIEW_SETTINGS not in tree:
        settings = root / _REVIEW_SETTINGS
        _require_close(settings.resolve() == settings and not os.path.lexists(settings))
    directory = paths[0]
    subtree = directory.parent
    diff_options = ("--quiet", "--no-renames", "--no-ext-diff", "--no-textconv")
    budget.git(root, "diff-index", "--cached", *diff_options, "--ignore-submodules=none", head, "--", str(subtree))
    names = [str(subtree), *(str(path) for path in paths[1:] if not path.is_relative_to(subtree))]
    index = budget.git(root, "-c", "core.untrackedCache=false", "ls-files", "-v", "--stage", "--others",
                       "--exclude-standard", "-z", "--", *names)
    archives = {}
    seen = set()
    for row in index.split(b"\0")[:-1]:
        if not row.startswith(b"H "):
            raise ValueError("untracked, unmerged or hidden evidence")
        metadata, name = row[2:].split(b"\t", 1)
        mode, oid, stage = metadata.split()
        path = Path(os.fsdecode(name))
        if stage != b"0":
            raise ValueError("unmerged milestone entry")
        if path not in tree and subtree in path.parents and not path.is_relative_to(directory):
            if mode not in _REGULAR and mode != b"120000":
                raise ValueError("unsupported archive entry")
            archives[path] = _FileEntry(mode, oid)
            continue
        if tree.get(path) != _FileEntry(mode, oid) or path in seen:
            raise ValueError("staged evidence change")
        seen.add(path)
        disk = root / path
        if disk.resolve() != disk:
            raise ValueError("linked evidence")
        info = disk.stat()
        if (not stat.S_ISREG(info.st_mode) or bool(info.st_mode & stat.S_IXUSR) != (mode == b"100755")
                or info.st_size > min(file_limit(path), budget.remaining)):
            raise ValueError("changed evidence mode or oversized file")
        _check_disk_blob(bounded_file(root, path), oid, budget)
    if tree.keys() != seen:
        raise ValueError("staged evidence removal")
    if archives:
        _check_archive_bytes(root, archives, archive_sizes, budget)
        archive_roots = {subtree / path.relative_to(subtree).parts[0] for path in archives}
        # Even a raw diff can consult a clean filter for a racily clean index entry.
        keys = budget.git(root, "config", "--null", "--name-only", "--list").split(b"\0")
        overrides = []
        for key in set(keys):
            section, _, setting = key.rpartition(b".")
            if section.startswith(b"filter.") and setting in (b"clean", b"process", b"required"):
                if b"=" in key:
                    raise ValueError("filter name cannot be overridden unambiguously")
                overrides.extend(("-c", os.fsdecode(key) + ("=false" if setting == b"required" else "=")))
        budget.git(root, *overrides, "-c", "core.filemode=true", "-c", "core.trustctime=true",
                   "-c", "core.checkStat=default", "diff-files", *diff_options, "--ignore-submodules=all",
                   "--", *map(str, sorted(archive_roots)))


def _close_continuity(root, planning, candidate, evidence, *, head, budget):
    result, citations, digest, objects = evidence
    corrections = candidate.corrections
    start = int(candidate.path.name[:3])
    for count, (rev, path, entry) in enumerate(corrections, 1):
        if path != candidate.path.with_name(f"{start + count:03d}-close-records.md"):
            raise ValueError("correction sequence is discontinuous")
        _close_message(objects[rev.encode()], path, "close-records", planning)
        raw = objects[entry.oid]
        gates, refs = _close_record(raw, path, "close-records")
        if (refs != {candidate.path: digest} or len(gates) != 1
                or not _ordinary_gate(*gates[0]) or _correction_signal(raw, candidate.path)):
            raise ValueError("unsupported correction")
        result["corrections"] = {"count": count, "latest": path.relative_to(planning).as_posix()}

    directory = candidate.path.parent
    paths = [directory, *(path for path in citations if not path.is_relative_to(directory))]
    tree = _close_tree(root, head, paths, budget)
    archive_sizes = {}
    for _ in range(2):
        _close_workspace(root, head, paths, budget, tree, archive_sizes)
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
