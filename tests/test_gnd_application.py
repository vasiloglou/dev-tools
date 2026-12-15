import json
from pathlib import Path
import shutil
import subprocess
import sys
from textwrap import dedent

import pytest


EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "gnd-application"
GND_REPO = "https://github.com/vasiloglou/gnd-public"
GND_COMMIT = json.loads((EXAMPLE.parents[1] / "devtools/toolchain.json").read_bytes())["gnd-revision"]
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


@pytest.mark.parametrize("args", [("1.5",), (), ("17", "15")],
                         ids=["non-integer", "no-args", "two-args"])
def test_invalid_input(run_app, args):
    assert_error(run_app(*args), 2, "integer")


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
        import os
        from unittest.mock import Mock
        import select_number as app
        before = os.fstat(1)
        try:
            app.main(["17"], providers={"is_prime": Mock(side_effect=KeyboardInterrupt)})
        except KeyboardInterrupt:
            assert os.path.samestat(before, os.fstat(1))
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
    proc = run_app(str(answer), code=r"""
        import logging, os, subprocess, sys
        import select_number as app
        stdout = sys.stdout
        logging.basicConfig(stream=stdout, format="%(message)s")
        def provider(number):
            os.write(1, b"99\n")
            subprocess.run([sys.executable, "-c", "print('child')"], check=True)
            print("printed")
            logging.warning("logged")
            stdout.write("buffered\n")
            return sys.argv[1] == "True"
        raise SystemExit(app.main(["17"], providers={"is_prime": provider}))
    """)
    assert proc.returncode == (0 if answer else 1), proc.stderr
    assert proc.stdout == ("17\n" if answer else "")
    assert {"99", "child", "printed", "logged", "buffered"} <= set(proc.stderr.splitlines())


@pytest.mark.parametrize("action", ["return", "exit"])
def test_checker_diagnostic(run_app, action):
    proc = run_app(action, code="""
        from gnd import api
        import sys
        from unittest.mock import patch
        import select_number as app
        transition = api.transition
        def checker(*args):
            print("checker diagnostic")
            if sys.argv[1] == "exit":
                raise SystemExit(0)
            return transition(*args)
        print("before")
        with patch.object(api, "transition", checker):
            status = app.main(["17"])
        print("restored")
        sys.exit(status)
    """)
    assert proc.returncode == (2 if action == "exit" else 0), proc.stderr
    expected = ["before", "restored"] if action == "exit" else ["before", "17", "restored"]
    assert proc.stdout.splitlines() == expected
    assert "checker diagnostic" in proc.stderr
    if action == "exit":
        assert "GND error: SystemExit" in proc.stderr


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
        report = app.select_number(1, providers={"is_prime": lambda number: True})["report"]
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


@pytest.mark.parametrize("number", [15, 17])
def test_verdict_must_agree_with_failed_checks(run_app, number):
    proc = run_app(str(number), code="""
        import sys
        from unittest.mock import patch
        import select_number as app
        number = int(sys.argv[1])
        report = app.select_number(number)["report"]
        if number == 15:
            report.update(outcome="accepted", exit_code=0, acceptance_ready=True)
        else:
            report.update(outcome="violated", exit_code=1, acceptance_ready=False)
        with patch("gnd.api.transition", return_value=report):
            raise SystemExit(app.main([str(number)]))
    """)
    assert_error(proc, 2, "inconsistent transition evidence")


@pytest.mark.parametrize("number", [15, 17])
@pytest.mark.parametrize("case", [
    "binding", "operation", "model", "operations", "unevaluated", "error", "post", "extra",
])
def test_report_must_match_request(run_app, case, number):
    proc = run_app(case, str(number), code="""
        import sys
        from unittest.mock import patch
        import select_number as app
        number = int(sys.argv[2])
        report = app.select_number(number)["report"]
        walk = report["transition"]
        step, = walk["steps"]
        facts = walk["computed_post"]["facts"]
        case = sys.argv[1]
        if case == "binding":
            step["bindings"]["number"] = 32 - number
        elif case == "operation":
            step["operation"] = "other"
        elif case == "model":
            walk["model_digest"] = "stale"
        elif case == "operations":
            walk["operations_digest"] = "stale"
        elif case == "unevaluated":
            walk["evaluated"] = False
        elif case == "error":
            report["error"] = "failed"
        elif case == "post":
            facts["is_prime"] = [{"number": 99}]
        elif case == "extra":
            facts["unrelated"] = [{"number": 17}]
        with patch("gnd.api.transition", return_value=report):
            raise SystemExit(app.main([str(number)]))
    """)
    assert_error(proc, 2, "inconsistent transition evidence")


@pytest.mark.parametrize("field", ["kind", "obligation", "fact_type"])
def test_denial_must_identify_the_failed_precondition(run_app, field):
    proc = run_app(field, code="""
        import sys
        from unittest.mock import patch
        import select_number as app
        report = app.select_number(15)["report"]
        report["transition"]["steps"][0]["verdicts"][0][sys.argv[1]] = "other"
        with patch("gnd.api.transition", return_value=report):
            raise SystemExit(app.main(["15"]))
    """)
    assert_error(proc, 2, "inconsistent transition evidence")


@pytest.mark.parametrize("band", ["false", "0.0", "true", "1.0"])
def test_exit_band_requires_integer(run_app, band):
    proc = run_app(band, code="""
        import json, sys
        from unittest.mock import patch
        import select_number as app
        band = json.loads(sys.argv[1])
        number = 15 if band else 17
        report = app.select_number(number)["report"]
        report["exit_code"] = band
        with patch("gnd.api.transition", return_value=report):
            raise SystemExit(app.main([str(number)]))
    """)
    assert_error(proc, 2, "exit code")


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


def test_install_examples_use_the_toolchain_revision():
    readme = (EXAMPLE / "README.md").read_text(encoding="utf-8")
    guide = (EXAMPLE.parents[1] / "docs/gnd-application.html").read_text(encoding="utf-8")
    assert f"git+{GND_REPO}@{GND_COMMIT}" in readme
    assert f"{GND_REPO} at commit {GND_COMMIT}" in guide
