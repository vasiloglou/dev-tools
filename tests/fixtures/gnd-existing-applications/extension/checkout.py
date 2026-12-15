"""Publish the checked post-population only on acceptance."""
import argparse
import json
import sys
from pathlib import Path

from gnd import api
from gnd.model import load_model
from gnd.population import load_population_bytes
from gnd.transition import operations_digest, transition_model_identity

from .badge import MODEL


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--native", required=True, type=Path)
    parser.add_argument("--person", required=True)
    args = parser.parse_args()
    model = load_model(MODEL)
    source = args.native.read_bytes()
    pre = load_population_bytes(source, source=args.native.name, model=model)
    row = {"person": args.person}
    steps = dict(steps_schema=1, model=MODEL.name, model_digest=transition_model_identity(model),
                 operations_digest=operations_digest(model.operations),
                 steps=[dict(op="check_out", bindings=row)])
    report = api.transition(model, pre, steps)
    print(json.dumps(report), file=sys.stderr)
    code = report["exit_code"]
    walk = report["transition"]
    if type(code) is not int or report["error"] is not None or walk["evaluated"] is not True:
        return 2
    if report["outcome"] == "violated" and code == 1 and report["acceptance_ready"] is False:
        return 1
    if report["outcome"] != "accepted" or code != 0 or report["acceptance_ready"] is not True:
        return 2
    expected = json.loads(source)["facts"]
    expected["entry"].remove(row)
    actual = walk["computed_post"]["facts"]
    if actual != expected:
        return 2
    print(json.dumps(actual, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
