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
                           inventory, local, locations, policy_for, read_config, root_report)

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


def select_policy(repo, base, head, choices):
    files = inventory(repo, head)
    cfg = policy_for(repo, files)
    if cfg["roots"] and choices:
        raise ValueError(f"{POLICY} already defines the roots; omit --root to retain them")
    if not cfg["roots"] and not choices:
        raise ValueError("select at least one --root command or logical=path.py:callable")
    available, _ = root_report(repo, base, head, cfg, files)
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
    bound, _ = root_report(repo, base, head, cfg, files)
    for row in bound:
        if any(o.startswith("configured root ") for o in row["origins"]) and not row["selectable"]:
            raise ValueError(f"root {row['path']}:{row['name']} needs a binding in scope at base and head")
    return cfg


def release_plugin(mapped):
    if (RELEASE/".claude-plugin/plugin.json").is_file():
        return RELEASE
    name = "dvt-phase" if "skills/phase/process-phase" in mapped else "dvt-milestone"
    plugin = RELEASE/"plugins"/name
    if not (plugin/".claude-plugin/plugin.json").is_file():
        raise ValueError("run upgrade from an installed plugin or trusted dev-tools checkout")
    return plugin


def companions(project, mapped, declined, previous):
    plugin = release_plugin(mapped)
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
    # Preserve an existing renamed range job. A customized range job needs its owner's review.
    for path in sorted((project/".github/workflows").glob("*")):
        if path.suffix not in (".yml",".yaml"):
            continue
        raw = local(project, str(path.relative_to(project))).read_bytes()
        if raw == (plugin/template).read_bytes():
            workflow = str(path.relative_to(project))
            continue
        commands = [line for line in raw.splitlines() if not line.lstrip().startswith(b"#")]
        if any(re.search(rb"(?:check\.py|\$runner)[\x22\x27]?\s+--range(?:\s|=)", line) for line in commands):
            raise ValueError(f"manual PR integration required: {path.relative_to(project)}")
    add(workflow, template, WORKFLOW)
    return wanted


def prepare(project, shadow, base, head, choices, previous=None):
    """Only the disposable checkout receives the policy, managed files and refreshed index."""
    project, shadow = project.resolve(), shadow.resolve()
    if preference(project).get("declined"):
        raise ValueError("project declined reachability; explicitly reconsider first")
    cfg, mapped = read_config(shadow)
    policy = select_policy(shadow, base, head, choices)
    wanted = companions(project, mapped, cfg.get("declined", []), previous)
    plugin = release_plugin(mapped)
    historic = json.loads((plugin/"skills/commit-checks/references/upgrade-prior.json").read_bytes())
    for dest, (src, old) in wanted.items():
        path = local(shadow, dest)
        current = local(project, dest)
        if current.exists() and current.read_bytes() != src.read_bytes():
            key = str(src.relative_to(plugin))
            digest = hashlib.sha256(current.read_bytes()).hexdigest()
            if digest not in historic.get(key, []) and (not old or not old.is_file() or current.read_bytes() != old.read_bytes()):
                raise ValueError(f"{dest} differs from release; preserve and reconcile the local file")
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
    if not writer.is_file() or writer.read_bytes() != (release_plugin(mapped)/INDEX).read_bytes():
        raise ValueError(f"reconcile component index writer at {writer.relative_to(shadow)}")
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
            raise ValueError(f"{name} changed during preparation; retry with the current checkout")
        writes.append((name, dest, desired, src))
    for name, dest, data, source in writes:
        if data is None:
            dest.unlink()
        else:
            atomic(dest, data, source.stat().st_mode & 0o777)
    return [name for name, *_ in writes]
