# Installed verification for #256

The capture exception concerns this development session. The product checks
use two distinct evidence sources.

1. On beast-3 the real installations and the archived Darwin CLI were used
   for version and experimental JSON schema export only. The four independent
   direct invocations and timing are in the model evidence. A separate
   instrumented replay compared the actual subprocess argument tails and
   rehashed every file just before cleanup. See [the call log](probe-calls.json).
   The first instrumentation attempt identified a launcher by the basename
   codex. That missed the resolved Node script. The retained run compares the
   selected absolute path to the executable path.
2. [Boundary cases](cli-boundaries.json) used a marker executable and invalid
   selections. The controller, progress and dispatch tests use disposable
   synthetic peers. They exercise real native record selection and journals
   with controlled timestamps, usage, account and session data. The two live
   inventories behind the earlier configuration refusals remain unknown.

## Rerun the argument and digest observation

Run the following from the checkout with Python 3.11 in isolated mode.
The sibling legacy directory holds the already verified older binary.

```python
import hashlib,sys,os,shutil,json,runpy,io,contextlib
from pathlib import Path
metadata=json.load(open('.planning/milestones/codex-usage-compatibility/notes/phase-1-corpus/export-metadata.json'))
calls=[]
paths=[]
def record(event,args):
    if event=='subprocess.Popen' and Path(args[0]).resolve()==selected:
        calls.append(args[1][1:])
        if args[1][1:]!=['--version'] and args[1][1:]!=['app-server','generate-json-schema','--experimental','--out','schema']:
            raise AssertionError('unexpected launch')
    if event=='shutil.rmtree':
        root=Path(args[0])/'schema'
        if root.is_dir():
            pairs=sorted((p.relative_to(root).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()) for p in root.rglob('*') if p.is_file())
            paths.append(hashlib.sha256(json.dumps(pairs,separators=(',',':')).encode()).hexdigest())
sys.addaudithook(record)
result=[]
for side in ('dvtp','dvtm'):
    script=Path('plugins')/side/'skills/coders/scripts/usage_controller.py'
    sys.path.insert(0,str(script.parent.resolve()))
    main=runpy.run_path(str(script))['main']
    for row,cli in zip(metadata,('../legacy/package/vendor/aarch64-apple-darwin/bin/codex',shutil.which('codex'))):
        selected=Path(cli).resolve()
        paths.clear()
        calls.clear()
        out,err=io.StringIO(),io.StringIO()
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(err):
            code=main(['inspect','--repo',os.getcwd(),'--client','codex','--executable',str(Path(cli).resolve())])
        assert code==0 and not err.getvalue() and len(calls)==2 and paths==[row['tree_sha256']], (code,calls,paths)
        result.append(dict(side=side,banner=row['cli'],commands=list(calls),export_sha256=paths[0],exit=code))
    for name in ('usage_accounting','usage_capture'):
        sys.modules.pop(name,None)
    sys.path.pop(0)
print(json.dumps(result,indent=2))
```

## Rerun the entry refusals

```python
import json,os,pathlib,subprocess,tempfile,sys,hashlib
from pathlib import Path
repo=Path.cwd()
audit=[]
with tempfile.TemporaryDirectory() as tmp:
    temp=Path(tmp).resolve()
    cli=temp/'client'
    cli.write_text('#!/bin/sh\ntouch "' + str(temp/'unexpected') + '"\nexit 127\n')
    cli.chmod(0o700)
    nonexec=temp/'nonexec'
    nonexec.write_text('nothing\n')
    for side in ('dvtm','dvtp'):
        script=repo/'plugins'/side/'skills/coders/scripts/usage_controller.py'
        def inspect(label,client,root,args,code,message):
            result=subprocess.run([sys.executable,'-E','-s','-B',script,'inspect','--repo',root,'--client',client,*args],capture_output=True,text=True)
            assert result.returncode==code and not result.stdout
            if code==1:
                assert result.stderr==message+'\n'
            else:
                assert message in result.stderr
            assert not (temp/'unexpected').exists()
            audit.append(dict(side=side,case=label,exit=result.returncode,client_calls=0))
        for name,path in [('missing',temp/'missing'),('nonexecutable',nonexec),('directory',temp)]:
            inspect(name,'codex',repo,['--executable',path],1,'Select a trusted absolute Codex executable.')
        inspect('wrong-client','claude',repo,['--executable',cli],1,'Select the supported Codex client.')
        inspect('not-git','codex',temp,['--executable',cli],1,'Select a Git checkout root.')
        inspect('missing-argument','codex',repo,['--executable'],2,'expected one argument')
print(json.dumps(audit,indent=2))
```

## Rebuild both fixture projections

The [two digests](projections.json) bind the complete exported trees to the
projected documents checked in test_codex_protocol_exports. Run this listing
on beast-3 with the older binary in the sibling legacy directory. It reads
the full dispatch unions, removes annotations and keeps the referenced
definitions. The separate installed inspection consumes each complete tree.

```sh
"$DVT_PYTHON" -I -B - <<'PY'
from pathlib import Path
import tempfile, shutil, json, os, subprocess, hashlib
facts=[]
for exe in (Path("../legacy/package/vendor/aarch64-apple-darwin/bin/codex"), Path(shutil.which('codex'))):
 with tempfile.TemporaryDirectory() as work:
  exe=exe.resolve()
  env={'HOME':work,'PATH':str(Path(shutil.which("node")).parent)+':/opt/homebrew/bin:/usr/bin:/bin'}
  version=subprocess.check_output([exe,"--version"],env=env,cwd=work,timeout=10,stderr=subprocess.DEVNULL).decode().strip()
  subprocess.run([exe,"app-server","generate-json-schema","--experimental","--out","schema"],cwd=work,env=env,timeout=10,check=True,stderr=subprocess.DEVNULL)
  root=Path(work)/'schema'
  pairs=sorted((p.relative_to(root).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()) for p in root.rglob('*') if p.is_file())
  doc={k:json.loads((root/k).read_bytes()) for k,v in pairs}
  prefix=('v1/Initialize','v2/GetAccount','v2/ExperimentalFeatureList','v2/ListMcpServerStatus','v2/ThreadStart','v2/TurnStart','DynamicToolCall')
  selected=[p+s+'.json' for p in prefix for s in ('Params','Response')]+['v2/TurnCompletedNotification.json','v2/TurnStartedNotification.json']
  methods=('initialize','initialized','account/read','experimentalFeature/list','mcpServerStatus/list','thread/start','turn/start','turn/started','turn/completed')
  for name in ('ClientRequest.json','ClientNotification.json','ServerRequest.json','ServerNotification.json'):
   d=doc[name]
   if name!='ServerRequest.json': d['oneOf']=[v for v in d['oneOf'] if v['properties']['method']['enum'][0] in methods]
   selected.append(name)
  data={}
  def strip(v):
   if type(v)==list: return [strip(x) for x in v]
   if type(v)!=dict:return v
   return {k:strip(x) for k,x in v.items() if k not in ('title','description','$schema') or isinstance(x,dict)}
  import re
  for name in selected:
   d=strip(doc[name])
   defs=d.pop('definitions',{})
   used={}
   pending=[d]
   while pending:
    for key in re.findall('#/definitions/([^"]+)',json.dumps(pending.pop())):
     if key not in used: used[key]=defs[key];pending.append(defs[key])
   if used:d['definitions']=used
   data[name]=d
  tree=hashlib.sha256(json.dumps(pairs,separators=(',',':')).encode()).hexdigest()
  assert tree==next(x['tree_sha256'] for x in json.load(open('.planning/milestones/codex-usage-compatibility/notes/phase-1-corpus/export-metadata.json')) if x['cli']==version)
  out=Path("tests/fixtures/codex-protocol")/(version.split()[1]+'.json')
  assert json.loads(out.read_bytes())==dict(tree_sha256=tree,documents=data)
  digest=hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest()
  facts.append(dict(version=version,files=len(pairs),tree_sha256=tree,projection_sha256=digest))
print(json.dumps(facts,indent=2))
PY
```

## Verify the JSON boundary

The [reader audit](reader-audit.json) identifies the inspected source and call
chain from read_protocol to probe_codex. On the same beast-3 checkout the
following check exited 0. Quoted punctuation stayed part of a description.
An exposed extra brace refused the export.

```python
import json, sys, tempfile, time
from pathlib import Path
sys.path.insert(0, str(Path("skills/coders/scripts").resolve()))
import usage_controller as controller
docs = json.loads(Path("tests/fixtures/codex-protocol/0.179.0.json").read_bytes())["documents"]
with tempfile.TemporaryDirectory() as home:
    root = Path(home).resolve()
    for name, document in docs.items():
        path = root / name
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps(document))
    extra = root / "unused.json"
    extra.write_text(json.dumps({"description": '"}, "method": "item/tool/other", "threadId": {'}))
    readings = controller.read_protocol(root, deadline=time.monotonic()+10)
    assert all(controller.admits("codex_protocol", k, **v) for k,v in readings.items())
    extra.write_text(extra.read_text() + "}")
    try:
        controller.read_protocol(root, deadline=time.monotonic()+10)
    except controller.Compatibility as problem:
        assert problem.reason == "schema"
    else:
        raise AssertionError("unexpected structural delimiter accepted")
print("quoted delimiter accepted, extra structural delimiter refused")
```
