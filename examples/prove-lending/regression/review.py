"""Compare a candidate fixture with a trusted fresh check --prove JSON report."""
import json
from pathlib import Path
import sys


def unique(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate key")
    return dict(items)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


if __name__ == "__main__":
    candidate = json.loads(Path(sys.argv[1]).read_bytes(), object_pairs_hook=unique)
    report = json.load(sys.stdin, object_pairs_hook=unique)
    matches = [note for note in report["data"].get("notes", [])
               if note == "replay proposal " + canonical(candidate)]
    print("proposal matches" if len(matches) == 1 else "proposal differs")
    sys.exit(len(matches) != 1)
