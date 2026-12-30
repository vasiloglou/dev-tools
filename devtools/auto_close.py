"""Run the two installed offline auto-close cases against this checkout or release export."""

import ast
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
PROVIDERS = ("dvtm", "dvtp")
STAGES = ["plan", "phase-1", "phase-1-retry", "phase-2", "close"]
NODES = tuple(f"tests/test_auto_close.py::test_auto_close[{side}]" for side in PROVIDERS)
SUMMARY = "auto close: dvtm dvtp, 1 prompt each, 4 reviews each, 2 verified, 0 skipped"

# Release exports both packages separately. Include lazy imports and collection data here.
INPUTS = (
    "devtools/auto_close.py",
    "devtools/plugin_parity.py",
    "devtools/sync.py",
    "tests/fixture_git.py",
    "tests/test_auto_close.py",
    "tests/test_auto_close_runner.py",
    "tests/test_capture_upgrade.py",
    "tests/test_milestone_actions.py",
    "tests/test_milestone_grants.py",
    "tests/test_milestone_permissions_journey.py",
    "tests/test_objective_coverage.py",
    "tests/test_ontology_admission.py",
    "tests/test_review_tool.py",
    "tests/test_tools.py",
    "tests/test_usage_capture.py",
    ".planning/milestones/delegated-token-accounting/notes/phase-1/cases.json",
    ".planning/milestones/delegated-token-accounting/notes/phase-2/cases.json",
)


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate receipt field {key!r}")
        result[key] = value
    return result


def validate_receipt(provider, receipt):
    """Raise ValueError for anything short of the fixture's complete verified close."""
    expected = dict(version=1, provider=provider, prompts=1, reviews=4, stages=STAGES,
                    coverage_failure="O1: missing result row")
    hashes = {"record_sha256": r"[0-9a-f]{64}", "revision": r"[0-9a-f]{40}(?:[0-9a-f]{24})?"}
    if provider not in PROVIDERS or not isinstance(receipt, dict) or receipt.keys() != expected.keys() | hashes.keys():
        raise ValueError(f"{provider}: unexpected provider or receipt fields")
    for key, value in expected.items():
        if type(receipt[key]) is not type(value) or receipt[key] != value:
            raise ValueError(f"{provider}: expected {key}={value!r}")
    for key, pattern in hashes.items():
        value = receipt[key]
        if not isinstance(value, str) or not re.fullmatch(pattern, value) or not value.strip("0"):
            raise ValueError(f"{provider}: invalid close {key}")


def validate_reports(folder):
    if {p.name for p in folder.iterdir()} != {f"{side}.json" for side in PROVIDERS}:
        raise ValueError("expected exactly dvtm.json and dvtp.json in DVT_AUTO_REPORT")
    seen = set()
    for side in PROVIDERS:
        path = folder / f"{side}.json"
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"{side}: expected a regular receipt file")
        receipt = json.loads(path.read_bytes(), object_pairs_hook=unique_fields)
        validate_receipt(side, receipt)
        terminal = {receipt["record_sha256"], receipt["revision"]}
        if seen & terminal:
            raise ValueError(f"{side}: duplicate close evidence")
        seen.update(terminal)


def validate_junit(path):
    root = ET.parse(path).getroot()
    if root.tag != "testsuites" or len(root) != 1 or root[0].tag != "testsuite":
        raise ValueError("expected one pytest JUnit suite")
    suite = root[0]
    counts = dict(tests="2", failures="0", errors="0", skipped="0")
    if any(suite.get(key) != value for key, value in counts.items()):
        raise ValueError("expected two successful pytest cases with no skips or errors")
    cases = suite.findall("testcase")
    ids = [(case.get("classname"), case.get("name")) for case in cases]
    expected = {("tests.test_auto_close", node.split("::")[1]) for node in NODES}
    if len(ids) != 2 or set(ids) != expected or any(len(case) for case in cases):
        raise ValueError(f"missing, duplicate or unsuccessful auto-close cases: {ids}")


def validate_pins():
    """Read the reviewed pins without executing the release script."""
    release = ast.parse((ROOT / "devtools/release_plugins.py").read_bytes())
    digests = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in INPUTS}
    if "devtools/auto_close.py" not in digests:
        raise ValueError("missing devtools/auto_close.py in INPUTS")
    runner = digests.pop("devtools/auto_close.py")
    # Match build_plugins.fingerprint exactly, including JSON's default separators.
    dependencies = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    for name, actual in (("AUTO_CLOSE_SHA256", runner), ("AUTO_CLOSE_DEPS_SHA256", dependencies)):
        values = [node.value for node in release.body
                  if isinstance(node, ast.Assign) and len(node.targets) == 1
                  and isinstance(node.targets[0], ast.Name) and node.targets[0].id == name]
        if len(values) != 1 or not isinstance(values[0], ast.Constant) or values[0].value != actual:
            raise ValueError(f"expected one matching {name} in devtools/release_plugins.py")


def exercise(base):
    home, reports = base / "home", base / "reports"
    home.mkdir(mode=0o700)
    reports.mkdir(mode=0o700)
    # The installed scenario executes the literal command "python tests/test_scan.py".
    (base / "python").symlink_to(sys.executable)
    path = str(base) + os.pathsep + os.environ.get("PATH", os.defpath)
    if not shutil.which("gnd", path=path):
        raise ValueError("put the pinned gnd executable on PATH")
    env = dict(HOME=str(home), TMPDIR=str(base), PATH=path, DVT_AUTO_REPORT=str(reports),
               GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0", PYTEST_DISABLE_PLUGIN_AUTOLOAD="1")
    junit, config = base / "results.xml", base / "pytest.ini"
    config.touch()
    argv = [sys.executable, "-I", "-B", "-m", "pytest", "-q", "--disable-warnings", "--noconftest",
            "-o", "addopts=", "-p", "no:cacheprovider", "-c", str(config), f"--rootdir={ROOT}",
            "--import-mode=prepend", f"--basetemp={base / 'cases'}", f"--junitxml={junit}", *NODES]
    # The parity runner owns a fresh process group and kills it on timeout.
    run_process = runpy.run_path(str(ROOT / "devtools/plugin_parity.py"))["run_process"]
    result = run_process(argv, cwd=ROOT, env=env, timeout=720, umask=0o077)
    if result.returncode:
        raise ValueError(f"pytest exited {result.returncode}\n{result.stdout[-4000:]}{result.stderr[-2000:]}")
    validate_junit(junit)
    validate_reports(reports)


def main():
    try:
        validate_pins()
        with TemporaryDirectory(prefix="dvt-auto-") as tmp:
            exercise(Path(tmp).resolve())
    except subprocess.TimeoutExpired:
        print("auto close: pytest timed out after 720 seconds", file=sys.stderr)
        return 1
    except (OSError, SyntaxError, ValueError, ET.ParseError) as error:
        print(f"auto close: {error}", file=sys.stderr)
        return 1
    print(SUMMARY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
