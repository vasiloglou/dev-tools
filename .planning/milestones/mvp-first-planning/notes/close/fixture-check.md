# Fixture check for 005 Q3

At the close candidate, the ordinary parity command exercised the installed provider pairs. These additional isolated checks used the same runner. The first mutation attempt instrumented the parent of an isolated interpreter. It exited 1 because the child did not inherit the observation function. The second check below puts the observation inside the process invoking the installed reader. It adds a file only in a temporary project. Both comparisons refused and reported the new path. No repository files, user Git settings or installed plugins were changed by these checks.

## Repetition

```sh
python -I -S -B - <<'PY'
from pathlib import Path
import tempfile,runpy,concurrent.futures
file=Path("devtools/plugin_parity.py").resolve()
m=runpy.run_path(str(file))
cases,_,_=m["catalog"]()
req={n:r for n,r in m["probe_requests"](cases).items() if r[0]=="milestone_state"}
assert req
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    attempts=[pool.submit(m["installed_probes"],side,req) for i in range(30) for side in ['dvtp','dvtm']]
    errors=[str(t.exception()) for t in attempts if t.exception()]
    print(len(attempts),"attempts",len(errors),"errors",errors[:2])
    assert not errors
PY
```

    60 attempts 0 errors []
    exit 0

## Deliberate change

```sh
python -I -S -B - <<'PY'
import runpy
from pathlib import Path
from tempfile import gettempdir, TemporaryDirectory
m=runpy.run_path(str(Path("devtools/plugin_parity.py").resolve()))
cases,_,_=m["catalog"]()
requests={k:v for k,v in m["probe_requests"](cases).items() if v[0]=="milestone_state"}
assert requests
scope=m["Probes"].premise_approval.__globals__
original=scope["command"]
def observe(*args,**kwargs):
    result=original(*args,**kwargs)
    if args[1:3]==("milestone","check"):
        project=Path.cwd().resolve()
        assert project.is_relative_to(root)
        assert (project/".planning/milestones/sample/notes/phase-1-approval.json").is_file()
        (project/"deliberate-change.txt").write_text("test")
    return result
scope["command"]=observe
for side in ["dvtp","dvtm"]:
    try:
        with TemporaryDirectory() as tmp:
            root=Path(tmp).resolve()
            plugin=m["install"](root,side)
            with m["chdir"](m["project_at"](root)):
                m["Probes"](plugin).milestone_state(plugin/next(iter(requests)))
    except ValueError as exc:
        assert "reading the spec changed the project" in str(exc) and "deliberate-change.txt" in str(exc),str(exc)
        print(side,"detected deliberate-change.txt")
    else:
        raise AssertionError(side)
PY
```

    dvtp detected deliberate-change.txt
    dvtm detected deliberate-change.txt
    exit 0
