"""Evaluate the extension's proposed query against the membership-only interface."""
import inspect
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))
from service.roster import fixture_provider

requirement = (Path(__file__).parent / "extension.md").read_text().strip()
assert requirement.startswith("- U1 ") and "unbound output role" in requirement
provider = fixture_provider(None)
signature = inspect.signature(provider)
try:
    signature.bind()
except TypeError as exc:
    print(json.dumps(dict(id="U1", requirement=requirement, fact_type="rostered",
                          role="person", object_type="person", requested_direction="unbound output",
                          provider_signature=str(signature), supplied_bindings={}, invoked=False,
                          diagnostic=str(exc), reason="A Boolean observation needs one named person. It supplies no people to enumerate.",
                          status="unresolved", plan="incomplete"), indent=2))
else:
    raise AssertionError("Membership unexpectedly accepts an unbound call")
