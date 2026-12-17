"""Install and dispatch opt-in Codex usage hooks for the dvt Git marketplace."""

import argparse
import fcntl
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shlex
import stat
import subprocess
import sys
import tempfile
import tomllib
from contextlib import contextmanager


SOURCE = "https://github.com/vasiloglou/dev-tools.git"
PROVIDERS = ("dvtm", "dvtp")
EVENTS = ("UserPromptSubmit", "Stop")
PAIR = ("usage_capture.py", "usage_accounting.py")
SCRIPTS = Path("skills/coders/scripts")
MANIFEST = ".claude-plugin/plugin.json"
STORE = Path(".local/share/dev-tools/codex-hooks")
FLAGS = ("-E", "-s", "-S", "-B")
HERE = Path(__file__).absolute()
FAILURES = (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError,
            subprocess.SubprocessError)


def require(condition, message="Check the installed dvt Git marketplace and provider."):
    if not condition:
        raise ValueError(message)


def read(path):
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid() and not info.st_mode & 0o022
            and path.resolve(strict=True) == path, "Expected an owner-controlled regular file.")
    return path.read_bytes()


def directory(path, *, create=False):
    require(path.is_absolute() and path.resolve() == path, "Use a canonical absolute directory.")
    if create:
        path.mkdir(mode=0o700, parents=True, exist_ok=True)
    info = path.lstat()
    require(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid() and not info.st_mode & 0o022,
            "Expected an owner-controlled directory.")


def protected_tree(home, path):
    """Do not let a writable or redirected parent select the launcher or its inputs."""
    require(home.is_absolute() and path.is_relative_to(home) and ".." not in path.parts)
    current = home
    directory(current)
    for part in path.relative_to(home).parts:
        current = current / part
        if not os.path.lexists(current):
            break
        directory(current)


def git(folder, *args):
    # The caller may be in an unrelated repository. Never fetch or inherit its Git overrides.
    return subprocess.check_output(
        ["/usr/bin/git", "--no-replace-objects", "--no-optional-locks", "-c", "core.fsmonitor=false",
         "-C", folder, *args],
        stdin=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=5,
        env={"PATH": "/usr/bin:/bin", "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null",
             "GIT_ALLOW_PROTOCOL": "", "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"})


def revision(home):
    metadata = json.loads(read(home / ".codex/.tmp/marketplaces/dvt/.codex-marketplace-install.json"))
    require(metadata["source_type"] == "git" and metadata["source"] == SOURCE)
    require(re.fullmatch("[a-f0-9]{40}", metadata["revision"]))
    return metadata["revision"]


def installation(home, provider, rev, *, initial=False):
    codex = home / ".codex"
    repo = codex / ".tmp/marketplaces/dvt"
    protected_tree(home, repo / ".git")
    config = tomllib.loads(read(codex / "config.toml").decode())
    source = config["marketplaces"]["dvt"]
    require(provider in PROVIDERS and config["plugins"][provider + "@dvt"]["enabled"] is True)
    require(source["source_type"] == "git" and source["source"] == SOURCE)
    require((repo / ".git").is_dir())
    urls = git(repo, "config", "--local", "--no-includes", "--get-all", "remote.origin.url")
    require(urls.decode().splitlines() == [SOURCE])
    require(git(repo, "rev-parse", "--verify", "HEAD").decode().strip() == rev)
    ref = source.get("ref")
    if ref and ref != rev:
        git(repo, "check-ref-format", "refs/heads/" + ref)
        try:
            selected = git(repo, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}")
        except subprocess.CalledProcessError:
            # A detached Git install may retain only the remote-tracking branch.
            selected = git(repo, "rev-parse", "--verify", "--end-of-options",
                           "refs/remotes/origin/" + ref + "^{commit}")
        require(selected.decode().strip() == rev)

    prefix = rev + ":plugins/" + provider + "/"
    raw = git(repo, "cat-file", "blob", prefix + MANIFEST)
    data = json.loads(raw)
    version = data["version"]
    require(data["name"] == provider and re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version))
    cache = codex / "plugins/cache/dvt" / provider / version
    protected_tree(home, cache / SCRIPTS)
    directory((cache / MANIFEST).parent)
    require(read(cache / MANIFEST) == raw)
    if initial:
        require(HERE == cache / SCRIPTS / "codex_hooks.py")
        require(read(HERE) == git(repo, "cat-file", "blob", prefix + str(SCRIPTS / HERE.name)))
    files = {}
    for name in PAIR:
        expected = git(repo, "cat-file", "blob", prefix + str(SCRIPTS / name))
        require(read(cache / SCRIPTS / name) == expected)
        files[name] = expected
    return dict(revision=rev, version=version, provider=provider,
                sha256={key: sha256(value).hexdigest() for key, value in files.items()}), files


def atomic(path, data):
    draft = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    try:
        with draft:
            draft.write(data)
            draft.flush()
            os.fsync(draft.fileno())
        os.replace(draft.name, path)
    finally:
        Path(draft.name).unlink(missing_ok=True)


@contextmanager
def locked(store):
    directory(store)
    fd = os.open(store / ".lock", os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "rb+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def verified(store, state):
    rev = state["revision"]
    require(state["provider"] == store.name and re.fullmatch("[a-f0-9]{40}", rev))
    folder = store / "releases" / rev
    directory(store / "releases")
    directory(folder)
    require({item.name for item in folder.iterdir()} == set(PAIR))
    for name in PAIR:
        require(sha256(read(folder / name)).hexdigest() == state["sha256"][name])
    return folder / PAIR[0]


def activate(home, store, state, files):
    releases = store / "releases"
    directory(releases, create=True)
    target = releases / state["revision"]
    if not target.exists():
        with tempfile.TemporaryDirectory(dir=releases) as staging:
            for name, data in files.items():
                (Path(staging) / name).write_bytes(data)
            Path(staging).rename(target)
    script = verified(store, state)
    help_text = subprocess.check_output(
        [sys.executable, *FLAGS, script, "hook", "--help"], cwd=store, stdin=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL, timeout=5, env={"PATH": "/usr/bin:/bin"})
    require(all(option in help_text for option in (b"--harness", b"--journal", b"--trace-root")))
    require(revision(home) == state["revision"])
    atomic(store / "active.json", json.dumps(state, sort_keys=True).encode())
    return script


def select(store, home):
    active = store / "active.json"
    pending = store / "update-pending.txt"
    state = json.loads(read(active))
    script = verified(store, state)
    try:
        if revision(home) == state["revision"] and not pending.exists():
            return script
        with locked(store):
            rev = revision(home)
            latest = json.loads(read(active))
            if rev == latest["revision"]:
                script = verified(store, latest)
            else:
                script = activate(home, store, *installation(home, store.name, rev))
            pending.unlink(missing_ok=True)
    except FAILURES:
        # An interrupted install cannot consume the incoming event or overwrite the last good pair.
        try:
            with pending.open("x") as notice:
                notice.write("Update pending. Check the dvt installation and active.json.\n")
        except OSError:
            pass
    return script


def dispatch():
    store = HERE.parents[3]
    home = store.parents[4]
    require(store.name in PROVIDERS and HERE == home / STORE / store.name / SCRIPTS / PAIR[0])
    protected_tree(home, HERE.parent)
    require(not HERE.is_symlink() and set(HERE.parent.iterdir()) == {HERE})
    require(sys.argv[1:2] == ["hook"])
    script = select(store, home)
    os.execv(sys.executable, [sys.executable, *FLAGS, script, *sys.argv[1:]])


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "Duplicate settings key.")
    return result


def merge(raw, command):
    data = json.loads(raw, object_pairs_hook=unique) if raw is not None else {}
    hooks = data.setdefault("hooks", {})
    group = {"hooks": [{"type": "command", "command": command}]}
    present = []
    for event in EVENTS:
        groups = hooks.setdefault(event, [])
        require(isinstance(groups, list), "Invalid hook groups.")
        matches = []
        for item in groups:
            require(isinstance(item["hooks"], list), "Invalid hook list.")
            for handler in item["hooks"]:
                candidate = handler.get("command", "")
                if "usage_capture" in candidate or "--journal" in candidate or "codex_hooks.py" in candidate:
                    matches.append(item)
        require(not matches or matches == [group], "Inspect existing capture handlers before setup.")
        present.append(bool(matches))
    require(present[0] == present[1], "Repair the partial capture pair first.")
    if present[0]:
        return raw
    for event in EVENTS:
        hooks[event].append(group)
    return (json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode()


def settings(project, provider):
    require(project == project.resolve() and (project / ".git").is_dir()
            and not (project / ".git").is_symlink(), "Select an ordinary Git checkout without linked worktrees.")
    fields = git(project, "worktree", "list", "--porcelain", "-z").split(b"\0")
    require(sum(field.startswith(b"worktree ") for field in fields) == 1,
            "Inspect inherited capture in all linked worktrees before setup.")
    folder = project / ".codex"
    if os.path.lexists(folder):
        directory(folder)
    require(not git(project, "ls-files", "--", ".codex/hooks.json"),
            "Keep project capture settings outside version control.")
    config = folder / "config.toml"
    config_bytes = read(config) if os.path.lexists(config) else None
    if config_bytes is not None:
        doc = tomllib.loads(config_bytes.decode())
        require(not set(EVENTS).intersection(doc.get("hooks", {})), "Inspect inline capture handlers first.")
        require(doc.get("plugins", {}).get(provider + "@dvt", {}).get("enabled", True) is True,
                "The selected provider is disabled.")
    path = folder / "hooks.json"
    return path, read(path) if os.path.lexists(path) else None, config_bytes


def proposal(args):
    home = Path.home()
    require(Path(os.environ.get("CODEX_HOME", home / ".codex")) == home / ".codex",
            "Automatic setup requires the standard Codex home.")
    provider = HERE.parents[4].name
    store = home / STORE / provider
    project = args.project.absolute()
    state, files = installation(home, provider, revision(home), initial=True)
    inputs = settings(project, provider)
    path, raw, config_bytes = inputs
    launcher = store / SCRIPTS / PAIR[0]
    protected_tree(home, launcher.parent)
    require(launcher.resolve() == launcher and not store.is_relative_to(project))
    if os.path.lexists(launcher):
        require(read(launcher) == read(HERE), "Review the existing private launcher before replacing it.")
    journal, traces = args.journal, args.trace_root
    directory(traces)
    require(journal.name and journal.is_absolute() and journal.resolve() == journal
            and not journal.is_relative_to(project)
            and not journal.is_relative_to(traces) and not journal.is_relative_to(home / STORE),
            "Choose a canonical private journal outside Git, traces and hook storage.")
    # The observer creates absent private directories on first use. Verify the
    # existing ancestor now, including every intermediate directory below home.
    if journal.is_relative_to(home):
        protected_tree(home, journal.parent)
    else:
        directory(next(parent for parent in journal.parents if os.path.lexists(parent)))
    if journal.parent.exists():
        require(not journal.parent.stat().st_mode & 0o077, "Use a private journal directory.")
    if os.path.lexists(journal):
        info = journal.lstat()
        require(stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid()
                and not info.st_mode & 0o077, "Use an owner-only journal.")
    command = shlex.join([sys.executable, *FLAGS, str(launcher), "hook", "--harness", "codex",
                          "--journal", str(journal), "--trace-root", str(traces)])
    after = merge(raw, command)
    result = dict(settings=str(path), source=SOURCE, provider=provider, revision=state["revision"],
                  version=state["version"], events=EVENTS, command=command, changed=after != raw,
                  launcher=str(launcher), active=str(store / "active.json"), journal=str(journal),
                  trace_root=str(traces), automatic_updates=True, requires_client_review=True)
    sources = (raw, config_bytes, read(home / ".codex/config.toml"), read(HERE))
    hashes = [None if data is None else sha256(data).hexdigest() for data in sources]
    result["token"] = sha256(json.dumps([result, hashes], sort_keys=True).encode()).hexdigest()
    return result, store, inputs, after, state, files


def install(args):
    result, store, inputs, after, state, files = proposal(args)
    path, raw, _ = inputs
    if args.action == "preview":
        return result
    require(args.confirm_sources and args.approve == result["token"],
            "Review the current preview and confirm a single capture source.")
    directory(store, create=True)
    with locked(store):
        require(settings(path.parent.parent, store.name) == inputs, "Settings changed. Preview again.")
        launcher = store / SCRIPTS / PAIR[0]
        directory(launcher.parent, create=True)
        if os.path.lexists(launcher):
            require(read(launcher) == read(HERE), "Private launcher changed.")
        activate(Path.home(), store, state, files)
        if not launcher.exists():
            atomic(launcher, read(HERE))
        if raw != after:
            directory(path.parent, create=True)
            require(settings(path.parent.parent, store.name) == inputs, "Settings changed. Preview again.")
            atomic(path, after)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("preview", "apply"))
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--journal", type=Path, required=True)
    parser.add_argument("--trace-root", type=Path, required=True)
    parser.add_argument("--approve")
    parser.add_argument("--confirm-sources", action="store_true",
                        help="confirm that effective hooks and controllers have been inspected with the owner")
    args = parser.parse_args()
    print(json.dumps(install(args), indent=2))


if __name__ == "__main__":
    os.umask(0o077)
    try:
        if HERE.name == PAIR[0]:
            dispatch()
        else:
            main()
    except (FAILURES + (IndexError,)) as error:
        if HERE.name == PAIR[0]:
            print("Codex usage hook unavailable. Inspect the private installation.", file=sys.stderr)
        elif isinstance(error, ValueError) and type(error) is ValueError:
            print(error, file=sys.stderr)
        else:
            print("Cannot verify Codex usage hook setup. Review the installation and settings.", file=sys.stderr)
        raise SystemExit(1)
