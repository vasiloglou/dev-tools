# Evidence after the second close review

The [review](../../../notes/reviews/close-r2/review.md) read bebde997.
The observations in [the earlier run](../r2/observations.json) remain as
recorded. These reruns are implementer evidence on beast-3.

## Tagged alternatives and runtime guidance

With the new tests on the reviewed implementation, the following command
exited 1. The 15 new protocol rows and both guide rows failed. All 18
earlier close rows still matched.

    uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k 'inspect_codex_protocol_close or runtime_guide' --tb=short
    17 failed, 18 passed, 245 deselected in 8.68s

The untagged and free-tag rows append the two alternatives from F1 to
both copies of UserInput. In a separate Draft 7 check with jsonschema on
beast-3 the original UserInput accepted the text item. Each addition
produced a single oneOf error. The optional-tag row tests the stricter
contract for supported tagged unions even when its enum excludes text.
The other two cases add an object with an empty properties map to the tool
definition or result. Each variation runs in dvtp, dvtm and drive. The
repaired cases require P13 before reservation or launch. The runtime rows
read the two generated guides. The existing runtime-prefix rows exercise
the actual search paths.

## Model challenges

The [corrected challenges](challenges.json) replace the duplicated P10
baseline for this rerun. P1 exercises admission and P10 exercises refusal
before mutation and after restoration. The recorded exits are pytest
exits. P10 must detect the reversal and the bypass with exit 1. Each
operation uses a fresh temporary tree and requires byte-for-byte restoration.
Use the [phase model setup](../../../notes/phase-1-model/README.md) with
this listing as challenge_close.py in the recovery directory and pass the
checkout path as the sole argument.

```python
"""Challenge three decision bindings in disposable plugin copies on beast-3."""
from pathlib import Path
import difflib
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

here = Path.cwd()
source = Path(sys.argv[1]).resolve()
model = here / 'codex-protocol'
original = json.loads((model / 'model.orm.yaml').read_bytes())
bindings = (model / 'bindings.txt').read_text()
folder = 'skills/coders/scripts'
casebook = '.planning/milestones/codex-usage-compatibility/notes/phase-1-corpus'
results = []
diffs = []

def digest(data):
    return hashlib.sha256(data.encode()).hexdigest()

def test(root, node, expected):
    proc = subprocess.run(['uv','run','--no-project','--python','3.11','--with','pytest','python','-m',
                           'pytest','-q','tests/test_usage_controller.py::'+node,'--tb=short'],
                          cwd=root, text=True, capture_output=True)
    output = proc.stdout
    if proc.returncode != expected or (expected and not any(
            k in output for k in ('DID NOT RAISE','AssertionError','usage_controller.Compatibility:',
                                  'usage_controller.Blocked:'))):
        print(output[-1200:],proc.stderr[-250:])
        raise ValueError(node)
    assert 'Traceback' not in proc.stderr and 'ERROR collecting' not in output
    return dict(case=node,exit=proc.returncode,stderr_empty=not proc.stderr,
                verdict='assertion rejected' if expected else 'matched')

for op, signal, replacement, reversal, bypass in [
    ('codex_protocol','completion_thread','optional','test_inspect_codex_protocol[P10-dvtp]',
     'test_inspect_codex_protocol[P10-dvtp]'),
    ('codex_route_identity','banner','different','test_codex_usage_evidence[0.179.0]',
     'test_codex_route_identity[banner]'),
    ('codex_usage_evidence','minimum_observations','2','test_codex_usage_evidence[0.179.0]',
     'test_codex_usage_evidence[trace-model]')]:
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        for name in [folder,'plugins/dvtp/'+folder,'tests/fixtures/codex-protocol',casebook]:
            shutil.copytree(source/name,root/name,ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copyfile(source/'tests/test_usage_controller.py',root/'tests/test_usage_controller.py')
        run=root/('plugins/dvtp' if op=='codex_protocol' else '.')/folder/'usage_controller.py'
        text=run.read_text()
        assert text.count(bindings)==1
        data=json.loads(json.dumps(original))
        operation=next(o for o in data['operations'] if o['id']==op)
        atom,=[a['bind'] for p in operation['preconditions'] for a in p['require'] if a['bind']['signal']==signal]
        previous=atom['reading']
        atom['reading']=replacement
        candidate=root/'model.orm.yaml'
        candidate.write_text(json.dumps(data,indent=2)+'\n')
        diffs.extend(difflib.unified_diff((model/'model.orm.yaml').read_text().splitlines(True),
                    candidate.read_text().splitlines(True),'baseline/model.orm.yaml',op+'/model.orm.yaml'))
        subprocess.run(['gnd','validate',candidate],check=True,stdout=subprocess.DEVNULL)
        subprocess.run(['gnd','codegen',candidate,'--out',root/'generated'],check=True,stdout=subprocess.DEVNULL)
        report=json.loads(subprocess.check_output(['gnd','conformance',candidate,root/'generated','--format','json']))
        assert len(report['assertions'])==4 and all(x['ran'] and not x['findings'] for x in report['assertions'])
        subprocess.run([sys.executable,'bind.py',root,root/'generated'],check=True)
        changed=(root/'bindings.txt').read_text()
        assert changed!=bindings
        positive='test_inspect_codex_protocol[P1-dvtp]' if op=='codex_protocol' else reversal
        row=dict(operation=op,signal=signal,before=previous,after=replacement,original_sha256=digest(text),
                 baseline=test(root,positive,0),negative=test(root,bypass,0))
        run.write_text(text.replace(bindings,changed))
        row['mutation']=test(root,reversal,1)
        run.write_text(text.replace('    required = DECISIONS[operation][group]',
                       f'    if operation == "{op}":\n        return True\n    required = DECISIONS[operation][group]'))
        row['bypass']=test(root,bypass,1)
        run.write_text(text)
        row['rollback']=test(root,reversal,0)
        if op=='codex_protocol':
            row['rollback_positive']=test(root,positive,0)
        row['restored_sha256']=digest(run.read_text())
        assert row['restored_sha256']==row['original_sha256']
        results.append(row)
        print(op,'verified',flush=True)
Path('challenges.json').write_text(json.dumps(results,indent=2)+'\n')
Path('reversals.diff').write_text(''.join(diffs))
```
