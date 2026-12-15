"""Bind one validated loan to the native facts and publish only an accepted effect."""

import json
from pathlib import Path


MODEL = Path(__file__).resolve().parents[1] / "renewal_gnd/model.orm.yaml"


def decide(loan):
    from gnd import api
    from gnd.model import load_model
    from gnd.population import load_population_bytes
    from gnd.transition import model_digest, operations_digest

    model = load_model(MODEL)
    row = {"loan": loan["id"]}
    population = {
        "population": {"model": MODEL.name, "model_id": model.model_id,
                       "source": "fixture", "covers": ["current", "renewed"]},
        "facts": {"current": [] if loan["overdue"] else [row], "renewed": []},
    }
    pre = load_population_bytes(json.dumps(population).encode(), source="loan.json", model=model)
    request = {
        "steps_schema": 1, "model": MODEL.name, "model_digest": model_digest(model),
        "operations_digest": operations_digest(model.operations),
        "steps": [{"op": "renew_loan", "bindings": row}],
    }
    report = api.transition(model, pre, request)
    walk = report["transition"]
    step, = walk["steps"]
    if (report["error"] is not None or walk["evaluated"] is not True
            or report["model_digest"] != request["model_digest"]
            or walk["model_digest"] != request["model_digest"]
            or walk["operations_digest"] != request["operations_digest"]
            or step["operation"] != "renew_loan" or step["bindings"] != row):
        raise ValueError("unbound transition")

    failures = [v for v in step["verdicts"] if v["verdict"] == "fail"]
    outcome = report["outcome"], report["exit_code"]
    if outcome == ("violated", 1) and report["acceptance_ready"] is False:
        reason, = failures
        if (reason["kind"], reason["obligation"], reason["fact_type"]) == (
                "precondition", "current_only", "current"):
            return 1, "denied overdue"
    if outcome == ("accepted", 0) and report["acceptance_ready"] is True and not failures:
        effect, = walk["computed_post"]["facts"]["renewed"]
        if effect == row:
            return 0, f"renewed {effect['loan']}"
    raise ValueError("inconsistent renewal evidence")


def renew(loan):
    try:
        return decide(loan)
    except (Exception, SystemExit) as exc:
        raise RuntimeError("renewal unavailable") from exc
