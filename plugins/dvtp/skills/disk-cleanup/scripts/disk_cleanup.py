#!/usr/bin/env python3
"""disk_cleanup.py: say what coding agents have left on the disk, and what removing each item would
lose (disk-cleanup skill).

    disk_cleanup.py scan [--json FILE] [--kinds worktree,scratch,history,cache] [--repos DIR ...]
    disk_cleanup.py remove --plan FILE --ids ID[,ID ...] [--reviewed ID[,ID ...]] [--yes]

Four kinds of thing are reported, one row each:

- ``worktree``: a linked git worktree of a repository the scan found;
- ``scratch``: an entry of the shared temp folder, of an agent's own scratch folder, or of a folder
  the settings name;
- ``history``: the session files of one agent in one place;
- ``cache``: a package tool's cache, or the build output git ignores in a checkout.

Each row has a tier. ``safe``: nothing the scan can see would be lost. ``review``: the owner looks
first, and the row says why. ``keep``: in use, locked, or holding a running service's endpoint.

``scan`` changes nothing. It runs git (always with ``--no-optional-locks`` and the file-system
monitor off), ``lsof``, the hand-off script's ``ignored`` listing, and ``uv cache dir``,
``pip cache dir`` and ``brew --cache``. It never runs npm, and it runs no cleaning command. The one
file it writes is the one ``--json`` names.

``remove`` reads that file and removes the rows named with ``--ids`` (a ``review`` row only when
also named with ``--reviewed``; a ``keep`` row or a blocked one never), each after a second look
that must give the tier and the facts the scan recorded. A worktree is removed with ``git worktree
remove``, a uv or pip cache with its tool's own command, anything else by unlinking the paths the
row lists, inside the folder the machine says they are in, through no link. Without ``--yes`` it
only says what it would do.

``--repos DIR``: the direct children of DIR that are repositories are scanned too, as are those
under the ``repo_dirs`` setting.

Stdlib only; requires Python 3.11 or newer with git.
Settings: disk_cleanup.settings.json beside this script, or .devtools/disk_cleanup.settings.json
in the project when the script is in a plugin. DISK_CLEANUP_TEMP names the temp folder in place
of /tmp: it is for tests, and only ``real_machine`` reads it.
Exit codes: 0; 1 (remove) at least one named row was refused, the others still handled; 2 usage
error, a settings file or plan it cannot use, or a --json file it cannot write.
"""

from __future__ import annotations

import sys

if sys.version_info < (3, 11):  # toolchain minimum
    sys.stderr.write(f"{sys.argv[0]} needs Python 3.11 or newer (this is {sys.version_info[0]}.{sys.version_info[1]})\n")
    raise SystemExit(2)


import argparse
import dataclasses
import fnmatch
import hashlib
import json
import os
import shutil
import signal
import stat
import subprocess
import time
import uuid
from pathlib import Path

REPORT_VERSION = 1
TIERS = ("safe", "review", "keep")
KINDS = ("worktree", "scratch", "history", "cache")
MAX_FILES = 2_000_000          # one walk stops here; the row is then review
ID_DIGITS = 12
CLEAN_SECONDS = 600            # remove: a tool's cleaning command or git is stopped after this
DAY = 86400.0
MB = 1024 * 1024

SCRIPT = Path(__file__).resolve()


def plugin_root(script: Path):
    """The plugin install that holds this script, or None. A plugin keeps it in
    <plugin>/skills/<skill>/scripts/, beside <plugin>/.claude-plugin/plugin.json; a synced copy is
    in a project, under .claude/skills/ or scripts/."""
    folder = script.parents[3] if len(script.parents) > 3 else None
    return folder if folder and script.parent.parent.parent.name == "skills" \
        and (folder / ".claude-plugin" / "plugin.json").is_file() else None


def checkout_root() -> Path:
    """The git checkout that holds the working directory, or the working directory."""
    here = Path.cwd().resolve()
    return next((folder for folder in (here, *here.parents) if (folder / ".git").exists()), here)


# Project settings live beside this script. A plugin install is shared by every project, so there
# they are the project's own, in .devtools/.
PLUGIN = plugin_root(SCRIPT)
SETTINGS_FILE = (checkout_root() / ".devtools" / "disk_cleanup.settings.json" if PLUGIN
                 else SCRIPT.with_suffix(".settings.json"))
DEFAULT_SETTINGS = {
    "repo_dirs": [],            # folders whose direct children are repositories to scan
    "scratch_dirs": [],         # more folders whose direct children are scratch entries
    "min_age_days": 7,          # a scratch entry or a worktree changed more recently is review
    "history_age_days": 30,     # a session older than this is counted as old
    "min_mb": 1,                # entries smaller than this are gathered into one row per folder
}
# The hand-off script lists the files git ignores, by kind. It is in the same skills folder in a
# synced project and in both plugins.
HANDOFF = SCRIPT.parents[2] / "dev-handoff" / "scripts" / "handoff.py"

# Where agents keep things: the one table of places (S0.5). Nothing else in this script decides by
# a name. ~ is the home folder, <temp> the temp folder, <uid> the user id, <repo> each scanned
# repository's main checkout. A session is a regular file at exactly the depth of its pattern;
# <uuid> is a name uuid.UUID reads.
AGENT_PLACES = (
    {"agent": "claude", "what": "scratch", "where": "<temp>/claude-<uid>", "sessions": (),
     "seen": "macOS, 2026-12-04"},
    {"agent": "claude", "what": "worktrees", "where": "<repo>/.claude/worktrees", "sessions": (),
     "seen": "macOS, 2026-12-04"},
    {"agent": "codex", "what": "worktrees", "where": "~/.codex/worktrees", "sessions": (),
     "seen": "macOS, 2026-12-04"},
    {"agent": "claude", "what": "history", "where": "~/.claude/projects",
     "sessions": ("*/<uuid>.jsonl",), "seen": "macOS, 2026-12-04"},
    {"agent": "codex", "what": "history", "where": "~/.codex/sessions",
     "sessions": ("*/*/*/rollout-*.jsonl", "*/*/*/rollout-*.jsonl.zst"), "seen": "macOS, 2026-12-04"},
    {"agent": "codex", "what": "history", "where": "~/.codex/archived_sessions",
     "sessions": ("rollout-*.jsonl", "rollout-*.jsonl.zst"), "seen": "macOS, 2026-12-04"},
    {"agent": "gemini", "what": "history", "where": "~/.gemini/tmp",
     "sessions": ("*/chats/session-*.json", "*/chats/session-*.jsonl"), "seen": "macOS, 2026-12-04"},
)
# Claude Code removes its own old sessions; the row names the setting (plan Q1).
HISTORY_NOTES = {
    "claude": "Claude Code itself deletes sessions older than its cleanupPeriodDays setting (30 days by default)",
}

# A package tool's cache: how its folder is found, the part under it that is the cache, and how
# phase 2 removes it. "ask" runs a command that was seen to write nothing; "place" reads a
# variable, else a folder under the home, and runs nothing (asking npm writes a log file).
# "unlink" is used where the tool's own command can reach beyond the folder the row shows.
PACKAGE_TOOLS = (
    ("uv",   ("ask", ("uv", "cache", "dir")),      "",         ("tool", ("uv", "cache", "clean"))),
    ("pip",  ("ask", ("pip", "cache", "dir")),     "",         ("tool", ("pip", "cache", "purge"))),
    ("npm",  ("place", "npm_config_cache", ".npm"), "_cacache", ("unlink",)),
    ("brew", ("ask", ("brew", "--cache")),         "",         ("unlink",)),
)


@dataclasses.dataclass(frozen=True)
class Machine:
    """Everything the scan reads of the machine. A test builds one under its own folder (S0.7)."""
    home: Path                      # the user's home folder
    temp: Path                      # the shared temp folder, resolved
    uid: int
    now: float                      # seconds since the epoch
    cwds: "frozenset[str] | None"   # working directories of running processes; None: unknown
    liveness: str                   # "lsof", "proc" or "unknown"; "unknown" exactly when cwds is None
    path: str                       # the PATH git, lsof and package tools are found on
    env: "dict[str, str]"           # the environment tools are run in
    here: Path                      # the working directory of the script
    free_bytes: int                 # of the volume that holds the home folder
    total_bytes: int


def real_machine() -> Machine:
    """This machine. The only function that reads the real home, temp folder, user id, clock,
    environment, process table or free space."""
    home = Path.home().resolve()
    path = os.environ.get("PATH", os.defpath)
    cwds, source = live_cwds(uid=os.getuid(), path=path)
    usage = shutil.disk_usage(str(home))
    return Machine(home=home, temp=Path(os.environ.get("DISK_CLEANUP_TEMP") or "/tmp").resolve(),
                   uid=os.getuid(), now=time.time(), cwds=cwds, liveness=source, path=path,
                   env=dict(os.environ), here=Path.cwd().resolve(), free_bytes=usage.free,
                   total_bytes=usage.total)


# --------------------------------------------------------------------------- settings

def settings_error(message: str):
    """A settings file this script cannot use: say why on standard error and exit 2."""
    print(message, file=sys.stderr)
    raise SystemExit(2)


def load_settings(path=SETTINGS_FILE) -> dict:
    settings = dict(DEFAULT_SETTINGS)
    if path is not None and path.is_file():
        try:
            loaded = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, ValueError) as exc:
            settings_error(f"{path}: not valid JSON: {exc}")
        if not isinstance(loaded, dict):
            settings_error(f"{path}: the settings must be a JSON object")
        unknown = sorted(set(loaded) - set(DEFAULT_SETTINGS))
        if unknown:
            settings_error("{}: unknown setting(s): {}".format(path, ", ".join(unknown)))
        for key, value in loaded.items():  # each value has its default's type; a list holds strings
            kind = type(DEFAULT_SETTINGS[key])
            if type(value) is not kind or (kind is list and not all(isinstance(item, str) for item in value)):
                settings_error(f"{path}: {key} must be " + {int: "a whole number", list: "a list of strings"}[kind])
        settings.update(loaded)
    return settings


# --------------------------------------------------------------------------- running tools

def tool_env(machine: Machine) -> "dict[str, str]":
    """The environment every command of the scan runs in. Git, whoever starts it (the hand-off
    helper runs git too), takes no optional lock and does not start its file-system monitor: the
    setting is passed as one more GIT_CONFIG_KEY_n, after any the environment already has."""
    env = {**machine.env, "PATH": machine.path, "GIT_OPTIONAL_LOCKS": "0", "GIT_TERMINAL_PROMPT": "0"}
    count = env.get("GIT_CONFIG_COUNT", "0")
    count = int(count) if count.isdigit() else 0
    env.update({"GIT_CONFIG_COUNT": str(count + 1), f"GIT_CONFIG_KEY_{count}": "core.fsmonitor",
                f"GIT_CONFIG_VALUE_{count}": "false"})
    return env


def git(machine: Machine, cwd: Path, *args: str, timeout: float = 120):
    """Run git in cwd; None when it cannot start. Every git command of the scan goes through here:
    --no-optional-locks keeps git from refreshing the index, and core.fsmonitor=false from starting
    its file-system monitor where a repository turned it on."""
    exe = shutil.which("git", path=machine.path)
    if not exe:
        return None
    try:
        return subprocess.run([exe, "--no-optional-locks", "-c", "core.fsmonitor=false", *args], cwd=str(cwd),
                              env=tool_env(machine), stdin=subprocess.DEVNULL, capture_output=True,
                              timeout=timeout)
    except (OSError, subprocess.SubprocessError):
        return None


def git_out(machine: Machine, cwd: Path, *args: str):
    """git's standard output as bytes, or None when it failed."""
    done = git(machine, cwd, *args)
    return done.stdout if done is not None and done.returncode == 0 else None


def git_error(machine: Machine, cwd: Path, *args: str) -> str:
    done = git(machine, cwd, *args)
    if done is None:
        return "git could not run"
    message = done.stderr.decode("utf-8", "replace").strip().splitlines()
    return "git {} failed: {}".format(args[0], message[0] if message else f"exit {done.returncode}")


def run_tool(machine: Machine, argv: "list[str]", seconds: float) -> "tuple[int | None, bytes, bytes, bool]":
    """Run a package tool in the home folder: (exit, output, error output, stopped at the limit).
    The exit is None when it could not start. Its whole process group is stopped at the limit."""
    try:
        proc = subprocess.Popen(argv, cwd=str(machine.home), env=tool_env(machine), stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
    except OSError as exc:
        return None, b"", os.fsencode(str(exc)), False
    try:
        out, err = proc.communicate(timeout=seconds)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except OSError:
            pass
        proc.communicate()
        return proc.returncode, b"", b"", True
    return proc.returncode, out, err, False


def ask(machine: Machine, argv: "list[str]", seconds: float):
    """Run a package tool's lookup command; its output, or None when it fails or does not answer in
    time."""
    code, out, _, stopped = run_tool(machine, argv, seconds)
    return out if code == 0 and not stopped else None


# --------------------------------------------------------------------------- liveness (6.2)

def live_cwds(*, uid: int, path: str, proc: Path = Path("/proc")) -> "tuple[frozenset[str] | None, str]":
    """The working directories of running processes, and where they came from: ``lsof`` where it is
    on the PATH, else ``/proc``, else nothing. A probe that cannot answer gives (None, "unknown"); so
    does a /proc in which one of the user's own processes cannot be read, since a set with a hole in
    it is not the set of live folders. Other users' processes are not read: a stated boundary."""
    lsof = shutil.which("lsof", path=path)
    if lsof:
        try:
            done = subprocess.run([lsof, "-a", "-d", "cwd", "-Fn"], stdin=subprocess.DEVNULL,
                                  capture_output=True, timeout=120)
        except (OSError, subprocess.SubprocessError):
            return None, "unknown"
        # Each file record is an f line, then its n line. lsof writes a control character in a name
        # escaped (a newline as \n), so a name with a backslash cannot be read back exactly; a record
        # without a name hides a folder. Either leaves a hole in the set (phase-1-r1 F3).
        found, named = [], True
        for line in done.stdout.split(b"\n"):
            if line.startswith(b"f"):
                if not named:
                    return None, "unknown"
                named = False
            elif line.startswith(b"n"):
                if b"\\" in line:
                    return None, "unknown"
                found.append(os.fsdecode(line[1:]))
                named = True
        if done.returncode != 0 or not found or not named:
            return None, "unknown"
        return frozenset(found), "lsof"
    if proc.is_dir():
        found = set()
        try:
            entries = sorted(os.scandir(proc), key=lambda e: e.name)
        except OSError:
            return None, "unknown"
        for entry in entries:
            if not entry.name.isdigit():
                continue
            try:
                if entry.stat(follow_symlinks=False).st_uid != uid:
                    continue
                found.add(os.readlink(os.path.join(entry.path, "cwd")))
            except (FileNotFoundError, ProcessLookupError):  # the process is gone
                continue
            except OSError:
                return None, "unknown"
        return frozenset(found), "proc"
    return None, "unknown"


def is_live(path: Path, cwds: "frozenset[str]") -> bool:
    """Some working directory is the path or under it, compared as path parts."""
    target = Path(os.path.realpath(path)).parts
    return any(Path(cwd).parts[:len(target)] == target for cwd in cwds)


def live(path: Path, machine: Machine) -> bool:
    """A process sits in the path. The script's own folder counts, even when liveness is unknown."""
    return is_live(path, (machine.cwds or frozenset()) | {str(machine.here)})


# --------------------------------------------------------------------------- places and folders

def place_path(place: dict, machine: Machine, repo: "Path | None" = None) -> "Path | None":
    where = place["where"].replace("<uid>", str(machine.uid))
    if where.startswith("~/"):
        return machine.home / where[2:]
    if where.startswith("<temp>/"):
        return machine.temp / where[len("<temp>/"):]
    if where.startswith("<repo>/"):
        return repo / where[len("<repo>/"):] if repo is not None else None
    return None


def places(what: str) -> "list[dict]":
    return [place for place in AGENT_PLACES if place["what"] == what]


def real_dir(path: "Path | None") -> bool:
    """A folder, not a link, and reached through no link: its resolved path is itself (r2 F10)."""
    try:
        return path is not None and path.is_absolute() and stat.S_ISDIR(path.lstat().st_mode) \
            and Path(os.path.realpath(path)) == path
    except OSError:
        return False


def children(folder: Path) -> "list[Path]":
    try:
        return sorted(Path(entry.path) for entry in os.scandir(folder))
    except OSError:
        return []


def has_git(path: Path) -> bool:
    try:
        os.lstat(path / ".git")
        return True
    except OSError:
        return False


def bare_shape(names) -> bool:
    """A folder's entries are those of a bare repository: HEAD, objects and refs (phase-1-r1 F4)."""
    return {"HEAD", "objects", "refs"} <= set(names)


def is_repository(path: Path) -> bool:
    """A checkout (an entry named .git) or a bare repository."""
    if has_git(path):
        return True
    try:
        return stat.S_ISDIR(os.lstat(path).st_mode) and bare_shape(os.listdir(path))
    except OSError:
        return False


def agent_of(path: Path, machine: Machine, repos: "list[Path]") -> str:
    for place in AGENT_PLACES:
        for root in ([place_path(place, machine, repo) for repo in repos] if "<repo>" in place["where"]
                     else [place_path(place, machine)]):
            if root is not None and (path == root or root in path.parents):
                return place["agent"]
    return ""


# --------------------------------------------------------------------------- measuring (6.5)

def measure(path: Path, *, max_files: "int | None" = None, skip: "frozenset[Path]" = frozenset()) -> dict:
    """Walk a path without following links or opening a file: the blocks it holds (a file with
    several hard links counted once), its files, newest modification time, whether it holds a
    socket or a pipe (``special``) or an entry named .git (``repository``), whether the walk was
    cut short or refused (``partial``), and a digest over every entry walked (path below the
    root, kind, device, file number, size, modification time and status-change time).
    ``cut`` says the file limit stopped it: what lies beyond was never seen, and an unlink would
    reach it (phase-2-r1 F5). A folder in ``skip`` is not walked."""
    limit = MAX_FILES if max_files is None else max_files
    found = {"bytes": 0, "files": 0, "newest": 0.0, "special": False, "partial": False,
             "cut": False, "repository": False}
    digest = hashlib.sha256()
    counted = set()
    stack = [(path, "")]
    while stack:
        current, rel = stack.pop()
        try:
            info = os.lstat(current)
        except FileNotFoundError:
            continue
        except OSError:
            found["partial"] = True
            continue
        mode = info.st_mode
        digest.update(os.fsencode(rel) + b"\0" + "{:o} {} {} {} {} {}\n".format(
            stat.S_IFMT(mode), info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns).encode())
        found["newest"] = max(found["newest"], info.st_mtime)
        if not stat.S_ISDIR(mode) or info.st_nlink < 2 or (info.st_dev, info.st_ino) not in counted:
            found["bytes"] += getattr(info, "st_blocks", 0) * 512 if hasattr(info, "st_blocks") else info.st_size
        if not stat.S_ISDIR(mode):
            if info.st_nlink > 1:
                if (info.st_dev, info.st_ino) in counted:
                    found["bytes"] -= getattr(info, "st_blocks", 0) * 512
                counted.add((info.st_dev, info.st_ino))
            found["files"] += 1
            if stat.S_ISSOCK(mode) or stat.S_ISFIFO(mode):
                found["special"] = True
            if found["files"] >= limit:
                found["partial"] = found["cut"] = True
                break
            continue
        if current != path and current in skip:
            continue
        try:
            names = sorted(entry.name for entry in os.scandir(current))
        except FileNotFoundError:
            continue
        except OSError:
            found["partial"] = True
            continue
        if ".git" in names or bare_shape(names):
            found["repository"] = True
        for name in reversed(names):
            stack.append((current / name, f"{rel}/{name}" if rel else name))
    found["digest"] = digest.hexdigest()
    return found


def member(path: Path, measured: dict) -> dict:
    """What phase 2 compares before it unlinks a path (S0.3)."""
    try:
        info = os.lstat(path)
        device, inode = info.st_dev, info.st_ino
    except OSError:
        device, inode = 0, 0
    return {"path": str(path), "device": device, "inode": inode, "bytes": measured["bytes"],
            "files": measured["files"], "newest": measured["newest"], "digest": measured["digest"]}


def ago(seconds: float) -> str:
    days = int(max(seconds, 0) // DAY)
    return "today" if days == 0 else "1 day ago" if days == 1 else f"{days} days ago"


def size(count: int) -> str:
    value = float(count)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024 or unit == "TB":
            return f"{int(value)} B" if unit == "B" else f"{value:.1f} {unit}"
        value /= 1024
    return f"{count} B"


# --------------------------------------------------------------------------- worktrees (6.4)

def parse_worktrees(out: bytes) -> "list[dict]":
    """``git worktree list --porcelain -z``: one dict per worktree, the main checkout first."""
    records, current = [], {}
    for field in out.split(b"\0"):
        if not field:
            if current:
                records.append(current)
            current = {}
            continue
        name, _, value = field.partition(b" ")
        current[name.decode("ascii", "replace")] = os.fsdecode(value)
    if current:
        records.append(current)
    return records


def listing(machine: Machine, folder: Path) -> "list[dict] | None":
    out = git_out(machine, folder, "worktree", "list", "--porcelain", "-z")
    return parse_worktrees(out) if out is not None else None


def main_checkout(machine: Machine, folder: Path) -> "Path | None":
    """The repository's first listed worktree: its main checkout, or the bare repository itself,
    whose linked worktrees are read the same way (phase-1-r1 F12)."""
    found = listing(machine, folder)
    if not found or "worktree" not in found[0]:
        return None
    return Path(found[0]["worktree"])


def repositories(machine: Machine, settings: dict, extra=()) -> "list[Path]":
    """The main checkouts to scan, each once: the one that holds the script's working directory,
    those that own a checkout one or two levels under a worktrees place, and those that are direct
    children of a folder in ``extra`` or the ``repo_dirs`` setting. A ``<repo>/`` place is read
    under every repository found, until no new one is found (close-r1 F6)."""
    def checkouts_in(root: "Path | None") -> "list[Path]":
        if not real_dir(root):
            return []
        found_here = []
        for child in children(root):
            if real_dir(child):
                found_here.extend([child] if has_git(child) else [])
                found_here.extend(grand for grand in children(child) if real_dir(grand) and has_git(grand))
        return found_here

    candidates = [machine.here]
    for place in places("worktrees"):
        candidates.extend(checkouts_in(place_path(place, machine)))
    for folder in [*extra, *settings.get("repo_dirs", [])]:
        folder = Path(folder)
        if real_dir(folder):
            candidates.extend(child for child in children(folder) if real_dir(child) and is_repository(child))
    found, read = [], set()
    while candidates:
        for candidate in candidates:
            if not Path(candidate).is_dir():
                continue
            main = main_checkout(machine, Path(candidate))
            if main is not None and main not in found:
                found.append(main)
        candidates = []
        for repo in found:
            if repo in read:
                continue
            read.add(repo)
            for place in places("worktrees"):
                if place["where"].startswith("<repo>/"):
                    candidates.extend(checkouts_in(place_path(place, machine, repo)))
    return found


def registered(repos: "list[Path]", machine: Machine) -> "frozenset[Path]":
    """Every worktree path git lists for the repositories, main checkouts included."""
    paths = set()
    for main in repos:
        for record in listing(machine, main) or []:
            if "worktree" in record:
                paths.add(Path(record["worktree"]))
    return frozenset(paths)


def unreached(machine: Machine, cwd: Path, heads: "list[str]") -> "int | None":
    """How many commits the heads reach that no branch, tag or remote-tracking ref holds; None when
    git could not count them. The heads are given in chunks, and any chunk above 0 is enough."""
    unique = sorted({head for head in heads if head})
    total = 0
    for start in range(0, len(unique), 200):
        out = git_out(machine, cwd, "rev-list", "--count", *unique[start:start + 200],
                      "--not", "--branches", "--tags", "--remotes")
        if out is None:
            return None
        total += int(out.strip() or 0)
        if total:
            return total
    return total


def one_line(out: "bytes | None") -> "str | None":
    """A path git or a file gives as its whole answer: only the one line end is taken off, so a
    space or a line break inside the name stays (phase-2-r1 F9)."""
    if out is None:
        return None
    return os.fsdecode(out[:-1] if out.endswith(b"\n") else out)


def reflog(machine: Machine, cwd: Path, ref: str) -> "list[str] | None":
    out = git_out(machine, cwd, "reflog", "show", "--format=%H", ref, "--")
    return out.decode("ascii", "replace").split() if out is not None else None


def registration_name(machine: Machine, main: Path, path: Path) -> "str | None":
    """The folder under the common git folder's worktrees/ whose gitdir file names the worktree."""
    answer = one_line(git_out(machine, main, "rev-parse", "--absolute-git-dir"))
    if not answer:
        return None
    admin = Path(answer) / "worktrees"
    for folder in children(admin):
        try:
            named = one_line((folder / "gitdir").read_bytes())
        except OSError:
            continue
        if not named:
            continue
        # git 2.48 can write the path relative to this folder (phase-1-r1 F12)
        if Path(os.path.normpath(folder / named)).parent == path:
            return folder.name
    return None


def parse_status(out: bytes) -> "tuple[list[str], list[str]]":
    """``status --porcelain=v1 -z``: (changed or untracked paths, ignored paths)."""
    changed, ignored = [], []
    fields = out.split(b"\0")
    index = 0
    while index < len(fields):
        field = fields[index]
        index += 1
        if len(field) < 4:
            continue
        code, rel = field[:2], os.fsdecode(field[3:])
        if code == b"!!":
            ignored.append(rel)
        else:
            changed.append(rel)
        if code[:1] in b"RC" or code[1:2] in b"RC":  # a rename or a copy, in either column: the next
            # field is the source path (phase-1-r1 F13)
            index += 1
    return changed, ignored


def split_index(machine: Machine, checkout: Path) -> bool:
    """The repository keeps a shared index (``sharedindex.*`` in its git folder or its common one),
    or git could not say where those are. Git sets the shared index's time whenever it reads it."""
    folders = set()
    for flag in ("--absolute-git-dir", "--git-common-dir"):  # one answer each: a name may hold a line
        answer = one_line(git_out(machine, checkout, "rev-parse", flag))  # break (phase-2-r1 F9)
        if not answer:
            return True
        folders.add(checkout / answer)
    return any(child.name.startswith("sharedindex.") for folder in folders for child in children(folder))


def holds_registered(path: Path, taken: "frozenset[Path]") -> "frozenset[Path]":
    return frozenset(other for other in taken if other == path or path in other.parents)


def ignored_entries(machine: Machine, worktree: Path, rels: "list[str]", taken: "frozenset[Path]") -> "list[dict]":
    """W9: the ignored paths that count. One that is another registered worktree does not; one that
    holds one counts when anything under it lies outside every registered worktree (h)."""
    others = taken - {worktree}
    entries = []
    for rel in rels:
        path = worktree / rel.rstrip("/")
        nested = holds_registered(path, others)
        if path in nested:
            continue
        measured = measure(path, skip=nested)
        if nested and measured["files"] == 0 and not measured["partial"]:  # a cut walk proves nothing (F6)
            continue
        entries.append({"path": rel, "bytes": measured["bytes"], "digest": measured["digest"],
                        "repository": measured["repository"],
                        **({"partial": True} if measured["partial"] else {})})  # close-r2 F7
    if entries:
        kinds = ignored_kinds(worktree, machine)
        for entry in entries:
            entry["kind"] = kinds.get(entry["path"]) if kinds is not None else None
    return entries


def worktree_row(machine: Machine, settings: dict, main: Path, record: dict, taken: "frozenset[Path]",
                 repos: "list[Path]") -> dict:
    path = Path(record["worktree"])
    row = {"kind": "worktree", "tier": "review", "agent": agent_of(path, machine, repos), "path": str(path),
           "bytes": 0, "evidence": [], "blocked": [], "facts": {"repository": str(main),
                                                                 "head": record.get("HEAD", ""),
                                                                 "branch": record.get("branch", "")},
           "action": {"by": "git", "argv": ["git", "-C", str(main), "worktree", "remove", str(path)]}}
    evidence, blocked, facts = row["evidence"], row["blocked"], row["facts"]

    if "prunable" in record:  # W1: the folder is gone; what git keeps for it is still there
        evidence.append("the folder is gone; git still lists it")
        evidence.append("removing it discards the registration's index, which the scan cannot read without the folder")
        name = registration_name(machine, main, path)
        heads = reflog(machine, main, f"worktrees/{name}/HEAD") if name else None
        head = git_out(machine, main, "rev-parse", "--verify", "-q", f"worktrees/{name}/HEAD") if name else None
        count = unreached(machine, main, [os.fsdecode(head.strip()), *heads]) \
            if head is not None and heads is not None else None
        if count is None:
            blocked.append("its registration could not be read")
        elif count:
            blocked.append("commits no ref reaches")
            evidence.append(f"{count} commits no ref reaches, in its HEAD or reflog")
        return row

    try:
        info = os.lstat(path)
        facts.update(device=info.st_dev, inode=info.st_ino)
    except OSError:
        facts.update(device=0, inode=0)
    nested = holds_registered(path, taken - {path}) - {path}
    measured = measure(path, skip=nested)
    row["bytes"] = measured["bytes"]
    facts["newest"] = measured["newest"]
    failures = []

    if split_index(machine, path):  # reading a split index touches the shared one (phase-1-r1 F9)
        evidence.insert(0, "its index is split; git would touch the shared index to read it, so it was not read")
        blocked.append("an index the scan did not read")
        return row
    status = git_out(machine, path, "status", "--porcelain=v1", "-z", "--untracked-files=normal", "--ignored")
    flags = git_out(machine, path, "ls-files", "-v", "-z")
    heads = reflog(machine, path, "HEAD")
    count = unreached(machine, path, [record.get("HEAD", ""), *heads]) if heads is not None else None
    if status is None:
        failures.append(git_error(machine, path, "status", "--porcelain=v1"))
        changed, ignored = [], []
    else:
        changed, ignored = parse_status(status)
    hidden = []
    if flags is None:
        failures.append(git_error(machine, path, "ls-files", "-v"))
    else:
        hidden = [field[2:] for field in flags.split(b"\0") if len(field) > 2
                  and (field[:1].islower() or field[:1] == b"S")]
    if count is None:
        failures.append(git_error(machine, path, "reflog", "show", "HEAD"))

    # blocked: tested for every worktree whose folder exists, whatever row gives the tier
    if nested:  # git worktree remove deletes a worktree nested in it, work and all (phase-1-r1 F1)
        blocked.append("holds another worktree, which git worktree remove would delete with it")
    if changed:
        blocked.append("modified or untracked files")
    if hidden:
        blocked.append("files git was told not to check")
    if count:
        blocked.append("commits no ref reaches")
    if failures:  # what git did not answer could be the only copy of work (phase-2-r1 F7)
        blocked.append("git could not answer for it")

    entries = ignored_entries(machine, path, ignored, taken) if status is not None else []
    facts["ignored"] = entries
    if any(entry["repository"] for entry in entries):  # git deletes it with its ignored files (phase-2-r1 F6)
        blocked.append("an ignored folder holds a git repository, which git worktree remove would delete")
    # git deletes what the walk never reached, a repository included (close-r1 F2)
    if measured["cut"]:
        blocked.append(f"more than {MAX_FILES} files: the walk stopped before the end")
    if any(entry.get("partial") for entry in entries):
        blocked.append("an ignored folder the walk could not read to the end")

    def tier(name: str, why: str) -> dict:
        row["tier"] = name
        evidence.insert(0, why)
        return row

    if live(path, machine):                                            # W2
        return tier("keep", "a process is working in it")
    if "locked" in record:                                             # W3
        return tier("keep", "locked" + (": " + record["locked"] if record["locked"] else ""))
    if machine.cwds is None:                                           # W4
        return tier("review", "liveness is unknown: no process list could be read")
    if failures:
        evidence.extend(failures)
        return tier("review", "git could not answer for it")
    if measured["partial"]:  # its size and age are lower bounds (S5; close-r1 F2)
        return tier("review", "the walk was cut short or a folder could not be read")
    if changed:                                                        # W5
        return tier("review", f"{len(changed)} modified or untracked files")
    if hidden:
        return tier("review", f"{len(hidden)} files git was told not to check (assume-unchanged or skip-worktree)")
    if count:                                                          # W6
        return tier("review", f"{count} commits no ref reaches, in its HEAD or reflog")
    remotes = git_out(machine, path, "remote")
    ahead = git_out(machine, path, "rev-list", "--count", "HEAD", "--not", "--remotes")
    if remotes is None or ahead is None:
        return tier("review", git_error(machine, path, "rev-list", "--count"))
    if not remotes.strip():                                            # W7
        return tier("review", "the repository has no remote")
    if int(ahead.strip() or 0):
        return tier("review", f"{int(ahead.strip())} commits on no remote-tracking ref")
    evidence.append("clean")
    evidence.append("every commit is on a remote-tracking ref, as of the last fetch")
    gitdir = git_out(machine, path, "rev-parse", "--absolute-git-dir")
    newest = 0.0
    if gitdir is not None:
        folder = Path(os.fsdecode(gitdir.strip()))
        for name in ("HEAD", "index", "logs/HEAD"):
            try:
                newest = max(newest, os.stat(folder / name).st_mtime)
            except OSError:
                pass
    if gitdir is None or not newest:
        return tier("review", "the time of its last git activity could not be read")
    if machine.now - newest < settings["min_age_days"] * DAY:          # W8
        return tier("review", f"last git activity {ago(machine.now - newest)}")
    evidence.append(f"last git activity {ago(machine.now - newest)}")
    if nested:                                                         # W9, ruled 2026-12-04 (o)
        return tier("review", "holds another worktree: " + ", ".join(sorted(str(n) for n in nested)))
    if entries:                                                        # W9
        return tier("review", "ignored: " + ", ".join(
            "{} {}{}".format(e["path"], size(e["bytes"]), f" ({e['kind']})" if e["kind"] else "") for e in entries))
    evidence.append("no ignored file")
    row["tier"] = "safe"                                               # W10
    return row


def worktree_rows(machine: Machine, settings: dict, repos: "list[Path]") -> "list[dict]":
    taken = registered(repos, machine)
    found = []
    for main in repos:
        records = listing(machine, main) or []
        for record in records[1:]:
            if "worktree" in record and "bare" not in record:
                found.append(worktree_row(machine, settings, main, record, taken, repos))
    return found


# --------------------------------------------------------------------------- the hand-off helper (6.3)

def ignored_kinds(checkout: Path, machine: Machine) -> "dict[str, str] | None":
    """Each ignored path's kind from ``handoff.py ignored --all --json``, or None when the script is
    not there, fails, or prints what is not a list of {path, kind}. A kind is a hint, and the list
    of rebuild paths X3 reads; it never makes a row safe (r1 F1)."""
    if not HANDOFF.is_file():
        return None
    try:
        done = subprocess.run([sys.executable, str(HANDOFF), "ignored", "--all", "--json", "--repo", str(checkout)],
                              cwd=str(checkout), env=tool_env(machine), stdin=subprocess.DEVNULL,
                              capture_output=True, timeout=600)
        data = json.loads(done.stdout) if done.returncode == 0 else None
    except (OSError, subprocess.SubprocessError, ValueError):
        return None
    if not isinstance(data, list) or not all(isinstance(entry, dict) and isinstance(entry.get("path"), str)
                                             and isinstance(entry.get("kind"), str) for entry in data):
        return None
    return {entry["path"]: entry["kind"] for entry in data}


# --------------------------------------------------------------------------- scratch (6.5)

def scratch_folders(machine: Machine, settings: dict, repos: "list[Path]") -> "list[tuple[Path, str, bool, bool]]":
    """(folder, agent, is an agent's own scratch place, only entries holding no checkout)."""
    own = [(place_path(p, machine), p["agent"]) for p in places("scratch")]
    folders = [(machine.temp, "", False, False)]
    folders += [(path, agent, True, False) for path, agent in own]
    folders += [(Path(folder), "", False, False) for folder in settings.get("scratch_dirs", [])]
    for place in places("worktrees"):
        roots = [place_path(place, machine, repo) for repo in repos] if "<repo>" in place["where"] \
            else [place_path(place, machine)]
        folders += [(root, place["agent"], False, True) for root in roots]
    seen, found = set(), []
    for folder, agent, is_own, no_checkout in folders:
        if real_dir(folder) and folder not in seen:
            seen.add(folder)
            found.append((folder, agent, is_own, no_checkout))
    return found


def scratch_entry(machine: Machine, settings: dict, path: Path, agent: str, is_own: bool) -> "dict | None":
    try:
        info = os.lstat(path)
    except OSError:
        return None
    mode = info.st_mode
    if not (stat.S_ISDIR(mode) or stat.S_ISREG(mode)) or info.st_uid != machine.uid:   # S1
        return None
    measured = measure(path)
    row = {"kind": "scratch", "tier": "review", "agent": agent, "path": str(path), "bytes": measured["bytes"],
           "evidence": [], "blocked": [], "facts": {}, "members": [member(path, measured)],
           "action": {"by": "unlink"}}
    age = machine.now - measured["newest"]
    # blocked: set for every entry, whatever row gives the tier, so that a row with a refusal is
    # never gathered with others (phase-1-r1 F5)
    if stat.S_ISDIR(mode) and is_repository(path):
        row["blocked"].append("a git checkout: remove it with git" if has_git(path)
                              else "a bare git repository: remove it with git")
    if measured["cut"]:  # an unlink would reach what the walk never saw (phase-2-r1 F5)
        row["blocked"].append(f"more than {MAX_FILES} files: the walk stopped before the end")

    def tier(name: str, *why: str) -> dict:
        row["tier"] = name
        row["evidence"].extend(why)
        return row

    if live(path, machine):                                                      # S2
        return tier("keep", "a process is working in it")
    if measured["special"]:                                                      # S3
        return tier("keep", "holds a socket or a pipe")
    if machine.cwds is None:                                                     # S4
        return tier("review", "liveness is unknown: no process list could be read")
    if measured["partial"]:                                                      # S5
        return tier("review", "the walk was cut short or a folder could not be read")
    if measured["repository"]:                                                   # S6
        return tier("review", "holds a git repository")
    if age < settings["min_age_days"] * DAY:                                     # S7
        return tier("review", f"changed {ago(age)}")
    if is_own:                                                                   # S8
        return tier("safe", f"old and unused, in {agent}'s own scratch folder", f"last changed {ago(age)}")
    return tier("review", "old and unused; nothing shows it can be thrown away", f"last changed {ago(age)}")  # S9


def scratch_rows(machine: Machine, settings: dict, taken: "frozenset[Path]", repos=()) -> "list[dict]":
    own = {place_path(p, machine) for p in places("scratch")}
    found, small = [], {}
    seen = set()
    for folder, agent, is_own, no_checkout in scratch_folders(machine, settings, list(repos)):
        for path in children(folder):
            if path in own or path in taken or path in seen:
                continue
            seen.add(path)
            if no_checkout and (has_git(path) or real_dir(path) and any(
                    has_git(child) for child in children(path) if real_dir(child))):
                continue
            row = scratch_entry(machine, settings, path, agent, is_own)
            if row is None:
                continue
            if row["bytes"] < settings["min_mb"] * MB and not row["blocked"]:
                small.setdefault((folder, row["tier"]), []).append(row)
            else:
                found.append(row)
    for (folder, tier), group in small.items():
        if len(group) == 1:
            found.append(group[0])
            continue
        found.append({"kind": "scratch", "tier": tier, "agent": group[0]["agent"], "path": str(folder),
                      "bytes": sum(r["bytes"] for r in group),
                      "evidence": [f"{len(group)} entries under {settings['min_mb']} MB", group[0]["evidence"][0]],
                      "blocked": [], "facts": {}, "members": [r["members"][0] for r in group],
                      "action": {"by": "unlink"}})
    return found


# --------------------------------------------------------------------------- history (6.6)

def sessions(place: dict, machine: Machine) -> "list[dict]":
    """Each session of one history place: a regular file at exactly its pattern's depth whose name
    matches, reached through no link; for Claude Code, with the folder of the same name beside it."""
    root = place_path(place, machine)
    if not real_dir(root):
        return []
    found = []
    for pattern in place["sessions"]:
        parts = pattern.split("/")
        level = [root]
        for part in parts[:-1]:
            level = [child for folder in level for child in children(folder)
                     if (part == "*" or child.name == part) and real_dir(child)]
        last = parts[-1]
        for folder in level:
            for path in children(folder):
                if last == "<uuid>.jsonl":
                    if not path.name.endswith(".jsonl"):
                        continue
                    try:
                        uuid.UUID(path.name[:-len(".jsonl")])
                    except ValueError:
                        continue
                elif not fnmatch.fnmatchcase(path.name, last):
                    continue
                try:
                    info = os.lstat(path)
                except OSError:
                    continue
                if not stat.S_ISREG(info.st_mode):
                    continue
                session = {"path": str(path), "device": info.st_dev, "inode": info.st_ino,
                           "bytes": getattr(info, "st_blocks", 0) * 512, "newest": info.st_mtime}
                beside = path.with_name(path.name[:-len(".jsonl")]) if last == "<uuid>.jsonl" else None
                if beside is not None and real_dir(beside):
                    measured = measure(beside)
                    folder_info = os.lstat(beside)
                    session["beside"] = {"path": str(beside), "device": folder_info.st_dev,
                                         "inode": folder_info.st_ino, "bytes": measured["bytes"],
                                         "digest": measured["digest"]}
                    session["bytes"] += measured["bytes"]
                    session["newest"] = max(session["newest"], measured["newest"])
                    if measured["partial"]:  # its age is not known (phase-1-r1 F7)
                        session["partial"] = True
                found.append(session)
    return found


def history_row(machine: Machine, settings: dict, place: dict) -> "dict | None":
    """One history place's row: always review; its members are the sessions older than the cut."""
    root = place_path(place, machine)
    if not real_dir(root):
        return None
    cut = settings["history_age_days"]
    every = sessions(place, machine)
    older = [s for s in every if not s.get("partial") and machine.now - s["newest"] > cut * DAY]
    evidence = [f"{len(every)} sessions, {len(older)} of them last written more than {cut} days ago "
                f"({size(sum(s['bytes'] for s in older))})"]
    if place["agent"] in HISTORY_NOTES:
        evidence.append(HISTORY_NOTES[place["agent"]])
    return {"kind": "history", "tier": "review", "agent": place["agent"], "path": str(root),
            "bytes": sum(s["bytes"] for s in every), "evidence": evidence, "blocked": [],
            "facts": {"sessions": len(every), "bytes": sum(s["bytes"] for s in every),
                      "older_sessions": len(older), "older_bytes": sum(s["bytes"] for s in older),
                      "cut_days": cut},
            "members": older, "action": {"by": "unlink"}}


def history_rows(machine: Machine, settings: dict) -> "list[dict]":
    return [row for row in (history_row(machine, settings, place) for place in places("history"))
            if row is not None]


# --------------------------------------------------------------------------- caches (6.7)

def package_row(machine: Machine, entry: tuple, seen: set, *, ask_seconds: float = 30) -> "dict | None":
    """X1 for one package tool of PACKAGE_TOOLS: its cache folder's row, or None (X2). A folder in
    ``seen`` gives no second row; the folder is added to it."""
    tool, found_by, part, removal = entry
    exe = shutil.which(tool, path=machine.path)
    if not exe:
        return None
    how, where = found_by[0], found_by[1:]
    if how == "ask":
        out = ask(machine, [exe, *where[0][1:]], ask_seconds)
        # The path is the whole answer but its one line end: a space is part of the name, and an
        # answer of two lines names no one folder (phase-1-r1 F2).
        answer = os.fsdecode(out or b"")
        answer = answer[:-1] if answer.endswith("\n") else answer
        if not answer or "\n" in answer:
            return None                                                                 # X2
        folder = Path(answer)
    else:
        variable, default = where
        folder = Path(machine.env.get(variable) or machine.home / default)
    folder = folder / part if part else folder
    if not real_dir(folder) or folder in seen:
        return None
    seen.add(folder)
    measured = measure(folder)
    row = {"kind": "cache", "tier": "safe", "agent": "", "path": str(folder), "bytes": measured["bytes"],
           "evidence": [f"{tool}'s cache"], "blocked": [],
           "facts": {"tool": tool, "device": os.lstat(folder).st_dev, "inode": os.lstat(folder).st_ino,
                     "newest": measured["newest"]}}
    if removal[0] == "tool":
        row["action"] = {"by": tool, "argv": [tool, *removal[1][1:]]}
    else:
        row["action"] = {"by": "unlink"}
        row["members"] = [member(folder, measured)]
    # what the walk never reached could be a repository, whoever cleans the folder (phase-2-r1 F5;
    # close-r2 F1)
    if measured["cut"]:
        row["blocked"].append(f"more than {MAX_FILES} files: the walk stopped before the end")
    elif measured["partial"]:
        row["blocked"].append("a folder in it could not be read")
    if measured["repository"] or is_repository(folder):  # git, not a cache tool, removes a checkout (close-r1 F8)
        row["blocked"].append("holds a git repository: remove it with git")
    if live(folder, machine):
        row["tier"] = "keep"
        row["evidence"].append("a process is working in it")
    elif machine.cwds is None:
        row["tier"] = "review"
        row["evidence"].append("liveness is unknown: no process list could be read")
    elif measured["partial"]:
        row["tier"] = "review"
        row["evidence"].append("the walk was cut short or a folder could not be read")
    elif measured["repository"]:
        row["tier"] = "review"
        row["evidence"].append("holds a git repository")
    return row


def build_row(machine: Machine, checkout: Path, taken: "frozenset[Path]") -> "dict | None":
    """X3 for one checkout: the ignored paths the hand-off script calls rebuild, or None."""
    kinds = ignored_kinds(checkout, machine) if not split_index(machine, checkout) else None
    if not kinds:
        return None
    members = []
    for rel, kind in sorted(kinds.items()):
        path = checkout / rel.rstrip("/")
        if kind != "rebuild" or path.name == ".git" or holds_registered(path, taken):
            continue
        measured = measure(path)
        # git, not an unlink, removes a repository (phase-1-r1 F10); a walk that did not reach the
        # end cannot say there is none (phase-2-r1 F5)
        if measured["repository"] or measured["partial"]:
            continue
        members.append(member(path, measured))
    if not members:
        return None
    is_live = live(checkout, machine)
    return {"kind": "cache", "tier": "keep" if is_live else "review", "agent": "", "path": str(checkout),
            "bytes": sum(m["bytes"] for m in members),
            "evidence": ["a process is working in the checkout" if is_live else "build output git ignores",
                         ", ".join("{} {}".format(Path(m["path"]).name, size(m["bytes"])) for m in members)],
            "blocked": [], "facts": {"checkout": str(checkout)}, "members": members,
            "action": {"by": "unlink"}}


def cache_rows(machine: Machine, settings: dict, checkouts: "list[Path]", taken: "frozenset[Path]", *,
               ask_seconds: float = 30) -> "list[dict]":
    found, seen = [], set()
    for entry in PACKAGE_TOOLS:                                                         # X1
        row = package_row(machine, entry, seen, ask_seconds=ask_seconds)
        if row is not None:
            found.append(row)
    for checkout in checkouts:                                                          # X3
        if checkout in seen:  # a package cache is this checkout: one row for one path (phase-1-r1 F11)
            continue
        row = build_row(machine, checkout, taken)
        if row is not None:
            found.append(row)
    return found


# --------------------------------------------------------------------------- the report (6.8)

def display(path: str, machine: Machine) -> str:
    """The path with the temp folder written <temp> and the home ~, for ids."""
    for root, name in ((str(machine.temp), "<temp>"), (str(machine.home), "~")):
        if path == root or path.startswith(root + os.sep):
            return name + path[len(root):]
    return path


def gathered(row: dict) -> bool:
    return any(m.get("path") != row["path"] for m in row.get("members") or []) and row["kind"] == "scratch"


def id_key(row: dict, machine: Machine) -> "tuple[str, str]":
    """The kind and the full digest a row's id is cut from."""
    text = display(row["path"], machine) + ("\0" + row["tier"] if gathered(row) else "")
    return row["kind"], hashlib.sha256(os.fsencode(text)).hexdigest()


def id_fits(row: dict, machine: Machine) -> bool:
    """The row's id is one row_ids could give it: its kind, then at least ID_DIGITS digits of its key,
    lengthened four at a time (phase-2-r1 F2)."""
    kind, digest = id_key(row, machine)
    width = len(row["id"]) - len(kind) - 1
    return width >= ID_DIGITS and (width - ID_DIGITS) % 4 == 0 and row["id"] == f"{kind}-{digest[:width]}"


def row_ids(rows: "list[dict]", machine: Machine, digits: int = ID_DIGITS) -> None:
    """Give each row its id: its kind and the first digits of the SHA-256 of its path (home ~, temp
    <temp>; for a gathered row the folder and the tier). Two rows that would share an id take four
    more digits each until they differ. Two rows of one kind with one key are an error."""
    keys = [id_key(row, machine) for row in rows]
    if len(set(keys)) < len(keys):
        raise ValueError("two rows of one kind have one path")
    widths = [digits] * len(rows)
    while True:
        ids = [f"{kind}-{digest[:width]}" for (kind, digest), width in zip(keys, widths)]
        counts = {}
        for name in ids:
            counts[name] = counts.get(name, 0) + 1
        clashing = [index for index, name in enumerate(ids) if counts[name] > 1]
        if not clashing:
            break
        for index in clashing:
            widths[index] += 4
    for row, name in zip(rows, ids):
        row["id"] = name


def scan(machine: Machine, settings: dict, *, kinds=KINDS, repos=()) -> dict:
    """The report: rows of each kind asked for, each with its tier, evidence and what removing it
    would do. Nothing is changed (S0.1)."""
    mains = repositories(machine, settings, [Path(r) for r in repos])
    taken = registered(mains, machine)
    rows = []
    if "worktree" in kinds:
        rows += worktree_rows(machine, settings, mains)
    if "scratch" in kinds:
        rows += scratch_rows(machine, settings, taken, mains)
    if "history" in kinds:
        rows += history_rows(machine, settings)
    if "cache" in kinds:
        checkouts = [p for p in sorted(taken) if real_dir(p) and has_git(p)]
        rows += cache_rows(machine, settings, checkouts, taken)
    rows = [{"id": "", **row} for row in rows]
    row_ids(rows, machine)
    rows.sort(key=lambda r: (TIERS.index(r["tier"]), -r["bytes"], r["id"]))
    return {"version": REPORT_VERSION,
            "taken_at": time.strftime("%Y-%m-%dT%H:%M:%S+00:00", time.gmtime(machine.now)),
            "volume": {"path": str(machine.home), "free_bytes": machine.free_bytes,
                       "total_bytes": machine.total_bytes},
            "liveness": machine.liveness,
            "settings": {key: settings[key] for key in ("min_age_days", "history_age_days", "min_mb")},
            "rows": rows}


def escaped(text: str) -> str:
    """One line: a control character is written escaped."""
    return "".join(ch if ch.isprintable() else ch.encode("unicode_escape").decode("ascii") for ch in text)


def shown_path(path: str, home: str) -> str:
    """A path as the printed report shows it: the home folder as ~, on one line."""
    if path == home or path.startswith(home.rstrip(os.sep) + os.sep):
        path = "~" + path[len(home):]
    return escaped(path)


def render(report: dict) -> "list[str]":
    """The printed report: the free space and the liveness source, then per tier a heading with its
    total and one line per row (id, size, kind, path, evidence). Paths under the home print with ~."""
    home = report["volume"]["path"]

    def show(path: str) -> str:
        return shown_path(path, home)

    volume = report["volume"]
    lines = [f"disk-cleanup scan at {report['taken_at']}: {size(volume['free_bytes'])} free of "
             f"{size(volume['total_bytes'])} on the volume of {show(home)}; liveness from {report['liveness']}"]
    for tier in TIERS:
        rows = [row for row in report["rows"] if row["tier"] == tier]
        if not rows:
            continue
        lines.append(f"{tier}: {len(rows)} row{'s' if len(rows) != 1 else ''}, "
                     f"{size(sum(row['bytes'] for row in rows))}")
        for row in rows:
            evidence = list(row["evidence"])
            if len(row.get("members") or []) > 1:
                evidence.append(f"{len(row['members'])} paths")
            if row["blocked"]:
                evidence.append("blocked: " + ", ".join(row["blocked"]))
            lines.append("  {}  {:>9}  {:<8}  {}  {}".format(row["id"], size(row["bytes"]), row["kind"],
                                                         show(row["path"]), escaped("; ".join(evidence))))
    if len(lines) == 1:
        lines.append("nothing found")
    return lines


# --------------------------------------------------------------------------- remove (phase 2)
# remove reads the JSON report scan wrote, judges each named row again with the scan's own
# producers, and acts only on a row whose tier and facts are what the scan recorded (S0.3). The
# folders it may unlink in come from the machine, the settings and git, never from the report.

OPEN_FOLDER = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | getattr(os, "O_NOFOLLOW", 0)


def plan_error(message: str):
    """A plan file or arguments remove cannot use: say why on standard error and exit 2."""
    print(f"disk_cleanup.py remove: {message}", file=sys.stderr)
    raise SystemExit(2)


def whole(value) -> bool:
    """An int that is not a bool: JSON's true is no count (phase-2-r1 F8)."""
    return type(value) is int


def scan_row_shape(row) -> bool:
    """The fields remove reads, with their types. A row of a kind that lists members (scratch,
    history, build output, or any row removed by unlinking) has a list of them; a worktree or a
    tool's cache has none (phase-2-r1 F8)."""
    if not (isinstance(row, dict) and isinstance(row.get("id"), str) and row["id"]
            and row.get("kind") in KINDS and row.get("tier") in TIERS and isinstance(row.get("path"), str)
            and whole(row.get("bytes")) and isinstance(row.get("blocked"), list)
            and isinstance(row.get("facts"), dict) and isinstance(row.get("action"), dict)
            and isinstance(row["action"].get("by"), str)):
        return False
    members = row.get("members")
    listed = row["kind"] in ("scratch", "history") or row["action"]["by"] == "unlink" or "checkout" in row["facts"]
    if not listed:
        return members is None
    return isinstance(members, list) and all(
        isinstance(m, dict) and isinstance(m.get("path"), str) and whole(m.get("device"))
        and whole(m.get("inode")) and whole(m.get("bytes")) for m in members)


def read_plan(path: Path) -> dict:
    """The report scan wrote, checked: version 1, every row of a scan row's shape, no id twice. Exit 2
    on anything else, before any row is looked at."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        plan_error(f"{path}: not a JSON report of scan: {exc}")
    if not isinstance(data, dict) or not whole(data.get("version")) or data["version"] != REPORT_VERSION \
            or not isinstance(data.get("rows"), list):
        plan_error(f"{path}: not a version {REPORT_VERSION} report of scan")
    seen = set()
    for row in data["rows"]:
        if not scan_row_shape(row):
            name = row.get("id") if isinstance(row, dict) else None
            plan_error(f"{path}: a row without the fields of a scan row ({escaped(str(name))})")
        if row["id"] in seen:
            plan_error(f"{path}: the id {escaped(row['id'])} is on two rows")
        seen.add(row["id"])
    return data


def unique(paths) -> "list[Path]":
    found = []
    for path in paths:
        if path not in found:
            found.append(path)
    return found


def place_repos(folder: Path, machine: Machine) -> "list[Path]":
    """The repository whose <repo>/... worktrees place of AGENT_PLACES the folder is, when git says
    it is a main checkout."""
    found = []
    for place in places("worktrees"):
        if not place["where"].startswith("<repo>/"):
            continue
        tail = Path(place["where"][len("<repo>/"):]).parts
        if len(folder.parts) > len(tail) and folder.parts[-len(tail):] == tail:
            repo = Path(*folder.parts[:-len(tail)])
            if main_checkout(machine, repo) == repo:
                found.append(repo)
    return found


def lists_checkout(machine: Machine, checkout: Path) -> "Path | None":
    """The main checkout of the repository git says the checkout belongs to, when git lists it."""
    main = main_checkout(machine, checkout)
    if main is None:
        return None
    paths = [Path(r["worktree"]) for r in listing(machine, main) or [] if "worktree" in r]
    return main if checkout in paths else None


def judge_scratch(machine: Machine, settings: dict, row: dict) -> "tuple[dict | None, str]":
    folder = Path(row["path"]) if gathered(row) else Path(row["path"]).parent
    repos = unique([*repositories(machine, settings), *place_repos(folder, machine)])
    match = [entry for entry in scratch_folders(machine, settings, repos) if entry[0] == folder]
    if not match:
        return None, "not in a scratch folder"
    _, agent, is_own, no_checkout = match[0]
    own = {place_path(p, machine) for p in places("scratch")}
    taken = registered(repos, machine)

    def entry_row(path: Path) -> "dict | None":
        if path.parent != folder or path in own or path in taken:
            return None
        if no_checkout and (has_git(path) or real_dir(path) and any(
                has_git(child) for child in children(path) if real_dir(child))):
            return None
        return scratch_entry(machine, settings, path, agent, is_own)

    if gathered(row):
        entries = [entry_row(Path(m["path"])) for m in row["members"]]
        tiers = {entry["tier"] for entry in entries if entry is not None}
        return {"kind": "scratch", "tier": tiers.pop() if len(tiers) == 1 and all(entries) else None,
                "path": str(folder), "bytes": sum(entry["bytes"] for entry in entries if entry is not None),
                "blocked": sorted({b for entry in entries if entry is not None for b in entry["blocked"]}),
                "members": [entry["members"][0] if entry is not None else None for entry in entries],
                "action": {"by": "unlink"}, "_root": folder}, ""
    fresh = entry_row(Path(row["path"]))
    if fresh is None:
        return None, "no longer a scratch entry"
    return {**fresh, "_root": folder}, ""


def package_named(machine: Machine, path: Path) -> "dict | None":
    """The package cache row the scan would give the folder now, every tool asked in the scan's
    order, so that the tool that acts is the one the scan would name, not the report's (close-r1
    F1), or None."""
    seen = set()
    for entry in PACKAGE_TOOLS:
        candidate = package_row(machine, entry, seen)
        if candidate is not None and candidate["path"] == str(path):
            return candidate
    return None


def judge_again(machine: Machine, settings: dict, row: dict) -> "tuple[dict | None, str]":
    """The row as the scan would make it now, or None and why it cannot be made. From the report it
    takes the kind and the path, and for a worktree whose folder is gone the repository to ask, which
    git then confirms. An unlink row's answer holds ``_root``, the folder found on the machine."""
    path = Path(row["path"])
    kind, facts = row["kind"], row["facts"]
    if kind == "worktree":
        if os.path.lexists(path):
            main = main_checkout(machine, path)
            if main is None or str(main) != facts.get("repository"):
                return None, "git does not name the repository the scan named"
        else:
            main = Path(str(facts.get("repository", "")))
            if not main.is_absolute() or main_checkout(machine, main) != main:
                return None, "its repository is not one git answers for"
        record = next((r for r in (listing(machine, main) or [])[1:]
                       if r.get("worktree") == str(path) and "bare" not in r), None)
        if record is None:
            return None, "git no longer lists it"
        repos = unique([*repositories(machine, settings), main])
        return worktree_row(machine, settings, main, record, registered(repos, machine), repos), ""
    if kind == "scratch":
        return judge_scratch(machine, settings, row)
    if kind == "history":
        place = next((p for p in places("history") if place_path(p, machine) == path), None)
        fresh = history_row(machine, settings, place) if place is not None else None
        if fresh is None:
            return None, "not a history place"
        return {**fresh, "_root": path}, ""
    if "checkout" in facts:                                                             # X3
        main = lists_checkout(machine, path)
        if main is None:
            return None, "git does not list it as a checkout"
        if package_named(machine, path) is not None:  # the scan gives it a cache row instead (close-r2 F3)
            return None, "a package tool names this folder as its cache now"
        repos = unique([*repositories(machine, settings), main])
        fresh = build_row(machine, path, registered(repos, machine))
        if fresh is None:
            return None, "no build output found in it now"
        return {**fresh, "_root": path}, ""
    fresh = package_named(machine, path)                                             # X1
    if fresh is None:
        return None, "no tool names this folder now"
    return {**fresh, "_root": path.parent}, ""


def differences(row: dict, fresh: dict, machine: Machine, settings: dict) -> "list[str]":
    """The fields in which the fresh row is not the scan's (6.3 of the phase 2 spec). Evidence and
    the id are never compared: evidence names ages, which move with the clock."""
    def unequal(fields) -> "list[str]":
        return [field for field in fields if row.get(field) != fresh.get(field)]

    def listed_now() -> "list[str]":
        """Each listed member is one the fresh row lists too, unchanged: a history row's sessions
        that are still old, build output's paths that still are."""
        now = {m["path"]: m for m in fresh.get("members") or []}
        return ["members"] if any(now.get(m["path"]) != m for m in row["members"]) else []

    kind, facts = row["kind"], row["facts"]
    tool = ["facts"] if kind == "cache" and "checkout" not in facts \
        and facts.get("tool") != fresh["facts"].get("tool") else []     # close-r2 F2
    if kind == "worktree":
        return unequal(("tier", "path", "bytes", "blocked", "facts", "action"))
    if kind == "history" or (kind == "cache" and "checkout" in facts):
        return unequal(("tier", "path", "blocked", "action")) + listed_now()
    if kind == "cache" and fresh["action"]["by"] != "unlink":
        found = unequal(("tier", "path", "blocked", "action"))
        if tool or (facts.get("device"), facts.get("inode")) != (fresh["facts"].get("device"),
                                                                fresh["facts"].get("inode")):
            found.append("facts")
        return found
    return unequal(("tier", "path", "bytes", "blocked", "members", "action")) + tool


def open_failure(part: str, folder_fd: int, exc: OSError) -> str:
    try:
        if stat.S_ISLNK(os.stat(part, dir_fd=folder_fd, follow_symlinks=False).st_mode):
            return "reached through a link"
    except OSError:
        pass
    return f"cannot open {escaped(part)}: {exc.strerror}"


def clear_folder(fd: int, where: str, removed: list, uid: int) -> "str | None":
    """Unlink everything in the open folder, depth first, every folder opened from its parent's
    descriptor without following a link, each entry the user's own (phase-2-r1 F3). None, or what
    stopped it."""
    with os.scandir(fd) as entries:
        names = sorted(entry.name for entry in entries)
    for name in names:
        info = os.stat(name, dir_fd=fd, follow_symlinks=False)
        if info.st_uid != uid:
            return f"another user owns {escaped(where + '/' + name)}"
        if stat.S_ISDIR(info.st_mode):
            try:
                child = os.open(name, OPEN_FOLDER, dir_fd=fd)
            except OSError as exc:
                return f"cannot open {escaped(where + '/' + name)}: {exc.strerror}"
            try:
                error = clear_folder(child, where + "/" + name, removed, uid)
            finally:
                os.close(child)
            if error:
                return error
            os.rmdir(name, dir_fd=fd)
        else:
            os.unlink(name, dir_fd=fd)
        removed.append(where + "/" + name)
    return None


def unlink_member(root: Path, member: dict, machine: Machine, removed: "list | None" = None) -> "str | None":
    """Unlink one member of a row inside its root: reached through no link from the root, the same
    file (device and file number) as the member, owned by the user. None, or what stopped it;
    ``removed`` collects what was unlinked before a stop."""
    removed = [] if removed is None else removed
    path = Path(member["path"])
    try:
        parts = path.relative_to(root).parts
    except ValueError:
        return "outside the folder it was found in"
    if not parts or ".." in parts or str(path) != os.path.normpath(str(path)):
        return "outside the folder it was found in"
    if not real_dir(root):
        return "the folder it was found in is not a real folder"
    opened = []
    try:
        # from the file system's root down, each folder from its parent's descriptor: a link put in
        # above the root after real_dir looked is not followed (phase-2-r1 F4)
        try:
            fd = os.open(root.anchor, OPEN_FOLDER)
        except OSError as exc:
            return f"cannot open {escaped(root.anchor)}: {exc.strerror}"
        opened.append(fd)
        for part in [*root.parts[1:], *parts[:-1]]:
            try:
                fd = os.open(part, OPEN_FOLDER, dir_fd=fd)
            except OSError as exc:
                return open_failure(part, fd, exc)
            opened.append(fd)
        name = parts[-1]
        try:
            info = os.stat(name, dir_fd=fd, follow_symlinks=False)
        except FileNotFoundError:
            return "gone since it was judged"
        if stat.S_ISLNK(info.st_mode):
            return "a link"
        if (info.st_dev, info.st_ino) != (member.get("device"), member.get("inode")):
            return "replaced since it was judged"
        if info.st_uid != machine.uid:
            return "another user owns it"
        if not stat.S_ISDIR(info.st_mode):
            os.unlink(name, dir_fd=fd)
            removed.append(str(path))
            return None
        try:
            folder = os.open(name, OPEN_FOLDER, dir_fd=fd)
        except OSError as exc:
            return open_failure(name, fd, exc)
        opened.append(folder)
        now = os.fstat(folder)
        if (now.st_dev, now.st_ino) != (member.get("device"), member.get("inode")):
            return "replaced since it was judged"
        error = clear_folder(folder, str(path), removed, machine.uid)
        if error:
            return error
        os.rmdir(name, dir_fd=fd)
        removed.append(str(path))
        return None
    except OSError as exc:
        return f"{exc.strerror}: {escaped(str(exc.filename or path))}"
    finally:
        for fd in reversed(opened):
            os.close(fd)


def how(row: dict) -> str:
    """What removing the row runs, for its printed line."""
    by = row["action"]["by"]
    if by == "git":
        return "by git worktree remove"
    if by != "unlink":
        return "by " + " ".join(row["action"].get("argv") or [by])
    count = len(row.get("members") or [])
    if row["kind"] == "history":
        count += sum(1 for m in row["members"] if isinstance(m.get("beside"), dict))
    return f"by unlinking {count} path{'s' if count != 1 else ''}"


def act(machine: Machine, row: dict, fresh: dict, clean_seconds: float) -> "tuple[str, str]":
    """Remove a row that was judged again and found the same: (result, reason). What runs comes from
    the row as the scan's code made it now, never from the plan file (phase-2-r1 F1); the paths
    unlinked are the plan's members, each found unchanged in the fresh row."""
    by = fresh["action"]["by"]
    if by == "git":
        main = Path(fresh["facts"]["repository"])
        done = git(machine, main, "worktree", "remove", fresh["path"], timeout=clean_seconds)
        if done is None:
            return "refused", f"git could not run or did not finish in {clean_seconds:g} s"
        if done.returncode != 0:
            return "refused", "git refused: " + escaped(os.fsdecode(done.stderr).strip() or f"exit {done.returncode}")
        return "removed", how(fresh)
    if by != "unlink":
        exe = shutil.which(by, path=machine.path)
        if not exe:
            return "refused", f"{by} is not on PATH"
        code, _, err, stopped = run_tool(machine, [exe, *fresh["action"]["argv"][1:]], clean_seconds)
        if stopped:
            return "refused", f"{by} was stopped after {clean_seconds:g} s"
        if code != 0:
            return "refused", f"{by} failed: " + escaped(os.fsdecode(err).strip() or f"exit {code}")
        return "removed", how(fresh)
    targets = []
    for listed in row["members"]:
        targets.append(listed)
        if row["kind"] == "history" and isinstance(listed.get("beside"), dict):
            targets.append(listed["beside"])
    removed = []
    for target in targets:
        error = unlink_member(fresh["_root"], target, machine, removed)
        if error:
            return ("removed in part" if removed else "refused"), error
    return "removed", how(row)


def remove_rows(machine: Machine, settings: dict, plan: dict, ids: "list[str]", reviewed: "set[str]", *,
                yes: bool, probe=None, free=None, clean_seconds: float = CLEAN_SECONDS) -> "list[dict]":
    """One result per named id, in the order named: would remove, removed, removed in part or
    refused, with the reason. Without ``yes`` nothing is changed. ``probe`` (None: keep the machine's
    answer) reads liveness again before each row is judged."""
    rows_by_id = {row["id"]: row for row in plan["rows"]}
    results, handled = [], set()
    for row_id in ids:
        if row_id in handled:
            continue
        handled.add(row_id)
        row = rows_by_id[row_id]
        listed = row.get("members")
        # the size the removal reaches: a history row's old sessions, not all of them (phase-2-r1 F10)
        reached = sum(m["bytes"] for m in listed) if isinstance(listed, list) else row["bytes"]
        result = {"id": row_id, "kind": row["kind"], "path": row["path"], "bytes": reached,
                  "result": "refused", "reason": ""}
        results.append(result)
        if not id_fits(row, machine):  # an id names the row the scan gave it, no other (phase-2-r1 F2)
            result["reason"] = "the plan gives this id to a row the scan did not give it to"
            continue
        if row["tier"] == "keep":                                                       # R1
            result["reason"] = "keep: something is using it"
            continue
        if row["blocked"]:                                                              # R2
            result["reason"] = "blocked: " + ", ".join(str(b) for b in row["blocked"])
            continue
        if row["tier"] == "review" and row_id not in reviewed:                          # R3
            result["reason"] = "a review row is removed only when also named with --reviewed"
            continue
        if isinstance(listed, list) and not listed:
            result["reason"] = "nothing in it to remove: no session is older than the cut" \
                if row["kind"] == "history" else "nothing in it to remove"
            continue
        now = machine
        if probe is not None:
            cwds, source = probe()
            now = dataclasses.replace(machine, cwds=cwds, liveness=source)
        fresh, why = judge_again(now, settings, row)
        if fresh is None:
            result["reason"] = why
            continue
        changed = differences(row, fresh, now, settings)
        if changed:
            result["reason"] = "changed since the scan: " + ", ".join(changed)
            continue
        if not yes:
            result["result"], result["reason"] = "would remove", how(fresh if fresh["action"]["by"] != "unlink" else row)
            continue
        result["result"], result["reason"] = act(now, row, fresh, clean_seconds)
    return results


def render_removal(results: "list[dict]", *, yes: bool, before: int, after: "int | None", home: str,
                   taken_at: str) -> "list[str]":
    """The printed lines of remove: a heading, one line per named row, and the free space."""
    count = len(results)
    lines = [f"disk-cleanup remove: {count} row{'s' if count != 1 else ''} named from the scan at "
             f"{escaped(taken_at)}" + (", removing" if yes else " (dry run: nothing is removed)")]
    for result in results:
        lines.append("  {:<15} {}  {:>9}  {}  {}".format(result["result"], result["id"], size(result["bytes"]),
                                                       shown_path(result["path"], home), escaped(result["reason"])))
    if yes:
        lines.append(f"free space: {size(before)} before, {size(after if after is not None else before)} after")
    else:
        lines.append(f"free space now: {size(before)}")
    return lines


def main_remove(parser, args, *, machine: "Machine | None", probe, free) -> int:
    ids = [item for item in args.ids.split(",") if item]
    reviewed = {item for item in args.reviewed.split(",") if item}
    if not ids:
        plan_error("--ids names no row")
    if reviewed - set(ids):
        plan_error("--reviewed names a row --ids does not: " + ", ".join(sorted(reviewed - set(ids))))
    settings = load_settings(SETTINGS_FILE)
    plan = read_plan(Path(args.plan))
    known = {row["id"] for row in plan["rows"]}
    missing = [item for item in ids if item not in known]
    if missing:
        plan_error("not in the plan: " + ", ".join(escaped(item) for item in missing))
    if machine is None:
        machine = real_machine()
        if probe is None:
            probe = lambda: live_cwds(uid=machine.uid, path=machine.path)  # noqa: E731
    if free is None:
        free = lambda: shutil.disk_usage(str(machine.home)).free  # noqa: E731
    results = remove_rows(machine, settings, plan, ids, reviewed, yes=args.yes, probe=probe)
    after = free() if args.yes else None
    print("\n".join(render_removal(results, yes=args.yes, before=machine.free_bytes, after=after,
                                   home=str(machine.home), taken_at=str(plan.get("taken_at", "")))))
    return 0 if all(r["result"] in ("removed", "would remove") for r in results) else 1


def main(argv=None, *, machine: "Machine | None" = None, probe=None, free=None) -> int:
    parser = argparse.ArgumentParser(prog="disk_cleanup.py",
                                     description="Say what coding agents have left on the disk, and remove "
                                                 "the rows the owner names after a second look.")
    commands = parser.add_subparsers(dest="command")
    command = commands.add_parser("scan", help="report worktrees, scratch, history and caches, in tiers")
    command.add_argument("--json", metavar="FILE", help="also write the report here")
    command.add_argument("--kinds", default=",".join(KINDS), help="comma-separated: " + ", ".join(KINDS))
    command.add_argument("--repos", action="append", default=[], metavar="DIR",
                         help="a folder whose direct children are repositories to scan")
    removing = commands.add_parser("remove", help="remove the named rows of a scan's --json report, each "
                                                  "judged again first; a dry run without --yes")
    removing.add_argument("--plan", required=True, metavar="FILE", help="the report scan --json wrote")
    removing.add_argument("--ids", required=True, help="comma-separated ids of the rows to remove")
    removing.add_argument("--reviewed", default="", help="comma-separated ids of the review rows among them")
    removing.add_argument("--yes", action="store_true", help="remove; without it, say what would be removed")
    args = parser.parse_args(argv)
    if args.command == "remove":
        return main_remove(parser, args, machine=machine, probe=probe, free=free)
    if args.command != "scan":
        parser.error("say scan or remove")
    kinds = tuple(kind for kind in args.kinds.split(",") if kind)
    if not kinds or set(kinds) - set(KINDS):
        parser.error("--kinds takes " + ", ".join(KINDS))
    for folder in args.repos:
        if not real_dir(Path(os.path.abspath(folder))):
            parser.error(f"--repos {folder}: not a folder, or reached through a link")
    settings = load_settings(SETTINGS_FILE)
    report = scan(machine or real_machine(), settings, kinds=kinds,
                  repos=[Path(os.path.abspath(folder)) for folder in args.repos])
    if args.json:
        try:
            Path(args.json).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        except OSError as exc:
            print(f"disk_cleanup.py: cannot write {args.json}: {exc}", file=sys.stderr)
            return 2
    print("\n".join(render(report)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
