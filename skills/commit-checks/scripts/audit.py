#!/usr/bin/env python3
"""Read-only audit of explicitly admitted worktrees with an independent inspector."""

import argparse
from contextlib import redirect_stdout, redirect_stderr
from datetime import datetime, timezone
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import re
import runpy
import shlex
import stat
import subprocess
import sys


PACKAGE = Path(__file__).resolve().parents[3]
INSTALL = "skills/commit-checks/scripts/install.py"
INDEX = "skills/components/scripts/components_index.py"
CODERS = "skills/coders/scripts/coders_tool.py"
READERS = (INSTALL, INDEX, CODERS, "skills/commit-checks/scripts/check.py",
           "skills/workflow-routing/scripts/setup.py", "skills/workflow-routing/scripts/hook_setup.py")
CLIENTS = ("codex", "claude")
FEATURES = ("index", "graph", "ownership", "hook", "project_rules", "reachability",
            "capture", "attribution", "comparison")
COUNTERS = {"fresh_input", "cache_read", "cache_write", "output", "reasoning_output"}
PRIVATE = {".git", ".claude", ".codex", ".credentials", ".git-credentials", ".gitconfig",
           ".ssh", ".aws", ".env", "coders.local.toml", "journal.json", "sessions", "transcripts"}
ERRORS = (ValueError, TypeError, KeyError, AttributeError, IndexError, OSError, RuntimeError,
          OverflowError, subprocess.SubprocessError)


def require(condition):
    if not condition:
        raise ValueError("invalid audit evidence")


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs))
    return result


def fields(obj, required, optional=()):
    require(isinstance(obj, dict) and set(required) <= obj.keys() <= set(required) | set(optional))


def label(value):
    require(isinstance(value, str) and value.strip() and value.isprintable())
    return value


def interval(bounds):
    require(isinstance(bounds, list) and len(bounds) == 2)
    for stamp in bounds:
        require(isinstance(stamp, str) and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", stamp))
        datetime.fromisoformat(stamp)
    require(bounds[0] < bounds[1])
    return tuple(bounds)


def evidence_key(item):
    digest = item["sha256"]
    require(isinstance(digest, str) and re.fullmatch("[a-f0-9]{64}", digest))
    return label(item["source"]), interval(item["interval"]), digest


def assess(manifest, receipts):
    """Every source must cover the entire window once, independently of receipt order."""
    fields(manifest, ("window", "inputs"), ("confirmed_empty", "consent"))
    inputs = manifest["inputs"]
    require(isinstance(inputs, list) and isinstance(receipts, list))
    for key in ("consent", "confirmed_empty"):
        require(type(manifest.get(key, False)) is bool)
    for item in inputs:
        fields(item, ("source", "interval", "sha256"))
    for item in receipts:
        fields(item, ("source", "interval", "sha256"), ("complete", "counters"))
        fields(item.get("counters", {}), (), COUNTERS)
    # Validate the supplied envelope even when no replay is authorized.
    start, end = interval(manifest["window"])
    expected = [evidence_key(item) for item in inputs]
    keys = [evidence_key(item) for item in receipts]
    result = dict(status="unassessed", window=None, gaps=[], history="unknown")
    if not manifest.get("consent"):
        return result
    result.update(status="partial", window=[start, end])
    if not inputs:
        if not receipts and manifest.get("confirmed_empty"):
            result["status"] = "unavailable"
        else:
            result["gaps"] = [[start, end]]
        return result

    accepted = set()
    exact = not manifest.get("confirmed_empty") and len(inputs) == len(receipts)
    for key, item in zip(keys, receipts, strict=True):
        counters = item.get("counters", {})
        if (item.get("complete") is True and counters.keys() == COUNTERS
                and all(type(v) is int and v >= 0 for v in counters.values())
                and counters["reasoning_output"] <= counters["output"] and key not in accepted):
            accepted.add(key)
        else:
            exact = False
    gaps = set()
    positions = {}
    for key in sorted(expected):
        source, (left, right), _ = key
        cursor = positions.get(source, start)
        if left != cursor or right > end:
            exact = False
        if cursor < min(left, end):
            gaps.add((cursor, min(left, end)))
        if key not in accepted and max(left, start) < min(right, end):
            gaps.add((max(left, start), min(right, end)))
        positions[source] = max(cursor, right)
    gaps.update((cursor, end) for cursor in positions.values() if cursor < end)
    result["gaps"] = [list(pair) for pair in sorted(gaps)]
    if exact and not gaps and set(expected) == accepted:
        result["status"] = "replayed"
    return result


def recovery(manifest, receipts) -> str:
    return assess(manifest, receipts)["status"]


def checked(base, relative, *, directory=False, optional=False):
    """Do not follow a link even in a parent of a missing leaf."""
    name = Path(relative)
    require(name.parts and not name.is_absolute() and ".." not in name.parts)
    current = base
    for part in name.parts:
        current /= part
        try:
            mode = current.lstat().st_mode
        except FileNotFoundError:
            if optional:
                return None
            raise
        if directory or current != base / name:
            require(stat.S_ISDIR(mode))
        else:
            require(stat.S_ISREG(mode) or (directory is None and stat.S_ISDIR(mode)))
    return current


def absolute(name, directory=True):
    path = Path(label(str(name)))
    require(path.is_absolute() and path.anchor == "/" and ".." not in path.parts)
    return checked(Path("/"), path.relative_to("/"), directory=directory)


def document(path):
    require(path.stat().st_size <= 8 * 1024 * 1024)
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def inspector_identity(package):
    manifest = document(checked(package, ".claude-plugin/plugin.json"))
    require(manifest["name"] in ("dvtm", "dvtp") and re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]))
    # A caller can select a compatible archived package. A manifest alone
    # cannot authorize a different executable or a redirected sibling reader.
    digests = {}
    for name in READERS:
        data = checked(package, name).read_bytes()
        require(data == checked(PACKAGE, name).read_bytes())
        digests[name] = sha256(data).hexdigest()
    for name in ("hooks/pre-commit", "hooks/dvt-python"):
        checked(package, "skills/commit-checks/" + name)
    return dict(provider=manifest["name"], version=manifest["version"], install_sha256=digests[INSTALL])


def environment():
    env = dict(PATH=os.defpath, LC_ALL="C", HOME=os.devnull, XDG_CACHE_HOME=os.devnull,
               GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_OPTIONAL_LOCKS="0",
               GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1", GIT_ALLOW_PROTOCOL="",
               GIT_TERMINAL_PROMPT="0", GIT_LITERAL_PATHSPECS="1", GIT_ATTR_NOSYSTEM="1",
               GIT_PAGER="cat", GIT_CEILING_DIRECTORIES="/")
    # Supplemental readers have no use for hooks. The passive inspector has
    # its own isolated Git environment to observe the actual local binding.
    overrides = {"core.fsmonitor": "false", "core.hooksPath": os.devnull, "credential.helper": "",
                 "maintenance.auto": "false", "gc.auto": "0", "log.showSignature": "false",
                 "core.attributesFile": os.devnull, "core.excludesFile": os.devnull}
    env["GIT_CONFIG_COUNT"] = str(len(overrides))
    for i, (name, value) in enumerate(overrides.items()):
        env[f"GIT_CONFIG_KEY_{i}"] = name
        env[f"GIT_CONFIG_VALUE_{i}"] = value
    return env


def git(root, *args):
    process = subprocess.run(["git", "--no-pager", *args], cwd=root, env=environment(),
                             capture_output=True, stdin=subprocess.DEVNULL, timeout=15)
    require(process.returncode == 0)
    return os.fsdecode(process.stdout).removesuffix("\n")


def check_config(path):
    # Parse a named file before any repository discovery, never chasing includes.
    raw = git("/", "config", "--no-includes", "--file", path, "--null", "--name-only", "--list")
    for entry in raw.split("\0"):
        key = entry.lower()
        require(not key.startswith(("include.", "includeif.", "filter.", "mailmap.", "trailer.",
                                    "gpg.", "blame.", "submodule.", "diff.driver.")))
        require(key not in {"core.worktree", "core.alternaterefscommand", "core.attributesfile",
                            "core.excludesfile", "core.gitproxy", "core.sshcommand", "core.pager",
                            "extensions.partialclone", "extensions.refstorage", "log.mailmap"})
        require(not key.endswith((".textconv", ".command", ".promisor", ".partialclonefilter")))


def git_pointer(base, value):
    """Git writes relative pointers with leading parents from the containing directory."""
    path = Path(label(value))
    parts = path.parts
    while parts and parts[0] == "..":
        require(base != base.parent)
        base, parts = base.parent, parts[1:]
    require(parts and ".." not in parts)
    return base.joinpath(*parts)


def metadata(root, *, with_head=False):
    """Accept an ordinary .git or the reciprocal worktree layout made by Git."""
    entry = root / ".git"
    if stat.S_ISDIR(entry.lstat().st_mode):
        common = local = entry
    else:
        line = checked(root, ".git").read_text().removesuffix("\n")
        require(line.startswith("gitdir: "))
        local = git_pointer(root, line[8:])
        common = local.parent.parent
        require(local.parent.name == "worktrees" and common != root)
        require(not PRIVATE.intersection(p.casefold() for p in common.parent.parts))
        require(common.name == ".git" or common.name.casefold() not in PRIVATE)
        require(local.name.casefold() not in PRIVATE)
        absolute(local)
        backlink = checked(local, "gitdir").read_text().removesuffix("\n")
        require(git_pointer(local, backlink) == entry)
        require(checked(local, "commondir").read_text().removesuffix("\n") == "../..")
        if common.name != ".git":
            config = checked(common, "config")
            require(git("/", "config", "--no-includes", "--file", config, "--bool", "core.bare") == "true")
    require(checked(common, "commondir", optional=True) is None)
    for folder in {local, common}:
        head = checked(folder, "HEAD").read_text().removesuffix("\n")
        require(re.fullmatch(r"ref: refs/heads/[^\s]+|[0-9a-f]{40,64}", head) and ".." not in head)
        for name in ("config", "config.worktree"):
            config = checked(folder, name, optional=True)
            if config:
                check_config(config)
        for name in ("packed-refs", "shallow", "index", "info/attributes", "info/grafts"):
            checked(folder, name, optional=True)
    for name in ("objects/info/alternates", "objects/info/http-alternates"):
        require(checked(common, name, optional=True) is None)
    for folder in {common / "objects", common / "refs", local / "refs"}:
        if folder == local / "refs" and local != common and not checked(local, "refs", directory=True, optional=True):
            continue
        checked(folder.parent, folder.name, directory=True)
        for parent, dirs, files in os.walk(folder, onerror=raise_error):
            for name in dirs:
                checked(Path(parent), name, directory=True)
            for name in files:
                checked(Path(parent), name)
    verify = ("--verify", "--end-of-options", "HEAD^{commit}") if with_head else ()
    paths = git(root, "rev-parse", "--path-format=absolute", "--show-toplevel", "--git-common-dir", *verify)
    if with_head:
        paths, head = paths.rsplit("\n", 1)
        require(re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", head))
    require(paths == f"{root}\n{common}")
    return (common, local, head) if with_head else (common, local)


def raise_error(error):
    raise error


def validate_target(target):
    require(re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_./-]*", target)
            and ".." not in target and "//" not in target and not target.endswith(("/", ".", ".lock")))


def revision(root, target, *, verified_head=None):
    if target != "HEAD" and not re.fullmatch(r"[a-f0-9]{7,64}", target):
        # Avoid revision syntax and Git's fallback to arbitrary pseudo-refs
        # directly under the metadata directory.
        refs = [target] if target.startswith("refs/") else [
            prefix + target for prefix in ("refs/heads/", "refs/remotes/", "refs/tags/")]
        rows = git(root, "for-each-ref", "--format=%(refname)%00%(objectname)", "--", *refs)
        matches = (line.split("\0") for line in rows.splitlines())
        (target, oid), = [(name, oid) for name, oid in matches if name in refs]
        # Reuse only the commit already verified in this checkout observation.
        # Distinct objects (including annotated tags) still require peeling.
        if oid == verified_head:
            return oid
    return git(root, "rev-parse", "--verify", "--end-of-options", target + "^{commit}")


def public_modules(root, head):
    """Recognize only tracked Python modules and their package directories at name collisions."""
    paths = set()
    listing = git(root, "ls-tree", "-rz", head, "--", "src", "tests")
    for record in listing.split("\0"):
        if not record.startswith(("100644 blob ", "100755 blob ")):
            continue
        name = Path(record.split("\t", 1)[1])
        if (name.parts[0] not in {"src", "tests"} or name.suffix != ".py"
                or not name.stem.isidentifier() or not all(p.isidentifier() for p in name.parent.parts)):
            continue
        collisions = PRIVATE.intersection(p.casefold() for p in name.parts)
        if collisions and collisions <= {"sessions", "transcripts"}:
            paths.add(name)
            paths.update(name.parents)
    return paths


def public_path(root, relative, *, directory=False, inventory=()):
    name = Path(relative)
    if PRIVATE.intersection(p.casefold() for p in name.parts):
        require(name in inventory)
        # No link exception or redirection into these packages, even for .py.
        folder = name.suffix != ".py"
        require(directory is None or directory == folder)
        path = checked(root, name, directory=folder)
        require(folder or path.stat().st_nlink == 1)
        return path
    if not directory and name.suffix == ".py" and len(name.parts) > 1:
        # A public module may share another module's source. Cancel only
        # leading parents of one literal link after verifying its parent.
        parent = checked(root, name.parent, directory=True, optional=True)
        if parent and (parent / name.name).is_symlink():
            target = (parent / name.name).readlink()
            parts = target.parts
            while parts and parts[0] == "..":
                require(parent != root)
                parts, parent = parts[1:], parent.parent
            name = parent.joinpath(*parts).relative_to(root)
            require(name.suffix == ".py" and not PRIVATE.intersection(p.casefold() for p in name.parts))
            return checked(root, name)
    return checked(root, name, directory=directory, optional=True)


def restrict_reads(root, package, common, inventory):
    """Limit trusted Python readers to public inputs in this one-shot process."""
    library = Path(os.__file__).resolve().parent
    prefixes = {Path(p) for p in sys.path if Path(p).is_absolute() and Path(p).resolve() == library}

    def guard(event, args):
        if event == "subprocess.Popen":
            require(args[0] == "git")
        if event not in {"open", "os.listdir", "os.scandir"} or isinstance(args[0], int):
            return
        path = Path(os.fsdecode(args[0]))
        if not path.is_absolute():
            path = root / path
        if path == Path(os.devnull):
            return
        require(".." not in path.parts)
        if event == "open":
            require(not args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC))
        if path.is_relative_to(package):
            return
        if path.is_relative_to(library) or any(path.is_relative_to(p) for p in prefixes):
            require(path.resolve().is_relative_to(library))
            return
        if event == "os.scandir" and path == root / ".git":
            # pathlib skips inaccessible subtrees. Git metadata is never source.
            raise PermissionError
        if path.is_relative_to(common):
            # The inspector can compare an explicitly configured local hook.
            require(path.name == "pre-commit")
            public_path(common, path.relative_to(common))
            return
        if path == root and event != "open":
            return
        public_path(root, path.relative_to(root), directory=event != "open", inventory=inventory)

    sys.addaudithook(guard)


def index_scope(root):
    config = public_path(root, ".devtools/components_index.settings.json")
    settings = document(config) if config else {}
    docs = settings.get("docs_dir", "docs/components")
    public_path(root, docs, directory=True)
    for folder in (settings.get("package_dir", "src"), *settings.get("extra_source_dirs", [])):
        if folder != ".":
            public_path(root, folder, directory=True)
    return docs


def index_probes(root, package, docs, inventory):
    """Use the generator's strict predicates and compare its graph bytes independently."""
    if not public_path(root, Path(docs) / "COMPONENTS.md"):
        return "failed", "failed", None
    index = runpy.run_path(str(package / INDEX))
    index["CACHE"]["on"] = False
    if "." in (index["PACKAGE_DIR"], *index["EXTRA_DIRS"]):
        # An inventory rooted here cannot establish coverage of private trees.
        if any(name.casefold() in PRIVATE - {".git"} for name in os.listdir(root)):
            return "untested", "untested", None
    # External inventories consult installed distributions outside the checkout.
    if index["external_config"](root):
        return "untested", "untested", None
    entries = index["read_components"](root)
    for entry in entries:
        for field in ("modules", "duplicates", "tests"):
            for name in index["values"](entry, field):
                public_path(root, name, directory=True if name.endswith("/") else None, inventory=inventory)
    files, errors = index["build_index"](root)
    stale = index["stale_files"](root, files)
    graph = "failed" if index["BASE"] + "graph.md" in stale else "working"
    baseline = public_path(root, Path(docs) / "unassigned-baseline.txt")
    refused = baseline and not index["SETTINGS"]["allow_baseline"]
    tolerated = set(baseline.read_text().split()) if baseline and not refused else set()
    unassigned = set(index["coverage"](root, entries)[0]) - tolerated
    strict = "failed" if stale or errors or refused or unassigned else "working"
    try:
        dated = index["entry_commits"](root)
        leads = 0 if dated else None
        for entry in entries:
            commit = dated.get(entry["id"], ("",))[0]
            paths = index["values"](entry, "modules")
            if commit and paths and git(root, "rev-list", "-1", commit + "..HEAD", "--", *paths):
                leads += 1
    except ERRORS:
        leads = None
    return strict, graph, leads


def attribution(root, package, target):
    # Merge reconstruction may create objects or launch a merge driver.
    span = target + "..HEAD"
    if git(root, "rev-list", "-1", "--merges", span) or int(git(root, "rev-list", "--count", span)) > 1000:
        return "untested"
    script = runpy.run_path(str(package / CODERS))
    path = public_path(root, ".devtools/coders_tool.settings.json")
    config = document(path) if path else {}
    defaults = script["DEFAULT_SETTINGS"]
    require(isinstance(config, dict) and config.keys() <= defaults.keys())
    tools = config.get("tools", [*defaults["tools"], "gemini"])
    exclude = config.get("exclude", defaults["exclude"])
    require(all(isinstance(seq, list) and all(isinstance(s, str) and s for s in seq) for seq in (tools, exclude)))
    require(all(re.fullmatch(script["TOOL"], name) for name in tools))
    issues, count = script["check_rows"](root, target, None, dict(history_tools=tools, exclude=exclude))
    return "failed" if issues else "working" if count else "untested"


def workflow_blocks(lines):
    """Group sibling lines with their indented bodies in a block-style workflow."""
    pos = 0
    while pos < len(lines):
        line = lines[pos]
        indent = len(line) - len(line.lstrip())
        pos += 1
        start = pos
        while pos < len(lines) and len(lines[pos]) - len(lines[pos].lstrip()) > indent:
            pos += 1
        yield line, lines[start:pos]


def workflow_fields(lines):
    result = {}
    for line, body in workflow_blocks(lines):
        key, sep, value = line.strip().partition(":")
        if sep:
            result[key.strip("'\"")] = value.strip(), body
    return result


def pr_enabled(fields):
    """Accept unconditional jobs/steps and explicit pull-request equality alternatives."""
    if "if" not in fields:
        return True
    condition, _ = fields["if"]
    condition = condition.removeprefix("${{").removesuffix("}}")
    return any(re.fullmatch(r"""github\.event_name\s*==\s*['"]pull_request['"]""", term.strip())
               for term in condition.split("||"))


def range_command(lines):
    """Match one invocation, including the literal runner binding in the shipped workflow."""
    runner = False
    checker = re.compile(r"(?:\./)?(?:\.?[\w-][\w.-]*/)*commit-checks/scripts/check\.py")
    for line in lines:
        try:
            words = shlex.split(line, comments=True)
        except ValueError:
            continue
        if not words:
            continue
        if words[0].startswith("runner="):
            value = words[0].removeprefix("runner=")
            if runner and re.fullmatch(r"\$RUNNER_TEMP/[\w-]+/\$runner", value):
                continue
            runner = len(words) == 1 and bool(checker.fullmatch(value))
        if len(words) < 4 or words[0] not in ("python", "python3"):
            continue
        bound = runner and words[1] == "$runner" and "'$runner'" not in line and "\\" not in line
        if not bound and not checker.fullmatch(words[1]):
            continue
        if words[2] == "--range" and re.fullmatch(r"[\w.$/{}-]+\.\.[\w.$/{}-]+", words[3]):
            return True
    return False


def pr_workflow(text):
    """Look only at top-level events and job steps, never at unrelated YAML strings."""
    lines = [line.split(" #", 1)[0].rstrip() for line in text.splitlines()
             if line.strip() and not line.lstrip().startswith("#")]
    fields = workflow_fields(lines)
    inline, events = fields.get("on", ("", []))
    triggers = inline.strip("[]").split(",") if inline else [
        key.strip().removeprefix("- ").split(":", 1)[0] for key, _ in workflow_blocks(events)]
    if not any(key.strip().strip("'\"") == "pull_request" for key in triggers):
        return False
    for _, job in workflow_blocks(fields.get("jobs", ("", []))[1]):
        settings = workflow_fields(job)
        if not pr_enabled(settings):
            continue
        for item, body in workflow_blocks(settings.get("steps", ("", []))[1]):
            if not item.lstrip().startswith("- "):
                continue
            step = workflow_fields([item.replace("- ", "  ", 1), *body])
            if "run" in step and pr_enabled(step):
                value, script = step["run"]
                if value[:1] in ("'", '"') and value.endswith(value[0]):
                    value = value[1:-1]
                commands = script if value in ("|", "|-", "|+") else [value]
                if range_command(commands):
                    return True
    return False


def wiring(root):
    """Report a static range-check declaration. No claim about required checks."""
    listing = git(root, "ls-tree", "-rz", "HEAD", "--", ".github/workflows")
    for record in listing.split("\0"):
        if not record:
            continue
        meta, name = record.split("\t", 1)
        if not re.fullmatch(r"\.github/workflows/[^/]+\.ya?ml", name) or not meta.startswith("100"):
            continue
        text = git(root, "cat-file", "blob", meta.split()[2])
        if pr_workflow(text):
            return "present"
    return "absent"


def internal_planning(root):
    link = root / ".planning"
    if not link.is_symlink():
        return False
    target = link.readlink()
    if target.is_absolute():
        target = target.relative_to(root)
    return bool(public_path(root, target, directory=True))


def observe(root, client, head, target, package, inventory):
    doctor = runpy.run_path(str(package / INSTALL))
    probes = dict.fromkeys(FEATURES, "untested")
    row = dict(root=str(root), harness=client, head=head, target=target, delivery="unknown",
               delivery_version=None, doctor_exit=2, features=[], probes=probes, reread_leads=None,
               pr=dict(wiring="unknown", bypass_possible=True), action="review_input")
    try:
        docs = index_scope(root)
        alias = internal_planning(root)
        if (root / ".planning").is_symlink() and not alias:
            return row
    except ERRORS:
        return row
    try:
        report = doctor["feature_report"](root, harness=client, target=target)
        require(report["head"] == head and report["target"] == target)
        rows = report["features"]
        require(tuple(item["feature"] for item in rows) == FEATURES)
        row.update(doctor_exit=doctor["feature_exit"](report), delivery=report["delivery"],
                   delivery_version=report["delivery_version"], features=rows, action=report["action"])
    except ERRORS:
        if not alias:
            return row
    for item in row["features"]:
        feature, setup = item["feature"], item["setup"]
        if setup in ("declined", "inapplicable") or item["intent"] == "declined":
            probes[feature] = "inapplicable"
        elif setup == "broken" or (feature == "hook" and setup == "missing"):
            probes[feature] = "failed"
        elif feature == "ownership" and setup == "configured":
            # Independently check the current policy against the validated
            # committed declaration. This does not judge ontology admission.
            try:
                policy = public_path(root, ".devtools/ontology-policy.json")
                _, digest = doctor["tracked_document"](root, head, ".devtools/ontology-policy.json")
                probes[feature] = "working" if policy and sha256(policy.read_bytes()).hexdigest() == digest else "failed"
            except ERRORS:
                probes[feature] = "failed"
        if not row["action"] and item["action"]:
            row["action"] = item["action"]
    if probes["index"] != "inapplicable":
        try:
            probes["index"], probes["graph"], row["reread_leads"] = index_probes(root, package, docs, inventory)
        except (*ERRORS, SystemExit):
            probes["index"] = probes["graph"] = "failed"
    if row["doctor_exit"] != 2 and probes["attribution"] != "inapplicable":
        try:
            probes["attribution"] = attribution(root, package, target)
        except ERRORS:
            probes["attribution"] = "failed"
    try:
        row["pr"]["wiring"] = wiring(root)
    except ERRORS:
        pass
    if not row["action"]:
        row["action"] = next(("inspect_" + f for f in ("index", "graph", "attribution")
                              if probes[f] == "failed"), "review_evidence")
    return row


def worker():
    root = Path.cwd()
    package, common, clients, head, target = json.load(sys.stdin)
    package = Path(package)
    inventory = public_modules(root, head)
    restrict_reads(root, package, Path(common), inventory)
    with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
        rows = [observe(root, client, head, target, package, inventory) for client in clients]
    print(json.dumps(rows))


def inspect_pairs(root, common, clients, target, inspector):
    head, commit = revision(root, "HEAD"), revision(root, target)
    # Only this process changes its cwd, import environment and read policy.
    code = 'import runpy,sys; runpy.run_path(sys.argv[1])["worker"]()'
    result = subprocess.run([sys.executable, "-I", "-S", "-B", "-c", code, Path(__file__).resolve()],
                            input=json.dumps([str(inspector), str(common), clients, head, commit]),
                            cwd=root, env=environment(), capture_output=True, text=True, timeout=90)
    require(result.returncode == 0 and revision(root, "HEAD") == head)
    rows = json.loads(result.stdout)
    require([r["harness"] for r in rows] == clients)
    return rows


def audit_checkout(root: Path, harness: str, target: str, inspector: Path) -> dict:
    entry = dict(key="single", checkouts=[dict(root=str(root), clients=[harness])])
    return audit(dict(version=1, repositories=[entry]), target, inspector)["rows"][0]


def totals(keys, roots, rows, excluded):
    return dict(repositories=len(keys), checkouts=len(roots), pairs=len(rows), excluded=len(excluded))


def audit(roster, target, inspector):
    validate_target(target)
    fields(roster, ("version", "repositories"))
    require(type(roster["version"]) is int and roster["version"] == 1)
    require(isinstance(roster["repositories"], list) and roster["repositories"])
    package = absolute(inspector)
    keys, roots, repositories = set(), set(), set()
    selected, excluded = [], []
    for entry in roster["repositories"]:
        key = label(entry["key"])
        require(key not in keys)
        keys.add(key)
        if "excluded" in entry:
            fields(entry, ("key", "excluded"))
            excluded.append(dict(key=key, reason=label(entry["excluded"])))
            continue
        fields(entry, ("key", "checkouts"), ("recovery",))
        checkouts = entry["checkouts"]
        require(isinstance(checkouts, list) and checkouts)
        recovery_row = dict(status="unassessed", window=None, gaps=[], history="unknown")
        if "recovery" in entry:
            evidence = entry["recovery"]
            fields(evidence, ("manifest", "receipts"))
            recovery_row = assess(evidence["manifest"], evidence["receipts"])
        identity = None
        for checkout in checkouts:
            fields(checkout, ("root", "clients"))
            root = absolute(label(checkout["root"]))
            require(not package.is_relative_to(root) and not root.is_relative_to(package))
            clients = checkout["clients"]
            require(isinstance(clients, list) and clients and all(c in CLIENTS for c in clients)
                    and len(set(clients)) == len(clients))
            common, local = metadata(root)
            identifier = (local.stat().st_dev, local.stat().st_ino)
            require(identifier not in roots)
            roots.add(identifier)
            name = (common.stat().st_dev, common.stat().st_ino)
            require(name not in repositories and (identity is None or identity == name))
            identity = name
            selected.append((key, root, common, clients, recovery_row))
        repositories.add(identity)

    inspector_info = inspector_identity(package)
    rows = []
    for key, root, common, clients, recovery_row in selected:
        for result in inspect_pairs(root, common, clients, target, package):
            rows.append(dict(result, key=key, recovery=recovery_row))
    return dict(version=1, as_of=datetime.now(timezone.utc).date().isoformat(), inspector=inspector_info,
                totals=totals(keys, roots, rows, excluded), excluded=excluded, rows=rows)


def public_report(report) -> dict:
    """Rebuild all fields from finite choices, derived aliases and counts."""
    repositories, roots, pairs, rows = {}, {}, set(), []
    for row in report["rows"]:
        key, root, client = row["key"], row["root"], row["harness"]
        require(client in CLIENTS and (root, client) not in pairs)
        pairs.add((root, client))
        number = repositories.setdefault(key, len(repositories) + 1)
        owner, checkout = roots.setdefault(root, (number, 1 + sum(n == number for n, _ in roots.values())))
        require(owner == number)
        status = row["recovery"]["status"]
        require(status in ("unassessed", "unavailable", "partial", "replayed"))
        code, delivery, action = row["doctor_exit"], row["delivery"], row["action"]
        require(type(code) is int and code in (0, 1, 2))
        require(delivery in ("unknown", "plugin", "sync", "source", "disabled", "mixed"))
        require(action in ("select_workflow", "review_input", "review_evidence", "inspect_graph",
                           "inspect_index", "review_policy", "install_hook", "review_rules", "inspect_reach",
                           "review_capture", "inspect_coders", "inspect_attribution", "review_trials"))
        features = row["features"]
        require(tuple(f["feature"] for f in features) == (() if code == 2 else FEATURES))
        setup = {f["feature"]: f["setup"] for f in features}
        require(all(v in ("configured", "missing", "broken", "unknown", "declined", "inapplicable")
                    for v in setup.values()))
        probes = row["probes"]
        fields(probes, FEATURES)
        require(all(v in ("working", "failed", "untested", "inapplicable") for v in probes.values()))
        leads = row["reread_leads"]
        require(leads is None or type(leads) is int and leads >= 0)
        pr = row["pr"]
        require(pr["wiring"] in ("absent", "present", "unknown") and pr["bypass_possible"] is True)
        rows.append(dict(repository=number, checkout=checkout, harness=client, delivery=delivery,
                         doctor_exit=code, setup=setup, probes=dict(probes), reread_leads=leads,
                         pr=dict(wiring=pr["wiring"], bypass_possible=True), action=action, recovery=status))
    for entry in report["excluded"]:
        require(entry["key"] not in repositories)
        repositories[entry["key"]] = None
    counts = totals(repositories, roots, rows, report["excluded"])
    require(counts == report["totals"])
    return dict(version=1, totals=counts, rows=rows)


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError("invalid arguments")


def main():
    parser = Parser(description=__doc__, allow_abbrev=False)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--roster", type=Path)
    mode.add_argument("--root", type=Path)
    parser.add_argument("--harness", choices=CLIENTS)
    parser.add_argument("--target", required=True)
    parser.add_argument("--inspector", type=Path, default=PACKAGE)
    parser.add_argument("--public", action="store_true")
    try:
        args = parser.parse_args()
        require(bool(args.root) == bool(args.harness))
        if args.roster:
            roster = document(absolute(args.roster.absolute(), directory=False))
        else:
            checkout = dict(root=str(args.root.absolute()), clients=[args.harness])
            roster = dict(version=1, repositories=[dict(key="single", checkouts=[checkout])])
        report = audit(roster, args.target, args.inspector.absolute())
        print(json.dumps(public_report(report) if args.public else report, sort_keys=True))
        return 0
    except ERRORS:
        print("consumer audit: invalid input", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
