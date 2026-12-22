"""Observe real local branches through the phase tool's public plugin commands."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
GND = shutil.which("gnd")


def git(repo, *args):
    return subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True).stdout.strip()


def put(repo, name, data):
    path = repo / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data)


class Project:
    def __init__(self, tmp, nested=False, tool=None):
        self.repo = tmp / "repo"
        self.repo.mkdir()
        self.root = self.repo / "sub" if nested else self.repo
        self.root.mkdir(exist_ok=True)
        if tool is None:
            install = tmp / "install"
            put(install, ".claude-plugin/plugin.json", "{}")
            for unit, dest in [("skills/components", "components"), ("skills/phase/process-phase", "process-phase")]:
                shutil.copytree(ROOT / unit, install / "skills" / dest, ignore=shutil.ignore_patterns("__pycache__"))
            # These fixtures exercise branch transitions after admission. The real
            # verifier is exercised with committed policies in test_ontology_admission.
            put(install, "skills/components/scripts/ontology_admission.py", "raise SystemExit(0)\n")
            tool = install / "skills/process-phase/scripts/phase_tool.py"
        self.tool = tool
        self.state = self.root / ".planning/STATE.md"
        self.roadmap = self.root / ".planning/ROADMAP.md"
        self.phase = ".planning/phases/01-reader"
        self.settings = self.root / ".devtools/phase_tool.settings.json"
        put(self.root, ".devtools/phase_tool.settings.json", json.dumps({"phase_branch_check": True, "gated_from": "plan_approved"}))
        put(self.root, ".planning/STATE.md", "---\ncurrent_phase: 01\nphase_status: not_started\nphase_branch: main\nbase_branch: main\ncompleted_phases: []\n---\nOwner note.\n")
        put(self.root, ".planning/ROADMAP.md", "## Phase 1: Reader\n- **Slug:** reader\n- **Status:** not_started\n\n## Phase 2: Writer\n- **Slug:** writer\n")
        put(self.root, ".planning/DECISIONS.md",
            "| DEC-001 | Owner approves fixture setup |\n"
            "| DEC-002 | 2026-01-01 | hook-exception 01 | Fixture | Owner |\n"
            "| DEC-003 | 2026-01-01 | hook-exception 02 | Fixture | Owner |\n")
        put(self.root, self.phase + "/01-CONTEXT.md", "---\nphase: 01\n---\n")
        put(self.root, self.phase + "/01-01-PLAN.md", "---\nphase: 01\n---\n<tasks>\n### 01-01-A\n- **files:** `src/reader.py`, `modules/[literal].py`, `docs/*.rst`\n- **unit_tests:** `tests/units/`\n</tasks>\n")
        git(self.repo, "init", "-qb", "main")
        git(self.repo, "config", "user.name", "Phase fixture")
        git(self.repo, "config", "user.email", "phase@example.invalid")
        git(self.repo, "add", ".")
        git(self.repo, "commit", "-qm", "phase context")

    def branch(self, name, path, message="branch change", base="main"):
        git(self.repo, "switch", "-qc", name, base)
        put(self.root, path, message + "\n")
        git(self.root, "add", "--", path)
        git(self.repo, "commit", "-qm", message)
        git(self.repo, "switch", "-q", "main")

    def command(self, *args, expected=0, env=None):
        result = subprocess.run([sys.executable, self.tool, "--root", self.root, "--format", "json", *args],
                                cwd=self.root, capture_output=True, text=True, env=env)
        assert result.returncode == expected, (result.stdout, result.stderr)
        return json.loads(result.stdout)

    def facts(self, nn="01"):
        return self.command("facts", "--branches", "--phase", nn)["data"]["facts"]

    def names(self, relation, nn="01"):
        return {row["branch"] for row in self.facts(nn)[relation]}


def test_history_paths_and_reverts_under_nested_project(tmp_path):
    p = Project(tmp_path, nested=True)
    p.branch("files", "src/reader.py")
    p.branch("unit", "tests/units/nested/test_it.py")
    p.branch("pattern", "docs/deep/note.rst")
    p.branch("literal", "modules/[literal].py")
    p.branch("other", "modules/l.py")
    p.branch("phase", p.phase + "/notes.md")
    p.branch("revert", "src/reader.py")
    git(p.repo, "switch", "-q", "revert")
    git(p.repo, "revert", "--no-edit", "HEAD")
    git(p.repo, "switch", "-q", "main")
    # The same file name in the checkout's parent is outside this project's plans.
    git(p.repo, "switch", "-qc", "outside")
    put(p.repo, "src/reader.py", "outside\n")
    git(p.repo, "add", ".")
    git(p.repo, "commit", "-qm", "outside")
    git(p.repo, "switch", "-q", "main")
    assert p.names("phase_work_branch") == {"files", "unit", "pattern", "literal", "phase", "revert"}


def test_merge_from_base_is_ignored_but_merge_resolution_work_counts(tmp_path):
    p = Project(tmp_path)
    p.branch("clean-merge", "other.txt")
    p.branch("resolution", "other.txt")
    put(p.root, "src/reader.py", "main update\n")
    git(p.repo, "add", ".")
    git(p.repo, "commit", "-qm", "base touched phase file")
    git(p.repo, "switch", "-q", "clean-merge")
    git(p.repo, "merge", "-q", "--no-ff", "-m", "merge base", "main")
    git(p.repo, "switch", "-q", "resolution")
    git(p.repo, "merge", "-q", "--no-ff", "--no-commit", "main")
    put(p.root, "src/reader.py", "resolution unique to merge\n")
    git(p.repo, "add", ".")
    git(p.repo, "commit", "-qm", "manual merge resolution")
    git(p.repo, "switch", "-q", "main")
    assert p.names("phase_work_branch") == {"resolution"}


def test_registrations_are_idempotent_phase_local_and_safe_to_write_in_parallel(tmp_path):
    p = Project(tmp_path)
    names = ["topic/wave," + str(i) for i in range(6)]
    for name in names:
        git(p.repo, "branch", name)
    with ThreadPoolExecutor(max_workers=6) as workers:
        runs = list(workers.map(lambda name: p.command("branch", "--register", name, "--phase", "01"), names))
    assert all(reply["ok"] for reply in runs)
    assert p.names("phase_registered_branch") == {"main", *names}
    before = p.state.read_bytes()
    p.command("branch", "--register", names[0], "--phase", "01")
    assert p.state.read_bytes() == before
    assert not p.names("phase_registered_branch", nn="02").intersection(names)
    assert git(p.repo, "branch", "--show-current") == "main"


@pytest.mark.skipif(not GND, reason="requires real GND")
def test_real_gate_refuses_before_writes_and_names_the_remedy(tmp_path):
    p = Project(tmp_path)
    p.branch("topic/reader", "src/reader.py")
    s = p.command("status", "--phase", "01")["data"]
    assert s["phase_branches"] == [{"branch": "topic/reader", "registered": False}]
    for target, args in [("not_started", ["advance", "--to", "context_approved", "--override", "DEC-001"]),
                         ("verified", ["complete", "--phase", "01"])]:
        original = p.state.read_text()
        p.state.write_text(original.replace("phase_status: not_started", "phase_status: " + target))
        before = p.state.read_bytes(), p.roadmap.read_bytes()
        error = p.command(*args, expected=1)
        assert error["error"]["code"] == "UNREGISTERED_BRANCH"
        assert "topic/reader" in json.dumps(error["data"]) and "register" in json.dumps(error).lower()
        assert (p.state.read_bytes(), p.roadmap.read_bytes()) == before
        p.state.write_text(original)
    p.command("branch", "--register", "topic/reader", "--phase", "01")
    assert p.command("status")["data"]["phase_branches"] == [{"branch": "topic/reader", "registered": True}]
    assert p.command("advance", "--to", "context_approved", "--allow-missing-hook", "DEC-002")["data"]["to"] == "context_approved"


def test_enabled_missing_base_or_judge_refuses_and_off_mode_never_needs_gnd(tmp_path):
    p = Project(tmp_path)
    # A configured runner is absent in this project even when GND is installed on the host.
    put(p.root, ".devtools/rules_check.settings.json", json.dumps({"gnd_command": "fixture-absent-gnd"}))
    p.branch("topic/files", "src/reader.py")
    before = p.state.read_bytes(), p.roadmap.read_bytes()
    reply = p.command("advance", "--to", "context_approved", expected=2)
    assert reply["error"]["code"] == "BRANCH_JUDGE"
    assert "install" in reply["error"]["hint"]
    assert before == (p.state.read_bytes(), p.roadmap.read_bytes())
    p.state.write_bytes(before[0].replace(b"phase_status: not_started", b"phase_status: verified"))
    verified = p.state.read_bytes()
    closed = p.command("complete", "--phase", "01", expected=2)
    assert closed["error"]["code"] == "BRANCH_JUDGE" and "install" in closed["error"]["hint"]
    assert (p.state.read_bytes(), p.roadmap.read_bytes()) == (verified, before[1])
    p.state.write_bytes(before[0])
    original = p.state.read_text()
    p.state.write_text(original.replace("base_branch: main", "base_branch: absent"))
    p.command("facts", "--phase", "01", "--branches", expected=2)
    p.state.write_text(original)
    p.settings.write_text(json.dumps({"gated_from": "plan_approved"}))
    assert "phase_branches" not in p.command("status")["data"]
    assert p.command("advance", "--to", "context_approved", "--allow-missing-hook", "DEC-002")["data"]["to"] == "context_approved"


def test_failed_judge_preserves_both_phase_transitions(tmp_path):
    p = Project(tmp_path)
    judge = tmp_path / "gnd-exits-two"
    judge.write_text("#!/bin/sh\nexit 2\n")
    judge.chmod(0o755)
    put(p.root, ".devtools/rules_check.settings.json", json.dumps({"gnd_command": str(judge)}))
    p.branch("topic/reader", "src/reader.py")
    for args in [("advance", "--to", "context_approved"), ("complete", "--phase", "01")]:
        if args[0] == "complete":
            p.state.write_bytes(p.state.read_bytes().replace(b"phase_status: not_started", b"phase_status: verified"))
        before = p.state.read_bytes(), p.roadmap.read_bytes()
        assert p.command(*args, expected=2)["error"]["code"] == "BRANCH_JUDGE"
        assert (p.state.read_bytes(), p.roadmap.read_bytes()) == before


def test_trial_branch_matches_the_registered_phase_and_exp_id(tmp_path):
    p = Project(tmp_path)
    context = p.root / p.phase / "01-CONTEXT.md"
    context.write_text("---\nphase: 01\ntrial_home: trials\n---\n")
    plain = dict(os.environ, PATH=str(tmp_path / "plain-bin"))
    Path(plain["PATH"]).mkdir()
    (Path(plain["PATH"]) / "git").symlink_to(shutil.which("git"))
    trial = p.command("trial", "--new", "--phase", "01", "--branch", "--question", "Does it work?",
                      "--asset", "fixture", "--rerun", "local", env=plain)["data"]
    branch = trial["branch"]
    assert p.names("phase_trial_branch") == {branch}
    git(p.repo, "switch", "-q", branch)
    put(p.root, "src/reader.py", "trial\n")
    git(p.root, "add", "--", "src/reader.py")
    git(p.repo, "commit", "-qm", "trial run")
    git(p.repo, "switch", "-q", "main")
    assert p.names("phase_work_branch") == {branch}
    git(p.repo, "branch", "tip-only", branch)
    assert "tip-only" not in p.names("phase_work_branch")
    assert not p.names("phase_trial_branch", "02")
    # A log cannot transfer a trial's registration to some other experiment's numbered branch.
    log = p.root / "trials/trials.jsonl"
    row = json.loads(log.read_bytes())
    row["branch"] = "trial/01/777"
    log.write_text(json.dumps(row) + "\n")
    result = p.command("facts", "--phase", "01", "--branches", expected=2)
    assert result["error"]["code"] == "BRANCH_SCAN"


@pytest.mark.skipif(not GND, reason="requires real GND")
def test_missing_native_trial_metadata_never_approves_an_enabled_transition(tmp_path):
    p = Project(tmp_path)
    context = p.root / p.phase / "01-CONTEXT.md"
    context.write_text("---\nphase: 01\ntrial_home: trials\n---\n")
    trial = p.command("trial", "--new", "--phase", "01", "--branch", "--question", "Question?",
                      "--asset", "fixture", "--rerun", "local")["data"]
    folder = p.root / "trials" / trial["id"]
    folder.rename(p.root / "moved-experiment")
    before = p.state.read_bytes(), p.roadmap.read_bytes()
    result = p.command("advance", "--to", "context_approved", expected=2)
    assert result["error"]["code"] == "BRANCH_SCAN"
    assert (p.state.read_bytes(), p.roadmap.read_bytes()) == before


def test_unborn_repo_observes_an_empty_population_and_still_requires_its_judge(tmp_path):
    p = Project(tmp_path)
    git(p.repo, "checkout", "--orphan", "unborn")
    git(p.repo, "branch", "-D", "main")
    assert p.names("phase_work_branch") == set()
    put(p.root, ".devtools/rules_check.settings.json", json.dumps({"gnd_command": "fixture-absent-gnd"}))
    before = p.state.read_bytes(), p.roadmap.read_bytes()
    result = p.command("advance", "--to", "context_approved", expected=2)
    assert result["error"]["code"] != "INTERNAL"
    assert (p.state.read_bytes(), p.roadmap.read_bytes()) == before


def test_old_primary_is_kept_with_its_phase_on_activation(tmp_path):
    p = Project(tmp_path)
    p.branch("old-reader", "src/reader.py")
    # An older STATE.md can register a local head before it has a phase-to-branches field.
    p.state.write_text(p.state.read_text().replace("phase_branch: main", "phase_branch: old-reader"))
    assert p.names("phase_registered_branch") == {"old-reader"}
    p.command("activate", "--phase", "02", "--dec", "DEC-001")
    assert "old-reader" not in p.names("phase_registered_branch", nn="02")
    assert "old-reader" in p.names("phase_registered_branch", nn="01")


def test_inferred_next_phase_persists_old_registration_on_first_advance(tmp_path):
    p = Project(tmp_path)
    p.branch("old-primary", "src/reader.py")
    p.state.write_text(p.state.read_text().replace("phase_branch: main", "phase_branch: old-primary")
                       .replace("phase_status: not_started", "phase_status: complete")
                       .replace("completed_phases: []", "completed_phases: [01]"))
    assert "old-primary" not in p.names("phase_registered_branch", nn="02")
    if not GND:
        pytest.skip("advance requires real GND")
    p.command("advance", "--to", "context_approved", "--allow-missing-hook", "DEC-003")
    assert "old-primary" not in p.names("phase_registered_branch", nn="02")
    assert "old-primary" in p.names("phase_registered_branch", nn="01")


@pytest.mark.skipif(os.name == "nt", reason="byte-valued ref names require a POSIX filesystem")
def test_undecodable_local_ref_is_an_unavailable_observation(tmp_path):
    p = Project(tmp_path)
    # Packed refs carry names as bytes, even on filesystems requiring UTF-8 file names.
    head = git(p.repo, "rev-parse", "HEAD").encode("ascii")
    git(p.repo, "pack-refs", "--all")
    with (p.repo / ".git/packed-refs").open("ab") as packed:
        packed.write(head + b" refs/heads/topic/bytes-\xff\n")
    before = p.state.read_bytes(), p.roadmap.read_bytes()
    for args in [("facts", "--phase", "01", "--branches"), ("advance", "--to", "context_approved")]:
        err = p.command(*args, expected=2)["error"]
        assert err["code"] == "BRANCH_SCAN" and "UTF-8" in err["message"]
    assert "UTF-8" in p.command("status")["data"]["branch_check_error"]
    assert (p.state.read_bytes(), p.roadmap.read_bytes()) == before


def test_unreadable_plan_cannot_produce_a_successful_scan(tmp_path):
    p = Project(tmp_path)
    plan = p.root / p.phase / "01-01-PLAN.md"
    plan.write_bytes(b"# unreadable fixture \xff\n")
    before = p.state.read_bytes(), p.roadmap.read_bytes()
    err = p.command("advance", "--to", "context_approved", expected=2)["error"]
    assert err["code"] == "BRANCH_SCAN" and "plan" in err["message"]
    assert (p.state.read_bytes(), p.roadmap.read_bytes()) == before


@pytest.mark.skipif(not GND, reason="requires the installed branch judge")
@pytest.mark.parametrize("flags", [("GIT_LITERAL_PATHSPECS",), ("GIT_GLOB_PATHSPECS",),
                                  ("GIT_ICASE_PATHSPECS",), ("GIT_NOGLOB_PATHSPECS",),
                                  ("GIT_GLOB_PATHSPECS", "GIT_NOGLOB_PATHSPECS")])
def test_inherited_git_pathspec_options_do_not_change_a_transition(flags, tmp_path):
    p = Project(tmp_path)
    p.branch("work/nested", "docs/deep/note.rst")
    p.branch("unrelated/uppercase", "docs/deep/unrelated.RST")
    env = dict(os.environ)
    for key in flags:
        env[key] = "1"
    before = p.state.read_bytes(), p.roadmap.read_bytes()
    report = p.command("status", "--phase", "01", env=env)["data"]
    assert report["phase_branches"] == [{"branch": "work/nested", "registered": False}]
    result = p.command("advance", "--to", "context_approved", expected=1, env=env)
    assert result["error"]["code"] == "UNREGISTERED_BRANCH"
    assert (p.state.read_bytes(), p.roadmap.read_bytes()) == before


@pytest.mark.parametrize("provider", ["dvtm", "dvtp"])
def test_explicit_advance_rejects_stale_selector(tmp_path, provider):
    tool = ROOT / "plugins" / provider / "skills/process-roadmap-phase/scripts/phase_tool.py"
    project = Project(tmp_path, tool=tool)
    project.state.write_text(project.state.read_text().replace(
        "phase_status: not_started", "phase_status: not_started\nactive_step: discuss\nblocked_on: stale reader"))
    before = project.state.read_bytes()
    status = project.command("status", "--phase", "02")["data"]
    assert status["active_step"] is None and status["blockers"] == []
    result = project.command("advance", "--phase", "02", "--to", "context_approved", expected=1)
    assert "WRONG_PHASE" in json.dumps(result)
    assert project.state.read_bytes() == before
