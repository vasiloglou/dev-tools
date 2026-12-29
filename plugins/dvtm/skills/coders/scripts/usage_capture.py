#!/usr/bin/env python3
"""Bind and retain opt-in local usage for interactive turns and reviews."""

import argparse
from collections import Counter
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
import fcntl
import hashlib
from functools import cache
import json
import os
from pathlib import Path
import re
import secrets
import selectors
import signal
import subprocess
import sys
import tempfile
import time

import usage_accounting as history


SLUG = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,95}")
PHASE = re.compile(r"phase-[0-9]+[a-z]?")
ROLES = ("implementation", "planning", "verification", "repair", "orchestration", "review", "trial", "subagent")
END_EVENTS = {"Stop": "completed", "Interrupt": "interrupted", "StopFailure": "failed",
              "SessionEnd": "interrupted", "SubagentStop": "completed"}
PROBE = re.compile(r"dvt-capture-probe:[0-9a-f]{32}")
PROBE_SECONDS = 600
PROBE_TURNS = 16
PROBE_FIELDS = {"challenge", "worktree", "issued", "outcome", "trace"}
# Generated from the capture_probe_matches preconditions of the reliable-delivery phase 1 model.
PROBE_RULE = {'admit': {'freshness': 'current', 'correlation': 'equal', 'use': 'unused'}, 'match': {'checkout': 'equal'}}


class JournalSetupError(ValueError):
    """A reviewer has not started because its optional journal could not be opened."""


def now():
    return datetime.now(timezone.utc).isoformat()


def private_path(path, worktree=None):
    path = path.expanduser().absolute()
    if path.is_symlink() or path.parent.resolve() != path.parent:
        raise ValueError("usage journal path must not use a symbolic link")
    if worktree and any(path.is_relative_to(root) for root in history.worktree_roots(worktree)):
        raise ValueError("usage journal must be outside the project's worktrees")
    return path


@contextmanager
def private_lock(path, *, delegated=False):
    """Hold the exclusive lock beside a private file."""
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if path.parent.stat().st_mode & 0o077:
        raise ValueError("usage journal directory must be private")
    lock_path = path.with_name(path.name + ".lock")
    if delegated:
        history.private_directory(path.parent)
        if lock_path.exists() or lock_path.is_symlink():
            history.private_regular(lock_path.lstat())
    flags = os.O_RDWR | os.O_NOFOLLOW | os.O_CREAT | os.O_NONBLOCK
    with os.fdopen(os.open(lock_path, flags, 0o600), "rb+") as lock:
        if delegated:
            history.private_regular(os.fstat(lock.fileno()))
        if os.fstat(lock.fileno()).st_mode & 0o077:
            raise ValueError("usage journal lock must be private")
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


@contextmanager
def transaction(location, worktree, *, delegated=False, launches=False):
    delegated = delegated or launches
    path = private_path(location, worktree)
    with private_lock(path, delegated=delegated):
        if launches:
            state = history.read_launches(path, create=True)
        else:
            state = history.read_delegated(path, create=True) if delegated else history.read_capture_state(path)
        yield state
        if launches:
            history.validate_launches(state)
        atomic_json(path, state, delegated=delegated, recoverable=launches)


def atomic_json(path, state, *, delegated, recoverable=False):
    if recoverable:
        # A crash before replace leaves only this claim's locked staging file.
        pending = path.with_name(".launch-stage-" + history.digest(str(path)))
        flags = os.O_CREAT | os.O_WRONLY | os.O_NOFOLLOW | os.O_NONBLOCK
        if os.path.lexists(pending):
            history.private_regular(pending.lstat())
        fd = os.open(pending, flags, 0o600)
    else:
        fd, name = tempfile.mkstemp(prefix=".usage-capture-", dir=path.parent)
        pending = Path(name)
    with os.fdopen(fd, "wb") as stream:
        if recoverable:
            history.private_regular(os.fstat(fd))
            stream.truncate(0)
        try:
            stream.write(history.serialize(state))
            stream.flush()
            os.fsync(stream.fileno())
            if delegated:
                history.private_directory(path.parent)
                if path.exists() or path.is_symlink():
                    history.private_regular(path.lstat())
            pending.replace(path)
            if delegated:
                directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
                try:
                    os.fsync(directory)
                finally:
                    os.close(directory)
        finally:
            pending.unlink(missing_ok=True)


# Generated attribution rules
# Generated from .devtools/automatic-usage/{model,context}.orm.yaml.
SCOPE_RULES = {
    "attribute_milestone": {
        "milestones": "one"
    },
    "attribute_phase": {
        "milestones": "one",
        "phases": "one",
        "spec": "present"
    },
    "planning_root": {
        "settings_roots": "one",
        "absolute_paths": "none",
        "parent_segments": "none",
        "symlinks": "none"
    },
    "invocation_scope": {
        "namespace": "shipped_or_absent",
        "plan": "present",
        "close_record": "absent",
        "phase_record": "absent",
        "committed_completion": "absent"
    },
    "branch_eligible": {
        "request": "prose",
        "base_branch": "distinct",
        "unit": "matching",
        "approval_format": "supported",
        "decision": "approved",
        "plan_digest": "matching",
        "spec_digest": "matching",
        "progress_action": "active_or_absent",
        "progress_digest_mismatches": "none",
        "phase_record": "absent",
        "close_record": "absent"
    },
    "automatic_binding": {
        "opt_in": "yes",
        "binding_kind": "automatic",
        "journal_state": "supported"
    },
    "restore_reporting": {
        "saved_opt_in": "matching",
        "assignment": "matching",
        "activation": "current",
        "completion": "verified",
        "latest_driver": "matching",
        "open_drivers": "none"
    },
    "review_binding": {
        "intent": "review",
        "review_assignment": "explicit",
        "review_project": "matching"
    },
    "renew_activation": {
        "saved_reporting": "matching",
        "role_change": "yes"
    },
    "project_binding": {
        "journal_project": "matching",
        "repository_family": "matching"
    },
    "branch_snapshot": {
        "approval_blob": "matching",
        "plan_blob": "matching",
        "spec_blob": "matching",
        "progress_blob": "matching",
        "terminal_record": "absent"
    },
    "module_reference": {
        "separator": "double_colon",
        "namespace_kind": "foreign",
        "marker": "code",
        "identifier": "valid"
    },
    "ordinary_noun": {
        "noun": "common",
        "decoration": "plain",
        "separator": "none",
        "continuation": "present"
    },
    "governed_final": {
        "policy": "committed"
    },
    "legacy_final": {
        "policy": "absent"
    },
    "prior_opt_in": {
        "reporting_marker": "matching",
        "marker_order": "earlier"
    },
    "abandon_turn": {
        "selected_run": "unique",
        "driver_status": "open",
        "driver_role": "implementation",
        "saved_marker": "matching",
        "manual_override": "matching"
    },
    "recover_open": {
        "recovery_status": "open",
        "driver_role": "implementation",
        "requested_scope": "matching",
        "manual_override": "matching",
        "saved_marker": "matching"
    }
}
# End attribution rules


def scope_verdicts(**facts):
    return {operation for operation, required in SCOPE_RULES.items() if required.items() <= facts.items()}


def unique_scope(candidates, *, spec="present"):
    names = {name for name, _ in candidates}
    phases = {phase for _, phase in candidates if phase}
    facts = {key: "one" if len(values) == 1 else "many" if values else "none"
             for key, values in (("milestones", names), ("phases", phases))}
    verdicts = scope_verdicts(spec=spec, **facts)
    if not names or "attribute_milestone" not in verdicts:
        return None, None
    phase = next(iter(phases)) if phases and "attribute_phase" in verdicts else None
    return next(iter(names)), phase


_SCOPE_DOC_LIMIT = 4 * 1024 * 1024
_SCOPE_NAME = r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}"
_SCOPE_NUMBER = r"[1-9][0-9]{0,3}[a-z]?"
_SCOPE_COMMAND = re.compile(
    r"[/@$]?(?:(?P<namespace>[A-Za-z0-9_-]+):)?process-"
    rf"(?:milestone|(?:milestone-)?phase[ \t]+(?:phase-)?(?P<number>{_SCOPE_NUMBER}))"
    rf"[ \t]+(?P<name>{_SCOPE_NAME})(?:[ \t]+auto(?:=true|=false)?)?"
)
_WORKFLOW_SKILLS = frozenset("""
    coders commit-checks components dependency-exposure dev-handoff dev-takeover disk-cleanup
    gnd-application gnd-existing-applications handle-issue phase-tests process-milestone
    process-milestone-phase process-phase process-roadmap process-roadmap-phase review-panel
    review-pr route-roadmap-phase start-milestone workflow-routing
""".split())
# Skip only structural decoration when deciding where a bare command can start.
_LIST_PREFIX = re.compile(r"\[(?:[ xX]|\d+|[A-Za-z])\]|\((?:\d+|[A-Za-z])\)|(?:\d+|[A-Za-z])[.)](?=\s)")
_DECORATION = re.compile(r"[^\w./@$:\\~+-]|[-+](?=\s)")
# Keep contiguous paths, variables, usernames and URLs together for whole-token matching.
_REQUEST_TOKEN = re.compile(r"[\w./@$:\\~+?=#%&-]+")
_NAMESPACES = {"dvtm", "dvtp"}


# A home-prefixed head needs a paired tilde. Limit lookahead to command
# arguments: a number, a name, or a numbered name, optionally followed by auto.
_HOME_ARGS = re.compile(
    rf"[ \t]+(?:(?:phase-)?{_SCOPE_NUMBER}[ \t]+)?{_SCOPE_NAME}"
    r"(?:[ \t]+auto(?:=true|=false)?)?"
)
_HOME_CLOSE = re.compile(r"~[_~.?:]*")


def request_start(prompt, offset):
    while marker := _LIST_PREFIX.match(prompt, offset) or _DECORATION.match(prompt, offset):
        offset = marker.end()
    return offset


def workflow_request(prompt) -> str | None:
    start = request_start(prompt, 0)
    namespace_end = None
    for token in _REQUEST_TOKEN.finditer(prompt, start):
        raw = token.group().lower().rstrip(".?")
        if raw.startswith("~/") and not raw.rstrip("_.?:").endswith("~"):
            args = _HOME_ARGS.match(prompt, token.end())
            close = args and _HOME_CLOSE.match(prompt, args.end())
            if not close or _REQUEST_TOKEN.match(prompt, close.end()):
                continue

        value = raw.lstrip("_~").rstrip("._~?")
        wrapped = value != raw
        if not value and token.start() == start:
            start = request_start(prompt, token.end())
            continue
        if value.startswith("#"):
            marked = value.lstrip("#_~")
            if marked.startswith(("/", "@", "$")):
                value = marked
        sigil = value.startswith(("/", "@", "$"))
        head, colon, tail = (value[1:] if sigil else value).partition(":")
        head = head.lstrip("_~").rstrip("._~?")
        qualified = tail.lstrip(":").partition(":")[0].lstrip("_~").rstrip("._~?")
        if colon and re.fullmatch(r"[\w-]+", head) and (qualified in _WORKFLOW_SKILLS or head in _WORKFLOW_SKILLS):
            # Rust's $crate is a macro path root. Other command sigils still reserve the turn.
            if "module_reference" in scope_verdicts(
                separator="double_colon" if tail.startswith(":") and not tail.startswith("::") else "other",
                namespace_kind="shipped" if head in _NAMESPACES else "foreign",
                marker="code" if not sigil or (value.startswith("$") and head == "crate") else "explicit",
                identifier="valid" if head.isidentifier() and qualified.isidentifier() else "other",
            ):
                namespace_end = None
                continue
            if qualified in _WORKFLOW_SKILLS:
                return qualified
        follows_namespace = namespace_end is not None and prompt[namespace_end:token.start()].isspace()
        namespace_end = None
        if head in _NAMESPACES:
            if sigil or colon:
                return head
            if token.start() == start:
                namespace_end = token.end()
            continue
        if head not in _WORKFLOW_SKILLS:
            continue
        if sigil or follows_namespace:
            return head
        if token.start() == start:
            if "ordinary_noun" not in scope_verdicts(
                noun="common" if head in ("coders", "components") else "other",
                decoration="wrapped" if wrapped else "plain",
                separator="colon" if colon else "none",
                continuation="present" if prompt[token.end():].strip() else "absent",
            ):
                return head
    return None


def scope_bytes(path, limit=_SCOPE_DOC_LIMIT, *, optional=False):
    if path.resolve() != path:
        raise ValueError("redirected scope evidence")
    try:
        info = path.stat()
    except FileNotFoundError:
        if optional:
            return None
        raise
    if not path.is_file() or info.st_size > limit:
        raise ValueError("invalid scope file")
    with path.open("rb") as source:
        raw = source.read(limit + 1)
    if len(raw) > limit:
        raise ValueError("oversized scope file")
    return raw


def scope_object(raw):
    def fields(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError("duplicate scope field")
        return obj

    obj = json.loads(raw.decode("utf-8"), object_pairs_hook=fields)
    if not isinstance(obj, dict):
        raise ValueError("expected scope object")
    return obj


def scope_relative(value):
    if (not isinstance(value, str) or not value.strip() or re.search(r"[:\\*?\[\]\x00-\x1f]", value)
            or any(part.casefold() in ("", ".", ".git") for part in value.lstrip("/").split("/"))):
        raise ValueError("invalid planning path")
    return Path(value)


def scope_settings(worktree):
    """Identify the project settings and companions delivered by sync."""
    yield worktree / ".devtools/phase_tool.settings.json", None, False
    receipt = scope_bytes(worktree / ".devtools-receipt.json", optional=True)
    if receipt is None:
        # Without a sync receipt, only project settings identify the planning root.
        return
    files = scope_object(receipt).get("files")
    if not isinstance(files, dict):
        raise ValueError("invalid sync inventory")
    companions = set()
    origin_script = "skills/phase/process-phase/scripts/phase_tool.py"
    for label, row in files.items():
        if not isinstance(row, dict):
            raise ValueError("invalid sync entry")
        origin = row.get("origin")
        if origin != origin_script:
            continue
        relative = scope_relative(label)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("unsafe sync destination")
        delivered = worktree / relative
        if history.digest(scope_bytes(delivered)) != row.get("sha256"):
            raise ValueError("changed sync evidence")
        companions.add(delivered.with_suffix(".settings.json"))
    for path in sorted(companions):
        row = files.get(path.relative_to(worktree).as_posix())
        if row is not None and (row.get("origin") != "settings" or not isinstance(row.get("sha256"), str)):
            raise ValueError("invalid synced settings entry")
        yield path, row and row["sha256"], True


def scope_planning_dir(worktree):
    directories = set()
    for path, digest, synced in scope_settings(worktree):
        raw = scope_bytes(path, 65536, optional=digest is None)
        if raw is None:
            if synced:
                directories.add(Path(".planning"))
            continue
        if digest is not None and history.digest(raw) != digest:
            raise ValueError("changed synced settings")
        directories.add(scope_relative(scope_object(raw).get("planning_dir", ".planning")))
    if not directories:
        directories.add(Path(".planning"))
    absolute = any(path.is_absolute() for path in directories)
    parents = any(".." in path.parts for path in directories)
    # Check links only after lexical containment, including the milestones directory.
    linked = False
    if not absolute and not parents:
        for directory in directories:
            milestones = worktree / directory / "milestones"
            if milestones.resolve() != milestones:
                linked = True
    if "planning_root" not in scope_verdicts(
        settings_roots="one" if len(directories) == 1 else "many",
        absolute_paths="present" if absolute else "none",
        parent_segments="present" if parents else "none", symlinks="present" if linked else "none",
    ):
        raise ValueError("unresolved planning directory")
    return next(iter(directories)).as_posix()


def scope_record(home, label):
    if not label:
        return "absent"
    pattern = re.compile(r"[0-9]{3}-" + re.escape(label) + r"\.md")
    return "present" if any(pattern.fullmatch(path.name) for path in home.iterdir()) else "absent"


def progress_evidence(raw, unit, approval):
    if raw is None:
        return "active_or_absent", "none"
    current = scope_object(raw)
    action, digest = current.get("action"), current.get("approval_sha256")
    if (not unit.items() <= current.items() or action not in ("start", "resume", "amend", "pause")
            or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest)):
        raise ValueError("invalid progress for matching branch")
    return ("paused" if action == "pause" else "active_or_absent",
            "none" if digest == history.digest(approval) else "present")


def exact_scope_path(parent, name):
    """Reject case aliases, including a misnamed spec on case-sensitive filesystems."""
    if parent.resolve() != parent:
        raise ValueError("redirected scope directory")
    alias = False
    folded = name.casefold()
    for entry in parent.iterdir():
        if entry.name == name:
            return entry
        if entry.name.casefold() == folded:
            alias = True
    if alias:
        raise ValueError("scope evidence spelling differs")
    return parent / name


def scope_project(worktree):
    if history.git(worktree, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise ValueError("incomplete project history")
    roots = history.git(worktree, "rev-list", "--max-parents=0", "--max-count=2", "HEAD").decode().splitlines()
    if len(roots) != 1:
        raise ValueError("ambiguous project root")
    return roots[0]


def scope_tree(directory, revision):
    """Read immediate tree entries without loading unbounded or redirected blobs."""
    entries = {}
    for item in history.git(directory, "ls-tree", "-z", revision).split(b"\0"):
        if item:
            meta, name = item.split(b"\t", 1)
            mode, _, oid = meta.split()
            entries[os.fsdecode(name)] = oid if mode in (b"100644", b"100755") else None
    return entries


def checkout_bytes(path, raw, entries):
    """Allow only Git's LF to CRLF checkout conversion, never a different blob."""
    if raw and b"\r\n" in raw and blob_state(entries, path.name, raw) != "matching":
        canonical = raw.replace(b"\r\n", b"\n")
        if blob_state(entries, path.name, canonical) == "matching":
            eol = history.git(path.parent, "ls-files", "--eol", "-z", "--", path.name).partition(b"\t")[0]
            if eol.startswith(b"i/lf") and b"w/crlf" in eol and (
                    b"eol=crlf" in eol or not history.git(
                        path.parent, "diff", "--no-ext-diff", "--no-textconv", "--name-only", "HEAD", "--", path.name)):
                return canonical
    return raw


def blob_state(entries, name, raw):
    if raw is None:
        return "matching" if name not in entries else "different"
    oid = entries.get(name)
    if not oid:
        return "different"
    digest = hashlib.new("sha256" if len(oid) == 64 else "sha1", usedforsecurity=False)
    digest.update(f"blob {len(raw)}\0".encode())
    digest.update(raw)
    return "matching" if digest.hexdigest().encode() == oid else "different"


def branch_scopes(home, branch, plan, planning_dir=".planning", *, request, project_root, revision, close_record):
    """Yield open, current approvals. Unknown branch relevance invalidates the scan."""
    required = SCOPE_RULES.get("branch_eligible", {})
    if close_record != required.get("close_record"):
        return
    notes = home / "notes"
    project = None
    for path in notes.iterdir():
        if not path.name.endswith("-approval.json"):
            continue
        phase = path.name.removesuffix("-approval.json")
        if not re.fullmatch("phase-" + _SCOPE_NUMBER, phase):
            continue
        phase_record = scope_record(home, phase)
        if phase_record != required.get("phase_record"):
            continue
        raw = scope_bytes(path, 1024 * 1024)
        approval = scope_object(raw)
        owner = approval.get("branch")
        if not isinstance(owner, str) or not owner.strip() or re.search(r"[\s\x00-\x1f]", owner):
            raise ValueError("unknown approval branch")
        if owner != branch:
            continue
        if project is None:
            project = project_root()
            committed = scope_tree(notes, revision())
            terminal = scope_tree(home, revision())
            plan_bytes = checkout_bytes(plan, scope_bytes(plan), committed)
            plan_digest = history.digest(plan_bytes)
        recorded_project = approval.get("project")
        if not isinstance(recorded_project, str) or not re.fullmatch("[0-9a-f]{%d}" % len(project), recorded_project):
            raise ValueError("unknown approval project")
        if recorded_project != project:
            continue
        unit = dict(project=project, planning_dir=planning_dir, milestone=home.name, phase=phase)
        progress_name = f"{phase}-progress.json"
        progress = scope_bytes(notes / progress_name, 65536, optional=True)
        progress = checkout_bytes(notes / progress_name, progress, committed)
        raw = checkout_bytes(path, raw, committed)
        action, mismatches = progress_evidence(progress, unit, raw)
        spec_name = f"{phase}-spec.md"
        spec = scope_bytes(exact_scope_path(notes, spec_name), optional=True)
        spec = checkout_bytes(notes / spec_name, spec, committed)
        finished = any(re.fullmatch(rf"[0-9]{{3}}-(close|{phase})\.md", name) for name in terminal)
        if "branch_snapshot" not in scope_verdicts(
            approval_blob=blob_state(committed, path.name, raw),
            plan_blob=blob_state(committed, plan.name, plan_bytes),
            spec_blob=blob_state(committed, spec_name, spec),
            progress_blob=blob_state(committed, progress_name, progress),
            terminal_record="present" if finished else "absent",
        ):
            continue
        base = approval.get("base_branch")
        if "branch_eligible" in scope_verdicts(
            request=request,
            base_branch="distinct" if isinstance(base, str) and base.strip() and base != branch else "invalid",
            unit="matching" if unit.items() <= approval.items() else "different",
            approval_format="supported" if approval.get("format") in (
                "milestone-phase/1", "milestone-phase/2", "milestone-phase/3") else "other",
            decision="approved" if approval.get("decision") in ("owner approved", "delegated (auto=true) approved") else "other",
            plan_digest="matching" if plan_digest == approval.get("plan_sha256") else "different",
            spec_digest="matching" if spec is not None and history.digest(spec) == approval.get("spec_sha256") else "different",
            progress_action=action, progress_digest_mismatches=mismatches,
            phase_record=phase_record, close_record=close_record,
        ):
            yield home.name, phase


def disputed_scopes(worktree, root, revision, branch, project):
    """A locally changed committed approval can limit credit, never supply it."""
    prefix = root.relative_to(worktree).as_posix() + "/"
    changed = history.git(worktree, "diff", "--no-ext-diff", "--no-textconv", "--no-renames",
                          "--name-only", "-z", revision, "--", prefix)
    disputed = set()
    for item in changed.split(b"\0"):
        parts = os.fsdecode(item).removeprefix(prefix).split("/")
        if len(parts) != 3 or parts[1] != "notes" or not re.fullmatch(_SCOPE_NAME, parts[0]):
            continue
        name, _, filename = parts
        match = re.fullmatch(rf"(phase-{_SCOPE_NUMBER})-(?:approval\.json|spec\.md|progress\.json)", filename)
        if match or filename == name + "-plan.md":
            disputed.add((name, match[1] if match else None))

    for name, requested in disputed:
        home = root / name
        if home.is_dir() and scope_record(home, "close") == "present":
            continue
        location = prefix + name
        tree = history.git(worktree, "ls-tree", "-r", "-z", revision, "--", location + "/")
        entries = {}
        for item in tree.split(b"\0"):
            if item:
                meta, path = item.split(b"\t", 1)
                entries[os.fsdecode(path).removeprefix(location + "/")] = meta.split()[-1]
        for path, oid in entries.items():
            match = re.fullmatch(rf"notes/(phase-{_SCOPE_NUMBER})-approval\.json", path)
            if not match or requested and match[1] != requested:
                continue
            phase = match[1]
            if any(re.fullmatch(rf"[0-9]{{3}}-(close|{phase})\.md", label) for label in entries):
                continue
            if home.is_dir() and scope_record(home, phase) == "present":
                continue
            if int(history.git(worktree, "cat-file", "-s", oid)) > 1024 * 1024:
                raise ValueError("oversized committed approval")
            approval = scope_object(history.git(worktree, "cat-file", "blob", oid))
            if approval.get("branch") == branch and approval.get("project") == project:
                yield name, phase


def automatic_scope(worktree, prompt):
    """Freeze the named request or, for prose, the unique supported branch context."""
    if not isinstance(prompt, str) or not prompt.strip():
        return None, None
    prompt = prompt.strip()
    command = _SCOPE_COMMAND.fullmatch(prompt)
    if not command:
        request = "workflow" if workflow_request(prompt) is not None else "prose"
        required = SCOPE_RULES.get("branch_eligible", {})
        if request != required.get("request"):
            return None, None
    try:
        planning_dir = scope_planning_dir(worktree)
        root = worktree / planning_dir / "milestones"
        if command:
            name, number = command["name"], command["number"]
            phase = "phase-" + number if number else None
            home = exact_scope_path(root, name)
            notes = exact_scope_path(home, "notes")
            plan = scope_bytes(exact_scope_path(notes, f"{name}-plan.md"), optional=True)
            terminal = scope_tree(home, "HEAD")
            finished = any(re.fullmatch(rf"[0-9]{{3}}-(close|{phase or 'close'})\.md", entry) for entry in terminal)
            if "invocation_scope" not in scope_verdicts(
                committed_completion="present" if finished else "absent",
                namespace="shipped_or_absent" if command["namespace"] in (None, "dvtm", "dvtp") else "other",
                plan="present" if plan is not None else "absent", close_record=scope_record(home, "close"),
                phase_record=scope_record(home, phase),
            ):
                return None, None
            spec = phase and scope_bytes(exact_scope_path(notes, f"{phase}-spec.md"), optional=True)
            return unique_scope({(name, phase)}, spec="present" if spec is not None else "absent")

        ref = history.git(worktree, "symbolic-ref", "--quiet", "HEAD").decode().rstrip("\n")
        if not ref.startswith("refs/heads/") or ref == "refs/heads/":
            return None, None
        branch = ref.removeprefix("refs/heads/")

        @cache
        def revision():
            return history.git(worktree, "rev-parse", "--verify", "HEAD").decode().strip()

        @cache
        def project_root():
            return scope_project(worktree)

        candidates = set()
        for home in root.iterdir():
            if not re.fullmatch(_SCOPE_NAME, home.name):
                continue
            if home.is_symlink():
                raise ValueError("redirected milestone")
            if not home.is_dir():
                continue
            close_record = scope_record(home, "close")
            if close_record != required.get("close_record"):
                continue
            notes = exact_scope_path(home, "notes")
            if not notes.is_dir():
                continue
            plan = exact_scope_path(notes, f"{home.name}-plan.md")
            if plan.resolve() != plan:
                raise ValueError("redirected plan")
            if plan.is_file():
                candidates.update(branch_scopes(home, branch, plan, planning_dir, request=request,
                                                project_root=project_root, revision=revision, close_record=close_record))
        # A disputed approval only participates in the uniqueness counts after
        # at least one unchanged, eligible approval has supplied positive evidence.
        if candidates:
            candidates.update(disputed_scopes(worktree, root, revision(), branch, project_root()))
        if candidates and (history.git(worktree, "rev-parse", "--verify", "HEAD").decode().strip() != revision()
                           or history.git(worktree, "symbolic-ref", "--quiet", "HEAD").decode().strip() != ref):
            return None, None
        return unique_scope(candidates)
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError):
        return None, None


def binding_kind(binding):
    if not isinstance(binding, dict) or set(binding) - {"activation", "family"} != {"project", "milestone", "phase", "role"}:
        return None
    project = binding["project"]
    if "family" in binding and (not isinstance(binding["family"], str) or not history.SHA.fullmatch(binding["family"])):
        return None
    if not isinstance(project, str) or not history.SHA.fullmatch(project):
        return None
    activation = binding.get("activation")
    if "activation" in binding and (not isinstance(activation, str) or not activation):
        return None
    milestone, phase = binding["milestone"], binding["phase"]
    if activation and milestone is None and phase is None and binding["role"] == "unknown":
        try:
            history.delegated_time(activation)
        except (ValueError, OverflowError):
            return None
        return "automatic"
    if (binding["role"] in ROLES and isinstance(milestone, str) and SLUG.fullmatch(milestone)
            and (phase is None or isinstance(phase, str) and PHASE.fullmatch(phase))):
        return "manual"
    return None


def binding_verdicts(binding, *, opted_in):
    kind = binding_kind(binding)
    return scope_verdicts(
        opt_in="yes" if opted_in else "no",
        binding_kind=kind or "invalid",
        journal_state="supported" if kind else "unsupported",
    )


def matches_capture_project(record, project, family, *, allow_legacy):
    """A missing family can predate first opt-in. Never substitute a different stored family."""
    compatible = (allow_legacy if "family" not in record
                  else family is not None and record["family"] == family)
    return "project_binding" in scope_verdicts(
        repository_family="matching" if compatible else "different",
        journal_project="matching" if record.get("project") == project else "different",
    )


def capture_binding(state, key, worktree):
    fixed = state["worktrees"]
    if key in fixed:
        binding = fixed[key]
    else:
        entries = state.get("automatic")
        binding = entries.get(key) if isinstance(entries, dict) else None
    if not (key in fixed and binding_kind(binding) == "manual"):
        if "automatic_binding" not in binding_verdicts(binding, opted_in=binding is not None):
            return None
    project, family = history.capture_identity(worktree)
    # Legacy manual and null bindings live in worktrees. A separate automatic
    # marker must be re-armed if it predates repository identity.
    if matches_capture_project(binding, project, family, allow_legacy=key in fixed):
        return binding
    return None


def saved_reporting(marker, project, family):
    return (binding_kind(marker) == "automatic" and family is not None
            and marker.get("family") == family and marker["project"] == project)


def arm(location, repo, milestone, phase, role):
    automatic = milestone is None and phase is None and role == "unknown"
    if not automatic and (not SLUG.fullmatch(milestone or "") or
                          phase is not None and not PHASE.fullmatch(phase) or role not in ROLES):
        raise ValueError("invalid milestone, phase or role")
    worktree = history.git_owner(repo.resolve())
    if worktree is None:
        raise ValueError("arm requires a Git worktree")
    with transaction(location, worktree) as state:
        key = history.digest(str(worktree))
        previous = capture_binding(state, key, worktree) or {}
        migrate = key in state["worktrees"] and binding_kind(previous) == "automatic"
        project, family = history.capture_identity(worktree, create=automatic or migrate)
        binding = {"milestone": milestone, "phase": phase, "role": role, "project": project}
        if family:
            binding["family"] = family
        markers = state.get("automatic")
        marker = markers.get(key) if isinstance(markers, dict) else None
        matching = saved_reporting(marker, project, family)
        verdicts = scope_verdicts(saved_reporting="matching" if matching else "missing",
                                  role_change="yes" if previous and previous["role"] != role else "no")
        same_assignment = all(previous.get(k) == binding[k] for k in ("project", "milestone", "phase"))
        activation = previous.get("activation") if same_assignment and "renew_activation" not in verdicts else None
        binding["activation"] = activation or now()
        if automatic and "automatic_binding" not in binding_verdicts(binding, opted_in=automatic):
            raise ValueError("unsupported automatic binding")
        if automatic or migrate:
            entries = state.setdefault("automatic", {})
            if not isinstance(entries, dict):
                raise ValueError("invalid automatic bindings")
            entries[key] = binding if automatic else {**previous, "family": family}
        if automatic:
            state["worktrees"].pop(key, None)
        else:
            state["worktrees"][key] = binding


def driver_coverage(run):
    rows = [row for row in run["observations"] if row.get("role") == "implementation"]
    return {"id": run["id"], "status": run["status"], "observations": len(rows),
            "tokens": history.summarize(rows),
            "trace_issues": {key: count for key, count in run.get("issues", {}).items() if count}}


def _other_worktree_open(state, *, worktree, project, harness, identity) -> bool:
    local_key = history.digest(str(worktree))
    rows = Counter()
    expected = dict(status="open", role="implementation", project=project, harness=harness, session=identity)
    for run in state["runs"]:
        if not isinstance(run, dict) or any(run.get(k) != v for k, v in expected.items()):
            continue
        key = run.get("worktree")
        if not isinstance(key, str) or key == local_key:
            continue
        binding = state["worktrees"].get(key)
        if isinstance(binding, dict) and run.get("activation") and all(
                k in binding and k in run and binding[k] == run[k]
                for k in ("project", "milestone", "phase", "role", "activation")):
            rows[key] += 1
    if not rows:
        return False

    matches = 0
    try:
        for root in history.worktree_roots(worktree):
            try:
                key = history.digest(str(root))
            except UnicodeEncodeError:
                continue  # This path cannot have a journal key.
            count = rows[key]
            if not count or not root.is_dir():
                continue
            owner = history.git_owner(root)
            if owner is None:
                return False
            if owner == root and history.project_identity(root) == project:
                matches += count
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError):
        return False
    return matches == 1


def peers(state, run):
    """Other sessions can take over only within the same implementation activation."""
    keys = ("project", "worktree", "milestone", "phase", "activation", "role")
    return (other for other in state["runs"] if other is not run
            and not other.get("replaced") and all(other.get(k) == run[k] for k in keys))


def admit(state, run, scope, revision):
    """Replace the implementation admission, even on a change of driver session."""
    if run.get("replaced"):
        raise ValueError("start a fresh implementation turn after takeover")
    for other in peers(state, run):
        if "governed" in other or other["status"] == "open":
            other["replaced"] = True
    run["governed"] = dict(scope=scope, revision=revision)


def trace_path(raw_path, root):
    """The event's transcript path when it is canonical and under the authorized trace root."""
    if not isinstance(raw_path, str) or not raw_path or root is None:
        return None
    path, allowed = Path(raw_path), root.expanduser().resolve()
    if not path.is_absolute() or path.resolve() != path or not path.is_relative_to(allowed):
        return None
    return path


def claude_current_prompt(recorded):
    """Read the current prompt ID from the transcript the submit hook recorded for this run.

    Fail closed: a user row without a prompt ID or a line that does not parse leaves no current prompt.
    """
    if not isinstance(recorded, str) or not recorded:
        return None
    path = Path(recorded)
    if not path.is_absolute() or path.is_symlink() or path.resolve() != path or not path.is_file():
        return None
    prompt = None
    with path.open("rb") as stream:
        for raw in stream:
            if not raw.strip():
                continue
            try:
                entry = history.decode(raw)
            except (ValueError, UnicodeError):
                return None
            if entry.get("type") == "user":
                value = entry.get("promptId")
                prompt = value if isinstance(value, str) and value.strip() else None
    return prompt


def current_driver_turn(harness, run, current_turn):
    value = os.environ.get("DVT_CURRENT_TURN") if current_turn is None else current_turn
    if not value and harness == "claude":
        # Claude Code names each prompt in its hooks (prompt_id) and transcript (promptId). Read only
        # the transcript the submit hook recorded, never a path the caller supplies.
        value = claude_current_prompt(run.get("transcript"))
    return identifier(harness, value)


def check_phase(location, repo, milestone, phase, harness, session, completed, list_runs, *, final=None, current_turn=None):
    worktree = history.git_owner(repo.resolve())
    if worktree is None:
        raise ValueError("phase check requires a Git worktree")
    path = private_path(location, worktree)
    if path.parent.exists() and path.parent.stat().st_mode & 0o077:
        raise ValueError("usage journal directory must be private")
    state = history.read_capture_state(path)
    key = history.digest(str(worktree))
    binding = state["worktrees"].get(key, {})
    project, family = history.capture_identity(worktree)
    expected = {"project": project, "milestone": milestone, "phase": phase, "role": "implementation"}
    identity = identifier(harness, session)
    if identity is None:
        raise ValueError("supply the implementation driver's session ID")
    current = (binding.get("activation") and binding.get("family", family) == family
               and all(binding.get(k) == v for k, v in expected.items()))
    if list_runs:
        markers = state.get("automatic", {})
        marker = markers.get(key) if isinstance(markers, dict) else None
        opted_in = saved_reporting(marker, project, family)
        manual = binding.get("role") == "implementation" and binding.get("project") == project
        requested = dict(expected, worktree=key, harness=harness, session=identity)
        rows = []
        for run in state["runs"]:
            scoped = (run.get("family", family) == family and all(run.get(k) == v for k, v in requested.items()))
            if (scoped and current and run.get("activation") == binding["activation"]) or "recover_open" in scope_verdicts(
                recovery_status=run.get("status"), driver_role=run.get("role"),
                requested_scope="matching" if scoped else "different", saved_marker="matching" if opted_in else "missing",
                manual_override="matching" if manual and binding.get("family") == family else "missing",
            ):
                rows.append(driver_coverage(run))
        if current or rows:
            return json.dumps(rows)
    if not current:
        raise ValueError("arm the implementation worktree for this milestone and phase before its next prompt")
    candidates = [run for run in state["runs"]
                  if run.get("worktree") == key and run.get("harness") == harness
                  and run.get("session") == identity
                  and matches_capture_project(run, project, family, allow_legacy=True)
                  and all(run.get(k) == v for k, v in binding.items() if k != "family")]
    if completed is None:
        active = [run for run in candidates if run["status"] == "open"]
        if len(active) == 1:
            current = current_driver_turn(harness, active[0], current_turn)
            if current is None or active[0].get("turn") != current:
                raise ValueError("missing or different current turn. Start a fresh prompt with a trusted "
                                 "launcher supplying DVT_CURRENT_TURN (or, for Claude Code, a submit hook "
                                 "recording the session transcript) and matching submit and stop events")
            return active[0]["id"]
        if active:
            raise ValueError("Multiple open runs match this driver. Inspect --runs before resuming.")
        if _other_worktree_open(state, worktree=worktree, project=expected["project"],
                                harness=harness, identity=identity):
            raise ValueError("This driver has an open run in another worktree. "
                             "Reopen the requested worktree as the driver's checkout.")
        if harness == "claude":
            detail = ("All matching runs have ended. Inspect --runs. The current prompt's submit may be missing."
                      if candidates else "No run recorded here for this session and phase since arming.")
            raise ValueError(f"No matching open run in this worktree. {detail} "
                             "Check UserPromptSubmit, the event cwd and the journal. "
                             "Compare --session or CLAUDE_CODE_SESSION_ID with the hook's session_id. "
                             "For Claude Desktop worktrees, check .claude/settings.local.json in the main checkout.")
        raise ValueError("No matching open run in this worktree. Check the driver's submit location, hook and journal.")
    for run in candidates:
        if run["id"] == completed:
            # Historical --completed reads remain available. Native legacy finalization
            # still requires the latest prompt, governed finalization the admitted one.
            if final == "governed" and (not run.get("governed") or run.get("replaced")
                                        or any("governed" in other for other in peers(state, run))):
                raise ValueError("use the current admitted implementation run")
            if final == "legacy" and run is not candidates[-1]:
                raise ValueError("stale driver run")
            if (run["status"] == "completed" and run["measurement"] == "observed"
                    and any(row.get("role") == "implementation" for row in run["observations"])):
                return json.dumps(driver_coverage(run))
            if run["status"] in {"failed", "interrupted", "superseded"}:
                raise ValueError(f"driver run {run['status']}. Inspect --runs, record the gap and "
                                 "re-verify affected work in a new measured implementation turn.")
            reasons = ", ".join(sorted(k for k, count in run.get("issues", {}).items() if count))
            detail = reasons or "no completed driver observation"
            raise ValueError(
                f"driver run {run['status']}, usage {run['measurement']}: {detail}. "
                "Verify the stop hook, trace root and supported writer version."
            )
    raise ValueError("no matching driver run for this activation; use the ID printed at entry")


def abandon_open(location, repo, milestone, phase, harness, session, run_id):
    """Record an operator-confirmed lost stop as interrupted. Never release or certify a run."""
    worktree = history.git_owner(repo.resolve())
    if worktree is None:
        raise ValueError("recovery requires a Git worktree")
    with transaction(location, worktree) as state:
        key = history.digest(str(worktree))
        project, family = history.capture_identity(worktree)
        markers = state.get("automatic")
        marker = markers.get(key) if isinstance(markers, dict) else None
        binding = capture_binding(state, key, worktree)
        expected = dict(worktree=key, project=project, id=run_id, harness=harness,
                        session=identifier(harness, session), milestone=milestone, phase=phase)
        matches = [row for row in state["runs"] if row.get("family", family) == family
                   and all(row.get(k) == v for k, v in expected.items())]
        run = matches[0] if len(matches) == 1 and expected["session"] else {}
        opted_in = saved_reporting(marker, project, family)
        manual = binding and binding["role"] == "implementation"
        if "abandon_turn" not in scope_verdicts(
            selected_run="unique" if run else "missing",
            driver_status=run.get("status"), driver_role=run.get("role"),
            saved_marker="matching" if opted_in else "missing",
            manual_override="matching" if manual else "missing",
        ):
            raise ValueError("expected one matching open implementation turn with prior reporting opt-in")
        # Keep older v1 readers able to replay the interrupted turn.
        issues = Counter(run.get("issues", {}))
        issues["unmatched_lifecycle"] += 1
        run.update(status="interrupted", ended=now(), issues=dict(issues))


def restore(location, repo, milestone, phase, harness, session, completed):
    worktree = history.git_owner(repo.resolve())
    if worktree is None:
        raise ValueError("restore requires a Git worktree")
    path = private_path(location, worktree)
    if not path.is_file():
        raise ValueError("missing usage journal")
    key = history.digest(str(worktree))
    project, family = history.capture_identity(worktree)
    with private_lock(path):
        state = history.read_capture_state(path)
        binding = state["worktrees"].get(key)
        entries = state.get("automatic")
        marker = entries.get(key) if isinstance(entries, dict) else None
        drivers = [run for run in state["runs"]
                   if run.get("worktree") == key and run.get("project") == project
                   and run.get("family", family) == family and run.get("role") == "implementation"]
        run = next((row for row in reversed(drivers) if row["id"] == completed), None)
        try:
            policy = history.git(worktree, "ls-tree", "HEAD", "--", ".devtools/governed-completion.json")
        except subprocess.CalledProcessError:
            # An unborn branch has no committed policy. Other lookup failures must refuse.
            branch = history.git(worktree, "symbolic-ref", "HEAD").decode().strip()
            try:
                history.git(worktree, "show-ref", "--exists", branch)
            except subprocess.CalledProcessError as error:
                if error.returncode != 2:
                    raise
            else:
                raise
            policy = b""
        modes = scope_verdicts(policy="committed" if policy else "absent") & {"governed_final", "legacy_final"}
        if len(modes) != 1:
            raise ValueError("cannot establish final driver policy")
        final = modes.pop().removesuffix("_final")
        coverage = json.loads(check_phase(location, worktree, milestone, phase, harness, session,
                                          completed, False, final=final))
        # check_phase verifies the admission and activation before evaluating restoration.
        if final == "governed":
            latest = next((row for row in reversed(drivers)
                           if row is run or row["status"] != "completed" or "governed" in row
                           or any(row.get(k) != value for k, value in binding.items())), None)
        else:
            latest = next((row for row in reversed(drivers) if not row.get("replaced")), None)
        opted_in = saved_reporting(marker, project, family)
        current = binding_kind(binding) == "manual" and bool(binding.get("activation"))
        earlier = (opted_in and current and
                   history.delegated_time(marker["activation"]) < history.delegated_time(binding["activation"]))
        prior = scope_verdicts(reporting_marker="matching" if opted_in else "missing",
                               marker_order="earlier" if earlier else "other")
        verdicts = scope_verdicts(
            saved_opt_in="matching" if "prior_opt_in" in prior else "missing",
            assignment="matching" if binding_kind(binding) == "manual" else "invalid",
            activation="current" if current and run and run.get("activation") == binding["activation"] else "stale",
            completion="verified" if coverage["observations"] else "unobserved",
            latest_driver="matching" if run and not run.get("replaced") and latest is run else "stale",
            open_drivers="present" if any(row["status"] == "open" for row in drivers) else "none",
        )
        if "restore_reporting" not in verdicts:
            if any(row["status"] == "open" for row in drivers):
                raise ValueError("wait for every open implementation turn to stop before restoring. "
                                 "For a confirmed lost stop, inspect check --runs and use restore --abandon-open "
                                 "RUN_ID with the original session and assignment. Never abandon a live turn")
            if latest is not run or run.get("replaced"):
                raise ValueError("a later implementation attempt or assignment supersedes this proof")
            raise ValueError("restore requires a prior automatic marker matching this assignment and proof")
        del state["worktrees"][key]
        atomic_json(path, state, delegated=False)


def identifier(harness, value):
    return history.digest(harness + ":" + value) if isinstance(value, str) and value else None


def capture_run_id(key, harness, session, turn, at, config):
    """Bind the controller reservation and journal to the same armed checkout."""
    identity = [key, harness, session, turn, at if turn is None else None]
    if "family" in config:
        identity.append(config["family"])
    return history.digest(json.dumps(identity))


def start_run(state, key, harness, session, turn, at, role=None, *, config=None):
    if config is None:
        config = state["worktrees"].get(key)
        if binding_kind(config) != "manual":
            return None
    run_id = capture_run_id(key, harness, session, turn, at, config)
    if any(row["id"] == run_id for row in state["runs"]):
        return None
    run = {"id": run_id, "worktree": key, **config, "harness": harness,
           "session": session, "turn": turn, "started": at, "status": "open",
           "ended": None, "measurement": "unavailable", "observations": [], "summary": False, "issues": {}}
    if role:
        run["role"] = role
    state["runs"].append(run)
    return run


def annotate(row, run, role=None):
    scope = "phase" if run["phase"] else "milestone" if run["milestone"] else "project"
    return {**row, "milestone": run["milestone"], "phase": run["phase"], "scope": scope,
            "scope_basis": "worktree" if run["role"] == "unknown" else "explicit_binding",
            "role": role or run["role"], "run": run["id"]}


def measure_trace(harness, raw_path, root, worktree, run, ended, event, child=False, *, delegated=False):
    if not isinstance(raw_path, str) or not raw_path:
        return [], {"missing_transcript": 1}
    if root is None:
        return [], {"unconfigured_trace_root": 1}
    path, allowed = Path(raw_path), root.expanduser().resolve()
    if not path.is_absolute() or path.resolve() != path or not path.is_relative_to(allowed):
        return [], {"outside_trace_root": 1}
    parent, agent = event.get("session_id"), event.get("agent_id")
    if child:
        if parent == agent or not all(isinstance(value, str) and SLUG.fullmatch(value)
                                      for value in (parent, agent)):
            return [], {"unconfirmed_child": 1}
        if harness == "claude" and (path.name != f"agent-{agent}.jsonl" or
                path.parent.name != "subagents" or path.parent.parent.name != parent):
            return [], {"unconfirmed_child": 1}
        if harness == "codex" and run["turn"] is None:
            return [], {"unconfirmed_child": 1}
    start_date = datetime.fromisoformat(run["started"]).date()
    end_date = datetime.fromisoformat(ended).date() + timedelta(days=1)
    issues = history.Counter()
    _, rows = history.read_file(harness, path, {worktree}, {}, start_date, end_date, issues,
                                native_session=agent if delegated else None,
                                native_turn=run["turn"] if delegated and harness == "codex" else None,
                                partial=delegated)
    matched = [
        annotate(row, run, "subagent" if child else None)
        for row in (rows if delegated else history.select_evidence(rows, issues))
        if run["started"] <= row["timestamp"] <= ended
        and (row["session"] == run["session"] if not child else
             (not delegated and harness == "claude") or row["session"] == identifier(harness, agent))
        and (harness != "codex" or run["turn"] is None or row.get("turn") == run["turn"])
    ]
    if not matched and not any(issues.values()):
        issues["no_matching_native_rows"] += 1
    return matched, dict(issues)


def probe_path(location, worktree=None):
    path = private_path(location, worktree)
    return path.with_name(path.name + ".probe")


def read_probe(path):
    """Read the probe state. Every unusable file is the same refusal."""
    hexadecimal = re.compile(r"[0-9a-f]{64}")
    try:
        state = history.private_object(path)
        probe, turns = state["probe"], state["turns"]
        if (set(state) != {"version", "probe", "turns"} or type(state["version"]) is not int or state["version"] != 1
                or type(turns) is not list or len(turns) > PROBE_TURNS or not all(map(hexadecimal.fullmatch, turns))):
            raise ValueError("unsupported probe")
        if probe is not None and (
                set(probe) != PROBE_FIELDS or not hexadecimal.fullmatch(probe["challenge"])
                or not hexadecimal.fullmatch(probe["worktree"]) or probe["outcome"] not in (None, "match", "different")
                or probe["trace"] not in (None, "authorized", "excluded")
                or datetime.fromisoformat(probe["issued"]).tzinfo is None):
            raise ValueError("unsupported probe")
        return state
    except (KeyError, OSError, ValueError, TypeError, AttributeError):
        raise ValueError("no probe for this worktree. Issue one before reading its result.") from None


def probe_state(path):
    """Read the state to update, or start empty in place of a missing or unusable file."""
    try:
        return read_probe(path)
    except ValueError:
        return {"version": 1, "probe": None, "turns": []}


def issue_probe(location, repo):
    """Replace any earlier probe and return the one-use prompt that observes the next submit."""
    worktree = history.git_owner(repo.resolve())
    key = worktree and history.digest(str(worktree))
    path = probe_path(location, worktree)
    if key is None or capture_binding(history.read_capture_state(location), key, worktree) is None:
        raise ValueError("arm this worktree before probing it")
    challenge = "dvt-capture-probe:" + secrets.token_hex(16)
    with private_lock(path):
        probe = dict(challenge=history.digest(challenge), worktree=key, issued=now(), outcome=None, trace=None)
        atomic_json(path, {**probe_state(path), "probe": probe}, delegated=False)
    return challenge


def probe_result(location, repo):
    """Describe what was observed. Name no path, identity or other checkout."""
    worktree = history.git_owner(repo.resolve())
    state = read_probe(probe_path(location, worktree))["probe"]
    if worktree is None or state is None or state["worktree"] != history.digest(str(worktree)):
        raise ValueError("no probe for this worktree. Issue one before reading its result.")
    if state["outcome"] is None:
        return 1, ("no observation: no matching submit arrived. "
                   "Check that UserPromptSubmit is loaded and uses this journal.")
    if state["outcome"] == "different":
        return 1, ("different checkout: the submit event named another directory. "
                   "Open the driver in this worktree.")
    found = "match: the submit event named this checkout."
    if state["trace"] == "excluded":
        return 1, found + (" Its transcript is outside --trace-root. "
                           "Authorize the narrowest directory that holds this driver's transcripts.")
    return 0, found


def observe_probe(location, harness, event, key, turn, trace_root, worktree):
    """Keep every probe prompt and its own stop out of the journal. Return whether the event was one."""
    submit = event["hook_event_name"] == "UserPromptSubmit"
    prompt = event.get("prompt")
    challenge = prompt.strip() if submit and isinstance(prompt, str) else ""
    if submit and not PROBE.fullmatch(challenge):
        return False
    path = probe_path(location)
    if not path.is_file():
        # Without a request only an armed checkout needs the turn, to set its stop aside.
        if not submit or key is None or capture_binding(history.read_capture_state(location), key, worktree) is None:
            return submit
    with private_lock(path):
        state = probe_state(path)
        if not submit:
            return turn in state["turns"]
        probe = state["probe"]
        if probe is not None:
            age = (datetime.fromisoformat(now()) - datetime.fromisoformat(probe["issued"])).total_seconds()
            if PROBE_RULE["admit"] == dict(
                    freshness="current" if 0 <= age <= PROBE_SECONDS else "stale",
                    correlation="equal" if probe["challenge"] == history.digest(challenge) else "different",
                    use="unused" if probe["outcome"] is None else "used"):
                same = PROBE_RULE["match"] == dict(checkout="equal" if probe["worktree"] == key else "different")
                trace = None
                if harness == "claude":
                    trace = "authorized" if trace_path(event.get("transcript_path"), trace_root) else "excluded"
                probe = {**probe, "outcome": "match" if same else "different", "trace": trace}
        turns = [t for t in state["turns"] if t != turn] + ([turn] if turn else [])
        atomic_json(path, {**state, "probe": probe, "turns": turns[-PROBE_TURNS:]}, delegated=False)
        return True


def hook(location, harness, event, trace_root):
    raw_cwd = event.get("cwd")
    name = event.get("hook_event_name")
    if not isinstance(raw_cwd, str) or not Path(raw_cwd).is_absolute():
        return
    if name != "UserPromptSubmit" and name not in END_EVENTS:
        return
    worktree = history.git_owner(Path(raw_cwd).resolve())
    session = identifier(harness, event.get("session_id"))
    # Claude Code hooks carry the prompt's ID as prompt_id rather than turn_id.
    turn = identifier(harness, event.get("turn_id") or (event.get("prompt_id") if harness == "claude" else None))
    key, at = worktree and history.digest(str(worktree)), now()
    if observe_probe(location, harness, event, key, session and turn and history.digest(session + turn), trace_root, worktree):
        return
    if worktree is None or session is None:
        return
    binding = capture_binding(history.read_capture_state(location), key, worktree)
    if not binding:
        return
    # Scan outside the shared journal lock. A concurrent re-arm takes precedence.
    scope = (None, None)
    if name == "UserPromptSubmit" and binding["role"] == "unknown":
        scope = automatic_scope(worktree, event.get("prompt"))
    with transaction(location, worktree) as state:
        current = capture_binding(state, key, worktree)
        if current is None:
            return
        if name == "UserPromptSubmit" and current["role"] == "unknown" and current != binding:
            scope = automatic_scope(worktree, event.get("prompt"))
        session_runs = [row for row in state["runs"] if row["worktree"] == key
                        and row["harness"] == harness and row["session"] == session
                        and matches_capture_project(row, current["project"], current.get("family"), allow_legacy=True)]
        open_runs = [row for row in session_runs if row["status"] == "open"]
        if name == "UserPromptSubmit":
            # The run ID includes the family only for submits made after opt-in.
            if turn is not None and any(row["turn"] == turn for row in session_runs):
                return
            for row in open_runs:
                if turn is None or row["turn"] != turn:
                    row.update(status="superseded", ended=at)
                    row["issues"] = {**row.get("issues", {}), "ambiguous_start": 1}
            run = start_run(state, key, harness, session, turn, at, config=current)
            if run is not None and run["role"] == "unknown":
                run["milestone"], run["phase"] = scope
            if run is not None and harness == "claude":
                path = trace_path(event.get("transcript_path"), trace_root)
                run["transcript"] = str(path) if path else None
            return
        # A delayed stop without a turn cannot identify a newer numbered run.
        # Unnumbered events remain usable for historical accounting only.
        candidates = [row for row in open_runs if row["turn"] == turn]
        if len(candidates) != 1:
            previous = [row for row in session_runs if turn is None or row["turn"] == turn]
            last = previous[-1] if previous else None
            if last and name != "SubagentStop" and last["status"] == END_EVENTS[name]:
                return
            reason = "late_child" if last and name == "SubagentStop" else "unmatched_lifecycle"
            if last:
                counts = history.Counter(last.get("issues", {}))
                counts[reason] += 1
                last["issues"] = dict(counts)
            else:
                state.setdefault("orphan_events", []).append({
                    "worktree": key, "project": current["project"],
                    **({"family": current["family"]} if "family" in current else {}),
                    "timestamp": at, "reason": reason,
                })
            return
        run = candidates[0]
        child = name == "SubagentStop"
        path = event.get("agent_transcript_path" if child else "transcript_path")
        rows, issues = measure_trace(harness, path, trace_root, worktree, run, at, event, child)
        measurements = history.Counter(run.get("issues", {}))
        measurements.update(issues)
        run["issues"] = dict(measurements)
        observed = {row["id"]: row for row in run["observations"]}
        for row in rows:
            observed.setdefault(row["id"], row)
        run["observations"] = list(observed.values())
        run["measurement"] = "observed" if observed else "unavailable"
        if not child:
            run.update(status=END_EVENTS[name], ended=at)


def delegated_label(value):
    if not isinstance(value, str) or not SLUG.fullmatch(value):
        raise ValueError("invalid delegated identity")
    return value


def delegated_scope(location, repo, scope_file, trace_root):
    worktree = history.git_owner(repo.resolve())
    if worktree is None:
        raise ValueError("delegated capture requires a Git worktree")
    scope = history.private_object(private_path(scope_file, worktree))
    history.shape(scope, ("version", "project", "worktree", "milestone", "phase", "activation",
                          "harness", "parent", "root", "journal", "driver_journal"))
    location = private_path(location, worktree)
    driver = private_path(Path(scope["driver_journal"]), worktree)
    history.private_directory(location.parent)
    history.private_directory(trace_root)
    lock = location.with_name(location.name + ".lock")
    if (location.name in {"controller.json", "controller.lock", "qualification.json", "implementation.json"}
            or type(scope["version"]) is not int or scope["version"] != 1
            or scope["project"] != history.project_identity(worktree)
            or scope["worktree"] != history.digest(str(worktree))
            or scope["harness"] not in history.HARNESSES
            or not SLUG.fullmatch(scope["milestone"]) or not PHASE.fullmatch(scope["phase"])
            or not delegated_label(scope["parent"]) or not scope["activation"]
            or scope["journal"] != str(location) or scope["root"] != str(trace_root)
            or scope["driver_journal"] != str(driver) or driver.parent == location.parent
            or scope_file.absolute() in (lock, location, driver)
            or location.is_relative_to(trace_root) or trace_root.is_relative_to(location.parent)
            or history.git_owner(location.parent) is not None):
        raise ValueError("invalid delegated scope")
    for folder in (location.parent, *location.parent.parents):
        if any(os.path.lexists(folder / marker) for marker in ("controller.lock", "controller.json")):
            raise ValueError("select a journal outside controller state")
    driver_state = history.private_object(driver)
    if driver_state.get("version") != 1 or not isinstance(driver_state.get("worktrees"), dict):
        raise ValueError("invalid independent driver source")
    keys = ("project", "milestone", "phase", "activation")
    current = driver_state["worktrees"].get(scope["worktree"], {})
    active = current.get("role") == "implementation" and all(current.get(k) == scope[k] for k in keys)
    runs = [r for r in driver_state["runs"] if r["id"] == scope["parent"]]
    if runs and (len(runs) != 1 or runs[0]["role"] != "implementation" or
                 any(runs[0].get(k) != scope[k] for k in (*keys, "harness", "worktree"))):
        raise ValueError("invalid independent parent")
    binding = {k: scope[k] for k in (*keys, "harness", "worktree")}
    binding.update(id=history.digest(history.serialize(scope)), root=identifier(scope["harness"], scope["parent"]),
                   driver=scope["parent"] if runs else None, source=history.digest(str(driver)),
                   journal=history.digest(str(location)))
    turn = runs[0]["turn"] if runs else identifier(scope["harness"], os.environ.get("DVT_CURRENT_TURN"))
    return worktree, scope, binding, turn, active, runs[0] if runs else None


def member_list(values, harness):
    if not isinstance(values, list) or not values:
        raise ValueError("expected a delegated membership list")
    members = sorted(identifier(harness, delegated_label(v)) for v in values)
    if len(set(members)) != len(members):
        raise ValueError("duplicate delegated member")
    return members


def close_inventory(binding, event, attempts):
    expected = member_list(event["expected"], binding["harness"])
    summaries = []
    if not isinstance(event["summaries"], list):
        raise ValueError("invalid delegated summaries")
    for item in event["summaries"]:
        history.shape(item, ("covers",), history.SUMMARY_FIELDS)
        covers = member_list(item["covers"], binding["harness"])
        if not set(covers) <= set(expected):
            raise ValueError("summary outside launch inventory")
        amounts = {k: item[k] for k in history.SUMMARY_FIELDS if k in item}
        history.summary_tokens(binding["harness"], amounts)
        summaries.append(dict(covers=covers, amounts=amounts))
    close = dict(at=event["at"], expected=expected, summaries=summaries)
    if (any(a["id"] not in expected or a["started"] > close["at"] for a in attempts)
            or binding["driver"] and binding["root"] not in expected
            or binding.get("close") not in (None, close)):
        raise ValueError("inconsistent delegated inventory")
    binding["close"] = close


def capture_descendant(binding, attempts, event, worktree, trace_root, driver):
    kind = event["event"]
    harness = binding["harness"]
    name, parent = event["attempt"], event["parent"]
    identity, link = identifier(harness, name), identifier(harness, parent)
    local = {a["id"]: a for a in attempts if a["scope"] == binding["id"]}
    foreign = {a["id"] for a in attempts if a["scope"] != binding["id"]}
    if identity == binding["root"] or identity in foreign or link in foreign:
        raise ValueError("cross-scope delegated link")
    seen = {identity}
    ancestor = link
    while ancestor != binding["root"]:
        if ancestor in seen:
            raise ValueError("cyclic delegated link")
        if ancestor not in local:
            break
        seen.add(ancestor)
        ancestor = local[ancestor]["parent"]
    attempt = local.get(identity)
    stop_only = attempt is None and kind == "stop"
    at = event["at"]
    closure = binding.get("close")
    if closure and (identity not in closure["expected"] or kind == "start" and at > closure["at"]):
        raise ValueError("attempt outside closed inventory")
    if attempt is None:
        if kind != "start" and ancestor != binding["root"]:
            return "unbound"
        attempt = dict(scope=binding["id"], id=identity, parent=link, started=at,
                       ended=None, status="pending", observations=[], issues={})
        attempts.append(attempt)
    if attempt["parent"] != link or attempt["started"] > at:
        raise ValueError("inconsistent delegated registration")
    if kind == "start":
        if attempt["started"] != at:
            raise ValueError("conflicting delegated registration")
        return
    ended = attempt["ended"]
    if ended and (ended != at or attempt["end_event"] != kind):
        raise ValueError("conflicting delegated completion")
    path = event.get("trace")
    if path is not None:
        target = Path(path)
        if not target.is_absolute() or target.resolve() != target or not target.is_relative_to(trace_root):
            raise ValueError("invalid delegated trace location")
        if target.exists():
            history.private_regular(target.lstat())
            for directory in target.parents:
                info = directory.stat()
                if info.st_uid != os.getuid() or info.st_mode & 0o022:
                    raise ValueError("unsafe delegated trace directory")
                if directory == trace_root:
                    break
    session = parent
    if harness == "claude" and driver and link == binding["root"] and path:
        candidate = Path(path).parent.parent.name
        if identifier(harness, candidate) == driver["session"]:
            session = candidate
    run = {**binding, "id": history.digest(binding["id"] + identity), "session": identity,
           "role": "subagent", "started": binding["activation"] if attempt["started"] == at else attempt["started"]}
    rows, issues = measure_trace(harness, path, trace_root, worktree, run, at,
                                 dict(session_id=session, agent_id=name), True, delegated=True)
    if issues.get("unconfirmed_child"):
        raise ValueError("delegated trace does not match registration")
    if stop_only and not rows:
        attempts.remove(attempt)
        return "unbound"
    status = {"interrupt": "interrupted", "fail": "failed"}.get(kind)
    if not status:
        status = "measured" if rows else "missing" if not path or "unreadable_or_malformed_source" in issues else "unsupported"
    for raw in rows:
        row = history.delegated_model(raw)
        if row not in attempt["observations"]:
            attempt["observations"].append(row)
    if attempt["observations"] and kind == "stop":
        status = "measured"
    retained = Counter(attempt["issues"]) | Counter({k: v for k, v in issues.items() if v})
    if rows:
        retained.pop("missing_transcript", None)
    attempt.update(ended=at, end_event=kind, status=status, issues=dict(retained))


def delegate(location, repo, scope, event, *, trace_root):
    worktree, consent, config, turn, active, driver = delegated_scope(location, repo, scope, trace_root)
    if event.get("hook_event_name") == "SubagentStop":
        if (set(event) & {"role", "origin", "authority", "scope", "activation", "project", "phase",
                          "worktree", "milestone", "journal", "driver_journal", "harness"}
                or event.get("cwd") != str(worktree)
                or event.get("session_id") != consent["parent"] and
                (not driver or identifier(config["harness"], event.get("session_id")) != driver["session"])):
            raise ValueError("invalid delegated stop")
        event = dict(event="stop", at=event.get("at", now()), attempt=event.get("agent_id"),
                     parent=consent["parent"], trace=event.get("agent_transcript_path"))
    kind = event.get("event")
    if kind == "SubagentStop":
        kind = "stop"
    if kind not in ("start", "stop", "interrupt", "fail", "close"):
        raise ValueError("invalid delegated event")
    event = {**event, "event": kind, "at": history.delegated_time(event["at"])}
    if event["at"] < history.delegated_time(config["activation"]):
        raise ValueError("event predates activation")
    if kind == "close":
        history.shape(event, ("event", "at", "expected", "summaries"))
    else:
        history.shape(event, ("event", "at", "attempt", "parent"),
                      ("trace",) if kind in ("stop", "interrupt", "fail") else ())
        if delegated_label(event["attempt"]) == delegated_label(event["parent"]):
            raise ValueError("cyclic delegated link")
    missing_turn = config["harness"] == "codex" and turn is None
    if missing_turn and not location.expanduser().exists():
        raise ValueError("a new Codex scope requires a launcher turn")
    reason = None
    with transaction(location, worktree, delegated=True) as state:
        if history.private_object(scope.expanduser().absolute()) != consent:
            raise ValueError("delegated consent changed")
        binding = next((s for s in state["scopes"] if s["id"] == config["id"]), None)
        if binding is None:
            if any(all(s[k] == config[k] for k in ("worktree", "activation", "root", "harness"))
                   for s in state["scopes"]):
                raise ValueError("conflicting delegated scope")
            if not active:
                raise ValueError("inactive delegated scope")
            if missing_turn:
                raise ValueError("a new Codex scope requires a launcher turn")
            binding = {**config, "turn": turn, "close": None}
            state["scopes"].append(binding)
        local = [a for a in state["attempts"] if a["scope"] == binding["id"]]
        if kind == "close":
            close_inventory(binding, event, local)
        else:
            if not active and not any(a["id"] == identifier(config["harness"], event.get("attempt")) for a in local):
                raise ValueError("unregistered attempt in inactive scope")
            reason = capture_descendant(binding, state["attempts"], event, worktree, trace_root, driver)
            if reason:
                issue = dict(scope=binding["id"], at=event["at"], reason=reason)
                if issue not in state["issues"]:
                    state["issues"].append(issue)
    if reason:
        raise ValueError("unbound delegated completion")


LAUNCH_ERRORS = (OSError, ValueError, KeyError, TypeError, RuntimeError, OverflowError,
                 subprocess.CalledProcessError)


def launch_path(path, worktree):
    target = private_path(Path(path), worktree)
    if str(path) != str(target):
        raise ValueError("expected a canonical launch path")
    history.private_directory(target.parent)
    if (target.name in {"controller.json", "controller.lock", "qualification.json", "implementation.json"}
            or target.name.endswith(".lock") or target.name.startswith((".launch-stage-", ".launch-receipt-"))
            or history.git_owner(target.parent) is not None
            or any(os.path.lexists(folder / marker) for folder in target.parents
                   for marker in ("controller.lock", "controller.json"))):
        raise ValueError("invalid launch location")
    return target


def launch_parent(consent, driver, native):
    keys = ("project", "worktree", "milestone", "phase", "activation")
    def matches(row):
        return all(row.get(k) == consent[k] for k in keys)

    parent = consent["parent"]
    if parent is not None:
        delegated_label(parent)
    parents = set()
    if driver:
        state = history.private_object(driver)
        if (type(state.get("version")) is not int or state["version"] != 1
                or not isinstance(state.get("runs"), list) or not isinstance(state.get("worktrees"), dict)):
            raise ValueError("invalid independent driver source")
        bound = state["worktrees"].get(consent["worktree"], {})
        runs = [r for r in state["runs"] if matches(r) and r.get("role") == "implementation"]
        if not runs and (bound.get("role") != "implementation" or
                         not matches({**bound, "worktree": consent["worktree"]})):
            raise ValueError("unrelated driver source")
        if parent and any(r.get("id") == parent for r in runs):
            parents.add(parent)
    if native:
        state = history.read_delegated(native)
        scopes = [s for s in state["scopes"] if matches(s) and
                  (not driver or s["source"] == history.digest(str(driver)))]
        if not scopes:
            raise ValueError("unrelated native source")
        for s in scopes:
            local = {a["id"]: a["parent"] for a in state["attempts"] if a["scope"] == s["id"]}
            for candidate in (parent, identifier(s["harness"], parent)):
                ancestor, visited = candidate, set()
                while ancestor in local and ancestor not in visited:
                    visited.add(ancestor)
                    ancestor = local[ancestor]
                if visited and ancestor == s["root"]:
                    parents.add(candidate)
    if parent is not None and len(parents) != 1:
        raise ValueError("unconfirmed launch parent")
    return next(iter(parents), None)


def review_scope_bytes(path):
    """Read the exact private bytes bound by the review parent and the registration."""
    history.private_directory(path.parent)
    history.private_regular(path.lstat())
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW), "rb") as stream:
        history.private_regular(os.fstat(stream.fileno()))
        return stream.read()


def launch_consent(path, expected_sha256):
    if expected_sha256 is None:
        return history.private_object(path)
    raw = review_scope_bytes(path)
    if history.digest(raw) != expected_sha256:
        raise ValueError("changed launch consent")
    return history.decode(raw)


@contextmanager
def launch_state(repo, scope, *, register=False, expected_sha256=None):
    worktree = history.git_owner(Path(repo).resolve())
    if worktree is None:
        raise ValueError("expected a launch worktree")
    path = launch_path(Path(scope).absolute(), worktree)
    consent = launch_consent(path, expected_sha256)
    history.shape(consent, ("version", "project", "worktree", "milestone", "phase", "activation",
                            "journal", "driver_journal", "native_journal", "parent", "sources"))
    journal = launch_path(consent["journal"], worktree)
    inputs = {k: launch_path(consent[k], worktree) if consent[k] is not None else None
              for k in ("driver_journal", "native_journal")}
    if (type(consent["version"]) is not int or consent["version"] != 1 or path == journal
            or any(p and p.parent == journal.parent for p in inputs.values())
            or consent["project"] != history.project_identity(worktree)
            or consent["worktree"] != history.digest(str(worktree))):
        raise ValueError("invalid launch consent")
    binding = {k: consent[k] for k in ("worktree", "project", "milestone", "phase", "activation", "sources")}
    binding.update(id=history.digest(history.serialize(consent)), scope_file=history.digest(str(path)),
                   journal=history.digest(str(journal)), close=None,
                   **{k: history.digest(str(p)) if p else None for k, p in inputs.items()})
    with transaction(journal, worktree, launches=True) as state:
        if launch_consent(path, expected_sha256) != consent:
            raise ValueError("launch consent changed")
        binding["parent"] = launch_parent(consent, inputs["driver_journal"], inputs["native_journal"])
        stored = next((s for s in state["scopes"] if s["id"] == binding["id"]), None)
        if stored is None:
            if not register:
                raise ValueError("unregistered launch scope")
            state["scopes"].append(binding)
        elif {**stored, "close": None} != binding:
            raise ValueError("changed launch binding")
        yield state, stored or binding, journal


def launch_id(binding, key):
    return history.digest(history.serialize([binding["id"], delegated_label(key)]))


def register_launch(repo, scope, source, *, attempt, at, expected_sha256=None):
    """Claim one dispatch. The returned private handle binds stream evidence and settlement."""
    with launch_state(repo, scope, register=True, expected_sha256=expected_sha256) as (state, binding, journal):
        key = launch_id(binding, attempt)
        if (binding["close"] is not None or source not in binding["sources"]
                or any(a["id"] == key for a in state["attempts"])
                or os.path.lexists(journal.with_name(".launch-receipt-" + key))):
            raise ValueError("launch already claimed or outside consent")
        row = dict(scope=binding["id"], id=key, source=source, started=history.delegated_time(at),
                   ended=None, status="pending", observations=[], issues={})
        state["attempts"].append(row)
        return {**row, "milestone": binding["milestone"], "phase": binding["phase"]}


def claimed_attempt(state, binding, attempt):
    if isinstance(attempt, dict):
        if attempt["scope"] != binding["id"]:
            raise ValueError("changed launch consent")
        key = attempt["id"]
    else:
        key = launch_id(binding, attempt)
    for row in state["attempts"]:
        if row["scope"] == binding["id"] and row["id"] == key:
            return row
    raise ValueError("unknown launch attempt")


def launch_close(repo, scope, inventory):
    with launch_state(repo, scope, register=True) as (_, binding, journal):
        path = launch_path(Path(inventory).absolute(), history.git_owner(repo.resolve()))
        if path in (journal, Path(scope).absolute()):
            raise ValueError("aliased inventory")
        data = history.private_object(path)
        history.shape(data, ("version", "expected", "at"))
        if type(data["version"]) is not int or data["version"] != 1 or not isinstance(data["expected"], list):
            raise ValueError("invalid launch inventory")
        close = dict(at=history.delegated_time(data["at"]),
                     expected=sorted(launch_id(binding, key) for key in data["expected"]))
        if binding["close"] not in (None, close):
            raise ValueError("changed launch inventory")
        binding["close"] = close


def original_times(rows, previous):
    # The observer timestamp belongs to the first delivery of the same evidence.
    retained = {row["id"]: row for row in previous}
    result = []
    for row in rows:
        old = retained.get(row["id"])
        result.append(old if old and {**row, "timestamp": old["timestamp"]} == old else row)
    return result


def launch_progress(repo, scope, attempt, observations, issues):
    with launch_state(repo, scope) as (state, binding, journal):
        row = claimed_attempt(state, binding, attempt)
        if row["status"] != "pending" or os.path.lexists(journal.with_name(".launch-receipt-" + row["id"])):
            raise ValueError("launch already settled")
        row.update(observations=original_times(observations, row["observations"]), issues=dict(issues))


def settle_receipt(repo, scope, attempt, terminal=None):
    """Commit an adapter result, or recover only the durable receipt for this claim."""
    with launch_state(repo, scope) as (state, binding, journal):
        row = claimed_attempt(state, binding, attempt)
        path = journal.with_name(".launch-receipt-" + row["id"])
        try:
            saved = history.private_object(path)
        except FileNotFoundError:
            saved = None
        if terminal is None and saved is None:
            if row["status"] == "pending":
                raise ValueError("missing terminal receipt")
            return
        key = dict(version=1, scope=binding["id"], id=row["id"])
        receipt = saved if terminal is None else {**key, **terminal}
        history.shape(receipt, (*key, "ended", "outcome", "observations", "issues"))
        if (type(receipt["version"]) is not int or any(receipt[k] != v for k, v in key.items())
                or receipt["outcome"] not in ("completed", "interrupted", "failed")):
            raise ValueError("conflicting launch receipt")
        if terminal is not None:
            gaps = dict(receipt["issues"])
            if receipt["outcome"] == "completed" and not receipt["observations"] and not gaps.get("unsupported"):
                gaps["missing"] = 1
            receipt = {**receipt, "issues": gaps,
                       "observations": original_times(receipt["observations"], row["observations"])}
        if saved is not None and saved != receipt:
            raise ValueError("conflicting launch receipt")
        result = dict(ended=receipt["ended"], status=receipt["outcome"],
                      observations=receipt["observations"], issues=receipt["issues"])
        if row["status"] != "pending" and any(row[k] != v for k, v in result.items()):
            raise ValueError("conflicting launch completion")
        if any(r not in result["observations"] for r in row["observations"]):
            raise ValueError("receipt differs from retained progress")
        row.update(result)
        history.validate_launches(state)
        if saved is None:
            atomic_json(path, receipt, delegated=True, recoverable=True)
    path.unlink(missing_ok=True)


def finish_launch(repo, scope, attempt, *, at, outcome, observations, issues):
    """Write terminal proof before journal settlement. Recovery never calls the adapter."""
    settle_receipt(repo, scope, attempt, dict(ended=history.delegated_time(at), outcome=outcome,
                                              observations=observations, issues=dict(issues)))


class LaunchStream:
    """One delivery. Only completed increments or explicitly covered totals carry counters."""

    def __init__(self, source, attempt, declared_model):
        if source != attempt["source"] or source not in history.LAUNCH_SOURCES:
            raise ValueError("stream source differs from claim")
        self.attempt = attempt
        self.harness = "codex" if source == "codex-exec" else source.removeprefix("review-")
        self.declared = None if declared_model == "codex default" else declared_model
        self.session = self.turn = None
        self.ordinal = 0
        self.boundary = self.recognized = self.invalid_session = False
        self.turns, self.rows, self.issues = {}, {}, Counter()
        self.disputed = set()

    def bind_session(self, session):
        if not isinstance(session, str) or not session:
            raise ValueError("missing stream identity")
        if self.session is not None and self.session != session:
            self.invalid_session = True
            self.rows.clear()
            self.issues["conflicting_binding"] = 1
        self.session = session
        self.recognized = True

    def local_key(self, kind, key):
        return history.digest(history.serialize([self.attempt["id"], self.session, kind, key]))

    def retain(self, identity, model, basis, amounts, *, inclusive=None, covers=None, confirmed_response=False):
        if self.invalid_session or identity in self.disputed:
            return
        helper = self.attempt["source"] == "codex-exec"
        claude = self.harness == "claude"
        provider = {"claude": "anthropic", "codex": "openai", "agy": "google"}[self.harness]
        row = history.normalized(self.harness, ("", self.session, model, basis, provider, amounts),
                                 now(), "helper_launch" if helper else "review_launch")
        row.update(id=identity, run=self.attempt["id"], milestone=self.attempt["milestone"],
                   phase=self.attempt["phase"], role="helper" if helper else "review", scope="phase",
                   source_version={"claude": "claude-stream-result-v1", "codex": "codex-exec-json-v1",
                                   "agy": history.WRITERS["agy"]}[self.harness])
        if confirmed_response:
            row["response_proof"] = history.launch_response_proof(row)
        if inclusive is not None and amounts[1] is None:
            row["inclusive_input"] = inclusive
        if covers is not None:
            row["covers"] = covers
        row = history.delegated_model(row)
        model = row["model"]
        if model and not model.startswith("alias-") and ("claude-" in model) != claude:
            row.update(model=None, model_basis="unknown")
        previous = self.rows.setdefault(identity, row)
        if {**row, "timestamp": previous["timestamp"]} != previous:
            del self.rows[identity]
            self.disputed.add(identity)
            self.issues["conflicting_identity"] += 1

    def codex_usage(self, item, identity, covers=None):
        usage = item.get("usage")
        if not isinstance(usage, dict):
            self.issues["unavailable_usage"] += 1
            return
        payload = dict(response_id=identity, usage=usage, thread_id=self.session)
        observation = history.codex_observation(payload, dict(cli_version=history.WRITERS["codex"],
                                               model_provider="openai"), self.issues, partial=True)
        if observation:
            model = item.get("model")
            if model is not None and not isinstance(model, str):
                raise ValueError("invalid stream model")
            self.retain(identity, model or self.declared, "reported" if model else "declared",
                        observation[-1], inclusive=usage.get("input_tokens"), covers=covers,
                        confirmed_response=covers is None and item.get("response_id") is not None)

    def codex(self, item):
        kind = item.get("type")
        if kind == "thread.started":
            self.ordinal, self.turn, self.boundary = 0, None, False
            self.bind_session(item.get("thread_id"))
            return
        if kind not in ("turn.started", "turn.completed", "usage.summary"):
            if any(k in item for k in ("usage", "total_usage")):
                self.issues["uncertain_overlap"] = 1
            return
        if self.session is None:
            self.issues["conflicting_binding"] = 1
            return
        if "thread_id" in item:
            self.bind_session(item["thread_id"])
        turn = item.get("turn_id")
        if turn is not None and (not isinstance(turn, str) or not turn):
            raise ValueError("invalid turn identity")
        if kind == "turn.started":
            if self.boundary:
                self.issues["truncated"] = 1
            self.turn, self.boundary = turn, True
            return
        usage = item.get("usage")
        if kind == "usage.summary" or item.get("usage_basis", "increment") != "increment" or "covers" in item:
            members = item.get("covers")
            if (kind == "usage.summary" or item.get("usage_basis") == "cumulative") and (
                    isinstance(members, list) and members and all(isinstance(k, str) and k in self.turns
                                                                  for k in members)
                    and len(set(members)) == len(members)):
                covers = sorted(self.turns[k] for k in members)
                if len(set(covers)) != len(covers) or self.disputed.intersection(covers):
                    self.issues["uncertain_overlap"] = 1
                else:
                    self.codex_usage(item, self.local_key("summary", covers), covers)
            else:
                self.issues["uncertain_overlap"] = 1
            return
        if (set(item) - {"type", "thread_id", "turn_id", "response_id", "model", "usage", "usage_basis", "timestamp"}
                or isinstance(usage, dict) and set(usage) - set(history.SUMMARY_FIELDS)):
            self.issues["uncertain_overlap"] = 1
            return
        if self.boundary and self.turn and turn and self.turn != turn:
            self.issues["conflicting_binding"] = 1
            return
        turn = turn or self.turn
        response = item.get("response_id")
        if response is not None and (not isinstance(response, str) or not response):
            raise ValueError("invalid call identity")
        if (self.ordinal and not turn and not self.boundary
                and identifier("codex", response) not in self.rows):
            self.issues["uncertain_overlap"] = 1
            return
        self.ordinal += 1
        key = (identifier("codex", response) if response else self.local_key("turn", turn) if turn else
               self.local_key("ordinal", self.ordinal))
        if turn:
            old = self.turns.get(turn)
            if key in self.turns.values() and old != key:
                self.rows.pop(key, None)
                self.disputed.add(key)
                self.issues["conflicting_identity"] = 1
            if old is not None and old != key and (old in self.rows or old != self.local_key("turn", turn)):
                self.rows.pop(old, None)
                self.disputed.update((old, key))
                self.issues["conflicting_identity"] = 1
            self.turns[turn] = key
        self.turn, self.boundary = None, False
        self.codex_usage(item, key)

    def agy(self, item):
        # The result is cumulative. Only the completed response measures this turn.
        if item.get("event") == "init":
            self.bind_session(item.get("conversation_id"))
            if not isinstance(item.get("init"), dict) or item["init"].get("model") != self.declared:
                self.invalid_session = True
                raise ValueError("unexpected agy model")
            return
        step = item.get("step_update")
        if (item.get("event") != "step_update" or not isinstance(step, dict)
                or step.get("step_type") != "agent_response" or step.get("state") != "DONE"):
            return
        if not self.session:
            raise ValueError("missing agy init")
        self.bind_session(step.get("conversation_id"))
        usage = step.get("usage")
        if not isinstance(usage, dict) or "input_tokens" not in usage:
            self.issues["unsupported"] = 1
            return
        total, cached, output, thinking = (history.counter(usage, k) for k in
                                           ("input_tokens", "cache_read_tokens", "output_tokens", "thinking_tokens"))
        if None in (total, cached, output) or cached > total or thinking is not None and thinking > output:
            raise ValueError("invalid agy usage")
        self.retain(self.local_key("response", step.get("step_index")), self.declared, "reported",
                    (total - cached, cached, 0, output, thinking))

    def claude(self, item):
        if item.get("type") != "result":
            return
        self.bind_session(item.get("session_id"))
        models = item.get("modelUsage", {})
        if not isinstance(models, dict):
            raise ValueError("invalid result usage")
        for model, record in models.items():
            try:
                if not model or not isinstance(record, dict):
                    raise ValueError("invalid result model")
                amounts = tuple(history.counter(record, k) for k in
                                ("inputTokens", "cacheReadInputTokens", "cacheCreationInputTokens", "outputTokens"))
                if any(n is not None for n in amounts):
                    self.retain(self.local_key("result", model), model, "review_result_model", (*amounts, None))
            except ValueError:
                self.issues["invalid_usage"] += 1


def read_launch_events(stream, *, source, attempt, declared_model, progress=None):
    """Read newline-terminated byte records. A progress callback receives normalized evidence only."""
    reader = LaunchStream(source, attempt, declared_model)
    seen = False
    for raw in stream:
        seen = True
        if not raw.endswith(b"\n"):
            reader.issues["truncated"] = 1
            break
        previous = len(reader.rows), reader.issues.copy()
        try:
            event = history.decode(raw)
            if reader.harness == "codex":
                reader.codex(event)
            elif reader.harness == "agy":
                reader.agy(event)
            else:
                reader.claude(event)
        except (ValueError, UnicodeError, RecursionError):
            reader.issues["invalid_usage"] += 1
        if progress and previous != (len(reader.rows), reader.issues):
            progress(list(reader.rows.values()), dict(reader.issues))
    if reader.boundary:
        reader.issues["truncated"] = 1
    if seen and not reader.recognized:
        reader.issues["unsupported"] = 1
    return list(reader.rows.values()), dict(reader.issues)


def launch_lines(chunks):
    pending = bytearray()
    for chunk in chunks:
        parts = chunk.split(b"\n")
        for part in parts[:-1]:
            pending.extend(part)
            yield bytes(pending) + b"\n"
            pending.clear()
        pending.extend(parts[-1])
    if pending:
        yield bytes(pending)


def tee_launch_lines(stream, output):
    def chunks():
        while chunk := stream.read1(65536):
            output.write(chunk)
            output.flush()
            yield chunk

    yield from launch_lines(chunks())


def codex_exec_model(argv, repo):
    """Check the actual exec options, excluding option values and the literal prompt."""
    if len(argv) < 2 or Path(argv[0]).name != "codex" or argv[1] != "exec":
        raise ValueError("expected Codex exec")
    values = {"-m", "--model", "-i", "--image", "-c", "--config", "-s", "--sandbox",
              "-p", "--profile", "-C", "--cd", "-o", "--output-last-message", "--output-schema",
              "--color", "--add-dir", "--local-provider", "--enable", "--disable"}
    tokens, modes, model = iter(argv[2:]), set(), None
    for arg in tokens:
        if arg == "--":
            break
        flag, equal, value = arg.partition("=")
        if len(arg) > 2 and arg[:2] in values:
            flag, equal, value = arg[:2], True, arg[2:].removeprefix("=")
        if flag in values:
            if not equal:
                value = next(tokens, None)
            if not value or value.startswith("-"):
                raise ValueError("missing exec option value")
            if flag in ("-m", "--model"):
                model = value
            if flag in ("-C", "--cd") and (Path(repo) / value).resolve() != Path(repo).resolve():
                raise ValueError("exec directory differs from binding")
        elif arg in ("--ephemeral", "--json"):
            if arg in modes:
                raise ValueError("duplicate exec mode")
            modes.add(arg)
        elif arg in ("resume", "help", "review", "--help", "-h", "--version", "-V"):
            raise ValueError("expected a fresh Codex exec")
    if modes != {"--ephemeral", "--json"}:
        raise ValueError("expected ephemeral JSON mode")
    return model


def launch_codex(argv, repo, scope, *, attempt, stdout, stderr):
    model = codex_exec_model(argv, repo)
    claim = register_launch(repo, scope, "codex-exec", attempt=attempt, at=now())
    warned = False

    def diagnostic():
        nonlocal warned
        if not warned:
            warned = True
            try:
                stderr.write(b"usage capture: launch evidence unavailable\n")
                stderr.flush()
            except OSError:
                pass

    def progress(rows, gaps):
        try:
            launch_progress(repo, scope, claim, rows, gaps)
        except LAUNCH_ERRORS:
            diagnostic()

    rows, gaps = [], {}
    try:
        process = subprocess.Popen(argv, cwd=repo, stdout=subprocess.PIPE, stderr=stderr)
    except OSError:
        finish_launch(repo, scope, claim, at=now(), outcome="failed", observations=[], issues={})
        raise
    with process.stdout as stream:
        lines = tee_launch_lines(stream, stdout)
        try:
            rows, gaps = read_launch_events(lines, source="codex-exec", attempt=claim,
                                            declared_model=model, progress=progress)
        except LAUNCH_ERRORS:
            diagnostic()
            for _ in lines:
                pass
    code = process.wait()
    try:
        finish_launch(repo, scope, claim, at=now(), outcome="interrupted" if code < 0 else
                      "failed" if code else "completed", observations=rows, issues=gaps)
    except LAUNCH_ERRORS:
        diagnostic()
    return code


def review_argv(argv, harness):
    if harness == "codex":
        return [*argv[:2], "--json", *argv[2:]]
    index = argv.index("--")
    return [*argv[:index], "--output-format", "stream-json", "--verbose", *argv[index:]]


def stream_events(stream):
    stream.seek(0)
    for raw in stream:
        try:
            yield history.decode(raw)
        except (ValueError, UnicodeError):
            continue


def review_result(events, run, declared_model, sink):
    harness = run["harness"]
    records, session = [], None
    if harness == "codex":
        for item in events:
            if item.get("type") == "thread.started":
                session = item.get("thread_id")
            elif (item.get("type") == "turn.completed" and session
                  and isinstance(item.get("usage"), dict)):
                usage = item["usage"]
                fresh, cache, output, reasoning = (
                    history.counter(usage, key) for key in
                    ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_output_tokens")
                )
                if fresh is not None and cache is not None and output is not None and fresh >= cache:
                    if reasoning is not None and reasoning > output:
                        continue
                    model = None if declared_model == "codex default" else declared_model
                    records.append((model, "declared",
                                    (fresh - cache, cache, None, output, reasoning)))
    else:
        result = None
        for item in events:
            if item.get("type") == "result":
                result = item
        if result:
            text = result.get("result")
            if isinstance(text, str):
                sink.write(text.encode() + b"\n")
            session = result.get("session_id")
            usage = result.get("modelUsage") or {}
            if session and isinstance(usage, dict):
                for model, record in sorted(usage.items()):
                    if not isinstance(record, dict):
                        continue
                    amounts = tuple(history.counter(record, key) for key in (
                        "inputTokens", "cacheReadInputTokens", "cacheCreationInputTokens", "outputTokens"
                    ))
                    if any(amount is not None for amount in amounts):
                        records.append((model, "review_result_model", (*amounts, None)))
    rows = [
        annotate(history.normalized(harness, (run["id"] + ":" + str(index), session, model,
                                             basis, None, amounts), run["ended"], "review_launch"), run)
        for index, (model, basis, amounts) in enumerate(records)
    ]
    shape = "codex-exec-json-v1" if harness == "codex" else "claude-stream-result-v1"
    for row in rows:
        row["source_version"] = shape
    return identifier(harness, session), rows


REVIEW_CAPTURE_ERRORS = LAUNCH_ERRORS + (AttributeError,)


def claim_review(cwd, harness, launch):
    try:
        return register_launch(cwd, launch["scope"], "review-" + harness, attempt=launch["attempt"],
                               at=now(), expected_sha256=launch["scope_sha256"])
    except REVIEW_CAPTURE_ERRORS as error:
        raise JournalSetupError("review usage setup unavailable") from error


def finish_review(cwd, launch, claim, code, failure, rows, gaps):
    interrupted = isinstance(failure, subprocess.TimeoutExpired) or (code is not None and code < 0)
    outcome = "interrupted" if interrupted else "completed" if code == 0 else "failed"
    try:
        finish_launch(cwd, launch["scope"], claim, at=now(), outcome=outcome, observations=rows, issues=gaps)
    except REVIEW_CAPTURE_ERRORS:
        return "write_unavailable"
    if gaps.get("unsupported"):
        return "unsupported"
    return "observed" if rows else "measurement_unavailable"


def scoped_review(argv, cwd, harness, declared_model, sink, log, timeout, launch):
    command = review_argv(argv, harness)
    claim = claim_review(cwd, harness, launch)
    rows, gaps = [], {}
    answer = failure = code = None
    write_failed = False

    def progress(observations, issues):
        nonlocal rows, gaps, write_failed
        rows, gaps = observations, issues
        try:
            launch_progress(cwd, launch["scope"], claim, rows, gaps)
        except REVIEW_CAPTURE_ERRORS:
            write_failed = True

    def chunks(process, ready, deadline):
        while True:
            remaining = deadline - time.monotonic()
            if (remaining <= 0 and process.poll() is None) or not ready.select(max(0, remaining)):
                raise subprocess.TimeoutExpired(command, timeout)
            chunk = process.stdout.read1(65536)
            if not chunk:
                return
            yield chunk

    def review_lines(lines):
        nonlocal answer
        for line in lines:
            if harness == "claude":
                try:
                    event = history.decode(line)
                except (ValueError, RecursionError):
                    pass
                else:
                    if event.get("type") == "result":
                        answer = event.get("result")
            yield line

    try:
        with selectors.DefaultSelector() as ready, subprocess.Popen(
            command, cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=log
        ) as process:
            try:
                deadline = time.monotonic() + timeout
                ready.register(process.stdout, selectors.EVENT_READ)
                lines = review_lines(launch_lines(chunks(process, ready, deadline)))
                try:
                    rows, gaps = read_launch_events(lines, source=claim["source"], attempt=claim,
                                                    declared_model=declared_model, progress=progress)
                except REVIEW_CAPTURE_ERRORS:
                    gaps["invalid_usage"] = gaps.get("invalid_usage", 0) + 1
                # Finish extracting the answer even if collection stopped early.
                for _ in lines:
                    pass
                code = process.wait(timeout=max(0, deadline - time.monotonic()))
            finally:
                if process.poll() is None:
                    process.kill()
    except (OSError, subprocess.TimeoutExpired) as error:
        failure = error
    status = finish_review(cwd, launch, claim, code, failure, rows, gaps)
    if write_failed:
        status = "write_unavailable"
    if isinstance(answer, str):
        sink.write(answer.encode() + b"\n")
    if failure:
        failure.usage_capture = status
        raise failure
    return code, status


def capture_review(argv, cwd, journal, harness, declared_model, sink, log, timeout, *, launch=None):
    """Run the opted-in reviewer without passing its free-form stream into the journal."""
    if launch is not None:
        return scoped_review(argv, cwd, harness, declared_model, sink, log, timeout, launch)
    key = history.digest(str(cwd.resolve()))
    try:
        if not private_path(journal, cwd).is_file():
            raise ValueError("missing review journal")
        with transaction(journal, cwd) as state:
            binding = capture_binding(state, key, cwd)
            manual = binding_kind(binding) == "manual"
            verdicts = scope_verdicts(
                intent="review",
                review_assignment="explicit" if manual and binding["role"] == "review" else "absent",
                review_project="matching" if manual and binding["project"] == history.project_identity(cwd)
                else "absent",
            )
            if "review_binding" not in verdicts:
                raise ValueError("arm the review worktree with --role review and a milestone")
            run = start_run(state, key, harness, None, None, now(), "review")
            if run is None:
                raise ValueError("review worktree is unarmed")
    except (OSError, ValueError) as error:
        raise JournalSetupError("review usage journal unavailable at setup") from error
    code, failure = None, None
    with tempfile.TemporaryFile(dir=private_path(journal, cwd).parent) as stream:
        try:
            code = subprocess.run(review_argv(argv, harness), cwd=cwd, stdin=subprocess.DEVNULL,
                                  stdout=stream, stderr=log, timeout=timeout, check=False).returncode
        except (OSError, subprocess.TimeoutExpired) as error:
            failure = error
        run["ended"] = now()
        try:
            session, records = review_result(stream_events(stream), run, declared_model, sink)
            issues = {} if records else {"missing_review_usage": 1}
        except ValueError:
            session, records, issues = None, [], {"invalid_review_usage": 1}
        try:
            with transaction(journal, cwd) as state:
                target = next(row for row in state["runs"] if row["id"] == run["id"])
                target.update(ended=run["ended"], session=session, summary=bool(session and records),
                              observations=records, measurement="observed" if records else "unavailable",
                              status="completed" if code == 0 else
                              "interrupted" if isinstance(failure, subprocess.TimeoutExpired) else "failed",
                              issues=issues)
            capture_status = "observed" if records else "measurement_unavailable"
        except (OSError, ValueError, StopIteration):
            capture_status = "write_unavailable"
    if failure:
        raise failure
    return code, capture_status


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    armer = sub.add_parser("arm")
    default_journal = Path.home().resolve() / ".local/state/dev-tools-usage/journal.json"
    armer.add_argument("--journal", type=Path, default=default_journal)
    armer.add_argument("--repo", type=Path, default=Path.cwd())
    mode = armer.add_mutually_exclusive_group(required=True)
    mode.add_argument("--milestone")
    mode.add_argument("--auto", action="store_true", help="resolve reporting scope at each submit")
    armer.add_argument("--phase", help="omit for work spanning the milestone")
    armer.add_argument("--role", choices=ROLES)
    checker = sub.add_parser("check")
    restorer = sub.add_parser("restore")
    for command in (checker, restorer):
        command.add_argument("--journal", type=Path, default=default_journal)
        command.add_argument("--repo", type=Path, default=Path.cwd())
        command.add_argument("--milestone", required=True)
        command.add_argument("--phase", required=True)
        command.add_argument("--harness", choices=history.HARNESSES, required=True)
        command.add_argument("--session", required=True)
    recovery = restorer.add_mutually_exclusive_group(required=True)
    recovery.add_argument("--completed", metavar="RUN_ID", help="release a verified implementation assignment")
    recovery.add_argument("--abandon-open", metavar="RUN_ID",
                          help="record an owner-confirmed lost stop as interrupted without releasing the assignment")
    mode = checker.add_mutually_exclusive_group()
    mode.add_argument("--completed", metavar="RUN_ID")
    mode.add_argument("--runs", action="store_true",
                      help="read current runs and older open turns for the original assignment and session")
    prober = sub.add_parser("probe", help="tell a submit for this checkout from another checkout or none")
    prober.add_argument("--journal", type=Path, default=default_journal)
    prober.add_argument("--repo", type=Path, default=Path.cwd())
    prober.add_argument("--result", action="store_true", help="report what the issued probe observed")
    delegated = sub.add_parser("delegate")
    for name in ("repo", "journal", "scope", "trace-root"):
        delegated.add_argument("--" + name, type=Path, required=True)
    for name in ("launch", "launch-recover", "launch-close"):
        launcher = sub.add_parser(name)
        launcher.add_argument("--repo", type=Path, required=True)
        launcher.add_argument("--launch-scope", type=Path, required=True)
        if name == "launch-close":
            launcher.add_argument("--inventory", type=Path, required=True)
        else:
            launcher.add_argument("--attempt", required=True)
        if name == "launch":
            launcher.add_argument("argv", nargs=argparse.REMAINDER)
    observer = sub.add_parser("hook")
    observer.add_argument("--journal", type=Path, default=default_journal)
    observer.add_argument("--harness", choices=history.HARNESSES, required=True)
    observer.add_argument("--trace-root", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command.startswith("launch"):
            try:
                if args.command == "launch-close":
                    launch_close(args.repo, args.launch_scope, args.inventory)
                elif args.command == "launch-recover":
                    settle_receipt(args.repo, args.launch_scope, args.attempt)
                else:
                    if args.argv[:1] != ["--"]:
                        raise ValueError("missing launch command separator")
                    code = launch_codex(args.argv[1:], args.repo, args.launch_scope, attempt=args.attempt,
                                        stdout=sys.stdout.buffer, stderr=sys.stderr.buffer)
                    if code < 0:
                        signum = -code
                        if signum not in (signal.SIGKILL, signal.SIGSTOP):
                            signal.signal(signum, signal.SIG_DFL)
                        os.kill(os.getpid(), signum)
                        return 128 + signum
                    return code
            except LAUNCH_ERRORS:
                print("usage capture: launch refused or private evidence unavailable", file=sys.stderr)
                return 1
        elif args.command == "arm":
            if args.auto and (args.phase is not None or args.role is not None):
                parser.error("--auto cannot set --phase or --role")
            arm(args.journal, args.repo, args.milestone, args.phase,
                "unknown" if args.auto else args.role or "implementation")
        elif args.command == "delegate":
            try:
                delegate(args.journal, args.repo, args.scope, history.decode(sys.stdin.buffer.read()),
                         trace_root=args.trace_root)
            except (OSError, ValueError, KeyError, IndexError, AttributeError, TypeError, RuntimeError,
                    OverflowError, subprocess.CalledProcessError):
                print("usage capture: delegated event refused or private journal unavailable", file=sys.stderr)
                return 1
        elif args.command == "probe":
            if args.result:
                code, found = probe_result(args.journal, args.repo)
                print(found)
                return code
            print(issue_probe(args.journal, args.repo))
        elif args.command == "restore" and args.abandon_open is not None:
            abandon_open(args.journal, args.repo, args.milestone, args.phase, args.harness,
                         args.session, args.abandon_open)
        elif args.command == "restore":
            restore(args.journal, args.repo, args.milestone, args.phase, args.harness,
                    args.session, args.completed)
        elif args.command == "check":
            print(check_phase(args.journal, args.repo, args.milestone, args.phase, args.harness,
                              args.session, args.completed, args.runs))
        else:
            event = history.decode(sys.stdin.buffer.read())
            hook(args.journal, args.harness, event, args.trace_root)
    except (ValueError, OSError, TypeError, subprocess.CalledProcessError) as error:
        print(f"usage capture: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
