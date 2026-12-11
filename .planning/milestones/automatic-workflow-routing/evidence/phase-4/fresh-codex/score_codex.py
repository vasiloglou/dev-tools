"""Apply the owner's 40-slot scope to the frozen Gate D predicates."""
import argparse
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[6]
sys.path.insert(0, str(root / "tests/workflow_routing"))
from grade_rehearsal import assess, evaluate, load_cells, slot_id
from run_rehearsal import replay

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--batch", type=Path, required=True)
parser.add_argument("--frozen-sha256", required=True)
args = parser.parse_args()
fixtures, observations = replay(args.batch.resolve(), args.frozen_sha256)
fixtures = [f for f in fixtures if f["cell"]["harness"] == "codex"]
observations = [o for o in observations if o["cell"]["harness"] == "codex"]
expected = {slot_id(c) for c in load_cells() if c["harness"] == "codex"}
assert len(expected) == len(fixtures) == 40 and expected == {slot_id(f["cell"]) for f in fixtures}
errors, verified, pending = evaluate(fixtures, observations)
observed = {slot_id(row["cell"]): row for row in observations}
results = []
for fixture in fixtures:
    key = slot_id(fixture["cell"])
    trace = observed.get(key)
    results.append({"slot": key, "fixture_sha256": fixture["fixture_sha256"],
                    "reason": assess(fixture, trace) if trace else "missing",
                    "stages": [{"exit": s.get("exit"), "events": [
                        {"kind": event["kind"], "id": event.get("id"), "position": event["position"]}
                        for event in s["events"]]} for s in (trace or {}).get("stages", [])]})
print(json.dumps({"codex_verified": verified, "codex_expected": 40, "claude_deferred": 40,
                  "manifest_sha256": args.frozen_sha256, "errors": errors, "results": results}, indent=2))
sys.exit(int(bool(errors) or verified != 40 or pending != 0))
