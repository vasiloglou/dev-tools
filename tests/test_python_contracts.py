"""Black-box controls for the immutable Python contract replay."""

import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/commit-checks/scripts/python_contracts.py"
POLICY = Path(".devtools/python-safety.json")


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def save(repo):
    git(repo, "add", "--all")
    git(repo, "commit", "-qm", "fixture")
    return git(repo, "rev-parse", "HEAD")


def policy(root, contracts, amendments=()):
    (root / POLICY).parent.mkdir(exist_ok=True)
    (root / POLICY).write_text(json.dumps({"version": 1, "contracts": contracts, "amendments": list(amendments)}))


def compare(root, *extra, target="base", code=0):
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "compare", "--repo", str(root),
         "--target", target, "--head", "HEAD", "--python", sys.executable, *extra],
        capture_output=True, text=True, timeout=45,
    )
    assert result.returncode == code, result.stdout + result.stderr
    return json.loads(result.stdout)


@pytest.fixture
def project(tmp_path):
    repo=tmp_path / "project"
    repo.mkdir()
    git(repo, "init", "-qb", "main")
    git(repo, "config", "user.name", "Fixture")
    git(repo, "config", "user.email", "fixture@example.org")
    (repo / "tests").mkdir()
    (repo / "app").mkdir()
    (repo / "app/helper.py").write_text("VALUE = 3\n")
    (repo / "tests/test_contract.py").write_text(
        "from app.helper import VALUE\n"
        "def test_receipt_input():\n"
        "    assert VALUE == 3\n"
    )
    (repo / "tests/data.txt").write_text("accepted\n")
    contract = {
        "id": "sync.receipt-input", "owner": "sync.copies",
        "promise": "The contract observes its accepted result",
        "nodeid": "tests/test_contract.py::test_receipt_input",
        "watch": ["app"], "inputs": ["tests/test_contract.py", "tests/data.txt"],
        "required": True,
    }
    policy(repo, [contract])
    save(repo)
    git(repo, "branch", "base")
    return repo, contract


def test_unrelated_edit_selects_zero(project):
    repo, _ = project
    (repo / "only-docs.md").write_text("Documentation")
    save(repo)
    assert compare(repo)["selected"] == 0


def test_one_line_helper_regression_is_observed(project):
    repo, _ = project
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    report = compare(repo, code=1)
    assert report["selected"] == 1
    assert report["cases"][0]["result"] == "violation"


@pytest.mark.parametrize("filename,contents", [
    ("tests/test_contract.py", "import pytest\n@pytest.mark.skip\ndef test_receipt_input(): pass\n"),
    ("tests/data.txt", "candidate-only fixture contents\n"),
    ("pytest.ini", "[pytest]\naddopts = -k no_such_contract\n"),
    ("pyproject.toml", '[tool.pytest.ini_options]\naddopts = "-k no_such_contract"\n'),
    ("tox.ini", "[pytest]\naddopts = -k no_such_contract\n"),
    ("setup.cfg", "[tool:pytest]\naddopts = -k no_such_contract\n"),
])
def test_candidate_inputs_cannot_override_accepted_case(project, filename, contents):
    repo, _ = project
    (repo / filename).write_text(contents)
    save(repo)
    report = compare(repo, code=1)
    case = report["cases"][0]
    assert case["result"] == "satisfied"
    assert case["policy_change"] == "unapproved"


def test_missing_interpreter_is_unverified(project):
    repo, _ = project
    (repo / "app/helper.py").write_text("VALUE = 3  # change\n")
    save(repo)
    case = compare(repo, "--python", str(repo / "missing"), code=2)["cases"][0]
    assert case["result"] == "unverified"


def test_stale_report_cannot_satisfy_selected_case(project):
    repo, _ = project
    (repo / "app/helper.py").write_text("VALUE = 3  # first change\n")
    save(repo)
    prior = repo.parent / "prior.json"
    prior.write_text(json.dumps(compare(repo)))
    (repo / "app/helper.py").write_text("VALUE = 3  # further change\n")
    save(repo)
    report = compare(repo, "--inspect", "--prior", str(prior), code=2)
    assert report["cases"][0]["evidence"] == "stale"
    assert compare(repo, "--prior", str(prior))["cases"][0]["result"] == "satisfied"


def test_disabled_project_stays_disabled(project):
    repo, _ = project
    git(repo, "rm", str(POLICY))
    save(repo)
    git(repo, "branch", "disabled")
    assert compare(repo, target="disabled")["status"] == "disabled"


def test_policy_removal_cannot_exempt_its_own_diff(project):
    repo, _ = project
    git(repo, "rm", str(POLICY))
    save(repo)
    report = compare(repo, code=1)
    assert report["cases"][0]["policy_change"] == "unapproved"


def test_target_config_change_invalidates_prior_evidence(project):
    repo, _ = project
    (repo / "app/helper.py").write_text("VALUE = 3  # first change\n")
    save(repo)
    prior = repo.parent / "prior.json"
    prior.write_text(json.dumps(compare(repo)))
    (repo / "tests/data.txt").write_text("new accepted input\n")
    save(repo)
    git(repo, "branch", "new-base")
    (repo / "app/helper.py").write_text("VALUE = 3  # current change\n")
    save(repo)
    case = compare(repo, "--prior", str(prior), target="new-base")["cases"][0]
    assert case["result"] == "satisfied"
    assert case["evidence"] == "stale"


def test_missing_base_case_is_unverified(project):
    repo, contract = project
    policy(repo, [dict(contract, nodeid="tests/test_contract.py::missing")])
    save(repo)
    git(repo, "branch", "missing-case")
    (repo / "app/helper.py").write_text("VALUE = 3  # change\n")
    save(repo)
    assert compare(repo, target="missing-case", code=2)["cases"][0]["result"] == "unverified"


def test_first_adoption_reports_violation_without_enforcement(project):
    repo, contract = project
    git(repo, "rm", str(POLICY))
    save(repo)
    git(repo, "branch", "disabled")
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    policy(repo, [contract])
    save(repo)
    report = compare(repo, target="disabled")
    assert report["status"] == "trial"
    assert report["cases"][0]["result"] == "violation"


def test_rename_outside_watched_directory_is_selected(project):
    repo, _ = project
    git(repo, "mv", "app/helper.py", "helper.py")
    save(repo)
    report = compare(repo, code=2)
    assert report["selected"] == 1
    assert report["cases"][0]["result"] == "unverified"


def test_base_amendment_authorizes_exact_candidate_test(project):
    repo, contract = project
    test = repo / "tests/test_contract.py"
    original = test.read_text()
    accepted_update = original.replace("VALUE == 3", "VALUE == 4")
    test.write_text(accepted_update)
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    case = compare(repo, code=1)["cases"][0]
    grant = {"id": contract["id"], "prior": case["accepted_inputs"],
             "replacement": case["candidate_inputs"]}
    git(repo, "checkout", "-qb", "protected", "base")
    policy(repo, [contract], [grant])
    save(repo)
    git(repo, "branch", "approved")
    test.write_text(accepted_update)
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    case = compare(repo, target="approved")["cases"][0]
    assert case["policy_change"] == "approved"
    assert case["result"] == "satisfied"
    test.write_text(accepted_update + "\n# a materially different accepted-test artifact\n")
    save(repo)
    assert compare(repo, target="approved", code=1)["cases"][0]["policy_change"] == "unapproved"


def test_target_policy_cannot_be_bypassed_by_an_older_fork(project):
    repo, contract = project
    git(repo, "checkout", "-qb", "older-fork")
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    git(repo, "checkout", "main")
    policy(repo, [dict(contract, promise="Updated protected promise")])
    save(repo)
    git(repo, "checkout", "older-fork")
    result = compare(repo, target="main", code=2)
    assert result["selected"] == 0 and "target contract policy changed" in result["reason"]


def test_replay_requires_xml_for_the_selected_case(project):
    repo, _ = project
    (repo / "app/helper.py").write_text(
        "import os\nfrom pathlib import Path\n"
        "(Path(os.environ['TMPDIR']).parent / 'result.xml').write_text("
        "'<testsuite><testcase name=\"unrelated\"/></testsuite>')\n"
        "os._exit(0)\n"
    )
    save(repo)
    assert compare(repo, code=2)["cases"][0]["result"] == "unverified"


def test_base_pinned_case_uses_isolated_home(project):
    repo, contract = project
    (repo / "tests/test_contract.py").write_text(
        "from pathlib import Path\nimport os\n"
        "def test_receipt_input():\n"
        "    assert Path.home() == Path(os.environ['TMPDIR']).parent / 'home'\n"
    )
    save(repo)
    git(repo, "branch", "isolated")
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    assert compare(repo, target="isolated")["cases"][0]["result"] == "satisfied"


def test_accepted_input_directory_is_explicitly_invalid(project):
    repo, contract = project
    policy(repo, [dict(contract, inputs=[*contract["inputs"], "tests"])])
    save(repo)
    git(repo, "branch", "directory")
    assert "tracked regular file" in compare(repo, target="directory", code=2)["reason"]


def test_target_fixture_cannot_be_bypassed_by_an_older_fork(project):
    repo, _ = project
    git(repo, "checkout", "-qb", "fixture-fork")
    (repo / "app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    git(repo, "checkout", "main")
    (repo / "tests/data.txt").write_text("updated accepted fixture\n")
    save(repo)
    git(repo, "checkout", "fixture-fork")
    assert "target contract inputs changed" in compare(repo, target="main", code=2)["reason"]


@pytest.mark.parametrize(("name", "metadata", "pytest_settings"), [
    ("pyproject.toml", '[project]\nversion = "1.0"\n', '[tool.pytest.ini_options]\n'),
    ("tox.ini", "[tox]\nversion = 1.0\n", "[pytest]\n"),
    ("setup.cfg", "[metadata]\nversion = 1.0\n", "[tool:pytest]\n"),
])
def test_metadata_changes_are_replayed_without_amending_pytest_inputs(
    project, name, metadata, pytest_settings
):
    repo, _ = project
    config = repo / name
    config.write_text(metadata + "\n" + pytest_settings)
    case = repo / "tests/test_contract.py"
    case.write_text(
        "from pathlib import Path\n"
        "def test_receipt_input():\n"
        f"    assert '1.1' in Path({name!r}).read_text()\n"
    )
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    config.write_text(metadata.replace("1.0", "1.1") + "\n" + pytest_settings)
    save(repo)
    report = compare(repo)
    assert report["selected"] == 1
    assert report["cases"][0]["policy_change"] == "unchanged"
    assert report["cases"][0]["result"] == "satisfied"


def test_target_metadata_does_not_make_unchanged_fork_unverified(project):
    repo, _ = project
    config = repo / "pyproject.toml"
    config.write_text('[project]\nversion = "1.0"\n')
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    git(repo, "checkout", "-qb", "topic")
    (repo / "README.md").write_text("Unrelated change")
    save(repo)
    git(repo, "checkout", "main")
    config.write_text('[project]\nversion = "1.1"\n')
    save(repo)
    git(repo, "checkout", "topic")
    assert compare(repo, target="main")["selected"] == 0


def test_replay_preserves_pytest_src_import_path(project):
    repo, contract = project
    (repo / "src").mkdir()
    (repo / "app").rename(repo / "src/app")
    (repo / "pyproject.toml").write_text(
        '[tool.pytest.ini_options]\npythonpath = ["src"]\n'
    )
    contract["watch"] = ["src/app"]
    policy(repo, [contract])
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    (repo / "src/app/helper.py").write_text("VALUE = 3  # candidate edit\n")
    save(repo)
    assert compare(repo)["cases"][0]["result"] == "satisfied"
    (repo / "src/app/helper.py").write_text("VALUE = 4\n")
    save(repo)
    assert compare(repo, code=1)["cases"][0]["result"] == "violation"


def test_workflow_installs_pytest_for_trial_and_protected_removal(project):
    import os
    import textwrap

    repo, _ = project
    protected = git(repo, "rev-parse", "HEAD")
    git(repo, "rm", str(POLICY))
    disabled = save(repo)
    workflow = SCRIPT.parent.parent / "references/components-check.yml"
    step = workflow.read_text().split("Install pytest when Python safety replay is enabled\n", 1)[1]
    script = textwrap.dedent(step.split("        run: |\n", 1)[1].split("      #", 1)[0])
    for target, head, expected in [(disabled, protected, "-m pip install pytest"),
                                   (protected, disabled, "-m pip install pytest"),
                                   (disabled, disabled, "")]:
        result = subprocess.run(
            ["bash", "-e", "-c", 'python3() { printf "%s" "$*"; };\n' + script],
            cwd=repo, env=dict(os.environ, BASE_SHA=target, HEAD_SHA=head),
            capture_output=True, text=True, check=True, timeout=10,
        )
        assert result.stdout == expected


def test_empty_pyproject_pytest_table_preserves_tox_settings(project):
    repo, contract = project
    (repo / "src").mkdir()
    (repo / "app").rename(repo / "src/app")
    (repo / "pyproject.toml").write_text('[project]\nname = "demo"\n[tool.pytest]\n')
    (repo / "tox.ini").write_text("[pytest]\npythonpath = src\n")
    contract["watch"] = ["src/app"]
    policy(repo, [contract])
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    (repo / "src/app/helper.py").write_text("VALUE = 3  # candidate edit\n")
    save(repo)
    assert compare(repo)["cases"][0]["result"] == "satisfied"


@pytest.mark.parametrize(("filename", "section"), [("tox.ini", "pytest"),
                                                   ("setup.cfg", "tool:pytest")])
def test_default_ini_values_do_not_authorize_a_pytest_setting(project, filename, section):
    repo, _ = project
    config = repo / filename
    setting = "addopts = --deselect tests/test_contract.py::test_receipt_input\n"
    config.write_text("[DEFAULT]\n" + setting + f"[{section}]\n")
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    config.write_text(f"[{section}]\n" + setting)
    save(repo)
    case = compare(repo, code=1)["cases"][0]
    assert (case["result"], case["policy_change"]) == ("satisfied", "unapproved")


def test_bracketed_ini_comment_preserves_warning_policy(project):
    repo, _ = project
    (repo / "tox.ini").write_text("[pytest] # see [docs]\nfilterwarnings = error\n")
    (repo / "app/helper.py").write_text("def run(): pass\n")
    (repo / "tests/test_contract.py").write_text(
        "from app.helper import run\ndef test_receipt_input(): run()\n"
    )
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    (repo / "app/helper.py").write_text(
        'import warnings\ndef run(): warnings.warn("fixture warning")\n'
    )
    save(repo)
    assert compare(repo, code=1)["cases"][0]["result"] == "violation"


def test_utf8_bom_in_ini_configuration_is_accepted(project):
    repo, _ = project
    (repo / "tox.ini").write_bytes(b"\xef\xbb\xbf[pytest]\n")
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    (repo / "app/helper.py").write_text("VALUE = 3  # candidate\n")
    save(repo)
    assert compare(repo)["cases"][0]["result"] == "satisfied"


def test_protected_toml_settings_keep_candidate_metadata(project):
    repo, _ = project
    template = '[project]\nversion = "{version}"\n[tool.pytest.ini_options]\naddopts = ""\n[pytest]\n'
    (repo / "pyproject.toml").write_text(template.format(version="1.0"))
    (repo / "app/helper.py").write_text('VALUE = "1.0"\n')
    (repo / "tests/test_contract.py").write_text(
        "import tomllib\nfrom pathlib import Path\nfrom app.helper import VALUE\n"
        "def test_receipt_input():\n"
        '    assert tomllib.loads(Path("pyproject.toml").read_text())["project"]["version"] == VALUE\n'
    )
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    (repo / "pyproject.toml").write_text(template.format(version="1.1"))
    (repo / "app/helper.py").write_text('VALUE = "1.1"\n')
    save(repo)
    assert compare(repo)["cases"][0]["result"] == "satisfied"


def test_replay_does_not_use_installed_copy_of_watched_source(project, tmp_path):
    import venv

    repo, contract = project
    (repo / "src").mkdir()
    (repo / "app").rename(repo / "src/app")
    contract["watch"] = ["src/app"]
    policy(repo, [contract])
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")

    installed = tmp_path / "installed"
    (installed / "app").mkdir(parents=True)
    (installed / "app/helper.py").write_text("VALUE = 3\n")
    env = tmp_path / "test-env"
    venv.EnvBuilder(with_pip=False).create(env)
    python = env / "bin/python"
    packages = subprocess.check_output(
        [python, "-c", "import site; print(site.getsitepackages()[0])"], text=True
    ).strip()
    dependencies = [entry for entry in sys.path if Path(entry).name == "site-packages"]
    (Path(packages) / "editable-fixture.pth").write_text(
        "\n".join([*dependencies, str(installed), ""])
    )
    subprocess.run([python, "-I", "-c", "import pytest, app.helper"], check=True)

    helper = repo / "src/app/helper.py"
    helper.write_text("VALUE = 4\n")
    save(repo)
    assert compare(repo, "--python", str(python), code=1)["cases"][0]["result"] == "violation"

    helper.unlink()
    save(repo)
    row = compare(repo, "--python", str(python), code=2)["cases"][0]
    assert row["result"] == "unverified" and "outside the candidate snapshot" in row["reason"]


def test_replay_uses_nearest_nested_pytest_config(project):
    repo, contract = project
    config = repo / "tests/pytest.ini"
    config.write_text("[pytest]\nfilterwarnings = error\n")
    (repo / "app/helper.py").write_text("def value(): return 3\n")
    (repo / "tests/test_contract.py").write_text(
        "from app.helper import value\n"
        "def test_receipt_input():\n"
        "    assert value() == 3\n"
    )
    contract["inputs"].append("tests/pytest.ini")
    policy(repo, [contract])
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")

    (repo / "app/helper.py").write_text(
        'import warnings\ndef value():\n    warnings.warn("deprecated", DeprecationWarning)\n    return 3\n'
    )
    save(repo)
    report = compare(repo, code=1)
    assert report["cases"][0]["result"] == "violation"


@pytest.mark.parametrize("relative, imported", [("mypkg/helper.py", "mypkg.helper"), ("mypkg/__init__.py", "mypkg"), ("mymod.py", "mymod")])
@pytest.mark.parametrize("switch_layout", [False, True])
def test_replay_detects_installed_copy_for_lib_source_layout(project, tmp_path, relative, imported, switch_layout):
    import venv

    repo, contract = project
    (repo / "lib").mkdir()
    (repo / "app").rename(repo / "lib/mypkg")
    (repo / "lib/mypkg/__init__.py").write_text("")
    (repo / "lib" / relative).write_text("VALUE = 3\n")
    test = repo / "tests/test_contract.py"
    test.write_text(
        f"from {imported} import VALUE\n"
        "def test_receipt_input():\n"
        "    assert VALUE == 3\n"
    )
    contract["watch"] = ["lib"]
    policy(repo, [contract])
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")

    installed = tmp_path / "installed/mypkg"
    installed.mkdir(parents=True)
    (installed / "__init__.py").write_text("")
    (installed / "helper.py").write_text("VALUE = 3\n")
    installed_path = installed.parent / relative
    if switch_layout and relative == "mymod.py":
        installed_path = installed.parent / "mymod/__init__.py"
        installed_path.parent.mkdir()
    elif switch_layout and relative == "mypkg/__init__.py":
        installed.rename(installed.parent / "unused")
        installed_path = installed.parent / "mypkg.py"
    installed_path.write_text("VALUE = 3\n")
    env = tmp_path / "test-env"
    venv.EnvBuilder(with_pip=False).create(env)
    python = env / "bin/python"
    packages = subprocess.check_output(
        [python, "-c", "import site; print(site.getsitepackages()[0])"], text=True
    ).strip()
    dependencies = [entry for entry in sys.path if Path(entry).name == "site-packages"]
    (Path(packages) / "editable-fixture.pth").write_text(
        "\n".join([*dependencies, str(installed.parent), ""])
    )
    subprocess.run([python, "-I", "-c", f"import pytest, {imported}"], check=True)

    if switch_layout and relative == "mypkg/helper.py":
        import shutil
        git(repo, "mv", "lib", "custom")
        contract["watch"] = ["custom"]
        policy(repo, [contract])
        save(repo)
        git(repo, "branch", "-f", "base", "HEAD")
        shutil.rmtree(repo / "custom")
    else:
        (repo / "lib" / relative).write_text("VALUE = 4\n")
    save(repo)
    case = compare(repo, "--python", str(python), code=2)["cases"][0]
    assert case["result"] == "unverified"
    assert "outside the candidate snapshot" in case["reason"]

@pytest.mark.parametrize(("filename", "module"), [
    ("app/types.py", "types"),
    ("email/send.py", "email"),
    ("math/helpers.py", "math"),
    ("app/pluggy.py", "pluggy"),
    ("app/iniconfig.py", "iniconfig"),
    ("src/mypkg/logging.py", "logging"),
])
def test_nested_project_files_do_not_collide_with_top_level_imports(project, filename, module):
    repo, contract = project
    watched = repo / filename
    watched.parent.mkdir(parents=True, exist_ok=True)
    watched.write_text("VALUE = 1\n")
    contract["watch"] = ["app", "src/mypkg", "email", "math"]
    (repo / "tests/test_contract.py").write_text(
        f"import {module}\nfrom app.helper import VALUE\n"
        "def test_receipt_input():\n    assert VALUE == 3\n"
    )
    policy(repo, [contract])
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")

    (repo / "app/helper.py").write_text("VALUE = 3  # candidate edit\n")
    save(repo)
    case = compare(repo)["cases"][0]
    assert case["result"] == "satisfied", case


def test_read_settings_supports_pytest_8_0_config_locator(tmp_path, monkeypatch):
    import runpy
    from _pytest.config import findpaths

    (tmp_path / "tests").mkdir()
    config = tmp_path / "pytest.ini"
    config.write_text("[pytest]\nfilterwarnings = error\n")
    namespace = runpy.run_path(str(SCRIPT))
    worker_source = namespace["PYTEST_WORKER"].split("\nmode, *args = sys.argv[1:]", 1)[0]
    worker = {}
    exec(worker_source, worker)
    calls = []

    def legacy_locate_config(args):
        calls.append(args)
        return tmp_path, config, {}, []

    monkeypatch.setattr(worker["findpaths"], "locate_config", legacy_locate_config)
    settings = worker["read_settings"](
        tmp_path, namespace["PYTEST_CONFIG"], "tests/test_contract.py"
    )
    assert settings["selected"] == "pytest.ini"
    assert calls == [[tmp_path / "tests/test_contract.py"]]


def test_contract_reads_tracked_relative_data_link(project):
    repo, contract = project
    (repo / "app/data").write_text("ok")
    (repo / "app/link").symlink_to("z-link")
    (repo / "app/z-link").symlink_to("data")
    (repo / "docs").mkdir()
    (repo / "docs/latest").symlink_to("../app")
    (repo / "docs/absolute").symlink_to("/nonexistent")
    if os.name == "posix":
        os.symlink(b"caf\xe9", repo / "docs/odd")
    (repo / "tests/test_contract.py").write_text(
        "from pathlib import Path\ndef test_receipt_input():\n    assert Path('app/link').read_text() == 'ok'\n")
    save(repo)
    git(repo, "branch", "-f", "base", "HEAD")
    (repo / "app/helper.py").write_text("VALUE = 3 # replay\n")
    save(repo)
    assert compare(repo)["cases"][0]["result"] == "satisfied"


@pytest.mark.parametrize("target", ["/nonexistent", "../../outside", "untracked-target", "link"])
def test_unsupported_watched_link_names_path(project, target):
    repo, _ = project
    (repo / "app/link").symlink_to(target)
    save(repo)
    case = compare(repo, code=2)["cases"][0]
    assert case["result"] == "unverified"
    assert "app/link" in case["reason"]
