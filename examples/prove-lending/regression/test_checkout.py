"""Copy with p04_helpers.py to tests/acceptance/p04_replay before use."""
import json
from pathlib import Path
from p04_helpers import verify


def test_checkout_replay():
    fixture = Path(__file__).resolve().parents[2] / "fixtures/p04_replay/checkout.json"
    replay = json.loads(fixture.read_bytes())["replay"]
    verify(replay["reduced"], replay["expected"])
    verify({"checkout": 10, "desk": 1, "local": 7, "events": [["grant", 1, 7, 9]]}, "allow")


if __name__ == "__main__":
    test_checkout_replay()
