"""Exercise the counterexamples from the first review round."""

import json
from pathlib import Path
import runpy
import sys

root = Path(__file__).parent
runner = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "verify.py"
normalize = runpy.run_path(str(runner))["normalize"]


def case(name):
    return json.loads((root / "inputs" / (name + ".json")).read_bytes())


def refuses(input_case):
    try:
        normalize(input_case)
    except ValueError:
        return True
    return False


priced = case("claude-priced")
priced["events"][2]["rates"]["tier"] = None
floating = case("claude-buckets")
floating["events"][0]["usage"]["input_tokens"] = 50.0
impossible = case("codex-cache-write")
for payload in ("delta", "total"):
    impossible["events"][0][payload]["input_tokens"] = 35
codex_conflict = case("codex-repeated")
codex_conflict["events"][1]["total"]["input_tokens"] += 100
claude_conflict = case("claude-buckets")
first = claude_conflict["events"][0]
claude_conflict["events"].append(dict(first, usage=dict(first["usage"], output_tokens=11)))
fork = normalize(case("codex-repeated"))
results = {
    "null tier": normalize(priced)["rows"][2]["pricing"]["status"] == "missing_tier",
    "float usage": refuses(floating),
    "overlapping cache": refuses(impossible),
    "Codex conflicting copy": any(row["reason"] == "conflicting_copy" for row in normalize(codex_conflict)["issues"]),
    "Claude conflicting copy": any(row["reason"] == "conflicting_copy" for row in normalize(claude_conflict)["issues"]),
    "copied prefix": not any(row["session_id"] == "session-fork" for row in fork["rows"]),
    "unknown project": normalize(case("codex-attribution"))["rows"][-1]["scope"] == "unknown",
}
for name, verified in results.items():
    print(f"{name}: {'verified' if verified else 'refuted'}")
raise SystemExit(0 if all(results.values()) else 1)
