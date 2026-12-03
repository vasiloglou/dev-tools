# Phase 1 spec rehearsal

Run the following Python block from the dev-tools root with Python 3.11 or later. It exercises JSON representation, real Git revision selection and legacy identity in a temporary repository. The planned dev-tools gate exits remain acceptance criteria for implementation.

```python
import ast
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    root = Path(folder)
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=root, text=True).strip()

    git("init", "-q")
    git("config", "user.name", "Spec fixture")
    git("config", "user.email", "fixture@example.invalid")
    plan = "01-01-PLAN.md"
    (root / plan).write_text("approved plan\n")
    (root / "jobs.py").write_text("def submit():\n    pass\n")
    git("add", ".")
    git("-c", "commit.gpgsign=false", "commit", "-qm", "approved plans")
    approved = git("rev-parse", "HEAD")
    old_plan = git("rev-parse", f"{approved}:{plan}")
    (root / "jobs.py").write_text("def submit():\n    pass\n\ndef retry():\n    pass\n")
    git("add", "jobs.py")
    git("-c", "commit.gpgsign=false", "commit", "-qm", "integrated repair")
    repair = git("rev-parse", "HEAD")
    definitions = lambda rev: [(n.name, n.lineno) for n in ast.parse(
        git("show", f"{rev}:jobs.py")).body if isinstance(n, ast.FunctionDef)]
    assert ("retry", 4) not in definitions(approved)
    assert ("retry", 4) in definitions(repair)
    (root / plan).write_text("changed plan\n")
    assert git("hash-object", plan) != old_plan
    assert git("rev-parse", f"{repair}:{plan}") == old_plan
    row = {"task":"01-02-T1", "target":"src/a|b.py", "candidate":"jobs.py",
           "line":4, "verdict":"reuses"}
    examples = [row, dict(row, candidate=None, search="retry", verdict="new because no match"),
                dict(row, candidate={"plan":"01-01","task":"01-01-T1",
                                     "target":"jobs.py","symbol":"submit"})]
    for item in examples[1:]:
        del item["line"]
    for item in examples:
        assert json.loads(json.dumps(item)) == item
    print("Three candidate forms round-trip, including a path containing a pipe.")
    print("The repair baseline resolves retry at line 4. The original base lacks it.")
    print("Legacy identity distinguishes unchanged committed bytes from an edited plan.")
```

Run on 2026-12-03. Each assertion held and the block exited 0. The existing public CLI fixture in tests/test_tools.py::test_a_plan_names_its_requirements_and_how_each_task_is_verified also exited 0 on the released baseline with one test passed. It accepts a plan with component-level evidence alone. This establishes the starting behavior for case A.

### Legacy DEC control

The following control also ran on the released baseline, using the same scratch-project builder as the existing pytest suite. With an empty inventory the transition exited 1, then exited 0 with the registered DEC. That observed second exit is the compatibility control for case N. The proposed adopted-mode refusal remains to be implemented.

```python
from pathlib import Path
import runpy
import tempfile

tools = runpy.run_path("tests/test_tools.py")
with tempfile.TemporaryDirectory() as folder:
    project = tools["new_project"](Path(folder))
    tools["planned"](project).unlink()
    tools["state"](project, current_phase='"01"', phase_status="gaps_found")
    (project / ".planning/DECISIONS.md").write_text("| DEC-001 | Owner accepted fixture waiver |\n")
    for extra, expected in [((), 1), (("--override", "DEC-001"), 0)]:
        code, result = tools["phase"](project, "advance", "--to", "plan_approved", *extra)
        assert code == expected, result
```
