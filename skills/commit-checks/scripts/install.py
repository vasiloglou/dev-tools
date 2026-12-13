#!/usr/bin/env python3
"""Install the local Git hook, or report this checkout's hook and GND readiness."""

import sys

if sys.version_info < (3, 11):  # toolchain minimum
    sys.stderr.write(f"{sys.argv[0]} needs Python 3.11 or newer (this is {sys.version_info[0]}.{sys.version_info[1]})\n")
    raise SystemExit(2)

import argparse
import hashlib
import json
import os
import runpy
from pathlib import Path
import shlex
import shutil
import subprocess
import tempfile
import tomllib


UNIT = Path(__file__).resolve().parents[1]
DEFAULT = Path(".devtools/commit-checks")
ORIGIN = "skills/commit-checks"
# The Python hook shipped before launcher support. Its shebang needs an eligible python3.
LEGACY_HOOK = "1c2310bf4d5c43c9afde6e976269c9fe00a4f8ae53b845b20add413aa8023049"
RUNTIME = ("hooks/pre-commit", "hooks/dvt-python", "scripts/check.py", "scripts/install.py", "scripts/reach_changes.py",
           "scripts/reach_evidence.py", "scripts/reach_evidence.orm.json", "scripts/reach_probe.py", "scripts/reach_gate.py",
           "scripts/python_contracts.py")


def git(root, *args, optional=False):
    result = subprocess.run(["git", "-C", root, *args], capture_output=True)
    if optional and result.returncode == 1:
        return None
    if result.returncode:
        raise ValueError(os.fsdecode(result.stderr).strip() or f"git {args[0]} exited {result.returncode}")
    return os.fsdecode(result.stdout).removesuffix("\n")


def unit_location(root):
    """The unit location and how the project acquired it."""
    if UNIT == root / ORIGIN:
        return UNIT, "source"
    receipt = root / ".devtools-receipt.json"
    if receipt.is_file():
        for name, record in json.loads(receipt.read_bytes())["files"].items():
            if Path(record.get("origin") or ".") == Path(ORIGIN, "scripts/install.py"):
                return root / Path(name).parents[1], "sync"
    config = root / ".devtools.toml"
    if config.is_file():
        for unit in tomllib.loads(config.read_text(encoding="utf-8")).get("sync", []):
            if Path(unit.get("source") or ".") == Path(ORIGIN):
                return root / unit["dest"], "sync"
    if (root / ORIGIN / "scripts/install.py").is_file():
        return root / ORIGIN, "source"
    return root / DEFAULT, "local" if (root / DEFAULT / "scripts/install.py").is_file() else ""


def gnd_rows(root, passive=False):
    checker = Path(__file__).with_name("check.py")
    result = subprocess.run([sys.executable, "-I", checker, "--doctor-gnd", "--root", root,
                             *(["--passive"] if passive else [])],
                            capture_output=True, text=True)
    if result.returncode:
        raise ValueError(result.stderr.strip() or result.stdout.strip() or "GND requirements could not be inspected")
    info = json.loads(result.stdout)
    revision = info.get("revision")
    if not (info["required"] or revision):
        return []
    detail = info["detail"]
    if revision:
        observed = revision["observed"] or "unknown"
        detail += (f"; revision {revision['state']} (tested {revision['tested']}, observed {observed}, "
                   f"{revision['source']})")
    return [{"name": "GND", "ok": info["ok"], "detail": detail, "fix": info.get("fix", "")}]


def delivery_sources(origin, adoption):
    sources = {Path(name): origin / name for name in RUNTIME}
    plugin = origin.parents[1]
    manifest = Path(".claude-plugin/plugin.json")
    if adoption not in {"sync", "source"} and origin.parent.name == "skills" and (plugin / manifest).is_file():
        # These are the plugin tools that the staged and range runners need in
        # the judged tree. Never copy local settings or interpreter caches.
        package = [plugin / manifest]
        for pattern in ("skills/components/scripts/*.py", "skills/components/scripts/*.orm.json", "skills/components/references/*-rules.json",
                        "skills/workflow-routing/scripts/setup.py", "skills/workflow-routing/scripts/hook_setup.py",
                        "skills/process-phase/scripts/*.py", "skills/process-phase/scripts/gates.json",
                        "skills/process-phase/references/*.md", "skills/process-phase/templates/**/*.md",
                        "skills/process-phase/templates/**/*.txt"):
            package.extend(plugin.glob(pattern))
        for src in package:
            sources[Path("plugin") / src.relative_to(plugin)] = src
    return sources


def deliver(unit, adoption):
    if unit == UNIT:
        return
    sources = delivery_sources(UNIT, adoption)
    if unit.exists():
        for name, src in sources.items():
            dest = unit / name
            if dest.resolve() != dest or not dest.is_file() or dest.read_bytes() != src.read_bytes():
                raise ValueError(f"{dest} differs from the delivered file; update the unit before installing")
        return
    unit.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=unit.parent) as temp:
        staged = Path(temp) / "unit"
        for name, src in sources.items():
            (staged / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, staged / name)
        staged.rename(unit)


def readiness_report(root, target, hook_state, detail, fix):
    """Inspect a working clone without running its checks or changing Git configuration."""
    checker = runpy.run_path(str(Path(__file__).with_name("check.py")))
    head = git(root, "rev-parse", "--verify", "--quiet", "HEAD", optional=True)
    if head is None:
        branch = git(root, "symbolic-ref", "--quiet", "HEAD", optional=True)
        if not branch or target not in {"HEAD", branch, branch.removeprefix("refs/"), branch.removeprefix("refs/heads/")}:
            raise ValueError("the readiness target needs a commit or the current unborn branch")
        revision, base = None, []
    else:
        revision = git(root, "rev-parse", "--verify", "--end-of-options", target + "^{commit}")
        base = git(root, "merge-base", "--all", revision, "HEAD").splitlines()
    status = checker["reachability_status"](root, base, working=True)
    if status["state"] == "not_enabled" and revision:
        upgrade = Path(__file__).with_name("reach_upgrade.py")
        status["inspect"] = shlex.join([sys.executable, str(upgrade), "inspect", "--project", str(root),
                                        "--target", revision])
    scripts, selected, settings, config, _, _ = checker["requirements"](root)
    index = checker["INDEX"]
    rules = checker["RULES"]
    return {"hook": {"state": hook_state, "detail": detail, "fix": fix},
            "checks": {"index": {"configured": (scripts[index].is_file() or index in selected
                                                or settings[index].get("require_search", False)),
                                 "installed": scripts[index].is_file()},
                       "project_rules": {"configured": config.get("project_rules", False),
                                         "installed": scripts[rules].is_file()}},
            "reachability": status}


def managed_hook_readiness(hook, legacy_works):
    """Only acknowledge a known launcher or legacy hook that can dispatch its checker."""
    shipped = UNIT / "hooks/pre-commit"
    content = hook.read_bytes()
    if hashlib.sha256(content).hexdigest() == LEGACY_HOOK:
        return legacy_works
    return content == shipped.read_bytes() and os.access(hook.with_name("dvt-python"), os.X_OK)


def update_hint(root, target, adoption):
    if adoption == "sync":
        return "refresh the synced commit-checks unit with " + shlex.join(
            ["devtools-sync", "apply", "--project", str(root)])
    if adoption == "source":
        return "restore the tracked hook and executable launcher from this release"
    upgrade = UNIT / "scripts/reach_upgrade.py"
    command = [sys.executable, str(upgrade), "inspect", "--project", str(root), "--target", target]
    return "inspect the delivered-unit upgrade with " + shlex.join(command)


def report_hook(root, hook, checker, *, target, passive, adoption, managed, manual, conflict,
                legacy_works):
    """Report the observed hook using the doctor or phase-entry result contract."""
    active, existing, line, outdated = conflict
    installed = managed and hook.is_file() and os.access(hook, os.X_OK) and checker.is_file()
    ok = installed and (target is None or managed_hook_readiness(hook, legacy_works))
    command = [sys.executable, str(UNIT / "scripts/install.py"), "--root", str(root)]
    detail = "active" if ok else "not installed in this clone"
    fix = shlex.join(command)
    if installed and not ok:
        detail = "installed hook uses an outdated or unavailable launcher"
        fix = update_hint(root, target, adoption)
    if active is not None:
        detail = "manual invocation present" if manual else f"existing Git hooks at {active}"
        if checker.is_file():
            fix = (f"replace the old invocation in {existing} with: {line}" if outdated
                   else f"add to {existing}: {line}")
    if ok or manual:
        fix = ""
    if target is not None:
        state = "managed" if ok else "manual" if manual else "outdated" if installed else "missing"
        print(json.dumps(readiness_report(root, target, state, detail, fix)))
        return 0 if ok or manual else 1
    rows = [{"name": "commit hook", "ok": ok or manual, "detail": detail, "fix": fix}] if adoption else []
    print(json.dumps(rows + gnd_rows(root, passive)))
    return 0


def install(root, *, doctor=False, passive=False, after_sync=False, prepare_manual=False, target=None):
    top = Path(git(root, "rev-parse", "--show-toplevel")).resolve()
    unit, adoption = unit_location(root)
    if unit.resolve() != unit or not unit.is_relative_to(root) or unit == root:
        raise ValueError("the commit-checks unit must be a directory inside the project without symbolic links")
    hooks = unit / "hooks"
    active = Path(git(root, "rev-parse", "--path-format=absolute", "--git-path", "hooks"))
    configured = git(root, "config", "--get", "core.hooksPath", optional=True)
    uses_unit = configured is not None and active.resolve() == hooks
    hook = hooks / "pre-commit"
    checker = unit / "scripts/check.py"
    tail = [str(checker.relative_to(top)), "--root", str(root.relative_to(top)), "--staged"]
    launcher = hooks / "dvt-python"
    launcher_path = "./" + launcher.relative_to(top).as_posix()
    line = shlex.join([launcher_path, *tail]) + " || exit $?"
    legacy_line = shlex.join(["python3", *tail]) + " || exit $?"
    python = shutil.which("python3")
    legacy_works = False
    if python:
        legacy_works = subprocess.run([python, "-I", "-c", "import sys; sys.exit(sys.version_info < (3, 11))"],
                                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10).returncode == 0
    existing = active / "pre-commit"
    conflict = not uses_unit and (configured is not None or (active.is_dir() and any(
        not h.name.endswith(".sample") and h.is_file() and os.access(h, os.X_OK) for h in active.iterdir())))
    manual = False
    outdated = False
    if conflict and checker.is_file() and existing.is_file() and not existing.is_symlink() and os.access(existing, os.X_OK):
        lines = existing.read_bytes().splitlines()
        has_legacy = os.fsencode(legacy_line) in lines
        outdated = has_legacy and not legacy_works
        manual = not outdated and ((os.fsencode(line) in lines and os.access(launcher, os.X_OK)) or has_legacy)
    if doctor or target is not None:
        details = (active if conflict else None, existing, line, outdated)
        return report_hook(root, hook, checker, target=target, passive=passive, adoption=adoption,
                           managed=uses_unit, manual=manual, conflict=details, legacy_works=legacy_works)
    if prepare_manual:
        deliver(unit, adoption)
        print(line)
        return 0
    if conflict:
        if manual:
            print(f"The manual invocation is present in {existing}")
        else:
            if not checker.is_file():
                print("Prepare the checker first: " + shlex.join([sys.executable, str(UNIT / "scripts/install.py"),
                      "--root", str(root), "--prepare-manual"]))
            if outdated:
                print(f"Replace the old Python invocation in {existing}:")
            else:
                print(f"Existing Git hooks at {active}. Add this line to your pre-commit hook:")
            print(line)
        if not manual and not after_sync:
            return 1
    else:
        deliver(unit, adoption)
        if not hook.is_file() or not os.access(hook, os.X_OK):
            raise ValueError(f"{hook} is missing or is not executable")
        if not uses_unit:
            git(top, "config", "--local", "core.hooksPath", hooks.relative_to(top).as_posix())
        print(f"Git commit checks installed at {hooks.relative_to(top)}")
    for row in gnd_rows(root):
        print(f"GND: {row['detail']}" + ("" if row["ok"] else f" — {row['fix']}"))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="project root")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--after-sync", action="store_true", help="report existing hooks without failing the sync")
    mode.add_argument("--prepare-manual", action="store_true", help="deliver the checker without changing Git configuration")
    mode.add_argument("--doctor", action="store_true", help="inspect without installing and print JSON rows")
    mode.add_argument("--phase-readiness", action="store_true", help="report effective phase checks as JSON")
    parser.add_argument("--target", help="target Git ref for --phase-readiness")
    parser.add_argument("--passive", action="store_true", help="inspect without starting a custom GND command")
    args = parser.parse_args()
    if bool(args.target) != args.phase_readiness:
        parser.error("--phase-readiness requires --target REF")
    try:
        return install(args.root.resolve(), doctor=args.doctor, passive=args.passive, after_sync=args.after_sync,
                       prepare_manual=args.prepare_manual, target=args.target)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError, subprocess.TimeoutExpired) as exc:
        print(f"commit checks: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
