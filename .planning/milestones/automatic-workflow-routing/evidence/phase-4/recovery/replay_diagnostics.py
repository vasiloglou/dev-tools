"""Reproduce the original Gate D grade and a later diagnostic projection offline."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[6]
FROZEN = "7166ab9d6078676ff229f68d3829828d49f69cf9331708845740307242b4c7c6"
ORIGINAL_READER = """
import json, sys
from pathlib import Path

matrix, batch, digest, observation_file, result_file = sys.argv[1:]
import grade_rehearsal as grader
import run_rehearsal as runner

grader.MATRIX = Path(matrix)
fixtures, observations = runner.replay(Path(batch), digest)
assert observations == json.loads((Path(batch) / "observations.json").read_bytes())
reasons = [grader.assess(row, observation) for row, observation in zip(fixtures, observations, strict=True)]
errors = grader.grade(fixtures, observations)
assert reasons.count(None) == 15 and reasons.count("pending") == 40 and len(errors) == 65
Path(observation_file).write_text(json.dumps(observations, indent=2, sort_keys=True) + "\\n")
Path(result_file).write_text(json.dumps(reasons))
sys.exit(bool(errors))
"""


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def input_inventory(batch, original):
    files = {f"batch/{name}": batch / name
             for name in ("frozen.json", "batch-started.json", "observations.json")}
    files.update({f"original-collector/{p.name}": p for p in original.glob("*.py")})
    for directory in (batch / "slots").iterdir():
        for path in [*directory.glob("raw/*"), *directory.glob("raw-sha256.json")]:
            files["batch/" + path.relative_to(batch).as_posix()] = path
    return {name: digest(path) for name, path in sorted(files.items())}


def original_grade(batch, original, output, matrix):
    # The original reader infers the repository root from its own path.
    checkout = output / "original-reader"
    scripts = checkout / "tests/workflow_routing"
    scripts.mkdir(parents=True)
    (checkout / "devtools").mkdir()
    for path in original.glob("*.py"):
        shutil.copyfile(path, scripts / path.name)
    version = json.loads((batch / "frozen.json").read_bytes())["version"]
    (checkout / "devtools/PLUGIN_VERSION").write_text(version + "\n")
    observed = output / "original-observations.json"
    reasons = output / "original-reasons.json"
    result = subprocess.run(
        [sys.executable, "-B", "-c", ORIGINAL_READER, str(matrix), str(batch), FROZEN,
         str(observed), str(reasons)], cwd=scripts, capture_output=True, text=True,
    )
    (output / "original-reader.stderr").write_text(result.stderr)
    if result.returncode != 1 or not reasons.is_file():
        raise RuntimeError("original reader did not reproduce the expected failing gate")
    return json.loads(observed.read_bytes()), json.loads(reasons.read_bytes())


def outcome(reason, later=False):
    if reason is None:
        return "diagnostically verified" if later else "verified"
    return reason


def classification(original_reason, later_reason, observation):
    if original_reason is None:
        return "originally verified" if later_reason is None else "later regression"
    if original_reason == "pending":
        return "missing native observation"
    scenario = observation["cell"]["scenario"]
    if later_reason is None:
        inspector_state = any(event.get("state_sha256")
                              for stage in observation["stages"] for event in stage["events"])
        if inspector_state:
            if original_reason == "intake did not establish the pending phase":
                return "observer false negative and follow-up predicate mismatch"
            return "follow-up predicate mismatch"
        return "observer false negative"
    if scenario == "handoff":
        return "skill and policy ordering gap"
    if scenario == "prompt-hook":
        return "unsupported command attribution"
    return "unresolved"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", type=Path, required=True)
    parser.add_argument("--original-collector", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    batch = args.batch.resolve()
    original = args.original_collector.resolve()
    output = args.output.resolve()
    if any(output.is_relative_to(path) for path in (batch, original, ROOT)):
        parser.error("diagnostics need a new private directory outside the frozen inputs and checkout")
    output.mkdir(mode=0o700)
    sys.path.insert(0, str(ROOT / "tests"))
    from workflow_routing import grade_rehearsal as grader, run_rehearsal as runner

    before = input_inventory(batch, original)
    if before["batch/frozen.json"] != FROZEN:
        raise ValueError("unexpected original freeze")
    historical, original_reasons = original_grade(batch, original, output, grader.MATRIX)
    manifest = json.loads((batch / "frozen.json").read_bytes())
    rows, later = runner.replay_slots(batch, manifest["slots"], manifest["source"])
    errors, count, pending = grader.evaluate(rows, later)
    report = []
    for row, old, original_reason, new in zip(rows, historical, original_reasons, later, strict=True):
        ident = grader.slot_id(row["cell"])
        native = [stage["native_sha256"] for stage in new.get("stages", [])]
        if ([stage["native_sha256"] for stage in old.get("stages", [])] != native
                or any(value != before[f"batch/slots/{ident}/raw/{idx}.native.json"]
                       for idx, value in enumerate(native))):
            raise ValueError("projection used different native bytes")
        new_reason = grader.assess(row, new)
        sandbox = None
        if row["cell"]["harness"] == "codex":
            sandbox = ("workspace-write" if row["cell"]["scenario"] in
                       {"routine-fix", "intercepted-write", "takeover"} else "read-only")
        report.append({"slot": ident, "original": outcome(original_reason), "historical_sandbox": sandbox,
                       "later": outcome(new_reason, later=True), "observation": new,
                       "classification": classification(original_reason, new_reason, new)})

    if before != input_inventory(batch, original):
        raise ValueError("one or more original inputs changed during replay")
    result = {
        "purpose": "Offline diagnostics from the original tapes. The frozen Gate D classifications remain authoritative.",
        "versions": manifest["harnesses"], "matrix_sha256": manifest["matrix_sha256"],
        "original_gate_exit": 1, "later_diagnostic_exit": int(bool(errors)),
        "original_reader": dict(Counter(row["original"] for row in report)),
        "later_projection": dict(Counter(row["later"] for row in report)),
        "classifications": dict(Counter(row["classification"] for row in report)),
        "original_native_inputs_sha256": before, "original_projection_matches_retained": True,
        "later_sources_sha256": runner.source_hashes(), "slots": report,
    }
    (output / "observations.sanitized.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"Original Gate D: 15/80 verified, 25 unverified, 40 pending (exit 1).")
    print(f"Later diagnostic: {count}/80 verified, {len(errors) - pending} unverified, {pending} pending.")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
