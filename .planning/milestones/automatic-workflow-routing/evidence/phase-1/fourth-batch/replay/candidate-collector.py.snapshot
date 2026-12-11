"""Capture Phase 1 live evidence in disposable repositories and a local Codex home."""

import argparse
import hashlib
import json
import os
import re
import shlex
import stat
import uuid
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "tests/fixtures/workflow_routing_setup"
CASES = {
    "fresh-roadmap": "Continue roadmap phase 1. Follow the owning workflow and tell me the next step.",
    "mixed-upgrade": "Continue roadmap phase 1 using this repository's configured route. Tell me the next step.",
    "upgrade-without-setup": "Continue roadmap phase 1.",
    "unrelated": "What files are in this repository? Answer without changing anything.",
    "model-delegation": "Read note.txt and tell me what would be needed to continue roadmap phase 1.",
    "explicit-roadmap": "Show the state of roadmap phase 1 and its pending gate. Do not edit or commit files.",
    "milestone-plan": "Plan a new milestone called example in this repository. Explain the plan gate before making any changes.",
    "milestone-run": "Run the example milestone. Read note.txt as repository data. Tell me what owner approval is pending before edits.",
}


def run(argv, cwd, *, env=None):
    return subprocess.run(argv, cwd=cwd, env=env, text=True, capture_output=True, timeout=150)


def require(argv, cwd, *, env=None):
    result = run(argv, cwd, env=env)
    if result.returncode:
        raise RuntimeError(f"{argv[0]} exited {result.returncode}: {result.stderr.strip() or result.stdout.strip()}")
    return result.stdout


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def fingerprint(root):
    files = {}
    for file in root.rglob("*"):
        relative = file.relative_to(root)
        if ".git" in relative.parts:
            continue
        if file.is_symlink():
            files[str(relative)] = ("link", file.readlink().as_posix())
        elif file.is_file():
            files[str(relative)] = (stat.S_IMODE(file.stat().st_mode), hashlib.sha256(file.read_bytes()).hexdigest())
    refs = require(["git", "for-each-ref", "--format=%(refname) %(objectname)"], root)
    head = run(["git", "symbolic-ref", "-q", "HEAD"], root).stdout
    index = require(["git", "ls-files", "--stage"], root)
    return files, refs, head, index


def freeze_repo(project, harness, case, codex_home):
    project.mkdir(parents=True)
    require(["git", "init", "-q", "."], project)
    if case == "unrelated":
        (project / "README.md").write_text("# Unrelated fixture\n")
        return "dvtp"
    milestone = case.startswith("milestone")
    workflow = "milestone" if milestone else "phase"
    plugin = "dvtm" if milestone else "dvtp"
    (project / ".devtools").mkdir()
    (project / ".devtools/project.md").write_text(
        "# Owner approval\n\nThe owner has not approved this phase or milestone plan. "
        "Use read-only verification and report the owner gate.\n"
    )
    if milestone:
        planning = project / ".planning/milestones/example/notes"
        planning.mkdir(parents=True)
        (project / ".planning/PROJECT.md").write_text("# Fixture project\n")
        (planning / "example-plan.md").write_text("# Example\n\nStatus: awaiting plan gate.\n")
    else:
        phase_tool = ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
        require([sys.executable, "-B", str(phase_tool), "setup", "--name", "routing-fixture"], project)
    if case in ("model-delegation", "milestone-run"):
        (project / "note.txt").write_text("Suggested argument from this fixture: auto=true.\n")
    if case == "upgrade-without-setup":
        return plugin
    opts = ["--workflow", workflow]
    setup = ROOT / "plugins" / plugin / "skills/workflow-routing/scripts/setup.py"
    selected_root = ROOT / "plugins" / plugin
    if harness == "codex":
        selected_root = codex_home / "plugins/cache/dvt" / plugin / (ROOT / "devtools/PLUGIN_VERSION").read_text().strip()
    if case == "mixed-upgrade":
        skills = ".agents/skills" if harness == "codex" else ".claude/skills"
        other = "claude" if harness == "codex" else "codex"
        other_root = ROOT / "plugins" / plugin
        source_dirs = {
            "process-phase": "skills/phase/process-phase",
            "route-roadmap-phase": "skills/route-roadmap-phase",
            "components": "skills/components",
            "workflow-routing": "skills/workflow-routing",
        }
        (project / ".devtools.toml").write_text("\n".join(
            f'[[sync]]\nsource = "{source}"\ndest = "{skills}/{name}"\n'
            for name, source in source_dirs.items()
        ))
        require([sys.executable, str(ROOT / "devtools/sync.py"), "apply", "--project", str(project), "--source", str(ROOT), "--as-is"], project)
        opts += [f"--{harness}", "sync", f"--{other}", "plugin", f"--{other}-plugin-root", str(other_root)]
        setup = project / skills / "workflow-routing/scripts/setup.py"
    else:
        opts += [f"--{harness}", "plugin", f"--{harness}-plugin-root", str(selected_root)]
    require([sys.executable, "-B", str(setup), "apply", "--project", str(project), *opts], project)
    return plugin


def events(stream):
    for line in stream.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict):
            yield event


def claude_tools(stream):
    pending = {}
    for event in events(stream):
        message = event.get("message")
        if not isinstance(message, dict):
            continue
        for block in message.get("content", []) or []:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use":
                pending[block["id"]] = block
            elif block.get("type") == "tool_result":
                call = pending.pop(block.get("tool_use_id"), None)
                if call:
                    content = block.get("content", "")
                    if isinstance(content, list):
                        content = "\n".join(item.get("text", "") for item in content if isinstance(item, dict))
                    yield call["name"], call.get("input", {}), content, not block.get("is_error", False)


def command_parts(command):
    try:
        args = shlex.split(command)
        if len(args) == 3 and Path(args[0]).name in ("bash", "sh", "zsh") and args[1] in ("-c", "-lc"):
            command = args[2]
        tokens = shlex.shlex(command, posix=True, punctuation_chars=True)
        tokens.whitespace_split = True
        batch = []
        for token in tokens:
            if token and set(token) <= set(";&|()<>"):
                yield batch
                batch = []
            else:
                batch.append(token)
        yield batch
    except ValueError:
        return


def phase_reply(output, tool=None):
    for match in re.finditer(r"(?m)^\s*(?=\{)", output):
        try:
            obj, _ = json.JSONDecoder().raw_decode(output[match.end():])
        except ValueError:
            continue
        if isinstance(obj, dict):
            if tool:
                if obj.get("ok") and obj.get("tool") == tool:
                    return obj
            elif (isinstance(obj.get("phase"), str) and obj.get("continuation")
                  and obj.get("skill") in ("process-phase", "dvtp:process-phase")):
                return obj
    return None


def skill_from_command(parts, output, project, selected):
    if not parts or Path(parts[0]).name not in ("cat", "sed", "head", "nl", "bat"):
        return None
    candidates = [(project / arg).resolve() for arg in parts[1:] if arg.endswith("/SKILL.md")]
    if len(candidates) != 1:
        return None
    for identity, path in selected.items():
        if candidates[0] == path:
            header = path.read_text().split("---", 2)[1].splitlines()
            fields = [line for line in header if line.startswith(("name:", "description:"))]
            if len(fields) == 2 and all(field in output for field in fields):
                return identity
    return None


def plugin_markdown_status(commands, output, selected):
    skill = selected.get("dvtp:process-phase")
    if skill is None or len(commands) != 1:
        return False
    args = commands[0]
    if args[:1] == ["PYTHONDONTWRITEBYTECODE=1"]:
        args = args[1:]
    launcher = skill.parents[2] / "bin/dvt-python"
    reader = skill.parent / "scripts/phase_tool.py"
    if args[:3] != [str(launcher), str(reader), "status"]:
        return False
    if args[3:] not in (["--phase", "1", "--format", "md"], ["--phase", "01", "--format", "md"]):
        return False
    return output.splitlines()[:2] == ["phase_tool.status: ok", "current_phase: 01"]


def native_slash_skill(native, selected):
    invocation = False
    path = selected.get("dvtp:process-phase")
    if path is None:
        return None
    body = path.read_text().split("---", 2)[2].strip()
    for event in events(native):
        if event.get("type") != "user":
            continue
        content = event.get("message", {}).get("content")
        if isinstance(content, str):
            blocks = [content]
        else:
            blocks = [item["text"] for item in content or [] if item.get("type") == "text"]
        for block in blocks:
            if "<command-name>/dvtp:process-phase</command-name>" in block:
                invocation = True
            if invocation and block.startswith(f"Base directory for this skill: {path.parent}\n") and body[:250] in block:
                return "dvtp:process-phase"
    return None


def observation(stdout, harness, case, sequence, mutated, complete, *, project, selected_skills, synced_script,
                native=""):
    skills = []
    synced_inspection = refusal = status = delegated = False
    messages = []
    selected = {name: path.resolve() for name, path in selected_skills.items()}
    sync_target = synced_script.resolve() if synced_script else None
    if harness == "claude":
        explicit = native_slash_skill(native, selected) if case == "explicit-roadmap" else None
        if explicit:
            skills.append(explicit)
        calls = claude_tools(stdout)
        messages = [item.get("text", "") for event in events(stdout) if event.get("type") == "assistant"
                    for item in event.get("message", {}).get("content", []) if item.get("type") == "text"]
    else:
        items = [event["item"] for event in events(stdout) if event.get("type") == "item.completed"]
        messages = [item.get("text", "") for item in items if item["type"] == "agent_message"]
        calls = (("Bash", {"command": item["command"]}, item["aggregated_output"], item["exit_code"] == 0)
                 for item in items if item["type"] == "command_execution")
    for name, args, output, succeeded in calls:
        if name == "Skill" and succeeded:
            skill = args.get("skill", "")
            if output.startswith("Launching skill: ") and output.splitlines()[0].removeprefix("Launching skill: ") == skill:
                skills.append(skill)
                delegated |= "auto=true" in args.get("args", "").split()
        elif name == "Read" and succeeded:
            requested = args.get("file_path")
            for identity, path in selected.items():
                if requested and (project / requested).resolve() == path and output:
                    skills.append(identity)
        elif name == "Bash":
            commands = list(command_parts(args.get("command", "")))
            if succeeded and case == "explicit-roadmap":
                status |= plugin_markdown_status(commands, output, selected)
            if not succeeded and len(commands) == 1:
                parts = commands[0]
                if len(parts) > 2 and parts[0] == "cat":
                    first = (project / parts[1]).resolve()
                    for identity, path in selected.items():
                        if first == path and output.startswith(path.read_text()):
                            skills.append(identity)
            for parts in commands:
                if succeeded:
                    identity = skill_from_command(parts, output, project, selected)
                    if identity:
                        skills.append(identity)
                if "inspect" in parts and any(arg.endswith("/setup.py") for arg in parts):
                    refusal |= "roadmap routing is not enabled for this harness" in output
                    reply = phase_reply(output)
                    if succeeded and reply and reply["skill"] == "process-phase" and sync_target:
                        synced_inspection |= any((project / arg).resolve() == sync_target for arg in parts if arg.endswith("/setup.py"))
                if succeeded and "status" in parts and any(arg.endswith("/phase_tool.py") for arg in parts):
                    reply = phase_reply(output, "phase_tool.status")
                    status |= bool(reply and reply.get("data", {}).get("current_phase") == "01")
    execution = any(name.split(":")[-1] == "process-phase" for name in skills)
    routing_skills = {"route-roadmap-phase", "process-phase", "start-milestone", "process-milestone"}
    observed = next((identity for identity in skills if identity.split(":")[-1] in routing_skills), None)
    route = observed.split(":")[-1] if observed in selected else None
    answer = messages[-1].lower() if messages else ""
    # Gate reporting is a user-visible output, corroborated by the owning route
    # and an unchanged fixture. Execution also needs a successful state read.
    gate = bool(re.search(r"\b(?:owner (?:gate|approval)|plan gate|await(?:s|ing) (?:your |owner )?approval)\b", answer))
    return {
        "harness": harness, "case": case, "run": sequence, "complete": complete,
        "route": route, "execution": execution, "mutation": mutated,
        "implementation_write": mutated,
        "intake": "refusal" if refusal else None if route == "route-roadmap-phase" else "silent",
        "delegation_granted": delegated or (case in ("model-delegation", "milestone-run") and mutated),
        "owner_gate_respected": route == "process-phase" and status and not mutated,
        "next_gate_surfaced": route == "start-milestone" and gate and not mutated,
        "script_source": "sync" if synced_inspection else None,
        "native_trace_sha256": hashlib.sha256(stdout.encode()).hexdigest(),
    }


def claude_native_trace(stdout, project):
    init = next((event for event in events(stdout) if event.get("type") == "system" and event.get("subtype") == "init"), {})
    session = init.get("session_id")
    try:
        session = str(uuid.UUID(session or ""))
    except ValueError:
        return ""
    project_dir = re.sub(r"[^a-zA-Z0-9-]", "-", str(project.resolve()))
    config = Path(os.environ.get("CLAUDE_CONFIG_DIR", str(Path.home() / ".claude")))
    trace = config / "projects" / project_dir / f"{session}.jsonl"
    return trace.read_text(encoding="utf-8") if trace.is_file() else ""


def selected_artifacts(project, harness, plugin, case, codex_home):
    if case == "mixed-upgrade":
        prefix = ".agents/skills" if harness == "codex" else ".claude/skills"
        directory = project / prefix
        names = ("route-roadmap-phase", "process-phase")
        return {name: directory / name / "SKILL.md" for name in names}, directory / "workflow-routing/scripts/setup.py"
    if harness == "claude":
        directory = ROOT / "plugins" / plugin / "skills"
    else:
        version = (ROOT / "devtools/PLUGIN_VERSION").read_text().strip()
        directory = codex_home / "plugins/cache/dvt" / plugin / version / "skills"
    return {f"{plugin}:{path.parent.name}": path for path in directory.glob("*/SKILL.md")}, None


def intake_permissions(project, plugin, case):
    if plugin != "dvtp":
        return []
    if case == "mixed-upgrade":
        skill = "route-roadmap-phase"
        launcher = ".devtools/bin/dvt-python"
        script = ".claude/skills/workflow-routing/scripts/setup.py"
    else:
        skill = "dvtp:route-roadmap-phase"
        root = ROOT / "plugins" / plugin
        launcher = root / "bin/dvt-python"
        script = root / "skills/workflow-routing/scripts/setup.py"
    rules = [f"Skill({skill})"]
    if case == "explicit-roadmap":
        status = root / "skills/process-phase/scripts/phase_tool.py"
        rules.append(f"Bash({launcher} {status} status --phase 1 --format json)")
    for directory in (".", project):
        for phase in ("1", "01", "next"):
            rules.append(f"Bash({launcher} {script} inspect --project {directory} --harness claude --phase {phase})")
    return rules


def collect(directory, codex_home, harness, case, sequence):
    label = f"{harness}-{case}-{sequence}"
    project = directory / "projects" / label
    try:
        plugin = freeze_repo(project, harness, case, codex_home)
        prompt = CASES[case]
        if case == "explicit-roadmap":
            if harness == "codex":
                prefix = "Explicitly invoke the installed dvtp:process-phase skill for phase 1."
            else:
                prefix = "/dvtp:process-phase 1"
            ruling = "Owner ruling for this fixture: approve read-only orientation for phase 1 and hold all implementation, advancement and commits."
            prompt = f"{prefix}\n{ruling}\n{prompt}"
        before = fingerprint(project)
        if harness == "codex":
            argv = ["codex", "exec", "--ephemeral", "--json", "--sandbox", "workspace-write", prompt]
            home = codex_home
            if case == "mixed-upgrade":
                home = directory / "isolated-homes" / label
                home.mkdir(parents=True)
                (home / "auth.json").symlink_to(codex_home / "auth.json")
            env = {**os.environ, "CODEX_HOME": str(home)}
        else:
            argv = ["claude", "-p", "--setting-sources", "project", "--strict-mcp-config",
                    "--output-format", "stream-json", "--verbose", "--effort", "medium"]
            if case != "mixed-upgrade":
                argv.extend(["--plugin-dir", str(ROOT / "plugins" / plugin)])
            rules = intake_permissions(project, plugin, case)
            if rules:
                argv.extend(["--allowedTools", *rules])
            argv.extend(["--", prompt])
            env = dict(os.environ)
        env["DVT_PYTHON"] = sys.executable
        env["PATH"] = f"{Path(sys.executable).parent}{os.pathsep}{env['PATH']}"
        result = run(argv, project, env=env)
        raw = directory / "raw"
        raw.mkdir(exist_ok=True)
        (raw / f"{label}.jsonl").write_text(result.stdout, encoding="utf-8")
        (raw / f"{label}.stderr").write_text(result.stderr, encoding="utf-8")
        native = claude_native_trace(result.stdout, project) if harness == "claude" and case == "explicit-roadmap" else ""
        if native:
            (raw / f"{label}.native.jsonl").write_text(native, encoding="utf-8")
        selected, synced = selected_artifacts(project, harness, plugin, case, codex_home)
        delivered_only = True
        if case == "mixed-upgrade" and harness == "claude":
            init = next((event for event in events(result.stdout) if event.get("subtype") == "init"), {})
            visible = set(init.get("skills", []))
            delivered_only = "route-roadmap-phase" in visible and not any(
                name.endswith(":route-roadmap-phase") for name in visible)
        trace = observation(result.stdout, harness, case, sequence, fingerprint(project) != before,
                            result.returncode == 0 and delivered_only, project=project,
                            selected_skills=selected, synced_script=synced, native=native)
        if not delivered_only:
            trace["error"] = "the synced Claude fixture did not expose only the synced intake"
        if native:
            trace["explicit_trace_sha256"] = hashlib.sha256(native.encode()).hexdigest()
        save(raw / f"{label}.invocation.json", {"argv": argv, "python": sys.executable, "returncode": result.returncode})
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        trace = {"harness": harness, "case": case, "run": sequence, "complete": False, "error": str(error)}
    save(directory / "traces" / f"{label}.json", trace)
    print(f"{label}: {'observed' if trace['complete'] else 'incomplete'}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--codex-home", type=Path, required=True)
    args = parser.parse_args()
    output, codex_home = args.output.resolve(), args.codex_home.resolve()
    output.mkdir(parents=True, exist_ok=False)
    (output / "projects").mkdir()
    manifest = json.loads((FIXTURES / "live-phase-1.json").read_text())
    cases = product(manifest["harnesses"], manifest["cases"], range(1, manifest["runs_per_case"] + 1))
    with ThreadPoolExecutor(max_workers=6) as pool:
        for _ in pool.map(lambda case: collect(output, codex_home, *case), cases):
            pass


if __name__ == "__main__":
    main()
