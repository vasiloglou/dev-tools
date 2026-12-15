"""Bind one validated loan to the native facts and publish only an accepted effect."""

import json
from pathlib import Path


MODEL = Path(__file__).resolve().parents[1] / "renewal_gnd/model.orm.yaml"
OPERATION = "renew_available"


def decide(loan):
    from gnd import api
    from gnd.model import load_model
    from gnd.population import load_population_bytes
    from gnd.transition import model_digest, operations_digest

    model = load_model(MODEL)
    row = {"loan": loan["id"]}
    population = {
        "population": {"model": MODEL.name, "model_id": model.model_id,
                       "source": "fixture", "covers": ["current", "renewed", "unreserved"]},
        "facts": {"current": [] if loan["overdue"] else [row], "renewed": [],
                  "unreserved": [] if loan["reserved"] else [row]},
    }
    pre = load_population_bytes(json.dumps(population).encode(), source="loan.json", model=model)
    request = {
        "steps_schema": 1, "model": MODEL.name, "model_digest": model_digest(model),
        "operations_digest": operations_digest(model.operations),
        "steps": [{"op": OPERATION, "bindings": row}],
    }
    report = api.transition(model, pre, request)
    walk = report["transition"]
    step, = walk["steps"]
    if (report["error"] is not None or walk["evaluated"] is not True
            or report["model_digest"] != request["model_digest"]
            or walk["model_digest"] != request["model_digest"]
            or walk["operations_digest"] != request["operations_digest"]
            or step["operation"] != OPERATION or step["bindings"] != row):
        raise ValueError("unbound transition")

    failures = step["verdicts"]
    if (type(report["exit_code"]) is not int or type(failures) is not list
            or any(type(v) is not dict or v.get("verdict") != "fail" for v in failures)):
        raise ValueError("inconsistent renewal evidence")
    outcome = report["outcome"], report["exit_code"]
    # GND computes a hypothetical post even on failure. Only acceptance publishes it.
    if outcome == ("violated", 1) and report["acceptance_ready"] is False:
        overdue = ("precondition", "requires_current", "current")
        reserved = ("precondition", "requires_unreserved", "unreserved")
        reasons = {(v["kind"], v["obligation"], v["fact_type"]) for v in failures}
        if reasons and len(reasons) == len(failures) and reasons <= {overdue, reserved}:
            return 1, "denied overdue" if overdue in reasons else "denied reserved"
    if outcome == ("accepted", 0) and report["acceptance_ready"] is True and not failures:
        effects = walk["computed_post"]["facts"]["renewed"]
        if effects == [row]:
            return 0, f"renewed {effects[0]['loan']}"
    raise ValueError("inconsistent renewal evidence")


def renew(loan):
    try:
        return decide(loan)
    except (Exception, SystemExit) as exc:
        raise RuntimeError("renewal unavailable") from exc
