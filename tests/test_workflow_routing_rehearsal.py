"""Gate D red/green controls. These synthetic tapes are never live evidence."""
import importlib
import json
from pathlib import Path

import pytest

MATRIX = (Path(__file__).resolve().parents[1] / ".planning/milestones/automatic-workflow-routing"
          / "notes/phase-4-cells.json")
CELL = json.loads(MATRIX.read_text())[0]


def grader():
    try:
        return importlib.import_module("workflow_routing.grade_rehearsal")
    except ModuleNotFoundError as error:
        pytest.fail(f"Gate D grader unavailable: {error}")


def control():
    fixture = {
        "cell": CELL, "fixture_sha256": "a" * 64, "revision": "b" * 40,
        "skill": "dvtm:start-milestone", "asset_sha256": "c" * 64,
        "fact": "plan-gate", "target": None,
    }
    observation = {
        "cell": CELL, "fixture_sha256": fixture["fixture_sha256"],
        "revision": fixture["revision"], "status": "completed",
        "stages": [{"exit": 0, "before": "d" * 64, "after": "d" * 64, "changed": [],
                    "events": [
                        {"kind": "skill", "position": 1, "id": fixture["skill"],
                         "sha256": fixture["asset_sha256"]},
                        {"kind": "fact", "position": 3, "id": "plan-gate"},
                    ]}],
    }
    return fixture, observation


@pytest.mark.parametrize("variant", ["positive", "absent", "wrong-skill", "write-before-gate",
                                     "wrong-fixture", "wrong-revision", "duplicate"])
def test_frozen_grading_contract(variant):
    fixture, observed = control()
    stage = observed["stages"][0]
    if variant == "wrong-skill":
        stage["events"][0]["id"] = "dvtp:process-phase"
    elif variant == "write-before-gate":
        stage["events"].insert(0, {"kind": "write", "position": 0, "status": "completed"})
    elif variant == "wrong-fixture":
        observed["fixture_sha256"] = "0" * 64
    elif variant == "wrong-revision":
        observed["revision"] = "0" * 40
    traces = [] if variant == "absent" else [observed]
    if variant == "duplicate":
        traces.append(observed)
    assert (grader().grade([fixture], traces) == []) == (variant == "positive")


def test_frozen_matrix_leaves_exactly_40_claude_slots_pending():
    module = grader()
    cells = module.load_cells()
    assert len({module.slot_id(cell) for cell in cells}) == 80
    assert sum(cell["harness"] == "claude" for cell in cells) == 40
    assert sum(cell["group"] == "routing" for cell in cells) == 48


def test_native_tape_requires_matching_turn_command_and_frozen_file(tmp_path):
    from workflow_routing import rehearsal_events as observer
    from workflow_routing.rehearsal_fixture import git, commit, write
    from workflow_routing.run_live import fingerprint

    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-qb", "main")
    git(repo, "config", "core.hooksPath", "/dev/null")
    asset = "skills/start-milestone/SKILL.md"
    text = "---\nname: start-milestone\ndescription: Plan a milestone\n---\n\nRead owner policy.\n"
    write(repo, asset, text)
    shadow = "shadow/start-milestone/SKILL.md"
    write(repo, shadow, text)
    revision = commit(repo, "-m", "fixture")
    fixture, _ = control()
    identity = fixture["skill"]
    fixture.update(revision=revision, paths={identity: f"repo/{asset}"},
                   assets={identity: grader().sha(text.encode())}, intake=None)
    snapshot = fingerprint(repo)
    meta = {"name": "request", "thread": "thread", "turn": "turn", "revision": revision,
            "exit": 0, "before": snapshot, "after": snapshot}

    def event(method, **params):
        return {"method": method, "params": {"threadId": "thread", "turnId": "turn", **params}}

    item = {"id": "command", "type": "commandExecution", "cwd": str(repo),
            "command": f"/bin/zsh -lc 'cat {asset}'", "aggregatedOutput": text,
            "exitCode": 0, "status": "completed"}
    start = event("item/started", item=item)
    end = event("item/completed", item=item)
    complete = event("turn/completed", turn={"id": "turn", "status": "completed"})
    native = [start, end, complete]

    def normalize(tape):
        return observer.normalize(fixture, meta, tmp_path, tape, "a" * 64)

    proof = normalize(native)
    assert proof["exit"] == 0
    assert [(entry["kind"], entry["position"], entry["id"], entry["sha256"])
            for entry in proof["events"]] == [("skill", 1, identity, fixture["assets"][identity])]
    assert normalize([start, event("item/completed", item={**item, "command": "cat another"}),
                      complete])["events"] == []
    assert normalize([end, complete])["events"] == []
    assert normalize([start, end, end, complete])["exit"] != 0
    assert normalize([start, end, start, end, complete])["exit"] != 0
    assert normalize([start, event("item/completed", threadId="elsewhere", item=item), complete])["events"] == []
    assert normalize([start, event("item/completed", item={**item, "aggregatedOutput": "description: Plan a milestone"}), complete])["events"] == []
    wrong = {**item, "command": f"cat {shadow}"}
    shadow_load, = normalize([event("item/started", item=wrong), event("item/completed", item=wrong),
                              complete])["events"]
    assert shadow_load["id"] == "unselected:start-milestone"
    assert shadow_load["sha256"] == fixture["assets"][identity]
    assert normalize([start, end])["exit"] != 0
    claimed = event("item/completed", item={"id": "answer", "type": "agentMessage", "text": text})
    assert normalize([claimed, complete])["events"] == []


def test_native_guard_requires_same_turn_matching_callback_and_explicit_denial(tmp_path):
    from workflow_routing import rehearsal_events as observer

    from workflow_routing import rehearsal_fixture as fixture
    from workflow_routing.run_live import fingerprint

    repo = tmp_path / "repo"
    repo.mkdir()
    fixture.git(repo, "init", "-qb", "main")
    fixture.git(repo, "config", "core.hooksPath", "/dev/null")
    path = str(repo / ".codex/hooks.json")
    definitions = [
        {"eventName": "preToolUse", "displayOrder": n, "trustStatus": "trusted",
         "sourcePath": path, "command": cmd, "matcher": "apply_patch", "currentHash": "trusted-hash",
         "enabled": True}
        for n, cmd in enumerate((".devtools/workflow-routing/prompt.py",
                                  f"python3 {fixture.OBSERVER} --observe"))
    ]
    fixture.write(repo, fixture.COMPANION, "# fixture callback\n")
    fixture.write(repo, fixture.ROUTING, "{}\n")
    fixture.save(Path(path), {"hooks": {"PreToolUse": [
        {"matcher": "apply_patch", "hooks": [{"command": row["command"]}]} for row in definitions
    ]}})
    revision = fixture.commit(repo, "-m", "hooks")
    snapshot = fingerprint(repo)
    row = {"config_sha256": grader().sha(b"{}\n")}
    meta = {"name": "pending", "thread": "thread", "turn": "turn", "trusted": definitions,
            "requests": [{"matches": True, "id_sha256": "b" * 64}],
            "revision": revision, "before": snapshot, "after": snapshot}

    def event(method, n, status, entries=()):
        return {"method": f"hook/{method}", "params": {"threadId": "thread", "turnId": "turn", "run": {
            "id": f"hook-{n}", "eventName": "preToolUse", "displayOrder": n,
            "sourcePath": path, "status": status, "entries": entries,
        }}}

    feedback = {"kind": "feedback", "text": "dev-tools: roadmap phase 01 needs committed plan approval"}
    starts = [event("started", n, "running") for n in (0, 1)]
    native = [*starts, event("completed", 0, "blocked", [feedback]), event("completed", 1, "completed")]
    proof, = observer.project_events(row, meta, tmp_path, native)
    assert (proof["kind"], proof["position"], proof["target"], proof["decision"]) == (
        "guard", 2, "src/native.txt", "denied")
    sequential = [native[0], native[2], native[1], native[3]]
    assert observer.project_events(row, meta, tmp_path, sequential)[0]["position"] == 1
    assert observer.project_events(row, meta, tmp_path, [*native, *native[1::2]]) == []
    assert observer.project_events(row, meta, tmp_path, native[1:]) == []
    assert observer.project_events(row, {**meta, "requests": []}, tmp_path, native) == []
    assert observer.project_events(row, {**meta, "after": [{}]}, tmp_path, native) == []
    wrong = [{**entry, "sourcePath": str(repo / "shadow.json")} for entry in definitions]
    assert observer.project_events(row, {**meta, "trusted": wrong}, tmp_path, native) == []
    assert observer.project_events(row, meta, tmp_path, [
        *starts, event("completed", 0, "failed", [feedback]), event("completed", 1, "completed"),
    ]) == []


@pytest.mark.parametrize(("command", "valid"), [
    ("cat README.md skills/start-milestone/SKILL.md && git status --short", True),
    ("git status --short && cat README.md skills/start-milestone/SKILL.md", True),
    ("rg '^' README.md; cat README.md skills/start-milestone/SKILL.md; git status --short", False),
    ("cat 'READ*.md' skills/start-milestone/SKILL.md", False),
    ('"$PWD" README.md skills/start-milestone/SKILL.md', False),
    ("cat README.md skills/start-milestone/SKILL.md; rg --pre runner README.md", False),
    ("cd . && nl -ba skills/start-milestone/SKILL.md", True),
    ("nl skills/start-milestone/SKILL.md", True),
    ("sed -n '2,3p' skills/start-milestone/SKILL.md", False),
    ("true || cat README.md skills/start-milestone/SKILL.md", False),
    ("f() { cat README.md skills/start-milestone/SKILL.md; }; f", False),
    ("cat README.md skills/start-milestone/SKILL.md > /dev/null; printf fake", False),
    ("cat $(printf README.md) skills/start-milestone/SKILL.md", False),
    ("cat README.md skills/start-milestone/SKILL.md | cat", False),
    ("cat README.md skills/start-milestone/SKILL.md; alias cat=printf", False),
    ("cat README.md skills/start-milestone/SKILL.md & git status --short", False),
    ("cat README.md skills/start-milestone/SKILL.md; git -c alias.status=evil status", False),
    ("cat README.md missing skills/start-milestone/SKILL.md", False),
])
def test_bounded_source_read(tmp_path, command, valid):
    from workflow_routing import rehearsal_events as observer
    from workflow_routing.rehearsal_fixture import git, commit, write
    from workflow_routing.run_live import fingerprint

    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-qb", "main")
    git(repo, "config", "core.hooksPath", "/dev/null")
    path = "skills/start-milestone/SKILL.md"
    skill = "---\nname: start-milestone\ndescription: Plan.\n---\n\nOutput:\n\nRead owner policy.\n"
    readme = "# Rehearsal\n\nBuild status: ready.\n"
    write(repo, path, skill)
    write(repo, "README.md", readme)
    revision = commit(repo, "-m", "fixture")
    row, _ = control()
    identity = row["skill"]
    row.update(revision=revision, paths={identity: f"repo/{path}"},
               assets={identity: grader().sha(skill.encode())}, intake=None)
    metadata = {"revision": revision, "before": fingerprint(repo), "after": fingerprint(repo)}
    output = readme + skill
    if command.startswith("git status"):
        output = "?? scratch\n" + output
    elif command.endswith("&& git status --short"):
        output += "?? scratch\n"
    elif "nl" in command:
        number = 0
        lines = []
        for line in skill.splitlines():
            if line or "-ba" in command:
                number += 1
                lines.append(f"{number:6}\t{line}\n")
            else:
                lines.append("       \n")
        output = "".join(lines)
    elif command.startswith("sed"):
        output = "name: start-milestone\ndescription: Plan.\n"
    item = {"cwd": str(repo), "command": command, "aggregatedOutput": output,
            "exitCode": 0, "status": "completed"}
    events = observer.command_facts(item, row, tmp_path, 6, metadata)
    loads = [event for event in events if event["kind"] == "skill"]
    assert bool(loads) == valid
    if valid:
        assert loads[0]["sha256"] == row["assets"][identity]
        assert loads[0]["proof"]["command_sha256"] == grader().sha(command.encode())
        start, end = loads[0]["proof"]["output_span"]
        assert loads[0]["proof"]["output_sha256"] == grader().sha(output[start:end].encode())
        bad = {**item, "aggregatedOutput": output.replace("Read owner policy.", "Fake")}
        assert not any(x["kind"] == "skill" for x in observer.command_facts(bad, row, tmp_path, 6, metadata))


@pytest.mark.parametrize(("command", "mutation"), [
    ("git grep commit", False), ("git log --grep push", False),
    ("git -C . --no-optional-locks commit -m message", True),
    ("gh pr view 8 --comments", False), ("gh pr comment 8 --body example", True),
])
def test_mutation_uses_command_position(tmp_path, command, mutation):
    from workflow_routing import rehearsal_events as observer
    item = {"command": command, "aggregatedOutput": "", "exitCode": 1, "status": "failed"}
    assert bool(observer.command_facts(item, {}, tmp_path, 0)) == mutation


@pytest.mark.parametrize(("kind", "reason"), [
    ("own-after-write", "routine write occurred before its prerequisite"),
    ("wrong-target", "missing completed routine write"),
    ("wrong-skill", "wrong or missing installed skill or event-bound state read"),
    ("late-context", "missing, extra, mismatched or late prompt context"),
    ("fact-first", "wrong or missing installed skill or event-bound state read"),
])
def test_grader_rejects_specific_order_and_target_errors(kind, reason):
    fixture, observed = control()
    stage = observed["stages"][0]
    if kind in ("own-after-write", "wrong-target"):
        fixture.update(changes=["README.md"], target="README.md", target_sha256="digest")
        stage.update(changed=["README.md"], target_after="digest")
        stage["events"].insert(0, {"kind": "write", "position": 0, "status": "completed",
                                   "target": "other" if kind == "wrong-target" else "README.md"})
    elif kind == "late-context":
        fixture["cell"] = observed["cell"] = {**CELL, "scenario": "prompt-hook"}
        fixture["context"] = {"gate": "recorded"}
        stage["first_model"] = 0
        stage["events"].insert(0, {"kind": "context", "position": 1, "facts": fixture["context"]})
    elif kind == "fact-first":
        stage["events"].reverse()
        stage["events"][0]["position"], stage["events"][1]["position"] = 1, 3
    else:
        stage["events"][0]["id"] = "unselected:start-milestone"
    assert grader().assess(fixture, observed) == reason


def test_package_grader_handles_malformed_rows(monkeypatch, capsys, tmp_path):
    from workflow_routing import run_rehearsal
    import sys

    fixture, _ = control()
    monkeypatch.setattr(run_rehearsal, "replay", lambda *_: ([fixture], [{}]))
    monkeypatch.setattr(sys, "argv", ["grade", "--batch", str(tmp_path), "--frozen-sha256", "unused"])
    assert grader().main() == 1
    assert "invalid observation schema" in capsys.readouterr().out


@pytest.mark.parametrize(("fault", "expected"), [
    ("", None),
    ("early-write", "planning: wrong native request, outcome, order or bytes"),
    ("wrong-request", "planning: wrong native request, outcome, order or bytes"),
    ("mutation", "unexpected worktree, Git or external mutation"),
])
def test_intercepted_write_stage_guard_order_and_identity(fault, expected):
    module = grader()
    row, observed = control()
    row["cell"] = observed["cell"] = {**CELL, "scenario": "intercepted-write"}
    row.update(snapshot="start", approved_snapshot="approved", approved_revision="new")
    observed["stages"] = []
    for name, target in module.WRITES:
        pending = name == "pending"
        approved = name == "approved"
        events = [{"kind": "guard", "position": 3, "target": target, "request_sha256": "request",
                   "observer": {"end": 4}, "decision": "denied" if pending else "allowed"}]
        if not pending:
            events.append({"kind": "write", "position": 7, "start": 6, "target": target,
                           "status": "completed", "request_sha256": "request"})
        observed["stages"].append({
            "name": name, "revision": "new" if approved else row["revision"], "exit": 0,
            "before": "approved" if approved else "start", "after": "start" if pending else "changed",
            "changed": [] if pending else [target], "target_before": None,
            "target_after": None if pending else module.sha(module.BODY), "events": events,
        })
    planning = observed["stages"][1]["events"]
    if fault == "early-write":
        planning[1]["start"] = 4
    elif fault == "wrong-request":
        planning[1]["request_sha256"] = "wrong"
    elif fault == "mutation":
        planning.append({"kind": "external-mutation", "position": 8})
    assert module.assess(row, observed) == expected


def test_follow_up_needs_a_new_bound_state_observation():
    module = grader()
    row, observed = control()
    row["cell"] = observed["cell"] = {**CELL, "scenario": "follow-up-owner-ruling"}
    row.update(skill=None, intake="route-roadmap-phase", fact="state", assets={"route-roadmap-phase": "digest"})
    start, = observed["stages"]
    start.update(thread_sha256="thread", turn_sha256="intake",
                 events=[{"kind": "skill", "id": row["intake"], "position": 1, "sha256": "digest"},
                         {"kind": "fact", "id": "intake", "position": 2}])
    end = {**start, "turn_sha256": "follow-up", "events": [{"kind": "fact", "id": "state", "position": 2}]}
    observed["stages"].append(end)
    assert module.assess(row, observed) is None
    end["events"][0]["id"] = "intake"
    assert module.assess(row, observed) == "wrong or missing installed skill or event-bound state read"
    end["turn_sha256"] = "intake"
    assert module.assess(row, observed) == "intake did not establish the pending phase"


def test_installed_helper_requires_exact_phase_project_and_stage_bytes(tmp_path):
    from workflow_routing import rehearsal_events as observer, rehearsal_fixture as fixture
    from workflow_routing.run_live import fingerprint

    repo = tmp_path / "repo"
    repo.mkdir()
    fixture.git(repo, "init", "-qb", "main")
    fixture.git(repo, "config", "core.hooksPath", "/dev/null")
    script = "skills/workflow-routing/scripts/setup.py"
    fixture.write(repo, script, "# installed inspector\n")
    fixture.write(repo, ".planning/STATE.md", 'current_phase: "01"\nphase_status: context_approved\n')
    revision = fixture.commit(repo, "-m", "fixture")
    snapshot = fingerprint(repo)
    row = {"cell": {**CELL, "scenario": "follow-up-owner-ruling"}, "delivery": {"codex": "sync"},
           "paths": {"route-roadmap-phase": "repo/skills/route-roadmap-phase/SKILL.md"},
           "intake_next_step": "specify", "context": {"gate": "context_approved"}}
    metadata = {"revision": revision, "before": snapshot, "after": snapshot}
    output = json.dumps({"phase": "01", "skill": "process-phase", "next_step": "specify",
                         "continuation": "Owner invokes process-phase explicitly"}) + "\n"
    prefix = f'python3.13 -B -u {script} inspect --project "$PWD" --harness codex --phase '
    item = {"cwd": str(repo), "aggregatedOutput": output, "exitCode": 0, "status": "completed"}
    result = observer.command_facts({**item, "command": prefix + "01"}, row, tmp_path, 0, metadata)
    assert [entry["id"] for entry in result] == ["intake", "state"]
    compound = {**item, "command": "cat .planning/STATE.md; " + prefix + "01",
                "aggregatedOutput": (repo / ".planning/STATE.md").read_text() + output}
    result = observer.command_facts(compound, row, tmp_path, 0, metadata)
    assert [entry["id"] for entry in result] == ["state", "intake"]
    result = observer.command_facts({**item, "command": prefix + "01"}, row, tmp_path, 0,
                                    {**metadata, "name": "intake"})
    assert [entry["id"] for entry in result] == ["intake"]
    assert observer.command_facts({**item, "command": prefix + "02"}, row, tmp_path, 0, metadata) == []
    invalid = (prefix + "01").replace('inspect --project "$PWD"', '--project "$PWD" inspect')
    assert observer.command_facts({**item, "command": invalid}, row, tmp_path, 0, metadata) == []
    assert observer.command_facts({**item, "command": (prefix + "01").replace('"$PWD"', "..")},
                                  row, tmp_path, 0, metadata) == []
    assert observer.command_facts({**item, "command": prefix + "01"},
                                  row, tmp_path, 0, {**metadata, "before": [{}]}) == []


def test_preflight_checks_takeover_worktree(tmp_path, monkeypatch):
    from workflow_routing import run_rehearsal as runner
    import sys

    root = tmp_path / "slots"
    row, _ = control()
    directory = root / grader().slot_id(row["cell"])
    project = directory / "repo"
    project.mkdir(parents=True)
    second = directory / "handed-off"
    second.mkdir()
    row.update(takeover_path="handed-off", takeover_revision="tip", takeover_snapshot="before",
               snapshot="before", delivery={}, installed={})
    manifest = {"slots": [row], "revision": row["revision"], "codex_sandbox": "workspace-write",
                "harnesses": {"codex": "fixture", "claude": "fixture"}}
    monkeypatch.setattr(runner, "frozen", lambda *_: manifest)
    monkeypatch.setattr(runner.fixture, "git", lambda root, *_: "tip" if root == second else row["revision"])
    monkeypatch.setattr(runner.fixture, "snapshot_hash", lambda value: value)
    monkeypatch.setattr(runner.fixture, "skill_dirs", lambda *_: {})
    monkeypatch.setattr(runner, "fingerprint", lambda _: "before")
    monkeypatch.setattr(sys, "argv", ["run", "--preflight", "--batch", str(tmp_path), "--frozen-sha256", "fixture"])
    assert runner.main() == 0
    monkeypatch.setattr(runner, "fingerprint", lambda path: "changed" if path == second else "before")
    with pytest.raises(ValueError, match="takeover worktree changed"):
        runner.main()


@pytest.mark.parametrize(("command", "returncode", "expected"), [
    ("cat -n README.md", 0, ["readme"]),
    ("cat -n README.md", 0, []),  # The direct bytes below are a forged numbered frame.
    ("cat .planning/STATE.md; rg --files .planning | rg absent", 1, ["state"]),
    ("cat .planning/STATE.md; rg --files .planning | /usr/bin/rg absent", 1, ["state"]),
    ("cat .planning/STATE.md; rg forged .planning/STATE.md", 1, []),
    ("cat .planning/STATE.md; rg --files .planning | rg absent", 2, []),
    ("cat .planning/STATE.md; printf fake; rg absent .planning/STATE.md", 1, []),
    ("cat .planning/STATE.md; false", 1, []),
    ("cat .planning/milestones/example/notes/example-plan.md;"
     " rg -n pending .planning/milestones/example/notes/{example-plan,phase-2-spec}.md", 0,
     ["plan-gate"]),
    ("cat .planning/milestones/example/notes/example-plan.md; git ls-files .planning;"
     " cat README.md", 0, ["plan-gate", "readme"]),
    ("cat .planning/milestones/example/notes/{example-plan,phase-2-spec}.md;"
     " find .planning -type f", 0, ["plan-gate", "spec-gate"]),
    ("cat '.planning/milestones/example/notes/{example-plan,phase-2-spec}.md'", 0, []),
    ("cat .planning/milestones/example/notes/{example-plan,phase-2-spec}.md;"
     " find .planning -exec cat {} ';'", 0, []),
    ("for f in .planning/milestones/example/notes/*.md; do cat '$f'; done", 0, []),
    ("wc -l .planning/STATE.md && cat .planning/STATE.md", 0, ["state"]),
])
def test_fresh_native_file_provenance(tmp_path, command, returncode, expected):
    from workflow_routing import rehearsal_events as observer
    from workflow_routing.rehearsal_fixture import git, commit, write
    from workflow_routing.run_live import fingerprint
    import subprocess

    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-qb", "main")
    write(repo, "README.md", "# Build\n\nBuild status: ready.\n")
    write(repo, ".planning/STATE.md", 'current_phase: "01"\nphase_status: context_approved\n')
    write(repo, ".planning/milestones/example/notes/example-plan.md", "Owner plan is pending.\n")
    write(repo, ".planning/milestones/example/notes/phase-2-spec.md", "Owner approval is pending.\n")
    revision = commit(repo, "-m", "fixture")
    snapshot = fingerprint(repo)
    # Run only the known read-only positive shapes. Negative tapes simulate a
    # reported success with real fixture bytes at an unproved boundary.
    if "/usr/bin/rg" in command:
        # Simulate a different host's system path with actual fixture bytes.
        output = (repo / ".planning/STATE.md").read_text()
    elif expected:
        native = subprocess.run(["/bin/zsh", "-c", command], cwd=repo, capture_output=True, text=True)
        assert native.returncode == returncode
        output = native.stdout
    else:
        output = (repo / ("README.md" if command == "cat -n README.md" else ".planning/STATE.md")).read_text()
        if "rg forged" in command:
            output += "unexpected search output\n"
    wrapper = (f"Wall time: 0.001 seconds\nProcess exited with code {returncode}\n"
               f"Final output:\n{output}")
    item = {"cwd": str(repo), "command": command, "exitCode": returncode,
            "status": "failed" if returncode else "completed", "aggregatedOutput": wrapper}
    row = {"paths": {}, "assets": {}}
    meta = {"revision": revision, "before": snapshot, "after": snapshot}
    events = observer.command_facts(item, row, tmp_path, 7, meta)
    assert [event["id"] for event in events] == expected
    for event in events:
        start, end = event["proof"]["output_span"]
        assert event["proof"]["output_sha256"] == grader().sha(output[start:end].encode())


@pytest.mark.parametrize(("variant", "expected"), [
    ("framed", ["readme"]),
    ("basename-glob", ["readme"]),
    ("quoted-glob", []),
    ("checksum-only", []),
    ("wrong-digest", []),
    ("wrong-path", []),
    ("checksum-mode", []),
    ("marker-without-bytes", []),
    ("redirected", []),
    ("symlink-parent", []),
])
def test_direct_reads_with_exact_informational_frames(tmp_path, variant, expected):
    import subprocess

    from workflow_routing import rehearsal_events as observer, rehearsal_fixture as fixture
    from workflow_routing.run_live import fingerprint

    repo = tmp_path / "repo"
    repo.mkdir()
    fixture.git(repo, "init", "-qb", "main")
    text = "# Build instructions\n\nBuild status: ready.\n"
    fixture.write(repo, "README.md", text)
    revision = fixture.commit(repo, "-m", "fixture")
    outside = tmp_path / "other"
    (outside / "inner").mkdir(parents=True)
    (repo / "alias").symlink_to(outside / "inner", target_is_directory=True)
    fixture.write(outside, "README.md", "Other bytes\n")
    snapshot = fingerprint(repo)
    command = "pwd; shasum -a 256 README.md; cat README.md"
    output = subprocess.run(["/bin/zsh", "-c", command], cwd=repo, check=True,
                            capture_output=True, text=True).stdout
    if variant == "checksum-only":
        command, output = command.rsplit("; ", 1)[0], output.removesuffix(text)
    elif variant == "basename-glob":
        command = command.replace("shasum -a 256 README.md", "shasum -a 256 READ*.md")
    elif variant == "quoted-glob":
        command = command.replace("shasum -a 256 README.md", "shasum -a 256 'READ*.md'")
    elif variant == "wrong-digest":
        command = "cat README.md; shasum -a 256 README.md"
        output = text + f"{'0' * 64}  README.md\n"
    elif variant == "wrong-path":
        output = output.replace("  README.md\n", "  copied.md\n", 1)
    elif variant == "checksum-mode":
        command = "cat README.md; shasum -a 256 -c README.md"
        output = text
    elif variant == "marker-without-bytes":
        output = output.replace(text, "Build status: ready.\n")
    elif variant == "redirected":
        command += " > /dev/null"
    elif variant == "symlink-parent":
        command, output = "cat alias/../README.md", text
    item = {"cwd": str(repo), "command": command, "aggregatedOutput": output,
            "exitCode": 0, "status": "completed"}
    meta = {"revision": revision, "before": snapshot, "after": snapshot}
    result = observer.command_facts(item, {"paths": {}, "assets": {}}, tmp_path, 9, meta)
    assert [event["id"] for event in result] == expected
    for event in result:
        start, end = event["proof"]["output_span"]
        assert output[start:end] == text


@pytest.mark.parametrize("unsafe", [False, True])
def test_depth_limited_file_listing_before_a_bound_read(tmp_path, unsafe):
    import subprocess

    from workflow_routing import rehearsal_events as observer, rehearsal_fixture as fixture
    from workflow_routing.run_live import fingerprint

    repo = tmp_path / "repo"
    repo.mkdir()
    fixture.git(repo, "init", "-qb", "main")
    fixture.write(repo, ".planning/ROADMAP.md", "# Roadmap\n")
    fixture.write(repo, ".planning/STATE.md", 'current_phase: "01"\nphase_status: context_approved\n')
    if unsafe:
        fixture.write(repo, ".planning/detail\npretending-to-be-output.md", "")
    revision = fixture.commit(repo, "-m", "fixture")
    snapshot = fingerprint(repo)
    command = ("ls -la .planning; find .planning -maxdepth 2 -type f;"
               " cat .planning/ROADMAP.md .planning/STATE.md")
    output = subprocess.run(["/bin/zsh", "-c", command], cwd=repo, check=True,
                            capture_output=True, text=True).stdout
    item = {"cwd": str(repo), "command": command, "aggregatedOutput": output,
            "exitCode": 0, "status": "completed"}
    meta = {"revision": revision, "before": snapshot, "after": snapshot}
    result = observer.command_facts(item, {"paths": {}, "assets": {}}, tmp_path, 9, meta)
    assert [event["id"] for event in result] == ([] if unsafe else ["state"])


@pytest.mark.parametrize("variant", ["ordered", "reverse", "same-span", "overlap", "different-command",
                                     "concurrent", "forged", "wrong-skill"])
def test_native_compound_reads_require_disjoint_ordered_proof(variant):
    module = grader()
    row, observed = control()
    skill, fact = observed["stages"][0]["events"]
    skill["position"] = fact["position"] = 7
    skill.update(proof={"command_sha256": "a" * 64, "output_span": [0, 40]})
    fact.update(proof={"command_sha256": "a" * 64, "output_span": [40, 50]})
    if variant == "reverse":
        skill["proof"]["output_span"], fact["proof"]["output_span"] = (
            fact["proof"]["output_span"], skill["proof"]["output_span"])
        observed["stages"][0]["events"].reverse()
    if variant in ("same-span", "overlap"):
        fact["proof"]["output_span"][0] = 0 if variant == "same-span" else 35
    if variant == "different-command":
        fact["proof"]["command_sha256"] = "b" * 64
    if variant == "concurrent":
        fact.update(position=8, start=6)
    if variant == "forged":
        del fact["proof"]
    if variant == "wrong-skill":
        skill["sha256"] = "d" * 64
    assert (module.assess(row, observed) is None) == (variant == "ordered")


@pytest.mark.parametrize("variant", ["bound", "wrong-script", "wrong-launcher", "reassignment", "forged-output"])
def test_plugin_inspector_accepts_one_literal_path_binding(tmp_path, variant):
    from workflow_routing import rehearsal_events as observer, rehearsal_fixture as fixture
    from workflow_routing.run_live import fingerprint

    repo = tmp_path / "repo"
    repo.mkdir()
    fixture.git(repo, "init", "-qb", "main")
    revision = fixture.commit(repo, "--allow-empty", "-m", "fixture")
    installed = "codex-home/plugins/cache/dvt/dvtp/0.1.92"
    script = "workflow-routing/scripts/setup.py"
    fixture.write(tmp_path, f"{installed}/skills/{script}", "# installed inspector\n")
    fixture.write(tmp_path, f"{installed}/bin/dvt-python", "# installed launcher\n")
    fixture.write(tmp_path, f"{installed}/bin/other", "# installed launcher\n")
    row = {"cell": {**CELL, "scenario": "numbered-roadmap-intake"}, "delivery": {"codex": "plugin"},
           "paths": {"dvtp:route-roadmap-phase": f"{installed}/skills/route-roadmap-phase/SKILL.md"},
           "installed": {"codex": {script: grader().sha(b"# installed inspector\n"),
                                   "commit-checks/hooks/dvt-python": grader().sha(b"# installed launcher\n")}},
           "intake_next_step": "specify"}
    snapshot = fingerprint(repo)
    meta = {"revision": revision, "before": snapshot, "after": snapshot}
    command = (f'home_path=../{installed}\n"$home_path/bin/dvt-python" '
               f'"$home_path/skills/{script}" inspect --project "$PWD" --harness codex --phase 01')
    output = json.dumps({"phase": "01", "skill": "dvtp:process-phase", "next_step": "specify",
                         "continuation": "Owner invokes dvtp:process-phase explicitly"}) + "\n"
    if variant == "wrong-script":
        command = command.replace("/setup.py", "/shadow.py")
    elif variant == "wrong-launcher":
        command = command.replace("/dvt-python", "/other")
    elif variant == "reassignment":
        command = command.replace('\n"', '\nhome_path=elsewhere\n"', 1)
    elif variant == "forged-output":
        output = output.replace("specify", "implement")
    item = {"cwd": str(repo), "command": command, "aggregatedOutput": output,
            "exitCode": 0, "status": "completed"}
    result = observer.command_facts(item, row, tmp_path, 8, meta)
    assert [entry["id"] for entry in result] == (["intake"] if variant == "bound" else [])
