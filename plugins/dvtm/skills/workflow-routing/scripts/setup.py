"""Preview, install and inspect dev-tools workflow routing for one Git worktree."""

import argparse
import difflib
import hashlib
import json
import os
import re
import runpy
import stat
import subprocess
import sys
import tempfile

if sys.version_info < (3, 11):
    sys.stderr.write("workflow routing needs Python 3.11 or newer; use the delivered dvt-python launcher.\n")
    raise SystemExit(2)

from pathlib import Path

SETTINGS = ".devtools/workflow-routing.json"
WRITE_GUARD = "write_guard"
POLICY = ".devtools/project.md"
NAMESPACES = {"phase": "dvtp", "milestone": "dvtm"}
DISCOVERY = {"codex": (".agents/skills", ".codex/skills"), "claude": (".claude/skills",)}
DELIVERY = ("plugin", "sync", "disabled")
ROUTE_SKILLS = {
    "phase": ("process-phase", "workflow-routing", "route-roadmap-phase"),
    "milestone": ("process-phase", "workflow-routing", "start-milestone", "process-milestone"),
}
MIN_ROUTING_VERSION = (0, 1, 90)
PHASE_DELIVERY_PATHS = {"skill_roots", "agents_dir", "process_skill", "capabilities_script"}
PHASE_SHARED_PATHS = {"planning_dir", "acceptance_dir", "golden_dir", "components_catalog", "capabilities_target"}

BEGIN = b"<!-- dev-tools workflow routing -->"
END = b"<!-- /dev-tools workflow routing -->"
TRIAL = (
    "Register every proposed trial with `trial --new` as described in the "
    "process-phase trials reference."
)
GIT = ("git", "rev-parse", "--show-toplevel")
READER = """
import json, runpy, sys
module = runpy.run_path(sys.argv[1], run_name="_dvt_routing_reader")
loader = module.get("load_runtime_settings", module["load_settings"])
print(json.dumps([loader(), str(module["SETTINGS_FILE"])]))
"""


class Conflict(ValueError):
    """A selected route needs adopter action."""


class InvalidInput(ValueError):
    """An unsafe path or invalid settings document was supplied."""


def repository(path):
    proc = subprocess.run(GIT, cwd=path, capture_output=True, text=True)
    if proc.returncode:
        raise InvalidInput("choose an existing Git worktree")
    return Path(proc.stdout.strip()).resolve()


def inside(root, path):
    candidate = root / path
    resolved = candidate.resolve()
    if not resolved.is_relative_to(root):
        raise InvalidInput(f"path escapes its delivery root: {candidate}")
    return resolved


def read_object(path):
    try:
        hooks = runpy.run_path(str(Path(__file__).with_name("hook_setup.py")))
        return hooks["document"](path.read_bytes(), str(path))
    except (OSError, UnicodeError, ValueError) as error:
        raise InvalidInput(f"cannot read {path}: {type(error).__name__}") from error


def read_config(root):
    path = inside(root, SETTINGS)
    if not path.exists():
        return None
    value = read_object(path)
    routes = value.get("delivery")
    if (set(value) - {WRITE_GUARD} != {"version", "workflow", "delivery"}
            or (WRITE_GUARD in value and value[WRITE_GUARD] is not True)
            or type(value["version"]) is not int
            or value["version"] != 1 or value["workflow"] not in tuple(NAMESPACES)
            or not isinstance(routes, dict) or set(routes) != set(DISCOVERY)
            or any(item not in DELIVERY for item in routes.values())):
        raise InvalidInput(f"invalid workflow routing schema: {SETTINGS}")
    return value


def chosen_config(root, args):
    previous = read_config(root)
    if args.action == "doctor":
        if previous is None:
            raise Conflict("workflow routing has not been set up in this worktree")
        return previous
    if previous and previous["workflow"] != args.workflow:
        raise Conflict("selected workflow conflicts with the existing routing setup")
    routes = {
        name: getattr(args, name) or (previous["delivery"][name] if previous else "disabled")
        for name in DISCOVERY
    }
    if not previous and all(value == "disabled" for value in routes.values()):
        raise Conflict("select at least one active harness")
    config = {"version": 1, "workflow": args.workflow, "delivery": routes}
    guard = args.write_guard if args.write_guard is not None else (previous or {}).get(WRITE_GUARD)
    if guard:
        config[WRITE_GUARD] = True
    return config


def plugin_install(root, harness, workflow, requested, *, diagnostics=None):
    invoking = None
    if harness == "claude" and os.environ.get("CLAUDE_PLUGIN_ROOT"):
        calling_plugin = Path(os.environ["CLAUDE_PLUGIN_ROOT"]).resolve()
        if Path(__file__).resolve().is_relative_to(calling_plugin):
            invoking = calling_plugin
    if requested and invoking and requested.resolve() != invoking:
        raise Conflict(f"{harness}: explicit root conflicts with the invoking plugin")
    if not requested and invoking is None:
        raise Conflict(f"{harness}: supply --{harness}-plugin-root for the installed workflow")
    installed = requested.resolve() if requested else invoking
    manifest = inside(installed, ".claude-plugin/plugin.json")
    try:
        document = read_object(manifest)
    except InvalidInput as error:
        raise Conflict(f"{harness}: cannot read the selected plugin manifest") from error
    version = document.get("version", "")
    if document.get("name") in ("dvt-phase", "dvt-milestone"):
        raise Conflict(f"{harness}: obsolete plugin {document['name']}; install {NAMESPACES[workflow]}@dvt first")
    parsed = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", version) if isinstance(version, str) else None
    if (document.get("name") != NAMESPACES[workflow]
            or document.get("repository") != "https://github.com/vasiloglou/dev-tools"
            or parsed is None or tuple(map(int, parsed.groups())) < MIN_ROUTING_VERSION):
        raise Conflict(f"{harness}: incompatible or obsolete plugin at {manifest}")
    print(f"{harness}: plugin {document['name']} {version} ({'explicit' if requested else 'invoking root'})",
          file=diagnostics)
    directory = inside(installed, "skills/process-phase")
    for relative in route_files(workflow, harness):
        if not inside(installed, directory.parent / relative).is_file():
            raise Conflict(f"{harness}: plugin delivery is incomplete: {relative}")
    return installed, directory, inside(root, POLICY)


def sync_install(root, harness, workflow):
    receipt = inside(root, ".devtools-receipt.json")
    if not receipt.is_file():
        raise Conflict(f"{harness}: sync delivery is missing; apply dev-tools sync first")
    files = read_object(receipt).get("files", {})
    if not isinstance(files, dict):
        raise Conflict(f"{harness}: sync receipt has no file inventory")
    origin = f"skills/{workflow}/process-phase/SKILL.md"
    candidates = [
        Path(path).parent for path, record in files.items()
        if isinstance(record, dict) and record.get("origin") == origin
        and any(Path(path).is_relative_to(prefix) for prefix in DISCOVERY[harness])
    ]
    if len(candidates) != 1:
        raise Conflict(f"{harness}: expected one synced {workflow} workflow; reconcile the sync receipt")
    skill = inside(root, candidates[0])
    for relative in route_files(workflow, harness):
        delivered = candidates[0].parent / relative
        path = inside(root, delivered)
        record = files.get(delivered.as_posix())
        if (not path.is_file() or not isinstance(record, dict)
                or record.get("origin") != route_origin(workflow, relative)
                or hashlib.sha256(path.read_bytes()).hexdigest() != record.get("sha256")):
            raise Conflict(f"{harness}: synced delivery differs from its receipt: {delivered}; apply dev-tools sync")
    policy = skill / "references/project.md"
    if not policy.exists():
        policy = root / POLICY
    return root, skill, inside(root, policy)


def route_files(workflow, harness):
    yield from (f"{name}/SKILL.md" for name in ROUTE_SKILLS[workflow])
    yield from (f"workflow-routing/scripts/{name}.py" for name in ("setup", "hook_setup", "prompt"))
    yield "process-phase/scripts/review_tool.py"
    if workflow == "milestone":
        yield "process-phase/references/routing-planning-root.md"
    else:
        yield "process-phase/scripts/phase_tool.py"
        if harness == "codex":
            yield "process-phase/agents/openai.yaml"
            yield "route-roadmap-phase/agents/openai.yaml"


def route_origin(workflow, path):
    skill = path.split("/", 1)[0]
    return f"skills/{workflow}/{path}" if skill in {"process-phase", "start-milestone", "process-milestone"} else f"skills/{path}"


def read_runtime_settings(root, script):
    try:
        result = subprocess.run(
            [sys.executable, "-I", "-B", "-c", READER, str(script)],
            cwd=root, capture_output=True, text=True, timeout=15,
        )
        if result.returncode:
            raise ValueError
        values, source = json.loads(result.stdout)
        if not isinstance(values, dict) or not isinstance(source, str):
            raise ValueError
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        raise Conflict(f"cannot determine effective settings from {script}") from error
    return values, source


def runtime_settings(root, skill_root, artifact, workflow):
    review_script = inside(artifact, skill_root / "scripts/review_tool.py")
    review, review_source = read_runtime_settings(root, review_script)
    shared = {f"review.{key}": value for key, value in review.items()}
    sources = [review_source]
    if workflow == "phase":
        phase_script = inside(artifact, skill_root / "scripts/phase_tool.py")
        settings, source = read_runtime_settings(root, phase_script)
        sources.append(source)
        # A synced phase reader matches changed rule paths literally against
        # process_skill. A missing, aliased or absolute path silently skips them.
        if artifact == root and settings["process_skill"] != skill_root.relative_to(root).as_posix():
            raise Conflict(f"process_skill in {source} must match the synced process-phase directory")
        for key in PHASE_DELIVERY_PATHS:
            value = settings[key]
            paths = value if isinstance(value, list) else [value]
            for path in filter(None, paths):
                inside(root, path)
        for key, value in settings.items():
            if key in PHASE_SHARED_PATHS:
                shared[key] = str(inside(root, value).relative_to(root))
            elif key not in PHASE_DELIVERY_PATHS:
                shared[key] = value
    else:
        marker = inside(artifact, skill_root / "references/routing-planning-root.md")
        root_name = marker.read_text(encoding="utf-8").strip()
        if not root_name:
            raise Conflict(f"empty planning_dir marker: {marker}")
        shared["planning_dir"] = str(inside(root, root_name).relative_to(root))
    return shared, ", ".join(sources)


def active_routes(root, config, args):
    routes = {}
    workflow = config["workflow"]
    for harness in DISCOVERY:
        delivery = config["delivery"][harness]
        requested = getattr(args, f"{harness}_plugin_root", None)
        if requested and delivery != "plugin":
            raise InvalidInput(f"{harness}: plugin root supplied for {delivery} delivery")
        if delivery == "disabled":
            continue
        if delivery == "plugin":
            artifact, directory, policy = plugin_install(root, harness, workflow, requested)
            for prefix in DISCOVERY[harness]:
                for name in set(ROUTE_SKILLS["phase"] + ROUTE_SKILLS["milestone"]):
                    if (root / prefix / name / "SKILL.md").is_file():
                        raise Conflict(f"{harness}: competing local workflow skill in {prefix}/{name}")
        else:
            artifact, directory, policy = sync_install(root, harness, workflow)
            for prefix in DISCOVERY[harness]:
                for name in ROUTE_SKILLS[workflow]:
                    other = root / prefix / name / "SKILL.md"
                    if other.is_file() and other.resolve() != (directory.parent / name / "SKILL.md").resolve():
                        raise Conflict(f"{harness}: competing local workflow skill in {prefix}/{name}")
        if not inside(artifact, directory / "SKILL.md").is_file() or not policy.is_file():
            raise Conflict(f"{harness}: workflow skill or project policy is missing")
        settings, source = runtime_settings(root, directory, artifact, workflow)
        routes[harness] = (directory, policy, settings, source)
    if len(routes) == 2:
        codex, claude = routes["codex"], routes["claude"]
        if codex[1] != claude[1]:
            raise Conflict("project policy paths differ between Codex and Claude Code")
        differing = sorted(key for key in codex[2].keys() | claude[2].keys()
                           if codex[2].get(key) != claude[2].get(key))
        if differing:
            raise Conflict(f"effective settings differ ({', '.join(differing)}): {codex[3]} and {claude[3]}")
    return routes


def original(path):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise InvalidInput(f"unsafe routing file: {path.name}")
    try:
        return path.read_bytes(), stat.S_IMODE(path.stat().st_mode)
    except FileNotFoundError:
        return b"", None


def instruction_lines(content, *, imports=False):
    """Yield original offsets, lines and block starts outside Markdown code."""
    fence = None
    comment = False
    offset = 0
    # Track content indentation and marker type for list and quote containers.
    containers = []
    empty_item = None
    paragraph = False
    quote = re.compile(rb" {0,3}> ?")
    bullet = re.compile(rb" {0,3}(?:[-+*]|[0-9]{1,9}[.)])(?= |$)")
    interrupting_item = re.compile(rb" {0,3}(?:[-+*]|0{0,8}1[.)]) +\S")
    heading = re.compile(rb" {0,3}#{1,6}(?: |$)")
    opener = re.compile(rb" {0,3}(`{3,}(?!`)(?=[^`]*$)|~{3,})")
    thematic = re.compile(rb" {0,3}([-*_])(?: *\1){2,} *")
    for line in content.splitlines(keepends=True):
        ordinary = line.rstrip(b"\r\n").expandtabs(4)
        lazy = False
        for depth, (width, kind) in enumerate(containers):
            if width is None and (prefix := quote.match(ordinary)):
                ordinary = ordinary[prefix.end():]
            elif width and (ordinary.startswith(b" " * width) if ordinary.strip() else depth != empty_item):
                ordinary = ordinary[width:]
            else:
                # A paragraph can continue without the container prefix unless
                # the new line interrupts it with a different block.
                item = bullet.match(ordinary)
                sibling = item and item[0][-1:] == kind
                if paragraph and ordinary.strip() and not (
                    quote.match(ordinary) or sibling or interrupting_item.match(ordinary)
                    or heading.match(ordinary) or thematic.fullmatch(ordinary)
                    or opener.match(ordinary) or re.match(rb" {0,3}<!--", ordinary)
                ):
                    if item:
                        # A different marker may continue the same paragraph
                        # without carrying the old indentation into later blocks.
                        del containers[depth:]
                    lazy = True
                    break
                # A fence cannot outlive its list item or blockquote. Blank
                # lines continue list items but need a marker inside quotes.
                del containers[depth:]
                comment = False
                fence = None
                paragraph = False
                break
        # Only the first continuation of an empty item must be nonblank.
        empty_item = None
        if fence is None and not comment:
            # Thematic breaks take precedence over list markers at every depth.
            while not thematic.fullmatch(ordinary):
                if prefix := quote.match(ordinary):
                    containers.append((None, b">"))
                    ordinary = ordinary[prefix.end():]
                elif prefix := bullet.match(ordinary):
                    if paragraph and not interrupting_item.match(ordinary):
                        break
                    rest = ordinary[prefix.end():]
                    if not rest.strip():
                        empty_item = len(containers)
                    spaces = len(rest) - len(rest.lstrip(b" "))
                    # An empty item or indented code uses one column of padding.
                    padding = spaces if rest.strip() and spaces <= 4 else 1
                    containers.append((prefix.end() + padding, prefix[0][-1:]))
                    ordinary = rest[padding:]
                else:
                    break
                paragraph = False
        # HTML comments end paragraphs in both files. Only the routing
        # writer needs the original opening line to recognize its delimiters.
        if fence is None and (comment or re.match(rb" {0,3}<!--", ordinary)):
            if not imports and not comment:
                yield offset, line, True
            end = ordinary.find(b"-->")
            comment = end < 0
            paragraph = False
            if comment:
                offset += len(line)
                continue
            # The tail is inline text, never a new block opener.
            tail = ordinary[end + 3:]
            if imports and tail.strip():
                yield offset, tail + b"\n", True
            offset += len(line)
            continue
        if fence is not None:
            closing = ordinary.strip(b" ")
            if (not ordinary.startswith(b"    ") and len(closing) >= len(fence)
                    and not closing.strip(fence[:1])):
                fence = None
        elif marker := opener.match(ordinary):
            fence = marker[1]
            paragraph = False
        elif paragraph or not ordinary.startswith((b"    ", b"\t")):
            underline = paragraph and not lazy and re.fullmatch(rb" {0,3}(?:=+|-+) *", ordinary)
            boundary = (not ordinary.strip() or heading.match(ordinary)
                        or thematic.fullmatch(ordinary) or underline)
            yield offset, ordinary + b"\n" if imports else line, not paragraph or bool(boundary)
            paragraph = not boundary
        offset += len(line)
    if comment:
        raise Conflict("close the HTML comment before applying routing guidance")
    if fence is not None:
        raise Conflict("close the Markdown code fence before applying routing guidance")


def section_offsets(agents):
    boundaries = []
    for offset, line, _ in instruction_lines(agents):
        label = line.strip()
        if label.startswith((b"<!-- dev-tools workflow routing", b"<!-- /dev-tools workflow routing")):
            if label not in (BEGIN, END):
                raise Conflict("malformed routing delimiter in AGENTS.md")
            boundaries.append((label, offset + line.index(label)))
    if not boundaries:
        return None
    if [label for label, _ in boundaries] != [BEGIN, END]:
        raise Conflict("malformed, duplicate or out-of-order routing sections in AGENTS.md")
    return boundaries[0][1], boundaries[1][1] + len(END)


def claude_imports(content):
    # A code span may continue on a following line within the same paragraph.
    visible_lines = bytearray()
    for _, raw, block_start in instruction_lines(content, imports=True):
        if block_start:
            visible_lines.extend(b"\n\n")
        visible_lines.extend(raw)
    # Definitions can precede a paragraph but cannot interrupt one. Consume
    # only complete definitions, including a destination or title on the next line.
    reference = re.compile(
        rb""" {0,3}\[(?!\s*\])(?:[^\[\]\\]|\\.){1,999}\]: *(?:\n *)?"""
        rb"""(?:<(?:[^<>\\\n]|\\.)*>|[^\s<>]+)"""
        rb"""(?s:(?:(?: +| *\n *)(?:"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\((?:[^()\\]|\\.)*\)))?) *(?:\n|$)""")
    for line in re.split(rb"\n[ ]*\n", bytes(visible_lines)):
        line = line.lstrip(b"\n")
        pos = 0
        while definition := reference.match(line, pos):
            pos = definition.end()
        line = line[pos:]
        # Pair maximal runs of equal length. Shorter runs are code content.
        spans = list(re.finditer(rb"`+", line))
        following = {}
        pairs = {}
        for mark in reversed(spans):
            width = len(mark[0])
            before = mark.start()
            while before and line[before-1:before] == b"\\":
                before -= 1
            # Outside a span a backslash escapes only the first backtick.
            # Inside it, every backslash is literal, including before a closer.
            escaped = (mark.start() - before) % 2
            if width - escaped in following:
                pairs[mark.start() + escaped] = following[width - escaped]
            following[width] = mark.end()
        visible, start = [], 0
        # Consume the first opener, so backticks in a comment and comment
        # markers in a code span cannot hide later imports.
        for token in re.finditer(rb"<!--|`+", line):
            opening = token.start()
            if opening < start:
                continue
            if token[0] == b"<!--":
                before = opening
                while before and line[before-1:before] == b"\\":
                    before -= 1
                if (opening - before) % 2:
                    continue
                end = line.find(b"-->", token.start() + 2)
                if end < 0:
                    continue
                end += 3
            else:
                end = pairs.get(opening) or pairs.get(opening + 1)
                if end is None:
                    continue
            visible.append(line[start:opening])
            start = end
        line = b" ".join([*visible, line[start:]])
        yield from re.finditer(rb"(?<![\w@/(])@(?:\./)?AGENTS\.md(?=$|\s|`)", line)


def render_guidance(root, config, routes, agents, claude):
    section = section_offsets(agents)
    begin, end = section or (len(agents), len(agents))
    outside = agents[:begin] + agents[end:]
    if not routes:
        # An existing Claude import may belong to the adopter.
        return outside, claude
    workflow = config["workflow"]
    lines = [
        "Use the route for the current harness. Open the owning skill before gathering task evidence "
        "or taking workflow actions. Read the installed owning skill in its own tool call and wait for the result. "
        "Read the entire skill, then follow its procedure and the repository policy.",
        "Read each authoritative file in a separate tool call from its exact path. This includes project policy, "
        "plans, specs, approval records, current state and user-supplied local inputs. Use the native file reader "
        "or a standalone command such as `cat PATH` and wait for the result before acting or answering. "
        "Give a workflow's prescribed inspection or status command its own call too. Keep these calls separate "
        "from discovery, searches, pipelines, conditionals and other commands. "
        "Use the same direct reads when answering read-only questions.",
    ]
    for harness, (directory, policy, settings, _) in routes.items():
        if config["delivery"][harness] == "plugin":
            namespace = NAMESPACES[workflow]
            skill = lambda name: f"`{namespace}:{name}`"
        else:
            skill = lambda name: f"`{directory.parent.relative_to(root) / name / 'SKILL.md'}`"
        line = f"- {harness}:"
        if workflow == "phase":
            line += f" If the owner explicitly invokes {skill('process-phase')}, open it first and follow its gates."
            line += f" For requests to start, resume or advance a roadmap phase, open {skill('route-roadmap-phase')} for read-only intake."
        else:
            line += (f" For milestone planning or resumption of a plan, open {skill('start-milestone')}. "
                     f"For a named milestone run, open {skill('process-milestone')}. "
                     f"For a numbered phase, open {skill('process-phase')}.")
        line += (f" For issue triage, PR review and hand-off, open {skill('handle-issue')}, "
                 f"{skill('review-pr')} and {skill('dev-handoff')} respectively "
                 f"when installed. For takeover, open {skill('dev-takeover')} when installed. "
                 f"Follow `{policy.relative_to(root)}`.")
        lines.append(line)
    lines.append("Follow applicable subtree instructions and project lanes. Explicit read-only requests "
                 "for current repository or phase facts can be answered directly from the relevant files.")
    if workflow == "phase":
        lines.append(TRIAL)
    block = BEGIN + b"\n" + "\n".join(lines).encode() + b"\n" + END
    if workflow == "phase" and any(
        TRIAL.encode() in b" ".join(b" ".join(line for _, line, _ in instruction_lines(doc, imports=is_claude)).split())
        for doc, is_claude in ((outside, False), (claude, True))
    ):
        block = block.replace((TRIAL + "\n").encode(), b"")
    if section:
        agents = agents[:begin] + block + agents[end:]
    else:
        agents += (b"" if not agents else b"\n" if agents.endswith(b"\n") else b"\n\n") + block + b"\n"
    imports = list(claude_imports(claude))
    if len(imports) > 1:
        raise Conflict("ambiguous AGENTS.md imports in CLAUDE.md")
    if not imports:
        claude += (b"" if not claude else b"\n" if claude.endswith(b"\n") else b"\n\n") + b"@AGENTS.md\n"
    return agents, claude


def atomic_write(path, content, mode):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as out:
            out.write(content)
            if mode is None:
                mask = os.umask(0o077)
                os.umask(mask)
                mode = 0o644 & ~mask
            os.fchmod(out.fileno(), mode)
            out.flush()
            os.fsync(out.fileno())
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def configure(root, args):
    paths = {name: inside(root, name) for name in ("AGENTS.md", "CLAUDE.md", SETTINGS)}
    for name, path in paths.items():
        if path != root / name:
            raise InvalidInput(f"refusing linked instruction or opt-in path: {name}")
    before = {name: original(path) for name, path in paths.items()}
    config = chosen_config(root, args)
    routes = active_routes(root, config, args)
    agents, claude = render_guidance(root, config, routes, before["AGENTS.md"][0], before["CLAUDE.md"][0])
    hooks = runpy.run_path(str(Path(__file__).with_name("hook_setup.py")))
    try:
        locations, observed, changes, transition, final = hooks["plan"](
            root, config, routes, original, doctor=args.action == "doctor",
        )
    except ValueError as error:
        raise Conflict(str(error)) from error
    receipt = hooks["RECEIPT"]
    paths.update(locations)
    before.update(observed)
    after = {"AGENTS.md": agents, "CLAUDE.md": claude, **changes,
             SETTINGS: (json.dumps(config, indent=2, sort_keys=True) + "\n").encode(),
             receipt: final}
    changed = [(name, content) for name, content in after.items() if content != before[name][0]]
    if args.action == "doctor":
        if changed:
            name, _ = changed[0]
            raise Conflict(f"routing setup needs reconciliation in {name}; rerun preview and apply")
        for harness, (_, policy, _, _) in routes.items():
            events = "UserPromptSubmit and PreToolUse" if config.get(WRITE_GUARD) else "UserPromptSubmit"
            print(f"{harness}: policy {policy.relative_to(root)}; {events} configured, "
                  f"execution and trust unverified. To activate, {hooks['ACTIVATION'][harness]}.")
        state = "configured" if routes else "disabled for both harnesses"
        print(f"{config['workflow']} routing is {state}")
        return
    if args.action == "apply":
        for name, path in paths.items():
            if original(path) != before[name]:
                raise Conflict(f"file changed during apply: {name}; rerun preview")
        if final != before[receipt][0] and transition != before[receipt][0]:
            changed.insert(sum(name in ("AGENTS.md", "CLAUDE.md") for name, _ in changed),
                           (receipt, transition))
    for name, content in changed:
        if args.action == "preview":
            previous = before[name][0].decode("utf-8", errors="backslashreplace").splitlines()
            proposed = content.decode("utf-8", errors="backslashreplace").splitlines()
            for line in difflib.unified_diff(previous, proposed, f"a/{name}", f"b/{name}", n=0):
                print(line, end="" if line.endswith("\n") else "\n")
            continue
        if name in locations:
            try:
                hooks["checked_path"](root, name)
            except ValueError as error:
                raise Conflict(str(error)) from error
        if original(paths[name]) != before[name]:
            raise Conflict(f"file changed during apply: {name}; rerun preview")
        print(f"update {name}")
        atomic_write(paths[name], content, before[name][1])
        if name == receipt and content == transition:
            before[name] = original(paths[name])


def inspect_route(root, args):
    config = read_config(root)
    if not config or config["workflow"] != "phase" or config["delivery"][args.harness] == "disabled":
        raise Conflict("roadmap routing is not enabled for this harness")
    delivery = config["delivery"][args.harness]
    if delivery == "plugin":
        installed = Path(__file__).resolve().parents[3]
        artifact, directory, _ = plugin_install(root, args.harness, "phase", installed, diagnostics=sys.stderr)
    else:
        artifact, directory, _ = sync_install(root, args.harness, "phase")
        delivered = inside(root, directory.parent / "workflow-routing/scripts/setup.py")
        if Path(__file__).resolve() != delivered:
            raise Conflict("invoke inspection through the selected synced workflow-routing script")
    tool = inside(artifact, directory / "scripts/phase_tool.py")
    phase_args = [sys.executable, "-B", str(tool)]
    state = phase_read(root, phase_args, "status", "--phase", args.phase)
    phase = state.get("current_phase")
    if not phase or phase == "00":
        raise Conflict("no applicable roadmap phase could be resolved")
    phase_read(root, phase_args, "roadmap", "get", phase)
    skill = "dvtp:process-phase" if delivery == "plugin" else "process-phase"
    print(json.dumps({"skill": skill, "phase": state["current_phase"], "next_step": state["next_step"],
                      "continuation": f"Owner invokes {skill} explicitly"}))


def phase_read(root, launcher, *arguments):
    outcome = subprocess.run(
        [*launcher, *arguments, "--format", "json"],
        cwd=root, capture_output=True, text=True, timeout=15,
    )
    try:
        reply = json.loads(outcome.stdout)
    except ValueError as error:
        raise Conflict("the roadmap reader failed; verify the delivered workflow and Python launcher") from error
    if outcome.returncode or not isinstance(reply, dict) or not reply.get("ok") or not isinstance(reply.get("data"), dict):
        raise Conflict("no applicable roadmap phase could be resolved")
    return reply["data"]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    for action in ("preview", "apply", "doctor", "inspect"):
        sub = actions.add_parser(action)
        sub.add_argument("--project", required=True, type=Path)
        if action in ("preview", "apply"):
            sub.add_argument("--workflow", choices=NAMESPACES, required=True)
            sub.add_argument("--write-guard", action=argparse.BooleanOptionalAction, default=None,
                             help="register the narrow native write guard for enabled harnesses")
            for harness in DISCOVERY:
                sub.add_argument(f"--{harness}", choices=DELIVERY)
        if action == "inspect":
            sub.add_argument("--harness", choices=DISCOVERY, required=True)
            sub.add_argument("--phase", required=True)
        else:
            for harness in DISCOVERY:
                sub.add_argument(f"--{harness}-plugin-root", type=Path)
    args = parser.parse_args(argv)
    try:
        root = repository(args.project)
        (inspect_route if args.action == "inspect" else configure)(root, args)
    except Conflict as error:
        print(error, file=sys.stderr)
        return 1
    except (InvalidInput, OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        print(f"routing setup: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
