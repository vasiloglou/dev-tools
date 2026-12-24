from collections.abc import Callable
from dataclasses import dataclass
import hashlib
import json
import os
import re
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


def break_entry_status(tmp_path, monkeypatch):
    """Keep Git usable for routing and verification while making the tracked status read fail."""
    shim = tmp_path / "bin"
    shim.mkdir(exist_ok=True)
    executable = shutil.which("git")
    wrapper = shim / "git"
    wrapper.write_text(f"#!{sys.executable}\nimport os, sys\n"
                       "if 'status' in sys.argv and '--porcelain=v1' in sys.argv: sys.exit(128)\n"
                       f"os.execv({executable!r}, [{executable!r}, *sys.argv[1:]])\n")
    wrapper.chmod(0o755)
    monkeypatch.setenv("PATH", str(shim) + os.pathsep + os.environ["PATH"])


def verify_entry_fixture(root, scripts, *, workflow="phase", target="01", component=None, positive=None,
                         cases=None):
    reader = [sys.executable, "-B", str(scripts / "components_index.py"), "--root", str(root)]
    subprocess.run([*reader, "write"], cwd=root, check=True, capture_output=True)
    cases = [{"component": name, "positive": query, "negative": "rotate bitmap"}
             for name, query in cases or [(component, positive)]]
    proof = subprocess.run([*reader, "workflow-check", "--workflow", workflow, "--target", target,
                            "--verify-stdin"], cwd=root, input=encoded({"version": 1, "cases": cases}),
                           capture_output=True)
    assert proof.returncode == 0, proof.stdout + proof.stderr
    assert json.loads(proof.stdout)["cause"] == "verified"


def verify_index_fixture(root, scripts, *, workflow="phase", target="01"):
    """Refresh the pages and proof of a catalog with several components, as components Update does.

    Each entry that owns a module is probed with its own sentence. A probe of the last proof is kept.
    """
    folder = root / "docs/components"
    proof = folder / "verification.json"
    known = {case["component"]: case["positive"] for case in json.loads(proof.read_bytes())["cases"]} \
        if proof.exists() else {}
    cases = []
    for name, body in re.findall(r"^### (\S+)\n(.*?)(?=^#|\Z)", (folder / "COMPONENTS.md").read_text(), re.M | re.S):
        fields = dict(re.findall(r"^- (\w+): (.*)$", body, re.M))
        owned = [root / path.strip() for path in fields.get("modules", "").split(",") if path.strip()]
        if any(path.is_file() or any(path.rglob("*.py")) for path in owned):
            cases.append((name, known.get(name, fields["does"])))
    verify_entry_fixture(root, scripts, workflow=workflow, target=target, cases=cases or [(None, None)])


def sync_fixture(root, *entries):
    """Deliver shared folders as a sync does: copied files, each bound by the receipt."""
    files, config = {}, ""
    for source, folder in entries:
        config += f'[[sync]]\nsource = "{source}"\ndest = "{folder}"\n'
        for path in sorted((ROOT / source).rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                relative = path.relative_to(ROOT / source).as_posix()
                copy = root / folder / relative
                copy.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(path, copy)
                files[f"{folder}/{relative}"] = {"origin": f"{source}/{relative}",
                                                 "sha256": hashlib.sha256(copy.read_bytes()).hexdigest()}
    (root / ".devtools.toml").write_text(config)
    (root / ".devtools-receipt.json").write_text(json.dumps({"files": files}))


def roadmap_record(root, entry, target):
    records = (json.loads(path.read_bytes()) for path in (root / ".git/dvt-ontology").glob("request-*.json"))
    result, = [row for row in records if row.get("roadmap_entry") == entry and row["target"] == target]
    return result


@pytest.mark.parametrize("mode,ownership,expected", [
    ("required", "verified", 0), ("advisory", "verified", 0), ("disabled", "skipped", 0),
    ("required-gap", None, 3), ("advisory-gap", "unverified", 0), ("grace", None, 0),
    ("expired", None, 3), ("absent", None, 3),
])
def test_workflow_index_admission(tmp_path, monkeypatch, mode, ownership, expected):
    repo = ownership_repo(tmp_path, "dvtp")
    catalog = repo.root / "docs/components/COMPONENTS.md"
    entry = catalog.read_bytes()
    catalog.unlink()
    if mode in ("grace", "expired"):
        repo.policy = dict(format="devtools-ontology-grace/1", repository="fixture", owner="owner",
                           reason="Prepare census", valid_until="2000-01-01" if mode == "expired" else "2099-12-31")
    else:
        repo.policy.update(POLICY_V2, mode=mode.split("-")[0])
        if mode.endswith("-gap"):
            reviews = repo.policy.pop("reviews")
    if mode == "absent":
        repo.policy_file.unlink()
        repo.commit()
    else:
        repo.save()
    def start(code):
        return repo.run("start", "phase-roadmap", expected=code, kind="milestone")

    held = start(3)
    assert held["index"]["cause"] == "missing_catalog" and held["index"]["workflow"] == "milestone"
    assert "ownership" not in held and not (repo.root / ".git/dvt-ontology").exists()
    catalog.write_bytes(entry)
    verify_entry_fixture(repo.root, repo.tools, workflow="milestone", target="phase-roadmap",
                         component="sample.core", positive="fixture operation")
    repo.commit()
    result = start(expected)
    assert "index" not in result and result.get("ownership") == ownership
    assert result["status"] == ("pending" if expected else "admitted")
    if mode == "required-gap":
        proof = catalog.with_name("verification.json")
        saved = proof.read_bytes()
        proof.unlink()
        repo.policy["reviews"] = reviews
        repo.save()
        held = repo.run("resume", "phase-roadmap", kind="milestone", expected=3)
        assert held["index"]["cause"] == "missing_proof"
        proof.write_bytes(saved)
        repo.commit()
        resumed = repo.run("resume", "phase-roadmap", kind="milestone")
        assert resumed["id"] == result["id"] and resumed["status"] == "admitted"
    elif mode == "grace":
        assert "grace" in result
    elif mode == "advisory-gap":
        assert result["warning"]
    elif mode == "disabled":
        flags = ("--defer-start", "--admit-grace-at-start")
        direct = repo.run("start", "phase-roadmap", *flags, kind="milestone")
        setup = repo.run("start", "phase-roadmap", "--roadmap-entry", "setup", *flags, kind="milestone")
        assert direct["id"] == result["id"] != setup["id"]
        assert setup["status"] == "authorized"
        state = repo.root / ".git/dvt-ontology"
        snapshot = {p.name: p.read_bytes() for p in state.iterdir()}
        for kind, target, options in [
            ("phase", "01", ("--roadmap-entry", "setup", *flags)),
            ("milestone", "phase-roadmap", ("--roadmap-entry", "init", *flags)),
            ("phase", "1", ("--roadmap-entry", "init", *flags)),
            ("phase", "01.01", ("--roadmap-entry", "init", *flags)),
            ("phase", "01", ("--roadmap-entry", "init", "--defer-start")),
        ]:
            repo.run("start", target, *options, kind=kind, expected=2)
        repo.run("resume", "phase-roadmap", "--roadmap-entry", "setup", kind="milestone", expected=2)
        unknown = subprocess.run([sys.executable, str(repo.tools / "ontology_admission.py"),
                                  "start", "--kind", "milestone", "--target", "demo", "--skip-index"],
                                 cwd=repo.root, capture_output=True)
        assert unknown.returncode == 2
        with monkeypatch.context() as context:
            break_entry_status(tmp_path, context)
            unavailable = start(2)
            assert unavailable["reason"] == "status_unavailable" and unavailable["paths"] == []
            assert "index" not in unavailable
        repo.policy_file.write_bytes(repo.policy_file.read_bytes() + b"\n")
        dirty = start(3)
        assert dirty["paths"] == [".devtools/ontology-policy.json"] and dirty["reason"] == "tracked_changes"
        verified = catalog.read_bytes()
        catalog.unlink()
        assert start(3)["index"]["action"] == "Build"
        assert snapshot == {p.name: p.read_bytes() for p in state.iterdir()}
        repo.commit()
        assert repo.run("resume", "phase-roadmap", kind="milestone", expected=3)["index"]["action"] == "Build"
        catalog.write_bytes(verified)
        subprocess.run(["git", "add", str(catalog)], cwd=repo.root, check=True)
        assert repo.run("resume", "phase-roadmap", kind="milestone", expected=3)["paths"]
        repo.commit()
        resumed = repo.run("resume", "phase-roadmap", kind="milestone")
        assert resumed["id"] == direct["id"] and resumed["reuse"]


def test_workflow_index_isolated_admission_import():
    # Reach replay includes the checkout's CLI wrapper on the import path.
    script = ROOT / "skills/components/scripts/ontology_admission.py"
    subprocess.run([sys.executable, "-I", "-B", "-c",
                    "import runpy, sys; sys.path.insert(0, sys.argv[1]); runpy.run_path(sys.argv[2])",
                    str(ROOT / "devtools"), str(script)], check=True)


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
    (tmp_path / "src").mkdir()
    (tmp_path / "src/core.py").write_text("def core():\n    pass\n")
    docs = tmp_path / "docs/components"
    docs.mkdir(parents=True)
    (docs / "COMPONENTS.md").write_text("### sample.core\n- does: Own fixture operations.\n"
                                        "- verbs: fixture operation\n- status: canonical\n- modules: src/core.py\n")
    verify_entry_fixture(tmp_path, PHASE_TOOL.parents[2] / "components/scripts",
                         component="sample.core", positive="fixture operation")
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
    admitted = roadmap_record(tmp_path, "setup", "phase-roadmap")
    assert admitted["status"] == "admitted"
    assert admitted["artifact"] == ".planning/STATE.md"
    assert admitted["grace"] == grace
    assert run(tool, "start", "--kind", "phase", "--target", "grace-control")["grace"] == grace
    assert not (tmp_path / ".git/dvt-ontology/verified.json").exists()
    assert not list((tmp_path / ".git/dvt-ontology").glob("snapshot-*.json"))

    selected = ("--kind", "phase", "--target", "02")
    policy.write_bytes(encoded(dict(policy_data, valid_until="2001-01-01")))
    commit()
    assert "grace has expired" in run(tool, "start", *selected, expected=3)["reason"]
    assert "grace has expired" in run(tool, "start", "--kind", "phase", "--target", "03", expected=3)["reason"]

    policy.write_bytes(encoded(dict(policy_data, reason=" ")))
    commit()
    assert "owner and reason" in run(tool, "resume", *selected, expected=3)["reason"]

    policy.write_bytes(encoded(dict(policy_data, valid_until=None)))
    commit()
    assert "requires a valid_until date" in run(tool, "resume", *selected, expected=3)["reason"]

    policy.write_bytes(encoded({
        "format": FORMAT, "repository": "fixture", "sources": ["src"],
        "exclusions": {".devtools": "policy", ".planning": "planning", "docs": "index", "AGENTS.md": "workflow pointer"},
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


def test_phase_setup_can_finish_after_midnight_if_admitted_before_it(tmp_path):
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

    verify_entry_fixture(root, PHASE_TOOL.parents[2] / "components/scripts")
    (tmp_path / "sitecustomize.py").write_text(
        "import datetime\n"
        "import sys\n"
        "_datetime = datetime.datetime\n"
        "class Clock(_datetime):\n"
        "    @classmethod\n"
        "    def now(cls, tz=None):\n"
        "        if 'start' in sys.argv:\n"
        "            return cls(2026, 12, 31, 23, 59, 59, tzinfo=timezone.utc)\n"
        "        return cls(2027, 1, 1, tzinfo=timezone.utc)\n"
        "if sys.argv[0].endswith('ontology_admission.py'):\n"
        "    datetime.datetime = Clock\n")
    plugin = Path(shutil.copytree(ROOT / "plugins/dvtp", tmp_path / "installed"))
    admission = plugin / "skills/components/scripts/ontology_admission.py"
    anchor = "from datetime import date, datetime, timezone"
    admission.write_text(admission.read_text().replace(anchor, (tmp_path / "sitecustomize.py").read_text() + anchor))
    tool = plugin / "skills/process-phase/scripts/phase_tool.py"
    result = subprocess.run([sys.executable, str(tool), "--root", str(root), "--format", "json", "setup"],
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    assert (root / ".planning/STATE.md").exists()
    state = root / ".git/dvt-ontology"
    request = json.loads(next(state.glob("request-*.json")).read_bytes())
    assert request["status"] == "admitted" and request["artifact"] == ".planning/STATE.md"


@dataclass
class OwnershipRepo:
    root: Path
    tools: Path
    policy: dict
    commit: Callable[[], None]

    @property
    def policy_file(self):
        return self.root / ".devtools/ontology-policy.json"

    def save(self):
        self.policy_file.write_bytes(encoded(self.policy))
        self.commit()

    def run(self, action="start", target="01", *flags, expected=0, kind="phase"):
        result = subprocess.run([sys.executable, str(self.tools / "ontology_admission.py"),
                                 "--root", str(self.root), action, "--kind", kind, "--target", target, *flags],
                                cwd=self.root, capture_output=True, text=True)
        assert result.returncode == expected, result.stdout + result.stderr
        return json.loads(result.stdout)


def ownership_repo(tmp_path, delivery="synced", source_name="core.py", *, entry_workflow=None):
    root = tmp_path / "repo"
    root.mkdir()

    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()

    def commit():
        git("add", "-A")
        git("-c", "core.hooksPath=/dev/null", "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "fixture")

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
    if delivery == "synced" and entry_workflow:
        tools = root / "scripts"
        units = [(f"skills/components/scripts/{file}.py", f"scripts/{file}.py")
                 for file in ("ontology_snapshot", "ontology_admission", "components_index")]
        config_text = "".join(f'[[sync]]\nsource = "{origin}"\ndest = "{dest}"\n' for origin, dest in units)
        config_text += '[sync.settings."components_index.settings.json"]\n'
        config_text += "".join(f'{key} = "{value}"\n' for key, value in settings.items())
        config_text += '[[sync]]\nsource = "skills/workflow-routing"\ndest = ".claude/skills/workflow-routing"\n'
        config_text += f'[[sync]]\nsource = "skills/{entry_workflow}/process-phase"\ndest = ".claude/skills/process-phase"\n'
        if entry_workflow == "milestone":
            config_text += 'values = { planning_dir = ".planning" }\n'
        (root / ".devtools.toml").write_text(config_text)
        subprocess.run([sys.executable, str(ROOT / "devtools/sync.py"), "apply", "--as-is",
                        "--project", str(root)], check=True, capture_output=True)
    elif delivery == "synced":
        tools = root / "scripts"
        tools.mkdir()
        for file in ("components_index.py", "ontology_snapshot.py", "ontology_admission.py"):
            shutil.copyfile(ROOT / "skills/components/scripts" / file, tools / file)
        (tools / "components_index.settings.json").write_bytes(encoded(settings))
        shutil.copytree(ROOT / "skills/phase/process-phase", root / ".claude/skills/process-phase")
    else:
        tools = ROOT / "plugins" / delivery / "skills/components/scripts"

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
    if delivery == "synced" and entry_workflow:
        policy["exclusions"].update({".devtools.toml": "delivery config", ".devtools-receipt.json": "sync receipt"})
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
    return OwnershipRepo(root, tools, policy, commit)


@pytest.mark.parametrize("delivery", ["dvtm", "synced"])
@pytest.mark.parametrize("source_name", ["core.py", "core.rs"])
def test_verified_start_is_durable_and_refuses_unreviewed_source(tmp_path, delivery, source_name):
    repo = ownership_repo(tmp_path, delivery, source_name, entry_workflow="phase")
    if source_name.endswith(".py"):
        verify_entry_fixture(repo.root, repo.tools, component="sample.core", positive="fixture operation")
    root, run, policy, commit = repo.root, repo.run, repo.policy, repo.commit
    policy_file = repo.policy_file
    ruling_path = root / "review/ruling.json"
    ruling = ruling_path.read_bytes()
    state = root / ".git/dvt-ontology"

    phase_tool = ((root / ".claude/skills") if delivery == "synced" else
                  (ROOT / "plugins/dvtp/skills")) / "process-phase/scripts/phase_tool.py"

    def phase(*args, expected=0):
        result = subprocess.run([sys.executable, str(phase_tool), "--root", str(root), "--format", "json", *args],
                                cwd=root, capture_output=True, text=True)
        assert result.returncode == expected, result.stdout + result.stderr
        return json.loads(result.stdout)

    ruling_path.write_bytes(encoded({"disposition": "rejected"}))
    commit()
    pending = run("start", "phase-1", expected=3)
    assert pending["status"] == "pending"
    assert "missing committed review artifact" in pending["reason"]
    assert run("status", "phase-1")["id"] == pending["id"]
    assert not (state / "verified.json").exists()
    assert run("resume", "never-started", expected=3)["status"] == "absent"
    if source_name.endswith(".rs"):
        denied = phase("setup", "--name", "fixture", expected=2)
        assert denied["data"]["index"]["cause"] == "unsupported_source"
    else:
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
    if delivery == "synced":
        assert run("start", "milestone-1", kind="milestone", expected=1)["index"]["cause"] == "route_conflict"
    elif source_name.endswith(".rs"):
        assert run("start", "milestone-1", kind="milestone", expected=2)["index"]["cause"] == "unsupported_source"
    else:
        assert run("start", "milestone-1", kind="milestone")["receipt_sha256"] == first["receipt_sha256"]
    verified = (state / "verified.json").read_bytes()
    assert json.loads(verified)["source_count"] == 1
    if source_name.endswith(".py"):
        assert phase("setup", "--name", "fixture")["ok"]
        assert (root / ".planning/STATE.md").is_file()
        assert roadmap_record(root, "setup", "phase-roadmap")["artifact"] == ".planning/STATE.md"
        with ThreadPoolExecutor(max_workers=2) as pool:
            assert all(result["ok"] for result in pool.map(lambda _: phase("init", "--phase", "1"), range(2)))
        assert len(list((root / ".planning/phases").glob("01-*"))) == 1
        assert phase("init", "--phase", "1")["ok"]
        assert len(list((root / ".planning/phases").glob("01-*"))) == 1
        assert roadmap_record(root, "init", "01")["artifact"].endswith("/01-CONTEXT.md")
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


@pytest.mark.parametrize("policy_mode", [None, "invalid", "required", "disabled"])
def test_complete_does_not_admit_the_next_phase(tmp_path, policy_mode):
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
    verify_entry_fixture(root, tool.parents[2] / "components/scripts")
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
    if policy_mode:
        (root / ".devtools").mkdir(exist_ok=True)
        policy = {} if policy_mode == "invalid" else dict(POLICY_V2, mode=policy_mode)
        (root / ".devtools/ontology-policy.json").write_bytes(encoded(policy))
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(root), "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                    "commit", "-qm", "verified phase with a selectable successor"], check=True)

    code, env = phase("complete", "--phase", "13.5")
    assert code == 0 and "13.5" in env["data"]["completed_phases"], env
    assert admission_state("06.16") == "absent"
    if policy_mode in ("required", "disabled"):
        subprocess.run(["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                        "commit", "-qam", "complete the current phase"], cwd=root, check=True)
    code, env = phase("activate", "--phase", "13.7", "--dec", "DEC-001")
    if policy_mode in ("invalid", "required"):
        assert code == 3 and env["error"]["code"] == "ONTOLOGY_PENDING", env
        assert 'current_phase: "06.16"' in state.read_text()
    else:
        assert code == 0 and env["data"]["phase_status"] == "not_started", env
        assert 'current_phase: "13.7"' in state.read_text()
    assert admission_state("13.7") == ("admitted" if policy_mode == "disabled" else "pending")


POLICY_V2 = {"format": "devtools-ontology-policy/2", "repository": "sample", "owner": "maintainer",
             "reason": "Report missing ownership during adoption", "mode": "advisory"}


@pytest.mark.parametrize("delivery", ["dvtm", "dvtp", "synced"])
@pytest.mark.parametrize("legacy", ["admission", "grace"])
def test_mode_migration_and_recovery(tmp_path, delivery, legacy):
    repo = ownership_repo(tmp_path, delivery, entry_workflow="milestone")
    verify_entry_fixture(repo.root, repo.tools, workflow="milestone", component="sample.core", positive="fixture operation")
    repo.policy_file.write_bytes(encoded(repo.policy if legacy == "admission" else {
        "repository": "sample", "owner": "maintainer", "reason": "Prepare the census",
        "format": "devtools-ontology-grace/1", "valid_until": "2099-12-31",
    }))
    repo.commit()
    historical = repo.run(target="original")
    repo.policy.update(POLICY_V2)
    state = repo.root / ".git/dvt-ontology"
    for mode in ("advisory", "required"):
        repo.policy["mode"] = mode
        repo.save()
        first = repo.run(target=mode)
        assert first["mode"] == mode and first["ownership"] == "verified"
        assert first["policy_sha256"] == sha(repo.policy_file.read_bytes())
        repeat = repo.run(target=mode)
        assert repeat["current_ownership"] == "verified" and repeat["current_mode"] == mode
        assert repeat["current_receipt_sha256"] == first["receipt_sha256"]
        cache = (state / "verified.json").read_bytes()
        proof = json.loads(cache)
        assert proof["inputs"]["format"] == POLICY_V2["format"]
        assert first["receipt_sha256"] == sha(encoded(dict(proof, mode=mode, ownership="verified")))
        snapshot = state / f"snapshot-{proof['snapshot_sha256']}.json"
        lookup = subprocess.check_output([sys.executable, str(repo.tools / "components_index.py"),
                                          "--root", str(repo.root), "search", "--ontology", str(snapshot.relative_to(repo.root)),
                                          "core.operation"], cwd=repo.root, text=True)
        assert "component sample.core: owns sample.core" in lookup and "ruling one" in lookup
    snapshots = {p.name: p.read_bytes() for p in state.glob("snapshot-*.json")}
    (repo.root / "tests").mkdir()
    (repo.root / "tests/omitted.py").touch()
    repo.commit()
    for kind in ("milestone", "phase"):
        pending = repo.run(target="repair", expected=3, kind=kind)
        assert "omitted.py" in pending["reason"]
        repo.run(target="cancelled", expected=3, kind=kind)
        repo.run("cancel", "cancelled", kind=kind)
        for mode, ownership in (("advisory", "unverified"), ("disabled", "skipped")):
            repo.policy["mode"] = mode
            repo.save()
            repo.run("resume", "cancelled", expected=3, kind=kind)
            result = repo.run("resume", "repair", kind=kind)
            assert result["id"] == pending["id"]
            if mode == "advisory":
                original = result
                assert result["ownership"] == ownership and "omitted.py" in result["warning"]
                assert repo.run(target="repair", kind=kind)["current_warning"] == result["warning"]
            else:
                assert result["current_ownership"] == ownership and "current_warning" not in result
                skipped = repo.run(target="disabled", kind=kind)
                assert skipped["ownership"] == ownership and "warning" not in skipped
        repo.policy["mode"] = "required"
        repo.save()
        repo.run(target="new", expected=3, kind=kind)
        repo.run(target="repair", expected=3, kind=kind)
        assert repo.run("status", "repair", kind=kind) == original
    assert repo.run("status", "original") == historical
    assert (state / "verified.json").read_bytes() == cache
    assert {p.name: p.read_bytes() for p in state.glob("snapshot-*.json")} == snapshots


@pytest.mark.parametrize("update", [
    {"repository": " "}, {"owner": None}, {"reason": []}, {"mode": "off"}, {"format": "unknown"},
    {"sources": "src"}, {"sources": [None]}, {"sources": ["../src"]},
    {"exclusions": []}, {"exclusions": {".": "everything"}}, {"exclusions": {"docs": []}},
    {"manual_sources": []}, {"manual_sources": {"../bad": "sample"}}, {"manual_sources": {"file": 1}},
    {"reviews": {}}, {"reviews": [1]}, {"reviews": [{"record": "../rule"}]},
    {"reviews": [{"record": ".", "signature": None}]}, {"reviews": [{"record": "rule", "signature": []}]},
    {"reviewers": []}, {"reviewers": {"one": {"authors": "two"}}}, {"authors": {"me": []}},
    {"mappings": False}, {"zero_source_review": []},
    {"zero_source_review": {"author": "a", "reviewer": "b", "paths": [False]}},
    *[{"mode": mode, "valid_until": expiry} for mode in ("advisory", "required", "disabled")
      for expiry in (None, "2099-12-31")],
])
def test_mode_policy_validation(tmp_path, update):
    repo = ownership_repo(tmp_path)
    repo.policy = {**POLICY_V2, "mode": "disabled", **update}
    repo.save()
    assert repo.run(expected=3)["status"] == "pending"


@pytest.mark.parametrize("damage,diagnostic", [
    ("no scope", "scope"), ("no mappings", "mappings"), ("no review", "review/ruling"),
    ("no authority", "authorization"), ("expired", "current"), ("stale", "core"),
    ("different ruling", "ruling"), ("overlong locator", "src/core.py"), ("conflict", "core.py"),
])
def test_mode_ownership_diagnostics(tmp_path, damage, diagnostic):
    repo = ownership_repo(tmp_path)
    repo.policy.update(POLICY_V2)
    if damage == "no scope":
        repo.policy = POLICY_V2.copy()
    elif damage == "no mappings":
        (repo.root / repo.policy["mappings"]).unlink()
    elif damage == "no review":
        (repo.root / "review/ruling.json").unlink()
    elif damage == "no authority":
        del repo.policy["reviewers"]
    elif damage == "expired":
        repo.policy["reviewers"]["reviewer"]["valid_until"] = "2001-01-01"
    elif damage == "stale":
        (repo.root / "src/core.py").write_text("def other(): pass\n")
    elif damage == "different ruling":
        path = repo.root / repo.policy["mappings"]
        rows = json.loads(path.read_bytes())
        rows[0]["assertion"] += " changed"
        path.write_bytes(encoded(rows))
    elif damage == "overlong locator":
        path = repo.root / repo.policy["mappings"]
        row, = json.loads(path.read_bytes())
        del row["review_sha256"]
        row["evidence"][0]["end"] = 100
        ruling = repo.root / "review/ruling.json"
        ruling.write_bytes(encoded(dict(json.loads(ruling.read_bytes()), mapping_sha256=sha(encoded(row)))))
        path.write_bytes(encoded([dict(row, review_sha256=sha(ruling.read_bytes()))]))
    else:
        repo.policy["exclusions"]["src/core.py"] = "another classification"
    for mode in ("required", "advisory"):
        repo.policy["mode"] = mode
        repo.save()
        result = repo.run(expected=3 if mode == "required" else 0)
        assert diagnostic in result.get("warning", result.get("reason", ""))
    assert result["ownership"] == "unverified"
    assert not list((repo.root / ".git/dvt-ontology").glob("snapshot-*"))


@pytest.mark.parametrize("damage", ["invalid json", "duplicate", "bad mapping", "bad review", "bad ruling schema",
                                    "invalid mapping schema", "untracked source", "dirty policy", "untracked policy",
                                    "missing exporter", "untracked exporter", "untracked settings", "missing managed settings", "failed exporter"])
def test_mode_control_errors(tmp_path, damage):
    repo = ownership_repo(tmp_path)
    repo.policy.update(POLICY_V2)
    if damage in ("missing exporter", "untracked exporter", "untracked settings", "missing managed settings"):
        repo.policy = POLICY_V2.copy()  # installation integrity precedes missing scope
    repo.save()
    if damage in ("untracked settings", "untracked exporter", "untracked policy"):
        path = {"untracked settings": repo.tools / "components_index.settings.json",
                "untracked exporter": repo.tools / "components_index.py", "untracked policy": repo.policy_file}[damage]
        raw = path.read_bytes()
        path.unlink()
        repo.commit()
        path.write_bytes(encoded(dict(POLICY_V2, mode="disabled")) if path == repo.policy_file else raw)
    elif damage == "untracked source":
        (repo.root / "src/new.py").touch()
    elif damage == "dirty policy":
        repo.policy["mode"] = "required"
        repo.save()
        repo.policy_file.write_bytes(encoded(dict(repo.policy, mode="disabled")))
    else:
        if damage == "missing exporter":
            (repo.tools / "components_index.py").unlink()
        elif damage == "missing managed settings":
            settings = repo.tools / "components_index.settings.json"
            files = {str(settings.relative_to(repo.root)): {"origin": "settings", "sha256": sha(settings.read_bytes()),
                                                           "mode": "0o644"}}
            (repo.root / ".devtools-receipt.json").write_bytes(encoded({"files": files}))
            settings.unlink()
        elif damage == "failed exporter":
            (repo.tools / "components_index.py").write_text("raise SystemExit(2)\n")
        elif damage == "invalid json":
            repo.policy_file.write_text("{")
        elif damage == "duplicate":
            repo.policy_file.write_bytes(b'{"mode":"required",' + encoded(repo.policy)[1:])
        elif damage in ("bad mapping", "invalid mapping schema"):
            (repo.root / repo.policy["mappings"]).write_text("[" if damage == "bad mapping" else "[{}]")
        else:
            (repo.root / "review/ruling.json").write_text("{" if damage == "bad review" else "{}")
        repo.commit()
    assert repo.run(expected=3)["status"] == "pending"


@pytest.mark.parametrize("ignored", [False, True])
def test_optional_local_sync_receipt(tmp_path, ignored):
    repo = ownership_repo(tmp_path)
    settings = repo.root / ".devtools/components_index.settings.json"
    files = {settings.relative_to(repo.root).as_posix(): {"mode": "0o644", "sha256": sha(settings.read_bytes())}}
    settings.unlink()
    repo.save()
    if ignored:
        (repo.root / ".git/info/exclude").write_text(".devtools-receipt.json\n")
    (repo.root / ".devtools-receipt.json").write_bytes(encoded({"files": files}))
    plugin = ROOT / "plugins/dvtp/skills/components/scripts/components_index.py"
    assert repo.run("start", "01", "--exporter", str(plugin))["status"] == "admitted"


def test_committed_sync_receipt_requires_files_object(tmp_path):
    repo = ownership_repo(tmp_path)
    (repo.tools / "components_index.settings.json").unlink()
    (repo.root / ".devtools-receipt.json").write_bytes(encoded({"files": []}))
    repo.policy.update(POLICY_V2)
    repo.save()
    assert "files" in repo.run(expected=3)["reason"]


def test_managed_settings_follow_committed_sync_receipt(tmp_path):
    repo = ownership_repo(tmp_path)
    settings = repo.tools / "components_index.settings.json"
    files = {settings.relative_to(repo.root).as_posix(): {"mode": "0o644", "sha256": sha(settings.read_bytes())}}
    settings.unlink()
    receipt = repo.root / ".devtools-receipt.json"
    receipt.write_bytes(encoded({"files": files}))
    repo.policy.update(POLICY_V2)
    repo.save()
    subprocess.run(["git", "update-index", "--skip-worktree", receipt.name], cwd=repo.root, check=True)
    receipt.unlink()
    assert "missing installed exporter settings" in repo.run(expected=3)["reason"]


@pytest.mark.parametrize("kind", ["malformed", "symlink", "managed"])
def test_hidden_committed_settings(tmp_path, kind):
    repo = ownership_repo(tmp_path)
    settings = repo.tools / "components_index.settings.json"
    name = settings.relative_to(repo.root).as_posix()
    if kind == "managed":
        digest = sha(settings.read_bytes())
        receipt = repo.root / ".devtools-receipt.json"
        receipt.write_bytes(encoded({"files": {name: {"mode": "0o644", "sha256": digest}}}))
        repo.policy.update(POLICY_V2)
        repo.policy["exclusions"][receipt.name] = "delivery receipt"
    else:
        repo.policy = POLICY_V2.copy()  # Missing scope must not mask invalid settings.
        if kind == "malformed":
            settings.write_text("{")
        else:
            settings.unlink()
            settings.symlink_to("../.devtools/components_index.settings.json")
    repo.save()
    subprocess.run(["git", "update-index", "--skip-worktree", name], cwd=repo.root, check=True)
    settings.unlink()
    if kind == "managed":
        assert repo.run()["ownership"] == "verified"
        verified = json.loads((repo.root / ".git/dvt-ontology/verified.json").read_bytes())
        assert verified["inputs"]["runtime"]["exporter_settings"] == digest
    else:
        assert repo.run(expected=3)["status"] == "pending"


@pytest.mark.parametrize("external", [False, True])
def test_exporter_parent_segments(tmp_path, external):
    repo = ownership_repo(tmp_path)
    repo.save()
    if external:
        shutil.copytree(repo.tools, tmp_path / "outside")
        exporter = repo.tools / "../../outside/components_index.py"
    else:
        exporter = repo.root / "src/../scripts/components_index.py"
    assert repo.run("start", "01", "--exporter", str(exporter))["status"] == "admitted"


@pytest.mark.parametrize("path", ["file", "dir/components_index.py", "dir/../scripts/components_index.py",
                                  "absent/../file"])
def test_exporter_repository_symlinks(tmp_path, path):
    repo = ownership_repo(tmp_path)
    (repo.root / "file").symlink_to(repo.tools / "components_index.py")
    (repo.root / "dir").symlink_to(repo.tools, target_is_directory=True)
    repo.policy.update(POLICY_V2)
    repo.save()
    assert repo.run("start", "01", "--exporter", str(repo.root / path), expected=3)["status"] == "pending"


@pytest.mark.parametrize("change", ["policy", "revision"])
def test_mode_confirmation_binding(tmp_path, change):
    repo = ownership_repo(tmp_path)
    repo.policy = POLICY_V2.copy()
    repo.save()
    authorized = repo.run("start", "01", "--defer-start", "--admit-grace-at-start")
    assert authorized["status"] == "authorized"
    repo.run("confirm", "01", "--artifact", "absent", expected=3)
    if change == "policy":
        repo.policy["mode"] = "disabled"
        repo.save()
    else:
        (repo.root / "added").touch()
        repo.commit()
    pending = repo.run("confirm", "01", "--artifact", "src/core.py", expected=3)
    assert pending["status"] == "pending" and repo.run("status") == pending
    assert change in pending["reason"]
    retry = repo.run("resume")
    assert retry["status"] == "authorized" and retry["id"] == authorized["id"]
    assert repo.run("confirm", "01", "--artifact", "src/core.py")["artifact"] == "src/core.py"


@pytest.mark.parametrize("fmt", ["json", "md"])
def test_mode_phase_warning_and_ordinary_gates(tmp_path, fmt):
    repo = ownership_repo(tmp_path, "dvtp")
    verify_entry_fixture(repo.root, repo.tools, component="sample.core", positive="fixture operation")
    repo.policy.update(POLICY_V2)
    (repo.root / "tests").mkdir()
    omitted = repo.root / "tests/omitted.py"
    omitted.touch()
    repo.save()

    def phase(*args, expected=0, warn=True):
        result = subprocess.run([sys.executable, str(PHASE_TOOL), "--root", str(repo.root),
                                 "--format", fmt, *args], capture_output=True, text=True)
        assert result.returncode == expected, result.stdout + result.stderr
        assert result.stderr.count("omitted.py") == int(warn), result.stderr
        assert "omitted.py" not in result.stdout
        if fmt == "json":
            assert json.loads(result.stdout)["ok"] == (expected == 0)

    repo.policy["mode"] = "required"
    repo.save()
    refused = subprocess.run([sys.executable, str(PHASE_TOOL), "--root", str(repo.root), "--format", fmt, "setup"],
                             capture_output=True, text=True)
    assert refused.returncode == 3 and not (repo.root / ".planning").exists()
    pending = roadmap_record(repo.root, "setup", "phase-roadmap")
    repo.policy["mode"] = "advisory"
    repo.save()
    phase("setup")
    admitted = roadmap_record(repo.root, "setup", "phase-roadmap")
    assert admitted["id"] == pending["id"] and admitted["artifact"] == ".planning/STATE.md"
    phase("init", "--phase", "1")
    planning = repo.root / ".planning"
    (planning / "DECISIONS.md").write_text("| DEC-001 | Activate phase 1 |\n")
    repo.commit()
    phase("activate", "--phase", "1", "--dec", "DEC-001")
    state = (planning / "STATE.md").read_bytes()
    for mode in ("advisory", "disabled"):
        repo.policy["mode"] = mode
        repo.policy["reason"] = mode
        repo.save()
        phase("activate", "--phase", "1", "--dec", "DEC-999", expected=1, warn=False)
        assert (planning / "STATE.md").read_bytes() == state
    phase("init", "--phase", "1", warn=False)
    omitted.unlink()
    repo.policy["mode"] = "required"
    repo.save()
    phase("init", "--phase", "1", warn=False)
    assert len(list((planning / "phases").glob("01-*"))) == 1


@pytest.mark.parametrize("fault", ["git read", "changed revision", "snapshot write", "cache write"])
def test_mode_infrastructure_failures(tmp_path, monkeypatch, fault):
    repo = ownership_repo(tmp_path)
    repo.policy.update(POLICY_V2)
    repo.save()
    monkeypatch.syspath_prepend(str(repo.tools))
    operate = runpy.run_path(str(repo.tools / "ontology_admission.py"))["operate"]
    env = operate.__globals__
    git, publish = env["git"], env["publish"]
    heads = 0

    def flaky_git(root, *args):
        nonlocal heads
        if args == ("rev-parse", "--verify", "HEAD"):
            heads += 1
            if fault == "git read":
                raise subprocess.CalledProcessError(128, "git")
            if heads > 1 and fault == "changed revision":
                return b"bad-head"
        return git(root, *args)

    def fail_write(path, raw):
        if ((fault == "snapshot write" and path.name.startswith("snapshot-")) or
                (fault == "cache write" and path.name == "verified.json")):
            raise OSError(fault)
        publish(path, raw)

    monkeypatch.setitem(env, "git", flaky_git)
    monkeypatch.setitem(env, "publish", fail_write)
    result, code = operate(repo.root, repo.tools / "components_index.py", "start", "phase", "01")
    assert code == 3 and result["status"] == "pending"
    assert "incompatible owner policy" not in result["reason"]


@pytest.mark.parametrize("workflow", ["phase", "milestone"])
def test_mode_sync_preserves_policy_and_delivers_entry_instructions(tmp_path, workflow):
    repo = ownership_repo(tmp_path, delivery="dvtm")
    repo.policy = {"format": "devtools-ontology-grace/1", "repository": "sample", "owner": "maintainer",
                   "reason": "Prepare the census", "valid_until": "2099-12-31"}
    repo.save()
    historical = repo.run(target="existing")
    original = repo.policy_file.read_bytes()
    config = (ROOT / f"examples/{workflow}-project.devtools.toml").read_text()
    (repo.root / ".devtools.toml").write_text(config.replace('package_dir = "src/myapp"', 'package_dir = "src"'))
    install = subprocess.run([sys.executable, str(ROOT / "devtools/sync.py"), "apply", "--as-is",
                              "--project", str(repo.root)], capture_output=True, text=True)
    assert install.returncode == 0, install.stdout + install.stderr
    assert repo.policy_file.read_bytes() == original
    skills = repo.root / ".claude/skills"
    repo.tools = repo.root / "scripts" if workflow == "phase" else skills / "components/scripts"
    assert repo.run("status", "existing") == historical
    if workflow == "milestone":
        for skill in ("start-milestone", "process-milestone", "process-phase"):
            instructions = (skills / skill / "SKILL.md").read_text()
            assert "current_warning" in instructions and "owner gate" in instructions
    else:
        assert "advisory warning on stderr" in (skills / "process-phase/SKILL.md").read_text()
    assert "search --ontology" in (skills / "components/SKILL.md").read_text()
    verify_entry_fixture(repo.root, repo.root / "scripts", workflow=workflow, component="sample.core",
                         positive="fixture operation")
    exporter = ("--exporter", str(repo.root / "scripts/components_index.py"))
    for mode, expected, target in (("required", 3, "entry"), ("advisory", 0, "entry"),
                                   ("disabled", 0, "entry"), ("required", 3, "fresh")):
        repo.policy = dict(POLICY_V2, mode=mode)
        repo.save()
        for kind in ("phase", "milestone"):
            if workflow == "phase" and kind == "milestone":
                assert repo.run("start", target, *exporter, expected=1, kind=kind)["index"]["cause"] == "route_conflict"
                continue
            result = repo.run("start", target, *exporter, expected=expected, kind=kind)
            if mode == "advisory":
                assert result["ownership"] == "unverified" and "scope" in result["warning"]
            if mode == "disabled":
                assert result["current_ownership"] == "skipped"
    assert repo.run("status", "existing") == historical


def test_mode_guide_examples(tmp_path):
    import html
    import re

    repo = ownership_repo(tmp_path, delivery="dvtp")
    examples = []
    for page in ("ontology", "adopt"):
        blocks = re.findall(r"<pre>(.*?)</pre>", (ROOT / f"docs/{page}.html").read_text(), re.S)
        policies = [json.loads(html.unescape(block)) for block in blocks if POLICY_V2["format"] in block]
        assert policies and all(policy["mode"] == "advisory" for policy in policies)
        examples.extend(policies)
    assert POLICY_V2 in examples and any("sources" in policy for policy in examples)
    for index, policy in enumerate(examples):
        repo.policy = policy
        repo.save()
        outcome = repo.run(target=f"guide-{index}")
        if "sources" not in policy:
            assert outcome["ownership"] == "unverified" and "scope" in outcome["warning"]
            continue
        rule = policy["reviewers"]["reviewer"]
        today = datetime.now(timezone.utc).date().isoformat()
        if rule["approved_on"] <= today <= rule["valid_until"]:
            assert outcome["ownership"] == "verified"
        else:
            assert outcome["ownership"] == "unverified" and "authorization is not current" in outcome["warning"]


def test_disabled_mode_skips_broken_evidence_and_export(tmp_path):
    repo = ownership_repo(tmp_path)
    repo.policy.update(POLICY_V2, mode="disabled")
    (repo.root / repo.policy["mappings"]).write_text("{")
    (repo.tools / "components_index.py").unlink()
    repo.save()
    result = repo.run()
    assert result["ownership"] == "skipped" and "warning" not in result
    state = repo.root / ".git/dvt-ontology"
    assert not (state / "verified.json").exists() and not list(state.glob("snapshot-*.json"))
