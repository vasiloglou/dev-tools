"""Publish one verified entry on stdout. Retain observations and reports on stderr."""
from contextlib import contextmanager, ExitStack
import argparse
import json
import os
import sys
import tempfile
from pathlib import Path

from gnd import api
from gnd.model import load_model
from gnd.population import load_population_bytes
from gnd.transition import operations_digest, transition_model_identity

if __package__:
    from .roster import MissingSource, fixture_provider
else:
    from roster import MissingSource, fixture_provider

EXTERNAL = {"rostered": {"person": "person"}}
MODEL = Path(__file__).resolve().parents[1] / "model.orm.yaml"


class Unavailable(ValueError):
    pass


def observe(op, bindings, population, providers, audit):
    facts = population["facts"]
    covers = set(population["population"]["covers"])
    if covers != {"enrolled", "entry"} or set(facts) != covers:
        raise Unavailable("incomplete_native_state")
    params = {p["name"]: p["object_type"] for p in op["parameters"]}
    for condition in op["preconditions"]:
        for atom in condition["require"]:
            name = atom["fact_type"]
            if name in covers:
                continue
            roles = EXTERNAL[name]
            row = {}
            call = {"fact_type": name, "bindings": row, "role_types": roles}
            audit["lookups"].append(call)
            for role, expected_type in roles.items():
                term = atom["bind"][role]
                param = term.removeprefix("$")
                value = bindings.get(param)
                if not term.startswith("$") or params.get(param) != expected_type or type(value) is not str or not value.strip():
                    raise Unavailable("missing_or_invalid_role_binding")
                row[role] = value
            if name not in providers:
                raise Unavailable("missing_provider")
            try:
                result = providers[name](**row)
            except MissingSource as exc:
                raise Unavailable("missing_source") from exc
            except (Exception, SystemExit) as exc:
                call.update(error_type=type(exc).__name__, error=str(exc))
                raise Unavailable("provider_exception") from exc
            call["result_type"] = type(result).__name__
            if type(result) is not bool:
                call["invalid_result_repr"] = repr(result)
                raise Unavailable("non_boolean")
            call["result"] = result
            facts.setdefault(name, [])
            if result and row not in facts[name]:
                facts[name].append(row)


def decide(native, bindings, providers, audit):
    model = load_model(MODEL)
    op = next(o for o in model.operations if o["id"] == "record_entry")
    pre = json.loads(native.read_text())
    observe(op, bindings, pre, providers, audit)
    pop = load_population_bytes(json.dumps(pre).encode(), source="observed.json", model=model)
    steps = dict(steps_schema=1, model=MODEL.name, model_digest=transition_model_identity(model),
                 operations_digest=operations_digest(model.operations),
                 steps=[dict(op=op["id"], bindings=bindings)])
    audit.update(pre=pre, steps=steps)
    report = api.transition(model, pop, steps)
    audit["transition_report"] = report
    band = report["exit_code"]
    walk = report["transition"]
    step, = walk["steps"]
    if (type(band) is not int or walk["evaluated"] is not True or report["error"] is not None
            or walk["model_digest"] != steps["model_digest"] or walk["operations_digest"] != steps["operations_digest"]
            or step["operation"] != op["id"] or step["bindings"] != bindings):
        raise Unavailable("inconsistent_transition")
    failures = [v for v in step["verdicts"] if v["kind"] == "precondition" and v["verdict"] == "fail"]
    if (report["outcome"], band) == ("violated", 1) and report["acceptance_ready"] is False and failures:
        audit.update(status="denied", failed_preconditions=failures)
        return 1, None
    if (report["outcome"], band) != ("accepted", 0) or report["acceptance_ready"] is not True or failures:
        raise Unavailable("transition_incomplete")
    effect = {"person": bindings["person"]}
    expected = {name: list(rows) for name, rows in pre["facts"].items()}
    if effect not in expected["entry"]:
        expected["entry"].append(effect)
    actual = walk["computed_post"]["facts"]
    def canonical(rows):
        return sorted(json.dumps(row, sort_keys=True) for row in rows)
    if set(expected) != set(actual) or any(canonical(rows) != canonical(actual[k]) for k, rows in expected.items()):
        raise Unavailable("unexpected_effect")
    audit["status"] = "accepted"
    return 0, {"entry": next(row for row in actual["entry"] if row == effect)}


@contextmanager
def cli_diagnostics(audit):
    """Capture both CLI descriptors until the decision is ready to publish."""
    with tempfile.TemporaryFile() as output:
        with ExitStack() as restore:
            for stream, fd in ((sys.stdout, 1), (sys.stderr, 2)):
                stream.flush()
                saved = restore.enter_context(os.fdopen(os.dup(fd), "wb"))
                inheritable = os.get_inheritable(fd)
                os.dup2(output.fileno(), fd, inheritable=inheritable)
                restore.callback(os.dup2, saved.fileno(), fd, inheritable=inheritable)
                restore.callback(stream.flush)
            yield
        output.seek(0)
        data = output.read()
        if data:
            audit["diagnostics"] = data.decode("utf-8", errors="backslashreplace")


class BadgeArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        raise argparse.ArgumentError(None, message)


def main(argv=None, provider_factory=fixture_provider):
    parser = BadgeArgumentParser()
    parser.add_argument("--person")
    parser.add_argument("--native", type=Path, required=True)
    parser.add_argument("--roster", type=Path)
    audit = {"lookups": [], "transition_report": None}
    try:
        opts = parser.parse_args(argv)
    except argparse.ArgumentError as exc:
        audit.update(status="unavailable", diagnostic="invalid_arguments", detail=str(exc))
        print(json.dumps(audit), file=sys.stderr)
        return 2
    with cli_diagnostics(audit):
        try:
            providers = {"rostered": provider_factory(opts.roster)} if provider_factory is not None else {}
        except (Exception, SystemExit) as exc:
            audit.update(status="unavailable", diagnostic="factory_exception",
                         detail=f"{type(exc).__name__}: {exc}")
            code, effect = 2, None
        else:
            try:
                code, effect = decide(opts.native, {"person": opts.person}, providers, audit)
            except (Exception, SystemExit) as exc:
                audit.update(status="unavailable", diagnostic=str(exc) if isinstance(exc, Unavailable) else "checker_or_input_error",
                             detail=str(exc))
                code, effect = 2, None
    print(json.dumps(audit), file=sys.stderr)
    if effect is not None:
        print(json.dumps(effect))
    return code


if __name__ == "__main__":
    sys.exit(main())
