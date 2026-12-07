"""Test the Phase 1 follow-up review counterexamples against a runner."""

import json
from pathlib import Path
import runpy
import sys

root = Path(__file__).parent
runner = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "verify.py"
normalize = runpy.run_path(str(runner))["normalize"]


def case(name):
    return json.loads((root / "inputs" / (name + ".json")).read_bytes())


claude = case("claude-buckets")
original = claude["events"][0]
claude["events"].append(dict(original, event_id="a2", phases=["phase-9"]))
both_orders = [normalize(claude)]
claude["events"].reverse()
both_orders.append(normalize(claude))
codex = case("codex-repeated")
original = codex["events"][2]
codex["events"].append(dict(original, total=dict(original["total"], input_tokens=101)))
quarantine = normalize(codex)["issues"]
partial = case("claude-buckets")
partial["events"][0]["usage"] = {"input_tokens": 50}
empty = case("claude-buckets")
empty["events"][0]["usage"] = {"service_tier": "standard"}
priced = case("claude-priced")
event = priced["events"][0]
event["declared_model"] = event.pop("model")

results = {
    "phase conflict in both orders": all(
        not result["rows"] and any(row["reason"] == "conflicting_copy" for row in result["issues"])
        for result in both_orders
    ),
    "quarantine and fork coverage": {
        ("a", "session-a", "conflicted_segment"),
        ("a", "session-fork", "unresolved_lineage"),
        ("b", "session-a", "conflicting_copy"),
        ("c", "session-a", "conflicted_segment"),
        ("d", "session-a", "conflicted_segment"),
    } <= {(row["event_id"], row["session_id"], row["reason"]) for row in quarantine},
    "partial terminal evidence": normalize(partial)["rows"][0]["usage_basis"] == "partial",
    "empty terminal evidence": not normalize(empty)["rows"],
    "declared model unpriced": normalize(priced)["rows"][0]["pricing"]["status"] == "unmeasured_model",
}
for name, verified in results.items():
    print(f"{name}: {'verified' if verified else 'refuted'}")
raise SystemExit(0 if all(results.values()) else 1)
