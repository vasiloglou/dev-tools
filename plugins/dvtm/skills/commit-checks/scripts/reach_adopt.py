"""Prepare reachability adoption in a disposable checkout before publishing verified files."""
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile

from install import delivery_sources
from reach_upgrade import (INDEX, POLICY, RELEASE, WORKER, WORKFLOW, blob, git,
                           inventory, local, locations, policy_for, project_route, read_config, root_report)

PREFERENCE = ".devtools/reach-upgrade.json"


def preference(project):
    path = local(project, PREFERENCE)
    value = json.loads(path.read_bytes()) if path.exists() else {}
    if not isinstance(value, dict) or any(type(value.get(k, False)) is not bool for k in ("declined", "standalone")):
        raise ValueError(f"{PREFERENCE}: expected boolean project choices")
    return value


def atomic(path, data, mode=0o644):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        try:
            out.write(data)
            out.flush()
            os.fchmod(out.fileno(), mode)
            os.replace(out.name, path)
        finally:
            Path(out.name).unlink(missing_ok=True)


def set_declined(project, declined):
    value = preference(project)
    if value.get("declined", False) != declined:
        atomic(local(project, PREFERENCE), (json.dumps(dict(value, declined=declined), indent=2)+"\n").encode())
    return dict(declined=declined, path=PREFERENCE)


class SelectionRequired(ValueError):
    """An otherwise valid adoption needs an owner choice of entry points."""


def select_policy(repo, base, head, choices):
    files = inventory(repo, head)
    cfg = policy_for(repo, files)
    if cfg["roots"] and choices:
        raise ValueError(f"{POLICY} already defines the roots; omit --root to retain them")
    available, _ = root_report(repo, base, head, cfg, files)
    if not cfg["roots"] and not choices:
        raise SelectionRequired([row["command"] for row in available if row["selectable"]])
    for choice in choices:
        if "=" in choice:
            label, value = choice.split("=", 1)
            path, sep, name = value.partition(":")
            local(repo, path)
            if not label or not sep or name and not name.isidentifier():
                raise ValueError(f"invalid manual root {choice}")
        else:
            label = choice
            matches = [c for c in available if c["command"] == choice or
                       "pyproject.toml [project.scripts] " + choice in c["origins"]]
            if len(matches) != 1 or not matches[0]["selectable"]:
                raise ValueError(f"unselectable root {choice}")
            path, name = matches[0]["path"], matches[0]["name"]
        if label in cfg["roots"]:
            raise ValueError(f"duplicate root {label}")
        cfg["roots"][label] = dict(path=path, name=name)
    bound, _ = root_report(repo, base, head, cfg, files, retain_roots=not choices)
    for row in bound:
        if any(o.startswith("configured root ") for o in row["origins"]) and not row["selectable"]:
            raise ValueError(f"root {row['path']}:{row['name']} needs a binding in scope at base and head")
    return cfg


def release_plugin(project):
    mode, providers = project_route(project)
    manifest = RELEASE/".claude-plugin/plugin.json"
    if manifest.is_file():
        name = json.loads(manifest.read_bytes())["name"]
        if providers and name not in providers:
            raise ValueError(f"wrong upgrade provider {name}; use {', '.join(sorted(providers))}")
        return RELEASE
    if len(providers) > 1:
        raise ValueError("run upgrade from the selected client's provider")
    name = next(iter(providers), "dvtp" if mode == "phase" else "dvtm")
    plugin = RELEASE/"plugins"/name
    if not (plugin/".claude-plugin/plugin.json").is_file():
        raise ValueError("run upgrade from an installed plugin or trusted dev-tools checkout")
    return plugin


def matches_release(data, source, previous, digests):
    return (data == source.read_bytes() or hashlib.sha256(data).hexdigest() in digests
            or (previous is not None and previous.is_file() and data == previous.read_bytes()))


def companions(project, mapped, declined, previous, plugin, historic):
    if plugin.resolve().is_relative_to(project):
        raise ValueError("run from a trusted dev-tools release outside the project")
    unit = mapped.get("skills/commit-checks", ".devtools/commit-checks")
    if previous and (not (previous/".claude-plugin/plugin.json").is_file()
                     or previous.resolve().is_relative_to(project)):
        raise ValueError("--previous-release needs a trusted external plugin directory")
    origin = plugin/"skills/commit-checks"
    template = "skills/commit-checks/references/components-check.yml"
    wanted = {}
    def add(dest, ref, owner):
        if any(Path(owner).is_relative_to(d) for d in declined):
            raise ValueError(f"{owner} declined in .devtools.toml; review this project choice")
        local(project, dest)
        if dest in wanted:
            raise ValueError(f"conflicting delivery destination {dest}")
        old = previous/ref if previous else None
        wanted[dest] = (plugin/ref, old)
    for dest, src in delivery_sources(origin, "plugin").items():
        rel = src.relative_to(plugin).as_posix()
        add(str(Path(unit)/dest), rel, rel if str(dest).startswith("plugin/skills/") else "skills/commit-checks")
    for source in (WORKER, WORKER.replace(".py",".orm.json"), INDEX):
        if source in mapped:
            add(mapped[source], source, source)
    workflow = mapped.get(WORKFLOW, ".github/workflows/components-check.yml")
    if Path(workflow).parent != Path(".github/workflows") or unit != ".devtools/commit-checks":
        raise ValueError(f"manual PR integration required for runner {unit} at {workflow}")
    # Preserve the paths of known workflows. A customized range job needs its owner's review.
    existing_workflows = []
    for path in sorted((project/".github/workflows").glob("*")):
        if path.suffix not in (".yml",".yaml"):
            continue
        raw = local(project, str(path.relative_to(project))).read_bytes()
        if matches_release(raw, plugin/template, previous/template if previous else None,
                           historic.get(template, ())):
            existing_workflows.append(str(path.relative_to(project)))
            continue
        commands = [line for line in raw.splitlines() if not line.lstrip().startswith(b"#")]
        if any(re.search(rb"(?:check\.py|\$runner)[\x22\x27]?\s+--range(?:\s|=)", line) for line in commands):
            raise ValueError(f"manual PR integration required: {path.relative_to(project)}")
    for name in existing_workflows or [workflow]:
        add(name, template, WORKFLOW)
    return wanted


def held_reader(shadow, writer, mapped, delivered, release):
    """Ask this release's reader whether it runs from a project copy that no delivery lists."""
    if writer == shadow/delivered or INDEX in mapped or not writer.is_file():
        return False
    receipt = local(shadow, ".devtools-receipt.json")
    try:
        listed = json.loads(receipt.read_bytes()).get("files", {}) if receipt.is_file() else {}
        listed.keys()
    except (ValueError, AttributeError) as exc:
        raise ValueError(f"{receipt.relative_to(shadow)}: expected an object with a files object") from exc
    if writer.relative_to(shadow).as_posix() in listed:
        return False
    kept = writer.read_bytes()
    try:
        writer.write_bytes(release)
        done = subprocess.run([sys.executable,"-I","-B",writer,"--root",shadow,"search","component","index"],
                              cwd=shadow, capture_output=True, text=True)
    finally:
        writer.write_bytes(kept)
    try:
        verdict = json.loads(done.stderr)  # the reader reports a hold on stderr
    except ValueError:
        return False
    return isinstance(verdict, dict) and verdict.get("cause") == "missing_reader"


def prepare(project, shadow, base, head, choices, previous=None):
    """Only the disposable checkout receives the policy, managed files and refreshed index."""
    project, shadow = project.resolve(), shadow.resolve()
    if preference(project).get("declined"):
        raise ValueError("project declined reachability; explicitly reconsider first")
    cfg, mapped = read_config(shadow)
    policy = select_policy(shadow, base, head, choices)
    plugin = release_plugin(shadow)
    historic = json.loads((plugin/"skills/commit-checks/references/upgrade-prior.json").read_bytes())
    wanted = companions(project, mapped, cfg.get("declined", []), previous, plugin, historic)
    for dest, (src, old) in wanted.items():
        path = local(shadow, dest)
        current = local(project, dest)
        key = str(src.relative_to(plugin))
        if current.exists() and not matches_release(current.read_bytes(), src, old, historic.get(key, ())):
            hint = (". For an unrecognized release, retry with --previous-release PATH pointing to "
                    "the exact trusted plugin outside the project" if previous is None else "")
            raise ValueError(f"{dest} differs from release; preserve and reconcile the local file{hint}")
        if current.exists() and current.stat().st_mode & 0o100 != src.stat().st_mode & 0o100:
            raise ValueError(f"{dest}: reconcile local executable mode")
        atomic(path, src.read_bytes(), src.stat().st_mode & 0o777)
    if not local(shadow, POLICY).exists():
        atomic(local(shadow, POLICY), (json.dumps(policy, indent=2)+"\n").encode())

    settings_name = ".devtools/components_index.settings.json"
    settings_file = local(shadow, settings_name)
    if INDEX not in mapped and not settings_file.exists() and not (shadow/"scripts/components_index.py").exists():
        atomic(settings_file, (json.dumps({"package_dir":policy["source_dirs"][0],
                                          "extra_source_dirs":policy["source_dirs"][1:]}, indent=2)+"\n").encode())
    paths, _, settings = locations(shadow)
    writer = paths[INDEX]
    delivered = Path(mapped.get("skills/commit-checks", ".devtools/commit-checks"))/"plugin"/INDEX
    if held_reader(shadow, writer, mapped, delivered, (plugin/INDEX).read_bytes()):
        raise ValueError(f"{writer.relative_to(shadow)} cannot read this project's component index: no delivery "
                         "lists that copy, so this release's reader stops there with missing_reader. Delete it and "
                         "any script_path setting that names it, commit, then retry. The checks then use the "
                         f"delivered reader at {delivered}")
    if not writer.is_file() or writer.read_bytes() != (plugin/INDEX).read_bytes():
        raise ValueError(f"reconcile component index writer at {writer.relative_to(shadow)}")
    for directory in [settings[INDEX].get("package_dir", "src"), *settings[INDEX].get("extra_source_dirs", [])]:
        local(shadow, directory)
    docs = str(settings[INDEX].get("docs_dir", "docs/components"))
    directory = local(shadow, docs)
    if directory == shadow or any(p.is_symlink() for p in directory.rglob("*")):
        raise ValueError(f"unsafe component index output directory {docs}")
    for cmd in ("write", "--check"):
        done = subprocess.run([sys.executable,"-I","-B",writer,"--root",shadow,cmd],
                              cwd=shadow, capture_output=True, text=True)
        if done.returncode:
            raise ValueError(f"component index {cmd} exited {done.returncode}: {done.stderr or done.stdout}")
    changed = git(shadow, "ls-files", "-mo", "--exclude-standard", "-z", "--", ":(literal)"+docs)
    generated = {os.fsdecode(p) for p in changed.split(b"\0") if p}
    return sorted({POLICY, *wanted, *generated} | ({settings_name} if settings_file.exists() else set()))


def publish(project, shadow, names, prepared_from):
    """Validate every preimage before the first replace. Completed writes are safe to retry."""
    project, shadow = project.resolve(), shadow.resolve()
    writes = []
    for name in names:
        src, dest = local(shadow, name), local(project, name)
        desired = src.read_bytes() if src.is_file() else None
        current = dest.read_bytes() if dest.is_file() else None
        if current == desired:
            continue
        if current != blob(shadow, prepared_from, name):
            raise ValueError(f"{name} changed during preparation; review the file and supply --include-path explicitly to retry")
        writes.append((name, dest, desired, src))
    for name, dest, data, source in writes:
        if data is None:
            dest.unlink()
        else:
            atomic(dest, data, source.stat().st_mode & 0o777)
    return [name for name, *_ in writes]


def snapshot(shadow, parent, names):
    """Create an immutable comparison without touching a ref or the project's index."""
    for name in names:
        if not local(shadow, name).exists() and blob(shadow, parent, name) is None:
            continue
        git(shadow, "add", "-A", "--", ":(literal)"+name)
    tree = git(shadow, "write-tree").decode().strip()
    if tree == git(shadow, "rev-parse", parent+"^{tree}").decode().strip():
        return parent
    date = git(shadow, "show", "-s", "--format=%aI", parent).decode().strip()
    env = dict(os.environ, GIT_AUTHOR_NAME="dev-tools", GIT_COMMITTER_NAME="dev-tools",
               GIT_AUTHOR_EMAIL="upgrade@invalid", GIT_COMMITTER_EMAIL="upgrade@invalid",
               GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    return git(shadow, "commit-tree", tree, "-p", parent, "-m", "project upgrade trial", env=env).decode().strip()


def overlay(project, shadow, names):
    for name in names:
        src, dest = local(project, name), local(shadow, name)
        if src.is_file():
            atomic(dest, src.read_bytes(), src.stat().st_mode & 0o777)
        elif src.exists():
            raise ValueError(f"select a file, not a directory: {name}")
        else:
            dest.unlink(missing_ok=True)


def staged_overlap(project, names):
    if not names:
        return
    paths = [":(literal)"+name for name in names]
    staged = set(git(project, "diff", "--cached", "--name-only", "-z", "--", *paths).split(b"\0"))
    dirty = set(git(project, "diff", "--name-only", "-z", "--", *paths).split(b"\0"))
    unstaged_new = set(git(project, "ls-files", "-o", "--exclude-standard", "-z", "--", *paths).split(b"\0"))
    overlap = sorted(os.fsdecode(p) for p in staged & (dirty | unstaged_new) if p)
    if overlap:
        raise ValueError("mixed staged and unstaged inputs: " + ", ".join(overlap))


def verify_base_tools(repo, base, previous):
    """Check exactly the regular blobs the base resolver would execute."""
    from reach_gate import pinned_verifier
    if blob(repo, base, POLICY) is None:
        return
    plugin = release_plugin(repo)
    prior = json.loads((plugin/"skills/commit-checks/references/upgrade-prior.json").read_bytes())
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        pinned_verifier(repo, base, root)
        for file in root.rglob("*"):
            if not file.is_file():
                continue
            name = str(file.relative_to(root))
            data = file.read_bytes()
            if (plugin/name).is_file() and data == (plugin/name).read_bytes():
                continue
            if hashlib.sha256(data).hexdigest() in prior.get(name, []):
                continue
            if previous and (previous/name).is_file() and data == (previous/name).read_bytes():
                continue
            raise ValueError(f"base verifier differs from trusted release: {name}")


def index_controls(root):
    scripts, _, settings = locations(root)
    adjacent = str(scripts[INDEX].relative_to(root).with_suffix(".settings.json"))
    catalog = str(Path(settings[INDEX].get("docs_dir", "docs/components"))/"COMPONENTS.md")
    return adjacent, catalog


def previous_bundle(project, mapped, previous):
    """An old bundle is upgrade input only when the operator supplies its exact external release."""
    if previous is None or previous.resolve().is_relative_to(project):
        return None
    unit = mapped.get("skills/commit-checks", ".devtools/commit-checks")
    manifest = ".claude-plugin/plugin.json"
    name = f"{unit}/plugin/{manifest}"
    source = previous / manifest
    installed = local(project, name)
    if not installed.is_file() or not source.is_file():
        return None
    prior = source.read_bytes()
    if installed.read_bytes() != prior:
        return None
    # Resolve historical bundle ownership as check.locations does, only after an exact match.
    owner = json.loads(prior).get("name")
    owner = {"dvt-phase": "dvtp", "dvt-milestone": "dvtm"}.get(owner, owner)
    _, providers = project_route(project)
    return name if owner in ("dvtp", "dvtm") and providers and owner not in providers else None


def proposed_index_controls(project, shadow, plugin, manifest):
    """Resolve index paths with the selected identity in the disposable checkout only.

    No bundled tool runs here. Restore the old manifest before taking the input snapshot.
    prepare() checks each old file against its trusted source before running the new writer.
    """
    path = local(shadow, manifest)
    prior = local(project, manifest).read_bytes()
    if not path.is_file() or path.read_bytes() != prior:
        raise ValueError(f"{manifest} changed; reconcile the previous release before upgrading")
    atomic(path, (plugin / ".claude-plugin/plugin.json").read_bytes())
    try:
        adjacent, catalog = index_controls(shadow)
        if local(project, adjacent).is_file() or local(shadow, adjacent).is_file():
            overlay(project, shadow, [adjacent])
            adjacent, catalog = index_controls(shadow)
        return adjacent, catalog
    finally:
        atomic(path, prior)


def enable(project, target, choices, extra, previous=None):
    from reach_gate import merge_base, run
    from reach_upgrade import resolve_target, token_backfill
    project = project.resolve()
    if Path(git(project, "rev-parse", "--show-toplevel").decode().strip()).resolve() != project:
        raise ValueError("--project must name the Git root")
    if any(os.environ.get(k) for k in ("GIT_DIR","GIT_WORK_TREE","GIT_INDEX_FILE","GIT_OBJECT_DIRECTORY","GIT_COMMON_DIR")):
        raise ValueError("run project upgrade outside an alternate Git directory or index environment")
    target = resolve_target(project, target)
    head = git(project, "rev-parse", "HEAD").decode().strip()
    base = merge_base(project, target, head)
    _, mapped = read_config(project)
    plugin = release_plugin(project)
    manifest = previous_bundle(project, mapped, previous)
    controls = {".devtools.toml", ".devtools-receipt.json", POLICY, PREFERENCE,
                ".devtools/components_index.settings.json", ".devtools/workflow-routing.json",
                ".devtools/workflow-routing/hooks.json", ".devtools/phase_tool.settings.json",
                ".claude/settings.json", ".codex/config.toml"}
    if not manifest:
        controls.update(index_controls(project))
    selected = sorted(set(extra) | {p for p in controls if local(project,p).is_file() or blob(project,head,p) is not None})
    staged_overlap(project, selected)
    with tempfile.TemporaryDirectory() as tmp:
        shadow = Path(tmp).resolve()/"project"
        git(project, "clone", "--quiet", "--shared", "--no-checkout", "--", str(project), str(shadow))
        git(shadow, "-c", "core.hooksPath=/dev/null", "checkout", "--quiet", "--detach", head)
        overlay(project, shadow, selected)
        if manifest:
            controls = proposed_index_controls(project, shadow, plugin, manifest)
            extra_inputs = [p for p in controls if local(project, p).is_file() or blob(project, head, p) is not None]
            selected = sorted(set(selected) | set(extra_inputs))
            staged_overlap(project, selected)
            overlay(project, shadow, extra_inputs)
        start = snapshot(shadow, head, selected)
        names = prepare(project, shadow, base, start, choices, previous)
        staged_overlap(project, names)
        tip = snapshot(shadow, start, names)
        inspection = inspect_proposal(shadow, target, tip)
        verify_base_tools(shadow, base, previous)
        paths = sorted(set(names + selected))
        changed = git(shadow, "diff", "--name-only", "-z", head, tip)
        included = [os.fsdecode(p) for p in changed.split(b"\0") if p]
        print("Trial inputs " + json.dumps(dict(base=base, proposed=tip, paths=included)), file=sys.stderr, flush=True)
        result = run(shadow, "pr", target, tip, None)
        report = dict(status=result["status"], ok=result["ok"], evidence_ok=result["evidence_ok"],
                      target=target, base=base, head=head, proposed=tip,
                      tree=git(shadow, "rev-parse", tip+"^{tree}").decode().strip(),
                      included=included,
                      roots=json.loads(local(shadow,POLICY).read_bytes())["roots"],
                      include=inspection["include"], exclude=inspection["exclude"],
                      checks=inspection["checks"], obligations=len(result["cumulative"]["obligations"]),
                      missing=result["cumulative"]["missing"], errors=result["cumulative"]["errors"])
        if report["ok"]:
            report["token_backfill"] = token_backfill(project)
        # Retain the exact inspected commits as unreachable Git objects, accessible by SHA.
        pack = git(shadow, "pack-objects", "--stdout", "--revs", data=f"{tip}\n^{head}\n".encode())
        git(project, "unpack-objects", "-q", data=pack)
        if git(project, "rev-parse", "HEAD").decode().strip() != head:
            raise ValueError("project HEAD moved during the trial; retry")
        staged_overlap(project, paths)
        report["written"] = publish(project, shadow, names, start) if report["ok"] else []
        return report


def inspect_proposal(shadow, target, tip):
    from reach_upgrade import inspect_project
    git(shadow, "-c", "core.hooksPath=/dev/null", "checkout", "--quiet", "--detach", tip)
    report = inspect_project(shadow, target)
    for row in report["checks"]:
        if row["name"] in {"policy", "worker", "verifier", "index", "pr"} and row["state"] != "present":
            raise ValueError(f"{row['name']} {row['state']} at {row['path']}: {row['reason']}")
    return report
