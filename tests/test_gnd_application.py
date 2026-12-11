import json
from pathlib import Path
import shutil
import subprocess
import sys
from textwrap import dedent

import pytest


EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "gnd-application"
INSTALL = ('uv tool install --python 3.11 "get-nick-done[synth] @ '
           'git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52"')


@pytest.fixture(scope="module")
def python_for_gnd():
    candidates = [sys.executable]
    executable = shutil.which("gnd")
    if executable:
        candidates.append(Path(executable).resolve().with_name("python"))
    for python in candidates:
        if Path(python).is_file() and subprocess.run(
            [python, "-c", "from gnd import api"], capture_output=True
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
