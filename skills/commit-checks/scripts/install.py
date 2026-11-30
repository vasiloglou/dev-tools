#!/usr/bin/env python3
"""Install the local Git hook, or report this checkout's hook and GND readiness."""
import argparse
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import tomllib


UNIT = Path(__file__).resolve().parents[1]
DEFAULT = Path(".devtools/commit-checks")
ORIGIN = "skills/commit-checks"
RUNTIME = ("hooks/pre-commit", "scripts/check.py", "scripts/install.py")


def git(root, *args, optional=False):
    result = subprocess.run(["git", "-C", root, *args], capture_output=True)
    if optional and result.returncode == 1:
        return None
    if result.returncode:
        raise ValueError(os.fsdecode(result.stderr).strip() or f"git {args[0]} exited {result.returncode}")
    return os.fsdecode(result.stdout).removesuffix("\n")


def unit_location(root):
    """The project's delivered unit, or the default location and whether it was adopted."""
    if UNIT == root / ORIGIN:
        return UNIT, True
    receipt = root / ".devtools-receipt.json"
    if receipt.is_file():
        for name, record in json.loads(receipt.read_bytes())["files"].items():
            if record.get("origin") == ORIGIN + "/scripts/install.py":
                return root / Path(name).parents[1], True
    config = root / ".devtools.toml"
    if config.is_file():
        for unit in tomllib.loads(config.read_text(encoding="utf-8")).get("sync", []):
            if unit.get("source") == ORIGIN:
                return root / unit["dest"], True
    if (root / ORIGIN / "scripts/install.py").is_file():
        return root / ORIGIN, True
    return root / DEFAULT, (root / DEFAULT / "scripts/install.py").is_file()


def gnd_rows(root, passive=False):
    checker = Path(__file__).with_name("check.py")
    result = subprocess.run([sys.executable, "-I", checker, "--doctor-gnd", "--root", root,
                             *(["--passive"] if passive else [])],
                            capture_output=True, text=True)
    if result.returncode:
        raise ValueError(result.stderr.strip() or result.stdout.strip() or "GND requirements could not be inspected")
    info = json.loads(result.stdout)
    if not info["required"]:
        return []
    return [{"name": "GND", "ok": info["ok"], "detail": info["detail"], "fix": info.get("fix", "")}]


def install(root, *, doctor=False, passive=False):
    top = Path(git(root, "rev-parse", "--show-toplevel")).resolve()
    unit, adopted = unit_location(root)
    if unit.resolve() != unit or not unit.is_relative_to(root) or unit == root:
        raise ValueError("the commit-checks unit must be a directory inside the project without symbolic links")
    hooks = unit / "hooks"
    active = Path(git(root, "rev-parse", "--path-format=absolute", "--git-path", "hooks"))
    configured = git(root, "config", "--get", "core.hooksPath", optional=True)
    uses_unit = configured is not None and active.resolve() == hooks
    hook = hooks / "pre-commit"
    if doctor:
        rows = []
        if adopted:
            ok = uses_unit and hook.is_file() and os.access(hook, os.X_OK) and (unit / "scripts/check.py").is_file()
            command = ["python3", str(unit.relative_to(top) / "scripts/install.py")]
            if root != top:
                command.extend(["--root", str(root.relative_to(top))])
            rows.append({"name": "commit hook", "ok": ok, "detail": "active" if ok else "not installed in this clone",
                         "fix": "" if ok else shlex.join(command)})
        print(json.dumps(rows + gnd_rows(root, passive)))
        return 0
    if not uses_unit and (configured is not None or (active.is_dir() and any(
            not h.name.endswith(".sample") and h.is_file() and os.access(h, os.X_OK) for h in active.iterdir()))):
        checker = unit / "scripts/check.py" if (unit / "scripts/check.py").is_file() else UNIT / "scripts/check.py"
        manual = checker.relative_to(top) if checker.is_relative_to(top) else checker
        print(f"Existing Git hooks at {active}. Add this line to your pre-commit hook:")
        print(shlex.join(["python3", str(manual), "--root", str(root.relative_to(top)), "--staged"]) + " || exit $?")
        return 1
    if unit != UNIT:
        if not unit.exists():
            unit.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=unit.parent) as temp:
                staged = Path(temp) / "unit"
                for name in RUNTIME:
                    (staged / name).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(UNIT / name, staged / name)
                staged.rename(unit)
        elif not all((unit / n).is_file() and (unit / n).resolve() == unit / n
                     and (unit / n).read_bytes() == (UNIT / n).read_bytes() for n in RUNTIME):
            raise ValueError(f"{unit} has different files; update the delivered unit before installing")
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
    parser.add_argument("--doctor", action="store_true", help="inspect without installing and print JSON rows")
    parser.add_argument("--passive", action="store_true", help="inspect without starting a custom GND command")
    args = parser.parse_args()
    try:
        return install(args.root.resolve(), doctor=args.doctor, passive=args.passive)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
        print(f"commit checks: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
