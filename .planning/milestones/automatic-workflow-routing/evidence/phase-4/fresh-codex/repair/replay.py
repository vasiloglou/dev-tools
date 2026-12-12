"""Reproduce the frozen 26/40 grade, then diagnose the same native streams."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[7]
HISTORY = Path(__file__).resolve().parents[1]
OLDER_BATCH_DIGEST = "7166ab9d6078676ff229f68d3829828d49f69cf9331708845740307242b4c7c6"
PINNED_READ = """
import runpy, sys
from pathlib import Path
snapshot, bound_observer, *args = sys.argv[1:]
snapshot = Path(snapshot)
sys.path.insert(0, str(snapshot / "tests/workflow_routing"))
import rehearsal_fixture
# The hook receipt records the original absolute observer path. The imported
# observer and scorer are still the historical snapshot's exact source bytes.
rehearsal_fixture.OBSERVER = Path(bound_observer)
sys.argv = args
runpy.run_path(args[0], run_name="__main__")
"""


def inventory(batch):
    files = [batch / "frozen.json", batch / "batch-started.json"]
    if (batch / "observations.json").is_file():
        files.append(batch / "observations.json")
    for slot in sorted((batch / "slots").iterdir()):
        files.extend(sorted(slot.glob("raw/*")))
        files.extend(slot.glob("raw-sha256.json"))
    return {path.relative_to(batch).as_posix(): sha256(path.read_bytes()).hexdigest() for path in files}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", required=True, type=Path)
    parser.add_argument("--earlier-batch", required=True, type=Path)
    parser.add_argument("--original-reader", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    fresh, earlier, snapshot = (path.resolve() for path in
                                (args.batch, args.earlier_batch, args.original_reader))
    output = args.output.resolve()
    if any(output.is_relative_to(path) for path in (fresh, earlier)):
        parser.error("write the diagnostic outside the frozen batches")

    fresh_inputs, earlier_inputs = inventory(fresh), inventory(earlier)
    digest = (HISTORY / "manifest.sha256").read_text().split()[0]
    if (fresh_inputs["frozen.json"] != digest or earlier_inputs["frozen.json"] != OLDER_BATCH_DIGEST):
        raise ValueError("unexpected original manifest digest")
    scorer = snapshot / HISTORY.relative_to(ROOT) / "score_codex.py"
    bound_observer = ROOT / "tests/workflow_routing/run_rehearsal.py"
    original = subprocess.run(
        [sys.executable, "-B", "-c", PINNED_READ, str(snapshot), str(bound_observer),
         str(scorer), "--batch", str(fresh), "--frozen-sha256", digest],
        capture_output=True, check=False,
    )
    if original.returncode != 1 or original.stdout != (HISTORY / "codex-results.json").read_bytes():
        raise ValueError("historical reader did not reproduce the retained grade byte for byte")

    sys.path.insert(0, str(ROOT / "tests"))
    from workflow_routing import grade_rehearsal as grader, run_rehearsal as runner

    manifest = json.loads((fresh / "frozen.json").read_bytes())
    rows, observations = runner.replay_slots(fresh, manifest["slots"], manifest["source"],
                                             expected_sandbox=manifest["codex_sandbox"])
    codex = [(row, observed) for row, observed in zip(rows, observations, strict=True)
             if row["cell"]["harness"] == "codex"]
    cases, traces = zip(*codex, strict=True)
    errors, verified, pending = grader.evaluate(cases, traces)
    if len(cases) != 40 or pending or any(trace["status"] != "completed" for trace in traces):
        raise ValueError("fresh diagnostic requires all 40 completed Codex traces")

    historical = {row["slot"]: row["reason"] for row in json.loads(original.stdout)["results"]}
    results = []
    for row, trace in codex:
        key = grader.slot_id(row["cell"])
        for i, stage in enumerate(trace["stages"]):
            if stage["native_sha256"] != fresh_inputs[f"slots/{key}/raw/{i}.native.json"]:
                raise ValueError("projection did not consume the inventoried native bytes")
        reason = grader.assess(row, trace)
        if historical[key] is None and reason is not None:
            raise ValueError(f"previously verified slot regressed: {key}")
        results.append({"slot": key, "original_reason": historical[key],
                        "diagnostic_reason": reason, "observation": trace})
    if inventory(fresh) != fresh_inputs or inventory(earlier) != earlier_inputs:
        raise ValueError("one or more frozen inputs changed during diagnostics")
    report = {"purpose": __doc__, "fresh_manifest_sha256": digest,
              "earlier_manifest_sha256": OLDER_BATCH_DIGEST,
              "historical_score": 26, "diagnostically_verified": verified,
              "codex_expected": len(cases), "claude_pending": len(rows) - len(cases),
              "diagnostic_exit": int(bool(errors)), "errors": errors,
              "diagnostic_source_sha256": runner.source_hashes(),
              "fresh_inputs_sha256": fresh_inputs, "earlier_inputs_sha256": earlier_inputs,
              "results": results}
    with output.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, sort_keys=True, indent=2)
        handle.write("\n")
    print(f"Frozen grade reproduced: 26/40. Diagnostic replay: {verified}/40, "
          f"{len(errors)} unverified. {len(rows) - len(cases)} Claude slots remain pending.")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
