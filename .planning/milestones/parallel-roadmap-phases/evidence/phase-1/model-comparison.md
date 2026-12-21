# Phase 1 model comparison

[Results](model-results.json) bind the GND model and delivered consumer to the pinned generator and raw result digests. The generated project was isolated on beast-3. The raw conformance and transition files are retained there outside Git. The architecture check covers the declared CLI and phase_eligibility surface. The combination checks below compare the model with the actual offline evaluator. The public installed tests separately exercise parsing, Git observations and consumer decisions.

Start with a clean temporary folder. Copy the delivered model there as model.orm.json and set root to the checkout. Use the GND interpreter at the recorded revision as G.

~~~sh
gnd validate model.orm.json > validate.txt || { head -c 800 validate.txt; exit 1; }; gnd verbalize model model.orm.json > verbalization.txt; gnd codegen model.orm.json --out app > generator.txt; gnd conformance model.orm.json app --format json > generator-conformance.json; cp "$root"/skills/milestone/process-roadmap/scripts/roadmap.py app/roadmap.py; "$G" -I -B - <<'PY'
from pathlib import Path
import json
from ruamel.yaml import YAML
f=Path("app/architecture.contract.yaml")
c=YAML(typ="safe").load(f.read_text())
c["modules"].append(dict(path="roadmap.py",symbols=[dict(name="main",parameters=["argv"]),dict(name="phase_eligibility",parameters=["body"])]))
c["entry_points"].append(dict(module="roadmap",subcommands=["preview","status"],flags=["--phases","--harness"],consumes=[],produces=[],exits=[dict(code=0,meaning="preview"),dict(code=2,meaning="refused")]))
f.write_text(json.dumps(c,indent=2)+"\n")
PY
gnd conformance model.orm.json app --format json > conformance.json
"$G" -I -B - "$root" <<'PY'
from pathlib import Path
import json,sys,runpy,itertools,hashlib
from gnd import api
from gnd.model import load_model
from gnd.population import load_population_bytes
from gnd.transition import model_digest, operations_digest
p=Path('model.orm.json')
entry=Path(sys.argv[1])/'skills/milestone/process-roadmap/scripts/roadmap.py'
assert entry.read_bytes()==Path('app/roadmap.py').read_bytes()
assert p.read_bytes()==(entry.parents[1]/"phase-preview"/p).read_bytes()
reader=runpy.run_path(str(entry))
rules=reader['phase_model']()
m=load_model(p)
names=[r['id'] for r in json.loads(p.read_text())['fact_types']]
report_rows=[]
for op in m.operations:
 inputs=[a['fact_type'] for pre in op['preconditions'] for a in pre['require']]
 effect=op['effects'][0]['assert']['fact_type']
 counts=[0,0]
 for sides in itertools.product((False,True),repeat=len(inputs)):
  key='03.2.1'
  facts=dict(zip(inputs,sides))
  raw={'population':{'model':p.name,'model_id':m.model_id,'source':'synthetic','covers':names},'facts':{n:[{'phase':key}] if facts.get(n) else [] for n in names}}
  pop=load_population_bytes(json.dumps(raw).encode(),source='case.json',model=m)
  steps={'steps_schema':1,'model':p.name,'model_digest':model_digest(m),'operations_digest':operations_digest(m.operations),'steps':[{'op':op['id'],'bindings':{'phase':key}}]}
  actual=api.transition(m,pop,steps)
  report_rows.append({'population':raw,'steps':steps,'report':actual})
  missing=reader['phase_decide'](rules[op['id']],facts)
  a=actual['outcome']=='accepted'
  assert a==all(sides)==(not missing)==(facts.get(effect) is True)
  assert actual['error'] is None and type(actual['exit_code']) is int and actual['exit_code']==int(not a)
  walk=actual['transition']
  assert walk['evaluated'] is True and walk['model_digest']==steps['model_digest'] and walk['operations_digest']==steps['operations_digest']
  if a:
   assert actual['acceptance_ready'] is True and walk['computed_post']['facts']=={**raw['facts'],effect:[{'phase':key}]}
  else:
   assert actual['outcome']=='violated' and any(v['verdict']=='fail' and v['kind']=='precondition' for v in walk['steps'][0]['verdicts'])
  counts[int(a)]+=1
 print(op['id'],counts,flush=True)
Path('transitions.json').write_text(json.dumps(report_rows,sort_keys=True)+'\n')
print(json.load(open('conformance.json'))['assertions'])
print(len(report_rows),'combinations',hashlib.sha256(Path("transitions.json").read_bytes()).hexdigest())
PY
~~~

All four conformance assertions ran without findings. The positive combinations established the exact postcondition. For every rejected combination the comparison checked the precondition violation and the absence of a decision. These observations cover the declared positive unary model. The loader checks its required minimum safety inputs before accepting any operation.
