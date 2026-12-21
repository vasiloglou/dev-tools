# Dispatch check for the close findings

Run on beast-3 at 2419a866 with the original controller fixture and a
synthetic peer. No account, real server or live model turn was used.
Both incompatible exports reached a simulated launch and a simulated
turn. The permissive peer illustrates what the static check admitted.
It does not predict how an actual incompatible server would respond.

| Export | Expected before launch | Observed |
|---|---|---|
| ClientRequest limited to one member | Refusal | qualified, launches=1, turn/start=1 |
| DynamicToolCallResponse with no allowed properties | Refusal | qualified, launches=1, turn/start=1 |
| Non-null first cursor | Refusal | Refusal without a launch or ledger |

The original run exited 1 with `2 failed, 1 passed in 2.01s`. Use a fresh
sibling directory named close256. The installed inspection comparison and
independent payload validation are in [controls.md](controls.md).

```sh
cat >../close256/test_dispatch.py <<'PY'
from pathlib import Path
import pytest
from test_usage_controller import case, schemas, install_probe

@pytest.mark.parametrize("variant", ["request-limit", "tool-result", "pagination"])
def test_refuse_before_launch(case, variant):
    docs=schemas("0.179.0")
    if variant=="request-limit":
        docs["ClientRequest.json"]["maxProperties"]=1
    if variant=="tool-result":
        docs["DynamicToolCallResponse.json"]["additionalProperties"]=False
    if variant=="pagination":
        for doc in (docs["ClientRequest.json"]["definitions"]["ExperimentalFeatureListParams"], docs["v2/ExperimentalFeatureListParams.json"]):
            doc["properties"]["cursor"]={"type":"string"}
    case.route["version"]="0.179.0"
    install_probe(Path(case.route["executable"]).resolve(),"0.179.0",docs)
    try:
        result=case.drive()
    except case.controller.Blocked as reason:
        assert str(reason) == "Missing or incompatible Codex capability."
        assert not case.events("launch") and not list(case.state.iterdir())
        return
    pytest.fail(f"{result['status']}, launches={len(case.events('launch'))}, turn/start={len(case.events('turn/start'))}")
PY
PYTHONPATH="$PWD/tests" uv run --no-project --python 3.11 --with pytest python -m pytest -q ../close256/test_dispatch.py --tb=short
```
