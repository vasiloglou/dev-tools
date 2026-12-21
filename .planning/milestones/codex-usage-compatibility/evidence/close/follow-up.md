# Diagnostic and runtime selection checks

The two checks below ran on beast-3 at 2419a866 after Claude Code returned
its review. The command exited 1 with `2 failed in 0.79s`.

- F4 returned `Invalid Codex schema export.` in place of
  `Unsupported Codex turn event format.` It created no ledger or launch.
- F5 selected the harmless marker from checkout A while running in its linked
  checkout B. The test intercepted the assembled environment before a process
  could be started. It measured PATH selection alone.

Use a fresh sibling directory named close256 and run from the checkout root.

```sh
cat >../close256/test_categories.py <<'PY'
from pathlib import Path
import os
import pytest
from test_usage_controller import case, schemas, install_probe

def test_event_category(case):
    docs=schemas()
    for doc in (docs["ServerNotification.json"]["definitions"]["TurnCompletedNotification"],docs["v2/TurnCompletedNotification.json"]):
        del doc["properties"]
    cli=Path(case.route["executable"]).resolve()
    install_probe(cli,"0.179.0",docs)
    case.route["version"]="0.179.0"
    with pytest.raises(case.controller.Blocked) as problem:
        case.drive()
    assert not case.events("launch") and not list(case.state.iterdir())
    assert str(problem.value)=="Unsupported Codex turn event format."

def test_other_worktree_path(case,monkeypatch):
    # Inspect the assembled PATH only. Do not start any process via it.
    import time
    from shutil import which
    ctl=case.controller
    (case.a/"node").symlink_to("/usr/bin/true")
    monkeypatch.setenv("PATH",str(case.a)+":"+os.defpath)
    def observe(args,env,*_):
        node=which("node",path=env["PATH"])
        assert node is None or Path(node).resolve()!=Path("/usr/bin/true").resolve(), "other worktree runtime selected"
        raise RuntimeError("unselected")
    monkeypatch.setattr(ctl,"run_probe",observe)
    with pytest.raises(ctl.Blocked):
        ctl.probe_codex(case.route["executable"],deadline=time.monotonic()+10)
PY
PYTHONPATH="$PWD/tests" uv run --no-project --python 3.11 --with pytest python -m pytest -q ../close256/test_categories.py --tb=short
```
