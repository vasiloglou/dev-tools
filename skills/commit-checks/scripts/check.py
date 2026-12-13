"""Check the Git index before a commit or replay every commit in BASE..TIP."""

import sys

if sys.version_info < (3, 11):  # toolchain minimum
    sys.stderr.write(f"{sys.argv[0]} needs Python 3.11 or newer (this is {sys.version_info[0]}.{sys.version_info[1]})\n")
    raise SystemExit(2)

import argparse
import json
import os
from pathlib import Path
import re
import runpy
import shlex
import shutil
import subprocess
import tempfile
from urllib.parse import urlsplit

GND_REVISION = "391db8dea8f0fd488d1e07fce7fae34d3579bb52"
GND_URL = "https://github.com/vasiloglou/gnd-public"
INSTALL = f'uv tool install "get-nick-done[synth] @ git+{GND_URL}@{GND_REVISION}"'
INDEX = "skills/components/scripts/components_index.py"
RULES = "skills/components/scripts/rules_check.py"
PHASE = "skills/phase/process-phase/scripts/phase_tool.py"
SETTINGS = ".devtools/commit-checks.settings.json"
OVERRIDES = ".devtools/commit-overrides"
REACH_POLICY = ".devtools/reachability.json"
REACH_PREFERENCE = ".devtools/reach-upgrade.json"
UNIT = "skills/commit-checks"


def inside(root, name):
    path = root / name
    if Path(name).is_absolute() or ".." in Path(name).parts or not path.resolve().is_relative_to(root):
        raise ValueError(f"path leaves checkout: {name!r}")
    return path


def read_object(path):
    if not path.exists():
        return {}
    value = json.loads(path.read_bytes())
    if not isinstance(value, dict):
        raise ValueError(f"{path}: expected a JSON object")
    return value


def git(root, *args, env=None, data=None):
    proc = subprocess.run(["git", "-C", str(root), *args], env=env, input=data, capture_output=True)
    if proc.returncode:
        diagnostic = proc.stderr or (proc.stdout if args[0] == "merge-tree" else b"")
        raise ValueError(f"git {args[0]}: {os.fsdecode(diagnostic).strip()}")
    return proc.stdout


def project_route(root):
    """Use our own resolver, never Python selected by the snapshot being judged."""
    unit = Path(__file__).resolve().parents[1]
    source = unit.parent / "workflow-routing/scripts/setup.py"
    bundled = unit / "plugin/skills/workflow-routing/scripts/setup.py"
    if unit.parent.name == "skills" and source.is_file():
        return runpy.run_path(str(source))["project_route"](root)
    if bundled.is_file():
        return runpy.run_path(str(bundled))["project_route"](root)
    manifest = unit / "plugin/.claude-plugin/plugin.json"
    if manifest.is_file() and read_object(manifest).get("name") in ("dvtp", "dvtm"):
        raise ValueError("commit checks: missing bundled workflow resolver")
    # Individually synchronized checkers have only their native tools.
    return None, set()


def locations(root):
    """Find installed tools from the sync map, plugin settings or conventional destinations."""
    sources = {INDEX: "scripts/components_index.py", RULES: ".claude/skills/components/scripts/rules_check.py",
               PHASE: ".claude/skills/process-phase/scripts/phase_tool.py"}
    selected = set()
    initial = {}
    unit = Path(".devtools/commit-checks")
    config = inside(root, ".devtools.toml")
    if config.is_file():
        import tomllib
        for entry in tomllib.loads(config.read_text(encoding="utf-8")).get("sync", []):
            src = Path(entry["source"])
            if str(src) == UNIT:
                unit = Path(entry["dest"])
            for origin in sources:
                path = Path(origin)
                if not path.is_relative_to(src):
                    continue
                relative = path.relative_to(src)
                if str(relative) in entry.get("exclude", []):
                    continue
                dest = Path(entry["dest"]) / relative
                sources[origin] = dest.as_posix()
                selected.add(origin)
                key = path.with_suffix(".settings.json").name if src == path else relative.with_suffix(".settings.json").as_posix()
                initial[origin] = entry.get("settings", {}).get(key, {})
    receipt = read_object(inside(root, ".devtools-receipt.json")).get("files", {})
    for dest, entry in receipt.items():
        origin = entry.get("origin")
        if origin == UNIT + "/scripts/check.py":
            unit = Path(dest).parents[1]
        if origin in sources:
            sources[origin] = dest
            selected.add(origin)
    plugin_config = inside(root, ".devtools/components_index.settings.json")
    bundle = inside(root, unit / "plugin")
    bundled = inside(root, unit / "plugin/.claude-plugin/plugin.json").is_file()
    workflow, providers = project_route(root)
    equipment = bundle if bundled else None
    if INDEX not in selected and (plugin_config.is_file() or (bundled and (root / "docs/components/COMPONENTS.md").is_file())):
        label = read_object(plugin_config).get("script_path")
        # A plugin's script_path is a display label; its original cache location
        # may not exist on this machine. Prefer a versioned project copy if named.
        relative = label and not Path(label).is_absolute() and not label.startswith("${CLAUDE_PLUGIN_ROOT}/")
        if relative and (inside(root, label).is_file() or not bundled):
            sources[INDEX] = label
        elif bundled:
            sources[INDEX] = (bundle.relative_to(root) / INDEX).as_posix()
        index_path = inside(root, sources[INDEX])
        if len(index_path.parents) > 3 and (index_path.parents[3] / ".claude-plugin/plugin.json").is_file():
            equipment = index_path.parents[3]
    if equipment:
        manifest = inside(root, equipment.relative_to(root) / ".claude-plugin/plugin.json")
        name = read_object(manifest).get("name")
        name = {"dvt-phase": "dvtp", "dvt-milestone": "dvtm"}.get(name, name)
        if providers and name not in providers and bundled and equipment != bundle:
            # A script_path display label can still name a previous provider.
            equipment = bundle
            name = read_object(bundle / ".claude-plugin/plugin.json").get("name")
            sources[INDEX] = str((bundle / INDEX).relative_to(root))
        if providers and name not in providers:
            raise ValueError(f"commit checks: wrong provider {name}; use {', '.join(sorted(providers))}")
        if RULES not in selected and not (root / sources[RULES]).is_file():
            sources[RULES] = str((equipment / RULES).relative_to(root))
        # Native sync destinations and their adjacent settings take precedence.
        if PHASE not in selected and not (root / sources[PHASE]).is_file():
            workflow = workflow or {"dvtp": "phase", "dvtm": "milestone"}.get(name)
            if workflow == "phase":
                sources[PHASE] = str((equipment / "skills/process-phase/scripts/phase_tool.py").relative_to(root))
                selected.add(PHASE)
    conventional = ".claude/skills/components/scripts/components_index.py"
    if INDEX not in selected and not (root / sources[INDEX]).is_file() and (root / conventional).is_file():
        sources[INDEX] = conventional
    scripts = {key: inside(root, value) for key, value in sources.items()}
    def settings(key):
        project = inside(root, ".devtools/" + scripts[key].with_suffix(".settings.json").name)
        if key == PHASE and workflow == "milestone":
            # Override evidence lives in the project planning folder even when
            # the roadmap tool, branch checks and paid entry points are inactive.
            values = read_object(project)
            return {"planning_dir": values["planning_dir"]} if "planning_dir" in values else {}
        adjacent = inside(root, str(scripts[key].with_suffix(".settings.json").relative_to(root)))
        script = scripts[key]
        plugin = len(script.parents) > 3 and (script.parents[3] / ".claude-plugin/plugin.json").is_file()
        if script.is_file() or key in selected:
            candidate = project if plugin else adjacent
            if candidate.is_file():
                return read_object(candidate)
        else:
            for candidate in (adjacent, project):
                if candidate.is_file():
                    return read_object(candidate)
        return initial.get(key, {})
    resolved = {key: settings(key) for key in scripts}
    if workflow == "milestone":
        scripts[PHASE] = None
    return scripts, selected, resolved


def requirements(root):
    scripts, selected, settings = locations(root)
    config = read_object(inside(root, SETTINGS))
    flags = (("require_search", settings[INDEX]), ("phase_branch_check", settings[PHASE]), ("project_rules", config))
    for key, source in flags:
        if type(source.get(key, False)) is not bool:
            raise ValueError(f"{key} must be true or false")
    required = any(source.get(key) for key, source in flags) or bool(settings[PHASE].get("paid_entry_points"))
    command = shlex.split(settings[RULES].get("gnd_command", "gnd"))
    if not command:
        raise ValueError("gnd_command needs an executable")
    return scripts, selected, settings, config, required, command


# Run metadata inspection in the selected installation, isolated from the project.
# Match the entry script to the installed distribution's RECORD before using PEP 610.
GND_METADATA = """
import base64
import hashlib
import json
import sys
import sysconfig
from importlib.metadata import distribution
from pathlib import Path

dist = distribution("get-nick-done")
script = Path(sys.argv[1] or (Path(sysconfig.get_path("scripts")) / "gnd")).resolve()
for entry in dist.files or ():
    if entry.name != script.name or entry.locate().resolve() != script:
        continue
    digest = base64.urlsafe_b64encode(hashlib.sha256(script.read_bytes()).digest()).rstrip(b"=").decode()
    if entry.hash is not None and entry.hash.mode == "sha256" and entry.hash.value == digest:
        print(dist.read_text("direct_url.json") or "{}")
    break
"""


def public_gnd_source(value):
    """Match the public repository across the ordinary Git HTTPS and SSH spellings."""
    if not isinstance(value, str):
        return False
    value = re.sub(r"^(git@github\.com):", r"ssh://\1/", value, flags=re.I)
    url = urlsplit(value.removeprefix("git+"))
    return (url.scheme in {"https", "ssh", "git"} and url.hostname == "github.com"
            and url.path.rstrip("/").casefold().removesuffix(".git") == "/vasiloglou/gnd-public")


def gnd_revision(root, command, env, passive):
    """Resolve the selected entry point's VCS provenance, when it is observable."""
    result = {"state": "unknown", "tested": GND_REVISION, "observed": None, "source": "unverified installation"}
    if passive and command != ["gnd"]:
        result["source"] = "passive inspection"
        return result
    try:
        executable = shutil.which(command[0], path=env.get("PATH"))
        if not executable:
            result["source"] = "configured executable unavailable"
            return result
        if len(command) == 1:
            wrapper = Path(executable).resolve()
            # Console scripts have a direct interpreter shebang. Arbitrary wrappers
            # cannot identify their own environment by a candidate Python on PATH.
            with wrapper.open("rb") as stream:
                first = os.fsdecode(stream.readline(4096)).strip()
            if not first.startswith("#!"):
                result["source"] = "no direct Python console-script shebang"
                return result
            python = Path(first[2:])
            if not python.is_absolute() or not re.fullmatch(r"python(?:[0-9.]+)?", python.name):
                result["source"] = "opaque launcher or indirect interpreter"
                return result
            argv = [str(python), "-I", "-c", GND_METADATA, str(wrapper)]
        elif (len(command) == 4 and Path(command[0]).name == "uvx"
              and command[1] == "--from" and command[3] == "gnd"):
            argv = [executable, "--from", command[2], "python", "-I", "-c", GND_METADATA, ""]
        else:
            result["source"] = "custom command has no supported provenance probe"
            return result
        done = subprocess.run(argv, cwd=root, env=env, capture_output=True, timeout=30)
        if done.returncode or not done.stdout.strip():
            result["source"] = "selected entry script could not be matched to installed distribution metadata"
            return result
        metadata = json.loads(done.stdout)
        vcs = metadata.get("vcs_info", {})
        commit = vcs.get("commit_id")
        if (vcs.get("vcs") == "git" and isinstance(commit, str) and re.fullmatch(r"[0-9a-f]{40}", commit)
                and public_gnd_source(metadata.get("url"))):
            result.update(state="match" if commit == GND_REVISION else "mismatch", observed=commit,
                          source="installed distribution direct_url.json")
        else:
            result["source"] = "no Git revision from the public GND repository in installation metadata"
    except (OSError, ValueError, AttributeError, subprocess.TimeoutExpired):
        pass
    return result


def readiness(root, required, command, env, passive=False, *, provenance=False):
    if not (required or provenance):
        return {"required": False}
    result = {"required": required, "ok": False, "fix": INSTALL}
    if provenance:
        result["revision"] = gnd_revision(root, command, env, passive)
    if passive and command != ["gnd"]:
        result["detail"] = "custom GND command configured; run the installer with --doctor to check its version"
        return result
    try:
        done = subprocess.run([*command, "--version"], cwd=root, env=env, capture_output=True, timeout=30)
        stdout = os.fsdecode(done.stdout).strip()
        version = re.fullmatch(r"gnd\s+(\d+)\.(\d+)\.(\d+)((?:a|b|rc)\d+)?(\.post\d+)?(\.dev\d+)?"
                               r"(?:\+[a-z0-9]+(?:[._-][a-z0-9]+)*)?", stdout, re.I)
        if version and done.returncode == 0:
            release = tuple(map(int, version.groups()[:3]))
            pre, post, dev = version.groups()[3:]
            result["ok"] = release > (0, 6, 0) or (release == (0, 6, 0) and not pre and (not dev or bool(post)))
        diagnostic = "\n".join(filter(None, (stdout, os.fsdecode(done.stderr).strip())))
        result["detail"] = stdout if result["ok"] else f"GND 0.6.0 or later required: {diagnostic or 'no version'} (exit {done.returncode})"
    except (OSError, subprocess.TimeoutExpired) as exc:
        result["detail"] = f"GND unavailable: {exc}"
    return result


def reachability_status(root, revisions, *, working=False):
    """Report whether the checked snapshots select reachability and why."""
    for revision in revisions:
        if git(root, "ls-tree", revision, "--", REACH_POLICY):
            policy = json.loads(git(root, "show", f"{revision}:./{REACH_POLICY}"))
            if not isinstance(policy, dict) or policy.get("version") != 1:
                raise ValueError(f"{revision}:{REACH_POLICY}: expected version 1 policy")
            return {"state": "enabled", "source": revision,
                    "detail": f"reachability: enabled in {revision}"}
    if working and inside(root, REACH_POLICY).exists():
        data = read_object(inside(root, REACH_POLICY))
        if data.get("version") != 1:
            raise ValueError(f"{REACH_POLICY}: expected version 1 policy")
        return {"state": "enabled", "source": REACH_POLICY, "detail": "reachability: enabled in checkout"}
    if working:
        choice = read_object(inside(root, REACH_PREFERENCE))
    elif revisions and git(root, "ls-tree", revisions[-1], "--", REACH_PREFERENCE):
        choice = json.loads(git(root, "show", f"{revisions[-1]}:./{REACH_PREFERENCE}"))
    else:
        choice = {}
    if not isinstance(choice, dict) or type(choice.get("declined", False)) is not bool:
        raise ValueError(f"{REACH_PREFERENCE}: expected boolean project choices")
    if choice.get("declined"):
        return {"state": "declined", "source": REACH_PREFERENCE, "detail": "reachability: declined"}
    return {"state": "not_enabled", "source": None, "detail": f"reachability: not enabled (no {REACH_POLICY})"}


def run_check(root, env, label, argv):
    print(f"{label}: {shlex.join([str(arg) for arg in argv])}", flush=True)
    try:
        done = subprocess.run(argv, cwd=root, env=env, capture_output=True)
    except OSError as exc:
        print(f"{label} could not run: {exc}")
        return 2
    output = os.fsdecode(done.stdout + done.stderr).strip()
    if output:
        print(output)
    print(f"{label} exited {done.returncode}")
    return done.returncode if done.returncode in (0, 1) else 2


def command_overrides(root, paths, phase, planning):
    records = {}
    targets = {p for p in paths if Path(p).parent != Path(OVERRIDES)}
    register = inside(root, str(planning / "DECISIONS.md"))
    for name in sorted(set(paths) - targets):
        path = inside(root, name)
        if not path.is_file() or path.suffix != ".json":
            continue
        if path.is_symlink():
            raise ValueError(f"{name}: the override must be a regular file in this commit")
        row = read_object(path)
        command, files, reason = row.get("command"), row.get("files"), row.get("reason")
        if (not isinstance(command, str) or not command.strip() or not isinstance(files, list)
                or not all(isinstance(f, str) for f in files) or not files or set(files) != targets
                or not isinstance(reason, str) or not reason.strip() or row.get("version", 1) != 1):
            raise ValueError(f"{name}: override needs command, all affected files and a reason")
        decision = row.get("decision", "")
        if phase or register.exists() or (root / planning / "STATE.md").is_file():
            known = re.findall(r"^\|\s*(DEC-\d{3})\s*\|", register.read_text() if register.is_file() else "", re.M)
            if decision not in known:
                raise ValueError(f"{name}: override needs an existing decision id in {planning}/DECISIONS.md")
        records[command] = f"override {name}: {command}: {reason} {decision}".rstrip()
    return records


def check_view(root, env, parent, paths, staged, sha, merge):
    scripts, selected, settings, config, required, gnd = requirements(root)
    ready = readiness(root, required, gnd, env)
    status = 0
    if required and not ready["ok"]:
        print(f"required GND check could not run: {ready['detail']}\n{ready['fix']}")
        status = 2
    index, rules, phase = (scripts[k] for k in (INDEX, RULES, PHASE))
    docs_dir = settings[INDEX].get("docs_dir", "docs/components")
    catalog = inside(root, str(Path(docs_dir) / "COMPONENTS.md"))
    planning = Path(settings[PHASE].get("planning_dir", ".planning"))
    state = inside(root, str(planning / "STATE.md"))
    search = settings[INDEX].get("require_search", False)
    if index.is_file():
        if not catalog.is_file():
            print("component catalog missing from the judged tree; stage the catalog and its generated pages")
            print("changed files:", ", ".join(sorted(paths)))
            status = max(status, 1)
        else:
            changed = [sys.executable, "-I", index, "--root", root, "changed"]
            index_args = ["--base", parent, "--strict"]
            if search:
                # Earlier installed indexes combine this judgment with working-tree
                # search. Keep their incremental checks; newer copies can judge search once.
                help_text = subprocess.run([*changed, "--help"], cwd=root, env=env, capture_output=True)
                if help_text.returncode == 0 and b"--index-only" in help_text.stdout:
                    index_args.append("--index-only")
            status = max(status, run_check(root, env, "component index", [*changed, *index_args]))
        if search:
            view = ["--staged"] if staged else ["--range", parent + ".." + sha]
            if merge:
                # A revision range ending at a merge also includes the side history.
                # Its immutable checkout and first parent define this single comparison.
                view = ["--base", parent]
            status = max(status, run_check(root, env, "component search",
                         [sys.executable, "-I", index, "--root", root, "changed", *view]))
    elif INDEX in selected or search or catalog.is_file():
        print(f"required component index could not run: {index.relative_to(root)} missing from the judged tree")
        print("changed files:", ", ".join(sorted(paths)))
        status = 2
    else:
        print("skip: component index not installed")
    if required and not rules.is_file():
        print(f"required rule checker could not run: {rules.relative_to(root)} missing")
        status = 2
    elif config.get("project_rules"):
        status = max(status, run_check(root, env, "project rules",
                     [sys.executable, "-I", rules, "--root", root, "check", "--require", "--base", parent]))
    elif not rules.is_file():
        print("skip: project rule checker not installed")
    else:
        print("skip: project rules are not configured (project_rules is unset or false)")
    branch = settings[PHASE].get("phase_branch_check", False)
    if branch and not phase.is_file():
        print(f"required phase tool could not run: {phase.relative_to(root)} missing")
        status = 2
    elif staged and branch and state.is_file():
        # status observes the real clone's local heads imported into this private index view.
        proc = subprocess.run([sys.executable, "-I", phase, "--root", root, "--format", "json", "status"],
                              cwd=root, env=env, capture_output=True)
        envelope = json.loads(proc.stdout) if proc.stdout else {}
        report = envelope.get("data", {})
        if proc.returncode or "branch_check_error" in report or "branch_issues" not in report:
            print("branch check could not run:", report.get("branch_check_error", envelope.get("error", os.fsdecode(proc.stderr))))
            status = 2
        elif report["branch_issues"]:
            print("branch findings:", json.dumps(report["branch_issues"]))
            status = max(status, 1)
    elif phase is None or not phase.is_file():
        print("skip: phase branch checker not installed")
    commands = config.get("commands", {})
    if not isinstance(commands, dict):
        raise ValueError(f"{SETTINGS}: commands must map names to argument lists")
    roadmap = phase is not None and (phase.is_file() or PHASE in selected)
    overrides = command_overrides(root, paths, roadmap, planning)
    command_env = dict(env, DVT_COMMIT_CHECK_VIEW="staged" if staged else "range",
                       DVT_COMMIT_CHECK_TIP=parent if staged else sha)
    for name, argv in commands.items():
        if not name.strip() or not isinstance(argv, list) or not argv or not all(isinstance(arg, str) for arg in argv):
            raise ValueError(f"{SETTINGS}: command {name!r} needs a nonempty argument list")
        result = run_check(root, command_env, name, argv)
        if result == 1 and name in overrides:
            print(overrides[name])
        else:
            status = max(status, result)
    return status


def snapshot(repo, prefix, temp, env, staged, sha, parent, merge):
    root = temp / "checkout"
    root.mkdir()
    object_format = git(repo, "rev-parse", "--show-object-format").decode().strip()
    git(root, "init", "-q", "--template=", "--object-format=" + object_format, env=env)
    objects = git(repo, "rev-parse", "--path-format=absolute", "--git-path", "objects").rstrip(b"\n")
    (root / ".git/objects/info/alternates").write_bytes(objects + b"\n")
    if not parent:
        empty = git(root, "mktree", env=env, data=b"").decode().strip()
        parent = git(root, "commit-tree", empty, "-m", "empty comparison base", env=env).decode().strip()
    if staged:
        index = Path(os.fsdecode(git(repo, "rev-parse", "--path-format=absolute", "--git-path", "index").rstrip(b"\n")))
        private = temp / "source-index"
        if index.exists():
            shutil.copyfile(index, private)
        tree = git(repo, "write-tree", env=dict(os.environ, GIT_INDEX_FILE=str(private))).decode().strip()
        refs = git(repo, "for-each-ref", "--format=update %(refname) %(objectname)", "refs/heads")
        git(root, "update-ref", "--no-deref", "HEAD", parent, env=env)
        if refs:
            git(root, "update-ref", "--stdin", env=env, data=refs)
            symbolic = subprocess.run(["git", "-C", repo, "symbolic-ref", "-q", "HEAD"], capture_output=True)
            if not symbolic.returncode:
                git(root, "symbolic-ref", "HEAD", symbolic.stdout.decode().strip(), env=env)
    else:
        tree = sha
        git(root, "update-ref", "--no-deref", "HEAD", sha, env=env)
    git(root, "read-tree", "--reset", "-u", tree, env=env)
    project = inside(root, prefix)
    if not project.is_dir():
        print(f"skip: project {prefix} absent from this revision")
        return 0
    names = git(project, "diff", "--relative", "--cached", "--no-renames", "--name-only", "-z", parent, "--", ".", env=env)
    return check_view(project, env, parent, [os.fsdecode(n) for n in names.split(b"\0") if n], staged, sha, merge)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--staged", action="store_true")
    group.add_argument("--range", dest="revisions", metavar="BASE..TIP")
    group.add_argument("--doctor-gnd", action="store_true")
    parser.add_argument("--passive", action="store_true")
    parser.add_argument("--safety-python", default=sys.executable)
    args = parser.parse_args()
    try:
        repo = Path(os.fsdecode(git(args.root, "rev-parse", "--show-toplevel").rstrip(b"\n"))).resolve()
        prefix = args.root.resolve().relative_to(repo)
        env = os.environ.copy()
        for key in git(repo, "rev-parse", "--local-env-vars").decode().splitlines():
            env.pop(key, None)
        env.update(GIT_AUTHOR_NAME="commit checks", GIT_AUTHOR_EMAIL="checks@invalid",
                   GIT_COMMITTER_NAME="commit checks", GIT_COMMITTER_EMAIL="checks@invalid", PYTHONDONTWRITEBYTECODE="1")
        if args.doctor_gnd:
            _, _, settings, _, required, command = requirements(repo / prefix)
            provenance = required or "gnd_command" in settings[RULES]
            print(json.dumps(readiness(repo / prefix, required, command, env, args.passive,
                                       provenance=provenance)))
            return 0
        if args.staged:
            head = subprocess.run(["git", "-C", str(repo), "rev-parse", "--verify", "--quiet", "HEAD"],
                                  capture_output=True)
            if head.returncode not in (0, 1):
                raise ValueError("could not resolve HEAD")
            comparisons = [("", head.stdout.decode().strip(), False)]
        else:
            refs = args.revisions.split("..")
            if len(refs) != 2 or "..." in args.revisions or not all(refs):
                raise ValueError("expected --range BASE..TIP")
            start, stop = [git(repo, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()
                           for ref in refs]
            history = git(repo, "rev-list", "--reverse", "--topo-order", "--parents", start + ".." + stop)
            comparisons = [(row[0], row[1] if len(row) > 1 else "", len(row) > 2) for row in
                           (line.split() for line in history.decode().splitlines())]
        status = 0
        if args.revisions:
            gate = Path(__file__).with_name("reach_gate.py")
            common = git(repo,"merge-base","--all",start,stop).decode().split()
            if not common:
                raise ValueError("reachability comparison needs a common ancestor")
            report = reachability_status(repo, [*common, stop])
            if report["state"] == "enabled":
                if not gate.is_file():
                    raise ValueError("enabled reachability policy requires the commit-checks gate companion")
                status = run_check(repo,env,"cumulative reachability",
                                   [sys.executable,"-I",gate,"pr","--target",start,"--head",stop,"--summary"])
            else:
                print(report["detail"])
            safety = ".devtools/python-safety.json"
            if any(git(repo,"ls-tree",ref,"--",safety) for ref in [*common,start,stop]):
                runner = Path(__file__).with_name("python_contracts.py")
                if not runner.is_file():
                    raise ValueError("enabled Python safety policy needs the commit-checks runner")
                status = max(status, run_check(repo,env,"cumulative Python safety",
                    [sys.executable,"-I",runner,"compare","--repo",repo,"--target",start,
                     "--head",stop,"--python",args.safety_python,"--trusted"]))
        for sha, parent, merge in comparisons:
            print("checking", sha or "staged tree", flush=True)
            with tempfile.TemporaryDirectory(prefix="commit-checks-") as directory:
                status = max(status, snapshot(repo, prefix, Path(directory).resolve(), env, args.staged, sha, parent, merge))
        return status
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        print(f"commit checks could not run: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
