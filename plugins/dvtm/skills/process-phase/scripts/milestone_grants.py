"""Private, installed-only milestone grants. No action, signing or automatic bootstrap.

Start this helper with a trusted absolute Python 3.11+ and -I -S -B. The account,
runtime, installation and initial pins must be authenticated independently. Only
prepare and inspect produce private output. See the milestone guide for setup.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import secrets
import stat
import subprocess
import sys
import time


LIMIT = 1 << 20
STATE_LIMIT = 4 * LIMIT
MAX_INT = (1 << 63) - 1
REFUSAL = "milestone grant refused"
NAMESPACE = "dev-tools-milestone-grant"
ACTIONS = {
    "capture": "source data",
    "setup": "source data commands",
    "controller": "source data commands budget",
    "review": "reviewer data budget",
    "commit": "branch commit_scope",
}
ROUTER = "skills/workflow-routing/scripts/setup.py"
MANIFEST = ".claude-plugin/plugin.json"
ENTRIES = {f"skills/{entry}/scripts/milestone_grants.py"
           for entry in ("process-milestone-phase", "process-phase")}
COUNTERS = ("calls", "micro_usd")
CLOSED = {"once", "never", "local-only"}
EMERGENCY = b"revoked\n"


def require(condition):
    if not condition:
        raise ValueError(REFUSAL)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs))
    return result


def decode(raw, limit=LIMIT, *, exact=True):
    require(type(raw) is bytes and len(raw) <= limit)
    value = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    require(type(value) is dict and (not exact or canonical(value) == raw))
    return value


def fields(value, keys):
    require(type(value) is dict and value.keys() == set(keys.split()))


def number(value, minimum=0, maximum=MAX_INT):
    require(type(value) is int and minimum <= value <= maximum)


def version(value):
    number(value["version"], 1, 1)


def hex_id(value):
    require(type(value) is str and re.fullmatch("[a-f0-9]{64}", value))


def text(value, limit=256):
    require(type(value) is str and 0 < len(value) <= limit and value.isprintable()
            and value == value.strip() and not set("*?[]\\").intersection(value))
    return value


def name(value):
    require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_./:@+-]*", text(value)))


def scope(value):
    require(re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,127}", text(value)))


def items(values, *, empty=False, distinct=True):
    require(type(values) is list and int(not empty) <= len(values) <= 128)
    if distinct:
        require(len({canonical(value) for value in values}) == len(values))
    return values


def denials(values):
    require(all(value in ACTIONS for value in items(values, empty=True)))
    return set(values)


def path_value(value, *, relative=False):
    path = Path(text(value, 4096))
    require(path.is_absolute() != relative and path.anchor != "//" and path.parts
            and ".." not in path.parts and str(path) == value and path != Path("/"))
    if relative:
        require(all(part.casefold() != ".git" for part in path.parts))
    return path


def identity(value):
    fields(value, "path device inode")
    number(value["device"], maximum=2**64 - 1)
    number(value["inode"], 1, 2**64 - 1)
    return path_value(value["path"])


def tree_map(values):
    trees = {}
    admins = set()
    for tree in items(values):
        fields(tree, "root admin refs")
        root, admin = identity(tree["root"]), identity(tree["admin"])
        require(root not in trees and admin not in admins)
        trees[root] = tree
        admins.add(admin)
        for ref in items(tree["refs"]):
            require(re.fullmatch(r"refs/heads/[A-Za-z0-9][A-Za-z0-9_./-]*", text(ref))
                    and ref.casefold() not in ("refs/heads/main", "refs/heads/master", "refs/heads/head")
                    and ".." not in ref and not ref.endswith(".")
                    and all(part and not part.startswith(".") and not part.endswith(".lock")
                            for part in ref.split("/")))
    return trees


def executable(value):
    fields(value, "path sha256")
    hex_id(value["sha256"])
    return path_value(value["path"])


def counts(value):
    fields(value, "calls micro_usd")
    for key in COUNTERS:
        number(value[key])


def validate_terms(terms):
    """Validate every alternative, including those unrelated to the current request."""
    fields(terms, "client worktrees expires actions")
    require(terms["client"] in ("codex", "claude"))
    number(terms["expires"], 1, 253402300799)
    trees = tree_map(terms["worktrees"])
    refs = {ref for tree in trees.values() for ref in tree["refs"]}
    actions = terms["actions"]
    require(type(actions) is dict and actions and actions.keys() <= ACTIONS.keys())
    ceiling = None
    for action, rows in actions.items():
        for row in items(rows):
            fields(row, ACTIONS[action])
            if "source" in row:
                fields(row["source"], "kind executable")
                name(row["source"]["kind"])
                executable(row["source"]["executable"])
            if "data" in row:
                data = row["data"]
                fields(data, "read send private_paths retention_days")
                number(data["retention_days"], 0, 36500)
                for label in items(data["read"]) + items(data["send"], empty=True):
                    name(label)
                require(set(data["send"]) <= set(data["read"]))
                for value in items(data["private_paths"], empty=True):
                    path_value(value)
            if "commands" in row:
                for command in items(row["commands"]):
                    fields(command, "executable argv")
                    executable(command["executable"])
                    for arg in items(command["argv"], empty=True, distinct=False):
                        text(arg, 4096)
            if "reviewer" in row:
                reviewer = row["reviewer"]
                fields(reviewer, "route recipient model effort subjects")
                for key in ("route", "recipient", "model", "effort"):
                    name(reviewer[key])
                for subject in items(reviewer["subjects"]):
                    name(subject)
            if "commit_scope" in row:
                commit = row["commit_scope"]
                fields(commit, "operation paths")
                require(row["branch"] in refs and commit["operation"] == "commit")
                for value in items(commit["paths"]):
                    require(not value.startswith((":", "-")))
                    path_value(value, relative=True)
            if "budget" in row:
                budget = row["budget"]
                fields(budget, "milestone cumulative")
                for level in budget.values():
                    counts(level)
                require(all(budget["milestone"][k] <= budget["cumulative"][k] for k in COUNTERS))
                require(ceiling is None or budget == ceiling)
                ceiling = budget
    return ceiling


# Trust is rooted in protected ancestors. No path supplied by a project is an
# executable or a store location. Reject links before opening even a read-only file.
def safe_mode(info, *, private=False, directory=False):
    require(info.st_uid == os.getuid() or (not private and info.st_uid == 0))
    require(not info.st_mode & (0o077 if private else 0o022))
    require(stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode))
    if not directory:
        require(info.st_nlink == 1 or (not private and info.st_uid == 0))


def directory(path, *, private=False):
    require(path.is_absolute() and ".." not in path.parts and path.resolve(strict=True) == path)
    for parent in path.parents:
        info = parent.lstat()
        if info.st_uid == 0 and info.st_mode & stat.S_ISVTX and stat.S_ISDIR(info.st_mode):
            continue  # A system sticky temp directory may hold an owner-only subtree.
        safe_mode(info, directory=True)
    info = path.lstat()
    safe_mode(info, directory=True, private=private)
    return info


def exists(path):
    try:
        path.lstat()
        return True
    except FileNotFoundError:
        return False


def outside_git(path):
    for parent in (path, *path.parents):
        require(parent.name.casefold() != ".git" and not exists(parent / ".git")
                and not (exists(parent / "HEAD") and
                         (exists(parent / "objects") or exists(parent / "commondir"))))


def separate(path, roots):
    for root in roots:
        require(not path.is_relative_to(root) and not root.is_relative_to(path))


@contextlib.contextmanager
def reader(path, *, private=False, checked_parent=False):
    if not checked_parent:
        directory(path.parent)
    before = path.lstat()
    safe_mode(before, private=private)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        info = os.fstat(fd)
        safe_mode(info, private=private)
        require(os.path.samestat(before, info))
        yield stream
        after = os.fstat(fd)
        require(info.st_ctime_ns == after.st_ctime_ns and os.path.samestat(info, path.lstat()))


def read(path, limit=LIMIT, *, private=False):
    with reader(path, private=private) as stream:
        raw = stream.read(limit + 1)
        require(len(raw) <= limit)
        return raw


def pinned_binary(pin, forbidden):
    path = executable(pin)
    separate(path, forbidden)
    outside_git(path.parent)
    with reader(path) as stream:
        require(os.access(path, os.X_OK) and not os.fstat(stream.fileno()).st_mode & 0o6000)
        require(hashlib.file_digest(stream, "sha256").hexdigest() == pin["sha256"])
    return str(path)


def cache_marker(path):
    """Only plain, non-executable, empty or timestamp files can be transient."""
    with reader(path, checked_parent=True) as stream:
        info = os.fstat(stream.fileno())
        require(info.st_nlink == 1 and not info.st_mode & 0o7111)
        require(re.fullmatch(rb"(?:[0-9]{1,16}|[0-9]{4}-[0-9]{2}-[0-9]{2}T"
                             rb"[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,9})?Z)?\n?", stream.read(64)))


def installation_payload(root, expected=None):
    """Use the same narrow cache exclusions for provisioning and verification."""
    directory(root)
    outside_git(root)
    payload = {}

    def visit(parent):
        for path in parent.iterdir():
            # Never adopt compiled Python, even under a pre-existing pin or on
            # a case-insensitive volume. Empty cache directories count too.
            name = path.name.casefold()
            require(name != "__pycache__" and not name.endswith((".pyc", ".pyo")))
            info = path.lstat()
            if path == root / ".in_use":
                safe_mode(info, directory=True)
                for marker in path.iterdir():
                    require(re.fullmatch("[1-9][0-9]{0,9}", marker.name))
                    cache_marker(marker)
            elif path == root / ".orphaned_at":
                cache_marker(path)
            elif stat.S_ISDIR(info.st_mode):
                safe_mode(info, directory=True)
                visit(path)
            else:
                key = path.relative_to(root).as_posix()
                require((expected is None or key in expected) and info.st_nlink == 1)
                with reader(path, checked_parent=True) as stream:
                    payload[key] = hashlib.file_digest(stream, "sha256").hexdigest()

    visit(root)
    return payload


def installation(pin, provider, forbidden):
    """Authenticate the complete installation before loading its resolver."""
    fields(pin, "root payload")
    root = path_value(pin["root"])
    separate(root, forbidden)
    script = Path(__file__)
    require(script.is_absolute() and script.relative_to(root).as_posix() in ENTRIES)
    payload = pin["payload"]
    required = ENTRIES | {MANIFEST, ROUTER, "skills/workflow-routing/scripts/hook_setup.py", "bin/dvt-python"}
    require(type(payload) is dict and required <= payload.keys() and len(payload) <= 4096)
    require(len({payload[path] for path in ENTRIES}) == 1)
    require(installation_payload(root, payload) == payload)
    manifest = decode(read(root / MANIFEST), exact=False)
    require(manifest["name"] == provider and re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"])
            and manifest["repository"] == "https://github.com/vasiloglou/dev-tools")
    return root


def run(argv, data=b"", *, reject=False):
    # No Git discovery in the caller's cwd, agent socket, forwarded configuration,
    # executable overrides, Python paths or shell. Children never receive a tty.
    env = dict(PATH="/usr/bin:/bin", LC_ALL="C", HOME="/dev/null", GIT_CONFIG_NOSYSTEM="1",
               GIT_CONFIG_GLOBAL="/dev/null", GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0")
    done = subprocess.run(argv, cwd="/", env=env, input=data, capture_output=True, timeout=10)
    require(done.returncode > 0 if reject else done.returncode == 0)
    return done.stdout


def live_identity(pin):
    path = identity(pin)
    info = directory(path)
    require(info.st_uid == os.getuid() and (info.st_dev, info.st_ino) == (pin["device"], pin["inode"]))
    return path


def git_config(git, common):
    """Feed bytes to Git's parser. Never execute Git in or against the checkout."""
    require(not exists(common / "commondir") and not exists(common / "config.worktree"))
    directory(common / "objects")
    directory(common / "refs")
    read(common / "HEAD", 4096)
    config = read(common / "config")
    parse = [git, "config", "--no-includes", "--null", "--file", "-"]
    raw = run([*parse, "--list"], config)
    seen = set()
    for entry in raw.split(b"\0"):
        key, _, value = entry.partition(b"\n")
        key = key.lower()
        require(not key.startswith((b"include.", b"includeif.", b"extensions."))
                and key != b"core.worktree")
        if key in (b"core.bare", b"core.repositoryformatversion"):
            require(key not in seen)
            seen.add(key)
        if key == b"core.repositoryformatversion":
            require(value == b"0")
    if b"core.bare" in seen:
        # Git distinguishes explicit empty (false) from an implicit switch (true).
        require(run([*parse, "--type=bool", "--get-all", "core.bare"], config) == b"false\0")


def membership(tree, common):
    root = live_identity(tree["root"])
    admin = live_identity(tree["admin"])
    if admin == common:
        require(root / ".git" == common)
    else:
        require(admin.parent == common / "worktrees")
        require(read(root / ".git") == b"gitdir: " + os.fsencode(admin) + b"\n")
        require(read(admin / "gitdir") == os.fsencode(root / ".git") + b"\n")
        require(read(admin / "commondir") in (b"../..\n", os.fsencode(common) + b"\n"))
    require(not exists(admin / "config.worktree"))
    return admin


def attached(git, common, admin, approved):
    """Support the files ref backend. A symbolic but unborn branch is insufficient."""
    head = read(admin / "HEAD", 4096)
    ref, = [r for r in approved if head == f"ref: {r}\n".encode()]
    run([git, "check-ref-format", ref])
    loose = common / ref
    if exists(loose):
        oid = read(loose, 128).removesuffix(b"\n")
    else:
        packed = read(common / "packed-refs")
        oid, = [line[:40] for line in packed.splitlines() if line[40:] == b" " + ref.encode()]
    require(re.fullmatch(b"[0-9a-f]{40}", oid) and int(oid, 16) != 0)
    return ref


def local_denials(root):
    policy = root / ".devtools/milestone-grants.json"
    require(policy.resolve() == policy)
    if not exists(policy):
        return set()
    local = decode(read(policy), exact=False)
    fields(local, "version denied")
    version(local)
    return denials(local["denied"])


def route(router, plugin, provider, root, client):
    """Use only the pinned resolver's data reader. Do not invoke its setup CLI."""
    config = ".devtools/workflow-routing.json"
    for relative in (config, ".devtools/workflow-routing/hooks.json", ".devtools-receipt.json",
                     ".devtools.toml", ".codex/config.toml", ".claude/settings.json", ".claude/settings.local.json"):
        path = root / relative
        require(path.resolve() == path)
        if exists(path):
            read(path)  # Require bounded regular inputs even for optional settings.
    saved = decode(read(root / config), exact=False)
    require(saved["workflow"] == "milestone" and saved["delivery"][client] == "plugin"
            and saved["providers"][client] == provider)
    require(router["resolve_workflow"](root, plugin=plugin, harness=client, requested="milestone") == "milestone")


@contextlib.contextmanager
def temporary(parent, value):
    path = parent / (".pending-" + secrets.token_hex(32))
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(value)
            stream.flush()
            os.fsync(stream.fileno())
        yield path
    finally:
        path.unlink(missing_ok=True)


def signature_bytes(value):
    require(type(value) is str and len(value) <= 16384)
    require(re.fullmatch(r"-----BEGIN SSH SIGNATURE-----\n[A-Za-z0-9+/=\n]+\n-----END SSH SIGNATURE-----\n", value))
    return value.encode("ascii")


class Host:
    """Single independently provisioned account and clone, with no discovery fallback."""

    def __init__(self, state: Path, witness: Path):
        self.state = state
        self.witness = witness
        self.ready = state / "ready.json"
        # Owner-protected and backed up independently of *both* store directories.
        self.hold = state.parent / ".devtools-grant-hold"
        pins = decode(read(state / "host.json", private=True))
        fields(pins, "version principal signers_sha256 git verifier clone provider installation worktrees denied")
        version(pins)
        require(pins["provider"] in ("dvtm", "dvtp"))
        require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.@+-]{0,127}", pins["principal"]))
        hex_id(pins["signers_sha256"])
        executable(pins["git"])
        executable(pins["verifier"])
        self.denied = denials(pins["denied"])
        self.pins = pins
        self.common = identity(pins["clone"])
        require(self.common.name == ".git")
        self.trees = tree_map(pins["worktrees"])
        for root, tree in self.trees.items():
            admin = Path(tree["admin"]["path"])
            if root == self.common.parent:
                require(admin == self.common)
            else:
                require(admin.parent == self.common / "worktrees")
        self.private = (state, witness, self.hold)
        self.projects = {self.common.parent, *self.trees}
        for root in self.projects:
            separate(root, self.private)
            separate(root, self.projects - {root})
        self.plugin = installation(pins["installation"], pins["provider"], (*self.private, *self.projects))
        self.forbidden = (*self.private, *self.projects, self.plugin)
        self.binding = dict(clone=pins["clone"], provider=pins["provider"],
                            installation_sha256=digest(canonical(pins["installation"])),
                            authority_sha256=digest(canonical({k: pins[k] for k in
                                ("principal", "signers_sha256", "git", "verifier")})))

    def emergency(self, hold=None):
        """Keep any earlier intent and invalidate readiness independently of the hold."""
        try:
            publish(self.hold, EMERGENCY + (hold or b"").removeprefix(EMERGENCY))
        finally:
            self.ready.unlink(missing_ok=True)
            sync_dir(self.state)

    def signer(self):
        signers = self.state / "allowed_signers"
        raw = read(signers, private=True)
        require(digest(raw) == self.pins["signers_sha256"])
        # Exact, unique principals and plain keys only. Reject lists, patterns,
        # certificate authorities and options, even on another principal's row.
        principals = set()
        for line in raw.decode().splitlines():
            principal, algorithm, key, *_ = line.split()
            require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.@+-]{0,127}", principal)
                    and principal not in principals and algorithm == "ssh-ed25519"
                    and re.fullmatch(r"[A-Za-z0-9+/=]+", key))
            principals.add(principal)
        require(self.pins["principal"] in principals)
        return pinned_binary(self.pins["verifier"], self.forbidden), signers

    def verify(self, document, signature):
        verifier, signers = self.signer()
        with temporary(self.state, signature_bytes(signature)) as path:
            command = [verifier, "-Y", "verify", "-I", self.pins["principal"], "-f", str(signers),
                       "-n", NAMESPACE, "-s", str(path)]
            run(command, document)
            # A pinned program that silently succeeds on all input is unusable.
            run(command, document + b"\n", reject=True)

    def producers(self, terms):
        binaries = {}
        private_paths = set()
        for rows in terms["actions"].values():
            for row in rows:
                sources = [row["source"]] if "source" in row else []
                for source in sources + row.get("commands", []):
                    pin = source["executable"]
                    if pin["path"] not in binaries:
                        # A command may name the already verified installed launcher.
                        pinned_binary(pin, (*self.private, *self.projects))
                        binaries[pin["path"]] = pin
                    require(binaries[pin["path"]] == pin)
                private_paths.update(row.get("data", {}).get("private_paths", []))
        for value in private_paths:
            path = Path(value)
            separate(path, self.forbidden)
            directory(path.parent)
            info = path.lstat()
            is_dir = stat.S_ISDIR(info.st_mode)
            safe_mode(info, directory=is_dir, private=True)
            outside_git(path if is_dir else path.parent)

    def live(self, terms, repo=None, action=None):
        """Check all identities and sources, and the current tree's exact attached pair at use."""
        require(time.time() < terms["expires"] and action not in self.denied)
        trees = tree_map(terms["worktrees"])
        require(repo is None or (isinstance(repo, Path) and repo in trees))
        router = runpy.run_path(str(self.plugin / ROUTER))
        git = pinned_binary(self.pins["git"], self.forbidden)
        if sys.platform == "darwin":
            # The Xcode dispatcher can select a different tool without changing bytes.
            require(not os.path.samefile(git, "/usr/bin/git"))
        common = live_identity(self.pins["clone"])
        git_config(git, common)
        self.producers(terms)
        denied = self.denied | local_denials(common.parent)
        for root, tree in trees.items():
            allowed = self.trees[root]
            require(tree["root"] == allowed["root"] and tree["admin"] == allowed["admin"]
                    and set(tree["refs"]) <= set(allowed["refs"]))
            admin = membership(tree, common)
            route(router, self.plugin, self.pins["provider"], root, terms["client"])
            denied.update(local_denials(root))
            if repo == root:
                ref = attached(git, common, admin, tree["refs"])
                if action == "commit":
                    require(any(row["branch"] == ref for row in terms["actions"][action]))
        require(not denied.intersection(terms["actions"] if repo is None else {action}))


def proposal(raw):
    value = decode(raw)
    fields(value, "version lineage generation prior_revision operation challenge challenge_expires "
                  "clone provider installation_sha256 authority_sha256 host_sha256 prior_sha256 "
                  "uncertain restore terms")
    version(value)
    for key in ("lineage", "challenge", "installation_sha256", "authority_sha256", "host_sha256", "prior_sha256"):
        hex_id(value[key])
    number(value["generation"], 1)
    number(value["prior_revision"])
    identity(value["clone"])
    require(value["operation"] in ("initial", "amend", "recover") and value["provider"] in ("dvtm", "dvtp"))
    if value["operation"] != "recover":
        require((value["generation"] == 1) == (value["operation"] == "initial"))
    require(type(value["uncertain"]) is bool)
    if value["restore"] not in (None, "@repository"):
        scope(value["restore"])
    validate_terms(value["terms"])
    number(value["challenge_expires"], 1, value["terms"]["expires"])
    return value


def marker(row):
    fields(row, "choice denied")
    choice = row["choice"]
    require(choice in CLOSED | {"standing", "declined"})
    denied = denials(row["denied"])
    require((choice == "declined") == bool(denied))


def validate_ledger(state, host):
    """Check structure even for inspection, negative transitions and recovery."""
    keys = "version lineage revision generation grant revoked pending restrictions opt_out spent"
    number(state["revision"])
    fields(state, keys + (" clone uncertain" if state["revision"] else ""))
    version(state)
    hex_id(state["lineage"])
    number(state["generation"], 0, state["revision"])
    require(type(state["revoked"]) is bool and type(state["opt_out"]) is bool)
    if state["revision"]:
        identity(state["clone"])
        require(state["clone"] == host.pins["clone"] and type(state["uncertain"]) is bool)
    else:
        require(not state["revoked"] and not state["opt_out"] and state["pending"] is None
                and not state["restrictions"] and not state["spent"]["milestones"])
    restrictions = state["restrictions"]
    require(type(restrictions) is dict and len(restrictions) <= 4096)
    for milestone, row in restrictions.items():
        scope(milestone)
        marker(row)
    spent = state["spent"]
    fields(spent, "cumulative milestones")
    counts(spent["cumulative"])
    require(type(spent["milestones"]) is dict and spent["milestones"].keys() <= restrictions.keys())
    for balance in spent["milestones"].values():
        counts(balance)
    for key in COUNTERS:
        require(sum(row[key] for row in spent["milestones"].values()) == spent["cumulative"][key])
    pending = state["pending"]
    if pending is not None:
        fields(pending, "sha256 challenge operation expires prior_revision")
        hex_id(pending["sha256"])
        hex_id(pending["challenge"])
        number(pending["expires"], 1, 253402300799)
        number(pending["prior_revision"])
        require(pending["prior_revision"] == state["revision"] - 1 and pending["operation"] == operation(state))
    grant = state["grant"]
    if grant is None:
        require(state["generation"] == 0 and not spent["milestones"])
        return None
    fields(grant, "document signature")
    signature_bytes(grant["signature"])
    signed = proposal(grant["document"].encode())
    require(signed["clone"] == state["clone"] and signed["lineage"] == state["lineage"]
            and signed["generation"] == state["generation"] and signed["prior_revision"] + 2 <= state["revision"]
            and (state["revoked"] or signed["uncertain"] == state["uncertain"]))
    return signed


def operation(state):
    if state["revoked"]:
        return "recover"
    return "initial" if state["grant"] is None else "amend"


def remaining(state, terms):
    budget = validate_terms(terms) if terms else None

    def balance(level, spent):
        if not budget or state.get("uncertain"):
            return dict.fromkeys(COUNTERS, 0)
        return {key: max(0, budget[level][key] - spent.get(key, 0)) for key in COUNTERS}

    spent = state["spent"]
    return dict(cumulative=balance("cumulative", spent["cumulative"]),
                milestones={key: balance("milestone", spent["milestones"].get(key, {}))
                            for key in state["restrictions"]})


def sync_dir(path):
    fd = os.open(path, os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def publish(path, data):
    with temporary(path.parent, data) as pending:
        os.replace(pending, path)
        sync_dir(path.parent)


def head(raw, revision):
    return dict(version=1, revision=revision, sha256=digest(raw))


def close_scopes(state):
    """A missing decision may have applied to any scope or the entire clone."""
    state.update(revoked=True, pending=None, uncertain=True, opt_out=True)
    for row in state["restrictions"].values():
        row.update(choice="local-only", denied=[])


class Transaction:
    """Require a positive publication record as well as matching ledger and witness."""

    def __init__(self, host, recovery, hold, ready):
        self.host = host
        self.ledger = host.state / "ledger.json"
        self.witness = host.witness / "head.json"
        self.intent = host.witness / "publishing.json"
        raw = read(self.ledger, STATE_LIMIT, private=True)
        self.state = decode(raw, STATE_LIMIT)
        self.signed = validate_ledger(self.state, host)
        self.prior = head(raw, self.state["revision"])
        self.anchor = decode(read(self.witness, private=True))
        fields(self.anchor, "version revision sha256")
        version(self.anchor)
        number(self.anchor["revision"])
        hex_id(self.anchor["sha256"])
        publishing = exists(self.intent)
        if hold is None and not publishing and ready == canonical(self.prior):
            require(self.anchor == self.prior)
            return
        require(recovery)
        emergency = hold is not None and hold.startswith(EMERGENCY)
        if publishing:
            raw_intent = read(self.intent, private=True)
        if publishing and not (emergency and self.anchor == self.prior):
            require(hold is not None and hold.removeprefix(EMERGENCY) == raw_intent)
            intent = decode(raw_intent)
            fields(intent, "before after")
            for fingerprint in intent.values():
                hex_id(fingerprint)
            if intent["after"] == digest(canonical(self.prior)):
                # Both independent copies cover the new ledger, even if the
                # witness rename failed. All restrictive changes survived.
                require(self.anchor == self.prior or intent["before"] == digest(canonical(self.anchor)))
                if emergency or ready != raw_intent:
                    close_scopes(self.state)
                else:
                    self.state.update(revoked=True, uncertain=True, pending=None)
                return
            require(intent["before"] == digest(canonical(self.anchor)))
        # A matching *old* pair proves no more than a safe starting point for
        # recovery. Only a fresh signature can lift the resulting restrictions.
        require(self.anchor == self.prior)
        close_scopes(self.state)

    def save(self):
        state = self.state
        state["revision"] += 1
        state["clone"] = self.host.pins["clone"]
        state.setdefault("uncertain", False)
        validate_ledger(state, self.host)
        raw = canonical(state)
        require(len(raw) <= STATE_LIMIT)
        following = canonical(head(raw, state["revision"]))
        # Finish a corroborated rename, then retire the previous intent while
        # still held. A second fault cannot pair an old intent with a new hold.
        if self.anchor != self.prior:
            publish(self.witness, canonical(self.prior))
        if exists(self.intent):
            self.intent.unlink()
            sync_dir(self.host.witness)
        intent = canonical(dict(before=digest(canonical(self.prior)), after=digest(following)))
        # Invalidate the positive record before touching the independent hold.
        # Only a durable new ledger and head can make this revision ready.
        try:
            publish(self.host.ready, intent)
        except OSError:
            self.host.emergency()
            raise
        publish(self.host.hold, intent)
        publish(self.intent, intent)
        publish(self.ledger, raw)
        publish(self.witness, following)
        try:
            self.intent.unlink()
            sync_dir(self.host.witness)
            self.host.hold.unlink()
            sync_dir(self.host.hold.parent)
            publish(self.host.ready, following)
        except OSError:
            # Neither failed cleanup nor an ambiguous final rename is success.
            self.host.emergency()
            raise

    def proof(self):
        require(self.signed and all(self.signed[key] == value for key, value in self.host.binding.items()))
        grant = self.state["grant"]
        self.host.verify(grant["document"].encode(), grant["signature"])
        return self.signed["terms"]


@contextlib.contextmanager
def locked(mode="read"):
    """Resolve no host paths at import time. Filter all boundary failures here."""
    try:
        require(os.name == "posix" and sys.version_info >= (3, 11) and sys.flags.isolated
                and sys.flags.no_site and sys.flags.dont_write_bytecode and os.getuid() == os.geteuid())
        import fcntl
        import pwd

        home = path_value(pwd.getpwuid(os.getuid()).pw_dir)
        require(directory(home).st_uid == os.getuid())
        state, witness = home / ".devtools-grants", home / ".devtools-grant-witness"
        info = directory(state, private=True)
        outside_git(state)
        fd = os.open(state, os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            require(os.path.samestat(info, os.fstat(fd)) and os.path.samestat(info, state.lstat()))
            host = Host(state, witness)
            hold = read(host.hold, private=True) if exists(host.hold) else None
            ready = read(host.ready, private=True) if exists(host.ready) else None
            if mode == "inspect" and (hold is not None or ready is None):
                yield None
                return
            try:
                require(not os.path.samestat(info, directory(witness, private=True)))
                outside_git(witness)
                tx = Transaction(host, mode in ("recover", "revoke"), hold, ready)
            except (ValueError, OSError, KeyError, TypeError, AttributeError, RecursionError):
                # Only verified roots and an authenticated installation reach
                # here. Never copy suspect fields into a response or new ledger.
                if mode in ("revoke", "restrict"):
                    host.emergency(hold)
                if mode != "revoke":
                    raise
                tx = None
            yield tx
        finally:
            os.close(fd)
    except Exception:
        raise ValueError(REFUSAL) from None


def pending_for(document, signed):
    return dict(sha256=digest(document), challenge=signed["challenge"], operation=signed["operation"],
                expires=signed["challenge_expires"], prior_revision=signed["prior_revision"])


class GrantStore:
    """Owner administration and internal read-only eligibility. No effect is dispatched."""

    def prepare(self, terms: dict, *, recovery: bool = False, restore: str | None = None) -> bytes:
        with locked("recover" if recovery else "read") as tx:
            state, host = tx.state, tx.host
            require(recovery is state["revoked"])
            if restore == "@repository":
                require(state["opt_out"])
            elif restore is not None:
                scope(restore)
                require(not state["opt_out"] and (restore in state["restrictions"] or state.get("uncertain")))
            validate_terms(terms)
            host.signer()
            host.live(terms)
            signed = dict(version=1, **host.binding, lineage=state["lineage"], generation=state["generation"] + 1,
                          operation=operation(state), prior_revision=state["revision"], prior_sha256=tx.prior["sha256"],
                          host_sha256=digest(canonical(host.pins)), uncertain=state.get("uncertain", False),
                          challenge=secrets.token_hex(32), challenge_expires=min(int(time.time()) + 600, terms["expires"]),
                          restore=restore, terms=terms)
            document = canonical(signed)
            proposal(document)
            state["pending"] = pending_for(document, signed)
            tx.save()
            return document

    def apply(self, document: bytes, signature: bytes) -> None:
        with locked() as tx:
            state, host = tx.state, tx.host
            signed = proposal(document)
            require(state["pending"] == pending_for(document, signed)
                    and signed["lineage"] == state["lineage"] and signed["generation"] == state["generation"] + 1
                    and signed["host_sha256"] == digest(canonical(host.pins))
                    and all(signed[key] == value for key, value in host.binding.items())
                    and signed["uncertain"] == state["uncertain"] and time.time() < signed["challenge_expires"])
            proof = signature.decode("ascii")
            host.verify(document, proof)
            host.live(signed["terms"])
            require(time.time() < signed["challenge_expires"])
            state.update(generation=signed["generation"], pending=None, revoked=False,
                         grant=dict(document=document.decode(), signature=proof))
            restore = signed["restore"]
            if restore == "@repository":
                state["opt_out"] = False
            elif restore is not None:
                state["restrictions"][restore] = dict(choice="standing", denied=[])
            tx.save()

    def inspect(self) -> dict:
        with locked("inspect") as tx:
            if tx is None:
                return dict(active=False, revoked=True, uncertain=True, held=True)
            state = tx.state
            terms = tx.signed["terms"] if tx.signed else None
            active = False
            if terms and not state["revoked"] and not state["opt_out"]:
                try:
                    tx.proof()
                    active = time.time() < terms["expires"]
                except (OSError, ValueError, subprocess.SubprocessError):
                    pass
            return dict(active=active, terms=terms, remaining=remaining(state, terms),
                        principal=tx.host.pins["principal"], provider=tx.host.pins["provider"],
                        clone=tx.host.pins["clone"], pending=state["pending"],
                        expires=terms["expires"] if terms else None, denied=sorted(tx.host.denied),
                        **{key: state.get(key, False) for key in ("generation", "revision", "revoked", "opt_out",
                                                               "restrictions", "spent", "uncertain")})

    def revoke(self, *, uncertain: bool = False) -> None:
        with locked("revoke") as tx:
            if tx is None:
                return  # The independent emergency denial is durable.
            tx.state.update(revoked=True, pending=None)
            if uncertain:
                close_scopes(tx.state)
            tx.save()

    def restrict(self, milestone: str, choice: str, denied: tuple[str, ...] = ()) -> None:
        """Trusted intake binds the delegation and stable scope. Resume only calls check."""
        with locked("read" if choice == "standing" else "restrict") as tx:
            scope(milestone)
            require(type(denied) is tuple)
            row = dict(choice=choice, denied=list(denied))
            marker(row)
            state = tx.state
            old = state["restrictions"].get(milestone)
            if choice == "standing":
                require(old is None and not state["opt_out"] and not state["revoked"] and not state.get("uncertain"))
                require(time.time() < tx.proof()["expires"])
            elif choice == "declined":
                if old:
                    require(old["choice"] not in CLOSED)
                    row["denied"] = sorted(set(denied).union(old["denied"]))
                elif state.get("uncertain"):
                    # A partial decline would implicitly open the other actions
                    # on a scope whose first restrictive marker may be missing.
                    row = dict(choice="local-only", denied=[])
            elif choice == "never":
                state["opt_out"] = True
            elif old and old["choice"] in CLOSED:
                require(choice == old["choice"] or choice == "local-only")
            state["restrictions"][milestone] = row
            state["pending"] = None
            tx.save()

    def check(self, *, repo: Path, client: str, milestone: str, action: str) -> dict:
        """Return private terms for comparison only. The caller must recheck at each effect."""
        with locked() as tx:
            scope(milestone)
            state = tx.state
            row = state["restrictions"][milestone]
            require(not state["revoked"] and not state["opt_out"] and row["choice"] not in CLOSED
                    and action in ACTIONS and action not in row["denied"])
            terms = tx.proof()
            require(terms["client"] == client and action in terms["actions"] and isinstance(repo, Path))
            tx.host.live(terms, repo, action)
            if action in ("controller", "review"):
                balances = remaining(state, terms)
                require(all(balances["cumulative"].values()) and all(balances["milestones"][milestone].values()))
            require(time.time() < terms["expires"])
            return terms


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    try:
        store = GrantStore()
        if args == ["--help"]:
            print("usage: milestone_grants.py prepare [--recovery] [--restore SCOPE] | apply | inspect | revoke [--uncertain]")
            print("Private owner commands. Read canonical terms or a document/signature object on stdin.")
        elif args == ["inspect"]:
            sys.stdout.buffer.write(canonical(store.inspect()))
        elif args in (["revoke"], ["revoke", "--uncertain"]):
            store.revoke(uncertain=len(args) == 2)
        elif args == ["apply"]:
            request = decode(sys.stdin.buffer.read(STATE_LIMIT + 1), STATE_LIMIT)
            fields(request, "document signature")
            require(request["document"] and request["signature"])
            store.apply(request["document"].encode(), request["signature"].encode())
        elif args[:1] == ["prepare"]:
            recovery = args[1:2] == ["--recovery"]
            extra = args[2 if recovery else 1:]
            require(not extra or (len(extra) == 2 and extra[0] == "--restore"))
            terms = decode(sys.stdin.buffer.read(LIMIT + 1))
            sys.stdout.buffer.write(store.prepare(terms, recovery=recovery, restore=extra[1] if extra else None))
        else:
            raise ValueError(REFUSAL)
        return 0
    except Exception:
        print(REFUSAL, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
