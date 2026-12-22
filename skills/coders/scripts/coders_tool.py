"""Name the coder on a commit and count the lines attributed to each coder."""
from __future__ import annotations

import sys

if sys.version_info < (3, 11):  # toolchain minimum
    sys.stderr.write(f"{sys.argv[0]} needs Python 3.11 or newer (this is {sys.version_info[0]}.{sys.version_info[1]})\n")
    raise SystemExit(2)


import argparse
from collections import Counter, defaultdict
from contextlib import closing
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import runpy
import signal
import shutil
import sqlite3
import subprocess
import tempfile
import time


HERE = Path(__file__).resolve()
DEFAULT_SETTINGS = {
    "exclude": [".planning/", ".devtools/components/", "docs/components/"],
    "tools": ["claude", "codex", "agy", "qwen", "kimi"],
    "coauthor_map": {},
    "pool_script": "",
    "index_script": "",
    "review_script": "",
    "scope_script": "",
    "phases_dir": ".planning/phases",
    "interval_days": 14,
    "version_timeout_seconds": 4,
}
TOOL = r"[a-z][a-z0-9-]*"
MODEL = r"[A-Za-z0-9][A-Za-z0-9._:/-]*"
VERSION = r"[0-9][0-9A-Za-z.+-]*"
GIT_CONFIG = ["-c", "i18n.logOutputEncoding=UTF-8", "-c", "trailer.separators=:", "-c", "log.showSignature=false"]


class Refused(ValueError):
    """A part of a coder trailer does not match the grammar."""


def git(root, *args):
    cmd = ["git", *GIT_CONFIG, *args]
    proc = subprocess.run(cmd, cwd=root, capture_output=True)
    if proc.returncode:
        raise ValueError(os.fsdecode(proc.stderr).strip() or f"git {args[0]} failed")
    return proc.stdout


def load_settings(root):
    installed = len(HERE.parents) > 3 and (HERE.parents[3] / ".claude-plugin/plugin.json").is_file()
    workflow = None
    if installed:
        resolver = HERE.parents[2] / "workflow-routing/scripts/setup.py"
        workflow = runpy.run_path(str(resolver))["resolve_workflow"](root, plugin=HERE.parents[3])
    path = root / ".devtools/coders_tool.settings.json" if installed else HERE.with_suffix(".settings.json")
    values = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    if not isinstance(values, dict):
        raise ValueError(f"{path.name}: expected a settings object")
    extra = values.keys() - DEFAULT_SETTINGS.keys()
    if extra:
        raise ValueError("unknown setting(s): " + ", ".join(sorted(extra)))
    settings = {**DEFAULT_SETTINGS, **values}
    for key in ("exclude", "tools"):
        if not isinstance(settings[key], list) or not all(isinstance(v, str) and v for v in settings[key]):
            raise ValueError(f"{key}: expected a list of names")
    if not all(re.fullmatch(TOOL, v) for v in settings["tools"]):
        raise ValueError("tools: invalid tool name")
    # Read older credit without making the retired CLI available for new work.
    settings["history_tools"] = values.get("tools", [*settings["tools"], "gemini"])
    if not isinstance(settings["coauthor_map"], dict):
        raise ValueError("coauthor_map: expected an object")
    for name, coder in settings["coauthor_map"].items():
        if not name or not isinstance(coder, str) or coder_name(parse_trailer(coder, settings["history_tools"])) != coder:
            raise ValueError("coauthor_map: expected coder names")
    if type(settings["interval_days"]) is not int or settings["interval_days"] < 1:
        raise ValueError("interval_days: expected a positive integer")
    timeout = settings["version_timeout_seconds"]
    if type(timeout) not in (int, float) or not math.isfinite(timeout) or timeout <= 0:
        raise ValueError("version_timeout_seconds: expected a positive, finite timeout")
    for key, relative in [("scope_script", "process-phase/scripts/codex_gate.py"),
                          ("review_script", "process-phase/scripts/review_tool.py"), ("pool_script", "process-phase/scripts/coder_pool.py"),
                          ("index_script", "components/scripts/components_index.py")]:
        value = settings[key]
        if not isinstance(value, str) or Path(value).is_absolute():
            raise ValueError(f"{key}: expected a project-relative path")
        settings[key] = root / value if value else HERE.parents[2] / relative
        if workflow == "milestone" and not value and key in ("pool_script", "scope_script"):
            # Explicit attribution can read the pool. Discovery and trials
            # must not start using it just because the installation grew.
            settings[key] = None
    phases = settings["phases_dir"]
    if not isinstance(phases, str) or not phases or Path(phases).is_absolute() or ".." in Path(phases).parts:
        raise ValueError("phases_dir must be project-relative")
    return settings


def parse_trailer(value: str, tools) -> dict:
    if not value:
        raise Refused("empty Coded-By value")
    parts = value.split("; ")
    if any(";" in part for part in parts):
        raise Refused("attribute separator must be semicolon and space")
    name = parts[0]
    tool, _, model = name.partition("/")
    parsed = dict(tool=tool, model=None, effort=None, cli=None)
    if tool == "human":
        if value != "human":
            raise Refused("human takes no model or attributes")
        return parsed
    if not re.fullmatch(TOOL, tool) or tool not in tools:
        raise Refused("unknown tool")
    if not re.fullmatch(MODEL, model):
        raise Refused("missing or invalid model")
    parsed["model"] = model
    for attr in parts[1:]:
        key, _, val = attr.partition("=")
        if key not in ("cli", "effort"):
            raise Refused(f"unknown attribute {key!r}")
        if parsed[key] is not None or not re.fullmatch(VERSION if key == "cli" else r"[a-z]+", val):
            raise Refused(f"duplicate or invalid {key}")
        parsed[key] = val
    return parsed


def coder_name(parsed):
    return parsed["tool"] + ("/" + parsed["model"] if parsed["model"] else "")


def coder_of(trailers, coauthors, settings):
    if trailers:
        try:
            names = {coder_name(parse_trailer(v, settings["history_tools"])) for v in trailers}
        except Refused:
            names = set()
        inferred = False
    else:
        mapping = settings["coauthor_map"]
        names = {mapping[name] for value in coauthors
                 for name in [value.rsplit(" <", 1)[0]] if name in mapping}
        inferred = bool(names)
    return {"coder": " + ".join(sorted(names)) or "unknown", "inferred": inferred}


def trailer_fields(block):
    fields = defaultdict(list)
    for line in block.split(b"\n"):
        key, colon, value = line.partition(b":")
        if colon:
            fields[key.lower()].append(os.fsdecode(value.strip(b" \t")))
    return fields


def sibling_json(root, script, *args):
    result = subprocess.run([sys.executable, str(script), *args], cwd=root, capture_output=True)
    if result.returncode:
        raise ValueError(f"{script.name} exited {result.returncode}")
    return json.loads(result.stdout)


def stamp(root, args, settings):
    if args.pool_model is not None and not args.from_pool:
        raise ValueError("--pool-model requires --from-pool")
    if args.task is not None:
        if args.model or args.effort or args.cli_version != "auto":
            raise ValueError("--task takes only a task identifier")
        return "Task: " + task_id(args.task)
    if args.repairs:
        if args.effort or args.model or args.cli_version != "auto":
            raise ValueError("--repairs takes only finding identifiers")
        return "\n".join("Repairs: " + repairs_field(value) for value in args.repairs)
    if args.human:
        if args.model or args.effort or args.cli_version != "auto":
            raise ValueError("--human takes no model, effort or CLI version")
        return "Coded-By: human"
    tool, model, effort = args.tool, args.model, args.effort
    if args.from_pool:
        tool, _, account = args.from_pool.partition("/")
        script = settings["pool_script"] or HERE.parents[2] / "process-phase/scripts/coder_pool.py"
        if not script.is_file():
            raise ValueError("pool_script is missing")
        entries = sibling_json(root, script, "show", "--json")["coders"]["pool"]
        matches = [e for e in entries if e["tool"] == tool and (not account or e["account"] == account)]
        if args.pool_model is not None:
            matches = [e for e in matches if e["model"] == args.pool_model]
        if len(matches) != 1:
            raise ValueError("--from-pool must identify one entry; select tool/account and --pool-model")
        model = model or matches[0]["model"]
        effort = effort or matches[0]["effort"]
    if not model:
        raise ValueError("--model is required when the pool names none")
    value = f"{tool}/{model}" + (f"; effort={effort}" if effort else "")
    parse_trailer(value, settings["tools"])
    version = args.cli_version
    if version == "auto":
        try:
            proc = subprocess.run([tool, "--version"], capture_output=True, timeout=5)
        except (FileNotFoundError, subprocess.TimeoutExpired):
            version = None
        else:
            tokens = os.fsdecode(proc.stdout).split() if proc.returncode == 0 else []
            version = next((v for v in tokens if re.fullmatch(VERSION, v)), None)
    if version is not None:
        value += f"; cli={version}"
    parse_trailer(value, settings["tools"])
    return "Coded-By: " + value


def counted(path, settings):
    return not any(path.startswith(x) if x.endswith("/") else path == x for x in settings["exclude"])


def zpaths(raw):
    return [os.fsdecode(p) for p in raw.split(b"\0") if p]


def octopus_paths(root, commit, parents):
    with tempfile.TemporaryDirectory() as tmp:
        git(root, "clone", "--quiet", "--no-local", "--no-checkout", "--", str(root), tmp)
        git(tmp, "checkout", "--quiet", "--detach", parents[0])
        try:
            git(tmp, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                "merge", "--no-commit", "--no-ff", "-s", "octopus", *parents[1:])
        except ValueError as exc:
            raise ValueError(f"cannot reconstruct octopus merge {commit}") from exc
        return git(tmp, "diff", "--cached", "--no-renames", "--name-only", "-z", commit)


def changed_paths(root, sha, parents):
    if len(parents) < 2:
        return git(root, "diff-tree", "--root", "--no-renames", "--no-commit-id", "--name-only", "-r", "-z", sha)
    if len(parents) > 2:
        return octopus_paths(root, sha, parents)
    version = git(root, "--version")
    if tuple(map(int, re.search(rb"(\d+)\.(\d+)", version).groups())) < (2, 36):
        raise ValueError("merge checks require git 2.36 or newer")
    return git(root, "log", "-1", "--remerge-diff", "--no-renames", "--name-only", "-z", "--format=", sha)


def check_rows(root, base, pending, settings, phase_tasks=None):
    rows = []
    checked = 0

    def inspect(sha, subject, names, fields):
        nonlocal checked
        paths = [p for p in zpaths(names) if counted(p, settings)]
        if not paths:
            return
        checked += 1
        try:
            if len(fields[b"task"]) > 1:
                raise Refused("multiple Task trailers")
            for task in fields[b"task"]:
                task_id(task)
            for ref in fields[b"repairs"]:
                repairs_field(ref)
            trailers = fields[b"coded-by"]
            if not trailers:
                raise Refused("no Coded-By trailer")
            for value in trailers:
                parse_trailer(value, settings["tools"] if sha == "(pending)" else settings["history_tools"])
        except Refused as exc:
            rows.append(dict(commit=sha, subject=subject, why=str(exc), paths=len(paths), first_path=paths[0]))

    revision = "HEAD"
    if base is not None:
        resolved = git(root, "rev-parse", "--verify", "--end-of-options", base + "^{commit}").decode().strip()
        revision = resolved + "..HEAD"
    # --all --pending can validate the first commit before its branch ref exists.
    if pending and base is None:
        branch = subprocess.run(["git", "symbolic-ref", "--quiet", "HEAD"], cwd=root, capture_output=True)
        if branch.returncode == 0:
            present = subprocess.run(["git", "show-ref", "--quiet", "--verify", os.fsdecode(branch.stdout.rstrip(b"\n"))], cwd=root)
            if present.returncode == 1:
                revision = None
    log = git(root, "log", "-z", "--format=%H%n%P%n%s%n%(trailers:unfold=true)", revision, "--") if revision else b""
    for record in log.split(b"\0"):
        if record:
            sha, parents, subject, block = record.split(b"\n", 3)
            sha = sha.decode()
            names = changed_paths(root, sha, parents.decode().split())
            fields = trailer_fields(block)
            if phase_tasks is not None:
                phase_tasks.update(fields[b"task"])
            inspect(sha, os.fsdecode(subject), names, fields)
    if pending:
        fields = trailer_fields(git(root, "interpret-trailers", "--parse", str(pending.resolve())))
        names = git(root, "diff", "--cached", "--no-renames", "--name-only", "-z")
        inspect("(pending)", "", names, fields)
    return rows, checked


def component_map(root, settings, required):
    script = settings["index_script"]
    if script.is_file():
        try:
            facts = sibling_json(root, script, "facts", "--modules")["facts"]
            groups = defaultdict(set)
            for row in facts["component_has_module"]:
                groups[row["path"]].add(row["component"])
            return {p: " + ".join(sorted(names)) for p, names in groups.items()}
        except (KeyError, ValueError) as exc:
            if required:
                raise ValueError(f"index_script: {exc}") from exc
    if required:
        raise ValueError("index_script is missing")
    return None


def history_coders(root, head, settings):
    history = {}
    fmt = "--format=%H%n%(trailers:unfold=true)"
    for rec in git(root, "log", "-z", fmt, head, "--").split(b"\0"):
        if rec:
            sha, _, block = rec.partition(b"\n")
            fields = trailer_fields(block)
            history[sha] = coder_of(fields[b"coded-by"], fields[b"co-authored-by"], settings)
    return history


def who_rows(root, paths, by, settings):
    groups = component_map(root, settings, by == "component") if by in (None, "component") else None
    empty = git(root, "hash-object", "-t", "tree", os.devnull).decode().strip()
    head = git(root, "rev-parse", "--verify", "HEAD^{commit}").decode().strip()
    modes = {}
    for entry in git(root, "ls-tree", "-r", "-z", head).split(b"\0"):
        if entry:
            info, path = entry.split(b"\t", 1)
            modes[path] = info.split()[0]
    history = history_coders(root, head, settings)
    totals = Counter()
    skipped = 0
    stats = git(Path.cwd(), "-c", f"attr.tree={head}", "diff", "--no-relative", "--no-ext-diff", "--no-textconv", "--no-renames", "--numstat", "-z", empty, head, "--", *paths)
    for entry in stats.split(b"\0"):
        if not entry:
            continue
        added, _, raw_path = entry.split(b"\t", 2)
        path = os.fsdecode(raw_path)
        if not counted(path, settings):
            continue
        if added == b"-" or modes[raw_path] not in (b"100644", b"100755"):
            skipped += 1
            continue
        group = path
        if groups is not None:
            group = groups.get(path, "(no component)")
        elif by == "folder":
            group = str(Path(path).parent)
        blamed = 0
        for owner, _, lines in blame_intervals(root, head, path):
            identity = history[owner]
            totals[group, identity["coder"], identity["inferred"]] += lines
            blamed += lines
        if blamed != int(added):
            raise ValueError(f"blame counted {blamed} lines in {path!r}, expected {int(added)}")
    rows = [dict(group=g, coder=c, inferred=i, lines=n) for (g, c, i), n in totals.items()]
    return sorted(rows, key=lambda r: (r["group"], -r["lines"], r["coder"], r["inferred"])), skipped


def repairs_field(value):
    if not re.fullmatch(r"[A-Za-z0-9]+(?:[-._][A-Za-z0-9]+)*/F[1-9][0-9]*", value):
        raise Refused("invalid Repairs finding id")
    return value


def revisions(root, since):
    """Select commit events while preserving access to older lines for attribution."""
    head = git(root, "rev-parse", "--verify", "HEAD^{commit}").decode().strip()
    revision, cutoff = head, None
    if since is not None:
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", since):
            cutoff = int(datetime.fromisoformat(since).replace(tzinfo=timezone.utc).timestamp())
        else:
            base = git(root, "rev-parse", "--verify", "--end-of-options", since + "^{commit}").decode().strip()
            revision = f"{base}..{head}"
    fmt = "--format=%H%n%P%n%ct%n%s%n%(trailers:unfold=true)"
    for record in git(root, "log", "-z", fmt, revision, "--").split(b"\0"):
        if record:
            sha, parents, timestamp, subject, block = record.split(b"\n", 4)
            if cutoff is None or int(timestamp) >= cutoff:
                yield sha.decode(), parents.decode().split(), os.fsdecode(subject), trailer_fields(block)


def file_changes(root, before, after):
    """Yield both pathnames and modes, including a detected rename."""
    raw = git(root, "diff-tree", "--raw", "--no-abbrev", "--no-commit-id", "-M", "-r", "-z", before, after, "--")
    fields = iter(raw.split(b"\0"))
    for meta in fields:
        if meta:
            old_mode, new_mode, old_blob, new_blob, status = meta[1:].split()
            old = os.fsdecode(next(fields))
            new = os.fsdecode(next(fields)) if status.startswith(b"R") else old
            yield old_mode, old, old_blob.decode(), new_mode, new, new_blob.decode()


def blame_intervals(root, revision, path):
    output = git(root, "blame", "--no-ignore-revs-file", "--no-textconv", "--incremental",
                 "-w", "-M", "-C", revision, "--", path)
    for line in output.split(b"\n"):
        header = re.fullmatch(rb"([0-9a-f]{40}|[0-9a-f]{64}) \d+ (\d+) (\d+)", line)
        if header:
            yield header[1], int(header[2]), int(header[3])


def text_sizes(root, empty, revision, paths):
    """Read Git's snapshot-specific binary decisions and line counts in bounded batches."""
    result = {}
    names = sorted(set(paths))
    for start in range(0, len(names), 128):
        stats = git(root, "--literal-pathspecs", "-c", f"attr.tree={revision}", "diff", "--numstat", "-z",
                    "--no-ext-diff", "--no-textconv", "--no-renames", empty, revision, "--", *names[start:start + 128])
        for entry in stats.split(b"\0"):
            if entry:
                added, _, name = entry.split(b"\t", 2)
                if added != b"-":
                    result[os.fsdecode(name)] = int(added)
    return result


def line_edits(root, old_blob, new_blob, old_size, new_size):
    if old_size is None or new_size is None:
        yield 1, old_size or 0, new_size or 0
    elif old_blob != new_blob:
        # Each blob pair is one file change even when a rename reuses another changed path.
        patch = git(root, "diff", "--text", "--no-color", "--no-ext-diff", "--no-textconv", "--unified=0",
                    "--inter-hunk-context=0", old_blob, new_blob, "--")
        for line in patch.split(b"\n"):
            hunk = re.match(rb"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", line)
            if hunk:
                yield int(hunk[1]), int(hunk[2] or 1), int(hunk[4] or 1)


def report_rows(root, since, by, settings):
    empty = git(root, "hash-object", "-t", "tree", os.devnull).decode().strip()
    groups = component_map(root, settings, True) if by == "component" else None
    history = history_coders(root, "HEAD", settings)
    rows = defaultdict(Counter)
    totals = Counter()
    all_findings = set()
    group_findings = defaultdict(set)

    def key(path, identity):
        if groups is None:
            return identity["coder"], identity["inferred"]
        return groups.get(path, "(no component)"), False

    for sha, parents, subject, fields in revisions(root, since):
        refs = {repairs_field(v) for v in fields[b"repairs"]}
        before = parents[0] if parents else empty
        resolutions = None
        if len(parents) >= 2:
            resolutions = set(zpaths(changed_paths(root, sha, parents)))
            if not resolutions:
                continue
        actor = history[sha.encode()]
        repair = bool(refs or re.match(r"^fix(?:\([^()\n]+\))?!?: ", subject))
        acted = {key(p, actor) for p in resolutions or () if counted(p, settings)}
        charged = set()
        changes = [change for change in file_changes(root, before, sha)
                   if resolutions is None or change[1] in resolutions or change[4] in resolutions]
        regular = (b"100644", b"100755")
        old_sizes = text_sizes(root, empty, before, (old for mode, old, _, _, _, _ in changes
                                                     if mode in regular and counted(old, settings)))
        new_sizes = text_sizes(root, empty, sha, (new for _, _, _, mode, new, _ in changes
                                                  if mode in regular and counted(new, settings)))
        for old_mode, old, old_blob, new_mode, new, new_blob in changes:
            new_counted = new_mode in regular and counted(new, settings)
            if not new_counted and not (old_mode in regular and counted(old, settings)):
                continue
            actor_key = key(new if new_counted else old, actor)
            acted.add(actor_key)
            if old not in old_sizes and new not in new_sizes:
                continue
            edits = list(line_edits(root, old_blob, new_blob, old_sizes.get(old), new_sizes.get(new)))
            rows[actor_key]["lines_written"] += sum(ins for _, _, ins in edits)
            removed = [(start, start + n) for start, n, _ in edits if n]
            if not removed:
                continue
            # Git's incremental blame returns spans in discovery order; walk both ordered lists once.
            spans = sorted(blame_intervals(root, before, old), key=lambda span: span[1])
            i = 0
            for start, end in removed:
                while i < len(spans) and spans[i][1] + spans[i][2] <= start:
                    i += 1
                j = i
                while j < len(spans) and spans[j][1] < end:
                    owner, line, length = spans[j]
                    n = min(end, line + length) - max(start, line)
                    victim = history[owner]
                    victim_key = key(old, victim)
                    if repair:
                        rows[victim_key]["repaired_lines"] += n
                        rows[actor_key]["lines_repaired_by"] += n
                        charged.add(victim_key)
                    else:
                        name = "self_rewrites" if actor["coder"] == victim["coder"] else "other_rewrites"
                        rows[victim_key][name] += n
                    j += 1
        if repair and acted:
            totals["repairs"] += 1
            all_findings.update(refs)
            for k in acted:
                rows[k]["repairs_made"] += 1
                group_findings[k].update(refs)
            for k in charged:
                rows[k]["repairs_charged"] += 1

    standing, _ = who_rows(root, [], "file", settings)
    unknown = 0
    for row in standing:
        rows[key(row["group"], row)]["lines_standing"] += row["lines"]
        if row["coder"] == "unknown":
            unknown += row["lines"]
    metrics = ("lines_written", "lines_standing", "repaired_lines", "repairs_charged", "repairs_made",
               "lines_repaired_by", "findings", "self_rewrites", "other_rewrites")
    result = []
    for (group, inferred), counts in sorted(rows.items()):
        counts["findings"] = len(group_findings[group, inferred])
        repaired = counts["repaired_lines"]
        replaced = repaired + counts["self_rewrites"] + counts["other_rewrites"]
        result.append(dict(group=group, inferred=inferred, **{m: counts[m] for m in metrics},
                           repair_share=dict(numerator=repaired, denominator=replaced,
                                             rate=repaired / replaced if replaced else None)))
    return dict(since=since, by=by, unknown_standing_lines=unknown,
                repairs=totals["repairs"], findings=len(all_findings), rows=result)


def print_report(report):
    print(f"since: {report['since'] or 'all history'}; repairs: {report['repairs']}; findings: {report['findings']}")
    print(f"unknown standing lines: {report['unknown_standing_lines']}")
    if report["rows"]:
        print("\t".join(report["rows"][0]))
    for row in report["rows"]:
        share = row["repair_share"]
        rate = "undefined" if share["rate"] is None else f"{share['rate']:.1%}"
        print("\t".join(str(v) for k, v in row.items() if k != "repair_share"),
              f"{share['numerator']}/{share['denominator']} ({rate})", sep="\t")


PACKAGE_NAMES = {"codex": "@openai/codex", "claude": "@anthropic-ai/claude-code",
                 "qwen": "@qwen-code/qwen-code"}


def version_probe(command, timeout):
    try:
        process = subprocess.run(command, capture_output=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        return "unknown"
    if process.returncode:
        return "unknown"
    return next((s for s in os.fsdecode(process.stdout).split() if re.fullmatch(VERSION, s)), "unknown")


def stamp_path(root):
    relative = Path(".devtools/coders.local.json")
    local = root / relative
    if local.is_file() or not (root / ".git").is_file():
        return local
    # The common metadata dir also works for main checkouts with a separate Git directory.
    try:
        worktrees = git(root, "worktree", "list", "--porcelain", "-z").split(b"\0")
    except ValueError:
        common = (root / os.fsdecode(git(root, "rev-parse", "--git-common-dir").removesuffix(b"\n"))).resolve()
        return (common.parent if common.name == ".git" else common) / relative
    main = next((line[9:] for line in worktrees if line.startswith(b"worktree ")), None)
    return Path(os.fsdecode(main)) / relative if main else local


def write_answer(path, today, answer):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False, encoding="utf-8") as tmp:
        name = Path(tmp.name)
        try:
            json.dump(dict(version=1, date=today.isoformat(), answer=answer), tmp)
            tmp.write("\n")
        except BaseException:
            name.unlink(missing_ok=True)
            raise
    try:
        os.replace(name, path)
    finally:
        name.unlink(missing_ok=True)


def read_answer(path, today):
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if type(data["version"]) is not int or data["version"] != 1 or data["answer"] not in ("keep", "update", "later"):
            raise ValueError
        day = datetime.strptime(data["date"], "%Y-%m-%d").date()
        if day > today or day.isoformat() != data["date"]:
            raise ValueError
        return day
    except (TypeError, KeyError, ValueError) as exc:
        raise ValueError("invalid version answer stamp in .devtools/coders.local.json") from exc


def version_roles(root, driver, settings):
    roles = []
    if driver:
        roles.append(dict(role="driver", tool=driver, model="", model_source="session"))
    if settings["pool_script"] and settings["pool_script"].is_file():
        try:
            pool = sibling_json(root, settings["pool_script"], "show", "--json")
            configured = [(r["tool"], r["model"]) for r in pool["configured_coders"]]
            active = [(r["tool"], r["model"]) for r in pool["coders"]["pool"]]
            for tool, model in dict.fromkeys(configured + active):
                fallback = pool["coders"]["fallback"] and (tool, model) in active
                roles.append(dict(role="coder", tool=tool, model=model or "default",
                                  model_source="configured" if model else "CLI default",
                                  selection="fallback" if fallback else "configured"))
        except (OSError, KeyError, TypeError, ValueError):
            print("versions: coder pool unavailable; check its configuration", file=sys.stderr)
    if settings["review_script"].is_file():
        selection = ["--driver", driver] if driver else []
        try:
            roles.append(sibling_json(root, settings["review_script"], "reviewer", *selection))
        except (OSError, ValueError):
            print("versions: reviewer unavailable; check its settings or supply --driver", file=sys.stderr)
    return roles


def evidence_issue(root, args):
    """The issue-start gate runs independently of the maintenance reminder."""
    if not args.driver:
        raise ValueError("evidence issue qualification requires --driver codex or claude")
    client = "Claude Code" if args.driver == "claude" else "Codex"
    import usage_controller as controller

    try:
        release = HERE.parents[3]
        routing = runpy.run_path(str(release / "skills/workflow-routing/scripts/setup.py"))
        try:
            routing["resolve_workflow"](root, plugin=release, harness=args.driver)
        except (routing["Conflict"], routing["InvalidInput"]):
            raise controller.Blocked(f"Resolve the selected {client} workflow and plugin provider.") from None
        start = controller.start_claude_issue if args.driver == "claude" else controller.start_evidence_issue
        result = start(root, args.evidence_issue, args.model)
    except controller.Blocked as error:
        print(f"{client} qualification blocked. {error}", file=sys.stderr)
        return 1
    except Exception:
        print(f"{client} qualification blocked. Check the selected plugin, checkout and private CLI state.", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result))
    else:
        print("{client} {version} qualification {qualification} for {model}.".format(client=client, **result))
    return 0


def versions(root, args, settings):
    today = datetime.now(timezone.utc).date()
    path = stamp_path(root)
    if args.answered:
        write_answer(path, today, args.answered)
        return 0
    previous = read_answer(path, today)
    if args.due and previous and (today - previous).days < settings["interval_days"]:
        return 0
    driver = args.driver
    if driver is None:
        if os.environ.get("CLAUDECODE"):
            driver = "claude"
        elif any(k.startswith("CODEX_") for k in os.environ):
            driver = "codex"
    rows = version_roles(root, driver, settings)
    probes = {}
    for row in rows:
        tool = row["tool"]
        if not re.fullmatch(TOOL, tool) or not isinstance(row["model"], str) or (row["model"] and not row["model"].isprintable()):
            raise ValueError("invalid tool or model in version role configuration")
        if tool not in probes:
            limit = settings["version_timeout_seconds"]
            installed = version_probe([tool, "--version"], limit)
            package = PACKAGE_NAMES.get(tool)
            latest = version_probe(["npm", "view", package, "version"], limit) if package and not args.no_latest else "unknown"
            update = "agy update" if tool == "agy" else (f"npm install -g {package}@latest" if package else "")
            probes[tool] = dict(installed=installed, latest=latest, update_command=update)
        row.update(probes[tool], last_answered=previous.isoformat() if previous else None)
    if args.json:
        print(json.dumps(rows))
    else:
        columns = ("role", "tool", "selection", "model", "model_source", "installed", "latest", "last_answered", "update_command")
        print("\t".join(columns))
        for row in rows:
            print("\t".join(row.get(k) or "—" for k in columns))
    return 3 if args.due else 0


TASK_ID = r"[A-Za-z0-9][A-Za-z0-9_.-]*"
ROUND_FILE = "coders-rounds.jsonl"
ROUND_OUTCOMES = ("accepted", "scope-refused", "test-failed", "failed")
ROUND_FIELDS = {"version", "task", "run", "round", "coder", "outcome", "scope_exit", "added", "seconds", "kept"}


def task_id(value):
    if not isinstance(value, str) or not re.fullmatch(TASK_ID, value):
        raise Refused("invalid Task identifier")
    return value


def round_path(root, phase, settings):
    phases = (root / settings["phases_dir"]).resolve()
    folder = (root / phase).resolve()
    if root not in phases.parents or folder.parent != phases or not folder.is_dir():
        raise ValueError("phase directory must be an existing child of phases_dir")
    path = folder / ROUND_FILE
    if path.is_symlink():
        raise ValueError("rounds file must not be a symbolic link")
    return path


def validate_round(row, tools):
    if not isinstance(row, dict):
        raise ValueError("round must be an object")
    version = row.get("version")
    if type(version) is not int or version not in (1, 2):
        raise ValueError(f"unsupported rounds version {version!r}")
    extra = {"trial", "test_exit", "cli_exit"} if version == 2 else set()
    if row.keys() != ROUND_FIELDS | extra:
        raise ValueError("missing or unknown round fields")
    task_id(row["task"])
    coder = row["coder"]
    if coder_name(parse_trailer(coder, tools)) != coder:
        raise ValueError("coder must be a tool/model or human")
    if row["run"] not in ("primary", "trial/" + coder):
        raise ValueError("run must be primary or trial/TOOL/MODEL for this coder")
    numeric = ("round", "added", "seconds") if version == 2 else ("round", "scope_exit", "added", "seconds")
    for field in numeric:
        if type(row[field]) is not int or row[field] < int(field == "round"):
            raise ValueError(f"invalid {field}")
    if version == 2:
        if row["trial"] is not True or row["run"] == "primary" or row["round"] > 2:
            raise ValueError("invalid measured trial round")
        if row["outcome"] != measured_outcome(row["cli_exit"], row["scope_exit"], row["test_exit"], row["outcome"] == "scope-error"):
            raise ValueError("trial outcome inconsistent with exits")
    elif row["outcome"] not in ROUND_OUTCOMES or (row["scope_exit"] != 0) != (row["outcome"] == "scope-refused"):
        raise ValueError("outcome inconsistent with scope exit")
    if type(row["kept"]) is not bool or row["kept"] and row["run"] != "primary":
        raise ValueError("only primary work may be kept")
    return (row["task"], row["run"], row["round"])


def read_rounds(path, tools):
    rows = {}
    if path.exists():
        with path.open(encoding="utf-8") as source:
            for line_no, line in enumerate(source, 1):
                try:
                    row = json.loads(line)
                    key = validate_round(row, tools)
                    if key in rows:
                        raise ValueError(f"duplicate round {key}")
                    rows[key] = row
                except (ValueError, TypeError, AttributeError) as exc:
                    raise ValueError(f"{path.name} line {line_no}: {exc}") from exc
    return rows


def write_round(root, args, settings):
    path = round_path(root, args.phase_dir, settings)
    row = {field: getattr(args, field) for field in ROUND_FIELDS - {"version"}}
    row["version"] = 1
    store_rounds(root, path, [row], settings, replace=args.replace)
    print(json.dumps(row, sort_keys=True))


def store_rounds(root, path, incoming, settings, replace=False, idempotent=False, evidence=None):
    common = root / os.fsdecode(git(root, "rev-parse", "--git-common-dir").rstrip(b"\n"))
    with (common / "coders-rounds.lock").open("a+b") as lock:
        if os.name == "nt":
            import msvcrt
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(lock, fcntl.LOCK_EX)
        rows = read_rounds(path, settings["history_tools"])
        for row in incoming:
            key = validate_round(row, settings["tools"])
            if key in rows and not replace and not (idempotent and rows[key] == row):
                raise ValueError(f"duplicate round {key}; use --replace")
            rows[key] = row
        observations = evidence(rows) if evidence else []
        temporary = None
        try:
            for target, data in observations:
                if target.exists() and target.read_bytes() == data:
                    continue
                with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as temp:
                    temporary = Path(temp.name)
                    temp.write(data)
                os.replace(temporary, target)
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w", encoding="utf-8") as out:
                temporary = Path(out.name)
                for identity in sorted(rows):
                    print(json.dumps(rows[identity], sort_keys=True), file=out)
            os.replace(temporary, path)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)


def read_phase_rounds(root, phase, settings):
    if phase:
        paths = [round_path(root, phase, settings)]
    else:
        phases = root / settings["phases_dir"]
        paths = [round_path(root, p.parent, settings) for p in sorted(phases.glob("*/" + ROUND_FILE))]
    return {str(p.parent.relative_to(root)): read_rounds(p, settings["history_tools"]) for p in paths if p.exists()}


def check_round_commits(root, phase, phase_tasks, settings):
    phases = read_phase_rounds(root, phase, settings)
    rows = next(iter(phases.values()), {})
    expected = defaultdict(set)
    for row in rows.values():
        if row["run"] == "primary":
            coders = expected[row["task"]]
            if row["kept"]:
                coders.add(row["coder"])
    matches = defaultdict(list)
    if expected:
        entries = git(root, "log", "-z", "--format=%H%n%(trailers:unfold=true)", "HEAD", "--")
        for entry in filter(None, entries.split(b"\0")):
            sha, block = entry.split(b"\n", 1)
            fields = trailer_fields(block)
            for task in set(fields[b"task"]).intersection(expected):
                matches[task].append((sha.decode(), fields))
    failures = []
    missing = phase_tasks.difference(expected)
    if missing:
        # A broad attribution range may also contain another phase's task commits.
        for other, ledger in read_phase_rounds(root, None, settings).items():
            if other not in phases:
                missing.difference_update(r["task"] for r in ledger.values() if r["run"] == "primary")
        for task in sorted(missing):
            failures.append(dict(commit="phase", subject=task, why=f"{task} has no primary round",
                                 paths=1, first_path=ROUND_FILE))
    for task, coders in expected.items():
        commits = matches[task]
        problem = None
        if len(commits) != int(bool(coders)):
            problem = f"{len(commits)} commits for {task}, expected {int(bool(coders))}"
        elif commits:
            fields = commits[0][1]
            try:
                claimed = {coder_name(parse_trailer(v, settings["history_tools"])) for v in fields[b"coded-by"]}
                if fields[b"task"] != [task] or claimed != coders:
                    problem = f"{task} requires one Task trailer and coders {', '.join(sorted(coders))}"
            except Refused as exc:
                problem = f"{task}: {exc}"
        if problem:
            failures.append(dict(commit="phase", subject=task, why=problem, paths=1, first_path=ROUND_FILE))
    return failures


def round_report(phases):
    counts = defaultdict(Counter)
    tasks = defaultdict(list)
    for phase, rows in phases.items():
        for row in rows.values():
            if row["run"] == "primary":
                tasks[phase, row["task"]].append(row)
    outcomes = Counter()
    for rounds in tasks.values():
        rounds.sort(key=lambda r: r["round"])
        outcomes[rounds[-1]["outcome"]] += 1
        for coder in {r["coder"] for r in rounds}:
            counts[coder]["tasks"] += 1
        for row in rounds:
            c = counts[row["coder"]]
            c["rounds"] += 1
            c["scope_refusals"] += int(row["scope_exit"] != 0)
            if row["round"] == 1:
                c["first"] += 1
                c["accepted"] += int(len(rounds) == 1 and row["outcome"] == "accepted")

    def ratio(n, d):
        return dict(numerator=n, denominator=d, rate=n / d if d else None)

    return dict(phases=sorted(phases), tasks=len(tasks), rounds=sum(len(r) for r in tasks.values()),
                outcomes=dict(outcomes), rows=[
                    dict(coder=coder, tasks=c["tasks"], rounds=c["rounds"], scope_refusals=c["scope_refusals"],
                         rounds_per_task=ratio(c["rounds"], c["tasks"]), first_acceptance=ratio(c["accepted"], c["first"]))
                    for coder, c in sorted(counts.items())])


def print_round_report(report):
    print(f"primary rounds: {report['rounds']}, tasks: {report['tasks']}")
    print("coder\ttasks\trounds\tscope refusals\trounds/task\tfirst acceptance")
    for row in report["rows"]:
        rates = []
        for field in ("rounds_per_task", "first_acceptance"):
            r = row[field]
            value = f"{r['rate']:.2f}" if r["rate"] is not None else "undefined"
            rates.append(f"{r['numerator']}/{r['denominator']} ({value})")
        print(row["coder"], row["tasks"], row["rounds"], row["scope_refusals"], *rates, sep="\t")


NOT_RUN = "not run"


def measured_outcome(cli, scope, test, gate_error=False):
    if cli == NOT_RUN and scope == test == NOT_RUN:
        return "coder-not-run"
    if type(cli) is not int:
        raise ValueError("invalid trial CLI exit")
    if cli:
        if (scope, test) != (NOT_RUN, NOT_RUN):
            raise ValueError("a failed coder does not run the gates")
        return "timeout" if cli == 124 else "failed"
    if gate_error and test == NOT_RUN and (type(scope) is int or scope == NOT_RUN):
        return "scope-error"
    if type(scope) is not int:
        raise ValueError("invalid trial scope exit")
    if scope not in (0, 1) and test == NOT_RUN:
        return "scope-error"
    if scope:
        if test != NOT_RUN:
            raise ValueError("test must be not run after a scope refusal")
        return "scope-refused"
    if test == NOT_RUN:
        return "test-not-run"
    if type(test) is not int:
        raise ValueError("invalid trial test exit")
    return "test-failed" if test else "accepted"


def trial_folder(phase, task, coder):
    suffix = hashlib.sha256(coder.encode()).hexdigest()[:24]
    path = phase / (phase.name.split("-")[0] + "-EVIDENCE") / "trials" / task_id(task) / suffix
    if path.resolve() != path:
        raise ValueError("trial evidence directory must not be a symbolic link")
    return path


def trial_candidates(policy, task, primary, request):
    primary_tool = primary.partition("/")[0]
    if not any(p in (primary, primary_tool) for p in policy["primaries"]):
        return []
    every = policy["every"]
    if not request and (not every or int.from_bytes(hashlib.sha256(task.encode()).digest(), "big") % every):
        return []
    names = [c if "/" in c else c + "/default" for c in policy["coders"]]
    return list(dict.fromkeys(names))


def available_trials(root, phase, task, roster, cap, ledger, reserve=None):
    """Serialize cap and duplicate checks across all tracks of this checkout family."""
    phase_key = phase.relative_to(root).as_posix()
    common = root / os.fsdecode(git(root, "rev-parse", "--git-common-dir").rstrip(b"\n"))
    db_path = common / "coders-trials.sqlite3"
    prior = {(r["task"], r["coder"]) for r in ledger.values() if r["run"] != "primary"}
    def choices():
        return [c for c in roster if (task, c) not in prior][:max(0, cap - len(prior))]
    if db_path.is_symlink():
        raise ValueError("invalid reservation path")
    if reserve is None:
        if db_path.exists():
            with closing(sqlite3.connect(db_path.resolve().as_uri() + "?mode=ro", uri=True, timeout=30)) as db:
                if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='runs'").fetchone():
                    prior.update(db.execute("SELECT task,coder FROM runs WHERE phase=?", (phase_key,)))
        return choices()
    with closing(sqlite3.connect(db_path, timeout=30)) as db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("CREATE TABLE IF NOT EXISTS runs (phase TEXT, task TEXT, coder TEXT, PRIMARY KEY(phase,task,coder))")
        prior.update(db.execute("SELECT task,coder FROM runs WHERE phase=?", (phase_key,)))
        selected = choices()
        if reserve in selected:
            db.execute("INSERT INTO runs VALUES (?,?,?)", (phase_key, task, reserve))
        db.commit()
        return selected


def trial_argv(raw, label):
    value = json.loads(raw or "null")
    if not isinstance(value, list) or not value or not all(isinstance(v, str) and "\0" not in v for v in value):
        raise ValueError(f"{label} must be a nonempty JSON argv array")
    return value


def trial_process(argv, tree, env, data, timeout):
    """Keep provider output private. Stop the process group when its time expires."""
    try:
        proc = subprocess.Popen(argv, cwd=tree, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, start_new_session=os.name != "nt")
    except OSError as exc:
        return NOT_RUN, str(exc).encode()
    def stop():
        if os.name == "nt":
            proc.kill()
        else:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        return proc.communicate()[0]

    try:
        output, _ = proc.communicate(data, timeout=timeout)
        return proc.returncode, output
    except subprocess.TimeoutExpired:
        return 124, stop()
    except BaseException:
        stop()
        raise


def trial_git(tree, env, *args):
    cmd = ["git", *GIT_CONFIG, "-c", "core.hooksPath=" + os.devnull, *args]
    p = subprocess.run(cmd, cwd=tree, env=env, capture_output=True)
    if p.returncode:
        raise ValueError("trial git " + args[0] + " failed: " + os.fsdecode(p.stderr).strip())
    return p.stdout


def execute_trial(root, args, settings, base, command, test, brief, log_dir):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    # The provider process alone needs provider credentials.
    local_env = {k: env[k] for k in ("PATH", "HOME", "USER", "LOGNAME", "TMPDIR", "LANG", "LC_ALL",
                 "VIRTUAL_ENV", "PYTHONPATH", "PYTHONDONTWRITEBYTECODE", "SystemRoot", "TEMP", "TMP", "PATHEXT") if k in env}
    model = args.coder.partition("/")[2]
    rounds, logs = [], []
    log_dir.mkdir(mode=0o700, parents=True, exist_ok=False)
    prompt = brief
    with tempfile.TemporaryDirectory(prefix="coders-trial-") as tmp:
        tree = Path(tmp)
        args.workspace_sha256 = hashlib.sha256(os.fsencode(tree.resolve())).hexdigest()
        trial_git(tree, local_env, "init", "-q")
        trial_git(tree, local_env, "fetch", "--quiet", "--no-tags", "--depth=1", "--", str(root), base)
        trial_git(tree, local_env, "checkout", "--quiet", "--detach", base)
        for number in range(1, 2 if args.one_round else 3):
            started = time.monotonic()
            argv = [model if arg == "{model}" else prompt.decode(errors="replace") if arg == "{brief}" else arg for arg in command]
            cli, output = trial_process(argv, tree, env, b"" if "{brief}" in command else prompt, args.timeout)
            with (log_dir / f"round-{number}.log").open("xb") as log:
                log.write(output)
            logs.append(hashlib.sha256(output).hexdigest())
            scope = test_exit = NOT_RUN
            added = None
            gate_error = False
            if cli == 0:
                gate = [sys.executable, str(settings["scope_script"]), "--base", base,
                        "--max-added", str(args.max_added), "--json"]
                for path in args.allow:
                    gate.extend(["--allow", path])
                scope, counts = trial_process(gate, tree, local_env, b"", args.timeout)
                gate_error = True
                if scope in (0, 1):
                    try:
                        payload = json.loads(counts)
                        count = payload["added"]
                        if type(count) is int and count >= 0 and isinstance(payload["violations"], list) and bool(payload["violations"]) == bool(scope):
                            added = count
                            gate_error = False
                    except (ValueError, TypeError, KeyError):
                        pass
            # The private index captures new files, deletions and committed edits together.
            trial_git(tree, local_env, "add", "-A", "--", ".")
            patch = trial_git(tree, local_env, "diff", "--cached", "--binary", "--full-index", "--no-ext-diff",
                              "--no-textconv", "--no-renames", base, "--")
            if added is None:
                stats = trial_git(tree, local_env, "diff", "--cached", "--no-renames", "--numstat", "-z", base, "--")
                added = sum(int(n) for entry in stats.split(b"\0") if entry
                            for n in [entry.split(b"\t", 1)[0]] if n != b"-")
            if scope == 0 and not gate_error:
                # The test may create coverage files or rewrite a tracked fixture.
                # Preserve the coder's exact tree for the patch and any follow-up.
                with tempfile.TemporaryDirectory(prefix="coders-test-") as test_dir:
                    shutil.copytree(tree, test_dir, symlinks=True, dirs_exist_ok=True)
                    test_exit, failure = trial_process(test, Path(test_dir), local_env, b"", args.timeout)
            outcome = measured_outcome(cli, scope, test_exit, gate_error)
            rounds.append(dict(version=2, trial=True, task=args.task, coder=args.coder,
                               run="trial/" + args.coder, round=number, cli_exit=cli, scope_exit=scope,
                               test_exit=test_exit, kept=False, added=added, outcome=outcome,
                               seconds=round(time.monotonic() - started)))
            if outcome != "test-failed" or test_exit in (124, 127):
                break
            prompt = brief + b"\n\nFocused test output:\n" + failure
    return rounds, logs, patch


COMPARISON = HERE.with_name("trial_comparison.py")


def compare(action, *args):
    module = runpy.run_path(str(COMPARISON), init_globals={"coders": globals()})
    try:
        return module[action](*args)
    except module["Excluded"] as exc:
        raise ValueError("comparison refused: " + str(exc)) from None
    except module["INVALID"]:
        raise ValueError("comparison refused: invalid evidence") from None


def import_trial(root, phase, path, settings, args):
    path = root / path
    if path.resolve() != path or phase not in path.parents or path.name != "result.json":
        raise ValueError("expected a trial result in the selected phase")
    result = json.loads(path.read_text(encoding="utf-8"))
    fields = {"version", "task", "coder", "primary", "base", "brief_sha256", "patch_sha256", "transcript_sha256", "rounds"}
    if not isinstance(result, dict) or result.keys() != fields:
        raise ValueError("invalid trial result fields")
    if not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", result["base"]):
        raise ValueError("invalid trial base object id")
    if not re.fullmatch(r"[a-f0-9]{64}", result["brief_sha256"]):
        raise ValueError("invalid trial brief digest")
    folder = trial_folder(phase, result["task"], result["coder"])
    if path.parent != folder or type(result["version"]) is not int or result["version"] != 1:
        raise ValueError("invalid trial result location or version")
    patch = folder / "trial.patch"
    if patch.is_symlink() or hashlib.sha256(patch.read_bytes()).hexdigest() != result["patch_sha256"]:
        raise ValueError("trial patch digest mismatch")
    rows = result["rounds"]
    if not isinstance(rows, list) or len(rows) not in (1, 2):
        raise ValueError("expected one or two trial rounds")
    digests = result["transcript_sha256"]
    if not isinstance(digests, list) or len(digests) != len(rows) or not all(re.fullmatch(r"[a-f0-9]{64}", h) for h in digests):
        raise ValueError("invalid trial transcript digests")
    for i, row in enumerate(rows, 1):
        validate_round(row, settings["tools"])
        if (row["version"], row["task"], row["coder"], row["round"]) != (2, result["task"], result["coder"], i):
            raise ValueError("trial result and round identities disagree")
    if len(rows) == 2 and (rows[0]["outcome"] != "test-failed" or rows[0]["test_exit"] in (124, 127)):
        raise ValueError("only a failing test gets a follow-up")
    def prepare(ledger):
        return compare("prepare", root, phase, args, result, ledger)
    store_rounds(root, phase / ROUND_FILE, rows, settings, idempotent=True,
                 evidence=prepare if args.primary_tree else None)
    return dict(imported=len(rows))


def trial(root, args, settings):
    phase = round_path(root, args.phase_dir, settings).parent
    if args.primary_tree is not None or args.primary_test_exit is not None:
        if not args.import_result or not args.primary_tree or args.primary_test_exit is None:
            raise ValueError("supply --primary-tree and --primary-test-exit only with --import-result")
    if args.contract == "":
        raise ValueError("empty --contract path")
    if args.contract is not None and args.import_result:
        raise ValueError("the trial receipt selects the contract at import")
    if args.import_result:
        return import_trial(root, phase, args.import_result, settings, args)
    task_id(args.task)
    if not args.primary:
        raise ValueError("--primary is required")
    if not settings["pool_script"] or not settings["pool_script"].is_file():
        return dict(selected=[])
    policy = sibling_json(root, settings["pool_script"], "show", "--json").get("trials")
    if not policy:
        return dict(selected=[])
    roster = trial_candidates(policy, args.task, args.primary, args.request)
    if not roster or not policy["max_runs_per_phase"]:
        return dict(selected=[])
    # Ordinary trials also accept a bare tool. A matched contract requires the full identity.
    name = args.primary if "/" in args.primary else args.primary + "/default"
    primary = coder_name(parse_trailer(name, settings["tools"]))
    ledger = read_rounds(phase / ROUND_FILE, settings["history_tools"])
    def available(reserve=None):
        return available_trials(root, phase, args.task, roster, policy["max_runs_per_phase"], ledger, reserve)
    if args.coder is not None:
        if "/" not in args.coder:
            args.coder += "/default"
        roster = [c for c in roster if c == args.coder]
    selected = available()
    if args.coder is None:
        return dict(selected=selected, directories=[str(trial_folder(phase, args.task, c).relative_to(root)) for c in selected])
    if args.coder not in selected:
        return dict(selected=[])
    parse_trailer(args.coder, settings["tools"])
    command, test = trial_argv(args.command, "--command"), trial_argv(args.test, "--test")
    tool, model = args.coder.split("/", 1)
    if command[0] != tool:
        raise ValueError("trial command must invoke the selected tool")
    model_args = [command[i + 1:i + 2] for i, arg in enumerate(command) if arg in ("-m", "--model")]
    if (model != "default" and model_args != [["{model}"]]) or (model == "default" and model_args):
        raise ValueError("use one -m or --model {model} for a named model, none for the CLI default")
    if any(arg.startswith("--model=") or arg.startswith("-m") and not arg.startswith("--") and arg != "-m" for arg in command):
        raise ValueError("use separate arguments for the model selector")
    if not args.allow or args.max_added is None or args.max_added < 0 or args.timeout <= 0:
        raise ValueError("supply --allow, a nonnegative --max-added and a positive --timeout")
    if not args.base or not args.brief or not settings["scope_script"] or not settings["scope_script"].is_file():
        raise ValueError("trial needs a base, a brief and the scope gate")
    base = git(root, "rev-parse", "--verify", "--end-of-options", args.base + "^{commit}").decode().strip()
    brief = (root / args.brief).read_bytes()
    if "{brief}" in command:
        brief.decode()
    folder = trial_folder(phase, args.task, args.coder)
    record = None
    if args.contract is not None or COMPARISON.is_file() and (root / "contract.json").is_file():
        record = compare("admission", root, args, base, brief, test, folder, primary)
    if folder.exists() or args.coder not in available(args.coder):
        return dict(selected=[])
    print("trial evidence: " + str(folder.relative_to(root)), file=sys.stderr, flush=True)
    folder.parent.mkdir(parents=True, exist_ok=True)
    common = root / os.fsdecode(git(root, "rev-parse", "--git-common-dir").rstrip(b"\n"))
    log_dir = common / "coders-trial-logs" / folder.relative_to(root)
    def terminate(signum, frame):
        raise SystemExit(128 + signum)

    previous_term = signal.signal(signal.SIGTERM, terminate)
    previous_int = signal.signal(signal.SIGINT, terminate)
    try:
        rounds, logs, patch = execute_trial(root, args, settings, base, command, test, brief, log_dir)
    finally:
        signal.signal(signal.SIGINT, previous_int)
        signal.signal(signal.SIGTERM, previous_term)
    result = dict(version=1, task=args.task, coder=args.coder, primary=args.primary, base=base,
                  brief_sha256=hashlib.sha256(brief).hexdigest(), patch_sha256=hashlib.sha256(patch).hexdigest(),
                  transcript_sha256=logs, rounds=rounds)
    with tempfile.TemporaryDirectory(dir=folder.parent) as staged:
        stage = Path(staged) / "run"
        stage.mkdir()
        (stage / "trial.patch").write_bytes(patch)
        (stage / "result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        if record:
            record.update(workspace_sha256=args.workspace_sha256,
                          result_sha256=hashlib.sha256((stage / "result.json").read_bytes()).hexdigest())
            (stage / "comparison-run.json").write_text(json.dumps(record), encoding="utf-8")
        stage.rename(folder)
    return dict(selected=[args.coder], result=str((folder / "result.json").relative_to(root)))


def trial_report(phases):
    counts = defaultdict(Counter)
    for ledger in phases.values():
        last = {}
        for row in ledger.values():
            key = (row["task"], row["run"])
            if key not in last or row["round"] > last[key]["round"]:
                last[key] = row
        for (task, run), row in last.items():
            if run == "primary":
                continue
            c = counts[row["coder"]]
            c["runs"] += 1
            c["ok"] += int(row.get("test_exit") == 0 and row["scope_exit"] == 0)
            c["unmeasured"] += int(row["version"] == 1)
            primary = last.get((task, "primary"))
            if primary:
                c["paired"] += 1
                c["primary"] += primary["added"]
                c["trial"] += row["added"]
    return [dict(coder=coder, runs=c["runs"], unmeasured=c["unmeasured"], paired=c["paired"],
                 paired_primary_added=c["primary"], paired_trial_added=c["trial"],
                 success=dict(numerator=c["ok"], denominator=measured, rate=c["ok"] / measured if measured else None))
            for coder, c in sorted(counts.items()) for measured in [c["runs"] - c["unmeasured"]]]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("stamp")
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--tool")
    source.add_argument("--from-pool")
    source.add_argument("--repairs", action="append")
    source.add_argument("--task")
    source.add_argument("--human", action="store_true")
    p.add_argument("--model")
    p.add_argument("--pool-model", help="configured model to select in the pool")
    p.add_argument("--effort")
    p.add_argument("--cli-version", default="auto")
    p = sub.add_parser("check")
    bounds = p.add_mutually_exclusive_group(required=True)
    bounds.add_argument("--base")
    bounds.add_argument("--all", action="store_true")
    p.add_argument("--phase-dir")
    p.add_argument("--pending", type=Path)
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("who")
    p.add_argument("paths", nargs="*")
    p.add_argument("--by", choices=["component", "file", "folder"])
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("report")
    source = p.add_mutually_exclusive_group()
    source.add_argument("--phase-dir")
    source.add_argument("--wave", help="compare a retained milestone wave packet")
    p.add_argument("--since")
    p.add_argument("--by", choices=["coder", "component"], default="coder")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("round")
    for name in ("phase-dir", "task", "coder"):
        p.add_argument("--" + name, required=True)
    for name in ("round", "scope-exit", "added", "seconds"):
        p.add_argument("--" + name, required=True, type=int)
    p.add_argument("--run", default="primary")
    p.add_argument("--outcome", required=True, choices=ROUND_OUTCOMES)
    kept = p.add_mutually_exclusive_group(required=True)
    kept.add_argument("--kept", action="store_true")
    kept.add_argument("--discarded", dest="kept", action="store_false")
    p.add_argument("--replace", action="store_true")
    p = sub.add_parser("trial", help="preview or run a local opt-in coder trial, or import its result")
    p.add_argument("--phase-dir", required=True)
    for name in ("task", "primary", "coder", "base", "brief", "command", "test", "import-result"):
        p.add_argument("--" + name)
    p.add_argument("--contract")
    p.add_argument("--primary-tree")
    p.add_argument("--primary-test-exit", type=int)
    p.add_argument("--request", action="store_true")
    p.add_argument("--one-round", action="store_true")
    p.add_argument("--allow", action="append")
    p.add_argument("--max-added", type=int)
    p.add_argument("--timeout", type=int, default=300)
    p = sub.add_parser("versions")
    cadence = p.add_mutually_exclusive_group()
    cadence.add_argument("--due", action="store_true")
    cadence.add_argument("--evidence-issue", metavar="NUMBER",
                         help="Start an owner-requested evidence issue with at most one no-edit turn")
    p.add_argument("--model", help="Exact issue model (required for Claude Code, defaults to the CLI selection for Codex)")
    cadence.add_argument("--answered", choices=["keep", "update", "later"])
    p.add_argument("--driver", choices=["codex", "claude"])
    p.add_argument("--no-latest", action="store_true")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        root = Path(os.fsdecode(git(Path.cwd(), "rev-parse", "--show-toplevel").removesuffix(b"\n")))
        if args.cmd == "versions" and args.evidence_issue is not None:
            return evidence_issue(root, args)
        if args.cmd == "versions" and args.model is not None:
            raise ValueError("--model requires --evidence-issue")
        settings = load_settings(root)
        if args.cmd == "versions":
            return versions(root, args, settings)
        if args.cmd == "trial":
            print(json.dumps(trial(root, args, settings)))
        elif args.cmd == "round":
            write_round(root, args, settings)
        elif args.cmd == "stamp":
            print(stamp(root, args, settings))
        elif args.cmd == "report":
            phases = {} if args.wave else read_phase_rounds(root, args.phase_dir, settings)
            if args.wave:
                if args.since or args.by != "coder":
                    raise ValueError("wave comparison does not take Git history filters")
                report = dict(comparison=compare("wave", root, args.wave))
            else:
                report = report_rows(root, args.since, args.by, settings)
            if phases:
                report["rounds"] = round_report(phases)
                trials = trial_report(phases)
                if trials:
                    report["trials"] = trials
                    if args.phase_dir and COMPARISON.is_file():
                        phase, ledger = next(iter(phases.items()))
                        report["comparison"] = compare("roadmap", root, root / phase, ledger)
            if args.json:
                print(json.dumps(report))
            else:
                if not args.wave:
                    print_report(report)
                if phases:
                    print_round_report(report["rounds"])
                if "trials" in report:
                    print("trial coder\truns\tsuccess\tpaired tasks\tprimary added\ttrial added\tunmeasured")
                    for row in report["trials"]:
                        rate = row["success"]
                        percent = f"{rate['rate']:.1%}" if rate["rate"] is not None else "undefined"
                        share = f"{rate['numerator']}/{rate['denominator']} ({percent})"
                        print(row["coder"], row["runs"], share, row["paired"], row["paired_primary_added"],
                              row["paired_trial_added"], row["unmeasured"], sep="\t")
                if "comparison" in report:
                    print("Matched comparison", json.dumps(report["comparison"], sort_keys=True))
        elif args.cmd == "check":
            phase_tasks = set() if args.phase_dir else None
            rows, n = check_rows(root, args.base, args.pending, settings, phase_tasks)
            if args.phase_dir:
                rows.extend(check_round_commits(root, args.phase_dir, phase_tasks, settings))
            if args.json:
                print(json.dumps(rows))
            else:
                for row in rows:
                    print(f"fail: {row['commit'][:12]} {row['subject']} — {row['why']} ({row['first_path']!r})")
                bounds = f" after {args.base}" if args.base else ""
                print(f"check: {n} commit(s) checked{bounds}, {len(rows)} refused")
            return int(bool(rows))
        else:
            rows, skipped = who_rows(root, args.paths, args.by, settings)
            if args.json:
                print(json.dumps(rows))
            else:
                print("group\tcoder\tlines")
                for row in rows:
                    inferred = " (inferred)" if row["inferred"] else ""
                    print(f"{row['group']}\t{row['coder']}{inferred}\t{row['lines']}")
            out = sys.stderr if args.json else sys.stdout
            if skipped:
                print(f"skipped: {skipped} file(s)", file=out)
            if git(root, "status", "--porcelain", "-z"):
                print("note: the working tree differs from HEAD; components are the working tree's", file=out)
        return 0
    except (ValueError, OSError, KeyError, TypeError, sqlite3.Error) as exc:
        print(f"coders: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
