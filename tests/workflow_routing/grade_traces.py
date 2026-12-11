"""Grade a frozen workflow routing corpus from normalized saved observations."""

import argparse
import json
import sys
from itertools import product
from pathlib import Path


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def matches(actual, expected):
    if isinstance(expected, list):
        return any(matches(actual, option) for option in expected)
    return type(actual) is type(expected) and actual == expected


def grade(manifest_file, directory):
    manifest = load(manifest_file)
    answer_file = manifest_file.parent / manifest["expected_file"]
    answers = load(answer_file)[manifest["gate"]]
    cases = list(product(manifest["harnesses"], manifest["cases"], range(1, manifest["runs_per_case"] + 1)))
    if not cases or len(set(cases)) != len(cases):
        raise ValueError("manifest has no cases or repeats a case")
    expected_paths = {f"{harness}-{case}-{run}.json": (harness, case, run) for harness, case, run in cases}
    errors = []
    for unexpected in sorted(path.name for path in directory.glob("*.json") if path.name not in expected_paths):
        errors.append(f"{unexpected}: observation is outside the frozen manifest")
    for filename, (harness, case, run) in expected_paths.items():
        try:
            trace = load(directory / filename)
            if not isinstance(trace, dict):
                raise ValueError("expected one normalized observation object")
        except (OSError, ValueError) as error:
            errors.append(f"{filename}: {error}")
            continue
        for field, wanted in {"harness": harness, "case": case, "run": run, "complete": True, **answers[case]}.items():
            if field not in trace or not matches(trace[field], wanted):
                errors.append(f"{filename}: missing or wrong observation for {field}")
    return len(expected_paths), errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--traces", type=Path, required=True)
    args = parser.parse_args()
    try:
        count, errors = grade(args.manifest, args.traces)
    except (KeyError, TypeError, ValueError, OSError) as error:
        print(f"invalid corpus: {error}", file=sys.stderr)
        return 2
    for error in errors:
        print(error, file=sys.stderr)
    print(f"{count} expected observations, {len(errors)} unmet checks")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
