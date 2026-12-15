"""Publish the checked post-population only on acceptance."""
import argparse
from collections import Counter
import json
import sys
from pathlib import Path

from gnd import api
from gnd.model import load_model
from gnd.population import load_population
from gnd.transition import operations_digest, transition_model_identity

from .badge import MODEL


def _fact_counts(facts):
    """Ignore row order while accounting for every occurrence of each fact."""
    return {name: Counter(frozenset(row.items()) for row in rows) for name, rows in facts.items()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--native", required=True, type=Path)
    parser.add_argument("--person", required=True)
    args = parser.parse_args()
    row = {"person": args.person}
    try:
        model = load_model(MODEL)
        pre = load_population(args.native, model=model)
        steps = dict(steps_schema=1, model=MODEL.name, model_digest=transition_model_identity(model),
                     operations_digest=operations_digest(model.operations),
                     steps=[dict(op="check_out", bindings=row)])
        report = api.transition(model, pre, steps)
    except Exception as exc:
        # Only an evaluated GND violation can deny check-out.
        print(json.dumps({"status": "unavailable", "diagnostic": type(exc).__name__}), file=sys.stderr)
        return 2
    print(json.dumps(report), file=sys.stderr)
    code = report["exit_code"]
    walk = report["transition"]
    if type(code) is not int or report["error"] is not None or walk["evaluated"] is not True:
        return 2
    if report["outcome"] == "violated" and code == 1 and report["acceptance_ready"] is False:
        return 1
    if report["outcome"] != "accepted" or code != 0 or report["acceptance_ready"] is not True:
        return 2
    entries = pre.facts.get("entry", [])
    if row not in entries:
        return 2
    # A GND retract removes all matches, including repeated copies of the same fact.
    expected = pre.facts | {"entry": [entry for entry in entries if entry != row]}
    actual = walk["computed_post"]["facts"]
    if _fact_counts(actual) != _fact_counts(expected):
        return 2
    print(json.dumps(actual, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
