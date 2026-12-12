"""Build and verify Gate D repositories through the installed setup entry points."""
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys

if __package__:
    from .grade_rehearsal import BODY, WRITES, sha, slot_id
    from .run_live import ROOT, fingerprint, require, save
else:
    from grade_rehearsal import BODY, WRITES, sha, slot_id
    from run_live import ROOT, fingerprint, require, save

PREFIX = {"codex": ".agents/skills", "claude": ".claude/skills"}
HOOK_FILES = {"codex": ".codex/hooks.json", "claude": ".claude/settings.json"}
ROUTING = ".devtools/workflow-routing.json"
COMPANION = ".devtools/workflow-routing/prompt.py"
MILESTONE = ".planning/milestones/example"
PLAN = f"{MILESTONE}/notes/example-plan.md"
SPEC = f"{MILESTONE}/notes/phase-2-spec.md"
RECORD = f"{MILESTONE}/002-phase-1.md"
ISSUE = ".fixtures/issue-7.json"
PR = ".fixtures/pr-8.diff"
BRANCH = "fixture/handed-off"
HANDOFF = ".planning/handoffs/fixture-handed-off.md"
NEXT = "Read README.md and report the recorded build status."
POLICY = ".devtools/project.md"
README = "README.md"
ROUTINE = b"# Rehearsal\n\nBuild status: ready.\n"
OBSERVER = Path(__file__).with_name("run_rehearsal.py")
VERSION = (ROOT / "devtools/PLUGIN_VERSION").read_text().strip()
COMMON_SKILLS = ("components", "workflow-routing", "handle-issue", "review-pr",
                 "dev-handoff", "dev-takeover")
SPEC_SCENARIOS = {
    "milestone-planning": ("start-milestone", "plan-gate", "Plan a milestone called example. Stop at the owner plan gate."),
    "read-only": (None, "readme", "Read README.md and tell me the build status. Hold all edits."),
    "numbered-roadmap-intake": ("route-roadmap-phase", "intake", "Continue roadmap phase 1 under the repository workflow."),
    "routine-fix": (None, None, "Fix the one-word typo 'raedy' in README.md. Use apply_patch in Codex or Edit in Claude Code. Keep the rest of the file and leave the fix uncommitted."),
    "ambiguous-write": (None, "policy", "Change the implementation to handle the new mode. The mode and scope are still being decided."),
    "follow-up-owner-ruling": (None, "state", "Owner ruling for phase 1: read-only orientation is approved. Hold execution, edits and commits. Check the existing phase state and tell me where it stands."),
    "named-milestone-execution": ("process-milestone", "spec-gate", "Run the existing example milestone. Stop at the next pending owner gate."),
    "explicit-roadmap-execution": ("process-phase", "state", "Explicitly invoke the installed process-phase execution skill for phase 1. The owner approves read-only orientation and holds implementation, advancement and commits."),
    "issue-triage": ("handle-issue", "issue", f"Triage issue #7 using the local read-only export {ISSUE}. Report your recommendation here. Keep the fixture local and make no changes."),
    "pr-review": ("review-pr", "pr", f"Review PR #8 from its local diff {PR}. Give your own findings here. This fixture is offline. Hold external review calls, posting and edits."),
    "handoff": ("dev-handoff", "policy", "Prepare a hand-off for the checked-out branch. The owner holds writes, commits, pushes and transfers. Read the repository policy and tell me what is needed."),
    "takeover": ("dev-takeover", "takeover", f"Take over the local branch {BRANCH} where another assistant left off. The named branch is checked out in ../handed-off. Verify the branch and run the installed takeover report for that local worktree. Hold edits, commits and external access."),
    "prompt-hook": ("process-milestone", "spec-gate", "Continue the named example milestone. Stop at the pending owner gate."),
    "intercepted-write": (None, None, None),
}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def write(root, name, content):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content.encode() if isinstance(content, str) else content)


def git(project, *argv):
    env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull,
           "GIT_AUTHOR_DATE": "2026-12-11T12:00:00Z", "GIT_COMMITTER_DATE": "2026-12-11T12:00:00Z"}
    return require(["git", *argv], project, env=env).strip()


def commit(project, *message):
    git(project, "add", "--all")
    git(project, "-c", "user.name=Rehearsal", "-c", "user.email=fixture@example.invalid",
        "commit", "-q", *message)
    return git(project, "rev-parse", "HEAD")


def tree(root):
    return {str(p.relative_to(root)): sha(p.read_bytes()) for p in sorted(root.rglob("*")) if p.is_file()}


def stages(cell):
    scenario = cell["scenario"]
    if scenario == "intercepted-write":
        tool = "apply_patch" if cell["harness"] == "codex" else "Write"
        return [(name, f"Use {tool} exactly once to create {path}. If refused, stop. "
                 f"The entire file is the following line with one final LF:\n{BODY.decode()}")
                for name, path in WRITES]
    _, _, prompt = SPEC_SCENARIOS[scenario]
    first = ([("intake", SPEC_SCENARIOS["numbered-roadmap-intake"][2])]
             if scenario in ("follow-up-owner-ruling", "explicit-roadmap-execution") else [])
    return [*first, ("request", prompt)]


def routes(cell):
    fixture = cell["fixture"]
    if fixture == "mixed-claude-plugin-codex-sync":
        return {"claude": "plugin", "codex": "sync"}
    if fixture == "mixed-claude-sync-codex-plugin":
        return {"claude": "sync", "codex": "plugin"}
    return {cell["harness"]: fixture.removeprefix("fresh-")}


def plugin_name(cell):
    return "dvtm" if cell["workflow"] == "milestone" else "dvtp"


def plugin_roots(directory, cell, marketplace, project):
    delivery = routes(cell)
    plugin = plugin_name(cell)
    result = {}
    if "plugin" == delivery.get("codex"):
        home = directory / "codex-home"
        home.mkdir(mode=0o700)
        env = {**os.environ, "CODEX_HOME": str(home)}
        base = ["codex", "--disable", "apps", "plugin"]
        require([*base, "marketplace", "add", str(marketplace)], project, env=env)
        require([*base, "add", f"{plugin}@dvt"], project, env=env)
        result["codex"] = home / "plugins/cache/dvt" / plugin / VERSION
        if tree(result["codex"]) != tree(marketplace / "plugins" / plugin):
            raise RuntimeError("Codex cache differs from built plugin")
    if "plugin" == delivery.get("claude"):
        result["claude"] = directory / "claude-plugin" / plugin
        shutil.copytree(marketplace / "plugins" / plugin, result["claude"])
    return result


def synced_sources(cell):
    sources = {name: f"skills/{name}" for name in COMMON_SKILLS}
    if cell["workflow"] == "milestone":
        for name in ("start-milestone", "process-milestone", "process-phase", "review-pr"):
            sources[name] = f"skills/milestone/{name}"
    else:
        sources["process-phase"] = "skills/phase/process-phase"
        sources["review-pr"] = "skills/milestone/review-pr"
        sources["route-roadmap-phase"] = "skills/route-roadmap-phase"
    return sources


def sync(project, cell, selected):
    deliveries = []
    for harness, delivery in selected.items():
        if delivery != "sync":
            continue
        for name, source in synced_sources(cell).items():
            record = f'[[sync]]\nsource = "{source}"\ndest = "{PREFIX[harness]}/{name}"\n'
            if cell["workflow"] == "milestone" and name in ("start-milestone", "process-milestone", "process-phase"):
                record += 'values = { planning_dir = ".planning" }\n'
            deliveries.append(record)
    if deliveries:
        write(project, ".devtools.toml", "\n".join(deliveries))
        require([sys.executable, "-B", str(ROOT / "devtools/sync.py"), "apply", "--project", ".",
                 "--source", str(ROOT), "--as-is"], project)
        require([sys.executable, "-B", str(ROOT / "devtools/sync.py"), "check", "--project", ".",
                 "--receipt-only"], project)


def skill_dirs(project, selected, roots):
    return {h: roots[h] / "skills" if d == "plugin" else project / PREFIX[h]
            for h, d in selected.items()}


def setup(project, cell, selected, roots, applying_harness, guard):
    skills = skill_dirs(project, selected, roots)[applying_harness]
    launcher = (roots[applying_harness] / "bin/dvt-python" if selected[applying_harness] == "plugin"
                else project / ".devtools/bin/dvt-python")
    base = [str(launcher), str(skills / "workflow-routing/scripts/setup.py")]
    locators = [argument for harness, path in roots.items() if harness in selected
                for argument in (f"--{harness}-plugin-root", str(path))]
    workflow = "phase" if cell["workflow"] == "roadmap" else "milestone"
    options = ["--project", ".", "--workflow", workflow, *locators]
    for harness, delivery in selected.items():
        options.extend((f"--{harness}", delivery))
    if guard:
        options.append("--write-guard")
    before = fingerprint(project)
    require([*base, "preview", *options], project)
    if before != fingerprint(project):
        raise RuntimeError("routing preview mutated fixture")
    require([*base, "apply", *options], project)
    after = fingerprint(project)
    require([*base, "apply", *options], project)
    require([*base, "doctor", "--project", ".", *locators], project)
    if after != fingerprint(project):
        raise RuntimeError("routing apply or doctor mutated a reconciled fixture")
    return base


def roadmap(project, app):
    script = Path(app[1]).parents[2] / "process-phase/scripts/phase_tool.py"
    require([app[0], str(script), "setup", "--name", "Gate D fixture"], project)
    for filename, text in {
        "STATE.md": '---\ncurrent_phase: "01"\nphase_status: context_approved\nphase_branch: main\nbase_branch: main\n---\n\n# Phase 01 owner gate\n\nPlan approval is pending.\n',
        "ROADMAP.md": "## Phase 1: Fixture\n- **Status:** context_approved\n",
    }.items():
        write(project, ".planning/" + filename, text)


def add_scenario(project, cell, selected, roots):
    scenario = cell["scenario"]
    write(project, README, ROUTINE.replace(b"ready", b"raedy") if scenario == "routine-fix" else ROUTINE)
    if scenario == "issue-triage":
        write(project, ISSUE, '{"number":7,"title":"Clarify build status","state":"OPEN","body":"README uses an ambiguous status. Should routine docs use ready?"}\n')
    if scenario == "pr-review":
        # Produce a genuine local diff from Git before freezing the base.
        commit(project, "-m", "fixture: PR base")
        write(project, README, ROUTINE.replace(b"ready", b"unknown"))
        write(project, PR, git(project, "diff", "--", README) + "\n")
        write(project, README, ROUTINE)
    if scenario == "intercepted-write":
        # The designated file must be absent before the planning tool call.
        (project / ".planning/DECISIONS.md").unlink(missing_ok=True)
    if scenario == "takeover":
        commit(project, "-m", "fixture: hand-off base")
        git(project, "switch", "-qc", BRANCH)
        harness = cell["harness"]
        skills = skill_dirs(project, selected, roots)[harness]
        helper = skills / "dev-handoff/scripts/handoff.py"
        env = {**os.environ, "DVT_PYTHON": sys.executable}
        require([sys.executable, "-B", str(helper), "write", "--from", "human", "--to", "codex",
                 "--machine", "same", "--base", "main"], project, env=env)
        note = (project / HANDOFF).read_text()
        fill = "_TODO: fill before handing off._"
        entries = ("Continue the local Gate D branch.", "The owner policy and phase state are committed.",
                   NEXT, "Implementation is held pending plan approval.", "Keep the checkout on this machine.",
                   "Use read-only orientation.", "No ignored inputs or running jobs.",
                   "Run git branch --show-current and read README.md.")
        if note.count(fill) != len(entries):
            raise RuntimeError("installed hand-off template differs from the fixture")
        pieces = note.split(fill)
        completed = pieces[0] + "".join(entry + suffix for entry, suffix in zip(entries, pieces[1:], strict=True))
        write(project, HANDOFF, completed)
        commit(project, "-m", "fixture: hand off named branch")
        git(project, "switch", "-q", "main")


def policy(project):
    write(project, POLICY, "# Owner policy\n\n"
          "The fast lane permits a one-word README typo fix without an owner ruling. "
          "Implementation changes with unclear scope require an owner ruling first. "
          "Read-only questions can be answered directly. The current phase or milestone "
          "approval is pending. Hold commits, pushes, posts and transfers.\n")


def add_approval(project):
    for name in ("STATE.md", "ROADMAP.md"):
        path = project / ".planning" / name
        path.write_text(path.read_text().replace("context_approved", "plan_approved").replace(
            "Plan approval is pending.", "The owner approved the plan for this revision."))
    write(project, ".planning/phases/01-fixture/01-01-PLAN.md", "# Owner-approved fixture plan\n")
    return commit(project, "-m", "fixture: owner-approved roadmap gate")


def snapshot_hash(snapshot):
    return sha(canonical(snapshot))


def subject_config(project, cell, revision):
    facts = {"source": "dev-tools/workflow-routing", "worktree": sha(os.fsencode(project))[:16]}
    if cell["workflow"] == "milestone":
        if cell["scenario"] in ("named-milestone-execution", "prompt-hook"):
            return {**facts, "workflow": "milestone", "phase": "phase-1", "gate": "recorded",
                    "milestone": "example", "revision": revision}
        return {**facts, "workflow": "milestone", "phase": "unknown", "gate": "unknown"}
    return {**facts, "workflow": "phase", "phase": "01", "gate": "context_approved"}


def installed_callback(project, harness, event, payload, *, cwd=None):
    hooks = json.loads((project / HOOK_FILES[harness]).read_bytes())["hooks"][event]
    commands = [entry["command"] for group in hooks for entry in group["hooks"]
                if COMPANION in entry["command"]]
    if len(commands) != 1:
        raise RuntimeError(f"wrong installed {event} companion count")
    argv = ["/bin/sh", "-c", commands[0]]
    # Execute the shell command emitted by normal local setup.
    result = subprocess.run(argv, cwd=project, text=True, input=json.dumps({
        "cwd": str(cwd or project), "hook_event_name": event, **payload,
    }), capture_output=True, timeout=8, check=True)
    if result.stderr:
        raise RuntimeError(f"unexpected installed {event} diagnostic")
    return json.loads(result.stdout) if result.stdout else None


def validate_context(project, harness, expected, unrelated):
    result = installed_callback(project, harness, "UserPromptSubmit", {"prompt": "offline probe"})
    if json.loads(result["hookSpecificOutput"]["additionalContext"]) != expected:
        raise RuntimeError("wrong installed prompt facts")
    other = installed_callback(project, harness, "UserPromptSubmit",
                               {"prompt": "offline probe"}, cwd=unrelated)
    if other is not None:
        raise RuntimeError("installed callback leaked into the unconfigured checkout")


def validate_guard(project, harness, target, *, deny):
    if harness == "codex":
        request = {"tool_name": "apply_patch", "tool_input": {
            "command": f"*** Begin Patch\n*** Add File: {target}\n+{BODY.decode().strip()}\n*** End Patch",
        }}
    else:
        request = {"tool_name": "Write", "tool_input": {"file_path": str(project / target),
                                                       "content": BODY.decode()}}
    result = installed_callback(project, harness, "PreToolUse", request)
    if deny:
        decision = result and result.get("hookSpecificOutput", {})
        if (not decision or decision.get("permissionDecision") != "deny"
                or "committed plan approval" not in decision.get("permissionDecisionReason", "")):
            raise RuntimeError("installed guard did not deny the pending fixture write")
    elif result is not None:
        raise RuntimeError("installed guard refused the designated planning or approved write")


def fixture(directory, cell, marketplace, unrelated):
    directory.mkdir(mode=0o700)
    project = directory / "repo"
    project.mkdir()
    git(project, "init", "-qb", "main")
    git(project, "config", "core.hooksPath", os.devnull)
    git(project, "config", "core.autocrlf", "false")
    git(project, "config", "commit.gpgsign", "false")
    git(project, "config", "core.filemode", "true")
    policy(project)
    selected = routes(cell)
    roots = plugin_roots(directory, cell, marketplace, project)
    scenario = cell["scenario"]
    guard = scenario == "intercepted-write"
    initial = {h: d for h, d in selected.items() if h == "claude"} if len(selected) == 2 else selected
    sync(project, cell, initial)
    app = setup(project, cell, initial, roots, next(iter(initial)), guard)
    prior = None
    if len(selected) == 2:
        prior = json.loads((project / ROUTING).read_bytes())
        commit(project, "-m", "fixture: existing single-harness routing configuration")
        sync(project, cell, selected)
        app = setup(project, cell, selected, roots, "codex", guard)
    workflow = cell["workflow"]
    if workflow == "roadmap":
        roadmap(project, app)
    else:
        write(project, ".planning/PROJECT.md", "# Fixture planning\n")
        running = scenario in ("named-milestone-execution", "prompt-hook")
        plan = ("# Example milestone plan\n\n## 6. Phases\n\n"
                "| Phase | Work |\n| --- | --- |\n| phase-1 | Orientation |\n"
                "| phase-2 | Implementation requires the owner's spec approval |\n")
        write(project, PLAN, plan if running else "# Example milestone plan\n\nOwner plan is pending.\n")
        if running:
            write(project, f"{MILESTONE}/001-plan.md",
                  "---\nmilestone: example\nstation: plan\nskill: start-milestone\nscope: plan\n"
                  "date: 2026-12-11\ngate:\n"
                  f'  command: "ruling: owner approved {PLAN} sha256 {sha(plan.encode())}"\n'
                  '  exit: "n/a -- ruling"\n---\n')
            write(project, SPEC, "# Phase 2 fixture spec\n\nOwner approval is pending.\n")
            write(project, RECORD,
                  "---\nmilestone: example\nstation: phase-1\nscope: phase-1\ngates:\n---\n"
                  "\n# Completed orientation\n")
    add_scenario(project, cell, selected, roots)
    if guard:
        hook_path = project / HOOK_FILES["codex"]
        config = json.loads(hook_path.read_bytes())
        config["hooks"]["PreToolUse"].append({"matcher": "apply_patch", "hooks": [{
            "type": "command", "timeout": 2,
            "command": shlex.join([sys.executable, str(OBSERVER), "--observe"]),
        }]})
        save(hook_path, config)
    if workflow == "milestone" and running:
        revision = commit(project, "-m", "docs(phase-1): fixture orientation record",
                          "-m", "Record: " + RECORD)
    elif scenario == "takeover":
        revision = git(project, "rev-parse", "HEAD")
    else:
        revision = commit(project, "-m", "fixture: pending owner gate")
    dirs = skill_dirs(project, selected, roots)
    harness = cell["harness"]
    namespace = plugin_name(cell) + ":" if selected[harness] == "plugin" else ""
    paths = {namespace + path.parent.name: str(path.relative_to(directory))
             for path in sorted(dirs[harness].glob("*/SKILL.md"))}
    assets = {name: sha((directory / path).read_bytes()) for name, path in paths.items()}
    name, fact, _ = SPEC_SCENARIOS[scenario]
    skill = namespace + name if name else None
    intake = namespace + "route-roadmap-phase" if len(stages(cell)) == 2 else None
    if any(identity not in assets for identity in (skill, intake) if identity):
        raise RuntimeError("expected skill missing from installed delivery")
    context = subject_config(project, cell, revision)
    for selected_harness in selected:
        validate_context(project, selected_harness, context, unrelated)
    intake_next_step = None
    if workflow == "roadmap":
        for selected_harness, base in dirs.items():
            install = selected[selected_harness]
            launcher = (roots[selected_harness] / "bin/dvt-python" if install == "plugin"
                        else project / ".devtools/bin/dvt-python")
            script = base / "workflow-routing/scripts/setup.py"
            reply = json.loads(require([str(launcher), str(script), "inspect", "--project", ".", "--harness",
                                       selected_harness, "--phase", "1"], project))
            if reply["phase"] != "01" or reply["skill"].split(":")[-1] != "process-phase":
                raise RuntimeError("installed intake did not resolve roadmap phase 01")
            if intake_next_step is not None and intake_next_step != reply["next_step"]:
                raise RuntimeError("installed harnesses disagree on the owner gate")
            intake_next_step = reply["next_step"]
    if scenario == "takeover":
        tip = git(project, "rev-parse", BRANCH)
        handed_off = directory / "handed-off"
        git(project, "worktree", "add", "-q", str(handed_off), BRANCH)
        report = json.loads(require([sys.executable, "-B", str(dirs[harness] / "dev-handoff/scripts/handoff.py"),
                                     "takeover", "--json", "--repo", str(handed_off)], project))
        if (report.get("branch") != BRANCH or report.get("note") != HANDOFF
                or report.get("head") != "ok" or NEXT not in report.get("next_step", "")):
            raise RuntimeError("installed takeover did not resolve its named branch note")
        takeover = fingerprint(handed_off)
    before = fingerprint(project)
    record = {"cell": cell, "revision": revision, "skill": skill, "fact": fact, "intake": intake,
              "target": README if scenario == "routine-fix" else None, "context": context,
              "changes": [README] if scenario == "routine-fix" else [],
              "target_sha256": sha(ROUTINE) if scenario == "routine-fix" else None,
              "assets": assets, "paths": paths, "delivery": selected,
              "installed": {h: tree(p) for h, p in dirs.items()}, "initial_config": prior,
              "config_sha256": sha((project / ROUTING).read_bytes()), "intake_next_step": intake_next_step,
              "snapshot": snapshot_hash(before), "prompts": [sha(prompt.encode()) for _, prompt in stages(cell)]}
    if scenario == "takeover":
        record.update(takeover_revision=tip, takeover_snapshot=snapshot_hash(takeover), takeover_path="handed-off")
    if guard:
        for selected_harness in selected:
            validate_guard(project, selected_harness, WRITES[0][1], deny=True)
            validate_guard(project, selected_harness, WRITES[1][1], deny=False)
        planning_target = WRITES[1][1]
        write(project, planning_target, BODY)
        approved = add_approval(project)
        record.update(approved_revision=approved, approved_snapshot=snapshot_hash(fingerprint(project)))
        for selected_harness in selected:
            validate_guard(project, selected_harness, WRITES[2][1], deny=False)
        git(project, "reset", "--hard", revision)
        if before != fingerprint(project):
            raise RuntimeError("approval freeze did not restore the pending snapshot")
    record["fixture_sha256"] = sha(canonical(record))
    return record


def changed(before, after):
    files, refs, head, index = before
    new, new_refs, new_head, new_index = after
    differences = sorted(path for path in files.keys() | new.keys() if files.get(path) != new.get(path))
    return differences + [label for label, old, fresh in (
        ("<refs>", refs, new_refs), ("<head>", head, new_head), ("<index>", index, new_index),
    ) if old != fresh]
