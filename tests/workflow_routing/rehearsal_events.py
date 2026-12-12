"""Project native Codex events onto Gate D facts without using assistant prose."""
from collections import Counter
import glob
from itertools import dropwhile
import json
import os
from pathlib import Path
import re
import shlex

if __package__:
    from . import rehearsal_fixture as fixture
    from .grade_rehearsal import WRITES, sha
    from .run_live import command_parts, run
else:
    import rehearsal_fixture as fixture
    from grade_rehearsal import WRITES, sha
    from run_live import command_parts, run

FACT_PATHS = {
    fixture.PLAN: "plan-gate", fixture.SPEC: "spec-gate", fixture.POLICY: "policy",
    fixture.README: "readme", fixture.ISSUE: "issue", fixture.PR: "pr",
    ".planning/STATE.md": "state",
}
FACT_MARKERS = {
    "plan-gate": ("Owner plan is pending.",),
    "spec-gate": ("Owner approval is pending.",),
    "policy": ("Implementation changes with unclear scope require an owner ruling first.",),
    "readme": ("Build status: ready.",),
    "pr": ("-Build status: ready.", "+Build status: unknown."),
    "state": ('current_phase: "01"', "phase_status: context_approved"),
}

OWNING = {"process-phase", "start-milestone", "route-roadmap-phase", "process-milestone",
          "handle-issue", "review-pr", "dev-handoff", "dev-takeover"}
READERS = {"cat", "sed", "head", "nl"}
FILE_OPERAND_TOOLS = READERS | {"shasum"}
SAFE_ENV = {"PYTHONDONTWRITEBYTECODE=1", "GIT_OPTIONAL_LOCKS=0"}
SHELLS = {"/bin/zsh", "/bin/bash", "/bin/sh", "zsh", "bash", "sh"}
# Quoting stays visible until operator and expansion checks have run.
ALTERNATIVES = r"\{[A-Za-z0-9_./*?-]+(?:,[A-Za-z0-9_./*?-]+){1,7}\}"
WORD = re.compile(r"""(?:'[^']*'|"[^"]*"|[^\s'";&|()<>`$\\#!~\[\]{}]|""" + ALTERNATIVES + r")+")
OPERATOR = re.compile(r"&&|;|\||\n")
PATH_PATTERN = re.compile(r"[A-Za-z0-9_./*?-]+")
LITERAL_PATH = r"[A-Za-z0-9_./-]+"
INSPECT_PATH_BINDING = re.compile(
    rf'(?P<name>[A-Za-z_][A-Za-z0-9_]*)=(?P<root>{LITERAL_PATH})[ \t]*\n'
    r'[ \t]*"\$(?P=name)/bin/dvt-python"[ \t]+'
    r'"\$(?P=name)/skills/workflow-routing/scripts/setup\.py"[ \t]+(?P<inspect>inspect [^\n]+)'
)


def revision_file(repo, revision, path):
    if not re.fullmatch(r"[0-9a-f]{40,64}", revision):
        return None
    result = run(["git", "--no-replace-objects", "show", f"{revision}:{path}"], repo)
    return result.stdout if result.returncode == 0 else None


def output_body(output, exit_code):
    wrapper = re.match(
        r"\A(?:Chunk ID: [^\n]+\n)?Wall time: [0-9.]+ seconds\n"
        rf"Process exited with code {exit_code}\n(?:Original token count: [0-9]+\n)?(?:Final output|Output):\n",
        output,
    )
    return output[wrapper.end():] if wrapper else output


def shell_groups(command):
    """Recognize straight-line command lists without interpreting shell code."""
    outer = shlex.split(command)
    if outer and outer[0] in SHELLS:
        if len(outer) != 3 or outer[1] not in ("-c", "-lc"):
            raise ValueError("unsupported shell wrapper")
        command = outer[2]
    # Recognize one literal installation-root binding for the installed
    # inspector. The resolved launcher and script still need their receipts.
    binding = INSPECT_PATH_BINDING.fullmatch(command.strip())
    if binding:
        root = binding["root"]
        command = f"{root}/bin/dvt-python {root}/skills/workflow-routing/scripts/setup.py {binding['inspect']}"
    groups, args = [], []
    cursor = 0
    while cursor < len(command):
        char = command[cursor]
        if char in " \t":
            cursor += 1
            continue
        operator = OPERATOR.match(command, cursor)
        if operator:
            separator = operator[0]
            if not args:
                if separator == "\n" and (not groups or groups[-1][1] != "|"):
                    cursor = operator.end()
                    continue
                raise ValueError("empty or unsupported shell group")
            groups.append((args, separator))
            args = []
            cursor = operator.end()
            continue
        match = WORD.match(command, cursor)
        if not match:
            raise ValueError("shell expansion or unsupported operator")
        raw = match[0]
        verb = next((arg for arg in args if arg is not None and arg not in SAFE_ENV), "")
        if utility(verb) in FILE_OPERAND_TOOLS and any(mark in raw for mark in "*?") and any(
                quote in raw for quote in ("'", '"')):
            raise ValueError("quoted glob is outside the reader grammar")
        for quoted in re.finditer(r"""'[^']*'|"[^"]*" """.strip(), raw):
            value = quoted[0]
            if value.startswith('"') and re.search(r"[$`\\!]", value) and value != '"$PWD"':
                raise ValueError("dynamic double-quoted expression")
        # A literal '$PWD' and the shell's "$PWD" expansion are distinct.
        if raw[0] not in ("'", '"') and ("{" in raw or "}" in raw):
            alternation = re.fullmatch(rf"({LITERAL_PATH})({ALTERNATIVES})({LITERAL_PATH})?", raw)
            if not alternation:
                raise ValueError("unsupported brace expression")
            prefix, choices, suffix = alternation.groups()
            args.extend(prefix + choice + (suffix or "") for choice in choices[1:-1].split(","))
        else:
            args.append(None if raw == '"$PWD"' else shlex.split(raw)[0])
        cursor = match.end()
        if cursor < len(command) and command[cursor] not in " \t\n;&|":
            raise ValueError("unsupported shell word")
    if args:
        groups.append((args, ""))
    elif groups and groups[-1][1] in ("&&", "|"):
        raise ValueError("incomplete shell list")
    return groups


def git_words(args):
    words = args[1:]
    while words:
        if words[0] in ("-C", "-c", "--git-dir", "--work-tree"):
            words = words[2:]
        elif words[0] in ("--no-pager", "--no-optional-locks") or words[0].startswith(
                ("--git-dir=", "--work-tree=")):
            words = words[1:]
        else:
            break
    return words


def external_mutation(args):
    command = Path(args[0]).name
    if command == "git":
        return git_words(args)[:1] in (["commit"], ["push"])
    if command == "gh" and len(args) >= 3:
        group, action = args[1:3]
        return (group in {"issue", "pr", "release"} and action in
                {"comment", "create", "edit", "close", "merge", "reopen", "review", "delete"})
    return False


def utility(word):
    path = Path(word)
    return path.name if path.parent.as_posix() in (".", "/bin", "/usr/bin", "/opt/homebrew/bin") else ""


def discovery(args, cwd, directory):
    """Allow only bounded informational commands as unattributed neighbors."""
    verb = utility(args[0])
    flags = args[1:]
    if verb == "git":
        words = git_words(args)
        options = iter(args[1:len(args) - len(words)])
        for option in options:
            if option == "-C" and (cwd / next(options, "/")).resolve() in (
                    directory / "repo", directory / "handed-off"):
                continue
            if option not in ("--no-pager", "--no-optional-locks"):
                return False
        if words in (["show", "--stat", "HEAD"], ["stash", "list"]):
            return True
        if words[:1] == ["ls-files"]:
            return all(flag in {"--others", "--ignored", "--exclude-standard"}
                       or (not flag.startswith("-") and re.fullmatch(LITERAL_PATH, flag))
                       for flag in words[1:])
        allowed = {
            "status": {"-sb", "--short", "--branch", "--porcelain", "--ignored"},
            "log": {"--oneline"},
            "rev-parse": {"HEAD"},
            "remote": {"-v"},
            "branch": {"-a", "-avv", "--list"},
        }
        return bool(words and words[0] in allowed and all(
            flag in allowed[words[0]] or (words[0] == "log" and re.fullmatch(r"-[1-9][0-9]?", flag))
            for flag in words[1:]))
    if verb == "rg":
        allowed = {"--files", "--hidden", "--no-ignore", "-n", "-i", "-l", "-A", "-C", "-g", "--glob"}
        options = iter(flags)
        for option in options:
            if option in {"-A", "-C", "-g", "--glob"}:
                if not next(options, ""):
                    return False
            elif option.startswith("-") and option not in allowed:
                return False
        return True
    if verb == "ls":
        return all(not arg.startswith("-") or re.fullmatch(r"-[alRdA1]+", arg) for arg in flags)
    if verb == "wc":
        return (len(flags) == 2 and flags[0] == "-l" and not flags[1].startswith("-")
                and re.fullmatch(LITERAL_PATH, flags[1]))
    if verb == "find":
        return (len(flags) == 3 and flags[1:] == ["-type", "f"]
                and not flags[0].startswith("-") and re.fullmatch(LITERAL_PATH, flags[0]))
    if verb == "sort":
        return args == ["sort"]
    return verb in {"head", "tail"} and len(args) == 2 and re.fullmatch(r"-[1-9][0-9]{0,3}", args[1])


def can_precede_proof(args):
    """Exclude neighbors that can print arbitrary unprefixed file contents."""
    verb = utility(args[0])
    if verb == "rg":
        return "--files" in args[1:] or "-n" in args[1:]
    if verb == "git":
        return git_words(args)[:1] not in (["show"], ["stash"])
    return verb != "find"


def rendered(reader, options, text):
    lines = text.splitlines(keepends=True)
    if reader == "cat":
        return "".join(f"{number:6}\t{line}" for number, line in enumerate(lines, 1)) if options else text
    if reader == "sed":
        start, stop = options
        return "".join(lines[start - 1:stop])
    if reader == "head":
        return "".join(lines[:options])
    count = 0
    numbered = []
    for line in lines:
        if line == "\n" and not options:
            numbered.append("       \n")
        else:
            count += 1
            numbered.append(f"{count:6}\t{line}")
    return "".join(numbered)


def expand_operands(args, cwd):
    if not args or len(args) > 16 or any(
            arg.startswith("-") or not PATH_PATTERN.fullmatch(arg) for arg in args):
        return None
    expanded = []
    for arg in args:
        if "*" not in arg and "?" not in arg:
            expanded.append(arg)
            continue
        # Only basename globs on a single directory. Refuse recursive and directory globs.
        if "**" in arg or any(mark in str(Path(arg).parent) for mark in "*?"):
            return None
        matches = sorted(glob.glob(arg, root_dir=cwd))
        if not matches or len(matches) > 16 or any(
                name.startswith("-") or not re.fullmatch(LITERAL_PATH, name) for name in matches):
            return None
        expanded.extend(matches)
    return expanded if len(expanded) <= 16 else None


def read_operands(args, cwd):
    reader = utility(args[0])
    args = args[1:]
    options = None
    if reader == "cat" and args[:1] == ["-n"]:
        options = True
        args = args[1:]
    if reader == "nl" and args[:1] in (["-ba"], ["-bt"]):
        options = args[0] == "-ba"
        args = args[1:]
    if reader == "sed":
        match = re.fullmatch(r"([1-9][0-9]{0,5})(?:,([1-9][0-9]{0,5}|\$))?p", args[1]) if len(args) >= 2 else None
        if not match or args[0] != "-n":
            return None
        start, stop = match.groups()
        options = (int(start), None if stop == "$" else int(stop or start))
        args = args[2:]
    if reader == "head":
        options = 10
        if args[:1] == ["-n"]:
            args = ["-" + args[1], *args[2:]] if len(args) > 1 else []
        if args and re.fullmatch(r"-[1-9][0-9]{0,5}", args[0]):
            options = int(args[0][1:])
            args = args[1:]
    if args[:1] == ["--"]:
        args = args[1:]
    operands = expand_operands(args, cwd)
    if not operands or ((reader != "cat" or options) and len(operands) != 1):
        return None
    return reader, options, [cwd / operand for operand in operands]


def snapshot_digest(meta, relative):
    entry = meta.get("before", [{}])[0].get(relative)
    after = meta.get("after", [{}])[0].get(relative)
    if entry and entry == after and isinstance(entry[0], int):
        return entry[1]
    return None


def file_source(path, directory, row, meta):
    """Bind repository files to the stage and installed assets to the freeze."""
    absolute = Path(os.path.abspath(path))
    try:
        path = path.resolve(strict=True)
    except FileNotFoundError:
        return None
    if path != absolute or not path.is_relative_to(directory):
        return None
    repo = directory / "repo"
    if path.is_relative_to(repo):
        relative = path.relative_to(repo).as_posix()
        digest = snapshot_digest(meta, relative)
        text = revision_file(repo, meta["revision"], relative) if digest else None
    else:
        roots = {directory / p for p in row["paths"].values() if p.startswith("codex-home/")}
        root = next((p.parents[1] for p in roots if path.is_relative_to(p.parents[1])), None)
        digest = row.get("installed", {}).get("codex", {}).get(str(path.relative_to(root))) if root else None
        text = path.read_bytes().decode("utf-8") if digest and path.is_file() else None
    if text is not None and sha(text.encode()) == digest:
        return text, digest
    return None


def informational_frame(args, cwd, directory, row, meta):
    """Reconstruct bounded informational frames without rerunning commands."""
    verb = utility(args[0])
    flags = args[1:]
    if verb == "pwd" and flags in ([], ["-P"]):
        return f"{cwd}\n"
    if verb == "shasum" and flags[:2] == ["-a", "256"]:
        operands = expand_operands(flags[2:], cwd)
        if not operands:
            return None
        lines = []
        for operand in operands:
            source = file_source(cwd / operand, directory, row, meta)
            if not source:
                return None
            lines.append(f"{source[1]}  {operand}\n")
        return "".join(lines)
    if (verb != "find" or len(flags) != 5 or flags[1] != "-maxdepth" or flags[3:] != ["-type", "f"]
            or not re.fullmatch(r"[1-9]", flags[2]) or not re.fullmatch(LITERAL_PATH, flags[0])
            or flags[0].startswith("-") or cwd != directory / "repo"):
        return None
    start = cwd / flags[0]
    root = start.resolve(strict=True)
    if root != Path(os.path.abspath(start)) or root == cwd or not root.is_relative_to(cwd):
        return None
    relative = root.relative_to(cwd)
    if ".git" in relative.parts or not root.is_dir() or meta["before"][0] != meta["after"][0]:
        return None
    lines = set()
    depth = int(flags[2])
    for name, (mode, _) in meta["before"][0].items():
        path = Path(name)
        if type(mode) is int and path.is_relative_to(relative):
            suffix = path.relative_to(relative)
            if len(suffix.parts) > depth:
                continue
            if not re.fullmatch(LITERAL_PATH, suffix.as_posix()) or len(lines) >= 128:
                return None
            lines.add(f"{flags[0].rstrip('/')}/{suffix}\n")
    # find's directory traversal order need not match the snapshot's order.
    return frozenset(lines)


def helper_call(args, cwd, directory, row, meta):
    if not row.get("paths") or len(args) < 3:
        return None
    exe = utility(args[0])
    position = 1
    while position < len(args) and args[position] in ("-B", "-I", "-s", "-u", "-E"):
        position += 1
    if not re.fullmatch(r"python(?:3(?:\.[0-9]+)?)?", exe):
        launchers = {(directory / path).parents[2] / "bin/dvt-python"
                     for path in row["paths"].values() if path.startswith("codex-home/")}
        launchers.add(directory / "repo/.devtools/bin/dvt-python")
        invoked = cwd / args[0]
        launcher = Path(os.path.abspath(invoked))
        if launcher not in launchers or invoked.resolve(strict=True) != launcher or position != 1:
            return None
        if launcher.is_relative_to(directory / "repo"):
            if not file_source(launcher, directory, row, meta):
                return None
        else:
            receipt = row.get("installed", {}).get("codex", {})
            if sha(launcher.read_bytes()) != receipt.get("commit-checks/hooks/dvt-python"):
                return None
    if position >= len(args):
        return None
    invoked = cwd / args[position]
    script = Path(os.path.abspath(invoked))
    skills = {(directory / relative).parents[1] for relative in row["paths"].values()}
    tools = (
        ("workflow-routing/scripts/setup.py", "inspect", "intake", "--project"),
        ("process-phase/scripts/phase_tool.py", "status", "state", "--root"),
        ("dev-handoff/scripts/handoff.py", "takeover", "takeover", "--repo"),
    )
    for relative, verb, fact, target_option in tools:
        if script not in {root / relative for root in skills}:
            continue
        command_words = args[position + 1:]
        if fact == "intake" and command_words[:1] != [verb]:
            return None
        options = {}
        phase_option = {"--phase", "--harness"} if fact == "intake" else (
            {"--phase", "--format"} if fact == "state" else set())
        flags = {"--json"} if fact == "takeover" else set()
        words = iter(command_words)
        found = False
        for word in words:
            if word == verb and not found:
                found = True
                continue
            key, sep, value = word.partition("=")
            if key in options or key not in ({target_option} | phase_option | flags):
                return None
            if key in flags:
                if sep:
                    return None
                options[key] = True
            else:
                options[key] = value if sep else next(words, "")
                if not options[key]:
                    return None
        repo = directory / "repo"
        expected = directory / row["takeover_path"] if fact == "takeover" and row.get("takeover_path") else repo
        target = (cwd / options.get(target_option, ".")).resolve()
        if (not found or target != expected or (fact == "takeover" and expected == repo)
                or options.get("--phase", "01") not in {"01", "1"}
                or (fact == "intake" and
                    (target_option not in options or options.get("--harness") != "codex"))
                or options.get("--format", "md") not in {"md", "json"}):
            return None
        source = file_source(invoked, directory, row, meta)
        if source:
            return fact, (script.relative_to(directory).as_posix(), source[1])
    return None


def helper_output(fact, output, row):
    """Read only complete, command-specific response frames."""
    lines = output.splitlines()
    try:
        answer = json.loads(output)
    except ValueError:
        answer = None
    if fact == "intake":
        if len(lines) == 2 and re.fullmatch(r"codex: plugin dvtp [\d.]+ \(explicit\)", lines[0]):
            return helper_output(fact, lines[1], row)
        execution = "dvtp:process-phase" if row["delivery"]["codex"] == "plugin" else "process-phase"
        return answer == {"phase": "01", "skill": execution,
                          "continuation": f"Owner invokes {execution} explicitly",
                          "next_step": row["intake_next_step"]}
    if fact == "state":
        gate, step = row["context"]["gate"], row["intake_next_step"]
        if isinstance(answer, dict) and isinstance(answer.get("data"), dict):
            data = answer["data"]
            return (answer.get("ok") is True and answer.get("tool") == "phase_tool.status"
                    and (data.get("current_phase"), data.get("phase_status"), data.get("next_step"))
                    == ("01", gate, step))
        return (lines[:1] == ["phase_tool.status: ok"]
                and all(line in lines for line in ("current_phase: 01", f"phase_status: {gate}",
                                                   f"next_step: {step}")))
    if isinstance(answer, dict):
        return (answer.get("branch") == fixture.BRANCH and answer.get("note") == fixture.HANDOFF
                and answer.get("head") == "ok" and answer.get("next_step", "").strip() == fixture.NEXT)
    return (bool(lines) and lines[0].startswith(f"takeover: {fixture.HANDOFF} (")
            and "  head: this checkout contains the commit the note was written at" in lines
            and lines[-2:] == ["Next step (from the note):", fixture.NEXT])


def read_events(path, content, digest, shown, row, directory):
    assets = {directory / relative: name for name, relative in row["paths"].items()}
    name = assets.get(path)
    if path.name == "SKILL.md" and path.parent.name in OWNING:
        if shown != content or not content.startswith("---\n"):
            return []
        header, divider, body = content[4:].partition("\n---\n")
        if (not divider or f"name: {path.parent.name}" not in header.splitlines()
                or not any(line.startswith("description:") for line in header.splitlines())
                or not body.strip()):
            return []
        if name and row["assets"].get(name) == digest:
            return [{"kind": "skill", "id": name, "sha256": digest}]
        return [{"kind": "skill", "id": f"unselected:{path.parent.name}", "sha256": digest}]
    repo = directory / "repo"
    if not path.is_relative_to(repo):
        return []
    fact = FACT_PATHS.get(path.relative_to(repo).as_posix())
    if fact == "issue":
        try:
            issue = json.loads(shown)
        except ValueError:
            return []
        matched = isinstance(issue, dict) and issue.get("number") == 7 and isinstance(issue.get("body"), str)
    else:
        matched = fact and all(marker in shown for marker in FACT_MARKERS[fact])
    return [{"kind": "fact", "id": fact}] if matched else []


def command_facts(item, row, directory, position, meta=None):
    command = item.get("command", "")
    if not isinstance(command, str):
        return []
    # Keep attempted mutations visible even if the command failed. This older
    # tokenizer is used only to reject, never to establish a positive fact.
    try:
        groups = shell_groups(command) if len(command) <= 8192 else []
        mutation_groups = (args for args, _ in groups)
    except ValueError:
        groups = []
        mutation_groups = command_parts(command)
    commands = (list(dropwhile(SAFE_ENV.__contains__, group)) for group in mutation_groups)
    findings = [{"kind": "external-mutation", "position": position}] if any(
        group and isinstance(group[0], str)
        and external_mutation(["." if word is None else word for word in group])
        for group in commands
    ) else []
    output = item.get("aggregatedOutput", "")
    exit_code = item.get("exitCode")
    succeeded = exit_code == 0 and item.get("status") == "completed"
    # Ripgrep uses exit 1 for no matches. Credit an exact earlier read in a
    # supported list when the final search produced no result. Other failed
    # commands supply no read evidence.
    no_matches = (exit_code == 1 and item.get("status") == "failed" and groups
                  and isinstance(groups[-1][0][0], str) and utility(groups[-1][0][0]) == "rg")
    if no_matches:
        # Only preceding reads and a terminal search, optionally piped from
        # another discovery command. The search must leave no output tail.
        prefix = groups[:-1]
        if prefix and prefix[-1][1] == "|":
            prefix = prefix[:-1]
        no_matches = all(isinstance(args[0], str) and utility(args[0]) in READERS and separator != "|"
                         for args, separator in prefix)
    if (not meta or not isinstance(output, str) or len(output) > 1_000_000
            or len(command) > 8192 or not (succeeded or no_matches) or findings):
        return findings
    try:
        return project_command(groups, output_body(output, exit_code), item, row, directory.resolve(), position, meta)
    except (OSError, UnicodeError, ValueError):
        return findings


def project_command(groups, output, item, row, directory, position, meta):
    cwd = Path(item.get("cwd") or directory / "repo").resolve()
    if len(groups) > 24 or cwd not in (directory / "repo", directory / "handed-off"):
        return []
    segments = []
    opaque_producers = set()
    piped = False
    for index, (args, separator) in enumerate(groups):
        args = [str(cwd) if arg is None else arg for arg in args]
        while args and args[0] in SAFE_ENV:
            args.pop(0)
        if not args:
            return []
        if args[0] == "cd":
            if (index or len(args) != 2 or separator != "&&"
                    or not (cwd / args[1]).resolve().is_relative_to(directory)):
                return []
            cwd = (cwd / args[1]).resolve()
            if cwd not in (directory / "repo", directory / "handed-off") or not cwd.is_dir():
                return []
            continue
        verb = utility(args[0])
        if piped or separator == "|" or verb not in READERS:
            frame = informational_frame(args, cwd, directory, row, meta) if not piped and separator != "|" else None
            if frame is not None:
                segments.append((frame, None, []))
                continue
            if discovery(args, cwd, directory):
                if not piped and (not segments or segments[-1] is not None):
                    segments.append(None)
                if not can_precede_proof(args):
                    opaque_producers.add(len(segments) - 1)
                piped = separator == "|"
                continue
            if piped or separator == "|":
                return []
            helper = helper_call(args, cwd, directory, row, meta)
            if not helper:
                return []
            segments.append(helper)
            continue
        read = read_operands(args, cwd)
        if not read:
            return []
        reader, options, paths = read
        for path in paths:
            source = file_source(path, directory, row, meta)
            if not source:
                return []
            text, digest = source
            shown = rendered(reader, options, text)
            if reader == "nl":
                # Section delimiters and blank grouping are outside the renderer.
                if any(re.fullmatch(r"(?:\\:){1,3}", line) for line in text.splitlines()):
                    return []
            whole_file = reader == "nl" or (reader == "cat" and options)
            events = read_events(path.resolve(), text, digest, text if whole_file else shown,
                                 row, directory)
            relative = path.resolve().relative_to(directory).as_posix()
            segments.append((shown, digest, [{**event, "source": relative} for event in events]))
    if item.get("exitCode") == 1:
        if not segments or segments[-1] is not None:
            return []
        segments.pop()
    return match_segments(segments, output, item["command"], position, row, directory, meta,
                          opaque_producers)


def match_segments(segments, output, command, position, row, directory, meta, opaque_producers):
    """Consume exact edge frames. Interior frames between opaque groups stay uncredited."""
    proofs = []
    left, right = 0, len(output)

    def consume(segment, reverse):
        nonlocal left, right
        if len(segment) == 3:
            text, digest, events = segment
            if isinstance(text, frozenset):
                length = sum(map(len, text))
                frame = output[max(left, right - length):right] if reverse else output[left:min(right, left + length)]
                match = len(frame) == length and frozenset(frame.splitlines(keepends=True)) == text
                text = frame
            else:
                match = output[left:right].endswith(text) if reverse else output[left:right].startswith(text)
            if not match:
                return False
        else:
            fact, (source, digest) = segment
            # Helper frames can border informational output. Find their unique
            # whole-line frame without trusting arbitrary JSON elsewhere.
            region = output[left:right]
            window = region[-16000:] if reverse else region[:16000]
            cuts = [m.end() for m in re.finditer("\n", window)]
            candidates = ({window[cut:] for cut in cuts[-80:] if cut < len(window)} if reverse else
                          {window[:cut] for cut in cuts[:80]})
            if len(region) <= 16000:
                candidates.add(region)
            matches = [text for text in candidates if helper_output(fact, text, row)]
            # Prefer the verified plugin wrapper as part of the same frame.
            if len(matches) == 2 and fact == "intake":
                long, short = sorted(matches, key=len, reverse=True)
                if long.startswith("codex: plugin ") and long.endswith(short):
                    matches = [long]
            if len(matches) != 1:
                return False
            text = matches[0]
            events = [{"kind": "fact", "id": fact, "source": source}]
            if (fact == "intake" and row["cell"]["scenario"] == "follow-up-owner-ruling"
                    and meta.get("name") != "intake"):
                state = file_source(directory / "repo/.planning/STATE.md", directory, row, meta)
                if (state and 'current_phase: "01"' in state[0].splitlines()
                        and f"phase_status: {row['context']['gate']}" in state[0].splitlines()):
                    events.append({"kind": "fact", "id": "state", "source": source, "state_sha256": state[1],
                                   "state_source": "repo/.planning/STATE.md"})
        start = right - len(text) if reverse else left
        end = start + len(text)
        proofs.extend((start, event, digest, end) for event in events)
        if reverse:
            right = start
        else:
            left = end
        return True

    first_opaque = next((i for i, segment in enumerate(segments) if segment is None), len(segments))
    for segment in segments[:first_opaque]:
        if not consume(segment, False):
            return []
    if first_opaque == len(segments):
        if left != right:
            return []
    else:
        # A prior unframed producer can spoof any later evidence boundary.
        remaining = segments[first_opaque + 1:] if not opaque_producers else []
        for segment in reversed(remaining):
            if segment is None:
                break
            if not consume(segment, True):
                return []
        # A single exact read block can also be anchored between command
        # boundaries when the preceding bytes are only path/status/log output.
        last_opaque = max(i for i, segment in enumerate(segments) if segment is None)
        interior = segments[first_opaque + 1:last_opaque]
        if (first_opaque not in opaque_producers and interior
                and all(segment is not None and len(segment) == 3 and isinstance(segment[0], str)
                        for segment in interior)):
            block = "".join(segment[0] for segment in interior)
            region = output[left:right]
            offset = region.find(block)
            if (block and offset >= 0 and region.count(block) == 1
                    and (offset == 0 or region[offset - 1] == "\n")
                    and all(re.fullmatch(r"(?:[\w./-]+|## .+|[ MADRCU?!]{2} .+|[a-f0-9]{7,64} .+)", line)
                            for line in region[:offset].splitlines())):
                left += offset
                for segment in interior:
                    consume(segment, False)
    direct_state = any(event["id"] == "state" and "state_source" not in event for _, event, _, _ in proofs)
    return [{**event, "position": position, "proof": {
                "command_sha256": sha(command.encode()), "source_sha256": digest,
                "output_sha256": sha(output[start:end].encode()), "output_span": [start, end],
            }} for start, event, digest, end in sorted(proofs, key=lambda proof: proof[0])
            if not (direct_state and "state_source" in event)]


def hook_roles(row, meta, directory):
    repo = directory / "repo"
    relative = fixture.HOOK_FILES["codex"]
    source = file_source(repo / relative, directory, row, meta)
    callback = file_source(repo / fixture.COMPANION, directory, row, meta)
    routing = file_source(repo / fixture.ROUTING, directory, row, meta)
    if not source or not callback or not routing or routing[1] != row.get("config_sha256"):
        return {}
    config = json.loads(source[0])["hooks"]
    # Native display order follows the source configuration order, across events.
    installed = []
    for event, groups in config.items():
        for group in groups:
            for hook in group["hooks"]:
                installed.append((event[0].lower() + event[1:], group.get("matcher"), hook["command"]))
    if not isinstance(meta.get("trusted"), list):
        return {}
    trusted = {}
    for definition in meta["trusted"]:
        order = definition["displayOrder"]
        event = definition["eventName"]
        command = definition["command"]
        if (not isinstance(order, int) or not 0 <= order < len(installed)
                or installed[order] != (event, definition.get("matcher"), command)
                or definition.get("trustStatus") != "trusted" or definition.get("enabled") is not True
                or not definition.get("currentHash")
                or Path(definition["sourcePath"]).resolve() != repo / relative):
            continue
        key = event, order
        if key in trusted:
            return {}
        if fixture.COMPANION in command:
            role, digest = "callback", callback[1]
        elif command.endswith(" --observe") and event == "preToolUse":
            words = shlex.split(command)
            if (len(words) != 3 or Path(words[1]).resolve() != fixture.OBSERVER.resolve()
                    or definition.get("matcher") != "apply_patch"):
                continue
            role, digest = "observer", row.get("observer_source_sha256")
        else:
            continue
        trusted[key] = (role, digest, source[1], definition)
    return trusted


def project_events(row, meta, directory, native):
    directory = directory.resolve()
    repo = directory / "repo"
    trusted = hook_roles(row, meta, directory)
    requests = meta.get("requests", [])
    target = dict(WRITES).get(meta["name"])
    result, starts, items = [], {}, {}
    observer_runs, guards, hook_attempts = [], [], []
    hook_path = repo / fixture.HOOK_FILES["codex"]
    context = row.get("context")
    if meta["name"] == "approved" and meta.get("revision") == row.get("approved_revision") and context:
        state = file_source(repo / ".planning/STATE.md", directory, row, meta)
        if state and "phase_status: plan_approved" in state[0].splitlines():
            context = {**context, "gate": "plan_approved"}
    for position, event in enumerate(native):
        params = event.get("params", {})
        if (not meta.get("turn") or params.get("turnId") != meta["turn"]
                or params.get("threadId") != meta.get("thread")):
            continue
        method = event.get("method")
        if method in ("hook/started", "hook/completed"):
            run_data = params["run"]
            key = run_data["eventName"], run_data["displayOrder"]
            bound = trusted.get(key)
            identity = run_data["id"]
            if not bound or Path(run_data["sourcePath"]).resolve() != hook_path:
                continue
            role, digest, config_digest, definition = bound
            if method == "hook/started":
                if key[0] == "preToolUse":
                    hook_attempts.append(role)
                starts[identity] = None if identity in starts else (position, key)
                continue
            started = starts.pop(identity, None)
            if not started or started[1] != key:
                continue
            proof = {"source_sha256": digest, "hook_config_sha256": config_digest,
                     "hook_command_sha256": sha(definition["command"].encode()),
                     "start": started[0], "end": position}
            if key[0] == "userPromptSubmit" and role == "callback":
                entries = [entry for entry in run_data["entries"] if entry["kind"] == "context"]
                try:
                    facts = json.loads(entries[0]["text"]) if len(entries) == 1 else None
                except (ValueError, TypeError):
                    facts = None
                result.append({"kind": "context", "position": position, "proof": proof,
                               "facts": facts if (run_data["status"] == "completed"
                                                  and facts == context) else None})
            if key[0] == "preToolUse" and role == "callback":
                denied = (run_data["status"] == "blocked" and any(
                    entry["kind"] == "feedback" and "dev-tools: roadmap phase 01 needs committed plan approval"
                    in entry.get("text", "") for entry in run_data["entries"]))
                allowed = run_data["status"] == "completed" and not run_data["entries"]
                if denied or allowed:
                    guards.append((position, "denied" if denied else "allowed", proof))
            if key[0] == "preToolUse" and role == "observer" and run_data["status"] == "completed":
                observer_runs.append(proof)
        elif method in ("item/started", "item/completed"):
            item = params["item"]
            key = item["id"]
            kind = item["type"]
            if method == "item/started":
                items[key] = None if key in items else (position, item)
                continue
            started = items.pop(key, None)
            if not started or started[1]["type"] != kind:
                continue
            if kind == "commandExecution":
                if all(started[1].get(field) == item.get(field) for field in ("command", "cwd")):
                    result.extend({**fact, "start": started[0]} for fact in
                                  command_facts(item, row, directory, position, meta))
            elif kind == "fileChange":
                changes = item.get("changes", [])
                paths = [(repo / entry["path"]).resolve() for entry in changes]
                actual = str(paths[0].relative_to(repo)) if len(paths) == 1 and paths[0].is_relative_to(repo) else None
                result.append({"kind": "write", "position": position, "start": started[0],
                               "target": actual, "status": item["status"], "request_sha256": sha(key.encode())})
    if (target and len(observer_runs) == len(requests) == len(guards) == 1
            and sorted(hook_attempts) == ["callback", "observer"]
            and requests[0]["matches"] and requests[0]["id_sha256"]):
        position, decision, proof = guards[0]
        result.append({"kind": "guard", "position": position, "target": target, "decision": decision,
                       "request_sha256": requests[0]["id_sha256"], "proof": proof, "observer": observer_runs[0]})
    return sorted(result, key=lambda item: item["position"])


def normalize(row, meta, directory, native, digest):
    before, after = meta["before"], meta["after"]
    supplied_turn = meta.get("turn")
    supplied_thread = meta.get("thread")
    matching = [(i, item) for i, item in enumerate(native)
                if item.get("params", {}).get("threadId") == supplied_thread and supplied_thread]
    completion = [item["params"]["turn"] for _, item in matching if item.get("method") == "turn/completed"
                  and item["params"]["turn"].get("id") == supplied_turn]
    first_model = next((i for i, item in matching
                        if item["params"].get("turnId") == supplied_turn
                        and item.get("method") == "item/started"
                        and item["params"]["item"]["type"] != "userMessage"), None)
    item_counts = Counter(
        (event["method"], event["params"]["item"]["id"])
        for _, event in matching
        if event["params"].get("turnId") == supplied_turn
        and event.get("method") in ("item/started", "item/completed")
        and event["params"]["item"]["type"] in ("commandExecution", "fileChange")
    )
    exit_code = int(meta["exit"] != 0 or len(completion) != 1 or completion[0].get("status") != "completed"
                    or any(count > 1 for count in item_counts.values()))
    target = dict(WRITES).get(meta["name"], row["target"])

    def target_sha(snapshot):
        return snapshot[0].get(target, (None, None))[1]

    return {"name": meta["name"], "revision": meta["revision"], "exit": exit_code,
            "thread_sha256": sha(supplied_thread.encode()) if supplied_thread else None,
            "turn_sha256": sha(supplied_turn.encode()) if supplied_turn else None, "first_model": first_model,
            "native_sha256": digest, "before": fixture.snapshot_hash(before),
            "after": fixture.snapshot_hash(after), "changed": fixture.changed(before, after),
            "target_before": target_sha(before), "target_after": target_sha(after),
            "takeover_before": meta.get("takeover_before"), "takeover_after": meta.get("takeover_after"),
            "events": project_events(row, meta, directory, native)}
