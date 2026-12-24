#!/usr/bin/env python3
"""Copy dev-tools skills and scripts into a project and keep the copies honest.

Prototype. The project lists what it takes in ``.devtools.toml``::

    [[sync]]
    source = "skills/phase/process-phase"          # path in this repository (file or directory)
    dest = ".claude/skills/process-phase"          # path in the project
    exclude = ["scripts/gates.json"]               # optional: files in a directory the project keeps as its own
    values = { planning_dir = ".planning" }        # optional: fills {{devtools:planning_dir}} in shipped text
    [sync.settings."scripts/phase_tool.settings.json"]   # written inside dest (beside dest for a file)
    planning_dir = ".planning"

    replaces = ".claude/skills/acme-demo"          # optional: the project's old copy under another name;
                                                   # `compare` reads it, nothing deletes it

    after_apply = ["python3 scripts/components_index.py write"]  # optional, top level: run when apply changed a file
                                                   # (no shell: write `env NAME=value command` to set a variable)

    declined = ["skills/milestone/review-pr"]       # optional, top level: units the project does not take
                                                   # on purpose; a folder covers every unit under it

``apply`` copies the files, writes the settings files and records every managed file in
``.devtools-receipt.json`` (sha256 and mode), and every unit dev-tools ships (``shipped``). It
refuses to overwrite a file the project changed by hand, or one it does not manage yet, unless
told to (``--force``, ``--adopt``).

``check`` compares the managed files with the receipt. Run from a dev-tools checkout, or given
``--source``, it then compares the project with that source: whether an apply would change files,
and which units it does not take. ``--receipt-only`` does the first part alone and needs only the
project. ``apply`` reports the same units. A unit is reported when a file the project has names it,
and, until the next apply, when it is new since the last one. ``declined`` ends both, and a workflow folder the
config takes nothing from is omitted from these reminders. Required units for a selected workflow
are reported independently, even if every managed file is current.

For a project that already has its own copies of these skills: ``survey`` finds them and can
print a starter ``.devtools.toml`` (``--toml``), and ``compare`` shows, before anything is
written, which files an apply would replace and which of the project's lines would be gone.
Neither writes anything. ``skills/adopt-devtools/SKILL.md`` is the guide that uses them.

Exit codes: 0 ok; 1 check found drift; 2 usage or configuration; 3 apply refused (nothing written);
4 files were written but an after_apply command failed; 5 ``check --strict``: no drift, but the project
is not current, a unit is reported, or the comparison with dev-tools could not be made.

Needs Python 3.11 or newer.
"""
from __future__ import annotations

import sys

if sys.version_info < (3, 11):  # toolchain minimum
    sys.stderr.write(f"{sys.argv[0]} needs Python 3.11 or newer (this is {sys.version_info[0]}.{sys.version_info[1]})\n")
    raise SystemExit(2)


import argparse
import ast
import difflib
import hashlib
import json
import os
import re
import shlex
import shutil
import stat
import subprocess
import tempfile
import urllib.parse
from pathlib import Path, PurePosixPath

try:
    import tomllib
except ModuleNotFoundError:  # Python older than 3.11
    sys.exit("sync.py needs Python 3.11 or newer (this is %d.%d)" % sys.version_info[:2])

SOURCE_ROOT = Path(__file__).resolve().parents[1]
CONFIG = ".devtools.toml"
RECEIPT = ".devtools-receipt.json"
JOURNAL = ".devtools-sync.journal"
LAUNCHER_SOURCE = "devtools/dvt-python"
LAUNCHER_DEST = ".devtools/bin/dvt-python"
LAUNCHER_REFERENCE = re.compile(rb'(?<![\w./-])(?:\./)?' + re.escape(LAUNCHER_DEST.encode()) + rb'(?![\w./-])')
SKIP_DIRS = {"__pycache__"}
TOKEN = re.compile(r"\{\{devtools:([a-z_]+)\}\}")
# A Markdown link target that starts at the skill root: inline, in angle brackets, or a definition.
SKILL_LINK = re.compile(r"(\]\(\s*<?|^ {0,3}\[[^\]\n]+\]:\s*<?)\{\{devtools:skill_root\}\}/([^\s)>#]+)", re.M)
TODO = "TODO"  # a value the starter config could not know; apply and compare refuse it
# Read from this checkout, never copied into a project.
NOT_FOR_PROJECTS = {"skills/adopt-devtools", "skills/move-from-gsd"}
# A .devtools.toml to start from, for a project with no copies of the skills: one per workflow.
EXAMPLES = ["examples/phase-project.devtools.toml", "examples/milestone-project.devtools.toml"]
PRUNE = {".git", "node_modules", ".venv", "venv", "site-packages", ".tox", ".cache",
         ".mypy_cache", ".pytest_cache", ".ruff_cache"} | SKIP_DIRS


class SyncError(Exception):
    def __init__(self, message: str, code: int = 2):
        super().__init__(message)
        self.code = code


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def inside(root: Path, relative: str) -> Path:
    """Resolve a configured relative path, refusing anything that leaves ``root``."""
    if Path(relative).is_absolute() or ".." in Path(relative).parts:
        raise SyncError(f"path must be relative and stay inside {root}: {relative!r}")
    return root / relative


def link_skills(text: str, dest: str, own: str, configured: str, delivered: set) -> str:
    """Make links that start at the skill root relative to ``dest``, the file that holds them.

    Markdown resolves a link from its own file, while a command runs from the project root, so
    only links change. A skill delivered in the same skills folder is linked there, which keeps
    copies in two folders identical; any other is linked under the configured ``skill_root``.
    """
    def relative(match: re.Match) -> str:
        beside = PurePosixPath(own, match[2])
        here = any(beside.is_relative_to(folder) for folder in delivered)
        target = beside if here else PurePosixPath(configured, match[2])
        path = os.path.relpath(target, PurePosixPath(dest).parent).replace(os.sep, "/")
        return match[1] + urllib.parse.quote(path)

    return SKILL_LINK.sub(relative, text)


def fill_tokens(data: bytes, values: dict, origin: str, used: set, defaults: dict | None = None,
                dest: str = "", delivered: set | None = None) -> bytes:
    """Replace ``{{devtools:<key>}}`` in text files with the project's value; a missing value is an error."""
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return data
    keys = set(TOKEN.findall(text))
    resolved = {**(defaults or {}), **values}
    missing = sorted(keys - set(resolved))
    if missing:
        raise SyncError(f"{origin} needs values for: {', '.join(missing)}")
    used |= keys
    if "skill_root" in keys and dest.endswith(".md"):
        text = link_skills(text, dest, (defaults or resolved)["skill_root"], str(resolved["skill_root"]),
                           delivered or set())
    return TOKEN.sub(lambda match: str(resolved[match.group(1)]), text).encode("utf-8") if keys else data


def read_config(project: Path) -> dict:
    config_path = project / CONFIG
    if not config_path.is_file():
        raise SyncError(f"{config_path} not found")
    try:
        config = tomllib.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as error:
        raise SyncError(f"{config_path} cannot be read: {error}")
    unknown = sorted(set(config) - {"sync", "after_apply", "declined"})
    if unknown:
        raise SyncError(f"{config_path}: unknown top-level keys: {unknown}")
    entries = config.get("sync", [])
    if not isinstance(entries, list) or not all(isinstance(entry, dict) for entry in entries):
        raise SyncError(f"{config_path}: sync must be a list of [[sync]] tables")
    for entry in entries:
        if not all(isinstance(entry.get(key, ""), str) for key in ("source", "dest", "replaces")):
            raise SyncError(f"{config_path}: source, dest and replaces in [[sync]] must be strings")
        exclude, values, settings = entry.get("exclude", []), entry.get("values", {}), entry.get("settings", {})
        if not isinstance(exclude, list) or not all(isinstance(name, str) for name in exclude):
            raise SyncError(f"{config_path}: exclude in [[sync]] must be a list of paths")
        if not isinstance(values, dict):
            raise SyncError(f"{config_path}: values in [[sync]] must be a table, such as {{ planning_dir = \".planning\" }}")
        if not isinstance(settings, dict) or not all(isinstance(block, dict) for block in settings.values()):
            raise SyncError(f"{config_path}: each [sync.settings.\"<file>\"] must be a table of settings")
    commands = config.get("after_apply", [])
    if not isinstance(commands, list) or not all(isinstance(command, str) for command in commands):
        raise SyncError(f"{config_path}: after_apply must be a list of commands")
    return config


def desired_files(source_root: Path, config: dict, project: Path) -> dict[str, dict]:
    """Project-relative path -> {data, mode, origin} for everything the config asks for."""
    files: dict[str, dict] = {}

    def add(dest: str, data: bytes, mode: int, origin: str) -> None:
        inside(project, dest)
        if dest in files:
            raise SyncError(f"{dest} is produced twice ({files[dest]['origin']} and {origin})")
        files[dest] = {"data": data, "mode": mode, "origin": origin}

    delivered = {entry["dest"].rstrip("/") for entry in config.get("sync", []) if entry.get("dest")}
    for entry in config.get("sync", []):
        unknown = sorted(set(entry) - {"source", "dest", "settings", "exclude", "values", "replaces"})
        if unknown or "source" not in entry or "dest" not in entry:
            raise SyncError(f"[[sync]] needs source and dest; unknown keys: {unknown}")
        source = inside(source_root, entry["source"])
        dest = entry["dest"].rstrip("/")
        exclude = set(entry.get("exclude", []))
        values, used = entry.get("values", {}), set()
        defaults = {}
        source_parts = Path(entry["source"]).parts
        if source_parts[:1] == ("skills",):
            # A workflow directory contains skills directly. Strip the skill
            # and any selected subpath, preserving nested discovery folders.
            tail = source_parts[1:]
            if tail[:1] in (("phase",), ("milestone",)):
                tail = tail[1:]
            parent = Path(dest)
            for _ in tail:
                parent = parent.parent
            discovery = (".agents/skills", ".codex/skills", ".claude/skills")
            defaults["skill_root"] = (parent.as_posix() if any(parent.is_relative_to(base) for base in discovery)
                                      else ".claude/skills")
        unset = sorted(k for k, v in values.items() if v == TODO)
        unset += sorted(f"{name}: {k}" for name, block in entry.get("settings", {}).items()
                        for k, v in block.items() if v == TODO)
        if unset:
            raise SyncError(f"{entry['source']}: still {TODO} in {CONFIG}: {', '.join(unset)}")
        if source.is_file():
            if exclude:
                raise SyncError(f"exclude applies to a directory source, not {entry['source']}")
            add(dest, fill_tokens(source.read_bytes(), values, entry["source"], used, defaults, dest, delivered),
                stat.S_IMODE(source.stat().st_mode), entry["source"])
            settings_base = Path(dest).parent
        elif source.is_dir():
            for path in sorted(p for p in source.rglob("*") if p.is_file() and not SKIP_DIRS & set(p.parts)):
                relative = path.relative_to(source).as_posix()
                if relative in exclude:
                    exclude.discard(relative)
                    continue
                data = path.read_bytes()
                if source_parts == ("skills",) and "skill_root" not in values:
                    # A whole-tree copy preserves workflow subfolders. References
                    # to shared siblings still resolve directly under the root.
                    workflow = Path(relative).parts[0]
                    if workflow in ("phase", "milestone"):
                        token = b"{{devtools:skill_root}}/"
                        siblings = {os.fsencode(p.name) for p in (source / workflow).iterdir() if p.is_dir()}
                        data = re.sub(re.escape(token) + rb"([\w-]+)",
                                      lambda m: token + os.fsencode(workflow) + b"/" + m[1]
                                      if m[1] in siblings else m[0], data)
                origin = f"{entry['source']}/{relative}"
                add(f"{dest}/{relative}",
                    fill_tokens(data, values, origin, used, defaults, f"{dest}/{relative}", delivered),
                    stat.S_IMODE(path.stat().st_mode), origin)
            settings_base = Path(dest)
            if exclude:
                raise SyncError(f"exclude names files that {entry['source']} does not ship: {sorted(exclude)}")
        else:
            raise SyncError(f"source not found in dev-tools: {entry['source']}")
        if set(values) - used:
            raise SyncError(f"{entry['source']} has no token for values: {sorted(set(values) - used)}")
        for name, values in entry.get("settings", {}).items():
            data = (json.dumps(values, indent=2, sort_keys=True) + "\n").encode("utf-8")
            add((settings_base / name).as_posix(), data, 0o644, "settings")
    if LAUNCHER_DEST not in files and (
        any(LAUNCHER_REFERENCE.search(item["data"]) for item in files.values())
        or any(LAUNCHER_REFERENCE.search(command.encode()) for command in config.get("after_apply", []))
    ):
        launcher = source_root / LAUNCHER_SOURCE
        if not launcher.is_file():
            raise SyncError(f"{LAUNCHER_DEST} is referenced, but the dev-tools source lacks {LAUNCHER_SOURCE}")
        add(LAUNCHER_DEST, launcher.read_bytes(), stat.S_IMODE(launcher.stat().st_mode), LAUNCHER_SOURCE)
    # A folder on the way may be a link: to somewhere outside the project, or to another folder the
    # config also delivers to (one runtime's skills folder linked to another's).
    root, real = project.resolve(), {}
    for dest in files:
        target = (project / dest).parent.resolve() / Path(dest).name
        if root not in target.parents:
            raise SyncError(f"{dest} would be written outside the project, through a link to {target.parent}")
        if target in real:
            raise SyncError(f"{dest} and {real[target]} are one file: a folder on the way is a link to the other. "
                            f"Deliver to one of them only")
        real[target] = dest
    return files


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def read_receipt(project: Path) -> dict:
    path = project / RECEIPT
    if not path.is_file():
        return {}
    try:
        receipt = read_json(path)
        json.dumps(receipt, ensure_ascii=False).encode("utf-8")
    except UnicodeEncodeError as error:
        raise SyncError(f"{path}: invalid sync receipt: strings must be valid UTF-8") from error
    except json.JSONDecodeError as error:
        raise SyncError(f"{path}: invalid JSON in sync receipt: {error}") from error
    except UnicodeDecodeError as error:
        raise SyncError(f"{path}: invalid UTF-8 in sync receipt: {error}") from error
    except RecursionError as error:
        raise SyncError(f"{path}: invalid JSON in sync receipt: nesting is too deep") from error
    except ValueError as error:
        raise SyncError(f"{path}: invalid JSON in sync receipt: {error}") from error

    def invalid(detail: str) -> None:
        raise SyncError(f"{path}: invalid sync receipt: {detail}")

    if not isinstance(receipt, dict):
        invalid("expected a JSON object")
    files = receipt.get("files")
    if not isinstance(files, dict):
        invalid("expected a files object")
    for name, entry in files.items():
        if not isinstance(name, str) or not name:
            invalid("file paths must be nonempty strings")
        if (Path(name).is_absolute()
                or ".." in Path(name).parts):
            invalid("file paths must be relative paths inside the project")
        if not isinstance(entry, dict):
            invalid(f"file record for {name!r} must be an object")
        if (not isinstance(entry.get("sha256"), str)
                or not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"])):
            invalid(f"file record for {name!r} must have a SHA-256 digest")
        if (not isinstance(entry.get("mode"), str)
                or not re.fullmatch(r"0o[0-7]{3,4}", entry["mode"])):
            invalid(f"file record for {name!r} must have a file mode")
        if "origin" in entry and not isinstance(entry["origin"], str):
            invalid(f"file record for {name!r} has an invalid origin")
    if "shipped" in receipt and (not isinstance(receipt["shipped"], list)
                                  or not all(isinstance(item, str) for item in receipt["shipped"])):
        invalid("shipped must be a list of paths")
    source = receipt.get("source")
    if "source" in receipt and not isinstance(source, dict):
        invalid("source must be an object")
    if isinstance(source, dict):
        if "commit" in source and source["commit"] is not None and not isinstance(source["commit"], str):
            invalid("source.commit must be a string or null")
        if "dirty" in source and type(source["dirty"]) is not bool:
            invalid("source.dirty must be a boolean")
    return receipt


def source_identity(source_root: Path, config: dict, wanted: dict) -> dict:
    """The dev-tools commit, and whether what the config takes from it has uncommitted changes."""
    def git(*args: str) -> str:
        try:
            done = subprocess.run(["git", "-C", str(source_root), *args], capture_output=True, text=True)
        except OSError:  # no git on this machine: the commit is unknown
            return ""
        return done.stdout.strip() if done.returncode == 0 else ""
    taken = [entry["source"] for entry in config.get("sync", []) if "source" in entry]
    if wanted.get(LAUNCHER_DEST, {}).get("origin") == LAUNCHER_SOURCE and LAUNCHER_SOURCE not in taken:
        taken.append(LAUNCHER_SOURCE)
    return {"commit": git("rev-parse", "HEAD") or None, "dirty": bool(git("status", "--porcelain", "--", *taken))}


def warn_if_dirty(source_root: Path, config: dict, wanted: dict) -> None:
    if source_identity(source_root, config, wanted)["dirty"]:
        print("warning: the dev-tools files this project takes have uncommitted changes; "
              "the dev-tools commit does not identify what is delivered", file=sys.stderr)


def plan(project: Path, wanted: dict[str, dict]) -> tuple[list[dict], list[str]]:
    """Classify every wanted or previously managed file. Returns (actions, refusals)."""
    managed = read_receipt(project).get("files", {})
    interrupted = read_json(project / JOURNAL).get("files", {})
    actions, refusals = [], []
    for dest in sorted(set(wanted) | set(managed)):
        path = project / dest
        current = digest(path.read_bytes()) if path.is_file() and not path.is_symlink() else None
        ours = {managed.get(dest, {}).get("sha256"), interrupted.get(dest)} - {None}
        if dest not in wanted:
            if current is None:
                actions.append({"dest": dest, "do": "forget"})
            elif current in ours:
                actions.append({"dest": dest, "do": "delete"})
            else:
                refusals.append(f"{dest}: no longer shipped, but changed in the project (--force deletes it)")
                actions.append({"dest": dest, "do": "delete", "needs": "force"})
            continue
        target = digest(wanted[dest]["data"])
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise SyncError(f"{dest} exists and is not a regular file")
        if current is None:
            actions.append({"dest": dest, "do": "create"})
        elif current == target:
            same_mode = stat.S_IMODE(path.stat().st_mode) == wanted[dest]["mode"]
            actions.append({"dest": dest, "do": "keep" if same_mode else "update"})
        elif current in ours:
            actions.append({"dest": dest, "do": "update"})
        elif dest in managed:
            refusals.append(f"{dest}: changed in the project since the last sync (--force overwrites it)")
            actions.append({"dest": dest, "do": "update", "needs": "force"})
        else:
            refusals.append(f"{dest}: exists and is not managed yet (--adopt overwrites it)")
            actions.append({"dest": dest, "do": "update", "needs": "adopt"})
    return actions, refusals


def write_atomic(path: Path, data: bytes, mode: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=path.parent, prefix=".devtools-")
    try:
        with os.fdopen(handle, "wb") as stream:
            stream.write(data)
        os.chmod(temporary, mode)
        os.replace(temporary, path)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise


def ignored_by_git(project: Path, paths: list[str]) -> list[str]:
    """The paths git would leave out of the repository: ignored and not tracked. Empty outside git."""
    if not paths:
        return []
    done = subprocess.run(["git", "-C", str(project), "check-ignore", "--stdin", "-z"],
                          input="\0".join(paths) + "\0", capture_output=True, text=True)
    if done.returncode in (0, 1):
        return sorted(p for p in done.stdout.split("\0") if p)
    inside = subprocess.run(["git", "-C", str(project), "rev-parse", "--is-inside-work-tree"],
                            capture_output=True, text=True).stdout.strip() == "true"
    if inside:  # a git project, and git could not answer: say so rather than report nothing ignored
        reason = (done.stderr.strip().splitlines() or [f"exit {done.returncode}"])[0]
        print(f"warning: could not ask git which delivered files it ignores ({reason})", file=sys.stderr)
    return []


def entry_paths(entry: dict, wanted: dict[str, dict]) -> list[str]:
    """The delivered paths that come from one [[sync]] entry: under its dest, or the dest itself,
    and the settings files it writes (beside a file dest)."""
    dest = str(entry.get("dest", "")).rstrip("/")
    beside = {(Path(dest).parent / name).as_posix() for name in entry.get("settings", {})}
    return sorted(p for p in wanted if p == dest or p.startswith(dest + "/") or p in beside)


def warn_if_ignored(project: Path, config: dict, wanted: dict[str, dict]) -> None:
    """Say, per entry, when git ignores files the sync delivers: they would stay out of the repository."""
    left_out = set(ignored_by_git(project, sorted(wanted)))
    for entry in config.get("sync", []):
        dest = str(entry.get("dest", "")).rstrip("/")
        mine = [p for p in entry_paths(entry, wanted) if p in left_out]
        if mine:
            print(f"warning: git ignores {len(mine)} of the files delivered to {dest} ({mine[0]}"
                  + (", ..." if len(mine) > 1 else "") + "): they stay out of the repository until "
                  f".gitignore lets them in. An exception (`!{dest}/`) works only when no parent folder is "
                  f"excluded as a whole; `git check-ignore -v {mine[0]}` names the rule to change",
                  file=sys.stderr)


# --------------------------------------------------------------------------- which commit of dev-tools is read

DIRTY_PATHS = ("skills", "agents", "devtools", "examples")  # what the sync reads and runs, beside the config's sources
FETCH_SECONDS = 60


def git_line(text: str) -> str:
    """Git's answer without its one line terminator: a path may end in a space or a newline."""
    return text[:-1] if text.endswith("\n") else text


def resolve_source(path: Path, *, as_is: bool, sources: tuple[str, ...] = ()) -> dict:
    """Which files a run reads for the dev-tools source at ``path``.

    A checkout that is only behind its upstream is read at the upstream's commit, from a temporary
    folder; every other source is read as it is. Starts ``git fetch`` unless ``as_is``, and changes
    nothing else in the checkout. Returns {"root", "commit", "state", "lines", "cleanup"}; ``lines``
    go to standard error. The states, in the order they are decided: folder, detached, no-upstream,
    upstream-missing, current, as-is, own-work, upstream (or upstream-unreadable).
    """
    path = path.resolve()

    def git(*args: str, timeout: int | None = None, env: dict | None = None):
        try:
            return subprocess.run(["git", "-C", str(path), *args], capture_output=True, text=True,
                                  timeout=timeout, env=env)
        except (OSError, subprocess.TimeoutExpired) as error:
            return error

    def out(*args: str) -> str:
        """One git answer, without its line terminator only: a path may end in a space."""
        done = git(*args)
        return git_line(done.stdout) if isinstance(done, subprocess.CompletedProcess) and done.returncode == 0 else ""

    def result(state: str, commit: str | None, lines: list[str] | None = None, root: Path | None = None,
               cleanup=lambda: None) -> dict:
        return {"root": root or path, "commit": commit, "state": state, "lines": lines or [], "cleanup": cleanup}

    top = out("rev-parse", "--show-toplevel")
    if not top or Path(top).resolve() != path:
        return result("folder", None)
    head = out("rev-parse", "HEAD") or None
    branch = out("symbolic-ref", "-q", "--short", "HEAD")
    if not branch:
        return result("detached", head)
    remote, merge = out("config", "--get", f"branch.{branch}.remote"), out("config", "--get", f"branch.{branch}.merge")
    if not merge:
        return result("no-upstream", head)
    lines = []
    if remote and remote != "." and not as_is:
        done = git("fetch", "--quiet", remote, timeout=FETCH_SECONDS, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
        if not isinstance(done, subprocess.CompletedProcess) or done.returncode != 0:
            reason = (str(done) if not isinstance(done, subprocess.CompletedProcess)
                      else (done.stderr.strip().splitlines() or [f"exit {done.returncode}"])[0])
            lines.append(f"warning: could not fetch {remote} ({reason}); deciding from the refs already fetched")
    # git maps the branch's upstream through the remote's fetch refspec; a name built by hand would not.
    name = (out("rev-parse", "--abbrev-ref", f"{branch}@{{upstream}}")
            or (f"{remote}/" if remote not in ("", ".") else "") + merge.removeprefix("refs/heads/"))
    upstream = out("rev-parse", "--verify", "--quiet", f"{branch}@{{upstream}}^{{commit}}")
    if not upstream:
        return result("upstream-missing", head, lines + [
            f"warning: this dev-tools branch's upstream, {name}, was not found; delivering the checkout as it is"])
    counts = out("rev-list", "--left-right", "--count", f"HEAD...{upstream}").split()
    ahead, behind = (int(counts[0]), int(counts[1])) if len(counts) == 2 else (0, 0)
    if behind == 0:
        return result("current", head, lines)
    if as_is:
        return result("as-is", head, lines + [
            f"warning: dev-tools here is {behind} commit(s) behind {name}; delivering the checkout as it is (--as-is)"])
    # Asked so that no setting hides work: modes are compared, untracked files are listed, and a
    # file git was told to stop looking at (assume-unchanged, skip-worktree) counts as changed. The
    # paths are literal (a config's source may hold pattern characters), and a query that fails
    # counts as work of one's own: the checkout is then delivered as it is.
    paths = ("--", *DIRTY_PATHS, *sources)
    status = git("--literal-pathspecs", "-c", "core.fileMode=true", "status", "--porcelain", "--untracked-files=all",
                 *paths)
    flags = git("--literal-pathspecs", "ls-files", "-v", *paths)
    failed = [done for done in (status, flags) if not isinstance(done, subprocess.CompletedProcess) or done.returncode]
    if failed:
        return result("own-work", head, lines + [
            f"warning: dev-tools here is {behind} commit(s) behind {name}, and git could not tell whether it has work "
            f"of its own; delivering the checkout as it is"])
    uncommitted = [line for line in status.stdout.splitlines() if line.strip()]
    uncommitted += [line for line in flags.stdout.splitlines() if line[:1].islower() or line[:1] == "S"]
    if ahead or uncommitted:
        return result("own-work", head, lines + [
            f"warning: dev-tools here is {behind} commit(s) behind {name} and has work of its own ({ahead} commit(s) "
            f"ahead, {len(uncommitted)} uncommitted path(s)); delivering the checkout as it is"])
    folder = Path(tempfile.mkdtemp(prefix="devtools-upstream-"))
    cleanup = lambda: shutil.rmtree(folder, ignore_errors=True)
    try:  # the folder is this function's until it is returned with its cleanup
        try:
            read_commit(path, upstream, folder)
        except (OSError, ValueError, SyncError, subprocess.CalledProcessError) as error:
            cleanup()
            return result("upstream-unreadable", head, lines + [
                f"warning: could not read {name} at {upstream[:7]} ({error}); delivering the checkout as it is"])
        lines.append(f"note: dev-tools here is {behind} commit(s) behind {name}: delivering {name} at {upstream[:7]}; "
                     f"the checkout is not changed (git pull in {path} updates it)")
        tool = folder / "devtools/sync.py"
        if tool.is_file() and tool.read_bytes() != Path(__file__).read_bytes():
            lines.append(f"note: the sync.py that runs differs from the one at {name}; git pull in {path} updates it")
        return result("upstream", upstream, lines, folder, cleanup)
    except BaseException:
        cleanup()
        raise


def read_commit(checkout: Path, commit: str, folder: Path) -> None:
    """Write every file of ``commit`` under ``folder`` with the mode git records for it (0755 or 0644).

    Read from the tree itself, not with ``git archive``, which leaves out ``export-ignore`` paths and
    applies the local ``tar.umask``. A symbolic link refuses the read (ValueError); a submodule is left out.
    """
    listing = subprocess.run(["git", "-C", str(checkout), "ls-tree", "-r", "-z", "--full-tree", commit],
                             capture_output=True, check=True).stdout
    entries = []
    for record in listing.split(b"\0"):
        if not record:
            continue
        meta, name = record.split(b"\t", 1)
        mode, kind, sha = meta.decode().split()
        if kind == "blob":
            entries.append((mode, sha, os.fsdecode(name)))
    batch = subprocess.run(["git", "-C", str(checkout), "cat-file", "--batch"],
                           input="".join(f"{sha}\n" for _, sha, _ in entries).encode(),
                           capture_output=True, check=True).stdout
    offset = 0
    for mode, sha, name in entries:
        header_end = batch.index(b"\n", offset)
        size = int(batch[offset:header_end].split()[2])
        data = batch[header_end + 1:header_end + 1 + size]
        offset = header_end + 1 + size + 1
        target = folder / inside(folder, name).relative_to(folder)
        target.parent.mkdir(parents=True, exist_ok=True)
        if mode == "120000":  # its target may lie outside the commit, where this folder cannot follow
            raise ValueError(f"{name} is a symbolic link")
        target.write_bytes(data)
        os.chmod(target, 0o755 if mode == "100755" else 0o644)


def open_source(args, path: Path) -> Path:
    """Resolve the source a command reads, print what was decided, and remember how to clean up.
    A source that is not a folder is a configuration error. The project's config, where it can be
    read, adds its sources to the paths whose own work keeps the checkout as it is."""
    if not path.is_dir():
        raise SyncError(f"the dev-tools source {path} is not a folder")
    try:
        sources = tuple(entry["source"] for entry in read_config(args.project.resolve()).get("sync", [])
                        if entry.get("source"))
    except SyncError:
        sources = ()
    resolved = resolve_source(path, as_is=getattr(args, "as_is", False), sources=sources)
    for line in resolved["lines"]:
        print(line, file=sys.stderr)
    args.cleanups.append(resolved["cleanup"])
    args.resolved = resolved
    return resolved["root"]


def identity(args, source_root: Path, config: dict, wanted: dict) -> dict:
    """The receipt's source: the upstream commit read, or what the checkout says of itself."""
    resolved = getattr(args, "resolved", None)
    if resolved and resolved["state"] == "upstream":
        return {"commit": resolved["commit"], "dirty": False}
    return source_identity(source_root, config, wanted)


def advise_reachability(project: Path, source_root: Path) -> None:
    """Offer a project upgrade after a successful sync, including a no-op."""
    head = subprocess.run(["git", "-C", project, "rev-parse", "--verify", "--quiet", "HEAD"],
                          capture_output=True)
    if head.returncode:
        return
    root = subprocess.run(["git", "-C", project, "rev-parse", "--show-toplevel"], capture_output=True)
    if root.returncode or Path(os.fsdecode(root.stdout).strip()).resolve() != project:
        return
    script = SOURCE_ROOT / "skills/commit-checks/scripts/reach_upgrade.py"
    done = subprocess.run([sys.executable, "-I", "-B", script, "advice", "--project", project,
                           "--reference-release", source_root],
                          capture_output=True, text=True)
    if done.returncode:
        print("Reachability inspection unavailable:", done.stderr.strip())
    elif done.stdout:
        print(done.stdout, end="")


def advice_document(root: Path, relative: str) -> dict | None:
    """Read optional public routing or inventory data without following links."""
    def unique(pairs):
        data = dict(pairs)
        if len(data) != len(pairs):
            raise ValueError("duplicate key")
        return data

    path = root
    for part in Path(relative).parts:
        path /= part
        try:
            mode = path.lstat().st_mode
        except FileNotFoundError:
            return None
        if not (stat.S_ISREG(mode) if path == root / relative else stat.S_ISDIR(mode)):
            raise ValueError("unsafe advisory input")
    data = json.loads(path.read_bytes(), object_pairs_hook=unique)
    if not isinstance(data, dict) or type(data.get("version")) is not int or data["version"] < 1:
        raise ValueError("invalid advisory input")
    return data


def sync_scopes(project: Path, clients: dict) -> set[tuple[str, str]]:
    """Use public bindings for nonstandard destinations. Never load Python from a sync source."""
    route = advice_document(project, ".devtools/workflow-routing.json")
    receipt = advice_document(project, ".devtools/workflow-routing/hooks.json")
    if receipt:
        saved = receipt["current"]["config"]
        if (receipt["version"] != 1 or "previous" in receipt or not isinstance(saved, dict)
                or type(saved.get("version")) is not int or (route and saved != route)):
            raise ValueError("inconsistent routing")
        route = saved
    workflows = ("phase", "milestone")
    if route is not None:
        delivery = route["delivery"]
        if (route["version"] != 1 or route["workflow"] not in workflows
                or delivery.keys() != {"codex", "claude"}
                or any(value not in ("sync", "plugin", "disabled") for value in delivery.values())):
            raise ValueError("invalid routing")
        return {(client, route["workflow"]) for client in delivery if delivery[client] == "sync"}
    return {(client, workflow) for client in ("claude", "codex") for workflow in workflows
            if f"skills/{workflow}/process-phase/SKILL.md" in clients.get(client, set())}


def advise_choices(project: Path, source_root: Path, wanted: dict, *, adoption=False) -> bool:
    """Report omitted requirements separately from optional unit reminders and file drift."""
    clients = {}
    for dest, item in wanted.items():
        prefix = Path(dest).parts[:2]
        client = ("claude" if prefix == (".claude", "skills") else "codex"
                  if prefix in ((".agents", "skills"), (".codex", "skills")) else None)
        clients.setdefault(client, set()).add(item["origin"])
    noted = False
    try:
        inventory = advice_document(source_root, "skills/commit-checks/references/feature-inventory.json")
        if inventory is None:
            return False  # Older sources have no release inventory.
        scopes = sync_scopes(project, clients)
        if adoption and scopes:
            print("For future planning, review phase_tool.py adoption --preview incremental or --preview native. "
                  "For a milestone sync without the reader, see https://vasiloglou.github.io/dev-tools/adopt.html#gnd-adoption.")
        for client, workflow in sorted(scopes):
            delivered = clients.get(client, set()) | clients.get(None, set())
            units = {unit for spec in inventory["features"].values()
                     if spec["workflows"][workflow] != "inapplicable" for unit in spec["units"]}
            units.update(("skills/workflow-routing", f"skills/{workflow}/process-phase"))
            missing = sorted(unit for unit in units if f"{unit}/SKILL.md" not in delivered)
            if missing:
                noted = True
                print(f"Feature choices ({client}, {workflow}): omitted {', '.join(missing)}. "
                      f"Review {CONFIG} and run reach_upgrade.py inspect --workflow {workflow} "
                      f"--{client}-root <source> --target <integration-ref> --project .")
        doc = advice_document(project, ".devtools/feature-choices.json")
        if scopes and doc:
            number = source_root / "devtools/PLUGIN_VERSION"
            if number.resolve() != number or not number.is_file():
                raise ValueError("missing release")
            version = number.read_text().strip()
            if any((row["client"], row["workflow"]) in scopes and (
                    row["delivery"] != "sync" or row["provider"] is not None
                    or row["release"] != version or row["inventory"] != inventory["version"])
                   for row in doc["acknowledgements"]):
                print("Review the synced release with workflow-routing preview before starting work.")
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError):
        print("Feature inventory or workflow routing unavailable. Inspect both before acknowledging this release.")
        return True
    return noted


def cmd_apply(args) -> int:
    project = args.project.resolve()
    config = read_config(project)
    source_root = open_source(args, args.source.resolve())
    wanted = desired_files(source_root, config, project)
    receipt_before = read_receipt(project)
    report = unit_report(source_root, config, wanted, receipt_before)
    warn_if_dirty(source_root, config, wanted)
    actions, _ = plan(project, wanted)
    allowed = {"force"} if args.force else set()
    allowed |= {"adopt"} if args.adopt else set()
    blocked = [a for a in actions if a.get("needs") and a["needs"] not in allowed]
    counts: dict[str, int] = {}
    for action in actions:
        counts[action["do"]] = counts.get(action["do"], 0) + 1
    if blocked:
        for action in blocked:
            print(f"refused: {action['dest']} (needs --{action['needs']})", file=sys.stderr)
        print(f"nothing written; {len(blocked)} file(s) refused", file=sys.stderr)
        return 3
    if args.dry_run:
        for action in actions:
            if action["do"] != "keep":
                print(f"{action['do']}: {action['dest']}")
        print("dry run:", json.dumps(counts, sort_keys=True))
        print_report(report)
        advise_choices(project, source_root, wanted, adoption=True)
        warn_if_ignored(project, config, wanted)
        return 0
    # The journal names what this run intends, so an interrupted run can be finished by running apply again.
    journal = {"files": {dest: digest(item["data"]) for dest, item in wanted.items()}}
    write_atomic(project / JOURNAL, json.dumps(journal).encode("utf-8"), 0o644)
    for action in actions:
        path = project / action["dest"]
        if action["do"] in ("create", "update"):
            write_atomic(path, wanted[action["dest"]]["data"], wanted[action["dest"]]["mode"])
        elif action["do"] == "delete":
            path.unlink()
    receipt = {
        "source": identity(args, source_root, config, wanted),
        "files": {dest: {"sha256": digest(item["data"]), "mode": oct(item["mode"]), "origin": item["origin"]}
                  for dest, item in sorted(wanted.items())},
        "shipped": sorted(unit["source"] for unit in shipped_units(source_root)),
    }
    write_atomic(project / RECEIPT, (json.dumps(receipt, indent=2, sort_keys=True) + "\n").encode("utf-8"), 0o644)
    (project / JOURNAL).unlink()
    print("applied:", json.dumps(counts, sort_keys=True))
    print_report(report)
    advise_choices(project, source_root, wanted, adoption=True)
    warn_if_ignored(project, config, wanted)
    if set(counts) - {"keep"}:
        for command in config.get("after_apply", []):
            print("after_apply:", command, flush=True)
            try:
                code = subprocess.run(shlex.split(command), cwd=project).returncode
            except OSError as error:  # the command itself could not be started
                print(error, file=sys.stderr)
                code = 1
            if code != 0:
                print(f"after_apply failed: {command}\n"
                      f"If the entry that delivered what it runs is no longer in the config, take the line out too.",
                      file=sys.stderr)
                print("the files and the receipt are written; run the command by hand once it works", file=sys.stderr)
                return 4
    advise_reachability(project, source_root)
    return 0


def cmd_check(args) -> int:
    project = args.project.resolve()
    receipt = read_receipt(project)
    if not receipt:
        raise SyncError(f"{project / RECEIPT} not found; run apply first")
    problems = []
    if (project / JOURNAL).is_file():
        problems.append("an apply was interrupted; run apply again")
    for dest, recorded in sorted(receipt["files"].items()):
        path = project / dest
        if not path.is_file() or path.is_symlink():
            problems.append(f"{dest}: missing")
        elif digest(path.read_bytes()) != recorded["sha256"]:
            problems.append(f"{dest}: differs from the receipt")
        elif oct(stat.S_IMODE(path.stat().st_mode)) != recorded["mode"]:
            problems.append(f"{dest}: mode differs from the receipt")
    for problem in problems:
        print(problem)
    print(f"{len(receipt['files'])} managed file(s), {len(problems)} problem(s)")
    if args.receipt_only and (args.source or args.strict):
        raise SyncError("--receipt-only reads no dev-tools source: it takes neither --source nor --strict")
    source_root = None if args.receipt_only else (args.source or default_source())
    noted = source_root is None  # with no source, nothing was compared
    if source_root is not None:
        try:
            source_root = open_source(args, source_root.resolve())
            config = read_config(project)
            wanted = desired_files(source_root, config, project)
            report = unit_report(source_root, config, wanted, receipt)
            behind = pending(project, wanted, receipt, identity(args, source_root, config, wanted))
        except SyncError as error:
            print(f"warning: not compared with dev-tools: {error}", file=sys.stderr)
            noted = True
        else:
            print_report(report, behind)
            omissions = advise_choices(project, source_root, wanted)
            noted = bool(omissions or behind or report["named"] or report["new"] or report["unlisted"])
    if problems:
        return 1
    return 5 if args.strict and noted else 0


# --------------------------------------------------------------------------- survey and compare

PROSE = {".md", ".txt", ".rst", ""}  # read line by line; any other file is a script or data, read as a diff
COMMON = {"SKILL.md", "README.md", "__init__.py", "conftest.py", "openai.yaml"}  # names too common to look for


def kept_lines(data: bytes) -> list[tuple[int, str]]:
    """(line number, stripped text) for the lines that say something; nothing for a binary file."""
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return []
    return [(number, line.strip()) for number, line in enumerate(text.splitlines(), 1)
            if len(line.strip()) >= 4 and any(c.isalnum() for c in line)]


def squeeze(text: str) -> str:
    """The text with every run of spaces and line breaks as one space, so a re-wrapped sentence still matches."""
    return " ".join(text.split())


def shared(shipped: bytes, local: bytes) -> float:
    """The share of the shipped file's lines that the local file also has (lines with a token left out)."""
    want = {line for _, line in kept_lines(shipped) if not TOKEN.search(line)}
    return len(want & {line for _, line in kept_lines(local)}) / len(want) if want else 0.0


def shipped_files(directory: Path) -> list[Path]:
    return sorted(p for p in directory.rglob("*") if p.is_file() and not SKIP_DIRS & set(p.parts))


def shipped_units(source_root: Path) -> list[dict]:
    """What a project can take: each skill directory, the agents directory, and the scripts that stand alone."""
    skills = source_root / "skills"
    folders = sorted(p.parent for p in skills.rglob("SKILL.md"))
    units = [{"source": d.relative_to(source_root).as_posix(), "kind": "skill"} for d in folders]
    if (source_root / "agents").is_dir():
        units.append({"source": "agents", "kind": "agents"})
    for path in sorted(skills.rglob("*.py")):
        if not SKIP_DIRS & set(path.parts) and not any(d in path.parents for d in folders):
            units.append({"source": path.relative_to(source_root).as_posix(), "kind": "file"})
    return [unit for unit in units if unit["source"] not in NOT_FOR_PROJECTS]


# --------------------------------------------------------------------------- units the config does not take

def _parts(path: str) -> tuple[str, ...]:
    return PurePosixPath(path.rstrip("/")).parts


def covers(path: str, unit: str) -> bool:
    """``path`` is the unit's source or a folder above it, compared by whole path segments."""
    outer, inner = _parts(path), _parts(unit)
    return inner[:len(outer)] == outer


def takes(path: str, unit: str) -> bool:
    """A config path and a unit's source meet: equal, or either lies under the other."""
    return covers(path, unit) or covers(unit, path)


def declined_paths(config: dict, units: list[dict]) -> tuple[list[str], list[str]]:
    """(the paths ``declined`` lists, those among them that cover no shipped unit). A value that is
    not a list of relative paths, or that covers a unit the config takes, is a configuration error."""
    declined = config.get("declined", [])
    if not isinstance(declined, list) or not all(isinstance(path, str) and path.strip("/") for path in declined):
        raise SyncError(f"declined in {CONFIG} must be a list of paths in dev-tools, such as "
                        f'["skills/milestone/review-pr"]')
    for path in declined:
        if PurePosixPath(path).is_absolute() or ".." in _parts(path):
            raise SyncError(f"declined in {CONFIG}: {path!r} must be a relative path in dev-tools")
    taken = [entry["source"] for entry in config.get("sync", []) if "source" in entry]
    for path in declined:
        clash = sorted(unit["source"] for unit in units if covers(path, unit["source"])
                       and any(takes(source, unit["source"]) for source in taken))
        if clash:
            raise SyncError(f"declined in {CONFIG}: {path} covers {', '.join(clash)}, which a [[sync]] entry takes")
    stale = [path for path in declined if not any(covers(path, unit["source"]) for unit in units)]
    return [path.rstrip("/") for path in declined], stale


def unit_names(source_root: Path, unit: dict) -> set[str]:
    """What a file can call the unit: a skill's folder name; for `agents`, each file's name without
    its extension; for a script, its file name."""
    path = source_root / unit["source"]
    if unit["kind"] == "agents":
        return {shipped.stem for shipped in shipped_files(path)}
    return {path.name}


def workflow_folder(unit: str) -> str | None:
    """``skills/<folder>`` for a unit deeper than one level under ``skills/``; else None."""
    parts = _parts(unit)
    return "/".join(parts[:2]) if len(parts) > 2 and parts[0] == "skills" else None


def names_in(text: str, name: str) -> bool:
    """The text names ``name`` alone between backticks, or as the folder a relative path climbs into."""
    return f"`{name}`" in text or f"../{name}/" in text


def unit_report(source_root: Path, config: dict, wanted: dict[str, dict], receipt: dict) -> dict:
    """What to say about the units the config does not take. Reads only.

    Each unit takes the first of these that holds: taken, declined, under a workflow folder the
    config takes nothing from (nothing is said of these three); named by a delivered file
    (``named``); absent from the receipt's ``shipped`` (``new``); any unit, when the receipt has
    no ``shipped`` (``unlisted``). A unit with none of these is not reported.
    """
    units = shipped_units(source_root)
    declined, stale = declined_paths(config, units)
    taken = [entry["source"] for entry in config.get("sync", []) if "source" in entry]
    is_taken = lambda unit: any(takes(source, unit["source"]) for source in taken)
    held = set().union(*[unit_names(source_root, unit) for unit in units if is_taken(unit)])
    texts = {}
    for dest, item in sorted(wanted.items()):
        try:
            texts[dest] = item["data"].decode("utf-8")
        except UnicodeDecodeError:
            pass
    report = {"named": [], "new": [], "unlisted": [], "stale_declined": stale}
    for unit in units:
        source = unit["source"]
        folder = workflow_folder(source)
        if is_taken(unit) or any(covers(path, source) for path in declined):
            continue
        if folder is not None and not any(covers(folder, taken_source) for taken_source in taken):
            continue
        names = unit_names(source_root, unit) - held
        by = [dest for dest, text in texts.items() if any(names_in(text, name) for name in names)]
        if by:
            report["named"].append({"unit": source, "by": by})
        elif "files" in receipt and "shipped" in receipt:
            if source not in receipt["shipped"]:
                report["new"].append(source)
        elif "files" in receipt:
            report["unlisted"].append(source)
    return report


def pending(project: Path, wanted: dict[str, dict], receipt: dict, source: dict) -> dict | None:
    """The files an apply would create, update and delete because the source differs from what the
    receipt records: a file edited in the project is drift, not this, and a file already as shipped
    is kept. None when there are none; else the counts and both commits."""
    delivered = receipt.get("files", {})

    def moved(dest: str) -> bool:
        if dest not in wanted or dest not in delivered:
            return True
        item = wanted[dest]
        return delivered[dest].get("sha256") != digest(item["data"]) or delivered[dest].get("mode") != oct(item["mode"])
    actions, _ = plan(project, wanted)
    counts = {do: sum(1 for action in actions if action["do"] == do and moved(action["dest"]))
              for do in ("create", "update", "delete")}
    if not any(counts.values()):
        return None
    return {"from": receipt.get("source", {}).get("commit"), "to": source.get("commit"), **counts}


def short(commit: str | None) -> str:
    return commit[:7] if commit else "an unknown commit"


def report_lines(report: dict | None, behind: dict | None) -> list[str]:
    """The lines to print about the units and about being current, in order; empty when there is
    nothing to say."""
    lines = []
    if behind:
        did = [f"{verb} {behind[verb]}" for verb in ("create", "update", "delete") if behind[verb]]
        counts = did[0] if len(did) == 1 else ", ".join(did[:-1]) + " and " + did[-1]
        if behind["from"] and behind["from"] == behind["to"]:
            where = f"the same dev-tools commit, {short(behind['to'])}: the config or the source's files changed"
        else:
            where = f"synced from dev-tools at {short(behind['from'])}; this source is at {short(behind['to'])}"
        lines.append(f"not current: an apply would {counts} file(s) ({where})")
    if not report:
        return lines
    if report["named"]:
        lines.append("not taken, and named by a file this project has:")
        for row in report["named"]:
            more = f" and {len(row['by']) - 1} more file(s)" if len(row["by"]) > 1 else ""
            lines += [f"  {row['unit']}", f"      named by {row['by'][0]}{more}"]
    if report["new"]:
        lines.append("new in dev-tools since this project's last sync:")
        lines += [f"  {unit}" for unit in report["new"]]
    if report["unlisted"]:
        lines.append("not taken (this receipt was written before the sync recorded what dev-tools ships; "
                     "listed this once):")
        lines += [f"  {unit}" for unit in report["unlisted"]]
    if report["named"] or report["new"] or report["unlisted"]:
        lines.append(f"to take a unit, add a [[sync]] entry to {CONFIG}; to stop hearing of one, "
                     f"add its path to `declined` there")
    return lines


def print_report(report: dict | None, behind: dict | None = None) -> None:
    for path in (report or {}).get("stale_declined", []):
        print(f"warning: declined names nothing dev-tools ships: {path}", file=sys.stderr)
    for line in report_lines(report, behind):
        print(line)


def default_source(root: Path = SOURCE_ROOT) -> Path | None:
    """The folder that holds this file, when it is a dev-tools source (every example config is
    there); None for a sync.py copied somewhere else."""
    return root if all((root / example).is_file() for example in EXAMPLES) else None


def walk(top: Path):
    """(regular files, symlinked directories) under a folder, skipping caches and nested checkouts."""
    files, links = [], []
    for current, folders, names in os.walk(top):
        here = Path(current)
        links.extend(here / d for d in folders if (here / d).is_symlink())
        folders[:] = sorted(d for d in folders if d not in PRUNE and not (here / d).is_symlink()
                            and not (here / d / ".git").exists())
        files.extend(here / name for name in sorted(names) if not (here / name).is_symlink())
    return files, links


def walk_project(project: Path):
    """(regular files, symlinked directories), skipping caches and checkouts nested in the project.

    In a git work tree the list comes from git, so what git ignores is not walked: a working tree
    can hold a hundred times more ignored files (run outputs, data) than tracked ones. The skill and
    agent folders at the top (``.claude/skills``, ``.codex/agents``, ``skills`` ...) are walked
    whatever git says, because a project may keep its copies of the skills out of git.
    """
    try:
        done = subprocess.run(["git", "-C", str(project), "ls-files", "-co", "--exclude-standard", "-z"],
                              capture_output=True, text=True)
    except OSError:
        done = None
    if done is None or done.returncode != 0:
        return walk(project)
    files, links = set(), set()
    for name in done.stdout.split("\0"):
        path = project / name
        if not name or PRUNE & set(Path(name).parts):
            continue
        if path.is_symlink():
            links.update([path] if path.is_dir() else [])
        elif path.is_file():
            files.add(path)
    tops = [project] + sorted(d for d in project.iterdir() if d.is_dir() and not d.is_symlink() and d.name not in PRUNE)
    for folder in (top / kind for top in tops for kind in ("skills", "agents")):
        if folder.is_symlink():
            links.add(folder)
        elif folder.is_dir() and not (folder / ".git").exists():
            found, linked = walk(folder)
            files.update(found)
            links.update(linked)
    return sorted(files), sorted(links)


# Signs of a plan kept by a planning tool other than GSD: (what to look for, the tool).
OTHER_PLANS = [(".specify", "Spec Kit"), ("specs/*/spec.md", "Spec Kit"), ("openspec", "OpenSpec"),
               (".kiro/specs", "Kiro"), (".bmad-core", "BMAD"), ("bmad", "BMAD"), (".taskmaster", "Task Master"),
               (".agent-os", "Agent OS")]


def other_plans(project: Path, planning: Path | None = None) -> list[tuple[str, str]]:
    """(path, tool) for each other planning tool whose files are here, and for a planning
    folder that holds a roadmap or a state the phase tool did not write."""
    found = {}
    for pattern, tool in OTHER_PLANS:
        hit = next(iter(sorted(project.glob(pattern))), None)
        if hit is not None:
            found.setdefault(tool, hit.relative_to(project).as_posix() + ("/" if hit.is_dir() else ""))
    out = [(sign, tool) for tool, sign in found.items()]
    if planning is not None:
        try:
            state = (planning / "STATE.md").read_text(encoding="utf-8") if (planning / "STATE.md").is_file() else None
            roadmap = (planning / "ROADMAP.md").read_text(encoding="utf-8") if (planning / "ROADMAP.md").is_file() else None
        except (OSError, UnicodeDecodeError):
            state = roadmap = None
        foreign = (state is not None and not re.search(r"(?m)^current_phase:", state)) or \
            (roadmap is not None and not re.search(r"(?m)^## Phase \d", roadmap))
        if foreign:
            out.append((planning.relative_to(project).as_posix() + "/", "a plan in a format the phase tool does not read"))
    return out


def related(name: str, shipped: str) -> bool:
    """`acme-components` and `components-acme` are other names for `components`."""
    return name != shipped and (name.startswith(shipped + "-") or name.endswith("-" + shipped))


def literals(script: Path) -> dict:
    """The top-level `NAME = <literal>` assignments of a script, read without running it."""
    try:
        tree = ast.parse(script.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, UnicodeDecodeError):
        return {}
    found = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                found[node.targets[0].id] = ast.literal_eval(node.value)
            except (ValueError, SyntaxError):
                pass
    return found


def survey(source_root: Path, project: Path) -> dict:
    """Match what the project has against what dev-tools ships. Reads only."""
    files, links = walk_project(project)
    units = shipped_units(source_root)
    relative = lambda path: path.relative_to(project).as_posix()
    local_skills = sorted(p.parent for p in files if p.name == "SKILL.md")
    found = {unit["source"]: [] for unit in units}
    own, clashes = [], []
    for folder in local_skills:
        local = (folder / "SKILL.md").read_bytes()
        best = None
        for unit in (u for u in units if u["kind"] == "skill"):
            source = source_root / unit["source"]
            others = [p.relative_to(source).as_posix() for p in shipped_files(source) if p.name != "SKILL.md"]
            missing = [name for name in others if not (folder / name).is_file()]
            match = {"unit": unit["source"], "share": shared((source / "SKILL.md").read_bytes(), local),
                     "present": len(others) - len(missing), "of": len(others), "missing": missing,
                     "same_name": folder.name == source.name, "related": related(folder.name, source.name)}
            match["score"] = match["share"] + (0.5 * match["present"] / len(others) if len(others) >= 3 else 0)
            named = match["same_name"] or match["related"]
            match["counterpart"] = match["share"] >= 0.2 or (named and match["score"] >= 0.08)
            key = (match["counterpart"], match["score"] + 0.2 * named)
            if best is None or key > best[0]:
                best = (key, match)
        match = best[1] if best else None
        if match and match["counterpart"]:
            found[match["unit"]].append({"path": relative(folder), **match})
        else:
            own.append(relative(folder))
            if match and match["same_name"]:
                clashes.append({"path": relative(folder), "unit": match["unit"]})
    taken = [project / hit["path"] for hits in found.values() for hit in hits]
    for unit in units:
        source = source_root / unit["source"]
        if unit["kind"] == "agents":
            names = {p.name for p in shipped_files(source)}
            for folder in sorted({p.parent for p in files if p.name in names and p.parent.name == "agents"}):
                have = [name for name in sorted(names) if (folder / name).is_file()]
                found[unit["source"]].append({"path": relative(folder), "present": len(have), "of": len(names)})
        elif unit["kind"] == "file":
            found[unit["source"]].extend({"path": relative(p)} for p in files if p.name == source.name)
    # A file that a skill ships, kept by the project somewhere outside its copy of that skill: every
    # script, and any other file its copy lacks. Templates are left out (the project has files of the
    # same names that were made from them).
    apart = {}
    for unit in (u for u in units if u["kind"] == "skill" and found[u["source"]]):
        source = source_root / unit["source"]
        lacking = {name for hit in found[unit["source"]] for name in hit["missing"]}
        for shipped in shipped_files(source):
            inner = shipped.relative_to(source).as_posix()
            if shipped.name in COMMON or inner.startswith("templates/"):
                continue
            if shipped.suffix != ".py" and inner not in lacking:
                continue
            places = [relative(p) for p in files if p.name == shipped.name
                      and not any(folder in p.parents for folder in taken)
                      and (shipped.suffix == ".py" or shared(shipped.read_bytes(), p.read_bytes()) >= 0.2)]
            if places:
                apart[f"{unit['source']}/{inner}"] = places
    in_skill = lambda place: any(folder in (project / place).parents for folder in local_skills)
    return {"units": units, "found": found, "apart": apart, "own": own, "clashes": clashes, "in_skill": in_skill,
            "links": sorted(relative(p) for p in links if p.parent.name == "skills")}


def covered(project: Path) -> tuple[set[str], set[str], set[str]]:
    """(paths the config delivers to, paths in the receipt, old copies it names); empty without a config."""
    wanted, old = set(), set()
    if (project / CONFIG).is_file():
        for entry in read_config(project).get("sync", []):
            wanted.add(str(entry.get("dest", "")).rstrip("/"))
            old.add(str(entry.get("replaces", "")).rstrip("/"))
    return wanted, set(read_receipt(project).get("files", {})), old - {""}


def tracked(project: Path, path: str) -> bool:
    """False only when git answers and knows no file at or under the path."""
    done = subprocess.run(["git", "-C", str(project), "ls-files", "--", path], capture_output=True, text=True)
    return done.returncode != 0 or bool(done.stdout.strip())


def survey_text(source_root: Path, project: Path, result: dict) -> list[str]:
    wanted, managed, old = covered(project)

    def state(path: str) -> str:
        known = tracked(project, path)
        if path in old:
            return f"  [the old copy that {CONFIG} names under replaces]"
        if any(m == path or m.startswith(path + "/") for m in managed):
            return "  [synced]" if known else "  [synced; not added to git yet]"
        untracked = "" if known else "  [not tracked by git]"
        if path in wanted:
            return f"  [in {CONFIG}, not applied yet]" + untracked
        return (f"  [not in {CONFIG}]" if wanted else "") + untracked

    lines = []
    have = [unit for unit in result["units"] if result["found"][unit["source"]]]
    lines.append(f"dev-tools ships {len(result['units'])} unit(s); {len(have)} have a counterpart in this project.")
    planning = project / ".planning"
    try:
        gsd = (planning / "PROJECT.md").is_file() or "gsd_state_version" in (planning / "STATE.md").read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        gsd = False
    if gsd:
        entries = read_config(project).get("sync", []) if (project / CONFIG).is_file() else []
        milestone = [e for e in entries if str(e.get("source", "")).startswith("skills/milestone/")]
        lines += ["", "## A planning folder written by GSD"]
        if milestone:
            records = str(milestone[0].get("values", {}).get("planning_dir", ".planning")).rstrip("/")
            synced = all(any(m == str(e.get("dest", "")).rstrip("/") or m.startswith(str(e.get("dest", "")).rstrip("/") + "/")
                             for m in managed) for e in milestone)
            lines.append(f".planning/: {CONFIG} takes the milestone workflow" + (", synced here" if synced else
                         ", not applied yet") + f". Its records go under {records}/milestones/, and GSD's plan stays "
                         "as history: from_gsd.py is not run on it. skills/move-from-gsd/SKILL.md, \"Moving to the "
                         "milestone workflow\", says what else the move needs (the notes on GSD's files, project.md)")
        else:
            lines.append(".planning/: not moved by the sync, and not by `phase_tool.py setup`. "
                         "skills/move-from-gsd/SKILL.md says how to choose: to the phase workflow, devtools/from_gsd.py "
                         "converts the plan; under the milestone workflow it stays as history")
    others = other_plans(project, planning if not gsd else None)
    if others:
        lines += ["", "## A plan kept by another planning tool"]
        lines += [f"{sign}: {tool}" for sign, tool in others]
        lines.append("No tool moves such a plan, and `phase_tool.py setup` refuses a folder that holds one. "
                     "skills/adopt-devtools/SKILL.md, \"Coming from another planning tool\", says how it is carried by hand")
    lines += ["", "## Counterparts: the project's copy of something dev-tools ships"]
    for unit in have:
        lines.append(unit["source"])
        name = Path(unit["source"]).name
        for hit in result["found"][unit["source"]]:
            if unit["kind"] != "skill":
                if unit["kind"] == "agents":
                    note = f"{hit['present']} of {hit['of']} shipped files present"
                else:
                    same = (project / hit["path"]).read_bytes() == (source_root / unit["source"]).read_bytes()
                    note = "identical" if same else "differs"
                lines.append(f"  {hit['path']}  ({note}){state(hit['path'])}")
                continue
            lines.append(f"  {hit['path']}{state(hit['path'])}")
            if not hit["same_name"]:
                lines.append(f"      dev-tools names it `{name}`")
            lines.append(f"      {round(100 * hit['share'])}% of the shipped SKILL.md lines; "
                         f"{hit['present']} of {hit['of']} other shipped files present")
            if hit["missing"]:
                more = f" and {len(hit['missing']) - 3} more" if len(hit["missing"]) > 3 else ""
                lines.append(f"      not here: {', '.join(hit['missing'][:3])}{more}")
    if not have:
        lines.append("(none)")
    if result["apart"]:
        lines += ["", "## Shipped files the project keeps outside its copy of the skill"]
        for inner, places in result["apart"].items():
            lines += [inner] + [f"  {place}{state(place)}" for place in places]
    missing = [unit["source"] for unit in result["units"] if not result["found"][unit["source"]]]
    if missing:
        marks = unit_marks(source_root, project)
        lines += ["", "## Shipped, with no counterpart here"] + [source + marks.get(source, "") for source in missing]
    if result["clashes"]:
        lines += ["", "## Same name, different skill: a sync to this path would replace the project's own skill"]
        lines += [f"{clash['path']}  (dev-tools ships {clash['unit']})" for clash in result["clashes"]]
    if result["own"]:
        lines += ["", "## The project's own skills: no counterpart, the sync never touches them"] + by_folder(result["own"])
    if result["links"]:
        lines += ["", "## Symlinked skill folders: not read"]
        lines += [line.split(": ")[0] + f" {line.count(',') + 1} folder(s)" for line in by_folder(result["links"])]
    if have:
        # Names that point at the copies: the folder with its parent, each shipped script as a module
        # name, each shipped data file with its folder.
        names, folders = [], []
        for unit in have:
            source = source_root / unit["source"]
            for hit in result["found"][unit["source"]]:
                path = Path(hit["path"])
                folders.append(hit["path"])
                names.append(f"{path.parent.name}/{path.name}" if unit["kind"] != "file" else path.stem)
            if unit["kind"] == "skill":
                for shipped in shipped_files(source):
                    if shipped.suffix == ".py":
                        names.append(shipped.stem)
                    elif shipped.suffix in (".json", ".toml", ".yaml", ".yml") and shipped.parent.name == "scripts":
                        names.append(f"{shipped.parent.name}/{shipped.name}")
        names = list(dict.fromkeys(names))
        lines += ["", "## To find what reads these copies (tests, scripts, CI, other skills)",
                  "git grep -l " + " ".join(f"-e '{name}'" for name in names) + " -- . "
                  + " ".join(f"':!{folder}'" for folder in dict.fromkeys(folders))]
    return lines


def unit_marks(source_root: Path, project: Path) -> dict[str, str]:
    """Unit -> the mark survey adds to it: declined in the config, or named by a file the config
    delivers. Empty without a config, or with one the sync refuses."""
    try:
        config = read_config(project)
        wanted = desired_files(source_root, config, project)
        declined, _ = declined_paths(config, shipped_units(source_root))
        report = unit_report(source_root, config, wanted, read_receipt(project))
    except SyncError:
        return {}
    marks = {row["unit"]: f"  [named by {row['by'][0]}]" for row in report["named"]}
    for unit in shipped_units(source_root):
        if any(covers(path, unit["source"]) for path in declined):
            marks[unit["source"]] = f"  [declined in {CONFIG}]"
    return marks


def by_folder(paths: list[str]) -> list[str]:
    """One line per parent folder, with the names inside it."""
    groups: dict[str, list[str]] = {}
    for path in paths:
        groups.setdefault(str(Path(path).parent), []).append(Path(path).name)
    return [f"{folder}/: {', '.join(names)}" for folder, names in sorted(groups.items())]


def toml_value(value) -> str:
    return json.dumps(value)  # strings, booleans, numbers and lists of them read the same in TOML


def token_values(source: Path, copy: Path) -> dict[str, tuple[str, str]]:
    """Token -> (value, where it was read), for the tokens whose value the project's copy shows.

    A shipped line with one token is matched against the lines of the project's file of the same
    name; a value is taken only when every line that matches gives the same one.
    """
    seen: dict[str, dict[str, str]] = {}
    for shipped in shipped_files(source):
        local = copy / shipped.relative_to(source)
        if not local.is_file():
            continue
        try:
            lines = local.read_text(encoding="utf-8").splitlines()
            text = shipped.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for line in text.splitlines():
            keys = TOKEN.findall(line)
            if len(set(keys)) != 1 or len(line.strip()) < 12:
                continue
            pattern = re.compile(r"([^\s`'\"()<>]+?)".join(re.escape(part) for part in TOKEN.split(line.strip())[::2]))
            for number, candidate in enumerate(lines, 1):
                match = pattern.fullmatch(candidate.strip())
                if match and len(set(match.groups())) == 1:
                    seen.setdefault(keys[0], {}).setdefault(match.group(1), f"{local.name} line {number}")
    return {key: next(iter(values.items())) for key, values in seen.items() if len(values) == 1}


def starter_config(source_root: Path, project: Path, result: dict) -> list[str]:
    """A .devtools.toml that puts each shipped unit where the project keeps its own copy."""
    lines = [f"# Starter {CONFIG}, written by `sync.py survey --toml`. Nothing is copied until `sync.py apply`.",
             f"# The sync refuses to run while a \"{TODO}\" is left. A value marked \"from the survey\" or",
             "# \"read from\" is a reading, not a decision: check it against how the project works.", ""]
    skill_roots = sorted({str(Path(hit["path"]).parent) for unit in result["units"] if unit["kind"] == "skill"
                          for hit in result["found"][unit["source"]]})
    agents = [hit["path"] for hit in result["found"].get("agents", [])]
    if skill_roots and (source_root / LAUNCHER_SOURCE).is_file():
        lines += ["[[sync]]", f'source = "{LAUNCHER_SOURCE}"', f'dest = "{LAUNCHER_DEST}"', ""]
    delivered: set[str] = set()
    # A token's value read in one of the project's copies serves the copies that do not show it.
    readings = {(unit["source"], hit["path"]): token_values(source_root / unit["source"], project / hit["path"])
                for unit in result["units"] if unit["kind"] == "skill" for hit in result["found"][unit["source"]]}
    agreed: dict[str, set] = {}
    for read in readings.values():
        for name, (value, _) in read.items():
            agreed.setdefault(name, set()).add(value)

    def settings(script: Path, name: str, old_script: str, dest_script: str, dest_folder: str) -> list[str]:
        defaults = literals(script).get("DEFAULT_SETTINGS")
        if not isinstance(defaults, dict):
            return []
        current = read_json(project / Path(dest_script).with_suffix(".settings.json"))
        constants = literals(project / old_script)
        block = [f"# Each {TODO} shows the shipped default. Read what {old_script} did, and the comment on the",
                 f"# setting in the shipped {script.relative_to(source_root).as_posix()}.",
                 f'[sync.settings."{name}"]']
        for key, default in defaults.items():
            if key in current:
                value, why = current[key], "the project's settings file"
            elif key.upper() in constants and type(constants[key.upper()]) is type(default):
                value, why = constants[key.upper()], f"read from {key.upper()} in {old_script}"
            elif key == "script_path":
                value, why = dest_script, "from the survey"
            elif key == "process_skill":
                value, why = dest_folder, "from the survey"
            elif key == "skill_roots" and skill_roots:
                value, why = skill_roots, "from the survey: add the other skill folders the project's check covered"
            elif key == "agents_dir" and agents:
                value, why = agents[0], "from the survey"
            else:
                value, why = TODO, f"default {toml_value(default)}"
                if value == TODO and not default:
                    why += " (an empty value is valid)"
            block.append(f"{key} = {toml_value(value)}  # {why}")
        return block + [""]

    for unit in result["units"]:
        source = source_root / unit["source"]
        for hit in result["found"][unit["source"]]:
            path = hit["path"]
            if unit["kind"] != "skill":
                lines += ["[[sync]]", f'source = "{unit["source"]}"', f'dest = "{path}"', ""]
                continue
            dest = (Path(path).parent / source.name).as_posix()
            if not tracked(project, path):
                lines.append(f"# {path} is not tracked by git: remove this entry unless the copy should be committed.")
            lines += ["[[sync]]", f'source = "{unit["source"]}"', f'dest = "{dest}"']
            if dest != path:
                lines.append(f'replaces = "{path}"  # the old copy: `compare` reads it; delete the folder after the apply')
            names = sorted({key for p in shipped_files(source) for key in TOKEN.findall(p.read_text(errors="ignore"))})
            if names:
                read = dict(readings[(unit["source"], path)])
                for name in names:
                    if name not in read and len(agreed.get(name, ())) == 1:
                        read[name] = (next(iter(agreed[name])), "")
                lines += [f"# {name}: " + (f"read from {where} of the project's copy" if where else
                                           "the value the project's other copies show")
                          for name, (_, where) in read.items()]
                lines.append("values = { %s }" % ", ".join(
                    f"{name} = {toml_value(read[name][0] if name in read else TODO)}" for name in names))
            scripts = {inner: places for inner, places in result["apart"].items()
                       if inner.startswith(unit["source"] + "/") and inner.endswith(".py")}
            moved = {inner[len(unit["source"]) + 1:]: [place for place in places if not result["in_skill"](place)]
                     for inner, places in scripts.items()}
            moved = {inner: places for inner, places in moved.items() if places}
            if moved:
                lines.append(f"exclude = {toml_value(sorted(moved))}")
            data = [p.relative_to(source).as_posix() for p in shipped_files(source)
                    if p.suffix in (".json", ".toml", ".yaml", ".yml")
                    and (project / path / p.relative_to(source)).is_file()
                    and (project / path / p.relative_to(source)).read_bytes() != p.read_bytes()]
            if data:
                lines.append(f"# Data files that differ from the shipped ones (add to exclude to keep the project's): "
                             f"{', '.join(data)}")
            lines.append("")
            for script in (p for p in shipped_files(source) if p.suffix == ".py"):
                inner = script.relative_to(source).as_posix()
                if inner not in moved:
                    lines += settings(script, str(Path(inner).with_suffix(".settings.json")),
                                      f"{path}/{inner}", f"{dest}/{inner}", dest)
            for inner, places in moved.items():
                for place in places:
                    if place not in delivered:  # one delivery of the script serves every copy of the skill
                        delivered.add(place)
                        lines += ["[[sync]]", f'source = "{unit["source"]}/{inner}"', f'dest = "{place}"', ""]
                        lines += settings(source / inner, Path(place).with_suffix(".settings.json").name,
                                          place, place, dest)
    if delivered or any(".settings.json" in line for line in lines):
        lines[3:3] = ["", "# If a synced script generates files, run it after a sync (no shell: `env NAME=value command`):",
                      '# after_apply = ["<interpreter> <script> write"]']
    missing = [unit["source"] for unit in result["units"] if not result["found"][unit["source"]]]
    if len(missing) == len(result["units"]):
        lines += ["# No counterpart found: the project keeps no copy of what dev-tools ships, so there is",
                  "# nothing here to migrate. Start from the example for the workflow the project takes,",
                  "# in the dev-tools checkout:"]
        lines += [f"#   {example}" for example in EXAMPLES]
        lines.append("# A project planned with GSD reads skills/move-from-gsd/SKILL.md first.")
        return lines
    if missing:
        lines.append("# Shipped, with no counterpart found here (add an entry to take one, or list it under declined):")
        lines += [f"#   {source}" for source in missing]
    return lines


def cmd_survey(args) -> int:
    project = args.project.resolve()
    if not project.is_dir():
        raise SyncError(f"{project} is not a directory")
    source_root = open_source(args, args.source.resolve())
    result = survey(source_root, project)
    print("\n".join(starter_config(source_root, project, result) if args.toml
                    else survey_text(source_root, project, result)))
    return 0


def headings(text: str) -> dict[int, str]:
    """Line number -> the Markdown heading it sits under (its own text for a heading); code fences are skipped."""
    under, current, fenced = {}, "", False
    for number, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced and re.match(r"#{1,6} \S", line):
            current = line.strip()
        under[number] = current
    return under


def compare_rows(project: Path, source_root: Path, config: dict, wanted: dict) -> tuple[list[dict], list[str]]:
    """One row per file an apply would touch, per file of an old copy, and per excluded file the project keeps."""
    actions, _ = plan(project, wanted)
    exact = {line for item in wanted.values() for _, line in kept_lines(item["data"])}
    running = squeeze(" ".join(item["data"].decode("utf-8", errors="ignore") for item in wanted.values()))

    def only_here(data: bytes, path: Path | None = None) -> list[tuple[int, str]]:
        """The lines no delivered file has, alone or joined with a neighbour (a sentence wrapped elsewhere)."""
        raw = [""] + data.decode("utf-8", errors="ignore").splitlines() + [""]
        prose = path is None or path.suffix in PROSE
        found = []
        for n, line in kept_lines(data):
            if line in exact or (len(line) >= 12 and squeeze(line) in running):
                continue
            joined = [squeeze(raw[n - 1] + " " + raw[n]), squeeze(raw[n] + " " + raw[n + 1])] if prose else []
            if not any(len(text) > len(line) + 8 and text in running for text in joined):
                found.append((n, line))
        return found

    rows = []
    for action in actions:
        dest, path = action["dest"], project / action["dest"]
        row = {"dest": dest, "lost": [], "origin": wanted.get(dest, {}).get("origin", "")}
        if action["do"] in ("create", "keep", "delete", "forget"):
            row["label"] = {"create": "new", "keep": "same"}.get(action["do"], "remove")
        else:
            row["label"] = {"adopt": "replace", "force": "edited"}.get(action.get("needs"), "update")
            row["lost"] = only_here(path.read_bytes(), path)
        rows.append(row)
    kept, beside = [], []
    for entry in config.get("sync", []):
        dest, source = entry["dest"].rstrip("/"), source_root / entry["source"]
        for name in entry.get("exclude", []):
            if (project / dest / name).is_file():
                kept.append(f"{dest}/{name}")
                rows.append({"dest": f"{dest}/{name}", "label": "kept", "origin": f"{entry['source']}/{name}",
                             "lost": only_here((project / dest / name).read_bytes(), project / dest / name)})
        old = project / inside(project, entry["replaces"]) if entry.get("replaces") else None
        if old and old.is_dir():
            for path in shipped_files(old):
                rows.append({"dest": path.relative_to(project).as_posix(), "label": "old copy", "origin": "",
                             "against": f"{dest}/{path.relative_to(old).as_posix()}",
                             "lost": only_here(path.read_bytes(), path)})
        if source.is_dir() and (project / dest).is_dir():
            beside += [p.relative_to(project).as_posix() for p in shipped_files(project / dest)
                       if p.relative_to(project).as_posix() not in wanted]
    beside = sorted(set(beside) - set(kept))
    # What the project owns and an apply leaves alone: where a carried rule would now be.
    owned = [project / name for name in beside]
    owned += [project / name for name in ("CLAUDE.md", "AGENTS.md") if (project / name).is_file()]
    owned_text = {path.relative_to(project).as_posix(): squeeze(path.read_text(encoding="utf-8", errors="ignore"))
                  for path in owned}
    owned_lines = {name: [line for _, line in kept_lines((project / name).read_bytes())] for name in owned_text}
    first: dict[tuple, str] = {}
    for row in rows:
        row["prose"] = Path(row["dest"]).suffix in PROSE
        row["twin"] = None
        if row["label"] in ("replace", "edited", "update") and row["origin"]:
            key = (row["origin"], digest((project / row["dest"]).read_bytes()))
            row["twin"] = first.get(key)
            first.setdefault(key, row["dest"])
        row["carried"], row["close"] = {}, {}
        if row["lost"] and row["prose"] and not row["twin"]:
            for number, line in row["lost"]:
                home = next((name for name, text in owned_text.items() if len(line) >= 12 and squeeze(line) in text), None)
                home = home or next((name for name, lines in owned_lines.items()
                                     if difflib.get_close_matches(line, lines, n=1, cutoff=0.8)), None)
                if home:
                    row["carried"][number] = home
            against = row.get("against", row["dest"])
            if against in wanted:
                shipped = [line for _, line in kept_lines(wanted[against]["data"])]
                for number, line in row["lost"]:
                    near = difflib.get_close_matches(line, shipped, n=1, cutoff=0.65)
                    if near:
                        row["close"][number] = near[0]
    return rows, beside


def row_note(row: dict) -> str:
    if row["twin"]:
        return f"  same as {row['twin']}: counted there"
    if row["label"] == "kept":
        return "  excluded: stays as it is"
    if row["label"] not in ("replace", "edited", "old copy"):
        return ""
    if not row["prose"]:
        return f"  script or data, {len(row['lost'])} line(s) differ: read it with --diff"
    if not row["lost"]:
        return "  every line is in a shipped file"
    note = f"  {len(row['lost'])} line(s) only the project's copy has"
    extra = [f"{len(row['close'])} close to a shipped line"] if row["close"] else []
    extra += [f"{len(row['carried'])} now in a file the project owns"] if row["carried"] else []
    return note + (f" ({', '.join(extra)})" if extra else "")


def cmd_compare(args) -> int:
    project, source_root = args.project.resolve(), args.source.resolve()
    if (project / CONFIG).is_file():
        source_root = open_source(args, source_root)
    if not (project / CONFIG).is_file():
        raise SyncError(f"{project / CONFIG} not found: compare reads the entries it lists. Write it first: "
                        f"`sync.py survey --project {args.project} --toml` prints a starter for a project with its own "
                        f"copies of the skills; a project without any starts from an example ({', '.join(EXAMPLES)})")
    config = read_config(project)
    wanted = desired_files(source_root, config, project)
    warn_if_dirty(source_root, config, wanted)
    rows, beside = compare_rows(project, source_root, config, wanted)
    counted = [row for row in rows if row["label"] in ("replace", "edited", "old copy") and not row["twin"]]
    chosen = [p.rstrip("/") for p in args.paths]
    if (args.diff or args.added) and not chosen:
        raise SyncError("--diff and --added need the path of a file or folder the sync delivers")
    picked = [row for row in rows if any(row["dest"] == p or row["dest"].startswith(p + "/") for p in chosen)]
    if chosen and not picked:
        raise SyncError(f"no file the sync delivers, keeps or replaces is at or under: {', '.join(chosen)}")
    if args.record:
        print("| File | Lines only here | Stated | Carried | Kept file | Changed | Gap | Candidate | Dropped |")
        print("|---|---|---|---|---|---|---|---|---|")
        listed = [row for row in picked or counted + [row for row in rows if row["label"] == "kept"]
                  if row["lost"] and not row["twin"]]
        for row in listed:
            print(f"| `{row['dest']}` | {len(row['lost'])} | | | | | | | |")
        print(f"| Total | {sum(len(row['lost']) for row in listed)} | | | | | | | |")
        return 0
    if chosen:
        for row in picked:
            label, dest = row["label"], row["dest"]
            if row["twin"]:
                print(f"{label:8} {dest}: the same file as {row['twin']}, listed there")
                continue
            if label == "new":
                size = len(wanted[dest]["data"].decode("utf-8", errors="replace").splitlines())
                print(f"{label:8} {dest}: nothing of the project's is replaced. Read the shipped file, "
                      f"{row['origin']} ({size} lines), against how the project works today")
                continue
            if label not in ("replace", "edited", "update", "old copy", "kept"):
                print(f"{label:8} {dest}")
                continue
            old = (project / dest).read_text(encoding="utf-8", errors="replace")
            if args.added:
                against = row.get("against", dest)
                if against not in wanted:
                    continue
                have = {line for _, line in kept_lines(old.encode("utf-8"))}
                flat = squeeze(old)
                new = wanted[against]["data"].decode("utf-8", errors="replace")
                arrives = [(n, line) for n, line in kept_lines(new.encode("utf-8"))
                           if line not in have and not (len(line) >= 12 and squeeze(line) in flat)]
                print(f"{label:8} {dest}: {len(arrives)} line(s) only the shipped file has")
                under, last, raw = (headings(new) if against.endswith(".md") else {}), None, new.splitlines()
                for number, line in arrives:
                    heading = under.get(number, "")
                    if under and heading != last and heading != line:
                        print(f"  under: {heading or '(no heading)'}")
                    last = heading
                    print(f"  {number:>5}: {line if row['prose'] else raw[number - 1].rstrip()}")
                continue
            if args.diff and dest in wanted:
                new = wanted[dest]["data"].decode("utf-8", errors="replace")
                sys.stdout.writelines(difflib.unified_diff(
                    old.splitlines(keepends=True), new.splitlines(keepends=True),
                    f"{dest} (the project's)", f"{dest} (dev-tools)"))
                continue
            print(f"{label:8} {dest}:{row_note(row).removeprefix(' ')}")
            raw = old.splitlines()
            under = headings(old) if dest.endswith(".md") else {}
            last = None
            for number, line in row["lost"]:
                heading = under.get(number, "")
                if under and heading != last and heading != line:
                    print(f"  under: {heading or '(no heading)'}")
                last = heading
                mark = f"   [in {row['carried'][number]}]" if number in row["carried"] else ""
                print(f"  {number:>5}: {line if row['prose'] else raw[number - 1].rstrip()}{mark}")
                if number in row["close"]:
                    print(f"       ~ shipped: {row['close'][number]}")
        return 0
    for row in rows:
        if row["label"] != "same":
            print(f"{row['label']:8} {row['dest']}{row_note(row)}")
    if beside:
        print("\nonly in the project, inside a synced folder (an apply leaves these as they are):")
        for dest in beside:
            print(f"  {dest}")
    counts: dict[str, int] = {}
    for row in rows:
        counts[row["label"]] = counts.get(row["label"], 0) + 1
    order = ["replace", "edited", "update", "old copy", "new", "remove", "kept", "same"]
    summary = ", ".join(f"{counts[label]} {label}" for label in order if label in counts)
    prose = [row for row in counted if row["prose"]]
    text = sum(len(row["lost"]) for row in prose)
    close, carried = sum(len(row["close"]) for row in prose), sum(len(row["carried"]) for row in prose)
    code = sum(len(row["lost"]) for row in counted if not row["prose"])
    print(f"\n{summary}")
    print(f"{text} line(s) of the project's text are in no file the sync delivers"
          f" ({close} close to a shipped line, {carried} now in a file the project owns)"
          + (f"; {code} line(s) differ in scripts and data files" if code else ""))
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    apply = sub.add_parser("apply", help="copy the configured files into the project")
    apply.add_argument("--project", type=Path, required=True)
    apply.add_argument("--source", type=Path, default=SOURCE_ROOT, help="dev-tools checkout (default: this one)")
    apply.add_argument("--adopt", action="store_true", help="overwrite existing files that are not managed yet")
    apply.add_argument("--force", action="store_true", help="overwrite managed files changed in the project")
    apply.add_argument("--dry-run", action="store_true")
    apply.add_argument("--as-is", action="store_true",
                        help="read the dev-tools checkout as it is: no git fetch, and not its upstream's files")
    apply.set_defaults(run=cmd_apply)
    check = sub.add_parser("check", help="compare the project's managed files with its receipt, then with dev-tools")
    check.add_argument("--project", type=Path, required=True)
    check.add_argument("--source", type=Path, default=None,
                       help="dev-tools checkout to compare with (default: this one, when sync.py is in one)")
    check.add_argument("--receipt-only", action="store_true",
                       help="compare with the receipt only; read no dev-tools source")
    check.add_argument("--strict", action="store_true",
                       help="exit 5 when the project is not current, a unit is reported, or nothing was compared")
    check.add_argument("--as-is", action="store_true",
                        help="read the dev-tools checkout as it is: no git fetch, and not its upstream's files")
    check.set_defaults(run=cmd_check)
    survey_ = sub.add_parser("survey", help="find the project's own copies of what dev-tools ships")
    survey_.add_argument("--project", type=Path, required=True)
    survey_.add_argument("--source", type=Path, default=SOURCE_ROOT, help="dev-tools checkout (default: this one)")
    survey_.add_argument("--toml", action="store_true", help=f"print a starter {CONFIG} instead of the report")
    survey_.add_argument("--as-is", action="store_true",
                        help="read the dev-tools checkout as it is: no git fetch, and not its upstream's files")
    survey_.set_defaults(run=cmd_survey)
    compare = sub.add_parser("compare", help="show what an apply would replace, and what the project would lose")
    compare.add_argument("--project", type=Path, required=True)
    compare.add_argument("--source", type=Path, default=SOURCE_ROOT, help="dev-tools checkout (default: this one)")
    compare.add_argument("paths", nargs="*", help="synced files or folders: list the lines only the project has")
    compare.add_argument("--diff", action="store_true", help="with paths: print the full difference instead")
    compare.add_argument("--added", action="store_true",
                         help="with paths: print the lines only the shipped file has (what arrives)")
    compare.add_argument("--record", action="store_true",
                         help="print one table row per file with lines of its own, for the migration record")
    compare.add_argument("--as-is", action="store_true",
                        help="read the dev-tools checkout as it is: no git fetch, and not its upstream's files")
    compare.set_defaults(run=cmd_compare)
    args = parser.parse_args(argv)
    args.cleanups = []
    try:
        return args.run(args)
    except SyncError as error:
        print(f"error: {error}", file=sys.stderr)
        return error.code
    finally:
        for cleanup in args.cleanups:
            cleanup()


if __name__ == "__main__":
    sys.exit(main())
