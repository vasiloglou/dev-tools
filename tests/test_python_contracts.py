"""Black-box controls for the immutable Python contract replay."""

import json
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
