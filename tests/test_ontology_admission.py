import hashlib
import json
import runpy
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
import shutil
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
FORMAT = "devtools-ontology-admission/1"
PHASE_TOOL = ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"


def encoded(data):
    return (json.dumps(data, indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def test_committed_ontology_grace_allows_workflow_start_until_it_expires(tmp_path):
    def git(*args):
        subprocess.run(["git", *args], cwd=tmp_path, check=True)

    def commit():
        git("add", ".")
        git("-c", "user.name=test", "-c", "user.email=test@example.invalid", "commit", "-qm", "owner policy")

    def run(*args, expected=0):
        result = subprocess.run([sys.executable, str(args[0]), "--root", str(tmp_path), *args[1:]],
                                capture_output=True, text=True)
        assert result.returncode == expected, result.stdout + result.stderr
        return json.loads(result.stdout)

    git("init", "-q", "-b", "main")
    (tmp_path / "core.py").write_text("def core():\n    pass\n")
    commit()
    policy = tmp_path / ".devtools/ontology-policy.json"
    policy.parent.mkdir()
    grace = {"owner": "Maintainer", "reason": "Prepare the initial source census", "valid_until": "2099-12-31"}
    policy_data = {"format": "devtools-ontology-grace/1", "repository": "fixture", **grace}
    policy.write_bytes(encoded(policy_data))
    setup = (PHASE_TOOL, "--format", "json", "setup")
    assert run(*setup, expected=3)["error"]["code"] == "ONTOLOGY_PENDING"
    assert not (tmp_path / ".planning").exists()

    commit()
    assert run(*setup)["ok"]
    tool = PHASE_TOOL.parents[2] / "components/scripts/ontology_admission.py"
    milestone = ("--kind", "milestone", "--target", "phase-roadmap")
    admitted = run(tool, "status", *milestone)
    assert admitted["status"] == "admitted"
    assert admitted["artifact"] == ".planning/STATE.md"
    assert admitted["grace"] == grace
    assert run(tool, "start", *milestone)["current_grace"] == grace
    assert not (tmp_path / ".git/dvt-ontology/verified.json").exists()
    assert not list((tmp_path / ".git/dvt-ontology").glob("snapshot-*.json"))

    selected = ("--kind", "phase", "--target", "02")
    policy.write_bytes(encoded(dict(policy_data, valid_until="2001-01-01")))
    commit()
    assert "grace has expired" in run(tool, "start", *selected, expected=3)["reason"]
    assert "grace has expired" in run(tool, "start", *milestone, expected=3)["reason"]

    policy.write_bytes(encoded(dict(policy_data, reason=" ")))
    commit()
    assert "owner and reason" in run(tool, "resume", *selected, expected=3)["reason"]

    policy.write_bytes(encoded(dict(policy_data, valid_until=None)))
    commit()
    assert "requires a valid_until date" in run(tool, "resume", *selected, expected=3)["reason"]

    policy.write_bytes(encoded({
        "format": FORMAT, "repository": "fixture", "sources": ["core.py"],
        "exclusions": {".devtools": "policy", ".planning": "planning", "AGENTS.md": "workflow pointer"},
        "mappings": ".devtools/mappings.json",
    }))
    commit()
    assert "expected a tracked regular file: .devtools/mappings.json" in (
        run(tool, "resume", *selected, expected=3)["reason"])


def test_ontology_grace_confirmation_expires(tmp_path, monkeypatch):
    scripts = PHASE_TOOL.parents[2] / "components/scripts"
    monkeypatch.syspath_prepend(str(scripts))
    operate = runpy.run_path(str(scripts / "ontology_admission.py"))["operate"]

    class Clock(datetime):
        now_at = datetime(2026, 12, 31, 23, 59, tzinfo=timezone.utc)

        @classmethod
        def now(cls, tz=None):
            return cls.now_at.astimezone(tz)

    monkeypatch.setitem(operate.__globals__, "datetime", Clock)
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True)
    policy = tmp_path / ".devtools/ontology-policy.json"
    policy.parent.mkdir()
    policy.write_bytes(encoded({
        "format": "devtools-ontology-grace/1", "repository": "fixture", "owner": "Maintainer",
        "reason": "Prepare the initial census", "valid_until": "2026-12-31",
    }))
    artifact = tmp_path / "AGENTS.md"
    artifact.write_text("# Project\n")
    subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
    subprocess.run(["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                    "commit", "-qm", "owner grace"], cwd=tmp_path, check=True)

    def admission(action, target, **options):
        return operate(tmp_path, scripts / "components_index.py", action, "phase", target, **options)

    for target in ("01", "02", "03"):
        authorized, code = admission("start", target, defer_start=True)
        assert code == 0 and authorized["status"] == "authorized"
    artifact.write_text("# Phase started\n")
    admitted, code = admission("confirm", "01", artifact=artifact.name)
    assert code == 0 and admitted["status"] == "admitted"

    authorized, _ = admission("status", "03")
    request_path = tmp_path / ".git/dvt-ontology" / f"request-{authorized['id']}.json"
    del authorized["grace"]["valid_until"]
    request_path.write_bytes(encoded(authorized))
    damaged, code = admission("confirm", "03", artifact=artifact.name)
    assert code == 3 and damaged["reason"] == "cannot verify the authorized grace policy"

    Clock.now_at = datetime(2027, 1, 1, tzinfo=timezone.utc)
    pending, code = admission("confirm", "02", artifact=artifact.name)
    assert code == 3 and pending["reason"] == "the ontology grace has expired"
    stored, code = admission("status", "02")
    assert code == 0 and stored == pending and stored["status"] == "pending"
    reused, code = admission("confirm", "01", artifact=artifact.name)
    assert code == 0 and reused["reuse"]


@pytest.mark.parametrize("replacement", [
    {"format": "devtools-ontology-grace/1", "valid_until": "2001-01-01"},
    {"format": FORMAT},
])
def test_grace_confirmation_requires_the_authorizing_policy(tmp_path, replacement):
    tool = PHASE_TOOL.parents[2] / "components/scripts/ontology_admission.py"
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True)
    policy = tmp_path / ".devtools/ontology-policy.json"
    policy.parent.mkdir()
    (tmp_path / "AGENTS.md").write_text("# Project\n")
    grace = {"format": "devtools-ontology-grace/1", "repository": "fixture", "owner": "Maintainer",
             "reason": "Prepare the census", "valid_until": "2099-12-31"}

    def commit(data):
        policy.write_bytes(encoded(data))
        subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
        subprocess.run(["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                        "commit", "-qm", "owner policy"], cwd=tmp_path, check=True)

    def run(*args, expected=0):
        result = subprocess.run([sys.executable, str(tool), "--root", str(tmp_path),
                                 *args, "--kind", "phase", "--target", "02"], capture_output=True, text=True)
        assert result.returncode == expected, result.stdout + result.stderr
        return json.loads(result.stdout)

    commit(grace)
    assert run("start", "--defer-start")["status"] == "authorized"
    commit({**grace, **replacement})
    assert run("confirm", "--artifact", "AGENTS.md", expected=3)["status"] == "pending"
    assert run("status")["status"] == "pending"

    commit(dict(grace, reason="Owner renewed the grace"))
    assert run("resume")["status"] == "authorized"
    assert run("confirm", "--artifact", "AGENTS.md")["status"] == "admitted"


def test_phase_setup_can_finish_after_midnight_if_admitted_before_it(tmp_path, monkeypatch):
    root = tmp_path / "repo"
    subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
    policy = root / ".devtools/ontology-policy.json"
    policy.parent.mkdir()
    policy.write_bytes(encoded({
        "format": "devtools-ontology-grace/1", "repository": "fixture", "owner": "Maintainer",
        "reason": "Prepare the census", "valid_until": "2026-12-31",
    }))
    subprocess.run(["git", "add", "."], cwd=root, check=True)
    subprocess.run(["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                    "commit", "-qm", "owner grace"], cwd=root, check=True)

    (tmp_path / "sitecustomize.py").write_text(
        "import datetime\n"
        "import sys\n"
        "_datetime = datetime.datetime\n"
        "class Clock(_datetime):\n"
        "    @classmethod\n"
        "    def now(cls, tz=None):\n"
        "        if 'start' in sys.argv:\n"
        "            return cls(2026, 12, 31, 23, 59, 59, tzinfo=datetime.timezone.utc)\n"
        "        return cls(2027, 1, 1, tzinfo=datetime.timezone.utc)\n"
        "if sys.argv[0].endswith('ontology_admission.py'):\n"
        "    datetime.datetime = Clock\n")
    monkeypatch.setenv("PYTHONPATH", str(tmp_path))
    result = subprocess.run([sys.executable, str(PHASE_TOOL), "--root", str(root), "--format", "json", "setup"],
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    assert (root / ".planning/STATE.md").exists()
    state = root / ".git/dvt-ontology"
    request = json.loads(next(state.glob("request-*.json")).read_bytes())
    assert request["status"] == "admitted" and request["artifact"] == ".planning/STATE.md"


@pytest.mark.parametrize("delivery", ["dvtm", "synced"])
@pytest.mark.parametrize("source_name", ["core.py", "core.rs"])
def test_verified_start_is_durable_and_refuses_unreviewed_source(tmp_path, delivery, source_name):
    root = tmp_path / "repo"
    root.mkdir()

    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()

    def commit():
        git("add", "-A")
        git("-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "fixture")

    git("init", "-q")
    src = root / "src"
    docs = root / "docs/components"
    reviews = root / "review"
    config = root / ".devtools"
    for folder in (src, docs, reviews, config):
        folder.mkdir(parents=True)
    source = src / source_name
    source.write_text("def core():\n    return 1\n" if source.suffix == ".py" else "fn core() {}\n")
    name = source.relative_to(root).as_posix()
    settings = {"package_dir": "src", "import_prefix": "sample", "docs_dir": "docs/components"}
    (config / "components_index.settings.json").write_bytes(encoded(settings))
    (docs / "COMPONENTS.md").write_text(
        f"# Fixture\n\n### sample.core\n- does: Own fixture operations.\n"
        f"- verbs: fixture operation\n- status: canonical\n- modules: {name}\n"
    )
    if delivery == "synced":
        tools = root / "scripts"
        tools.mkdir()
        for file in ("components_index.py", "ontology_snapshot.py", "ontology_admission.py"):
            shutil.copyfile(ROOT / "skills/components/scripts" / file, tools / file)
        (tools / "components_index.settings.json").write_bytes(encoded(settings))
        shutil.copytree(ROOT / "skills/phase/process-phase", root / ".claude/skills/process-phase")
    else:
        tools = ROOT / "plugins/dvtm/skills/components/scripts"

    policy = {"format": FORMAT, "repository": "fixture",
              "sources": ["src"], "exclusions": {".devtools": "policy", "docs": "catalogue",
                                                    "review": "review records", "scripts": "delivery tools",
                                                    ".claude": "synced workflow", ".planning": "planning state",
                                                    "AGENTS.md": "workflow pointer"},
              "authors": {"implementer": "codex"},
              "reviewers": {"reviewer": {"authors": ["implementer"], "harness": "claude",
                                           "approved_on": "2000-01-01", "valid_until": "2099-12-31"}},
              "mappings": "review/mappings.json",
              "reviews": [{"record": "review/ruling.json"}]}
    if source.suffix != ".py":
        policy["manual_sources"] = {name: "sample.core"}
    if delivery == "dvtm":
        policy["reviewers"]["reviewer"]["public_key"] = "obsolete key without a signing role"
        policy["reviews"][0]["signature"] = "review/legacy-signature-that-does-not-exist.sig"
    policy_file = config / "ontology-policy.json"
    policy_file.write_bytes(encoded(policy))
    mapping = {"id": "core", "responsibility": "core.operation", "relation": "owns",
               "assertion": "Own fixture operations", "components": ["sample.core"],
               "author": "implementer", "reviewer": "reviewer", "ruling": "one",
               "evidence": [{"path": name, "start": 1, "end": 1, "sha256": sha(source.read_bytes())}]}
    ruling = encoded({"format": "devtools-ontology-review/1", "mapping_sha256": sha(encoded(mapping)),
                      "author": "implementer", "reviewer": "reviewer", "ruling": "one",
                      "disposition": "accepted"})
    (reviews / "ruling.json").write_bytes(ruling)
    (reviews / "mappings.json").write_bytes(encoded([dict(mapping, review_sha256=sha(ruling))]))
    state = root / ".git/dvt-ontology"

    def run(action, target, expected=0, kind="phase"):
        args = [sys.executable, str(tools / "ontology_admission.py"), "--root", str(root),
                action, "--kind", kind, "--target", target]
        result = subprocess.run(args, cwd=root, capture_output=True, text=True)
        assert result.returncode == expected, result.stdout + result.stderr
        return json.loads(result.stdout)

    phase_tool = ((root / ".claude/skills") if delivery == "synced" else
                  (ROOT / "plugins/dvtp/skills")) / "process-phase/scripts/phase_tool.py"

    def phase(*args, expected=0):
        result = subprocess.run([sys.executable, str(phase_tool), "--root", str(root), "--format", "json", *args],
                                cwd=root, capture_output=True, text=True)
        assert result.returncode == expected, result.stdout + result.stderr
        return json.loads(result.stdout)

    ruling_path = reviews / "ruling.json"
    ruling_path.write_bytes(encoded({"disposition": "rejected"}))
    commit()
    pending = run("start", "phase-1", expected=3)
    assert pending["status"] == "pending"
    assert "missing committed review artifact" in pending["reason"]
    assert run("status", "phase-1")["id"] == pending["id"]
    assert not (state / "verified.json").exists()
    assert run("resume", "never-started", expected=3)["status"] == "absent"
    denied = phase("setup", "--name", "fixture", expected=3)
    assert denied["error"]["code"] == "ONTOLOGY_PENDING"
    assert not (root / ".planning/STATE.md").exists()
    run("start", "cancelled-phase", expected=3)
    assert run("cancel", "cancelled-phase")["status"] == "cancelled"
    run("start", "cancelled-phase", expected=3)
    ruling_path.write_bytes(ruling)
    reviewer = policy["reviewers"]["reviewer"]
    reviewer["valid_until"] = "2001-01-01"
    policy_file.write_bytes(encoded(policy))
    commit()
    assert "authorization is not current" in run("resume", "phase-1", expected=3)["reason"]
    reviewer["valid_until"] = "2099-12-31"
    reviewer["harness"] = "codex"
    policy_file.write_bytes(encoded(policy))
    commit()
    assert "no independent reviewer authorization" in run("resume", "phase-1", expected=3)["reason"]
    reviewer["harness"] = "claude"
    policy_file.write_bytes(encoded(policy))
    commit()
    with ThreadPoolExecutor(max_workers=2) as pool:
        first, second = list(pool.map(lambda _: run("resume", "phase-1"), range(2)))
    assert first["id"] == second["id"] == pending["id"]
    assert sum(result.get("reuse", False) for result in (first, second)) == 1
    assert run("resume", "cancelled-phase", expected=3)["status"] == "cancelled"
    assert run("start", "milestone-1", kind="milestone")["receipt_sha256"] == first["receipt_sha256"]
    verified = (state / "verified.json").read_bytes()
    assert json.loads(verified)["source_count"] == 1
    assert phase("setup", "--name", "fixture")["ok"]
    assert (root / ".planning/STATE.md").is_file()
    assert run("status", "phase-roadmap", kind="milestone")["artifact"] == ".planning/STATE.md"
    with ThreadPoolExecutor(max_workers=2) as pool:
        assert all(result["ok"] for result in pool.map(lambda _: phase("init", "--phase", "1"), range(2)))
    assert len(list((root / ".planning/phases").glob("01-*"))) == 1
    assert phase("init", "--phase", "1")["ok"]
    assert len(list((root / ".planning/phases").glob("01-*"))) == 1
    assert run("status", "01")["artifact"].endswith("/01-CONTEXT.md")
    for i in range(5):
        assert run("start", "phase-1")["reuse"]
    omitted = root / "0-omitted.py"
    omitted.write_text("def omitted():\n    pass\n")
    commit()
    result = run("start", "phase-2", expected=3)
    assert result["reason"] == "census needs exactly one scope disposition for 0-omitted.py"
    assert verified == (state / "verified.json").read_bytes()


def install_empty_policy(root):
    """Commit an independent zero-source ruling for the exact tracked path list."""
    config = root / ".devtools"
    config.mkdir(exist_ok=True)
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    staged = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"]).decode().split("\0")
    policy_path = ".devtools/ontology-policy.json"
    paths = sorted({name for name in staged if name} | {policy_path})
    policy = encoded({
        "format": FORMAT, "repository": "empty", "sources": [], "exclusions": {".devtools": "owner policy"},
        "authors": {"author": "codex"},
        "reviewers": {"reviewer": {"authors": ["author"], "harness": "human",
                                   "approved_on": "2000-01-01", "valid_until": "2099-12-31"}},
        "zero_source_review": {"author": "author", "reviewer": "reviewer", "paths": paths},
    })
    (root / policy_path).write_bytes(policy)
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(root), "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                    "commit", "-qm", "empty census"], check=True)


def test_empty_admission_and_forged_marker(tmp_path, monkeypatch):
    root = tmp_path / "repo"
    root.mkdir()
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    tool = ROOT / "plugins/dvtp/skills/components/scripts/ontology_admission.py"
    missing = subprocess.run([sys.executable, str(tool), "--root", str(root), "start",
                              "--kind", "phase", "--target", "1"],
                             capture_output=True, text=True)
    assert missing.returncode == 3
    assert json.loads(missing.stdout)["status"] == "pending"
    assert not (root / ".planning").exists()
    install_empty_policy(root)
    state = root / ".git/dvt-ontology"
    state.mkdir(exist_ok=True)
    (state / "verified.json").write_text('{"status":"current"}')
    result = subprocess.run([sys.executable, str(ROOT / "plugins/dvtp/skills/components/scripts/ontology_admission.py"),
                             "--root", str(root), "start", "--kind", "phase", "--target", "1"],
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    assert json.loads(result.stdout)["status"] == "admitted"
    assert json.loads((state / "verified.json").read_bytes())["source_count"] == 0

    scripts = ROOT / "plugins/dvtp/skills/components/scripts"
    monkeypatch.syspath_prepend(str(scripts))
    module = runpy.run_path(str(scripts / "ontology_admission.py"))
    operate = module["operate"]
    publish = operate.__globals__["publish"]

    def interrupt_before_start(path, data):
        if path.name.startswith("request-") and json.loads(data)["status"] == "admitted":
            raise InterruptedError("interrupted after verification")
        publish(path, data)

    with monkeypatch.context() as interruption:
        interruption.setitem(operate.__globals__, "publish", interrupt_before_start)
        with pytest.raises(InterruptedError):
            operate(root, scripts / "components_index.py", "start", "phase", "retry")
    original = (state / "verified.json").read_bytes()
    assert operate(root, scripts / "components_index.py", "status", "phase", "retry")[0]["status"] == "pending"
    first, code = operate(root, scripts / "components_index.py", "resume", "phase", "retry")
    repeated, repeated_code = operate(root, scripts / "components_index.py", "resume", "phase", "retry")
    assert code == repeated_code == 0 and repeated["id"] == first["id"] and repeated["reuse"]
    assert (state / "verified.json").read_bytes() == original

    added = root / ".devtools/added.json"
    added.write_text("{}")
    subprocess.run(["git", "-C", str(root), "add", "--", str(added)], check=True)
    subprocess.run(["git", "-C", str(root), "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                    "commit", "-qm", "change the reviewed empty census"], check=True)
    refused, exit_code = operate(root, scripts / "components_index.py", "start", "phase", "different-census")
    assert exit_code == 3 and "ruling must list every tracked path" in refused["reason"]


@pytest.mark.parametrize("with_policy", [False, True])
def test_complete_does_not_admit_the_next_phase(tmp_path, with_policy):
    root = tmp_path / "repo"
    root.mkdir()
    subprocess.run(["git", "init", "-qb", "main", str(root)], check=True)
    tool = ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
    admission = ROOT / "plugins/dvtp/skills/components/scripts/ontology_admission.py"

    def phase(*args):
        result = subprocess.run([sys.executable, str(tool), "--root", str(root), "--format", "json", *args],
                                capture_output=True, text=True)
        return result.returncode, json.loads(result.stdout)

    def admission_state(target):
        out = subprocess.check_output([sys.executable, str(admission), "--root", str(root), "status",
                                       "--kind", "phase", "--target", target], text=True)
        return json.loads(out)["status"]

    # A failed pre-upgrade start can leave an ontology ID and a pending request.
    pending = subprocess.run([sys.executable, str(admission), "--root", str(root), "start",
                              "--kind", "phase", "--target", "13.7"], capture_output=True)
    assert pending.returncode == 3
    assert admission_state("13.7") == "pending"
    code, env = phase("setup")
    assert code == 0, env
    planning = root / ".planning"
    (planning / "ROADMAP.md").write_text("""# Roadmap

## Phase 06.16: Earlier optional work
- **Slug:** earlier
- **Status:** not_started
- **Depends on:** none

## Phase 13.5: Current work
- **Slug:** current
- **Status:** verified
- **Depends on:** none

## Phase 13.7: Owner-selected next phase
- **Slug:** selected
- **Status:** not_started
- **Depends on:** 13.5
""")
    state = planning / "STATE.md"
    lines = state.read_text().splitlines()
    state.write_text("\n".join('current_phase: "13.5"' if line.startswith("current_phase:") else
                                "phase_status: verified" if line.startswith("phase_status:") else line
                                for line in lines) + "\n")
    (planning / "DECISIONS.md").write_text("| DEC-001 | Activate phase 13.7 |\n")
    if with_policy:
        (root / ".devtools").mkdir()
        (root / ".devtools/ontology-policy.json").write_text("{}\n")
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(root), "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                    "commit", "-qm", "verified phase with a selectable successor"], check=True)

    code, env = phase("complete", "--phase", "13.5")
    assert code == 0 and "13.5" in env["data"]["completed_phases"], env
    assert admission_state("06.16") == "absent"
    code, env = phase("activate", "--phase", "13.7", "--dec", "DEC-001")
    if with_policy:
        assert code == 3 and env["error"]["code"] == "ONTOLOGY_PENDING", env
        assert 'current_phase: "06.16"' in state.read_text()
    else:
        assert code == 0 and env["data"]["phase_status"] == "not_started", env
        assert 'current_phase: "13.7"' in state.read_text()
    assert admission_state("13.7") == "pending"
