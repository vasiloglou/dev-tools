"""Write a bookshop job file and try to load it with a chosen reader."""
import argparse
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory


POLICY = {"stop_policy": "ask"}
NOTICE = {"stop_notice": "Ask before spending"}
SCENARIOS = {
    "base": {},
    "policy": POLICY,
    "notice": NOTICE,
    "both": POLICY | NOTICE,
    "unknown": {"unexpected": True},
}
OPTIONAL_FIELDS = {
    "original": set(),
    "repaired": {"stop_policy", "stop_notice"},
}


class UnexpectedKeys(ValueError):
    """Only this refusal is an expected outcome of the demonstration."""

    def __init__(self, keys: list[str]):
        self.keys = keys
        super().__init__("Unrecognized fields " + ", ".join(keys))


def write_config(path: Path, *, scenario: str) -> None:
    config = {"limit": 5, **SCENARIOS[scenario]}
    path.write_text(json.dumps(config) + "\n", encoding="utf-8")


def read_config(path: Path, *, reader: str) -> dict:
    config = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(config, dict):
        raise ValueError("Expected a JSON object")
    optional = OPTIONAL_FIELDS[reader]
    extra = sorted(config.keys() - {"limit"} - optional)
    if extra:
        raise UnexpectedKeys(extra)
    limit = config.get("limit")
    if type(limit) is not int or limit <= 0:
        raise ValueError("limit must be a positive integer")
    for field in optional.intersection(config):
        if not isinstance(config[field], str) or not config[field]:
            raise ValueError(f"{field} must be a nonempty string")
    return config


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", choices=SCENARIOS)
    parser.add_argument("reader", choices=OPTIONAL_FIELDS)
    args = parser.parse_args(argv)

    with TemporaryDirectory() as directory:
        path = Path(directory) / "run.json"
        write_config(path, scenario=args.scenario)
        unexpected = []
        try:
            read_config(path, reader=args.reader)
        except UnexpectedKeys as error:
            unexpected = error.keys

    print(json.dumps({
        "scenario": args.scenario,
        "reader": args.reader,
        "accepted": not unexpected,
        "unexpected": unexpected,
    }, indent=2))
    return 1 if unexpected else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except OSError as error:
        print(f"Could not complete the round trip. {error}", file=sys.stderr)
        raise SystemExit(3)
