## .planning/milestones/gnd-application-skill/notes/reviews/phase-1-panel/diff.patch

SHA-256 ff8f0e234205a8b12b075f784fc869ea4b057b5e30d077193624d5d97e562511

diff --git a/examples/gnd-application/select_number.py b/examples/gnd-application/select_number.py
index 24ced62d..0cb5037e 100644
--- a/examples/gnd-application/select_number.py
+++ b/examples/gnd-application/select_number.py
@@ -1,5 +1,6 @@
 """Evaluate one bound predicate and let GND check the select operation."""
 
+from contextlib import redirect_stdout
 import json
 from math import isqrt
 from pathlib import Path
@@ -26,19 +27,31 @@ def select_number(number: int, *, providers=None, model_path: Path = MODEL):
     if type(number) is not int:
         raise ValueError("expected one integer")
     model = load_model(model_path)
-    operation, = model.operations
-    precondition, = operation["preconditions"]
-    atom, = precondition["require"]
-    name = atom["fact_type"]
-    arguments = {"number": number}
-    row = {role: arguments[variable.removeprefix("$")] for role, variable in atom["bind"].items()}
+    match model.operations:
+        case [{"parameters": [{"name": parameter}], "preconditions": [precondition]} as operation]:
+            arguments = {parameter: number}
+        case _:
+            raise BindingError("expected one operation with one parameter and one precondition")
+
+    variable = f"${parameter}"
+    match precondition:
+        case {"require": [{"fact_type": name, "bind": dict() as bindings}]}:
+            if list(bindings.values()) != [variable]:
+                raise BindingError(f"{name} must bind one role to {variable}")
+            row = dict.fromkeys(bindings, number)
+        case _:
+            raise BindingError("expected one required predicate with a bound role")
+    selection = {"fact_type": "selected", "bind": {"number": variable}}
+    if operation.get("effects") != [{"assert": selection}]:
+        raise BindingError(f"expected one effect asserting selected.number from {variable}")
     if providers is None:
         providers = {"is_prime": is_prime}
     if name not in providers:
         raise BindingError(f"missing provider for {name}")
     try:
-        observed = providers[name](**row)
-    except Exception as exc:
+        with redirect_stdout(sys.stderr):
+            observed = providers[name](**row)
+    except (Exception, SystemExit) as exc:
         raise BindingError(f"{name} provider raised {type(exc).__name__}: {exc}") from exc
     if type(observed) is not bool:
         raise BindingError(f"{name} must return bool, got {type(observed).__name__}")
@@ -82,7 +95,8 @@ def main(argv, *, providers=None, model_path: Path = MODEL):
             return 2
         rows = report["transition"]["computed_post"]["facts"].get("selected")
         if rows != [{"number": number}] or type(rows[0]["number"]) is not int:
-            raise ValueError("expected selected row for the requested integer")
+            print("output error: expected selected row for the requested integer", file=sys.stderr)
+            return 2
         print(rows[0]["number"])
         return 0
     except BindingError as exc:
diff --git a/tests/test_gnd_application.py b/tests/test_gnd_application.py
index e126ca09..4004be38 100644
--- a/tests/test_gnd_application.py
+++ b/tests/test_gnd_application.py
@@ -9,19 +9,33 @@ import pytest
 
 
 EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "gnd-application"
-INSTALL = ('uv tool install --python 3.11 "get-nick-done[synth] @ '
-           'git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52"')
+GND_REPO = "https://github.com/vasiloglou/gnd-public"
+GND_COMMIT = "391db8dea8f0fd488d1e07fce7fae34d3579bb52"
+INSTALL = f'uv tool install --python 3.11 "get-nick-done[synth] @ git+{GND_REPO}@{GND_COMMIT}"'
 
 
 @pytest.fixture(scope="module")
 def python_for_gnd():
+    return find_pinned_python()
+
+
+def find_pinned_python():
+    probe = dedent("""
+        import json, sys
+        from importlib.metadata import distribution
+        from gnd import api
+        source = json.loads(distribution("get-nick-done").read_text("direct_url.json"))
+        vcs = source.get("vcs_info", {})
+        sys.exit(0 if source.get("url") == sys.argv[1] and vcs.get("vcs") == "git"
+                 and vcs.get("commit_id") == sys.argv[2] else 1)
+    """)
     candidates = [sys.executable]
     executable = shutil.which("gnd")
     if executable:
         candidates.append(Path(executable).resolve().with_name("python"))
     for python in candidates:
         if Path(python).is_file() and subprocess.run(
-            [python, "-c", "from gnd import api"], capture_output=True
+            [python, "-I", "-c", probe, GND_REPO, GND_COMMIT], capture_output=True
         ).returncode == 0:
             return python
     pytest.fail(f"Install the pinned GND executable on PATH with {INSTALL}")
@@ -178,3 +192,136 @@ def test_missing_selection(run_app):
             raise SystemExit(app.main(["17"]))
     """)
     assert_error(proc, 2, "selected")
+
+
+@pytest.mark.parametrize("code", ["0", "1", "lookup unavailable"])
+def test_provider_exit(run_app, code):
+    proc = run_app(code, code="""
+        import sys
+        from unittest.mock import patch
+        import select_number as app
+        def provider(number):
+            sys.exit(int(sys.argv[1]) if sys.argv[1].isdigit() else sys.argv[1])
+        with patch("gnd.api.transition") as checker:
+            status = app.main(["17"], providers={"is_prime": provider})
+            checker.assert_not_called()
+        sys.exit(status)
+    """)
+    assert_error(proc, 2, "binding error", "is_prime", "SystemExit")
+
+
+def test_provider_interrupt(run_app):
+    proc = run_app(code="""
+        from unittest.mock import Mock
+        import select_number as app
+        try:
+            app.main(["17"], providers={"is_prime": Mock(side_effect=KeyboardInterrupt)})
+        except KeyboardInterrupt:
+            pass
+        else:
+            raise AssertionError("interrupt swallowed")
+    """)
+    assert proc.returncode == 0, proc.stderr
+    assert proc.stdout == ""
+
+
+@pytest.mark.parametrize("term", ['"number"', '17', '"$"'])
+def test_unsupported_term(run_app, tmp_path, term):
+    model = tmp_path / "model.orm.yaml"
+    model.write_text(model.read_text().replace('"$number"', term, 1))
+    proc = run_app(code="""
+        from unittest.mock import Mock, patch
+        import select_number as app
+        provider = Mock(return_value=True)
+        with patch("gnd.api.transition") as checker:
+            status = app.main(["17"], providers={"is_prime": provider})
+            provider.assert_not_called()
+            checker.assert_not_called()
+        raise SystemExit(status)
+    """)
+    if term == '"$"':
+        assert_error(proc, 2, "GND", "no declared parameter")
+    else:
+        assert_error(proc, 2, "binding error", "is_prime")
+
+
+def test_operation_parameter(run_app, tmp_path):
+    model = tmp_path / "model.orm.yaml"
+    model.write_text(model.read_text().replace("name: number, object_type", "name: n, object_type")
+                     .replace("$number", "$n"))
+    proc = run_app("17")
+    assert proc.returncode == 0, proc.stderr
+    assert proc.stdout == "17\n"
+
+
+def test_unsupported_effect(run_app, tmp_path):
+    model = tmp_path / "model.orm.yaml"
+    model.write_text(model.read_text().replace("selected", "chosen"))
+    assert_error(run_app("17"), 2, "binding error", "selected")
+
+
+@pytest.mark.parametrize("answer", [True, False])
+def test_provider_diagnostic(run_app, answer):
+    proc = run_app(str(answer), code="""
+        import sys
+        import select_number as app
+        def provider(number):
+            print("99")
+            return sys.argv[1] == "True"
+        raise SystemExit(app.main(["17"], providers={"is_prime": provider}))
+    """)
+    assert proc.returncode == (0 if answer else 1), proc.stderr
+    assert proc.stdout == ("17\n" if answer else "")
+    assert "99" in proc.stderr.splitlines()
+
+
+@pytest.mark.parametrize("case,diagnostic", [
+    ("violated-zero", "violated"), ("accepted-one", "accepted"),
+    ("unready", "accepted"), ("truthy-ready", "accepted"), ("bool-row", "selected"),
+])
+def test_output_guard(run_app, case, diagnostic):
+    proc = run_app(case, code="""
+        import sys
+        from unittest.mock import patch
+        import select_number as app
+        case = sys.argv[1]
+        report = app.select_number(1)["report"]
+        report.update(outcome="accepted", exit_code=0, acceptance_ready=True)
+        if case == "violated-zero":
+            report["outcome"] = "violated"
+        elif case == "accepted-one":
+            report["exit_code"] = 1
+        elif case == "bool-row":
+            report["transition"]["computed_post"]["facts"]["selected"] = [{"number": True}]
+        else:
+            report["acceptance_ready"] = 1 if case == "truthy-ready" else False
+        with patch("gnd.api.transition", return_value=report):
+            raise SystemExit(app.main(["1"]))
+    """)
+    assert_error(proc, 2, diagnostic)
+
+
+@pytest.mark.parametrize("url,revision", [
+    (GND_REPO, "0" * 40),
+    ("https://example.org/other", GND_COMMIT),
+])
+def test_reject_unpinned_distribution(tmp_path, monkeypatch, url, revision):
+    import venv
+
+    env = tmp_path / "env"
+    venv.EnvBuilder().create(env)
+    python = env / "bin" / "python"
+    site = Path(subprocess.check_output(
+        [python, "-c", "import sysconfig; print(sysconfig.get_path('purelib'))"], text=True
+    ).strip())
+    (site / "gnd.py").write_text("api = object()\n")
+    metadata = site / "get_nick_done-1.dist-info"
+    metadata.mkdir()
+    (metadata / "METADATA").write_text("Name: get-nick-done\nVersion: 1\n")
+    (metadata / "direct_url.json").write_text(json.dumps({
+        "url": url, "vcs_info": {"vcs": "git", "commit_id": revision},
+    }))
+    monkeypatch.setattr(sys, "executable", str(python))
+    monkeypatch.setenv("PATH", str(env / "bin"))
+    with pytest.raises(pytest.fail.Exception, match="Install the pinned GND"):
+        find_pinned_python()


## examples/gnd-application/select_number.py

SHA-256 209c176fcc3fe10a7920d4fdde5ce5623d6262699e240138838948888371dd8a

"""Evaluate one bound predicate and let GND check the select operation."""

from contextlib import redirect_stdout
import json
from math import isqrt
from pathlib import Path
import sys


MODEL = Path(__file__).with_name("model.orm.yaml")


class BindingError(ValueError):
    """The requested predicate could not supply a Boolean observation."""


def is_prime(number: int) -> bool:
    return number >= 2 and all(number % d for d in range(2, isqrt(number) + 1))


def select_number(number: int, *, providers=None, model_path: Path = MODEL):
    from gnd import api
    from gnd.model import load_model
    from gnd.population import load_population_bytes
    from gnd.transition import model_digest, operations_digest

    if type(number) is not int:
        raise ValueError("expected one integer")
    model = load_model(model_path)
    match model.operations:
        case [{"parameters": [{"name": parameter}], "preconditions": [precondition]} as operation]:
            arguments = {parameter: number}
        case _:
            raise BindingError("expected one operation with one parameter and one precondition")

    variable = f"${parameter}"
    match precondition:
        case {"require": [{"fact_type": name, "bind": dict() as bindings}]}:
            if list(bindings.values()) != [variable]:
                raise BindingError(f"{name} must bind one role to {variable}")
            row = dict.fromkeys(bindings, number)
        case _:
            raise BindingError("expected one required predicate with a bound role")
    selection = {"fact_type": "selected", "bind": {"number": variable}}
    if operation.get("effects") != [{"assert": selection}]:
        raise BindingError(f"expected one effect asserting selected.number from {variable}")
    if providers is None:
        providers = {"is_prime": is_prime}
    if name not in providers:
        raise BindingError(f"missing provider for {name}")
    try:
        with redirect_stdout(sys.stderr):
            observed = providers[name](**row)
    except (Exception, SystemExit) as exc:
        raise BindingError(f"{name} provider raised {type(exc).__name__}: {exc}") from exc
    if type(observed) is not bool:
        raise BindingError(f"{name} must return bool, got {type(observed).__name__}")

    population = {
        "population": {"model": model_path.name, "model_id": model.model_id,
                       "source": "synthetic", "covers": ["selected"]},
        "facts": {name: [row] if observed else [], "selected": []},
    }
    pre = load_population_bytes(json.dumps(population).encode(), source="input.json", model=model)
    steps = {
        "steps_schema": 1, "model": model_path.name, "model_digest": model_digest(model),
        "operations_digest": operations_digest(model.operations),
        "steps": [{"op": operation["id"], "bindings": arguments}],
    }
    report = api.transition(model, pre, steps)
    return {"report": report, "evaluations": [{"fact_type": name, "bindings": row, "result": observed}]}


def main(argv, *, providers=None, model_path: Path = MODEL):
    try:
        if len(argv) != 1:
            raise ValueError
        number = int(argv[0])
    except ValueError:
        print("input error: expected one integer", file=sys.stderr)
        return 2

    try:
        report = select_number(number, providers=providers, model_path=model_path)["report"]
        verdict = report["outcome"], report["exit_code"]
        if verdict == ("violated", 1):
            print("GND violated", file=sys.stderr)
            for step in report["transition"]["steps"]:
                for finding in step["verdicts"]:
                    if finding["verdict"] == "fail":
                        print(finding["locator"], finding["message"], file=sys.stderr)
            return 1
        if verdict != ("accepted", 0) or report["acceptance_ready"] is not True:
            print(f"GND {verdict[0]} (exit {verdict[1]})", file=sys.stderr)
            return 2
        rows = report["transition"]["computed_post"]["facts"].get("selected")
        if rows != [{"number": number}] or type(rows[0]["number"]) is not int:
            print("output error: expected selected row for the requested integer", file=sys.stderr)
            return 2
        print(rows[0]["number"])
        return 0
    except BindingError as exc:
        print(f"binding error: {exc}", file=sys.stderr)
    except Exception as exc:
        print(f"GND error: {type(exc).__name__}: {exc}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))


## examples/gnd-application/model.orm.yaml

SHA-256 e01df701c35ebe022974389ad1e78ddf75ef5da1c9bf9d1c0a0156bdb03dddb3

version: 2
model_id: urn:example:prime
object_types:
  - {id: number, name: Number, kind: value, primitive: Integer}
fact_types:
  - id: is_prime
    reading: "{Number} is prime"
    roles: [{object_type: number, role_name: number}]
  - id: selected
    reading: "{Number} is selected"
    roles: [{object_type: number, role_name: number}]
operations:
  - id: select
    reading: "Select {Number}"
    parameters: [{name: number, object_type: number}]
    preconditions:
      - id: prime_only
        require: [{fact_type: is_prime, bind: {number: "$number"}}]
        modality: alethic
        source: explicit
        status: confirmed
        provenance: {user_quote: "Only a prime number may be selected."}
    effects:
      - assert: {fact_type: selected, bind: {number: "$number"}}
    frame: {modality: alethic}
    source: explicit
    status: confirmed
    provenance: {user_quote: "Select the requested prime."}


## examples/gnd-application/README.md

SHA-256 12b322e51337d13bddd3aa9f92e430a6d0a694613818987d3bb1ad80f7fea189

# Select a prime number with GND

Run this command from the directory containing this README. Replace `17` with the integer to check.

```sh
uv run --no-project --python 3.11 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python select_number.py 17
```

| Input or condition | Exit | Output |
|---|---|---|
| 17 | 0 | The selected integer on stdout |
| 15 | 1 | The failed `prime_only` precondition on stderr |
| Provider, input or checker error | 2 | A diagnostic on stderr |

The pinned model validator rejects direct calls to project functions. The Python
application reads the fact name and bound role from the operation’s precondition
and calls the registered provider once. The default provider, `is_prime(number: int) -> bool`,
exercises this binding. A bounded model could express primality with divisor facts,
modulo and negation.

Each invocation starts with an empty, covered `selected` relation. A true observation
supplies the candidate’s `is_prime` row. A false observation supplies no row. Testing
one candidate leaves coverage of the full prime relation undeclared. GND checks
the precondition and computes the selection effect.

Call `select_number(number, providers=..., model_path=...)` to inspect the raw GND
`report` and ordered `evaluations`. Each evaluation records the fact name, bound
roles and Boolean result. A binding failure raises `BindingError`. GND can compute
a hypothetical post even for a violation. The command publishes the selected row
only after an accepted transition.


## tests/test_gnd_application.py

SHA-256 f5c663d009fe374579d215414c3ac02244c4e478ef58c3e5a1fd3ddb13b95018

import json
from pathlib import Path
import shutil
import subprocess
import sys
from textwrap import dedent

import pytest


EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "gnd-application"
GND_REPO = "https://github.com/vasiloglou/gnd-public"
GND_COMMIT = "391db8dea8f0fd488d1e07fce7fae34d3579bb52"
INSTALL = f'uv tool install --python 3.11 "get-nick-done[synth] @ git+{GND_REPO}@{GND_COMMIT}"'


@pytest.fixture(scope="module")
def python_for_gnd():
    return find_pinned_python()


def find_pinned_python():
    probe = dedent("""
        import json, sys
        from importlib.metadata import distribution
        from gnd import api
        source = json.loads(distribution("get-nick-done").read_text("direct_url.json"))
        vcs = source.get("vcs_info", {})
        sys.exit(0 if source.get("url") == sys.argv[1] and vcs.get("vcs") == "git"
                 and vcs.get("commit_id") == sys.argv[2] else 1)
    """)
    candidates = [sys.executable]
    executable = shutil.which("gnd")
    if executable:
        candidates.append(Path(executable).resolve().with_name("python"))
    for python in candidates:
        if Path(python).is_file() and subprocess.run(
            [python, "-I", "-c", probe, GND_REPO, GND_COMMIT], capture_output=True
        ).returncode == 0:
            return python
    pytest.fail(f"Install the pinned GND executable on PATH with {INSTALL}")


@pytest.fixture
def run_app(tmp_path, python_for_gnd):
    shutil.copytree(EXAMPLE, tmp_path, dirs_exist_ok=True)

    def run(*args, code=None):
        command = ["select_number.py"] if code is None else ["-c", dedent(code)]
        return subprocess.run([python_for_gnd, *command, *args], cwd=tmp_path,
                              text=True, capture_output=True, timeout=30)
    return run


def assert_error(proc, status, *diagnostics):
    assert proc.returncode == status, proc.stderr
    assert proc.stdout == ""
    for diagnostic in diagnostics:
        assert diagnostic in proc.stderr, proc.stderr
    assert "Traceback" not in proc.stderr


@pytest.mark.parametrize("number,prime", [(17, True), (15, False)])
def test_selection(run_app, number, prime):
    cli = run_app(str(number))
    if prime:
        assert cli.returncode == 0, cli.stderr
        assert cli.stdout == "17\n"
    else:
        assert_error(cli, 1, "prime_only")

    proc = run_app(str(number), code="""
        import json, sys
        import select_number as app
        from unittest.mock import Mock
        provider = Mock(wraps=app.is_prime)
        number = int(sys.argv[1])
        result = app.select_number(number, providers={"is_prime": provider})
        provider.assert_called_once_with(number=number)
        print(json.dumps(result))
    """)
    assert proc.returncode == 0, proc.stderr
    result = json.loads(proc.stdout)
    row = {"number": number}
    assert result["evaluations"] == [{"fact_type": "is_prime", "bindings": row, "result": prime}]
    report = result["report"]
    assert report["outcome"] == ("accepted" if prime else "violated")
    transition = report["transition"]
    post = transition["computed_post"]
    assert post["population"]["covers"] == ["selected"]
    assert post["facts"]["selected"] == [row]  # Hypothetical even on rejection.
    assert post["facts"]["is_prime"] == ([row] if prime else [])
    coverage = transition["pre_snapshot"]["coverage"]
    assert coverage["is_prime"]["declared"] == "undeclared"
    assert coverage["selected"] == {"declared": "declared", "facts": 0}


@pytest.mark.parametrize("case,diagnostic", [
    ("missing", "missing provider"), ("raising", "provider raised"), ("invalid", "must return bool"),
])
def test_binding_failure(run_app, case, diagnostic):
    proc = run_app(case, code="""
        import sys
        from unittest.mock import patch
        import select_number as app
        def broken(number):
            raise RuntimeError("lookup unavailable")
        registry = {"missing": {}, "raising": {"is_prime": broken},
                    "invalid": {"is_prime": lambda number: 1}}[sys.argv[1]]
        with patch("gnd.api.transition") as checker:
            status = app.main(["17"], providers=registry)
            checker.assert_not_called()
        sys.exit(status)
    """)
    assert_error(proc, 2, diagnostic, "is_prime")


def test_renamed_model_fact(run_app, tmp_path):
    model = tmp_path / "renamed.orm.yaml"
    model.write_text((tmp_path / "model.orm.yaml").read_text().replace("is_prime", "eligible"))
    proc = run_app(code="""
        from pathlib import Path
        import select_number as app
        raise SystemExit(app.main(["15"], providers={"eligible": lambda number: True},
                                  model_path=Path("renamed.orm.yaml")))
    """)
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout == "15\n"


def test_ill_formed_model(run_app, tmp_path):
    (tmp_path / "model.orm.yaml").write_text("fact_types: [")
    assert_error(run_app("17"), 2, "GND")


def test_unavailable_dependency(run_app):
    proc = run_app(code="""
        import sys
        sys.modules["gnd"] = None
        import select_number as app
        raise SystemExit(app.main(["17"]))
    """)
    assert_error(proc, 2, "gnd")


def test_invalid_input(run_app):
    assert_error(run_app("1.5"), 2, "integer")


def test_vacuous_native_uniqueness(run_app):
    proc = run_app(code="""
        from pathlib import Path
        from ruamel.yaml import YAML
        import select_number as app
        path = Path("constrained.orm.yaml")
        yaml = YAML(typ="safe")
        model = yaml.load(Path("model.orm.yaml"))
        selected = next(f for f in model["fact_types"] if f["id"] == "selected")
        selected["constraints"] = [{"type": "uniqueness", "roles": ["number"],
                                    "modality": "alethic", "source": "explicit", "status": "confirmed",
                                    "provenance": {"user_quote": "Select each number once."}}]
        yaml.dump(model, path)
        report = app.select_number(17, model_path=path)["report"]
        assert (report["outcome"], report["exit_code"]) == ("inadequate", 2)
        assert any(v["verdict"] == "vacuous" for v in report["transition"]["pre_snapshot"]["verdicts"])
        raise SystemExit(app.main(["17"], model_path=path))
    """)
    assert_error(proc, 2, "GND", "inadequate")


@pytest.mark.parametrize("outcome,band", [("indeterminate", 4), ("internal_error", 70)],
                         ids=["unchecked", "internal-error"])
def test_checker_error(run_app, outcome, band):
    proc = run_app(outcome, str(band), code="""
        import sys
        from unittest.mock import patch
        import select_number as app
        report = {"outcome": sys.argv[1], "exit_code": int(sys.argv[2]), "acceptance_ready": False}
        with patch("gnd.api.transition", return_value=report):
            raise SystemExit(app.main(["17"]))
    """)
    assert_error(proc, 2, "GND", outcome)


def test_missing_selection(run_app):
    proc = run_app(code="""
        from unittest.mock import patch
        import select_number as app
        report = app.select_number(17)["report"]
        del report["transition"]["computed_post"]["facts"]["selected"]
        with patch("gnd.api.transition", return_value=report):
            raise SystemExit(app.main(["17"]))
    """)
    assert_error(proc, 2, "selected")


@pytest.mark.parametrize("code", ["0", "1", "lookup unavailable"])
def test_provider_exit(run_app, code):
    proc = run_app(code, code="""
        import sys
        from unittest.mock import patch
        import select_number as app
        def provider(number):
            sys.exit(int(sys.argv[1]) if sys.argv[1].isdigit() else sys.argv[1])
        with patch("gnd.api.transition") as checker:
            status = app.main(["17"], providers={"is_prime": provider})
            checker.assert_not_called()
        sys.exit(status)
    """)
    assert_error(proc, 2, "binding error", "is_prime", "SystemExit")


def test_provider_interrupt(run_app):
    proc = run_app(code="""
        from unittest.mock import Mock
        import select_number as app
        try:
            app.main(["17"], providers={"is_prime": Mock(side_effect=KeyboardInterrupt)})
        except KeyboardInterrupt:
            pass
        else:
            raise AssertionError("interrupt swallowed")
    """)
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout == ""


@pytest.mark.parametrize("term", ['"number"', '17', '"$"'])
def test_unsupported_term(run_app, tmp_path, term):
    model = tmp_path / "model.orm.yaml"
    model.write_text(model.read_text().replace('"$number"', term, 1))
    proc = run_app(code="""
        from unittest.mock import Mock, patch
        import select_number as app
        provider = Mock(return_value=True)
        with patch("gnd.api.transition") as checker:
            status = app.main(["17"], providers={"is_prime": provider})
            provider.assert_not_called()
            checker.assert_not_called()
        raise SystemExit(status)
    """)
    if term == '"$"':
        assert_error(proc, 2, "GND", "no declared parameter")
    else:
        assert_error(proc, 2, "binding error", "is_prime")


def test_operation_parameter(run_app, tmp_path):
    model = tmp_path / "model.orm.yaml"
    model.write_text(model.read_text().replace("name: number, object_type", "name: n, object_type")
                     .replace("$number", "$n"))
    proc = run_app("17")
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout == "17\n"


def test_unsupported_effect(run_app, tmp_path):
    model = tmp_path / "model.orm.yaml"
    model.write_text(model.read_text().replace("selected", "chosen"))
    assert_error(run_app("17"), 2, "binding error", "selected")


@pytest.mark.parametrize("answer", [True, False])
def test_provider_diagnostic(run_app, answer):
    proc = run_app(str(answer), code="""
        import sys
        import select_number as app
        def provider(number):
            print("99")
            return sys.argv[1] == "True"
        raise SystemExit(app.main(["17"], providers={"is_prime": provider}))
    """)
    assert proc.returncode == (0 if answer else 1), proc.stderr
    assert proc.stdout == ("17\n" if answer else "")
    assert "99" in proc.stderr.splitlines()


@pytest.mark.parametrize("case,diagnostic", [
    ("violated-zero", "violated"), ("accepted-one", "accepted"),
    ("unready", "accepted"), ("truthy-ready", "accepted"), ("bool-row", "selected"),
])
def test_output_guard(run_app, case, diagnostic):
    proc = run_app(case, code="""
        import sys
        from unittest.mock import patch
        import select_number as app
        case = sys.argv[1]
        report = app.select_number(1)["report"]
        report.update(outcome="accepted", exit_code=0, acceptance_ready=True)
        if case == "violated-zero":
            report["outcome"] = "violated"
        elif case == "accepted-one":
            report["exit_code"] = 1
        elif case == "bool-row":
            report["transition"]["computed_post"]["facts"]["selected"] = [{"number": True}]
        else:
            report["acceptance_ready"] = 1 if case == "truthy-ready" else False
        with patch("gnd.api.transition", return_value=report):
            raise SystemExit(app.main(["1"]))
    """)
    assert_error(proc, 2, diagnostic)


@pytest.mark.parametrize("url,revision", [
    (GND_REPO, "0" * 40),
    ("https://example.org/other", GND_COMMIT),
])
def test_reject_unpinned_distribution(tmp_path, monkeypatch, url, revision):
    import venv

    env = tmp_path / "env"
    venv.EnvBuilder().create(env)
    python = env / "bin" / "python"
    site = Path(subprocess.check_output(
        [python, "-c", "import sysconfig; print(sysconfig.get_path('purelib'))"], text=True
    ).strip())
    (site / "gnd.py").write_text("api = object()\n")
    metadata = site / "get_nick_done-1.dist-info"
    metadata.mkdir()
    (metadata / "METADATA").write_text("Name: get-nick-done\nVersion: 1\n")
    (metadata / "direct_url.json").write_text(json.dumps({
        "url": url, "vcs_info": {"vcs": "git", "commit_id": revision},
    }))
    monkeypatch.setattr(sys, "executable", str(python))
    monkeypatch.setenv("PATH", str(env / "bin"))
    with pytest.raises(pytest.fail.Exception, match="Install the pinned GND"):
        find_pinned_python()
