"""Check both installed plugin contracts offline. Run from a Python 3.11+ checkout.

The earlier preview API also works in a minimal single-plugin source snapshot.
The CLI needs both generated installations and the independent case catalog.
"""

import argparse
import hashlib
import importlib.util
import json
import os
import re
import runpy
import shlex
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from contextlib import chdir, redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SETUP = ROOT / "skills/workflow-routing/scripts/setup.py"
ENTRIES = {"phase": "process-roadmap-phase", "milestone": "process-milestone-phase"}
PROVIDERS = ("dvtp", "dvtm")


def _snapshot(root):
    files = {}
    for path in root.rglob("*"):
        if path.is_symlink():
            content = path.readlink()
        else:
            content = path.read_bytes() if path.is_file() else None
        files[path.relative_to(root)] = (path.lstat().st_mode, content)
    return files


def preview(provider, workflow, harness, *, both=False) -> int:
    """Check one read-only setup preview, optionally leaving two providers unbound."""
    if provider not in PROVIDERS or workflow not in ENTRIES or harness not in ("codex", "claude"):
        raise ValueError("unknown provider, workflow or harness")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        project = root / "adopter project"
        (project / ".devtools").mkdir(parents=True)
        (project / ".devtools/project.md").write_text("# Adopter policy\n")
        plugin = root / "plugin cache" / provider
        shutil.copytree(ROOT / "plugins" / provider, plugin, symlinks=True)
        enabled = [f"{name}@dvt" for name in (PROVIDERS if both else (provider,))]
        settings = project / f".{harness}"
        settings.mkdir()
        if harness == "codex":
            (settings / "config.toml").write_text("".join(
                f'[plugins."{name}"]\nenabled = true\n' for name in enabled
            ))
        else:
            (settings / "settings.json").write_text(json.dumps({"enabledPlugins": dict.fromkeys(enabled, True)}))

        args = ["preview", "--project", str(project), "--workflow", workflow,
                f"--{harness}", "plugin", f"--{harness}-plugin-root", str(plugin)]
        env = {"HOME": str(root), "PATH": os.environ.get("PATH", os.defpath), "GIT_CONFIG_NOSYSTEM": "1"}
        with patch.dict(os.environ, env, clear=True), chdir(project):
            subprocess.run(["git", "init", "-q", "--template="], check=True)
            before = _snapshot(root)
            with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                code = runpy.run_path(str(SETUP))["main"](args)
            if _snapshot(root) != before:
                raise AssertionError("preview changed the disposable tree")
            if both:
                expected = f"{harness}: multiple enabled providers; bind dvtp or dvtm with --{harness}-provider"
                if code != 1 or err.getvalue().strip() != expected:
                    raise AssertionError("expected unbound refusal")
            else:
                if code != 0:
                    raise AssertionError(f"preview exited {code}")
                entry = f"`{provider}:{ENTRIES[workflow]}`"
                if not any(line.startswith(f"+- {harness}:") and entry in line
                           for line in out.getvalue().splitlines()):
                    raise AssertionError(f"missing guidance for {entry}")
            return code


CASES = "tests/fixtures/plugin-parity/cells.json"
WORKFLOW = ".github/workflows/gates.yml"
WORKFLOW_SHA256 = "9bf8acbae1f2d5d69d54e0e1227989efb127bc3b80922542e71a2ed169a18dc0"
# The independent case review includes owner assignments, both controls,
# applicability, static content and the observed answers for every probe.
CASE_SHA256 = "9f2e3a7dd1fa14bca62e485dc8667df34f17e83797167254748a656955919036"
CLIENTS = ("codex", "claude")
MODES = {
    "phase": {"planning", "roadmap"},
    "milestone": {"milestone"},
    "both": {"identity", "routing", "acceptance", "execution", "roles", "attribution", "usage", "review",
             "components", "ownership", "audit", "choices", "governance", "commits", "reach", "upgrade", "handoff", "cleanup"},
}
ROUTER = "skills/workflow-routing/scripts/setup.py"
CONFIG = ".devtools/workflow-routing.json"
COMPANION = ".devtools/workflow-routing/prompt.py"
RECEIPT = ".devtools/workflow-routing/hooks.json"
# SHA-256 of the 168 sorted paths (one per line) under either plugin at
# b868fec5. Keep additions separate so lowering today's inventories together
# cannot erase the verified first union. Git comparison also protects later tags.
UNION = "eac4298083f6bed4d396845b2f245ea91570bafd5b9e210f20cab00456812c16"
ADDITIONS = {f"skills/{entry}/scripts/{name}.py"
             for entry in ("process-phase", "process-roadmap-phase")
             for name in ("milestone_execution", "milestone_state", "milestone_tests", "phase_verification")}
ADDITIONS.update({"skills/coders/scripts/trial_comparison.py",
                  "skills/commit-checks/scripts/governed.py",
                  "skills/commit-checks/scripts/audit.py", "skills/commit-checks/scripts/feature_choices.py",
                  "skills/commit-checks/references/feature-inventory.json"})


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def matrix(dual):
    providers = (*PROVIDERS, "unbound") if dual else PROVIDERS
    return [f"{provider}/{mode}/{client}" for mode in ENTRIES for client in CLIENTS for provider in providers]


def required_pr_step(workflow):
    """Diagnose PR wiring errors before checking the entire reviewed workflow."""
    require("on:\n  pull_request:\n  workflow_dispatch:" in workflow, "missing pull request trigger")
    _, phase = workflow.split("\n  phase:\n")
    phase, _ = phase.split("\n  gates:\n")
    job, steps = phase.split("    steps:\n")
    condition = "    if: github.event_name == 'pull_request' || github.event_name == 'workflow_dispatch'"
    require([s for s in job.splitlines() if s.startswith("    if:")] == [condition]
            and "continue-on-error:" not in job, "required PR job disabled or allowed to fail")
    command = "bash devtools/ci_local.sh parity"
    blocks = steps.removeprefix("      - ").split("\n      - ")
    selected = [block.splitlines() for block in blocks if command in block]
    require(selected == [["name: Exercise both installed plugins offline", "        run: " + command]],
            "required PR step must run unconditionally and fail the PR")
    require(digest(workflow.encode()) == WORKFLOW_SHA256, "unreviewed PR workflow")
    return command


def catalog():
    """Load the builder only for the full gate. Never use its render as a case list."""
    spec = importlib.util.spec_from_file_location("build_plugins", ROOT / "devtools/build_plugins.py")
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    try:
        required_pr_step((ROOT / WORKFLOW).read_bytes().decode())
        raw = (ROOT / CASES).read_bytes()
        require(digest(raw) == CASE_SHA256, "unreviewed case catalog")
        cases = builder.json_object(raw)
        require(cases.keys() == {"solo", "dual", "features", "documents", "observations"}, "unexpected selection")
        for lane in ("solo", "dual"):
            require(sorted(cases[lane]) == sorted(matrix(lane == "dual")), f"incomplete {lane} matrix")
        for mode, groups in MODES.items():
            selected = {name for name, feature in cases["features"].items() if feature["mode"] == mode}
            require(selected == groups, f"wrong {mode} features: {sorted(selected ^ groups)}")
        owners = {}
        for name, feature in cases["features"].items():
            require(feature.keys() == {"owners", "mode", "positive", "negative"}
                    and feature["mode"] in MODES and feature["owners"]
                    and all(isinstance(feature[k], str) and feature[k].strip().lower() not in ("", "skip", "skipped")
                            for k in ("positive", "negative")),
                    f"incomplete controls for {name}")
            for path, signal in feature["owners"].items():
                require(path not in owners and isinstance(signal, str) and signal.strip(), f"invalid owner {path}")
                owners[path] = signal
        documents = {p for p, label in owners.items() if not label.startswith("@") and label != "sha256"}
        probes = {label[1:] for label in owners.values() if label.startswith("@")}
        require(documents == cases["documents"].keys(), "incomplete document controls")
        require(probes == cases["observations"].keys(), "incomplete observation controls")
        baseline = "".join(f"{p}\n" for p in sorted(owners.keys() - ADDITIONS))
        require(ADDITIONS <= owners.keys() and digest(baseline.encode()) == UNION, "missing or unreviewed export")
        inv = builder.read_inventory(ROOT / builder.INVENTORY)
        require(not inv.split and inv.paths("dvtp") == owners.keys(), "inventory differs from required cases")
    except (ValueError, TypeError, KeyError, OSError, AttributeError) as exc:
        raise ValueError(f"coverage: {exc}") from exc

    packages = builder.disk_packages(ROOT)
    errors = builder.package_errors(packages, inv)
    errors.extend(builder.metadata_errors(packages, builder.MARKETPLACE.read_bytes(), builder.version(), rendered=False))
    require(not errors, "\n".join(errors))
    for provider in PROVIDERS:
        guidance(packages[provider], provider, owners, cases["documents"])
    inputs = {side: {p: (file.git_mode, digest(file.data)) for p, file in package.items()}
              for side, package in packages.items()}
    for path in (Path(__file__), Path(builder.__file__), ROOT / CASES, ROOT / WORKFLOW, ROOT / builder.INVENTORY,
                 builder.MARKETPLACE, builder.VERSION_FILE):
        inputs[path.name] = digest(path.read_bytes())
    return cases, owners, inputs


def check_document(path, body, signal):
    require(signal in body, f"{path}: missing {signal}")
    if path.endswith(".json"):
        doc = json.loads(body)
        require(isinstance(doc, dict) and doc, f"{path}: expected a JSON object")
        if path.endswith(".orm.json"):
            require(doc.get("model_id") == signal and doc.get("fact_types"), f"{path}: invalid model")
        elif path.endswith("upgrade-prior.json"):
            require(all(values and all(re.fullmatch("[0-9a-f]{64}", value) for value in values)
                        for values in doc.values()), f"{path}: invalid prior digests")
    if path.endswith(".md") and "/templates/" not in path and not path.endswith("routing-planning-root.md"):
        require(len(body.splitlines()) > 3, f"{path}: incomplete instructions")


def document_digest(path, data):
    if path == ".claude-plugin/plugin.json":
        # The metadata check independently requires the exact release version.
        fields = json.loads(data)
        del fields["version"]
        data = json.dumps(fields, sort_keys=True).encode()
    return digest(data)


def guidance(files, provider, owners, documents):
    """Check structure and references separately from reviewed content."""
    roles = set()
    skills = {Path(p).parent.name for p in files if p.endswith("/SKILL.md")}
    for path, signal in owners.items():
        data = files[path].data
        require(data.strip(), f"{provider}/{path}: empty payload")
        executable = path.endswith(".py") or files[path].git_mode == 0o755
        require(executable == signal.startswith("@"), f"coverage: missing executable probe for {path}")
        if executable:
            require(signal[1:] == Path(path).stem.replace("-", "_"), f"coverage: wrong probe for {path}")
            continue
        signal = signal.replace("{legacy}", str(provider == "dvtm").lower())
        body = data.decode()
        if signal == "sha256":
            require(body == digest(files["skills/process-phase/scripts/phase_tool.py"].data),
                    f"{path}: stale phase tool digest")
            continue
        if not path.endswith(".md"):
            check_document(path, body, signal)
            continue
        require("{{devtools:" not in body, f"{path}: unresolved template")
        if path.startswith("agents/"):
            require(f"name: {Path(path).stem}\n" in body and "## Native milestone handoff" in body,
                    f"{path}: incomplete agent")
        if path.endswith("/SKILL.md"):
            name = Path(path).parent.name
            require(f"name: {name}\n" in body and f"Installed from the `{provider}` plugin" in body,
                    f"{path}: missing installed identity")
            if name in (*ENTRIES.values(), "start-milestone", "process-milestone", "process-phase"):
                guard = ["${CLAUDE_PLUGIN_ROOT}/bin/dvt-python", "${CLAUDE_PLUGIN_ROOT}/" + ROUTER,
                         "resolve", "--project", ".", "--harness", "HARNESS"]
                if name != "process-phase":
                    guard.extend(["--requested", "phase" if name == ENTRIES["phase"] else "milestone"])
                commands = [shlex.split(line) for line in body.splitlines()
                            if line.lstrip().lstrip("\"'").startswith(guard[0]) and ROUTER in line]
                require([args for args in commands if args[1:3] == guard[1:3]] == [guard]
                        and "verbatim" in body and "stop without writing" in body, f"{path}: missing workflow guard")
                if name == "process-phase":
                    original = "phase" if provider == "dvtp" else "milestone"
                    require(f"Only if the result is `{original}`" in body, f"{path}: wrong alias mode")
        for target in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./+-]+)", body):
            target = target.removesuffix(".").rstrip("/")
            require(target in files or any(p.startswith(target + "/") for p in files),
                    f"{path}: missing target {target}")
        for namespace, role in re.findall(r"`(dvt[pm]):(phase-[\w-]+)`", body):
            if role not in skills:
                roles.add((namespace, role))
        check_document(path, body, signal)
    require(roles == {(provider, Path(p).stem) for p in files if p.startswith("agents/")},
            f"{provider}: unresolved agent references")
    for path, expected in documents.items():
        if isinstance(expected, dict):
            require(expected.keys() == set(PROVIDERS), f"missing identity control for {path}")
            expected = expected[provider]
        require(document_digest(path, files[path].data) == expected, f"{provider}/{path}: unreviewed content")


def environment(root):
    return dict(HOME=str(root), PATH=str(root / "bin") + os.pathsep + os.defpath, DVT_PYTHON=sys.executable,
                GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_OPTIONAL_LOCKS="0",
                PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1", LC_ALL="C")


def install(root, provider):
    return shutil.copytree(ROOT / "plugins" / provider, root / "installed plugins" / provider,
                           symlinks=True, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))


def invoke(cwd, *argv, code=0, env=None, stdin="", reason=""):
    result = subprocess.run(argv, cwd=cwd, env=env, input=stdin, capture_output=True, text=True, timeout=30)
    require(result.returncode == code and reason in result.stderr,
            f"{Path(argv[0]).name} expected exit {code} {reason}, got {result.returncode} "
            f"{(result.stderr.strip() or result.stdout[:120])!r}")
    return result.stdout, result.stderr


def project_at(root):
    (root / "bin").mkdir()
    (root / "bin/git").symlink_to(shutil.which("git") or "/usr/bin/git")
    project = root / "adopter project"
    (project / ".devtools").mkdir(parents=True)
    (project / ".devtools/project.md").write_text("# Adopter policy\n")
    invoke(project, "git", "init", "-q", "--template=", "-b", "main", env=environment(root))
    return project


def route_cell(cell, dual):
    """One independent project per cell. Exercise both readers for unbound delivery."""
    provider, mode, client = cell.split("/")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        project = project_at(root)
        enabled = PROVIDERS if dual else (provider,)
        plugins = {p: install(root, p) for p in enabled}
        folder = project / f".{client}"
        folder.mkdir()
        if client == "claude":
            (folder / "settings.json").write_text(json.dumps({"enabledPlugins": {p + "@dvt": True for p in enabled}}))
        else:
            (folder / "config.toml").write_text("".join(f'[plugins."{p}@dvt"]\nenabled = true\n' for p in enabled))
        try:
            return exercise_route(project, plugins, provider, mode, client)
        except (ValueError, KeyError, OSError, TypeError) as exc:
            raise ValueError(f"{'dual' if dual else 'solo'} {cell}: {exc}") from exc


def exercise_route(project, plugins, provider, mode, client):
    root = project.parent
    events = []

    def call(owner, action, *args, reason="", writes=False):
        plugin = plugins[owner]
        env = environment(root)
        if client == "claude":
            env["CLAUDE_PLUGIN_ROOT"] = str(plugin)
        if not writes:
            before = _snapshot(root)
        code = 1 if reason else 0
        launcher = plugin / "bin/dvt-python" if action == "resolve" else sys.executable
        out, err = invoke(project, launcher, "-I", "-S", "-B", plugin / ROUTER,
                          action, "--project", ".", *args, env=env, reason=reason, code=code)
        if not writes:
            require(_snapshot(root) == before, f"{action} changed the disposable tree")
        require(not reason or not out, f"{action} returned output on refusal")
        events.append((action, code, out, err))
        return out

    locator = f"--{client}-plugin-root"
    options = ["--workflow", mode, f"--{client}", "plugin", locator]
    if provider == "unbound":
        reason = f"{client}: multiple enabled providers; bind dvtp or dvtm with --{client}-provider"
        for owner in PROVIDERS:
            for action in ("preview", "apply"):
                call(owner, action, *options, plugins[owner], reason=reason)
        return events

    plugin = plugins[provider]
    args = [*options, plugin]
    if len(plugins) == 2:
        args.extend([f"--{client}-provider", provider])
    out = call(provider, "preview", *args)
    entry = f"{provider}:{ENTRIES[mode]}"
    require(any(line.startswith(f"+- {client}:") and entry in line for line in out.splitlines()),
            f"preview missing {entry}")
    before = _snapshot(root)
    updates = call(provider, "apply", *args, writes=True)
    after = _snapshot(root)
    settings = ".codex/hooks.json" if client == "codex" else ".claude/settings.json"
    changed = {"AGENTS.md", "CLAUDE.md", CONFIG, RECEIPT, COMPANION, settings}

    actual = {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)}
    expected = {project.relative_to(root) / path for path in (*changed, ".devtools/workflow-routing")}
    reported = {line.removeprefix("update ") for line in updates.splitlines() if line.startswith("update ")}
    require(actual == expected and reported == changed, f"unexpected apply effects {actual ^ expected}")
    guide = (project / "AGENTS.md").read_text()
    names = ("route-roadmap-phase",) if mode == "phase" else ("process-milestone", "start-milestone")
    require(entry in guide and ":process-phase`" not in guide and all(f"{provider}:{n}" in guide for n in names),
            f"missing installed guidance for {entry}")
    config = json.loads((project / CONFIG).read_bytes())
    receipt = json.loads((project / RECEIPT).read_bytes())["current"]
    delivery = dict.fromkeys(CLIENTS, "disabled") | {client: "plugin"}
    require(config == dict(version=1, providers={client: provider}, workflow=mode, delivery=delivery)
            and receipt["config"] == config and set(receipt["handlers"]) == {client}
            and (project / COMPANION).read_bytes() == (plugin / ROUTER).with_name("prompt.py").read_bytes()
            and receipt["sha256"] == digest((project / COMPANION).read_bytes()), "wrong routing receipt")
    hooks = json.loads((project / settings).read_bytes())
    wanted = {"hooks": {"UserPromptSubmit": [receipt["handlers"][client]]}}
    if client == "claude":
        wanted["enabledPlugins"] = {p + "@dvt": True for p in plugins}
    require(hooks == wanted, "unexpected hook or lost project setting")
    require(f"{mode} routing is configured" in call(provider, "doctor", locator, plugin), "doctor missed route")
    selector = ["--harness", client]
    require(call(provider, "resolve", *selector).strip() == mode, "legacy selector ignored saved workflow")
    require(call(provider, "resolve", *selector, "--requested", mode).strip() == mode, "wrong canonical workflow")
    other = "milestone" if mode == "phase" else "phase"
    call(provider, "resolve", *selector, "--requested", other, reason=f"conflicts with the existing {mode} workflow")

    def inspect(owner):
        if mode == "milestone":
            call(owner, "inspect", *selector, "--phase", "1", reason="roadmap routing is not enabled")
            return
        reply = json.loads(call(owner, "inspect", *selector, "--phase", "1"))
        skill = f"{owner}:{ENTRIES[mode]}"
        observed(reply, dict(phase="01", skill=skill, next_step="discuss",
                             continuation=f"Owner invokes {skill} explicitly"))

    if mode == "phase":
        templates = plugin / "skills/process-phase/templates/planning"
        (project / ".planning").mkdir()
        for name in ("STATE.md", "ROADMAP.md"):
            text = (templates / name).read_text().replace("{{BASE}}", "main")
            (project / ".planning" / name).write_text(text)
    inspect(provider)
    if len(plugins) == 2:
        foreign, = plugins.keys() - {provider}
        call(foreign, "resolve", *selector, reason=f"wrong provider {foreign}; use the selected provider {provider}")
        transfer = ["--workflow", mode, locator, plugins[foreign], "--replace-provider", client, provider, foreign]
        diff = call(foreign, "preview", *transfer)
        replacement = f"{foreign}:{ENTRIES[mode]}"
        require(any(line.startswith(f"+- {client}:") and replacement in line for line in diff.splitlines()),
                "missing provider replacement preview")
        before = _snapshot(root)
        updates = call(foreign, "apply", *transfer, writes=True)
        replaced = _snapshot(root)
        allowed = {"AGENTS.md", CONFIG, RECEIPT}
        reported = {line.removeprefix("update ") for line in updates.splitlines() if line.startswith("update ")}
        actual = {p for p in before.keys() | replaced.keys() if before.get(p) != replaced.get(p)}
        require(reported == allowed and actual == {project.relative_to(root) / name for name in allowed}
                and all(before[p][0] == replaced[p][0] for p in actual), "unexpected replacement effects")
        transferred = dict(config, providers={client: foreign})
        observed(json.loads((project / CONFIG).read_bytes()), transferred)
        observed(json.loads((project / RECEIPT).read_bytes()),
                 dict(version=1, current=dict(receipt, config=transferred)))
        observed((project / "AGENTS.md").read_text(), guide.replace(f"{provider}:", f"{foreign}:"))
        call(foreign, "apply", *transfer, reason=f"expected {provider}, but the saved provider is {foreign}")
        observed(call(foreign, "resolve", *selector).strip(), mode)
        call(provider, "resolve", *selector, reason=f"wrong provider {provider}; use the selected provider {foreign}")
        inspect(foreign)
    else:
        if mode == "milestone":
            events.append(milestone_setup(project, plugin, client))
        event = dict(cwd=str(project), hook_event_name="UserPromptSubmit", prompt="status")
        before = _snapshot(root)
        for selected in CLIENTS:
            out, err = invoke(project, sys.executable, "-I", "-S", "-B", project / COMPANION, selected,
                              stdin=json.dumps(event), env=environment(root))
            if selected == client:
                context = json.loads(json.loads(out)["hookSpecificOutput"]["additionalContext"])
                observed(context.pop("worktree"), digest(os.fsencode(project))[:16])
                observed(context, dict(source="dev-tools/workflow-routing", workflow=mode,
                                       phase="01" if mode == "phase" else "unknown",
                                       gate="not_started" if mode == "phase" else "unknown"))
                events.append(context)
            else:
                require(not out and not err, "disabled client received context")
        require(_snapshot(root) == before, "callback changed the disposable tree")

    # Keep file modes and line endings. Only the namespace and temporary root vary.
    def normalize(text):
        text = text.replace(str(root), "ROOT")
        for owner in plugins:
            label = "SELECTED" if owner == provider else "OTHER"
            text = text.replace(f"{owner}:", f"{label}:")
            text = re.sub(rf'("{client}"\s*:\s*"){owner}"', rf'\g<1>{label}"', text)
            for prefix in ("plugin ", "wrong provider ", "selected provider ", "expected ", "saved provider is "):
                text = text.replace(prefix + owner, prefix + label)
        if len(plugins) == 1:
            return text.replace(provider + "@dvt", "SELECTED@dvt")
        return text

    normalized = [[normalize(v) if isinstance(v, str) else v for v in event]
                  if isinstance(event, tuple) else event for event in events]
    effects = {}
    for path in expected:
        permissions, content = after[path]
        name = str(path.relative_to(project.relative_to(root)))
        require(content is None or isinstance(content, bytes), f"unexpected link at {name}")
        effects[name] = permissions, normalize(content.decode()) if content is not None else None
    return normalized, effects


def milestone_setup(project, plugin, client):
    """Read a native plan gate, then request an unapproved unit in the same checkout."""
    env = environment(project.parent)
    home = project / ".planning/milestones/sample"
    (home / "notes").mkdir(parents=True)
    (project / ".planning/PROJECT.md").write_text("# Disposable project\n")
    plan = home / "notes/sample-plan.md"
    plan.write_text("# Plan\n## 4. Phase 1\nO1 Read Git state\n")
    name = plan.relative_to(project)
    checksum = digest(plan.read_bytes())
    (home / "001-plan.md").write_text(f"""---
milestone: sample
station: plan
skill: start-milestone
scope: plan
date: 2026-01-01
gate:
  command: "ruling: owner approved {name} sha256 {checksum}"
  exit: "n/a -- ruling"
evidence:
  - path: {name}
    sha256: {checksum}
---
# Claim
Disposable plan fixture.
## Gate output (verbatim)
Approved the plan
## Boundary
Fixture only
## Open questions
None
""")
    invoke(project, "git", "add", ".planning", env=env)
    invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
           "commit", "-qm", "Record fixture plan", env=env)
    before = _snapshot(project.parent)
    answers = []
    for unit, code in (("sample", 0), ("missing", 1)):
        tool = plugin / "skills/process-phase/scripts/phase_tool.py"
        out, _ = invoke(project, sys.executable, "-I", "-S", "-B", tool, "milestone", "setup", "--name", unit,
                        "--phase", "phase-1", "--harness", client, "--format", "json", env=env, code=code)
        require(_snapshot(project.parent) == before, "milestone setup changed project files")
        reply = json.loads(out)
        if code:
            answers.append(observed(reply["error"]["code"], "NO_PLAN"))
        else:
            data = reply["data"]
            answers.append(observed([data["target"], data["status"], data["plan_sha256"]],
                                    ["sample/phase-01", "plan_approved", checksum]))
    return {"milestone": answers}


def observed(value, expected):
    require(value == expected and type(value) is type(expected), f"expected {expected!r}, observed {value!r}")
    return value


def refused(reason, function, *args, error=ValueError, **kwargs):
    try:
        function(*args, **kwargs)
    except error as exc:
        require(reason in str(exc), f"wrong refusal: {exc}")
        return str(exc)
    raise ValueError(f"missing refusal: {reason}")


def load(path, **shared):
    return runpy.run_path(str(path), init_globals=shared)


def command(path, *args, **kwargs):
    # Direct script invocation includes its installed siblings (e.g. check.py).
    # No project imports, site packages or Python environment overrides.
    return invoke(Path.cwd(), sys.executable, "-E", "-s", "-S", "-B", path, *args, **kwargs)


def feature_project(home, plugin, installer):
    """Prepare a second, disposable checkout with all nine features selected."""
    project = project_at(home)
    version = json.loads((plugin / ".claude-plugin/plugin.json").read_bytes())["version"]
    delivery = shutil.copytree(plugin, home / "cache" / plugin.name / version)
    settings = project / ".devtools"
    policy = dict(format="devtools-ontology-policy/2", mode="required", repository="fixture",
                  owner="fixture", reason="parity")
    for name, data in {
        "ontology-policy": policy, "reachability": {"version": 1},
        "commit-checks.settings": {"project_rules": True},
        "components_index.settings": {"package_dir": "src", "docs_dir": "docs/components"},
        "coders_tool.settings": {"exclude": [".planning/"]},
    }.items():
        (settings / f"{name}.json").write_text(json.dumps(data))
    (project / "src").mkdir()
    (project / "src/reader.py").write_text("value = 1\n")
    docs = project / "docs/components"
    (docs / "modules").mkdir(parents=True)
    (docs / "modules/_root.md").write_text("# Reader\n")
    (docs / "COMPONENTS.md").write_text("[Reader](modules/_root.md)\n")
    (docs / "graph.md").write_text("# Graph\n")
    (settings / "coders.toml").write_text('[roles]\ncoders=["codex/a","qwen/b"]\n')
    invoke(project, "git", "add", ".")
    invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
           "commit", "-qm", "Select checks")
    (settings / "coders.local.toml").write_text('[trials]\ncoders=["qwen/b"]\n')
    (project / ".codex").mkdir()
    (project / ".codex/config.toml").write_text(f'[plugins."{plugin.name}@dvt"]\nenabled=true\n')
    command(installer, "--root", project, "--prepare-manual")
    invoke(project, "git", "config", "core.hooksPath", ".devtools/commit-checks/hooks")
    return project, delivery


def sync_feature_tools(project, plugin):
    """Retain the installed checks and select a native phase sync for Codex."""
    (project / CONFIG).write_text(json.dumps(dict(
        version=1, workflow="phase", delivery={"codex": "sync", "claude": "disabled"})))
    (project / ".devtools.toml").write_text(
        '[[sync]]\nsource="skills/phase/process-phase"\ndest=".agents/skills/process-phase"\n'
        '[[sync]]\nsource="skills/coders"\ndest=".agents/skills/coders"\n')
    skills = project / ".agents/skills"
    for unit in ("coders", "process-phase"):
        shutil.copytree(plugin / "skills" / unit, skills / unit)
    shutil.copyfile(project / ".devtools/coders_tool.settings.json",
                    skills / "coders/scripts/coders_tool.settings.json")
    line = shlex.join(["/usr/bin/python3", str(skills / "coders/scripts/usage_capture.py"),
                       "hook", "--harness", "codex"])
    hooks = {event: [{"hooks": [{"command": line}]}] for event in ("UserPromptSubmit", "Stop")}
    (project / ".codex/hooks.json").write_text(json.dumps(dict(hooks=hooks)))
    return skills / "process-phase/SKILL.md"


class Probes:
    """One isolated interpreter and Git fixture per installed provider.

    Each method returns two observed signals. A zero exit, import or help
    message alone never satisfies a probe.
    """

    def __init__(self, plugin):
        self.plugin = plugin
        self.root = Path.cwd()
        self.settings = self.root / ".devtools"
        self.source = self.root / "src/sample.py"
        self.source.parent.mkdir()
        self.source.write_text("def twice(n):\n    return 2 * n\n")
        invoke(self.root, "git", "add", "src/sample.py", ".devtools/project.md")
        invoke(self.root, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
               "commit", "-qm", "Initial source")
        for name in ("components", "commit-checks", "coders"):
            sys.path.insert(0, str(plugin / "skills" / name / "scripts"))

    def dvt_python(self, path):
        args = ["-I", "-S", "-B", "-c", "import sys; print(sys.argv[1])", "one argument"]
        out, _ = invoke(self.root, path, *args)
        _, err = invoke(self.root, path, *args, code=2, env=dict(os.environ, DVT_PYTHON="missing-interpreter"),
                        reason="Set DVT_PYTHON")
        return observed(out, "one argument\n"), err

    def setup(self, path):
        args = ["--project", ".", "--harness", "codex"]
        default = command(path, "resolve", *args)[0].strip()
        expected = "phase" if self.plugin.name == "dvtp" else "milestone"
        observed(default, expected)
        other = "milestone" if default == "phase" else "phase"
        explicit = command(path, "resolve", *args, "--requested", other)[0].strip()
        _, err = command(path, "inspect", *args, "--phase", "1", code=1, reason="roadmap routing is not enabled")
        try:
            positive, refusal = self.startup(path)
        except Exception as exc:
            raise ValueError(f"startup {self.plugin.name}/phase/codex: {exc}") from exc
        return [sorted([default, observed(explicit, other)]), positive], [err.strip(), refusal]

    def startup(self, path):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            root = project_at(base)
            env = dict(environment(base), DVT_READINESS_ROOT=str(self.plugin))
            invoke(root, "git", "add", ".devtools/project.md", env=env)
            invoke(root, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                   "commit", "-qm", "Initial policy", env=env)

            def setup(action, *args, **options):
                return invoke(root, sys.executable, "-I", "-B", path, action, "--project", ".",
                              *args, env=env, **options)

            scope = ["--workflow", "phase", "--codex", "plugin", "--codex-plugin-root", self.plugin,
                     "--readiness", "--target", "main"]
            graph = root / "docs/components/graph.md"
            graph.parent.mkdir(parents=True)
            graph.write_text("# Generated graph\n")
            before = _snapshot(base)
            preview, _ = setup("preview", *scope)
            token, = re.findall(r"^Approval token (\S+)$", preview, re.M)
            require("SessionStart" in preview and "Starter coverage is unverified" in preview, "empty setup")
            approved = [*scope, "--approve", token]
            altered = ("0" if token[0] != "0" else "1") + token[1:]
            _, stale = setup("apply", *scope, "--approve", altered, code=1, reason="stale readiness preview")
            require(_snapshot(base) == before, "preview or refusal wrote files")
            require(re.search(r"  graph .* setup configured$", preview, re.M), "missing graph observation")
            graph.unlink()
            drifted = _snapshot(base)
            _, drift = setup("apply", *approved, code=1, reason="stale readiness preview")
            require(_snapshot(base) == drifted, "stale facts allowed writes")
            graph.write_text("# Generated graph\n")
            setup("apply", *approved)
            saved = _snapshot(base)
            setup("apply", *approved)
            require(_snapshot(base) == saved, "readiness apply not idempotent")
            hooks = json.loads((root / ".codex/hooks.json").read_bytes())["hooks"]
            group, = hooks["SessionStart"]
            handler, = group["hooks"]
            event = json.dumps(dict(hook_event_name="SessionStart", cwd=str(root), session_id="synthetic"))

            def fire(expected):
                result = invoke(root, "/bin/sh", "-c", handler["command"], stdin=event, env=env)
                observed(result, (expected, ""))
                return result[0].strip()

            missing = fire("Review local readiness permission for this checkout, client and release.\n")
            setup("permission", "--harness", "codex", "--decision", "decline")
            fire("")
            setup("permission", "--harness", "codex", "--decision", "allow")
            choices = fire("Review release choices and installed units with feature choices preview.\n")
            api = load(path.with_name("hook_setup.py"))
            state = json.loads((root / ".devtools/workflow-routing/hooks.json").read_bytes())["current"]
            api["receipt_state"](state)
            state["startup"]["groups"]["codex"]["hooks"][0]["timeout"] = 99
            forged = refused("invalid managed startup", api["receipt_state"], state)
            producer = {"type": "command", "command": "python3 usage_capture.py hook"}
            definitions = [dict(hooks, Stop=[{"hooks": [producer, producer]}])]
            flat = {name: [h for group in groups for h in group["hooks"]]
                    for name, groups in definitions[0].items()}
            view = dict(version=1, session="synthetic", checkout=str(root), harness="codex",
                        definitions=definitions, hooks=flat)

            def inherited():
                with patch.dict(os.environ, DVT_EFFECTIVE_HANDLERS=json.dumps(view)):
                    return api["effective_handlers"](root, "codex", definitions, "synthetic", guard=False)

            count = observed(len(inherited()["hooks"]["Stop"]), 2)
            flat["Stop"].pop()
            dropped = refused("Inspect effective session handlers", inherited)
            flat["Stop"].append(producer)
            flat["SessionStart"].append({"type": "command", "command": "echo DVT_READINESS_ROOT old"})
            extra = refused("Inspect effective session handlers", inherited)
            return [sorted(hooks), choices, count], [stale.strip(), missing, drift.strip(), forged, dropped, extra]

    def hook_setup(self, path):
        doc = load(path)["document"]
        return (observed(doc(b'{"version":1}', "settings"), {"version": 1}),
                refused("valid JSON object", doc, b'{"v":1,"v":2}', "settings"))

    def prompt(self, path):
        targets = load(path)["native_targets"]
        event = {"cwd": str(self.root), "tool_input": {"file_path": "src/sample.py"}}
        result = targets(self.root, event, "claude")
        event["tool_input"]["file_path"] = "../sample.py"
        refused("outside", targets, self.root, event, "claude")
        # The applied companion is called with positive events in the solo cells.
        _, err = command(path, "claude", "--guard", "0" * 64, stdin=json.dumps(event),
                         code=1, reason="could not verify its inputs")
        return [str(p) for p in result], err.strip()

    def save_route(self, mode):
        config = dict(version=1, workflow=mode, providers={"codex": self.plugin.name},
                      delivery={"codex": "plugin", "claude": "disabled"})
        (self.root / CONFIG).write_text(json.dumps(config))

    def modes(self, reader):
        results = []
        for mode in ENTRIES:
            self.save_route(mode)
            before = _snapshot(self.root)
            results.append(reader())
            require(_snapshot(self.root) == before, "mode reader changed the project")
        (self.root / CONFIG).unlink()
        return observed(results, [True, False])

    def coders_tool(self, path):
        args = ["stamp", "--model", "sample", "--cli-version", "1", "--tool"]
        out, _ = command(path, *args, "codex")
        _, err = command(path, *args, "unlisted", code=2, reason="unknown tool")
        settings = load(path)["load_settings"]
        enabled = self.modes(lambda: settings(self.root)["pool_script"] is not None)
        return [observed(out, "Coded-By: codex/sample; cli=1\n"), enabled], err

    @staticmethod
    def trial_inputs(project, phase, caller, compare):
        """Exercise the installed roadmap reader and admission boundary without a provider."""
        base = invoke(project, "git", "rev-parse", "HEAD")[0].strip()
        args = SimpleNamespace(contract=None, task="T2", primary="codex/a")
        ignored = compare("admission", project, args, base, b"", [], phase, args.primary)
        observed(ignored, None)
        spec, _ = compare("locked", project, base, "contract.json", "T1", args.primary)
        unchanged = compare("changes", project, base, b"", spec)
        (project / "deleted").unlink()
        (project / "created").touch()
        invoke(project, "git", "add", "-A")
        invoke(project, "git", "update-index", "--chmod=+x", "script")
        patch = invoke(project, "git", "diff", "--cached", "--no-renames", "--full-index", base)[0].encode()
        for marker in (b"new file mode", b"deleted file mode", b"old mode"):
            require(marker in patch, "missing zero-line fixture")
        lines = compare("changes", project, base, patch, spec)
        checks = observed([ignored is None, list(unchanged), list(lines)], [True, [0, 0], [0, 0]])
        forged = patch.replace(b"new file mode 100644", b"new file mode 120000")
        invalid = refused("patch_mismatch", compare, "changes", project, base, forged, spec)
        (project / ".devtools/coders.local.toml").write_text('[trials]\ncoders=["qwen/b"]\nevery=1\n')
        (project / ".devtools/coders_tool.settings.json").write_text('{"tools":["qwen"]}')
        before = _snapshot(project)
        with chdir(project):
            trial = ["trial", "--phase-dir", phase]
            preview = [*trial, "--task", "T2", "--primary", args.primary]
            _, disabled = command(caller, *preview, code=2, reason="unknown tool")
            _, blank = command(caller, *preview, "--contract", "", code=2, reason="empty --contract path")
            _, selection = command(caller, *trial, "--import-result", "unused", "--contract", "",
                                   code=2, reason="empty --contract path")
        require(before == _snapshot(project), "trial refusal changed project evidence")
        return checks, [invalid, disabled.strip(), blank.strip(), selection.strip()]

    def trial_comparison(self, path):
        caller = path.with_name("coders_tool.py")
        compare = load(caller)["compare"]
        self.save_route("phase")
        with tempfile.TemporaryDirectory(dir=self.root.parent) as tmp:
            project = project_at(Path(tmp))
            shutil.copyfile(self.root / CONFIG, project / CONFIG)
            phase = project / ".planning/phases/01-test"
            phase.mkdir(parents=True)
            legacy = dict(version=1, task="T1", run="trial/qwen/b", coder="qwen/b", round=1,
                          scope_exit=0, added=1, seconds=0, kept=False, outcome="failed")
            (phase / "coders-rounds.jsonl").write_text(json.dumps(legacy) + "\n")
            test = b"from pathlib import Path\nassert Path('script').read_text().strip() == 'print(1)'\n"
            (project / "verify.py").write_bytes(test)
            brief = ".devtools/project.md"
            lock = dict(version=1, task="T1", primary="codex/a", requirements={"R1": "Keep the script intact"},
                        brief=brief, brief_sha256=digest((project / brief).read_bytes()),
                        tests=[dict(path="verify.py", sha256=digest(test))], paths=["created", "deleted", "script"],
                        max_added=0, timeout=10, max_rounds=1)
            (project / "contract.json").write_text(json.dumps(lock))
            (project / "script").write_text("print(1)\n")
            (project / "deleted").touch()
            invoke(project, "git", "add", ".")
            invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                   "commit", "-qm", "Legacy trial")
            before = _snapshot(project)
            with chdir(project):
                out, _ = command(caller, "report", "--phase-dir", str(phase), "--json")
            history = json.loads(out)["comparison"]
            observed(history["coverage"]["matched"], 0)
            observed(history["pairs"][0]["reason"], "unmeasured")
            require(before == _snapshot(project), "comparison changed project evidence")
            inputs, denials = self.trial_inputs(project, phase, caller, compare)
        (self.root / CONFIG).unlink()
        buckets = ("fresh_input", "cache_read", "cache_write", "output", "reasoning_output")
        item = dict(coder="codex/a", tests=[dict(path="locked", exit=0)], seconds=7, review=[],
                    usage=[dict(zip(buckets, [20, 7, 4, 9, 2]))])
        trial = dict(item, coder="qwen/b", seconds=0, tests=[dict(path="locked", exit=1)], review=None,
                     usage=[dict(zip(buckets, [10, 0, None, 10, 2]))])
        contract = dict(paths=["src/sample.py"], max_added=2)
        lines = compare("scope", {"src/sample.py": (2, 1)}, contract)
        primary = compare("metrics", item, ["locked"], lines, [])
        other = compare("metrics", trial, ["locked"], (1, 2), [])
        result = compare("summarize", [compare("match", primary, other)])
        coverage = result["coverage"]
        observed(coverage, dict(matched=1, outcome=1, seconds=1, added=1, deleted=1, findings=0,
                                tokens=dict(zip(buckets, [1, 1, 0, 1, 1]))))
        pair, = result["pairs"]
        out = [pair["eligible"], primary["added"], other["deleted"], other["outcome"],
               other["tokens"]["cache_write"]["unknown_rows"], coverage["tokens"]["cache_read"]]
        failures = [
            refused("same_coder", compare, "match", primary, primary),
            refused("missing_test", compare, "metrics", dict(trial, tests=[]), ["locked"], (1, 2), []),
            refused("scope_mismatch", compare, "scope", {"other": (2, 1)}, contract),
            refused("no_consent", compare, "consent", self.root, "T1", "qwen/b", "codex/a", True, 1),
        ]
        return observed(out, [True, 2, 2, "test-failed", 1, 1]) + [inputs], failures + denials

    def usage_accounting(self, path):
        parse = load(path)["codex_observation"]
        usage = dict(input_tokens=11, cached_input_tokens=3, output_tokens=7, reasoning_output_tokens=2)
        args = [dict(response_id="example", usage=usage), dict(cli_version="1.0.0", model_provider="openai"), {}]
        values = parse(*args)[-1]
        usage["cached_input_tokens"] = 12
        refused("invalid inclusive usage", parse, *args)
        with tempfile.TemporaryDirectory(dir=self.root.parent) as folder:
            snapshot = Path(folder) / "snapshot.json"
            out, _ = command(path, "import", "--start", "2026-01-01", "--end", "2026-01-02",
                             "--snapshot", snapshot, "--codex-root", folder)
            observed(json.loads(snapshot.read_bytes())["observations"], [])
            before = _snapshot(Path(folder))
            _, err = command(path, "report", "--snapshot", snapshot, "--sha256", "0" * 64,
                             code=1, reason="invalid private snapshot or digest")
            require(_snapshot(Path(folder)) == before, "digest refusal changed snapshot")
            return [values, json.loads(out)["coverage"]["observations"]], err.strip()

    def usage_capture(self, path):
        # Read synthetic completed coverage only. Never arm capture or invoke a hook.
        key = digest(os.fsencode(self.root))
        binding = dict(project=digest(os.fsencode(self.root / ".git")), milestone="fixture",
                       phase="phase-1", role="implementation", activation="fixture")
        tokens = dict(fresh_input=12, cache_read=4, cache_write=0, output=5, reasoning_output=2)
        row = dict(role="implementation", tokens=tokens)
        sample = dict(binding, id="fixture", status="completed", worktree=key, harness="codex",
                      session=digest(b"codex:fixture"), observations=[row, dict(row, role="review")])
        with tempfile.TemporaryDirectory(dir=self.root.parent) as folder:
            journal = Path(folder) / "synthetic.json"
            journal.write_text(json.dumps(dict(version=1, worktrees={key: binding}, runs=[sample])))
            journal.chmod(0o600)
            args = ["check", "--runs", "--journal", journal, "--milestone", "fixture",
                    "--harness", "codex", "--session", "fixture", "--phase"]
            before = _snapshot(Path(folder))
            actual, = json.loads(command(path, *args, "phase-1")[0])
            _, err = command(path, *args, "phase-2", code=1, reason="arm the implementation worktree")
            require(_snapshot(Path(folder)) == before, "check changed synthetic journal")
            return [actual["observations"], actual["tokens"]["fresh_input"]["known"]], err.strip()

    def governed(self, path):
        """Exercise one protected PR and both clients without client hooks or settings."""
        with tempfile.TemporaryDirectory(dir=self.root.parent) as tmp:
            home = Path(tmp).resolve()
            root = project_at(home)
            def commit():
                invoke(root, "git", "add", ".")
                invoke(root, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                       "commit", "-qm", "phase evidence\n\nCoded-By: human")
            (root / ".devtools/governed-completion.json").write_text('{"version": 1}')
            commit()
            unit = root / ".planning/milestones/fixture"
            unit.mkdir(parents=True)
            (unit / "001-plan.md").write_text("# Plan")
            example = root / "docs/examples/01-DVT-COMPLETION.json"
            example.parent.mkdir(parents=True)
            example.write_text("{}")
            commit()
            pr = [sys.executable, "-I", "-B", path, "pr", "--range", "HEAD^..HEAD"]
            out, _ = invoke(root, *pr)
            observed(out.splitlines()[-1], "governed range checked")
            (unit / "002-phase-1.md").write_text("# Handwritten claim")
            commit()
            _, err = invoke(root, *pr, code=1, reason="needs a governed completion attestation")
            journal = home / "private.json"
            observer = self.plugin / "skills/coders/scripts/usage_capture.py"
            ready = []
            for client in CLIENTS:
                key = digest(os.fsencode(root))
                scope = dict(project=digest(os.fsencode(root / ".git")), phase="phase-1",
                             milestone="fixture", activation="bound", role="implementation")
                run = dict(scope, id="open", status="open", worktree=key, harness=client,
                           session=digest((client + ":sample").encode()), turn=digest((client + ":a").encode()))
                journal.write_text(json.dumps(dict(version=1, worktrees={key: scope}, runs=[run])))
                journal.chmod(0o600)
                args = [sys.executable, "-B", observer, "check", "--journal", journal, "--session", "sample",
                        "--harness", client, "--milestone", "fixture", "--phase", "phase-1"]
                first, _ = invoke(root, *args, env=dict(os.environ, DVT_CURRENT_TURN="a"))
                observed(first.strip(), "open")
                invoke(root, *args, env=dict(os.environ, DVT_CURRENT_TURN="b"), code=1, reason="current turn")
                ready.append(client)
            return [*ready, out.splitlines()[-1]], err.strip()

    def check(self, path):
        tool = load(path)
        active = self.modes(lambda: tool["locations"](self.root)[0][tool["PHASE"]] is not None)
        args = ["--doctor-gnd", "--passive"]
        info = json.loads(command(path, *args)[0])
        bad = self.settings / "commit-checks.settings.json"
        bad.write_text('{"project_rules":0}')
        try:
            _, err = command(path, *args, code=2, reason="project_rules must be true or false")
            return [active, info], err.strip()
        finally:
            bad.unlink()

    def pre_commit(self, path):
        # Call the installed executable directly. No hook is installed or activated.
        settings = self.settings / "commit-checks.settings.json"
        command = [sys.executable, "-I", "-S", "-c",
                   "from pathlib import Path; print('staged input'); exit_code = int(Path('code').read_text()); "
                   "raise SystemExit(exit_code)"]
        settings.write_text(json.dumps({"commands": {"fixture": command}}))
        results = []
        for code in (0, 1):
            (self.root / "code").write_text(str(code))
            invoke(self.root, "git", "add", ".devtools/commit-checks.settings.json", "code")
            (self.root / "code").write_text("2")
            before = self.worktree()
            out, _ = invoke(self.root, path, code=code)
            require(self.worktree() == before, "staged check changed project files or index entries")
            require("checking staged tree" in out and "staged input" in out, "missing staged command output")
            results.append(observed(out.splitlines()[-1], f"fixture exited {code}"))
        settings.unlink()
        return results

    def worktree(self):
        # Git may write tree objects and refresh its stat cache during a read.
        files = {p: data for p, data in _snapshot(self.root).items() if p.parts[0] != ".git"}
        return files, invoke(self.root, "git", "ls-files", "--stage")[0], invoke(self.root, "git", "show-ref")[0]

    def feature_choices(self, path):
        """Compare actual installed decisions, persisted rows and independently scoped refusals."""
        with tempfile.TemporaryDirectory() as folder:
            work = Path(folder).resolve()
            project = project_at(work)
            invoke(project, "git", "add", ".devtools/project.md")
            invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                   "-c", "gc.auto=0", "-c", "maintenance.auto=false", "commit", "-qm", "Feature policy")
            release = json.loads((self.plugin / ".claude-plugin/plugin.json").read_bytes())["version"]
            document = project / ".devtools/feature-choices.json"
            proposal = work / "proposal.json"
            names = ("index", "graph", "ownership", "hook", "project_rules", "reachability",
                     "capture", "attribution", "comparison")
            positive, negative = [], []

            def run(script, *args, code=0, writes=False):
                before = _snapshot(work)
                out, err = invoke(project, sys.executable, "-I", "-S", "-B", script, *args, code=code)
                after = _snapshot(work)
                if writes:
                    after.pop(document.relative_to(work))
                observed(after == before, True)
                if code == 2:
                    observed(out, "")
                    return err.strip()
                observed(err, "")
                return json.loads(out)

            for mode, client in (("phase", "claude"), ("milestone", "codex")):
                (project / CONFIG).write_text(json.dumps(dict(version=1, workflow=mode,
                    delivery=dict.fromkeys(CLIENTS, "plugin"), providers=dict.fromkeys(CLIENTS, self.plugin.name))))
                rows = [dict(workflow=mode, client=client, feature=name, owner="Owner", reason="Trial policy",
                             date="2025-01-01", requirement=1, decision="decline" if name == "comparison" else "enable")
                        for name in names]
                args = ["--project", project, "--target", "HEAD", "--client", client, "--workflow", mode,
                        "--release-root", self.plugin, "--proposal", proposal]
                proposal.write_text(json.dumps(dict(version=1, choices=rows)))
                preview = run(path, "preview", *args)
                observed([preview["eligible"], preview["acknowledged"], preview["live"]], [True, False, "unverified"])
                observed({r["feature"]: (r["decision"], r["state"]) for r in preview["features"]},
                         {r["feature"]: (r["decision"], "current") for r in rows})
                token = preview["preview_sha256"]
                require(re.fullmatch("[0-9a-f]{64}", token), "missing preview digest")
                done = run(path, "apply", *args, "--approve", token, writes=True)
                observed([done["acknowledged"], done["action"]], [True, None])
                saved = json.loads(document.read_bytes())
                observed(saved, dict(version=1, choices=rows, acknowledgements=[dict(workflow=mode, client=client,
                         delivery="plugin", provider=self.plugin.name, release=release, inventory=1)]))
                positive.extend([mode, client, saved["choices"][-1]["decision"], done["live"]])
                if mode == "phase":
                    result = run(path.with_name("reach_upgrade.py"), "inspect", "--workflow", mode,
                                 "--target", "HEAD", "--codex-root", self.plugin, "--claude-root", self.plugin, code=1)
                    clients = result["clients"]
                    observed([clients["claude"]["acknowledged"], clients["codex"]["eligible"]], [True, False])
                    observed({r["state"] for r in clients["codex"]["features"]}, {"missing"})
                    negative.append("missing")
                    phase_route = (project / CONFIG).read_bytes()
                    phase_choices = saved
                else:
                    next(r for r in rows if r["feature"] == "capture")["decision"] = "decline"
                    proposal.write_text(json.dumps(dict(version=1, choices=rows)))
                    refusal = run(path, "preview", *args, code=1)
                    observed(refusal["eligible"], False)
                    capture, = [r for r in refusal["features"] if r["feature"] == "capture"]
                    negative.append(observed(capture["state"], "conflicting"))
                    negative.append(observed(run(path, "apply", *args, "--approve", token, code=2),
                                             "feature choices: stale preview"))
                    proposal.write_text('{"version":1,"version":1,"choices":[]}')
                    negative.append(observed(run(path, "preview", *args, code=2),
                                             "feature choices: invalid proposal"))
                document.unlink()
            (project / CONFIG).write_bytes(phase_route)
            self.choice_authority(project, path, run, phase_choices)
            return positive, negative

    def choice_authority(self, project, path, run, saved):
        """Check scoped exceptions and drift after reconciling an installed phase client."""
        target = invoke(project, "git", "rev-parse", "HEAD")[0].strip()
        settings = project / ".devtools"
        args = ["--project", project, "--target", target, "--workflow", "phase", "--client", "claude"]
        release = project.parent / "upgrade"
        manifest = release / ".claude-plugin/plugin.json"
        manifest.parent.mkdir(parents=True)
        identity = json.loads((self.plugin / ".claude-plugin/plugin.json").read_bytes())
        manifest.write_text(json.dumps(dict(identity, version="0.02.20")))
        refused("invalid input", load(path)["release_identity"], release)

        (project / "docs").mkdir()
        (project / "plans").mkdir()
        (project / "docs/history").symlink_to("../plans", target_is_directory=True)
        (settings / "phase_tool.settings.json").write_text('{"planning_dir":"docs/history"}')
        (project / "plans/DECISIONS.md").write_text(
            "| DEC-002 | 2025-01-01 | Proceed without the hook (hook-exception 01). | Pilot | Owner |\n")
        policy = settings / "ontology-policy.json"
        policy.write_text(json.dumps(dict(format="devtools-ontology-policy/2", mode="required",
                                          repository="fixture", owner="Owner", reason="Adoption")))
        reach = settings / "reachability.json"
        (project / "src").mkdir()
        entry = project / "src/demo.py"
        entry.write_text("def main(): return 0\n")
        reach.write_text(json.dumps(dict(version=1, runtime=True, source_dirs=["src"],
                                         roots={"demo": {"path": "src/demo.py", "name": "main"}})))
        invoke(project, "git", "add", policy, reach, entry)
        invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
               "-c", "gc.auto=0", "-c", "maintenance.auto=false", "commit", "-qm", "Local policy")
        document = settings / "feature-choices.json"
        document.write_text(json.dumps(saved))
        report = run(path, "preview", *args, "--release-root", self.plugin,
                     "--phase", "01", "--allow-missing-hook", "DEC-002")
        rows = {row["feature"]: row for row in report["features"]}
        observed([report["acknowledged"], rows["hook"]["source"], rows["hook"]["phase"],
                  rows["ownership"]["mode"], rows["reachability"]["source"]],
                 [True, "DEC-002", "01", "required", ".devtools/reachability.json"])

        # Two independent reasons to block an empty acknowledgement. Check both
        # rows so a mirror that misses one cannot hide behind the other's exit.
        shutil.copytree(self.plugin / "skills", release / "skills")
        manifest.write_text(json.dumps(identity))
        inventory = release / "skills/commit-checks/references/feature-inventory.json"
        spec = json.loads(inventory.read_bytes())
        spec["version"] += 1
        spec["features"]["project_rules"]["requirement"] = 2
        inventory.write_text(json.dumps(spec))
        policy.unlink()
        (settings / "commit-checks.settings.json").write_text('{"project_rules":false}')
        saved["choices"] = [row for row in saved["choices"] if row["feature"] != "project_rules"]
        document.write_text(json.dumps(saved))
        proposal = project.parent / "proposal.json"
        proposal.write_text('{"version":1,"choices":[]}')
        pending = run(path, "preview", *args, "--release-root", release, "--proposal", proposal, code=1)
        observed([pending["eligible"], pending["acknowledged"]], [False, False])
        observed({r["feature"]: r["state"] for r in pending["features"] if r["state"] != "current"},
                 {"ownership": "conflicting", "project_rules": "incompatible"})

    def audit(self, path):
        """Judge the public projection independently of the private row generator."""
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder).resolve()
            project = project_at(home)
            docs = project / "docs/components"
            docs.mkdir(parents=True)
            (project / "src/sessions").mkdir(parents=True)
            (project / "src/sessions/read.py").write_text("def read():\n    return 1\n")
            (project / "tests").mkdir()
            (project / "tests/example.txt").write_text("public fixture\n")
            (project / ".devtools/components_index.settings.json").write_text(json.dumps(
                dict(package_dir=".", import_prefix="sample")))
            (docs / "COMPONENTS.md").write_text(
                "### sample.read\n- does: Read input\n- verbs: read\n- status: canonical\n"
                "- modules: src/sessions/read.py\n- tests: tests\n")
            launcher = self.plugin / "bin/dvt-python"
            invoke(project, launcher, "-I", "-B", self.plugin / "skills/components/scripts/components_index.py",
                   "--root", project, "write")
            workflow = project / ".github/workflows/gates.yml"
            workflow.parent.mkdir(parents=True)
            roster = home / "roster.json"
            item = dict(key="private-name", checkouts=[dict(root=str(project), clients=list(CLIENTS))])
            roster.write_text(json.dumps(dict(version=1, repositories=[item, dict(key="omit", excluded="private")])))
            args = [launcher, "-I", "-B", path, "--target", "HEAD", "--public", "--roster", roster]
            modes, wiring = [], []
            for mode, event, expected in (("phase", "pull_request", "present"), ("milestone", "push", "absent")):
                (project / CONFIG).write_text(json.dumps(dict(version=1, workflow=mode,
                                                              delivery=dict.fromkeys(CLIENTS, "plugin"))))
                workflow.write_text("on:\n  push:\n  pull_request:\njobs:\n  check:\n"
                                    f"    if: github.event_name == '{event}'\n"
                                    "    runs-on: ubuntu-latest\n    steps:\n"
                                    "      - run: python3 .devtools/commit-checks/scripts/check.py --range base..HEAD\n")
                invoke(project, "git", "add", ".")
                invoke(project, "git", "-c", "gc.auto=0", "-c", "maintenance.auto=false", "-c", "user.name=Fixture",
                       "-c", "user.email=test@example.invalid", "commit", "-qm", "Synthetic audit")
                before = _snapshot(home)
                out, err = invoke(project, *args)
                require(not err and _snapshot(home) == before, "audit changed the fixture or printed diagnostics")
                report = json.loads(out)
                observed(report["totals"], dict(repositories=2, checkouts=1, pairs=2, excluded=1))
                rows = report["rows"]
                observed([r["harness"] for r in rows], list(CLIENTS))
                for row in rows:
                    observed([row["doctor_exit"], row["delivery"], row["setup"]["graph"], row["setup"]["hook"],
                              row["probes"]["index"], row["probes"]["graph"], row["probes"]["hook"],
                              row["probes"]["capture"], row["recovery"], row["action"], row["pr"]],
                             [1, "plugin", "configured", "missing", "working", "working", "failed", "untested",
                              "unassessed", "select_workflow", {"wiring": expected, "bypass_possible": True}])
                require("private" not in out and str(project) not in out, "audit disclosed roster data")
                modes.append(mode)
                wiring.append(row["pr"]["wiring"])
            positive = [*modes, *(r["harness"] for r in rows), row["probes"]["index"],
                        row["probes"]["hook"], row["recovery"], wiring[0]]
            (project / CONFIG).unlink()
            (project / "plans").mkdir()
            (project / ".planning").symlink_to("plans", target_is_directory=True)
            (docs / "graph.md").write_text("stale\n")
            before = _snapshot(home)
            refused_rows = json.loads(invoke(project, *args)[0])["rows"]
            observed(len(refused_rows), 2)
            for row in refused_rows:
                observed([row["doctor_exit"], row["setup"], row["action"], row["probes"]["graph"]],
                         [2, {}, "review_input", "failed"])
            observed(_snapshot(home) == before, True)
            window = ["2025-03-01T00:00:00Z", "2025-03-02T00:00:00Z"]
            receipt = dict(source="private", interval=window, sha256="not-hex")
            refusals = [row["action"], wiring[1]]
            cases = [[item, item]]
            for consent in (True, False):
                manifest = dict(consent=consent, inputs=[], window=window)
                cases.append([dict(item, recovery=dict(manifest=manifest, receipts=[receipt]))])
            for entries in cases:
                roster.write_text(json.dumps(dict(version=1, repositories=entries)))
                before = _snapshot(home)
                out, err = invoke(project, *args, code=2, reason="consumer audit: invalid input")
                observed((out, err), ("", "consumer audit: invalid input\n"))
                observed(_snapshot(home) == before, True)
                refusals.append(err.strip())
            return positive, refusals

    def install(self, path):
        sources = load(path)["delivery_sources"]
        key = Path("plugin") / ROUTER
        origin = path.parents[1]
        observed(sources(origin, "plugin")[key] == self.plugin / ROUTER, True)
        observed(key in sources(origin, "sync"), False)
        # Diagnose a configured destination without installing or enabling hooks.
        config = self.root / ".devtools.toml"
        entry = '[[sync]]\nsource="skills/commit-checks"\ndest="{}"\n'
        args = ["--doctor", "--passive"]
        config.write_text(entry.format("checks"))
        row, = json.loads(command(path, *args)[0])
        require(str(path) in row["fix"], "doctor missed installed remedy")
        config.write_text(entry.format(".."))
        _, err = command(path, *args, code=2, reason="inside the project")
        config.unlink()
        legacy = [row["name"], row["ok"], row["detail"]]
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder).resolve()
            project, delivery = feature_project(home, self.plugin, path)
            head = invoke(project, "git", "rev-parse", "HEAD")[0].strip()
            provider, version = self.plugin.name, delivery.name

            def diagnose(target, code, client="codex", *, text_rows=None, sync=False, consent=True):
                args = ["--doctor", "--features", "--root", project, "--harness", client]
                if consent:
                    args.append("--inspect-local")
                if consent and not sync:
                    args.extend(["--delivery-root", delivery])
                if text_rows is None:
                    args.append("--json")
                before = _snapshot(home)
                out, diagnostic = command(path, *args, "--target", target, code=code, env=environment(home))
                require(_snapshot(home) == before, "feature doctor changed checkout or delivery")
                require(str(home) not in out + diagnostic and "$HOME" not in out + diagnostic, "private path")
                if code == 2:
                    require(not out and diagnostic.strip() == "commit checks: invalid target or checkout revision",
                            "wrong feature refusal")
                    return diagnostic.strip()
                require(not diagnostic, "unexpected feature diagnostic")
                if text_rows is None:
                    return json.loads(out)
                header, legend, columns, *lines = out.splitlines()
                require(f"harness={client}" in header and "unverified" in legend, "wrong feature text header")
                fields = ["feature", "intent", "setup", "verification", "evidence", "action"]
                require(columns.split() == fields, "wrong feature columns")
                table, guidance = lines[:len(text_rows)], lines[len(text_rows):]
                require([line.split() for line in table] == [[row[k] or "-" for k in fields] for row in text_rows],
                        "wrong feature rows in text")
                actions = ["select_workflow"] if not consent else []
                actions.extend(row["action"] for row in text_rows if row["action"])
                require([line.partition(" ")[0] for line in guidance] == actions
                        and all(line.partition(" ")[2].strip() for line in guidance), "wrong feature guidance")
                return " ".join([client, "text", str(len(table)), *actions])

            expected = [dict(feature=name, setup="configured", intent="selected", verification="unverified",
                             evidence=evidence, action=None) for name, evidence in (
                ("index", "pages"), ("graph", "graph"), ("ownership", "required"), ("hook", "managed"),
                ("project_rules", "rules"), ("reachability", "base"), ("capture", "handlers"),
                ("attribution", "tooling"), ("comparison", "trials"))]
            positive, gaps, renderings = [], [], []

            def private_gaps():
                # One additional invocation checks every gap independently. A read
                # of either private declaration would encounter malformed input.
                local = project / ".claude/settings.local.json"
                trials = project / ".devtools/coders.local.toml"
                page = project / "docs/components/modules/_root.md"
                saved = {p: p.read_bytes() for p in (local, trials, page)}
                local.write_text("{")
                trials.write_text("[")
                page.unlink()
                invoke(project, "git", "config", "--local", "--unset", "core.hooksPath")
                hook = project / ".git/hooks/pre-commit"
                hook.parent.mkdir(exist_ok=True)
                hook.write_text("#!/bin/sh\n./.devtools/commit-checks/hooks/dvt-python "
                                ".devtools/commit-checks/scripts/check.py --root . --staged || exit $?\n")
                hook.chmod(0o755)
                rows = expected.copy()
                for index, intent, setup, evidence, action in (
                        (0, "selected", "broken", "partial", "inspect_index"),
                        (3, "selected", "unknown", "unsupported", "install_hook"),
                        (6, "undecided", "unknown", "unread", "review_capture"),
                        (7, "selected", "unknown", "unread", "inspect_coders"),
                        (8, "undecided", "unknown", "unread", "review_trials")):
                    rows[index] = dict(rows[index], intent=intent, setup=setup, evidence=evidence, action=action)
                result = diagnose("HEAD", 1, "claude", text_rows=rows, consent=False)
                hook.unlink()
                invoke(project, "git", "config", "--local", "core.hooksPath", ".devtools/commit-checks/hooks")
                for file, content in saved.items():
                    file.write_bytes(content)
                return result

            old = "0.1.87"
            for workflow, submit, stop, enabled, setup, evidence in (
                ("phase", version, version, True, "configured", "handlers"),
                ("phase", old, old, True, "unknown", "stale_reference"),
                ("phase", version, old, True, "broken", "partial"),
                ("phase", version, version, False, "broken", "handlers_disabled"),
                ("phase", "other", "other", True, "unknown", "unsupported"),
                ("milestone", version, version, True, "unknown", "unsupported"),
                ("phase", version, version, True, "broken", "observer_missing"),
            ):
                route = dict(version=1, workflow=workflow, providers={"codex": provider},
                             delivery={"codex": "plugin", "claude": "disabled"})
                (project / CONFIG).write_text(json.dumps(route))
                hooks = {}
                for event, revision in (("UserPromptSubmit", submit), ("Stop", stop)):
                    observer = f'$HOME/cache/{provider}/{revision}/skills/coders/scripts/usage_capture.py'
                    line = (f'/usr/bin/python3 -B "{observer}" hook --journal "$HOME/private/journal" '
                            '--harness codex --trace-root "$HOME/private/sessions"')
                    handler = dict(type="command", command=line, enabled=enabled)
                    hooks[event] = [{"hooks": [handler]}]
                (project / ".codex/hooks.json").write_text(json.dumps(dict(hooks=hooks)))
                if evidence == "observer_missing":
                    (delivery / "skills/coders/scripts/usage_capture.py").unlink()
                report = diagnose("HEAD", int(setup != "configured"))
                require(all(report[key] == value for key, value in dict(
                    version=1, workflow=workflow, provider=provider, harness="codex", delivery="plugin",
                    head=head, target=head, action=None, inspector_version=version, delivery_version=version).items()),
                    "wrong feature checkout or delivery")
                rows = expected.copy()
                milestone = workflow == "milestone"
                index = 8 if milestone else 6
                if setup != "configured":
                    rows[index] = dict(rows[index], setup=setup, evidence=evidence,
                                       intent="undecided" if milestone else "selected",
                                       action="review_trials" if milestone else "review_capture")
                require(report["features"] == rows, f"wrong feature rows for {workflow}/{evidence}")
                if setup == "configured":
                    positive = [f"{r['feature']} {r['evidence']}" for r in report["features"]]
                    renderings.append(diagnose("HEAD", 0, text_rows=expected))
                    claude = project / ".claude"
                    claude.mkdir()
                    (project / CONFIG).write_text(json.dumps(dict(
                        version=1, workflow="phase", providers={"claude": provider},
                        delivery={"codex": "disabled", "claude": "plugin"})))
                    shared = {"enabledPlugins": {f"{provider}@dvt": True}, "disableAllHooks": True}
                    (claude / "settings.json").write_text(json.dumps(shared))
                    for groups in hooks.values():
                        handler = groups[0]["hooks"][0]
                        handler["command"] = handler["command"].replace("--harness codex", "--harness claude")
                    (claude / "settings.local.json").write_text(json.dumps(dict(hooks=hooks, disableAllHooks=False)))
                    local = diagnose("HEAD", 0, "claude")
                    require(local["harness"] == "claude" and local["provider"] == provider
                            and local["action"] is None and local["features"] == expected, "wrong Claude feature rows")
                    renderings.append(diagnose("HEAD", 0, "claude", text_rows=expected))
                    gaps.append(private_gaps())
                    (claude / "settings.json").write_text(json.dumps(dict(shared, hooks=hooks)))
                    duplicate = diagnose("HEAD", 1, "claude")
                    broken = expected.copy()
                    broken[6] = dict(expected[6], setup="broken", evidence="partial", action="review_capture")
                    require(duplicate["action"] is None and duplicate["features"] == broken, "wrong duplicate feature rows")
                    gaps.append("claude duplicate " + duplicate["features"][6]["evidence"])
                else:
                    gap = report["features"][index]
                    gaps.append(f"{gap['feature']} {gap['setup']} {gap['evidence']}")
            invalid = diagnose("absent-revision", 2)

            # Drop only the synced workflow entry. All nine tool observations must
            # remain configured so the route action alone determines the exit.
            workflow_entry = sync_feature_tools(project, self.plugin)
            for code, action in ((0, None), (1, "select_workflow")):
                if code:
                    workflow_entry.unlink()
                synced = diagnose("HEAD", code, sync=True)
                require(synced["delivery"] == "sync" and synced["action"] == action and synced["features"] == expected,
                        "wrong sync route or feature rows")
            gaps.append("sync " + synced["action"])
        return [legacy, positive, renderings], [err.strip(), gaps, invalid]

    def python_contracts(self, path):
        parse = load(path)["policy"]
        case = dict(id="sample", owner="test", promise="double", nodeid="tests/test_sample.py::test_twice",
                    watch=["src/sample.py"], inputs=["tests/test_sample.py"], required=True)
        accepted = parse(json.dumps(dict(version=1, contracts=[case])))[0]
        bad = json.dumps(dict(version=1, contracts=[case, case]))
        observed(accepted, {"sample": case})
        refused("duplicate ID", parse, bad)
        args = ["compare", "--inspect", "--target"]
        report = json.loads(command(path, *args, "HEAD")[0])
        missing = json.loads(command(path, *args, "absent", code=2)[0])
        require("git rev-parse" in missing["reason"], "wrong missing revision refusal")
        return [report["status"], report["executed"]], missing["status"]

    def reach_adopt(self, path):
        preference = load(path)["preference"]
        choice = self.settings / "reach-upgrade.json"
        choice.write_text('{"declined":true}')
        enabled = preference(self.root)
        choice.write_text('{"declined":1}')
        try:
            return observed(enabled, {"declined": True}), refused("boolean project choices", preference, self.root)
        finally:
            choice.unlink()

    def reach_upgrade(self, path):
        parse = load(path)["read_config"]
        config = self.root / ".devtools.toml"
        entry = '[[sync]]\nsource="skills/commit-checks"\ndest="custom checks"\n'
        config.write_text(entry)
        mapping = parse(self.root)[1]
        config.write_text(entry * 2)
        refused("ambiguous mapping", parse, self.root)
        observed(mapping, {"skills/commit-checks": "custom checks"})
        config.unlink()
        head = invoke(self.root, "git", "rev-parse", "HEAD")[0].strip()
        report = json.loads(command(path, "inspect", "--target", head)[0])
        require(report["target"] == report["base"] == report["head"] == head, "wrong upgrade target")
        _, err = command(path, "inspect", code=2, reason="supply --target")
        return [report["state"], report["next_actions"]], err.strip()

    def reach_changes(self, path):
        scope = load(path)["scope"]
        threshold, selected = scope(dict(include=["src"], exclude=["**/vendor"], threshold=4))
        observed([threshold, selected("src/sample.py"), selected("src/vendor/a.py")], [4, True, False])
        # The policy-only subtree lacks the committed module and its definition.
        tree = invoke(self.root, "git", "rev-parse", "HEAD:.devtools")[0].strip()
        rows = json.loads(command(path, "HEAD", tree)[0])
        _, err = command(path, "HEAD", tree, "--policy", '{"threshold":0}', code=2, reason="positive integer")
        return [[r["kind"], r["path"], r["name"]] for r in rows], err.strip()

    def reach_evidence(self, path):
        module = load(path)["module_name"]
        observed(module("src/pkg/__init__.py", ["src"]), "pkg")
        refused("exactly one", module, "src/pkg/mod.py", ["src", "src/pkg"])
        target = dict(target="sample:twice", path="src/sample.py", line=1)
        binding = dict(version=1, status="complete", revision="head", snapshot="sample",
                       console="double", scenario_digest="scenario", source_dirs=["src"], argv=[])
        runtime = dict(binding, outcome_matches=True, targets=[dict(target, observation="entered")])
        analysis = dict(binding, query_mode="forward", target_filter=None, targets=[target],
                        results=[dict(root="console:double", target=target["target"], relationship="reachable")])
        with tempfile.TemporaryDirectory(dir=self.root.parent) as folder:
            actual, planned = Path(folder) / "observed", Path(folder) / "analyzed"
            args = ["--join-console", "--observed", actual, "--analyzed", planned]
            actual.write_text(json.dumps(runtime))
            planned.write_text(json.dumps(analysis))
            joined, = json.loads(command(path, *args)[0])["targets"]
            planned.write_text(json.dumps(dict(analysis, revision="other")))
            denied = json.loads(command(path, *args, code=2)[0])
            return [joined["observation"], joined["static"]], denied["reason"]

    def reach_gate(self, path):
        blob = load(path)["blob"]
        content = blob(self.root, "HEAD", "src/sample.py", True)
        observed(content, self.source.read_bytes())
        refused("missing required artifact", blob, self.root, "HEAD", "src/lost.py", True)
        args = ["phase", "--state", "absent", "--summary", "--target"]
        out, _ = command(path, *args, "HEAD")
        _, err = command(path, *args, "nonexistent-ref", code=2, reason="reach gate refused: git rev-parse:")
        return json.loads(out), ": ".join(err.split(": ", 2)[:2])

    def reach_probe(self, path):
        request = dict(dirs=["src"], paths=[], entry=dict(path="src/sample.py", name="twice"),
                       module="sample", case=dict(args=[9]), subject_name="twice")
        out, _ = command(path, stdin=json.dumps(request))
        result = json.loads(out)
        require(result["entered"] and result["hits"] == {"src/sample.py": [2]}, "missing execution trace")
        request["entry"]["name"] = "gone"
        out, _ = command(path, "--retired", stdin=json.dumps(request))
        return observed(result["observation"]["value"], 18), observed(json.loads(out)["outcome"], "missing callable gone")

    def python_reach(self, path):
        query = dict(root=str(self.root), mode="safety", entry=["sample:twice"], profile="selected",
                     source_dir=["src"], script=[], console=[], context=None, target=[])
        result = json.loads(command(path, stdin=json.dumps(query))[0])
        require(result["snapshot"] and result["findings"] == [] and not result["unresolved"], "wrong safety report")
        query["entry"] = ["sample:gone"]
        denied = json.loads(command(path, code=2, stdin=json.dumps(query))[0])
        return result["status"], denied["reason"]

    def ontology_snapshot(self, path):
        name = "src/sample.py"
        head = invoke(self.root, "git", "rev-parse", "HEAD")[0].strip()
        facts = dict(component_is_listed=[dict(component="double")],
                     component_has_module=[dict(component="double", path=name)])
        with tempfile.TemporaryDirectory(dir=self.root.parent) as folder:
            source, maps, report = (Path(folder) / f for f in ("facts", "mappings", "snapshot"))
            source.write_text(json.dumps(dict(format="devtools-facts/1", revision=head, facts=facts)))
            maps.write_text("[]")
            args = ["--root", ".", "--facts", source, "--mappings", maps, "--source"]
            command(path, *args, "src", "--output", report)
            item = json.loads(report.read_bytes())["inventory"][name]
            require(item["sha256"] == digest(self.source.read_bytes()) and item["components"] == ["double"],
                    "missing ownership facts")
            before = _snapshot(Path(folder))
            _, err = command(path, *args, "absent", "--check-only", code=2, reason="no paths")
            require(_snapshot(Path(folder)) == before, "ownership refusal changed files")
            # The exporter inherits Git's stderr. Keep the tool's exact refusal
            # independent of host diagnostics (e.g. Apple Git's temp-dir warning).
            refusal, = [line for line in err.splitlines() if not line.startswith("git: warning:")]
            return item["disposition"], refusal

    def ontology_admission(self, path):
        tool = load(path)
        policy = dict(mode="required", owner="fixture", repository="sample", reason="case", sources=["src"])
        tool["validate_policy"](policy)
        refused("invalid repository path", tool["validate_policy"], dict(policy, sources=["../outside"]))
        args = ["status", "--kind", "phase", "--target"]
        result = json.loads(command(path, *args, "case")[0])
        return result, json.loads(command(path, *args, "!", code=2)[0])["reason"]

    def components_index(self, path):
        with tempfile.TemporaryDirectory(dir=self.root) as folder:
            settings = self.settings / "components_index.settings.json"
            settings.write_text(json.dumps({"docs_dir": Path(folder).name}))
            catalog = Path(folder) / "COMPONENTS.md"
            catalog.write_text("### double\n- does: twice\n- modules: src/sample.py\n")
            out, _ = command(path, "--no-cache", "search", "twice")
            before = _snapshot(self.root)
            _, err = command(path, "--no-cache", "show", "missing", code=1, reason="no component missing")
            require(_snapshot(self.root) == before, "missing component changed files")
            settings.unlink()
            return [s.strip() for s in out.splitlines() if s.strip().startswith(("component ", "symbol "))], err.strip()

    def rules_check(self, path):
        tool = load(path)
        starter, _ = command(path, "init", "--print")
        require('"id": "no_forbidden_area_use"' in starter and "[[forbid]]" in starter, "missing starter rules")
        active = self.modes(lambda: bool(tool["load_settings"](self.settings / "rules_check.settings.json")["phase_script"]))
        examples = tool["example_sets"]
        seen = {}
        for file in sorted((path.parents[1] / "references").glob("*-rules.json")):
            rules = json.loads(file.read_bytes())["rules"]
            kinds = {kind for rule in rules for kind, _, _ in examples(rule)}
            observed(kinds, {"passes", "fails"})
            seen[file.name] = len(rules)
        require(len(seen) == 4 and all(seen.values()), "missing rule examples")
        malformed = examples({"examples": {"fails": {"fact": "invalid"}}})
        observed(malformed is None, True)
        _, err = command(path, "check", "--phase", "01", "--base", "HEAD", code=2, reason="leave out --base")
        return [seen, active], err.strip().split(": ")[-1]

    def handoff(self, path):
        listing = ["list", "--json"]
        before = self.worktree()
        missing = json.loads(command(path, *listing)[0])
        require(self.worktree() == before, "listing absent notes changed the project")
        note = load(path)["note_path"](self.root, "main")
        note.parent.mkdir(parents=True)
        note.write_text("---\nbranch: main\n---\n## Next step\nRead the spec\n")
        invoke(self.root, "git", "add", str(note))
        invoke(self.root, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
               "commit", "-qm", "Hand off", "--only", str(note))
        before = self.worktree()
        item, = json.loads(command(path, *listing)[0])
        require(self.worktree() == before, "listing notes changed the project")
        return observed([item["branch"], item["next_step"]], ["main", "Read the spec"]), observed(missing, [])

    def disk_cleanup(self, path):
        with tempfile.TemporaryDirectory(dir=self.root.parent) as folder:
            scratch = Path(folder) / "fixture"
            scratch.write_text("temporary data")
            env = dict(os.environ, DISK_CLEANUP_TEMP=folder)
            plan = self.root / "scan.json"
            out, _ = command(path, "scan", "--kinds", "scratch", "--json", plan.name, env=env)
            report = json.loads(plan.read_bytes())
            row, = report["rows"]
            require(row["path"] == str(scratch) and row["id"] in out and scratch.read_text() == "temporary data",
                    "scan missed or changed scratch input")
            plan.write_text('{"version":0,"rows":[]}')
            before = _snapshot(self.root.parent)
            _, err = command(path, "remove", "--plan", plan.name, "--ids", row["id"],
                             code=2, reason="not a version 1 report", env=env)
            require(_snapshot(self.root.parent) == before, "rejecting the plan changed files")
            plan.unlink()
            return [report["version"], row["kind"], row["tier"], Path(row["path"]).name], err.strip()

    def phase_tool(self, path):
        tool = load(path)
        planning = self.root / ".planning"
        planning.mkdir()
        shutil.copyfile(path.parents[1] / "templates/planning/ROADMAP.md", planning / "ROADMAP.md")
        entry = json.loads(command(path, "roadmap", "get", "1", "--format", "json")[0])["data"]
        observed([entry["id"], entry["status"], entry["requirements"]], ["01", "not_started", ["REQ-CORE-001"]])
        observed(set(tool["gates_for"]("01")), {"PG1", "PG2", "PG3", "PG5", "PG6", "PG8", "PG9",
                                                   "PG10", "PG11", "PG12", "PG13", "PG14"})
        before = _snapshot(self.root)
        denied = json.loads(command(path, "roadmap", "get", "2", "--format", "json", code=1)[0])
        require(_snapshot(self.root) == before, "missing phase changed files")
        (planning / "ROADMAP.md").unlink()
        planning.rmdir()
        return entry["id"], denied["error"]["code"]

    def milestone_state(self, path):
        read = load(path)["record_header"]
        header = "---\nstation: phase-1\ngates:\n  - command: check\n    exit: 0\n"
        return (observed(read(header), {"station": "phase-1", "gates": [{"command": "check", "exit": "0"}]}),
                refused("duplicate or misplaced", read, header + "station: phase-2\n"))

    def coder_pool(self, path):
        tool = load(path)
        cfg = {"roles": {"coders": ["codex/sample"]}, "parallel": {"max_tracks": 4, "max_sessions_per_account": 2}}
        active = tool["resolve"](cfg, {"codex": "fixture"})
        missing = tool["resolve"](cfg, {})
        observed(missing["coders"]["effective_tracks"], 0)
        require("trials" not in active, "unrequested trial policy")
        refused("nonnegative", tool["trial_policy"], {"trials": {"every": -1}}, error=SystemExit)
        settings = self.settings / "coders.toml"
        settings.write_text("[parallel]\nmax_tracks = 3\n")
        pool = json.loads(command(path, "show", "--json")[0])["coders"]
        settings.write_text("[roles]\ncoders = 4\n")
        _, err = command(path, "show", "--json", code=1, reason="roles.coders must be a list")
        settings.unlink()
        return [active["coders"]["effective_tracks"], pool["max_tracks"]], err.strip()

    def codex_gate(self, path):
        check = load(path)["scope_violations"]
        good = check(["src/sample.py"], 3, ["src/sample.py"], 3, literal=True)
        bad = check(["src/sample.py"], 4, ["src/*"], 3, literal=True)
        observed(good, [])
        observed(bad, ["outside allowlist: src/sample.py", "added 4 lines exceeds max-added 3"])
        proposal = self.source.with_name("proposed.py")
        proposal.write_text("n = 1\n")
        positive = json.loads(command(path, "--json", "--allow", "src/proposed.py", "--max-added", "1")[0])
        denial = json.loads(command(path, "--json", "--allow", "docs/*", "--max-added", "0", code=1)[0])
        proposal.unlink()
        return positive, denial["violations"]

    def milestone_execution(self, path):
        helpers = load(path.with_name("milestone_state.py"))
        tool = load(path, require=helpers["require"])
        tracks = [dict(coder="codex/sample", account=name) for name in ("first", "second")]
        limits = dict(effective_tracks=2, max_sessions_per_account=1)
        ok = observed(tool["capacity"](tracks, limits), None)
        denied = [refused("POOL_LIMIT", tool["capacity"], tracks[:1] * 2, limits),
                  refused("POOL_LIMIT", tool["capacity"], tracks, dict(limits, effective_tracks=1))]
        return [ok, observed(tool["overlaps"]("src", "SRC/sample.py"), True)], denied

    def milestone_tests(self, path):
        check = load(path, require=load(path.with_name("milestone_state.py"))["require"])["check_reports"]
        filename = "tests/test_sample.py"
        node = filename + "::test_twice"
        cases = {node: {"red": "AssertionError"}}
        colors = []
        for color, code, exception in (("red", 1, "AssertionError"), ("green", 0, None)):
            rows = [dict(when=when, outcome="passed", duration_ns=1) for when in ("setup", "call", "teardown")]
            rows[1].update(exception=exception, outcome="failed" if code else "passed")
            execution = dict(python="3.11", pytest="8", tree="fixture", imports=[filename], reports={node: rows})
            proof = dict(execution=execution, selected=[node], calls={node: exception}, exit=code)
            accepted = observed(check(proof, cases, color, "BAD_CALL"), None)
            rows[1]["outcome"] = "skipped"
            colors.append((accepted, refused("BAD_CALL", check, proof, cases, color, "BAD_CALL")))
        return tuple(zip(*colors))

    def phase_selection(self, path):
        # Exercise the shipped hook with a small collection interface. No
        # external pytest installation, project collection or test imports.
        with patch.dict(sys.modules, pytest=SimpleNamespace(UsageError=ValueError)):
            select = load(path)["pytest_collection_modifyitems"]
        base = self.root / "tests/acceptance"
        files = ["p01_first/test_one.py", "milestones/a/phase-1/test_two.py", "milestones/b/phase-1/test_peer.py"]
        selected = []
        for phase, unit in (("1", None), (None, ["a/phase-1"])):
            options = {"--phase": phase, "--milestone": unit}
            removed = []
            config = SimpleNamespace(rootdir=self.root, args=[], getoption=options.get,
                                     getini={"phase_planning_dir": ".planning", "phase_acceptance_dir": "tests/acceptance"}.get,
                                     hook=SimpleNamespace(pytest_deselected=lambda items: removed.extend(items)))
            items = [SimpleNamespace(fspath=base / name) for name in files]
            select(config, items)
            selected.append([str(i.fspath.relative_to(base)) for i in items])
            require(len(removed) == 2, "peer cases were not deselected")
        options["--phase"] = "1"
        return observed(selected, [[files[0]], [files[1]]]), refused("only one", select, config, items)

    def review_tool(self, path):
        tool = load(path)
        choices = [json.loads(command(path, "reviewer", "--driver", driver)[0])["tool"] for driver in CLIENTS]
        _, err = command(path, "reviewer", code=2, reason="pass --reviewer")
        packet = SimpleNamespace(answer_contract=json.dumps(dict(form="text_final_verdict", allowed_verdicts=["accept"])))
        observed([tool["panel_answer"](packet, "VERDICT: " + word) for word in ("accept", "unknown")], [True, False])
        check = tool["check_ledger"]
        observed(check(self.root, "No findings.", True), ([], []))
        ledger = "| Id | Finding | Reproduced | Class | Disposition |\n| F1 | defect | yes | blocking | open |"
        observed(check(self.root, ledger, True)[1], ["F1: still open"])
        return observed(choices, ["claude", "codex"]), err

    def phase_verification(self, path):
        state = load(path.with_name("milestone_state.py"))
        tool = load(path, require=state["require"], run_command=state["run_command"])
        slow = {"command": "pytest tests"}
        valid = observed(tool["validate_commands"]({"A": "pytest tests/test_sample.py"}, slow), None)
        refusal = refused("collection alone", tool["validate_commands"], {"A": "pytest --collect-only"}, slow)
        sweep = tool["question_sweep"]
        answered = observed(sweep({"Q"}, {"Q": {"answer": "See record 001"}}), None)
        return [valid, answered], [refusal, refused("OPEN_QUESTIONS", sweep, {"Q"}, {})]


def preview_install(provider):
    """Check one installed doctor and compare the shared and installed checkers without a catalog."""
    if provider not in PROVIDERS:
        raise ValueError("unknown provider")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        package = install(root, provider)
        project = project_at(root)
        scripts = Path("skills/commit-checks/scripts")
        with (patch.dict(os.environ, environment(root), clear=True),
              patch.object(sys, "path", sys.path.copy()), chdir(project)):
            probes = Probes(package)
            before = _snapshot(root)
            shared = probes.check(ROOT / scripts / "check.py")
            observed(probes.check(package / scripts / "check.py"), shared)
            doctor = probes.install(package / scripts / "install.py")
            require(_snapshot(root) == before, "installer preview changed the disposable tree")
            return {"check": list(shared), "install": list(doctor)}


def probe_requests(cases):
    return {path: (label[1:], feature["mode"]) for feature in cases["features"].values()
            for path, label in feature["owners"].items() if label.startswith("@")}


def worker():
    """Run only from the disposable copy, with no sibling plugin or checkout on sys.path."""
    plugin = Path(sys.argv[1])
    probes = Probes(plugin)
    outcomes = {}
    # Leave the intentional staged/worktree mismatch until all clean-tree checks finish.
    for name, (probe, mode) in sorted(json.load(sys.stdin).items(), key=lambda item: item[1][0] == "pre_commit"):
        try:
            path = plugin / name
            if mode != "both":
                probes.save_route(mode)
            before = _snapshot(Path.cwd())
            if mode != "both":
                resolved, _ = command(plugin / ROUTER, "resolve", "--project", ".", "--harness", "codex")
                observed(resolved.strip(), mode)
            pair = getattr(probes, probe)(path)
            require(isinstance(pair, (tuple, list)) and len(pair) == 2
                    and all(value not in (None, "", "skip", "skipped") for value in pair), "incomplete result")
            if probe not in ("handoff", "pre_commit"):
                require(_snapshot(Path.cwd()) == before, "changed the disposable project")
            if mode != "both":
                (probes.root / CONFIG).unlink()
            outcomes[name] = pair
        except (Exception, SystemExit) as exc:
            raise ValueError(f"{name}: {exc}") from exc
    identity = json.loads((plugin / ".claude-plugin/plugin.json").read_bytes())["name"]
    print(json.dumps({"provider": identity, "results": outcomes}, sort_keys=True))


def installed_probes(provider, requests):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        plugin = install(root, provider)
        project = project_at(root)
        runner = shutil.copyfile(__file__, root / "probe.py")
        before = _snapshot(plugin)
        proc = subprocess.run([sys.executable, "-I", "-S", "-B", "-c",
                               'import runpy,sys; runpy.run_path(sys.argv.pop(1))["worker"]()', runner, plugin],
                              cwd=project, env=environment(root), text=True, input=json.dumps(requests),
                              capture_output=True, timeout=90)
        require(not proc.returncode, f"{provider}: {proc.stderr.strip().splitlines()[-1:]}")
        require(_snapshot(plugin) == before, f"{provider}: changed the installed tools")
        report = json.loads(proc.stdout)
        require(report["provider"] == provider, f"{provider}: wrong installation")
        results = report["results"]
        require(results.keys() == requests.keys() and all(isinstance(pair, list) and len(pair) == 2
                                                         for pair in results.values()), "incomplete probe results")
        return results


def route_observations(lane, cell, result):
    """Require actual diagnostics, outcomes and effects for the selected workflow."""
    owner, mode, client = cell.split("/")
    if owner == "unbound":
        reason = f"{client}: multiple enabled providers; bind dvtp or dvtm with --{client}-provider\n"
        observed(result, [("preview", 1, "", reason), ("apply", 1, "", reason)] * 2)
        return
    events, effects = result
    inspect = ("inspect", int(mode == "milestone"))
    expected = [("preview", 0), ("apply", 0), ("doctor", 0), ("resolve", 0), ("resolve", 0),
                ("resolve", 1), inspect]
    if lane == "dual":
        expected += [("resolve", 1), ("preview", 0), ("apply", 0), ("apply", 1),
                     ("resolve", 0), ("resolve", 1), inspect]
    else:
        if mode == "milestone":
            expected.append(("milestone", 0))
        expected.append(("context", 0))
    actual = []
    for event in events:
        if isinstance(event, dict):
            if "milestone" in event:
                positive, negative = event["milestone"]
                require(positive[:2] == ["sample/phase-01", "plan_approved"] and negative == "NO_PLAN",
                        "missing native setup controls")
                actual.append(("milestone", 0))
            else:
                require(event["workflow"] == mode, "wrong workflow in prompt context")
                actual.append(("context", 0))
        else:
            action, code, out, err = event
            require(err and not out if code else out, f"{lane} {cell}: empty {action} observation")
            actual.append((action, code))
    require(actual == expected and len(effects) == 7, f"incomplete route observations: {lane} {cell}")


def check():
    cases, owners, inputs = catalog()
    requests = probe_requests(cases)
    require(len(requests) == 46, "coverage: expected 46 executable probes")
    with ThreadPoolExecutor(max_workers=4) as pool:
        workers = {p: pool.submit(installed_probes, p, requests) for p in PROVIDERS}
        tools = {p: worker.result() for p, worker in workers.items()}
        verified = set()
        for path, (probe, mode) in requests.items():
            require(tools["dvtp"][path] == tools["dvtm"][path], f"divergent probe: {path}")
            expected = cases["observations"][probe]
            for provider in PROVIDERS:
                actual = tools[provider][path]
                require(json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True),
                        f"{provider}/{path}: unexpected {mode} observation {actual!r}")
            verified.add(path)
        evidence = {"inputs": inputs, "tools": tools}
        for lane in ("solo", "dual"):
            pending = {cell: pool.submit(route_cell, cell, lane == "dual") for cell in cases[lane]}
            rows = {}
            for cell, future in pending.items():
                result = future.result()
                route_observations(lane, cell, result)
                rows[cell] = result
            for client in CLIENTS:
                for mode in ENTRIES:
                    left, right = (rows[f"{provider}/{mode}/{client}"] for provider in PROVIDERS)
                    require(left == right, f"divergent {lane} results for {mode}/{client}")
            evidence[lane] = rows
    skipped = len(requests.keys() - verified)
    for lane in ("solo", "dual"):
        skipped += len(set(matrix(lane == "dual")) - evidence[lane].keys())
    require(not skipped, f"missing observations: {skipped} skipped")
    checksum = digest(json.dumps(evidence, sort_keys=True).encode())
    return (f"{len(evidence['solo'])} solo, {len(evidence['dual'])} dual, {len(owners)} paths, "
            f"{len(verified)} executable pairs, {skipped} skipped, sha256={checksum}")


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    try:
        summary = check()
    except (Exception, SystemExit) as exc:
        print(f"plugin parity: {exc}", file=sys.stderr)
        return 1
    print(f"plugin parity: {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
