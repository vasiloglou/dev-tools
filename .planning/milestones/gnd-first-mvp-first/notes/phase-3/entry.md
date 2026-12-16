# Phase 3 entry

Start at 6746c007 after [the phase 2 record](../../004-phase-2.md). The released dvtm 0.2.45 route resolved milestone. Admission under the existing ownership grace, managed hook readiness and reachability start exited 0. The active hook selection remains process-local. No prior open question is assigned to this phase.

The [controls](baseline.txt) exited 0 on beast-3 using the command below.

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_trials.py -k 'test_progress_record_integrity or test_progress_record_sections or test_progress_r1_record_format or test_verified_native_record_blocks or test_prove_parser_contract'
```

The existing reader pre-processes fenced sections then applies a multiline regular expression for each required heading. The record validator, verification and question sweep call it. The Prove parser contract in tests/test_phase_trials.py already audits Python calls with ast and symtable. Keep that stricter boundary. The component index examines definitions and python_reach.Index resolves calls across modules. Those tools provide useful patterns for finding bindings. Neither judges a section grammar or whether a consumer calls the canonical parser. A standalone phase copy cannot assume the full repository or the presence of a component index. Use the existing command surface and the standard library.

## Historical observation

Run this observation on a clean beast-3 checkout containing the tracked records at 6746c007. Use the same command with the output path changed for the candidate. Each row holds the SHA-256 of the original record and the digest of the sorted JSON result or refusal arguments, followed by the disposition. This checks the section interface on all inputs, independently of newer header requirements. It confers no retrospective approval.

```sh
python -I -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,runpy,subprocess
m=runpy.run_path('skills/phase/process-phase/scripts/milestone_state.py')
records={}
for name in sorted(subprocess.check_output(['git','ls-tree','-r','--name-only','6746c007','.planning/milestones'],text=True).splitlines()):
 p=Path(name)
 if len(p.parts)!=4 or not m['re'].fullmatch(m['RECORD'],p.name):continue
 data=p.read_bytes()
 body=data.decode().removeprefix('\ufeff').replace('\r\n','\n').partition('\n---\n')[2]
 scope=p.stem[4:]
 try: outcome=m['check_sections'](body,scope)
 except m['Refusal'] as exc: outcome=list(exc.args)
 digest=sha256(json.dumps(outcome,sort_keys=True).encode()).hexdigest()
 records[name]=[sha256(data).hexdigest(),digest,'accepted' if isinstance(outcome,dict) else outcome[-1]]
print(Counter(v[2] for v in records.values()))
print(len(records))
Path('../history3.json').write_text(json.dumps(records,sort_keys=True,indent=1)+'\n')
PY
```

The [manifest](history.json) covers 244 files. There were 111 accepted and 133 refused. The first missing or ambiguous title was Claim on 80, Gate output on 27, Open questions on 11, Boundary on 10 and Refactoring review on 5. Preserve those results and the original bytes.
