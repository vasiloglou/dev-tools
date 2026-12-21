# Supplementary schema checks

Tested at 2419a866 on beast-3. Each variation starts with the same 0.179.0
projection and changes one contract. The synthetic executable can only print
the version or write fixture documents. The public results of the installed
inspectors are in [controls.json](controls.json). No model turn was requested.

- The baseline has no changes.
- The request limit applies to the entire ClientRequest union. Peer.call
  sends three members, id, method and params.
- The tool result closes the top-level object to additional properties.
  Its property declarations are inside the alternatives. The controller
  sends success and contentItems on the result object.
- Pagination disallows the null cursor used for the initial request in both
  embedded and standalone declarations.

Replay from the checkout root on beast-3. The script collects observations.
Compare each inspector exit to the expected field individually.

```sh
uv run --no-project --python 3.11 --with pytest python -I -B - <<'PY'
import sys, json, tempfile, subprocess, os
from pathlib import Path
sys.path.insert(0,str(Path("tests").resolve()))
from test_usage_controller import install_probe, schemas
results = []
for side in ('dvtp','dvtm'):
    controller = Path("plugins") / side / "skills/coders/scripts/usage_controller.py"
    for variation in ("baseline","request-limit","tool-result","pagination"):
        docs=schemas("0.179.0")
        if variation=="request-limit":
            docs["ClientRequest.json"]["maxProperties"]=1
        if variation=="tool-result":
            doc=docs["DynamicToolCallResponse.json"]
            assert "properties" not in doc
            doc["additionalProperties"]=False
        if variation=="pagination":
            for doc in (docs["ClientRequest.json"]["definitions"]["ExperimentalFeatureListParams"], docs["v2/ExperimentalFeatureListParams.json"]):
                doc["properties"]["cursor"]={"type":"string"}
        with tempfile.TemporaryDirectory() as home:
            cli=Path(home).resolve()/"client"
            install_probe(cli,"0.179.0",docs)
            p=subprocess.run([sys.executable,"-E","-s","-B",controller,"inspect","--repo",os.getcwd(),"--client","codex","--executable",cli],capture_output=True,text=True,timeout=15)
            results.append(dict(side=side,variation=variation,expected=0 if variation=="baseline" else 1,exit=p.returncode,stdout=p.stdout,stderr=p.stderr))
print(json.dumps(results,indent=2))
PY
```

## Independent payload comparison

The installed code constructs the first request in Peer.call and verified_thread.
write_request constructs the successful result. A separate validator on beast-3
tested those payloads against the original and altered schemas. This script
exited 0.

```sh
uv run --offline --no-project --python 3.11 --with jsonschema python -I -B - <<'PY'
import json
from pathlib import Path
from jsonschema import Draft7Validator
docs=json.loads(Path("tests/fixtures/codex-protocol/0.179.0.json").read_bytes())["documents"]
for name,payload,change in [
    ("ClientRequest",dict(id=1,method="initialize",params=dict(clientInfo=dict(name="dvt_controller",version="1"),capabilities=dict(experimentalApi=True))),dict(maxProperties=1)),
    ("DynamicToolCallResponse",dict(success=True,contentItems=[dict(type="inputText",text="Written.")]),dict(additionalProperties=False))
]:
    schema=docs[name+".json"]
    Draft7Validator(schema).validate(payload)
    changed=dict(schema,**change)
    errors=list(Draft7Validator(changed).iter_errors(payload))
    assert [e.validator for e in errors]==list(change)
    print(name,"baseline accepted, variant refused by",errors[0].validator)
PY
```

```text
ClientRequest baseline accepted, variant refused by maxProperties
DynamicToolCallResponse baseline accepted, variant refused by additionalProperties
```
