# Phase 1 decision evidence

The frozen application was d9fbcacd, before controller or fixture changes.
The initial inventory left the large and dynamic modules on the frontier.
For each selected function, spans.json records the source path and digest,
inclusive line range, relative slice name and digest. Copy those exact bytes
from the frozen files into slices/ in a new recovery workspace. Keep the
original sources and test at their repository paths. The selected inventory
in model.recovery.json preserves the frontier and nine verified function
locators. It makes no whole-module recovery claim. The temporary workspace
name is part of the GND report identity.

On beast-3 the pinned GND 0.7.4 installation verified the recovery bundle.
The following commands ran from the disposable workspace, with the current
checkout supplied separately as CHECKOUT.

```sh
gnd recovery inventory . --source skills/coders/scripts --source slices --tests tests --out selected.json
gnd validate model.orm.yaml
gnd verbalize model model.orm.yaml
gnd recovery verify . model.recovery.json
gnd codegen model.orm.yaml --out ../old-bindings
gnd conformance model.orm.yaml ../old-bindings --format json
python3 bind.py . ../old-bindings
gnd validate codex-protocol/model.orm.yaml
gnd verbalize model codex-protocol/model.orm.yaml
gnd codegen codex-protocol/model.orm.yaml --out ../bindings
gnd conformance codex-protocol/model.orm.yaml ../bindings --format json
gnd diff model.orm.yaml codex-protocol/model.orm.yaml --format json
python3 bind.py codex-protocol ../bindings
python3 challenge.py "$CHECKOUT"
```

The recovered pin admits 0.177.4 and refuses 0.179.0, as observed at the
old launch boundary. Passive inspection did not test it. The new model
changes the existing operations, so this is a separate regenerated candidate.
GND's additive operation evolution does not modify an existing operation.
Both conformance reports include all four assertions with zero findings.
The structural diff alone gives no assurance of operation behavior.

The generated constructors build the ground observations in bindings.txt.
The controller includes the candidate table verbatim. Its adapter compares
the supplied readings at each precondition group, in launch order. The
minimum observation reading denotes the lower bound established by the
observed count. Parsing, comparison with live identifiers, the existing
capture and authorization checks and all effects stay in the host.
No GND runtime is installed into either plugin.

The [challenge report](challenges.json) and [model changes](reversals.diff)
cover three independent reversals. Each regenerated copy is validated and
checked for conformance. A second copy allows one operation unconditionally.
The relevant public test must reject each change. Restoring the bytes must
restore the expected outcome. Protocol cases run the isolated dvtp script.
The other cases use a disposable copy of the controller and its real capture
and accounting siblings with synthetic transport and trace data.

The [real static probes](real-inspection.json) were separate. Their export
digests refer to [the independently measured manifests](../phase-1-corpus/export-metadata.json).
Each successful inspection calls version and export once and starts no server.
The installed test doubles log both invocations. Neither a measured live
turn nor effective account or inventory data was collected for these probes.

## Reproduce the offline evidence

In a disposable workspace beside the generated directories, save the following two listings under the indicated names.

### bind.py

```python
import json,runpy,sys,pprint
from pathlib import Path
p=Path(sys.argv[1])
f=runpy.run_path(sys.argv[2]+'/model/tools.py')
policy={}
for op in json.loads((p/'model.orm.yaml').read_text())['operations']:
    name=f['allowed'](op['id'])['decision']
    policy[name]={}
    for group in op['preconditions']:
        expected={}
        for atom in group['require']:
            row=f[atom['fact_type']](**atom['bind'])
            expected[row['signal']]=row['reading']
        policy[name][group['id']]=expected
out='DECISIONS = {\n'
for op,groups in policy.items():
    out+='    "'+op+'": {\n'
    for name,row in groups.items():
        out+='        "'+name+'": '+json.dumps(row)+',\n'
    out+='    },\n'
(p/'bindings.txt').write_text(out+'}\n')
if str(p)=='.':
    for banner in ('0.177.4','0.179.0'):
        ok=all(policy[name][group]['banner']==banner for name,group in [('codex_protocol','pin'),('codex_route_identity','version')])
        print(banner,ok)
        assert ok==(banner=='0.177.4')
```

### challenge.py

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
        row=dict(operation=op,signal=signal,before=previous,after=replacement,original_sha256=digest(text),
                 baseline=test(root,reversal,0),negative=test(root,bypass,0))
        run.write_text(text.replace(bindings,changed))
        row['mutation']=test(root,reversal,1)
        run.write_text(text.replace('    required = DECISIONS[operation][group]',
                       f'    if operation == "{op}":\n        return True\n    required = DECISIONS[operation][group]'))
        row['bypass']=test(root,bypass,1)
        run.write_text(text)
        row['rollback']=test(root,reversal,0)
        row['restored_sha256']=digest(run.read_text())
        assert row['restored_sha256']==row['original_sha256']
        results.append(row)
        print(op,'verified',flush=True)
Path('challenges.json').write_text(json.dumps(results,indent=2)+'\n')
Path('reversals.diff').write_text(''.join(diffs))
```
