"""Check whether a declared request can be answered by a service signature."""
import json
import sys
from pathlib import Path

capabilities, request = (json.loads(Path(name).read_text()) for name in sys.argv[1:])
signature = capabilities[request["service"]]
issues = []
for role, kind in signature["inputs"].items():
    if role not in request["bindings"]:
        issues.append(f"unbound required input: {kind} {role}")
    elif kind != "String" or type(request["bindings"][role]) is not str:
        issues.append(f"incompatible binding: {kind} {role}")
for role in request["bindings"].keys() - signature["inputs"].keys():
    issues.append(f"undeclared input: {role}")
if request["output"] != signature["output"]:
    issues.append(f"requested {request['output']}, service returns {signature['output']}")
print(json.dumps({"request": request, "capability": signature, "issues": issues,
                  "unresolved": [request["id"]] if issues else [],
                  "verdict": "incomplete" if issues else "supported"}, indent=2))
sys.exit(1 if issues else 0)
