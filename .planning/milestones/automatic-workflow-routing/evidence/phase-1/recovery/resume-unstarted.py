from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import importlib.util
import json
import sys

folder = Path(sys.argv[1])
source = Path(sys.argv[2])
frozen = Path(sys.argv[3])
spec = importlib.util.spec_from_file_location("run_live", source)
live = importlib.util.module_from_spec(spec)
spec.loader.exec_module(live)
live.ROOT = frozen
manifest = json.loads((frozen / "tests/fixtures/workflow_routing_setup/live-phase-1.json").read_text())
cases = product(manifest["harnesses"], manifest["cases"], range(1, manifest["runs_per_case"] + 1))
remaining = []
for args in cases:
    name = "-".join(map(str, args))
    raw = folder / "scored/raw" / f"{name}.jsonl"
    fixture = folder / "scored/projects" / name
    if not raw.exists() and not fixture.exists():
        remaining.append(args)
    else:
        assert raw.exists() and fixture.exists(), f"ambiguous prior attempt: {name}"
assert len(remaining) == 9 and all(args[0] == "claude" for args in remaining)
print("Continuing only unstarted cases: " + ", ".join("-".join(map(str, args)) for args in remaining), flush=True)
with ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(lambda args: live.collect(folder / "scored", folder / "codex-home", *args), remaining))
