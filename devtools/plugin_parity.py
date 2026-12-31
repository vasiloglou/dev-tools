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
import signal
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
DOCUMENTS = "tests/fixtures/plugin-parity/documents.json"
WORKFLOW = ".github/workflows/gates.yml"
WORKFLOW_SHA256 = "1858b226687163940f6621fff89eb06982ac9f8cca0a9331c60d3324cead1e54"
# The independent case review includes owner assignments, both controls,
# applicability, document identities and the observed answers for every probe.
CASE_SHA256 = "65a712ea71bb56ef556696fb872e0f2df67b4fefbb86024ba55f65b163873d70"
CLIENTS = ("codex", "claude")
MODES = {
    "phase": {"planning", "roadmap", "exposure"},
    "milestone": {"milestone"},
    "both": {"identity", "routing", "acceptance", "execution", "roles", "attribution", "usage", "review",
             "components", "existing-applications", "ownership", "audit", "choices", "governance", "commits",
             "reach", "upgrade", "handoff", "cleanup", "roadmap-preview"},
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
             for name in ("milestone_execution", "milestone_state", "milestone_tests", "objective_witness",
                          "phase_verification")}
ADDITIONS.update({"skills/coders/scripts/trial_comparison.py",
                  "skills/commit-checks/scripts/governed.py", "skills/commit-checks/scripts/regex_review.py",
                  "skills/commit-checks/scripts/audit.py", "skills/commit-checks/scripts/feature_choices.py",
                  "skills/commit-checks/references/feature-inventory.json"})

ADDITIONS |= {f"skills/{entry}/scripts/{name}.py"
              for entry in ("process-phase", "process-milestone-phase")
              for name in ("milestone_permissions", "milestone_grants", "milestone_intake", "local_review")}
ADDITIONS.add("skills/components/references/phase-prerequisite-rules.json")
ADDITIONS.add("skills/coders/scripts/usage_controller.py")
ADDITIONS.add("skills/coders/scripts/codex_hooks.py")
ADDITIONS.update({"skills/gnd-existing-applications/SKILL.md", "skills/gnd-existing-applications/agents/openai.yaml"})
ADDITIONS.update({"skills/dependency-exposure/SKILL.md", "skills/dependency-exposure/agents/openai.yaml",
                  "skills/dependency-exposure/scripts/partition_forecast.py",
                  "skills/dependency-exposure/references/forecast.md"})
ADDITIONS.update({f"skills/process-roadmap/{name}" for name in (
    "SKILL.md", "agents/openai.yaml", "scripts/roadmap.py", "references/preview.md", "phase-preview/model.orm.json",
    "examples/derivation-backends.json", "references/dispatch.md", "scripts/dispatch.py", "scripts/worker.py",
)})


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def owner_json(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def matrix(dual):
    providers = (*PROVIDERS, "unbound") if dual else PROVIDERS
    return [f"{provider}/{mode}/{client}" for mode in ENTRIES for client in CLIENTS for provider in providers]


def required_pr_step(workflow):
    """Diagnose PR wiring errors before checking the entire reviewed workflow."""
    require("on:\n  pull_request:\n  workflow_dispatch:" in workflow, "missing pull request trigger")
    _, phase = workflow.split("\n  phase:\n")
    phase, _ = phase.split("\n  commits:\n")
    job, steps = phase.split("    steps:\n")
    condition = "    if: github.event_name == 'workflow_dispatch' && inputs.pr_number"
    require([s for s in job.splitlines() if s.startswith("    if:")] == [condition]
            and "continue-on-error:" not in job, "required PR job disabled or allowed to fail")
    command = "bash devtools/ci_local.sh parity"
    blocks = steps.removeprefix("      - ").split("\n      - ")
    selected = [block.splitlines() for block in blocks if command in block]
    require(selected == [["name: Exercise both installed plugins offline", "        run: " + command]],
            "required PR step must run unconditionally and fail the manual check")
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
        # Pin the coverage and provider split here. Review byte expectations with the source diff.
        path = ROOT / DOCUMENTS
        require(path.resolve() == path and path.is_file(), "expected a regular documents.json")
        raw_documents = path.read_bytes()
        expected = builder.json_object(raw_documents)
        require(documents == expected.keys(), "wrong document digest paths")
        for name, kind in cases["documents"].items():
            require((kind == "shared" and isinstance(expected[name], str))
                    or (kind == "per-provider" and isinstance(expected[name], dict)),
                    f"wrong document identity for {name}")
        cases["documents"] = expected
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
    inputs[Path(DOCUMENTS).name] = digest(raw_documents)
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
            if name in (*ENTRIES.values(), "start-milestone", "process-milestone", "process-roadmap",
                        "process-phase", "dependency-exposure"):
                guard = ["${CLAUDE_PLUGIN_ROOT}/bin/dvt-python", "${CLAUDE_PLUGIN_ROOT}/" + ROUTER,
                         "resolve", "--project", ".", "--harness", "HARNESS"]
                if name == "process-roadmap":
                    expected = [guard + ["--requested", mode] for mode in ("phase", "milestone")]
                elif name == "process-phase":
                    expected = [guard]
                else:
                    mode = "phase" if name in (ENTRIES["phase"], "dependency-exposure") else "milestone"
                    expected = [guard + ["--requested", mode]]
                commands = [shlex.split(line) for line in body.splitlines()
                            if line.lstrip().lstrip("\"'").startswith(guard[0]) and ROUTER in line]
                require([args for args in commands if args[1:3] == guard[1:3]] == expected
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


def fixture_binary(source, target):
    """Give a disposable fixture its own verified, non-writable executable."""
    expected = digest(source.read_bytes())
    shutil.copyfile(source, target)
    target.chmod(0o500)
    require(target.stat().st_nlink == 1 and digest(target.read_bytes()) == expected,
            f"fixture {target.name} copy differs from its source")
    return target


def fixture_git(root):
    """Pin real Git outside the group-writable /Applications tree on macOS."""
    if sys.platform != "darwin":
        return Path(shutil.which("git", path=os.defpath)).resolve(strict=True)
    selected = subprocess.check_output(["/usr/bin/xcrun", "--find", "git"], text=True,
                                       env={"PATH": os.defpath}, timeout=30)
    source = Path(selected.strip()).resolve(strict=True)
    require(not source.samefile("/usr/bin/git"), "expected Git, got the Xcode dispatcher")
    return fixture_binary(source, root / "git")


def fixture_python(root):
    """Run and pin the same private executable even when CI shares its Python cache."""
    source = Path(sys.executable).resolve(strict=True)
    prefix = root / "fixture-python"
    prefix.mkdir(mode=0o700)
    (prefix / "bin").mkdir(mode=0o700)
    python = prefix / "bin/python3"
    # Keep the base runtime's standard library and relative libpython lookup.
    (prefix / "lib").symlink_to(Path(sys.base_prefix) / "lib", target_is_directory=True)
    return fixture_binary(source, python)


def install(root, provider):
    (root / "installed plugins").mkdir(mode=0o700, exist_ok=True)
    return shutil.copytree(ROOT / "plugins" / provider, root / "installed plugins" / provider,
                           symlinks=True, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))


_IN_WORKER = False


def run_process(argv, *, timeout, input="", **options):
    """Bound each command; the provider worker and its children share one session."""
    leader = not _IN_WORKER
    proc = subprocess.Popen(argv, start_new_session=leader, stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, **options)
    completed = False
    try:
        stdout, stderr = proc.communicate(input=input, timeout=timeout)
        completed = True
        return subprocess.CompletedProcess(argv, proc.returncode, stdout, stderr)
    except subprocess.TimeoutExpired:
        # Only a disposable worker started in its own session may kill its group.
        # Its live PID owns that group even if the direct child was already reaped.
        if _IN_WORKER and os.getpid() == os.getpgrp() == os.getsid(0):
            try:
                print(f"plugin parity: worker command timed out after {timeout}s",
                      file=sys.stderr, flush=True)
            finally:
                os.killpg(os.getpid(), signal.SIGKILL)
        raise
    finally:
        if not completed:
            # An unreaped leader still owns its PID and process group.
            if leader and proc.returncode is None:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            proc.kill()
            for pipe in (proc.stdin, proc.stdout, proc.stderr):
                pipe.close()
            try:
                proc.wait(timeout=0.25)
            except subprocess.TimeoutExpired:
                pass


def invoke(cwd, *argv, code=0, env=None, stdin="", reason="", private_stage=""):
    result = run_process(argv, cwd=cwd, env=env, input=stdin, timeout=30)
    if private_stage:
        # Owner commands can return a private proposal. Report only the stage and status.
        message = f"{private_stage} expected exit {code}, got {result.returncode}"
    else:
        message = (f"{Path(argv[0]).name} expected exit {code} {reason}, got {result.returncode} "
                   f"{result.stderr.strip() or result.stdout[:120]}")
    require(result.returncode == code and reason in result.stderr, message)
    return result.stdout, result.stderr


def project_at(root):
    (root / "bin").mkdir()
    (root / "bin/git").symlink_to(shutil.which("git") or "/usr/bin/git")
    project = root / "adopter project"
    (project / ".devtools").mkdir(parents=True)
    (project / ".devtools/project.md").write_text("# Adopter policy\n")
    invoke(project, "git", "init", "-q", "--template=", "-b", "main", env=environment(root))
    # A background Git process can create maintenance.lock during a read-only snapshot.
    invoke(project, "git", "config", "--local", "maintenance.auto", "false", env=environment(root))
    invoke(project, "git", "config", "--local", "gc.auto", "0", env=environment(root))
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
    changed = {"AGENTS.md", "CLAUDE.md", CONFIG, RECEIPT, COMPANION, settings, ".devtools/workflow-routing/skills.json"}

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
    wanted["hooks"].update({event: [group] for event, group in receipt["observers"][client].items()})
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


STAGES = ("proposals", "comparisons")
OVERLAP = ["stage", "work-ids", "nonempty", "intervals", "common-clock", "positive-overlap", "outputs"]
CLAUSES = {"c1": "Parallelize proposals", "c2": "Parallelize comparisons"}
OBJECTIVES = "dvt-objectives " + json.dumps(dict(
    version=1, revision="owner-request-1", clauses=CLAUSES,
    outcomes=[dict(id=name, phase="phase-1", kind="live-overlap", observations=OVERLAP,
                   clause=key, behavior=CLAUSES[key]) for key, name in zip(CLAUSES, STAGES, strict=True)]))


def stage_proof(path, requirement, command, weak):
    rows = [dict(id=name, phase="phase-1", kind="live-overlap", observations=list(reversed(OVERLAP)),
                 path=path, entry=name, requirement=requirement, command=command) for name in STAGES]
    if weak:
        rows[1]["observations"].remove("intervals")
    return "dvt-proof " + json.dumps(dict(version=2, rows=rows))


def fixture_witness(head, proofs, rows):
    """Synthetic version 2 witness for structural fixtures only. Execution tests use observe."""
    entries = {proof["id"]: proof["entry"] for proof in proofs}
    commands = {}
    thread = 0
    for row in rows:
        command = row["command"]
        run = commands.setdefault(command, dict(command=command, exit=0, output="", calls=[]))
        for item in row["items"]:
            thread += 1
            run["calls"].append(dict(path=row["path"], entry=entries[row["id"]], process=1,
                                     thread=thread, start=item["start"], finish=item["finish"]))
    for run in commands.values():
        run["calls"].sort(key=lambda call: call["start"])
    return dict(head=head, commands=list(commands.values()))


def fixture_stage_evidence(tool, project, approved, directory, *options):
    """Synthetic fixture-only observations exercise the installed verifier offline."""
    proof, = [line.removeprefix("dvt-proof ") for line in approved.read_text().splitlines()
              if line.startswith("dvt-proof ")]
    rows = []
    proofs = json.loads(proof)["rows"]
    for declaration in proofs:
        source = project / declaration["path"]
        source.parent.mkdir(parents=True, exist_ok=True)
        with source.open("a") as module:
            module.write(f"\ndef {declaration['entry']}(value): return value.upper()\n")
    for declaration in proofs:
        row = {key: declaration[key] for key in ("id", "phase", "kind", "path", "command")}
        stage = row["id"]
        source = project / row["path"]
        items = []
        for start in (1, 2):
            work = f"fixture-only-{stage}-{start}"
            output = digest(work.upper().encode())
            items.append(dict(work=work, clock="monotonic_ns", start=start, finish=start + 2,
                              input_sha256=digest(work.encode()), expected_sha256=output, output_sha256=output))
        rows.append(dict(row, stage=stage, mode="live", exit=0, items=items,
                         implementation_sha256=digest(source.read_bytes())))
    close_git(project, "add", "--", ".")
    close_git(project, "commit", "-qm", "Fixture-only tested inputs")
    report = dict(version=2, head=close_git(project, "rev-parse", "HEAD"),
                  objectives_sha256=digest(OBJECTIVES.encode()), rows=rows)
    directory.mkdir(parents=True, exist_ok=True)
    result = directory / "objective-results.json"

    def check(code, *commit_options):
        report["witness"] = fixture_witness(report["head"], proofs, rows)
        result.write_text(json.dumps(report))
        close_git(project, "add", "--", result)
        close_git(project, "commit", "-qm", "Fixture-only synthetic observations", *commit_options)
        before = _snapshot(project)
        reply = json.loads(command(tool, "check", "--objective-evidence", "--phase", "01",
                                   *options, "--format", "json", code=code)[0])
        require(before == _snapshot(project), "objective evidence check changed files")
        observed(reply["ok"], code == 0)
        return reply

    outcomes = observed(check(0)["data"]["outcomes"], sorted(STAGES))
    comparisons, = [row for row in rows if row["id"] == "comparisons"]
    comparisons["items"][1].update(start=4, finish=6)
    error = check(1, "--amend")["error"]
    message = error["message"]
    detail = "comparisons: missing positive intersection"
    require("evidence_sufficient:" in message and message.endswith(detail) and "proposals: missing" not in message,
            f"wrong serial comparison refusal: {message}")
    return {"fixture-only overlap": outcomes}, [observed(error["code"], "EVIDENCE"), message[-len(detail):]]


def missing_intervals(message):
    require("phase-1: objective coverage:" in message and "objective_covered" in message,
            f"wrong refusal: {message}")
    return observed(" ".join(message.split()[-4:]),
                    "comparisons needs observation intervals")


SAMPLE_PLAN = """# Plan
## 4. Phase 1
O1 List tracked sources
dvt-mvp {"version":1,"outcome":"List sources","core":["phase-1"],"requirement":"LIST","command":"git ls-files src/sample.py","expected":"src/sample.py","checkpoint":"first run"}
dvt-close {"phases":["phase-1","phase-2"],"questions":[],"requirements":{"exit":"git ls-files"},"slow":{"command":"pytest tests"}}
"""


def build_offline_plan_review(project, plugin, client, plan, question):
    """Use the installed brief command and simulate a no-findings reply for a committed plan."""
    helper = plugin / "skills/process-milestone-phase/scripts/review_tool.py"
    folder = plan.parent / "reviews/plan-r1"
    invoke(project, sys.executable, "-I", "-S", "-B", helper, "brief", folder, "--subject", "plan",
           "--question", question, "--file", plan.relative_to(project), env=environment(project.parent))
    review = load(helper)
    reviewer = "claude" if client == "codex" else "codex"
    settings = review["load_settings"](project / ".devtools/review_tool.settings.json")
    argv, stdout = review["command"](reviewer, settings)
    (folder / "review.md").write_text("No findings.\nVERDICT: APPROVE\n")
    (folder / "FINDINGS.md").write_text("No findings.\n")
    run = dict(state="done", exit=0, reviewer=reviewer, argv=argv, stdout=stdout,
               model=settings[reviewer + "_model"] or "codex default",
               effort=settings["codex_effort"] if reviewer == "codex" else settings["max_review_effort"],
               brief_sha256=digest((folder / "BRIEF.md").read_bytes()),
               review_sha256=digest((folder / "review.md").read_bytes()))
    (folder / "run.json").write_text(json.dumps(run))
    return folder


def milestone_plan(project, plugin, client):
    """Prepare a reviewed native plan in a disposable checkout."""
    env = environment(project.parent)
    home = project / ".planning/milestones/sample"
    (home / "notes").mkdir(parents=True)
    (project / ".planning/PROJECT.md").write_text("# Disposable project\n")
    plan = home / "notes/sample-plan.md"
    plan.write_text(SAMPLE_PLAN + OBJECTIVES + "\ndvt-plan-review " + json.dumps(dict(driver=client)) + "\n")
    name = plan.relative_to(project)
    checksum = digest(plan.read_bytes())
    invoke(project, "git", "add", ".planning", env=env)
    invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
           "commit", "-qm", "Commit draft", env=env)
    folder = build_offline_plan_review(project, plugin, client, plan, "Can the first listing be demonstrated?")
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
    return folder, checksum


def milestone_setup(project, plugin, client):
    """Read a native plan gate, then request an unapproved unit in the same checkout."""
    env = environment(project.parent)
    Probes.fixture_judge(project.parent, project / ".devtools/rules_check.settings.json")
    folder, checksum = milestone_plan(project, plugin, client)
    before = _snapshot(project.parent)
    answers = []
    for unit, phase, refusal in (("sample", "phase-1", None), ("missing", "phase-1", "NO_PLAN"),
                                 ("sample", "phase-3", "BAD_PLAN")):
        tool = plugin / "skills/process-phase/scripts/phase_tool.py"
        out, _ = invoke(project, sys.executable, "-I", "-S", "-B", tool, "milestone", "setup", "--name", unit,
                        "--phase", phase, "--harness", client, "--format", "json", env=env, code=int(bool(refusal)))
        require(_snapshot(project.parent) == before, "milestone setup changed project files")
        reply = json.loads(out)
        if refusal:
            answers.append(observed(reply["error"]["code"], refusal))
        else:
            data = reply["data"]
            observed(data["legacy"], False)
            answers.append(observed([data["target"], data["status"], data["plan_sha256"]],
                                    ["sample/phase-01", "plan_approved", checksum]))
    (folder / "review.md").unlink()
    before = _snapshot(project.parent)
    out, _ = invoke(project, sys.executable, "-I", "-S", "-B", tool, "milestone", "setup", "--name", "sample",
                    "--phase", "phase-1", "--harness", client, "--format", "json", env=env, code=1)
    require(_snapshot(project.parent) == before, "missing plan review changed project files")
    answers.append(observed(json.loads(out)["error"]["code"], "PLAN_REVIEW"))
    return {"milestone": answers}


def premise_example(project):
    """Observe once in the fixture. Both decisions rely on the same existing behavior."""
    command = "git rev-parse --is-inside-work-tree"
    actual = observed(invoke(project, *command.split())[0], "true\n")
    artifact = project / "inside.txt"
    artifact.write_bytes(actual.encode())
    revision = invoke(project, "git", "rev-parse", "HEAD")[0].strip()
    assumption = dict(kind="assumption", statement="Git recognizes the worktree.")
    shared = dict(statement=assumption["statement"], command=command, input=dict(revision=revision))
    claim = dict(shared, kind="measured", observation="inside", expected="true\n")
    row = dict(shared, claim="git", authorized=True, actual=actual,
               artifact=dict(path=artifact.name, sha256=digest(artifact.read_bytes())))
    assumed, measured = ["dvt-premises " + json.dumps(dict(claims=dict(git=c), depends=["git"])) + "\n"
                         for c in (assumption, claim)]
    return assumed, measured, "dvt-observations " + json.dumps(dict(inside=row)) + "\n"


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

class _RoadmapProbe:
    """A disposable, unmeasured roadmap. Observe the last effect before a revocation."""

    def __init__(self, denied):
        self.denied = denied
        self.decisions = []
        self.stages = []

    def authorize(self, route, selected, unit, stage, work=None):
        self.decisions.append(stage)
        return stage != self.denied

    def state(self):
        done = ["02.1"] if "local-close" in self.stages else []
        return dict(completed=done, closed=False, repair=False, recovery=False)

    def reconcile(self, unit):
        return True

    def receipt(self, unit):
        return unit in self.state()["completed"]

    def stage(self, stage, unit, proof=None):
        require(unit == "02.1" and proof is None, "unexpected roadmap binding")
        self.stages.append(stage)
        return True

    def work(self, unit, stage):
        raise AssertionError("unselected capture")

    def review(self, stage, unit):
        raise AssertionError("unselected review")


def close_git(root, *args):
    return invoke(root, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                  *args)[0].strip()


class CloseFixture:
    """A receipted one-phase topic. The installed adapter owns the entire next transition."""

    folder = ".planning/milestones/catalog"
    phase_path = folder + "/002-phase-1.md"
    close_path = folder + "/003-close.md"
    inputs_path = folder + "/evidence/close/inputs.json"

    @classmethod
    def seed(cls, project, plugin):
        checkout = project.parent / "catalog worker"
        provider = plugin.name
        config = dict(version=1, workflow="milestone", providers={"codex": provider},
                      delivery={"codex": "plugin", "claude": "disabled"})
        (project / CONFIG).write_text(json.dumps(config))
        ref = "refs/heads/topic/catalog"
        item = dict(slug="catalog", ref=ref, base={"ref": "refs/heads/main"},
                    writes={"phase-1": [cls.folder + "/"], "close": [cls.folder + "/"]})
        manifest = json.dumps(dict(version=1, milestones=[item], outputs=[], inputs=[])).encode()

        def write(root, path, data):
            target = root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            return dict(path=path, sha256=digest(data))

        write(project, ".planning/roadmaps/catalog.json", manifest)
        notes = cls.folder + "/notes/"
        plan = write(project, notes + "catalog-plan.md", b"# Catalog\n\n### Phase 1 - Build\n")
        review = write(project, notes + "review.md", b"Reviewed the catalog plan\n")
        ruling = write(project, cls.folder + "/001-plan.md", b"Approved the reviewed plan\n")
        spec = write(project, notes + "phase-1-spec.md", b"# Build catalog\n")
        gate = write(project, notes + "phase-1-gate.md", b"Approved the build spec\n")
        close_git(project, "add", ".")
        close_git(project, "commit", "-qm", "Approve catalog")
        base = close_git(project, "rev-parse", "HEAD")
        close_git(project, "worktree", "add", "-qb", "topic/catalog", checkout, base)
        history = dict(project=base, slug="catalog", unit="phase-1", plan_sha256=plan["sha256"],
                       base=base, predecessor=None, links=[])
        inputs = write(checkout, cls.folder + "/evidence/phase-1/inputs.json", json.dumps(history).encode())
        marker = "dvt-roadmap-record " + json.dumps(dict(inputs=inputs, outputs={}))
        phase = write(checkout, cls.phase_path, ("# Phase receipt\n" + marker + "\n").encode())
        close_git(checkout, "add", cls.folder)
        close_git(checkout, "commit", "-qm", "Complete phase one")
        phase["revision"] = close_git(checkout, "rev-parse", "HEAD")
        common = Path(close_git(project, "rev-parse", "--path-format=absolute", "--git-common-dir")).resolve()
        identity = dict(project=base, common_sha256=digest(os.fsencode(common)))
        grant = dict(identity, provider=provider, manifest_sha256=digest(manifest), selected=["catalog"], workers=1)
        private = project.parent
        for name in ("state", "traces"):
            (private / name).mkdir(mode=0o700)
        route = dict(repo=str(checkout), branch="topic/catalog", state=str(private / "state"),
                     trace_root=str(private / "traces"), model="gpt-5", version="0.177.4",
                     producer="controller", executable=sys.executable, reviews=1, max_turns=1, timeout=10)
        selected = dict(scope="milestone", milestone="catalog", phase=None, phases=["phase-1"],
                        provider=provider, harness="codex",
                        verification=dict(native=True, capture=True, review=True, refactoring=True))
        binding = dict(identity, slug="catalog", ref=ref, checkout=str(checkout), create=False, auto=False,
                       plan_sha256=plan["sha256"], route=route, selection=selected, account="fixture",
                       enforce_paths=True, limits=dict(capture=0, controller=0, repair=0, review=1, commit=1))
        return cls(dict(grant=grant, binding=binding, review=review, ruling=ruling,
                        spec_ruling=dict(gate, spec_sha256=spec["sha256"]), phase=phase))

    def __init__(self, data):
        self.data = data
        self.root = Path(data["binding"]["checkout"])
        self.close_pin = None
        self.charges = {}
        self.slot = None
        self.deny_close = True

    def run_grant(self):
        return self.data["grant"]

    def binding(self, slug):
        observed(slug, "catalog")
        return self.data["binding"]

    def verify(self, slug, unit, tip):
        phase = self.data["phase"]
        if slug != "catalog" or unit not in ("phase-1", "close"):
            return None
        if tip != phase["revision"] and (not self.close_pin or tip != self.close_pin["revision"]):
            return None
        fact = dict(project=self.run_grant()["project"], slug=slug, unit=unit, tip=tip,
                    plan_sha256=self.binding(slug)["plan_sha256"], review=self.data["review"],
                    ruling=self.data["ruling"])
        if unit == "phase-1":
            return dict(fact, record=phase, spec_ruling=self.data["spec_ruling"])
        return dict(fact, record=self.close_pin if self.close_pin and self.close_pin["revision"] == tip else None)

    def reserve(self, ticket):
        observed((ticket["unit"], self.slot), ("close", None))
        self.slot = ticket["attempt"]
        return self.slot

    def release(self, slot):
        require(slot == self.slot and self.stopped(self.handle), "release without confirmed stop")
        self.slot = None

    def setup(self, ticket):
        raise AssertionError("existing topic needs no setup")

    def launch(self, ticket):
        observed(ticket["attempt"], self.slot)
        script = 'import runpy,sys; runpy.run_path(sys.argv[1])["close_child"]()'
        self.payload = json.dumps([self.data, self.deny_close, str(self.worker_path), ticket])
        self.handle = subprocess.Popen([sys.executable, "-I", "-S", "-B", "-c", script, __file__],
                                       cwd=self.root, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                       stderr=subprocess.PIPE, text=True)
        return self.handle

    def wait(self, handles):
        observed(handles, [self.handle])
        try:
            out, err = self.handle.communicate(self.payload, timeout=40)
        except subprocess.TimeoutExpired:
            self.handle.kill()
            self.handle.communicate()
            raise
        require(self.handle.returncode == 0 and not err, "close child failed " + err[-180:])
        status, charges = json.loads(out)
        observed([status, charges], ["wait", []] if self.deny_close else ["completed", ["review", "commit"]])
        if not self.deny_close:
            # Re-read the committed close through the coordinator's Git database.
            self.close_pin = self.committed_pin(Path.cwd())
        return dict(attempt=self.slot)

    def stopped(self, handle):
        return handle is self.handle and handle.poll() is not None

    def committed_pin(self, observer):
        rev = close_git(observer, "rev-parse", self.binding("catalog")["ref"])
        raw = subprocess.check_output(["git", "show", rev + ":" + self.close_path], cwd=observer)
        return dict(revision=rev, path=self.close_path, sha256=digest(raw))

    def authorize(self, route, selection, unit, stage, work):
        binding = self.binding("catalog")
        observed((route, selection, unit, work), (binding["route"], binding["selection"], None, None))
        return stage in {"admission", "inputs", "plan", "exit-gates", "close-review", "review",
                         "sweep", "close-ruling", "close-record", "commit", "close", "close-reconciliation"} and (
                             stage != "close-reconciliation" or not self.deny_close)

    def state(self):
        return dict(completed=["phase-1"], closed=bool(self.close_pin), repair=False, recovery=False)

    def receipt(self, unit):
        return unit == "phase-1" or unit is None and bool(self.close_pin)

    def reconcile(self, unit):
        return unit is None and not self.deny_close

    def work(self, unit, stage):
        raise AssertionError("a verified final phase must never request a coding turn")

    def record_path(self, unit):
        observed(unit, None)
        return self.close_path

    def debit(self, attempt, unit, action, key):
        observed((attempt, unit), (self.slot, "close"))
        require(action in ("review", "commit") and action not in self.charges.values(), "unexpected debit")
        self.charges[key] = action
        return True

    def review(self, stage, unit):
        return (stage, unit) == ("close-review", None) and "review" in self.charges.values()

    def stage(self, stage, unit, proof):
        observed((unit, proof), (None, None))
        if stage == "close-record":
            (self.root / self.close_path).write_text("# Reviewed catalog close\n")
        elif stage == "close":
            require("commit" in self.charges.values(), "commit before debit")
            close_git(self.root, "add", "--", self.close_path, self.inputs_path)
            close_git(self.root, "commit", "-qm", "Close catalog")
            self.close_pin = self.committed_pin(self.root)
        else:
            require(stage in {"exit-gates", "plan", "sweep", "close-ruling"}, "unexpected close stage")
        return True


def close_child():
    data, denied, path, ticket = json.load(sys.stdin)
    host = CloseFixture(data)
    host.deny_close, host.slot = denied, ticket["attempt"]
    binding = host.binding(ticket["slug"])
    result = runpy.run_path(path)["advance_worker"](ticket, route=binding["route"],
                                                    selection=binding["selection"], supervisor=host)
    print(json.dumps([result, list(host.charges.values())]))


class _LaunchFixture:
    """A scoped journal and synthetic Codex on a private, Git-only fixture PATH."""

    def __init__(self, project, private, source):
        self.project = project
        self.folder = private / "scoped"
        self.folder.mkdir(mode=0o700)
        self.scope = self.folder / "consent.json"
        self.journal = self.folder / "launches.json"
        self.legacy = self.folder / "legacy" / "driver.json"
        binding = dict(project=digest(os.fsencode(project / ".git")), milestone="fixture",
                       phase="phase-2", activation="2000-01-01T00:00:00+00:00")
        checkout = digest(os.fsencode(project))
        if source == "review-codex":
            self.legacy.parent.mkdir(mode=0o700)
            driver = dict(version=1, runs=[], worktrees={checkout: dict(binding, role="implementation")})
            self.legacy.write_text(json.dumps(driver))
            self.legacy.chmod(0o600)
        self.scope.write_text(json.dumps(dict(binding, version=1, worktree=checkout, parent=None,
            driver_journal=str(self.legacy) if self.legacy.exists() else None, native_journal=None,
            journal=str(self.journal), sources=[source])))
        self.scope.chmod(0o600)
        binaries = self.folder / "bin"
        binaries.mkdir(mode=0o700)
        (binaries / "git").symlink_to(shutil.which("git"))
        client = binaries / "codex"
        client.write_text("""#!/bin/sh
if [ "$1 $2" = "login status" ]; then exit 0; fi
[ "$1" = exec ] || exit 2
echo exec >> "$0.calls"
while [ "$#" -gt 0 ]; do
    if [ "$1" = "-o" ]; then
        shift
        echo 'VERDICT: APPROVE' > "$1" || exit 2
    fi
    shift
done
echo '{"type":"thread.started","thread_id":"fixture"}'
echo '{"type":"turn.completed","usage":{"input_tokens":11,"cached_input_tokens":3,"output_tokens":7,"reasoning_output_tokens":2}}'
""")
        client.chmod(0o700)
        self.env = dict(environment(self.folder), PATH=str(binaries))

    def helper(self, path, *, code=0):
        return command(path, "launch", "--repo", self.project, "--launch-scope", self.scope,
                       "--attempt", "helper", "--", "codex", "exec", "--ephemeral", "--json", "fixture",
                       env=self.env, code=code)

    def observation(self):
        require(self.journal.stat().st_mode & 0o077 == 0, "launch journal is not private")
        observed((self.folder / "bin/codex.calls").read_text(), "exec\n")
        attempt, = json.loads(self.journal.read_bytes())["attempts"]
        row, = attempt["observations"]
        observed(row["run"], attempt["id"])
        return [attempt["source"], attempt["status"], row["role"], row["tokens"]["fresh_input"],
                row["tokens"]["cache_read"], row["tokens"]["output"], row["tokens"]["reasoning_output"]]


def parity_asset(root, name, value):
    data = json.dumps(value).encode("utf-8")
    (root / name).write_bytes(data)
    return dict(path=name, sha256=digest(data))


def repair_cases(path, root, pack):
    """Observe the prerequisite CLI under two populations and two editions of its rule."""
    original = pack.read_bytes()
    (root / pack.name).write_bytes(original)
    source = json.loads(original)
    edge = next(rule for rule in source["rules"] if rule["id"] == "prerequisite_supported")
    models = [dict(path=pack.name, sha256=digest(original))]
    edge["consequent"] = {"absence": edge["antecedent"][0]}
    models.append(parity_asset(root, "changed-pack.json", source))
    # Keep the installed tree immutable while substituting the rule read by the same command.
    copy = root / "components/scripts" / path.name
    copy.parent.mkdir(parents=True)
    shutil.copyfile(path, copy)
    alternate = copy.parents[1] / "references" / pack.name
    alternate.parent.mkdir()
    shutil.copyfile(root / models[1]["path"], alternate)
    inputs = [parity_asset(root, kind + ".json", dict(facts=edge["examples"][kind])) for kind in ("passes", "fails")]
    cases = {}
    for label, i, m, code in (("original", 0, 0, 0), ("changed_input", 1, 0, 1), ("changed_model", 0, 1, 1)):
        inp, model = inputs[i], models[m]
        stdout, _ = command(copy if m else path, "--root", root, "check", "--prerequisites",
                            root / inp["path"], "--format", "json", code=code)
        report = json.loads(stdout)
        observed([r["rule"] for r in report["results"]], ["prerequisite_supported"] if code else [])
        record = dict(decision="edge", challenge=label, input=inp["sha256"], model=model["sha256"],
                      result=dict(exit=code, output=report["ok"]))
        cases[label] = dict(input=inp, model=model, expected=dict(exit=code, output=(code == 0)),
                            replay=parity_asset(root, label + ".json", record))
    return cases


def repair_probe(path, root, pack):
    cases = repair_cases(path, root, pack)
    selection = dict(id="edge", invariant="A prerequisite needs model support.", owner="edge rule",
                     reuse=dict(choice="reuse", component="prerequisite_supported", evidence=cases["original"]["model"]))
    denied = {}
    for bypass in (None, "changed_input", "changed_model"):
        trial = dict(cases)
        if bypass:
            row = json.loads((root / cases[bypass]["replay"]["path"]).read_bytes())
            row["result"] = json.loads((root / cases["original"]["replay"]["path"]).read_bytes())["result"]
            trial[bypass] = dict(cases[bypass], replay=parity_asset(root, "bypass.json", row))
        selection["observations"] = parity_asset(root, "cases.json", dict(decision="edge", cases=trial))
        parity_asset(root, "repair.json", dict(version=1, decisions=[selection]))
        stdout, _ = command(path, "--root", root, "check", "--repair-evidence", "repair.json", "--format", "json",
                            code=int(bool(bypass)))
        report = json.loads(stdout)
        observed(report["ok"], bypass is None)
        if bypass:
            for finding in report["results"]:
                observed([finding["decision"], finding["binding"]["$decision"]], ["edge", "edge"])
            denied[bypass] = sorted(r["rule"] for r in report["results"])
            observed(denied[bypass], ["repair_agrees_" + bypass, "repair_varies_" + bypass])
        else:
            observed(report["results"], [])
            accepted = report["bindings"]
    return accepted, denied


def repair_brief_probe(tool, root):
    """Read both deliverable brief forms without running a reviewer or fetching a PR."""
    duties = ("GND-first. Name the decision owner", "MVP-first. Identify the first real input",
              "Structured inputs. Follow the existing reader", "General repairs. State the failed invariant",
              "Reuse first. Name the existing component", "Executable evidence. Record independent expected",
              "try a changed model with the original input fixed", "affected change in the existing ledger")
    with_check, without_check = [], []
    for subject in ("phase", "pr", "spec", "plan", "close"):
        brief = dict(subject=subject, question="Does the repair hold?", claims=[], pr=None, base=None, head="HEAD",
                     dirty=False, notes=[], deleted=[], left_out=[], files=[])
        rendered = tool["brief_text"](root, root / "round", brief)
        packet = json.loads(tool["review_packet"](root, brief))
        expected = subject in ("phase", "pr")
        for content in (rendered, packet["standing_check"]):
            words = " ".join(content.split())
            observed([duty in words for duty in duties], [expected] * len(duties))
        observed(packet["question"], brief["question"])
        (with_check if packet["standing_check"] else without_check).append(subject)
    return with_check, without_check


class _MeasuredProbe(_RoadmapProbe):
    def __init__(self):
        super().__init__(None)
        self.outcomes = []

    def qualification_status(self, outcome, reason):
        self.outcomes.append([outcome, reason])

    def work(self, unit, stage):
        return dict(milestone="roadmap.02.1", phase="phase-02", purpose="implementation",
                    prompt="Exercise supervised completion.", files=[], reviews=0)

    def stage(self, stage, unit, proof=None):
        if stage == "attest":
            require(set(proof) == {"journal", "session", "completed"}, "missing measured proof")
        else:
            require(proof is None, "unexpected proof")
        return super().stage(stage, unit)

    preview_work = work


# Separate offline peer for the installed observer. It never imports the project.
MEASURED_SERVER = """
from datetime import datetime, timezone
import uuid, time

config = json.loads(Path(__file__).with_name("request.json").read_bytes())
repo = str(Path.cwd())
session, turn = str(uuid.uuid4()), str(uuid.uuid4())
trace = Path(config["trace_root"]) / ("rollout-2026-12-13T08-30-00-" + session + ".jsonl")

def send(**values):
    print(json.dumps(values), flush=True)

def append(kind, payload):
    with trace.open("a") as stream:
        print(json.dumps(dict(timestamp=datetime.now(timezone.utc).isoformat(),
                              type=kind, payload=payload)), file=stream)

for line in sys.stdin:
    message = json.loads(line)
    if "id" not in message:
        continue
    method = message["method"]
    if method == "initialize":
        result = dict(userAgent="offline")
    elif method == "account/read":
        result = dict(userId="fixture", account=dict(type="chatgpt", email="user@example.invalid", planType="pro"),
                      workspaceRouting=dict(chatgptAccountId=config["workspace"], backendOrigin="https://example.invalid",
                                            accountRoutingOverride="NO_CONSTRAINT"))
    elif method == "experimentalFeature/list":
        result = dict(data=[dict(name=k, enabled=False) for k in ("hooks", "apps", "plugins")], nextCursor=None)
    elif method == "mcpServerStatus/list":
        result = dict(data=[], nextCursor=None)
    elif method == "thread/start":
        editing = bool(message["params"]["dynamicTools"])
        append("session_meta", dict(id=session, cwd=repo, cli_version="0.179.0", model_provider="openai"))
        result = dict(cwd=repo, thread=dict(id=session, cwd=repo, path=str(trace), cliVersion="0.179.0"),
                      sandbox=dict(type="readOnly", networkAccess=False), approvalPolicy="never",
                      model=config["model"], modelProvider="openai")
    elif method == "turn/start":
        with Path(__file__).with_name("turns").open("a") as log:
            print(turn, file=log)
        start = dict(id=turn, status="inProgress", items=[])
        send(id=message["id"], result=dict(turn=start))
        send(method="turn/started", params=dict(threadId=session, turn=start))
        journal = Path(config["state"]) / ("implementation.json" if editing else "qualification.json")
        for _ in range(1000):
            if any(r["status"] == "open" for r in json.loads(journal.read_bytes())["runs"]):
                break
            time.sleep(0.01)
        append("token_usage_record", dict(thread_id=session, turn_id=turn, root_turn_id=turn, response_id=turn,
               model=config["model"], usage=dict(input_tokens=9, cached_input_tokens=0, output_tokens=1,
               cache_write_input_tokens=0, reasoning_output_tokens=0)))
        send(method="turn/completed", params=dict(threadId=session, turn=dict(start, status="completed")))
        continue
    else:
        raise AssertionError(method)
    send(id=message["id"], result=result)
"""


class Probes:
    """One isolated interpreter and Git fixture per installed probe batch.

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

    def roadmap(self, path):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            project = project_at(base)
            env = environment(base)
            route = dict(version=1, workflow="milestone", providers={"codex": self.plugin.name},
                         delivery={"codex": "plugin", "claude": "disabled"})
            (project / CONFIG).write_text(json.dumps(route))
            planning = project / ".planning"
            notes = planning / "milestones/catalog/notes"
            notes.mkdir(parents=True)
            (notes / "catalog-plan.md").write_text("# Catalog\n\n### Phase 1 · Build catalog\n")
            roadmaps = planning / "roadmaps"
            roadmaps.mkdir()
            milestone = dict(slug="catalog", ref="refs/heads/topic/catalog", base={"ref": "refs/heads/main"},
                             writes={"phase-1": ["catalog/"], "close": ["catalog/"]})
            manifest = dict(version=1, milestones=[milestone], outputs=[], inputs=[])
            (roadmaps / "draft.json").write_text(json.dumps(manifest))
            unknown = dict(to="catalog", phase="phase-1", output="ghost", mode="base")
            (roadmaps / "broken.json").write_text(json.dumps(dict(manifest, inputs=[unknown])))
            invoke(project, "git", "add", ".", env=env)
            invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                   "commit", "-qm", "Draft catalog", env=env)
            invoke(project, "git", "branch", "topic/catalog", env=env)
            cli = [self.plugin / "bin/dvt-python", "-I", "-B", path]
            before = _snapshot(base)
            out, err = invoke(project, *cli, "draft", "preview", "--harness", "codex", env=env)
            observed(out, "preview draft live=unavailable free=? authority=unchecked\n"
                     "catalog selected current=phase-1 last=- worker=? phases=wait verified=- "
                     "waits=1:verify,1:live next=verify-decision\n")
            observed(err, "")
            require(_snapshot(base) == before, "roadmap preview changed the fixture")
            out, err = invoke(project, *cli, "broken", "--harness", "codex", env=env, code=2)
            observed((out, err), ("", "error unknown-output ghost\n"))
            require(_snapshot(base) == before, "roadmap refusal changed the fixture")
            out, err = invoke(project, *cli, "draft", "run", "--workers", "1", "--harness", "codex",
                              env=env, code=2, reason="supervisor")
            observed((out, err), ("", "error supply a trusted roadmap supervisor\n"))
            require(_snapshot(base) == before, "standalone run changed the fixture")
        success, _ = self.close_cases(path.parent)["worker"]
        phase_preview, phase_refusal = preview_numbered_phases(self.plugin)
        return [["draft-wait", success, phase_preview], ["unknown-output", "missing-supervisor", phase_refusal]]

    def dispatch(self, path):
        return self.close_cases(path.parent)["dispatch"]

    def worker(self, path):
        return self.close_cases(path.parent)["worker"]

    def close_cases(self, scripts):
        """Observe the same installed transition once for its coordinator and worker."""
        if hasattr(self, "_close_results"):
            return self._close_results
        with tempfile.TemporaryDirectory() as temp:
            project = project_at(Path(temp).resolve())
            host = CloseFixture.seed(project, self.plugin)
            host.worker_path = scripts / "worker.py"
            grant = host.run_grant()
            common = project / ".git"
            prefix = host.data["phase"]
            with chdir(project):
                dispatch = runpy.run_path(str(scripts / "dispatch.py"))["run"]
                before = _snapshot(project.parent)
                observed(dispatch(project, "catalog", selected=["catalog"], workers=2, harness="codex",
                                  supervisor=host), (0, "wait run authority\n"))
                require(_snapshot(project.parent) == before, "changed run grant had effects")
                main = runpy.run_path(str(scripts / "roadmap.py"))["main"]
                args = ["catalog", "run", "--workers", "1", "--select", "catalog", "--harness", "codex"]
                for denied in (True, False):
                    host.deny_close = denied
                    before = _snapshot(host.root)
                    with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                        observed(main(args, supervisor=host), 0)
                    state = "close wait close-reconciliation verified=- next=check-authority" if denied else (
                        "completed verified=- next=none")
                    observed((out.getvalue(), err.getvalue()), ("catalog " + state + "\n", ""))
                    book = json.loads((common / "dvt-roadmap-reservations.json").read_bytes())
                    observed((host.slot, book["owners"]), (None, {}))
                    if denied:
                        observed(book["accepted"], {})
                        observed(close_git(host.root, "rev-parse", "HEAD"), prefix["revision"])
                        require(_snapshot(host.root) == before, "denied close changed the worker checkout")

                rev = host.close_pin["revision"]
                observed(close_git(project, "rev-parse", rev + "^"), prefix["revision"])
                changed = close_git(project, "diff", "--name-only", prefix["revision"], rev).splitlines()
                observed(sorted(changed), sorted([host.close_path, host.inputs_path]))
                observed(set(book["accepted"]), set(changed))
                raw = subprocess.check_output(["git", "show", rev + ":" + host.inputs_path], cwd=project)
                observed(json.loads(raw), dict(base=grant["project"], project=grant["project"], slug="catalog",
                         unit="close", links=[], predecessor=prefix, plan_sha256=host.binding("catalog")["plan_sha256"]))
                record = close_git(project, "show", rev + ":" + host.close_path)
                marker = "dvt-roadmap-record "
                markers = [line.removeprefix(marker) for line in record.splitlines() if line.startswith(marker)]
                observed(len(markers), 1)
                observed(json.loads(markers[0]), dict(inputs=dict(path=host.inputs_path, sha256=digest(raw)),
                                                      outputs={}))
        self._close_results = dict(dispatch=["released-after-stop", "run-authority-wait"],
                                   worker=["verified-worker-close", "close-reconciliation-wait"])
        return self._close_results

    def dvt_python(self, path):
        env = dict(os.environ)
        env.pop("PYTHONDONTWRITEBYTECODE", None)
        program = """import subprocess, sys
child = subprocess.check_output([sys.executable, "-c", "import sys; print(sys.dont_write_bytecode)"])
if not sys.dont_write_bytecode or child.strip() != b"True":
    sys.exit("launcher allowed bytecode")
print(sys.argv[1])
"""
        args = ["-I", "-S", "-c", program, "one argument"]
        out, _ = invoke(self.root, path, *args, env=env)
        _, err = invoke(self.root, path, *args, code=2, env=dict(env, DVT_PYTHON="missing-interpreter"),
                        reason="Set DVT_PYTHON")
        return observed(out, "one argument\n"), err

    def setup(self, path):
        args = ["--project", ".", "--harness", "codex"]
        before = _snapshot(self.root)
        output, warning = command(path, "resolve", *args)
        observed(warning, "docs/components/COMPONENTS.md: missing_catalog. Run components Build and verify, then retry search\n")
        observed(_snapshot(self.root) == before, True)
        default = output.strip()
        expected = "phase" if self.plugin.name == "dvtp" else "milestone"
        observed(default, expected)
        other = "milestone" if default == "phase" else "phase"
        explicit = command(path, "resolve", *args, "--requested", other)[0].strip()
        _, err = command(path, "inspect", *args, "--phase", "1", code=1, reason="roadmap routing is not enabled")
        try:
            positive, refusal = self.startup(path)
        except Exception as exc:
            raise ValueError(f"startup {self.plugin.name}/phase/codex: {exc}") from exc
        selected, denied = self.adoption_deliveries()
        return [sorted([default, observed(explicit, other)]), positive, selected], [err.strip(), refusal, denied]

    def adoption_deliveries(self):
        selected, denied = {}, {}
        scripts = self.plugin / "skills/process-phase/scripts"
        with tempfile.TemporaryDirectory() as tmp:
            project = project_at(Path(tmp))
            invoke(project, "git", "add", ".devtools/project.md")
            invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                   "commit", "-qm", "Before selection")
            with chdir(project):
                for delivery in ("plugin", "sync"):
                    folder = scripts
                    if delivery == "sync":
                        folder = project / ".agents/skills/process-phase/scripts"
                        folder.mkdir(parents=True)
                        for name in ("phase_tool.py", "milestone_state.py"):
                            shutil.copy2(scripts / name, folder / name)
                    for workflow in ENTRIES:
                        route = dict(version=1, workflow=workflow, delivery=dict(codex=delivery, claude="disabled"))
                        if delivery == "plugin":
                            route["providers"] = {"codex": self.plugin.name}
                        (project / CONFIG).write_text(json.dumps(route))
                        cell = f"{workflow}/{delivery}"
                        selected[cell], denied[cell] = self.adoption_case(project, folder / "phase_tool.py", workflow)
        return selected, denied

    @staticmethod
    def adoption_case(project, reader, workflow):
        mode = "incremental" if workflow == "milestone" else "native"
        contents = json.dumps(dict(version=1, mode=mode)) + "\n"
        setting = ".devtools/gnd-adoption.json"
        (project / setting).unlink(missing_ok=True)
        default = json.loads(command(reader, "adoption", "--format", "json")[0])["data"]
        observed(default["mode"], "incremental")
        (project / setting).write_text(contents)
        if workflow == "milestone":
            selector = ["--milestone", "sample"]
            plan = project / ".planning/milestones/sample/notes/sample-plan.md"
        else:
            selector = ["--phase", "01"]
            plan = project / ".planning/phases/01-list/01-CONTEXT.md"
        plan.parent.mkdir(parents=True, exist_ok=True)
        plan.write_text('dvt-prerequisites {"version":1,"outcome":"list","edges":[]}\n')
        before = _snapshot(project)
        args = ("adoption", "--format", "json")
        preview = json.loads(command(reader, *args, "--preview", "legacy")[0])["data"]
        observed(preview["source"], setting)
        observed(preview["rollback"], dict(action="restore", contents=contents))
        observed(json.loads(preview["preview"]["contents"]), dict(version=1, mode="legacy"))
        require("route" not in preview, "preview offered an unrequested application")
        denial = json.loads(command(reader, *args, *selector, "--permit", "first", code=1)[0])["error"]
        require(f"expected dvt-prerequisites with {mode} adoption" in denial["message"], "wrong adoption refusal")
        require(_snapshot(project) == before, "adoption inspection changed the project")
        return observed(preview["mode"], mode), observed(denial["code"], "BAD_ADOPTION")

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
            # The observer is off here, so the view carries no routing observer (issue 246, F8).
            definitions = [dict({k: v for k, v in hooks.items() if k != "PostToolUse"},
                                Stop=[{"hooks": [producer, producer]}])]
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

    def _delegated_child(self, path, folder):
        """Send one trusted Claude child stop using only private synthetic inputs."""
        driver = folder / "driver.json"
        scope = folder / "scope.json"
        journal = folder / "delegated" / "journal.json"
        traces = folder / "traces"
        journal.parent.mkdir(mode=0o700)
        traces.mkdir(mode=0o700)
        trace = traces / "parent/subagents/agent-child.jsonl"
        trace.parent.mkdir(parents=True, mode=0o700)
        at = "2026-01-01T12:00:00+00:00"
        worktree = digest(os.fsencode(self.root))
        binding = dict(project=digest(os.fsencode(self.root / ".git")), milestone="fixture",
                       phase="phase-1", activation=at)
        driver.write_text(json.dumps(dict(version=1, runs=[], worktrees={
            worktree: dict(binding, role="implementation")})))
        scope.write_text(json.dumps(dict(binding, version=1, worktree=worktree, harness="claude",
                                         parent="parent", root=str(traces), journal=str(journal),
                                         driver_journal=str(driver))))
        usage = dict(input_tokens=8, cache_read_input_tokens=3, cache_creation_input_tokens=2)
        trace.write_text(json.dumps(dict(type="assistant", cwd=str(self.root), timestamp=at,
                                         sessionId="child", requestId="request", version="2.1.334",
                                         message=dict(id="message", model="claude-opus-4-8", usage=usage))) + "\n")
        for source in (driver, scope, trace):
            source.chmod(0o600)
        args = ["delegate", "--repo", self.root, "--journal", journal, "--scope", scope, "--trace-root", traces]
        event = dict(event="stop", at=at, attempt="child", parent="parent", trace=str(trace))
        before = _snapshot(folder)
        observed(command(path, *args, stdin=json.dumps(event)), ("", ""))
        after = _snapshot(folder)
        for output in (journal, journal.with_suffix(".json.lock")):
            mode, _ = after.pop(output.relative_to(folder))
            require(mode & 0o077 == 0, "delegated output is not private")
        require(after == before, "delegate changed its private inputs")
        return journal, args, event

    def _launch_accounting(self, path, private):
        launch = _LaunchFixture(self.root, private, "codex-exec")
        launch.helper(path.with_name("usage_capture.py"))
        snapshot = private / "launch-snapshot.json"
        args = ["import", "--repo", self.root, "--start", "2000-01-01", "--end", "9999-12-31"]
        before = _snapshot(private)
        out, _ = command(path, *args, "--launch-journal", launch.journal, "--snapshot", snapshot)
        report = json.loads(out)
        after = _snapshot(private)
        mode, raw = after.pop(snapshot.relative_to(private))
        require(mode & 0o077 == 0 and after == before, "launch import changed inputs or permissions")
        checksum = digest(raw)
        observed(report["snapshot_sha256"], checksum)
        attempt, = json.loads(raw)["launch_attempts"]
        require("launch_attempts" not in report, "public report exposed private attempts")
        source, = report["coverage"]["launches"]
        totals = report["totals"]
        effect = [report["schema_version"], source["source"], source["attempts"], source["measured"],
                  attempt["status"], totals["inclusive_input"]["known"], totals["fresh_input"]["known"],
                  totals["cache_read"]["known"], totals["output"]["known"], totals["reasoning_output"]["known"]]

        moved = launch.journal.with_name("moved.json")
        launch.journal.rename(moved)
        before = _snapshot(private)
        replay, _ = command(path, "report", "--snapshot", snapshot, "--sha256", checksum)
        observed(json.loads(replay), report)
        _, denial = command(path, *args, "--launch-journal", moved, "--snapshot", private / "denied.json",
                            code=1, reason="invalid delegated import")
        require(_snapshot(private) == before, "replay or refused launch import changed private state")
        return effect, denial.strip()

    def usage_accounting(self, path):
        accounting = load(path)
        parse = accounting["codex_observation"]
        usage = dict(input_tokens=11, cached_input_tokens=3, output_tokens=7, reasoning_output_tokens=2)
        args = [dict(response_id="example", usage=usage), dict(cli_version="1.0.0", model_provider="openai"), {}]
        values = parse(*args)[-1]
        usage["cached_input_tokens"] = 12
        refused("invalid inclusive usage", parse, *args)
        with tempfile.TemporaryDirectory(dir=self.root.parent) as folder:
            snapshot = Path(folder) / "snapshot.json"
            out, _ = command(path, "import", "--start", "2026-01-01", "--end", "2026-01-02",
                             "--snapshot", snapshot, "--codex-root", folder)
            fixture = json.loads(snapshot.read_bytes())
            observed(fixture["observations"], [])
            replay = ["report", "--rollups", "--snapshot", snapshot]
            empty = json.loads(command(path, *replay, "--sha256", json.loads(out)["snapshot_sha256"])[0])["rollups"]
            fields = ("coverage", "driver", "phase_total", "driver_observations", "observed_helpers", "observed_input")
            observed([empty["project"][key] for key in fields], ["unavailable", "unverified", None, 0, 0, 0])
            observed(empty["phases"], [])

            for label, amounts in (("first", (8, 2, None, 0, None)), ("second", (16, 3, 1, 0, None))):
                row = accounting["normalized"]("claude", (label, label, None, "unknown", None, amounts),
                                               "2026-01-01T12:00:00Z", "explicit_binding")
                fixture["observations"].append(dict(row, role="review", run=row["id"], scope="phase",
                                                    milestone="fixture", phase="phase-3"))
            raw = accounting["serialize"](fixture)
            snapshot.write_bytes(raw)
            phase, = json.loads(command(path, *replay, "--sha256", digest(raw))[0])["rollups"]["phases"]
            observed([phase[key] for key in fields], ["partial", "unverified", None, 0, 2, 30])
            observed(phase["tokens"]["cache_write"], {"known": 1, "unknown_rows": 1})
            before = _snapshot(Path(folder))
            _, err = command(path, "report", "--snapshot", snapshot, "--sha256", "0" * 64,
                             code=1, reason="invalid private snapshot or digest")
            require(_snapshot(Path(folder)) == before, "digest refusal changed snapshot")
            private = Path(folder)
            journal, _, _ = self._delegated_child(path.with_name("usage_capture.py"), private)
            native = private / "native.json"
            window = ["import", "--repo", self.root, "--start", "2026-01-01", "--end", "2026-01-02",
                      "--delegated-journal", journal]
            before = _snapshot(private)
            imported, diagnostic = command(path, *window, "--snapshot", native)
            observed(diagnostic, "")
            report = json.loads(imported)
            checksum = digest(native.read_bytes())
            observed(report["snapshot_sha256"], checksum)
            after = _snapshot(private)
            mode, _ = after.pop(native.relative_to(private))
            require(mode & 0o077 == 0 and after == before, "delegated import changed private inputs or permissions")
            other_driver = private / "other-driver.json"
            shutil.copyfile(private / "driver.json", other_driver)
            other_driver.chmod(0o600)
            before = _snapshot(private)
            replay, diagnostic = command(path, "report", "--snapshot", native, "--sha256", checksum, "--rollups")
            observed(diagnostic, "")
            replayed = json.loads(replay)
            phase, = replayed.pop("rollups")["phases"]
            observed(replayed, report)
            effect = dict(version=report["schema_version"], coverage=report["coverage"]["phases"],
                          observations=phase["observations"], roles=[r["role"] for r in phase["by_role_model"]],
                          tokens=phase["tokens"])
            denial = command(path, *window, "--snapshot", private / "refused.json", "--journal", other_driver,
                             code=1, reason="invalid delegated import or private destination")
            require(_snapshot(private) == before, "replay or refused delegated import changed private state")
            launched, refused_launch = self._launch_accounting(path, private)
            positive = [values, json.loads(out)["coverage"]["observations"], effect, launched]
            return positive, [err.strip(), denial, refused_launch]

    def _capture_checkout(self, path, journal, sibling, binding, harness):
        key = digest(os.fsencode(self.root))
        worktrees = {key: binding, digest(os.fsencode(sibling)): binding}
        run = dict(binding, id=f"{harness}-local", status="open", worktree=key, harness=harness,
                   turn=digest(f"{harness}:entry".encode()), session=digest(f"{harness}:fixture".encode()), observations=[])
        journal.write_text(json.dumps(dict(version=1, worktrees=worktrees, runs=[run])))
        before = _snapshot(journal.parent)
        args = ["check", "--journal", journal, "--milestone", "fixture", "--phase", "phase-1",
                "--harness", harness, "--session", "fixture"]
        local = command(path, *args, env=dict(os.environ, DVT_CURRENT_TURN="entry"))
        foreign = command(path, *args, "--repo", sibling, code=1)
        listing = command(path, *args, "--repo", sibling, "--runs")
        require(_snapshot(journal.parent) == before, "checkout check changed the synthetic fixture")
        return dict(local=local, foreign=foreign, listing=listing)

    def codex_hooks(self, path):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp).resolve()
            project = project_at(home)
            env = environment(home)
            provider = self.plugin.name
            codex = home / ".codex"
            market = codex / ".tmp/marketplaces/dvt"
            package = market / "plugins" / provider
            source = "https://github.com/vasiloglou/dev-tools.git"
            manifest = Path(".claude-plugin/plugin.json")
            script = path.relative_to(self.plugin)
            for name in (manifest, script, script.with_name("usage_capture.py"),
                         script.with_name("usage_accounting.py")):
                (package / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(self.plugin / name, package / name)
            version = json.loads((package / manifest).read_bytes())["version"]
            cache = shutil.copytree(package, codex / "plugins/cache/dvt" / provider / version)
            invoke(market, "git", "init", "-q", "--template=", env=env)
            invoke(market, "git", "remote", "add", "origin", source, env=env)
            invoke(market, "git", "add", "plugins", env=env)
            invoke(market, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                   "commit", "-qm", "Plugin", env=env)
            rev = invoke(market, "git", "rev-parse", "HEAD", env=env)[0].strip()
            (market / ".codex-marketplace-install.json").write_text(json.dumps(
                dict(source_type="git", source=source, revision=rev)))
            (codex / "config.toml").write_text(
                f'[marketplaces.dvt]\nsource_type="git"\nsource="{source}"\n'
                f'[plugins."{provider}@dvt"]\nenabled=true\n')
            traces = codex / "sessions"
            traces.mkdir()
            args = ["--project", project, "--journal", home / "private/journal", "--trace-root", traces]
            preview = json.loads(command(cache / script, "preview", *args, env=env)[0])
            approve = ["apply", *args, "--approve", preview["token"]]
            _, err = command(cache / script, *approve, env=env, code=1)
            settings = project / ".codex/hooks.json"
            require(not settings.exists(), "unconfirmed hook setup changed the checkout")
            command(cache / script, *approve, "--confirm-sources", env=env)
            hooks = json.loads(settings.read_bytes())["hooks"]
            pair = [hooks[event][0]["hooks"][0]["command"] for event in ("UserPromptSubmit", "Stop")]
            observed(pair, [preview["command"]] * 2)
            require(str(cache) not in pair[0] and f"codex-hooks/{provider}/" in pair[0],
                    "expected a stable provider launcher")
            return len(pair), err.strip()

    def measured_controller(self, tool, route, cli):
        base = cli.parent
        trace = base / "traces-264"
        trace.mkdir(mode=0o700)
        selected = dict(provider=self.plugin.name, scope="roadmap", harness="codex", milestone=None,
                        phases=["02.1"], phase="02.1",
                        verification=dict(native=True, capture=True, review=False, refactoring=False))
        route = dict(route, trace_root=str(trace), producer="controller", executable=str(cli), reviews=0,
                     version="0.179.0", model="gpt-6.2-astra", timeout=25)
        proof = []
        for i, (workspace, turns) in enumerate((("a", 2), ("a", 1), ("b", 1))):
            state = base / f"ledger-{i}"
            state.mkdir(mode=0o700)
            route.update(state=str(state), max_turns=turns)
            (base / "request.json").write_text(json.dumps(dict(route, workspace=workspace)))
            host = _MeasuredProbe()
            with patch.dict(tool["advance"].__globals__, qualification_root=lambda: base / "qualifications"):
                if i < 2:
                    observed(tool["advance"](route, selected, host), {"status": "completed"})
                else:
                    refused("capacity", tool["advance"], route, selected, host, error=tool["Blocked"])
                    observed(host.stages, [])
            rows = json.loads((state / "controller.json").read_bytes())["attempts"]
            proof.append([host.outcomes, [r["status"] for r in rows]])
        observed(len((base / "turns").read_text().splitlines()), 3)
        return proof

    def usage_controller(self, path):
        args = ["inspect", "--repo", str(self.root), "--client"]
        before = self.worktree()
        out, _ = command(path, *args, "codex")
        _, err = command(path, *args, "claude", code=1, reason="Select the supported Codex client.")
        # The frozen no-turn export is copied beside the worker, outside both installations.
        fixture = Path(__file__).with_name("protocol.json")
        cli = fixture.with_name("probe-codex")
        cli.write_text(f"""#!{sys.executable} -I
import json, sys
from pathlib import Path
if sys.argv[1:] == ["--version"]:
    print("codex-cli 0.179.0")
elif sys.argv[-2:] == ["app-server", "--stdio"]:
    exec({MEASURED_SERVER!r})
else:
    assert sys.argv[1:] == ["app-server","generate-json-schema","--experimental","--out","schema"]
    for name, doc in json.loads(Path({str(fixture)!r}).read_bytes())["documents"].items():
        target = Path("schema") / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(doc))
""")
        cli.chmod(0o700)
        selected_cli = [*args, "codex", "--executable", str(cli)]
        checked, _ = command(path, *selected_cli)
        tool = load(path)
        route = dict(repo=str(self.root), branch=invoke(self.root, "git", "branch", "--show-current")[0].strip())
        measured = self.measured_controller(tool, route, cli)
        data = json.loads(fixture.read_bytes())
        docs = data["documents"]
        for params in (docs["ServerNotification.json"]["definitions"]["TurnCompletedNotification"],
                       docs["v2/TurnCompletedNotification.json"]):
            params["required"].remove("threadId")
        fixture.write_text(json.dumps(data))
        _, unsupported = command(path, *selected_cli, code=1, reason="Unsupported Codex turn event format.")
        require(self.worktree() == before, "controller inspect changed the checkout")
        walks = {}
        for harness in CLIENTS:
            selected = dict(provider=self.plugin.name, scope="roadmap", harness=harness, milestone=None,
                            phases=["02.1"], phase="02.1", verification=dict.fromkeys(
                                ("native", "capture", "review", "refactoring"), False))
            host = _RoadmapProbe(None)
            observed(tool["advance"](route, selected, host), {"status": "completed"})
            observed(tool["advance"](route, selected, host), {"status": "completed"})
            stages = ["prepare", "ready", "ordinary", "gates", "regression", "local-close"]
            positive = observed(host.stages, stages)
            host = _RoadmapProbe("local-close")
            refused("local-close", tool["advance"], route, selected, host, error=tool["Blocked"])
            revoked = observed(host.stages, stages[:-1])
            host = _RoadmapProbe(None)
            opposite = "dvtm" if self.plugin.name == "dvtp" else "dvtp"
            refused("admission", tool["advance"], route, selected | {"provider": opposite}, host,
                    error=tool["Blocked"])
            walks[harness] = [positive, revoked, observed([host.decisions, host.stages], [[], []])]
        require(self.worktree() == before, "progress probe changed the checkout")
        return [out.strip(), checked.strip(), walks, measured[:2]], [err.strip(), unsupported.strip(), measured[2]]

    def _launch_capture(self, path, private):
        launch = _LaunchFixture(self.root, private, "codex-exec")
        launch.helper(path)
        effect = launch.observation()
        before = _snapshot(launch.folder)
        _, denial = launch.helper(path, code=1)
        require(_snapshot(launch.folder) == before, "duplicate helper changed private state or dispatched")
        return effect, denial.strip()

    def _capture_probe(self, path, journal, elsewhere):
        """Send one synthetic probe to the armed checkout and one to another directory."""
        before, results = journal.read_bytes(), []
        for cwd, code in ((self.root, 0), (elsewhere, 1)):
            challenge = command(path, "probe", "--journal", journal, "--repo", self.root)[0].strip()
            event = dict(hook_event_name="UserPromptSubmit", cwd=str(cwd), session_id="fixture",
                         turn_id="probe", prompt=challenge)
            command(path, "hook", "--journal", journal, "--harness", "codex", stdin=json.dumps(event))
            results.append(invoke(self.root, sys.executable, "-B", path, "probe", "--result", "--journal", journal,
                                  "--repo", self.root, code=code)[0].strip())
        require(journal.read_bytes() == before, "probe changed synthetic journal")
        return results

    def usage_capture(self, path):
        # Read synthetic journal states. Never arm capture or invoke a hook.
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
            sibling = Path(folder) / "linked checkout"
            invoke(self.root, "git", "worktree", "add", "--quiet", "--detach", sibling)
            try:
                checks = {h: self._capture_checkout(path, journal, sibling, binding, h)
                          for h in ("claude", "codex")}
            finally:
                invoke(self.root, "git", "worktree", "remove", sibling)
            coverage = [actual["observations"], actual["tokens"]["fresh_input"]["known"]]
            private = Path(folder)
            probes = self._capture_probe(path, journal, private)
            delegated, route, event = self._delegated_child(path, private)
            state = json.loads(delegated.read_bytes())
            attempt, = state["attempts"]
            row, = attempt["observations"]
            effect = dict(version=state["version"], kind=state["kind"], status=attempt["status"],
                          phase=row["phase"], role=row["role"], tokens=row["tokens"])
            before = _snapshot(private)
            denial = command(path, *route, stdin=json.dumps(dict(event, role="implementation")),
                             code=1, reason="delegated event refused")
            require(_snapshot(private) == before, "refused delegated event changed private state")
            launched, refused_launch = self._launch_capture(path, private)
            return [coverage, checks, effect, launched, probes[0]], [err.strip(), denial, refused_launch, probes[1]]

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
            with tempfile.TemporaryDirectory() as tmp:
                home = Path(tmp).resolve()
                project = project_at(home)
                partial = shutil.copyfile(path, home / "check.py")
                args = ["--root", project, "--staged"]
                legacy = command(partial, *args)[0]
                require("regex review exited 0" in legacy, "legacy check skipped")
                (project / ".devtools/regex-review.json").write_text("{}")
                invoke(project, "git", "add", ".devtools/regex-review.json")
                unavailable = command(partial, *args, code=2)[0]
                require("regex review exited 2" in unavailable and "restore regex_review.py" in unavailable,
                        "missing required companion diagnostic")
                return [active, info, observed(legacy.splitlines()[1], "regex review unselected")], [
                    err.strip(), unavailable.split(": ", 2)[-1].split(" from ")[0]]
        finally:
            bad.unlink()

    def regex_review(self, path):
        """Run the installed checker against a candidate that would accept itself."""
        require(path.is_file(), "missing regex_review.py")
        checker = path.with_name("check.py")
        installer = path.with_name("install.py")
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp).resolve()
            project = project_at(home)
            source = project / "src/parser.py"
            inventory = project / "tests/test_patterns.py"
            policy = project / ".devtools/regex-review.json"
            source.parent.mkdir()
            inventory.parent.mkdir()
            header = "import re\ndef parse(s):\n    return "
            addition = header + r're.compile(r"\bexample\b")' + "\n"
            source.write_text(header + "s\n")
            inventory.write_text("expected = []\n")
            empty = dict(version=1, roots=["src"], inventory=["tests/test_patterns.py"], decisions=[])
            decision = dict(path="src/parser.py", symbol="parse", operation="compile",
                            pattern={"str": r"\bexample\b"}, flags={"int": 0}, max_count=1,
                            owner="Example", rationale="One flat token", review="EX-17")
            approved = json.dumps(dict(empty, decisions=[decision]))
            policy.write_text(json.dumps(empty))

            def git(*args):
                return invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                              *args)[0].strip()

            def bind():
                command(installer, "--root", project, "--bind-regex-target", "refs/heads/main")

            def check(code, *signals, replay=False):
                args = ("--range", "refs/heads/main..HEAD") if replay else ("--staged",)
                out, _ = command(checker, "--root", project, *args, code=code)
                require(out.count(f"regex review exited {code}") == 1, "missing regex verdict")
                if code == 0 and not replay:
                    require("occurrence" not in out, "unexpected clean finding")
                for signal in signals:
                    require(out.count(signal) == 1, f"missing or repeated {signal}")
                return [out[out.index(signal):out.index(signal) + len(signal)] for signal in signals]

            git("add", ".")
            git("commit", "-qm", "protected")
            git("switch", "-qc", "topic")
            bind()
            clean = check(0, "regex review exited 0")
            source.write_text(addition)
            inventory.write_text(r'expected = [("compile", r"\bexample\b")]' + "\n")
            git("add", ".")
            site = "src/parser.py:3:12 parse compile occurrence 1 of 1"
            notice = "tests/test_patterns.py"
            staged = check(1, site, notice)
            policy.write_text(approved)
            git("add", ".")
            check(1, site, notice)
            policy.unlink()
            substitute = project / ".devtools/commit-checks/scripts/check.py"
            substitute.parent.mkdir(parents=True)
            substitute.write_text("raise SystemExit(0)\n")
            git("add", "-A")
            check(1, site, notice)
            git("commit", "-qm", "candidate")
            check(1, site, notice, replay=True)
            git("restore", "--staged", "--worktree", "--source=main", "--", ".devtools/regex-review.json")
            git("commit", "-qam", "restore policy")
            git("switch", "-q", "main")
            git("commit", "--allow-empty", "-qm", "advance")
            git("switch", "-q", "topic")
            stale = "stale or mismatched regex target binding"
            refusal = check(2, stale)
            git("switch", "-q", "main")
            policy.write_text(approved)
            git("commit", "-qam", "owner decision")
            git("switch", "-q", "topic")
            bind()
            drift = "reconcile .devtools/regex-review.json"
            changed = check(2, drift, replay=True)
            git("merge", "-q", "--no-edit", "main")
            review = "covered by EX-17"
            covered = check(0, review, notice, replay=True)
            git("branch", "-f", "main", "HEAD")
            bind()
            source.write_text(addition * 2)
            git("add", ".")
            excess = "occurrence 2 of 2"
            duplicate = check(1, excess)

            workflow = (path.parents[1] / "references/components-check.yml").read_text()
            for script in (checker, path):
                pin = f'"{script.name}": "{digest(script.read_bytes())}"'
                require(workflow.count(pin) == 1, f"stale release pin for {script.name}")

            substitute.parents[1].rename(home / "candidate")
            command(installer, "--root", project, "--prepare-manual")
            git("config", "core.hooksPath", ".devtools/commit-checks/hooks")
            args = ["--root", project, "--phase-readiness", "--target", "refs/heads/main"]
            ready = json.loads(command(installer, *args)[0])
            require(ready["checker"]["verified"] and ready["checker"]["sha256"] == digest(checker.read_bytes())
                    and ready["checks"]["regex_review"]["selection"] == "protected"
                    and ready["checks"]["project_rules"]["result"] == "unknown", "missing dispatch evidence")
            substitute.write_text("raise SystemExit(0)\n")
            stale = json.loads(command(installer, *args, code=1)[0])
            require(not stale["checker"]["verified"] and stale["hook"]["fix"], "missing dispatch remedy")
            return ([*clean, *covered, ready["hook"]["state"]],
                    [staged[0], *refusal, *changed, *duplicate, stale["hook"]["state"]])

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

    @staticmethod
    def verify_catalog(reader, workflow, target, component=None, positive=None):
        """Generate the installed outputs and publish proof through the public reader."""
        command(reader, "--no-cache", "write")
        command(reader, "--no-cache", "--check", "--strict")
        case = dict(component=component, positive=positive, negative="rotate bitmap")
        args = ("workflow-check", "--workflow", workflow, "--target", target)
        out, err = command(reader, *args, "--verify-stdin", stdin=json.dumps(dict(version=1, cases=[case])))
        result = json.loads(out)
        observed([result["action"], result["cause"], err], ["Ready", "verified", ""])
        observed(command(reader, *args), (out, ""))
        return result

    def ontology_admission(self, path):
        tool = load(path)
        policy = dict(mode="required", owner="fixture", repository="sample", reason="case", sources=["src"])
        tool["validate_policy"](policy)
        refused("invalid repository path", tool["validate_policy"], dict(policy, sources=["../outside"]))
        args = ["status", "--kind", "phase", "--target"]
        result = json.loads(command(path, *args, "case")[0])
        with tempfile.TemporaryDirectory() as tmp:
            project = project_at(Path(tmp))
            policy = dict(format="devtools-ontology-policy/2", repository="fixture", owner="fixture",
                          mode="disabled", reason="Exercise catalog admission")
            (project / ".devtools/ontology-policy.json").write_text(json.dumps(policy))
            invoke(project, "git", "add", ".")
            invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                   "commit", "-qm", "Disabled ownership")
            with chdir(project):
                start = ("start", "--kind", "milestone", "--target", "demo")
                before = _snapshot(project)
                pending = json.loads(command(path, *start, code=3)[0])
                observed([pending["status"], pending["index"]["action"], pending["index"]["cause"]],
                         ["pending", "Build", "missing_catalog"])
                require("ownership" not in pending and before == _snapshot(project), "early admission")
                ready = self.verify_catalog(path.with_name("components_index.py"), "milestone", "demo")
                admitted = json.loads(command(path, *start)[0])
                observed([admitted["status"], admitted["ownership"]], ["admitted", "skipped"])
                (project / ready["catalog"]).with_name("verification.json").unlink()
                replay = json.loads(command(path, *start, code=3)[0])
                observed(replay["index"]["cause"], "missing_proof")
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
            legacy = [s.strip() for s in out.splitlines() if s.strip().startswith(("component ", "symbol "))]
            catalog.unlink()
            flags = ("--workflow", "milestone", "--target", "demo")
            query = ("search", *flags, "scale", "number")
            before = _snapshot(self.root)
            held, diagnostic = command(path, *query, code=3)
            request = json.loads(diagnostic)
            observed([held, request["action"], request["cause"], request["target"]], ["", "Build", "missing_catalog", "demo"])
            observed(command(path, "workflow-check", *flags, code=3), (diagnostic, ""))
            require(before == _snapshot(self.root), "held lookup changed files")
            catalog.write_text("### math.double\n- does: Double an input number.\n- verbs: scale number\n"
                               "- status: canonical\n- modules: src/sample.py\n")
            ready = self.verify_catalog(path, "milestone", "demo", "math.double", "scale number")
            first = next(line for line in command(path, *query)[0].splitlines() if line.startswith("component "))
            observed(first, "component math.double: Double an input number.")
            proof = catalog.with_name("verification.json")
            case, = json.loads(proof.read_bytes())["cases"]
            observed([case["observed_positive"], case["observed_negative"]], [["math.double"], []])
            before = _snapshot(self.root)
            bad = dict(version=1, cases=[dict(component="math.double", positive="scale number", negative="scale number")])
            rejected = json.loads(command(path, "workflow-check", *flags, "--verify-stdin", code=2,
                                          stdin=json.dumps(bad))[0])
            observed(rejected["cause"], "invalid_probes")
            require(before == _snapshot(self.root), "rejected probes changed evidence")
            settings.unlink()
            return [*legacy, ready["cause"], first], err.strip()

    @staticmethod
    def fixture_judge(root, settings):
        # Interpret the installed prerequisite and trial guards in the isolated parity environment.
        judge = root / "fixture_judge.py"
        judge.write_text("""import json, sys
from pathlib import Path

cmd, model, population, *flags = sys.argv[1:]
if cmd != "check" or flags != ["--rule-ids", "--allow-vacuous", "--guarded-diagnostics", "--format", "json"]:
    sys.exit("unexpected judge invocation")
facts = json.loads(Path(population).read_bytes())["facts"]

def bindings(atoms, bound):
    if not atoms:
        yield bound
        return
    atom, *rest = atoms
    for row in facts[atom["fact_type"]]:
        candidate = bound.copy()
        for key, term in atom["bind"].items():
            expected = candidate.setdefault(term, row[key]) if term.startswith("$") else term
            if row[key] != expected:
                break
        else:
            yield from bindings(rest, candidate)

def holds(clause, bound):
    (op, body), = clause.items()
    if op == "exists":
        filters = body.get("where", [])
        if body.keys() - {"atoms", "where"} or any(test["operator"] != ">=" for test in filters):
            sys.exit("unsupported fixture guard")
        return any(all(row[test["left"]] >= row[test["right"]] for test in filters)
                   for row in bindings(body["atoms"], bound))
    if op not in ("atom", "absence"):
        sys.exit("unsupported fixture guard")
    target = {key: bound.get(term, term) for key, term in body["bind"].items()}
    present = target in facts[body["fact_type"]]
    return present if op == "atom" else not present

verdicts = []
for rule in json.loads(Path(model).read_bytes())["constraints"]:
    rows = list(bindings(rule["antecedent"], {}))
    condition = rule["consequent"]
    missing = []
    for bound in rows:
        matches = [holds(clause, bound) for clause in condition.get("any_of", [condition])]
        if not any(matches):
            missing.append(bound)
    verdict = "pass" if rows else "vacuous"
    if missing:
        verdict = "fail"
    verdicts.append(dict(address="constraint:" + rule["id"], offending_facts=missing,
                         verdict=verdict, guarded_antecedent=dict(binding_count=len(rows))))
states = {row["verdict"] for row in verdicts}
code = 2 if "vacuous" in states else 0
if "fail" in states:
    code = 1
print(json.dumps(dict(schema_version=16, exit_code=code, verdicts=verdicts,
                      outcome={0: "accepted", 1: "violated", 2: "vacuous"}[code])))
sys.exit(code)
""")
        settings.write_text(json.dumps({"gnd_command": shlex.join([sys.executable, "-I", "-S", str(judge)])}))

    def prerequisite_probe(self, path):
        """Exercise the installed report consumer offline. The focused lane uses real GND."""
        pack = path.parents[1] / "references/phase-prerequisite-rules.json"
        rules = json.loads(pack.read_bytes())["rules"]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            settings = root / ".devtools/rules_check.settings.json"
            settings.parent.mkdir()
            population = root / "population.json"
            args = ("--root", root, "check", "--prerequisites", population, "--format", "json")
            self.fixture_judge(root, settings)
            accepted, refused = {}, {}
            for rule in rules:
                for kind, expected_exit, answers in (("passes", 0, accepted), ("fails", 1, refused)):
                    population.write_text(json.dumps({"facts": rule["examples"][kind]}))
                    output, _ = command(path, *args, code=expected_exit)
                    answers[rule["id"]] = json.loads(output)

            repair_ok, repair_denied = repair_probe(path, root, pack)

            # Replay a supported, nonempty population with an absent runtime.
            edge = next(rule for rule in rules if rule["id"] == "prerequisite_supported")
            population.write_text(json.dumps({"facts": edge["examples"]["passes"]}))
            settings.write_text(json.dumps({"gnd_command": shlex.quote(str(root / "missing-gnd"))}))
            output, _ = command(path, *args, code=1)
            refused["runtime_unavailable"] = json.loads(output)
            remedy = refused["runtime_unavailable"]["results"][0]["remedy"]
            require(tmp not in remedy and "missing-gnd" not in remedy,
                    "components.rules: missing runtime remedy exposed the configured command or temporary path")
            return accepted, refused, repair_ok, repair_denied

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
        require(len(seen) == 5 and all(seen.values()), "missing rule examples")
        malformed = examples({"examples": {"fails": {"fact": "invalid"}}})
        observed(malformed is None, True)
        _, err = command(path, "check", "--phase", "01", "--base", "HEAD", code=2, reason="leave out --base")
        accepted, denied, repair_ok, repair_denied = self.prerequisite_probe(path)
        return [seen, active, accepted, repair_ok], [err.strip().split(": ")[-1], denied, repair_denied]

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

    def objective_witness(self, path):
        run = load(path)["run_command"]
        target = dict(path="src/sample.py", entry="twice")

        def exercise(expression):
            source = f"import runpy\ntwice = runpy.run_path('src/sample.py')['twice']\nprint({expression})"
            command = shlex.join([sys.executable, "-c", source])
            return run(self.root, command, [target], timeout=10)

        real = exercise("twice(21)")
        fake = exercise("21 * 2")
        call, = real["calls"]
        require(call["start"] < call["finish"], "expected a completed call")
        return [real["output"].strip(), call["path"], call["entry"]], [fake["output"].strip(), len(fake["calls"])]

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
        with tempfile.TemporaryDirectory(dir=self.root.parent) as scratch:
            project = project_at(Path(scratch))
            shutil.copyfile(self.root / CONFIG, project / CONFIG)
            planning.rename(project / ".planning")
            with chdir(project):
                before = _snapshot(project)
                held = json.loads(command(path, "setup", "--format", "json", code=3)[0])
                request = held["data"]["index"]
                observed([held["error"]["code"], request["workflow"], request["target"], request["action"]],
                         ["INDEX_REQUIRED", "phase", "phase-roadmap", "Build"])
                require(before == _snapshot(project), "held roadmap setup changed files")
                approved, refusal = self.roadmap_approval(path, project)
                selection = project / ".planning/01-DVT-VERIFICATION.json"
                env = environment(project.parent)
                for policy, binding, action in (("optional", "missing", "continue_unmeasured"),
                                                ("pending", "present", "resolve_policy")):
                    if policy == "pending":
                        selection.write_text("{}")
                        env["DVT_CURRENT_TURN"] = "fixture-turn-canary"
                    out, err = command(path, "status", "--phase", "01", "--format", "json", env=env)
                    expected = dict(policy=policy, binding=binding, verification="unverified", action=action)
                    require(json.loads(out)["data"].get("usage") == expected
                            and "fixture-turn-canary" not in out + err, "capture status: " + policy)
        with tempfile.TemporaryDirectory() as temp:
            found, refused = self._exposure(path, project_at(Path(temp)))
        with tempfile.TemporaryDirectory() as temp:
            pair, missing, advisory, enforced = self._claim_controls(path, project_at(Path(temp)))
        return [entry["id"], *approved, found, pair, advisory], [denied["error"]["code"], *refusal, refused, missing, enforced]

    def _claim_controls(self, path, project):
        """Remove a negative case and rebind every digest so only the pair is missing."""
        planning = project / ".planning"
        phase = planning / "phases/04-lending"
        evidence = phase / "04-EVIDENCE"
        evidence.mkdir(parents=True)
        (planning / "STATE.md").write_text("---\ncurrent_phase: 04\n---\n")
        (planning / "ROADMAP.md").write_text("## Phase 4: Lending\n- **Slug:** lending\n")
        (phase / "04-CONTEXT.md").write_text(
            "---\ntrial_home: 'trials'\n'claim_controls': 'required' # paired\n---\n## Goals and targets\n"
            "| Goal id | Verdict |\n|---|---|\n| G1 | Go |\n")

        def run(*args, code=0):
            return json.loads(command(path, "--root", project, "--format", "json", *args,
                                      env=environment(project.parent), code=code)[0])

        trial = run("trial", "--phase", "04", "--new", "--question", "Can inactive patrons borrow?",
                    "--asset", "copy", "--rerun", "local replay")["data"]["id"]
        run("trial", "--phase", "04", "--close", trial, "--disposition", "kept", "--result", "measured")

        def save(name, value):
            raw = json.dumps(value).encode()
            (project / "trials" / trial / name).write_bytes(raw)
            return digest(raw)

        def prove(inputs, expected, controls, code):
            claim = dict(goal="G1", hypothesis="Active members only", scope="One branch",
                         falsifier="Inactive loan", limits="No renewals", controls=controls)
            sha = save("controls.json", dict(version=1, trial=trial, claims=[claim],
                       inputs_sha256=save("inputs.json", inputs),
                       expectations_sha256=save("expectations.json", expected)))
            (evidence / "prove.md").write_text(
                "---\nprove_format: 2\n---\n## 4. Validated oracle cases\n### Claim controls\n"
                f"| Goal | Trial id | SHA256 |\n|---|---|---|\n| G1 | {trial} | {sha} |\n"
                "## 5. Contract\n### Method record\n"
                "| Goal | Asset (hash) | Metric before → after; items lost | Inputs given (paths) | "
                "Tools allowed | Instruction file (path, sha256) | Model, effort | Turns | Wall | Spend | "
                "Evidence folder | Trial id |\n|" + "---|" * 12 + "\n| G1 |" + " none |" * 9 +
                f" trials | {trial} |\n")
            try:
                return run("check", "--prove", "04", code=code)
            except ValueError as exc:
                # The isolated worker reports only the last line of the exception.
                raise ValueError(f"claim controls: {str(exc).splitlines()[0]}") from exc

        good = {"id": "a", "observed": "allow"}
        bad = {"id": "b", "observed": "deny"}
        pair = prove({"a": "active", "b": "inactive"}, {"a": "allow", "b": "deny"}, [good, bad], 0)
        mismatch = prove({"a": "active", "b": "inactive"}, {"a": "allow", "b": "deny"},
                         [good, dict(bad, observed="allow")], 1)
        require(any("mismatch" in i["message"] for i in mismatch["data"]["issues"]),
                "claim controls: expected a wrong allow")
        prove({"a": "active", "b": "inactive"}, {"a": "allow", "b": "deny"}, [good, bad], 0)
        advisory, enforced = self._challenge(phase, trial, run, save)
        (project / "trials" / trial / "challenge.json").unlink()
        missing = prove({"a": "active"}, {"a": "allow"}, [good], 1)
        return (pair["data"]["checks"], [i["message"] for i in missing["data"]["issues"]],
                advisory, enforced)

    def _challenge(self, phase, trial, run, save):
        """Compare broken and frozen evidence before removing the paired controls."""
        context = phase / "04-CONTEXT.md"
        original = context.read_text()
        advisory, enforced = [], []

        def challenge():
            try:
                context.write_text(original)
                info = run("check", "--prove", "04")
                context.write_text(original.replace("trial_home:", "challenge: required\ntrial_home:"))
                refusal = run("check", "--prove", "04", code=1)
            except ValueError as exc:
                raise ValueError(f"challenge: {str(exc).splitlines()[0]}") from exc
            advisory.extend(n for n in info["data"]["notes"] if n.startswith("challenge "))
            enforced.extend(i["message"] for i in refusal["data"]["issues"])
            return advisory[-1] if advisory else ""

        save("challenge.json", {})
        challenge()

        def canonical_hash(value):
            return digest(json.dumps(value, sort_keys=True, separators=(",", ":")).encode())

        deps = dict.fromkeys(("model", "generator", "adapter", "decisions", "gnd"), "a" * 64)
        ob = dict(id="checkout", rule_sha256="b" * 64, scope={"desk": 1},
                  required=["active"], dependencies=deps)
        value = {"active": True}
        row = dict(obligation="checkout", variant="active", origin="authored", input_sha256=canonical_hash(value))
        key = canonical_hash(dict(**row, seed=17, dependencies=deps))
        frozen = dict(version=1, seed=17, obligations=[ob], cases=[dict(**row, id=key)], uncovered=[])
        save("challenge.json", dict(version=1, trial=trial, manifest_sha256=save("manifest.json", frozen),
             inputs_sha256=save("challenge-inputs.json", {key: value}),
             expectations_sha256=save("challenge-expectations.json", {key: "allow"})))
        challenge()
        self._execution_probe(save, canonical_hash, frozen, key, value, challenge, trial, context, run)
        context.write_text(original)
        require(len(advisory) == 5 and advisory == enforced and "2/2 executed" in advisory[2]
                and "1 mismatches, 1 reductions" in advisory[2]
                and all("invalid evidence" in item for item in advisory[3:])
                and "checkout/rename 0/1 missing" in advisory[2]
                and "invalid evidence" in advisory[0] and "inadequate_measurement" in advisory[1],
                "challenge: expected invalid evidence followed by a frozen corpus in both modes")
        results = self._validation_probe(context, trial, save, run, canonical_hash, frozen, key)
        return advisory + results, enforced + results

    def _validation_probe(self, context, trial, save, run, canonical_hash, frozen, source):
        """Separate product agreement, product defects and an ineffective control."""
        original = context.read_text()
        manifest = save("manifest.json", frozen)
        adapter = save("experiment.py", {})
        subjects = save("subjects.py", {})
        cases, values = [], {}
        for name, relation, value in (("base", "identity", {"active": True}),
                                      ("rename", "preserve", {"active": True, "name": "new"})):
            row = dict(source=source, variant=name, relation=relation, input_sha256=canonical_hash(value))
            ident = canonical_hash(dict(**row, adapter_sha256=adapter, manifest_sha256=manifest))
            cases.append(dict(**row, id=ident))
            values[ident] = value
        first, second = values
        variations = save("variations.json", dict(version=1, manifest_sha256=manifest, adapter_sha256=adapter,
                          required=["rename"], cases=cases, inputs_sha256=save("variation-inputs.json", values),
                          expectations_sha256=save("variation-expectations.json", dict.fromkeys(values, "allow"))))
        frozen_links = dict(version=1, trial=trial, manifest_sha256=manifest, variations_sha256=variations,
                            subjects_sha256=subjects)
        control = dict(fault="ignore-branch", case=first, expected="allow", faulty="deny")
        pin = save("fault-plan.json", dict(**frozen_links, candidate="candidate", controls=[control]))
        bound = original.replace("trial_home:", f"fault_plan_{trial}: {pin}\ntrial_home:")
        outcomes = []
        for status in ("supported", "product_defect", "inadequate_measurement"):
            wrong = second if status == "inadequate_measurement" else first
            rows = [dict(id=k, subject=s, manifest_sha256=manifest,
                         observed="deny" if k == wrong and s == "ignore-branch" else "allow")
                    for k in values for s in ("reference", "ignore-branch")]
            replay = dict(id=wrong, source=source, original_input_sha256=canonical_hash(values[wrong]),
                          subject="ignore-branch", transformations=[], reduced=values[wrong],
                          expected="allow", observed="deny")
            execution = save("execution.json", dict(**frozen_links, truncated=False, seconds=1,
                             observations_sha256=save("observations.json", dict(rows=rows)),
                             reductions_sha256=save("reductions.json", dict(rows=[replay]))))
            candidate = [dict(id=k, subject="candidate", observed="allow" if k == first or status == "supported"
                              else "deny") for k in values]
            save("validation.json", dict(version=1, trial=trial, plan_sha256=pin, execution_sha256=execution,
                 observations_sha256=save("fault-observations.json", dict(rows=candidate)), withheld=[]))
            for required in (False, True):
                context.write_text(bound.replace("trial_home:", "challenge: required\ntrial_home:") if required else bound)
                refusal = required and status != "supported"
                try:
                    data = run("check", "--prove", "04", code=int(refusal))["data"]
                except ValueError as exc:
                    raise ValueError(f"challenge validation: {str(exc).splitlines()[0]}") from exc
                messages = [r["message"] for r in data["issues"]] if refusal else data["notes"]
                expected = "0/1 detected" if status == "inadequate_measurement" else "1/1 detected"
                require(any(m.startswith(f"challenge {trial} {status},") and expected in m.split(", ")
                            for m in messages),
                        "challenge validation: wrong score or priority")
            if status == "supported":
                conflict = f'"fault_plan_{trial}: "{pin}"\n'
                context.write_text(bound.replace("trial_home:", conflict + "trial_home:"))
                notes = run("check", "--prove", "04")["data"]["notes"]
                require(any("invalid evidence for fault plan" in n for n in notes)
                        and not any(" supported," in n for n in notes), "challenge: conflicting trial pin")
                self._inheritance_probe(context, original, trial, run, save, canonical_hash, frozen["obligations"][0], pin)
            outcomes.append(status)
        context.write_text(original)
        return outcomes

    def _inheritance_probe(self, context, original, trial, run, save, canonical_hash, obligation, pin):
        """Compare a complete snapshot with both an expanded scope and an altered link."""
        folder = context.parents[3] / "trials" / trial
        snapshot = folder / "inherited" / trial
        snapshot.mkdir(parents=True)
        for path in list(folder.iterdir()):
            if path.is_file() and path.name not in ("inputs.json", "expectations.json", "controls.json"):
                path.rename(snapshot / path.name)
        source = dict(phase="03", trial=trial, revision="c" * 40, plan_sha256=pin,
                      challenge_sha256=digest((snapshot / "challenge.json").read_bytes()),
                      validation_sha256=digest((snapshot / "validation.json").read_bytes()))
        link = canonical_hash(dict(source=source, obligation=obligation))
        row = dict(obligation, source_sha256=link)
        for request, outcome, code in ((row, "checkout=covered", 0),
                                       (dict(row, scope={"desk": 2}), "checkout=changed", 1),
                                       (dict(row, source_sha256="0" * 64), "invalid evidence", 1)):
            root = save("inheritance.json", dict(version=1, trial=trial, source=source, obligations=[request]))
            for mode in ("required", "advisory"):
                binding = f"inheritance_{trial}: {root}\nchallenge: {mode}\ntrial_home:"
                context.write_text(original.replace("trial_home:", binding))
                expected = code if mode == "required" else 0
                try:
                    data = run("check", "--prove", "04", code=expected)["data"]
                except ValueError as exc:
                    raise ValueError(f"inheritance: {str(exc).splitlines()[0]}") from exc
                messages = [r["message"] for r in data["issues"]] if expected else data["notes"]
                require(any(outcome in m for m in messages), f"inheritance: missing {mode} {outcome}")
        (folder / "inheritance.json").unlink()
        for path in snapshot.iterdir():
            path.rename(folder / path.name)
        snapshot.rmdir()
        snapshot.parent.rmdir()

    def _execution_probe(self, save, canonical_hash, frozen, key, value, challenge, trial, context, run):
        """A measured base case cannot cover a missing required variation."""
        digest = save("manifest.json", frozen)
        adapter = save("experiment.py", {})
        row = dict(source=key, variant="base", relation="identity", input_sha256=canonical_hash(value))
        ident = canonical_hash(dict(**row, adapter_sha256=adapter, manifest_sha256=digest))
        variants = dict(version=1, manifest_sha256=digest, adapter_sha256=adapter, required=["rename"],
                        cases=[dict(**row, id=ident)], inputs_sha256=save("variation-inputs.json", {ident: value}),
                        expectations_sha256=save("variation-expectations.json", {ident: "allow"}))
        rows = [dict(id=ident, subject=s, observed=outcome, manifest_sha256=digest)
                for s, outcome in (("reference", "allow"), ("ignore-branch", "deny"))]
        replay = dict(id=ident, source=key, original_input_sha256=row["input_sha256"], subject="ignore-branch",
                      transformations=[], reduced=value, expected="allow", observed="deny")
        report = dict(version=1, trial=trial, manifest_sha256=digest, subjects_sha256=save("subjects.py", {}),
                      observations_sha256=save("observations.json", dict(rows=rows)), truncated=False, seconds=1)
        for answer, reduced in (("allow", value), ("deny", value), ("allow", {"active": False})):
            variants["expectations_sha256"] = save("variation-expectations.json", {ident: answer})
            replay["reduced"] = reduced
            report["variations_sha256"] = save("variations.json", variants)
            if answer == "deny":
                # Isolate the incorrect expectation. Both observations agree with it.
                report["observations_sha256"] = save("observations.json",
                                                     dict(rows=[dict(r, observed="deny") for r in rows]))
            else:
                report["observations_sha256"] = save("observations.json", dict(rows=rows))
            report["reductions_sha256"] = save("reductions.json", dict(rows=[replay] if answer == "allow" else []))
            save("execution.json", report)
            summary = challenge()
            if answer == "allow" and reduced == value:
                require("2/2 executed" in summary and "1 mismatches, 1 reductions" in summary,
                        "challenge: expected invalid evidence to be distinct from a measured discrepancy")
                self._promotion_probe(context, run, replay, report, variants, canonical_hash)

    def _promotion_probe(self, context, run, replay, report, variants, canonical_hash):
        """Compare the independent replay to the proposal and exercise the existing lock."""
        project = context.parents[3]
        context.write_text(context.read_text().replace("challenge: required", "challenge_replays: propose"))
        try:
            notes = run("check", "--prove", "04")["data"]["notes"]
            proposed = [json.loads(n[len("replay proposal "):]) for n in notes if n.startswith("replay proposal ")]
            require(len(proposed) == 1 and proposed[0]["replay"] == replay
                    and proposed[0]["expected_sha256"] == canonical_hash("allow")
                    and proposed[0]["replay_sha256"] == canonical_hash(replay)
                    and proposed[0]["manifest_sha256"] == report["manifest_sha256"]
                    and proposed[0]["adapter_sha256"] == variants["adapter_sha256"],
                    "promotion: wrong replay or provenance")
            tests = project / "tests/acceptance/p04_replay"
            tests.mkdir(parents=True)
            (tests / "test_case.py").write_text("# reviewed inventory control\n")
            fixture = project / "tests/fixture.json"
            fixture.write_text(json.dumps(proposed[0]))
            run("testlock", "--phase", "04", "--write", "--fixture", "tests/fixture.json")
            run("check", "--testlock", "04")
            proposed[0]["replay"]["expected"] = "deny"
            fixture.write_text(json.dumps(proposed[0]))
            issues = run("check", "--testlock", "04", code=1)["data"]["issues"]
            require(any(i["message"] == "locked fixture modified" for i in issues), "promotion: missed edit")
        except (ValueError, KeyError) as exc:
            raise ValueError(f"promotion: {str(exc).splitlines()[0]}") from exc

    def planning_probe(self, path, project, plan):
        """Keep approval separate from both advisory thresholds and outside scope."""
        def retain(name, *files):
            invoke(project, "git", "add", "--", *files)
            invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                   "commit", "-qm", name)
            return invoke(project, "git", "rev-parse", "HEAD")[0].strip()

        def report(*bounds):
            before = _snapshot(project)
            result = json.loads(command(path, "status", "--planning", "--phase", "01",
                                        "--format", "json", *bounds)[0])
            require(before == _snapshot(project) and result["ok"], "planning status wrote files or failed")
            return result["data"]

        base = retain("Approved plan", ".planning")
        original = plan.read_text()
        plan.write_text(original + "detail " * len(original.split()) + "\n")
        growth = report()["planning_growth"]
        require(growth["owner_required"] is False, "growth alone exceeded authority")
        warning = observed(growth["items"]["plan"]["growth_warnings"], ["initial", "previous"])
        plan.write_text(original + 'dvt-obligation {"id":"CSV","scope":"outside","producer":"01","consumer":"02"}\n')
        outside = report()["planning_growth"]
        require(outside.get("owner_required") is True and outside["outside"] == ["CSV"],
                "missing owner_required for outside scope")
        stale = retain("Unapproved draft", plan)
        (project / "scan.py").write_text("a = 1\nb = 2\nc = 3\n")
        end = retain("Measure source", "scan.py")
        cost = report("--base", base, "--candidate", end)["estimate_actual"]
        question, = cost["questions"]
        ratio = observed(cost["categories"]["source"]["ratio"], 3.0)
        observed(question["category"], "source")
        unbound = report("--base", stale, "--candidate", end)["estimate_actual"]
        require(unbound["reason"] and unbound["categories"]["source"]["ratio"] is None
                and not unbound["questions"], "unapproved estimate supplied a ratio")
        return [warning, ratio], {"owner_required": outside["owner_required"], "ratio": None}

    @staticmethod
    def _confirm_roadmap_source(path, project, folder, context, plan, approve):
        """Check the refusal for a complete plan, then commit the owner's source comparison."""
        register = project / ".planning/DECISIONS.md"
        register.write_text("# Decisions\n")
        source = digest(OBJECTIVES.encode())
        log = folder / "01-DISCUSSION-LOG.md"
        log.touch(exist_ok=True)
        close_git(project, "add", "--", register, log, context, plan)
        close_git(project, "commit", "-qm", "Complete plans awaiting source comparison")
        before = _snapshot(project)
        pending = json.loads(command(path, *approve, code=1)[0])
        require(before == _snapshot(project), "missing comparison changed approval state")
        observed(pending["error"]["code"], "GATE_BLOCKED")
        problem, = pending["data"]["hard"]
        marker = f"objective-source phase-1 {source}"
        require("objective_covered" in problem and f"need one owner DEC for {marker}" in problem
                and all(f"{stage} needs source comparison" in problem for stage in STAGES),
                f"wrong source comparison refusal: {problem}")
        register.write_text(register.read_text() +
                            f"| DEC-007 | 2026-12-29 | {marker} "
                            "| Confirmed both stages against the request | owner approved |\n")

        def plan_set_digest(*plans):
            files = {p.name: digest(p.read_bytes()) for p in plans}
            return digest(json.dumps(files, sort_keys=True).encode())

        def confirm_draft():
            decision = dict(phase="phase-1", scope="objective-source", decision="owner approved",
                            objectives_sha256=source, dec="DEC-007",
                            plans_sha256=plan_set_digest(*folder.glob("01-*-PLAN.md")))
            with log.open("a") as stream:
                stream.write("\ndvt-decision " + json.dumps(decision) + "\n")
            close_git(project, "add", "--", register, log, plan)
            close_git(project, "commit", "-qm", "Confirm both requested stages")

        confirm_draft()
        return confirm_draft

    def _init_roadmap_approval(self, path, project):
        # Preserve the explicit Legacy adoption policy for the task coverage control.
        (project / ".devtools/gnd-adoption.json").write_text('{"version":1,"mode":"legacy"}')
        self.fixture_judge(project.parent, project / ".devtools/rules_check.settings.json")
        invoke(project, "git", "add", ".devtools/gnd-adoption.json")
        invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
               "commit", "-qm", "Before planning", "--allow-empty")
        state = project / ".planning/STATE.md"
        state.write_text('---\ncurrent_phase: "01"\nphase_status: tests_approved\nbase_branch: main\nphase_branch: main\n---\n')
        before = _snapshot(project)
        init = ("init", "--phase", "01", "--format", "json")
        held = json.loads(command(path, *init, code=3)[0])
        request = held["data"]["index"]
        observed([held["error"]["code"], request["action"], request["cause"], request["target"]],
                 ["INDEX_REQUIRED", "Build", "missing_catalog", "01"])
        require(before == _snapshot(project), "held roadmap initialization changed files")
        self.verify_catalog(self.plugin / "skills/components/scripts/components_index.py", "phase", "01")
        folder = project / json.loads(command(path, *init)[0])["data"]["phase_dir"]
        return state, folder

    @staticmethod
    def _roadmap_testlock(path, project, folder):
        tests = project / "tests/acceptance/p01_scan/test_scan.py"
        tests.parent.mkdir(parents=True)
        cases = ["test_lists_files", "test_skips_hidden"]
        tests.write_text("".join(f"def {name}(): assert False\n" for name in cases))
        nodes = [tests.relative_to(project).as_posix() + "::" + name for name in cases]
        (folder / "01-TESTS.md").write_text(
            "## Traceability\n| # | Criterion | Test ids | Red reason | Kind |\n|---|---|---|---|---|\n"
            + "".join(f"| {i} | Scan | `{node}` | AssertionError | contract |\n" for i, node in enumerate(nodes, 1)))
        (folder / "01-EVIDENCE/red.txt").write_text("Fixture failures\n")
        assumption, measured, proof = premise_example(project)
        context = folder / "01-CONTEXT.md"
        original = context.read_text() + "\n" + OBJECTIVES + "\n"
        template = (path.parents[1] / "templates/PROVE.md").read_text()
        (folder / "01-EVIDENCE/prove.md").write_text(template.split("| G1 | | | | | | | | | | | |")[0] + proof)
        lock = ("testlock", "--phase", "01", "--write", "--format", "json")
        context.write_text(original + "\n" + assumption)
        before = _snapshot(project)
        refused_lock = json.loads(command(path, *lock, code=1)[0])
        require(before == _snapshot(project), "unsupported premise changed test lock")
        context.write_text(original + "\n" + measured)
        command(path, *lock)
        binding = json.loads((folder / "01-TESTLOCK.json").read_bytes())["premises_sha256"]
        require(re.fullmatch("[0-9a-f]{64}", binding), "missing premise binding")
        command(path, "dedup-init", "01")
        return context, nodes, refused_lock

    def _roadmap_observations(self, path, project, state, plan):
        approved_plan = plan.read_bytes()
        measured, unbound = self.planning_probe(path, project, plan)
        # The advisory probe leaves its unapproved draft at HEAD.
        plan.write_bytes(approved_plan)
        bindings = json.loads(load(path)["parse_frontmatter"](state.read_text())["objective_bindings"])
        binding = observed(bindings["01"], dict(version=1, objectives_sha256=digest(OBJECTIVES.encode())))
        outcomes, serial = fixture_stage_evidence(path, project, plan, plan.parent / "01-EVIDENCE")
        return [binding["version"], outcomes, *measured], [serial, unbound]

    def roadmap_approval(self, path, project):
        """Check unclaimed tests, weak proof and approval under one test lock."""
        state, folder = self._init_roadmap_approval(path, project)
        context, nodes, refused_lock = self._roadmap_testlock(path, project, folder)
        plan = folder / "01-01-PLAN.md"
        approve = ("advance", "--to", "plan_approved", "--format", "json")

        def write_plan(claims, weak=False):
            plan.write_text(
                f"---\nwave: 1\nmvp_case: {nodes[0]}\nrequirements: [REQ-CORE-001]\nturns_green: {json.dumps(claims)}\n---\n"
                "## Reuse\nsearched: list files\nexternal: none\nnew_component: fs.scan because none exists\n"
                'dvt-estimate {"source":[1,1]}\n'
                + stage_proof("scan.py", "REQ-CORE-001", "pytest --phase 01", weak) + "\n"
                + "<tasks>\n### 01-01-T1\n- **files:** `scan.py`\n- **turns_green:** "
                + ", ".join(f"`{node}`" for node in claims) + "\n- **verify:** `pytest --phase 01`\n</tasks>\n")

        write_plan(nodes)
        confirm_draft = self._confirm_roadmap_source(path, project, folder, context, plan, approve)

        def refused_draft(claims, control, weak=False):
            write_plan(claims, weak=weak)
            confirm_draft()
            before = _snapshot(project)
            reply = json.loads(command(path, *approve, code=1)[0])
            require(before == _snapshot(project), f"{control} changed approval state")
            problem, = reply["data"]["hard"]
            return reply["error"]["code"], problem

        denied, reason = refused_draft(nodes[:1], "unclaimed test")
        blocked, problem = refused_draft(nodes, "weak proof", weak=True)
        observed(blocked, "GATE_BLOCKED")
        missing = missing_intervals(problem)

        write_plan(nodes)
        confirm_draft()
        approved = json.loads(command(path, *approve)[0])
        receipt = folder / "01-EVIDENCE/dedup/accepted/01-01" / (digest(plan.read_bytes()) + ".json")
        require(receipt.is_file() and "phase_status: plan_approved" in state.read_text(), "missing plan approval")
        refusal = observed(refused_lock["error"]["code"], "BAD_PREMISE")
        positive, negative = self._roadmap_observations(path, project, state, plan)
        return ([approved["data"]["to"], *positive],
                [denied, reason, refusal, missing, *negative])

    def _exposure(self, path, project):
        """Exercise preview and comparison in both clients on separate sibling histories."""
        folder = project / ".planning/phases/03-sample"
        folder.mkdir(parents=True)
        (project / ".planning/milestones").mkdir()
        (project / "src").mkdir()
        (project / "src/common.py").write_text("STEP = 1\n")
        (project / "src/report.py").write_text("from common import STEP as size\n")
        for name, file in (("03-01", "common"), ("03-02", "report")):
            (folder / f"{name}-PLAN.md").write_text(
                f"---\nphase: 03\nplan: {name}\nwave: 1\n---\n<tasks>\n### {name}-T1\n"
                f"- **files:** `src/{file}.py`\n- **adds:** []\n</tasks>\n")
        def git(*args):
            return invoke(project, project.parent / "bin/git", "-c", "core.hooksPath=" + os.devnull,
                          "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid", *args,
                          env=environment(project.parent))[0].strip()

        git("add", ".")
        git("commit", "-qm", "Draft plans")
        base = git("rev-parse", "HEAD")
        (project / "src/common.py").write_text("STEP = 1\ndef scale(): pass\nconvert = scale\n")
        (project / "src/report.py").write_text("from common import STEP as size\nfrom common import scale as factor\n")

        def assemble(*files):
            git("read-tree", base)
            git("add", "--", *files)
            return git("commit-tree", git("write-tree"), "-p", base, "-m", "sample")

        tracks = {"03-01": assemble("src/common.py"), "03-02": assemble("src/report.py")}
        candidate = assemble("src/common.py", "src/report.py")
        (project / "src/report.py").write_text("from common import convert\n")
        indirect_tracks = {**tracks, "03-02": assemble("src/report.py")}
        indirect = assemble("src/common.py", "src/report.py")
        (project / "src/report.py").write_text("pass\n")
        owner = self.plugin.name
        other, = set(PROVIDERS) - {owner}
        found, refused = {}, {}
        for client in CLIENTS:
            def check(*options, code=0):
                before = _snapshot(project)
                out, _ = invoke(project, sys.executable, "-I", "-S", "-B", path, "--format", "json",
                                "wave-exposure", "03", "1", "--base", base, "--harness", client, *options, code=code)
                require(_snapshot(project) == before, "wave evidence changed the project")
                report = json.loads(out)
                observed(report["ok"], code == 0)
                return report["error"]["code"] if code else report["data"]

            refused[client] = []
            for mode, provider, code in (("phase", owner, 0), ("milestone", owner, 1), ("phase", other, 1)):
                config = dict(version=1, workflow=mode, providers={client: provider},
                              delivery={c: "plugin" if c == client else "disabled" for c in CLIENTS})
                (project / CONFIG).write_text(json.dumps(config))
                if code:
                    refused[client].append(observed(check(code=code), "WORKFLOW"))
                    refused[client].append(observed(check(*options, code=code), "WORKFLOW"))
                    continue
                data = check()
                observed(data["base"], base)
                require("comparison" not in data, "comparison ran without a request")
                require("forecast" not in data, "forecast ran without a request")
                pair, = data["pairs"]
                site, = pair["witnesses"]
                found[client] = observed([data["coverage"], pair["producer"], pair["consumer"], site["kind"],
                                          site["path"], site["line"], site["module"], site["name"]],
                                         ["complete", "03-01", "03-02", "import", "src/report.py", 1, "common", "STEP"])
                record = dict(version=1, input_id=data["input_id"], attempt="sample-1", stage="first", base=base,
                              candidate=candidate, phase="03", wave=1, tracks=tracks)
                raw = json.dumps(record).encode()
                manifest = project / "sample.json"
                manifest.write_bytes(raw)
                options = ["--manifest", manifest.name, "--manifest-sha256", digest(raw),
                           "--candidate", candidate, "--stage", "first"]
                result = check(*options)["comparison"]
                observed([result["manifest_sha256"], result["candidate"], result["tracks"]],
                         [digest(raw), candidate, tracks])
                link, = result["sites"]
                expected = [["03-01", "03-02"]]
                found[client].extend(observed(
                    [result["stage"], result["coverage"], result["planned"], result["tracked"], result["first_matches"],
                     link["target"], link["definition_line"], link["name"], link["path"], link["line"]],
                    ["first", "complete", expected, expected, expected, "src/common.py", 2, "scale", "src/report.py", 2]))
                refused[client].append(observed(check(*options[:-1], "repair", code=1), "WAVE_INPUT"))
                swapped = {"03-01": tracks["03-02"], "03-02": tracks["03-01"]}
                manifest.write_text(json.dumps(dict(record, tracks=swapped)))
                refused[client].append(observed(check(*options, code=1), "WAVE_INPUT"))
                alias = json.dumps(dict(record, attempt="sample-2", candidate=indirect, tracks=indirect_tracks)).encode()
                manifest.write_bytes(alias)
                partial = check("--manifest", manifest.name, "--manifest-sha256", digest(alias),
                                "--candidate", indirect, "--stage", "first")["comparison"]
                found[client].append(observed(
                    [partial["coverage"], partial["tracked"], partial["first_matches"], partial["extra_alerts"],
                     partial["missed_pairs"], partial["lower_bounds"]["missed_pairs"]],
                    ["partial", [], None, None, None, []]))
                manifest.write_bytes(raw)
        return found, refused

    def partition_forecast(self, path):
        """Score a direction separately from a repair reported with and without a pair."""
        def pin(value):
            return digest((json.dumps(value, indent=2, sort_keys=True) + "\n").encode())

        def run(action, value, refusal=""):
            out, err = command(path, action, stdin=json.dumps(value), code=2 if refusal else 0, reason=refusal)
            if refusal:
                observed(out, "")
                return observed(err.strip(), "partition forecast: " + refusal)
            observed(err, "")
            return json.loads(out)

        pair = ["03-01", "03-02"]
        binding = dict(phase="03", wave=1, repository="a" * 64, base="b" * 40, source_root="src",
                       plans=[dict(id=p, path=f"plans/{p}.md", sha256=pin(p)) for p in pair])
        snap = dict(binding=binding, input_id=pin(binding), attempt="trial-1", first_attempt=True,
                    project="sample", source="synthetic", files={pair[0]: ["src/a.py"], pair[1]: ["src/b.py"]})
        request = dict(snapshot=snap, snapshot_sha256=pin(snap))
        prepared = run("packet", request)
        question = ("Which plans may need a shared primitive, or which role is missing? "
                    "Suggest a grouping or order with a falsifiable reason. Use no tools. "
                    "Give at most two risks or abstain.")
        packet = dict(method="partition-v1", slots=[1, 2, 3], question=question, snapshot=snap)
        checksum = pin(packet)
        observed(prepared, dict(packet=packet, packet_sha256=checksum))
        key = dict(pair=None, interface="job", role="loader", mechanism="unknown_field")
        missing = dict(key, reason="Loading fails.\nThe reader rejects the new key.",
                       partition="First\tadd a reader test.")
        shared = dict(pair=pair, interface="src/a.py", role="caller", mechanism="missing_export",
                      reason="A new import needs the export.", partition="Agree on its name first.")
        calls = []
        paired = dict(missing, pair=pair[::-1])
        for number, risks in enumerate(([shared, missing], [paired, shared], []), 1):
            call = dict(packet_sha256=checksum, submission=dict(call=number, status="ok", risks=risks))
            observed(run("seal", dict(call, packet=packet)), dict(sha256=pin(call)))
            calls.append(call)
        common = dict(packet_sha256=checksum, coverage="complete")
        data = dict(packet=packet, rules=dict(common, prerequisites=[], overlap=[], witnesses=[]),
                    first=dict(common, stage="first", candidate="c" * 40, pairs=[pair],
                               tracks={pair[0]: "d" * 40, pair[1]: "e" * 40}),
                    repairs=dict(common, stage="repair",
                                 events=[dict(key, evidence="f" * 64, verdict="verified", second=None)]))
        pins = {k: pin(v) for k, v in data.items()}
        attempt = dict(data, calls=calls, pins=dict(pins, calls=list(map(pin, calls))))
        report = run("score", attempt)
        vote = report["methods"]["forecast_vote"]
        decision = run("decision", dict(waves=[attempt], packets=[checksum], source="synthetic",
                                        privacy_breach=False, budget_breach=False))
        mapped = dict(data["rules"], witnesses=[dict(key, pair=pair, kind="read")])
        warned = run("score", dict(attempt, rules=mapped, pins=dict(attempt["pins"], rules=pin(mapped))))
        failed = calls[:2] + [dict(calls[2], submission=dict(call=3, status="failed", risks=[]))]
        failed_pins = dict(attempt["pins"], calls=list(map(pin, failed)))
        partial = run("score", dict(attempt, calls=failed, pins=failed_pins))
        positive = observed([vote["pairs"], vote["hits"], vote["possible"], report["statements"],
                             report["verified_statements"], report["forecast_events"], report["incremental_events"],
                             warned["rule_events"], warned["incremental_events"], decision["status"],
                             partial["forecast_events"], partial["incremental_events"]],
                            [[pair], 1, 2, 4, 2, 1, 1, 1, 0, "inconclusive", None, None])
        event = data["repairs"]["events"][0]
        duplicate = dict(data["repairs"], events=[event, dict(event, pair=pair, evidence="9" * 64)])
        repeated = dict(attempt, repairs=duplicate, pins=dict(attempt["pins"], repairs=pin(duplicate)))
        refusal = run("score", repeated, "duplicate event")
        calls[0]["submission"]["risks"] = [shared]
        return positive, [run("score", attempt, "digest mismatch"),
                          run("packet", dict(request, answer=[]), "missing or unexpected fields"), refusal]

    def local_review(self, path):
        """Exercise the strict response contract without any model, client or account."""
        adapter = load(path)
        verdict = adapter["verdict"]
        answer = "No findings.\nVERDICT: APPROVE\n"
        observed(adapter["PROFILE"], "(version 1)(allow default)(deny network*)")
        observed(verdict(b"VERDICT: CHANGES_REQUESTED"), "VERDICT: CHANGES_REQUESTED")
        valid = observed(verdict(answer.encode()), answer)
        crlf = answer.replace("\n", "\r\n")
        observed(verdict(crlf.encode()), crlf)
        invalid = refused("local review refused", verdict, answer.encode() + b"more")
        refused("local review refused", verdict, b"VERDICT: CHANGES_REQUESTED\n" + answer.encode())
        refused("local review refused", verdict, b"Check VERDICT: handling.\r\n" + crlf.encode())
        return valid, invalid

    def milestone_grants(self, path):
        """Bind a real challenge to its bytes, principal and namespace at apply and use."""
        harness = """
import os, pwd, runpy, sys
home = sys.argv.pop(1)
pwd.getpwuid = lambda uid: pwd.struct_passwd(("fixture", "x", uid, os.getgid(), "", home, "/bin/false"))
sys.argv.pop(0)
runpy.run_path(sys.argv[0], run_name="__main__")
"""
        with tempfile.TemporaryDirectory(dir=self.root.parent) as private:
            home = Path(private) / "account"
            previous = shutil.copytree(self.plugin, home.parent / "previous" / self.plugin.name)
            repo = home.parent / "topic"
            terms, signer, owner, other = self.grant_fixture(home, repo, previous)
            cli = [sys.executable, "-I", "-S", "-B", "-c", harness, home, previous / path.relative_to(self.plugin)]
            document, err = invoke(home, *cli, "prepare", stdin=terms, private_stage="grant prepare")
            require(not err and json.loads(document)["terms"] == json.loads(terms), "missing grant proposal")

            def request(signature):
                return owner_json(dict(document=document, signature=signature))

            pending = _snapshot(home)
            out, error = invoke(home, *cli, "apply", code=2, stdin=request(""))
            require(not out and pending == _snapshot(home), "unsigned apply produced output or state")
            observed(error, "milestone grant refused\n")

            def sign(message, key, namespace="dev-tools-milestone-grant"):
                return invoke(home, signer, "-Y", "sign", "-n", namespace, "-f", key, stdin=message)[0]

            valid = sign(document, owner)
            invalid = (sign(document + "\n", owner), sign(document, other),
                       sign(document, owner, "other-namespace"))
            require(valid and all(invalid) and len({valid, *invalid}) == 4, "missing signature controls")
            try:
                for wrong in invalid:
                    observed(invoke(home, *cli, "apply", code=2, stdin=request(wrong)), ("", error))
                    require(pending == _snapshot(home), "invalid signature changed the pending grant")
                observed(invoke(home, *cli, "apply", stdin=request(valid)), ("", ""))
                observed(json.loads(invoke(home, *cli, "inspect")[0])["active"], True)

                # Isolate use-time verification by keeping every state digest valid.
                ledger = home / ".devtools-grants/ledger.json"
                witness = home / ".devtools-grant-witness/head.json"
                state = json.loads(ledger.read_bytes())
                observed(state["grant"], json.loads(request(valid)))
                for wrong in invalid:
                    state["grant"]["signature"] = wrong
                    self.grant_pair(ledger, witness, state)
                    observed(json.loads(invoke(home, *cli, "inspect")[0])["active"], False)
            except (ValueError, KeyError, TypeError):
                raise ValueError("grant signature controls failed") from None
            # Reuse the verified fixture and signer. Model a prior delegated start.
            state["grant"]["signature"] = valid
            state["restrictions"]["first"] = dict(choice="standing", denied=[])
            state["revision"] += 1
            self.grant_pair(ledger, witness, state)
            cli[-1] = path
            self.capture_upgrade(home, repo, previous, cli, lambda data: sign(data, owner, "dev-tools-capture-repair"))
            self.action_limits(home, repo, path)
            return 2, error.strip()

    def action_limits(self, home, repo, path):
        """Spend the last synthetic unit in the signed fixture. Refusal must preserve both stores."""
        import pwd

        grants = load(path)
        account = pwd.struct_passwd(("fixture", "x", os.getuid(), os.getgid(), "", str(home), "/bin/false"))
        with patch.object(pwd, "getpwuid", return_value=account):
            store = grants["GrantStore"]()
            args = dict(repo=repo, client="codex", milestone="first", action="review")
            terms = store.check(**args)
            request = dict(id="b" * 64, action="review", milestone="first", approved=terms["actions"]["review"][0])
            with grants["locked"]() as tx:
                tx.reserve(request, tx.proof(), 7)
            left = dict(calls=1, micro_usd=0)
            observed(store.inspect()["remaining"], dict(cumulative=left, milestones=dict(first=left)))
            before = _snapshot(home)
            # The fixture route has no verified zero-cost runtime.
            refused("milestone grant refused", store.check, **args)
            # A free replay would fit. A new paid launch would not.
            for identifier, amount in (("b", 0), ("c", 1)):
                with grants["locked"]() as tx:
                    refused("milestone grant refused", tx.reserve, dict(request, id=identifier * 64),
                            tx.proof(), amount)
            refused("milestone grant refused", store.dispatch, owner_json(request).encode(), session=bytes(32))
            observed(_snapshot(home) == before, True)
            with grants["locked"]() as tx:
                tx.reserve(dict(request, id="c" * 64), tx.proof(), 0)
            zero = dict(calls=0, micro_usd=0)
            observed(store.inspect()["remaining"], dict(cumulative=zero, milestones=dict(first=zero)))
            with grants["locked"]() as tx:
                refused("milestone grant refused", tx.reserve, dict(request, id="d" * 64), tx.proof(), 0)

    def capture_upgrade(self, home, repo, previous, cli, sign):
        """Require the actual reviewed edit and an unsigned refusal at each installed entry."""
        store = home / ".devtools-grants"
        pins = json.loads((store / "host.json").read_bytes())
        pins["previous_root"] = pins["installation"]["root"]
        pins["installation"]["root"] = str(self.plugin)
        (store / "host.json").write_text(owner_json(pins))
        shutil.rmtree(previous)
        request = dict(repo=str(repo), client="codex", milestone="first")
        source = repo / ".codex/hooks.json"
        source.parent.mkdir()
        sources = dict(project=[str(source)], user=[], managed=[], plugin=[], parent=[], other=[])
        inventory = dict(version=1, complete=True, quiescent=True, request=request,
                         sources=sources, controllers=[], unrelated=[])
        (store / "capture-inventory.json").write_text(owner_json(inventory))
        (store / "capture-inventory.json").chmod(0o600)
        capture = "skills/coders/scripts/usage_capture.py"
        args = ["hook", "--harness", "codex", "--journal", str(home / "journal"), "--trace-root", str(home / "traces")]
        python = str(Path(sys.executable).resolve())
        old = shlex.join([python, str(previous / capture), *args])
        new = shlex.join([python, "-E", "-s", "-S", "-B", str(self.plugin / capture), *args])

        def settings(value):
            return dict(preserve=True, hooks={event: [dict(hooks=[dict(type="command", command=value)])]
                                              for event in ("UserPromptSubmit", "Stop")})

        source.write_text(owner_json(settings(old)))
        source.chmod(0o600)
        before = _snapshot(home.parent)
        out, err = invoke(home, *cli, "capture-preview", stdin=owner_json(request), private_stage="capture preview")
        view = json.loads(out)
        plan = view["proposal"]
        require(not err and view["status"] == "stale" and view["next"] == "review-exact-edit"
                and plan["source"]["path"] == str(source) and plan["inventory"] == inventory
                and plan["old"] == dict.fromkeys(settings(old)["hooks"], old)
                and plan["new"] == dict.fromkeys(settings(new)["hooks"], new), "wrong capture proposal")
        proof = dict(request=request, document=owner_json(plan), signature="")
        observed(invoke(home, *cli, "capture-apply", code=2, stdin=owner_json(proof)), ("", "milestone grant refused\n"))
        require(_snapshot(home.parent) == before, "capture preview or refusal changed files")
        proof["signature"] = sign(proof["document"])
        out, err = invoke(home, *cli, "capture-apply", stdin=owner_json(proof), private_stage="signed capture apply")
        require(not err and json.loads(out) == dict(status="repaired", next="reload-and-review")
                and json.loads(source.read_bytes()) == settings(new), "missing capture repair")
        after = _snapshot(home.parent)
        for snapshot in (before, after):
            del snapshot[source.relative_to(home.parent)]
        require(after == before, "capture repair changed unrelated files")

    @staticmethod
    def grant_pair(ledger, witness, state):
        raw = json.dumps(state, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
        head = dict(version=1, revision=state["revision"], sha256=hashlib.sha256(raw).hexdigest())
        ledger.write_bytes(raw)
        ready = ledger.with_name("ready.json")
        witness.write_text(json.dumps(head, sort_keys=True, separators=(",", ":")))
        ready.write_bytes(witness.read_bytes())
        for path in (ledger, witness, ready):
            path.chmod(0o600)

    def grant_fixture(self, home, repo, previous):
        """Provision independently of the code under test, in the isolated worker only."""
        state, witness = home / ".devtools-grants", home / ".devtools-grant-witness"
        for directory in (home, state, witness):
            directory.mkdir(mode=0o700)
        signer = Path(shutil.which("ssh-keygen", path=os.defpath)).resolve(strict=True)
        git = fixture_git(home.parent)
        owner, other = home.parent / "fixture", home.parent / "other"
        allowed = b""
        for key in (owner, other):
            invoke(home, signer, "-q", "-t", "ed25519", "-N", "", "-C", "fixture", "-f", key)
            allowed += key.name.encode() + b" " + key.with_suffix(".pub").read_bytes()
        (state / "allowed_signers").write_bytes(allowed)
        (state / "allowed_signers").chmod(0o600)

        def identity(path):
            info = path.stat()
            return dict(path=str(path), device=info.st_dev, inode=info.st_ino)

        def pin(path):
            return dict(path=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest())

        ref = "refs/heads/topic"
        repo.mkdir()
        invoke(repo, git, "init", "-q", "--template=", "-b", "topic")
        invoke(repo, git, "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
               "commit", "-qm", "Capture fixture", "--allow-empty")
        (repo / CONFIG).parent.mkdir()
        shutil.copyfile(self.root / CONFIG, repo / CONFIG)
        clone = identity(repo / ".git")
        trees = [dict(root=identity(repo), admin=clone, refs=[ref])]
        payload = {p.relative_to(previous).as_posix(): pin(p)["sha256"]
                   for p in previous.rglob("*") if p.is_file()}
        host = dict(version=1, principal="fixture", signers_sha256=hashlib.sha256(allowed).hexdigest(),
                    git=pin(git), verifier=pin(signer), clone=clone, provider=self.plugin.name,
                    installation=dict(root=str(previous), payload=payload), worktrees=trees, denied=[])
        (state / "host.json").write_text(json.dumps(host, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
        (state / "host.json").chmod(0o600)
        seed = dict(version=1, lineage=os.urandom(32).hex(), revision=0, generation=0, grant=None,
                    revoked=False, pending=None, restrictions={}, opt_out=False,
                    spent=dict(cumulative=dict(calls=0, micro_usd=0), milestones={}))
        self.grant_pair(state / "ledger.json", witness / "head.json", seed)
        commit = dict(branch=ref, commit_scope=dict(operation="commit", paths=["src/sample.py"]))
        journal, traces = home / "journal", home / "traces"
        journal.write_text(owner_json(dict(version=1, runs=[], worktrees={})))
        journal.chmod(0o600)
        traces.mkdir(mode=0o700)
        capture = dict(source=dict(kind="native", executable=pin(Path(sys.executable).resolve())),
                       data=dict(read=["usage"], send=[], private_paths=[str(journal), str(traces)], retention_days=7))
        limit = dict(calls=2, micro_usd=7)
        review = dict(reviewer=dict(route="fixture", recipient="fixture", model="fixture",
                                    effort="fixed", subjects=["plan"]),
                      data=dict(read=["packet"], send=[], private_paths=[], retention_days=0),
                      budget=dict(milestone=limit, cumulative=limit))
        terms = dict(client="codex", worktrees=trees, expires=4_102_444_800,
                     actions=dict(commit=[commit], capture=[capture], review=[review]))
        return owner_json(terms), signer, owner, other

    def milestone_intake(self, path):
        """Check signed comparisons, private exclusions and independent one-time consent."""
        import pwd
        import time

        api = load(path)
        decide = api["decide"]
        grants = load(path.with_name("milestone_grants.py"))
        with tempfile.TemporaryDirectory(dir=self.root.parent) as private:
            home, repo = Path(private) / "account", Path(private) / "topic"
            raw, signer, owner, _ = self.grant_fixture(home, repo, self.plugin)
            state = home / ".devtools-grants"
            account = pwd.struct_passwd(("fixture", "x", os.getuid(), os.getgid(), "", str(home), "/bin/false"))
            terms = json.loads(raw)
            del terms["actions"]["review"]
            with patch.object(pwd, "getpwuid", return_value=account), chdir(home):
                store = grants["GrantStore"]()
                document = store.prepare(terms)
                signature, _ = invoke(home, signer, "-Y", "sign", "-n", "dev-tools-milestone-grant",
                                      "-f", owner, stdin=document.decode())
                store.apply(document, signature.encode())
                store.restrict("first", "standing")
                context = dict(repo=str(repo), milestone="first", client="codex")
                source = repo / ".codex/hooks.json"
                source.parent.mkdir()
                cmd = shlex.join([str(Path(sys.executable).resolve()), "-E", "-s", "-S", "-B",
                                  str(self.plugin / "skills/coders/scripts/usage_capture.py"), "hook",
                                  "--harness", "codex", "--journal", str(home / "journal"),
                                  "--trace-root", str(home / "traces")])
                pair = {event: [dict(hooks=[dict(type="command", command=cmd)])]
                        for event in ("UserPromptSubmit", "Stop")}
                source.write_text(owner_json(dict(hooks=pair)))
                sources = dict(project=[str(source)], user=[], managed=[], plugin=[], parent=[], other=[])
                inventory = dict(version=1, request=context, complete=True, quiescent=True,
                                 sources=sources, controllers=[], unrelated=[])
                session = os.urandom(32)
                request = dict(version=1, **context, provider=self.plugin.name, mode="resume", ref="refs/heads/topic",
                               id="1"*64, authority=digest(session), required=["capture", "commit"],
                               terms=terms, answer=None)
                exact = owner_json(request).encode()
                terms["actions"]["commit"][0]["commit_scope"]["paths"] = ["src/other.py"]
                changed = owner_json(request).encode()
                now = int(time.time())
                proof = dict(version=1, uid=os.getuid(), parent=os.getppid(), client="codex", milestone="first",
                             generation=1, lineage=json.loads(document)["lineage"], session_sha256=digest(session),
                             issued_at=now, expires=now+120, requests=[digest(exact), digest(changed)])
                for filename, value in (("capture-" + digest(owner_json(context).encode()) + ".json", inventory),
                                        ("active-actions.json", proof)):
                    (state / filename).write_text(owner_json(value))
                    (state / filename).chmod(0o600)
                before = _snapshot(home.parent)
                match = decide(exact, session=session)
                observed(match["questions"], [])
                observed(match["receipt"]["actions"], ["capture", "commit"])
                result = decide(changed, session=session)
                observed(result["questions"], [["commit_scope"]])
                observed(result["pending"], ["commit"])
                altered = owner_json(dict(request, mode="handoff")).encode()
                refusal = refused("milestone grant refused", decide, altered, session=session)
                require(_snapshot(home.parent) == before, "intake changed files")

                def intake(name, answer=None, mode="fresh", *, proposal=None):
                    scope = dict(context, milestone=name)
                    if proposal is None:
                        proposal = dict(terms, actions={"capture": terms["actions"]["capture"]})
                    value = dict(request, **scope, id=os.urandom(32).hex(), mode=mode,
                                 terms=proposal, required=["capture"], answer=answer)
                    raw = owner_json(value).encode()
                    inventory_path = state / ("capture-" + digest(owner_json(scope).encode()) + ".json")
                    inventory_path.write_text(owner_json(dict(inventory, request=scope)))
                    inventory_path.chmod(0o600)
                    active = dict(proof, milestone=name, requests=[digest(raw)])
                    (state / "active-actions.json").write_text(owner_json(active))
                    call = api["record"] if answer and mode == "fresh" else decide
                    return call(raw, session=session)

                check = dict(repo=repo, client="codex", action="commit")
                declined = intake("decline", dict(choice="declined", denied=["capture"]))
                observed(declined["receipt"]["source"], "local-only")
                refused(refusal, store.check, milestone="decline", **check)
                subset = intake("subset", dict(choice="standing", denied=[]))
                observed(subset["receipt"]["actions"], ["capture"])
                observed(store.check(repo=repo, client="codex", milestone="subset", action="capture"),
                         json.loads(exact)["terms"])
                refused(refusal, store.check, milestone="subset", **check)
                proposal = json.loads(exact)["terms"]
                proposal["actions"]["capture"][0]["data"]["retention_days"] += 1
                mixed = intake("subset", mode="resume", proposal=proposal)
                observed(mixed["questions"], [["data"]])
                observed(mixed["diagnostics"], {"commit": "denied"})
                observed(mixed["choices"], ["standing", "local-only", "never"])
                del proposal["actions"]["commit"]
                trimmed = intake("subset", mode="resume", proposal=proposal)
                observed(trimmed["questions"], [["data"]])
                observed(trimmed["choices"], ["once", "standing", "local-only", "never"])
                once = dict(choice="once", denied=[])
                observed(intake("independent", once)["receipt"]["source"], "once")
                refused(refusal, store.check, repo=repo, client="codex", milestone="independent", action="capture")
                store.revoke()
                observed(intake("subset", mode="resume")["diagnostics"], {"scope": "revoked"})
                observed(intake("independent", once, "resume")["receipt"]["actions"], ["capture"])
                observed(intake("separate")["choices"], ["once", "local-only", "never"])
                observed(intake("separate", once)["receipt"]["source"], "once")
                observed(intake("separate", once, "resume")["receipt"]["actions"], ["capture"])
                observed(intake("separate", mode="resume")["diagnostics"], {"scope": "owner-proof-required"})
                refused(refusal, store.check, milestone="separate", **check)
                return result["questions"][0], refusal

    def milestone_permissions(self, path):
        """Check commit and review refusals while returning the published branch pair."""
        compare = load(path)["compare_scope"]
        a, b, c, d, e = (letter * 64 for letter in "abcde")
        commit = dict(branch=a, commit_scope=b)
        review = dict(reviewer=a, data=b, budget=d)

        def scope(action, requested, *alternatives, blocked=False, exhausted=False):
            return compare(action=action, requested=requested, alternatives=alternatives,
                           blocked=blocked, exhausted=exhausted)

        exact = observed(scope("commit", commit.copy(), commit), ("matched", ()))
        changed = observed(scope("commit", dict(commit, branch=c), commit), ("changed", ("branch",)))
        observed(scope("commit", dict(commit, commit_scope=c), commit), ("changed", ("commit_scope",)))
        observed(scope("commit", commit.copy(), commit, blocked=True), ("blocked", ()))

        # C09 has the same answer as a reviewer-only change, but no row covers the request.
        pair = (review, dict(review, reviewer=c, data=e))
        for case, request, rows in (
            ("changed reviewer", dict(review, reviewer=c), (review,)),
            ("cross-row review", dict(review, data=e), pair),
            ("cross-row review", dict(review, data=e), pair[::-1]),
        ):
            answer = scope("review", request, *rows)
            try:
                observed(answer, ("changed", ("reviewer",)))
            except ValueError as exc:
                raise ValueError(f"{case}: {exc}") from exc
        observed(scope("review", review.copy(), review, exhausted=True), ("changed", ("budget",)))

        # C11 requires validation even after an exact alternative. Never echo a rejected row.
        try:
            scope("commit", commit.copy(), commit, dict(commit, extra=e))
        except ValueError as exc:
            require(type(exc) is ValueError and exc.args == ("invalid scope comparison",),
                    "unsafe refusal: invalid scope comparison")
        else:
            raise ValueError("missing refusal: invalid scope comparison")
        return exact, changed

    def milestone_state(self, path):
        state = load(path)
        read = state["record_header"]
        header = "---\nstation: phase-1\ngates:\n  - command: check\n    exit: 0\n"
        good = observed(read(header), {"station": "phase-1", "gates": [{"command": "check", "exit": "0"}]})
        duplicate = refused("duplicate or misplaced", read, header + "station: phase-2\n")
        db = state["Checkout"](self.root, None)
        receipt = dict(format="milestone-phase/2", obligations={"O1": ["LIST"]},
                       requirements={"LIST": "git ls-files src/sample.py"},
                       dependencies={}, paths=["src/sample.py"])
        spec = "O1 LIST\ngit ls-files src/sample.py\n"
        first, later = [state["Milestone"](db, ".planning", "sample", p) for p in ("phase-1", "phase-2")]
        for unit in (first, later):
            unit.contracts[db.head] = state["core_contract"](SAMPLE_PLAN.encode(), unit.phase)
        observed(first.coverage(db.head, receipt, spec), None)
        try:
            later.coverage(db.head, receipt, spec)
        except state["Refusal"] as exc:
            missing = observed(exc.args[0], "DEPENDENCY")
        else:
            raise ValueError("missing refusal: DEPENDENCY")
        body = ("## Boundary of this run\none report\n# Claim\nindexed\n"
                "## Gate output (verbatim)\nsample output\n~~~stdout\n# Claim\n~~~~\n## Open questions\n")
        sections = observed(state["check_sections"](body, "plan"), {
            "# Claim": "indexed", "## Gate output (verbatim)": "sample output\n    # Claim",
            "## Boundary": "one report", "## Open questions": "",
        })
        exposed = body.replace("~~~stdout\n", "").replace("~~~~\n", "")
        ambiguous = refused("missing or ambiguous record section: # Claim", state["check_sections"],
                            exposed, "plan", error=state["Refusal"])
        with tempfile.TemporaryDirectory(dir=self.root.parent) as scratch:
            project = project_at(Path(scratch))
            client = "codex" if path.parents[1].name == "process-phase" else "claude"
            route = dict(version=1, workflow="milestone", providers={client: self.plugin.name},
                         delivery=dict.fromkeys(CLIENTS, "disabled") | {client: "plugin"})
            (project / CONFIG).write_text(json.dumps(route))
            with chdir(project):
                tool = path.with_name("phase_tool.py")
                ready, stages, refusal, missing_proof, outcomes, serial = self.premise_approval(
                    tool, project, client, receipt, spec, state["encode"])
                route["workflow"] = "phase" if path.parents[1].name == "process-roadmap-phase" else "milestone"
                (project / CONFIG).write_text(json.dumps(route))
                inspected, regex = self.reader_audit(tool, project)
        return ([good, first.contracts[db.head]["requirement"], ready, stages, outcomes, sections, inspected],
                [duplicate, missing, refusal, missing_proof, serial, ambiguous, regex])

    def reader_audit(self, tool, project):
        source = project / "outline.py"
        parse = "return [line[2:] for line in text.splitlines() if line.startswith('# ')]"
        clean = ("from re import findall as collect\n"
                 f"def headings(text):\n    {parse}\n"
                 "def index_report(payload):\n    return headings(payload)\n")
        substituted = clean.replace(parse, "return collect(r'(?m)^# (.+)$', text)")
        args = ("reader-audit", "--source", source.name, "--reader", "headings", "--consumer", "index_report",
                "--format", "json")

        def audit(raw, code):
            source.write_bytes(raw.encode())
            reply = json.loads(command(tool, *args, code=code)[0])
            observed(reply["ok"], code == 0)
            data = reply["data"]
            observed([data["source"], data["sha256"], data["reader"], data["consumer"]],
                     [source.name, digest(raw.encode()), "headings", "index_report"])
            return reply

        accepted = audit(clean, 0)["data"]
        inspected = observed(accepted["inspected"], {"headings": 2, "index_report": 4})
        denied = audit(substituted, 1)
        observed(denied["error"]["code"], "READER_AUDIT")
        observed([denied["data"]["function"], denied["data"]["line"]], ["headings", 3])
        return inspected, observed(denied["error"]["message"], "outline.py:3 (headings): regex call in structured reader")

    def _premise_rulings(self, project, client, receipt, spec):
        """Present each committed ruling to the installed reader before amending it."""
        # Background packing after a fixture commit can change .git/objects
        # during the read. Keep the full snapshot stable in this disposable repo.
        invoke(project, "git", "config", "--local", "maintenance.auto", "false")
        invoke(project, "git", "config", "--local", "gc.auto", "0")
        self.fixture_judge(project.parent, project / ".devtools/rules_check.settings.json")
        folder, plan = milestone_plan(project, self.plugin, client)
        notes = folder.parent.parent
        record = notes.parent / "001-plan.md"
        invoke(project, "git", "branch", "base")
        root = invoke(project, "git", "rev-list", "--max-parents=0", "HEAD")[0].strip()
        assumption, measured, proof = premise_example(project)
        selection = dict(driver=client, slow=dict(command="pytest tests"))
        spec += "dvt-verification " + json.dumps(selection) + "\n"
        check = "python tests/check_stages.py"
        spec += "STAGES\n" + check + "\n"
        receipt = dict(receipt, format="milestone-phase/3", objectives_sha256=digest(OBJECTIVES.encode()),
                       requirements=dict(receipt["requirements"], STAGES=check),
                       obligations=receipt["obligations"] | {name: ["STAGES"] for name in STAGES})
        cases = ((assumption, "BAD_PREMISE"), (measured, "COVERAGE"), (measured, None))
        for index, (decision, error) in enumerate(cases):
            evidence = stage_proof("src/sample.py", "STAGES", check, error == "COVERAGE")
            body = spec + decision + proof + evidence + "\n"
            (notes / "phase-1-spec.md").write_text(body)
            scope = dict(project=root, planning_dir=".planning", milestone="sample", phase="phase-1",
                         decision="owner approved", plan_sha256=plan, spec_sha256=digest(body.encode()),
                         hook_exception=None, delegation_sha256=None)
            ruling = "dvt-decision " + json.dumps(dict(scope, scope="spec")) + "\n"
            (notes / "phase-1-ruling.md").write_text(ruling)
            row = dict(receipt, **scope, proof_sha256=digest(evidence.encode()), verification=selection,
                       previous=None, branch="main", base_branch="base",
                       project_sha256=digest((project / ".planning/PROJECT.md").read_bytes()),
                       plan_record=record.name, plan_record_sha256=digest(record.read_bytes()),
                       ruling_sha256=digest(ruling.encode()))
            (notes / "phase-1-approval.json").write_text(json.dumps(row))
            invoke(project, "git", "add", ".planning", "inside.txt")
            invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                   "commit", "-qm", "Fixture ruling", *([] if not index else ["--amend"]))
            yield notes, row, error

    @staticmethod
    def _read_premise_approval(tool, project, client, code):
        before = _snapshot(project)
        reply = json.loads(command(tool, "milestone", "check", "--name", "sample", "--phase", "phase-1",
                                   "--harness", client, "--format", "json", code=code)[0])
        after = _snapshot(project)
        if before != after:
            changed = sorted(str(p) for p in before.keys() | after.keys() if before.get(p) != after.get(p))
            raise ValueError(f"reading the spec changed the project: {changed}")
        return reply

    @staticmethod
    def _milestone_observations(tool, project, notes, row, data, encode):
        observed(data["approval_sha256"], digest((notes / "phase-1-approval.json").read_bytes()))
        observed(data["obligations"], row["obligations"])
        stages = sorted(key for key, ids in data["obligations"].items() if "STAGES" in ids)
        ready = observed(data["status"], "ready")
        # Seed the fixture-only active checkpoint from the unchanged installed approval.
        checkpoint = {key: row[key] for key in ("project", "planning_dir", "milestone", "phase")}
        checkpoint.update(action="start", previous=None, head=data["head"],
                          approval_sha256=data["approval_sha256"])
        progress = project / data["checkpoint"]
        progress.write_bytes(encode(checkpoint))
        close_git(project, "add", "--", progress)
        close_git(project, "commit", "-qm", "Fixture-only start checkpoint")
        outcomes, serial = fixture_stage_evidence(
            tool, project, notes / "phase-1-spec.md", notes.parent / "evidence/phase-1",
            "--milestone", "sample")
        return ready, stages, outcomes, serial

    def premise_approval(self, tool, project, client, receipt, spec, encode):
        results = []
        for notes, row, error in self._premise_rulings(project, client, receipt, spec):
            reply = self._read_premise_approval(tool, project, client, int(error is not None))
            if error:
                results.append(observed(reply["error"]["code"], error))
                if error == "COVERAGE":
                    missing = missing_intervals(reply["error"]["message"])
                continue
            ready, stages, outcomes, serial = self._milestone_observations(
                tool, project, notes, row, reply["data"], encode)
            return ready, stages, results[0], [results[1], missing], outcomes, serial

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

    def _launch_review(self, path):
        with (tempfile.TemporaryDirectory(dir=self.root.parent) as private,
              tempfile.TemporaryDirectory(dir=self.root) as rounds):
            launch = _LaunchFixture(self.root, Path(private), "review-codex")
            legacy = _snapshot(launch.legacy.parent)

            def dispatch(out, code):
                command(path, "brief", out, "--subject", "spec", "--question", "Is the source correct?",
                        "--file", self.source.relative_to(self.root), env=launch.env)
                command(path, "run", out, "--reviewer", "codex", "--wait", "--usage-journal", launch.legacy,
                        "--launch-scope", launch.scope, "--attempt", "review", env=launch.env, code=code)
                return json.loads((out / "run.json").read_bytes())

            first = Path(rounds) / "first"
            run = dispatch(first, 0)
            answer = (first / "review.md").read_bytes()
            observed(answer, b"VERDICT: APPROVE\n")
            observed(run["review_sha256"], digest(answer))
            success = [run["state"], run["exit"], run["usage_capture"], *launch.observation()]
            require(_snapshot(launch.legacy.parent) == legacy, "scoped reviewer changed the legacy journal")

            before = _snapshot(launch.folder)
            denied = dispatch(Path(rounds) / "duplicate", 1)
            require(_snapshot(launch.folder) == before, "refused review changed state or dispatched")
            return success, [denied["state"], denied["exit"], denied["usage_capture"]]

    def review_tool(self, path):
        tool = load(path)
        refused("unknown reviewer", tool["command"], "mlx-local", tool["DEFAULT_SETTINGS"], error=tool["Stop"])
        choices = [json.loads(command(path, "reviewer", "--driver", driver)[0])["tool"] for driver in CLIENTS]
        _, err = command(path, "reviewer", code=2, reason="pass --reviewer")
        packet = SimpleNamespace(answer_contract=json.dumps(dict(form="text_final_verdict", allowed_verdicts=["accept"])))
        observed([tool["panel_answer"](packet, "VERDICT: " + word) for word in ("accept", "unknown")], [True, False])
        check = tool["check_ledger"]
        observed(check(self.root, "No findings.", True), ([], []))
        ledger = "| Id | Finding | Reproduced | Class | Disposition |\n| F1 | defect | yes | blocking | open |"
        observed(check(self.root, ledger, True)[1], ["F1: still open"])
        header = ("| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action |"
                  " Obligation | Target | Why now | Prior repair |\n")
        first = "| F1 | Missing case | yes | hardening | deferred | | sample | codex | defer | | phase-2 | | none |\n"
        replies = {"codex": "F1. Missing case\nF2. Missing flag\nVERDICT: CHANGES_REQUESTED\n"}
        complete = header + first + first.replace("F1", "F2").replace("case", "flag")
        rows, problems = check(self.root, complete, True, plan_answers=replies)
        observed(problems, [])
        ids = observed([r["Id"] for r in rows], ["F1", "F2"])
        missing = check(self.root, header + first, True, plan_answers=replies)[1]
        numbered = {"codex": "### Review Findings\n#### 1. Missing case\n#### 2. Missing flag\n"
                             "### Checks\n#### 3. Input\nVERDICT: CHANGES_REQUESTED\n"}
        observed(check(self.root, complete, True, plan_answers=numbered)[1], [])
        omitted = check(self.root, header + first, True, plan_answers=numbered)[1]
        observed(omitted, ["codex: missing F2"])
        numbered = {"agy": "1. **Missing case**\n\t~~~\n   F9. Example\n    ~~~\n3.x fails\n~~~\n    ~~~\n~~~\n- - -\n2. **Missing flag**\nVERDICT: CHANGES_REQUESTED\n"}
        observed(check(self.root, complete.replace("| codex |", "| agy |"), True, plan_answers=numbered)[1], [])
        partial = header + first.replace("| codex |", "| agy |")
        observed(check(self.root, partial, True, plan_answers=numbered)[1], ["agy: missing F2"])
        steps = {"codex": "F1. Overflow\n1. Run the check\n2**31 wraps\nVERDICT: CHANGES_REQUESTED\n"}
        observed(check(self.root, header + first, True, plan_answers=steps)[1], [])
        mixed = {"agy": "1. **Missing case**\n2. Run the check\nVERDICT: APPROVE\n"}
        require(any("ambiguous numbered findings" in problem
                    for problem in check(self.root, partial, True, plan_answers=mixed)[1]),
                "competing top-level steps accepted as findings")
        nested = {"codex": "- Blocking\n  - F1. First\n    - Repro\n      ~~~\n      F9. Example\n"
                           "      ~~~\n  - F2. Second\nVERDICT: CHANGES_REQUESTED\n"}
        observed(check(self.root, complete, True, plan_answers=nested)[1], [])
        observed(check(self.root, header + first, True, plan_answers=nested)[1], ["codex: missing F2"])
        for body in ("1. **First**\n 2. **Second**", "1. **First**\n- - -\n  2. **Second**",
                     "1. **First**\n## 2. **Second**", "- F1. First\n  ~~~\n  example\n~~~\n- F2. Second"):
            answers = {"codex": body + "\nVERDICT: CHANGES_REQUESTED\n"}
            require(any("ambiguous numbered findings" in problem
                        for problem in check(self.root, header + first, True, plan_answers=answers)[1]),
                    "ambiguous review accepted with a partial ledger")
        diff, non_diff = repair_brief_probe(tool, self.root)
        launched, refused_launch = self._launch_review(path)
        return [observed(choices, ["claude", "codex"]), ids, diff, launched], [err, observed(missing, ["codex: missing F2"]), non_diff, refused_launch]

    def phase_verification(self, path):
        state = load(path.with_name("milestone_state.py"))
        tool = load(path, require=state["require"], run_command=state["run_command"], digest=digest,
                    Refusal=state["Refusal"])
        review = load(self.plugin / "skills/process-phase/scripts/review_tool.py")
        candidate = SimpleNamespace(root=self.root)
        tool["findings"](review, candidate, "No findings.", "1. Checked\nVERDICT: APPROVE", None, None)
        refused("ambiguous numbered findings", tool["findings"], review, candidate, "No findings.",
                "2. **Gap**\nVERDICT: APPROVE", None, None, error=state["Refusal"])
        settings = dict(review["DEFAULT_SETTINGS"], kimi_model="k3.1-pro")
        argv, stdout = review["command"]("kimi", settings)
        raw, rendered, answer = b"packet brief", b"rendered brief", "VERDICT: APPROVE"
        run = dict(reviewer="kimi", state="done", exit=0, model="k3.1-pro", observed_model="k3.1-pro",
                   transport="kimi", effort="high", effort_control={"thinkingEffort": "high"}, argv=argv,
                   stdout=stdout, brief_sha256=digest(rendered), packet_brief_sha256=digest(raw),
                   review_sha256=digest(answer.encode()))
        proof = ("claude", settings, raw, rendered, answer)
        observed(tool["single_review"](review, run, *proof), "kimi")
        refused("configured read-only command", tool["single_review"], review, dict(run, argv=argv[:-1]),
                *proof, error=review["Stop"])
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


def preview_launch():
    """Exercise both shared launch entry points using missing private inputs."""
    scripts = ROOT / "skills/coders/scripts"
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        project = project_at(root)
        with (patch.dict(os.environ, environment(root), clear=True), chdir(project),
              patch.object(sys, "path", [str(scripts), *sys.path]), patch.dict(sys.modules),
              patch.object(sys, "dont_write_bytecode", True), redirect_stderr(StringIO())):
            for name in ("usage_accounting", "usage_capture"):
                sys.modules.pop(name, None)
            import usage_accounting
            import usage_capture

            capture = usage_capture.main(["launch-recover", "--repo", str(project), "--launch-scope",
                                          str(root / "scope.json"), "--attempt", "missing"])
            accounting = usage_accounting.main([
                "import", "--repo", str(project), "--start", "2026-01-01", "--end", "2026-01-02",
                "--launch-journal", str(root / "journal.json"), "--snapshot", str(root / "snapshot.json")])
            return [capture, accounting]


def preview_numbered_phases(plugin):
    """Replay the installed numbered-phase preview and missing prerequisite refusal."""
    plugin = Path(plugin).resolve()
    cli = [plugin / "bin/dvt-python", "-I", "-B", plugin / "skills/process-roadmap/scripts/roadmap.py"]
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp).resolve()
        project = project_at(base)
        env = environment(base)
        route = dict(version=1, workflow="phase", providers={"codex": plugin.name},
                     delivery={"codex": "plugin", "claude": "disabled"})
        (project / CONFIG).write_text(json.dumps(route))
        planning = project / ".planning"
        planning.mkdir()
        (planning / "ROADMAP.md").write_text(
            "# Roadmap\n\n## Phase 17.2: Catalog\n\n- **Slug:** catalog\n"
            "- **Status:** not_started\n- **Depends on:** none\n\n"
            "## Phase 17.3: Reader\n\n- **Slug:** reader\n"
            "- **Status:** not_started\n- **Depends on:** 17.2\n")
        (planning / "STATE.md").write_text(
            '---\ncompleted_phases: ""\ncurrent_phase: 17.2\nphase_status: not_started\nbase_branch: main\n---\n')
        invoke(project, "git", "add", ".", env=env)
        invoke(project, "git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
               "commit", "-qm", "Numbered phases", env=env)
        head = invoke(project, "git", "rev-parse", "HEAD", env=env)[0].strip()
        before = _snapshot(base)
        out, err = invoke(project, *cli, "--phases", "17.2,17.3", "preview", "--harness", "codex", env=env)
        observed((out, err), (
            f"preview phases=17.2,17.3 head={head} live=unavailable free=? authority=unchecked\n"
            "17.2 state=not_started graph=eligible recorded=- verified=- waiting=- scope=? conflict=- "
            "slot=? worker=? holds=scope,capacity next=declare-scope\n"
            "17.3 state=not_started graph=waiting recorded=- verified=- waiting=17.2 scope=? conflict=- "
            "slot=? worker=? holds=dependency,scope,capacity next=wait\n", ""))
        require(_snapshot(base) == before, "phase preview changed the fixture")
        result = invoke(project, *cli, "--phases", "17.3", "preview", "--harness", "codex", env=env, code=2)
        observed(result, ("", "error missing-prerequisite\n"))
        require(_snapshot(base) == before, "phase refusal changed the fixture")
    return "phase-preview", "missing-prerequisite"


def preview_accounting(provider):
    """Replay the installed usage accounting probe and return its JSON observation pair."""
    if provider not in PROVIDERS:
        raise ValueError("unknown provider")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        package = install(root, provider)
        project = project_at(root)
        with (patch.dict(os.environ, environment(root), clear=True),
              patch.object(sys, "path", sys.path.copy()), chdir(project)):
            probes = Probes(package)
            pair = probes.usage_accounting(package / "skills/coders/scripts/usage_accounting.py")
            return json.loads(json.dumps(pair))


def probe_requests(cases):
    return {path: (label[1:], feature["mode"]) for feature in cases["features"].values()
            for path, label in feature["owners"].items() if label.startswith("@")}


def worker():
    """Run only from the disposable copy, with no sibling plugin or checkout on sys.path."""
    global _IN_WORKER
    _IN_WORKER = True
    plugin = Path(sys.argv[1])
    require(Path(sys.executable).resolve(strict=True) == Path(os.environ["DVT_PYTHON"]),
            "fixture Python identity changed at startup")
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
            # The parent reads the final line. Keep the owning script and exit
            # mismatch visible even when the CLI printed indented JSON.
            detail = " ".join(str(exc).splitlines())
            raise ValueError(f"{name}: {detail}") from exc
    identity = json.loads((plugin / ".claude-plugin/plugin.json").read_bytes())["name"]
    print(json.dumps({"provider": identity, "results": outcomes}, sort_keys=True))


def installed_probes(provider, requests):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        plugin = install(root, provider)
        project = project_at(root)
        runner = shutil.copyfile(__file__, root / "probe.py")
        if any(probe == "usage_controller" for probe, _ in requests.values()):
            schema = (ROOT / "tests/fixtures/codex-protocol/0.179.0.json").read_bytes()
            require(digest(schema) == "46316fd838fd66bafdc5c43b54834f7614743549c4c0a8a4d07551aa70828547",
                    "unreviewed controller protocol input")
            (root / "protocol.json").write_bytes(schema)
        python = fixture_python(root)
        before = _snapshot(plugin)
        # Keep new Git files and directories private even on group-sharing hosts.
        proc = run_process([python, "-I", "-S", "-B", "-c",
                            'import runpy,sys; runpy.run_path(sys.argv.pop(1))["worker"]()', runner, plugin],
                           cwd=project, env=dict(environment(root), DVT_PYTHON=str(python)),
                           umask=0o077, input=json.dumps(requests), timeout=240)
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
                positive, *negative = event["milestone"]
                require(positive[:2] == ["sample/phase-01", "plan_approved"] and negative == ["NO_PLAN", "BAD_PLAN", "PLAN_REVIEW"],
                        "missing native setup controls")
                actual.append(("milestone", 0))
            else:
                require(event["workflow"] == mode, "wrong workflow in prompt context")
                actual.append(("context", 0))
        else:
            action, code, out, err = event
            require(err and not out if code else out, f"{lane} {cell}: empty {action} observation")
            actual.append((action, code))
    require(actual == expected and len(effects) == 8, f"incomplete route observations: {lane} {cell}")


def probe_batches(requests):
    """Keep each workflow and the shared checks in separate private installations."""
    batches = {}
    for path, request in requests.items():
        _, mode = request
        batches.setdefault(mode, {})[path] = request
    return batches


def collect_probes(batches, workers):
    """Reject a misplaced result before a later batch can overwrite it."""
    tools = {}
    for provider in PROVIDERS:
        results = {}
        for mode, batch in batches.items():
            completed = workers[provider, mode].result()
            require(completed.keys() == batch.keys(), f"{provider}: incomplete probe results for {mode}")
            results.update(completed)
        tools[provider] = results
    return tools


def verified_probe_paths(requests, observations, tools):
    """Validate both installations against independent observations in request order."""
    for provider in PROVIDERS:
        require(tools[provider].keys() == requests.keys(), f"{provider}: incomplete probe results")
    verified = []
    for path, (probe, mode) in requests.items():
        require(tools["dvtp"][path] == tools["dvtm"][path], f"divergent probe: {path}")
        expected = observations[probe]
        for provider in PROVIDERS:
            actual = tools[provider][path]
            require(json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True),
                    f"{provider}/{path}: unexpected {mode} observation {actual!r}")
        verified.append(path)
    return verified


def check():
    cases, owners, inputs = catalog()
    requests = probe_requests(cases)
    require(len(requests) == 63, "coverage: expected 63 executable probes")
    batches = probe_batches(requests)
    with ThreadPoolExecutor(max_workers=4) as pool:
        workers = {(p, mode): pool.submit(installed_probes, p, batch)
                   for mode, batch in batches.items() for p in PROVIDERS}
        routes = {lane: {cell: pool.submit(route_cell, cell, lane == "dual") for cell in cases[lane]}
                  for lane in ("solo", "dual")}
        futures = [*workers.values(), *(future for pending in routes.values() for future in pending.values())]
        try:
            # Consume in canonical order, independent of completion order.
            tools = collect_probes(batches, workers)
            verified = verified_probe_paths(requests, cases["observations"], tools)
            evidence = {"inputs": inputs, "tools": tools}
            for lane in ("solo", "dual"):
                rows = {}
                for cell, future in routes[lane].items():
                    result = future.result()
                    route_observations(lane, cell, result)
                    rows[cell] = result
                for client in CLIENTS:
                    for mode in ENTRIES:
                        left, right = (rows[f"{provider}/{mode}/{client}"] for provider in PROVIDERS)
                        require(left == right, f"divergent {lane} results for {mode}/{client}")
                evidence[lane] = rows
        finally:
            for future in futures:
                future.cancel()
            # The executor joins running work before its private directories disappear.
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
