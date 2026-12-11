"""Evaluate one bound predicate and let GND check the select operation."""

from contextlib import contextmanager, redirect_stdout
import json
from math import isqrt
import os
from pathlib import Path
import sys


MODEL = Path(__file__).with_name("model.orm.yaml")


class BindingError(ValueError):
    """The requested predicate could not supply a Boolean observation."""


def is_prime(number: int) -> bool:
    return number >= 2 and all(number % d for d in range(2, isqrt(number) + 1))


def select_number(number: int, *, providers=None, model_path: Path = MODEL):
    from gnd import api
    from gnd.model import load_model
    from gnd.population import load_population_bytes
    from gnd.transition import model_digest, operations_digest

    if type(number) is not int:
        raise ValueError("expected one integer")
    model = load_model(model_path)
    match model.operations:
        case [{"parameters": [{"name": parameter}], "preconditions": [precondition]} as operation]:
            arguments = {parameter: number}
        case _:
            raise BindingError("expected one operation with one parameter and one precondition")

    variable = f"${parameter}"
    match precondition:
        case {"require": [{"fact_type": name, "bind": dict() as bindings}]}:
            if list(bindings.values()) != [variable]:
                raise BindingError(f"{name} must bind one role to {variable}")
            row = dict.fromkeys(bindings, number)
        case _:
            raise BindingError("expected one required predicate with a bound role")
    selection = {"fact_type": "selected", "bind": {"number": variable}}
    if operation.get("effects") != [{"assert": selection}]:
        raise BindingError(f"expected one effect asserting selected.number from {variable}")
    if providers is None:
        providers = {"is_prime": is_prime}
    if name not in providers:
        raise BindingError(f"missing provider for {name}")
    try:
        with redirect_stdout(sys.stderr):
            observed = providers[name](**row)
    except (Exception, SystemExit) as exc:
        raise BindingError(f"{name} provider raised {type(exc).__name__}: {exc}") from exc
    if type(observed) is not bool:
        raise BindingError(f"{name} must return bool, got {type(observed).__name__}")

    population = {
        "population": {"model": model_path.name, "model_id": model.model_id,
                       "source": "synthetic", "covers": ["selected"]},
        "facts": {name: [row] if observed else [], "selected": []},
    }
    pre = load_population_bytes(json.dumps(population).encode(), source="input.json", model=model)
    steps = {
        "steps_schema": 1, "model": model_path.name, "model_digest": model_digest(model),
        "operations_digest": operations_digest(model.operations),
        "steps": [{"op": operation["id"], "bindings": arguments}],
    }
    report = api.transition(model, pre, steps)
    if report["outcome"] in ("accepted", "violated"):
        walk = report["transition"]
        step, = walk["steps"]
        expected_facts = {**population["facts"], "selected": [{"number": number}]}
        failures = [finding for finding in step["verdicts"] if finding["verdict"] == "fail"]
        if report["outcome"] == "violated":
            if (len(failures) != 1 or failures[0]["kind"] != "precondition"
                    or failures[0]["obligation"] != precondition["id"]
                    or failures[0]["fact_type"] != name):
                raise ValueError("violated with inconsistent transition evidence")
        # Compare JSON types as well as values. Python equates True, 1 and 1.0.
        actual = [step["bindings"], walk["computed_post"]["facts"]]
        expected = [arguments, expected_facts]
        if (observed != (report["outcome"] == "accepted")
                or walk["evaluated"] is not True or report["error"] is not None
                or report["model_digest"] != steps["model_digest"]
                or walk["model_digest"] != steps["model_digest"]
                or walk["operations_digest"] != steps["operations_digest"]
                or step["operation"] != operation["id"]
                or json.dumps(actual, sort_keys=True) != json.dumps(expected, sort_keys=True)):
            raise ValueError(f"{report['outcome']} with inconsistent transition evidence for selected")
    return {"report": report, "evaluations": [{"fact_type": name, "bindings": row, "result": observed}]}


@contextmanager
def cli_diagnostics():
    """Route checker and provider output, including inherited fd 1, to stderr."""
    sys.stdout.flush()
    inheritable = os.get_inheritable(1)
    with os.fdopen(os.dup(1), "wb") as saved:
        os.dup2(2, 1)
        try:
            yield
        finally:
            try:
                sys.stdout.flush()
            finally:
                os.dup2(saved.fileno(), 1, inheritable=inheritable)


def main(argv, *, providers=None, model_path: Path = MODEL):
    try:
        if len(argv) != 1:
            raise ValueError
        number = int(argv[0])
    except ValueError:
        print("input error: expected one integer", file=sys.stderr)
        return 2

    try:
        with cli_diagnostics():
            report = select_number(number, providers=providers, model_path=model_path)["report"]
        if type(report["exit_code"]) is not int:
            print("GND error: expected an integer exit code", file=sys.stderr)
            return 2
        verdict = report["outcome"], report["exit_code"]
        if verdict not in (("violated", 1), ("accepted", 0)):
            print(f"GND {verdict[0]} (exit {verdict[1]})", file=sys.stderr)
            return 2
        step, = report["transition"]["steps"]
        failures = [finding for finding in step["verdicts"] if finding["verdict"] == "fail"]
        if verdict == ("violated", 1) and report["acceptance_ready"] is False and failures:
            print("GND violated", file=sys.stderr)
            for finding in failures:
                print(finding["locator"], finding["message"], file=sys.stderr)
            return 1
        if verdict != ("accepted", 0) or report["acceptance_ready"] is not True or failures:
            print(f"GND {verdict[0]} with inconsistent transition evidence", file=sys.stderr)
            return 2
        selected, = report["transition"]["computed_post"]["facts"]["selected"]
        print(selected["number"])
        return 0
    except BindingError as exc:
        print(f"binding error: {exc}", file=sys.stderr)
    except (Exception, SystemExit) as exc:
        print(f"GND error: {type(exc).__name__}: {exc}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
