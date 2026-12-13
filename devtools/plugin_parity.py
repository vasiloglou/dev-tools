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
CLIENTS = ("codex", "claude")
MODES = {
    "phase": {"planning", "roadmap"},
    "milestone": {"milestone"},
    "both": {"identity", "routing", "acceptance", "execution", "roles", "attribution", "usage", "review",
             "components", "ownership", "commits", "reach", "upgrade", "handoff", "cleanup"},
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


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def matrix(dual):
    providers = (*PROVIDERS, "unbound") if dual else PROVIDERS
    return [f"{provider}/{mode}/{client}" for mode in ENTRIES for client in CLIENTS for provider in providers]


def catalog():
    """Load the builder only for the full gate. Never use its render as a case list."""
    spec = importlib.util.spec_from_file_location("build_plugins", ROOT / "devtools/build_plugins.py")
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    try:
        cases = builder.json_object((ROOT / CASES).read_bytes())
        require(cases.keys() == {"solo", "dual", "features"}, "unexpected selection")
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
        guidance(packages[provider], provider, owners)
    inputs = {side: {p: (file.git_mode, digest(file.data)) for p, file in package.items()}
              for side, package in packages.items()}
    for path in (Path(__file__), Path(builder.__file__), ROOT / CASES, ROOT / builder.INVENTORY,
                 builder.MARKETPLACE, builder.VERSION_FILE):
        inputs[path.name] = digest(path.read_bytes())
    return cases, owners, inputs


def check_document(path, body, signal):
    if signal == "sha256":
        require(re.fullmatch("[0-9a-f]{64}", body.strip()), f"{path}: missing digest")
        return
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


def guidance(files, provider, owners):
    """Read installed instructions, controls and links. Remove the required
    signal in memory for an absence control, never changing an installation."""
    roles = set()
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
        check_document(path, body, signal)
        if signal == "sha256":
            require(body.strip() == digest(files["skills/process-phase/scripts/phase_tool.py"].data),
                    f"{path}: stale phase tool digest")
        # Exercise the same reader with a required field or instruction withheld.
        stripped = "" if signal == "sha256" else body.replace(signal, "")
        refused("missing", check_document, path, stripped, signal)
        if not path.endswith(".md"):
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
                lines = [line for line in body.splitlines() if "setup.py" in line and " resolve " in line]
                require(len(lines) == 1 and shlex.split(lines[0]) == guard
                        and "verbatim" in body and "stop without writing" in body, f"{path}: missing workflow guard")
                if name == "process-phase":
                    original = "phase" if provider == "dvtp" else "milestone"
                    require(f"Only if the result is `{original}`" in body, f"{path}: wrong alias mode")
        for target in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+\.(?:md|py|json))\b", body):
            require(target in files, f"{path}: missing target {target}")
        roles.update(re.findall(r"`(dvt[pm]):(phase-[\w-]+)`", body))
    require(roles == {(provider, Path(p).stem) for p in files if p.startswith("agents/")},
            f"{provider}: unresolved agent references")


def environment(root):
    return dict(HOME=str(root), PATH=str(root / "bin") + os.pathsep + os.defpath, DVT_PYTHON=sys.executable,
                GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1", LC_ALL="C")


def install(root, provider):
    return shutil.copytree(ROOT / "plugins" / provider, root / "installed plugins" / provider,
                           symlinks=True, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))


def invoke(cwd, *argv, code=0, env=None, stdin="", reason=""):
    result = subprocess.run(argv, cwd=cwd, env=env, input=stdin, capture_output=True, text=True, timeout=30)
    require(result.returncode == code and reason in result.stderr,
            f"{Path(argv[0]).name} expected exit {code} {reason}, got {result.returncode} "
            f"{result.stderr.strip() or result.stdout[:120]}")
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
    if len(plugins) == 2:
        foreign, = plugins.keys() - {provider}
        call(foreign, "resolve", *selector, reason=f"wrong provider {foreign}; use the selected provider {provider}")
    else:
        if mode == "phase":
            templates = plugin / "skills/process-phase/templates/planning"
            (project / ".planning").mkdir()
            for name in ("STATE.md", "ROADMAP.md"):
                text = (templates / name).read_text().replace("{{BASE}}", "main")
                (project / ".planning" / name).write_text(text)
            reply = json.loads(call(provider, "inspect", *selector, "--phase", "1"))
            require(reply["phase"] == "01" and reply["skill"] == entry and reply["next_step"]
                    and entry in reply["continuation"] and "explicitly" in reply["continuation"], "incorrect intake")
        else:
            call(provider, "inspect", *selector, "--phase", "1", reason="roadmap routing is not enabled")
            events.append(milestone_setup(project, plugin, client))
        event = dict(cwd=str(project), hook_event_name="UserPromptSubmit", prompt="status")
        before = _snapshot(root)
        for selected in CLIENTS:
            out, err = invoke(project, sys.executable, "-I", "-S", "-B", project / COMPANION, selected,
                              stdin=json.dumps(event), env=environment(root))
            if selected == client:
                context = json.loads(json.loads(out)["hookSpecificOutput"]["additionalContext"])
                require(context.pop("worktree") == digest(os.fsencode(project))[:16]
                        and context["workflow"] == mode, "wrong context")
                events.append(context)
            else:
                require(not out and not err, "disabled client received context")
        require(_snapshot(root) == before, "callback changed the disposable tree")

    # Keep file modes and line endings. Only the namespace and temporary root vary.
    def normalize(text):
        text = text.replace(str(root), "ROOT").replace(f"{provider}:", "SELECTED:")
        text = text.replace(f'"{client}": "{provider}"', f'"{client}": "SELECTED"')
        text = text.replace(f"plugin {provider} ", "plugin SELECTED ")
        if len(plugins) == 1:
            return text.replace(provider + "@dvt", "SELECTED@dvt")
        return text.replace(f"wrong provider {foreign}", "wrong provider OTHER").replace(
            f"selected provider {provider}", "selected provider SELECTED")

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
    return invoke(Path.cwd(), sys.executable, "-I", "-S", "-B", path, *args, **kwargs)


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
        invoke(self.root, "git", "add", "src/sample.py")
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
        resolve = load(path)["resolve_workflow"]
        default = resolve(self.root, plugin=self.plugin)
        expected = "phase" if self.plugin.name == "dvtp" else "milestone"
        observed(default, expected)
        other = "milestone" if default == "phase" else "phase"
        explicit = resolve(self.root, plugin=self.plugin, requested=other)
        observed(explicit, other)
        return sorted([default, explicit]), refused("unknown workflow harness", resolve, self.root,
                                                   plugin=self.plugin, harness="unknown")

    def hook_setup(self, path):
        doc = load(path)["document"]
        return (observed(doc(b'{"version":1}', "settings"), {"version": 1}),
                refused("valid JSON object", doc, b'{"v":1,"v":2}', "settings"))

    def prompt(self, path):
        targets = load(path)["native_targets"]
        event = {"cwd": str(self.root), "tool_input": {"file_path": "src/sample.py"}}
        result = targets(self.root, event, "claude")
        event["tool_input"]["file_path"] = "../sample.py"
        return observed([str(p) for p in result], ["src/sample.py"]), refused("outside", targets, self.root, event, "claude")

    def modes(self, reader):
        config = self.root / CONFIG
        results = []
        for mode in ENTRIES:
            config.write_text(json.dumps(dict(version=1, workflow=mode, providers={"codex": self.plugin.name},
                                              delivery={"codex": "plugin", "claude": "disabled"})))
            before = _snapshot(self.root)
            results.append(reader())
            require(_snapshot(self.root) == before, "mode reader changed the project")
        config.unlink()
        return observed(results, [True, False])

    def coders_tool(self, path):
        args = ["stamp", "--model", "sample", "--cli-version", "1", "--tool"]
        out, _ = command(path, *args, "codex")
        _, err = command(path, *args, "unlisted", code=2, reason="unknown tool")
        settings = load(path)["load_settings"]
        enabled = self.modes(lambda: settings(self.root)["pool_script"] is not None)
        return [observed(out, "Coded-By: codex/sample; cli=1\n"), enabled], err

    def usage_accounting(self, path):
        parse = load(path)["codex_observation"]
        usage = dict(input_tokens=11, cached_input_tokens=3, output_tokens=7, reasoning_output_tokens=2)
        args = [dict(response_id="example", usage=usage), dict(cli_version="1.0.0", model_provider="openai"), {}]
        values = parse(*args)[-1]
        usage["cached_input_tokens"] = 12
        return observed(values, (8, 3, None, 7, 2)), refused("invalid inclusive usage", parse, *args)

    def usage_capture(self, path):
        coverage = load(path)["driver_coverage"]
        tokens = dict(fresh_input=12, cache_read=4, cache_write=0, output=5, reasoning_output=2)
        row = dict(role="implementation", tokens=tokens)
        sample = dict(id="fixture", status="complete", observations=[row, dict(row, role="review")])
        actual = coverage(sample)
        observed(actual["tokens"]["fresh_input"]["known"], 12)
        sample["observations"].pop(0)
        return observed(actual["observations"], 1), observed(coverage(sample)["observations"], 0)

    def check(self, path):
        tool = load(path)
        active = self.modes(lambda: tool["locations"](self.root)[0][tool["PHASE"]] is not None)
        bad = self.settings / "commit-checks.settings.json"
        bad.write_text('{"project_rules":0}')
        try:
            return active, refused("project_rules must be true or false", tool["requirements"], self.root)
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

    def install(self, path):
        sources = load(path)["delivery_sources"]
        key = Path("plugin") / ROUTER
        origin = path.parents[1]
        return (observed(sources(origin, "plugin")[key] == self.plugin / ROUTER, True),
                observed(key in sources(origin, "sync"), False))

    def python_contracts(self, path):
        parse = load(path)["policy"]
        case = dict(id="sample", owner="test", promise="double", nodeid="tests/test_sample.py::test_twice",
                    watch=["src/sample.py"], inputs=["tests/test_sample.py"], required=True)
        accepted = parse(json.dumps(dict(version=1, contracts=[case])))[0]
        bad = json.dumps(dict(version=1, contracts=[case, case]))
        return observed(accepted, {"sample": case}), refused("duplicate ID", parse, bad)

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
        try:
            reason = refused("ambiguous mapping", parse, self.root)
            return observed(mapping, {"skills/commit-checks": "custom checks"}), reason.replace(str(self.root), "ROOT")
        finally:
            config.unlink()

    def reach_changes(self, path):
        scope = load(path)["scope"]
        threshold, selected = scope(dict(include=["src"], exclude=["**/vendor"], threshold=4))
        return observed([threshold, selected("src/sample.py")], [4, True]), observed(selected("src/vendor/a.py"), False)

    def reach_evidence(self, path):
        module = load(path)["module_name"]
        return (observed(module("src/pkg/__init__.py", ["src"]), "pkg"),
                refused("exactly one", module, "src/pkg/mod.py", ["src", "src/pkg"]))

    def reach_gate(self, path):
        blob = load(path)["blob"]
        content = blob(self.root, "HEAD", "src/sample.py", True)
        return (observed(digest(content), digest(self.source.read_bytes())),
                refused("missing required artifact", blob, self.root, "HEAD", "src/lost.py", True))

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
        report = load(path)["report"]
        query = dict(root=str(self.root), mode="safety", entry=["sample:twice"], profile="selected",
                     source_dir=["src"], script=[], console=[], context=None, target=[])
        result = report(query)
        require(result["snapshot"] and result["findings"] == [] and not result["unresolved"], "wrong safety report")
        query["entry"] = ["sample:gone"]
        return observed(result["status"], "complete"), refused("unknown root", report, query)

    def ontology_snapshot(self, path):
        build = load(path)["build_inventory"]
        name = "src/sample.py"
        facts = build(self.root, "HEAD", ["src"], {name: ["double"]}, {})[name]
        require(facts["sha256"] == digest(self.source.read_bytes()) and facts["components"] == ["double"],
                "missing ownership facts")
        return observed(facts["disposition"], "indexed"), refused("no paths", build, self.root, "HEAD", ["absent"], {}, {})

    def ontology_admission(self, path):
        tool = load(path)
        policy = dict(mode="required", owner="fixture", repository="sample", reason="case", sources=["src"])
        tool["validate_policy"](policy)
        return (observed(tool["policy_path"]("src/sample.py"), "src/sample.py"),
                refused("invalid repository path", tool["validate_policy"], dict(policy, sources=["../outside"])))

    def components_index(self, path):
        parse = load(path)["parse_components"]
        entry, = parse("### double\n- does: twice\n- modules: src/sample.py\n")
        return observed([entry["id"], entry["does"]], ["double", "twice"]), observed(parse("## prose\n"), [])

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
        return [seen, active], observed(malformed is None, True)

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
        tool = load(path)
        paths = tool["parse_status"](b" M changed\0!! cache\0")
        plan = self.root / "scan.json"
        plan.write_text('{"version":1,"rows":[]}')
        observed(tool["read_plan"](plan), {"version": 1, "rows": []})
        plan.write_text('{"version":0,"rows":[]}')
        before = _snapshot(self.root)
        with redirect_stderr(StringIO()) as err:
            refused("2", tool["read_plan"], plan, error=SystemExit)
        require(_snapshot(self.root) == before, "rejecting the plan changed project files")
        reason = err.getvalue().split(": ")[-1].strip()
        plan.unlink()
        return observed(paths, (["changed"], ["cache"])), observed(reason, "not a version 1 report of scan")

    def phase_tool(self, path):
        tool = load(path)
        text = (path.parents[1] / "templates/planning/ROADMAP.md").read_text()
        entry, = tool["parse_roadmap"](text)
        observed([entry["id"], entry["status"], entry["requirements"]], ["01", "not_started", ["REQ-CORE-001"]])
        observed(set(tool["gates_for"]("01")), {"PG1", "PG2", "PG3", "PG5", "PG6", "PG8", "PG9",
                                                   "PG10", "PG11", "PG12", "PG13", "PG14"})
        return entry["id"], observed(tool["parse_roadmap"]("## A milestone\n"), [])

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
        denial = refused("nonnegative", tool["trial_policy"], {"trials": {"every": -1}}, error=SystemExit)
        return observed(active["coders"]["effective_tracks"], 2), denial

    def codex_gate(self, path):
        check = load(path)["scope_violations"]
        good = check(["src/sample.py"], 3, ["src/sample.py"], 3, literal=True)
        bad = check(["src/sample.py"], 4, ["src/*"], 3, literal=True)
        return observed(good, []), observed(bad, ["outside allowlist: src/sample.py", "added 4 lines exceeds max-added 3"])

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


def worker():
    """Run only from the disposable copy, with no sibling plugin or checkout on sys.path."""
    plugin = Path(sys.argv[1])
    probes = Probes(plugin)
    outcomes = {}
    for name, probe in json.load(sys.stdin).items():
        try:
            path = plugin / name
            before = _snapshot(Path.cwd())
            pair = getattr(probes, probe)(path)
            require(isinstance(pair, (tuple, list)) and len(pair) == 2
                    and all(value not in (None, "", "skip", "skipped") for value in pair), "incomplete result")
            if probe not in ("handoff", "pre_commit"):
                require(_snapshot(Path.cwd()) == before, "changed the disposable project")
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


def check():
    cases, owners, inputs = catalog()
    requests = {path: label[1:] for path, label in owners.items() if label.startswith("@")}
    require(len(requests) == 42, "coverage: expected 42 executable probes")
    tools = {provider: installed_probes(provider, requests) for provider in PROVIDERS}
    for path in requests:
        require(tools["dvtp"][path] == tools["dvtm"][path], f"divergent probe: {path}")
    evidence = {"inputs": inputs, "tools": tools}
    with ThreadPoolExecutor(max_workers=4) as pool:
        for lane in ("solo", "dual"):
            pending = {cell: pool.submit(route_cell, cell, lane == "dual") for cell in cases[lane]}
            rows = {}
            for cell, future in pending.items():
                result = future.result()
                if cell.startswith("unbound/"):
                    require(isinstance(result, list) and len(result) == 4, f"missing refusals: {lane} {cell}")
                else:
                    require(isinstance(result, tuple) and len(result) == 2 and all(result),
                            f"missing result: {lane} {cell}")
                rows[cell] = result
            for client in CLIENTS:
                for mode in ENTRIES:
                    left, right = (rows[f"{provider}/{mode}/{client}"] for provider in PROVIDERS)
                    require(left == right, f"divergent {lane} results for {mode}/{client}")
            evidence[lane] = rows
    require(len(evidence["solo"]) == 8 and len(evidence["dual"]) == 12, "incomplete route results")
    checksum = digest(json.dumps(evidence, sort_keys=True).encode())
    return (f"{len(evidence['solo'])} solo, {len(evidence['dual'])} dual, {len(owners)} paths, "
            f"{len(requests)} executable pairs, 0 skipped, sha256={checksum}")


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
