"""Inspect a project's reachability installation using a trusted dev-tools release."""

import sys

if sys.version_info < (3, 11):  # toolchain minimum
    sys.stderr.write(f"{sys.argv[0]} needs Python 3.11 or newer (this is {sys.version_info[0]}.{sys.version_info[1]})\n")
    raise SystemExit(2)

import argparse
import hashlib
import ast
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import tempfile
import tomllib

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check import INDEX, PHASE, git, locations, project_route
from reach_changes import inventory, scope
from reach_evidence import Snapshot, execute, module_name, python_for_gnd, safe, worker_path
from reach_gate import POLICY, blob, commit, merge_base, pinned_locations

UNIT = HERE.parent
RELEASE = UNIT.parents[1]
WORKER = "skills/components/scripts/python_reach.py"
WORKFLOW = "examples/components-check.yml"
VERIFIER_FILES = ("reach_evidence.py", "reach_evidence.orm.json", "reach_changes.py", "reach_gate.py", "reach_probe.py", "check.py")


def local(repo, name):
    path = repo / safe(name)
    if any(part.casefold() == ".git" for part in safe(name).parts) or path.resolve() != path:
        raise ValueError(f"{name}: expected an in-project path without symlinks")
    return path


def resolve_target(repo, target):
    if re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", target):
        return commit(repo, target)
    ref = target.removeprefix("refs/remotes/")
    remote, _, branch = ref.partition("/")
    if not branch or remote not in git(repo, "remote").decode().splitlines():
        raise ValueError("--target needs a full offline commit or remote/branch")
    tip = commit(repo, "refs/remotes/" + ref)
    rows = git(repo, "ls-remote", "--exit-code", "--refs", remote, "refs/heads/" + branch).splitlines()
    if len(rows) != 1 or rows[0].split()[0].decode() != tip:
        raise ValueError(f"stale target {target}; fetch its remote and retry")
    return tip


def read_config(repo):
    path = local(repo, ".devtools.toml")
    try:
        cfg = tomllib.loads(path.read_text()) if path.exists() else {}
    except ValueError as exc:
        raise ValueError(f"{path}: {exc}") from exc
    mapped = {}
    for item in cfg.get("sync", []):
        if not isinstance(item, dict) or not {"source", "dest"} <= item.keys():
            raise ValueError(f"{path}: each sync entry needs source and destination")
        src, dest = str(safe(item["source"])), str(safe(item["dest"]))
        local(repo, dest)
        if src in ("skills/commit-checks", WORKER, INDEX, WORKFLOW) and src in mapped:
            raise ValueError(f"{path}: ambiguous mapping for {src}")
        if dest in mapped.values():
            raise ValueError(f"{path}: duplicate destination {dest}")
        mapped[src] = dest
    return cfg, mapped


def policy_for(repo, files):
    path = local(repo, POLICY)
    if not path.exists():
        dirs = ["src"] if any(p.startswith("src/") for p in files) else ["."]
        return dict(version=1, runtime=True, source_dirs=dirs, roots={})
    try:
        policy = json.loads(path.read_bytes())
        if policy["version"] != 1 or policy["runtime"] is not True or not policy["roots"]:
            raise ValueError("expected version 1 with runtime enabled and configured roots")
        if set(policy) - {"version","runtime","roots","source_dirs","runtime_inputs","evidence_path","include","exclude","threshold"}:
            raise ValueError("unknown policy setting")
        for entry in policy["roots"].values():
            local(repo, entry["path"])
            if not isinstance(entry["name"], str):
                raise ValueError("invalid callable name")
        for key in ("source_dirs", "runtime_inputs"):
            paths = policy.get(key, [])
            if not isinstance(paths, list) or key == "source_dirs" and not paths:
                raise ValueError(f"invalid {key}")
            for name in paths:
                local(repo, name)
        if "evidence_path" in policy:
            local(repo, policy["evidence_path"])
        scope({k:policy[k] for k in ("include","exclude","threshold") if k in policy})
        return policy
    except (ValueError, TypeError, KeyError, AttributeError) as exc:
        raise ValueError(f"{POLICY}: {exc}") from exc


def root_report(repo, base, head, policy, files, *, retain_roots=True):
    dirs = policy["source_dirs"]
    old = inventory(repo, base) if base != head else files
    candidates = {}
    diagnostics = []
    _, selected = scope({"include":policy.get("include", dirs), "exclude":policy.get("exclude", [])})

    def resolve(sources, path, name):
        if path not in sources:
            return "missing path"
        try:
            module_name(path, dirs)
            tree = ast.parse(git(repo, "cat-file", "blob", sources[path]))
        except (SyntaxError, ValueError) as err:
            return str(err)
        if name:
            definitions = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == name]
            if not definitions:
                return "missing top-level callable"
            if len(definitions) > 1:
                return "ambiguous top-level callable"
            module = module_name(path, dirs)
            matches = [str(Path(d) / (module.replace(".", "/") + ext)) for d in dirs for ext in (".py", "/__init__.py")]
            if sum(p in sources for p in matches) != 1:
                return "ambiguous import path"
        if not name and path.endswith("/__main__.py") and any(
                isinstance(n, ast.ImportFrom) and n.level or isinstance(n, ast.Name) and n.id in {"__package__", "__spec__"}
                for n in ast.walk(tree)):
            return "requires package execution"
        return "resolved"

    def add(path, name, command, origin, *, retained=False):
        key = (path, name)
        if key not in candidates:
            left, right = resolve(old, path, name), resolve(files, path, name)
            candidates[key] = dict(path=path, name=name, command=command, origins=[],
                                   source_dirs=[d for d in dirs if Path(path).is_relative_to(d)],
                                   base=left, head=right, in_scope=selected(path),
                                   selectable=left == right == "resolved" and (retained or selected(path)))
        candidates[key]["origins"].append(origin)

    for logical, entry in sorted(policy["roots"].items()):
        add(entry["path"], entry["name"], logical, "configured root " + logical, retained=retain_roots)
    try:
        scripts = tomllib.loads((blob(repo, head, "pyproject.toml") or b"").decode()).get("project", {}).get("scripts", {})
    except ValueError as exc:
        raise ValueError(f"pyproject.toml: {exc}") from exc
    for command, target in sorted(scripts.items()):
        mod, _, name = target.partition(":")
        paths = {str(Path(d) / (mod.replace(".", "/") + suffix))
                 for d in dirs for suffix in (".py", "/__init__.py")} & files.keys()
        if len(paths) == 1 and name.isidentifier():
            add(paths.pop(), name, command, "pyproject.toml [project.scripts] " + command)
        else:
            diagnostics.append(f"{command}: ambiguous or unsupported target {target} ({sorted(paths)})")
    for path in sorted(files):
        if path.endswith("/__main__.py") and any(Path(path).is_relative_to(d) for d in dirs):
            try:
                mod = module_name(path, dirs).removesuffix(".__main__")
            except ValueError as err:
                diagnostics.append(str(err))
                continue
            add(path, "", "python -m " + mod, "tracked package __main__")
    for path in workflows(repo, head):
        body = blob(repo, head, path, True).decode()
        for command in python_invocations(body):
            if re.fullmatch(r"python3? [\w./-]+\.py", command) and command.split()[1] in files:
                add(command.split()[1], "", command, path)
            else:
                diagnostics.append(f"{path}: unsupported invocation {command}")
    return list(candidates.values()), diagnostics


def python_invocations(body):
    """Literal one-command YAML run steps, including indented script blocks."""
    block = None
    for line in body.splitlines():
        indent = len(line) - len(line.lstrip())
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if block is not None and indent <= block:
            block = None
        match = re.fullmatch(r"(?:- )?run:\s*(.*)", stripped)
        if match:
            stripped = match[1].strip()
            if stripped in {"|", "|-", ">"}:
                block = indent
                continue
            if stripped[:1] in {"'", '"'} and stripped.endswith(stripped[0]):
                stripped = stripped[1:-1]
        elif block is None:
            continue
        if re.match(r"python3?\s", stripped):
            try:
                yield " ".join(shlex.split(stripped, comments=True))
            except ValueError:
                yield stripped


def workflows(repo, rev):
    names = git(repo, "ls-tree", "-rz", "--name-only", rev, "--", ".github/workflows")
    return sorted(os.fsdecode(n) for n in names.split(b"\0") if n and
                  Path(os.fsdecode(n)).parent == Path(".github/workflows") and n.endswith((b".yml", b".yaml")))


def check_files(repo, rev, name, pairs):
    for path, reference in pairs:
        current = local(repo, path)
        stored = blob(repo, rev, path)
        if stored is None:
            state = "manual" if current.exists() else "missing"
            return dict(name=name, state=state, path=path, reason="absent from committed installation")
        if not current.is_file() or current.read_bytes() != stored:
            return dict(name=name, state="manual", path=path, reason="checkout differs from committed file")
        if reference is not None:
            if not reference.is_file() or reference.resolve().is_relative_to(repo):
                return dict(name=name, state="manual", path=path, reason="independent release reference unavailable")
            expected = reference.read_bytes()
            matches = hashlib.sha256(stored).hexdigest().encode() == expected if reference.suffix == ".sha256" else stored == expected
            if not matches:
                return dict(name=name, state="stale", path=path, reason="differs from trusted release")
    return dict(name=name, state="present", path=pairs[0][0], reason="verified committed installation")


def inspect_project(project: Path, target: str, release=RELEASE) -> dict:
    repo = project.resolve()
    if Path(git(repo, "rev-parse", "--show-toplevel").decode().strip()).resolve() != repo:
        raise ValueError("--project must name the Git root")
    tip = resolve_target(repo, target)
    head = commit(repo, "HEAD")
    base = merge_base(repo, tip, head)
    cfg, mapped = read_config(repo)
    files = inventory(repo, head)
    policy = policy_for(repo, files)
    reference_unit = release / "skills/commit-checks"
    actual_unit, actual_worker = pinned_locations(repo, head)
    unit = actual_unit or mapped.get("skills/commit-checks", ".devtools/commit-checks")
    worker = actual_worker or mapped.get(WORKER, "scripts/python_reach.py")
    checks = [check_files(repo, head, "policy", [(POLICY, None)]),
              check_files(repo, head, "verifier", [(unit + "/scripts/" + n, reference_unit/"scripts"/n) for n in VERIFIER_FILES]),
              check_files(repo, head, "worker", [(str(Path(worker).with_suffix(ext)), (release/WORKER).with_suffix(ext))
                                                 for ext in (".py",".orm.json")])]
    paths, _, settings = locations(repo)
    docs = str(safe(settings[INDEX].get("docs_dir", "docs/components")) / "COMPONENTS.md")
    checks.append(check_files(repo, head, "index", [(str(paths[INDEX].relative_to(repo)), release/INDEX), (docs, None)]))
    mode, providers = project_route(repo)
    if not mode and "skills/milestone/process-phase" in mapped:
        mode = "milestone"  # A standalone sync can omit the routing companion.
    if not mode and len(providers) == 1:
        mode = "phase" if "dvtp" in providers else "milestone"
    # A bundled roadmap implementation is not evidence of milestone wiring.
    if mode == "milestone" or paths[PHASE] is None:
        phase_check = dict(name="phase", state="missing",
                           path=mapped.get("skills/milestone/process-phase", "skills/process-milestone-phase"))
    else:
        phase = str(paths[PHASE].relative_to(repo))
        if (release/".claude-plugin/plugin.json").is_file():
            ref = reference_unit/"references/phase_tool.sha256"
        else:
            ref = release/PHASE
        phase_check = check_files(repo, head, "phase", [(phase, ref)])
    if phase_check["state"] == "missing":
        if mode == "milestone":
            phase_check.update(state="manual", reason="milestone skill instructs begin and completion; procedural wiring")
        else:
            preference = local(repo, ".devtools/reach-upgrade.json")
            choice = json.loads(preference.read_bytes()) if preference.exists() else {}
            committed_choice = blob(repo, head, ".devtools/reach-upgrade.json")
            standalone = (choice.get("standalone") is True and committed_choice == preference.read_bytes()
                          and not any("process-phase" in key for key in mapped) and not mode)
            phase_check.update(state="inapplicable" if standalone else "manual",
                               reason="explicit standalone checks" if standalone else "verify phase workflow selection")
    checks.append(phase_check)
    workflow = reference_unit/"references/components-check.yml"
    if not workflow.is_file():
        workflow = release/WORKFLOW
    listed = workflows(repo, head)
    rows = [check_files(repo, head, "pr", [(p, workflow)]) for p in listed]
    pr = next((r for r in rows if r["state"] == "present"), None)
    if pr and unit != ".devtools/commit-checks":
        pr.update(state="manual", reason="workflow runner differs from verifier destination")
    checks.append(pr or dict(name="pr", state="manual" if listed else "missing",
                             path=", ".join(listed) or ".github/workflows/components-check.yml",
                             reason="no recognized committed PR range workflow"))
    candidates, diagnostics = root_report(repo, base, head, policy, files)
    if checks[0]["state"] == "present" and any(
            not r["selectable"] and any(origin.startswith("configured root ") for origin in r["origins"])
            for r in candidates):
        checks[0].update(state="manual", reason="configured root needs resolution at both revisions")
    specific = checks[:3]
    states = {row["state"] for row in checks}
    state = ("inapplicable" if not files else "ready" if states <= {"present","inapplicable"}
             else "missing" if all(r["state"] == "missing" for r in specific) else "partial")
    from reach_adopt import preference
    next_actions = (["reconsider"] if preference(repo).get("declined") else [] if state == "inapplicable"
                    else ["run-trial"] if policy["roots"] else ["select-roots","decline"])
    return dict(version=1, state=state, next_actions=next_actions, target=tip, base=base, head=head, checks=checks,
                source_dirs=policy["source_dirs"], include=policy.get("include", policy["source_dirs"]),
                exclude=policy.get("exclude", []), threshold=policy.get("threshold", 30),
                candidates=candidates, diagnostics=diagnostics, declined=cfg.get("declined", []))


def inspect_dispatch(project, inspection, command, python):
    """Use the existing worker on a disposable snapshot of the inspected Git tree."""
    candidates = [row for row in inspection["candidates"] if row["selectable"] and row["command"] == command]
    if len(candidates) != 1:
        raise ValueError("choose one unambiguous command from the selectable roots")
    candidate = candidates[0]
    dirs = inspection["source_dirs"]
    path, name = candidate["path"], candidate["name"]
    head = inspection["head"]
    with tempfile.TemporaryDirectory(prefix="dvt-dispatch-") as directory:
        root = Path(directory).resolve() / "sources"
        snap = Snapshot(project, head, root, dirs, [])
        for source_dir in dirs:
            (root / safe(source_dir)).mkdir(parents=True, exist_ok=True)
        request = dict(root=str(snap.root), source_dir=snap.dirs, mode="candidates", profile="selected",
                       context=None, target=None, console=[], suggest_context=True,
                       entry=[module_name(path, dirs) + ":" + name] if name else [], script=[] if name else [path])
        result = execute(python or python_for_gnd(), worker_path(), request, snap.root)
    if result["status"] != "complete":
        raise ValueError(result["reason"])
    return dict(revision=head, command=command, query=result)


def inspect_with_dispatch(project, target, command, python):
    report = inspect_project(project, target)
    commands = sorted({row["command"] for row in report["candidates"] if row["selectable"]})
    report["dispatch_context_help"] = dict(roots=commands, option="--dispatch-root COMMAND")
    if command is not None:
        report["dispatch"] = inspect_dispatch(project, report, command, python)
    return report


def token_backfill(project):
    """Require verified usage replay when the local owner opted in."""
    selected = subprocess.run(
        ["git", "-C", project, "config", "--local", "--no-includes", "--null", "--get-all",
         "devtools.usageBackfill"],
        capture_output=True, check=False,
    )
    if selected.returncode == 1 and not selected.stderr:
        return {"status": "not-opted-in"}
    if selected.returncode or selected.stdout.count(b"\0") != 1:
        raise ValueError("token accounting backfill needs one Git-local devtools.usageBackfill setting")
    config = os.fsdecode(selected.stdout[:-1])
    script = RELEASE / "skills/coders/scripts/usage_accounting.py"
    if not script.is_file():
        raise ValueError("token accounting backfill requires the updated plugin or dev-tools checkout")
    completed = subprocess.run(
        [sys.executable, "-I", script, "backfill", "--repo", project, "--config", config],
        capture_output=True, check=False,
    )
    if completed.returncode:
        raise ValueError("token accounting backfill failed: " + os.fsdecode(completed.stderr).strip())
    result = json.loads(completed.stdout)
    if result.get("status") != "verified":
        raise ValueError("token accounting backfill did not return a verified report")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["inspect","enable","decline","reconsider","advice","post-upgrade"])
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--target")
    parser.add_argument("--workflow", choices=("phase", "milestone"), help="inspect selected client releases")
    parser.add_argument("--codex-root", type=Path, help="trusted Codex plugin or dev-tools source")
    parser.add_argument("--claude-root", type=Path, help="trusted Claude plugin or dev-tools source")
    parser.add_argument("--dispatch-root", metavar="COMMAND", help="suggest dispatch context for a selected committed root")
    parser.add_argument("--gnd-python", help="Python with GND installed for --dispatch-root")
    parser.add_argument("--root", action="append", default=[], help="command, or logical=path.py:callable")
    parser.add_argument("--include-path", action="append", default=[], help="additional proposed file")
    parser.add_argument("--previous-release", type=Path)
    parser.add_argument("--reference-release", type=Path, help="release files to compare during sync advice")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.dispatch_root is not None and args.command != "inspect":
        parser.error("--dispatch-root applies only to inspect")
    if args.gnd_python and args.dispatch_root is None:
        parser.error("--gnd-python requires --dispatch-root")
    if args.reference_release and args.command != "advice":
        parser.error("--reference-release applies only to advice")
    releases = {key: path for key, path in (("codex", args.codex_root), ("claude", args.claude_root))
                if path is not None}
    if args.workflow or releases:
        if (args.command != "inspect" or not args.workflow or not args.target or not releases
                or args.dispatch_root is not None or args.root or args.include_path or args.previous_release):
            parser.error("client inspection requires inspect, a workflow, a target and selected release roots")
        # Separate, read-only mode. Never resolve a project command or run dispatch probes.
        import feature_choices
        try:
            report = feature_choices.inspect_upgrade(args.project, args.workflow, args.target, releases)
        except feature_choices.AUDIT["ERRORS"]:
            parser.exit(2, "upgrade refused: invalid feature input or unsafe path\n")
        print(json.dumps(report, indent=2))
        return 0 if report["ok"] else 1
    from reach_adopt import SelectionRequired, enable, preference, set_declined
    project = args.project.resolve()
    try:
        if args.command == "advice":
            if preference(project).get("declined"):
                if args.json:
                    print(json.dumps(dict(status="declined", next_actions=["reconsider"])))
                return 0
            release = args.reference_release.resolve() if args.reference_release else RELEASE
            report = inspect_project(project, commit(project,"HEAD"), release)
            if args.json:
                print(json.dumps(report))
                return 0
            needs_setup = any(r["state"] != "present" for r in report["checks"] if r["name"] != "phase")
            if report["state"] != "inapplicable" and needs_setup:
                # The sync source can be a disposable checkout of the delivered commit.
                script = Path(__file__).resolve() if release == RELEASE else "skills/commit-checks/scripts/reach_upgrade.py"
                location = "" if release == RELEASE else " from a checkout of the delivered release"
                print(f"Reachability {report['state']}. Inspect entry points{location} with {sys.executable} {script} inspect --project {project} --target <remote/branch-or-full-SHA>.")
            return 0
        if args.command == "post-upgrade":
            result = {"token_backfill": token_backfill(project)}
        elif args.command in {"decline","reconsider"}:
            result = set_declined(project, args.command == "decline")
        else:
            target = args.target
            if not target and os.environ.get("GITHUB_EVENT_NAME") == "pull_request":
                event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_bytes())
                target = event["pull_request"]["base"]["sha"]
            if not target:
                raise ValueError("supply --target remote/branch or a full offline commit")
            result = (inspect_with_dispatch(project, target, args.dispatch_root, args.gnd_python) if args.command == "inspect" else
                      enable(project,target,args.root,args.include_path,args.previous_release))
    except SelectionRequired as exc:
        print(json.dumps(dict(status="action-required", selectable=exc.args[0], next_actions=["select-roots","decline"],
                              instruction="Supply --root COMMAND or --root logical=path.py:callable.")))
        return 3
    except (ValueError, KeyError, OSError, TypeError, AttributeError, subprocess.TimeoutExpired) as exc:
        parser.exit(2, f"upgrade refused: {exc}\n")
    print(json.dumps(result, indent=2))
    return 0 if result.get("ok", True) else 1


if __name__ == "__main__":
    sys.exit(main())
